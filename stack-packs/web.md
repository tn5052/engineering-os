# Stack Pack: Web

## Detection

- package.json
- next.config, vite.config, webpack config, angular.json, svelte.config, nuxt.config
- src, app, pages, components folders

## Commands to Discover

- Install
- Dev
- Test
- Lint
- Typecheck
- Build
- Preview
- Dead code
- Duplication
- Bundle analysis

## Verification

- Unit tests
- Component tests
- Browser flow
- Responsive screenshots
- Accessibility checks
- Performance budget
- Console errors
- Network failures
- Unused files, exports, dependencies
- Duplicate components and hooks

## Common Risks

- Client-side price or permission logic
- Duplicate components
- Inconsistent design tokens
- Large bundle
- Layout shift
- Missing loading, empty, and error states
- Forms without server validation
- Framework route, layout, loading, error, and metadata files flagged as unused
- Dynamic import and lazy component missed by static graph
- Stale feature flag branch in UI

## Rules

- Reuse design system components first.
- Search existing component, hook, formatter, and validator before creating new one.
- Server calculates money, stock, coupon, and permissions.
- Every form needs server validation.
- Every async screen needs loading, empty, error, and success states.
- Framework convention files are protected entry points in dead code audit.
