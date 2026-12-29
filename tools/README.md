# Tools

Main CLI:

```bash
python3 tools/os.py --help
```

Core commands:

```bash
python3 tools/os.py doctor --project /path/to/project
python3 tools/os.py audit --project /path/to/project --out /path/to/project/.engineering-os/audit
python3 tools/os.py run-gates --project /path/to/project --mode warn --with-native
python3 tools/os.py new-task --id TASK-001 --title "Fix checkout" --out .evidence
python3 tools/os.py handoff --pack .evidence/TASK-001 --phase phase-1 --from-role Implementer --to-role "Independent Reviewer" --actor-id agent-1
python3 tools/os.py new-adr --project /path/to/project --title "Use integer cents" --context "Float rounding bug" --decision "Store money as integer minor units" --tags database,money
python3 tools/os.py search-memory --project /path/to/project --query "money float"
python3 tools/os.py checkpoint create --project /path/to/project --phase PHASE-1
python3 tools/os.py stats --evidence .evidence
python3 tools/os.py check-evidence --pack .evidence/TASK-001
python3 tools/os.py init-schemas --root .
python3 tools/os.py validate --root .
```

Extended validation:

```bash
python3 tools/check_toolkit.py --root .
python3 tools/check_fixtures.py --root .
```

Agent eval:

```bash
python3 tools/agent_eval.py prompt --fixture broken-checkout --agent codex --out evals/agent-runs/codex-broken-checkout
python3 tools/agent_eval.py score --fixture broken-checkout --result evals/agent-runs/codex-broken-checkout/result.md
python3 tools/agent_eval.py summary --runs evals/agent-runs
```

Adapter install and drift check:

```bash
python3 tools/install_adapter.py --toolkit . --project /path/to/project --agent codex
python3 tools/install_adapter.py --project /path/to/project --check
```

Third-party registry update after audit decisions:

```bash
python3 tools/update_registry.py --root .
python3 tools/check_toolkit.py --root .
```

All tools use Python standard library only.
