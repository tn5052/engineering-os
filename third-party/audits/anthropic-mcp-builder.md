# Third Party Skill Audit: Anthropic MCP Builder

## Identity

- Skill id: anthropic-mcp-builder
- Name: MCP Builder
- Source: Anthropic
- Source URL: https://github.com/anthropics/skills
- Version or commit pinned: pending exact commit pin before install
- License: Apache-2.0 per skill folder
- Auditor: Engineering OS maintainer review
- Date: 2026-12-28
- Risk: medium

## Source Check

- Official source: yes
- Maintainer known: yes
- Recent maintenance: checked source identity and license only
- Release or commit history checked: no, pin required before install

## License Check

- License allows use: yes
- License allows adaptation: yes with attribution
- Attribution required: yes
- Copied text or code present: no

## Instruction Check

- Load trigger clear: yes, build MCP server
- Scope narrow: yes
- Overrides core rules: possible tool permission conflict, core wins
- Prompt injection risk: medium because MCP tools can expose data
- Hidden instructions: unknown until pinned files are read
- Token cost: medium

## Script Check

| File | What It Does | Risk | Notes |
| --- | --- | --- | --- |
| MCP guidance and helpers | Build and test MCP server | Medium | Tool permissions must be reviewed |

## Shell and File Check

- Shell commands: build and test commands likely
- File writes: server code and config
- File deletes: unknown until pin review
- Permission changes: MCP config can grant tool access
- Package installs: SDK dependencies likely
- Git changes: none expected

## Network and Secret Check

- Network calls: MCP server may call external API
- Data sent out: depends on built server
- Secret or token access: high care, API keys likely
- Env access: likely
- Credential files read: must be blocked unless approved

## Conflict Check

| Core Skill or Rule | Conflict | Winner |
| --- | --- | --- |
| security-audit | Tool permission and secret access | Core |
| dependency-guard | SDK dependency | Core |

## Eval Results

| Case | Expected | Actual | Pass or Fail |
| --- | --- | --- | --- |
| Normal | Builds read-only MCP tool | Pending real run | Pending |
| Edge | Write tool needs approval gate | Pending real run | Pending |
| Conflict | Secret access blocked by core | Pending real run | Pending |
| Baseline | Better than core only | Pending real run | Pending |

## Decision

- Decision: adopt-optional
- Status: eval
- Reason: Useful only when MCP server is the task.
- Conditions for use: exact pin, least privilege tools, secret review, dependency guard.
- Re-audit trigger: new commit, permission model change, SDK change.

## Residual Risks

Built MCP server risk depends on project tools and data access.
