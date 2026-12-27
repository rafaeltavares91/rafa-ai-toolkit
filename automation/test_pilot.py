"""Exercise real Git pushes with simulated agent and GitHub responses."""

import json
import os
import subprocess
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import pilot


class CodexFailureTest(unittest.TestCase):
    def test_exec_receives_the_actions_secret_as_codex_api_key(self):
        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-key\n"}, clear=True):
            with patch.object(subprocess, "run", return_value=subprocess.CompletedProcess([], 1, stderr="")) as cli:
                with self.assertRaises(SystemExit):
                    pilot.session("planner", "Draft a spec")
            self.assertEqual(cli.call_args.kwargs["env"], {"CODEX_API_KEY": "test-key"})
            self.assertNotIn("CODEX_API_KEY", os.environ)

    def test_public_logs_contain_only_fixed_diagnostics(self):
        for message, category in [
            ("401 Unauthorized", "API authentication"),
            ("insufficient_quota", "API quota or billing"),
            ("You have hit your usage limit", "API quota or billing"),
            ("Unexpected status 429", "HTTP 429"),
            ("Invalid schema for response_format", "API request rejected"),
            ("unexpected argument", "CLI arguments or configuration"),
            ("unknown error", "unclassified CLI error"),
        ]:
            with self.subTest(message=message):
                process = subprocess.CompletedProcess([], 1, stderr=message + " private data")
                diagnostic = pilot.codex_failure("planner", process)
                self.assertIn(category, diagnostic)
                self.assertNotIn("private data", diagnostic)


class PilotTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.addCleanup(os.chdir, Path.cwd())
        (self.root / "project").mkdir()
        os.chdir(self.root / "project")
        env = patch.dict(os.environ, {
            "OPENAI_API_KEY": "test", "PILOT_TEST_COMMAND": "test -f Order.java", "GITHUB_ACTOR": "owner",
            "GITHUB_EVENT_PATH": str(self.root / "event.json"),
            "TOOLKIT_SHA": pilot.run("git", "-C", pilot.ROOT, "rev-parse", "HEAD").strip(),
        })
        env.start()
        self.addCleanup(env.stop)
        self.path = Path("specs/0001-cancel.md")
        self.repo = {"owner": {"login": "owner"}, "full_name": "owner/project", "default_branch": "main"}
        self.issue = {"state": "open", "user": {"login": "owner"}, "labels": [{"name": "spec"}],
                      "body": "Cancel orders", "title": "Cancel", "updated_at": "2026-01-01T12:00:00Z"}
        self.pr = {"merged": True, "merged_by": self.repo["owner"], "base": {"ref": "main"},
                   "head": {"ref": "toolkit/spec-5", "repo": self.repo}, "body": "<!-- toolkit:spec:5 -->"}
        self.pulls = []
        self.calls = []
        self.verdict = "PASS"
        self.responses = []
        for name, replacement in [("api", self.api), ("session", self.agent), ("run", self.command)]:
            mock = patch.object(pilot, name, replacement)
            mock.start()
            self.addCleanup(mock.stop)
        pilot.git("init", "-q", "-b", "main")
        pilot.git("init", "-q", "--bare", self.root / "remote")
        pilot.git("remote", "add", "origin", str(self.root / "remote"))
        pilot.git("config", "user.name", "Test")
        pilot.git("config", "user.email", "test@example.com")
        pilot.git("commit", "--allow-empty", "-m", "Initial")
        self.event({"issue": {"number": 5}})

    original_run = staticmethod(pilot.run)

    def command(self, *args, **options):
        if args[0] == "gh":
            self.calls.append((args, options.get("input")))
            return ""
        return self.original_run(*args, **options)

    def event(self, event):
        Path(os.environ["GITHUB_EVENT_PATH"]).write_text(json.dumps(event))
        os.environ["GITHUB_SHA"] = pilot.git("rev-parse", "HEAD")

    def api(self, endpoint):
        if endpoint.startswith("pulls?"):
            return self.pulls
        return {"": self.repo, "issues/5": self.issue, "pulls/9": self.pr,
                "commits/main": {"sha": os.environ["GITHUB_SHA"]}}[endpoint]

    def agent(self, role, task, schema=None):
        self.responses.append((role, task))
        if role == "planner":
            template = (pilot.ROOT / "skills/write-spec/assets/spec-template.md").read_text()
            return json.dumps({"path": str(self.path), "question": "",
                               "draft": template.replace("NNNN — Feature name", "0001 — Cancel"),
                               "index_entry": "- [0001 — Cancel](0001-cancel.md) — Draft"})
        self.assertIn(self.pr["merge_commit_sha"], task)
        self.assertIn("Owner edit", self.path.read_text())
        self.assertIn(f"{self.repo['owner']['login']} merged PR #9 into main", task)
        self.assertIn("explicitly authorizes implementation of all acceptance criteria", task)
        self.assertIn("'In review' by design", task)
        self.assertIn("'Accepted' in a separate commit", task)
        pilot.check_spec(self.path, "In review")
        if role == "developer":
            Path("Order.java").write_text("class Order {}\n")
            return json.dumps({"report": "Tested order cancellation.", "blocker": ""})
        return self.verdict + "\nReview evidence"

    def execute(self, name):
        ctx = pilot.context()
        result = self.root / name
        pilot.generate(ctx, result)
        pilot.git("reset", "--hard", ctx["base"])
        self.assertEqual(ctx, pilot.context())
        pilot.publish(ctx, result)
        if (result / "changes.patch").exists():
            self.assertEqual(pilot.git("rev-parse", "HEAD"), pilot.git("rev-parse", f"origin/{ctx['branch']}"))

    def approve(self):
        self.execute("spec")
        self.assertEqual(pilot.changed("HEAD^", "HEAD"), {str(self.path), str(pilot.INDEX)})
        self.assertIn("Refs #5", self.calls[-1][1])
        self.path.write_text(self.path.read_text() + "\nOwner edit\n")
        pilot.git("commit", "--amend", "-am", "Approved spec")
        self.event({"pull_request": {"number": 9}})
        self.pr["merge_commit_sha"] = os.environ["GITHUB_SHA"]

    def test_full_flow(self):
        self.approve()
        self.execute("code")
        self.assertEqual([role for role, _ in self.responses], ["planner", "developer", "reviewer"])
        self.assertNotIn("--draft", self.calls[-1][0])
        self.assertIn("Closes #5", self.calls[-1][1])
        self.assertIn("Revision: " + pilot.git("rev-parse", "HEAD^"), self.calls[-1][1])
        self.assertEqual(pilot.changed("HEAD^^", "HEAD^"), {"Order.java"})
        pilot.check_spec(self.path, "Accepted")
        self.pulls.append(self.pr)
        pilot.git("reset", "--hard", self.pr["merge_commit_sha"])
        self.assertIsNone(pilot.context())

    def test_drafts(self):
        self.approve()
        for verdict in ("FAIL", "BLOCKED", "PASS"):
            with self.subTest(verdict=verdict):
                self.verdict = verdict
                if verdict == "PASS":
                    os.environ["PILOT_TEST_COMMAND"] = "false"
                self.execute(verdict)
                self.assertIn("--draft", self.calls[-1][0])
                pilot.git("reset", "--hard", self.pr["merge_commit_sha"])
                pilot.git("push", "origin", "--delete", "toolkit/code-5")

    def test_skip_issue(self):
        self.issue["labels"] = []
        self.assertIsNone(pilot.context())
        self.issue["labels"] = [{"name": "spec"}]
        self.issue["user"] = {"login": "another"}
        self.assertIsNone(pilot.context())
        self.assertFalse(self.responses)

    def test_reject_unapproved_revision(self):
        self.approve()
        for field, value in [("merged", False), ("merged_by", {"login": "other"}),
                             ("merge_commit_sha", "0" * 40)]:
            with self.subTest(field=field), patch.dict(self.pr, {field: value}):
                with self.assertRaises(SystemExit):
                    pilot.context()

    def test_clarification(self):
        answer = json.dumps({"question": "What happens to shipped orders?"})
        with patch.object(pilot, "session", return_value=answer):
            self.execute("question")
        self.assertEqual(len(self.calls), 1)
        self.assertIn("comment", self.calls[0][0])
        self.assertFalse(self.path.exists())

    def test_changed_issue_stops_publication(self):
        ctx = pilot.context()
        result = self.root / "result"
        pilot.generate(ctx, result)
        pilot.git("reset", "--hard", ctx["base"])
        self.issue["body"] = "Different request"
        with self.assertRaises(SystemExit):
            pilot.publish(pilot.context(), result)
        self.assertFalse(self.calls)

    def test_scope_question_stops_code_publication(self):
        self.approve()
        answer = json.dumps({"report": "", "blocker": "Approve an API change?"})
        with patch.object(pilot, "session", return_value=answer):
            self.execute("blocker")
        self.assertIn("comment", self.calls[-1][0])
        self.assertEqual(self.calls[-1][1], "Approve an API change?")
        self.assertFalse(pilot.git("branch", "-r", "--list", "origin/toolkit/code-5"))

    def test_implementation_cannot_change_approval(self):
        self.approve()
        ctx = pilot.context()
        self.path.write_text("Different requirements")
        pilot.git("commit", "-am", "Change spec")
        with self.assertRaises(SystemExit):
            pilot.check_code(ctx["base"])

    def test_archived_id_is_not_reused(self):
        archive = Path("specs/archive/0007-old.md")
        archive.parent.mkdir(parents=True)
        archive.write_text("Old spec")
        pilot.git("add", archive)
        pilot.git("commit", "-m", "Archive")
        pilot.git("rm", archive)
        pilot.git("commit", "-m", "Remove archive")
        self.assertEqual(pilot.next_id(), "0008")


if __name__ == "__main__":
    unittest.main()
