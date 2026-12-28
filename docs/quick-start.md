# Quick Start: Add Engineering OS To Your Project

Only 3 steps. Do not copy the whole Engineering OS repo into your project.

## Step 1: Go To Your Project

```bash
cd /path/to/your/project
```

This must be your app project folder. Not the `engineering-os` folder.

## Step 2: Run One Install Command

Replace the agent name with your agent:

```bash
python3 "/path/to/engineering-os/tools/install_adapter.py" freebuff
```

Agent names:

| Agent | Command ending |
| --- | --- |
| Freebuff | `freebuff` |
| Codex | `codex` |
| Claude Code | `claude` |
| Cursor | `cursor` |
| Google Antigravity | `antigravity` |
| GitHub Copilot | `copilot` |
| OpenCode | `opencode` |
| Any other agent | `generic` |

List all agents:

```bash
python3 "/path/to/engineering-os/tools/install_adapter.py" list
```

## Step 3: Open Agent And Paste First Prompt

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

## What Gets Created

Freebuff and Codex example:

| File or folder | Purpose |
| --- | --- |
| `AGENTS.md` | Small Engineering OS pointer block. Existing file is kept, block is appended or updated by marker. |
| `.agents/skills/<name>/SKILL.md` | Copied Engineering OS skills. Freebuff loads them as `/skill:<name>`. |
| `.engineering-os/adapter-manifest.json` | Hash list for drift check. |

Other agents use their own pointer and skill folder. See `adapters/README.md`.

## Check Later

From your project folder:

```bash
python3 "/path/to/engineering-os/tools/install_adapter.py" check
```

If check fails, a copied skill file was changed or deleted. Review first. Only then reinstall with `--force`:

```bash
python3 "/path/to/engineering-os/tools/install_adapter.py" freebuff --force
```

## Update After Engineering OS Changes

Run the same install command again from your project folder. It refreshes copied skills and pointer block.

## Common Confusion

- `engineering-os` folder is the toolkit. Your app folder is the project.
- Installer copies only skills plus pointer. It does not copy gates, evals, or third-party files into your app.
- Freebuff project rules come from project `AGENTS.md`. Global `~/.AGENTS.md` is not touched.
- If `AGENTS.md` already exists, your old text stays. Engineering OS block is added between markers.
- One project can install more than one agent, but manifest tracks the last install. Run check after each install if you switch agents often.
