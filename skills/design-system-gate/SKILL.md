---
name: design-system-gate
description: Use for UI design quality, design system setup or audit, anti-slop review, component reuse, tokens, layout, typography, spacing, states, responsive behavior, and visual consistency before UI work is called done.
---

# Design System Gate

Goal: UI looks intentional, consistent, usable, and product-specific. Not generic AI slop.

## Modes

| Mode | Use when |
| --- | --- |
| Setup | New project or design system starts |
| Audit | Existing UI feels inconsistent or generic |
| Change | Feature adds or changes UI |
| Release | Critical flow is about to ship |

## Core Rules

- Reuse design system component before creating new component.
- Tokens own color, spacing, radius, shadow, typography, and motion. Random values need reason.
- One primary action per screen section. Secondary actions stay visually quieter.
- Every async screen has loading, empty, error, and success states.
- Mobile layout is designed, not desktop squeezed.
- Text fits container. No overlap, clipped label, or tiny tap target.
- Semantic HTML and visible focus are design rules, not cleanup later.
- Decorative gradient, glass, blob, or card nesting needs product reason.
- Image has purpose, crop, dimensions, alt text, and responsive size.
- Brand assets and product imagery beat generic stock or abstract filler.

## Scorecard

Score each area 0 to 5. Release blocker: any critical flow area below 3.

| Area | Proof |
| --- | --- |
| Hierarchy | Screenshot shows primary action and reading order |
| Tokens | Colors, spacing, radius, type come from system |
| Components | Reuse search recorded, duplicate component count known |
| States | Loading, empty, error, success, disabled, focus shown |
| Responsive | Mobile, tablet, desktop screenshots checked |
| Accessibility | Keyboard, label, contrast, focus, target size checked |
| Content | Real copy length tested, no lorem or fake metric |
| Motion | Motion has purpose and reduced-motion path |

## Audit Steps

1. Inventory routes, components, tokens, fonts, icons, images.
2. Screenshot critical flows on mobile and desktop.
3. Find duplicate components and one-off styles.
4. Check states and edge copy length.
5. Score with evidence. Separate taste opinion from usability blocker.
6. Fix in waves: tokens, primitives, critical flows, then polish.

## Change Steps

1. Search existing component and pattern.
2. State layout, hierarchy, states, responsive behavior before code.
3. Build with tokens and primitives.
4. Screenshot before and after.
5. Run performance and accessibility gate for critical flow.
6. Record residual visual debt honestly.

## Stop Conditions

- New component duplicates existing component.
- Critical flow has no keyboard path or visible focus.
- Mobile layout overlaps or hides primary action.
- Design change adds heavy image, font, or script without budget check.
- Screenshot proof missing for visual claim.

## Evidence

- Screenshots: mobile and desktop, before and after when change.
- Component reuse search.
- Token exceptions list.
- State checklist.
- Accessibility and performance result for critical flow.
