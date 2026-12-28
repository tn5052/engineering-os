---
name: debugging-root-cause
description: Debug failures by reproducing, minimizing, tracing data flow, confirming root cause, writing a failing test, and fixing the cause instead of guessing. Use for bugs, failing tests, broken builds, production errors, and flaky behavior.
---

# Debugging Root Cause

Loop:

1. Reproduce.
2. Minimize.
3. Capture input, output, logs, environment.
4. Trace data flow.
5. Form one hypothesis.
6. Test hypothesis with evidence.
7. Write failing test.
8. Fix root cause.
9. Verify targeted and related flows.

Do not change tests to hide failure. Do not stack random fixes.
