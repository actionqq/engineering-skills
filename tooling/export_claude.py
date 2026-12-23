"""Export standalone Claude Code folders without modifying the source or installing."""
import argparse
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def export(root, destination):
    skills = root / "skills"
    if destination.resolve().is_relative_to(skills.resolve()):
        raise ValueError("Choose a destination outside skills/")
    modes = json.loads((root / "manifest.json").read_text())["skills"]
    destination.mkdir(parents=True, exist_ok=False)
    for name, mode in modes.items():
        target = destination / name
        shutil.copytree(skills / name, target)
        (target / "agents/openai.yaml").unlink()
        (target / "agents").rmdir()
        if mode == "explicit":
            entry = target / "SKILL.md"
            front, body = entry.read_text().split("\n---\n", 1)
            entry.write_text(front + "\ndisable-model-invocation: true\n---\n" + body)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="New directory for the exported skills")
    export(ROOT, parser.parse_args().destination)
