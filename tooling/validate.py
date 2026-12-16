#!/usr/bin/env python3
"""Validate Skill structure; optionally check provenance records."""
import argparse
import html
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'\[[^\]]*\]\(([^)]+)\)')


def markdown_body(content):
    """Exclude metadata and fenced examples from resource/heading checks."""
    content = re.sub(r'\A---\n.*?\n---\n', '', content, count=1, flags=re.S)
    lines, fence = [], None
    for line in content.splitlines():
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if (marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence)
                    and not marker[2].strip()):
                fence = None
            lines.append('')
        elif marker:
            fence = marker[1]
            lines.append('')
        else:
            lines.append(line)
    return '\n'.join(lines)


def markdown_anchors(content):
    """Collect ATX/Setext heading slugs and explicit HTML anchors."""
    body = markdown_body(content)
    anchors = set()
    for tag in re.findall(r'<[^>]+>', body):
        for value in re.findall(r'\b(?:id|name)\s*=\s*[\"\']([^\"\']+)[\"\']', tag):
            anchors.add(html.unescape(value))
    used, previous = set(), ''
    for line in body.splitlines():
        heading = re.match(r'^ {0,3}#{1,6}(?:[ \t]+(.*?)|[ \t]*)$', line)
        if heading:
            title = re.sub(r'[ \t]+#+[ \t]*$', '', heading[1] or '').strip()
        elif previous.strip() and re.fullmatch(r' {0,3}(?:=+|-+)[ \t]*', line):
            title = previous.strip()
        else:
            previous = line
            continue
        title = re.sub(r'\[([^\]]*)\]\([^)]+\)', r'\1', title)
        title = html.unescape(re.sub(r'<[^>]+>', '', title)).lower()
        slug = ''.join(c for c in title if c in '-_' or
                       unicodedata.category(c)[0] not in 'PSC').replace(' ', '-')
        candidate, suffix = slug, 0
        while candidate in used:
            suffix += 1
            candidate = f'{slug}-{suffix}'
        used.add(candidate)
        anchors.add(candidate)
        previous = ''
    return anchors


def validate(root, *, full=False):
    errors = []
    def check(condition, message):
        if not condition:
            errors.append(message)
    manifest = json.loads((root / 'manifest.json').read_text())
    capability_map = manifest['capabilities']
    expected = set(capability_map)
    renamed = manifest.get('renamed_entries', {})
    check(not (set(renamed) & expected), 'Retired names remain active in manifest')
    check(set(renamed.values()) <= expected, 'Rename targets are missing from manifest')
    check(len(set(renamed.values())) == len(renamed), 'Rename targets are ambiguous')
    actual = {p.name for p in (root / 'skills').iterdir() if p.is_dir()}
    check(actual == expected, 'Skill directories differ from manifest')
    all_capabilities = {x for v in capability_map.values() for x in v}
    check(bool(expected), 'Manifest has no entrypoints')
    check(all(capability_map.values()), 'Manifest entry has no capabilities')
    check(sum(map(len, capability_map.values())) == len(all_capabilities),
          'Duplicate capability ownership in manifest')
    references = 0
    instruction_words = {}
    for name in sorted(expected):
        folder = root / 'skills' / name
        skill = folder / 'SKILL.md'
        content = skill.read_text()
        match = re.match(r'^---\n(.*?)\n---\n', content, re.S)
        check(bool(match), f'{name}: missing frontmatter')
        if not match:
            continue
        front = yaml.safe_load(match.group(1))
        check(front.get('name') == name, f'{name}: name mismatch')
        check(bool(front.get('description')), f'{name}: missing description')
        check(len(front.get('description','')) <= 1024, f'{name}: description too long')
        check(not re.search(r'[\u4e00-\u9fff]', content), f'{name}: non-English instruction')
        instruction_words[name] = len(content[match.end():].split())
        ui = yaml.safe_load((folder / 'agents/openai.yaml').read_text())
        check(25 <= len(ui['interface']['short_description']) <= 64, f'{name}: UI description length')
        check(ui.get('policy', {}).get('allow_implicit_invocation', True), f'{name}: implicit discovery disabled')
        check((folder / 'THIRD_PARTY_NOTICES.md').is_file(), f'{name}: missing notices')
        # Traverse only resource links reachable from this Skill, and require closure.
        visited, todo = set(), [skill.resolve()]
        while todo:
            current = todo.pop()
            if current in visited:
                continue
            visited.add(current)
            check(current.is_relative_to(folder.resolve()), f'{name}: resource escapes standalone folder')
            if not current.is_file():
                errors.append(f'Missing resource: {current}')
                continue
            for target in LINK.findall(markdown_body(current.read_text())):
                url = urlsplit(target)
                if url.scheme or url.netloc:
                    continue
                linked = ((current.parent / unquote(url.path)).resolve()
                          if url.path else current)
                if not linked.is_relative_to(folder.resolve()):
                    errors.append(f'{name}: resource escapes standalone folder: {target}')
                    continue
                check(linked.is_file(), f'Broken link in {current}: {target}')
                if linked.is_file() and linked.suffix.lower() == '.md':
                    if url.fragment:
                        check(unquote(url.fragment) in markdown_anchors(linked.read_text()),
                              f'Broken anchor in {current}: {target}')
                    if linked not in visited:
                        todo.append(linked)
        for ref in (folder / 'references').glob('*.md'):
            references += 1
            check(ref.resolve() in visited, f'{name}: unreachable reference {ref.name}')
            check(not re.search(r'[\u4e00-\u9fff]',ref.read_text()), f'{name}: non-English reference')
        for document in [skill, *(folder / 'references').glob('*.md')]:
            check('/home/seven/' not in document.read_text(), f'{document}: private absolute path')
            check('[TODO:' not in document.read_text(), f'{document}: unfinished placeholder')
    result = {'kind':'structural-validation','passed':not errors,'errors':errors,
              'skills':len(expected),'capabilities':len(all_capabilities),'references':references,
              'entrypoint_words':instruction_words,
              'limits':'Skill metadata and local resource closure only; no model behavior or quality comparison.'}
    if not full:
        return result
    sources = list(json.loads((root / 'provenance/sources.lock.json').read_text())['sources'])
    for fragment_path in sorted((root / 'provenance').glob('sources.lock.*.json')):
        sources.extend(json.loads(fragment_path.read_text()).get('sources', []))
    source_ids = [source['id'] for source in sources]
    check(len(source_ids) == len(set(source_ids)), 'Duplicate source IDs')
    by_id = {source['id']: source for source in sources}
    for source in sources:
        check(bool(re.fullmatch('[0-9a-f]{40}', source['commit'])), 'Unpinned source '+source['id'])
        check(bool(re.fullmatch('[0-9a-f]{64}', source['sha256'])), 'Missing source hash '+source['id'])
    methods = list(json.loads((root / 'provenance/method-map.json').read_text())['methods'])
    for fragment_path in sorted((root / 'provenance').glob('method-map.*.json')):
        methods.extend(json.loads(fragment_path.read_text()).get('methods', []))
    method_ids = [method['id'] for method in methods]
    check(len(method_ids) == len(set(method_ids)), 'Duplicate method IDs')
    mapped_resources = set()
    for method in methods:
        for source_id in method['sources']:
            check(source_id in by_id, f"Unknown source: {method['id']}")
            check(by_id.get(source_id, {}).get('review_scope') in ('full-text','selected-lines'),
                  f"Method attributed to unread source: {source_id}")
        for destination in method['destinations']:
            check((root / destination).is_file(), 'Missing method destination '+destination)
            mapped_resources.add(destination)
    all_refs = {str(p.relative_to(root)) for p in (root / 'skills').glob('*/references/*.md')}
    check(all_refs <= mapped_resources, 'Some references have no method provenance')
    result.update(passed=not errors,
                  method_groups=len(methods), pinned_files=len(sources),
                  limits='Skill metadata, local resource closure, and provenance bookkeeping only; no model behavior or quality comparison.')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--full', action='store_true',
                        help='Also check provenance records')
    args = parser.parse_args()
    result = validate(args.root.resolve(), full=args.full)
    text = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.output:
        args.output.write_text(text, encoding='utf-8')
    print(text, end='')
    raise SystemExit(0 if result['passed'] else 1)


if __name__ == '__main__':
    main()
