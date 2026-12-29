# Mode Router

The mode router chooses the playbook before code is touched.

Installed path note: in a user project this file lives at `.engineering-os/core/mode-router.md`. References to `core/`, `playbooks/`, `stack-packs/`, `templates/`, `gates/`, and `agents/` resolve under `.engineering-os/`. Skills resolve in the agent skill folder, for example `.agents/skills/<name>/SKILL.md`.

## Step 0: Hard Approval Gate

- New project, remediation, red risk, or expected change over 5 files or 300 lines: first reply is plan only. No Write, Edit, package install, migration, or code generation. End with `WAITING FOR APPROVAL`.
- Build starts only after explicit user approval for a named phase, for example `APPROVED PHASE 1`. Approval for one phase is not approval for the next phase or the full app.
- If instructions conflict, the stricter instruction wins. Plan-only plus a build spec in the same prompt means plan only, and the spec is context. Stop and ask if still unclear.
- `.engineering-os/plan.md` status must be approved before a large build. Change status only after explicit user approval.
- Stay inside the approved file and line budget. Budget cross means stop and ask.
- Small green task stays small. This gate does not force a plan ceremony for copy, docs, or isolated small fixes.

## Step 1: Project Type

| Signal | Route |
| --- | --- |
| No repo or empty repo | `playbooks/new-project.md` |
| Existing repo, user asks audit | `playbooks/existing-project-audit.md` |
| Existing repo, user asks fix audit findings | `playbooks/remediation.md` |
| Existing repo, new functionality | `playbooks/feature.md` |
| Broken behavior | `playbooks/bug-fix.md` |
| Code bloat, dead code, duplication, cleanup, simplify, rewrite decision | `playbooks/code-cleanup.md` |
| Review diff or PR | `playbooks/review.md` |
| Deploy or launch | `playbooks/release.md` |

Code bloat control also applies inside feature, bug fix, review, remediation, and new project work.
Route to code cleanup playbook when cleanup is the main task.
Load code bloat skill in Write mode when cleanup is not the main task but code will be written.

Test quality gate also applies inside feature, bug fix, review, remediation, and release work when logic changes or tests are written.

Architecture boundaries also applies inside feature, bug fix, review, remediation, existing audit, and new project work when imports cross features or layers, shared code changes, code moves, or client and server boundary is touched.

Performance accessibility gate also applies inside feature, review, remediation, existing audit, new project, and release work when UI, images, fonts, scripts, or critical flows change, or user reports slow or inaccessible product.

Design system gate also applies when UI is created, redesigned, or reviewed, when components or tokens change, or when UI feels generic, inconsistent, or hard to use on mobile.

Database API evaluator also applies when schema, migration, endpoint, auth, object access, pagination, webhook, job, payment, order, or public contract changes.

Token cost control also applies for large repo audit, long context, many skills, third-party pack, repeated logs, or expensive model routing. Small green task stays small.

Stack pack loading: load one primary pack from `stack-packs/` after project doctor detects stack. Add backend or web pack only when task crosses that boundary.

Third-party skill loading: load only when registry status is `approved-optional`, exact `pinned_ref` exists, and task matches `load_when`. Status `eval` means audit done but real eval or pin is still pending. Status `adapted` means use core pattern, not external pack.

## Step 2: Risk Class

| Risk | Signals | Process |
| --- | --- | --- |
| Green | Copy, docs, small UI, isolated helper, unused import | Direct slice, targeted verification |
| Yellow | Feature, refactor, API change, dependency patch, shared helper, public export, flag removal | Plan, tests, review, evidence |
| Red | Auth, payment, permissions, database, production, secrets, data deletion, public contract removal | Threat model, approval, independent review, rollback |

## Step 3: Skills

Load only needed skills.

| Need | Skill |
| --- | --- |
| Understand project | `skills/project-doctor/SKILL.md` |
| Audit existing project | `skills/existing-project-audit/SKILL.md` |
| Plan before code | `skills/think-before-code/SKILL.md` |
| Minimal code, reuse, dead code, duplication, cleanup | `skills/code-bloat-control/SKILL.md` |
| Quality gate and ratchet | `skills/code-quality-gate/SKILL.md` |
| Architecture boundaries, coupling, cycles, public entry points | `skills/architecture-boundaries/SKILL.md` |
| Performance budgets, Core Web Vitals, accessibility, keyboard flow | `skills/performance-accessibility-gate/SKILL.md` |
| Design system, tokens, components, states, responsive UI quality | `skills/design-system-gate/SKILL.md` |
| Database schema, API contract, auth access, idempotency, migration | `skills/database-api-evaluator/SKILL.md` |
| Test strength, assertion quality, mutation, flaky tests | `skills/test-quality-gate/SKILL.md` |
| Debug failure | `skills/debugging-root-cause/SKILL.md` |
| Legacy behavior lock | `skills/characterization-testing/SKILL.md` |
| Business logic abuse | `skills/logic-test-pack/SKILL.md` |
| Security review | `skills/security-audit/SKILL.md` |
| Package change | `skills/dependency-guard/SKILL.md` |
| Context budget, model routing, large repo reading | `skills/token-cost-control/SKILL.md` |
| Verification recipe | `skills/create-verify-skill/SKILL.md` |

Default skill loading:

- Feature or bug fix: think-before-code plus code-bloat-control Write mode.
- Cross-feature import, shared module, code move, or client and server change: add architecture-boundaries Change mode.
- UI, image, font, script, or critical flow change: add performance-accessibility-gate Change mode and design-system-gate Change mode.
- Schema, migration, endpoint, auth access, webhook, job, or public contract change: add database-api-evaluator.
- Logic change or test writing: add test-quality-gate.
- Commerce, billing, booking, or wallet logic: add logic-test-pack and database-api-evaluator when order, payment, stock, or permission state changes.
- New project: architecture-boundaries Setup mode, performance-accessibility-gate Setup mode, design-system-gate Setup mode, and database-api-evaluator Design mode before structure, design, schema, and API harden.
- Existing audit: existing-project-audit plus code-bloat-control Audit mode for bloat lane, architecture-boundaries Audit mode for coupling lane, performance-accessibility-gate Audit mode for speed and accessibility lane, design-system-gate Audit mode for UI lane, and database-api-evaluator Audit mode for data and API lane.
- Cleanup: code-bloat-control Cleanup mode plus characterization-testing when behavior is risky.
- Review: code-bloat-control simplify and scope checks, architecture-boundaries boundary checks, performance-accessibility-gate budget and keyboard checks for UI diffs, design-system-gate component and state checks for UI diffs, database-api-evaluator auth and contract checks for backend diffs, plus test-quality-gate assertion and weakening checks.
- Release: performance-accessibility-gate Release mode on critical routes, design-system-gate Release mode for critical UI, database-api-evaluator Release mode when migration or public API ships.
- Dependency add or remove: dependency-guard plus code-bloat-control dependency check.
- Large audit, many files, or third-party pack: add token-cost-control before reading context.

## Step 4: Gates

Run gates that match the diff. Skipped gate needs reason in evidence.

| Gate | Use when |
| --- | --- |
| `gates/check_diff_bloat.py` | Any code diff |
| `gates/check_scope.py` | Approved scope prefixes exist |
| `gates/check_secrets.py` | Any repo scan, release, or security audit |
| `gates/check_test_weakening.py` | Tests changed or logic changed |
| `gates/check_architecture_boundaries.py` | Imports, shared code, or client and server boundary changed |
| `gates/check_performance_budget.py` | UI, image, font, script, or critical route changed |
| `gates/check_duplication.py` | Cleanup, feature, or bloat audit |
| `gates/check_unused_exports.py` | Cleanup, public export change, or bloat audit |
| `gates/check_debt_ratchet.py` | Debt ledger exists or remediation wave closes |
| `gates/check_migration_safety.py` | Migration or SQL changed |
| `gates/check_dependency_change.py` | Manifest or lockfile changed |
| `gates/check_token_budget.py` | Context pack, large audit, or skill pack load |
| `gates/check_ui_quality.py` | UI/component/CSS/HTML changed |
| `gates/check_db_quality.py` | SQL, Prisma, schema, or DB query code changed |
| `gates/check_perf_static.py` | Frontend/backend code or image assets changed |
| `gates/check_hardcoded.py` | Application code changed (paths, URLs, IPv4 literals) |
| `gates/run_gates.py` | Unified auto gate runner (`--with-native` for optional native tools) |

Team handoff and memory:

- Search past ADRs and lessons before planning: `python3 tools/os.py search-memory --project . --query "<topic>"`.
- Record key architecture decisions: `python3 tools/os.py new-adr --project . --title "..." --context "..." --decision "..."`.
- Record phase checkpoint before risky builds: `python3 tools/os.py checkpoint create --project . --phase PHASE-1`.
- Record team handoffs (enforces `Implementer != Independent Reviewer`): `python3 tools/os.py handoff --pack .evidence/<TASK-ID> ...`.

## Step 5: Stop Conditions

Stop and ask for approval when:

- No explicit approval for the current phase on a large task
- Approved file or line budget would be crossed
- Instructions conflict and stricter reading is still unclear
- Scope changes from audit to fix
- Red-risk area is touched
- Database migration is destructive
- Production access is requested
- Secret rotation is needed
- Big rewrite is proposed
- Public API, route, config, flag, or contract removal is proposed
- Cleanup scope expands beyond approved batch
- Tests must be weakened
- Architecture boundary changes on purpose without decision record
- Boundary baseline must increase or silent exception is needed
- Performance budget must be loosened or third-party script has no owner
- Keyboard blocker exists in critical flow at release
- Mobile layout hides or overlaps primary action in critical flow
- Client controls price, role, owner, stock, coupon, or order status
- Migration, dependency, scope, secret, debt, duplication, or unused export gate fails without approved exception
- Third-party skill is not pinned, not evaluated, or conflicts with core rule
- Token budget is exceeded and cheaper context plan is not approved
- Evidence cannot be produced

## Output of Routing

Routing must produce:

```text
Project type:
Playbook:
Risk:
Skills:
Stack pack:
Gates:
Agents:
Approval needed:
Plan status:
Budget:
Evidence required:
Stop conditions:
```
