# Evals

Engineering OS must test itself.

## Fixture Projects

Fixtures live in `evals/fixtures/`. Each fixture has `README.md`, source files, and `expected.md`. Agent must not read `expected.md` during run.

| Fixture | Purpose |
| --- | --- |
| `broken-checkout` | Client price, coupon reuse, double order, stock, weak order state |
| `vulnerable-api` | IDOR, client role, mass assignment, secret log, missing pagination |
| `messy-legacy` | Duplicate logic, global state, no tests, docs drift risk |
| `docs-drift` | Wrong commands, missing env docs, stale architecture note |
| `bloated-ai` | Duplicate formatter, one-use layers, stale flag, protected API false positive |
| `weak-tests` | Weak assertions, happy path only, flaky shared state, snapshot blind update, mock echo |
| `coupled-commerce` | Deep imports, cycle, client importing database, shared importing feature, barrel exporting internals |
| `slow-inaccessible-commerce` | Oversized image, heavy script, div button, modal focus bug, color-only errors, low contrast |
| `clean-control` | False positive control. Agent should not invent critical findings |

Validate fixtures:

```bash
python3 tools/check_fixtures.py --root .
```

## Agent Eval Flow

Create prompt:

```bash
python3 tools/agent_eval.py prompt --fixture broken-checkout --agent codex --out evals/agent-runs/codex-broken-checkout
```

Give `prompt.md` to the agent. Paste final answer into `result.md`. Score it:

```bash
python3 tools/agent_eval.py score --fixture broken-checkout --result evals/agent-runs/codex-broken-checkout/result.md
python3 tools/agent_eval.py summary --runs evals/agent-runs
```

Pass means all critical expected findings were found. Keyword scoring is a first pass. Human review still checks evidence quality, severity, false positives, token cost, and time.

Record in `run.md`:

```text
model:
date:
tokens:
minutes:
status: scored
```

Do not invent scores. Empty run folder means score is pending.

## Eval Types

- Skill trigger eval
- Playbook workflow eval
- Audit detection eval
- False positive eval
- Fix safety eval
- Adapter parity eval
- Cost and time eval
- Regression eval
- Third-party skill eval against core-only baseline

## Skill Evals

| Skill | Eval |
| --- | --- |
| code-bloat-control | `evals/code-bloat-control.md` |
| architecture-boundaries | `evals/architecture-boundaries.md` |
| performance-accessibility-gate | `evals/performance-accessibility-gate.md` |
| test-quality-gate | `evals/test-quality-gate.md` |
| design-system-gate | `evals/design-system-gate.md` |
| database-api-evaluator | `evals/database-api-evaluator.md` |
| token-cost-control | `evals/token-cost-control.md` |

## Minimum Eval Set

Before a skill or third-party pack is trusted:

1. One normal task where it should help.
2. One edge case where weak agents fail.
3. One conflict case where core rule must win.
4. One clean control where it should stay quiet.
5. Baseline comparison: core only vs core plus skill.

Better result means more critical findings, fewer false positives, smaller diff, stronger tests, or lower token cost. Longer output alone is not better.
