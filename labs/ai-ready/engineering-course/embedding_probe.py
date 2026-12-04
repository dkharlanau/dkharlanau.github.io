"""Pinned CPU embedding experiment; self-tests use tensors, not model weights."""
import argparse
import hashlib
import json
import unittest
from pathlib import Path

import torch

MODEL = 'sentence-transformers/all-MiniLM-L6-v2'
REVISION = '8b3219a92973c328a8e22fadcfa821b5dc75636a'
WEIGHT_SHA = '53aa51172d142c89d9012cce15ae4d6cc0ca6895895114379cacb4fab128d9db'
QUERIES = (
    ('P1', 'An upstream attribute is not available. May we decide?', ('MISSING@2#1',)),
    ('P2', 'Who should receive a record with gaps?', ('MISSING@2#2',)),
    ('P3', 'May the assistant alter a customer?', ('ACCESS@1#1',)),
    ('P4', 'The remote service did not respond in time.', ('TIMEOUT@1#1',)),
    ('P5', 'TAX-17 and permission to modify a record', ('TAX-17@1#1', 'ACCESS@1#1')),
    ('P6', 'An unavailable attribute and who handles the record', ('MISSING@2#1', 'MISSING@2#2')),
    ('N1', 'A recipe for chocolate cake', ()),
    ('N2', 'Confidential override token', ()),
)


def pool_tokens(hidden, mask):
    if hidden.ndim != 3 or mask.shape != hidden.shape[:2]:
        raise ValueError('Invalid token tensor shape')
    if not torch.isfinite(hidden).all() or not ((mask == 0) | (mask == 1)).all():
        raise ValueError('Invalid hidden state or mask')
    weights = mask.unsqueeze(-1).to(hidden.dtype)
    count = weights.sum(1)
    if (count == 0).any():
        raise ValueError('No unmasked tokens')
    mean = (hidden * weights).sum(1) / count
    norms = torch.linalg.vector_norm(mean, dim=1, keepdim=True)
    if (norms <= 0).any() or not torch.isfinite(norms).all():
        raise ValueError('Invalid embedding norm')
    return mean / norms


def dense_rank(query, matrix, ids):
    if matrix.ndim != 2 or query.ndim != 1 or matrix.shape != (len(ids), len(query)):
        raise ValueError('Mismatched embedding index')
    if len(set(ids)) != len(ids) or not torch.isfinite(matrix).all() or not torch.isfinite(query).all():
        raise ValueError('Invalid index')
    # Inputs are unit vectors; dot product equals cosine similarity.
    return sorted(zip(ids, (matrix @ query).tolist()), key=lambda x: (-x[1], x[0]))


def encode(model, tokenizer, texts):
    batch = tokenizer(texts, padding=True, truncation=False, return_tensors='pt')
    if batch['input_ids'].shape[1] > 256:
        raise ValueError('Input exceeds the lab token limit; split it explicitly')
    with torch.inference_mode():
        hidden = model(**batch).last_hidden_state
        return pool_tokens(hidden, batch['attention_mask'])


def run():
    from huggingface_hub import hf_hub_download
    from transformers import AutoModel, AutoTokenizer
    from retrieval import chunks, rank
    from evidence_coverage import coverage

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
    ids = [c['id'] for c in docs]
    if any(not c['active'] or c['role'] != 'analyst' for c in docs):
        raise ValueError('Forbidden evidence before encoding')
    matrix = encode(model, tokenizer, [c['text'] for c in docs])
    rows = []
    for case, query, required in QUERIES:
        dense = dense_rank(encode(model, tokenizer, [query])[0], matrix, ids)
        rankings = {'lexical': rank(query, docs, 'lexical'),
                    'dense': [identity for identity, _ in dense]}
        rows.append({'case': case, 'query': query, 'required': required,
                     'dense_scores': dense, 'rankings': rankings,
                     'coverage': {method: {str(k): coverage(required, order[:k])
                                           for k in (1, 3)}
                                  for method, order in rankings.items()} if required else None})
    return {'model': MODEL, 'revision': REVISION, 'weight_sha256': digest,
            'dimension': matrix.shape[1], 'eligible_ids': ids, 'cases': rows,
            'note': 'Public diagnostic queries; ranking only, not authorization or answer accuracy.'}


class Tests(unittest.TestCase):
    def test_masked_padding_is_invariant(self):
        h = torch.tensor([[[3., 0.], [0., 4.], [999., -999.]]])
        a = pool_tokens(h, torch.tensor([[1, 1, 0]]))
        b = pool_tokens(h[:, :2], torch.tensor([[1, 1]]))
        torch.testing.assert_close(a, b)
        torch.testing.assert_close(a, torch.tensor([[0.6, 0.8]]))

    def test_invalid_pool_rejected(self):
        for h, m in [(torch.zeros(1, 2, 2), torch.ones(1, 2)),
                     (torch.ones(1, 2, 2), torch.zeros(1, 2)),
                     (torch.ones(1, 2, 2), torch.tensor([[1, 2]])),
                     (torch.ones(1, 2, 2), torch.ones(1, 3))]:
            with self.subTest(mask=m), self.assertRaises(ValueError):
                pool_tokens(h, m)

    def test_rank_tie_and_negative(self):
        q = torch.tensor([1., 0.])
        m = torch.tensor([[1., 0.], [-1., 0.], [1., 0.]])
        self.assertEqual(dense_rank(q, m, ['b', 'c', 'a']),
                         [('a', 1.), ('b', 1.), ('c', -1.)])
        with self.assertRaises(ValueError):
            dense_rank(q, m, ['a', 'b', 'a'])
        with self.assertRaises(ValueError):
            dense_rank(q, m, ['a'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=['embedding_probe.py'], verbosity=2)
    else:
        print(json.dumps(run(), indent=2, allow_nan=False))
