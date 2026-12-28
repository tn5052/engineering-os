---
name: code-quality-gate
description: Run senior-level code quality checks with real tools for format, lint, types, tests, coverage, dead code, duplication, code bloat, architecture boundaries, security scans, accessibility, and performance budgets. Use before finishing a feature, bug fix, refactor, cleanup, review, or release, and when setting up quality gates in new or existing projects.
---

# Code Quality Gate

Senior quality is not opinion. It is tool output, triage, fix, and evidence.

For bloat decisions, use `skills/code-bloat-control/SKILL.md`.
This skill runs the gate. Bloat control decides reuse, abstraction, deletion, and cleanup scope.

For architecture direction, use `skills/architecture-boundaries/SKILL.md`.
This skill runs the boundary check. Architecture boundaries decides ownership, public entry points, and dependency direction.

For performance and accessibility, use `skills/performance-accessibility-gate/SKILL.md`.
This skill runs the budget check. Performance accessibility gate decides budgets, device profile, and keyboard proof.

For test strength, use `skills/test-quality-gate/SKILL.md`.
This skill runs tests and coverage. Test quality gate judges whether tests actually catch bugs.

## Core Rules

- Detect stack and package manager first. Do not guess commands.
- Use project scripts first. Add tools only through dependency guard.
- Existing project: baseline first, ratchet second. No big-bang cleanup.
- Changed files first. Whole-repo debt goes to debt ledger.
- Never disable a rule, lower a threshold, add ignore, or weaken a test just to pass.
- Every ignore needs reason, owner, and expiry or issue link.
- Tool finding is not automatic truth. Confirm impact before fixing.
- Lines and tokens are size signals, not quality scores.
- No evidence, no done.

## Workflow

### 1. Detect

Read project files and record:

```text
Stack:
Package manager:
Format command:
Lint command:
Typecheck command:
Test command:
Coverage command:
Build command:
Dead code command:
Duplication command:
Diff bloat command:
Architecture boundary command:
Performance budget command:
Test weakening command:
Existing quality tools:
Missing quality tools:
Protected public surface:
```

Check files such as `package.json`, lockfiles, `tsconfig.json`, `biome.json`, ESLint config, Prettier config, `pyproject.toml`, `go.mod`, `Cargo.toml`, CI workflows, and existing verify recipe.

### 2. Baseline

For existing projects, run tools in report mode first.

Record baseline:

```text
Tool:
Command:
Exit code:
Finding count:
Source lines:
Duplicated lines percent:
Unused files, exports, dependencies:
Complexity hotspots:
Architecture violations by rule:
Cycle count:
Performance metrics per critical route:
Axe violations by impact:
New findings from this change:
Old findings:
Baseline file or debt ledger entry:
```

Old debt must not block small safe fixes forever. New debt must block.

### 3. Run the Gate

Run in this order:

1. Format check
2. Lint
3. Typecheck
4. Unit and logic tests
5. Test quality check: FAIL_TO_PASS, PASS_TO_PASS, assertion strength, behavior cases
6. Coverage on changed code
7. Test weakening check
8. Dead code and unused dependencies
9. Duplication check
10. Diff bloat check: files, added lines, net lines, risky added patterns
11. Architecture boundary check
12. Security scan: SAST, secrets, vulnerable dependencies
13. Accessibility check for UI: axe plus keyboard on critical flow
14. Performance and bundle budget for web
15. Build

Engineering OS gates:

```bash
python3 gates/check_diff_bloat.py --project . --mode warn
python3 gates/check_diff_bloat.py --project . --mode block --max-files 20 --max-added 1000 --max-net 800
python3 gates/check_architecture_boundaries.py --project . --require-config
python3 gates/check_performance_budget.py --project . --require-config
python3 gates/check_test_weakening.py .
```

Stop early only when failure makes later results meaningless. Still record skipped checks as blind spots.

### 4. Triage Findings

Classify each finding:

| Class | Meaning | Action |
| --- | --- | --- |
| Blocker | Security, data loss, broken build, failing test, type error in changed code | Fix before done |
| Major | Architecture violation, dead code added, duplication added, coverage drop on changed logic, speculative abstraction added | Fix or explicit debt approval |
| Minor | Style or naming in changed code | Fix if cheap |
| Baseline debt | Existed before change | Record, do not mix into feature diff |
| False positive | Tool is wrong | Prove it, narrow ignore with reason and expiry |

Dead-code findings are read root-first: unused files, then exports, then dependencies.
One wrong entry point can create a cascade of false findings. Fix entry configuration before deleting.

### 5. Fix

- Fix root cause, not tool symptom.
- Prefer deleting dead code over adding abstraction.
- Prefer existing component, function, or package over new duplicate.
- Keep diff small. Separate cleanup from behavior change.
- Re-run the failing tool plus nearby tests after fix.

### 6. Ratchet

Quality must not go down:

- New lint errors: zero
- New type errors: zero
- New secrets: zero
- New vulnerable dependencies: zero without approval
- Changed logic coverage: project threshold or higher
- Test weakening: zero without approval
- Critical module mutation score: must not drop
- Flaky quarantined tests: count must not grow without owner and expiry
- Duplication: must not increase, changed code starts near 3 percent threshold
- Dead code: must not increase
- New unused file or export: zero without reason
- New unused dependency: zero
- Cognitive complexity: project threshold, start near 15 per function
- New abstraction: admission test required
- New flag or config key: owner, expiry, deletion plan required
- Diff over budget: split or file-by-file justification
- Bundle size and performance budget: must not regress without approval
- New axe critical or serious violations: zero
- Keyboard blocker in critical flow: zero
- Architecture violations: must not increase
- New cycles: zero

For new projects, start strict. For existing projects, lock baseline and improve in waves.

### 7. Evidence

Evidence pack must include:

```text
Commands run:
Exit codes:
Baseline counts:
After counts:
Reuse searched:
Simplify pass result:
Diff files, added lines, net lines:
Architecture boundary result:
Performance accessibility result:
Test quality result:
New findings fixed:
Baseline debt recorded:
Ignores added with reason and expiry:
Checks skipped and why:
Residual risks:
```

## Tool Matrix

Use one tool per job. Do not install every tool.

### JavaScript and TypeScript

| Job | Preferred tools |
| --- | --- |
| Format and lint | Biome, or ESLint plus Prettier if project already uses them |
| Types | TypeScript strict mode, `tsc --noEmit` |
| Dead code | Knip |
| Duplication | jscpd |
| Architecture | dependency-cruiser |
| Tests and coverage | Vitest or Jest, Playwright for browser flows |
| Test strength | Stryker mutation testing on critical logic |
| Accessibility | Playwright with axe |
| Performance | Lighthouse CI, bundle budget |
| Security | Semgrep or CodeQL, Gitleaks, OSV-Scanner or Trivy |

### Python

| Job | Preferred tools |
| --- | --- |
| Format and lint | Ruff |
| Types | Pyright or mypy strict on critical modules |
| Tests and coverage | pytest with coverage |
| Test strength | mutmut or Cosmic Ray on critical logic |
| Dead code and dependencies | Vulture, deptry |
| Architecture | import-linter |
| Security | Semgrep, Bandit, pip-audit or OSV-Scanner, Gitleaks |

### Go

| Job | Preferred tools |
| --- | --- |
| Format | gofumpt or gofmt |
| Lint | golangci-lint |
| Dead code | staticcheck, deadcode |
| Tests | `go test ./...`, race detector for concurrent code |
| Security | govulncheck, Semgrep, Gitleaks |

### Rust

| Job | Preferred tools |
| --- | --- |
| Format | rustfmt |
| Lint | Clippy with warnings denied in CI |
| Tests | cargo test or cargo nextest |
| Test strength | cargo-mutants on critical logic |
| Dependencies | cargo-deny, cargo-audit, cargo-machete |

## Setup Rules for New Projects

- Add quality scripts on day one: format, lint, typecheck, test, build, quality.
- Add CI gate before first release.
- Pin tool versions.
- Keep config small and explain every non-default rule.
- Add pre-commit only for fast checks. Full gate runs in CI.
- Set bloat ratchet on day one: reuse, abstraction admission, diff budget, unused and duplication checks.
- Set architecture ratchet on day one: public entry points, cycle rule, client and server rule, shared direction rule.
- Set performance ratchet on day one: critical route budgets, axe check, keyboard check.
- Set test quality ratchet on day one: FAIL_TO_PASS, PASS_TO_PASS, changed-line coverage, test weakening gate.

## Setup Rules for Existing Projects

- Audit first. Baseline counts before config changes.
- Baseline architecture violations before turning boundary gate to block mode.
- Baseline performance metrics and axe counts before turning budget gate to block mode.
- Do not reformat whole repo in a feature branch.
- Turn on rules in waves: security and correctness first, style later.
- Use changed-files mode when whole-repo gate is red from old debt.
- Record debt ledger with owner and next wave.

## Anti-Patterns

- Installing five linters that fight each other
- Copying strict config from internet without understanding rules
- Fixing 500 old warnings inside a small bug fix
- Adding `any`, ignore comments, or disabled rules to silence tools
- Coverage percentage without logic tests
- Mutation score chasing on trivial code
- Performance score chasing without real user budget
- Security scanner output pasted without confirmation
- Line-count golf that hurts readability
- Deleting public API because static graph missed external use

## Done Criteria

- Gate commands run or skipped checks declared
- New findings fixed or approved as debt
- Baseline did not regress
- Reuse and simplify evidence recorded
- Architecture boundary evidence recorded
- Performance accessibility evidence recorded for UI change
- Test quality evidence recorded
- Evidence pack updated
- Residual risks named
