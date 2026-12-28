---
name: existing-project-audit
description: Audit an existing project in read-only mode with inventory, baseline, architecture recovery, coverage ledger, evidence-backed findings, debt ledger, and remediation waves. Use when user asks to audit, health-check, review, or fix an existing codebase.
---

# Existing Project Audit

Follow `playbooks/existing-project-audit.md`.

Default is read-only. Do not fix during audit unless user explicitly changes scope.

Required output:

- Inventory
- Baseline
- Architecture map
- Coverage ledger
- Blind spots
- Findings with evidence and confidence
- Debt ledger
- Remediation waves

Never claim full security. State coverage honestly.
