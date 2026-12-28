# Engineering OS Master Plan

## Mission

Engineering OS turns a simple prompt or an existing codebase into production-grade software through planning, audit, small slices, code bloat control, architecture boundaries, performance and accessibility budgets, design system control, database and API safety, test quality, token cost control, verification, independent review, evidence, release control, and learning.

## Two Entry Paths

1. New project: discover, design, bootstrap, build slices.
2. Existing project: safe entry, inventory, baseline, audit, triage, remediation, re-audit.

Both paths merge into one execution engine:

```text
Intake
-> Classify risk
-> Choose playbook
-> Load smallest skills and one stack pack
-> Context pack with token budget
-> Plan
-> Reuse search
-> Approval gate
-> Build or fix slice
-> Simplify pass
-> Run matching gates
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
13. One core. Adapters are installed from core and drift checked.
14. Every skill needs an eval fixture or eval case.
15. Search for reuse before writing new code.
16. Goal is minimum necessary complexity, not minimum lines.
17. No speculative abstraction, wrapper, config, flag, or dependency without admission evidence.
18. Every deletion needs evidence. Public API and framework entry points are protected until proven dead.
19. Cleanup happens in small batches by bloat class.
20. Every diff gets a simplify pass before done.
21. Cross-feature code uses public entry points. New boundary violations and cycles block merge.
22. Performance and accessibility need measured budgets. New critical violations block release.
23. Design system reuse comes before new component or one-off style.
24. Client must not control price, role, owner, stock, coupon, or order status.
25. Destructive migration needs recovery and rollback proof.
26. Dependency change needs approval proof.
27. Secret scan failure blocks release. Real secret means rotate first.
28. Third-party skill is supply chain. Audit, eval, pin, then optional use.
29. Token budget controls context. Small task stays small.
30. Real agent scores are recorded only after real runs. No invented scores.

## Implemented Scope

- Mode router with playbook, risk, skills, stack pack, gates, approval, evidence
- New project, existing audit, remediation, feature, bug fix, code cleanup, review, release playbooks
- Skills: project doctor, existing audit, think before code, code bloat, code quality, architecture boundaries, performance accessibility, design system, database API evaluator, test quality, debugging, characterization, logic test pack, security audit, dependency guard, token cost, verify recipe, mode router
- Stack packs: web, backend, Next.js commerce, Python API, mobile
- Gates: diff bloat, scope, secrets, test weakening, architecture boundaries, performance budget, duplication, unused exports, debt ratchet, migration safety, dependency change, token budget
- Tools: doctor, audit inventory, evidence pack, schemas, toolkit validate, extended toolkit check, fixture check, agent eval, adapter install, registry update
- Eval fixtures: broken checkout, vulnerable API, messy legacy, docs drift, bloated AI, weak tests, coupled commerce, slow inaccessible commerce, clean control
- Skill evals: code bloat, architecture boundaries, performance accessibility, test quality, design system, database API evaluator, token cost
- Adapter installer: Antigravity, Claude Code, Codex, Cursor, Copilot, OpenCode, generic
- Third-party audits: Anthropic webapp testing, Anthropic frontend design, Anthropic skill creator, Anthropic MCP builder, Superpowers, Vercel React best practices, Context7, Cloudflare security audit, Cursor pstack
- Templates: audit report, debt ledger, bloat ledger, decision record, verify recipe, boundary config, performance budget, design system config, database API scorecard, token budget, third-party proposal and audit

## Definition of Done for Current Version

- Fresh project can be bootstrapped from templates.
- Existing project can be inventoried without code changes.
- Audit report states coverage and blind spots.
- Code bloat audit produces baseline, protected surface, and candidate ledger.
- Architecture audit produces ownership map, rules, baseline, and new violation check.
- Performance audit produces route metrics, budget, axe result, and keyboard check.
- Design audit produces token and component inventory, state gaps, and mobile blockers.
- Database API audit produces scorecard, auth access findings, constraint gaps, and migration risk.
- Feature and bug fix diffs record reuse search, diff budget, scope, simplify pass, and matching gates.
- Cleanup batches prove behavior and protected surface after each batch.
- Findings validate against schema.
- Evidence pack validator blocks incomplete done claims.
- Fixture validator passes.
- Extended toolkit validator passes after registry update.
- Adapter install and drift check pass on sample project.
- Unit tests pass.

## Next Proof Order

1. Run registry update, extended validation, fixture validation, and unit tests.
2. Run real agent evals on fixtures and record model, date, tokens, minutes, score.
3. Compare core-only vs core plus third-party skill before any `approved-optional`.
4. Pin exact version or commit for approved third-party items.
5. Add CI workflow for validate, fixtures, tests, secret gate, and adapter drift sample.
6. Expand skill trigger evals for every core skill.
7. Add cycle detection recipe per stack when dependency-cruiser, import-linter, or ArchUnit is available.
8. Add browser measurement recipe per stack for Lighthouse, axe, and keyboard proof.
