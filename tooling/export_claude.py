"""Export the full Claude Code collection without modifying the source or installing."""
import argparse
import json
import shutil
import tempfile
from pathlib import Path

if __package__:
    from .validate import ROOT, validate, validate_collection
else:
    from validate import ROOT, validate, validate_collection


def export(root, destination):
    if destination.resolve().is_relative_to((root / "skills").resolve()):
        raise ValueError("Choose a destination outside skills/")
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    validate(root, full=True)
    modes = json.loads((root / "manifest.json").read_text())["skills"]
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        staged = Path(tmp).resolve() / "skills"
        for name in modes:
            target = staged / name
            shutil.copytree(root / "skills" / name, target)
            (target / "agents/openai.yaml").unlink()
            if not any((target / "agents").iterdir()):
                (target / "agents").rmdir()
            entry = target / "SKILL.md"
            front, body = entry.read_text().split("\n---\n", 1)
            entry.write_text(front + "\ndisable-model-invocation: true\n---\n" + body)
        validate_collection(staged, modes, claude=True)
        staged.rename(destination)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="New directory for the exported skills")
    args = parser.parse_args()
    try:
        export(ROOT, args.destination)
    except ModuleNotFoundError as exc:
        if exc.name != "yaml":
            raise
        parser.error("Export requires PyYAML. From the repository root run "
                     "python3 -m pip install -r tooling/requirements.txt "
                     "in the same virtual environment.")
