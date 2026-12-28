# How to Use Engineering OS

This guide shows the current supported way to use Engineering OS with any coding agent.

Status: the adapter compiler is not built yet. Manual install is the current way. Do not copy the whole toolkit into every project.

Agent paths last checked: 2026-12-28. Verify again before relying on a new agent version.

## Mental Model

| Part | Where it lives | Purpose |
| --- | --- | --- |
| Engineering OS toolkit | One clone on your machine | Core rules, playbooks, skills, CLI |
| Target project | Your app repo | Code, project docs, evidence |
| Coding agent | Antigravity, Claude Code, Codex, Cursor, Copilot, OpenCode, Windsurf, Cline, Kilo Code, Kiro, and more | Reads instructions and does the work |
| Evidence | Target project `.evidence/` | Proof that work was verified |

Rule: one toolkit clone, many projects. Each project gets only small pointer files and its own docs.

## 1. Clone Engineering OS Once

```bash
mkdir -p ~/tools
git clone https://github.com/YOUR_GITHUB_USERNAME/engineering-os.git ~/tools/engineering-os
cd ~/tools/engineering-os
python3 tools/os.py validate --root .
python3 -m unittest discover -s tests -v
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub username.

## 2. Install in an Existing Project

Go to your existing project:

```bash
cd /path/to/your-project
git status
mkdir -p docs/engineering-os .evidence
```

Add this section to `AGENTS.md`. If the file does not exist, create it. If it exists, append this section. Do not overwrite project rules.

```md
## Engineering OS

Toolkit path: `~/tools/engineering-os`

Before editing code, read:

1. `~/tools/engineering-os/AGENTS.md`
2. `~/tools/engineering-os/core/mode-router.md`
3. The matching playbook in `~/tools/engineering-os/playbooks/`
4. The matching skill in `~/tools/engineering-os/skills/`

Rules:

- Classify first: new or existing, green/yellow/red risk, playbook, evidence.
- Existing project: audit before change.
- Audit mode is read-only unless I explicitly ask for fixes.
- No evidence, no done.
- Do not weaken, delete, skip, or rewrite tests to pass.
- Do not add packages without dependency guard review.
- Auth, payment, permissions, migrations, and production config are red risk.
- Keep changes small. Fix root cause.
- Project docs go in `docs/engineering-os/`.
- Task evidence goes in `.evidence/<TASK-ID>/`.
```

For most agents, `AGENTS.md` is enough. Add a pointer file only if your agent needs one. See section 5.

For Claude Code, add this to `CLAUDE.md`. Append if the file already exists.

```md
Read `AGENTS.md` first. Follow the Engineering OS section in it.
```

Add local generated folders to the target project `.gitignore`:

```gitignore
.engineering-os/
.evidence/
```

Run doctor and read-only audit inventory:

```bash
python3 ~/tools/engineering-os/tools/os.py doctor --project .
python3 ~/tools/engineering-os/tools/os.py audit --project . --out .engineering-os/audit
```

Then open your coding agent in the project root and use a prompt from section 4.

## 3. Create a New Project With Engineering OS

Create an empty project folder:

```bash
mkdir my-new-app
cd my-new-app
git init
mkdir -p docs/engineering-os .evidence
```

Add the same `AGENTS.md` Engineering OS section from section 2. Add an agent pointer file only if your agent needs one.

Then open your coding agent in the project root and paste the new project prompt from section 4. Fill the blanks first.

The agent should create these project docs before large code:

```text
docs/engineering-os/
  product-brief.md
  architecture.md
  design-system.md
  roadmap.md
  verify-recipe.md
  decisions/
```

## 4. Copy-Paste Prompts

### Existing Project Audit

Use this first on any existing project. It is read-only.

```text
Use Engineering OS from ~/tools/engineering-os.

Mode: existing project audit.
Audit is read-only. Do not edit code.

First read AGENTS.md, the Engineering OS AGENTS.md, core/mode-router.md,
playbooks/existing-project-audit.md, and skills/existing-project-audit/SKILL.md.

Run or read the doctor and audit inventory if available.

Output:
- Project inventory
- Baseline
- Architecture map
- Coverage ledger: checked, not checked, blind spots
- Findings with ID, severity, confidence, evidence, impact, fix, required test
- Debt ledger
- Remediation waves

Do not claim the project is fully secure.
Do not fix anything in this step.
```

### Fix One Finding

```text
Use Engineering OS from ~/tools/engineering-os.

Mode: remediation.
Fix only finding <FINDING-ID>.

First confirm the finding with evidence. If it is false positive, stop and report.
Create an evidence pack in .evidence/<TASK-ID>/.
Write plan, blast radius, rollback, and tests before editing.
Make the smallest root-cause fix.
Run real verification commands.
Do not weaken tests.
Finish with evidence pack check and residual risks.
```

### Add a Feature to Existing Project

```text
Use Engineering OS from ~/tools/engineering-os.

Mode: feature in existing project.
Feature: <describe feature>
Users: <who uses it>
Must have: <list>
Not now: <list>

First classify risk and choose the playbook.
Read the relevant existing code before planning.
Check reuse before creating new functions or components.
Check package need with dependency guard before adding any package.
Write plan, acceptance criteria, logic tests, and evidence plan.
Ask approval only for red-risk or unclear product decisions.
Build in small verified slices.
No evidence, no done.
```

### Fix a Bug

```text
Use Engineering OS from ~/tools/engineering-os.

Mode: bug fix.
Bug: <what happens>
Expected: <what should happen>
Steps: <how to reproduce>

First reproduce or prove the bug.
Find root cause before editing.
Add or identify a regression test.
Make the smallest fix.
Run the failing test and nearby tests.
Create evidence pack with commands and residual risks.
```

### New Project

```text
Use Engineering OS from ~/tools/engineering-os.

Mode: new project.
Idea: <your idea>
Users: <who will use it>
Must have: <core features>
Not now: <out of scope>
Stack preference: <stack or no preference>
Design taste: <premium, minimal, playful, enterprise, or reference>
Time or budget limit: <limit>

First do discovery. Ask only blocking questions.
Then propose 2 or 3 stack and architecture options with tradeoffs.
Record the decision in docs/engineering-os/decisions/.
Create product brief, architecture, database design, design system,
component list, roadmap, and verify recipe before large code.
Check latest package versions and docs before choosing packages.
Build slice by slice. Each slice needs tests and evidence.
Stop AI slop: no generic design, no fake data as final, no placeholder done.
```

### Review a Change

```text
Use Engineering OS from ~/tools/engineering-os.

Mode: review.
Review the current diff only. Do not edit code.

Check correctness, security, business logic, tests, package changes,
duplication, blast radius, and evidence quality.
Findings first, ordered by severity, with file and line evidence.
Say clearly what was not checked.
```

## 5. Agent Support Matrix

Canonical source is project `AGENTS.md`. Pointer files stay small.

### Primary Support

| Agent | Instructions | Skills Folder |
| --- | --- | --- |
| Google Antigravity | `AGENTS.md`, optional `.agents/rules/*.md` | `.agents/skills/<name>/SKILL.md` |
| Claude Code | `CLAUDE.md` pointer to `AGENTS.md` | `.claude/skills/<name>/SKILL.md` |
| Codex | `AGENTS.md` | `.agents/skills/<name>/SKILL.md` |
| Cursor | `AGENTS.md` or `.cursor/rules/*.mdc` | `.agents/skills/` or `.cursor/skills/` |
| GitHub Copilot | `AGENTS.md` or `.github/copilot-instructions.md` | `.github/skills/`, `.agents/skills/`, or `.claude/skills/` |
| OpenCode | `AGENTS.md` | `.opencode/skills/`, `.agents/skills/`, or `.claude/skills/` |
| Windsurf / Devin Desktop | `AGENTS.md`, optional `.devin/rules/*.md` | Agent skills where supported |
| Cline | `AGENTS.md`, `.clinerules/`, or `.cline/rules/` | `.cline/skills/`, `.agents/skills/`, or `.claude/skills/` |
| Kilo Code | `AGENTS.md` | `.kilo/skills/` or `.agents/skills/` |
| Kiro | `AGENTS.md` steering or `.kiro/steering/*.md` | `.kiro/skills/<name>/SKILL.md` |

Notes:

- Antigravity replaces Gemini CLI in this toolkit. Antigravity may read `GEMINI.md` for compatibility, but Engineering OS uses `AGENTS.md` as canonical.
- Shared skills should prefer `.agents/skills/` where supported.
- Claude Code skills go in `.claude/skills/` until the compiler generates them.
- Cursor `.mdc` rules need frontmatter. Plain `AGENTS.md` is simpler for manual install.

### Secondary Support

| Agent | Setup | Warning |
| --- | --- | --- |
| Zed | `AGENTS.md` | Zed reads one project instruction file by priority. Old `.rules` style files can shadow `AGENTS.md`. |
| JetBrains Junie | `AGENTS.md` or `.junie/AGENTS.md` | `.junie/AGENTS.md` can be exclusive. Make it a pointer or do not create it. |
| Aider | `.aider.conf.yml` with `read: AGENTS.md` | No automatic `AGENTS.md` discovery. |
| Continue | `.continue/rules/*.md` | Verify current maintenance status before targeting. |

### Legacy

| Agent | Decision |
| --- | --- |
| Gemini CLI | Do not target. Use Google Antigravity. |
| Roo Code | Discontinued. Legacy pointer only. |

Do not maintain many copies of the rules. One source: `AGENTS.md` plus the toolkit.

## 6. Daily Flow

| Work | Start with |
| --- | --- |
| New idea | New project prompt |
| Old project, unknown state | Existing project audit prompt |
| Audit finding | Fix one finding prompt |
| New feature | Feature prompt |
| Bug | Bug prompt |
| Before merge | Review prompt |

## 7. Do Not Do This

- Do not copy the whole Engineering OS repo into every app.
- Do not let audit mode edit code.
- Do not accept done without commands and evidence.
- Do not install third party skills blindly. Check `third-party/registry.json` first.
- Do not let the agent add packages from memory. Latest version and docs must be checked.
- Do not do a big rewrite before audit and approval.

## 8. Future Install Command

Planned, not built yet:

```bash
engineering-os install --project . --agent antigravity
engineering-os install --project . --agent claude-code
engineering-os install --project . --agent codex
engineering-os install --project . --agent cursor
engineering-os install --project . --agent copilot
engineering-os install --project . --agent opencode
engineering-os install --project . --agent windsurf
engineering-os install --project . --agent cline
engineering-os install --project . --agent kilo-code
engineering-os install --project . --agent kiro
```

The compiler will generate agent files from core. Until then, manual pointer files are the supported install.
