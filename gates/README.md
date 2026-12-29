# Gates

Deterministic checks that agents cannot bypass with prose.

| Gate | Purpose |
| --- | --- |
| `run_gates.py` | Auto-selects and runs matching gates based on changed files and project config, records skipped reasons, optionally runs installed native tools (`--with-native`), and writes `gate-report.json` + `commands.log` when `--evidence` is set |
| `check_ui_quality.py` | Static UI/UX and accessibility gate: blocks non-semantic `<div/span onClick>`, removed focus outlines, `<img>` missing `alt`; warns on hardcoded colors outside tokens and duplicate UI primitives |
| `check_db_quality.py` | Static database schema and query gate: blocks float money columns; warns on `CREATE INDEX` without `CONCURRENTLY`, `SELECT *`, unbounded `findMany()`, N+1 smells inside loops, and missing FK indexes |
| `check_perf_static.py` | Static frontend/backend performance gate: flags oversized image assets, `<img>` missing dimensions, heavy `moment`/`lodash` imports, blocking `<script>` tags, sync I/O in async code, and `requests` calls without `timeout=` |
| `check_hardcoded.py` | Static no-hardcoding gate: blocks machine-specific local paths (`/Users/...`, `/home/...`, `C:\Users\...`); warns on hardcoded localhost/API URLs and quoted IPv4 literals outside config/constants/env/token files |
| `check_test_weakening.py` | Blocks added skip, only, and todo patterns in test files and deleted test files in git diff |
| `check_diff_bloat.py` | Reports diff files, added lines, net lines, new files, manifest changes, and risky added patterns. Warn mode by default, block mode for budgets and ignore directives |
| `check_scope.py` | Blocks changed files outside approved scope prefixes |
| `check_secrets.py` | Scans text files for likely private keys, cloud keys, tokens, and generic secret assignments. Values are not printed |
| `check_architecture_boundaries.py` | Blocks new forbidden imports from `architecture-boundaries.json` config. Old violations can stay in baseline. Baseline must not grow silently |
| `check_performance_budget.py` | Blocks measured metrics over `performance-budget.json` budget or regressed beyond tolerance from baseline. Missing route or budgeted metric fails |
| `check_duplication.py` | Measures duplicated normalized code blocks and blocks percent over budget or baseline |
| `check_unused_exports.py` | Finds exports not referenced by other source files and blocks new unused exports over baseline |
| `check_debt_ratchet.py` | Counts open debt by severity from `debt-ledger.json` and blocks increase over `debt-baseline.json` |
| `check_migration_safety.py` | Flags destructive migration patterns unless `migration-approval.md` has approved, recovery, and rollback proof |
| `check_dependency_change.py` | Blocks manifest or lockfile change unless `dependency-approval.md` exists |
| `check_token_budget.py` | Estimates context tokens as chars divided by four and blocks over max budget |
| `tools/os.py check-evidence` | Blocks incomplete evidence packs |
| `tools/os.py validate` | Validates toolkit structure and skill frontmatter |
| `tools/check_toolkit.py` | Validates extended structure: fixtures, gates, stack packs, skill evals, third-party audits, registry status |

## Examples

Unified auto gate runner:

```bash
python3 gates/run_gates.py --project . --mode warn
python3 tools/os.py run-gates --project /path/to/project --mode block --allow src tests --evidence .evidence/TASK-001 --with-native
python3 gates/check_ui_quality.py --project /path/to/project --mode block
python3 gates/check_db_quality.py --project /path/to/project --mode block
python3 gates/check_perf_static.py --project /path/to/project --mode block
python3 gates/check_hardcoded.py --project /path/to/project --mode block
```

Diff, scope, secrets:

```bash
python3 gates/check_diff_bloat.py --project . --mode warn
python3 gates/check_diff_bloat.py --project . --mode block --max-files 20 --max-added 1000 --max-net 800
python3 gates/check_scope.py --project /path/to/project --allow src/checkout tests/checkout
python3 gates/check_secrets.py --project /path/to/project
```

Architecture and performance:

```bash
python3 gates/check_architecture_boundaries.py --project /path/to/project --require-config
python3 gates/check_architecture_boundaries.py --project /path/to/project --write-baseline
python3 gates/check_performance_budget.py --project /path/to/project --require-config
python3 gates/check_performance_budget.py --project /path/to/project --write-baseline
```

Bloat and debt ratchets:

```bash
python3 gates/check_duplication.py --project /path/to/project --write-baseline
python3 gates/check_duplication.py --project /path/to/project
python3 gates/check_unused_exports.py --project /path/to/project --write-baseline
python3 gates/check_unused_exports.py --project /path/to/project
python3 gates/check_debt_ratchet.py --project /path/to/project --write-baseline
python3 gates/check_debt_ratchet.py --project /path/to/project
```

Database, dependency, token:

```bash
python3 gates/check_migration_safety.py --project /path/to/project
python3 gates/check_dependency_change.py --project /path/to/project
python3 gates/check_token_budget.py --project /path/to/project --files AGENTS.md core/mode-router.md --max-tokens 12000
```

Test weakening:

```bash
python3 gates/check_test_weakening.py /path/to/project
```

Config examples:

- Architecture: `templates/architecture-boundaries-config.md`
- Performance: `templates/performance-budget-config.md`
- Design system: `templates/design-system-config.md`
- Token budget: `templates/token-budget-config.md`
- Database and API scorecard: `templates/database-api-scorecard.md`

## Limits

- Size is a review signal, not a quality score.
- Untracked files are not in git diff. Stage them or list them in evidence.
- Diff gate cannot prove reuse, abstraction value, or safe deletion. Use `skills/code-bloat-control/SKILL.md`.
- Regex pattern definition lines using `re.compile(` or `new RegExp(` are skipped in risky pattern scan, because banned text there is scanner data, not use.
- Other scanner definitions, string literals, and comments can still false positive. Justify in evidence instead of disabling the gate.
- Secret gate is pattern based. It does not prove no secret exists. Rotate first when real secret is found.
- Architecture gate checks forbidden imports only. It does not detect cycles. Use dependency-cruiser, import-linter, ArchUnit, or stack tool for cycles when available.
- Architecture gate resolves relative imports and common `@/` and `~/` aliases to `src/`. Custom path aliases need explicit rules or stack tool.
- Architecture gate quality depends on config rules. Weak rules give weak proof. Use `skills/architecture-boundaries/SKILL.md`.
- Performance gate does not measure. Metrics quality depends on project tools, device profile, and route coverage. Use `skills/performance-accessibility-gate/SKILL.md`.
- Lab metrics are noisy. Use median of repeated runs and tolerance in config. Do not loosen budget to hide regression.
- Axe counts in metrics do not prove keyboard flow works. Manual keyboard check stays required for critical flows.
- Duplication gate uses normalized blocks. Similar business rules with different names can still duplicate logic.
- Unused export gate is text based. Dynamic import, framework entry, public API, and generated code need protected surface review before deletion.
- Debt ratchet depends on honest ledger. Closing item without proof is gaming.
- Migration gate flags risky text. It does not prove backfill, lock time, or rollback works.
- Dependency gate checks approval file exists. Review still checks need, alternatives, license, size, security, and removal plan.
- Token gate estimates tokens. Use it for budget control, not billing truth.
- Test weakening gate scans test files only, so docs mentioning skip patterns do not false positive.
- Test weakening gate cannot judge assertion strength, snapshot diffs, or mock quality. Use `skills/test-quality-gate/SKILL.md`.
