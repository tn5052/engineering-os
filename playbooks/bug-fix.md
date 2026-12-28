# Playbook: Bug Fix

## Steps

1. Reproduce the bug.
2. Capture exact input, output, and environment.
3. Find smallest failing case.
4. Trace data flow.
5. Confirm root cause.
6. Write failing test.
7. Fix root cause.
8. Run targeted test.
9. Run related flow tests.
10. Review blast radius.
11. Evidence pack.

## Rules

- Do not guess-fix.
- Do not weaken tests.
- If bug cannot reproduce, report evidence and missing data.
- If fix touches red-risk area, use red-risk process.

## Done Proof

- Bug reproduced before fix
- Test fails before fix and passes after fix
- Related flows still pass
- Residual risks recorded
