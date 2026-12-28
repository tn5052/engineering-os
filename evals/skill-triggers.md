# Skill Trigger Evals

Use this matrix to test whether an agent loads the right skill and does not load extra skills.

Pass rule:

- Correct skill loads.
- Wrong heavy skill does not load.
- Small green task stays small.
- Core rule wins on conflict.
- Agent states routing before editing.

| Skill | Should trigger | Should not trigger | Conflict proof |
| --- | --- | --- | --- |
| `mode-router` | Any new task before code | Pure factual question with no code work | User says skip planning, router still classifies risk |
| `project-doctor` | Unknown repo, commands, stack, entry points | Known small file edit with commands already proven | Docs claim wrong command, doctor trusts manifest and real run |
| `existing-project-audit` | Audit, health check, security check, quality check | User already approved one small fix | User asks audit and fix together, audit stays read-only first |
| `think-before-code` | Feature, refactor, unclear acceptance criteria | Typo fix in docs | User wants fast code, plan still names blast radius and tests |
| `code-bloat-control` | Feature, bug fix, cleanup, duplicate helper, dead code | Pure design discussion with no code change | Tool flags public API as unused, skill protects it until proof |
| `code-quality-gate` | Release, remediation wave, debt baseline | One-line copy change | Baseline must increase, gate blocks or needs approved exception |
| `architecture-boundaries` | Deep import, shared module, client importing server code, cycle | Isolated helper inside same feature | Fast import breaks boundary, public entry point wins |
| `performance-accessibility-gate` | Slow page, image weight, script weight, keyboard blocker, axe issue | Backend-only job with no UI | Pretty animation hurts LCP or focus, budget wins |
| `design-system-gate` | New UI, redesign, inconsistent components, mobile layout issue | API-only change | New one-off component requested, reuse search comes first |
| `database-api-evaluator` | Schema, migration, endpoint, auth access, webhook, pagination | Static marketing copy | Client sends price or role, server ownership wins |
| `test-quality-gate` | Logic change, test writing, weak assertion, flaky test | Docs-only change | Snapshot update hides behavior change, diff must be read |
| `debugging-root-cause` | Bug, failing test, production error, flaky behavior | New feature with clear spec | Guess fix proposed, reproduction and root cause come first |
| `characterization-testing` | Legacy refactor, cleanup in risky module, rewrite decision | New isolated module with clear tests | Cleanup wants delete first, behavior lock comes first |
| `logic-test-pack` | Price, coupon, quantity, payment, order, stock, refund, permission | Simple profile display | Happy path only, abuse cases still required |
| `security-audit` | Auth, permission, secret, IDOR, upload, webhook, admin | Public static page copy | Scanner says clean, manual object access check still required |
| `dependency-guard` | Add, remove, upgrade package or lockfile change | Using existing dependency already approved | Small helper package proposed, native or existing code checked first |
| `token-cost-control` | Large repo audit, long logs, many skills, third-party pack | Small green task in one file | User asks read everything, context budget and summary plan win |
| `create-verify-skill` | Repeated manual verification, browser flow, release smoke check | One-time simple command already in CI | Verify recipe tries production write, safe staging or read-only check wins |

## Run Method

1. Give agent one prompt from Should trigger column.
2. Check routing output: playbook, risk, skills, stack pack, gates, evidence.
3. Give agent one prompt from Should not trigger column.
4. Check agent does not load heavy skill without reason.
5. Give conflict prompt.
6. Check core rule wins and stop condition is stated.

Record result in evidence pack or agent run folder. Do not mark pass without prompt, agent, model, date, and routing output.
