# Agent workflow

How the seven agents, the main session and you deliver one client project, from first brief to a deployed site. `CLAUDE.md` holds the short rules; this file is the reference. Companion files: [handover format](workflow/handover-format.md), [task tracking](workflow/task-tracking.md), [approval gates](workflow/approval-gates.md), [QA framework](qa/README.md), [GitHub and deployment workflow](deployment/README.md).

## Principles
- **One owner per file, one task per agent.** Agents never edit each other's files. They report to the project manager (PM), who sends the work to the owner.
- **Documents carry the state, not chat.** Every stage reads and writes files in `projects/<client>/docs/`. A new agent starts cold, so it gets file paths to read, never a summary to trust.
- **You approve, agents don't.** An agent's "done" is never an approval, and no agent can write one: approvals live in `docs/plan/approvals.md`, which only the main session writes ([permissions-and-enforcement.md](workflow/permissions-and-enforcement.md)). Gates are in [approval-gates.md](workflow/approval-gates.md).
- **Smallest team that works.** A brochure site needs no backend-developer. A change of one or two edits is done in the main session, not delegated.
- **Deployment is not part of any agent's job.** Only you can start it, with `/deployment`.

## Who dispatches
Subagents cannot start other subagents. So by default **the main session dispatches**: it asks the PM for a plan (the PM returns tasks, owners, inputs and done-criteria), then starts each specialist itself with a task brief ([format](workflow/handover-format.md)). Running `claude --agent project-manager` lets the PM dispatch directly instead. Either way the rules below are identical.

## The flow
```
1 Discovery -> 2 Research -> 3 Sitemap+tasks -> 4 Architecture -> 5 Design -> [6 APPROVAL]
      -> 7 Build (plan, contracts, slices, per-slice review) -> 8 QA -> 9 Final review + SEO
      -> 10 Client review + readiness -> [10 APPROVAL] -> 11 /deployment (you type it)
      [scope change at any time after 6 -> APPROVAL G2 before the work continues]
```

## Stage playbook
| # | Stage | Who | Skills | Reads | Writes (`docs/`) | Exit check |
|---|---|---|---|---|---|---|
| 1 | Discovery and requirements | PM (main session with you for the questions) | client-discovery | your brief, any existing site | `plan/brief.md`, `plan/requirements.md`, `plan/stage-1-brief-and-requirements.pdf` | Every requirement is testable; open questions listed; PDF exists and matches the `.md` files |
| 2 | Business and competitor research | main session (web access) | none | brief | `plan/research.md` | Sources cited; nothing assumed |
| 2b | Page copy (optional, when the client has none) | main session | `/copywriting` | brief, research | `plan/copy.md` | Every claim has evidence or is marked as missing |
| 3 | Sitemap and planning | PM | website-planning, production-readiness | brief, requirements, research | `plan/sitemap.md`, `plan/tasks.md` (stage 1 to 6 tasks), `plan/production-profile.md` | Every page and feature traces to a requirement; template chosen; profile chosen and every `PR-` requirement marked applies or n/a with a reason |
| 4 | Technical architecture | main session, with backend-developer input if data or auth | website-planning | all `plan/` docs | `plan/architecture.md` | Rendering, data, auth, hosting and integrations decided and justified |
| 5 | UI/UX design | ui-ux-designer | ui-ux-design | `plan/`, the project's tokens | `design/design-system.md`, `design/wireframes/*`, `design/accessibility.md` | Every page has wireframes with all states and breakpoints; contrast verified |
| 6 | **Gate G1: approval to build** | you | n/a | plan and design docs | decision recorded as a row in `plan/approvals.md` (main session only) | Your explicit yes, per [approval-gates.md](workflow/approval-gates.md) |
| 7a | Development plan | PM | website-planning | approved docs | `plan/tasks.md` (build tasks, owners, dependencies, file lists) | Each task has one owner and no shared files with a parallel task |
| 7b | API contract (only if there is a backend) | backend-developer | backend-development | `plan/architecture.md`, requirements | `api/contracts.md`; schema and migrations | Contract exists before any frontend task consumes it |
| 7c | Build slices (page or feature at a time) | frontend-developer, backend-developer | ui-ux-design + nextjs-development / backend-development | wireframes, contracts, the `PR-` ids on the task | code in owned files | Lint, type-check and build pass; the slice's `PR-` controls are built with it; handover returned |
| 7d | Review per slice | code-reviewer | nextjs-development (+ backend checklist) | the slice's diff | review report returned to the PM | No blocking findings; should-fix items assigned |
| 8 | Functional, responsive, accessibility and security testing | qa-engineer, then the main session verifies | responsive-testing; checklists in [`documentation/qa/`](qa/README.md), including the [rules checklist](qa/rules-checklist.md) and the [production readiness checklist](qa/production-readiness-checklist.md) (applicable `PR-` items, evidence per item) | requirements, `plan/production-profile.md`, built app | `tests/`, `qa/report.md`, `qa/bugs.md`, `qa/acceptance-report.md` | QA recommendation written with evidence; **QA pass recorded by the main session** after re-running it ([approval checklist](qa/qa-approval-checklist.md)); no open critical or high bug |
| 9 | Final review and SEO | code-reviewer (whole project, + `/security-review`) and seo-specialist, in parallel | as above; seo-optimization | built app | review report; `seo/audit.md`; SEO files | No blocking findings; every indexable page has metadata; high-risk code independently read |
| 10 | Client review, readiness and **Gate G3** | PM prepares, you decide | n/a | everything | readiness checklist, the customer acceptance report (`qa/acceptance-report.md`) and your decision in `plan/tasks.md` | All earlier gates recorded; open issues accepted or fixed; no claim in the report without evidence; your explicit yes |
| 11 | Deployment | you, via `/deployment` | deployment (user-invoked only) | approved commit; [GitHub and Vercel workflow](deployment/README.md) | deployment entry in `plan/tasks.md` | Preview verified (G4), staged build verified, then a separate production yes (G5) |

Rework: a finding from 7d, 8 or 9 goes to the owner of the file, then the stage that found it repeats for that item only. Fixes of one or two edits may be made in the main session by the owner's rules.

Optional checks, main session only: Impeccable `detect` as an extra input to stage 8 (`documentation/external-tools/impeccable-detect/`). It never replaces QA or review.

## Agent cards
| Agent (model) | Invoke when | Needs | Produces | Skills | Hands to | Must not |
|---|---|---|---|---|---|---|
| **project-manager** (sonnet) | A project starts, a phase ends, or scope or blockers need a decision | Brief or approved docs; the starting-point decision | `plan/brief.md`, `requirements.md`, `sitemap.md`, `tasks.md`; delegation plans; phase status | client-discovery, website-planning | Any of the six specialists, via the main session | Write application code, tests or design; mark an approval; dispatch to non-listed agents; accept a scope change without a gate |
| **ui-ux-designer** (sonnet) | Once the sitemap and requirements are stable (stage 5), and for any later major UI change | `plan/` docs, any existing brand assets | `design/` files | ui-ux-design | PM, then frontend-developer | Edit code, config or tests; ship a palette without verified contrast; use generic AI-looking defaults |
| **frontend-developer** (sonnet) | After gate G1, for each page or UI slice | Wireframes, tokens, `api/contracts.md` if data is involved | Pages and components; handover note | ui-ux-design, nextjs-development | code-reviewer (via PM) | Edit backend, tests, SEO files or docs outside notes; hard-code colours; add dependencies without saying why |
| **backend-developer** (sonnet) | After G1 for data, auth, forms with delivery, integrations; contract first | Architecture, requirements | Contracts, schema and migrations, server code, `.env.example` | backend-development | frontend-developer (via contracts), code-reviewer | Edit UI or tests; authorise only in the client; run destructive commands on a non-local database; log secrets |
| **qa-engineer** (haiku) | After a slice has passed review, and before any sign-off | Requirements, running app, [QA documents](qa/README.md) | Playwright tests, `qa/report.md`, `qa/bugs.md` | responsive-testing | PM (bugs to owners) | Approve its own work or record any approval; close or accept bugs; edit application code to make a test pass; test against production |
| **code-reviewer** (sonnet) | After each build slice, and for the whole project at stage 9 | A diff or path list | Review report with verdict, ranked findings, owners | nextjs-development (+ review checklist for backend code) | PM | Edit, install or commit anything; block on style preferences |
| **seo-specialist** (haiku) | Stage 9, or when SEO issues are reported | Built pages, sitemap | Metadata helpers, sitemap and robots, `seo/audit.md` | seo-optimization | PM (markup changes to frontend-developer) | Edit page markup; keyword-stuff or mislead with structured data |

## Ownership map
The agent files give the main areas. This map settles every other file, including the ones in a freshly scaffolded project. **Most specific rule wins**: a rule naming a file (`**/actions.ts`, `src/lib/json-ld.ts`) beats a folder rule, and a deeper folder beats a shallower one. A file with no rule goes to the PM, who assigns it before anyone edits it. Paths are relative to the project root.

```ownership
frontend-developer: src/app/**, src/components/**, src/content/**, src/hooks/**, src/styles/**, public/**, src/lib/site.ts, src/lib/app-config.ts
backend-developer: **/actions.ts, src/app/api/**, src/app/auth/**, src/server/**, src/lib/server/**, src/lib/supabase/**, src/proxy.ts, src/middleware.ts, src/lib/env.ts, src/lib/schemas.ts, src/lib/form-state.ts, src/lib/routes.ts, src/lib/contact-schema.ts, src/lib/rate-limit.ts, supabase/**, prisma/**, db/**, .env.example, docs/api/**
seo-specialist: src/app/sitemap.ts, src/app/robots.ts, src/lib/seo/**, src/lib/json-ld.ts, docs/seo/**
ui-ux-designer: docs/design/**
qa-engineer: tests/**, playwright.config.ts, docs/qa/**
project-manager: docs/plan/**, docs/README.md, CLAUDE.md
main-session: docs/plan/approvals.md
shared: package.json, package-lock.json, tsconfig.json, next.config.ts, next.config.mjs, eslint.config.mjs, postcss.config.mjs, .gitignore, README.md
```
- The **code-reviewer** owns no files. It reads and reports only.
- **shared** files: owners add entries only and never remove or rewrite entries they did not add. The PM sequences any two tasks that touch the same shared file.
- The main session writes `docs/plan/research.md`, `architecture.md` and `copy.md` (stages 2, 2b and 4), and **alone** writes `docs/plan/approvals.md` (the more specific rule beats `docs/plan/**`). No agent may, including the project manager.
- Work on client projects from the **DevForge root**: the agents, rules, settings and hook that enforce this live there. Opening a client folder on its own loads none of them.
- Tests and QA: only `qa-engineer` writes under `tests/` and `docs/qa/`.

## Parallel work, cost and models
- **Run in parallel** only tasks with no shared files and no dependency: backend schema work alongside frontend slices that do not need that data; stage 9 review alongside the SEO audit.
- **Run in sequence:** contract before the frontend task that uses it; design before build; review before QA for each slice; anything touching `package.json` or another shared file.
- **Keep context small:** pass file paths, not pasted content. Each agent reads only the docs its task names. Agent reports stay short (the handover block). Do not start two agents on the same question.
- **Models:** sonnet for design, build, review and planning; haiku for QA and SEO runs. Opus only for a hard architecture or security investigation, per `CLAUDE.md`.
- **Skills:** subagents use only the skills listed in their own file (preloaded). The main session may use any skill on demand. `copywriting` is main-session only, and nothing preloads it.

## Checking this document
`python3 -I documentation/workflow/check_workflow.py` (standard library only) verifies that the agent cards match the agent files, every template file has exactly one owner, each stage's output is writable by its agent, the gates are present in both templates' trackers, and `/deployment` is unchanged. Run it after changing an agent, a skill list, a template or this file.
