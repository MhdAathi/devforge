# Test strategy

Aim: the fewest tests that would catch the failures that matter for a client site or app. Test behaviour users and attackers can reach, not internals. Each acceptance criterion in `docs/plan/requirements.md` gets one test or one recorded manual check.

## Levels
| Level | Tests | Tool | When to use | Corporate site | Web application |
|---|---|---|---|---|---|
| **Unit** | One function or component in isolation | Vitest (add as a dev dependency only when a project has logic worth it, with approval) | Pure logic with branches: validation schemas, formatters, role checks, price or date maths | Rare. Zod schemas and helpers only if non-trivial | Schemas, `safeNextPath`-style helpers, rate limiter, role logic |
| **Integration** | Several units with a real boundary: Server Action plus schema plus data layer | Vitest with a disposable database, or Playwright `request` against a running app | Server Actions, Route Handlers, migrations with RLS | Contact action with a stubbed delivery | Every action and route against a disposable Supabase project; **RLS tests with two users** |
| **End-to-end** | A user journey in a real browser | Playwright (`responsive-testing` skill) | Each critical journey and each acceptance criterion | Home to contact, form submit, navigation | Sign-up, confirm, sign-in, create, delete, sign-out, reset |
| **Responsive** | Layout at 375, 768, 1280, 1536 px and real device profiles | Playwright projects | Every route, once per width; mobile projects for touch | All pages | Every page and state |
| **API and forms** | Request and response behaviour without the UI; field validation and states | Playwright `request` + UI form specs | Every endpoint and form | Contact form; headers; sitemap and robots | `/api/*`, auth forms, notes form; status codes and `Cache-Control` |
| **Regression** | Prove a fixed bug stays fixed and nothing nearby broke | The suite plus one test per fixed bug | Every fix; before every approval | Same | Same |

Unit and integration tests need no browser, so they are cheap to run; start there for logic. Never test the framework or third-party libraries.

## What every project must have (minimum)
1. One end-to-end test per critical journey.
2. The four-width responsive sweep on every route (Chromium), and the mobile and tablet device projects for touch.
3. An axe scan per route (WCAG A and AA, 2.2 tags), plus the manual accessibility checklist.
4. Form tests: empty, invalid, valid, server error, double submit, focus to first error.
5. The starter checks in [starter-tests/](starter-tests/): console errors, broken links and images, security headers, redirects, protected routes.
6. For a project with accounts: an **authorisation test with two users** (user B cannot read, change or delete user A's data) and a role test (non-admin gets 404 on admin pages).
7. `npm audit`, lint, type-check and build, run by the qa-engineer and re-run by the verifier.
8. A browser and device matrix in the report (B-09 to B-11), and slow-network, offline and no-placeholder checks (B-12 to B-14).

## Regression policy
- Every fixed bug of severity medium or higher gets a test that fails without the fix. The test name carries the bug id: `BUG-014 contact form keeps input after a server error`.
- The full suite runs before each QA recommendation. Tag fast, critical-path tests `@smoke` and run them after every fix; run everything before approval.
- A flaky test is a defect in the test or the app. Fix or delete it; never ignore it or retry until green.

## Data and environments
- Local or preview only, never production data. Each test creates its own data and does not depend on order.
- Dedicated test accounts, credentials from environment variables, never committed. Saved sign-in state goes in a git-ignored file.
- A project that needs a database tests against a disposable one. Never run destructive commands against a shared or production database.

## Evidence
The exact block is in [production-readiness-checklist.md](production-readiness-checklist.md) section 3. Every pass in `docs/qa/report.md` names the command run and its result (for example `npx playwright test: 42 passed, 0 failed, 2026-12-03`), the checklist item ids covered, and where traces or screenshots are. A result without a command is a claim, not evidence.
