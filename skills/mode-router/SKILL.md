---
name: mode-router
description: Route any software task to the correct Engineering OS playbook, risk class, skills, agents, approvals, and evidence before code is touched. Use at the start of new project, existing project audit, feature, bug fix, code cleanup, review, remediation, or release work.
---

# Mode Router

Read `core/mode-router.md`.

Output routing before editing:

```text
Project type:
Playbook:
Risk:
Skills:
Agents:
Approval needed:
Evidence required:
Stop conditions:
```

Do not load every skill. Load the smallest useful set.
Feature and bug fix load code-bloat-control in Write mode.
Cross-feature import, shared module, code move, or client and server change also loads architecture-boundaries in Change mode.
UI, image, font, script, or critical flow change also loads performance-accessibility-gate in Change mode.
New project loads architecture-boundaries and performance-accessibility-gate in Setup mode.
Existing audit loads architecture-boundaries in Audit mode for coupling lane and performance-accessibility-gate in Audit mode for speed and accessibility lane.
Release loads performance-accessibility-gate in Release mode.
Logic change or test writing also loads test-quality-gate.
Commerce logic also loads logic-test-pack.
Cleanup, dead code, duplication, simplify, and rewrite decision route to `playbooks/code-cleanup.md`.
