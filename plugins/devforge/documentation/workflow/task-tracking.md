# Task tracking format

Each project has two tracking files in `projects/<client>/docs/plan/`, copied from `project-files/`:
- **`tasks.md`**: the plan and its status. The PM owns it and agents' work is reflected in it. This is the **only task format**: the `website-planning` skill, the PM agent and `project-files/tasks.md` all use the columns below.
- **`approvals.md`**: the user's approvals and the QA verification. Only the **main session** writes it, only after the user has said yes in their own words. No agent may edit it ([permission rule and hook](permissions-and-enforcement.md)). A gate counts as met **only** if its row is in this file; a note in `tasks.md` or an agent's message never counts.

A new session can resume from these two files alone.

## Sections of `tasks.md`
1. **Stages.** The 11 stages from `CLAUDE.md` with status and notes. Stages 6 and 10 are gates; their notes only point to the row in `approvals.md`.
2. **Tasks.** One row per unit of work.
3. **Change log.** Every scope change: what, why, effect on pages, effort and risk, whether it is major, and the approval row in `approvals.md` (G2) once granted.
4. **Open issues.** Bugs and review findings with owner and severity.

## Sections of `approvals.md`
1. **Gate record.** One row per approval (G1 to G5), with the user's words quoted. Format in [approval-gates.md](approval-gates.md).
2. **QA pass record.** One row per QA verification by the main session ([qa-approval-checklist.md](../qa/qa-approval-checklist.md)). It is a verification, not a user approval.

## Task row
| Column | Meaning |
|---|---|
| ID | `T-001`, increasing. Never reused. |
| Stage | 1 to 11 |
| Task | One outcome, in the imperative: "Build the Services page" |
| Owner | One agent, or `main` |
| Depends | Task ids that must be done first, and gate ids (`G1`, `G2`, `G3`, `G4`, `G5`). A gate is met only by its row in `approvals.md`. Build tasks depend on `G1`, release tasks on `G3`. |
| Covers | Requirement ids from `requirements.md` this task delivers (`FR-01`), so every P0 requirement can be traced to a task and a test. `n/a` for process tasks. |
| Files | Paths or globs the owner may change (from the [ownership map](../agent-workflow.md)). Two parallel tasks must not share a file. |
| Status | `todo`, `doing`, `in-review`, `blocked`, `needs-approval`, `done` |
| Done when | Checkable criteria |
| Result | One line copied from the handover, with the date |

## Status rules
- `done` needs the owner's criteria met and no blocking finding open against the task.
- `in-review` means built and waiting for the code-reviewer or QA.
- `blocked` names what it waits for in Result.
- `needs-approval` means the work waits for a gate that has no row in `approvals.md` yet. No agent starts it.
- The PM keeps the table current after every handover. Never mark a gate met on an agent's word, and never write an approval anywhere.

## Example
| ID | Stage | Task | Owner | Depends | Covers | Files | Status | Done when | Result |
|---|---|---|---|---|---|---|---|---|---|
| T-007 | 7 | Build the Contact page and form | frontend-developer | T-005, G1 | FR-04 | `src/app/contact/page.tsx`, `src/components/contact/**` | in-review | Matches wireframe at 4 widths; field errors shown; lint, types, build pass | 2026-12-02 done, checks pass |
| T-008 | 7 | Wire contact delivery | backend-developer | T-004, G1 | FR-05 | `src/server/send-contact-message.ts`, `.env.example` | blocked | Provider chosen; message delivered in staging | waiting on user: provider |
