"""Optional module 01: train and inspect a tiny causal decoder on synthetic tokens."""
import argparse
import itertools
import json
import unittest

import torch
from torch import nn

BOS, UNKNOWN, MATCH, MISMATCH, INSUFFICIENT, EOS = range(4, 10)
VOCAB = ["0", "1", "2", "3", "BOS", "UNKNOWN", "MATCH", "MISMATCH", "INSUFFICIENT", "EOS"]
HELD_OUT = ((3, 3), (2, 3))
TRAIN = tuple(p for p in itertools.product(range(4), repeat=2) if p not in HELD_OUT)


def expected(source, target):
    return INSUFFICIENT if target == UNKNOWN else MATCH if source == target else MISMATCH


class Decoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.token = nn.Embedding(len(VOCAB), 16)
        self.position = nn.Embedding(5, 16)
        self.attention = nn.MultiheadAttention(16, 2, batch_first=True)
        self.norm = nn.LayerNorm(16)
        self.ff = nn.Sequential(nn.Linear(16, 32), nn.GELU(), nn.Linear(32, 16))
        self.output = nn.Linear(16, len(VOCAB))

    def forward(self, ids):
        n = ids.shape[1]
        x = self.token(ids) + self.position(torch.arange(n))
        mask = torch.ones(n, n, dtype=torch.bool).triu(1)
        attended, _ = self.attention(x, x, x, attn_mask=mask, need_weights=False)
        x = self.norm(x + attended)
        return self.output(x + self.ff(x))


def new_model():
    torch.manual_seed(42)
    return Decoder()


def training_targets(rows, *, completion_only=False):
    """Shift targets; optionally exclude the two evidence tokens from direct loss."""
    targets = rows[:, 1:].clone()
    if completion_only:
        targets[:, :2] = -100
    return targets


def fit(model, *, completion_only=False, training_pairs=TRAIN):
    model.train()
    rows = torch.tensor([[BOS, s, t, expected(s, t), EOS] for s, t in training_pairs])
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.01)
    loss_fn = nn.CrossEntropyLoss(ignore_index=-100)
    targets = training_targets(rows, completion_only=completion_only)
    losses = []
    for _ in range(160):
        logits = model(rows[:, :-1])
        loss = loss_fn(logits.reshape(-1, len(VOCAB)), targets.reshape(-1))
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        losses.append(float(loss.detach()))
    return losses[0], losses[-1]


@torch.inference_mode()
def generate(model, source, target):
    model.eval()
    ids = [BOS, source, target]
    first_scores = model(torch.tensor([ids]))[0, -1]
    first = int(first_scores.argmax())
    ids.append(first)
    second = int(model(torch.tensor([ids]))[0, -1].argmax())
    return [first, second], float(first_scores.softmax(-1)[first])


def accepted(tokens, source, target):
    return tokens == [expected(source, target), EOS]


def inspect(model, pairs):
    rows = []
    for s, t in pairs:
        tokens, probability = generate(model, s, t)
        rows.append({"input": [VOCAB[s], VOCAB[t]], "generated": [VOCAB[i] for i in tokens],
                     "expected": VOCAB[expected(s, t)], "accepted": accepted(tokens, s, t),
                     "first_token_probability": round(probability, 4)})
    return rows


def experiment():
    model = new_model()
    before = sum(r["accepted"] for r in inspect(model, TRAIN))
    initial, final = fit(model)
    return {"kind": "trained-tiny-decoder-synthetic-data-not-LLM-benchmark",
            "torch": torch.__version__, "parameters": sum(p.numel() for p in model.parameters()),
            "train_rows": len(TRAIN), "train_accepted_before": before,
            "train_accepted_after": sum(r["accepted"] for r in inspect(model, TRAIN)),
            "loss_first": round(initial, 4), "loss_last": round(final, 4),
            "held_out": inspect(model, HELD_OUT),
            "missing_target": inspect(model, [(s, UNKNOWN) for s in range(4)])}


class Tests(unittest.TestCase):
    def test_causal_mask(self):
        model = new_model().eval()
        with torch.inference_mode():
            a = model(torch.tensor([[BOS, 0, 1, MATCH]]))[0, :3]
            b = model(torch.tensor([[BOS, 0, 1, MISMATCH]]))[0, :3]
        torch.testing.assert_close(a, b, rtol=0, atol=1e-6)

    def test_split(self):
        self.assertEqual(len(TRAIN), 14)
        self.assertFalse(set(TRAIN) & set(HELD_OUT))
        self.assertTrue(all(UNKNOWN not in p for p in TRAIN))

    def test_training(self):
        model = new_model()
        initial, final = fit(model)
        self.assertLess(final, initial)
        self.assertEqual(sum(r["accepted"] for r in inspect(model, TRAIN)), 14)

    def test_completion_targets_and_gradient(self):
        rows = torch.tensor([[BOS, 0, 1, MISMATCH, EOS]])
        full = training_targets(rows)
        masked = training_targets(rows, completion_only=True)
        self.assertEqual(full.tolist(), [[0, 1, MISMATCH, EOS]])
        self.assertEqual(masked.tolist(), [[-100, -100, MISMATCH, EOS]])
        self.assertEqual(rows.tolist(), [[BOS, 0, 1, MISMATCH, EOS]])
        logits = torch.zeros(4, len(VOCAB), requires_grad=True)
        loss = nn.CrossEntropyLoss(ignore_index=-100)(logits, masked.flatten())
        loss.backward()
        self.assertEqual(torch.count_nonzero(logits.grad[:2]).item(), 0)
        self.assertEqual(torch.count_nonzero(logits.grad[2:]).item(), 2 * len(VOCAB))

    def test_gate(self):
        self.assertTrue(accepted([INSUFFICIENT, EOS], 0, UNKNOWN))
        self.assertFalse(accepted([MISMATCH, EOS], 0, UNKNOWN))
        self.assertFalse(accepted([MATCH, MATCH], 0, 0))


if __name__ == "__main__":
    torch.set_num_threads(1)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__])
    else:
        print(json.dumps(experiment(), indent=2))
