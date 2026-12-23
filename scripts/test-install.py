"""Exercise the installer with an isolated home directory."""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]


class InstallTest(unittest.TestCase):
    def setUp(self):
        home = TemporaryDirectory()
        self.addCleanup(home.cleanup)
        self.home = Path(home.name)
        self.claude = self.home / ".claude/skills"
        self.destination = self.home / ".agents/skills"

    def install(self, *names, success=True):
        result = subprocess.run(
            [ROOT / "scripts/install.sh", *names],
            cwd=self.home,
            env=dict(os.environ, HOME=str(self.home)),
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr)

    def test_individual_then_all_twice(self):
        self.install("refine-skill")
        self.assertEqual(list(self.destination.iterdir()), [self.destination / "refine-skill"])
        self.install()
        self.install()
        for skill in (ROOT / "skills").glob("*/SKILL.md"):
            link = self.destination / skill.parent.name
            self.assertTrue(link.is_symlink())
            self.assertTrue((link / skill.name).samefile(skill))

            claude = self.claude / skill.parent.name
            self.assertTrue(claude.is_symlink())
            if skill.parent.name == "refine-skill":
                self.assertIn("disable-model-invocation: true", (claude / "SKILL.md").read_text())
                self.assertTrue((claude / "references/workflow.md").samefile(
                    skill.parent / "references/workflow.md"))
            else:
                self.assertTrue((claude / "SKILL.md").samefile(skill))

    def test_selected_agent(self):
        self.install("--agent", "claude", "refine-skill")
        self.assertFalse(self.destination.exists())
        self.install("--agent", "codex", "java-best-practices")
        self.assertTrue((self.destination / "java-best-practices").is_symlink())
        self.assertEqual(list(self.claude.iterdir()), [self.claude / "refine-skill"])

    def test_claude_conflict_prevents_partial_install(self):
        self.claude.mkdir(parents=True)
        (self.claude / "refine-skill").mkdir()
        self.install(success=False)
        self.assertFalse(self.destination.exists())

    def test_invalid_agent(self):
        self.install("--agent", "unknown", success=False)
        self.install("--agent", success=False)
        self.assertFalse(self.claude.exists())
        self.assertFalse(self.destination.exists())

    def test_conflicts_leave_all_targets_untouched(self):
        self.destination.mkdir(parents=True)
        target = self.destination / "refine-skill"
        for kind in ("file", "directory", "link", "broken"):
            with self.subTest(kind=kind):
                if kind == "file":
                    target.write_text("original")
                elif kind == "directory":
                    target.mkdir()
                else:
                    target.symlink_to(self.home if kind == "link" else self.home / "missing")
                original = target.lstat().st_ino
                self.install("java-best-practices", "refine-skill", success=False)
                self.assertEqual(list(self.destination.iterdir()), [target])
                self.assertEqual(target.lstat().st_ino, original)
                if kind == "file":
                    self.assertEqual(target.read_text(), "original")
                target.rmdir() if kind == "directory" else target.unlink()

    def test_unknown_and_traversal(self):
        for name in ("missing-skill", "../skills/refine-skill"):
            self.install(name, success=False)
            self.assertFalse(self.destination.exists())


if __name__ == "__main__":
    unittest.main()
