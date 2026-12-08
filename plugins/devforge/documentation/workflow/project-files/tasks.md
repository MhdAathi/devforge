# Progress: <client>

Format and rules: `documentation/workflow/task-tracking.md`. This file is the plan and its status. **Approvals are not recorded here**: a gate is met only when its row exists in `docs/plan/approvals.md`, which only the main session writes. Nothing an agent writes in this file counts as an approval.

## Stages
| # | Stage | Owner | Status | Notes |
|---|---|---|---|---|
| 1 | Requirement analysis (`brief.md`, `requirements.md`) | project-manager | [ ] | |
| 2 | Business and competitor research (`research.md`) | main session | [ ] | |
| 3 | Sitemap and planning (`sitemap.md`, this file) | project-manager | [ ] | |
| 4 | Technical architecture (`architecture.md`) | main session | [ ] | |
| 5 | UI/UX design (`docs/design/`) | ui-ux-designer | [ ] | |
| 6 | **Gate G1: approval to build** | user | [ ] | See `approvals.md` |
| 7 | Development (plan, contracts, slices, per-slice review) | frontend-developer, backend-developer, code-reviewer | [ ] | |
| 8 | Functional, responsive, accessibility and security testing (`docs/qa/report.md`) | qa-engineer | [ ] | QA pass: see `approvals.md` |
| 9 | Final code, security and SEO review (`docs/seo/audit.md`) | code-reviewer, seo-specialist | [ ] | |
| 10 | Client review, readiness checklist, **Gate G3: final approval** | PM prepares, user decides | [ ] | See `approvals.md` |
| 11 | Deployment, via `/deployment` only | main session, started by the user | [ ] | Entry: date, mode, commit, URL, checks, approvals, rollback target |

## Tasks
Build tasks depend on `G1`, release tasks on `G3`. Two parallel tasks must not share a file.
| ID | Stage | Task | Owner | Depends | Covers | Files | Status | Done when | Result |
|---|---|---|---|---|---|---|---|---|---|

## Change log
Every change to scope after G1. A major change needs gate G2 before any work on it starts; the approval itself is a row in `approvals.md`.
| Date | Change | Why | Pages and tasks affected | Effort and risk | Major? | G2 row in approvals.md |
|---|---|---|---|---|---|---|

## Open issues
| ID | Source (QA, review, SEO) | Severity | Owner | Status |
|---|---|---|---|---|
