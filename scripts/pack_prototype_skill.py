"""Package the exact project reviewer, without local tests, projects or caches."""
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path("agent-skills/skills/prototype-review")
FILES = (
    "SKILL.md", "agents/openai.yaml",
    "references/boards.json", "references/method.md", "references/electronics.md",
    "references/product.md", "references/safety.md", "references/templates.md",
    "references/examples.md", "references/firmware.md", "references/trace.json",
    "references/interfaces.md", "references/harness.json", "scripts/harness.mjs",
    "scripts/brief.mjs", "scripts/pins.mjs", "scripts/trace.mjs",
    "scripts/review.mjs", "scripts/run.mjs",
)


def package(output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    content = {}
    for name in FILES:
        source = ROOT / SKILL / name
        if not source.is_file() or source.resolve() != source:
            raise ValueError(f"Expected an ordinary skill file: {name}")
        content[name] = source.read_bytes()
    content["LICENSE"] = (ROOT / "LICENSE").read_bytes()
    # Normalise timestamps and permissions so downloaded and tested bytes can be compared.
    with ZipFile(output / "prototype-review.zip", "w") as archive:
        for name, data in content.items():
            info = ZipInfo("prototype-review/" + name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    print(f"Packaged {len(content)} files in prototype-review.zip")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    package(parser.parse_args().destination)
