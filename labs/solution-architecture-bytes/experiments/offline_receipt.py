"""Synthetic receipt recovery model. No SAP, network, or real identity integration."""
import json
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path


class Rejected(Exception):
    pass


class MockERP:
    """A deliberately queryable, idempotent ERP mock, not an SAP API contract."""
    def __init__(self, path):
        self.path = path
        with closing(sqlite3.connect(path)) as db, db:
            db.execute('CREATE TABLE IF NOT EXISTS po (id TEXT PRIMARY KEY, remaining INTEGER)')
            db.execute("INSERT OR IGNORE INTO po VALUES ('4500000123/00010', 10)")
            db.execute('CREATE TABLE IF NOT EXISTS receipts (id TEXT PRIMARY KEY, payload TEXT NOT NULL, document TEXT NOT NULL)')

    def post(self, intent_id, payload, allowed_plants, lose_response=False):
        data = json.loads(payload)
        if data['plant'] not in allowed_plants:
            raise Rejected('plant not authorized')
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute('BEGIN IMMEDIATE')
            previous = db.execute('SELECT payload, document FROM receipts WHERE id=?', (intent_id,)).fetchone()
            if previous:
                if previous[0] != payload:
                    raise Rejected('intent ID reused with different payload')
                return previous[1]
            qty = data['quantity']
            if type(qty) is not int or qty <= 0:
                raise Rejected('quantity must be a positive integer in this model')
            changed = db.execute('UPDATE po SET remaining=remaining-? WHERE id=? AND remaining>=?',
                                 (qty, data['po'], qty)).rowcount
            if changed != 1:
                raise Rejected('unknown PO or insufficient remaining quantity')
            document = 'MOCK-' + intent_id
            db.execute('INSERT INTO receipts VALUES (?, ?, ?)', (intent_id, payload, document))
        if lose_response:
            raise TimeoutError('simulated response lost after ERP commit')
        return document

    def lookup(self, intent_id, payload, allowed_plants):
        if json.loads(payload)['plant'] not in allowed_plants:
            raise Rejected('plant not authorized')
        with closing(sqlite3.connect(self.path)) as db:
            row = db.execute('SELECT payload, document FROM receipts WHERE id=?', (intent_id,)).fetchone()
        if row and row[0] != payload:
            raise Rejected('intent ID reused with different payload')
        return row[1] if row else None

    def remaining(self):
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute('SELECT remaining FROM po').fetchone()[0]


class Client:
    def __init__(self, path, erp):
        self.path, self.erp = path, erp
        with closing(sqlite3.connect(path)) as db, db:
            db.execute('CREATE TABLE IF NOT EXISTS queue (id TEXT PRIMARY KEY, payload TEXT, state TEXT, outcome TEXT)')

    def capture(self, intent_id, quantity, plant='P001'):
        payload = json.dumps({'po': '4500000123/00010', 'plant': plant, 'quantity': quantity}, sort_keys=True)
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute('INSERT INTO queue VALUES (?, ?, ?, ?)', (intent_id, payload, 'QUEUED', None))

    def row(self, intent_id):
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute('SELECT payload, state, outcome FROM queue WHERE id=?', (intent_id,)).fetchone()

    def save(self, intent_id, state, outcome=None):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute('UPDATE queue SET state=?, outcome=? WHERE id=?', (state, outcome, intent_id))
        return state

    def sync(self, intent_id, allowed_plants, lose_response=False):
        payload, state, _ = self.row(intent_id)
        if state in ('CONFIRMED', 'REJECTED'):
            return state
        if state == 'UNKNOWN':
            try:
                document = self.erp.lookup(intent_id, payload, allowed_plants)
            except Rejected:
                # Authorization failure does not prove that posting failed.
                return 'UNKNOWN'
            return self.save(intent_id, 'CONFIRMED', document) if document else 'UNKNOWN'
        # Persist uncertainty before dispatch; restart cannot blindly repost.
        self.save(intent_id, 'UNKNOWN')
        try:
            document = self.erp.post(intent_id, payload, allowed_plants, lose_response)
        except TimeoutError:
            return 'UNKNOWN'
        except Rejected as error:
            return self.save(intent_id, 'REJECTED', str(error))
        return self.save(intent_id, 'CONFIRMED', document)


class ReceiptTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.erp = MockERP(Path(temp.name) / 'erp.db')
        self.path = Path(temp.name) / 'device.db'
        self.client = Client(self.path, self.erp)
        self.allowed = {'P001'}

    def test_success(self):
        self.client.capture('a', 5)
        self.assertEqual(self.client.sync('a', self.allowed), 'CONFIRMED')
        self.assertEqual(self.erp.remaining(), 5)

    def test_lost_response_and_restart(self):
        self.client.capture('a', 5)
        self.assertEqual(self.client.sync('a', self.allowed, True), 'UNKNOWN')
        self.assertEqual(self.erp.remaining(), 5)
        restarted = Client(self.path, self.erp)
        self.assertEqual(restarted.sync('a', self.allowed), 'CONFIRMED')
        self.assertEqual(restarted.row('a')[2], 'MOCK-a')
        self.assertEqual(self.erp.remaining(), 5)

    def test_duplicate_submission(self):
        self.client.capture('a', 5)
        payload = self.client.row('a')[0]
        self.assertEqual(self.erp.post('a', payload, self.allowed), self.erp.post('a', payload, self.allowed))
        self.assertEqual(self.erp.remaining(), 5)

    def test_same_id_changed_payload(self):
        self.client.capture('a', 5)
        payload = self.client.row('a')[0]
        self.erp.post('a', payload, self.allowed)
        with self.assertRaises(Rejected):
            self.erp.post('a', json.dumps({**json.loads(payload), 'quantity': 6}, sort_keys=True), self.allowed)
        self.assertEqual(self.erp.remaining(), 5)

    def test_stale_quantity(self):
        self.client.capture('a', 7)
        self.client.capture('b', 7)
        self.assertEqual(self.client.sync('a', self.allowed), 'CONFIRMED')
        self.assertEqual(self.client.sync('b', self.allowed), 'REJECTED')
        self.assertEqual(self.erp.remaining(), 3)

    def test_revoked_plant(self):
        self.client.capture('a', 5)
        self.assertEqual(self.client.sync('a', set()), 'REJECTED')
        self.assertEqual(self.erp.remaining(), 10)

    def test_unknown_without_evidence(self):
        self.client.capture('a', 5)
        self.client.save('a', 'UNKNOWN')  # crash before dispatch is indistinguishable
        self.assertEqual(self.client.sync('a', self.allowed), 'UNKNOWN')
        self.assertEqual(self.erp.remaining(), 10)

    def test_unknown_with_revoked_access(self):
        self.client.capture('a', 5)
        self.client.sync('a', self.allowed, True)
        self.assertEqual(self.client.sync('a', set()), 'UNKNOWN')
        self.assertEqual(self.erp.remaining(), 5)


if __name__ == '__main__':
    unittest.main(verbosity=2)
