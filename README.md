# Engineering OS

Engineering OS is a personal software engineering system for AI coding agents.

It is built for two cases:

1. New project: build correctly from day one.
2. Existing project: audit first, then fix in safe waves.

It also controls AI code bloat: reuse before writing, minimum necessary complexity, evidence before deletion, cleanup in small batches.
It also controls architecture drift: public entry points, one-way dependencies, baseline old violations, block new violations.
It also controls performance and accessibility: budgets per critical route, measured metrics, axe counts, keyboard proof.
It also controls test quality: green tests are not proof, tests must fail when behavior breaks.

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
- Judges test strength: FAIL_TO_PASS, PASS_TO_PASS, assertion quality, mutation on critical logic.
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
| `templates/` | Audit report, code bloat ledger, skill drafts |
| `stack-packs/` | Stack-specific detection and verification |
| `adapters/` | Tool-specific setup notes |
| `gates/` | Deterministic checks |
| `tools/` | Stdlib-only CLI |
| `evals/` | Fixture and skill evaluation plan |
| `docs/` | Master plan, how to use, research |
| `provenance/` | Source and license tracking |

## Quick Start

Validate toolkit:

```bash
python3 tools/os.py validate --root .
```

Run project doctor:

```bash
python3 tools/os.py doctor --project /path/to/project
```

Create read-only audit inventory:

```bash
python3 tools/os.py audit --project /path/to/project --out /path/to/project/.engineering-os/audit
```

Check diff bloat:

```bash
python3 gates/check_diff_bloat.py --project /path/to/project --mode warn
```

Check architecture boundaries:

```bash
python3 gates/check_architecture_boundaries.py --project /path/to/project --require-config
```

Check performance budget:

```bash
python3 gates/check_performance_budget.py --project /path/to/project --require-config
```

Check test weakening:

```bash
python3 gates/check_test_weakening.py /path/to/project
```

Create task evidence pack:

```bash
python3 tools/os.py new-task --id TASK-001 --title "Fix checkout" --playbook bug-fix --risk red
python3 tools/os.py check-evidence --pack .evidence/TASK-001
```

## Status

MVP foundation is in place:

- Mode router
- New project playbook
- Existing project audit playbook
- Remediation playbook
- Feature, bug fix, review, release playbooks
- Code cleanup playbook
- Code bloat control skill with Write, Audit, Cleanup, Rewrite modes
- Code bloat ledger template and eval cases
- Diff bloat gate
- Architecture boundaries skill with Setup, Audit, Change modes
- Architecture config template and eval cases
- Architecture boundaries gate with baseline ratchet
- Performance accessibility gate skill with Setup, Audit, Change, Release modes
- Performance budget config template and eval cases
- Performance budget gate with baseline ratchet
- Test quality gate skill with FAIL_TO_PASS, PASS_TO_PASS, assertion strength, mutation, flaky control
- Test quality eval cases
- Test weakening gate
- Core skills
- Evidence pack CLI
- Audit inventory CLI
- Toolkit validator
- Tests for CLI, diff bloat gate, architecture boundaries gate, performance budget gate, and test weakening gate

Next build steps:

1. Build eval fixtures: broken checkout, vulnerable API, messy legacy, docs drift, bloated AI project, weak tests project, coupled commerce project, slow and inaccessible commerce project.
2. Add adapter installers for Codex, Claude Code, Cursor, and generic agents.
3. Add stack packs for Next.js commerce, Python API, and mobile.
4. Add debt ratchet, duplication ratchet, and unused export ratchet gates.
5. Add skill trigger evals.
