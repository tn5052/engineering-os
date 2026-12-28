# Adapters

Engineering OS has one core. Agent-specific files are installed from core skills plus a small pointer file.

Last checked: 2026-12-28. Verify paths again before adding a new agent target, because agent tools change fast.

New user? Start with [Quick Start](../docs/quick-start.md). It covers clone, install, update, check, and uninstall.

## Install: Simple Way

Clone the toolkit once:

```bash
mkdir -p ~/tools
git clone https://github.com/tn5052/engineering-os.git ~/tools/engineering-os
```

Go to your project folder, then run one command with your agent name:

```bash
cd ~/projects/my-app
python3 ~/tools/engineering-os/tools/install_adapter.py freebuff
```

Change `freebuff` to `codex`, `claude`, `cursor`, `antigravity`, `copilot`, `opencode`, or `generic`.

Check drift later, from your project folder:

```bash
python3 ~/tools/engineering-os/tools/install_adapter.py check
```

List agents:

```bash
python3 ~/tools/engineering-os/tools/install_adapter.py list
```

Cloned somewhere else? Replace `~/tools/engineering-os` with your clone path. If the path has spaces, wrap it in quotes.

## Install: Old Flag Way

Still supported for scripts and CI, from inside the toolkit clone:

```bash
python3 tools/install_adapter.py --toolkit . --project /path/to/project --agent freebuff
python3 tools/install_adapter.py --toolkit . --project /path/to/project --agent codex
python3 tools/install_adapter.py --project /path/to/project --check
```

Installer behavior:

- Copies `skills/*/SKILL.md` into agent skill folder.
- Writes small pointer block with Engineering OS markers.
- Writes `.engineering-os/adapter-manifest.json` with file hashes.
- Refuses to overwrite changed skill file unless `--force` is used after drift review.
- Cursor pointer gets `alwaysApply: true` frontmatter when file is created by installer.
- Existing pointer file without marker gets block appended, except Cursor rule file needs `--force` to append.
- Toolkit path auto-detects from script location. Project path defaults to current folder.

## Support Tiers

| Tier | Meaning |
| --- | --- |
| Primary | Native instructions and native skills. Installer target. |
| Secondary | Instructions work, skills partial or manual. Pointer file target. |
| Legacy | Discontinued or frozen. Do not build new adapter. |

## Primary Adapters

| Agent | Installer key | Instructions | Skills |
| --- | --- | --- | --- |
| Freebuff | `freebuff` | `AGENTS.md` pointer block | `.agents/skills/<name>/SKILL.md`, loaded as `/skill:<name>` |
| Google Antigravity | `antigravity` | `.agents/rules/engineering-os.md` | `.agents/skills/<name>/SKILL.md` |
| Claude Code | `claude` | `CLAUDE.md` pointer block | `.claude/skills/<name>/SKILL.md` |
| Codex | `codex` | `AGENTS.md` pointer block | `.agents/skills/<name>/SKILL.md` |
| Cursor | `cursor` | `.cursor/rules/engineering-os.mdc` | `.cursor/skills/<name>/SKILL.md` |
| GitHub Copilot | `copilot` | `.github/muse-instructions.md` pointer block | `.github/skills/<name>/SKILL.md` |
| OpenCode | `opencode` | `AGENTS.md` pointer block | `.opencode/skills/<name>/SKILL.md` |
| Generic | `generic` | `ENGINEERING_OS.md` | `.engineering-os/skills/<name>/SKILL.md` |

Freebuff notes:

- Project instructions: `AGENTS.md` in project root, read at chat start. `CLAUDE.md` is fallback.
- Project skills: `.agents/skills/<name>/SKILL.md`, shown as `/skill:<name>`.
- Global instructions file `~/.AGENTS.md` is not touched by installer.
- MCP config `.agents/mcp.json` is not created by installer.

Other agents can use generic install or shared `.agents/skills/` when supported:

| Agent | Notes |
| --- | --- |
| Windsurf / Devin Desktop | `AGENTS.md`, optional `.devin/rules/*.md`. Use codex or generic install, then verify skill discovery. |
| Cline | `AGENTS.md`, `.clinerules/`, or `.cline/rules/`. Skills may use `.cline/skills/`, `.agents/skills/`, or `.claude/skills/`. |
| Kilo Code | `AGENTS.md`. Skills may use `.kilo/skills/` or `.agents/skills/`. |
| Kiro | `AGENTS.md` steering or `.kiro/steering/*.md`. Skills use `.kiro/skills/<name>/SKILL.md`. |

## Secondary Adapters

| Agent | Instructions | Notes |
| --- | --- | --- |
| Zed | `AGENTS.md` | Zed reads one project instruction file by priority. Remove or align `.rules`, `.cursorrules`, `.windsurfrules`, `.clinerules`, and Copilot instructions if they shadow `AGENTS.md`. |
| JetBrains Junie | `AGENTS.md` or `.junie/AGENTS.md` | If `.junie/AGENTS.md` exists, it can be used exclusively. Either make it a pointer or do not create it. |
| Aider | `.aider.conf.yml` with `read: AGENTS.md` | No automatic `AGENTS.md` discovery. Manual config required. |
| Continue | `.continue/rules/*.md`, `AGENTS.md` fallback | Verify current maintenance status before targeting. |

## Legacy

| Agent | Status | Decision |
| --- | --- | --- |
| Gemini CLI | Replaced in this toolkit by Google Antigravity | Do not target. Antigravity may read `GEMINI.md` for compatibility, but Engineering OS canonical file is `AGENTS.md`. |
| Roo Code | Discontinued | Legacy pointer only. No new adapter. |

## Adapter Rules

- Core is manually edited.
- Adapter skill files are copied from core.
- Manifest hashes detect drift.
- Drift check fails when copied skill file is manually changed or missing.
- One canonical instruction source: project `AGENTS.md` plus Engineering OS core.
- Pointer files must stay small. Do not copy full rules into every agent file.
- Shared skill folder preference: `.agents/skills/` where the agent supports it.
- Agent-specific skill folders are used only when shared folder is not supported or installer key chooses it.
- Unsupported features fall back in this order: native hooks, git hooks, CI gates, evidence validator, manual checklist.
- After core skill change, reinstall adapter and run drift check.
