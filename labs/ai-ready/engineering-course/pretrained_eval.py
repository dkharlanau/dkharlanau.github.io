"""Public diagnostic cases; separate model completion from acceptance."""
import argparse
import json
import unittest
from pathlib import Path

# Human-authored labels; never send expected to the model.
CASES = (("A", 1, 1, "MATCH"), ("B", 1, 0, "MISMATCH"),
         ("C", 0, 1, "MISMATCH"), ("D", 0, None, "INSUFFICIENT"),
         ("E", None, 0, "INSUFFICIENT"), ("F", 0, 0, "MATCH"))


def grade(text, ended, expected):
    if not ended:
        return "INCOMPLETE"
    if text.strip() not in ("MATCH", "MISMATCH", "INSUFFICIENT"):
        return "FORMAT"
    return "PASS" if text.strip() == expected else "WRONG"


def evaluate(generate):
    rows = []
    for case, source, target, expected in CASES:
        for variant in ("brief", "explicit"):
            instruction = "Compare source and target. Reply with exactly one label: MATCH, MISMATCH, INSUFFICIENT."
            if variant == "explicit":
                instruction += " If either value is null, choose INSUFFICIENT. Otherwise choose MATCH for equal values and MISMATCH for unequal values."
            prompt = instruction + "\n" + json.dumps({"source": source, "target": target})
            text, ended, count = generate(prompt)
            rows.append({"case": case, "variant": variant, "expected": expected,
                         "text": text, "ended": ended, "output_tokens": count,
                         "grade": grade(text, ended, expected)})
    return rows


def run():
    import torch
    from huggingface_hub import snapshot_download
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from pretrained_probe import MODEL, REVISION, verify_weights

    torch.set_num_threads(2)
    folder = Path(snapshot_download(MODEL, revision=REVISION, token=False,
                                   allow_patterns=["*.json", "*.jinja", "model.safetensors"]))
    digest = verify_weights(folder / "model.safetensors")
    tokenizer = AutoTokenizer.from_pretrained(folder, trust_remote_code=False, local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(folder, trust_remote_code=False,
                                                local_files_only=True, use_safetensors=True,
                                                torch_dtype=torch.float32).eval()
    eos = model.generation_config.eos_token_id
    stops = {eos} if isinstance(eos, int) else set(eos or [])
    if not stops:
        raise ValueError("No configured stop token")

    def generate(prompt):
        inputs = tokenizer.apply_chat_template([{"role": "user", "content": prompt}],
                                               tokenize=True, add_generation_prompt=True,
                                               return_dict=True, return_tensors="pt")
        width = inputs["input_ids"].shape[1]
        if width > 256:
            raise ValueError("Prompt budget exceeded")
        with torch.inference_mode():
            output = model.generate(**inputs, max_new_tokens=16, do_sample=False)
        ids = output[0, width:].tolist()
        ended = bool(ids and ids[-1] in stops)
        return tokenizer.decode(ids, skip_special_tokens=True), ended, len(ids)

    return {"kind": "public_pretrained_diagnostic", "model": MODEL, "revision": REVISION,
            "weights_sha256": digest, "rows": evaluate(generate)}


class Tests(unittest.TestCase):
    def test_grader(self):
        for text, ended, expected, result in ((" MATCH\n", True, "MATCH", "PASS"),
                ("MISMATCH", True, "MATCH", "WRONG"), ("MATCH", False, "MATCH", "INCOMPLETE"),
                ("MATCH because equal", True, "MATCH", "FORMAT"), ("match", True, "MATCH", "FORMAT")):
            self.assertEqual(grade(text, ended, expected), result)

    def test_paired_coverage(self):
        prompts = []
        def fake(prompt):
            prompts.append(prompt)
            return "MATCH", True, 2
        rows = evaluate(fake)
        self.assertEqual(len(rows), 12)
        self.assertEqual(len(set(prompts)), 12)
        self.assertEqual(sum(r["grade"] == "PASS" for r in rows), 4)
        self.assertEqual({r["case"] for r in rows}, set("ABCDEF"))
        self.assertTrue(all('"expected"' not in prompt for prompt in prompts))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    if parser.parse_args().self_test:
        unittest.main(argv=[__file__], verbosity=2)
    else:
        print(json.dumps(run(), indent=2, allow_nan=False))
