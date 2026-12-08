# Vercel workflow

How a client project is connected to Vercel, previewed, released and verified. **Nothing here is run by an agent.** Production release happens only through `/deployment`, which you type, with your approvals G4 and G5 ([gates-and-safety.md](gates-and-safety.md)). The `deployment` skill is the executable procedure; this document is the setup and reference around it. Facts about Vercel were checked against Vercel's documentation and the installed CLI (59.11.7) on 2026-11-30. Verify anything that matters against the dashboard, because settings and plan limits change.

## The one setting that makes this safe
By default, **merging or pushing to the production branch automatically promotes the new build to the live site.** That would bypass `/deployment`. Before the first merge to `main`, do one of these (the first is recommended):

| Option | How | Effect |
|---|---|---|
| **A. Staged production (recommended)** | Dashboard: project, Settings, Environments, Production, Branch Tracking: turn **off** "Auto-assign Custom Production Domains" | A merge to `main` builds a production deployment that does **not** serve traffic. It is promoted only by `vercel promote` or the dashboard, after G5. |
| B. No automatic builds from `main` | `vercel.json`: `{ "git": { "deploymentEnabled": { "main": false } } }` | A merge builds nothing. `/deployment` builds with `vercel deploy --prod`. |
Record "staged production on: yes, date" in `docs/plan/architecture.md`. `/deployment` pre-flight asks you to confirm it. This is a dashboard setting that only you can change.

## 1. Connect a project to Vercel (once, with your approval)
1. Use the Vercel team or account the client agreed to. One Vercel project per client; never link a client folder to another client's project.
2. Import the client's GitHub repository (dashboard), or run `vercel link` yourself in the project folder (it creates `.vercel/`, which is git-ignored; check `.vercel/project.json` names this client's project before any deploy).
3. Settings: Framework Next.js (detected), root directory as needed, **Node.js 22.x**, install and build commands left at defaults (`npm ci` or `npm install`, `next build`). Never add `typescript.ignoreBuildErrors` or `eslint.ignoreDuringBuilds` to make a build pass.
4. Production branch: `main`. Then set option A or B above **before** the first merge.
5. Deployment Protection: open the project's Deployment Protection settings and choose deliberately what is public. Confidential client previews should require Vercel Authentication or a password; do not assume the default.
6. Connecting a repository means every push to a non-production branch builds a **preview**. Pushing is your action (or the main session at your request); agents never push.

## 2. Environment variables
- Vercel has three environments: **Production**, **Preview**, **Development**. Set each variable per environment, with **different values** for production and preview (preview points at a development or staging Supabase project, never production).
- Source of truth for names is `.env.example`. Compare with `vercel env ls` (it lists names, not values).
- **You enter secret values**, in the dashboard or at the CLI's interactive prompt. Never pass a value on the command line, and never ask an agent to.
- **Never run `vercel env pull` or `vercel env run`**, or print `.env*` files: they put secret values on disk or in output. The deployment skill forbids it.
- `NEXT_PUBLIC_*` values are inlined into the browser bundle **at build time** and must never hold a secret. Changing any variable affects **new** deployments only: redeploy for it to apply.
- Project-specific settings (the DevForge conventions): `NEXT_PUBLIC_SITE_URL` (set per environment to the real URL of that environment); `NEXT_PUBLIC_INDEXABLE=true` **only in Production** (every other environment stays `noindex`); for a Supabase project, the Supabase URL and publishable key per environment and the server-only secret key (if used) in server variables only.
- Changing a variable is a deployment change: note it in the PR ("names only") and `tasks.md`.

## 3. Build checks
- Before merge, GitHub CI ([templates/ci.yml](templates/ci.yml)) runs install without scripts, lint, type-check, build and `npm audit --audit-level=high`. It needs no secrets and cannot deploy.
- Vercel runs the build again for every preview. A failing preview build blocks the PR. Read build output with `vercel inspect <deployment-url> --logs`.
- Locally before a release: `npm ci && npm run lint && npm run typecheck && npm run build`, plus the Playwright suite against `npm start`, per the [QA approval checklist](../qa/qa-approval-checklist.md).

## 4. Preview deployments
- Each pull request branch gets its own preview URL. Previews are for review and QA, not for clients to rely on.
- Preview must be `noindex`: the project must do this (for example `NEXT_PUBLIC_INDEXABLE`, true only in Production), which is set only in Production. Check `robots.txt` and the page `robots` meta on the preview.
- Smoke-test the preview at 375, 768, 1280 and 1536 px; forms and auth use development services only.
- The **release-candidate preview** is made inside `/deployment` and needs **G4**.

## 5. Production deployment (only via `/deployment`)
Prerequisites: stages 1 to 9 done, QA pass recorded, readiness checklist complete, **G3** recorded, Vercel safety setting on.
1. You type `/deployment production <client-folder>`. The skill checks the gates, reads state (read-only), and runs the pre-flight.
2. Preview deployed after **G4**; preview verified.
3. **Staged production build.** With option A the merge of the approved PR to `main` creates a staged production deployment; or the skill uses `vercel deploy --prod --skip-domain` (builds with the production target, does not point the live domain at it). With option B, the production build happens in step 5.
4. Verify the **staged** deployment at its own URL: run the QA starter security specs ([starter-tests](../qa/starter-tests/README.md)), smoke tests and, for apps with a database, the production checklist. It is production-built but not live, so this is safe.
5. The skill shows you the commit, URL, checks and rollback target and asks: "Deploy this to production?" Only an explicit yes (**G5**, separate from G4) continues.
6. Promote: `vercel promote <staged-deployment-url>` (no rebuild: the verified build is the one that goes live). Promoting a *preview* instead triggers a full rebuild; avoid it for releases.
7. Verify production (section 7), record the entry in `tasks.md`.

## 6. Custom domains
- First launch only, after G5 for the site itself, and each DNS change needs your confirmation at that moment.
- Add the domain to the project (dashboard, or `vercel domains add <domain> <project>`), then read the **DNS records Vercel shows now**. Never type DNS records from memory.
- Vercel recommends redirecting the apex domain to `www` (or the reverse): pick one canonical host, set the other to redirect, and use it in `NEXT_PUBLIC_SITE_URL`, canonical URLs, sitemap and Supabase redirect URLs.
- Check with `vercel domains inspect <domain>` and `vercel domains verify <domain>`; HTTPS certificates are issued by Vercel.
- Before changing anything at the registrar or DNS host, save the current records (screenshot or text) in `tasks.md`. If the domain also carries **email**, do not change MX or nameservers without checking that the email records survive.
- Lower the DNS TTL a day before a cutover where the host allows it (general practice).

## 7. Verify a deployment
After promote (and on the staged URL before it):
- [ ] Deployment status is Ready (`vercel inspect <url>`); no build warnings that matter
- [ ] Key routes, forms (one real submission routed to the client), sign-in and sign-out work
- [ ] HTTPS valid on the apex and `www`; one redirects to the other
- [ ] `robots.txt` allows indexing, `sitemap.xml` lists production URLs, canonical URLs use the domain (production only)
- [ ] Security headers present (the starter header spec, GET requests only)
- [ ] No console errors on the home page; no failed requests
- [ ] Logs for the first minutes show no errors (`vercel logs --environment production --level error`, or the dashboard)
- [ ] Preview and production are separate: preview still `noindex`, uses its own Supabase project
- [ ] Rollback target recorded **before** the release (the previous production deployment's URL or id)

## 8. Rollback
See [rollback-and-recovery.md](rollback-and-recovery.md). Rollback is `/deployment rollback`, with the target confirmed by you.

## CLI reference (installed v59.11.7; check `vercel <command> --help` before use)
`vercel inspect <url> [--logs]` · `vercel logs [--environment production|preview] [--level error]` · `vercel env ls` (names only) · `vercel env add NAME <environment>` (you type the value) · `vercel domains add|inspect|verify` · `vercel deploy --prod --skip-domain` · `vercel promote <url>` · `vercel rollback [url]`. Never: `vercel env pull`, `vercel env run`, `--force`, `--temporary`, or `--prod` without your confirmation, and never `vercel` commands from an agent.
