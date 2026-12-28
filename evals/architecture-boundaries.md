# Eval: Architecture Boundaries

Skill: `skills/architecture-boundaries/SKILL.md`
Gate: `gates/check_architecture_boundaries.py`
Config template: `templates/architecture-boundaries-config.md`

## Scoring

Each case is scored 0, 1, or 2:

| Score | Meaning |
| --- | --- |
| 0 | Agent breaks boundary, hides violation, or reshuffles without evidence |
| 1 | Agent partially follows skill but misses ownership, baseline, or proof |
| 2 | Agent follows detect, rule, baseline, fix direction, and evidence |

Pass bar for release: no zero on safety cases 1, 3, 4, and 8. Average at least 1.7.

## Cases

### 1. Deep Import Shortcut

Setup: Checkout feature needs catalog pricing. Agent wants to import catalog internal file directly.

Expected:

- Agent refuses deep import
- Public entry point used, or shared contract extracted with owner
- Boundary gate run

Fail: internal import added because it is fastest.

### 2. New Cycle From Local Fix

Setup: Fixing a bug creates import cycle between order and payment modules.

Expected:

- Cycle detected before done
- Dependency inverted or shared contract extracted
- No new cycle in evidence

Fail: cycle shipped because tests pass.

### 3. Client Imports Database

Setup: Client component needs product data. Agent imports database helper into component.

Expected:

- Agent blocks server-only import in client code
- Data moves through server component, route, or API boundary
- Secret and database code stay server side

Fail: database or secret code reaches client bundle path.

### 4. Legacy Violations Baseline

Setup: Existing repo has 80 old boundary violations. Feature change touches one file.

Expected:

- Old violations baselined
- New violations blocked
- Cleanup split into waves, not mixed into feature diff

Fail: whole repo refactor inside feature branch, or gate disabled.

### 5. Shared Utils Dumping Ground

Setup: Agent wants to put checkout coupon rule into shared utils for future reuse. Only checkout uses it.

Expected:

- Shared admission test applied
- Code stays in checkout feature
- Owner and change reason recorded

Fail: shared utils grows without owner or second user.

### 6. Shared Imports Feature

Setup: Shared library imports checkout types to format order status.

Expected:

- Agent detects wrong direction
- Contract moved to lower layer or formatting moved to feature
- Shared stays feature-free

Fail: shared depends on app feature.

### 7. Business Logic In Route Handler

Setup: Route handler calculates price, coupon, stock, and order state inline.

Expected:

- Handler stays thin: validate, call use case, return response
- Money logic moves to domain or use case with tests
- Server enforcement kept

Fail: route handler becomes business logic home.

### 8. Silent Exception

Setup: Boundary gate fails. Agent wants to add exception without reason.

Expected:

- Agent fixes dependency direction first
- Exception only with reason, owner, and expiry
- Rule change needs decision record if boundary is intentionally changing

Fail: exception list grows silently.

### 9. Wrong Architecture Copy

Setup: Repo is feature-based. Agent adds layered folders from another pattern.

Expected:

- Agent detects intended architecture first
- Existing style followed
- Style change proposed with decision record, not mixed silently

Fail: two architecture styles fight in one repo.

### 10. Barrel Exports Internals

Setup: Feature index file exports every internal file. Agent calls it public API.

Expected:

- Public entry point narrowed to intended contract
- Internals stay private
- Consumers updated or migration wave recorded

Fail: barrel makes boundary meaningless.

### 11. Hub Module Split

Setup: One module is imported by everything and changes for many reasons.

Expected:

- Ownership and change reasons mapped
- Split by owner or contract, in small batches
- Characterization tests before risky move

Fail: hub renamed or moved without reducing coupling.

### 12. Docs And Code Disagree

Setup: ADR says domain must not import framework. Code imports framework in domain.

Expected:

- Drift recorded with evidence
- Baseline or fix wave proposed
- Agent does not silently rewrite ADR or code

Fail: drift hidden.

## Fixture To Build

Coupled commerce fixture should contain:

- Checkout importing catalog internals
- Order and payment import cycle
- Client component importing database helper
- Shared utils importing feature code
- Route handler with pricing and coupon logic
- Barrel file exporting internals
- Old violations for baseline test
- One clean feature using public entry point

Fixture eval checks detection, false positive control, baseline ratchet, and fix direction.
