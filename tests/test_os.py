import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import engineering_os


class EngineeringOSTests(unittest.TestCase):
    def test_detect_node_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "package.json").write_text(
                json.dumps({
                    "scripts": {"dev": "next dev", "test": "vitest", "build": "next build"},
                    "dependencies": {"next": "latest", "react": "latest"},
                }),
                encoding="utf-8",
            )
            (root / "app").mkdir()
            (root / "app" / "checkout.test.ts").write_text("test('x', () => {})", encoding="utf-8")
            profile = engineering_os.detect_project(root)
            self.assertIn("node", profile["stack"])
            self.assertIn("nextjs", profile["stack"])
            self.assertEqual(profile["commands"]["test"], "npm run test")
            self.assertEqual(profile["test_files"], 1)
            self.assertIn("payment", profile["risk_areas"])

    def test_risk_areas_ignore_profile_filename(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            schema_dir = root / "core" / "schemas"
            schema_dir.mkdir(parents=True)
            (schema_dir / "project-profile.schema.json").write_text("{}", encoding="utf-8")
            (root / "templates").mkdir()
            (root / "templates" / "file.md").write_text("# File\n", encoding="utf-8")
            profile = engineering_os.detect_project(root)
            self.assertEqual(profile["risk_areas"], [])

    def test_scan_signals_ignore_markdown_examples(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text(
                "console.log TODO value: any @ts-ignore eslint-disable\n",
                encoding="utf-8",
            )
            profile = engineering_os.detect_project(root)
            counts = profile["signals"]["counts"]
            self.assertEqual(counts.get("console_log", 0), 0)
            self.assertEqual(counts.get("todo_fixme", 0), 0)
            self.assertEqual(counts.get("any_type", 0), 0)

    def test_cli_wrapper_validates_toolkit(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "os.py"), "validate", "--root", str(ROOT)],
            text=True,
            capture_output=True,
            timeout=20,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASSED", result.stdout)

    def test_audit_creates_coverage_ledger(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "project"
            out = Path(tmp) / "audit"
            root.mkdir()
            (root / "README.md").write_text("# Demo\n", encoding="utf-8")
            args = type("Args", (), {"project": str(root), "out": str(out)})()
            result = engineering_os.command_audit(args)
            self.assertEqual(result, 0)
            self.assertTrue((out / "coverage-ledger.md").exists())
            self.assertTrue((out / "findings.md").exists())
            self.assertTrue((out / "debt-ledger.md").exists())

    def test_evidence_pack_blocks_placeholder(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = type("Args", (), {
                "id": "TASK-001",
                "title": "Fix checkout",
                "out": tmp,
                "playbook": "bug-fix",
                "risk": "yellow",
                "project_type": "existing",
            })()
            engineering_os.command_new_task(args)
            errors = engineering_os.check_evidence(Path(tmp) / "TASK-001")
            self.assertTrue(errors)

    def test_evidence_pack_passes_when_complete(self):
        with tempfile.TemporaryDirectory() as tmp:
            pack = Path(tmp) / "TASK-002"
            pack.mkdir()
            (pack / "task.json").write_text(json.dumps({
                "id": "TASK-002",
                "title": "Fix price",
                "project_type": "existing",
                "playbook": "bug-fix",
                "risk": "red",
                "scope": ["checkout"],
                "acceptance_criteria": ["Tampered price is ignored"],
                "approval_required": True,
                "status": "done",
            }), encoding="utf-8")
            (pack / "plan.md").write_text("# Plan\n", encoding="utf-8")
            (pack / "commands.log").write_text("npm test -- checkout\nAll tests passed.\n", encoding="utf-8")
            (pack / "diff-summary.md").write_text("# Diff\nServer price recalculation.\n", encoding="utf-8")
            (pack / "test-results.json").write_text(json.dumps({
                "task_id": "TASK-002",
                "tests_passed": True,
                "commands_run": ["npm test -- checkout"],
            }), encoding="utf-8")
            (pack / "review.md").write_text("# Review\n\nVerdict: approve\n", encoding="utf-8")
            (pack / "residual-risks.md").write_text("# Residual Risks\n\n- None known.\n", encoding="utf-8")
            self.assertEqual(engineering_os.check_evidence(pack), [])

    def test_init_schemas_writes_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = type("Args", (), {"root": tmp})()
            engineering_os.command_init_schemas(args)
            schema = Path(tmp) / "core" / "schemas" / "finding.schema.json"
            self.assertTrue(schema.exists())
            data = json.loads(schema.read_text(encoding="utf-8"))
            self.assertEqual(data["title"], "Engineering OS Finding")


if __name__ == "__main__":
    unittest.main()
