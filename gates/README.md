# Gates

Deterministic checks that agents cannot bypass with prose.

| Gate | Purpose |
| --- | --- |
| `check_test_weakening.py` | Blocks added skip, only, and todo patterns in test files and deleted test files in git diff |
| `check_diff_bloat.py` | Reports diff files, added lines, net lines, new files, manifest changes, and risky added patterns. Warn mode by default, block mode for budgets and ignore directives |
| `check_architecture_boundaries.py` | Blocks new forbidden imports from `architecture-boundaries.json` config. Old violations can stay in baseline. Baseline must not grow silently |
| `check_performance_budget.py` | Blocks measured metrics over `performance-budget.json` budget or regressed beyond tolerance from baseline. Missing route or budgeted metric fails |
| `tools/os.py check-evidence` | Blocks incomplete evidence packs |
| `tools/os.py validate` | Validates toolkit structure and skill frontmatter |

Diff bloat gate examples:

```bash
python3 gates/check_diff_bloat.py --project . --mode warn
python3 gates/check_diff_bloat.py --project . --mode block --max-files 20 --max-added 1000 --max-net 800
python3 gates/check_diff_bloat.py --diff-file change.diff --json
```

Architecture boundaries gate examples:

```bash
python3 gates/check_architecture_boundaries.py --project /path/to/project --require-config
python3 gates/check_architecture_boundaries.py --project /path/to/project --write-baseline
python3 gates/check_architecture_boundaries.py --project /path/to/project --json
```

Config example: `templates/architecture-boundaries-config.md`.
Copy the JSON block to project root as `architecture-boundaries.json` and edit rules for the repo.

Performance budget gate examples:

```bash
python3 gates/check_performance_budget.py --project /path/to/project --require-config
python3 gates/check_performance_budget.py --project /path/to/project --write-baseline
python3 gates/check_performance_budget.py --project /path/to/project --json
```

Config and metrics example: `templates/performance-budget-config.md`.
Copy budget JSON to project root as `performance-budget.json`.
Project tools write measured values to `performance-metrics.json`.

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
- Architecture gate checks forbidden imports only. It does not detect cycles. Use dependency-cruiser, import-linter, ArchUnit, or stack tool for cycles when available.
- Architecture gate resolves relative imports and common `@/` and `~/` aliases to `src/`. Custom path aliases need explicit rules or stack tool.
- Architecture gate quality depends on config rules. Weak rules give weak proof. Use `skills/architecture-boundaries/SKILL.md`.
- Performance gate does not measure. Metrics quality depends on project tools, device profile, and route coverage. Use `skills/performance-accessibility-gate/SKILL.md`.
- Lab metrics are noisy. Use median of repeated runs and tolerance in config. Do not loosen budget to hide regression.
- Axe counts in metrics do not prove keyboard flow works. Manual keyboard check stays required for critical flows.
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
