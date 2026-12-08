# Approval gates and deployment safety

Only **you** can approve. The main session records an approval **only after you have said yes in your own words** and quotes those words as a row in the Gate record of `docs/plan/approvals.md`, a file that only the main session may write (see [../workflow/permissions-and-enforcement.md](../workflow/permissions-and-enforcement.md)). No agent records, infers or implies an approval. This file maps the gates to concrete Git and Vercel actions. The gate rules themselves are in [../workflow/approval-gates.md](../workflow/approval-gates.md); `CLAUDE.md` and the `/deployment` skill win if anything here ever conflicts.

## Gates and what they allow
| Gate | You approve | What it unlocks in Git and Vercel |
|---|---|---|
| **G1** Approval to build | Scope, architecture, design | Writing code on feature branches and opening PRs. Nothing else. |
| **G2** Major scope change | A change to a page, feature, integration, role, data model, hosting or cost | Branches, PRs and tasks for that change. A PR labelled `scope-change` is not merged without it. |
| **G3** Final approval | The build, at a named commit, after a verified QA pass, the readiness checklist and the customer acceptance report (`docs/qa/acceptance-report.md`) | The right to start `/deployment`. It is not permission to deploy by itself. |
| **G4** Preview deployment | The release-candidate preview made by `/deployment` | One preview deployment of the approved commit |
| **G5** Production deployment | Production, **separately** from G4 | `vercel promote` of the verified staged deployment (or the production deploy method the project uses). A preview approval, or the word `production` in the command, is not G5. |
Approvals cover the named commit or document version only. If the code or scope changes afterwards, the gate for the change is asked again.

## Who may do what
| Action | Performed by | Needs |
|---|---|---|
| Commit, branch, `git add <paths>` | main session | you ask for it |
| `git push` (any branch), open a PR | main session | you ask for that push. With Vercel connected a push builds a **preview**; that is a development preview, not G4. |
| Merge a PR to `main` | you, or the main session at your request | PR checks and review (see [github-workflow.md](github-workflow.md)). **With staged production on, a merge changes nothing live.** Without it, a merge is a production deployment and needs G5 first. |
| Create the client GitHub repo, link or configure the Vercel project, add environment values, change DNS | you, or the main session at your explicit request for that exact action | your confirmation at the moment |
| `/deployment preview` | you type it | G3, then G4 |
| `/deployment production` | you type it | G3, G4, verification of the staged build, then G5 |
| `/deployment rollback` | you type it | you confirm the target |
| Any of the above | the seven specialist agents | **never** |

## Controls, in layers (any one failing should not cause a deployment)
| # | Control | Where it lives | What it stops |
|---|---|---|---|
| 1 | `/deployment` has `disable-model-invocation: true` | `.claude/skills/deployment/SKILL.md` | Claude starting it. The skill does not appear in the model's skill list. |
| 2 | No agent preloads it, none has the `Skill` tool | agent frontmatter | Agents running it |
| 3 | The four agents that have Bash carry an explicit "never push, commit, tag, merge, `vercel`, deploy or change DNS" rule | frontend, backend, QA and reviewer agent files | A specialist deploying or pushing from a shell |
| 4 | The other three agents have no Bash | project-manager, designer, SEO | n/a |
| 5 | `CLAUDE.md` Deployment section and approval gates | `CLAUDE.md` | Claude deploying on a plain-words request |
| 6 | **Staged production** (auto-assign of production domains off) | Vercel dashboard (you set it) | A merge or push to `main` changing the live site |
| 7 | CI has read-only access, no secrets and no deploy step; no Vercel token or deploy hook in GitHub | [templates/ci.yml](templates/ci.yml) | Automation deploying or leaking credentials |
| 8 | Branch protection on `main` | GitHub (needs a paid plan for private repos) | Direct or unreviewed merges. **Was not available on DevForge's repo while it was private (public since 2026-12-01; not yet enabled or verified). Client repos stay private.** |
| 9 | Permission rules that ask before git pushes, merges and `vercel` commands | applied in `.claude/settings.json`, tested live: [permissions-and-enforcement.md](../workflow/permissions-and-enforcement.md) | An unnoticed push or deploy command |
Layers 6 and 7 are the ones that protect the live site even if a person or tool slips. Layer 9 is a guardrail, not a wall: Claude Code's `Bash(git push *)` rules do not match variants such as `git -C . push` or commands inside `sh -c`, so they must not be the only control.

## Automation rules
- No GitHub Action, hook, schedule, bot or script may deploy, push to `main`, promote a deployment or change DNS.
- Do not create Vercel **deploy hooks** (URLs that trigger a build): treat any as a secret that would let automation deploy.
- Do not store a Vercel token in GitHub secrets or in a repository file. If a Vercel token is ever needed, you enter it at the moment, and it is never printed or written.
- Dependency bots (Dependabot, Renovate) may open PRs but never auto-merge.
- Vercel's Git integration builds previews on push; with layer 6 on, its production builds are staged. Nothing else triggers builds.

## Recording
Gate record row in `approvals.md`: `row | date | gate | what was approved (documents and commit) | your words, quoted | recorded by`. During `/deployment` the main session records G4 and G5 there too, and the deployment entry in `tasks.md` (step 9) adds mode, commit, URL, checks, approvals and rollback target. A row without your quoted words is not valid.

## What was tested in DevForge (without deploying)
Run `python3 -I documentation/deployment/check_deployment_docs.py`. It reads files and runs only `--help` of the Vercel CLI. It does not log in, link, build or deploy. Its checks and results are summarised in the roadmap. What it cannot show: how GitHub or Vercel behave on a real client project. Both need a first real project and your settings (layers 6 and 8).
