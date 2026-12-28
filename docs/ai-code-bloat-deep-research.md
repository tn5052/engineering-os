# AI Code Bloat Deep Research

Date: 2026-12-28
Status: Research synthesis, implemented in Engineering OS
Implementation map: `docs/code-bloat-implementation.md`
Canonical skill: `skills/code-bloat-control/SKILL.md`

## Short Answer

AI code bloat is real, but the claim needs careful denominators.

- Slopfix is a cleanup service that markets up to 65 percent reduction in messy AI-generated repositories, with payment tied to an agreed reduction target. That is a selected cleanup market claim, not proof that every codebase is 65 percent waste.
- NVIDIA Nanolize reduced code size in tokens by 45.3 percent on average across nine full-repository rewrites while passing 715 frozen behavior checks. Fourteen additional repositories fell by 58.8 percent on average with 603 frozen checks. This is rewrite from selected behavior, not ordinary in-place cleanup.
- Amazon researchers studied 6,790 agent-task pairs and found over-engineering is pervasive. A short minimal-change prompt reduced over-engineering by about 40 percent without aggregate resolution loss.
- Microsoft counterpoint: agent patches are larger, but much of the extra is tests and documentation. About 11 percent of code units were unneeded, and most unneeded units still changed behavior, so they are not harmless dead code.
- Normal dead code in mature codebases is often closer to 5 to 10 percent on average, with higher values in selected legacy systems. A 40 to 65 percent cut usually means rewrite, feature subsetting, duplicate collapse, boilerplate removal, or a very messy AI-grown codebase.

Engineering OS rule:

```text
Goal is not minimum lines.
Goal is minimum necessary complexity for required behavior.
Delete waste. Keep clarity. Prove behavior.
```

## Evidence Map

| Source | What it measured | Finding | Use in Engineering OS |
| --- | --- | --- | --- |
| Slopfix reports | Cleanup service claim | Up to 65 percent reduction, fee tied to target | Market signal only. Never use as universal baseline |
| NVIDIA Nanolize | Repository rewrite with frozen behavior checks | 45.3 percent fewer tokens on nine repos, 58.8 percent on fourteen more | Rewrite mode only when behavior is frozen and module is isolated |
| Amazon over-engineering paper | 6,790 agent-task pairs on SWE-bench Verified | Median over-engineering 0.67 to 8.20 times reference size, minimal prompt cut about 40 percent | Minimal-change instruction plus diff budget |
| Microsoft DRA study | 7,660 agent patches, revert each block and rerun tests | About 11 percent code units unneeded, extra patch size often tests and docs | Do not worship line count. Classify extra code by type |
| GitClear | 211M changed lines, 2020 to 2024 | Copy-paste rose, refactoring fell, churn rose | Track duplication, moved code, churn |
| More Code, Less Reuse | AI pull requests vs human | Agents disregard reuse and create semantic redundancy | Search-before-write reuse map |
| SlopCodeBench | Repeated extension checkpoints | Verbosity and structural erosion rise in most trajectories | Quality must be checked over time, not only first patch |
| Debt Behind the AI Boom | 484,366 AI-introduced issues | 89.3 percent code smells, 22.7 percent survive | Audit must include smells and survival, not only bugs |
| RepoDiet and RepoClean | Deletion benchmarks | Agents miss required deletions and also delete excess code | Every deletion needs justification and protected API checks |
| Deletion Avoidance paper | SWE-bench Verified patches | Models retain code that should be removed and wrap it in guards | Add guard-and-go check in simplify pass |
| CodeRabbit | 470 pull requests | AI PRs had about 1.7x issues | Vendor study, useful signal, small sample |
| DORA | Team survey research | AI adoption linked with stability risk in some years | Outcome metrics matter more than output volume |
| Google Small CLs | Engineering practice | One self-contained change, about 100 lines usually reasonable, 1000 usually too large | Small reviewable batches for cleanup and features |

## Bloat Taxonomy

| Type | Signal | Example | Fix |
| --- | --- | --- | --- |
| Scope bloat | Unrequested work in diff | Extra docs, refactor, tests, error handling | Task contract and non-goals |
| Reuse failure | Same behavior written again | New formatter while project already has one | Search before write, reuse map |
| Semantic duplication | Different text, same behavior | Type-4 clones | Merge only when same reason to change |
| Dead code | No reachable caller | Unused file, export, dependency, flag branch | Static graph plus runtime evidence |
| Speculative abstraction | Interface or factory with one use | Generic manager for one screen | Inline until second or third real use |
| Defensive bloat | Guards for impossible states | Null checks after validation, fallback everywhere | Validate at boundary, trust invariants inside |
| Wrapper bloat | Pass-through layers | Service calls repository calls helper with no logic | Collapse indirection that hides nothing |
| Verbosity | Comments and boilerplate repeat code | Long mapping, repeated config | Use data, framework, standard library |
| Structural erosion | Complexity concentrated | God file, god function, deep nesting | Split by responsibility, reduce branching |
| Dependency bloat | Package for tiny job | Date, slug, classnames clone added again | Existing dependency first, new dependency gate |
| Test bloat | Tests that pin prose or mocks | Snapshot only, source grep, mock echo | Behavior assertions, delete junk tests |
| Legacy residue | Old and new path both live | Migration fallback never removed | Expiry date and deletion task |
| Config residue | Dead flag, env key, route, job, permission | Old setting remains after feature removal | Inventory config with code, remove in same batch |
| Generated bloat | Generated files edited or duplicated | Types copied by hand | Regenerate from source of truth |
| Churn bloat | Code removed soon after merge | Symbol lifetime days | Smaller scope, design check before code |

## Why AI Writes Extra Code

1. Completion reward: complete-looking answer often means more code.
2. Uncertainty hedging: agent adds guards, fallbacks, config, and abstraction to cover unknown cases.
3. Local optimum: new helper is easier than finding and understanding existing helper.
4. Context limits: reuse target, architecture intent, and old decision may not be in context.
5. Deletion asymmetry: adding feels safe, deleting feels risky, so old code stays.
6. Guard-and-go: instead of deleting wrong code, agent wraps it in a condition.
7. Iterative compounding: each extension adds another layer on previous AI structure.
8. Review weakness: plausible AI code gets positive review even when redundant.
9. No stopping rule: task says build feature, not smallest sufficient change.
10. Enterprise pattern memory: factories, managers, interfaces, and layers appear even for small apps.

## Prevention System For New Code

### 1. Task Contract

```text
Goal:
In scope:
Out of scope:
Files likely touched:
Reuse candidates found:
Diff budget:
Behavior proof:
Cleanup spotted but not doing:
```

### 2. Simplicity Ladder

Use the first option that works:

1. Delete or do nothing
2. Reuse existing project code
3. Use framework or standard library
4. Use existing dependency
5. Write small local code
6. Extract shared abstraction after real repetition
7. Add new dependency only with gate approval

### 3. Abstraction Admission Test

New abstraction must pass all:

- At least two real uses now, or one use hiding serious complexity
- Same reason to change
- Name is domain language, not Manager, Helper, Utils, Processor by default
- Call site becomes simpler, not only shorter
- Test surface becomes smaller or clearer

### 4. Defensive Code Rule

- Validate at system boundary: user input, API, database, file, network
- Inside trusted code, rely on types and invariants
- No silent fallback that hides bug
- No try-catch without recovery, translation, or cleanup purpose
- Every guard must name the real state it protects

### 5. Diff Budget

Soft budget, not blind line worship:

| Change | Soft budget | Over budget action |
| --- | --- | --- |
| Bug fix | Smallest files and lines that prove fix | Explain each extra file |
| Feature | One self-contained change | Split into reviewable steps |
| Refactor | Separate from behavior change | Characterization tests first |
| Cleanup | One bloat class per batch | Evidence per deletion class |

### 6. Simplify Pass Before Done

Agent must re-read its own diff and ask:

- What can be deleted with same behavior?
- What existing code should have been reused?
- Which abstraction has one use?
- Which guard protects an impossible state?
- Which test pins implementation instead of behavior?
- Which comment repeats code?
- Which file changed without need?
- Did I wrap old code instead of deleting it?

## Existing Code Audit System

### Phase 1: Baseline

Measure before touching:

```text
Source lines and tokens:
Files:
Dependencies:
Duplicated lines percent:
Unused files, exports, dependencies:
Complexity hotspots:
Largest files and functions:
Git churn hotspots:
Test command and coverage:
Runtime or analytics evidence:
Protected public API:
```

Tools by signal:

| Signal | Tools |
| --- | --- |
| Unused JS or TS | Knip, TypeScript noUnusedLocals, ESLint |
| Duplication | jscpd, SonarQube |
| Complexity and smells | SonarQube, ESLint complexity, language linters |
| Hotspots | Git history, CodeScene style health plus activity |
| Architecture | dependency-cruiser, import-linter, ArchUnit |
| Structural search and codemod | ast-grep, Semgrep, ts-morph, jscodeshift, LibCST |
| Runtime use | Logs, tracing, analytics, feature flag history, production coverage where available |

### Phase 2: Freeze Behavior

Before cleanup:

- Run existing tests and record result
- Add characterization tests for risky behavior
- Golden master for large output
- List protected API, routes, jobs, exports, config keys
- Record build, typecheck, lint, and smoke flow

### Phase 3: Candidate Ledger

Every candidate gets evidence:

```text
Candidate:
Type: dead / duplicate / abstraction / guard / wrapper / dependency / test / legacy / config
Location:
Evidence:
Confidence: high / medium / low
Value if removed:
Risk if wrong:
Proof needed:
Decision: delete / merge / simplify / probe / keep
Owner and expiry if kept:
```

### Phase 4: Safe Batches

Order safest to riskiest:

1. Unused imports, variables, comments, debug logs
2. Unused files and exports with graph proof
3. Duplicate blocks with same reason to change
4. One-use abstraction inline
5. Wrapper collapse
6. Defensive guard removal at trusted boundary
7. Stale flag and legacy path removal with runtime proof
8. Dependency removal
9. Structural split of hotspot
10. Rewrite only as separate decision

Each batch: change, test, diff review, commit. No mega cleanup commit.

### Phase 5: Excess Deletion Guard

RepoDiet lesson: agents can delete too much.

- Every deletion class needs justification
- Protected API check after batch
- Public export, route, CLI, config, migration, and generated entry points are not dead by default
- Dynamic import, reflection, string lookup, template, and framework convention must be searched
- Low confidence candidate gets probe or keep decision, not deletion

### Phase 6: Ratchet

CI or gate should stop new bloat:

- New unused file or export: zero without reason
- New duplicated lines on changed code: project threshold, Sonar style starting point 3 percent
- Cognitive complexity on new function: project threshold, common starting point 15
- New dependency: owner, purpose, size, alternative checked
- Diff over budget: explanation required
- Cleanup debt kept: owner and expiry

## Rewrite Mode

Nanolize style rewrite is powerful and dangerous.

Use only when:

- Module is isolated
- Behavior can be frozen with checks
- Current code is high bloat or low health
- Rewrite cost is lower than years of friction
- Old and new can be compared side by side

Do not use when:

- Behavior is undocumented and money, auth, stock, or data loss is involved
- Tests are weak and no characterization plan exists
- Public API compatibility is unclear
- Team cannot review the new structure

Rewrite evidence:

```text
Old tokens and lines:
New tokens and lines:
Behavior checks passed:
Protected API result:
Performance result:
What behavior was intentionally dropped:
Reviewer decision:
```

## Metrics That Matter

| Metric | Why |
| --- | --- |
| Net lines and tokens | Size signal, not quality alone |
| Duplicated lines percent | Reuse failure |
| Unused files, exports, dependencies | Dead weight |
| Cognitive complexity | Reading cost |
| Hotspot health | Where friction hurts most |
| Churn within 14 and 30 days | Code written then reworked |
| Symbol survival | AI code removed soon after merge |
| Test strength | Behavior proof, not coverage only |
| Bundle or dependency weight | User and maintenance cost |
| Review time and defect escape | Real outcome |

## Skill Design Decision

Implemented one unified skill: `code-bloat-control`.

Modes:

- Write mode: prevent bloat in new code
- Audit mode: measure existing code and build candidate ledger
- Cleanup mode: delete and simplify in safe batches
- Rewrite mode: frozen behavior rewrite decision

Dead code and duplication are merged into this skill. Separate skill would duplicate reuse search, protected surface, ledger, batches, and ratchet.

Implemented files:

- `skills/code-bloat-control/SKILL.md`
- `playbooks/code-cleanup.md`
- `templates/code-bloat-ledger.md`
- `evals/code-bloat-control.md`
- `gates/check_diff_bloat.py`
- `tests/test_diff_bloat_gate.py`
- `docs/code-bloat-implementation.md`

Works with:

- `think-before-code` for task contract
- `existing-project-audit` for first scan
- `characterization-testing` for behavior freeze
- `code-quality-gate` for tool gate and ratchet
- `dependency-guard` for package add or remove
- `security-audit` when cleanup touches auth, payment, permissions, or data

Future template skills, not implemented yet:

- `architecture-boundaries` for structure rules
- `test-quality-gate` for behavior proof
- `performance-accessibility-gate` for web budgets

## Sources To Verify Further

Before using exact claims in public material, verify primary source, date, denominator, and license or citation need.

- Slopfix service reports and original site
- NVIDIA Nanolize paper and repository
- Amazon Don't Over-Engineer It paper
- Microsoft How Much Do Coding Agents Over-Edit paper
- GitClear AI Copilot Code Quality reports
- More Code, Less Reuse, MSR 2026
- SlopCodeBench
- Debt Behind the AI Boom
- RepoDiet and RepoClean
- To Add Is Machine, To Delete Is Human
- CodeRabbit State of AI vs Human Code Generation
- DORA State of AI-assisted Software Development
- Google Engineering Practices, Small CLs
- Knip, jscpd, SonarQube, CodeScene documentation
