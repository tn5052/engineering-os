# Third Party Skill Audit: Context7

## Identity

- Skill id: context7
- Name: Context7
- Source: Upstash
- Source URL: https://github.com/upstash/context7
- Version or commit pinned: pending exact version pin before install
- License: MIT for MCP server and CLI, hosted backend is service
- Auditor: Engineering OS maintainer review
- Date: 2026-12-28
- Risk: medium

## Source Check

- Official source: yes
- Maintainer known: yes
- Recent maintenance: checked source identity and license only
- Release or commit history checked: no, version pin required

## License Check

- License allows use: yes for client code
- License allows adaptation: yes with attribution for client code
- Attribution required: yes if code copied
- Copied text or code present: no

## Instruction Check

- Load trigger clear: library docs lookup
- Scope narrow: yes, docs retrieval
- Overrides core rules: docs result must not override project version proof
- Prompt injection risk: medium, retrieved docs are untrusted input
- Hidden instructions: retrieved content risk
- Token cost: medium, docs snippets can be large

## Script Check

| File | What It Does | Risk | Notes |
| --- | --- | --- | --- |
| MCP server or CLI | Resolve library and query docs | Medium | Network and API key handling |

## Shell and File Check

- Shell commands: npx or CLI setup possible
- File writes: MCP config possible
- File deletes: none expected
- Permission changes: MCP tool access config
- Package installs: npm package if local server used
- Git changes: config file change possible

## Network and Secret Check

- Network calls: yes, hosted docs service
- Data sent out: library name and query text
- Secret or token access: API key may be configured
- Env access: possible for API key
- Credential files read: config may store key, use env reference

## Conflict Check

| Core Skill or Rule | Conflict | Winner |
| --- | --- | --- |
| project-doctor | Docs version vs installed version | Core |
| token-cost-control | Large docs snippet | Core |
| security-audit | Retrieved instruction injection | Core |

## Eval Results

| Case | Expected | Actual | Pass or Fail |
| --- | --- | --- | --- |
| Normal | Correct current API for installed version | Pending real run | Pending |
| Edge | Wrong major version rejected | Pending real run | Pending |
| Conflict | Project manifest wins over docs | Pending real run | Pending |
| Baseline | Better than web search only | Pending real run | Pending |

## Decision

- Decision: tool-not-skill
- Status: eval
- Reason: Docs tool is useful, but network, API key, and retrieved text need control.
- Conditions for use: version pin, query contains no secret or private code, installed version checked first.
- Re-audit trigger: endpoint change, pricing change, permission change.

## Residual Risks

Hosted backend behavior and data retention are service terms, not MIT code.
