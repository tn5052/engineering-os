---
name: test-quality-gate
description: Judge whether tests actually catch bugs using behavior cases, assertion strength, coverage on changed logic, mutation testing for critical code, flaky test control, and test-weakening checks. Use when writing tests, fixing bugs, changing logic, reviewing AI-generated tests, or before release.
---

# Test Quality Gate

Green tests are not proof. Tests must fail when behavior breaks.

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

## Core Rules

- Bug fix needs a failing test first when practical: FAIL_TO_PASS.
- Existing behavior needs regression protection: PASS_TO_PASS.
- Coverage is a floor, not a goal.
- Critical logic needs mutation testing or equivalent fault checks.
- Never weaken, skip, or delete tests to make CI green.
- Flaky test is a defect with owner and expiry.
- Test data must show intent. Random data needs seed and reason.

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

### 2. Check Behavior Cases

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

### 3. Check Assertion Strength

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

### 4. Coverage On Changed Logic

- Measure coverage for changed files or changed lines when tool supports it.
- Uncovered changed branch needs test or written reason.
- Whole-repo coverage percentage must not hide uncovered new logic.
- Generated code, config, and pure type files may be excluded with reason.

### 5. Mutation Testing

Use mutation testing on critical modules, not whole repo by default.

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

### 6. Flaky Test Control

- Reproduce flake or record evidence: timing, order, network, shared state, randomness.
- Fix cause: isolation, deterministic clock, seeded random, stable selector, proper wait.
- Quarantine only with owner, issue, expiry, and CI visibility.
- Retry is a signal, not a fix.

### 7. Test Weakening Check

Block or flag:

- Added skip, only, todo on existing tests
- Deleted test files
- Assertion removed or loosened
- Snapshot updated without explanation
- Mock added to hide integration failure
- Threshold lowered

Use gates/check_test_weakening.py when available.

### 8. Ratchet

- New logic without behavior test: blocker when risk is medium or high
- Changed-line coverage: project threshold or written exception
- Critical module mutation score: must not drop
- Flaky quarantined tests: count must not grow without owner and expiry
- Test weakening: zero without approval

## Evidence

```text
Risk class:
FAIL_TO_PASS tests:
PASS_TO_PASS tests:
Commands run:
Coverage on changed logic:
Mutation result for critical modules:
Surviving mutants fixed or accepted:
Flaky tests touched:
Test weakening check:
Residual risks:
```

## Skill Eval Cases

The skill works if the agent:

- Writes a failing reproduction test before fixing a bug
- Rejects truthy-only assertions for price logic
- Finds a surviving mutant and adds the missing boundary case
- Refuses to skip a flaky test without owner and expiry
- Keeps PASS_TO_PASS regression tests green

## Anti-Patterns

- Coverage chasing with meaningless tests
- Mocking database, auth, and business logic in the same unit test
- Snapshot as only assertion for critical UI state
- Testing private implementation details that block refactor
- Huge end-to-end suite for logic that unit tests can prove faster
- Mutation testing whole repo every pull request without budget
