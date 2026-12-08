# Bug management

One log per project: `docs/qa/bugs.md`, owned by the qa-engineer, kept in the order bugs were found. The PM mirrors unresolved items into `docs/plan/tasks.md` ("Open issues"). Bug ids are `BUG-001`, `BUG-002`, never reused.

## Bug entry
```
BUG-014 | severity: high | priority: P1 | owner: frontend-developer | status: open | labels: forms, a11y
Title:        Contact form loses the message after a server error
Found:        2026-12-03 by qa-engineer, stage 8, checklist F-04
Environment:  Chromium 1280 px, local build at commit abc1234
Steps:        1. Open /contact  2. Fill all fields  3. Force a server error  4. Submit
Expected:     Error message shown, all fields keep their values
Actual:       Error shown, message field empty
Evidence:     tests/e2e/contact.spec.ts:42, trace path, screenshot path
Notes:        (suspected cause only if known; do not fix)
Fix:          (filled by the owner: commit, files changed)
Retest:       (filled by the qa-engineer: date, result, regression test name)
```
Mandatory fields: id, severity, priority, owner, status, title, steps, expected, actual, evidence. A bug that cannot be reproduced from its steps is incomplete.

## Severity (impact on users or the business)
| Severity | Meaning | Examples |
|---|---|---|
| **critical** | Security breach, data loss or exposure, site or main journey down, legal or payment risk | Another user's data readable; secret exposed; sign-in impossible; checkout broken |
| **high** | A major function or required acceptance criterion fails, or a serious accessibility barrier | Contact form cannot send; admin page visible to non-admins; keyboard trap; page unusable on mobile |
| **medium** | A function works with a notable defect or workaround; layout broken at one width; a moderate accessibility issue | Wrong error text; clipped content at 768 px; missing empty state |
| **low** | Cosmetic or minor; no effect on completing a task | Misaligned icon; typo; slightly inconsistent spacing |
| **informational** | An observation or recommendation, not a defect. Reported, with no bug id and no priority | Consider a shared rate-limit store before traffic grows |

## Priority (order of fixing)
| Priority | Meaning | Default from severity |
|---|---|---|
| **P0** | Drop everything: stops testing or exposes users now | critical |
| **P1** | Must be fixed before QA can pass | high |
| **P2** | Fix before launch unless you accept it at G3 | medium |
| **P3** | Backlog; may ship | low |
The PM may change priority (not severity) with a one-line reason in Notes. Security failures are never lower than P1.

## Owner
The agent that owns the file where the fix goes, per the [ownership map](../agent-workflow.md). If a bug spans owners, split it into one entry per owner and link them. Unclear owner: the PM decides before anyone edits.

## Lifecycle
`open` → `in-progress` (owner started) → `fixed` (owner says so, with commit and files) → `verified` (qa-engineer retested and passed) → `closed` (PM confirms the regression test exists and the task is done).
- A bug is never closed by its owner or on a description alone. The qa-engineer retests; a failed retest returns it to `open` and the entry says why.
- `wontfix` and `accepted` need the user's decision, recorded at G3 or in the change log; the QA agent and PM cannot grant them. A critical bug can never be `accepted`.
- `duplicate` points to the original id. `cannot-reproduce` needs two documented attempts and goes to the PM.

## Fix and retest loop
1. qa-engineer logs the bug and tells the PM (immediately for critical).
2. PM assigns it as a task to the owner (`tasks.md`), with the bug id and the files.
3. Owner fixes only the files they own and returns a handover (`Fix:` filled).
4. code-reviewer reviews the fix if it touches auth, data, validation or security.
5. qa-engineer retests the exact steps, adds a regression test (medium and above), reruns the smoke tests, and checks the nearby areas (checklist G-03).
6. Status moves to `verified`; after the full suite passes the PM moves it to `closed`.

## Unresolved issues
At the end of stage 8 and again before G3, `docs/qa/report.md` lists every bug not `closed`: id, severity, priority, owner, status, and the reason. Anything other than `closed` or an approved `accepted` is shown to the user at G3. The list is never edited to look shorter.

## Summary table at the top of `bugs.md`
`| Severity | open | in-progress | fixed | verified | closed | accepted |` with a count per severity, updated on every change.
