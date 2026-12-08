# GitHub workflow

How every client project uses Git and GitHub, from the first commit to a reviewed merge. Deployment is a separate step: see [vercel-workflow.md](vercel-workflow.md) and [gates-and-safety.md](gates-and-safety.md). Commits, pushes, merges and repository creation are done by the **main session only, and only when you ask for that action**. No specialist agent does any of them.

## 1. Repository setup (once per client)
- **One private repository per client project**, containing only `projects/<client>/`'s contents. Never share a repository, deployment, database or credentials between clients. The DevForge repository ignores `projects/*`, so client code cannot be committed there by accident.
- Name: `<client>-<project>` (lowercase, hyphens). Create it under the account or organisation the client agreed to. Creating a remote repository is outward-facing: it happens only when you ask (`gh repo create <name> --private --source=. --remote=origin`, no `--push`).
- Before the first commit:
  1. `git init -b main`
  2. `git check-ignore .env.local` must print the path, and `git ls-files | grep -E "(^|/)\.env($|\.)" | grep -v "\.env\.example$"` must print nothing.
  3. `.gitignore` also ignores `.vercel`, `node_modules`, `.next` (`create-next-app` ignores `.env*`, `node_modules` and `.next`; add `.vercel` yourself).
  4. Run the secret scan from `.claude/skills/deployment/references/go-live-checklist.md` (file names only).
  5. Add `.github/workflows/ci.yml` and `.github/pull_request_template.md` from [templates/](templates/) (checks only; they never deploy).
- First commit on `main`; every later change goes through a branch and a pull request.

## 2. Branch names
`<type>/<id>-<short-slug>`: lowercase, hyphens, under about 50 characters, one task per branch.
| Type | Use | Example |
|---|---|---|
| `feat/` | new page, feature, component | `feat/T-014-contact-form` |
| `fix/` | bug fix; use the bug id | `fix/BUG-007-form-keeps-input` |
| `docs/` | documentation only | `docs/T-020-architecture` |
| `test/` | tests only | `test/T-031-responsive-sweep` |
| `chore/` | tooling, dependencies, config | `chore/T-040-bump-next` |
| `hotfix/` | urgent production fix (still goes through a PR and the gates) | `hotfix/BUG-019-broken-nav` |
`main` is the production line. Never work on it directly. Delete branches after merge.

## 3. Commits
[Conventional Commits](https://www.conventionalcommits.org/): `type(scope): subject`.
- Types: `feat`, `fix`, `docs`, `test`, `refactor`, `perf`, `build`, `ci`, `chore`, `revert`. A `!` after the scope marks a breaking change.
- Subject: imperative, lowercase after the colon, under 72 characters, no full stop. Body (optional): why, not what, wrapped at 72.
- Footers: `Refs: T-014`, `Fixes: BUG-007`, and for scope changes `Scope-change: G2 <date>`.
- One logical change per commit. Never commit: secrets, `.env*` (except `.env.example`), `.vercel/`, build output, personal data, or unrelated files. Stage specific files (`git add <paths>`), never `git add .` or `-A`.
- When Claude commits at your request, it adds the `Co-Authored-By` attribution line the session provides.
- Example: `feat(contact): validate the form on the server` with body `The client check was UX only; the action now rejects bad input.` and footer `Refs: T-014`.

## 4. Feature branches
1. Update `main`; branch from it with the name above.
2. Work only in files the task allows (the ownership map). Commit small and often.
3. Keep the branch short-lived (days, not weeks). Merge or rebase `main` into it when it falls behind; do not rewrite history on a branch other people use.
4. Before opening the PR: `npm run lint`, `npm run typecheck`, `npm run build` pass locally.

## 5. Pull requests
- Open as **draft** until checks pass. Title is the conventional commit subject. Use the template in [templates/pull_request_template.md](templates/pull_request_template.md): what and why, task and bug ids, checks run, screenshots for UI, risk, and three yes/no questions: touches auth, data or secrets; is a scope change (needs G2); changes deployment or environment variables.
- Keep PRs small (roughly under 400 changed lines). Split larger work by task.
- Labels: `scope-change`, `security`, `needs-user-approval`, `blocked`.
- CI (checks only) must be green. A PR labelled `scope-change` is not merged until G2 is recorded.

## 6. Review before merging
1. The author's handover says lint, types and build pass ([handover format](../workflow/handover-format.md)).
2. **code-reviewer** reviews the diff (stage 7d). Its verdict is linked in the PR. No blocking finding may be open; should-fix items have tasks.
3. PRs touching auth, data, validation, secrets or headers also get `/security-review` in the main session and the backend review checklist.
4. A person reads it before merge. For a solo project that person is you. An agent's "approve" is never the merge decision.
5. Merge method: **squash and merge** into `main` (clean history, one conventional commit). Enable "Automatically delete head branches".
6. **Merging to `main` may be a production event** if the project is connected to Vercel. Follow [vercel-workflow.md](vercel-workflow.md) section 1 first: with the recommended staging setting a merge builds a staged deployment but does not change the live site. If that setting is not in place, a merge needs G5 first.

## 7. Protect `main`
Recommended repository rules (Settings, Rules or Branches):
- Require a pull request; require status checks (the CI job) to pass, branches up to date.
- Require at least one approval (when more than one person works on it) and resolved conversations.
- Block force pushes and branch deletion; require linear history; apply the rules to administrators.
- Turn on secret scanning and push protection where the plan allows.

**Availability limit, observed 2026-11-30:** on DevForge's private repository, GitHub answered "Upgrade to GitHub Pro or make this repository public" when asked for branch protection. Protected branches on private repositories need a paid plan. Check each client repository. (Update 2026-12-01: the DevForge repository is now public, where branch protection should be available on a free plan. That is not yet enabled or verified.) Where protection is unavailable, the compensating controls are:
1. **Vercel staging** (auto-assign production domains off): a bad push to `main` cannot change the live site. This is the control that matters most.
2. The PR habit, with the main session never pushing to `main` unasked.
3. Optional local `pre-push` hook that refuses pushes to `main` (copy to `.git/hooks/pre-push`, `chmod +x`):
```sh
#!/bin/sh
# Refuse direct pushes to main. Bypass deliberately with: git push --no-verify
while read local_ref local_sha remote_ref remote_sha; do
  [ "$remote_ref" = "refs/heads/main" ] && { echo "Direct push to main refused. Use a pull request." >&2; exit 1; }
done
exit 0
```
4. The permission rules proposed in [gates-and-safety.md](gates-and-safety.md).

## 8. Handling secrets
- Secrets live in environment variables or the provider's dashboard, never in source, tests, docs, comments, commit messages, PR text or screenshots. `.env.example` has names and dummy values only.
- CI uses **no secrets**. Never store a Vercel token, Supabase service key or deploy hook in repository secrets: it would let automation deploy or read data. Never use `pull_request_target`.
- Scan before the first commit and before each release (command in the go-live checklist). `gitleaks` is not installed on this machine; the grep scan is the baseline. GitHub secret scanning and push protection cover public repositories; private repositories need GitHub's paid security product.
- **If a secret is committed, pushed or pasted anywhere:**
  1. Revoke or rotate it at the provider **first**. Treat it as compromised even in a private repository.
  2. Remove it from history only after rotation (`git filter-repo` or BFG), and force-push only with your explicit approval.
  3. Check the provider's access logs for use.
  4. Record the incident in `docs/plan/tasks.md` and add the pattern to the scan.
- Never print or paste `vercel env pull` output, `.env*` contents, tokens or full request headers.

## 9. Who may do what in Git
| Action | Who | When |
|---|---|---|
| `git status`, `diff`, `log`, `check-ignore` (read-only) | any agent with Bash, the main session | any time |
| Create branch, `git add <paths>`, `git commit` | main session | only when you ask |
| `git push`, open or merge a PR, create a repository or release | main session | only when you ask for that exact action |
| Force-push, rewrite history, delete a remote branch | main session | only with your explicit approval, with the target named |
| Any of the above | frontend, backend, QA, reviewer, SEO, designer, PM agents | **never** |
