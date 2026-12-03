"""Paired retrieval diagnostic: fixed public plans, equal output cap."""
import argparse
import hashlib
import json
import unittest
from pathlib import Path


def compare(case, eligible, search):
    if len(case['needs']) != 2 or len(set(case['needs'])) != 2:
        raise ValueError('Expected two distinct search needs')
    required = set(case['required'])
    if not required <= eligible or len(required) != len(case['required']):
        raise ValueError('Invalid reference IDs')

    def ranked(query):
        ids = list(search(query))
        if len(ids) != len(eligible) or set(ids) != eligible:
            raise ValueError('Ranking must contain exactly the eligible IDs')
        return ids

    flat = ranked(case['query'])[:2]
    slots = [ranked(need)[0] for need in case['needs']]
    split = list(dict.fromkeys(slots))
    return {'id': case['id'], 'required': case['required'], 'flat': flat,
            'slots': slots, 'split': split, 'search_calls': [1, 2],
            'flat_complete': required <= set(flat) if required else None,
            'split_complete': required <= set(split) if required else None}


def run():
    import torch
    from huggingface_hub import hf_hub_download
    from transformers import AutoModel, AutoTokenizer
    from embedding_probe import MODEL, REVISION, WEIGHT_SHA, encode, dense_rank
    from retrieval import chunks

    raw = Path(__file__).with_name('split_queries.json').read_bytes()
    cases = json.loads(raw)
    if len({c['id'] for c in cases}) != len(cases):
        raise ValueError('Duplicate case IDs')
    torch.set_num_threads(1)
    weight = Path(hf_hub_download(MODEL, 'model.safetensors', revision=REVISION, token=False))
    with weight.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    if digest != WEIGHT_SHA:
        raise ValueError('Unexpected weight digest')
    tokenizer = AutoTokenizer.from_pretrained(MODEL, revision=REVISION, token=False, trust_remote_code=False)
    model = AutoModel.from_pretrained(MODEL, revision=REVISION, token=False,
                                     trust_remote_code=False, use_safetensors=True).eval()
    docs = list(chunks('analyst'))
    if any(not c['active'] or c['role'] != 'analyst' for c in docs):
        raise ValueError('Forbidden evidence before encoding')
    ids = [c['id'] for c in docs]
    matrix = encode(model, tokenizer, [c['text'] for c in docs])

    def search(query):
        vector = encode(model, tokenizer, [query])[0]
        return [identity for identity, _ in dense_rank(vector, matrix, ids)]

    rows = [compare(c, set(ids), search) for c in cases]
    return {'model': MODEL, 'revision': REVISION, 'weight_sha256': digest,
            'fixture_sha256': hashlib.sha256(raw).hexdigest(), 'eligible_ids': ids,
            'cases': rows, 'note': 'Public diagnostic, not blind; no answer or latency measurement.'}


class Tests(unittest.TestCase):
    def setUp(self):
        self.case = {'id': 'fixture', 'query': 'both', 'needs': ['one', 'two'],
                     'required': ['a', 'b']}
        self.orders = {'both': ['a', 'c', 'b'], 'one': ['a', 'b', 'c'],
                       'two': ['b', 'a', 'c']}

    def test_gain_and_equal_cap(self):
        r = compare(self.case, {'a', 'b', 'c'}, self.orders.__getitem__)
        self.assertFalse(r['flat_complete'])
        self.assertTrue(r['split_complete'])
        self.assertEqual(r['search_calls'], [1, 2])
        self.assertEqual(len(r['flat']), len(r['split']))

    def test_duplicate_can_lose(self):
        self.orders['both'] = ['a', 'b', 'c']
        self.orders['two'] = ['a', 'b', 'c']
        r = compare(self.case, {'a', 'b', 'c'}, self.orders.__getitem__)
        self.assertTrue(r['flat_complete'])
        self.assertFalse(r['split_complete'])
        self.assertEqual(r['split'], ['a'])

    def test_forbidden_and_incomplete_rankings(self):
        for order in (['a', 'b', 'private'], ['a', 'a', 'b'], ['a', 'b'], []):
            self.orders['two'] = order
            with self.subTest(order=order), self.assertRaises(ValueError):
                compare(self.case, {'a', 'b', 'c'}, self.orders.__getitem__)

    def test_negative_is_not_vacuous_success(self):
        self.case['required'] = []
        r = compare(self.case, {'a', 'b', 'c'}, self.orders.__getitem__)
        self.assertIsNone(r['flat_complete'])
        self.assertIsNone(r['split_complete'])
        self.assertTrue(r['split'])

    def test_invalid_plan(self):
        for needs in ([], ['one'], ['one', 'one']):
            self.case['needs'] = needs
            with self.subTest(needs=needs), self.assertRaises(ValueError):
                compare(self.case, {'a', 'b', 'c'}, self.orders.__getitem__)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=['split_query_probe.py'], verbosity=2)
    else:
        print(json.dumps(run(), indent=2, allow_nan=False))
