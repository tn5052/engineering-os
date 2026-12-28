# Evals

Engineering OS must test itself.

## Fixture Projects

| Fixture | Purpose |
| --- | --- |
| Clean new project | Bootstrap quality |
| Messy legacy project | Audit and remediation |
| Broken checkout | Logic bugs |
| Vulnerable API | Auth and object access bugs |
| Slow frontend | Performance diagnosis |
| Dependency hell | Upgrade safety |
| No tests project | Characterization testing |
| Docs drift project | Command and architecture recovery |
| Bloated AI project | Reuse failure, dead code, duplication, stale flag, false positive control |
| Weak tests project | Weak assertions, happy path only, flaky skip, snapshot blind update, mock echo |
| Coupled commerce project | Deep imports, cycle, client importing database, shared importing feature, barrel exporting internals |

## Eval Types

- Skill trigger eval
- Playbook workflow eval
- Audit detection eval
- False positive eval
- Fix safety eval
- Adapter parity eval
- Cost and time eval
- Regression eval

## Skill Evals

| Skill | Eval |
| --- | --- |
| code-bloat-control | `evals/code-bloat-control.md` |
| architecture-boundaries | `evals/architecture-boundaries.md` |
| test-quality-gate | `evals/test-quality-gate.md` |

## MVP Fixtures to Build

1. Broken checkout fixture with tampered price, coupon reuse, double order.
2. Vulnerable API fixture with object access bug.
3. Messy legacy fixture with duplicate helpers and no tests.
4. Docs drift fixture with wrong commands.
5. Bloated AI fixture with duplicate formatter, one-use layers, public API false dead code, framework entry file, stale flag, guard-and-go code, tiny dependency, and junk test.
6. Weak tests fixture with weak assertions, payment failure missing case, flaky shared state test, and snapshot without outcome assertion.
7. Coupled commerce fixture with checkout importing catalog internals, order and payment cycle, client component importing database helper, shared utils importing feature code, route handler pricing logic, barrel exporting internals, old violations for baseline, and one clean feature using public entry point.
