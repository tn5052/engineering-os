---
name: performance-accessibility-gate
description: Measure and gate web performance and accessibility with budgets, Core Web Vitals, bundle size, mobile lab tests, field data when available, automated axe checks, and manual keyboard checks. Use for UI changes, landing pages, commerce flows, image or script changes, and before release.
---

# Performance Accessibility Gate

Fast and accessible are measurements, not adjectives.

## AI Failure Modes

Watch for these agent mistakes:

- Claiming fast without measuring device, network, bundle, or interaction
- Adding heavy client JavaScript for simple UI
- Images without dimensions, compression, or responsive sizes
- Fonts and third-party scripts added without budget
- Optimizing Lighthouse score instead of user experience
- Desktop-only testing while users are mostly mobile
- Div buttons, missing labels, poor focus order, low contrast
- Incorrect ARIA instead of semantic HTML
- Alt text that repeats file name or says image
- Fixing lab score and ignoring field data

## Core Rules

- Set budget before optimization.
- Mobile first when traffic is mobile.
- Lab data catches regressions. Field data shows real users.
- Automated accessibility checks catch only part of WCAG issues.
- Semantic HTML first. ARIA only when native element cannot do the job.
- Regression gate matters more than one perfect score.
- Every third-party script needs owner, purpose, and weight budget.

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

Do not copy budgets blindly. Baseline current state, then ratchet.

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
```

### 2. Baseline

Measure before change when possible:

```text
Route:
LCP lab:
CLS lab:
TBT or INP proxy:
Bundle size change:
Image weight:
Third-party weight:
Axe violations by impact:
Keyboard check result:
```

### 3. Performance Checks

Tools:

- Lighthouse CI for lab budgets in CI
- Playwright traces for interaction and layout shift debugging
- Bundle analyzer or size-limit for JavaScript budget
- WebPageTest or PageSpeed Insights for outside view
- Real user monitoring or web-vitals library for field LCP, INP, CLS

Check common causes:

- Hero image too large or discovered late
- Render-blocking CSS or fonts
- Client component where server component would work
- Hydration cost from large component tree
- Layout shift from images, ads, banners, fonts, late content
- Long tasks blocking interaction
- Waterfall API calls
- Uncached static assets

### 4. Accessibility Checks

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

### 5. Triage

| Class | Action |
| --- | --- |
| Checkout or primary flow blocked by keyboard | Blocker |
| Axe critical or serious violation in changed UI | Fix before done |
| LCP or CLS regression beyond budget | Fix or explicit approval with reason |
| Bundle increase without feature reason | Remove, lazy load, or replace |
| Old violation untouched by change | Baseline debt with owner |
| Lab noise | Re-run, use median, compare trend not one run |

### 6. Fix Patterns

Performance:

- Resize and compress images, use modern format, set width and height
- Preload only true hero asset
- Split route bundles, lazy load below-fold heavy UI
- Move work to server when client interactivity is not needed
- Reserve space for late content
- Defer or remove third-party scripts

Accessibility:

- Use button, link, label, input, nav, main, heading in correct order
- Connect label and error with ids
- Manage focus when modal opens and closes
- Add visible focus style
- Fix contrast in design tokens, not one-off overrides
- Write alt text for meaning, empty alt for decoration

### 7. Ratchet

- New axe critical or serious violations: zero
- Keyboard blocker in critical flow: zero
- Bundle budget: must not exceed without approval
- LCP, CLS, INP proxy: must not regress beyond agreed tolerance
- Third-party script added: owner, purpose, weight, removal condition

## Evidence

```text
Routes tested:
Device and network profile:
Baseline metrics:
After metrics:
Bundle change:
Axe result:
Keyboard check:
Field data checked or unavailable:
Budget exceptions:
Residual risks:
```

## Skill Eval Cases

The skill works if the agent:

- Measures before claiming performance improved
- Blocks a heavy script without owner and budget
- Replaces div button with semantic button and visible focus
- Tests modal keyboard flow, not only axe scan
- Reports lab and field data separately

## Anti-Patterns

- Lighthouse 100 on desktop, broken on real mobile
- Accessibility overlay widget as substitute for semantic HTML
- ARIA labels on everything
- Lazy loading hero image and hurting LCP
- Removing focus outline for design cleanliness
- Performance fix that breaks accessibility or layout stability
