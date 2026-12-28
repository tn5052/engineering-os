# Engineering OS Master Plan

## Mission

Engineering OS turns a simple prompt or an existing codebase into production-grade software through planning, audit, small slices, verification, independent review, evidence, release control, and learning.

## Two Entry Paths

1. New project: discover, design, bootstrap, build slices.
2. Existing project: safe entry, inventory, baseline, audit, triage, remediation, re-audit.

Both paths merge into one execution engine:

```text
Intake
-> Classify risk
-> Choose playbook
-> Context pack
-> Plan
-> Approval gate
-> Build or fix slice
-> Verify
-> Independent review
-> Evidence pack
-> Merge
-> Release
-> Monitor
-> Learn
```

## Locked Rules

1. Audit before change in existing projects.
2. Audit is read-only by default.
3. Every finding needs evidence and confidence.
4. Every audit needs a coverage ledger and blind spots.
5. Fixes happen in small slices.
6. Legacy changes need characterization tests first.
7. Big-bang rewrite is not the default.
8. Old debt is ratcheted down. New debt is blocked.
9. Skills advise. Gates enforce.
10. No evidence, no done.
11. Red-risk work needs human approval and independent review.
12. MCP tools are read-only by default.
13. One core. Adapters are generated.
14. Every skill needs an eval fixture.

## MVP Scope

- Mode router
- New project bootstrap playbook
- Existing project audit playbook
- Remediation playbook
- Baseline and coverage ledger
- Finding and debt schemas
- Evidence validator
- Doctor and inventory tools
- Logic test pack
- Security audit skill
- Dependency guard skill
- Web and backend stack packs
- Eval fixture plan

## Definition of Done for MVP

- Fresh project can be bootstrapped from templates.
- Existing project can be inventoried without code changes.
- Audit report states coverage and blind spots.
- Findings validate against schema.
- Evidence pack validator blocks incomplete done claims.
- CLI tests pass.
- Doctor detects stack and real commands.
