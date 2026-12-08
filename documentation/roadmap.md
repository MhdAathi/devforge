# DevForge roadmap

Updated 2026-12-01. Checked means done and verified. Commits on `origin/main`: `c4a5a4b` (stages 2.5 to 8), `139b72e` (plugin), `b16e449` (library catalogue, motion principles, standards audit). Anything marked uncommitted is not in a commit yet. Nothing has been deployed.

## Stage 1: workspace
- [x] Folder structure, 7 agents, 3 rules, root `CLAUDE.md`, audit, git repository (`main`, GitHub remote; public since 2026-12-01)

## Stage 2: skills
- [x] Research of candidate repositories (8 topic files, comparison)
- [x] 8 DevForge skills with evals where useful; all pass the validator
- [x] Image guidance, `/deployment` rules and the `code-reviewer` mapping tuned
- [ ] Backend skill value is unproven (its migration review has not been tried on a real project)
- [ ] `playwright.config` asset and Supabase migration guidance untested on a real project

## Stage 2.5: integration audit
- [x] Audit of 13 candidates ([stage-2-5-integration-audit.md](skill-research/stage-2-5-integration-audit.md))
- [x] Four pilots: Impeccable `detect`, `copywriting`, Engineering `debug`, UI/UX Pro Max data ([pilot-results.md](external-tools/pilot-results.md))
- [x] Decisions applied: `copywriting` adopted (pinned, unmodified, on demand); Impeccable `detect` adopted (sandboxed wrapper); UI/UX Pro Max rejected; Engineering `debug` skipped (not available on this account)
- [x] Validator exemption for pinned vendored skills ([final-skill-register.md](skill-research/final-skill-register.md))
- [ ] Deferred on purpose, no action: Graphify, Taste, Diagram Design, Frontend Slides, Understand Anything, Lemo-Opuscar, Addy Osmani skills

## Stage 3: external tools
- [x] `uv` 0.13.10 installed (`~/.local/bin`, checksum verified)
- [x] Serena pilot finished: **keep optional, not integrated** ([serena-pilot-results.md](external-tools/serena-pilot-results.md)). Pilot folder kept in the scratchpad until you review it.
- [ ] Official TypeScript LSP comparison: needs a global `npm install -g` (not approved)
- [ ] Remaining tools (Graphify, Ponytail decision, Unslop, Headroom, Elephant-Goldfish, Agent Reach, Claude Code Setup, OmniRoute, Claude-Mem, Task Observer, Floorplan, Replica Skill): **paused by your instruction** until core DevForge work is done

## Stage 4: templates
- [x] `templates/corporate-website/` (removed 2026-12-08, see below): built with pinned versions and a lockfile. Lint, type-check and production build pass; `npm audit` 0 vulnerabilities (scratchpad copy). **Not yet run in a browser.**
- [ ] Corporate template: Playwright run (contact form, headers, 375/768/1280/1536 px, axe) and Lighthouse, on the first real project
- [ ] ESLint 9.39.5 is flagged unsupported by npm; move to 10 once `eslint-config-next` supports it
- [x] `templates/web-application/` (removed 2026-12-08, see below): built with pinned versions and a lockfile. Supabase auth (optional), protected routes, RLS migration, Server Actions, validation, loading, error and empty states. Lint, type-check and production build pass (with no Supabase variables set), `npm audit` 0 vulnerabilities, migration syntax-checked. Independent read-only code review done: 1 blocker (open redirect) and 4 should-fix items fixed and re-verified; the same rate-limiter fix was applied to the corporate template.
- [ ] Web application template, still unverified: SQL migration never executed; auth flow never run against a real Supabase project or a browser; email-template setup untested. Launch gates are listed in its README (shared rate-limit store, nonce CSP if needed, SMTP, MFA decision).
- [ ] Decide on Supabase CLI and Docker (local database testing); otherwise use a disposable cloud project

## Stage 5: agent workflow
- [x] Workflow, stage playbook, agent cards, ownership map, dispatch rules ([agent-workflow.md](agent-workflow.md))
- [x] Handover format, task tracking format, approval gates ([workflow/](workflow/))
- [x] Scope-change gate (G2) added; gates G1 to G5 defined; both templates' `tasks.md` updated to the new tracker format
- [x] Fixed real inconsistencies: Server Action and shared-library ownership, QA viewport widths (now 4, matching the rules), PM scope-change rule
- [x] Consistency checker: 74 checks pass ([workflow/check_workflow.py](workflow/check_workflow.py))
- [ ] Not yet proven in use: the workflow has not been run on a real project. That is the Stage 6 test.
- [x] `CLAUDE.md` now points to the workflow as the authoritative coordination document and states the G2 scope-change gate (2 lines added, approved)

## Stage 6: QA and security framework
- [x] QA strategy across unit, integration, end-to-end, responsive, API and form, and regression levels ([documentation/qa/test-strategy.md](qa/test-strategy.md))
- [x] Testing checklist (browser, responsive, forms, states, accessibility, regression) and security checklist (auth, validation, injection and XSS, CSRF and redirects, secrets, headers, API and actions, database, dependencies, privacy), all items with ids and default severities
- [x] Bug format with severity, priority, owner, lifecycle, retest, regression and unresolved-issue rules ([bug-report-format.md](qa/bug-report-format.md))
- [x] QA approval checklist with independence rules: the qa-engineer recommends and never approves; the main session verifies and records the QA pass; open critical or high bugs and open security findings at medium or above block ([qa-approval-checklist.md](qa/qa-approval-checklist.md))
- [x] Starter Playwright specs. **Executed:** security headers, route protection, API methods and open-redirect specs (24 tests pass against the two templates' production builds, and all 19 fail against a deliberately insecure server). **Type-checked only, not executed:** the console, link and image spec (needs browsers)
- [x] Consistency checkers: QA docs (106 checks) and workflow (78 checks) pass; checks proven able to fail by mutation
- [x] Agent changes: `qa-engineer` (recommends only, cites commands, follows `documentation/qa/`) and `project-manager` (never reports QA passed on the agent's word)
- [ ] **Not yet done:** Playwright browsers are not installed, so no browser or device test has run anywhere. Needs your approval to install `@playwright/test` in a project and download the browsers
- [ ] **Not yet done:** two-user authorisation test, RLS verification and the migration run (need a disposable Supabase project); unit-test framework (Vitest) not added to any template
- [ ] Decide whether the starter specs and QA documents should be copied into the templates' `tests/` and `docs/qa/` folders (kept out for now to leave the templates unchanged)

## Stage 7: GitHub and deployment workflow (documentation and validation only)
- [x] GitHub workflow: repository setup, branch names, commit conventions, feature branches, pull requests, review before merge, protecting `main`, secrets ([documentation/deployment/github-workflow.md](deployment/github-workflow.md))
- [x] Vercel workflow: connection, previews, environment variables, build checks, staged production release, custom domains, verification ([vercel-workflow.md](deployment/vercel-workflow.md))
- [x] Rollback and recovery for app, data, secrets, DNS and incidents ([rollback-and-recovery.md](deployment/rollback-and-recovery.md))
- [x] Gates G1 to G5 mapped to concrete Git and Vercel actions, with nine layers of deployment safety ([gates-and-safety.md](deployment/gates-and-safety.md))
- [x] Templates, not installed anywhere: deploy-free `ci.yml` (actions pinned to verified commit SHAs) and a pull request template
- [x] Gaps found and fixed: the four Bash-capable agents had no explicit "never push, merge or deploy" rule; templates did not ignore `.vercel`; the DevForge repository could have committed `projects/` client folders
- [x] Offline checker: 101 checks pass, and 8 injected restriction violations are caught (`documentation/deployment/check_deployment_docs.py`)
- [ ] **Needs you, not yet done:** turn off "Auto-assign Custom Production Domains" on each Vercel project before its first merge to `main` (this is the control that stops a merge going live)
- [x] Permission proposal applied as `.claude/settings.json` and a hook, and the proposal file removed (see "Stage 8 fixes" below)
- [ ] **Not verified on a real project:** the CI template has never run on GitHub; Vercel staging, promote and rollback have never been used; branch protection is unavailable on private repositories on the current GitHub plan (DevForge repo checked); the client's Vercel plan limits rollback depth (Hobby: previous deployment only)
- [ ] Decide whether to copy `ci.yml` and the PR template into the two templates (kept out so far to leave templates unchanged)

## Frontend library catalogue (UI/UX, frontend and QA enhancement; committed in `b16e449`)
Catalogue: `.claude/skills/ui-ux-design/references/library-catalogue.md`. QA checks: `.claude/skills/responsive-testing/references/motion-and-performance.md`.
- [x] 40 libraries evaluated against npm and the official sites (2026-12-01), sorted into P1, P2, P3 and Avoid, with licence notes
- [x] Measured in a scratch copy of the corporate template (Next 16.4, React 19.3, Tailwind 4): all P1 and P2 candidates build; first-load gzip cost per library recorded
- [x] Designer, frontend and QA agents and their skills use the catalogue; `architecture.md` records each project's libraries with tier, reason and licence; templates unchanged
- [x] Found while testing: TanStack Table 9 renamed its API (`useTable`); R3F needs React `<19.4`; Rive and dotLottie fetch WASM from public CDNs; `shadcn init` rewrites `globals.css`, adds Geist and would overwrite the template's `button.tsx`
- [x] Plugin regenerated; its paths now map `.claude/skills/...` to the plugin (this also fixed the code reviewer's backend reference)
- [ ] Re-check versions, licences and sizes before each new client project, and at least quarterly
- [ ] Licence terms for Aceternity UI and Spline were not confirmed from their official pages

## Motion and interaction principles (19; committed in `b16e449`)
- `design-standards.md` lists the 19 principles. `ui-ux-design/references/motion-principles.md` gives timing, easing tokens, the micro-interaction spec, reduced motion and fallbacks. The designer, frontend and QA agents, the `ui-ux-design`, `nextjs-development` and `responsive-testing` skills and the design-system template point to them. No new agents or skills. Checks M1 to M7 in `check_workflow.py`.

## Standards audit (discovery to maintenance, token budgets; committed in `b16e449`)
- Added site-type guidance (`website-planning/references/website-types.md`), data and API patterns, handover and maintenance, wider discovery, security, QA (B-10 to B-16), SEO and media rules. `token-efficiency.md` records the measured context and what could not be measured. Checks N1 to N9 and T1 to T4 in `check_workflow.py`.

## Plugin: `/devforge:start` (built and installed at user scope; committed in `139b72e`)
Details and limits: [workflow/plugin.md](workflow/plugin.md).
- [x] `plugins/devforge/`: 7 agents, 10 skills plus `start`, the hook, rules, workflow, documents and templates, generated by `documentation/workflow/build-plugin.py` from the DevForge sources
- [x] Tested in throwaway client folders (not DevForge, not a real client): agents work on the open folder, the hook protects `approvals.md`, DevForge is untouched. Installed run: 17 pass, 0 fail, 3 inconclusive. Latest installed run (Claude Code 2.1.332, 2026-12-01): 22 pass, 0 fail, 1 inconclusive (the agent Bash redirect into `approvals.md`: the probe agent declined, so only the direct hook call and a `.claude/` target prove it)
- [x] Bugs found and fixed while testing: the project manager could spawn no agent (allowlist needed namespacing); plugin files outside the open folder need a read permission; the hook was global, so it is now scoped to folders with `docs/plan/`
- [ ] **A plugin cannot ship permission rules.** `/devforge:start` offers to merge them into the client's `.claude/settings.json`; until the user agrees, only the hook and agent instructions apply
- [ ] The hook failed to block in 1 of 5 full runs (cause unknown, not reproduced). Do not rely on it alone
- [ ] Always-on cost: about 2.2k tokens in every session on this machine while the plugin is enabled globally
- [ ] Not yet run in a real client project. Run `/devforge:start` there only after reviewing this section

## Licence and public release (uncommitted)
- [x] Repository made public (2026-12-01) after a scan of all commits found no secrets and one author (GitHub noreply address)
- [x] MIT `LICENSE` (Copyright (c) 2026 MhdAathi, the GitHub handle, as chosen by the owner); plugin manifest `license: MIT`; README licence and third-party sections. The vendored `copywriting` skill keeps its own MIT licence file (Corey Haines)
- [ ] Enable and verify branch protection on `main` now that the repository is public (not yet done or tested)
- [ ] Unclear provenance to review before relying on it: the pilot output `documentation/external-tools/pilots/outputs/design-with-data/` cites UI/UX Pro Max data rows (upstream MIT); it quotes row numbers, not copied files

## Rename to DevForge (uncommitted)
- [x] Branding in `1d9ccfd`; then the technical names: plugin `devforge` (folder `plugins/devforge`, commands `/devforge:start` and `/devforge:deployment`, agents `devforge:*`, install id `devforge@devforge`), GitHub repository `MhdAathi/devforge` (remote updated; the old URL redirects), `devforge-workflow.md`, `DEVFORGE_REPO`, and the Impeccable cache path `~/.cache/devforge/`. The generic word "factory" was replaced in current documents. Historical documents (skill research, Stage 8 audit, pilots, tool register) keep the old name on purpose
- [x] Old `website-factory` plugin and marketplace uninstalled and `devforge@devforge` installed at user scope on this Mac. Live test on the installed plugin: 21 pass, 0 fail, 2 inconclusive (probe agents declined the approval-record writes; the hook passed on the neutral `.claude/` target and the direct call)
- [ ] Reinstall in every other Claude Code environment (other Macs, accounts) and open windows; old clones need the upgrade steps in the README
- [ ] The local folder is still `AI-WEBSITE-FACTORY`; rename it only with no Claude Code session open in it, then re-add the marketplace from the new path
- [ ] Fresh-clone install of `devforge` from GitHub is untested

## Live-test harness and README (committed in `a3d900f`, `c6bbe3c`)
- [x] `claude_binary.py` picks the explicit path or `CLAUDE_BIN`, else the newest VS Code extension binary, else `claude` on PATH, and aborts below 2.1.325. 10 offline tests pass. `test-plugin-live.py` prints the binary and version first, and has three new hook cases (direct hook call, main-session ask, live agent Bash redirect into `.claude/`)
- [x] Root `README.md`: install, start and first-project guide. Verified: the plugin commands, marketplace validation, `claude plugin list`, and that a plain folder session lists the 7 agents and the `devforge:*` skills, including `start` and `deployment`
- [ ] Not tested: installing from a fresh clone on another machine or account, installing from the GitHub source instead of a local path, Windows, and the `/agents` and `/reload-plugins` screens (only the session's agent and command lists were read)

## Stage 8: final audit and readiness assessment
Full report: [stage-8-audit.md](stage-8-audit.md). **Status: ready for controlled pilot projects. Not ready for regular client projects.**
- [x] Validators run fresh at the audit: workflow 83/83, QA docs 106/106, deployment docs 101/101, skills 9/9, agents 7/7, 106 Markdown links OK (now: workflow 152, QA docs 106, deployment docs 103, skills 9/9)
- [x] Both templates from fresh `npm ci`: ESLint, `tsc`, production build all exit 0 with zero warnings; `npm audit` 0 vulnerabilities (corporate 364 packages, web app 374)
- [x] Request-only security specs on the fresh builds: corporate 5/5, web application 19/19
- [x] Code-level security review of actions, handlers, secrets and logging: clean
- [x] Confirmed no Git or deployment operation ever ran beyond the original commit; no secrets, `.env` files, hooks or workflows in the repository
- [x] H-1, H-2, H-3, H-4 and H-6 fixed (see "Stage 8 fixes" below). H-1 and H-2 remain guardrails, not a boundary
- [x] H-7 resolved: Stages 2.5 to 8 committed as `c4a5a4b` and pushed
- [ ] Still open, high: H-8 contact delivery must be chosen per project

## Stage 8 fixes (H-1, H-2, H-3, H-4, H-6), committed in `c4a5a4b`
Committed and pushed after review. Details: [workflow/permissions-and-enforcement.md](workflow/permissions-and-enforcement.md), [workflow/README.md](workflow/README.md).
- [x] **H-1** `.claude/settings.json` (deny, ask, allow rules; bypass mode disabled) and `.claude/hooks/protect-records.sh`. Tested offline (33 cases) and live on Claude Code 2.1.332
- [x] **H-2** approvals moved to `docs/plan/approvals.md`, written only by the main session. Agents are hard-denied by the hook; the main session is asked every time. `/deployment` reads G3 from that file
- [x] **H-3** one task format (`ID | Stage | Task | Owner | Depends | Covers | Files | Status | Done when | Result`) in the skill, the tracking document and both templates
- [x] **H-4** one handover format, referenced from all seven agents
- [x] **H-6** `documentation/workflow/check_skills.py` (stdlib, Python 3.9+), 22 regression tests, fresh-Mac instructions
- [ ] Guardrails, not a boundary: obfuscated Bash, `curl | sh`, `npx`, symlinks and unusual command spellings can bypass them. The instruction layer still matters
- [ ] The allow list and hook only load in a trusted folder. Open the DevForge folder interactively once and accept the trust dialog
- [ ] Re-run `bash documentation/workflow/test-enforcement.sh --live` after every Claude Code upgrade

- [ ] High for web applications only: H-5 the migration, auth flow and a two-user authorisation test have never run
- [ ] Medium: ESLint 9 unsupported (M-1); in-memory rate limiter (M-2); built-in Explore and Plan agents bypass `CLAUDE.md` (M-3); email-link scanners and password change without current password (M-4)
- [ ] Blockers for "regular client projects" (cleared by a pilot): B-1 workflow never run end to end; B-2 no browser or device test ever run; B-3 `/deployment`, Vercel staging and rollback, and CI never run

## Stage 9: pilot project (next)
- [ ] You decide the High items above; I apply the approved ones and re-run every checker
- [x] DevForge work committed and pushed (`c4a5a4b`, `139b72e`, `b16e449`), each with your approval
- [ ] Your brief for the waiting project; run stages 1 to 5 with the workflow; G1 approval
- [ ] With your approval: create its repository and Vercel project (staged production setting on), install Playwright and browsers, run the QA framework for real
- [ ] First `/deployment preview`, a staged production build, and a rollback drill on a preview; CI green on GitHub
- [ ] Record every friction point and fix the documents; then reassess readiness for regular client projects

## Before the first real client project
- [ ] You give the brief for the waiting project; run stages 1 to 3 (client-discovery, website-planning)
- [ ] Choose the contact-form delivery provider (the template does not send email in production)
- [ ] Decide whether to update Node (installer verified, needs your `sudo`; optional)
- [x] DevForge work committed (see Stage 9)

## Standing rules
Stages 6 and 10 need your explicit approval. Deployment only through `/deployment`, preview first, production confirmed separately. No agent, hook or schedule may deploy.

## Starter templates removed (2026-12-08)
- [x] `templates/corporate-website/` and `templates/web-application/` deleted at the owner's request (they remain in git history before this commit). Each project is scaffolded fresh.
- [x] The workflow scaffolding they carried moved to `documentation/workflow/project-files/`: `tasks.md`, `approvals.md`, `production-profile.md`, `docs-structure.md`, `project-CLAUDE.md`. Validators and the plugin build were updated.
