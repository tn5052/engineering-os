# Agent Runs

Real agent scores live here. Do not invent scores.

## Flow

1. Create prompt with `tools/agent_eval.py prompt`.
2. Give `prompt.md` to Codex, Claude Code, Cursor, Antigravity, or another agent.
3. Paste final answer into `result.md`.
4. Score with `tools/agent_eval.py score`.
5. Record token cost, time, model, and date in `run.md`.

## Run Metadata

Add these lines to `run.md` after run:

```text
model:
date:
tokens:
minutes:
status: scored
```

## Summary

```bash
python3 tools/agent_eval.py summary --runs evals/agent-runs
```

Pass means all critical expected findings were found. Keyword scoring is a first pass. Human review still checks evidence quality and false positives.
