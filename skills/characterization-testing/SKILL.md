---
name: characterization-testing
description: Lock current legacy behavior with tests before refactoring or fixing existing code. Use when tests are missing, behavior is unclear, or a refactor could break hidden dependencies.
---

# Characterization Testing

Characterization tests record what code does now, not what it should do.

Steps:

1. Choose critical flow.
2. Capture real inputs and outputs.
3. Remove secrets and personal data.
4. Write test for current behavior.
5. Mark odd behavior clearly.
6. Refactor or fix in small slice.
7. Update test only when behavior change is intentional and approved.

Use before remediation waves 2 to 5.
