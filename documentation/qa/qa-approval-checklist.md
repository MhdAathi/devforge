# QA approval checklist

A project **passes QA** only when every item below is true and someone other than the qa-engineer has verified the evidence. The result is a **QA pass**, recorded by the main session as a row in the **QA pass record** of `docs/plan/approvals.md`, the file no agent can write. It is not a gate and is **not** the user's approval, so it is never written in the Gate record. It is required before stage 9 closes and before G3; G3 still needs the user's own words.

## Independence rules
- The qa-engineer writes a **QA recommendation** (`docs/qa/report.md`), never an approval. It never writes in `approvals.md` (neither record), never sets a bug to `closed`, `accepted` or `wontfix`, and never marks its own report "approved".
- The verifier is the main session (or the PM running the commands), **not** the agent that did the testing. The verifier re-runs the commands in section 2 on a clean checkout and compares the results with the report. If they differ, the report is wrong: reopen the stage.
- The code-reviewer's report is a separate input. Neither the QA report nor the code-review report substitutes for the other.
- Anything the QA agent says it ran but cannot show a command and output for counts as **not done**.
- Anything not executed is written as "not run" with the reason. "Should pass" is not a result.

## 1. Evidence present
- [ ] `docs/qa/report.md` exists and cites the commit tested
- [ ] Every acceptance criterion in `requirements.md` maps to a test or a recorded manual check, with its result
- [ ] The [testing checklist](testing-checklist.md) and [security checklist](security-checklist.md) are complete: every item is pass, fail with a bug id, n/a with a reason, or manual with how
- [ ] The [rules checklist](rules-checklist.md) is complete: every `RUL-` item has a result with evidence, and no ▲ item is failing
- [ ] `docs/qa/bugs.md` lists every bug with all mandatory fields and a current summary table

## 2. Verified by someone else (the verifier runs these)
- [ ] `npm ci` then `npm run lint`, `npm run typecheck` and `npm run build` pass
- [ ] `npm audit --audit-level=high` reports none, or each is a user-accepted exception
- [ ] `npx playwright test` passes in all configured browsers and device projects (or each failure is an open bug), with the counts matching the report
- [ ] The starter security checks pass: headers, redirects, protected routes, API methods and status codes
- [ ] A spot check by hand of at least three items the QA agent reported as passing, chosen by the verifier, including one from the security checklist
- [ ] The two-user authorisation test (projects with accounts) is run or re-run by the verifier, not only read in the report

## 3. Blocking conditions (any one means QA does not pass)
- [ ] **No open critical bug**, ever
- [ ] **No open high bug** (a major function or acceptance criterion failing, or a serious accessibility barrier)
- [ ] **No open security finding of medium or above** unless the user has accepted it in writing at G3, and never for authentication, authorisation, secrets or data exposure
- [ ] No acceptance criterion untested or failing
- [ ] axe shows no serious or critical violation; the manual accessibility checklist is complete
- [ ] No unresolved console errors, broken links or broken images on any route
- [ ] The suite is not flaky: two consecutive full runs give the same result
- [ ] Nothing was run against production or with real personal data; no secrets in tests, fixtures or reports

## 4. Regression
- [ ] Every fixed bug of medium or above has a regression test named with its id, and it passes
- [ ] The full suite passes after the last code change; nothing changed after the last run (compare the commit)
- [ ] After any fix made during QA, the affected checklist items were re-run

## 5. Open items shown to the user
- [ ] Every bug not `closed` is listed (id, severity, priority, owner, reason), with medium and low items proposed as `accepted` or to fix
- [ ] Gaps in verification are listed honestly (for example "browser tests not run on WebKit", "database not tested")

## Recording the QA pass
Main session adds a row to the QA pass record in `approvals.md`: `date | commit | verified by | commands re-run (with results) | open items proposed for acceptance: none/list`, and notes "see approvals.md" in the stage 8 row of `tasks.md`. If any blocking condition holds, record **QA blocked** with the reasons and return the bugs to their owners. A QA pass is valid for that commit only; any code change after it needs the affected checks re-run and the pass re-recorded.
