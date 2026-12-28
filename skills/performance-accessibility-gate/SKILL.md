---
name: performance-accessibility-gate
description: Measure and gate web performance and accessibility with budgets, Core Web Vitals, bundle size, mobile lab tests, field data when available, automated axe checks, and manual keyboard checks. Use for UI changes, landing pages, product, cart and checkout flows, image, font or script changes, performance complaints, accessibility fixes, and before release.
---

# Performance Accessibility Gate

Fast and accessible are measurements, not adjectives.

Related skills:

- Overall quality run: `skills/code-quality-gate/SKILL.md`
- Dependency and script weight decisions: `skills/dependency-guard/SKILL.md`, `skills/code-bloat-control/SKILL.md`

This skill decides budgets and user impact. Code quality gate runs the full gate.

## AI Failure Modes

Watch for these agent mistakes:

- Claiming fast without measuring device, network, bundle, or interaction
- Adding heavy client JavaScript for simple UI
- Client component where server component would work
- Images without dimensions, compression, or responsive sizes
- Lazy loading the hero image and hurting LCP
- Fonts and third-party scripts added without owner or budget
- Optimizing Lighthouse score instead of user experience
- Desktop-only testing while users are mostly mobile
- Div buttons, missing labels, poor focus order, low contrast
- Incorrect ARIA instead of semantic HTML
- Removing focus outline for design cleanliness
- Alt text that repeats file name or says image
- Accessibility overlay widget as substitute for semantic HTML
- Fixing lab score and ignoring field data
- Performance fix that breaks accessibility or layout stability
- One lab run treated as truth despite noise

## Core Rules

- Set budget before optimization.
- Mobile first when traffic is mobile.
- Lab data catches regressions. Field data shows real users. Report them separately.
- Automated accessibility checks catch only part of WCAG issues. Manual keyboard check is required for critical flows.
- Semantic HTML first. ARIA only when native element cannot do the job.
- Regression gate matters more than one perfect score.
- Every third-party script needs owner, purpose, weight budget, and removal condition.
- Existing project: baseline first, ratchet second. Old violations are debt, new violations block.
- No measurement, no performance claim. No evidence, no done.

## Modes

| Mode | Use when | Output |
| --- | --- | --- |
| Setup | New project or no budget | Budgets per critical route, lab gate in CI, axe and keyboard check in verify recipe |
| Audit | Existing project review | Baseline per route, violation counts, weight hotspots, waves |
| Change | UI, image, font, script, or flow change | Before and after metrics, bundle change, axe and keyboard result |
| Release | Before launch or major release | Critical routes measured on staging, budget gate pass, residual risks |

## Budgets

Default starting point, adjust per project with evidence:

| Metric | Good target |
| --- | --- |
| LCP | 2.5 seconds or less at 75th percentile |
| INP | 200 milliseconds or less at 75th percentile |
| CLS | 0.1 or less at 75th percentile |
| JavaScript | Project budget in KB gzip per route |
| Images | Project budget per page and per hero image |
| Third-party scripts | Project budget and owner list |
| Accessibility | WCAG 2.2 AA target unless project states otherwise |
| Axe critical and serious | Zero new violations |

Do not copy budgets blindly. Baseline current state, then ratchet.
If a metric cannot be measured in lab, budget a proxy and name the blind spot. Example: TBT as INP proxy in lab, real INP from field data.

## Workflow

### 1. Detect Surface

```text
Routes or screens changed:
User device mix:
Network assumption:
Critical flow: landing / product / cart / checkout / dashboard
Existing performance tool:
Existing accessibility tool:
Field data available: yes or no
Budget config location:
```

### 2. Baseline

Measure before change when possible. Same route, same device profile, same network profile.

```text
Route:
Device and network profile:
LCP lab:
CLS lab:
TBT or INP proxy:
Bundle size:
Image weight:
Third-party weight:
Axe violations by impact:
Keyboard check result:
Field LCP, INP, CLS if available:
```

Lab noise is real. Use median of repeated runs and compare trend, not one run.

### 3. Performance Checks

Use tools already in the project before adding new ones.

| Job | Tools |
| --- | --- |
| Lab budgets in CI | Lighthouse CI |
| Interaction and layout shift debugging | Playwright traces |
| JavaScript budget | Bundle analyzer, size-limit |
| Outside view | WebPageTest, PageSpeed Insights |
| Field data | Real user monitoring, web-vitals library |

Check common causes:

- Hero image too large or discovered late
- Render-blocking CSS or fonts
- Hydration cost from large component tree
- Layout shift from images, ads, banners, fonts, late content
- Long tasks blocking interaction
- Waterfall API calls
- Uncached static assets
- Third-party script blocking main thread

### 4. Budget Gate

Engineering OS fallback gate compares measured metrics against budget and baseline:

```bash
python3 gates/check_performance_budget.py --project . --require-config
python3 gates/check_performance_budget.py --project . --write-baseline
```

Config and metrics format: `templates/performance-budget-config.md`.
Copy the budget JSON to project root as `performance-budget.json`.
Metrics JSON is produced by Lighthouse CI, axe run, bundle tool, or a small project script as `performance-metrics.json`.
Gate does not measure. Gate decides pass or fail from measured values.
Missing route or missing budgeted metric fails. Silent blind spot is not a pass.

### 5. Accessibility Checks

Automated:

- Playwright with axe-core on critical routes and states
- Component tests with Testing Library role queries
- Lint rules for JSX accessibility when project uses them

Manual smoke:

- Keyboard only: tab order, visible focus, escape closes dialogs, no keyboard trap
- Zoom to 200 percent without loss of content or function
- Screen reader smoke for headings, labels, errors, and main flow when risk is high
- Touch target size and spacing on mobile
- Error messages connected to fields
- Color is not the only signal

States to test: default, loading, empty, error, modal open, form invalid, success.
Axe clean on default state does not prove modal, error, or checkout flow is accessible.

### 6. Triage

| Class | Action |
| --- | --- |
| Checkout or primary flow blocked by keyboard | Blocker |
| Axe critical or serious violation in changed UI | Fix before done |
| LCP, CLS, or INP regression beyond budget or tolerance | Fix or explicit approval with reason |
| Bundle increase without feature reason | Remove, lazy load, or replace |
| Third-party script without owner or budget | Blocker until owner, purpose, weight recorded |
| Old violation untouched by change | Baseline debt with owner and wave |
| Lab noise | Re-run, use median, compare trend not one run |
| Field data worse than lab | Trust field for user impact, use lab to debug cause |

### 7. Fix Patterns

Performance:

- Resize and compress images, use modern format, set width and height
- Preload only true hero asset
- Split route bundles, lazy load below-fold heavy UI
- Move work to server when client interactivity is not needed
- Reserve space for late content
- Defer or remove third-party scripts
- Cache static assets with correct headers

Accessibility:

- Use button, link, label, input, nav, main, heading in correct order
- Connect label and error with ids
- Manage focus when modal opens and closes
- Add visible focus style
- Fix contrast in design tokens, not one-off overrides
- Write alt text for meaning, empty alt for decoration

### 8. Ratchet

- New axe critical or serious violations: zero
- Keyboard blocker in critical flow: zero
- Bundle budget: must not exceed without approval
- LCP, CLS, INP proxy: must not regress beyond agreed tolerance
- Baseline metrics: must not get worse beyond tolerance
- Third-party script added: owner, purpose, weight, removal condition
- Budget loosened: approval with reason, never silent

## Setup Rules for New Projects

- Set budgets for critical routes before first release.
- Add lab gate and axe check to CI before first release.
- Decide device and network profile from target users, not developer laptop.
- Semantic HTML and visible focus are design system rules from day one.

## Setup Rules for Existing Projects

- Audit first. Baseline per critical route before fixing.
- Block new violations and regressions first. Clean old debt in waves.
- Start with money and entry routes: landing, product, cart, checkout.
- Do not chase perfect score on low-traffic page while checkout is slow or keyboard blocked.

## Evidence

```text
Mode: setup / audit / change / release
Routes tested:
Device and network profile:
Baseline metrics:
After metrics:
Bundle change:
Axe result by impact:
Keyboard check:
Field data checked or unavailable:
Budget exceptions with reason:
Checks skipped and why:
Residual risks:
```

## Anti-Patterns

- Lighthouse 100 on desktop, broken on real mobile
- Accessibility overlay widget as substitute for semantic HTML
- ARIA labels on everything
- Lazy loading hero image and hurting LCP
- Removing focus outline for design cleanliness
- Performance fix that breaks accessibility or layout stability
- Budget raised silently to make gate pass
- Axe scan on home page used as proof checkout is accessible

## Done Criteria

- Critical routes measured or skipped check declared as blind spot
- Budget gate passes or exception approved with reason
- New axe critical or serious violations zero
- Keyboard check passes on critical flow
- Bundle and third-party change recorded with owner
- Lab and field data reported separately
- Residual risks named
