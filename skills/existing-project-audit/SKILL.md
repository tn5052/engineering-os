---
name: existing-project-audit
description: Audit an existing project in read-only mode with inventory, baseline, architecture recovery, code bloat lane, coverage ledger, evidence-backed findings, debt ledger, and remediation waves. Use when user asks to audit, health-check, review, or fix an existing codebase.
---

# Existing Project Audit

Follow `playbooks/existing-project-audit.md`.

Default is read-only. Do not fix during audit unless user explicitly changes scope.

For code bloat lane, load `skills/code-bloat-control/SKILL.md` in Audit mode and use `templates/code-bloat-ledger.md`.

Required output:

- Inventory
- Baseline, including source size, duplication, unused code, complexity, and churn hotspots
- Architecture map
- Protected surface inventory
- Coverage ledger
- Blind spots
- Findings with evidence and confidence
- Bloat candidate ledger when bloat lane is in scope
- Debt ledger
- Remediation waves

Never claim full security. State coverage honestly.
Tool output is a candidate, not proof. Low confidence bloat means probe or keep, not delete.
