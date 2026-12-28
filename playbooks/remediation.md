# Playbook: Remediation

## Trigger

User wants audit findings fixed in an existing project.

## Rules

- One finding, one small slice.
- Do not mix unrelated fixes.
- Characterization test before legacy refactor.
- Re-audit after fix.
- Update debt ledger.
- Red-risk fixes need approval.

## Fix Loop

```text
Finding select
-> Current behavior capture
-> Failing test
-> Root cause confirm
-> Small fix
-> Targeted verification
-> Related flow verification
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
| 4 | Duplication, dead code, types, boundaries |
| 5 | Framework or architecture modernization |

## Ratchet Rule

Old debt may remain in baseline. New debt blocks merge. Every fix should lower baseline or explain why it cannot.

## Done Proof

- Finding status is verified
- Required test passes
- Related flows pass
- Re-audit confirms fix
- Evidence pack validates
