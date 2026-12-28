import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "check_diff_bloat", ROOT / "gates" / "check_diff_bloat.py"
)
check_diff_bloat = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_diff_bloat)


class DiffBloatGateTests(unittest.TestCase):
    def test_parse_diff_counts_by_kind(self):
        diff = """diff --git a/src/app.ts b/src/app.ts
--- a/src/app.ts
+++ b/src/app.ts
@@ -1 +1,2 @@
-old
+new
+console.log('debug')
diff --git a/src/app.test.ts b/src/app.test.ts
new file mode 100644
--- /dev/null
+++ b/src/app.test.ts
@@ -0,0 +1 @@
+test('works', () => {})
diff --git a/README.md b/README.md
--- a/README.md
+++ b/README.md
@@ -1 +1 @@
-old docs
+new docs
"""
        report = check_diff_bloat.parse_diff(diff)
        self.assertEqual(report["files_changed"], 3)
        self.assertEqual(report["new_files"], 1)
        self.assertEqual(report["added_lines"], 4)
        self.assertEqual(report["deleted_lines"], 2)
        self.assertEqual(report["net_lines"], 2)
        self.assertEqual(report["by_kind"]["code"]["added"], 2)
        self.assertEqual(report["by_kind"]["test"]["added"], 1)
        self.assertEqual(report["by_kind"]["docs"]["added"], 1)
        self.assertEqual(report["risky_added_patterns"][0]["pattern"], "console-log")

    def test_evaluate_blocks_oversized_diff(self):
        report = {
            "files_changed": 30,
            "new_files": 0,
            "added_lines": 1200,
            "deleted_lines": 10,
            "net_lines": 1190,
            "files": [],
            "risky_added_patterns": [],
        }
        evaluation = check_diff_bloat.evaluate(report, 20, 1000, 800)
        self.assertEqual(len(evaluation["blockers"]), 3)

    def test_evaluate_blocks_ignore_directive(self):
        diff = """diff --git a/src/app.ts b/src/app.ts
--- a/src/app.ts
+++ b/src/app.ts
@@ -1 +1 @@
-old
+// @ts-ignore
"""
        report = check_diff_bloat.parse_diff(diff)
        evaluation = check_diff_bloat.evaluate(report, 20, 1000, 800)
        self.assertTrue(any("ts-ignore" in item for item in evaluation["blockers"]))

    def test_pattern_definition_lines_are_not_risky_use(self):
        diff = """diff --git a/gates/check_diff_bloat.py b/gates/check_diff_bloat.py
--- a/gates/check_diff_bloat.py
+++ b/gates/check_diff_bloat.py
@@ -1 +1,4 @@
-old
+    ("ts-ignore", re.compile(r"@ts-ignore\\b")),
+    ("eslint-disable", re.compile(r"eslint-disable\\b")),
+    ("todo-marker", re.compile(r"\\b(TODO|FIXME|HACK|XXX)\\b")),
+    ("any-type", re.compile(r"(:\\s*any\\b|as any\\b|<any>)")),
"""
        report = check_diff_bloat.parse_diff(diff)
        self.assertEqual(report["risky_added_patterns"], [])

    def test_manifest_change_warns_for_dependency_guard(self):
        diff = """diff --git a/package.json b/package.json
--- a/package.json
+++ b/package.json
@@ -1 +1 @@
-{}
+{\"dependencies\": {\"left-pad\": \"1.0.0\"}}
"""
        report = check_diff_bloat.parse_diff(diff)
        evaluation = check_diff_bloat.evaluate(report, 20, 1000, 800)
        self.assertTrue(any("Dependency guard" in item for item in evaluation["warnings"]))


if __name__ == "__main__":
    unittest.main()
