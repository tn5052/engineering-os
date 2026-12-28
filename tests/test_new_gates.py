import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "gates"))

import check_debt_ratchet
import check_dependency_change
import check_duplication
import check_migration_safety
import check_scope
import check_secrets
import check_token_budget
import check_unused_exports


class NewGateTests(unittest.TestCase):
    def test_secret_gate_detects_and_ignores_placeholder(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            secret_line = "api_" + "key = " + chr(34) + "abcd1234efgh5678" + chr(34)
            (root / "config.py").write_text(secret_line + "\n", encoding="utf-8")
            (root / "sample.py").write_text('api_key = "example123456789"\n', encoding="utf-8")
            findings = check_secrets.scan_project(root)
            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0]["path"], "config.py")
            self.assertEqual(check_secrets.main(["--project", str(root)]), 1)

    def test_duplication_gate_measures_repeated_block(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            block = "\n".join([
                "value_one = price * quantity",
                "value_two = value_one + tax",
                "value_three = value_two - discount",
                "value_four = value_three + shipping",
                "value_five = value_four * rate",
                "result_total = value_five",
            ]) + "\n"
            (root / "a.py").write_text(block, encoding="utf-8")
            (root / "b.py").write_text(block, encoding="utf-8")
            result = check_duplication.scan_project(root)
            self.assertGreater(result["percent"], 0)
            self.assertEqual(check_duplication.main(["--project", str(root), "--max-percent", "0"]), 1)

    def test_unused_export_gate_finds_new_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "helpers.ts").write_text(
                "export function usedHelper() { return 1 }\n"
                "export function unusedHelper() { return 2 }\n",
                encoding="utf-8",
            )
            (root / "main.ts").write_text("import { usedHelper } from './helpers'\nusedHelper()\n", encoding="utf-8")
            unused = check_unused_exports.scan_project(root)
            self.assertIn("helpers.ts:unusedHelper", unused)
            self.assertNotIn("helpers.ts:usedHelper", unused)

    def test_debt_ratchet_blocks_increase(self):
        items = [
            {"severity": "critical", "status": "open"},
            {"severity": "major", "status": "planned"},
            {"severity": "minor", "status": "done"},
        ]
        counts = check_debt_ratchet.count_debt(items)
        self.assertEqual(counts, {"critical": 1, "major": 1, "minor": 0})
        result = check_debt_ratchet.evaluate(counts, {"critical": 0, "major": 1, "minor": 0})
        self.assertFalse(result["ok"])
        self.assertIn("critical", result["increases"])

    def test_migration_gate_requires_approval_proof(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            migration_dir = root / "migrations"
            migration_dir.mkdir()
            (migration_dir / "001.sql").write_text("DROP TABLE orders;\nDELETE FROM users;\n", encoding="utf-8")
            findings = check_migration_safety.scan_project(root)
            self.assertEqual({item["type"] for item in findings}, {"drop-table", "delete-without-where"})
            self.assertEqual(check_migration_safety.main(["--project", str(root)]), 1)
            (root / "migration-approval.md").write_text(
                "Approved. Recovery plan exists. Rollback plan exists.\n",
                encoding="utf-8",
            )
            self.assertTrue(check_migration_safety.approved(root))
            self.assertEqual(check_migration_safety.main(["--project", str(root)]), 0)

    def test_dependency_and_scope_gates(self):
        dependency = check_dependency_change.evaluate(["package.json", "src/app.ts"], False)
        self.assertFalse(dependency["ok"])
        self.assertEqual(dependency["manifest_changes"], ["package.json"])
        approved = check_dependency_change.evaluate(["package.json"], True)
        self.assertTrue(approved["ok"])

        scope = check_scope.evaluate(["src/checkout/page.tsx", "src/admin/page.tsx"], ["src/checkout"])
        self.assertFalse(scope["ok"])
        self.assertEqual(scope["outside_scope"], ["src/admin/page.tsx"])
        self.assertTrue(check_scope.evaluate(["src/checkout/page.tsx"], ["src/checkout"])["ok"])

    def test_token_budget_estimates_and_blocks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "context.md"
            path.write_text("abcd" * 25, encoding="utf-8")
            self.assertEqual(check_token_budget.estimate_tokens("abcd"), 1)
            result = check_token_budget.scan_files([path])
            self.assertEqual(result["total_tokens"], 25)
            code = check_token_budget.main([
                "--project", str(root),
                "--files", str(path),
                "--max-tokens", "10",
            ])
            self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
