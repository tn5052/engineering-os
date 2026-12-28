---
name: mode-router
description: Route any software task to the correct Engineering OS playbook, risk class, skills, stack pack, gates, agents, approvals, and evidence before code is touched. Use at the start of new project, existing project audit, feature, bug fix, code cleanup, review, remediation, or release work.
---

# Mode Router

Read `core/mode-router.md`.

Output routing before editing:

```text
Project type:
Playbook:
Risk:
Skills:
Stack pack:
Gates:
Agents:
Approval needed:
Evidence required:
Stop conditions:
```

Do not load every skill. Load the smallest useful set.
Feature and bug fix load code-bloat-control in Write mode.
Cross-feature import, shared module, code move, or client and server change also loads architecture-boundaries in Change mode.
UI, image, font, script, or critical flow change also loads performance-accessibility-gate in Change mode and design-system-gate in Change mode.
Schema, migration, endpoint, auth access, webhook, job, or public contract change also loads database-api-evaluator.
New project loads architecture-boundaries, performance-accessibility-gate, and design-system-gate in Setup mode, plus database-api-evaluator in Design mode.
Existing audit loads architecture-boundaries in Audit mode for coupling lane, performance-accessibility-gate in Audit mode for speed and accessibility lane, design-system-gate in Audit mode for UI lane, and database-api-evaluator in Audit mode for data and API lane.
Release loads performance-accessibility-gate in Release mode. Add design-system-gate Release mode for critical UI and database-api-evaluator Release mode for migration or public API.
Logic change or test writing also loads test-quality-gate.
Commerce logic also loads logic-test-pack.
Large audit, many files, long logs, or third-party pack also loads token-cost-control.
Load one primary stack pack after project doctor detects stack.
Third-party skill loads only when registry status is approved-optional and pinned_ref exists. Eval status is not approval. Adapted status means use core pattern.
Cleanup, dead code, duplication, simplify, and rewrite decision route to `playbooks/code-cleanup.md`.
