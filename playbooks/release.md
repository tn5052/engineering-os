# Playbook: Release

## Steps

1. Confirm changelog.
2. Build artifact.
3. Run full relevant tests.
4. Check migrations.
5. Check feature flags.
6. Deploy staging.
7. Smoke test staging.
8. Run performance and accessibility gate on critical routes on staging.
9. Production approval.
10. Canary or gradual rollout.
11. Monitor health, errors, key flows, and field Core Web Vitals when available.
12. Rollback decision point.
13. Release record.

Use `skills/performance-accessibility-gate/SKILL.md` in Release mode for step 8.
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
- Smoke test fails
- Performance budget fails on critical route without approved exception
- Keyboard blocker or new axe critical or serious violation in critical flow
- Error rate rises
- Key flow fails
- Rollback is not ready

## Done Proof

- Release record exists
- Smoke results recorded
- Performance and accessibility results recorded or skipped check declared
- Monitoring checked
- Rollback path recorded
