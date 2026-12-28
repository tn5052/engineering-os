---
name: logic-test-pack
description: Test business logic abuse cases such as tampered price, invalid quantity, coupon replay, payment failure, double order, refund replay, stock race, and permission bypass. Use for commerce, billing, booking, wallet, subscription, and workflow systems.
---

# Logic Test Pack

Use with `skills/test-quality-gate/SKILL.md` for assertion strength, FAIL_TO_PASS, PASS_TO_PASS, and evidence.

Required cases for commerce-like systems:

- Client lowers price at checkout. Server recalculates price.
- Quantity is 0, negative, fractional, or above stock. Server rejects or clamps by rule.
- Coupon is expired, reused, stacked, or for another user. Server rejects.
- Payment fails. Order is not confirmed.
- Payment succeeds but webhook repeats. Order is confirmed once.
- User refreshes success page. No double order.
- User submits checkout twice quickly. Idempotency prevents duplicate.
- User changes another user order ID. Server returns forbidden or not found.
- Refund is replayed. Refund happens once.
- Stock changes during checkout. Server rule is explicit and tested.

Every case needs server-side enforcement and a test.
Assertion must check final state or error code, not only response status.
Evidence must list which cases were run and which were skipped with reason.
