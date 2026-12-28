# Playbook: Release

## Steps

1. Confirm changelog.
2. Build artifact.
3. Run full relevant tests.
4. Check migrations.
5. Check feature flags.
6. Deploy staging.
7. Smoke test staging.
8. Production approval.
9. Canary or gradual rollout.
10. Monitor health, errors, and key flows.
11. Rollback decision point.
12. Release record.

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
- Error rate rises
- Key flow fails
- Rollback is not ready

## Done Proof

- Release record exists
- Smoke results recorded
- Monitoring checked
- Rollback path recorded
