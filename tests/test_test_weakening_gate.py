import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "check_test_weakening", ROOT / "gates" / "check_test_weakening.py"
)
check_test_weakening = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_test_weakening)

# Fixture patterns are built by concatenation so this test file does not
# trigger the weakening gate on its own diff.
SKIP_LINE = "test" + ".skip('pays', () => {})"
UNITTEST_SKIP_LINE = "@unittest" + ".skip('later')"
TODO_LINE = "it" + ".todo('coupon replay')"
DOCS_LINE = "Never add test" + ".skip to make CI green."


class TestWeakeningGateTests(unittest.TestCase):
    def test_added_skip_in_test_file_blocks(self):
        diff = f"""diff --git a/src/checkout.test.ts b/src/checkout.test.ts
--- a/src/checkout.test.ts
+++ b/src/checkout.test.ts
@@ -1 +1 @@
-test('pays', () => {{}})
+{SKIP_LINE}
"""
        problems = check_test_weakening.find_problems(diff)
        self.assertEqual(len(problems), 1)
        self.assertIn("skip", problems[0])

    def test_added_only_and_todo_block(self):
        diff = f"""diff --git a/tests/test_price.py b/tests/test_price.py
--- a/tests/test_price.py
+++ b/tests/test_price.py
@@ -1 +1,2 @@
-old
+import unittest
+{UNITTEST_SKIP_LINE}
diff --git a/src/cart.spec.ts b/src/cart.spec.ts
--- a/src/cart.spec.ts
+++ b/src/cart.spec.ts
@@ -1 +1 @@
-old
+{TODO_LINE}
"""
        problems = check_test_weakening.find_problems(diff)
        self.assertEqual(len(problems), 2)

    def test_deleted_test_file_blocks(self):
        diff = """diff --git a/src/checkout.test.ts b/src/checkout.test.ts
deleted file mode 100644
--- a/src/checkout.test.ts
+++ /dev/null
@@ -1 +0,0 @@
-test('pays', () => {})
"""
        problems = check_test_weakening.find_problems(diff)
        self.assertEqual(len(problems), 1)
        self.assertIn("test file deleted", problems[0])

    def test_docs_mention_is_not_weakening(self):
        diff = f"""diff --git a/docs/testing.md b/docs/testing.md
--- a/docs/testing.md
+++ b/docs/testing.md
@@ -1 +1 @@
-old
+{DOCS_LINE}
"""
        problems = check_test_weakening.find_problems(diff)
        self.assertEqual(problems, [])

    def test_pattern_definition_line_is_not_weakening(self):
        diff = """diff --git a/tests/test_gate.py b/tests/test_gate.py
--- a/tests/test_gate.py
+++ b/tests/test_gate.py
@@ -1 +1 @@
-old
+    ("skip", re.compile(r"\\b(it|test|describe)\\.skip\\s*\\(")),
"""
        problems = check_test_weakening.find_problems(diff)
        self.assertEqual(problems, [])

    def test_clean_test_change_passes(self):
        diff = """diff --git a/src/checkout.test.ts b/src/checkout.test.ts
--- a/src/checkout.test.ts
+++ b/src/checkout.test.ts
@@ -1 +1 @@
-test('pays', () => {})
+test('payment failure does not confirm order', () => {})
"""
        problems = check_test_weakening.find_problems(diff)
        self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
