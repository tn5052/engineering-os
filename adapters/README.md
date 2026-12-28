# Adapters

Engineering OS has one core. Agent-specific files are generated from core.

Last checked: 2026-12-28. Verify paths again before building the adapter compiler, because agent tools change fast.

## Support Tiers

| Tier | Meaning |
| --- | --- |
| Primary | Native instructions and native skills. Adapter compiler target. |
| Secondary | Instructions work, skills partial or manual. Pointer file target. |
| Legacy | Discontinued or frozen. Do not build new adapter. |

## Primary Adapters

| Agent | Instructions | Skills | Adapter Output |
| --- | --- | --- | --- |
| Google Antigravity | `AGENTS.md`, optional `.agents/rules/*.md` | `.agents/skills/<name>/SKILL.md` | Rules, skills, workflows as skills |
| Claude Code | `CLAUDE.md` pointer to `AGENTS.md` | `.claude/skills/<name>/SKILL.md` | Instructions, skills, subagents, hooks |
| Codex | `AGENTS.md` | `.agents/skills/<name>/SKILL.md` | Instructions, skills, agent config |
| Cursor | `AGENTS.md` or `.cursor/rules/*.mdc` | `.agents/skills/` or `.cursor/skills/` | Rules, skills, subagents, hooks |
| GitHub Copilot | `AGENTS.md` or `.github/copilot-instructions.md` | `.github/skills/`, `.agents/skills/`, or `.claude/skills/` | Instructions, skills, custom agents, hooks |
| OpenCode | `AGENTS.md` | `.opencode/skills/`, `.agents/skills/`, or `.claude/skills/` | Instructions, skills, agents, commands |
| Windsurf / Devin Desktop | `AGENTS.md`, optional `.devin/rules/*.md` | Agent skills where supported | Rules, skills, hooks |
| Cline | `AGENTS.md`, `.clinerules/`, or `.cline/rules/` | `.cline/skills/`, `.agents/skills/`, or `.claude/skills/` | Rules, skills, MCP config |
| Kilo Code | `AGENTS.md` | `.kilo/skills/` or `.agents/skills/` | Rules, skills, agents |
| Kiro | `AGENTS.md` steering or `.kiro/steering/*.md` | `.kiro/skills/<name>/SKILL.md` | Steering, skills, hooks, specs |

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
- Adapter files are generated.
- Generated files carry source hash.
- Drift validator fails when generated files are manually changed.
- One canonical instruction source: project `AGENTS.md` plus Engineering OS core.
- Pointer files must stay small. Do not copy full rules into every agent file.
- Shared skill folder preference: `.agents/skills/` where the agent supports it.
- Agent-specific skill folders are generated only when shared folder is not supported.
- Unsupported features fall back in this order: native hooks, git hooks, CI gates, evidence validator, manual checklist.

## MVP Status

Adapter compiler is planned after core, audit, remediation, and CLI are stable. Manual pointer files are the current supported install. See `docs/how-to-use.md`.
