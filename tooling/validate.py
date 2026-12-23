"""Check standalone bundles, invocation policy and optional upstream records."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def resources(folder):
    """Collect local Markdown reachable from the entry via inline links."""
    seen = set()
    pending = [folder / "SKILL.md"]
    while pending:
        path = pending.pop()
        if path in seen:
            continue
        seen.add(path)
        for link in re.findall(r"\[[^]]*\]\(([^)]+)\)", path.read_text()):
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            require(target.is_relative_to(folder) and target.is_file(),
                    f"{path}: missing or outside bundle: {link}")
            if target.suffix == ".md":
                pending.append(target)
    return seen


def validate_bundle(folder, mode, *, claude=False):
    require(mode in {"explicit", "auto"}, f"{folder}: unknown mode {mode}")
    require(not any(p.is_symlink() for p in [folder, *folder.rglob("*")]),
            f"{folder}: standalone bundles cannot rely on symlinks")
    content = (folder / "SKILL.md").read_text()
    match = re.fullmatch(r"---\n(.+?)\n---\n(.+)", content, re.S)
    require(match and match[2].strip(), f"{folder}: expected frontmatter and instructions")
    meta = yaml.safe_load(match[1])
    name = folder.name
    require(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and len(name) <= 64
            and meta["name"] == name, f"{folder}: invalid name")
    desc = meta["description"]
    require(isinstance(desc, str) and desc.strip() and len(desc) <= 1024,
            f"{folder}: invalid description")
    if claude:
        require(meta.get("disable-model-invocation", False) is (mode == "explicit"),
                f"{folder}: Claude invocation mismatch")
    else:
        require(set(meta) == {"name", "description"}, f"{folder}: unexpected frontmatter")
        ui = yaml.safe_load((folder / "agents/openai.yaml").read_text())
        require(25 <= len(ui["interface"]["short_description"]) <= 64,
                f"{folder}: invalid short description")
        require(ui["policy"]["allow_implicit_invocation"] is (mode == "auto"),
                f"{folder}: Codex invocation mismatch")
    require((folder / "THIRD_PARTY_NOTICES.md").is_file(), f"{folder}: missing notices")
    docs = resources(folder)
    for ref in (folder / "references").rglob("*.md"):
        require(ref in docs, f"Unreachable reference: {ref}")
    return docs


def check_sources(root, docs):
    records = root / "provenance"
    sources = json.loads((records / "sources.lock.json").read_text())
    methods = json.loads((records / "method-map.json").read_text())
    used, mapped = set(), set()
    for key, pin in sources.items():
        require(re.fullmatch("[0-9a-f]{40}", pin["commit"])
                and re.fullmatch("[0-9a-f]{64}", pin["sha256"])
                and pin["scope"] in {"full-text", "selected-lines"}, f"Invalid pin: {key}")
    for method in methods:
        require(method["destinations"] and method["sources"] and method["decision"].strip(),
                "Incomplete method mapping")
        for path in method["destinations"]:
            require(path in docs, f"Unknown destination: {path}")
            mapped.add(path)
            notices = (root / "skills" / Path(path).parts[1] / "THIRD_PARTY_NOTICES.md").read_text()
            for key in method["sources"]:
                require(key in sources, f"Unknown source: {key}")
                used.add(key)
                repo, file = key.split(":", 1)
                url = f"https://github.com/{repo}/blob/{sources[key]['commit']}/{file}"
                require(url in notices, f"{path}: missing attribution for {key}")
    require(used == set(sources), f"Unused sources: {set(sources) - used}")
    require(mapped == docs, f"Unmapped instructions: {docs - mapped}")
    return len(sources)


def validate(root, *, full=False):
    root = root.resolve()
    modes = json.loads((root / "manifest.json").read_text())["skills"]
    skills = root / "skills"
    require(modes and set(modes) == {p.name for p in skills.iterdir() if p.is_dir()},
            "Skill folders differ from manifest")
    docs = {str(p.relative_to(root)) for name, mode in modes.items()
            for p in validate_bundle(skills / name, mode)}
    result = {"skills": len(modes), "references": len(docs) - len(modes),
              "explicit": list(modes.values()).count("explicit")}
    if full:
        result["sources"] = check_sources(root, docs)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="Also verify source mappings and notices")
    args = parser.parse_args()
    print(json.dumps(validate(ROOT, full=args.full)))
