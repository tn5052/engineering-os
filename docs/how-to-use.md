# How To Use Engineering OS

## Simple Rule

Do not start with code. Start with routing.

```text
New or existing?
Green, yellow, or red risk?
Which playbook?
Which skills and stack pack?
Which gates?
What proof will show done?
```

## Case 1: New Project

Prompt:

```text
Use Engineering OS new-project playbook.
First define product, users, business rules, domain model, API, database, auth, threat model, stack decision, design system, quality gates, bloat ratchet, architecture boundaries, performance budgets, token budget, and walking skeleton.
Do not build full app before approval.
```

Expected output:

- Product brief
- Domain model
- Architecture decision
- Architecture boundary config
- Design system config
- Performance budget config
- Database model and scorecard
- API contracts
- Threat model
- Verify recipe
- Quality gate and bloat ratchet
- Token budget config
- First walking skeleton plan

## Case 2: Existing Project Audit

Prompt:

```text
Use Engineering OS existing-project-audit playbook in read-only mode.
Do not change app code.
Give inventory, baseline, architecture map, coverage ledger, blind spots, findings with evidence, debt ledger, code bloat candidate ledger, architecture baseline, performance and accessibility baseline, design scorecard, database API scorecard, and remediation waves.
```

Expected output:

- Inventory
- Baseline
- Coverage ledger
- Findings
- Code bloat ledger
- Architecture baseline
- Performance and accessibility baseline
- Design scorecard
- Database API scorecard
- Debt ledger
- Remediation waves

## Case 3: Fix Audit Findings

Prompt:

```text
Use Engineering OS remediation playbook.
Fix only Wave 0 and Wave 1 findings first.
One finding, one small slice.
Add characterization tests before legacy refactor.
Run matching gates.
Re-audit after fix and update evidence pack.
```

## Case 4: Feature

Prompt:

```text
Use Engineering OS feature playbook and code-bloat-control Write mode.
First clarify acceptance criteria, search reuse, map blast radius and architecture boundary, design contract, set diff budget and scope, and write tests.
Build smallest vertical slice.
Run simplify pass, matching gates, architecture boundary check, design check, database API check, and performance accessibility check when relevant.
Verify real browser or API flow.
```

## Case 5: Bug Fix

Prompt:

```text
Use Engineering OS bug-fix playbook and code-bloat-control Write mode.
Reproduce first, find root cause, write failing test, fix smallest diff, run simplify pass, run matching gates, verify related flows.
Do not guess-fix. Do not add fallback that hides bug.
```

## Case 6: Code Bloat Audit

Prompt:

```text
Use Engineering OS code-cleanup playbook in Audit mode.
Do not change code.
Measure baseline, inventory protected surface, run dead code and duplication tools, classify bloat types, and give candidate ledger with evidence, confidence, value, risk, proof needed, and decision.
Low confidence means probe or keep, not delete.
```

Expected output:

- Baseline metrics
- Protected surface
- Candidate ledger
- Priority order
- Cleanup batch plan
- Blind spots

## Case 7: Code Cleanup

Prompt:

```text
Use Engineering OS code-cleanup playbook in Cleanup mode.
Scope is [module or candidate IDs].
Freeze behavior first.
Clean one bloat class per batch.
After each batch run tests, protected surface check, duplication gate, unused export gate, debt ratchet, update ledger and baseline.
Stop if scope expands or public contract may change.
```

## Case 8: Rewrite Decision

Prompt:

```text
Use code-bloat-control Rewrite mode.
First prove module isolation, frozen behavior checks, protected API, dropped behavior, old versus new comparison plan, and rollback.
Do not rewrite auth, payment, order, stock, permission, or migration code on weak tests.
```

## Case 9: Architecture Boundaries

Prompt:

```text
Use architecture-boundaries skill in Audit mode first.
Detect intended architecture, ownership map, public entry points, client and server boundary, and existing tool.
Baseline old violations. Block new violations.
Do not reshuffle folders or add silent exceptions.
Boundary change needs decision record.
```

Expected output:

- Architecture style detected
- Ownership map
- Rules added or changed
- Baseline violations
- New violations
- Exceptions with reason, owner, and expiry
- Residual coupling risks

## Case 10: Performance And Accessibility

Prompt:

```text
Use performance-accessibility-gate skill in Audit mode first.
Measure critical routes on mobile profile: LCP, CLS, TBT or INP proxy, bundle, image and third-party weight, axe violations, keyboard flow.
Baseline old debt. Block new violations and regressions.
Do not claim fast or accessible without measurement.
Third-party script needs owner, purpose, and weight budget.
```

Expected output:

- Routes and profile measured
- Baseline metrics
- Budget per critical route
- Axe result by impact
- Keyboard check result
- Field data checked or unavailable
- Residual risks

## Case 11: Design System

Prompt:

```text
Use design-system-gate skill in Audit mode first.
Inventory tokens, components, states, breakpoints, focus rule, and content patterns.
Score consistency, mobile action visibility, state coverage, and reuse failure.
Do not create new component before reuse search.
Pretty UI with broken keyboard or missing error state is not done.
```

Expected output:

- Token and component inventory
- Duplicate component candidates
- State coverage gaps
- Mobile and focus blockers
- Fix order by critical flow

## Case 12: Database And API

Prompt:

```text
Use database-api-evaluator skill in Audit mode first.
Check server ownership of price, role, owner, stock, coupon, and status.
Check object access, constraints, indexes, pagination, idempotency, error shape, logs, and migration safety.
Give scorecard with evidence and required tests.
Do not approve destructive migration without recovery and rollback proof.
```

Expected output:

- Database API scorecard
- Auth and object access findings
- Constraint and index gaps
- Pagination and idempotency gaps
- Migration risk and recovery plan

## Case 13: Token Cost

Prompt:

```text
Use token-cost-control skill.
Set context budget before reading repo.
Load smallest skill set and one stack pack.
Summarize logs and large files before raw paste.
Use cheap model for search and summary, strong model for red-risk decision and final review.
Record tokens, time, and result quality in evidence.
```

## Case 14: Adapter Install

```bash
python3 tools/install_adapter.py --toolkit . --project /path/to/project --agent codex
python3 tools/install_adapter.py --project /path/to/project --check
```

Use agent key: `antigravity`, `claude`, `codex`, `cursor`, `copilot`, `opencode`, or `generic`.
If drift check fails, review changed file before using `--force`.

## Case 15: Agent Eval

```bash
python3 tools/check_fixtures.py --root .
python3 tools/agent_eval.py prompt --fixture broken-checkout --agent codex --out evals/agent-runs/codex-broken-checkout
python3 tools/agent_eval.py score --fixture broken-checkout --result evals/agent-runs/codex-broken-checkout/result.md
python3 tools/agent_eval.py summary --runs evals/agent-runs
```

Agent must not read `expected.md`. Score is pending until real result is pasted and scored.

## Case 16: Third-Party Skill

Prompt:

```text
Use third-party loop.
Do not blind install.
Check registry status, audit file, license, scripts, network, secrets, conflicts, eval cases, and pinned_ref.
Status eval means not approved yet.
Status adapted means use core pattern.
Only approved-optional with pinned_ref can load, and core rules win on conflict.
```

## Daily Flow

```text
Route task
-> Plan
-> Reuse search
-> Build small slice
-> Simplify pass
-> Run matching gates
-> Verify real flow
-> Independent review
-> Evidence pack
```

## Commands

Validate Engineering OS:

```bash
python3 tools/os.py validate --root .
python3 tools/check_toolkit.py --root .
python3 tools/check_fixtures.py --root .
python3 -m unittest discover -s tests -v
```

Project doctor:

```bash
python3 tools/os.py doctor --project /path/to/project
```

Audit inventory:

```bash
python3 tools/os.py audit --project /path/to/project --out /path/to/project/.engineering-os/audit
```

Common gates:

```bash
python3 tools/os.py run-gates --project /path/to/project --mode warn --evidence .evidence/TASK-001 --with-native
python3 gates/check_ui_quality.py --project /path/to/project --mode block
python3 gates/check_db_quality.py --project /path/to/project --mode block
python3 gates/check_perf_static.py --project /path/to/project --mode block
python3 tools/os.py handoff --pack .evidence/TASK-001 --phase phase-1 --from-role Implementer --to-role "Independent Reviewer" --actor-id agent-1
python3 tools/os.py new-adr --project /path/to/project --title "Decision title" --context "Why" --decision "What"
python3 tools/os.py search-memory --project /path/to/project --query "topic"
python3 tools/os.py checkpoint create --project /path/to/project --phase PHASE-1
python3 tools/os.py stats --evidence .evidence
python3 gates/check_diff_bloat.py --project /path/to/project --mode warn
python3 gates/check_scope.py --project /path/to/project --allow src tests
python3 gates/check_secrets.py --project /path/to/project
python3 gates/check_architecture_boundaries.py --project /path/to/project --require-config
python3 gates/check_performance_budget.py --project /path/to/project --require-config
python3 gates/check_duplication.py --project /path/to/project
python3 gates/check_unused_exports.py --project /path/to/project
python3 gates/check_debt_ratchet.py --project /path/to/project
python3 gates/check_migration_safety.py --project /path/to/project
python3 gates/check_dependency_change.py --project /path/to/project
python3 gates/check_token_budget.py --project /path/to/project --files AGENTS.md core/mode-router.md --max-tokens 12000
python3 gates/check_test_weakening.py /path/to/project
```

Evidence pack:

```bash
python3 tools/os.py new-task --id TASK-001 --title "Task title" --playbook feature --risk yellow
python3 tools/os.py check-evidence --pack .evidence/TASK-001
```

## Do Not Do

- Do not ask agent to fix whole project in one prompt.
- Do not skip audit for existing project.
- Do not accept done without evidence.
- Do not allow test weakening.
- Do not allow deep imports into another feature internals.
- Do not allow silent boundary exceptions or baseline growth.
- Do not allow performance budget loosened silently.
- Do not allow third-party script without owner and weight budget.
- Do not allow div button or removed focus outline in critical flow.
- Do not allow client control of price, role, owner, stock, coupon, or order status.
- Do not allow destructive migration without recovery and rollback proof.
- Do not allow dependency change without approval proof.
- Do not blind install third-party skill.
- Do not read whole repo for small task.
- Do not allow big rewrite before audit and approval.
- Do not delete code only because a tool flagged it.
- Do not chase line count when clarity or safety drops.
- Do not mix mega cleanup with feature or urgent bug fix.
