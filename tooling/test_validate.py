"""Exercise the source bundles and disposable host exports."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from export_claude import export
from validate import ROOT, validate, validate_bundle


class BundleTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        for path in ("skills", "provenance"):
            shutil.copytree(ROOT / path, self.root / path)
        shutil.copy(ROOT / "manifest.json", self.root)
        self.modes = json.loads((self.root / "manifest.json").read_text())["skills"]

    def test_source_packages_and_pins(self):
        self.assertEqual({name for name, mode in self.modes.items() if mode == "explicit"},
                         {"collaborate", "work-plan", "project-context", "skill-dev"})
        self.assertGreater(validate(self.root, full=True)["sources"], 0)

    def test_both_invocation_modes_are_checked(self):
        for name, flag in (("collaborate", "true"), ("diagnose", "false")):
            with self.subTest(name=name):
                folder = self.root / "skills" / name
                ui = folder / "agents/openai.yaml"
                ui.write_text(ui.read_text().split("policy:")[0]
                              + "policy:\n  allow_implicit_invocation: " + flag + "\n")
                with self.assertRaisesRegex(ValueError, "Codex invocation"):
                    validate_bundle(folder, self.modes[name])

    def test_claude_export_and_source_independence(self):
        target = self.root / "export"
        export(self.root, target)
        self.assertEqual(set(self.modes), {p.name for p in target.iterdir()})
        validate(self.root, full=True)
        shutil.rmtree(self.root / "skills")
        for name, mode in self.modes.items():
            with self.subTest(name=name):
                self.assertFalse((target / name / "agents/openai.yaml").exists())
                validate_bundle(target / name, mode, claude=True)

    def test_export_cannot_replace_existing_directory_or_nest_in_source(self):
        with self.assertRaises(FileExistsError):
            export(self.root, self.root)
        with self.assertRaises(ValueError):
            export(self.root, self.root / "skills" / "export")

    def test_missing_or_cross_bundle_resources(self):
        folder = self.root / "skills" / "collaborate"
        entry = folder / "SKILL.md"
        original = entry.read_text()
        for link in ("missing.md", "../diagnose/SKILL.md", "%2e%2e/diagnose/SKILL.md"):
            with self.subTest(link=link):
                entry.write_text(original + f"\n[Link]({link})\n")
                with self.assertRaisesRegex(ValueError, "outside bundle"):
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

    def test_stale_attribution(self):
        notices = self.root / "skills" / "research" / "THIRD_PARTY_NOTICES.md"
        notices.write_text(notices.read_text().replace("/blob/", "/tree/"))
        with self.assertRaisesRegex(ValueError, "missing attribution"):
            validate(self.root, full=True)

    def test_symlink_is_not_standalone(self):
        ref = self.root / "skills" / "collaborate" / "references/files.md"
        ref.unlink()
        ref.symlink_to(self.root / "manifest.json")
        with self.assertRaisesRegex(ValueError, "symlink"):
            validate(self.root)
