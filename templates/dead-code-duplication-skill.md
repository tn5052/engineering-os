# Template: Dead Code And Duplication Skill

Status: merged into code bloat control.

Canonical skill: `skills/code-bloat-control/SKILL.md`
Workflow: `playbooks/code-cleanup.md`
Ledger: `templates/code-bloat-ledger.md`
Eval: `evals/code-bloat-control.md`

Reason: dead code and duplication are two bloat types inside one system.
Separate skill would duplicate reuse search, protected surface, candidate ledger, cleanup batches, and ratchet rules.

Merged sections in canonical skill:

- Search before writing
- Dead code tool signals by stack
- Root-first triage: files, exports, dependencies
- Entry point cascade check
- Duplication triage by business reason
- Rule of three, with earlier extraction for money, auth, stock, permission, and order rules
- Excess deletion guard
- Ratchet: new unused and duplication must not increase

Do not revive this as separate skill unless tool execution becomes too large for the umbrella skill and routing boundary is written first.
