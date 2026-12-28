---
name: test-quality-gate
description: Judge whether tests actually catch bugs using FAIL_TO_PASS and PASS_TO_PASS cases, behavior cases, assertion strength, coverage on changed logic, mutation testing for critical code, flaky test control, and test-weakening checks. Use when writing tests, fixing bugs, changing logic, reviewing AI-generated tests, or before release.
---

# Test Quality Gate

Green tests are not proof. Tests must fail when behavior breaks.

Related skills:

- Commerce abuse cases: `skills/logic-test-pack/SKILL.md`
- Legacy behavior lock before change: `skills/characterization-testing/SKILL.md`
- Overall quality run: `skills/code-quality-gate/SKILL.md`

This skill judges test strength. Code quality gate runs the full gate.

## AI Failure Modes

Watch for these agent mistakes:

- Tests mirror implementation instead of behavior
- Weak assertions: defined, truthy, snapshot only, status only
- Mocking the thing that should be tested
- Coverage added without fault detection
- Tests changed to match buggy code
- Flaky tests skipped instead of root-caused
- Happy path only: no boundary, empty, error, permission, concurrency, rollback
- Snapshot updated without reading the diff
- Test names that describe implementation, not user or business outcome
- Retry added to hide flake
- Coverage threshold lowered to pass CI

## Core Rules

- Bug fix needs a failing test first when practical: FAIL_TO_PASS.
- Existing behavior needs regression protection: PASS_TO_PASS.
- Coverage is a floor, not a goal.
- Critical logic needs mutation testing or equivalent fault checks.
- Never weaken, skip, or delete tests to make CI green.
- Flaky test is a defect with owner and expiry.
- Test data must show intent. Random data needs seed and reason.
- Money, auth, stock, order, and permission rules are tested on the server side.
- No evidence, no done.

## Workflow

### 1. Classify Change Risk

```text
Change type: feature / bug fix / refactor / migration / config
Logic risk: low / medium / high
Money, auth, stock, order, permission, data loss involved: yes or no
FAIL_TO_PASS tests:
PASS_TO_PASS tests:
Manual checks:
```

High-risk logic gets boundary, negative, and mutation checks.
Red-risk logic also needs independent review.

### 2. Detect Test Setup

Do not guess commands. Read project files and record:

```text
Stack:
Test framework:
Unit test command:
Integration test command:
End-to-end command:
Coverage command:
Coverage threshold:
Mutation tool:
CI test job:
Flaky or quarantined tests:
Snapshot tests:
```

Check files such as `package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, CI workflows, and existing verify recipe.

### 3. Baseline

For existing projects, record before judging:

```text
Total tests:
Failing tests before change:
Skipped or quarantined tests:
Coverage on changed logic before change:
Critical modules without behavior tests:
Known flaky tests:
```

Old weak tests are baseline debt. New weak tests block.

### 4. Check Behavior Cases

For logic changes, cover relevant cases:

- Happy path
- Empty input
- Boundary values: zero, one, max, just over max
- Invalid input
- Permission denied
- Duplicate request or idempotency
- Partial failure and rollback
- Concurrency or race when state is shared
- Time, timezone, currency, rounding when relevant
- Backward compatibility for API or data shape

Do not add every case blindly. Pick cases that can break money, trust, data, or user flow.

Commerce and billing changes must also run the logic test pack:

| Case | Server must prove |
| --- | --- |
| Tampered price | Server recalculates price, client price is ignored |
| Invalid quantity | Zero, negative, fractional, above stock rejected or clamped by rule |
| Coupon abuse | Expired, reused, stacked, other user coupon rejected |
| Payment failure | Order is not confirmed |
| Repeated webhook | Order confirmed once |
| Double submit or refresh | Idempotency prevents double order |
| Refund replay | Refund happens once |
| Stock race | Stock rule is explicit and tested |

### 5. Check Assertion Strength

Weak:

```text
expect(result).toBeDefined()
expect(response.status).toBe(200)
expect(component).toMatchSnapshot()
```

Strong:

```text
expect(total).toBe(1250)
expect(error.code).toBe("OUT_OF_STOCK")
expect(order.status).toBe("paid")
expect(screen.getByRole("button", { name: "Pay" })).toBeEnabled()
```

Assertions must check value, state, side effect, or user-visible outcome.
Status-only assertion is allowed only when status is the behavior under test.

### 6. Coverage On Changed Logic

- Measure coverage for changed files or changed lines when tool supports it.
- Uncovered changed branch needs test or written reason.
- Whole-repo coverage percentage must not hide uncovered new logic.
- Generated code, config, and pure type files may be excluded with reason.
- Lowering a threshold to pass is test weakening.

### 7. Mutation Testing

Use mutation testing on critical modules, not whole repo by default.
Critical means money, auth, stock, order, permission, pricing, coupon, refund, or data loss logic.

| Stack | Tools |
| --- | --- |
| JavaScript / TypeScript | Stryker |
| Python | mutmut, Cosmic Ray |
| Java / Kotlin | PIT |
| Go | go-mutesting, Gremlins |
| Rust | cargo-mutants |
| .NET | Stryker.NET |

Read surviving mutants:

```text
Mutant:
Behavior that should break:
Why test did not catch it:
New assertion or case:
Equivalent mutant reason if no fix:
```

Equivalent mutants exist. Do not chase 100 percent blindly.
If mutation tool is not available, do manual fault checks: flip a condition, change a boundary, remove a guard, and prove a test fails. Record each fault check.

### 8. Flaky Test Control

- Reproduce flake or record evidence: timing, order, network, shared state, randomness.
- Fix cause: isolation, deterministic clock, seeded random, stable selector, proper wait.
- Quarantine only with owner, issue, expiry, and CI visibility.
- Retry is a signal, not a fix.
- Skipping a flaky test without owner and expiry is test weakening.

### 9. Test Weakening Check

Block or flag:

- Added skip, only, todo on existing tests
- Deleted test files
- Assertion removed or loosened
- Snapshot updated without explanation
- Mock added to hide integration failure
- Threshold lowered

Engineering OS gate:

```bash
python3 gates/check_test_weakening.py /path/to/project
```

Gate catches obvious weakening in diff. Reviewer still checks assertion strength and snapshot diffs.

### 10. Triage Findings

| Class | Meaning | Action |
| --- | --- | --- |
| Blocker | New logic without behavior test, weakened test, money or auth case missing | Fix before done |
| Major | Weak assertion on critical logic, uncovered changed branch, surviving mutant in critical module | Fix or explicit debt approval |
| Minor | Test name unclear, duplicate setup, slow test | Fix if cheap |
| Baseline debt | Weak test existed before change | Record, do not mix into feature diff |
| False positive | Tool or reviewer is wrong | Prove it, record reason |

### 11. Fix Rules

- Fix the test to prove behavior, not to mirror implementation.
- Prefer one strong behavior test over many weak coverage tests.
- Add the missing boundary or negative case before adding more happy path tests.
- Keep PASS_TO_PASS tests green. If one must change, behavior change needs approval.
- Separate test strengthening from behavior change when risk is yellow or red.

### 12. Ratchet

- New logic without behavior test: blocker when risk is medium or high
- Changed-line coverage: project threshold or written exception
- Critical module mutation score: must not drop
- Flaky quarantined tests: count must not grow without owner and expiry
- Test weakening: zero without approval
- Skipped tests: count must not grow without owner and expiry

## Evidence

```text
Risk class:
FAIL_TO_PASS tests:
PASS_TO_PASS tests:
Commands run:
Coverage on changed logic:
Mutation result for critical modules:
Surviving mutants fixed or accepted:
Manual fault checks if no mutation tool:
Flaky tests touched:
Test weakening check:
Baseline debt recorded:
Residual risks:
```

## Anti-Patterns

- Coverage chasing with meaningless tests
- Mocking database, auth, and business logic in the same unit test
- Snapshot as only assertion for critical UI state
- Testing private implementation details that block refactor
- Huge end-to-end suite for logic that unit tests can prove faster
- Mutation testing whole repo every pull request without budget
- Updating snapshot without reading what changed
- Changing expected value to match buggy output

## Done Criteria

- FAIL_TO_PASS test fails before fix and passes after fix, or reason recorded
- PASS_TO_PASS regression tests pass
- Behavior cases for risk class are covered or exception recorded
- Assertions check value, state, side effect, or user outcome
- Coverage on changed logic meets threshold or exception recorded
- Critical logic mutation or manual fault check recorded
- Test weakening gate passes
- Residual risks named
