# Quick Start

Add Engineering OS to your project in about 1 minute.

Engineering OS is a set of skills and rules for AI coding agents. It makes the agent audit existing projects before changing code, control code bloat, respect architecture boundaries, and prove work with evidence instead of claiming done.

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
First define product, users, business rules, domain model, API, database, auth, threat model, stack decision, design system, quality gates, and walking skeleton.
Do not build full app before approval.
```

More prompts: [How To Use](how-to-use.md).

## What Gets Created In Your Project

Freebuff and Codex example:

| File or folder | Purpose |
| --- | --- |
| `AGENTS.md` | Small Engineering OS pointer block. If the file already exists, your old text stays and the block is added between markers. |
| `.agents/skills/<name>/SKILL.md` | Copied Engineering OS skills. Freebuff loads them as `/skill:<name>`, for example `/skill:mode-router`. |
| `.engineering-os/adapter-manifest.json` | Hash list used for drift check. |

Other agents use their own pointer file and skill folder. Full table: [Adapters](../adapters/README.md).

The installer does not copy the whole toolkit into your app. Gates, evals, and third-party files stay in the toolkit clone.

## Check Install Later

From your project folder:

```bash
python3 ~/tools/engineering-os/tools/install_adapter.py check
```

If check fails, a copied skill file was changed or deleted. Review the change first. Only then reinstall with `--force`:

```bash
python3 ~/tools/engineering-os/tools/install_adapter.py freebuff --force
```

## Update Engineering OS

```bash
cd ~/tools/engineering-os
git pull

cd ~/projects/my-app
python3 ~/tools/engineering-os/tools/install_adapter.py freebuff
python3 ~/tools/engineering-os/tools/install_adapter.py check
```

Pull updates the toolkit. Reinstall refreshes copied skills in your project.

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
3. Delete `.engineering-os/adapter-manifest.json`.

## Common Confusion

- `~/tools/engineering-os` is the toolkit clone. Your app folder is the project. Install command runs inside the app folder.
- Do not copy the whole Engineering OS repo into your app.
- Freebuff project rules come from project `AGENTS.md`. Global `~/.AGENTS.md` is not touched.
- If `AGENTS.md` already exists, your old text stays. Engineering OS block is added between markers.
- One project can install more than one agent, but the manifest tracks the last install. Run `check` after each install if you switch agents often.
