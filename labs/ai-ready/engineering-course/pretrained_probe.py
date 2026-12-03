"""Optional fixed-step CPU inference probe; no business verdict or remote API."""
import argparse
import hashlib
import json
import platform
import sys
import time
import unittest
from pathlib import Path
from types import SimpleNamespace

MODEL = "HuggingFaceTB/SmolLM2-135M-Instruct"
REVISION = "02e84e7cc564d9c3ca090f978a4da4698ccaac29"
WEIGHTS_SHA = "5af571cbf074e6d21a03528d2330792e532ca608f24ac70a143f6b369968ab8c"
STEPS = 6
PROMPT = "Source tax class: 1. Target tax class: unknown. Explain what can be concluded."


def verify_weights(path, expected=WEIGHTS_SHA):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    if digest.hexdigest() != expected:
        raise ValueError("Unexpected model weight digest")
    return digest.hexdigest()


def decode(model, ids, cached, steps=STEPS):
    """Batch one, unpadded CPU input; deliberately continue for a fixed number of steps."""
    import torch

    if ids.ndim != 2 or ids.shape[0] != 1 or not 1 <= ids.shape[1] <= 256 or not 1 <= steps <= STEPS:
        raise ValueError("Unsupported prompt or step budget")
    prefix, past = ids, None
    rows = []
    with torch.inference_mode():
        for step in range(steps):
            current = prefix[:, -1:] if cached and step else prefix
            start = time.perf_counter()
            out = model(input_ids=current, past_key_values=past, use_cache=cached)
            logits = out.logits[:, -1, :]
            if not torch.isfinite(logits).all():
                raise ValueError("Non-finite logits")
            token = logits.argmax(dim=-1, keepdim=True)
            elapsed = time.perf_counter() - start
            if cached:
                past = out.past_key_values
                if past is None:
                    raise ValueError("Cache requested but not returned")
            prefix = torch.cat((prefix, token), dim=1)
            rows.append({"input_positions": current.shape[1], "token": token.item(),
                         "seconds": elapsed})
    return rows


def compare(prompt_length, full, cached):
    expected_full = list(range(prompt_length, prompt_length + STEPS))
    expected_cached = [prompt_length] + [1] * (STEPS - 1)
    if [r["input_positions"] for r in full] != expected_full or [r["input_positions"] for r in cached] != expected_cached:
        raise ValueError("Unexpected forward input widths")
    return {"same_token_ids": [r["token"] for r in full] == [r["token"] for r in cached],
            "full_positions": sum(expected_full), "cached_positions": sum(expected_cached)}


def run():
    import torch
    import transformers
    from huggingface_hub import snapshot_download
    from transformers import AutoModelForCausalLM, AutoTokenizer

    torch.set_num_threads(2)
    folder = Path(snapshot_download(MODEL, revision=REVISION, token=False,
                                   allow_patterns=["*.json", "*.jinja", "model.safetensors"]))
    digest = verify_weights(folder / "model.safetensors")
    tokenizer = AutoTokenizer.from_pretrained(folder, trust_remote_code=False, local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(folder, trust_remote_code=False,
                                                local_files_only=True, use_safetensors=True,
                                                torch_dtype=torch.float32).eval()
    ids = tokenizer.apply_chat_template([{"role": "user", "content": PROMPT}],
                                        tokenize=True, add_generation_prompt=True, return_tensors="pt")
    # Warm both paths; timings exclude download, tokenization and initialization.
    decode(model, ids, False, 1)
    decode(model, ids, True, 1)
    full = decode(model, ids, False)
    cached = decode(model, ids, True)
    return {"kind": "pretrained_cpu_fixed_steps", "model": MODEL, "revision": REVISION,
            "weights_sha256": digest, "python": platform.python_version(), "torch": torch.__version__,
            "transformers": transformers.__version__, "threads": torch.get_num_threads(),
            "prompt": PROMPT, "prompt_ids": ids[0].tolist(), "full": full, "cached": cached,
            "comparison": compare(ids.shape[1], full, cached),
            "full_text": tokenizer.decode([r["token"] for r in full]),
            "cached_text": tokenizer.decode([r["token"] for r in cached])}


class Tests(unittest.TestCase):
    def test_widths_and_tokens(self):
        import torch

        def fake(**kwargs):
            current = kwargs["input_ids"]
            scores = torch.tensor([[[0.0, 1.0]]]).expand(1, current.shape[1], 2)
            return SimpleNamespace(logits=scores, past_key_values=object())

        ids = torch.tensor([[0, 1, 0]])
        full, cached = decode(fake, ids, False), decode(fake, ids, True)
        self.assertEqual(compare(3, full, cached), {"same_token_ids": True, "full_positions": 33, "cached_positions": 8})
        cached[1]["input_positions"] = 4
        with self.assertRaisesRegex(ValueError, "widths"):
            compare(3, full, cached)

    def test_missing_cache_and_budget(self):
        import torch

        def fake(**kwargs):
            return SimpleNamespace(logits=torch.zeros(1, 1, 2), past_key_values=None)

        ids = torch.tensor([[0]])
        with self.assertRaisesRegex(ValueError, "Cache requested"):
            decode(fake, ids, True)
        with self.assertRaisesRegex(ValueError, "budget"):
            decode(fake, ids, False, STEPS + 1)

    def test_weight_integrity(self):
        import tempfile

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "weights"
            path.write_bytes(b"fixture")
            digest = hashlib.sha256(b"fixture").hexdigest()
            self.assertEqual(verify_weights(path, digest), digest)
            path.write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "digest"):
                verify_weights(path, digest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        print(json.dumps(run(), indent=2, allow_nan=False))
