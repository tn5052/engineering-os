# Playbook: Feature

## Steps

1. Clarify user, problem, and acceptance criteria.
2. Map existing code and blast radius.
3. Search for reuse before creating helper, component, hook, service, or type.
4. Design contract first: UI state, API, database, permissions.
5. Set diff budget and out-of-scope list.
6. Write or update tests.
7. Build smallest vertical slice.
8. Run simplify pass on diff.
9. Verify real flow.
10. Review diff.
11. Evidence pack.

Use `skills/think-before-code/SKILL.md` and `skills/code-bloat-control/SKILL.md` in Write mode.

## Rules

- Reuse existing components and helpers first.
- New abstraction must pass admission test.
- New dependency needs dependency guard.
- No unrequested refactor, docs, cleanup, flag, or config inside feature diff.
- Cleanup spotted during feature work goes to ledger, not into diff, unless it blocks the feature.
- Permission checks belong on server.
- Money, stock, coupon, and order state are calculated on server.
- Empty, loading, error, and success states are part of the feature.

## Done Proof

- Acceptance criteria pass
- Reuse search recorded
- Diff inside budget or justified file by file
- Simplify pass recorded
- Tests pass
- Browser or API flow verified
- Review complete
- Evidence pack validates
