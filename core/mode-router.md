# Mode Router

The mode router chooses the playbook before code is touched.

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
| Test strength, assertion quality, mutation, flaky tests | `skills/test-quality-gate/SKILL.md` |
| Debug failure | `skills/debugging-root-cause/SKILL.md` |
| Legacy behavior lock | `skills/characterization-testing/SKILL.md` |
| Business logic abuse | `skills/logic-test-pack/SKILL.md` |
| Security review | `skills/security-audit/SKILL.md` |
| Package change | `skills/dependency-guard/SKILL.md` |
| Verification recipe | `skills/create-verify-skill/SKILL.md` |

Default skill loading:

- Feature or bug fix: think-before-code plus code-bloat-control Write mode.
- Cross-feature import, shared module, code move, or client and server change: add architecture-boundaries Change mode.
- UI, image, font, script, or critical flow change: add performance-accessibility-gate Change mode.
- Logic change or test writing: add test-quality-gate.
- Commerce, billing, booking, or wallet logic: add logic-test-pack.
- New project: architecture-boundaries Setup mode and performance-accessibility-gate Setup mode before structure and design harden.
- Existing audit: existing-project-audit plus code-bloat-control Audit mode for bloat lane, architecture-boundaries Audit mode for coupling lane, and performance-accessibility-gate Audit mode for speed and accessibility lane.
- Cleanup: code-bloat-control Cleanup mode plus characterization-testing when behavior is risky.
- Review: code-bloat-control simplify and scope checks, architecture-boundaries boundary checks, performance-accessibility-gate budget and keyboard checks for UI diffs, plus test-quality-gate assertion and weakening checks.
- Release: performance-accessibility-gate Release mode on critical routes.
- Dependency add or remove: dependency-guard plus code-bloat-control dependency check.

## Step 4: Stop Conditions

Stop and ask for approval when:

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
- Evidence cannot be produced

## Output of Routing

Routing must produce:

```text
Project type:
Playbook:
Risk:
Skills:
Agents:
Approval needed:
Evidence required:
Stop conditions:
```
