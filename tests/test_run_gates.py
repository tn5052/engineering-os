import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "gates"))
import run_gates  # noqa: E402


class RunGatesTests(unittest.TestCase):
    def test_clean_project_skips_unconfigured_gates_and_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "app.py").write_text("print('hello')\n", encoding="utf-8")

            report = run_gates.run_all_gates(project, mode="warn", changed=["app.py"])

            self.assertTrue(report["ok"])
            by_name = {item["gate"]: item for item in report["gates"]}
            self.assertEqual(by_name["check_secrets"]["status"], "passed")
            for name in [
                "check_architecture_boundaries",
                "check_performance_budget",
                "check_debt_ratchet",
                "check_scope",
                "check_migration_safety",
                "check_dependency_change",
            ]:
                self.assertEqual(by_name[name]["status"], "skipped")
                self.assertTrue(by_name[name]["reason"])

    def test_sql_change_triggers_migration_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            migrations = project / "migrations"
            migrations.mkdir()
            (migrations / "001.sql").write_text("DROP TABLE users;\n", encoding="utf-8")

            report = run_gates.run_all_gates(project, mode="warn", changed=["migrations/001.sql"])

            self.assertFalse(report["ok"])
            by_name = {item["gate"]: item for item in report["gates"]}
            self.assertEqual(by_name["check_migration_safety"]["status"], "failed")

    def test_manifest_change_triggers_dependency_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "package.json").write_text('{"name":"demo"}\n', encoding="utf-8")

            report = run_gates.run_all_gates(project, mode="warn", changed=["package.json"])

            self.assertFalse(report["ok"])
            by_name = {item["gate"]: item for item in report["gates"]}
            self.assertEqual(by_name["check_dependency_change"]["status"], "failed")

    def test_evidence_flag_writes_gate_report_and_commands_log(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "app.py").write_text("print('ok')\n", encoding="utf-8")
            evidence = project / ".evidence" / "TASK-001"
            evidence.mkdir(parents=True)
            (evidence / "commands.log").write_text(
                "# Add real commands and results here. Placeholder does not pass evidence check.\n",
                encoding="utf-8",
            )

            report = run_gates.run_all_gates(project, mode="warn", changed=["app.py"])
            run_gates.write_evidence(report, evidence)

            report_file = evidence / "gate-report.json"
            log_file = evidence / "commands.log"
            self.assertTrue(report_file.exists())
            self.assertTrue(log_file.exists())
            saved = json.loads(report_file.read_text(encoding="utf-8"))
            self.assertEqual(saved["counts"], report["counts"])
            log_text = log_file.read_text(encoding="utf-8")
            self.assertIn("run-gates", log_text)
            self.assertNotIn("Placeholder does not pass", log_text)

    def test_cli_wrapper_run_gates(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "app.py").write_text("print('ok')\n", encoding="utf-8")

            proc = subprocess.run(
                [sys.executable, str(ROOT / "tools" / "os.py"), "run-gates", "--project", str(project), "--json"],
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertEqual(proc.returncode, 0, msg=proc.stderr or proc.stdout)
            data = json.loads(proc.stdout)
            self.assertTrue(data["ok"])
            self.assertIn("counts", data)

    def test_detect_changed_files_lists_untracked_files_in_new_dirs(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=project, check=True)
            subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=project, check=True)
            subprocess.run(["git", "config", "user.name", "Test User"], cwd=project, check=True)
            (project / "README.md").write_text("# Demo\n", encoding="utf-8")
            subprocess.run(["git", "add", "."], cwd=project, check=True)
            subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=project, check=True)

            src = project / "src"
            src.mkdir()
            (src / "Card.tsx").write_text('<div onClick={() => {}}>hi</div>\n', encoding="utf-8")

            changed = run_gates.detect_changed_files(project)
            self.assertIn("src/Card.tsx", changed)
            report = run_gates.run_all_gates(project, mode="block")
            by_name = {item["gate"]: item for item in report["gates"]}
            self.assertEqual(by_name["check_ui_quality"]["status"], "failed")

    def test_installed_local_eos_cli_and_aliases(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "user-app"
            project.mkdir()
            (project / "app.py").write_text("print('hi')\n", encoding="utf-8")

            install_proc = subprocess.run(
                [sys.executable, str(ROOT / "tools" / "install_adapter.py"), "codex", "--project", str(project)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(install_proc.returncode, 0, msg=install_proc.stderr or install_proc.stdout)
            local_eos = project / ".engineering-os" / "eos.py"
            self.assertTrue(local_eos.exists())

            doc_proc = subprocess.run(
                [sys.executable, str(local_eos), "doctor"],
                cwd=project,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(doc_proc.returncode, 0, msg=doc_proc.stderr or doc_proc.stdout)
            self.assertIn("Project Doctor: user-app", doc_proc.stdout)

            gates_proc = subprocess.run(
                [sys.executable, str(local_eos), "gates", "--json"],
                cwd=project,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(gates_proc.returncode, 0, msg=gates_proc.stderr or gates_proc.stdout)
            self.assertTrue(json.loads(gates_proc.stdout)["ok"])

            adr_proc = subprocess.run(
                [
                    sys.executable,
                    str(local_eos),
                    "adr",
                    "--title",
                    "Use cents",
                    "--context",
                    "Float bug",
                    "--decision",
                    "Integer minor units",
                ],
                cwd=project,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(adr_proc.returncode, 0, msg=adr_proc.stderr or adr_proc.stdout)

            mem_proc = subprocess.run(
                [sys.executable, str(local_eos), "memory", "--query", "cents", "--json"],
                cwd=project,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(mem_proc.returncode, 0, msg=mem_proc.stderr or mem_proc.stdout)
            self.assertEqual(json.loads(mem_proc.stdout)["count"], 1)


if __name__ == "__main__":
    unittest.main()
