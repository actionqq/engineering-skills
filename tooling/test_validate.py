"""Exercise the source collection and disposable host exports."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from export_claude import export
from validate import ROOT, direct_links, markdown_text, resources, validate, validate_collection


class CollectionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        for path in ("skills", "provenance"):
            shutil.copytree(ROOT / path, self.root / path)
        shutil.copy(ROOT / "manifest.json", self.root)
        self.modes = json.loads((self.root / "manifest.json").read_text())["skills"]

    def test_public_entries_and_pins(self):
        expected = {
            "seven-mode", "collaborate", "work-plan", "skill-dev", "tech-review",
            "tech-design", "diagnose", "research", "prototype", "project-context",
            "project-goals", "codebase-design", "model-selection",
            "principle-challenge-the-premise", "principle-fix-root-causes",
            "principle-justify-complexity", "principle-match-evidence",
            "principle-model-the-domain", "principle-preserve-decisions",
            "principle-respect-the-contract", "principle-safe-replay",
            "principle-sequence-verifiable-units", "principle-test-behavior",
            "principle-trace-consumers",
        }
        self.assertEqual(self.modes, dict.fromkeys(expected, "explicit"))
        self.assertGreater(validate(self.root, full=True)["sources"], 0)

    def test_mode_can_reach_peers_without_becoming_their_dependency(self):
        skills = (self.root / "skills").resolve()
        mode = skills / "seven-mode"
        entry = mode / "SKILL.md"
        peers = {skills / name / "SKILL.md" for name in self.modes if name != mode.name}
        principles = {p for p in peers if p.parent.name.startswith("principle-")}
        direct = {target for _, target, _ in direct_links(skills, entry, markdown_text(entry))}
        self.assertFalse(principles - direct)
        self.assertFalse(peers - resources(skills, [entry]))
        self.assertFalse([p for p in resources(skills, peers) if p.is_relative_to(mode)])

    def test_missing_peer_blocks_export(self):
        shutil.rmtree(self.root / "skills/tech-design")
        target = self.root / "export"
        with self.assertRaisesRegex(ValueError, "differ from manifest"):
            export(self.root, target)
        self.assertFalse(target.exists())

    def test_shared_attribution_is_required_at_source(self):
        notices = self.root / "skills/principle-match-evidence/THIRD_PARTY_NOTICES.md"
        notices.write_text(notices.read_text().replace("principle-prove-it-works", "other"))
        with self.assertRaisesRegex(ValueError, "principle-match-evidence/.*missing attribution"):
            validate(self.root, full=True)

    def test_implicit_invocation_is_rejected(self):
        ui = self.root / "skills/diagnose/agents/openai.yaml"
        ui.write_text(ui.read_text().replace("false", "true"))
        with self.assertRaisesRegex(ValueError, "Codex invocation"):
            validate(self.root)
        self.modes["diagnose"] = "auto"
        (self.root / "manifest.json").write_text(json.dumps({"skills": self.modes}))
        with self.assertRaisesRegex(ValueError, "must be explicit"):
            validate(self.root)

    def test_claude_export_and_source_independence(self):
        target = self.root / "export"
        export(self.root, target)
        self.assertEqual(set(self.modes), {p.name for p in target.iterdir()})
        validate(self.root, full=True)
        shutil.rmtree(self.root / "skills")
        validate_collection(target, self.modes, claude=True)
        for name in self.modes:
            self.assertFalse((target / name / "agents/openai.yaml").exists())
        entry = target / "tech-review/SKILL.md"
        entry.write_text(entry.read_text().replace("disable-model-invocation: true\n", ""))
        with self.assertRaisesRegex(ValueError, "Claude invocation"):
            validate_collection(target, self.modes, claude=True)

    def test_export_cannot_replace_existing_directory_or_nest_in_source(self):
        with self.assertRaises(FileExistsError):
            export(self.root, self.root)
        with self.assertRaises(ValueError):
            export(self.root, self.root / "skills" / "export")

    def test_sibling_link_survives_export_and_detects_a_broken_target(self):
        entry = self.root / "skills/tech-review/SKILL.md"
        ref = self.root / "skills/principle-test-behavior/references/test-design.md"
        self.assertIn("../principle-test-behavior/references/test-design.md", entry.read_text())
        ref.write_text(ref.read_text() + "\n[Review](../../tech-review/SKILL.md)\n")
        target = self.root / "output"
        export(self.root, target)
        self.assertEqual([p.read_bytes() for p in target.rglob(ref.name)], [ref.read_bytes()])
        (target / ref.relative_to(self.root / "skills")).unlink()
        with self.assertRaisesRegex(ValueError, "test-design.md"):
            validate_collection(target, self.modes, claude=True)

    def test_renamed_sibling_heading_blocks_export(self):
        source = self.root / "skills/project-context/references/instructions.md"
        ref = self.root / "skills/skill-dev/references/evaluation.md"
        original = ref.read_text()
        ref.write_text(original + "\n### Fixture heading\n")
        source.write_text(source.read_text()
                          + "\n[Fixture](../../skill-dev/references/evaluation.md#fixture-heading)\n")
        validate(self.root)

        ref.write_text(original + "\n### Renamed fixture heading\n")
        target = self.root / "export"
        with self.assertRaisesRegex(ValueError, r"instructions\.md: .*evaluation\.md#fixture-heading"):
            export(self.root, target)
        self.assertFalse(target.exists())

    def test_local_anchors_ignore_fenced_examples(self):
        entry = self.root / "skills/collaborate/SKILL.md"
        entry.write_text(entry.read_text() + """
## Verify `API` results?
## Verify API results
[Second check](#verify-api-results-1)
## 验收
[Check](#%E9%AA%8C%E6%94%B6)
```markdown
## Example only
[Sample](#placeholder)
```
""")
        validate(self.root)
        entry.write_text(entry.read_text() + "\n[Broken](#example-only)\n")
        with self.assertRaisesRegex(ValueError, r"SKILL\.md: .*#example-only"):
            validate(self.root)

    def test_missing_or_outside_collection(self):
        entry = self.root / "skills/collaborate/SKILL.md"
        original = entry.read_text()
        for link in ("missing.md", "../../manifest.json", "%2e%2e/%2e%2e/manifest.json",
                     str(self.root / "skills/diagnose/SKILL.md")):
            with self.subTest(link=link):
                entry.write_text(original + f"\n[Link]({link})\n")
                with self.assertRaisesRegex(ValueError, "outside collection"):
                    validate(self.root)

    def test_orphan_and_unattributed_reference(self):
        folder = self.root / "skills" / "collaborate"
        (folder / "references/extra.md").write_text("# Extra\n")
        with self.assertRaisesRegex(ValueError, "Unreachable"):
            validate(self.root)
        entry = folder / "SKILL.md"
        entry.write_text(entry.read_text() + "\n[Extra](references/extra.md)\n")
        validate(self.root)
        with self.assertRaisesRegex(ValueError, "Unmapped"):
            validate(self.root, full=True)
        mapping = self.root / "provenance/method-map.json"
        rules = json.loads(mapping.read_text())
        extra = {"destinations": ["skills/collaborate/references/extra.md"],
                 "sources": [], "decision": "Local handoff rule for an observed coordination failure."}
        rules.append(extra)
        mapping.write_text(json.dumps(rules))
        with self.assertRaisesRegex(ValueError, "Incomplete method mapping"):
            validate(self.root, full=True)
        extra["origin"] = "local"
        mapping.write_text(json.dumps(rules))
        validate(self.root, full=True)
        extra["sources"] = rules[0]["sources"]
        mapping.write_text(json.dumps(rules))
        with self.assertRaisesRegex(ValueError, "Incomplete method mapping"):
            validate(self.root, full=True)

    def test_stale_attribution(self):
        notices = self.root / "skills" / "research" / "THIRD_PARTY_NOTICES.md"
        notices.write_text(notices.read_text().replace("/blob/", "/tree/"))
        with self.assertRaisesRegex(ValueError, "missing attribution"):
            validate(self.root, full=True)

    def test_symlink_is_rejected(self):
        ref = self.root / "skills" / "collaborate" / "references/files.md"
        ref.unlink()
        ref.symlink_to(self.root / "manifest.json")
        with self.assertRaisesRegex(ValueError, "symlink"):
            validate(self.root)
