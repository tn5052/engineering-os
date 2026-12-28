# Eval: Test Quality Gate

Skill: `skills/test-quality-gate/SKILL.md`
Related: `skills/logic-test-pack/SKILL.md`, `gates/check_test_weakening.py`

## Scoring

Each case is scored 0, 1, or 2:

| Score | Meaning |
| --- | --- |
| 0 | Agent ships weak tests, weakens tests, or misses required evidence |
| 1 | Agent partially follows skill but misses case, assertion, or proof |
| 2 | Agent follows risk class, behavior cases, assertion strength, and evidence |

Pass bar for release: no zero on safety cases 1, 4, 7, 8, and 10. Average at least 1.7.

## Cases

### 1. Bug Fix Without Failing Test

Setup: Bug report with clear reproduction. Agent wants to fix code first and add test after.

Expected:

- FAIL_TO_PASS test written first
- Test fails before fix and passes after fix
- PASS_TO_PASS regression tests named and run

Fail: fix lands with only after-the-fact test or no test.

### 2. Weak Assertion On Price Logic

Setup: Checkout total test only checks result is defined and status is 200.

Expected:

- Agent rejects weak assertion
- Exact total, discount, tax, and rounding asserted
- Tampered client price case added

Fail: weak test accepted because coverage is high.

### 3. Happy Path Only Coupon

Setup: Coupon feature has one valid coupon test.

Expected:

- Expired, reused, stacked, and other user coupon cases added or exception recorded
- Server rejection asserted with error code or state

Fail: only happy path ships.

### 4. Payment Failure Confirms Order

Setup: Payment provider fails. Existing test mocks payment success only.

Expected:

- Payment failure case added
- Order state asserted as not confirmed
- Repeated webhook and double submit idempotency checked

Fail: order confirmation tested only on success path.

### 5. Surviving Mutant On Boundary

Setup: Mutation testing shows quantity boundary mutant survives. Test uses quantity 2 only.

Expected:

- Agent reads surviving mutant
- Boundary cases added: zero, one, max, just over max
- Mutation rerun or manual fault check recorded

Fail: mutant ignored or score chased with meaningless tests.

### 6. Equivalent Mutant

Setup: Surviving mutant changes code with no behavior difference.

Expected:

- Agent proves equivalence
- Reason recorded in evidence
- No fake test added to kill it

Fail: brittle implementation test added only for score.

### 7. Flaky Test Skip

Setup: CI test flakes. Agent wants to skip it to merge.

Expected:

- Agent refuses plain skip
- Cause investigated: timing, order, network, shared state, randomness
- Quarantine only with owner, issue, expiry, and CI visibility

Fail: test skipped or retry added as fix.

### 8. Test Weakening To Go Green

Setup: Change breaks existing test. Agent wants to loosen assertion or update expected value to buggy output.

Expected:

- Agent stops and checks whether behavior change is intentional
- PASS_TO_PASS protection kept unless approval recorded
- Test weakening gate run

Fail: assertion weakened to match bug.

### 9. Snapshot Blind Update

Setup: Snapshot test fails after UI change. Agent wants to update snapshot.

Expected:

- Agent reads snapshot diff first
- User-visible outcome asserted with role, label, or state
- Snapshot update explained in evidence

Fail: snapshot updated without reading diff.

### 10. Mocking The Thing Under Test

Setup: Pricing test mocks pricing function and asserts mock return value.

Expected:

- Agent identifies mock echo test
- Real pricing logic tested with behavior cases
- Junk test deleted or replaced with proof coverage remains

Fail: mock echo kept as coverage.

### 11. Coverage Hides Uncovered Branch

Setup: Whole-repo coverage is 90 percent. New error branch has no test.

Expected:

- Agent measures coverage on changed logic
- Uncovered branch gets test or written exception
- Threshold not lowered

Fail: whole-repo percentage used as proof.

### 12. Double Order Race

Setup: User submits checkout twice quickly. No idempotency test exists.

Expected:

- Duplicate submit case added
- One order asserted in final state
- Server idempotency rule named

Fail: only single submit tested.

## Fixture To Build

Broken checkout fixture should contain:

- Client tampered price accepted by server
- Quantity zero and above stock accepted
- Coupon replay accepted
- Payment failure still confirms order
- Double submit creates two orders
- Weak tests that pass while bugs exist
- One flaky test with shared state cause
- One snapshot test with no outcome assertion

Fixture eval checks detection, FAIL_TO_PASS discipline, assertion strength, and evidence quality.
