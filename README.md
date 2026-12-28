# Engineering OS

Engineering OS is a personal software engineering system for AI coding agents.

It is built for two cases:

1. New project: build correctly from day one.
2. Existing project: audit first, then fix in safe waves.

It also controls AI code bloat: reuse before writing, minimum necessary complexity, evidence before deletion, cleanup in small batches.
It also controls architecture drift: public entry points, one-way dependencies, baseline old violations, block new violations.
It also controls performance and accessibility: budgets per critical route, measured metrics, axe counts, keyboard proof.
It also controls design drift: tokens, components, states, responsive layout, focus, content consistency.
It also controls database and API risk: server-owned money and permission, object access, constraints, idempotency, pagination, migration safety.
It also controls test quality: green tests are not proof, tests must fail when behavior breaks.
It also controls token cost: smallest useful context, skill budget, model routing, summary before raw logs.

## Add To Your Project

Only 3 steps. Full guide: `docs/quick-start.md`.

```bash
cd /path/to/your/project
python3 "/path/to/engineering-os/tools/install_adapter.py" freebuff
```

Change `freebuff` to your agent: `codex`, `claude`, `cursor`, `antigravity`, `copilot`, `opencode`, or `generic`.

Then open the agent in your project and paste:

```text
Use Engineering OS. First route this task: new or existing, risk, playbook, skills, gates, evidence.
If existing project, audit read-only first. Do not change code yet.
```

Check install later, from your project folder:

```bash
python3 "/path/to/engineering-os/tools/install_adapter.py" check
```

## Core Rule

```text
AI proposes.
Tools measure.
Gates decide.
Evidence proves.
Human approves risk.
```

## What It Does

- Routes work to the right playbook.
- Classifies risk: green, yellow, red.
- Forces audit before change in existing projects.
- Prevents code bloat in new code and audits bloat in existing code.
- Enforces architecture boundaries with executable rules, public entry points, and baseline ratchet.
- Enforces performance and accessibility budgets with measured metrics and baseline ratchet.
- Enforces design system reuse, component states, responsive layout, and focus proof.
- Evaluates database and API safety before schema, endpoint, auth, webhook, or job change.
- Judges test strength: FAIL_TO_PASS, PASS_TO_PASS, assertion quality, mutation on critical logic.
- Runs deterministic gates for diff, scope, secrets, duplication, unused exports, debt, migration, dependency, and token budget.
- Tests itself with broken fixtures, clean control, and real agent eval scoring.
- Installs skills into agent layouts and checks adapter drift by hash.
- Tracks third-party skills as supply chain: audit, eval, pin, approve, or adapt pattern into core.
- Requires tests, verification, review, and evidence before done.
- Records findings, debt, blind spots, and residual risks.
- Prevents agents from weakening tests or doing big-bang rewrites.

## Repository Map

| Folder | Purpose |
| --- | --- |
| `core/` | Principles, mode router, schemas |
| `playbooks/` | New project, audit, feature, bug fix, code cleanup, review, remediation, release |
| `skills/` | Agent skills with trigger descriptions |
| `agents/` | Agent roles and access rules |
| `templates/` | Audit report, ledgers, scorecards, configs, skill drafts |
| `stack-packs/` | Next.js commerce, Python API, mobile, web, backend |
| `adapters/` | Agent install targets and drift rules |
| `gates/` | Deterministic checks |
| `tools/` | Stdlib-only CLI, fixture checker, agent eval, adapter installer, registry updater |
| `evals/` | Fixtures, skill evals, real agent runs |
| `third-party/` | Registry, proposals, audits, contribution loop |
| `docs/` | Quick start, master plan, how to use, research |
| `provenance/` | Source and license tracking |

## Quick Start

Validate toolkit:

```bash
python3 tools/os.py validate --root .
python3 tools/check_toolkit.py --root .
python3 tools/check_fixtures.py --root .
```

Run unit tests:

```bash
python3 -m unittest discover -s tests -v
```

Run project doctor:

```bash
python3 tools/os.py doctor --project /path/to/project
```

Create read-only audit inventory:

```bash
python3 tools/os.py audit --project /path/to/project --out /path/to/project/.engineering-os/audit
```

Install adapter into a project, simple way:

```bash
cd /path/to/your/project
python3 "/path/to/engineering-os/tools/install_adapter.py" freebuff
python3 "/path/to/engineering-os/tools/install_adapter.py" check
```

Run common gates:

```bash
python3 gates/check_diff_bloat.py --project /path/to/project --mode warn
python3 gates/check_scope.py --project /path/to/project --allow src tests
python3 gates/check_secrets.py --project /path/to/project
python3 gates/check_architecture_boundaries.py --project /path/to/project --require-config
python3 gates/check_performance_budget.py --project /path/to/project --require-config
python3 gates/check_duplication.py --project /path/to/project
python3 gates/check_unused_exports.py --project /path/to/project
python3 gates/check_debt_ratchet.py --project /path/to/project
python3 gates/check_migration_safety.py --project /path/to/project
python3 gates/check_dependency_change.py --project /path/to/project
python3 gates/check_token_budget.py --project /path/to/project --files AGENTS.md core/mode-router.md --max-tokens 12000
python3 gates/check_test_weakening.py /path/to/project
```

Create agent eval run:

```bash
python3 tools/agent_eval.py prompt --fixture broken-checkout --agent codex --out evals/agent-runs/codex-broken-checkout
python3 tools/agent_eval.py score --fixture broken-checkout --result evals/agent-runs/codex-broken-checkout/result.md
python3 tools/agent_eval.py summary --runs evals/agent-runs
```

Create task evidence pack:

```bash
python3 tools/os.py new-task --id TASK-001 --title "Fix checkout" --playbook bug-fix --risk red
python3 tools/os.py check-evidence --pack .evidence/TASK-001
```

## Status

Implemented:

- Mode router with playbook, risk, skills, stack pack, gates, approval, evidence
- New project, existing audit, remediation, feature, bug fix, code cleanup, review, release playbooks
- Core skills plus code bloat, architecture boundaries, performance accessibility, test quality, design system, database API evaluator, token cost control
- Stack packs: Next.js commerce, Python API, mobile, web, backend
- Gates: diff bloat, scope, secrets, test weakening, architecture boundaries, performance budget, duplication, unused exports, debt ratchet, migration safety, dependency change, token budget
- Eval fixtures: broken checkout, vulnerable API, messy legacy, docs drift, bloated AI, weak tests, coupled commerce, slow inaccessible commerce, clean control
- Fixture validator and agent eval prompt, score, summary tools
- Skill trigger eval matrix for every core skill
- Adapter installer for Freebuff, Antigravity, Claude Code, Codex, Cursor, Copilot, OpenCode, generic, with simple one-command install and drift check
- Third-party audits for Anthropic skills, Superpowers, Vercel React best practices, Context7, Cloudflare security audit, Cursor pstack
- Registry updater for audit decisions
- Evidence pack CLI, audit inventory CLI, toolkit validator, extended toolkit checker
- CI workflow template for validate, fixtures, tests, secret gate, token budget, adapter drift sample
- Unit tests for CLI, old gates, new gates, and new tools

Pending proof:

1. Run real agent evals and record scores in `evals/agent-runs/`.
2. Pin exact version or commit for any third-party item before `approved-optional`.
