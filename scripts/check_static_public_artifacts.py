#!/usr/bin/env python3
"""Compare source-published agent downloads with a freshly generated site."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import zipfile


def compare(source: Path, site: Path) -> list[str]:
    errors = []
    for relative in ("assets/decision-evidence.json", "assets/downloads/prototype-review.zip"):
        old, new = source / relative, site / relative
        if not old.is_file() or not new.is_file() or old.read_bytes() != new.read_bytes():
            errors.append(f"{relative} is missing or differs from the fresh build")
    old = source / "assets/downloads/decision-library.zip"
    new = site / "assets/downloads/decision-library.zip"
    try:
        with zipfile.ZipFile(old) as a, zipfile.ZipFile(new) as b:
            names_a, names_b = a.namelist(), b.namelist()
            if len(names_a) != len(set(names_a)) or len(names_b) != len(set(names_b)):
                errors.append("Decision Desk archive contains duplicate paths")
            elif set(names_a) != set(names_b) or "SNAPSHOT.json" not in names_a:
                errors.append("Decision Desk archive entries differ")
            else:
                snapshot_a = json.loads(a.read("SNAPSHOT.json"))
                snapshot_b = json.loads(b.read("SNAPSHOT.json"))
                revision = snapshot_a.pop("revision", None)
                snapshot_b.pop("revision", None)
                if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40}", revision):
                    errors.append("Decision Desk source revision is invalid")
                if snapshot_a != snapshot_b:
                    errors.append("Decision Desk snapshot metadata differs")
                changed = [name for name in names_a if name != "SNAPSHOT.json" and a.read(name) != b.read(name)]
                if changed:
                    errors.append("Decision Desk archive contents differ: " + ", ".join(changed[:8]))
    except (OSError, KeyError, ValueError, zipfile.BadZipFile) as exc:
        errors.append(f"Decision Desk archives cannot be compared: {exc}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path, default=Path("."))
    parser.add_argument("--site-dir", type=Path, default=Path("_site"))
    args = parser.parse_args()
    errors = compare(args.source_dir, args.site_dir)
    for error in errors:
        print("ERROR", error)
    if errors:
        print("Refresh with python3 scripts/refresh_static_public_artifacts.py.")
        return 1
    print("Source-published corpus and downloads match the fresh build.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
