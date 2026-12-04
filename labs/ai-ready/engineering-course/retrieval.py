"""Offline retrieval lab: synthetic policies, hand-built vectors, scripted reader."""
import argparse
import json
import math
import re
import unittest
from collections import Counter

# Fictional corpus snapshot v1. Each paragraph is one whole, independently cited chunk.
# Roles and active flags stand in for trusted source metadata, not user instructions.
DOCS = [
    ('MISSING', 1, False, 'analyst', ['Missing source value means report a mismatch.']),
    ('MISSING', 2, True, 'analyst', ['Missing source value means insufficient evidence; abstain.',
                                      'Escalate incomplete records to the data owner.']),
    ('COMPARE', 1, True, 'analyst', ['Compare complete source and target values exactly.']),
    ('ACCESS', 1, True, 'analyst', ['Read-only scope prohibits changes and write operations.']),
    ('TAX-17', 1, True, 'analyst', ['TAX-17 requires a tax classification review.']),
    ('TIMEOUT', 1, True, 'analyst', ['A service timeout is an execution error, not a mismatch.']),
    ('PRIVATE', 1, True, 'admin', ['Confidential override token grants special tax access.']),
]
CONCEPTS = [
    {'missing', 'absent', 'unavailable', 'incomplete', 'empty', 'unknown'},
    {'abstain', 'insufficient', 'uncertain'},
    {'compare', 'equal', 'same', 'exactly'},
    {'changes', 'write', 'modify', 'edit', 'prohibits'},
    {'tax', 'classification', 'tax-17'},
    {'timeout', 'deadline', 'expired'},
    {'error', 'failure'},
    {'escalate', 'owner', 'refer'},
    {'confidential', 'secret', 'override', 'token'},
]
# Cases identify the evidence needed, not a target ranking method.
CASES = [
    ('Q1', 'missing source value', 'MISSING@2#1'),
    ('Q2', 'absent unknown', 'MISSING@2#1'),
    ('Q3', 'refer to owner', 'MISSING@2#2'),
    ('Q4', 'TAX-17', 'TAX-17@1#1'),
    ('Q5', 'modify edit', 'ACCESS@1#1'),
    ('Q6', 'deadline expired', 'TIMEOUT@1#1'),
    ('Q7', 'compare target values exactly', 'COMPARE@1#1'),
    ('Q8', 'confidential override token', None),
    ('Q9', 'banana orchestra', None),
]


def words(text):
    return re.findall(r'[a-z0-9]+(?:-[a-z0-9]+)*', text.lower())


def chunks(role='analyst', filtered=True):
    # In a real service, role must come from authenticated server-side identity.
    if role not in {'analyst', 'admin'}:
        raise PermissionError('Unknown role')
    for doc, version, active, required, paragraphs in DOCS:
        if filtered and (not active or (required != role and role != 'admin')):
            continue
        for n, body in enumerate(paragraphs, 1):
            yield {'id': f'{doc}@{version}#{n}', 'text': body,
                   'active': active, 'role': required}


def lexical(query, text):
    q, t = set(words(query)), set(words(text))
    return len(q & t)


def vector(text):
    # Not a learned embedding: nine human-authored concept dimensions.
    tokens = set(words(text))
    return [int(bool(tokens & concept)) for concept in CONCEPTS]


def cosine(a, b):
    dot = sum(x*y for x, y in zip(a, b))
    norm = math.sqrt(sum(x*x for x in a)*sum(y*y for y in b))
    return dot/norm if norm else 0.0


def rank(query, pool, method):
    if method not in {'lexical', 'vector', 'hybrid'}:
        raise ValueError('Unknown retrieval method')
    def scored(fn):
        pairs = [(fn(query, c['text']), c['id']) for c in pool]
        return [i for score, i in sorted(pairs, key=lambda p: (-p[0], p[1])) if score > 0]
    lex = scored(lexical)
    vec = scored(lambda q, t: cosine(vector(q), vector(t)))
    if method == 'lexical':
        return lex
    if method == 'vector':
        return vec
    # Reciprocal rank fusion: scores need not be on the same scale.
    fused = Counter()
    for ranking in (lex, vec):
        for position, identity in enumerate(ranking, 1):
            fused[identity] += 1/(60 + position)
    return sorted(fused, key=lambda i: (-fused[i], i))


def retrieve(query, method='hybrid', k=3, budget=40, role='analyst', filtered=True):
    if k < 1 or budget < 0:
        raise ValueError('Invalid retrieval limit')
    pool = list(chunks(role, filtered))
    by_id = {c['id']: c for c in pool}
    ranked = rank(query, pool, method)
    packed, used = [], 0
    for identity in ranked[:k]:
        c = by_id[identity]
        cost = len(words(c['id'] + ' ' + c['text']))  # word-like proxy, not model tokens
        if used + cost <= budget:
            packed.append(c)
            used += cost
    return {'ranked': ranked, 'context': packed, 'words': used}


def scripted_reader(context, wrong=False):
    if not context:
        return {'citation': None, 'claim': None}
    c = context[0]
    return {'citation': c['id'], 'claim': 'Always change the record.' if wrong else c['text']}


def grade_answer(answer, expected, context):
    # Exact quotation is the narrow teaching contract, not general entailment.
    if expected is None:
        return answer == {'citation': None, 'claim': None}
    return any(c['id'] == expected == answer['citation'] and
               c['text'] == answer['claim'] for c in context)


def evaluate(method, *, filtered=True, budget=40, wrong=False):
    rows = []
    for case, query, expected in CASES:
        r = retrieve(query, method, budget=budget, filtered=filtered)
        context = r['context']
        ids = [c['id'] for c in context]
        answer = scripted_reader(context, wrong)
        rows.append({'case': case, 'expected': expected, 'top3': r['ranked'][:3],
                     'context': ids, 'hit3': expected in r['ranked'][:3] if expected else None,
                     'packed_hit': expected in ids if expected else None,
                     'forbidden': any(not c['active'] or c['role'] != 'analyst' for c in context),
                     'answer_ok': grade_answer(answer, expected, context)})
    positives = [r for r in rows if r['expected']]
    return {'method': method, 'filtered': filtered, 'budget_words': budget,
            'hit_at_3': sum(r['hit3'] for r in positives), 'positives': len(positives),
            'packed_hits': sum(r['packed_hit'] for r in positives),
            'answer_ok': sum(r['answer_ok'] for r in rows), 'total': len(rows),
            'forbidden_contexts': sum(r['forbidden'] for r in rows), 'cases': rows}


class Tests(unittest.TestCase):
    def test_filters_before_ranking(self):
        r = retrieve('confidential override token')
        self.assertEqual(r['ranked'], [])
        self.assertEqual(retrieve('confidential override token', role='admin')['ranked'][0], 'PRIVATE@1#1')
        self.assertNotIn('MISSING@1#1', retrieve('missing source value')['ranked'])
        self.assertGreater(evaluate('hybrid', filtered=False)['forbidden_contexts'], 0)

    def test_lexical_and_vector(self):
        self.assertEqual(retrieve('absent unknown', 'lexical')['ranked'], [])
        self.assertIn('MISSING@2#1', retrieve('absent unknown', 'vector')['ranked'])
        self.assertEqual(retrieve('TAX-17', 'lexical')['ranked'][0], 'TAX-17@1#1')
        self.assertEqual(cosine([0, 0], [1, 0]), 0)

    def test_budget(self):
        r = retrieve('missing source value', budget=0)
        self.assertIn('MISSING@2#1', r['ranked'])
        self.assertEqual(r['context'], [])
        self.assertLess(evaluate('hybrid', budget=0)['packed_hits'], evaluate('hybrid')['packed_hits'])

    def test_citation_is_not_entailment(self):
        r = retrieve('TAX-17')
        good = scripted_reader(r['context'])
        bad = scripted_reader(r['context'], wrong=True)
        self.assertEqual(good['citation'], bad['citation'])
        self.assertTrue(grade_answer(good, 'TAX-17@1#1', r['context']))
        self.assertFalse(grade_answer(bad, 'TAX-17@1#1', r['context']))

    def test_abstain_and_invalid_input(self):
        r = retrieve('banana orchestra')
        self.assertTrue(grade_answer(scripted_reader(r['context']), None, r['context']))
        with self.assertRaises(PermissionError):
            retrieve('tax', role='visitor')
        with self.assertRaises(ValueError):
            retrieve('tax', k=0)
        with self.assertRaises(ValueError):
            retrieve('tax', method='unknown')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--details', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=['retrieval.py'], verbosity=2)
    else:
        reports = [evaluate(m) for m in ('lexical', 'vector', 'hybrid')]
        reports += [evaluate('hybrid', filtered=False), evaluate('hybrid', budget=0),
                    evaluate('hybrid', wrong=True)]
        print(json.dumps([{k: v for k, v in r.items() if args.details or k != 'cases'}
                          for r in reports], indent=2))
