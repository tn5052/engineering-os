# Quick Start

Add Engineering OS to your project in about 1 minute.

Engineering OS is a set of skills, playbooks, and gates for AI coding agents. It makes the agent audit existing projects before changing code, plan before large builds, control code bloat, respect architecture boundaries, and prove work with evidence instead of claiming done.

New here? Start with the [README](../README.md). Agent details are in [Adapters](../adapters/README.md). Daily prompts are in [How To Use](how-to-use.md).

## Before You Start

You need:

- Git
- Python 3.9 or newer
- One AI coding agent, for example Freebuff, Codex, Claude Code, Cursor, or Antigravity

Check:

```bash
git --version
python3 --version
```

No pip install is needed. The installer uses only Python standard library.

## Easiest Install: 1 Command (No Manual Clone)

Go to your project folder and run one line (change `codex` to `freebuff`, `claude`, `cursor`, `antigravity`, `copilot`, `opencode`, or `generic`):

```bash
cd ~/projects/my-app
curl -fsSL https://raw.githubusercontent.com/tn5052/engineering-os/main/install.sh | bash -s -- codex
```

Or install globally with `pipx`:

```bash
pipx install git+https://github.com/tn5052/engineering-os.git
cd ~/projects/my-app
eos install codex
```

After install, run everyday commands right inside your project (no toolkit path needed):

```bash
python3 .engineering-os/eos.py doctor
python3 .engineering-os/eos.py audit
python3 .engineering-os/eos.py gates --mode block --with-native
python3 .engineering-os/eos.py adr --title "Use integer cents" --context "Float rounding" --decision "BIGINT minor units"
python3 .engineering-os/eos.py memory --query "money"
python3 .engineering-os/eos.py checkpoint create --phase PHASE-1
python3 .engineering-os/eos.py stats
```

If you prefer manual cloning, follow Steps 1–3 below.

## Step 1: Clone Engineering OS Once

Clone it one time on your machine. This folder is the toolkit. It is not your app.

```bash
mkdir -p ~/tools
git clone https://github.com/tn5052/engineering-os.git ~/tools/engineering-os
```

Already cloned it before? Update instead:

```bash
cd ~/tools/engineering-os
git pull
```

## Step 2: Go To Your Project

Go to your own app project folder:

```bash
cd ~/projects/my-app
```

Replace `my-app` with your real project folder. This must be your app folder, not the `engineering-os` toolkit folder.

## Step 3: Install For Your Agent

Run one command. Change only the last word to your agent:

```bash
python3 ~/tools/engineering-os/tools/install_adapter.py freebuff
```

| Your agent | Last word |
| --- | --- |
| Freebuff | `freebuff` |
| Codex | `codex` |
| Claude Code | `claude` |
| Cursor | `cursor` |
| Google Antigravity | `antigravity` |
| GitHub Copilot | `copilot` |
| OpenCode | `opencode` |
| Any other agent | `generic` |

See all agents:

```bash
python3 ~/tools/engineering-os/tools/install_adapter.py list
```

Cloned Engineering OS somewhere else? Replace `~/tools/engineering-os` with your clone path. If the path has spaces, wrap it in quotes.

Windows PowerShell: use `python` instead of `python3`, and clone to `$HOME\tools\engineering-os`:

```powershell
python "$HOME\tools\engineering-os\tools\install_adapter.py" freebuff
```

## Step 4: Open Your Agent And Paste First Prompt

Existing project:

```text
Use Engineering OS existing-project-audit playbook in read-only mode.
Do not change app code yet.
First route: risk, playbook, skills, gates, evidence.
Then give inventory, baseline, findings with evidence, blind spots, and remediation waves.
```

New project:

```text
Use Engineering OS new-project playbook.
Phase 0 plan only. No Write or Edit.
First define product, users, business rules, domain model, API, database, auth, threat model, stack options, design system, quality gates, walking skeleton, and budget.
End with WAITING FOR APPROVAL.
```

More prompts: [How To Use](how-to-use.md).

## What Gets Created In Your Project

Freebuff and Codex example:

| File or folder | Purpose |
| --- | --- |
| `AGENTS.md` | Engineering OS block between markers, with runtime file map and hard approval gate. If the file already exists, your old text stays. |
| `.agents/skills/<name>/SKILL.md` | Copied Engineering OS skills. Freebuff loads them as `/skill:<name>`, for example `/skill:mode-router`. |
| `.engineering-os/playbooks/` | Playbooks the agent reads: new project, audit, feature, bug fix, cleanup, review, remediation, release. |
| `.engineering-os/core/` | Mode router and principles. |
| `.engineering-os/stack-packs/` | Stack-specific rules. |
| `.engineering-os/templates/` | Audit report, ledgers, scorecards, configs. |
| `.engineering-os/gates/` | Check scripts the agent can run in your project. |
| `.engineering-os/agents/` | Agent roles and access rules. |
| `.engineering-os/docs/how-to-use.md` | Daily prompts. |
| `.engineering-os/plan.md` | Plan and approval state. Starts as `status: draft`. Reinstall never overwrites it. |
| `.engineering-os/adapter-manifest.json` | Hash list used for drift check. |

Other agents use their own pointer file and skill folder. The `.engineering-os/` runtime pack is the same. Full table: [Adapters](../adapters/README.md).

Not copied: eval fixtures, third-party registry files, provenance, and toolkit tests. Those are toolkit maintenance files, not runtime files for your app.

Hard approval gate: new project, remediation, red risk, or expected change over 5 files or 300 lines means first reply is plan only, ending with `WAITING FOR APPROVAL`. Build starts only after explicit approval for a named phase, for example `APPROVED PHASE 1`.

## Check Install Later

From your project folder:

```bash
python3 ~/tools/engineering-os/tools/install_adapter.py check
```

If check fails, a copied skill or runtime file was changed or deleted. Review the change first. Only then reinstall with `--force`:

```bash
python3 ~/tools/engineering-os/tools/install_adapter.py freebuff --force
```

`--force` refreshes skills and runtime files. It does not overwrite `.engineering-os/plan.md`.

## Update Engineering OS

```bash
cd ~/tools/engineering-os
git pull

cd ~/projects/my-app
python3 ~/tools/engineering-os/tools/install_adapter.py freebuff
python3 ~/tools/engineering-os/tools/install_adapter.py check
```

Pull updates the toolkit. Reinstall refreshes copied skills and runtime files in your project.

## Optional: Short Command

Mac or Linux, add an alias to your shell profile:

```bash
alias eos="python3 ~/tools/engineering-os/tools/install_adapter.py"
```

Then install becomes:

```bash
cd ~/projects/my-app
eos freebuff
eos check
```

## Uninstall From A Project

Manual, 3 deletes:

1. Remove the Engineering OS block from your pointer file, between `<!-- engineering-os:start -->` and `<!-- engineering-os:end -->`.
2. Delete the copied skill folders listed in `.engineering-os/adapter-manifest.json`. Do not delete the whole `.agents/skills` folder if it also contains your own skills.
3. Delete the `.engineering-os/` folder. Back up `.engineering-os/plan.md` first if you want to keep plan or approval history.

## Common Confusion

- `~/tools/engineering-os` is the toolkit clone. Your app folder is the project. Install command runs inside the app folder.
- Do not copy the whole Engineering OS repo into your app. The installer copies skills plus the `.engineering-os/` runtime pack.
- Playbooks are in `.engineering-os/playbooks/` inside your project. Skills alone are not the full system.
- Freebuff project rules come from project `AGENTS.md`. Global `~/.AGENTS.md` is not touched.
- If `AGENTS.md` already exists, your old text stays. Engineering OS block is added between markers.
- One project can install more than one agent, but the manifest tracks the last install. Run `check` after each install if you switch agents often.
