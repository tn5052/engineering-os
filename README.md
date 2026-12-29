# Engineering OS

Skills, playbooks, and gates that make AI coding agents work like senior engineers: audit first, small diffs, no code bloat, evidence before done.

[Quick Start](docs/quick-start.md) · [How To Use](docs/how-to-use.md) · [Adapters](adapters/README.md) · [Gates](gates/README.md) · [Evals](evals/README.md) · [Third-Party Skills](third-party/README.md) · [Master Plan](docs/master-plan.md)

## What Is This?

Engineering OS is a toolkit you install into your project for your AI coding agent. It works for two cases:

1. **New project**: build correctly from day one, with architecture, database, API, design, and quality decisions before full build.
2. **Existing project**: audit first in read-only mode, then fix findings in safe small waves.

It controls the common AI coding failures: code bloat, duplicate helpers, dead code, architecture drift, slow and inaccessible UI, unsafe database and API logic, weak tests, secret leaks, and token waste.

Core rule:

```text
AI proposes.
Tools measure.
Gates decide.
Evidence proves.
Human approves risk.
```

## Install In 10 Seconds

You need Git and Python 3.9 or newer. No pip install needed.

### Option 1: 1-Line Install (Easiest)

Run inside your project folder (change `codex` to `freebuff`, `claude`, `cursor`, `antigravity`, `copilot`, `opencode`, or `generic`):

```bash
cd ~/projects/my-app
curl -fsSL https://raw.githubusercontent.com/tn5052/engineering-os/main/install.sh | bash -s -- codex
```

To use a fork or branch, set `EOS_REPO` / `EOS_BRANCH`. To update later:

```bash
curl -fsSL https://raw.githubusercontent.com/tn5052/engineering-os/main/install.sh | bash -s -- update
```

### Option 2: Global `eos` CLI (`pipx`)

```bash
pipx install git+https://github.com/tn5052/engineering-os.git
cd ~/projects/my-app
eos install codex
```

### Option 3: Manual Clone

```bash
mkdir -p ~/tools
git clone https://github.com/tn5052/engineering-os.git ~/tools/engineering-os
cd ~/projects/my-app
python3 ~/tools/engineering-os/tools/install_adapter.py freebuff
```

### Everyday Commands (Inside Your Project)

No toolkit path needed after install — `.engineering-os/eos.py` is shipped into your project automatically:

| Task | Command |
| --- | --- |
| Detect stack & commands | `python3 .engineering-os/eos.py doctor` |
| Run read-only audit | `python3 .engineering-os/eos.py audit` |
| Run matching gates (auto) | `python3 .engineering-os/eos.py gates --mode block --with-native` |
| Save an architecture decision | `python3 .engineering-os/eos.py adr --title "..." --context "..." --decision "..."` |
| Search past ADRs & lessons | `python3 .engineering-os/eos.py memory --query "money"` |
| Create phase git checkpoint | `python3 .engineering-os/eos.py checkpoint create --phase PHASE-1` |
| View telemetry scorecard | `python3 .engineering-os/eos.py stats` |

Then open your agent in the project and paste:

```text
Use Engineering OS. First route this task: new or existing, risk, playbook, skills, gates, evidence.
New project or large task: plan only, end with WAITING FOR APPROVAL.
Existing project audit: read-only first. Do not change code yet.
```

Full guide with update, check, uninstall, and Windows notes: [docs/quick-start.md](docs/quick-start.md).

## Supported Agents

| Agent | Install word | Pointer file | Skills folder |
| --- | --- | --- | --- |
| Freebuff | `freebuff` | `AGENTS.md` | `.agents/skills/` |
| Codex | `codex` | `AGENTS.md` | `.agents/skills/` |
| Claude Code | `claude` | `CLAUDE.md` | `.claude/skills/` |
| Cursor | `cursor` | `.cursor/rules/engineering-os.mdc` | `.cursor/skills/` |
| Google Antigravity | `antigravity` | `.agents/rules/engineering-os.md` | `.agents/skills/` |
| GitHub Copilot | `copilot` | `.github/muse-instructions.md` | `.github/skills/` |
| OpenCode | `opencode` | `AGENTS.md` | `.opencode/skills/` |
| Any other agent | `generic` | `ENGINEERING_OS.md` | `.engineering-os/skills/` |

Details, secondary agents, and drift rules: [adapters/README.md](adapters/README.md).

## What Gets Installed In Your Project

Skills plus the runtime pack the agent needs to read. Without the runtime pack, skills reference playbooks and core files that do not exist in your project.

| File or folder | Purpose |
| --- | --- |
| Pointer file, for example `AGENTS.md` | Engineering OS block between markers, with runtime file map and hard approval gate. Existing file text is kept. |
| Skills folder, for example `.agents/skills/` | Copied skills. Freebuff loads them as `/skill:<name>`. |
| `.engineering-os/playbooks/` | New project, audit, feature, bug fix, cleanup, review, remediation, release playbooks. |
| `.engineering-os/core/` | Mode router and principles. |
| `.engineering-os/stack-packs/` | Next.js commerce, Python API, mobile, web, backend packs. |
| `.engineering-os/templates/` | Audit report, ledgers, scorecards, configs, CI workflow template. |
| `.engineering-os/gates/` | Deterministic check scripts the agent can run in your project. |
| `.engineering-os/agents/` | Agent roles and access rules. |
| `.engineering-os/docs/how-to-use.md` | Daily prompts. |
| `.engineering-os/plan.md` | Plan, approval state, and phase git checkpoints. Starts as `status: draft`. Reinstall never overwrites it. |
| `.engineering-os/decisions/` & `lessons.jsonl` | Architect memory (numbered ADRs + searchable lesson index). Never overwritten on reinstall. |
| `.engineering-os/adapter-manifest.json` | Hash list for drift check. |

Not copied: eval fixtures, third-party registry files, provenance, and toolkit tests. Those are toolkit maintenance files, not runtime files for your app.

Hard approval gate: new project, remediation, red risk, or expected change over 5 files or 300 lines means first reply is plan only, ending with `WAITING FOR APPROVAL`. Build starts only after explicit approval for a named phase.

Check install later, from your project folder:

```bash
python3 ~/tools/engineering-os/tools/install_adapter.py check
```

## What It Controls

| Problem | Skill or system |
| --- | --- |
| Agent starts coding without routing or risk check | [mode-router](skills/mode-router/SKILL.md) |
| Existing project changed before audit | [existing-project-audit](skills/existing-project-audit/SKILL.md) |
| AI code bloat, duplicates, dead code | [code-bloat-control](skills/code-bloat-control/SKILL.md) |
| Deep imports, client importing server code, cycles | [architecture-boundaries](skills/architecture-boundaries/SKILL.md) |
| Slow pages, heavy images, keyboard and axe blockers | [performance-accessibility-gate](skills/performance-accessibility-gate/SKILL.md) |
| Inconsistent UI, one-off components, broken states | [design-system-gate](skills/design-system-gate/SKILL.md) |
| Client controlling price, role, stock, or owner | [database-api-evaluator](skills/database-api-evaluator/SKILL.md) |
| Green tests that prove nothing | [test-quality-gate](skills/test-quality-gate/SKILL.md) |
| Auth, IDOR, secrets, upload, webhook risk | [security-audit](skills/security-audit/SKILL.md) |
| Reading whole repo and burning tokens | [token-cost-control](skills/token-cost-control/SKILL.md) |
| Deterministic checks in CI | [gates/README.md](gates/README.md) |
| Blind installing third-party skills | [third-party/README.md](third-party/README.md) |

Daily flow:

```text
Route task
-> Plan
-> Approval gate
-> Reuse search
-> Build small slice
-> Simplify pass
-> Run matching gates
-> Verify real flow
-> Independent review
-> Evidence pack
```

Prompts for feature, bug fix, cleanup, audit, and remediation: [docs/how-to-use.md](docs/how-to-use.md).

## Documentation Map

| Doc | Use it when |
| --- | --- |
| [Quick Start](docs/quick-start.md) | First install, update, check, uninstall |
| [How To Use](docs/how-to-use.md) | Daily prompts for audit, feature, bug fix, cleanup |
| [Adapters](adapters/README.md) | Agent support table and install details |
| [Gates](gates/README.md) | CI checks: diff, scope, secrets, duplication, migration, token budget |
| [Evals](evals/README.md) | Broken fixtures and real agent scoring |
| [Third-Party Skills](third-party/README.md) | Registry, audits, contribution loop |
| [Stack Packs](stack-packs/README.md) | Next.js commerce, Python API, mobile, web, backend |
| [Master Plan](docs/master-plan.md) | Full system design and decisions |

## Repository Map

| Folder | Purpose |
| --- | --- |
| [core/](core/) | Principles, mode router, schemas |
| [playbooks/](playbooks/) | New project, audit, feature, bug fix, code cleanup, review, remediation, release |
| [skills/](skills/) | Agent skills with trigger descriptions |
| [agents/](agents/) | Agent roles and access rules |
| [templates/](templates/) | Audit report, ledgers, scorecards, configs, CI workflow |
| [stack-packs/](stack-packs/) | Stack-specific rules |
| [adapters/](adapters/) | Agent install targets and drift rules |
| [gates/](gates/) | Deterministic checks |
| [tools/](tools/) | Stdlib-only CLI, fixture checker, agent eval, adapter installer |
| [evals/](evals/) | Fixtures, skill evals, real agent runs |
| [third-party/](third-party/) | Registry, proposals, audits, contribution loop |
| [docs/](docs/) | Quick start, how to use, master plan, research |
| [provenance/](provenance/) | Source and license tracking |

## Update

```bash
cd ~/tools/engineering-os
git pull

cd ~/projects/my-app
python3 ~/tools/engineering-os/tools/install_adapter.py freebuff
python3 ~/tools/engineering-os/tools/install_adapter.py check
```

## Validate The Toolkit

For contributors and toolkit changes:

```bash
cd ~/tools/engineering-os
python3 tools/os.py validate --root .
python3 tools/check_toolkit.py --root .
python3 tools/check_fixtures.py --root .
python3 tools/os.py run-gates --project . --mode warn
python3 -m unittest discover -s tests -v
```

## Status

Implemented:

- Mode router, playbooks, core quality skills, stack packs
- Hard approval gate in pointer, mode router, and new-project playbook, with plan state file
- Gates for diff bloat, scope, secrets, test weakening, architecture, performance (measured + static), UI/UX & accessibility, database schema & query quality, duplication, unused exports, debt, migration, dependency, token budget, plus unified auto gate runner (`gates/run_gates.py` / `tools/os.py run-gates --with-native`)
- Executable team handoff protocol (`core/schemas/handoff.schema.json`, `tools/os.py handoff`) with enforced `Implementer != Independent Reviewer` separation of duties in `check-evidence`
- Architect memory (`tools/os.py new-adr`, `tools/os.py search-memory`), phase git checkpoints (`tools/os.py checkpoint`), and evidence telemetry scorecard (`tools/os.py stats`)
- Eval fixtures, fixture validator, agent eval prompt and scoring, skill trigger matrix
- Adapter installer for Freebuff, Codex, Claude Code, Cursor, Antigravity, Copilot, OpenCode, generic, with runtime pack install and drift check
- Third-party skill registry with audits and contribution loop
- CI workflow template

Pending proof:

1. Real agent eval scores in [evals/agent-runs/](evals/agent-runs/).
2. Exact pinned version or commit before any third-party item becomes `approved-optional`.
