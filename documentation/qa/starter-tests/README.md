# Starter specs

Copy into a project and adapt; they are not part of any template. The qa-engineer owns the copies (`tests/e2e/`). Needs `@playwright/test` as a project dev dependency (see step 0 of the `responsive-testing` skill: propose it and wait for approval; never install globally).

| File | Covers | Needs a browser? | Status in DevForge |
|---|---|---|---|
| `project-routes.ts` | The one place to list a project's routes, protected routes, auth APIs and redirect routes | no | n/a |
| `security-headers.spec.ts` | SEC-H1 to H4: CSP, nosniff, referrer, permissions, framing, no `X-Powered-By`, HSTS over HTTPS, no caching of authenticated APIs | **no** (request only) | **Executed** against both templates' production builds (results in the roadmap and report) |
| `security-routes.spec.ts` | SEC-A1, SEC-P1, SEC-C2: unauthenticated access, method handling, open-redirect payloads | **no** (request only) | **Executed** (before the starter templates were removed) against the web starter's production build (unconfigured Supabase) |
| `console-links-images.spec.ts` | B-01 to B-05: console errors, failed requests, one `h1`, broken links, images and alt text | **yes** | **Executed 2026-12-08** against the (since removed) corporate starter template's production build in Chromium only (with the two request-only specs: 20 passed). Firefox, WebKit, mobile projects and the web template are not run |

## Use
1. `cp documentation/qa/starter-tests/* <project>/tests/e2e/` and edit `project-routes.ts`.
2. Build and serve the production build: `npm run build && npm start`.
3. `PLAYWRIGHT_BASE_URL=http://localhost:3000 npx playwright test security-` for the request-only specs. Run the others with the project's browser config.
4. Record results and commands in `docs/qa/report.md`.

## Limits (be honest in the report)
- The open-redirect spec exercises the failure path of an email link. The path with a **valid** token needs a configured disposable Supabase project; the redirect helper itself should also have a unit test.
- Passing these does not prove the app secure. They cover the checks that can be automated cheaply. The two-user authorisation test, XSS probes and database checks in [security-checklist.md](../security-checklist.md) are manual or need a running database.
