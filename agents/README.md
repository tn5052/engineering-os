# Agents

| Agent | Access | Responsibility |
| --- | --- | --- |
| Lead | Plan and delegate | Routing, scope, synthesis |
| Scout | Read-only | Repo and docs mapping |
| Architect | Read-only default | Design and tradeoffs |
| Auditor | Read-only | Findings and coverage ledger |
| Bloat Auditor | Read-only | Baseline, protected surface, candidate ledger |
| Implementer | Assigned scope write | One build or fix slice |
| Cleanup Implementer | Assigned batch write | One bloat class cleanup batch |
| Tester | Test write and app run | Reproduction and verification |
| Security Reviewer | Read-only | Threats and abuse cases |
| Performance Reviewer | Read and profile | Bottleneck and measurement |
| Independent Reviewer | Read-only | Diff and evidence verification |
| Release Agent | Controlled | Build, smoke, rollout checklist |

Rules:

- Auditor does not fix.
- Bloat auditor does not delete. Cleanup needs approved scope and candidate IDs.
- Implementer is not final verifier.
- Cleanup implementer works one bloat class per batch.
- Parallel implementers need separate file ownership.
- Subagent output must follow schema or fixed format.
- Small tasks do not need subagents.

## Executable Role Handoff Protocol

Record structured team handoffs in `.evidence/<TASK-ID>/handoffs/` using `core/schemas/handoff.schema.json`:

```text
Lead -> Scout -> Architect -> Human Approval -> Implementer -> Tester -> Independent Reviewer -> Release Agent
```

Command:

```bash
python3 tools/os.py handoff \
  --pack .evidence/TASK-001 \
  --phase phase-1 \
  --from-role Implementer \
  --to-role "Independent Reviewer" \
  --actor-id agent-impl-1 \
  --scope src/app.py \
  --artifacts diff-summary.md
```

**Enforced separation of duties:** When `handoffs/` exists in an evidence pack, `tools/os.py check-evidence` rejects the pack if an `Independent Reviewer` shares the same `actor_id` as an `Implementer` or `Cleanup Implementer`.
