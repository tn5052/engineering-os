# How To Use Engineering OS

## Simple Rule

Do not start with code. Start with routing.

```text
New or existing?
Green, yellow, or red risk?
Which playbook?
What proof will show done?
```

## Case 1: New Project

Prompt:

```text
Use Engineering OS new-project playbook.
First define product, users, business rules, domain model, API, database, auth, threat model, stack decision, quality gates, bloat ratchet, architecture boundaries, performance budgets, and walking skeleton.
Do not build full app before approval.
```

Expected output:

- Product brief
- Domain model
- Architecture decision
- Architecture boundary config
- Performance budget config
- Database model
- API contracts
- Threat model
- Verify recipe
- Quality gate and bloat ratchet
- First walking skeleton plan

## Case 2: Existing Project Audit

Prompt:

```text
Use Engineering OS existing-project-audit playbook in read-only mode.
Do not change app code.
Give inventory, baseline, architecture map, coverage ledger, blind spots, findings with evidence, debt ledger, code bloat candidate ledger, architecture baseline, performance and accessibility baseline, and remediation waves.
```

Expected output:

- Inventory
- Baseline
- Coverage ledger
- Findings
- Code bloat ledger
- Architecture baseline
- Performance and accessibility baseline
- Debt ledger
- Remediation waves

## Case 3: Fix Audit Findings

Prompt:

```text
Use Engineering OS remediation playbook.
Fix only Wave 0 and Wave 1 findings first.
One finding, one small slice.
Add characterization tests before legacy refactor.
Re-audit after fix and update evidence pack.
```

## Case 4: Feature

Prompt:

```text
Use Engineering OS feature playbook and code-bloat-control Write mode.
First clarify acceptance criteria, search reuse, map blast radius and architecture boundary, design contract, set diff budget, and write tests.
Build smallest vertical slice.
Run simplify pass, architecture boundary check, and performance accessibility check for UI change.
Verify real browser or API flow.
```

## Case 5: Bug Fix

Prompt:

```text
Use Engineering OS bug-fix playbook and code-bloat-control Write mode.
Reproduce first, find root cause, write failing test, fix smallest diff, run simplify pass, verify related flows.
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
After each batch run tests, protected surface check, re-run finding tool, update ledger and baseline.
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

## Daily Flow

```text
Route task
-> Plan
-> Reuse search
-> Build small slice
-> Simplify pass
-> Run quality gate
-> Check diff bloat
-> Check architecture boundaries
-> Check performance budget for UI change
-> Verify real flow
-> Independent review
-> Evidence pack
```

## Commands

Validate Engineering OS:

```bash
python3 tools/os.py validate --root .
```

Project doctor:

```bash
python3 tools/os.py doctor --project /path/to/project
```

Audit inventory:

```bash
python3 tools/os.py audit --project /path/to/project --out /path/to/project/.engineering-os/audit
```

Diff bloat check:

```bash
python3 gates/check_diff_bloat.py --project /path/to/project --mode warn
python3 gates/check_diff_bloat.py --project /path/to/project --mode block --max-files 20 --max-added 1000 --max-net 800
```

Architecture boundaries check:

```bash
python3 gates/check_architecture_boundaries.py --project /path/to/project --require-config
```

Performance budget check:

```bash
python3 gates/check_performance_budget.py --project /path/to/project --require-config
```

Test weakening check:

```bash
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
- Do not allow big rewrite before audit and approval.
- Do not delete code only because a tool flagged it.
- Do not chase line count when clarity or safety drops.
- Do not mix mega cleanup with feature or urgent bug fix.
