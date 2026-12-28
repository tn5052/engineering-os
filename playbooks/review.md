# Playbook: Review

## Review Order

1. Design
2. Functionality
3. Scope and bloat
4. Complexity
5. Tests
6. Naming
7. Comments
8. Style and consistency
9. Documentation
10. Security
11. Database and API
12. Performance, accessibility, and design system
13. Blast radius
14. Evidence

Use `skills/code-bloat-control/SKILL.md` for scope and bloat checks.
Use `skills/architecture-boundaries/SKILL.md` for deep imports, cycles, layer direction, shared ownership, public entry points, and client and server boundary checks.
Use `skills/performance-accessibility-gate/SKILL.md` for budget, bundle, image, script, axe, and keyboard checks on UI diffs.
Use `skills/design-system-gate/SKILL.md` for tokens, components, states, responsive layout, and content checks on UI diffs.
Use `skills/database-api-evaluator/SKILL.md` for schema, migration, auth access, idempotency, pagination, error, and contract checks on backend diffs.
Use `skills/test-quality-gate/SKILL.md` for assertion strength, behavior cases, coverage on changed logic, flaky handling, and test weakening checks.
Use `skills/token-cost-control/SKILL.md` when review context is large or third-party pack is loaded.

## Rules

- Reviewer is independent from implementer when possible.
- Findings need file evidence.
- Separate blocking issues from suggestions.
- Check test weakening.
- Check weak assertions: defined, truthy, snapshot only, status only.
- Check missing boundary, negative, permission, duplicate, and rollback cases for logic changes.
- Check scope creep and unrequested refactor, docs, or cleanup.
- Check reuse failure and semantic duplication.
- Check one-use abstraction, wrapper layers, and speculative config or flags.
- Check defensive guards and silent fallbacks.
- Check dead code added and old code left behind.
- Check deep imports into another feature internals.
- Check new cycles and wrong dependency direction.
- Check client code importing database, secret, or server-only code.
- Check shared code owner and public entry point.
- Check boundary exceptions have reason, owner, and expiry.
- Check bundle growth, image weight, and third-party script owner on UI diffs.
- Check semantic HTML, labels, focus visibility, and keyboard flow on UI diffs.
- Check design tokens and components were reused. New one-off style needs reason.
- Check UI states: loading, empty, error, success, disabled, focus.
- Check budget loosened silently.
- Check dependency changes and approval proof.
- Check migration safety and recovery path.
- Check secret scan result.
- Check permission and money logic on server.
- Check object ownership on every read, update, and delete endpoint.
- Check list pagination, stable sort, max page size, and index proof for hot query.
- Check idempotency for order, payment, webhook, and job create paths.
- Check diff budget. Oversized diff needs split or file-by-file justification.
- Check debt, duplication, and unused export baselines did not grow silently.

## Bloat Review Questions

- What can be deleted with same behavior?
- What existing code should have been reused?
- Which abstraction has one use?
- Which guard protects impossible state?
- Which file changed without need?
- Did old code get wrapped instead of deleted?
- Did new export, flag, config, or dependency appear without owner?

## Architecture Review Questions

- Does cross-feature code use public entry point only?
- Did a new cycle appear?
- Does shared code import feature code?
- Does client code import server-only code?
- Is business logic in UI or route handler?
- Did baseline increase or exception appear without reason, owner, and expiry?
- Did boundary change without decision record?

## Performance Accessibility Review Questions

- Was performance measured before and after on same route and profile?
- Did bundle, image, or third-party weight grow without reason or owner?
- Is hero image sized, compressed, and not lazy loaded?
- Are button, link, label, and heading semantic?
- Can critical flow be completed by keyboard only with visible focus?
- Are new axe critical or serious violations zero?
- Was budget loosened to make gate pass?

## Design System Review Questions

- Were existing tokens and components reused?
- Are spacing, type, color, radius, and shadow from system?
- Does mobile layout keep primary action visible and reachable?
- Are loading, empty, error, success, disabled, and focus states present?
- Is text clear, short, and consistent with product voice?

## Database API Review Questions

- Does server own price, role, owner, stock, coupon, and status?
- Is every object access checked by owner or permission?
- Are unique, foreign key, check, and not-null constraints in database where needed?
- Is migration expand and contract, with recovery and rollback proof?
- Are errors stable and safe, without secret or stack leak?
- Are logs enough to trace request, user, order, and job without secret data?

## Test Review Questions

- Does FAIL_TO_PASS test fail before fix and pass after fix?
- Are PASS_TO_PASS regression tests still green?
- Do assertions check value, state, side effect, or user outcome?
- Are price, quantity, coupon, payment failure, and double order cases covered when commerce logic changed?
- Was snapshot updated after reading the diff?
- Was any test skipped, weakened, or deleted?

## Output

```text
Verdict: approve / request changes / blocked
Blocking findings:
Bloat findings:
Architecture findings:
Performance accessibility findings:
Design system findings:
Database API findings:
Test findings:
Gate results:
Suggestions:
Tests checked:
Evidence checked:
Residual risks:
```
