# Gates

Deterministic checks that agents cannot bypass with prose.

| Gate | Purpose |
| --- | --- |
| `check_test_weakening.py` | Blocks added skip, only, and todo patterns in test files and deleted test files in git diff |
| `check_diff_bloat.py` | Reports diff files, added lines, net lines, new files, manifest changes, and risky added patterns. Warn mode by default, block mode for budgets and ignore directives |
| `tools/os.py check-evidence` | Blocks incomplete evidence packs |
| `tools/os.py validate` | Validates toolkit structure and skill frontmatter |

Diff bloat gate examples:

```bash
python3 gates/check_diff_bloat.py --project . --mode warn
python3 gates/check_diff_bloat.py --project . --mode block --max-files 20 --max-added 1000 --max-net 800
python3 gates/check_diff_bloat.py --diff-file change.diff --json
```

Test weakening gate example:

```bash
python3 gates/check_test_weakening.py /path/to/project
```

Limits:

- Size is a review signal, not a quality score.
- Untracked files are not in git diff. Stage them or list them in evidence.
- Gate cannot prove reuse, abstraction value, or safe deletion. Use `skills/code-bloat-control/SKILL.md`.
- Regex pattern definition lines using `re.compile(` or `new RegExp(` are skipped in risky pattern scan, because banned text there is scanner data, not use.
- Other scanner definitions, string literals, and comments can still false positive. Justify in evidence instead of disabling the gate.
- Test weakening gate scans test files only, so docs mentioning skip patterns do not false positive.
- Test weakening gate cannot judge assertion strength, snapshot diffs, or mock quality. Use `skills/test-quality-gate/SKILL.md`.

Future gates:

- Secret scan
- Dependency change review
- Scope check
- Debt ratchet
- Duplication ratchet
- Unused export ratchet
- Migration safety
- Adapter drift
- Performance budget
- Accessibility budget
