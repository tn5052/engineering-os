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
| Review diff or PR | `playbooks/review.md` |
| Deploy or launch | `playbooks/release.md` |

## Step 2: Risk Class

| Risk | Signals | Process |
| --- | --- | --- |
| Green | Copy, docs, small UI, isolated helper | Direct slice, targeted verification |
| Yellow | Feature, refactor, API change, dependency patch | Plan, tests, review, evidence |
| Red | Auth, payment, permissions, database, production, secrets, data deletion | Threat model, approval, independent review, rollback |

## Step 3: Skills

Load only needed skills.

| Need | Skill |
| --- | --- |
| Understand project | `skills/project-doctor/SKILL.md` |
| Audit existing project | `skills/existing-project-audit/SKILL.md` |
| Plan before code | `skills/think-before-code/SKILL.md` |
| Debug failure | `skills/debugging-root-cause/SKILL.md` |
| Legacy behavior lock | `skills/characterization-testing/SKILL.md` |
| Business logic abuse | `skills/logic-test-pack/SKILL.md` |
| Security review | `skills/security-audit/SKILL.md` |
| Package change | `skills/dependency-guard/SKILL.md` |
| Verification recipe | `skills/create-verify-skill/SKILL.md` |

## Step 4: Stop Conditions

Stop and ask for approval when:

- Scope changes from audit to fix
- Red-risk area is touched
- Database migration is destructive
- Production access is requested
- Secret rotation is needed
- Big rewrite is proposed
- Tests must be weakened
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
