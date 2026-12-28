# Playbook: Remediation

## Trigger

User wants audit findings fixed in an existing project.

For bloat findings, also use `playbooks/code-cleanup.md` and `skills/code-bloat-control/SKILL.md`.
For architecture findings, also use `skills/architecture-boundaries/SKILL.md` in Change mode.
For performance or accessibility findings, also use `skills/performance-accessibility-gate/SKILL.md` in Change mode.
For design findings, also use `skills/design-system-gate/SKILL.md` in Change mode.
For database or API findings, also use `skills/database-api-evaluator/SKILL.md` in Change mode.

## Rules

- One finding, one small slice.
- Do not mix unrelated fixes.
- Characterization test before legacy refactor.
- Cleanup batch means one bloat class and one rollback unit.
- Every deletion needs evidence and protected surface check.
- New boundary violations block merge. Old violations stay in baseline until their wave.
- Boundary change on purpose needs decision record.
- Re-audit after fix.
- Update debt ledger, bloat ledger, design scorecard, and database API scorecard when those lanes change.
- Red-risk fixes need approval.

## Fix Loop

```text
Finding select
-> Current behavior capture
-> Failing test
-> Root cause confirm
-> Small fix
-> Simplify pass
-> Targeted verification
-> Related flow verification
-> Matching gates
-> Independent review
-> Re-audit
-> Debt ledger update
-> Evidence pack
```

## Waves

| Wave | Work |
| --- | --- |
| 0 | Secrets, critical access, data loss |
| 1 | Build, critical tests, CI, backups, rollback |
| 2 | Payment, auth, order, permissions |
| 3 | Errors, jobs, retries, performance, observability |
| 4 | Duplication, dead code, types, boundaries, stale flags, config residue |
| 5 | Framework or architecture modernization |

Wave 4 cleanup order: unused imports and files, duplicates, one-use abstraction, wrappers, extra guards, stale flags and legacy paths, dependencies, hotspot split.
Rewrite is a separate decision, not a wave shortcut.

## Ratchet Rule

Old debt may remain in baseline. New debt blocks merge. Every fix should lower baseline or explain why it cannot.
New unused files or exports, new duplication, new speculative abstraction, and new flags without owner or expiry block merge.
New architecture boundary violations and new cycles block merge. Boundary baseline must not increase.
New critical or major debt items block merge unless approved exception exists.
Performance, accessibility, design, database, and API scores must not regress silently.

## Done Proof

- Finding status is verified
- Required test passes
- Related flows pass
- Matching gates pass or skipped gate declared
- Re-audit confirms fix
- Baseline improved or exception approved
- Evidence pack validates
