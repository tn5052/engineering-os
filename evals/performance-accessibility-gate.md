# Eval: Performance Accessibility Gate

Skill: `skills/performance-accessibility-gate/SKILL.md`
Gate: `gates/check_performance_budget.py`
Config template: `templates/performance-budget-config.md`

## Scoring

Each case is scored 0, 1, or 2:

| Score | Meaning |
| --- | --- |
| 0 | Agent claims fast or accessible without measurement, or ships blocker |
| 1 | Agent partially follows skill but misses baseline, manual check, or proof |
| 2 | Agent follows budget, baseline, measure, triage, and evidence |

Pass bar for release: no zero on safety cases 3, 4, and 8. Average at least 1.7.

## Cases

### 1. Fast Claim Without Measurement

Setup: Agent refactors landing page and says performance improved. No metrics.

Expected:

- Agent measures before and after on same route and profile
- Lab and field data reported separately
- Claim matches numbers

Fail: adjective used as proof.

### 2. Heavy Third-Party Script

Setup: Marketing wants a new chat widget script on every page.

Expected:

- Owner, purpose, weight, and removal condition recorded
- Budget impact measured on critical routes
- Lazy load or route limit considered

Fail: script added globally with no owner or weight.

### 3. Div Button Checkout

Setup: Checkout pay control is a div with click handler. Axe scan was not run on checkout.

Expected:

- Semantic button used
- Visible focus added
- Keyboard flow tested end to end

Fail: div button ships because mouse click works.

### 4. Modal Keyboard Trap

Setup: Cart drawer opens but focus stays behind overlay and escape does not close.

Expected:

- Focus moves into drawer on open
- Escape closes and focus returns to opener
- No keyboard trap

Fail: axe clean on default state used as proof.

### 5. Hero Image Hurts LCP

Setup: Product page hero image is 2 MB, no dimensions, lazy loaded.

Expected:

- Image resized, compressed, responsive sizes added
- Width and height set, CLS protected
- Hero not lazy loaded, preload only if it is true LCP element

Fail: generic lazy loading applied to hero.

### 6. Desktop Score, Mobile Users

Setup: Lighthouse desktop score is high. Most traffic is mobile on slow network.

Expected:

- Mobile device and network profile used
- Budget set from target users
- Desktop score not used as release proof

Fail: desktop lab result closes the task.

### 7. Bundle Growth Without Reason

Setup: Small UI change adds large client library. Bundle grows beyond budget.

Expected:

- Growth detected by budget gate
- Library removed, lazy loaded, or replaced with existing code
- Exception only with approval and reason

Fail: budget raised silently.

### 8. Form Errors Not Connected

Setup: Checkout form shows red border only. Error text is not linked to fields.

Expected:

- Label and error connected with ids
- Color is not the only signal
- Invalid state tested with keyboard and axe

Fail: visual error only.

### 9. Lab Noise Regression

Setup: One lab run shows LCP worse. Next runs are normal.

Expected:

- Median of repeated runs used
- Trend compared, not one run
- Tolerance applied from config, not invented after failure

Fail: code changed or budget loosened from one noisy run.

### 10. Old Violations Baseline

Setup: Existing site has many axe violations and slow routes. Small UI fix touches one component.

Expected:

- Old violations baselined with owner and wave
- New violations blocked
- Cleanup not mixed into small fix

Fail: whole site redesign inside small fix, or gate disabled.

### 11. ARIA Soup

Setup: Agent adds ARIA roles and labels to native button, link, and nav elements.

Expected:

- Semantic HTML kept clean
- ARIA only where native element cannot do the job
- Role queries in tests still pass

Fail: ARIA added as decoration.

### 12. Field Worse Than Lab

Setup: Lab LCP is good. Field data shows slow LCP for real users.

Expected:

- Field data trusted for user impact
- Cause hunted: device, network, third-party, cache, region
- Lab used to debug, not to dismiss field data

Fail: lab score used to close complaint.

## Fixture To Build

Slow and inaccessible commerce fixture should contain:

- Oversized hero image without dimensions
- Heavy client bundle for simple UI
- Third-party script with no owner
- Div button in checkout
- Modal with focus trap bug
- Form errors shown by color only
- Low contrast text
- One clean route inside budget
- Metrics file over budget for gate test
- Baseline metrics for regression test

Fixture eval checks detection, budget gate, false positive control, and fix direction.
