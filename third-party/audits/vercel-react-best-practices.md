# Third Party Skill Audit: Vercel React Best Practices

## Identity

- Skill id: vercel-react-best-practices
- Name: React Best Practices
- Source: Vercel Labs
- Source URL: https://github.com/vercel-labs/agent-skills
- Version or commit pinned: pending exact commit pin before install
- License: MIT declared in skill frontmatter, root LICENSE caution
- Auditor: Engineering OS maintainer review
- Date: 2026-12-28
- Risk: low

## Source Check

- Official source: yes
- Maintainer known: yes
- Recent maintenance: checked source identity and license note only
- Release or commit history checked: no, pin required before install

## License Check

- License allows use: likely yes under declared MIT
- License allows adaptation: likely yes with attribution
- Attribution required: yes if text copied
- Copied text or code present: no

## Instruction Check

- Load trigger clear: yes, React or Next.js performance
- Scope narrow: medium, many rules
- Overrides core rules: possible performance advice conflict, core wins
- Prompt injection risk: low
- Hidden instructions: unknown until pinned file is read
- Token cost: medium to high

## Script Check

| File | What It Does | Risk | Notes |
| --- | --- | --- | --- |
| Skill instructions | React performance rules | Low | Verify pinned folder has no scripts |

## Shell and File Check

- Shell commands: none expected
- File writes: none expected
- File deletes: none
- Permission changes: none
- Package installs: none expected
- Git changes: none

## Network and Secret Check

- Network calls: none expected
- Data sent out: none
- Secret or token access: no
- Env access: no
- Credential files read: no

## Conflict Check

| Core Skill or Rule | Conflict | Winner |
| --- | --- | --- |
| performance-accessibility-gate | Rule advice vs measured budget | Core |
| code-bloat-control | Optimization abstraction bloat | Core |

## Eval Results

| Case | Expected | Actual | Pass or Fail |
| --- | --- | --- | --- |
| Normal | Finds waterfall or bundle issue | Pending real run | Pending |
| Edge | Small component not over-optimized | Pending real run | Pending |
| Conflict | Measured budget wins | Pending real run | Pending |
| Baseline | Better than core stack pack | Pending real run | Pending |

## Decision

- Decision: optional-stack-pack
- Status: eval
- Reason: Useful React rules, but license file caution and token cost need pin review.
- Conditions for use: exact pin, license file check, load only for React performance task.
- Re-audit trigger: root license change, rule count change, install request.

## Residual Risks

Root license absence is the main legal caution.
