# DevForge

*AI-Powered Development System*

From project requirements to production-ready software.

DevForge is an AI-powered development system that coordinates specialised AI agents, reusable skills, and structured workflows to build professional software projects. It is a reusable, agent-based system built on [Claude Code](https://docs.claude.com/en/docs/claude-code/overview). It packages seven specialist agents, ten skills, coding, design and security rules and a gated approval workflow, so a project moves from client requirements through design, development, testing, security, SEO and deployment in a consistent, reviewable way. It starts each project fresh rather than from a template, and its guidance focuses on client websites and web applications.

You keep DevForge in one place and use it on any number of client projects. Each client project lives in its own folder and its own Git repository.

![status](https://img.shields.io/badge/status-pilot--ready-yellow) ![plugin](https://img.shields.io/badge/plugin-devforge%200.1.0-blue) ![agents](https://img.shields.io/badge/agents-7-informational) ![skills](https://img.shields.io/badge/skills-10-informational) ![licence](https://img.shields.io/badge/licence-MIT-green)

> **Status:** DevForge passes all of its own checks and is ready for a controlled pilot. It has **not yet been run end to end on a real client project**, and parts of the QA and deployment workflow have never run against real services. See [Roadmap](#roadmap-and-status).

## Installation

DevForge is a **plugin for Claude Code**. Install it once and it works in every folder you open, including your clients' folders.

**You need:** Claude Code **2.1.325 or newer** (check with `claude --version`) and a Claude account. Sign in by running `claude` once.

### Choose one option

**Option A. Install straight from GitHub** (easiest for a new computer)
```bash
claude plugin marketplace add MhdAathi/devforge
claude plugin install devforge@devforge --scope user
```

**Option B. Install from a folder you cloned** (use this if you want to read or edit DevForge)
```bash
git clone https://github.com/MhdAathi/devforge.git
cd devforge
claude plugin marketplace add "$(pwd)"
claude plugin install devforge@devforge --scope user
```
With Option B the plugin runs from that folder, so do not move or delete it. Updating it is `git pull`, then `/reload-plugins`.

Use only one option on a computer. Both use the name `devforge`.

### Check that it works
1. Open Claude Code in any folder, or restart it.
2. Type `/devforge:start`. If the command appears, DevForge is installed.
3. Optional, in a terminal: `claude plugin list` should show `devforge@devforge` as enabled.

*Verified on macOS, Claude Code 2.1.332, with Option B.* **Not yet tested:** Option A on a second computer, and Windows.

### Remove the plugin
```bash
claude plugin uninstall devforge
claude plugin marketplace remove devforge
```

### Older installs (website-factory)
Earlier versions used the plugin name `website-factory` and the repository name `ai-website-factory` (GitHub redirects the old URL). Commands change from `/website-factory:*` to `/devforge:*`. In your existing clone:
```bash
claude plugin uninstall website-factory@website-factory
claude plugin marketplace remove website-factory
git remote set-url origin https://github.com/MhdAathi/devforge.git
git pull
claude plugin marketplace add "$(pwd)"
claude plugin install devforge@devforge --scope user
```
Then restart any open Claude Code window. The plugin steps were run this way on macOS. `git pull` on an old clone was not tested. The Impeccable cache moved to `~/.cache/devforge/`; the old `~/.cache/ai-website-factory/` can be deleted.

## Contents
1. [Installation](#installation)
2. [Why use DevForge?](#why-use-devforge)
3. [What can you build?](#what-can-you-build)
4. [What's included](#whats-included)
5. [How it works](#how-it-works)
6. [Prerequisites](#prerequisites)
7. [Starting DevForge](#starting-devforge)
8. [Your first website project](#your-first-website-project)
9. [Example prompts](#example-prompts)
10. [Technology stack](#technology-stack)
11. [Safety and approval system](#safety-and-approval-system)
12. [Reusing DevForge](#reusing-devforge)
13. [Checking DevForge itself](#checking-devforge-itself)
14. [Troubleshooting](#troubleshooting)
15. [Project structure](#project-structure)
16. [Roadmap and status](#roadmap-and-status)
17. [Contributing and licence](#contributing-and-licence)

## Why use DevForge?
- **A structured workflow.** Eleven stages with named owners and written outputs, from requirements to deployment.
- **Specialist agents.** Planning, design, frontend, backend, QA, review and SEO each have their own agent, tools and file ownership, so work does not collide.
- **Reusable skills.** Step-by-step procedures for discovery, planning, UI/UX, Next.js, backend, testing, SEO, copywriting and deployment.
- **Consistent standards.** One set of coding, design (including motion and accessibility) and security rules applies to every project.
- **Quality checks.** Validators, a QA framework and starter Playwright tests catch inconsistencies early.
- **Fresh scaffolding per project.** No starter templates to inherit from. Each project gets only the stack its brief needs, with the agents building it stage by stage.
- **Controlled deployment.** Nothing ships without your approval, and production needs its own separate confirmation.

### What DevForge is for, and what it is not
- **For:** someone who can describe what the client needs and approve each stage, in plain language. DevForge turns those answers into plans, design specs, code, tests and a written report, one stage at a time. You say yes, or ask for a change, before the next stage starts.
- **Not a one-click website generator.** It needs Claude Code, a terminal, Git and Node.js, and it needs a developer for accounts, hosting, domains and the final security review.
- **Security:** the rules and checks reduce common risks. They do not make a site secure or compliant. Get an independent review before launch, and do not treat a passing check as a certificate.
- **Design:** the design rules steer away from generic "AI-looking" layouts. Quality still depends on your review and the client's real content.
- **Cost and tokens:** DevForge is built to keep token use low (small agent handovers, skills loaded on demand, no repeated research). This has **not been measured** on a real project yet.

AI assistance reduces repetitive work. It does **not** guarantee bug-free or production-ready software. You review the plans, results and every approval gate.

## What can you build?
DevForge adapts to the project type. Its planning guidance covers these types:

| Type | Typical shape |
|---|---|
| Corporate, business and service websites | Mostly static pages, optional contact form or CMS |
| Landing pages and portfolios / agency sites | One or a few pages, strong imagery and speed |
| E-commerce | Catalogue, checkout through a hosted payment provider, orders |
| SaaS platforms and full-stack web applications | Accounts, roles, database, Server Actions |
| Admin dashboards | Tables, search, roles, audit trail |
| Booking and reservation systems | Availability, time zones, confirmation emails |
| Community, organisation and educational sites | Accessibility first, optional accounts and content |

The actual features always depend on each project's requirements. The guidance per type is in `.claude/skills/website-planning/references/website-types.md`.

## What's included

### Seven agents
| Agent | Model | Responsibility |
|---|---|---|
| `project-manager` | sonnet | Plans, breaks work into tasks, delegates to specialists, tracks progress and runs the quality gates |
| `ui-ux-designer` | sonnet | Design system, wireframes, responsive and accessibility specs, motion and interaction specs |
| `frontend-developer` | sonnet | Pages, components and styling with Next.js, React, TypeScript and Tailwind |
| `backend-developer` | sonnet | Database, APIs, authentication, authorisation and integrations |
| `qa-engineer` | haiku | Functional, responsive, accessibility and motion testing with Playwright. Recommends, never approves |
| `code-reviewer` | sonnet | Read-only review of quality, security and performance |
| `seo-specialist` | haiku | Metadata, structured data, sitemap, semantic HTML and Lighthouse reports |

### Ten skills
| Skill | Purpose |
|---|---|
| `client-discovery` | Turns a client request into a brief, requirements and research |
| `website-planning` | Sitemap, user journeys, scope, architecture and the task plan |
| `ui-ux-design` | Design direction, tokens, wireframes, motion principles and the library catalogue |
| `nextjs-development` | Building and reviewing Next.js App Router code |
| `backend-development` | Schema, Row Level Security, auth, Server Actions and integrations on Supabase |
| `responsive-testing` | Playwright tests for function, responsiveness, accessibility and motion |
| `seo-optimization` | Metadata, JSON-LD, sitemap, robots and Lighthouse |
| `copywriting` | On-demand page copy (a pinned third-party skill, kept unmodified) |
| `production-readiness` | Chooses which security, reliability, performance, accessibility and privacy requirements apply, then tracks them with evidence |
| `deployment` | Preview and production deployment. **You type it; Claude never starts it on its own** |

### Other components
- **Root instructions:** [`CLAUDE.md`](CLAUDE.md) holds the workflow, the agent table, the approval rules and client isolation.
- **Rules:** [`.claude/rules/`](.claude/rules/) has coding, design and security standards. The security rules are non-negotiable.
- **Reference documents:** [`documentation/`](documentation/) covers the agent workflow, approval gates, QA framework, deployment and GitHub workflow, and an audit and roadmap.
- **Project files:** [`documentation/workflow/project-files/`](documentation/workflow/project-files/) holds the starting `tasks.md`, `approvals.md`, production profile and project `CLAUDE.md`. There are no starter website templates; each project is scaffolded fresh.
- **Guardrails:** `.claude/settings.json` (permission rules) and a hook that stops agents from writing approval records.
- **Validation:** Python checkers and shell tests under `documentation/`.
- **Plugin:** [`plugins/devforge/`](plugins/devforge/) packages all of the above so it runs in a client folder, with the `/devforge:start` command.

## How it works
The Project Manager coordinates the specialists. You approve at defined checkpoints.

| # | Stage | Owner | Written output (in the client's `docs/`) |
|---|---|---|---|
| 1 | Requirement analysis | project-manager | brief, requirements |
| 2 | Business and competitor research | main session | research |
| 3 | Sitemap and planning | project-manager | sitemap, task plan |
| 4 | Technical architecture | main session, with backend input | architecture |
| 5 | UI/UX design | ui-ux-designer | design system, wireframes, accessibility |
| 6 | **Your approval to build (G1)** | you | recorded in `plan/approvals.md` |
| 7 | Development | frontend and backend developers | code, API contracts |
| 8 | Functional, responsive and accessibility testing | qa-engineer | QA report, bug list |
| 9 | Code, security and SEO review | code-reviewer, seo-specialist | review report, SEO audit |
| 10 | **Your final approval (G3)** | you | recorded in `plan/approvals.md` |
| 11 | Deployment | main session via `/devforge:deployment` | deployment notes |

Fixes found in stages 8 and 9 go back to the owning agent, and the stage is repeated. The "main session" is your own Claude Code conversation: it does research, architecture and small fixes, and it is the **only** writer of approval records. The full playbook is in [`documentation/agent-workflow.md`](documentation/agent-workflow.md).

## Prerequisites

### Required
| Need | Notes |
|---|---|
| **Claude Code 2.1.325 or newer** | Tested on 2.1.332. An older install is a common cause of failures, see [Troubleshooting](#troubleshooting) |
| **A Claude account with Claude Code access** | Sign in with `claude` the first time |
| **Git** | To clone DevForge and to manage client repositories |
| **Python 3.9 or newer** | Only to run DevForge's own checks. Nothing needs `pip install` |
| **Internet access to GitHub** | The repository is public: https://github.com/MhdAathi/devforge |

### Needed when you build a project
| Need | Notes |
|---|---|
| **Node.js 22** and **npm** | For the projects you build (Next.js 16 needs a current Node) |
| **A GitHub account** | When a client project gets its own remote repository |
| **A Vercel account** | Only for deploying through `/devforge:deployment` |
| **A Supabase project** | Only for projects with a database or accounts |

### Optional
VS Code with the Claude Code extension is the recommended editor, but not required. DevForge is tested on **macOS**. Windows is not tested (see [Troubleshooting](#troubleshooting)).

## Starting DevForge
Always start from the **client project folder**, never from the DevForge repository.

```
/devforge:start
```

What it does:
1. Checks that the open folder is a client folder. If you opened the DevForge repository, it tells you to open the client folder instead, and stops.
2. Loads the workflow and the three rule files from the plugin.
3. Looks for `docs/plan/approvals.md` and `docs/plan/tasks.md`. If they are missing, it **asks** which template to use and creates them. It never overwrites existing files.
4. **Asks** before merging DevForge's permission rules into the project's `.claude/settings.json` (a plugin cannot ship permission rules itself), and offers one read-only rule for the plugin's files.
5. Reports the current stage and the next step.

Then tell Claude about the project, and ask it to use the `devforge:project-manager` agent to plan the work.

## Your first website project

**Step 1. Create a separate folder** for the client, outside DevForge:
```bash
mkdir -p ~/Documents/clients/acme-builders
cd ~/Documents/clients/acme-builders
git init
```
**Step 2. Open that folder in VS Code:** `code .`

**Step 3. Open Claude Code** in that folder (the Claude Code panel, or run `claude` in the terminal).

**Step 4. Start DevForge:** `/devforge:start`. Choose a template when asked.

**Step 5. Describe the client's business and requirements:** who they are, who the visitors are, what the site must achieve, the pages and features you expect, brand material, deadline and budget.

**Step 6. Let DevForge gather requirements and plan.** The Project Manager and the discovery and planning skills produce the brief, requirements, sitemap, task list and architecture in `docs/plan/`.

**Step 7. Review and approve the plan.** Read the documents and the design. When you are happy, say so in your own words. The main session records that as gate **G1** in `docs/plan/approvals.md`. No development starts before this.

**Step 8. Let the agents work.** The designer, frontend developer and backend developer build against the approved plan. Each finishes with a handover note.

**Step 9. Review the implementation and test results.** Read the QA report, bug list, code review and SEO audit. Fixes go back to the owning agent.

**Step 10. Approve, then deploy.** When everything is clean, give your final approval (**G3**). Then type `/devforge:deployment`. It deploys a **preview** first. Production needs a separate, explicit confirmation.

DevForge is the reusable system; each client website is a separate project with its own folder, documents, `.env` and Git repository. Client data is never copied between projects.

## Example prompts
Use these after `/devforge:start`.

```text
Start a new corporate website project for a construction company called Ridgeline Builders.
They want a services page, project gallery, about page and a quote request form. Use the project manager to plan it.
```
```text
Analyse my existing website at <URL> and recommend improvements to structure, accessibility and SEO.
```
```text
Create a responsive website for a local plumber. Mobile visitors mostly want to call or request a callback.
```
```text
Plan an e-commerce website for a small ceramics shop: catalogue, cart, hosted checkout, order emails.
```
```text
Review the website for accessibility, performance and SEO, and write the findings to docs/.
```
```text
Test the entire website before deployment, including the 375, 768, 1280 and 1536 px widths and reduced motion.
```

## Technology stack
The default stack is a starting point. Each project picks only what it needs.

| Layer | Default |
|---|---|
| Framework | Next.js (App Router), React, TypeScript (strict) |
| Styling and UI | Tailwind CSS, shadcn/ui components added one at a time, Lucide icons |
| Data and auth | PostgreSQL through Supabase, only for projects with a database or accounts |
| Testing | Playwright, with axe for accessibility |
| Source control and hosting | GitHub, Vercel |

Landing pages, portfolios and brochure sites need no database or authentication. Motion (animation) libraries and any other frontend libraries are chosen from a vetted list with licences and measured sizes, [`library-catalogue.md`](.claude/skills/ui-ux-design/references/library-catalogue.md), and only when the design needs them. Both templates start lean with nothing extra installed.

## Safety and approval system
You stay in control.
- **Five gates.** G1 approval to build, G2 major scope change, G3 final approval, G4 preview deployment, G5 production deployment. Details in [`documentation/workflow/approval-gates.md`](documentation/workflow/approval-gates.md).
- **Only you approve, in your own words.** An agent's sign-off, a passing test or a review verdict is never an approval. The main session records your reply, quoted, in `docs/plan/approvals.md`.
- **Scope changes need approval.** After G1, a new page, feature, integration, role, data model or hosting target needs your yes before work starts.
- **Deployment only through `/devforge:deployment`.** You type it. It defaults to preview, and production needs its own confirmation even if you passed `production`.
- **No automatic pushes or deploys.** No agent, hook or schedule may deploy or push to a production branch.
- **Secrets stay out of the repository.** Secret values are never read, printed or committed.
- **Guardrails, not a wall.** Permission rules and a hook block agents from writing approval records and from risky commands. Obfuscated commands can still slip past them, so approvals rest on you, not on the hook alone. See [`documentation/workflow/permissions-and-enforcement.md`](documentation/workflow/permissions-and-enforcement.md).

## Reusing DevForge
- **Another laptop:** repeat [Installation](#installation) on that machine. The plugin is installed per Claude Code environment, not stored in the repository.
- **Another Claude account:** that account needs Claude Code access and access to the repository, then repeats the installation in its own Claude Code.
- **Many client projects:** keep one DevForge clone and one folder and repository per client. `/devforge:start` works in whichever client folder is open.
- **A team:** each member clones the repository and installs the plugin. Agree on who may record approvals (the person running the main session). Shared improvements go through the DevForge repository, not into client projects.

## Checking DevForge itself
From the repository root. Each command exits 0 on success. The checks use only the Python standard library.
```bash
python3 -I documentation/workflow/check_skills.py              # skills are well-formed
python3 -I documentation/workflow/check_workflow.py            # agents, workflow and approval wiring
python3 -I documentation/qa/check_qa_docs.py                   # QA documents
python3 -I documentation/deployment/check_deployment_docs.py   # deployment documents
bash documentation/workflow/test-enforcement.sh                # permission hook, offline
python3 -I documentation/workflow/build-plugin.py --check      # plugin matches its sources
```
Live tests run real Claude Code sessions in throwaway folders and cost a few cents. The plugin test needs Claude Code 2.1.325 or newer and uses the VS Code extension binary when it finds one:
```bash
python3 -I documentation/workflow/test-plugin-live.py --installed
```
Details: [`documentation/workflow/README.md`](documentation/workflow/README.md).

## Troubleshooting
| Problem | What to try |
|---|---|
| **Plugin not appearing** | Run `claude plugin list`. If missing, run the two install commands for your option again. Restart Claude Code or run `/reload-plugins` |
| **`/devforge:start` is unavailable** | The plugin is not installed or not enabled: `claude plugin enable devforge`. With Option B, check the clone folder still exists |
| **Agents not loading** | Run `/agents`. If the `devforge:*` agents are missing, restart Claude Code and re-check `claude --version` |
| **Skills not loading** | Type `/devforge:` and look for the ten skills. |
| **Outdated or wrong Claude Code** | `claude --version` must be 2.1.325 or newer. An old global install on your `PATH` (we saw 2.1.3) fails with model errors and ignores plugin hooks. Update it, or run the VS Code extension's binary instead |
| **Permission prompts for plugin files** | Accept the read-only rule `/devforge:start` offers, or answer each prompt. Declining the permission rules leaves only the hook and the agents' instructions as guardrails |
| **Client folder not recognised** | `/devforge:start` stops if it sees `.claude/agents` and `documentation/workflow` (you opened the DevForge repository). Open the client folder. The hook only acts in folders that have `docs/plan/`, which `/devforge:start` creates |
| **Windows** | The plugin's hook is a Bash script, and DevForge is tested on macOS only. On Windows, use WSL or Git Bash, and treat the setup as untested |

## Project structure
```
devforge/                  the DevForge repository
├── CLAUDE.md                  root instructions: workflow, agents, approvals, client isolation
├── .claude/
│   ├── agents/                the seven agent definitions
│   ├── skills/                the ten skills, with references, assets and evals
│   ├── rules/                 coding, design and security standards
│   ├── hooks/                 protect-records.sh (guards approval records)
│   └── settings.json          permission rules for working in DevForge itself
├── .claude-plugin/            marketplace.json, so DevForge can be installed as a plugin
├── plugins/devforge/   the generated plugin (never edit by hand)
├── documentation/
│   ├── agent-workflow.md      stage playbook, ownership map, handover formats
│   ├── workflow/              approval gates, checkers, plugin build and tests
│   ├── qa/                    QA strategy, checklists, starter Playwright tests
│   ├── workflow/project-files/ starting tasks, approvals, production profile and project CLAUDE.md
│   ├── deployment/            GitHub and Vercel workflow, rollback, handover
│   └── roadmap.md             progress and open items
└── projects/                  local only and ignored by Git: client projects are separate repositories
```
The plugin is generated from the sources above by `documentation/workflow/build-plugin.py`. Edit the sources, then rebuild.

## Roadmap and status
The detailed list is in [`documentation/roadmap.md`](documentation/roadmap.md), with the latest readiness audit in [`documentation/stage-8-audit.md`](documentation/stage-8-audit.md).

**Done**
- Workspace, seven agents, root rules and the ten skills, all passing the validator.
- Workflow, approval gates G1 to G5, QA framework, and GitHub and Vercel deployment documents.
- Permission rules and the approval-record hook, tested offline and live on Claude Code 2.1.332.
- The `devforge` plugin with `/devforge:start`, tested live in throwaway client folders.
- A vetted frontend library catalogue, 19 motion and interaction principles, and wider standards for site types, data, security, QA, SEO and handover.

**Not yet done**
- The workflow has not run end to end on a real client project. This is the next step (a pilot).
- Browser and device tests have not been run on a real project, and the Supabase migration, authentication flow and two-user authorisation test have never run against a real database.
- `/devforge:deployment`, Vercel staged production, rollback and CI have never run against real services.

Treat the current state as ready for a **controlled pilot**, not yet for regular client projects.

## Contributing and licence
DevForge is released under the [MIT licence](LICENSE), Copyright (c) 2026 MhdAathi.

- You may use it for personal and commercial work, modify it, and redistribute it, including inside your own paid client projects.
- You must keep the copyright notice and the licence text in all copies or substantial portions of it.
- It is provided **as is, without warranty** of any kind, and the authors are not liable for any damages from its use. AI-generated plans, code and test results still need your review.

**Third-party material keeps its own licence.** The MIT licence covers DevForge's original content only.
- `.claude/skills/copywriting/` (and its copy in the plugin) is a pinned, unmodified third-party skill by Corey Haines, [`coreyhaines31/marketingskills`](https://github.com/coreyhaines31/marketingskills), under its own MIT licence. Its `LICENSE` file stays in that folder.
- Libraries named in the catalogue and installed in client projects (Next.js, React, Tailwind, Supabase and so on) are not part of this repository and are governed by their own licences, which the [library catalogue](.claude/skills/ui-ux-design/references/library-catalogue.md) records.
- Tools described in `documentation/external-tools/` (for example Impeccable, Apache-2.0) are fetched at run time and not stored here.
- Websites you build with DevForge are yours. Each client site sets its own copyright notice, licence and terms.

There is no contribution guide yet. Issues and pull requests are welcome on GitHub, but nothing is promised about response times.
