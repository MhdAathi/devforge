---
name: website-planning
description: Plan the structure and technical approach of a client website or web app from its discovery documents. Use for sitemaps and page structure, information architecture, navigation, user journeys, MVP and scope decisions, task breakdowns with agent owners, and technical architecture or stack decisions (rendering, data, auth, hosting, integrations). Use it whenever the user asks what pages a site needs or how a client project should be built. Not for sitemap.xml or robots.txt (seo-optimization), wireframes or visual design (ui-ux-design), or writing code.
---

# Website planning

Stages 3–4 of the workflow in `CLAUDE.md`. The route table built here is what design, development, QA and SEO all build against.

## Inputs
- `docs/plan/brief.md` and `requirements.md`. If either is missing, run client-discovery first. Planning without requirements produces pages nobody asked for.

## Outputs (in `docs/plan/`)
| File | Built from | Holds |
|---|---|---|
| `sitemap.md` | `assets/sitemap-template.md` | route table, navigation, journeys |
| `architecture.md` | `assets/architecture-template.md` | decisions with reasons |
| `tasks.md` | format below | tasks with owners, dependencies, requirement ids and files; change log |

## Workflow
0. **Production profile.** After the site type is known, use the `production-readiness` skill: choose profile S or A, write `docs/plan/production-profile.md`, and add the quality and security tasks (with `PR-` ids) to `tasks.md`.
1. **Pick the template.**
   - `${CLAUDE_PLUGIN_ROOT}/templates/corporate-website` for corporate, business, landing and portfolio sites.
   - `${CLAUDE_PLUGIN_ROOT}/templates/web-application` for apps, dashboards and booking systems.
   - Say why.
   - Classify the site type (corporate, e-commerce, SaaS, booking, dashboard and so on) with `references/website-types.md`. It lists what to add or drop per type, and the search, notification, failure-behaviour and AI decisions to record. Not every type gets the same pages or features.
2. **Build the route table.** One row per route: path, purpose, requirement IDs, rendering, auth, data, SEO type.
   - Every P0 requirement maps to at least one route. A route with no requirement behind it is a question for the client, not a default page.
   - Shape paths the way the App Router will hold them:
     - route groups such as `(marketing)`, `(app)` and `(auth)` share a layout without changing URLs
     - `[slug]` marks dynamic segments
     - `_folders` hold non-route code
   - Rendering:
     - static by default
     - ISR (time-based revalidation) for content that changes on a schedule
     - dynamic only for per-request data such as sessions or personalisation
     - Static pages are the fastest and cheapest, so every dynamic route needs a stated reason.
3. **Plan navigation.**
   - Primary navigation: 7 items or fewer, ordered by what visitors need most.
   - Footer: legal, contact, secondary pages.
   - Utility: login, cart, language.
   - Note the mobile behaviour for ui-ux-design.
4. **Map user journeys.** For each key goal (book, enquire, buy, sign up), write: entry points → routes visited → conversion → confirmation. Flag friction points (long forms, auth walls). Journeys become QA's end-to-end flows.
5. **Set scope.** Mark each route and feature MVP or Later, consistent with P0/P1/P2.
6. **Decide the architecture (stage 4).** For complex apps this step runs in the main session, where Opus may be used. Write `architecture.md`:
   - **Next.js version:** use current stable unless a constraint says otherwise. This also fixes the interceptor file: `proxy.ts` on 16+, `middleware.ts` on 15 and earlier.
   - **Data:** none, Supabase Postgres, or other, and why.
   - **Auth:** none or Supabase Auth, with the roles and what each can do.
   - **Hosting:** Vercel by default. Static export only when no server features are needed.
   - **Environments:** local, preview and production, with a separate Supabase project per environment if a database is used.
   - **Integrations:** the owner of each, and the failure behaviour.
   - **Libraries:** each frontend library with its tier from the ui-ux-design library catalogue, reason, licence and pinned version. Nothing outside the catalogue without the user's approval.
   - **Risks:** each with a mitigation.
   - Record decisions and deviations only. The baseline already lives in `.claude/rules/`.
7. **Write `tasks.md`** from the project's `docs/plan/tasks.md` template, in the format below.
   - Each task has one owner from the project-manager delegation map, its dependencies, its requirement IDs (`Covers`) and the files it may change.
   - Tasks that touch the same files run in sequence.
   - **Gates are dependencies, not rows.** Every build task depends on `G1`, and release tasks on `G3`. A gate is met only when its row exists in `docs/plan/approvals.md`, which only the main session writes. Never write or claim an approval.

## `tasks.md` format
Full spec: `${CLAUDE_PLUGIN_ROOT}/documentation/workflow/task-tracking.md`. Columns: `ID | Stage | Task | Owner | Depends | Covers | Files | Status | Done when | Result`. Status: `todo`, `doing`, `in-review`, `blocked`, `needs-approval`, `done`.
| ID | Stage | Task | Owner | Depends | Covers | Files | Status | Done when | Result |
|---|---|---|---|---|---|---|---|---|---|
| T-001 | 5 | Design system and wireframes | ui-ux-designer | — | FR-01 to FR-06 | `docs/design/**` | todo | Every page has wireframes with all states | |
| T-002 | 7 | Build home and services pages | frontend-developer | T-001, G1 | FR-01, FR-02 | `src/app/page.tsx`, `src/app/services/**` | needs-approval | Matches wireframes at 4 widths; lint, types, build pass | |

## Quality checks
- [ ] Every P0 requirement maps to a route and a task.
- [ ] Every route has rendering and auth decided.
- [ ] Every route is reachable from navigation or a journey (no orphans).
- [ ] Every task has exactly one owner, and dependencies don't loop.
- [ ] Each architecture decision has a reason, and each deviation from the default stack is justified.
- [ ] Every build task depends on `G1` and every release task on `G3`; no task row claims an approval.

## Report (10 lines or fewer)
Template chosen · route count (MVP/Later) · key architecture decisions · risks · next task and owner.
