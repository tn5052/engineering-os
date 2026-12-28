# Agents

| Agent | Access | Responsibility |
| --- | --- | --- |
| Lead | Plan and delegate | Routing, scope, synthesis |
| Scout | Read-only | Repo and docs mapping |
| Architect | Read-only default | Design and tradeoffs |
| Auditor | Read-only | Findings and coverage ledger |
| Implementer | Assigned scope write | One build or fix slice |
| Tester | Test write and app run | Reproduction and verification |
| Security Reviewer | Read-only | Threats and abuse cases |
| Performance Reviewer | Read and profile | Bottleneck and measurement |
| Independent Reviewer | Read-only | Diff and evidence verification |
| Release Agent | Controlled | Build, smoke, rollout checklist |

Rules:

- Auditor does not fix.
- Implementer is not final verifier.
- Parallel implementers need separate file ownership.
- Subagent output must follow schema or fixed format.
- Small tasks do not need subagents.
