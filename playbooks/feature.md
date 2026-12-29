# Playbook: Feature

## Steps

1. Clarify user, problem, and acceptance criteria.
2. Map existing code, blast radius, ownership, and architecture boundary.
3. Search for reuse and architect memory (`tools/os.py search-memory`) before creating helper, component, hook, service, or type.
4. Design contract first: UI state, API, database, permissions.
5. Set diff budget, scope prefixes, token budget, and out-of-scope list.
6. Write or update tests: behavior cases, boundary, negative, permission.
7. Build smallest vertical slice.
8. Run simplify pass on diff.
9. Run matching gates via `tools/os.py run-gates --project . --mode block --evidence .evidence/<TASK-ID>` (includes UI, DB, and static perf gates when matching files change).
10. Verify real flow.
11. Record role handoffs (`tools/os.py handoff`) and independent review (`Implementer != Independent Reviewer`).
12. Record key decisions (`tools/os.py new-adr`) and validate evidence pack.

Use `skills/think-before-code/SKILL.md` and `skills/code-bloat-control/SKILL.md` in Write mode.
Use `skills/architecture-boundaries/SKILL.md` in Change mode when imports cross features or layers, shared code changes, code moves, or client and server boundary is touched.
Use `skills/performance-accessibility-gate/SKILL.md` in Change mode when UI, images, fonts, scripts, or critical flow changes.
Use `skills/design-system-gate/SKILL.md` in Change mode when UI, component, token, layout, or state changes.
Use `skills/database-api-evaluator/SKILL.md` when schema, migration, endpoint, auth access, webhook, job, or public contract changes.
Use `skills/test-quality-gate/SKILL.md` when logic changes or tests are written.
Use `skills/logic-test-pack/SKILL.md` for commerce, billing, booking, or wallet logic.
Load one primary pack from `stack-packs/`.

## Rules

- Reuse existing components and helpers first.
- Never hardcode URLs, ports, local paths, secrets, or config values inline; reuse existing env/config/constants/tokens or define them in the proper layer.
- New abstraction must pass admission test.
- New dependency needs dependency guard and approval proof.
- Cross-feature code goes through public entry point, not internals.
- Shared code needs owner, current users, and change reason.
- Client code must not import database, secret, or server-only code.
- Semantic HTML first. No div button, missing label, or removed focus outline.
- UI states are part of feature: loading, empty, error, success, disabled, focus.
- Images need dimensions and responsive sizes. Hero image is not lazy loaded.
- Third-party script needs owner, purpose, and weight budget.
- No unrequested refactor, docs, cleanup, flag, or config inside feature diff.
- Cleanup spotted during feature work goes to ledger, not into diff, unless it blocks the feature.
- Permission checks belong on server.
- Money, stock, coupon, and order state are calculated on server.
- API list endpoints need pagination, stable sort, and max page size.
- Create order, payment, webhook, and job flows need idempotency or duplicate proof.
- Weak assertions do not prove logic. Assert value, state, side effect, or user outcome.

## Done Proof

- Acceptance criteria pass
- Reuse search recorded
- Diff inside budget or justified file by file
- Scope gate passes or outside files are approved
- Simplify pass recorded
- Architecture boundary check passes or skipped check declared
- New boundary violations zero, baseline did not increase
- Performance budget passes or skipped check declared for UI change
- Design system check passes for UI change
- Database and API check passes for backend change
- Migration and dependency gates pass when those files changed
- Secret gate passes
- New axe critical or serious violations zero, keyboard check passes on critical flow
- Tests pass with behavior cases for risk class
- Coverage on changed logic meets threshold or exception recorded
- Browser or API flow verified
- Review complete
- Evidence pack validates
