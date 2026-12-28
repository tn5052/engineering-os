# Playbook: Release

## Steps

1. Confirm changelog.
2. Build artifact.
3. Run full relevant tests.
4. Run secret, scope, dependency, migration, debt, duplication, and unused export gates that match release diff.
5. Check migrations and recovery path.
6. Check feature flags and expiry.
7. Deploy staging.
8. Smoke test staging.
9. Run performance and accessibility gate on critical routes on staging.
10. Run design system release check on critical UI.
11. Run database and API release check when migration, endpoint, webhook, or job ships.
12. Production approval.
13. Canary or gradual rollout.
14. Monitor health, errors, key flows, and field Core Web Vitals when available.
15. Rollback decision point.
16. Release record.

Use `skills/performance-accessibility-gate/SKILL.md` in Release mode for step 9.
Use `skills/design-system-gate/SKILL.md` in Release mode for step 10.
Use `skills/database-api-evaluator/SKILL.md` in Release mode for step 11.
Use `skills/test-quality-gate/SKILL.md` when release includes logic changes.

## Database Rule

Use expand and contract for risky schema changes:

```text
Add new structure
-> Backfill or dual write
-> Read from new structure
-> Remove old code
-> Remove old structure later
```

## Stop Conditions

- Migration has no recovery path
- Secret gate fails
- Dependency change has no approval proof
- Smoke test fails
- Performance budget fails on critical route without approved exception
- Keyboard blocker or new axe critical or serious violation in critical flow
- Mobile primary action is hidden, overlapped, or unreachable
- Public API contract breaks without version or migration plan
- Error rate rises
- Key flow fails
- Rollback is not ready

## Done Proof

- Release record exists
- Smoke results recorded
- Gate results recorded or skipped gate declared
- Performance and accessibility results recorded or skipped check declared
- Design release check recorded for critical UI
- Database and API release check recorded when relevant
- Monitoring checked
- Rollback path recorded
