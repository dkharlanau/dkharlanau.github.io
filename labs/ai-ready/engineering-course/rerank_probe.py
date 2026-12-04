"""Fixed-candidate cross-encoder diagnostic; self-tests use scripted scores."""
import argparse
import hashlib
import json
import math
import unittest
from pathlib import Path

MODEL = 'cross-encoder/ms-marco-MiniLM-L6-v2'
REVISION = 'fbf9045f293a58fa68636213c5e0cb8a2de5d45e'
WEIGHT_SHA = '821d1aa69520101d6e0737f78a042ae25b19e5cb9160701909d10434f4aeb0ae'


def compare(order, required, docs, score, depth=3, output=2):
    if depth < 1 or not 1 <= output <= depth:
        raise ValueError('Invalid depths')
    if len(order) != len(set(order)) or set(order) != set(docs):
        raise ValueError('Ranking must cover the exact eligible corpus')
    if not set(required) <= set(docs) or len(required) != len(set(required)):
        raise ValueError('Invalid reference IDs')
    candidates = order[:depth]
    values = list(score([docs[i] for i in candidates]))
    if len(values) != len(candidates) or not all(math.isfinite(v) for v in values):
        raise ValueError('Invalid pair scores')
    reranked = sorted(zip(candidates, values), key=lambda p: (-p[1], p[0]))
    after = [i for i, _ in reranked]

    def complete(ids):
        return set(required) <= set(ids) if required else None

    return {'candidates': candidates, 'pair_logits': reranked, 'pairs': len(values),
            'before': order[:output], 'after': after[:output],
            'candidate_complete': complete(candidates),
            'before_complete': complete(order[:output]),
            'after_complete': complete(after[:output])}


def run(report):
    import torch
    from huggingface_hub import hf_hub_download
    from transformers import AutoModelForSequenceClassification, AutoTokenizer
    from embedding_probe import MODEL as ENCODER, REVISION as ENC_REV, WEIGHT_SHA as ENC_SHA, QUERIES
    from retrieval import chunks

    docs = {c['id']: c['text'] for c in chunks('analyst') if c['active'] and c['role'] == 'analyst'}
    if (report['model'], report['revision'], report['weight_sha256']) != (ENCODER, ENC_REV, ENC_SHA):
        raise ValueError('Unexpected encoder receipt identity')
    if sorted(report['eligible_ids']) != sorted(docs):
        raise ValueError('Unexpected eligible corpus')
    if [(r['case'], r['query'], tuple(r['required'])) for r in report['cases']] != list(QUERIES):
        raise ValueError('Unexpected diagnostic cases')
    torch.set_num_threads(1)
    weight = Path(hf_hub_download(MODEL, 'model.safetensors', revision=REVISION, token=False))
    with weight.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    if digest != WEIGHT_SHA:
        raise ValueError('Unexpected weight digest')
    tokenizer = AutoTokenizer.from_pretrained(MODEL, revision=REVISION, token=False, trust_remote_code=False)
    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL, revision=REVISION, token=False, trust_remote_code=False, use_safetensors=True).eval()
    rows = []
    for row in report['cases']:
        def score(passages):
            batch = tokenizer([row['query']] * len(passages), passages, padding=True,
                              truncation=False, return_tensors='pt')
            if batch['input_ids'].shape[1] > 256:
                raise ValueError('Pair exceeds explicit token limit')
            with torch.inference_mode():
                logits = model(**batch).logits
            if logits.shape != (len(passages), 1):
                raise ValueError('Expected one logit per pair')
            return logits[:, 0].tolist()

        order = row['rankings']['dense']
        result = compare(order, row['required'], docs, score)
        rows.append({'case': row['case'], 'required': row['required'], **result})
    positives = [r for r in rows if r['required']]
    return {'model': MODEL, 'revision': REVISION, 'weight_sha256': digest,
            'candidate_depth': 3, 'output_depth': 2, 'positives': len(positives),
            'complete_counts': {key: sum(r[key] for r in positives) for key in
                                ('candidate_complete', 'before_complete', 'after_complete')},
            'pair_count': sum(r['pairs'] for r in rows), 'cases': rows,
            'note': 'Public synthetic diagnostic; logits are not probabilities or authorization.'}


class Tests(unittest.TestCase):
    docs = {'a': 'first', 'b': 'second', 'c': 'third', 'd': 'outside'}
    order = ['a', 'b', 'c', 'd']

    def test_same_candidates_gain_and_ceiling(self):
        r = compare(self.order, ['b', 'c'], self.docs, lambda p: [0, 2, 1])
        self.assertEqual(r['after'], ['b', 'c'])
        self.assertFalse(r['before_complete'])
        self.assertTrue(r['after_complete'])
        r = compare(self.order, ['d'], self.docs, lambda p: [0, 2, 1])
        self.assertFalse(r['candidate_complete'])
        self.assertFalse(r['after_complete'])

    def test_loss_ties_and_negative(self):
        r = compare(self.order, ['a'], self.docs, lambda p: [0, 2, 2])
        self.assertEqual(r['after'], ['b', 'c'])
        self.assertTrue(r['before_complete'])
        self.assertFalse(r['after_complete'])
        self.assertIsNone(compare(self.order, [], self.docs, lambda p: [0, 0, 0])['after_complete'])

    def test_reject_before_scoring(self):
        def forbidden(_):
            self.fail('Invalid candidate list reached scorer')
        for order in (['a', 'b', 'private', 'd'], ['a', 'a', 'c', 'd'], ['a', 'b']):
            with self.subTest(order=order), self.assertRaises(ValueError):
                compare(order, ['a'], self.docs, forbidden)
        with self.assertRaises(ValueError):
            compare(self.order, ['private'], self.docs, forbidden)

    def test_invalid_scores_and_depths(self):
        for scores in ([1], [1, 2, float('nan')], [1, 2, float('inf')]):
            with self.subTest(scores=scores), self.assertRaises(ValueError):
                compare(self.order, ['a'], self.docs, lambda p: scores)
        with self.assertRaises(ValueError):
            compare(self.order, ['a'], self.docs, lambda p: [], depth=1, output=2)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--embedding-report', type=Path)
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=['rerank_probe.py'], verbosity=2)
    elif args.embedding_report:
        print(json.dumps(run(json.loads(args.embedding_report.read_text(encoding='utf-8'))),
                         indent=2, allow_nan=False))
    else:
        parser.error('--embedding-report is required for learned inference')
