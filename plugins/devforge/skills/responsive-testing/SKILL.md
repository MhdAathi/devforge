---
name: responsive-testing
description: Test client websites and web apps with Playwright for function, responsiveness and accessibility. Use when writing or running end-to-end tests, checking mobile, tablet and desktop layouts, testing forms and validation, running axe accessibility scans, doing QA or regression passes against acceptance criteria, setting up playwright.config, or writing QA reports and bug reports. Use it whenever someone asks whether a feature works, looks right on a phone, or is ready for sign-off. Not for Lighthouse, SEO or performance audits (seo-optimization), or for fixing application code.
---

# Responsive testing

Stage 8 of the workflow in `CLAUDE.md`. QA proves behaviour and reports defects. Fixes go to the owning agent, through the project manager.

## Inputs
- Acceptance criteria in `docs/plan/requirements.md`.
- Routes and journeys in `docs/plan/sitemap.md`.
- States and breakpoints in `docs/design/wireframes/`.
- A running local or preview URL. Never test against production data.

## Outputs
| File | Holds |
|---|---|
| `playwright.config.ts` | from `assets/playwright.config.template.ts` |
| `tests/e2e/*.spec.ts` | one spec per journey or feature, plus `responsive.spec.ts` and `a11y.spec.ts` |
| `docs/qa/report.md` | scope, pass/fail per criterion, browsers and devices, accessibility results |
| `docs/qa/bugs.md` | one entry per bug: steps, expected, actual, severity, owner |

## Workflow
0. **Check the tooling.** Is `@playwright/test` (and `@axe-core/playwright` for scans) in the project's `devDependencies`? If not, propose adding them as dev dependencies and wait for approval. Never install globally. A global `@playwright/cli` doesn't replace the project dependency.
1. **Map criteria to tests.** Write a table: criterion → spec → test name. Criteria that can't be automated (visual polish, copy tone) get a manual check instead.
2. **Configure** from the template:
   - Desktop Chromium, Firefox and WebKit.
   - Mobile (`iPhone 15`, `Pixel 7`) and tablet (`iPad (gen 7)`).
   - A `webServer` block that starts the app. `baseURL` points to local or preview only.
3. **Write journey tests** with `references/test-patterns.md`:
   - Use role and label locators and web-first assertions (`await expect(...)`).
   - Each test creates its own data. No fixed waits, and no dependence on test order.
4. **Write responsive checks.** Sweep each route at 375, 768, 1280 and 1536 px:
   - no horizontal overflow
   - primary navigation reachable
   - main CTA visible
   - nothing clipped or overlapping
   - mobile tap targets meet the size in `design-standards.md`
5. **Run accessibility checks.**
   - An axe scan per route with WCAG A and AA tags. Serious and critical violations fail the test.
   - Automated scans catch only part of the problem, so also run the manual checklist in the reference: keyboard path, focus visibility and trapping, zoom to 200%, reduced motion, screen-reader labels on key controls.
5b. **Check motion and interaction** on routes that animate, scroll smoothly or use a carousel, chart or canvas, with `references/motion-and-performance.md`: reduced motion, layout shift, smoothness, interaction responsiveness, interruptibility, keyboard use, unnecessary motion, fallbacks and third-party requests. Run them in the desktop, tablet and mobile projects.
6. **Test forms.** Cover empty submit, invalid values, a valid submit, a server error (mocked with `page.route`), double-submit prevention, and focus moving to the first error.
7. **Run:** `npx playwright test`. Re-run failures once, to separate flaky tests from real bugs. A test that only sometimes passes is a bug in the test or the app; never just retry it until it passes.
8. **Re-check the rules.** Work through `${CLAUDE_PLUGIN_ROOT}/documentation/qa/rules-checklist.md` (project records, coding, design and security rules, with the `SEC-` items for security). Every item gets a result and evidence. Each failure is a bug for the owning agent.
9. **Report.**
   - Write `report.md` and `bugs.md`.
   - Retest fixed bugs and close or reopen them.

## Quality checks
- [ ] Every acceptance criterion has a test or a recorded manual check.
- [ ] All projects (browsers and devices) pass, or every failure is logged as a bug with an owner.
- [ ] No `waitForTimeout`, no CSS or XPath locators where a role or label exists, and no shared state between tests.
- [ ] axe shows no serious or critical violations. Moderate ones are listed.
- [ ] The manual accessibility checklist is recorded in the report.
- [ ] Animated routes pass the motion and performance checks, or each failure is a bug with an owner.
- [ ] Every `RUL-` item in the rules checklist has a result with evidence; open ▲ failures are listed at the top of the report.
- [ ] Nothing ran against production. No secrets in tests or fixtures.

## Not in scope yet
Visual snapshot comparison (`toHaveScreenshot`). It needs a pinned OS, browser and font environment to avoid false diffs, so add it once CI is defined.

## Report (10 lines or fewer)
Criteria covered (automated/manual) · pass/fail per project · accessibility results · bugs by severity and owner · blockers for sign-off.
