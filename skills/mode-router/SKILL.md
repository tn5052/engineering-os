---
name: mode-router
description: Route any software task to the correct Engineering OS playbook, risk class, skills, stack pack, gates, agents, approvals, and evidence before code is touched. Use at the start of new project, existing project audit, feature, bug fix, code cleanup, review, remediation, or release work.
---

# Mode Router

Read the core router first:

- Installed in a project: `.engineering-os/core/mode-router.md`
- Inside the Engineering OS toolkit repo: `core/mode-router.md`

Then read the selected playbook:

- Installed in a project: `.engineering-os/playbooks/<name>.md`
- Inside the toolkit repo: `playbooks/<name>.md`

Reference mapping in an installed project: `core/`, `playbooks/`, `stack-packs/`, `templates/`, `gates/`, and `agents/` live under `.engineering-os/`. Skills live in the agent skill folder, for example `.agents/skills/<name>/SKILL.md`.

## Hard Approval Gate

- New project, remediation, red risk, or expected change over 5 files or 300 lines: first reply is plan only. No Write, Edit, package install, migration, or code generation. End with `WAITING FOR APPROVAL`.
- Build starts only after explicit user approval for a named phase, for example `APPROVED PHASE 1`. Approval for one phase is not approval for the next phase or the full app.
- If instructions conflict, the stricter instruction wins. Plan-only plus a build spec in the same prompt means plan only, and the spec is context. Stop and ask if still unclear.
- `.engineering-os/plan.md` status must be approved before a large build. Change status only after explicit user approval.
- Stay inside the approved file and line budget. Budget cross means stop and ask.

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
Plan status:
Budget:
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
Cleanup, dead code, duplication, simplify, and rewrite decision route to the code-cleanup playbook.
