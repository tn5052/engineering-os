# Stack Pack: Next.js Commerce

## Detection

- `next.config.*`, `app/` or `pages/`, `package.json`
- Product, cart, checkout, order, payment, admin routes
- Server actions, route handlers, middleware, image config

## Commands to Discover

- Install, dev, build, start
- Lint, typecheck, unit test, e2e test
- Bundle analysis, Lighthouse, axe, Playwright
- Database migration and seed commands

## Architecture Rules

- Product, cart, checkout, order, payment, catalog are features with public entry points.
- Client components must not import database, secret, payment server SDK, or admin code.
- Route handlers stay thin. Pricing, coupon, stock, tax, shipping, and permission logic live in server domain code.
- Shared UI imports no feature code. Shared domain code has owner and current users.
- Server calculates price, discount, stock, tax, shipping, and order total. Client total is display only.
- Checkout create order and payment webhook are idempotent.
- Product image has dimensions, responsive sizes, alt text, and no lazy hero image.

## Verification

- Product page, cart, checkout, payment success, payment failure, coupon reuse, double submit.
- Mobile viewport first when traffic is mostly mobile.
- Keyboard checkout, visible focus, labels, error text not color only.
- Performance budget on home, product, cart, checkout.
- Architecture boundary gate for client/server and feature imports.
- Test quality gate for pricing, coupon, stock, order state.

## Common Risks

- Client trusted price or coupon.
- Duplicate product card, price formatter, cart logic.
- Heavy client bundle from admin or editor code on storefront.
- Third-party chat, analytics, or pixel script without owner.
- Image layout shift and oversized hero.
- Order created twice on retry or double click.
- Webhook marks paid without signature or idempotency check.
