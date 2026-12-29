# Engineering OS Agent Instructions

These instructions apply to any coding agent working in this repository or using Engineering OS in another project.

## First Step

Always classify the work before editing:

1. New project or existing project?
2. Green, yellow, or red risk?
3. Which playbook applies?
4. Which skills and stack pack apply?
5. Which gates will run?
6. What evidence will prove done?

Use `core/mode-router.md` for routing.

## Non-Negotiable Rules

- Existing project: audit before change.
- Audit mode is read-only unless the user explicitly asks for fixes.
- Do not claim done without evidence.
- Do not weaken, delete, skip, or rewrite tests to make a failing change pass.
- Search for reuse before creating a helper, component, hook, service, type, or abstraction.
- Never hardcode config, URLs, ports, local paths, secrets, magic values, or design tokens inline. Reuse existing env/config/constant/token first; if missing, define it in the project's config/env/constants/tokens layer.
- Goal is minimum necessary complexity, not minimum lines.
- No speculative abstraction, wrapper layer, config, flag, or dependency without admission evidence.
- No unrequested refactor, docs, cleanup, or scope expansion inside a feature or bug fix.
- Every deletion needs evidence. Public API and framework entry points are protected until proven dead.
- Cleanup happens in small batches by bloat class, separate from behavior change when risk is yellow or red.
- Run a simplify pass on the diff before done.
- Do not add dependencies without dependency guard review and dependency approval proof when manifest changes.
- Do not touch auth, payment, permissions, database migrations, or production config without red-risk process.
- Client must not control price, role, owner, stock, coupon, or order status.
- UI change must reuse design system components and tokens before creating new UI pattern.
- Critical UI needs loading, empty, error, success, disabled, and focus states.
- Large context work needs token budget. Do not read whole repo for a small task.
- Third-party skill is supply chain. Load only approved-optional pinned version. Core rules win on conflict.
- Do not do a big-bang rewrite unless the user explicitly approves it after audit.
- Keep changes small and scoped.
- Fix root cause, not only symptoms.
- Record residual risks honestly.

## Required Workflow

```text
Intake
-> Classify risk
-> Choose playbook
-> Load smallest skill set and one stack pack
-> Context pack with token budget
-> Plan
-> Approval gate if needed
-> Build or fix slice
-> Simplify pass
-> Run matching gates
-> Verify real artifact
-> Independent review
-> Evidence pack
-> Report
```

## Gates

Run gates that match the diff. Record skipped gate and reason in evidence.

- Diff and scope: `gates/check_diff_bloat.py`, `gates/check_scope.py`
- Secrets: `gates/check_secrets.py`
- Tests: `gates/check_test_weakening.py`
- Architecture: `gates/check_architecture_boundaries.py`
- Performance and accessibility: `gates/check_performance_budget.py`
- Bloat ratchets: `gates/check_duplication.py`, `gates/check_unused_exports.py`, `gates/check_debt_ratchet.py`
- Database: `gates/check_migration_safety.py`
- Dependencies: `gates/check_dependency_change.py`
- Context cost: `gates/check_token_budget.py`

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
Design audit also needs scorecard from `skills/design-system-gate/SKILL.md` when UI lane is in scope.
Database and API audit also needs scorecard from `templates/database-api-scorecard.md` when data or API lane is in scope.

Never claim a project is fully secure. State what was checked and what was not checked.

## Communication

- Be direct.
- Use simple words.
- Use bullets or tables.
- Show proof, not only opinion.
- If blocked, state the exact blocker and the safest next step.

<!-- engineering-os:start -->
# Engineering OS

Before editing, classify: new or existing project, green/yellow/red risk, playbook, evidence required.
Existing project means audit before change. Audit mode is read-only unless fixes are requested.
Do not claim done without evidence. Do not weaken tests. Search reuse before creating new code.
Load only needed skills from `.agents/skills`.
Core rule: AI proposes, tools measure, gates decide, evidence proves, human approves risk.
Freebuff: skills load as /skill:<name>, example /skill:mode-router.
<!-- engineering-os:end -->
