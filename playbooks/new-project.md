# Playbook: New Project

Installed path note: in a user project this file lives at `.engineering-os/playbooks/new-project.md`. References to `core/`, `playbooks/`, `stack-packs/`, `templates/`, `gates/`, and `agents/` resolve under `.engineering-os/`. Skills resolve in the agent skill folder, for example `.agents/skills/<name>/SKILL.md`.

## Trigger

User has an idea, empty repo, or wants a new website, app, API, or tool.

## Inputs

- Problem
- Users
- Business rules
- Constraints
- Integrations
- Data sensitivity
- Success metrics
- Non-goals

## Step 0: Plan Approval Gate

New project work starts with plan only. No Write, Edit, package install, migration, or code generation in the first reply.

Plan output must cover: product, users, business rules, domain model, API contracts, database model, auth and permissions, threat model, stack options with recommendation, design system, performance and accessibility budgets, quality gates, walking skeleton, file and line budget, risks, and open questions.

End the plan reply with exactly: `WAITING FOR APPROVAL`

Build starts only after explicit user approval for a named phase, for example `APPROVED PHASE 1`. Approval for the walking skeleton is not approval for the full app. If the same prompt contains plan-only instructions and a build spec, the stricter instruction wins: plan only, spec is context.

`.engineering-os/plan.md` status must be approved before build. Change status only after explicit user approval.

## Steps

1. Discover product and users.
2. Define domain model and business rules.
3. Design user flows.
4. Design API contracts with database-api-evaluator Design mode.
5. Design database model, ownership, indexes, and migration rule.
6. Design auth and permission model.
7. Threat model sensitive flows.
8. Choose stack with decision record and load one stack pack.
9. Bootstrap repo, commands, CI, templates, quality gates, and verify recipe.
10. Set bloat ratchet on day one: reuse rule, abstraction admission, diff budget, duplication and unused checks.
11. Set architecture boundaries on day one: style decision, public entry points, cycle rule, feature internal rule, client and server rule, shared direction rule.
12. Set design system on day one: tokens, components, states, responsive rules, focus rule, content rules.
13. Set performance and accessibility budgets on day one: critical routes, device and network profile, bundle and image budget, axe and keyboard check.
14. Set token budget for agent context: core rules, skill load rule, context pack limit.
15. Build walking skeleton: smallest real end-to-end flow. Only after approved phase (create checkpoint with `tools/os.py checkpoint create`).
16. Build features in vertical slices. One approved phase at a time.
17. Run simplify pass on every diff and run `tools/os.py run-gates --project . --mode block --with-native`.
18. Verify each slice with tests and real artifact checks.
19. Record team handoffs (`tools/os.py handoff`) and independent review (reviewer `actor_id` must differ from implementer).
20. Record key architecture decisions (`tools/os.py new-adr`) and validate evidence pack.

Use `skills/code-bloat-control/SKILL.md` in Write mode for every slice.
Use `skills/architecture-boundaries/SKILL.md` in Setup mode before folder structure hardens.
Use `skills/performance-accessibility-gate/SKILL.md` in Setup mode before design system hardens.
Use `skills/design-system-gate/SKILL.md` in Setup mode before UI patterns multiply.
Use `skills/database-api-evaluator/SKILL.md` in Design mode before schema and API harden.
Use one pack from `stack-packs/` after stack decision.

## Required Artifacts

- Product brief
- Domain model
- Architecture context diagram
- Container diagram
- Architecture boundary config
- Design system config
- Performance budget config
- Database model and scorecard
- API contracts
- Threat model
- Decision records
- Verify recipe
- Quality gate config
- Token budget config
- First walking skeleton

## Rules

- No build before explicit phase approval.
- No generic layers before real need.
- No shared Utils dumping ground.
- Cross-feature code goes through public entry point, not internals.
- Client code must not import database, secret, or server-only code.
- Client must not control price, role, owner, stock, coupon, or order status.
- Semantic HTML and visible focus are design system rules from day one.
- Every component needs states that match its use: loading, empty, error, success, disabled, focus.
- No third-party script without owner, purpose, and weight budget.
- No dependency without dependency guard.
- No flag or config key without owner and expiry.
- Reuse design system and project code before creating new component or helper.
- Never hardcode URLs, ports, local paths, secrets, or config values inline; reuse existing env/config/constants/tokens or define them in the proper layer.
- Generated files are regenerated, not hand copied.

## Stop Conditions

- No explicit approval for the current phase
- Approved file or line budget would be crossed
- Instructions conflict and stricter reading is still unclear
- Business rule unclear for money, auth, or permissions
- Stack choice has major cost or lock-in
- Data model affects billing or legal records
- External service requires production credentials
- Architecture adds layers with no current use
- Design direction has no component, token, or state rule

## Done Proof

- App runs
- Build passes
- Tests pass
- Main flow works in browser or API
- Quality gate, bloat ratchet, architecture boundary gate, performance budget gate, secret gate, and token budget gate configured
- Evidence pack validates
