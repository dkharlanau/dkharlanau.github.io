#!/usr/bin/env python3
"""Count exact tokens in the documentation study's generated representations.

Run the Node benchmark first. This script sends no text to a model or service.
tiktoken may download its public vocabulary files on its first use.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "datasets/documentation-research/v1"
ENCODINGS = ("cl100k_base", "o200k_base")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def measure() -> dict:
    try:
        import tiktoken
    except ImportError as exc:
        raise SystemExit(
            "Install the optional tokenizer: python -m pip install -r "
            "scripts/requirements-documentation-research.txt"
        ) from exc

    representations = DATA / "representations"
    required = [representations / name for name in ("full.md", "concise.md", "contracts.json")]
    if any(not path.is_file() for path in required):
        raise SystemExit("First run: node scripts/benchmark_documentation.mjs")

    paths = sorted(path for path in representations.rglob("*")
                   if path.is_file() and path.suffix in {".md", ".json"})
    encoders = {name: tiktoken.get_encoding(name) for name in ENCODINGS}
    rows = []
    for path in paths:
        raw = path.read_bytes()
        text = raw.decode("utf-8")
        rows.append({
            "path": path.relative_to(ROOT).as_posix(),
            "sha256": sha256(raw),
            "utf8_bytes": len(raw),
            "tokens": {name: len(encoder.encode_ordinary(text))
                       for name, encoder in encoders.items()},
        })

    core_paths = [DATA / "corpus.json", ROOT / "assets/js/documentation-research-core.mjs",
                  ROOT / "scripts/benchmark_documentation.mjs", Path(__file__).resolve()]
    return {
        "schema": "documentation-research-token-counts/1",
        "dataset_version": "1",
        "tokenizer": {"package": "tiktoken", "version": importlib.metadata.version("tiktoken"),
                      "encodings": list(ENCODINGS)},
        "method": "Exact encode_ordinary count of each UTF-8 file, including whitespace and headings. No chat wrapper, retrieval prompt, tool schema or output tokens are counted.",
        "evidence_boundary": "Representation size only. No language model, RAG baseline, human comprehension, latency or financial cost was evaluated.",
        "sources": {p.relative_to(ROOT).as_posix(): sha256(p.read_bytes()) for p in core_paths},
        "files": rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the committed result without writing.")
    args = parser.parse_args()
    result = measure()
    output = DATA / "token-results.json"
    serialized = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if not output.is_file() or output.read_text(encoding="utf-8") != serialized:
            print("Documentation token counts are missing or stale.", file=sys.stderr)
            return 1
        print(f"Exact token counts match for {len(result['files'])} files and both encodings.")
    else:
        output.write_text(serialized, encoding="utf-8")
        print(f"Wrote {output.relative_to(ROOT)}: {len(result['files'])} files, two encodings.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
