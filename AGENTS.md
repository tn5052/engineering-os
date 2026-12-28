# Engineering OS Agent Instructions

These instructions apply to any coding agent working in this repository or using Engineering OS in another project.

## First Step

Always classify the work before editing:

1. New project or existing project?
2. Green, yellow, or red risk?
3. Which playbook applies?
4. What evidence will prove done?

Use `core/mode-router.md` for routing.

## Non-Negotiable Rules

- Existing project: audit before change.
- Audit mode is read-only unless the user explicitly asks for fixes.
- Do not claim done without evidence.
- Do not weaken, delete, skip, or rewrite tests to make a failing change pass.
- Search for reuse before creating a helper, component, hook, service, type, or abstraction.
- Goal is minimum necessary complexity, not minimum lines.
- No speculative abstraction, wrapper layer, config, flag, or dependency without admission evidence.
- No unrequested refactor, docs, cleanup, or scope expansion inside a feature or bug fix.
- Every deletion needs evidence. Public API and framework entry points are protected until proven dead.
- Cleanup happens in small batches by bloat class, separate from behavior change when risk is yellow or red.
- Run a simplify pass on the diff before done.
- Do not add dependencies without dependency guard review.
- Do not touch auth, payment, permissions, database migrations, or production config without red-risk process.
- Do not do a big-bang rewrite unless the user explicitly approves it after audit.
- Keep changes small and scoped.
- Fix root cause, not only symptoms.
- Record residual risks honestly.

## Required Workflow

```text
Intake
-> Classify risk
-> Choose playbook
-> Context pack
-> Plan
-> Approval gate if needed
-> Build or fix slice
-> Simplify pass
-> Verify real artifact
-> Independent review
-> Evidence pack
-> Report
```

## Evidence Pack

Every non-trivial task needs:

- `task.json`
- `plan.md`
- `commands.log`
- `diff-summary.md`
- `test-results.json`
- `review.md`
- `residual-risks.md`

Validate with:

```bash
python3 tools/os.py check-evidence --pack .evidence/<TASK-ID>
```

## Existing Project Audit

Default audit output must include:

- Project inventory
- Baseline
- Architecture map
- Coverage ledger
- Blind spots
- Findings with evidence and confidence
- Debt ledger
- Remediation waves

Code bloat audit also needs baseline metrics and candidate ledger from `templates/code-bloat-ledger.md`.

Never claim a project is fully secure. State what was checked and what was not checked.

## Communication

- Be direct.
- Use simple words.
- Use bullets or tables.
- Show proof, not only opinion.
- If blocked, state the exact blocker and the safest next step.
