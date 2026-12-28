# Template: Code Bloat Ledger

Use with `skills/code-bloat-control/SKILL.md` and `playbooks/code-cleanup.md`.

## Scope

- Project:
- Path:
- Commit:
- Date:
- Mode: audit / cleanup / rewrite
- Scope:
- Risk: green / yellow / red
- Auditor:
- Approver:

## Baseline

| Metric | Before | After | Target | Tool or command |
| --- | ---: | ---: | ---: | --- |
| Source files |  |  |  |  |
| Source lines |  |  |  |  |
| Approx tokens |  |  |  |  |
| Dependencies |  |  |  |  |
| Duplicated lines percent |  |  |  |  |
| Unused files |  |  |  |  |
| Unused exports |  |  |  |  |
| Unused dependencies |  |  |  |  |
| Complexity hotspots |  |  |  |  |
| Largest file lines |  |  |  |  |
| Largest function lines |  |  |  |  |
| Test result |  |  |  |  |
| Build result |  |  |  |  |

## Protected Surface

- Public package exports:
- Routes and API contracts:
- CLI commands and scripts:
- Jobs, queues, cron, webhooks:
- Config keys, env keys, feature flags:
- Database tables, columns, migrations:
- Framework convention files:
- Generated file sources:
- External clients or integrations:

## Coverage And Blind Spots

| Area | Checked | Method | Confidence | Notes |
| --- | --- | --- | --- | --- |
| Dead code graph |  |  |  |  |
| Duplication |  |  |  |  |
| Complexity |  |  |  |  |
| Git hotspots |  |  |  |  |
| Runtime use |  |  |  |  |
| Public contract |  |  |  |  |
| Tests |  |  |  |  |

Blind spots:

- 

## Candidate Ledger

| ID | Type | Location | Evidence | Confidence | Value | Risk | Proof needed | Decision | Owner | Expiry | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BLOAT-001 |  |  |  | high / medium / low |  |  |  | delete / merge / simplify / probe / keep |  |  | lead |

Decision rules:

- Low confidence means probe or keep, not delete.
- Public surface means protected until contract proof exists.
- Similar code with different business reason stays separate.
- Kept debt needs owner, reason, and expiry.

## Cleanup Batches

| Batch | Bloat type | Candidate IDs | Files changed | Lines before | Lines after | Tests | Protected check | Rollback | Status |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | --- | --- |
| 1 |  |  |  |  |  |  |  |  | planned |

## Batch Evidence

```text
Batch:
Bloat type:
Candidate IDs:
Evidence:
Change:
Commands run:
Tests:
Protected surface check:
Metrics before:
Metrics after:
Residual risk:
Next batch:
```

## Rewrite Comparison

Use only for rewrite mode.

| Item | Old | New | Evidence |
| --- | ---: | ---: | --- |
| Lines |  |  |  |
| Tokens |  |  |  |
| Behavior checks passed |  |  |  |
| Protected API result |  |  |  |
| Performance result |  |  |  |
| Dropped behavior |  |  | Approved by |

## Ratchet

- New unused file or export rule:
- Duplication threshold:
- Complexity threshold:
- New abstraction rule:
- New flag or config rule:
- Debt baseline updated: yes / no
- Next review date:
