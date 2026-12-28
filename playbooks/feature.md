# Playbook: Feature

## Steps

1. Clarify user, problem, and acceptance criteria.
2. Map existing code, blast radius, ownership, and architecture boundary.
3. Search for reuse before creating helper, component, hook, service, or type.
4. Design contract first: UI state, API, database, permissions.
5. Set diff budget and out-of-scope list.
6. Write or update tests: behavior cases, boundary, negative, permission.
7. Build smallest vertical slice.
8. Run simplify pass on diff.
9. Run architecture boundary check when imports, shared code, or client and server boundary changed.
10. Run performance and accessibility check when UI, images, fonts, scripts, or critical flow changed.
11. Verify real flow.
12. Review diff.
13. Evidence pack.

Use `skills/think-before-code/SKILL.md` and `skills/code-bloat-control/SKILL.md` in Write mode.
Use `skills/architecture-boundaries/SKILL.md` in Change mode when imports cross features or layers, shared code changes, code moves, or client and server boundary is touched.
Use `skills/performance-accessibility-gate/SKILL.md` in Change mode when UI, images, fonts, scripts, or critical flow changes.
Use `skills/test-quality-gate/SKILL.md` when logic changes or tests are written.
Use `skills/logic-test-pack/SKILL.md` for commerce, billing, booking, or wallet logic.

## Rules

- Reuse existing components and helpers first.
- New abstraction must pass admission test.
- New dependency needs dependency guard.
- Cross-feature code goes through public entry point, not internals.
- Shared code needs owner, current users, and change reason.
- Client code must not import database, secret, or server-only code.
- Semantic HTML first. No div button, missing label, or removed focus outline.
- Images need dimensions and responsive sizes. Hero image is not lazy loaded.
- Third-party script needs owner, purpose, and weight budget.
- No unrequested refactor, docs, cleanup, flag, or config inside feature diff.
- Cleanup spotted during feature work goes to ledger, not into diff, unless it blocks the feature.
- Permission checks belong on server.
- Money, stock, coupon, and order state are calculated on server.
- Empty, loading, error, and success states are part of the feature.
- Weak assertions do not prove logic. Assert value, state, side effect, or user outcome.

## Done Proof

- Acceptance criteria pass
- Reuse search recorded
- Diff inside budget or justified file by file
- Simplify pass recorded
- Architecture boundary check passes or skipped check declared
- New boundary violations zero, baseline did not increase
- Performance budget passes or skipped check declared for UI change
- New axe critical or serious violations zero, keyboard check passes on critical flow
- Tests pass with behavior cases for risk class
- Coverage on changed logic meets threshold or exception recorded
- Browser or API flow verified
- Review complete
- Evidence pack validates
