# Engineering OS Master Plan

## Mission

Engineering OS turns a simple prompt or an existing codebase into production-grade software through planning, audit, small slices, code bloat control, verification, independent review, evidence, release control, and learning.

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
-> Reuse search
-> Approval gate
-> Build or fix slice
-> Simplify pass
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
15. Search for reuse before writing new code.
16. Goal is minimum necessary complexity, not minimum lines.
17. No speculative abstraction, wrapper, config, flag, or dependency without admission evidence.
18. Every deletion needs evidence. Public API and framework entry points are protected until proven dead.
19. Cleanup happens in small batches by bloat class.
20. Every diff gets a simplify pass before done.

## MVP Scope

- Mode router
- New project bootstrap playbook
- Existing project audit playbook
- Remediation playbook
- Code cleanup playbook
- Code bloat control skill: Write, Audit, Cleanup, Rewrite modes
- Code bloat ledger template
- Diff bloat gate
- Baseline and coverage ledger
- Finding and debt schemas
- Evidence validator
- Doctor and inventory tools
- Logic test pack
- Security audit skill
- Dependency guard skill
- Code quality gate skill
- Web and backend stack packs
- Eval fixture plan and code bloat eval cases

## Definition of Done for MVP

- Fresh project can be bootstrapped from templates.
- Existing project can be inventoried without code changes.
- Audit report states coverage and blind spots.
- Code bloat audit produces baseline, protected surface, and candidate ledger.
- Feature and bug fix diffs record reuse search, diff budget, and simplify pass.
- Cleanup batches prove behavior and protected surface after each batch.
- Findings validate against schema.
- Evidence pack validator blocks incomplete done claims.
- Diff bloat gate reports oversized or risky diffs.
- CLI tests pass.
- Doctor detects stack and real commands.

## Next Build Order

1. Eval fixtures: broken checkout, vulnerable API, messy legacy, docs drift, bloated AI project.
2. Skill trigger evals for every skill.
3. Adapter installers for Codex, Claude Code, Cursor, and generic agents.
4. Stack packs for Next.js commerce, Python API, and mobile.
5. Debt ratchet, duplication ratchet, and unused export ratchet gates.
6. Architecture boundaries, test quality gate, and performance accessibility gate skills from templates.
