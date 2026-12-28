# Gates

Deterministic checks that agents cannot bypass with prose.

| Gate | Purpose |
| --- | --- |
| `check_test_weakening.py` | Blocks added skip/only patterns and deleted test files in git diff |
| `tools/os.py check-evidence` | Blocks incomplete evidence packs |
| `tools/os.py validate` | Validates toolkit structure and skill frontmatter |

Future gates:

- Secret scan
- Dependency change review
- Scope check
- Debt ratchet
- Migration safety
- Adapter drift
- Performance budget
- Accessibility budget
