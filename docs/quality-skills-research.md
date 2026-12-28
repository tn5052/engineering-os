# Quality Skills Research

Date: 2026-12-28
Scope: code-bloat-control, architecture-boundaries, test-quality-gate, performance-accessibility-gate
Status: all four quality skills implemented. Dead code and duplication merged into code-bloat-control.

## Main Finding

AI coding agents are strong at local code generation and weak at global software quality.
The failure is usually not syntax. The failure is missing ground truth:

- Architecture intent is not in the prompt or not enforced by tools.
- Existing reusable code is outside the visible context.
- Tests can pass while behavior is still wrong.
- Coverage can be high while assertions are weak.
- Performance and accessibility claims are made without measurement.
- The agent optimizes for the visible task, then leaves debt behind.

Design rule for Engineering OS:

```text
AI proposes.
Tools measure.
Gates decide.
Evidence proves.
Human approves risk.
```

## How AI Works, In Practical Terms

- The model predicts plausible next tokens from context. It does not naturally know the whole repo, production traffic, user devices, or hidden business rules.
- Context is limited and uneven. Relevant information in the middle of long context can be missed.
- Tool feedback improves reliability because the agent gets ground truth from the environment: test results, compiler errors, lint output, browser traces.
- Simple workflows with programmatic gates beat complex agent setups for well-defined checks.
- Evaluation must use real tasks and outcome checks, not only model opinion.
- Underspecified tasks create false failures and false confidence. Acceptance criteria must be explicit.
- Generating many candidates and filtering with tests can work, but production code also needs maintainability, architecture, performance, and accessibility checks.

## AI Failure Modes By Skill

### Code Bloat Control

AI mistakes:

- Writes new helper instead of finding existing one.
- Adds speculative abstraction, wrapper layers, config, flags, and fallbacks.
- Leaves old code after replacing behavior.
- Wraps obsolete code in guard instead of deleting it.
- Copies block and changes two lines.
- Adds package for tiny job.
- Deletes code reached dynamically or by framework convention.
- Treats line count as quality.

Countermeasure:

- Search before writing: exact name, concept name, tests, exports.
- Task contract, reuse decision, diff budget, simplify pass.
- Abstraction admission test.
- Protected surface inventory before deletion.
- Candidate ledger with evidence, confidence, value, risk, proof, decision.
- Cleanup batches by bloat class.
- Ratchet new unused, duplication, abstraction, flag, and dependency debt.

Implemented as `skills/code-bloat-control/SKILL.md`.
Dead code and duplication are merged here because separate skill would duplicate the same system.

### Architecture Boundaries

AI mistakes:

- Imports from another feature internals because it is fastest.
- Creates circular imports while fixing a local error.
- Puts business logic in UI, API route, or database layer without noticing.
- Creates a shared utils dumping ground.
- Copies a pattern from a different architecture style.
- Adds a new abstraction that bypasses the existing boundary.
- Treats folder names as decoration, not rules.

Countermeasure:

- Write boundary rules as executable checks.
- Detect intended architecture from repo structure and ADRs before inventing rules.
- Baseline old violations. Block new violations.
- Require public entry points for features and packages.
- Record architecture decisions when a boundary changes.

Implemented as `skills/architecture-boundaries/SKILL.md` with eval `evals/architecture-boundaries.md`, config template `templates/architecture-boundaries-config.md`, and fallback gate `gates/check_architecture_boundaries.py`.
Fallback gate checks forbidden imports with baseline ratchet. Cycle detection stays with stack tool such as dependency-cruiser, import-linter, or ArchUnit.

### Test Quality Gate

AI mistakes:

- Writes tests that mirror implementation instead of behavior.
- Uses weak assertions: defined, truthy, snapshot only, status only.
- Mocks the thing that should be tested.
- Adds coverage without fault detection.
- Changes tests to match buggy code.
- Skips flaky tests instead of fixing cause.
- Tests happy path only: no boundary, empty, error, permission, concurrency, or rollback cases.

Countermeasure:

- Separate FAIL_TO_PASS behavior tests from PASS_TO_PASS regression tests.
- Check assertion strength, not only coverage.
- Use mutation testing on critical logic.
- Track flaky tests as defects with owner and expiry.
- Block test weakening in diff.
- Require negative and boundary cases for logic, money, auth, state, and data changes.

Implemented as `skills/test-quality-gate/SKILL.md` with eval `evals/test-quality-gate.md` and gate `gates/check_test_weakening.py`.
Commerce abuse cases stay in `skills/logic-test-pack/SKILL.md` and are referenced, not duplicated.

### Performance And Accessibility Gate

AI mistakes:

- Claims fast without measuring device, network, bundle, or interaction.
- Adds heavy client JavaScript, images without size, fonts, third-party scripts.
- Optimizes Lighthouse score instead of user experience.
- Uses div buttons, missing labels, poor focus order, low contrast.
- Adds ARIA incorrectly instead of semantic HTML.
- Tests desktop only while users are mostly mobile.
- Fixes lab score and ignores field data.

Countermeasure:

- Set budgets before optimization: LCP, INP, CLS, bundle size, image weight, third-party weight.
- Measure lab data in CI and field data in production when available.
- Run accessibility automation, then manual keyboard and screen-reader smoke checks.
- Test mobile viewport and slow network profile.
- Block regressions, not only absolute score.

Implemented as `skills/performance-accessibility-gate/SKILL.md` with eval `evals/performance-accessibility-gate.md`, config template `templates/performance-budget-config.md`, and fallback gate `gates/check_performance_budget.py`.
Fallback gate does not measure. Project tools measure and write metrics JSON. Gate blocks over-budget values, missing routes or metrics, and baseline regression beyond tolerance.
Axe counts do not prove keyboard flow. Manual keyboard check stays in skill workflow.

## Evaluation Of The Skills

| Skill | Value | Risk if missing | Tool maturity | Difficulty | Verdict |
| --- | --- | --- | --- | --- | --- |
| code-bloat-control | Very high | AI bloat, copy-paste, stale code, over-engineering | High | Medium | Implemented |
| architecture-boundaries | Very high | Codebase becomes coupled and hard to change | High for JS/TS, Python, Java, Go | Medium | Implemented |
| test-quality-gate | Very high | False confidence, bugs ship with green tests | High | Medium | Implemented |
| performance-accessibility-gate | High for web/mobile | Slow product, excluded users, conversion loss | High | Medium | Implemented |

## Shared Design Pattern

Every skill must contain:

1. Trigger: when to load
2. AI failure modes: what the agent usually does wrong
3. Detect: stack, commands, existing config
4. Baseline: old debt count
5. Run: exact tool categories
6. Triage: blocker, major, minor, baseline debt, false positive
7. Fix rules: smallest safe fix
8. Ratchet: quality must not go down
9. Evidence: commands, counts, skipped checks, residual risk
10. Skill eval cases: tasks that prove the skill works

## Sources Read

- Anthropic, Building Effective Agents: simple composable patterns, workflows, evaluator-optimizer, ground truth from environment, compounding errors in autonomous agents.
- Anthropic, Effective Context Engineering for AI Agents: context is limited and must be curated.
- Anthropic, Claude Code Best Practices and Demystifying Evals for AI Agents: give the agent a check to run, evaluate outcomes with real tasks.
- OpenAI, Introducing SWE-bench Verified: FAIL_TO_PASS and PASS_TO_PASS tests, underspecified issues, unfair tests, evaluation quality matters.
- OpenAI Codex guidance: durable repo conventions belong in AGENTS.md, including test commands, shared component locations, generated files to avoid.
- Google DeepMind, AlphaCode: large-scale generation plus filtering with extensive tests; generated code still needs external assessment.
- Liu et al., Lost in the Middle: models use long context unevenly; relevant information position matters.
- Yang et al., SWE-agent: agent-computer interface design strongly affects coding agent performance.
- GitClear AI code quality research: copy-pasted code and churn rose while refactoring fell in large repository data. Treat as directional evidence, not proof for every repo.
- AI-generated code debt studies: code smells dominate AI-introduced issues and a meaningful share survives later revisions.
- Architecture erosion literature: drift is slow loss of design clarity, erosion is direct rule violation; cyclic dependencies increase coupling.
- Mutation testing literature: coverage alone is a weak proxy for fault detection; mutation score can expose weak tests even at high coverage.
- Google Web Vitals: LCP, INP, CLS thresholds and 75th percentile field measurement; lab data catches regressions but does not replace field data.
- Knip, dependency-cruiser, jscpd, Stryker, Lighthouse CI, axe-core documentation: tool capabilities and limits.

## Open Questions For User Research

- Which architecture style should Engineering OS prefer for Next.js commerce: feature-based, layered, or hybrid?
- What duplication threshold is practical without false-positive noise?
- Which modules deserve mutation testing because money, auth, stock, or order logic lives there?
- What mobile performance budget is realistic for target users and devices?
- Which accessibility level is required: WCAG 2.2 AA as default?
- How much CI time is acceptable per pull request?
