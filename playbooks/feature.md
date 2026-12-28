# Playbook: Feature

## Steps

1. Clarify user, problem, and acceptance criteria.
2. Map existing code and blast radius.
3. Design contract first: UI state, API, database, permissions.
4. Write or update tests.
5. Build smallest vertical slice.
6. Verify real flow.
7. Review diff.
8. Evidence pack.

## Rules

- Reuse existing components and helpers first.
- New dependency needs dependency guard.
- Permission checks belong on server.
- Money, stock, coupon, and order state are calculated on server.
- Empty, loading, error, and success states are part of the feature.

## Done Proof

- Acceptance criteria pass
- Tests pass
- Browser or API flow verified
- Review complete
- Evidence pack validates
