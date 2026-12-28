---
name: think-before-code
description: Plan before implementation by defining goal, scope, reuse, contracts, data flow, permissions, edge cases, tests, diff budget, blast radius, and evidence. Use for yellow or red risk work, unclear features, architecture changes, and multi-file changes.
---

# Think Before Code

Before editing, write:

```text
Goal:
Scope:
Out of scope:
Reuse candidates found:
Users and permissions:
Data flow:
Contracts:
Edge cases:
Failure modes:
Tests:
Files likely touched:
Diff budget:
Blast radius:
Rollback:
Evidence:
Cleanup spotted but not doing:
```

Rules:

- Search for reuse before planning new helper, component, hook, service, or type.
- New abstraction needs admission evidence from `code-bloat-control`.
- Cleanup spotted during planning goes to ledger unless it blocks the task.
- If money, auth, permissions, or database state is involved, server-side rules must be explicit.
