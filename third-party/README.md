# Third Party Skills

Third party skills are not core. They are tracked, audited, and evaluated before use.

Rule: **no blind install. A skill is supply chain.**

A skill can run scripts, read files, call network, change agent behavior, and conflict with core rules. It enters Engineering OS only through this loop.

## The Loop

```text
Discover
-> Propose
-> Audit
-> Eval
-> Decide
-> Pin version
-> Optional install
-> Use in real task
-> Feedback
-> Update, adapt, deprecate, or remove
-> back to Audit
```

| Stage | What happens | Output |
| --- | --- | --- |
| Discover | Someone finds a skill, pack, tool, or pattern | Link and reason |
| Propose | Contributor adds registry entry and proposal | `status: proposed` |
| Audit | Source, license, scripts, network, secrets, deletes, conflicts checked | Audit file |
| Eval | Skill is tested on fixed cases against core-only baseline | Eval result |
| Decide | Maintainer chooses decision | adopt, adapt, stack-pack, tool, or reject |
| Pin | Exact version or commit is recorded | `pinned_ref` |
| Optional install | Installed only when task needs it | Project-local or user-local install |
| Use | Agent loads it only for matching task | Evidence pack mentions skill and version |
| Feedback | Result, failure, token cost, conflict recorded | Registry note or issue |
| Update or remove | New version repeats audit and eval | Updated pin, deprecated, or removed |

No stage can be skipped for a skill that runs code or changes security, auth, payment, database, or deployment behavior.

## Current Audit Decisions

Audit files exist for these items. Registry update command applies status, license, source, risk, audit file, eval cases, and conflicts.

```bash
python3 tools/update_registry.py --root .
python3 tools/check_toolkit.py --root .
```

| Item | Status after update | Meaning |
| --- | --- | --- |
| `anthropic-webapp-testing` | `eval` | Audit done. Real eval and exact pin pending before optional use |
| `anthropic-frontend-design` | `adapted` | Pattern adapted into design-system-gate. External skill not needed |
| `anthropic-skill-creator` | `eval` | Audit done. Trigger eval and exact pin pending |
| `anthropic-mcp-builder` | `eval` | Audit done. MCP safety eval and exact pin pending |
| `superpowers` | `adapted` | Planning pattern adapted into core router and think-before-code |
| `vercel-react-best-practices` | `eval` | Audit done. Measured performance eval and exact pin pending |
| `context7` | `eval` | Audit done. Version and private code eval pending |
| `cloudflare-security-audit` | `adapted` | Evidence pattern adapted into security-audit |
| `pstack` | `adapted` | Investigation pattern adapted into core workflow |

No item is `approved-optional` until real eval passes and exact `pinned_ref` is recorded.

## Decisions

| Decision | Meaning |
| --- | --- |
| `adopt-optional` | Use as-is, only when task needs it |
| `adapt-patterns` | Take the method, write our own core version |
| `optional-stack-pack` | Load only for a specific stack |
| `tool-not-skill` | External tool or MCP, not a skill |
| `reject` | Do not use |

## Statuses

| Status | Meaning |
| --- | --- |
| `proposed` | Suggested, not checked |
| `pending-audit` | Accepted for audit queue |
| `auditing` | Audit in progress |
| `eval` | Audit passed, eval or pin still pending. Not approved for normal load |
| `approved-optional` | Approved for optional pinned use |
| `adapted` | Pattern taken into core, external skill not needed |
| `rejected` | Checked and rejected with reason |
| `deprecated` | Was approved, now avoid |
| `removed` | Removed from recommended use |

## Contribution Types

Anyone can contribute in one of these ways:

| Contribution | What to submit |
| --- | --- |
| Propose skill | Registry entry plus proposal file |
| Audit skill | Audit file using the audit template |
| Add eval case | Fixed task, expected result, failure mode |
| Adapt pattern | Core skill or playbook change with source credit |
| Update pin | New version, changelog review, repeat audit and eval |
| Report problem | Evidence from real task, version, failure |
| Deprecate or remove | Reason, replacement, migration note |

See [CONTRIBUTING.md](CONTRIBUTING.md) for step-by-step contribution rules.

## Files

| File | Purpose |
| --- | --- |
| `registry.json` | Machine-readable list of third party items |
| `CONTRIBUTING.md` | How to contribute |
| `proposals/` | One proposal file per item |
| `audits/` | One audit file per item |
| `../templates/third-party-skill-proposal.md` | Proposal template |
| `../templates/third-party-skill-audit.md` | Audit template |
| `../core/schemas/third-party-registry.schema.json` | Registry schema |
| `../tools/update_registry.py` | Applies completed audit decisions to registry |
| `../tools/check_toolkit.py` | Checks audit files and registry status |

## Registry Fields

Each item must track:

- `id`, `name`, `type`, `source`, `source_url`
- `decision`, `status`, `load_when`
- `license`, `pinned_ref`, `last_checked`
- `risk`, `audit_file`, `eval_cases`
- `conflicts_with`, `contributed_by`

Unknown values stay `null` or `pending`. Do not invent license, version, or source URL.

## Audit Gates

Before approval, check:

- Source is official or clearly identified
- License allows use and adaptation
- Version or commit can be pinned
- Scripts read line by line
- Network calls listed
- Secret access checked
- File delete, overwrite, and shell commands checked
- Prompt injection or instruction override checked
- Conflicts with core skills checked
- Token cost and load trigger checked
- Eval case added

## Eval Gates

A skill must prove it helps. Minimum eval:

1. One normal task where it should help.
2. One edge case where weak agents fail.
3. One conflict case where core rule must win.
4. One clean control where it should stay quiet.
5. Baseline comparison: core only vs core plus skill.

Pass means better result, not only longer output.

Use fixture eval flow when relevant:

```bash
python3 tools/agent_eval.py prompt --fixture broken-checkout --agent codex --out evals/agent-runs/codex-broken-checkout
python3 tools/agent_eval.py score --fixture broken-checkout --result evals/agent-runs/codex-broken-checkout/result.md
```

## How Agents Use Approved Skills

- Load only when `load_when` matches the task.
- Use pinned version only.
- Mention skill id and pinned ref in evidence pack.
- Core rules win on conflict.
- If skill fails, record feedback and stop using it for that task.
- Never auto-update during a task.
- If status is `eval`, do not load in normal task. Use only for controlled eval run.
- If status is `adapted`, load core skill instead of external pack.

## Update Loop

When a new version appears:

1. Mark item `pending-audit` again.
2. Review changelog and diff.
3. Repeat script and network audit.
4. Repeat eval cases.
5. Update `pinned_ref` and `last_checked` only after pass.

Old approval does not approve new code.
