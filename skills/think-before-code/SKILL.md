---
name: think-before-code
description: Plan before implementation by defining goal, scope, contracts, data flow, permissions, edge cases, tests, blast radius, and evidence. Use for yellow or red risk work, unclear features, architecture changes, and multi-file changes.
---

# Think Before Code

Before editing, write:

```text
Goal:
Scope:
Out of scope:
Users and permissions:
Data flow:
Contracts:
Edge cases:
Failure modes:
Tests:
Blast radius:
Rollback:
Evidence:
```

If money, auth, permissions, or database state is involved, server-side rules must be explicit.
