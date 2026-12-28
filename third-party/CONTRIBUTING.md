# Contributing Third Party Skills

This guide is for adding, auditing, evaluating, updating, or removing third party skills in Engineering OS.

Read [README.md](README.md) first. The loop is:

```text
Propose -> Audit -> Eval -> Decide -> Pin -> Optional use -> Feedback -> Update or remove
```

## Golden Rules

- No blind install.
- No unpinned version.
- No copied code or text without license check and credit.
- No skill approval without audit and eval.
- Core rules win on conflict.
- Unknown license, source, or version means not approved.

## 1. Propose a Skill

Create a proposal file:

```text
third-party/proposals/<skill-id>.md
```

Use the template:

```text
templates/third-party-skill-proposal.md
```

Add one entry to `third-party/registry.json` with:

```json
{
  "id": "example-skill",
  "name": "Example Skill",
  "type": "skill",
  "source": "Example",
  "source_url": "https://example.com/skill",
  "decision": "adopt-optional",
  "status": "proposed",
  "load_when": "Only when the task needs example work",
  "license": "pending",
  "pinned_ref": null,
  "risk": "unknown",
  "audit_file": null,
  "eval_cases": [],
  "conflicts_with": [],
  "contributed_by": "github-username",
  "last_checked": null
}
```

Proposal must answer:

- What problem does it solve?
- Which core skill or playbook is weak without it?
- When should it load, and when should it not load?
- Does it run scripts, shell, network, or file writes?
- What is the license?
- What version or commit was reviewed?

## 2. Audit a Skill

Create an audit file:

```text
third-party/audits/<skill-id>.md
```

Use the template:

```text
templates/third-party-skill-audit.md
```

Audit must check:

- Official source and maintainer
- License and attribution needs
- Exact version or commit
- Every script and shell command
- Network calls and data sent
- Secret, token, env, and credential access
- File delete, overwrite, and permission changes
- Instruction override or prompt injection risk
- Conflict with core skills
- Token cost and trigger quality

Update registry:

- `status`: `auditing`, then `eval` or `rejected`
- `license`: real license name
- `pinned_ref`: exact version or commit
- `risk`: `low`, `medium`, `high`, or `critical`
- `audit_file`: path to audit file
- `last_checked`: date in `YYYY-MM-DD`

## 3. Add Eval Cases

Each approved skill needs eval cases. Add case ids to `eval_cases` in registry.

Minimum cases:

| Case | Purpose |
| --- | --- |
| Normal | Skill helps on expected task |
| Edge | Skill handles hard or failure case |
| Conflict | Core rule wins over skill instruction |
| Baseline | Core only result compared with core plus skill |

Eval record must include:

- Task prompt
- Expected result
- Actual result
- Pass or fail
- Token or time cost if known
- Failure notes

Longer output is not proof. Better verified result is proof.

## 4. Decision

Maintainer sets one decision:

| Decision | Use when |
| --- | --- |
| `adopt-optional` | Skill is safe, pinned, and useful as-is |
| `adapt-patterns` | Method is good, but core should own the implementation |
| `optional-stack-pack` | Useful only for one stack |
| `tool-not-skill` | It is a tool or MCP, not a skill |
| `reject` | Unsafe, unlicensed, low value, or conflicting |

Approved optional use requires:

- `status: approved-optional`
- `pinned_ref` filled
- `audit_file` filled
- `eval_cases` not empty
- `license` not `pending`
- `last_checked` filled

## 5. Adapt a Pattern

If decision is `adapt-patterns`:

1. Credit source in proposal and audit.
2. Do not copy text or code unless license allows it.
3. Write core version in our own words and structure.
4. Add eval case for core version.
5. Set registry `status: adapted`.

## 6. Update a Skill

New version means new audit.

1. Set `status: pending-audit`.
2. Review changelog and diff from old pin to new pin.
3. Repeat script, network, secret, and conflict audit.
4. Repeat eval cases.
5. Update `pinned_ref` and `last_checked` only after pass.

Never auto-update during a user task.

## 7. Report a Problem

Open an issue or PR with:

- Skill id and pinned ref
- Task where it failed
- Evidence: command, output, screenshot, or diff
- Expected behavior
- Actual behavior
- Security impact if any

Security problem means status moves to `deprecated` or `removed` until re-audit passes.

## 8. Pull Request Checklist

- [ ] Proposal or audit file added
- [ ] Registry entry updated
- [ ] Source URL verified
- [ ] License checked
- [ ] Version or commit pinned
- [ ] Scripts audited
- [ ] Network and secret access checked
- [ ] Conflicts checked
- [ ] Eval cases added or updated
- [ ] No copied text or code without license and credit
- [ ] Toolkit validate and tests pass

Run before PR:

```bash
python3 tools/os.py validate --root .
python3 -m unittest discover -s tests -v
```
