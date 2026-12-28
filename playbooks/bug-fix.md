# Playbook: Bug Fix

## Steps

1. Reproduce the bug.
2. Capture exact input, output, and environment.
3. Find smallest failing case.
4. Trace data flow.
5. Confirm root cause.
6. Search for existing fix pattern or helper before adding code.
7. Write failing test: FAIL_TO_PASS.
8. Fix root cause with smallest diff.
9. Run simplify pass on diff.
10. Run targeted test.
11. Run related flow tests: PASS_TO_PASS.
12. Run matching gates: diff bloat, scope, secrets, test weakening, architecture, performance, design, database, migration, dependency.
13. Review blast radius.
14. Evidence pack.

Use `skills/code-bloat-control/SKILL.md` in Write mode.
Use `skills/test-quality-gate/SKILL.md` for failing test, assertion strength, and regression proof.
Use `skills/logic-test-pack/SKILL.md` when bug touches price, quantity, coupon, payment, order, stock, refund, or permission.
Use `skills/database-api-evaluator/SKILL.md` when bug touches schema, endpoint, auth access, idempotency, webhook, or job.
Use `skills/design-system-gate/SKILL.md` and `skills/performance-accessibility-gate/SKILL.md` when bug is UI state, layout, focus, or speed.

## Rules

- Do not guess-fix.
- Do not weaken tests.
- Do not add fallback that hides the bug.
- Do not wrap obsolete code in a guard instead of recording deletion candidate.
- No unrelated refactor, docs, or cleanup inside bug fix diff.
- If bug cannot reproduce, report evidence and missing data.
- If fix touches red-risk area, use red-risk process.

## Done Proof

- Bug reproduced before fix
- Test fails before fix and passes after fix
- Diff is minimal or extra files are justified
- Simplify pass recorded
- Related flows still pass
- Test weakening gate passes
- Matching gates pass or skipped gate declared
- Residual risks recorded
