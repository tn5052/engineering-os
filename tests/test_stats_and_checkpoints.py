import argparse
import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "gates"))
sys.path.insert(0, str(ROOT / "tools"))
import engineering_os as eos  # noqa: E402
import run_gates  # noqa: E402


class StatsAndCheckpointsTests(unittest.TestCase):
    def test_run_gates_with_native_gracefully_handles_missing_tools(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "app.py").write_text("print('ok')\n", encoding="utf-8")
            with mock.patch("shutil.which", return_value=None):
                report = run_gates.run_all_gates(project, mode="warn", changed=["app.py"], with_native=True)
            self.assertTrue(report["ok"])
            self.assertIn("native_tools", report)
            self.assertTrue(all(item["status"] == "not-installed" for item in report["native_tools"]))

    def test_checkpoint_create_and_status_in_git_repo(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=project, check=True)
            subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=project, check=True)
            subprocess.run(["git", "config", "user.name", "Test User"], cwd=project, check=True)
            (project / "README.md").write_text("# Demo\n", encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=project, check=True)
            subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=project, check=True)

            out = io.StringIO()
            with redirect_stdout(out):
                rc = eos.command_checkpoint(argparse.Namespace(action="create", project=str(project), phase="PHASE-1"))
            self.assertEqual(rc, 0)
            self.assertIn("Safe rollback:", out.getvalue())

            plan_text = (project / ".engineering-os" / "plan.md").read_text(encoding="utf-8")
            self.assertIn("## Checkpoints", plan_text)
            self.assertIn("PHASE-1", plan_text)

            status_out = io.StringIO()
            with redirect_stdout(status_out):
                rc2 = eos.command_checkpoint(argparse.Namespace(action="status", project=str(project), phase=""))
            self.assertEqual(rc2, 0)
            self.assertIn("eos/phase-1-", status_out.getvalue())

    def test_stats_aggregates_evidence_packs(self):
        with tempfile.TemporaryDirectory() as tmp:
            ev = Path(tmp) / ".evidence"
            t1 = ev / "TASK-001"
            t1.mkdir(parents=True)
            (t1 / "task.json").write_text(json.dumps({"id": "TASK-001", "risk": "yellow", "playbook": "feature", "status": "done"}), encoding="utf-8")
            (t1 / "test-results.json").write_text(json.dumps({"tests_passed": True}), encoding="utf-8")
            (t1 / "gate-report.json").write_text(json.dumps({"ok": True, "gates": [{"gate": "check_secrets", "status": "passed"}]}), encoding="utf-8")
            (t1 / "handoffs").mkdir()
            (t1 / "handoffs" / "001.json").write_text("{}", encoding="utf-8")

            t2 = ev / "TASK-002"
            t2.mkdir(parents=True)
            (t2 / "task.json").write_text(json.dumps({"id": "TASK-002", "risk": "red", "playbook": "bug-fix", "status": "blocked"}), encoding="utf-8")
            (t2 / "test-results.json").write_text(json.dumps({"tests_passed": False}), encoding="utf-8")
            (t2 / "gate-report.json").write_text(json.dumps({"ok": False, "gates": [{"gate": "check_db_quality", "status": "failed"}]}), encoding="utf-8")

            stats = eos.compute_stats(ev)
            self.assertEqual(stats["total_tasks"], 2)
            self.assertEqual(stats["tests_passed_count"], 1)
            self.assertEqual(stats["gates_passed_count"], 1)
            self.assertEqual(stats["handoff_tasks_count"], 1)
            self.assertEqual(stats["by_risk"], {"red": 1, "yellow": 1})
            self.assertEqual(stats["top_failing_gates"], [{"gate": "check_db_quality", "failures": 1}])


if __name__ == "__main__":
    unittest.main()
