---
name: deployment
description: Release an approved client project to Vercel (with Supabase where used) through gated preview and production steps, verification and a recorded rollback path. Invoked only by the user with /deployment.
disable-model-invocation: true
argument-hint: "[preview | production | rollback] [client-folder]"
---

# Deployment

Stage 11 of the workflow in `CLAUDE.md`. Runs in the main session only, when the user types `/deployment`. Requested: `$ARGUMENTS` (default: preview).

**Non-negotiable**
- Nothing deploys without the user's explicit "yes" for that specific step. Pushing to the production branch of a git-integrated project *is* a production deployment.
- Never read, print, copy or export secret values. That covers `.env*` contents, `vercel env pull` output and tokens. Work with variable *names* only. The user enters values in the Vercel dashboard or at an interactive prompt.
- Never use `vercel deploy --temporary`, `git add .`, `--force`, or `--prod` without confirmation. Never upgrade the Vercel CLI just to match remembered syntax. Check `vercel <command> --help` for the installed version first.

## Inputs
- `projects/<client>/docs/plan/approvals.md` with the stage 10 final approval (G3) recorded as a row quoting the user's words. Only the main session writes that file.
- `docs/qa/report.md`, `docs/qa/acceptance-report.md`, `docs/plan/production-profile.md`, the code-review verdict, `docs/seo/audit.md`, `.env.example`, `docs/plan/architecture.md` (environments).

## Output
A deployment entry appended to `tasks.md`: date, mode, commit SHA, deployment URL, checks run, approvals given, rollback target.

## Workflow
0. **Gate.** Stop and explain if the G3 row is missing from `approvals.md` (a note in `tasks.md` does not count), if QA has open blocking bugs, if `docs/qa/acceptance-report.md` is missing, has a claim without evidence, or lists an open critical or high finding without a written G3 exception, or if the review verdict is "changes required".
1. **Read-only state check.**
   - `git status`, the current branch, the remote.
   - Whether `.vercel/project.json` or `.vercel/repo.json` exists, and that the linked project is *this* client's.
   - `vercel whoami`.
   - Don't run `vercel link` or `vercel ls` in an unlinked folder; they can prompt or link silently. Ask the user instead.
2. **Pre-flight.** All must pass:
   - `npm run lint`, `npx tsc --noEmit`, `npm run build`, and the Playwright suite against a local production build.
   - **Secret scan** of staged and changed files, printing file names only.
   - **Environment names:** every name in `.env.example` exists for the target environment (`vercel env ls`, names only). Report missing names; the user adds the values.
   - **Supabase**, if used: the production checklist in `references/go-live-checklist.md`.
3. **Preview** (default mode).
   - Confirm with the user, then deploy to preview: push a non-production branch, or run `vercel deploy`.
   - Record the preview URL.
4. **Verify the preview.** Smoke-test the key journeys from `sitemap.md`, forms, auth and the main routes at mobile and desktop widths. Preview must be `noindex`.
5. **Production approval.** Show the user the commit, the preview URL, the check results and the rollback target. Ask: "Deploy this to production?" Only an explicit yes continues.
6. **Production.** Use the method the project uses:
   - Merge or push to the production branch.
   - Or `vercel promote <preview-url>`.
   - Or `vercel deploy --prod`.
7. **Verify production.**
   - The deployment status is ready, and the key routes, forms and auth work.
   - `robots.txt` allows indexing and `sitemap.xml` resolves.
   - HTTPS is valid on the custom domain.
8. **Domain** (first launch only). Add the domain to the Vercel project. Use the DNS records Vercel shows at that moment; never hard-code them from memory. Confirm before changing DNS anywhere.
9. **Record** the deployment entry in `tasks.md`, and the G4 and G5 approvals as rows in `approvals.md`.

## Rollback mode
Follow `references/go-live-checklist.md`, section "Rollback". Confirm the target deployment with the user before running anything.

## Quality checks
- [ ] Every gate and approval is recorded, with who approved and when.
- [ ] No secret value appeared in any command, output, file or message.
- [ ] Preview was verified before production, and production was verified after release.
- [ ] A rollback target (the previous production deployment) was recorded before releasing.
- [ ] The Vercel project and the Supabase project belong to this client only.

## Report (10 lines or fewer)
Mode · commit · URL · checks passed · approvals · rollback target · follow-ups.
