"""Offline decoding and memory lab. No trained model or GPU is used."""
import argparse
import json
import math
import random
import unittest


# Invented scores for three candidate tokens, not observations from a model.
LABELS = ("MISMATCH", "INSUFFICIENT", "MATCH")
SCORES = {"missing": (2.0, 1.0, 0.0), "grounded": (0.0, 2.0, 1.0)}


def byte_ids(text):
    """A reversible byte-level toy, not a production tokenizer."""
    return list(text.encode("utf-8"))


def distribution(logits, temperature=1.0, top_p=1.0):
    if not logits or any(not math.isfinite(x) for x in logits):
        raise ValueError("Expected finite nonempty logits")
    if not math.isfinite(temperature) or temperature <= 0:
        raise ValueError("Temperature must be finite and positive; use greedy separately")
    if not 0 < top_p <= 1:
        raise ValueError("top_p must be in (0, 1]")
    peak = max(logits)
    weights = [math.exp((x - peak) / temperature) for x in logits]
    total = sum(weights)
    probs = [w / total for w in weights]
    if top_p == 1:
        return probs
    keep = []
    mass = 0.0
    for i in sorted(range(len(probs)), key=lambda i: (-probs[i], i)):
        keep.append(i)
        mass += probs[i]
        if mass >= top_p:
            break
    return [p / mass if i in keep else 0.0 for i, p in enumerate(probs)]


def sample_counts(probs, draws=10000, seed=42):
    rng = random.Random(seed)
    counts = [0] * len(probs)
    for i in rng.choices(range(len(probs)), weights=probs, k=draws):
        counts[i] += 1
    return counts


def kv_bytes(tokens, layers=32, kv_heads=8, head_dim=128, bytes_per_element=2, sequences=1):
    """Ideal dense KV payload; no allocator, weights, or workspace overhead."""
    sizes = (tokens, layers, kv_heads, head_dim, bytes_per_element, sequences)
    if any(type(n) is not int or n <= 0 for n in sizes):
        raise ValueError("All sizes must be positive integers")
    return 2 * math.prod(sizes)


def experiment():
    rows = []
    for context in SCORES:
        for temperature, top_p in [(1.0, 1.0), (0.25, 1.0), (1.0, 0.7)]:
            probs = distribution(SCORES[context], temperature, top_p)
            rows.append({"context": context, "temperature": temperature, "top_p": top_p,
                         "probabilities": dict(zip(LABELS, [round(p, 6) for p in probs])),
                         "counts": dict(zip(LABELS, sample_counts(probs)))})
    return {"kind": "synthetic-decoding-not-model-inference", "draws_per_row": 10000,
            "seed": 42, "rows": rows,
            "byte_examples": {text: byte_ids(text) for text in ("BP001", "BP 001", "é")},
            "ideal_kv_mib": {str(n): kv_bytes(n) / 2**20 for n in (2048, 8192)}}


class Tests(unittest.TestCase):
    def test_bytes_roundtrip(self):
        text = "BP 001 – café"
        self.assertEqual(bytes(byte_ids(text)).decode("utf-8"), text)

    def test_softmax(self):
        p = distribution([2, 1, 0])
        self.assertAlmostEqual(sum(p), 1)
        self.assertAlmostEqual(p[0], 0.6652409558)

    def test_shift_and_stability(self):
        self.assertEqual(distribution([1002, 1001, 1000]), distribution([2, 1, 0]))

    def test_cooling_wrong_choice(self):
        self.assertGreater(distribution(SCORES["missing"], .25)[0], .98)

    def test_nucleus(self):
        p = distribution([2, 1, 0], top_p=.7)
        self.assertEqual(p[2], 0)
        self.assertAlmostEqual(sum(p), 1)
        self.assertGreater(p[1], 0)

    def test_context(self):
        p = distribution(SCORES["grounded"])
        self.assertEqual(LABELS[max(range(len(p)), key=p.__getitem__)], "INSUFFICIENT")

    def test_invalid(self):
        for args in [([], 1, 1), ([float("nan")], 1, 1), ([1], 0, 1), ([1], 1, 0)]:
            with self.assertRaises(ValueError):
                distribution(*args)

    def test_sampling(self):
        p = distribution([2, 1, 0])
        counts = sample_counts(p)
        self.assertEqual(sum(counts), 10000)
        self.assertEqual(counts, sample_counts(p))
        self.assertLess(abs(counts[0] / 10000 - p[0]), .02)

    def test_cache(self):
        self.assertEqual(kv_bytes(2048), 256 * 2**20)
        self.assertEqual(kv_bytes(8192, sequences=3), 3 * 1024 * 2**20)
        with self.assertRaises(ValueError):
            kv_bytes(0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=["inference.py"])
    else:
        print(json.dumps(experiment(), indent=2, ensure_ascii=True))
