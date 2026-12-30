"""Check the installed collection, invocation policy and optional upstream records."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def markdown_text(path):
    """Exclude fenced examples from both link and heading discovery."""
    lines = []
    fence = None
    for line in path.read_text().splitlines():
        if fence:
            marker = line.strip()
            if marker.startswith(fence) and not marker.strip(fence[0]):
                fence = None
        elif match := re.match(r" {0,3}(`{3,}|~{3,})", line):
            fence = match[1]
        else:
            lines.append(line)
    return "\n".join(lines)


def heading_ids(text):
    """Generate anchors for the collection's # headings, including repeated titles."""
    anchors = set()
    for title in re.findall(r"^ {0,3}#{1,6}[ \t]+(.+)$", text, re.M):
        title = re.sub(r"\s+#+\s*$", "", title).strip().lower()
        base = re.sub(r"[^\w -]", "", title).replace(" ", "-")
        anchor = base
        number = 1
        while anchor in anchors:
            anchor = f"{base}-{number}"
            number += 1
        anchors.add(anchor)
    return anchors


def direct_links(skills, path, body):
    """Resolve local links in one Markdown body without following them."""
    for link in re.findall(r"\[[^]]*\]\(([^)]+)\)", body):
        url = urlsplit(link)
        if url.scheme or url.netloc:
            continue
        relative = Path(unquote(url.path))
        target = (path.parent / relative).resolve() if url.path else path
        require(not relative.is_absolute() and target.is_relative_to(skills) and target.is_file(),
                f"{path}: missing or outside collection: {link}")
        yield link, target, unquote(url.fragment)


def resources(skills, entries):
    """Follow relative Markdown links from all entries, including sibling references."""
    headings = {}
    sections = []
    pending = list(entries)
    while pending:
        path = pending.pop()
        if path in headings:
            continue
        body = markdown_text(path)
        headings[path] = heading_ids(body)
        for link, target, fragment in direct_links(skills, path, body):
            if target.suffix == ".md":
                pending.append(target)
                if fragment:
                    sections.append((path, link, target, fragment))
    for path, link, target, fragment in sections:
        require(fragment in headings[target], f"{path}: missing Markdown heading: {link}")
    return set(headings)


def validate_entry(folder, *, claude):
    import yaml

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
        require(meta.get("disable-model-invocation") is True,
                f"{folder}: Claude invocation mismatch")
    else:
        require(set(meta) == {"name", "description"}, f"{folder}: unexpected frontmatter")
        ui = yaml.safe_load((folder / "agents/openai.yaml").read_text())
        require(25 <= len(ui["interface"]["short_description"]) <= 64,
                f"{folder}: invalid short description")
        require(ui.get("policy", {}).get("allow_implicit_invocation") is False,
                f"{folder}: Codex invocation mismatch")
    require((folder / "THIRD_PARTY_NOTICES.md").is_file(), f"{folder}: missing notices")


def validate_collection(skills, names, *, claude=False):
    require(not skills.is_symlink() and not any(p.is_symlink() for p in skills.rglob("*")),
            f"{skills}: symlinks are not supported")
    skills = skills.resolve()
    require(names and set(names) == {p.name for p in skills.iterdir() if p.is_dir()},
            "Skill folders differ from manifest")
    entries = {skills / name / "SKILL.md" for name in names}
    require(entries == set(skills.rglob("SKILL.md")), "Missing or unexpected Skill entry")
    for name in names:
        validate_entry(skills / name, claude=claude)
    docs = resources(skills, entries)
    notices = {skills / name / "THIRD_PARTY_NOTICES.md" for name in names}
    orphaned = set(skills.rglob("*.md")) - docs - notices
    require(not orphaned, f"Unreachable references: {orphaned}")
    return docs - notices


def check_sources(root, paths):
    records = root / "provenance"
    sources = json.loads((records / "sources.lock.json").read_text())
    methods = json.loads((records / "method-map.json").read_text())
    notices = {p.parent.name: p.read_text() for p in (root / "skills").glob("*/THIRD_PARTY_NOTICES.md")}
    used, mapped = set(), set()
    for key, pin in sources.items():
        require(re.fullmatch("[0-9a-f]{40}", pin["commit"])
                and re.fullmatch("[0-9a-f]{64}", pin["sha256"])
                and pin["scope"] in {"full-text", "selected-lines"}, f"Invalid pin: {key}")
    for method in methods:
        sources_used = method["sources"]
        origin = method.get("origin", "upstream")
        require(method["destinations"] and method["decision"].strip()
                and isinstance(sources_used, list)
                and ((origin == "local" and not sources_used)
                     or (origin == "upstream" and sources_used)),
                "Incomplete method mapping")
        for path in method["destinations"]:
            require(path in paths, f"Unknown destination: {path}")
            mapped.add(path)
            for key in sources_used:
                require(key in sources, f"Unknown source: {key}")
                used.add(key)
                repo, file = key.split(":", 1)
                url = f"https://github.com/{repo}/blob/{sources[key]['commit']}/{file}"
                owner = Path(path).parts[1]
                require(url in notices[owner], f"{path}: missing attribution for {key}")
    require(used == set(sources), f"Unused sources: {set(sources) - used}")
    require(mapped == paths, f"Unmapped instructions: {paths - mapped}")
    return len(sources)


def validate(root, *, full=False):
    root = root.resolve()
    modes = json.loads((root / "manifest.json").read_text())["skills"]
    require(all(mode == "explicit" for mode in modes.values()), "All entries must be explicit")
    docs = validate_collection(root / "skills", modes)
    result = {"skills": len(modes), "explicit": len(modes), "references": len(docs) - len(modes)}
    if full:
        result["sources"] = check_sources(root, {p.relative_to(root).as_posix() for p in docs})
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="Also verify source mappings and notices")
    args = parser.parse_args()
    print(json.dumps(validate(ROOT, full=args.full)))
