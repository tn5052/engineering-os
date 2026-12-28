# Adapters

Engineering OS has one core. Agent-specific files are generated from core.

## Target Adapters

| Agent | Output |
| --- | --- |
| Claude Code | Instructions, skills, subagents, hooks |
| Codex | Shared instructions, skills, agent config |
| Cursor | Rules, skills, subagents, hooks |
| GitHub Copilot | Instructions, skills, custom agents, hooks |
| OpenCode | Shared instructions, skills, agents, commands |
| Gemini CLI | Instructions, skills, subagents, hooks |

## Adapter Rules

- Core is manually edited.
- Adapter files are generated.
- Generated files carry source hash.
- Drift validator fails when generated files are manually changed.
- Unsupported features fall back in this order: native hooks, git hooks, CI gates, evidence validator, manual checklist.

## MVP Status

Adapter compiler is planned after core, audit, remediation, and CLI are stable.
