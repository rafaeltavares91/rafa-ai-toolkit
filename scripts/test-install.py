"""Exercise the installer with an isolated home directory."""
import json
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
        self.repo = self.home / "sample project"
        self.cwd = self.repo / "src"
        self.cwd.mkdir(parents=True)
        subprocess.run(["git", "init", "-q", self.repo], check=True)
        self.claude = self.repo / ".claude/skills"
        self.destination = self.repo / ".agents/skills"

    def install(self, *names, success=True):
        result = subprocess.run(
            [ROOT / "scripts/install.sh", *names],
            cwd=self.cwd,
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

        for folder in (".claude", ".codex"):
            self.assertFalse((self.repo / folder / "agents").exists())

    def test_workflows_are_committable_and_idempotent(self):
        self.install("--workflows")
        folders = self.repo / ".github/workflows"
        names = ["toolkit-code.yml", "toolkit-spec.yml"]
        for name in names:
            target = folders / name
            self.assertFalse(target.is_symlink())
            self.assertEqual(target.read_bytes(), (ROOT / "automation/workflows" / name).read_bytes())
        self.install("--local", str(self.repo), "--workflows")
        status = subprocess.check_output(
            ["git", "status", "--porcelain", "-uall"], cwd=self.repo, text=True)
        self.assertEqual(status.splitlines(), ["?? .github/workflows/" + name for name in names])
        self.assertFalse(self.destination.exists())
        self.assertFalse(self.claude.exists())

    def test_workflow_conflicts_prevent_partial_install(self):
        folder = self.repo / ".github/workflows"
        folder.mkdir(parents=True)
        target = folder / "toolkit-code.yml"
        target.write_text("custom")
        self.install("--workflows", success=False)
        self.assertEqual(target.read_text(), "custom")
        self.assertFalse((folder / "toolkit-spec.yml").exists())
        target.unlink()
        target.symlink_to(self.home / "missing")
        self.install("--workflows", success=False)
        self.assertFalse((folder / "toolkit-spec.yml").exists())
        (self.repo / ".gitignore").write_text(".github/workflows/toolkit-spec.yml\n")
        target.unlink()
        self.install("--workflows", success=False)
        self.assertFalse((folder / "toolkit-code.yml").exists())

    def test_workflows_require_a_local_repository(self):
        self.install("--global", "--workflows", success=False)
        self.install("--global", "--workflows", "--with-agents", success=False)
        self.assertFalse((self.home / ".github").exists())
        (self.repo / ".github").symlink_to(self.home)
        self.install("--workflows", success=False)
        self.assertFalse((self.home / "workflows").exists())

    def test_combined_install(self):
        args = ("--with-agents", "--workflows")
        self.install(*args)
        self.install(*args)
        for name in ("toolkit-code.yml", "toolkit-spec.yml"):
            self.assertTrue((self.repo / ".github/workflows" / name).is_file())
        for role in ("planner", "developer", "reviewer"):
            self.assertTrue((self.repo / f".codex/agents/{role}.toml").is_file())
            self.assertTrue((self.repo / f".claude/agents/{role}.md").is_file())
        for skill in (ROOT / "skills").glob("*/SKILL.md"):
            self.assertTrue((self.destination / skill.parent.name).is_symlink())
            self.assertTrue((self.claude / skill.parent.name).is_symlink())

    def test_combined_install_checks_all_destinations_first(self):
        agent = self.repo / ".codex/agents/planner.toml"
        agent.parent.mkdir(parents=True)
        agent.write_text("custom")
        args = ("--with-agents", "--workflows", "--agent", "codex")
        self.install(*args, success=False)
        self.assertFalse((self.repo / ".github").exists())
        agent.unlink()
        self.install(*args)
        self.assertTrue(agent.is_file())
        self.assertFalse(self.claude.exists())

    def test_native_agents(self):
        import tomllib

        self.install("--with-agents")
        rules = self.repo / ".git/info/exclude"
        before = rules.read_text()
        self.install("--with-agents")
        self.assertEqual(before, rules.read_text())
        for role in ("planner", "developer", "reviewer"):
            title, body = (ROOT / f"agents/{role}.md").read_text().split("\n\n", 1)
            codex = self.repo / f".codex/agents/{role}.toml"
            config = tomllib.loads(codex.read_text())
            self.assertEqual(config["name"], role)
            self.assertEqual(config["description"], title[2:])
            self.assertEqual(config["developer_instructions"], body)
            self.assertFalse(config["features"]["request_permissions_tool"])
            claude = self.repo / f".claude/agents/{role}.md"
            _, header, instructions = claude.read_text().split("---\n", 2)
            self.assertEqual(instructions, "\n" + body)
            meta = dict(line.split(": ", 1) for line in header.splitlines())
            self.assertEqual(meta["name"], role)
            self.assertEqual(json.loads(meta["description"]), title[2:])
            self.assertEqual(meta["permissionMode"], "default" if role == "developer" else "plan")
            for tool in ("Edit", "Write"):
                self.assertEqual(tool in meta["tools"].split(", "), role == "developer")
            skills = json.loads(meta["skills"])
            self.assertNotIn("refine-skill", skills)
            for skill in skills:
                self.assertIn(f"`{skill}`", body)
                self.assertTrue((self.claude / skill / "SKILL.md").is_file())
            for path in (codex, claude):
                self.assertIn("/" + path.relative_to(self.repo).as_posix(), before.splitlines())

    def test_agent_scope_and_conflicts(self):
        self.install("--with-agents", "write-spec", success=False)
        target = self.repo / ".claude/agents/reviewer.md"
        target.parent.mkdir(parents=True)
        target.write_text("custom")
        self.install("--with-agents", success=False)
        self.assertEqual(target.read_text(), "custom")
        self.assertFalse(self.destination.exists())
        self.assertFalse((self.repo / ".codex").exists())
        self.install("--global", "--agent", "codex", "--with-agents")
        self.assertTrue((self.home / ".codex/agents/planner.toml").is_file())
        self.assertFalse((self.home / ".claude").exists())

    def test_symlinked_agent_directory(self):
        (self.repo / ".codex").mkdir()
        (self.repo / ".codex/agents").symlink_to(self.home)
        self.install("--with-agents", success=False)
        self.assertFalse((self.home / "planner.toml").exists())
        self.assertFalse(self.destination.exists())

    def test_local_from_outside_repository(self):
        self.cwd = self.home
        args = ("--local", self.repo.name, "--agent", "claude", "refine-skill")
        self.install(*args)
        exclude = self.repo / ".git/info/exclude"
        before = exclude.read_text()
        self.install(*args)
        self.assertEqual(before, exclude.read_text())
        self.assertTrue((self.claude / "refine-skill").is_symlink())
        self.assertFalse(self.destination.exists())
        self.assertFalse((self.home / ".claude").exists())
        (self.claude / "other").touch()
        status = subprocess.check_output(
            ["git", "status", "--porcelain", "-uall"], cwd=self.repo, text=True)
        self.assertEqual(status.strip(), "?? .claude/skills/other")

    def test_global_requires_explicit_flag(self):
        self.cwd = self.home
        self.install(success=False)
        self.assertFalse((self.home / ".agents").exists())
        self.install("--global", "refine-skill")
        for folder in (".agents", ".claude"):
            self.assertTrue((self.home / folder / "skills/refine-skill").is_symlink())
            self.assertFalse((self.repo / folder).exists())

    def test_invalid_scope(self):
        for args in [("--local",), ("--local", "missing"), ("--local", ".", "--global"),
                     ("--global", "--local", "."), ("--local", "")]:
            self.install(*args, success=False)
        self.assertFalse(self.destination.exists())
        self.assertFalse((self.home / ".agents").exists())

    def test_local_directory_cannot_redirect_to_home(self):
        (self.repo / ".claude").symlink_to(self.home)
        self.install(success=False)
        self.assertFalse((self.home / "skills").exists())
        self.assertFalse(self.destination.exists())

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
