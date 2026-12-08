> **Plugin mode.** This is DevForge's root `CLAUDE.md`, shipped as a document because a plugin cannot load a `CLAUDE.md`.
> The open folder is the client project: read `projects/<client>/` as the open folder, `.claude/agents` and `.claude/rules` as the plugin's `agents/` and `rules/`.
> `documentation/...` and `templates/...` live under `${CLAUDE_PLUGIN_ROOT}`. Work happens in the open folder, never in the plugin folder.

# DevForge: AI-Powered Development System

DevForge is an AI-powered development system that coordinates specialised AI agents, reusable skills, and structured workflows to build professional software projects.

This workspace builds professional websites and full-stack web applications for multiple clients: corporate and business websites, landing pages, portfolios, full-stack web apps, admin dashboards, and booking/management systems.

## Workspace layout
```
.claude/agents/      specialist subagents (their own instructions live there)
.claude/rules/       coding, design, and security rules (loaded automatically)
projects/<client>/   one self-contained project per client
${CLAUDE_PLUGIN_ROOT}/templates/           starter references: corporate-website, web-application
${CLAUDE_PLUGIN_ROOT}/documentation/       DevForge-level docs (processes, decisions), never client data
```

## Rules
These rules apply to all work and load automatically from `.claude/rules/`:
- [coding-standards.md](.claude/rules/coding-standards.md): Next.js, React, TypeScript, components, errors, performance, dependencies.
- [design-standards.md](.claude/rules/design-standards.md): UI/UX, responsive, design systems, accessibility, motion.
- [security-rules.md](.claude/rules/security-rules.md): secrets, validation, APIs, auth, database, XSS. These rules are non-negotiable.

## Default stack
Next.js (App Router), React, TypeScript, Tailwind CSS, shadcn/ui, Lucide icons, Motion, PostgreSQL/Supabase, Playwright.

Pick only what each project needs, and classify the site type first with `${CLAUDE_PLUGIN_ROOT}/skills/website-planning/references/website-types.md` (types differ in pages, design, data and QA; never force one type's needs on another):
- Landing pages, portfolios, and brochure sites: static or ISR, no database, no auth. Skip the backend unless there's a form or CMS.
- Web apps, dashboards, and booking systems: add PostgreSQL/Supabase, auth, and Server Actions or Route Handlers.
- Motion: only when the design calls for more than CSS transitions.
- Add shadcn/ui components one at a time, as they're needed.
- Every other frontend library comes from `${CLAUDE_PLUGIN_ROOT}/skills/ui-ux-design/references/library-catalogue.md` (tiers, licences, measured sizes). Templates stay lean: nothing is preinstalled.

## Agent team
| Agent | Model | Use for |
|---|---|---|
| project-manager | sonnet | Planning, task breakdown, delegation, progress, quality gates |
| ui-ux-designer | sonnet | Design system, wireframes, responsive and accessibility specs |
| frontend-developer | sonnet | Pages, components, styling, client logic |
| backend-developer | sonnet | APIs, database, auth, integrations |
| qa-engineer | haiku | Functional, responsive, and accessibility testing, Playwright |
| code-reviewer | sonnet | Quality, security, performance review (read-only) |
| seo-specialist | haiku | Metadata, JSON-LD, sitemap, semantic HTML, content SEO |

Delegation rules:
- Each file has one owner agent (ownership is defined in each agent's file). Agents never edit another agent's files. They report needed changes to the project manager.
- Tasks that touch the same file run in sequence. Only independent tasks run in parallel.
- Use the main session (not an agent) for research, architecture, and small fixes that need one or two edits.
- Run `claude --agent project-manager` to let the project manager dispatch specialists directly. Otherwise the main session dispatches from the project manager's plan.

## Model use
- **Sonnet**: default for development and coordination.
- **Haiku**: lightweight or repetitive work such as test runs, SEO checks, bulk metadata, and formatting.
- **Opus**: only for complex architecture, hard debugging after one failed Sonnet attempt, and security-critical investigation. Use a per-call `model: opus` override or switch the main session with `/model`, then switch back.
- Don't escalate the model for routine work.

## Mandatory workflow
| # | Stage | Owner | Output (in `docs/`) |
|---|---|---|---|
| 1 | Requirement analysis | project-manager | `plan/brief.md`, `plan/requirements.md`, plus a `stage-1-brief-and-requirements.pdf` copy (auto-rebuilt) |
| 2 | Business and competitor research | main session (web access) | `plan/research.md` |
| 3 | Sitemap, planning and production profile | project-manager | `plan/sitemap.md`, `plan/tasks.md`, `plan/production-profile.md` |
| 4 | Technical architecture | main session, with backend-developer input | `plan/architecture.md` |
| 5 | UI/UX design | ui-ux-designer | `design/` |
| 6 | **Human approval** | user | approval recorded in `plan/approvals.md` (main session only) |
| 7 | Development | frontend- and backend-developer | code, `api/contracts.md` |
| 8 | Functional, responsive, rules and production-readiness testing | qa-engineer | `qa/report.md`, `qa/bugs.md`, `qa/acceptance-report.md` |
| 9 | Code and security review | code-reviewer (+ `/security-review`), seo-specialist | review report, `seo/audit.md` |
| 10 | **Final approval** | user | approval recorded in `plan/approvals.md` (main session only) |
| 11 | Deployment | main session, via `/deployment` after stage 10 approval | deployment notes in `plan/tasks.md` |

- Never skip stages 6 and 10. Stop and wait for explicit user approval. An agent's sign-off does not count as approval.
- **G2, scope changes:** after the stage 6 approval (G1), any major scope change (a page, feature, integration, user role, data model or hosting target, or anything that changes cost, timeline or legal exposure) needs the user's approval before work on that change begins.
- `${CLAUDE_PLUGIN_ROOT}/documentation/agent-workflow.md` is the authoritative agent coordination workflow: stage playbook, file ownership map, handover and task formats, and approval gates G1 to G5 (in `${CLAUDE_PLUGIN_ROOT}/documentation/workflow/`). If it ever conflicts with this file, this file's approval and deployment rules win.
- Fixes from stages 8–9 go back to the owning agent, then repeat the stage that found them.
- Optional, on demand, main session only: `/copywriting` for page copy (before stage 5). Impeccable `detect` as an extra stage 8 check via `${CLAUDE_PLUGIN_ROOT}/documentation/external-tools/impeccable-detect/run-detect.sh`. Neither replaces QA or review.
- Never deploy, push, or touch production without explicit approval for that action.

## Deployment
- **`/deployment` is the only way to deploy.** It is a user-triggered skill (`disable-model-invocation: true`). Claude never starts it on its own and no agent preloads it. Asking in plain words ("deploy this") doesn't run it, so tell the user to type the command. It runs in the main session only, after the stage 10 approval is recorded.
- It deploys to **preview** by default. **Production needs its own explicit confirmation** at that moment, even when the command was invoked with `production`, and approving a preview doesn't count.
- **Never deploy automatically.** No agent, hook, schedule or other skill may deploy, push to a production branch, promote a deployment or change DNS.

## Client isolation
- Every client lives only in `projects/<client>/`, with its own docs, `.env`, git repository, and dependencies.
- Never copy code, credentials, content, or requirements between clients. Shared patterns go into `${CLAUDE_PLUGIN_ROOT}/templates/` in generic form.
- Project-specific decisions go in `projects/<client>/CLAUDE.md`, which loads when working in that folder. It overrides defaults here, but never the security rules.
- Required docs for every project: brief, requirements, architecture, design system, progress (`plan/tasks.md`), and test results (`qa/report.md`).

## Token efficiency
- Use only the agents the task needs. A landing page usually needs no backend-developer.
- Read the project's `docs/` before investigating. Reuse existing docs and don't redo research.
- Don't re-read files already in context. Don't start two agents on the same question.
- Agent reports stay short: what was done, files changed, open issues.
- Delegate only when the work is independent and large enough to be worth starting an agent cold.
- Read a skill's `references/` only when a step names them. Batch independent checks in one command, and don't re-run a validator that passed with no edits since.
- Detail belongs in `references/` and `${CLAUDE_PLUGIN_ROOT}/documentation/`, not in this file or the agents. Size budgets and measurements: `${CLAUDE_PLUGIN_ROOT}/documentation/workflow/token-efficiency.md`.
