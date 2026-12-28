# Claude Code Entry Point

Read `AGENTS.md` first. It is the shared source of truth.

Then read:

1. `core/mode-router.md`
2. The selected playbook in `playbooks/`
3. One stack pack from `stack-packs/` when stack is known
4. Only the skills needed for the current task

Do not load every skill by default. Route first, then load the smallest useful set.
Run matching gates from `gates/` before claiming done.
Third-party skill loads only when registry status is `approved-optional` and `pinned_ref` exists.
