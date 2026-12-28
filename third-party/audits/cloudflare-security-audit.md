# Third Party Skill Audit: Cloudflare Security Audit

## Identity

- Skill id: cloudflare-security-audit
- Name: Security Audit Skill
- Source: Cloudflare
- Source URL: https://github.com/cloudflare/security-audit-skill
- Version or commit pinned: not installed, pattern adapted
- License: MIT
- Auditor: Engineering OS maintainer review
- Date: 2026-12-28
- Risk: medium

## Source Check

- Official source: yes
- Maintainer known: yes
- Recent maintenance: checked source identity and license only
- Release or commit history checked: no

## License Check

- License allows use: yes
- License allows adaptation: yes with attribution
- Attribution required: yes if text or code copied
- Copied text or code present: no, core wording is original

## Instruction Check

- Load trigger clear: yes, security audit
- Scope narrow: medium, full audit workflow
- Overrides core rules: possible severity or scope conflict, core wins
- Prompt injection risk: medium, security audit reads untrusted code
- Hidden instructions: unknown until pinned files are read
- Token cost: high for full audit

## Script Check

| File | What It Does | Risk | Notes |
| --- | --- | --- | --- |
| Audit workflow files | Recon, hunting, verification, report | Medium | Read pinned scripts before install |

## Shell and File Check

- Shell commands: search and test commands likely
- File writes: audit reports and evidence files
- File deletes: unknown until pin review
- Permission changes: none expected
- Package installs: possible scanner dependencies
- Git changes: none expected in audit mode

## Network and Secret Check

- Network calls: must stay local unless approved
- Data sent out: no code or secret should leave project
- Secret or token access: audit may find secrets, must redact
- Env access: read only with approval and redaction
- Credential files read: high care

## Conflict Check

| Core Skill or Rule | Conflict | Winner |
| --- | --- | --- |
| security-audit | Finding proof and severity | Core |
| existing-project-audit | Audit scope and coverage ledger | Core |
| token-cost-control | Full audit cost | Core |

## Eval Results

| Case | Expected | Actual | Pass or Fail |
| --- | --- | --- | --- |
| Normal | Finds IDOR and client role issue | Pattern adapted in core | Pass pattern |
| Edge | False positive rejected with proof | Core verification rule | Pass pattern |
| Conflict | Core redaction rule wins | Core rule added | Pass pattern |
| Baseline | Better than core only | Pending real run | Pending |

## Decision

- Decision: adapt-patterns
- Status: adapted
- Reason: Strong audit structure, core keeps scope, redaction, and evidence rules.
- Conditions for use: external skill only after pin, script read, local-only rule, token budget.
- Re-audit trigger: install request, script change, network change.

## Residual Risks

External skill not installed or scored in real run yet.
