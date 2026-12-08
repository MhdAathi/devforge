# Rules compliance checklist

Stage 8 gate: the qa-engineer re-checks that the built project follows **every** file in `.claude/rules/` and has the records the workflow requires. Run it once the app builds, copy it into `docs/qa/report.md`, and mark each item **pass (evidence)**, **fail (BUG-id)**, **n/a (reason)** or **manual (how)**. Evidence is a command and its output, or the file and line. Never write "should pass".

Any failed item is a bug owned by the agent that owns the file. Items marked ▲ are blocking: an open ▲ failure means you recommend against QA pass. Security rules are checked by the [security checklist](security-checklist.md) (`SEC-` items). This list adds the coding and design rules, and the project records.

## Project records (P) — CLAUDE.md "Required docs"
- RUL-P01 ▲ `docs/plan/` has `brief.md`, `requirements.md`, `architecture.md`, `tasks.md`, and `stage-1-brief-and-requirements.pdf` newer than both `.md` files
- RUL-P02 ▲ `docs/design/design-system.md` exists and names the palette, type pair, radius scale, motion choices and chosen visual-craft rules
- RUL-P03 `docs/plan/architecture.md` lists every library with tier, reason, licence and version, and every P2 or P3 library has a recorded user approval. Compare with `package.json` dependencies: nothing installed is missing from the list
- RUL-P04 Font, image and library licences are recorded; every image has a source and licence noted
- RUL-P05 `docs/plan/approvals.md` has the stage 6 approval before development started (read only; never edit)

## Coding standards (C) — `coding-standards.md`
- RUL-C01 ▲ `npm run lint`, `npx tsc --noEmit` and `npm run build` pass with no new warnings
- RUL-C02 ▲ App Router only: `src/app/` exists, no `pages/` directory
- RUL-C03 `"use client"` appears only on leaf components that need state, effects or browser APIs (grep, list each with its reason)
- RUL-C04 No data fetching in `useEffect`; mutations go through Server Actions or Route Handlers; business logic is in `src/server/` or `src/lib/`
- RUL-C05 No raw `<img>`, no `<a href="/...">` for internal links, fonts through `next/font` with `display: swap`
- RUL-C06 ▲ `strict: true`; grep finds no `any`, and no `@ts-ignore` without a reason
- RUL-C07 Root `error.tsx` and `not-found.tsx` exist, plus one per major route group; no empty `catch`
- RUL-C08 Every async UI has loading, error and empty states; forms keep input on failure and disable submit while pending
- RUL-C09 Components under about 150 lines, one export per file, kebab-case files (or the project's one consistent style), no commented-out code
- RUL-C10 Only the LCP image is eager or high priority; the rest are lazy with `sizes`
- RUL-C11 Lighthouse: LCP under 2.5 s, CLS under 0.1, INP under 200 ms (record the numbers)
- RUL-C12 No duplicate libraries for one job (one icon set, one motion engine, one date or validation library); lockfile committed

## Design standards (D) — `design-standards.md`
- RUL-D01 ▲ Tokens only: grep components for hard-coded hex colours and arbitrary `px` values; each hit is a bug or a documented exception
- RUL-D02 At most two font families; body text 16px or more; one `h1` per page and headings follow the outline
- RUL-D03 ▲ No horizontal scroll at 375, 768, 1280 and 1536 px (covered by R-01); touch targets 44×44px or more (R-05)
- RUL-D04 ▲ Accessibility: axe has no serious or critical violations; contrast 4.5:1 text and 3:1 large text and UI; skip link, `lang` attribute, visible focus ring, keyboard path complete (A- items)
- RUL-D05 Every image has meaningful `alt` or `alt=""` if decorative; icon-only buttons have accessible names; icons come from one set
- RUL-D06 ▲ Reduced motion: with `prefers-reduced-motion: reduce` nothing moves except opacity fades; animation uses only `transform` and `opacity` (blur only on icon swaps of 24px or less and 200ms or less); no motion longer than 500ms
- RUL-D07 Hover, focus, active, loading and disabled states exist on interactive elements; empty, loading and error states are designed
- RUL-D08 Forms: visible labels (no placeholder-only), inline errors tied to fields, correct `type` and `autocomplete`, required fields marked, privacy notice linked where personal data is collected
- RUL-D09 No generic tells from `generic-tells.md` (purple-blue gradient hero, identical icon-card grid only, lorem ipsum, emoji icons, uniform rounded-xl plus shadow-lg); no placeholder copy left
- RUL-D10 Visual craft rules the design system chose are present in code: concentric radius, alpha borders, OKLCH tokens and gradients, matched icon weight, masked edges, dark-surface steps, multiply blending (check only the ones recorded in `design-system.md`)
- RUL-D11 Media: video has a poster, captions or transcript, a pause control and no autoplay with sound
- RUL-D12 Corporate sites: value proposition and CTA above the fold, trust signals, contact path in header and footer. Web apps: consistent navigation, confirmation for destructive actions, feedback after actions

## Security rules (S) — `security-rules.md`
- RUL-S01 ▲ The whole [security checklist](security-checklist.md) is complete, one result per `SEC-` item, covering each section of `security-rules.md`
- RUL-S02 ▲ `git check-ignore .env.local` succeeds and `.env.example` has dummy values only; no secret in source, tests, docs or git history
- RUL-S03 Privacy, terms and cookie pages exist where the site collects data or sets non-essential cookies; consent comes before non-essential scripts

## Result
Write at the top of `report.md`: items passed, failed, n/a and manual, the open ▲ failures, and the bug ids. The verifier re-runs a sample (see the [approval checklist](qa-approval-checklist.md)).
