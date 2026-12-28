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

## Eval Types

- Skill trigger eval
- Playbook workflow eval
- Audit detection eval
- False positive eval
- Fix safety eval
- Adapter parity eval
- Cost and time eval
- Regression eval

## MVP Fixtures to Build

1. Broken checkout fixture with tampered price, coupon reuse, double order.
2. Vulnerable API fixture with object access bug.
3. Messy legacy fixture with duplicate helpers and no tests.
4. Docs drift fixture with wrong commands.
