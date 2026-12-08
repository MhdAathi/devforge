# QA and security framework

Reusable quality assurance for every project, used at stages 7d, 8 and 9 of the [agent workflow](../agent-workflow.md) and before gate G3. It adds what the `responsive-testing` skill and the rules do not cover; it does not repeat them.

| Document | Use |
|---|---|
| [test-strategy.md](test-strategy.md) | What to test at which level (unit, integration, end-to-end, responsive, API and forms, regression) and with what |
| [testing-checklist.md](testing-checklist.md) | Browser, responsive, form, state and accessibility checks (items `B-`, `R-`, `F-`, `S-` states, `A-`) |
| [security-checklist.md](security-checklist.md) | Security checks of the built app and its repository (items `SEC-`) |
| [production-readiness-checklist.md](production-readiness-checklist.md) | Stage 8 order of work, evidence block, and release criteria for the profile in `docs/plan/production-profile.md` (items `PR-`) |
| [acceptance-report-template.md](acceptance-report-template.md) | The customer-facing production acceptance report, filled from the QA evidence |
| [rules-checklist.md](rules-checklist.md) | Stage 8 re-check that the project follows every file in `.claude/rules/` and has the required records (items `RUL-`) |
| [bug-report-format.md](bug-report-format.md) | How to record, rank, assign, fix, retest and close bugs |
| [qa-approval-checklist.md](qa-approval-checklist.md) | The checklist a project must complete to pass QA, and what blocks it |
| [starter-tests/](starter-tests/) | Playwright starter specs the qa-engineer copies into a project's `tests/e2e/` |

## Who does what
| Task | Owner |
|---|---|
| Write and run tests, fill the checklists, write `docs/qa/report.md` and `bugs.md` | qa-engineer (haiku) |
| Read code for security and quality problems | code-reviewer, plus `/security-review` in the main session |
| Verify the QA evidence and **record the QA pass** | main session (with the PM). Never the qa-engineer. |
| Fix bugs | the agent that owns the file (see the ownership map) |
| Accept any remaining risk and give final approval | you, at G3 |

## The rule that matters most
**The qa-engineer recommends; it never approves.** A QA pass is recorded only after someone else has re-run the evidence (see [qa-approval-checklist.md](qa-approval-checklist.md)). Any open **critical** bug, any open **high** bug, or any open security finding at medium or above blocks the pass until it is fixed, or until you explicitly accept it at G3 (never possible for critical).

## What is verified and what is not
These documents and starter specs were checked for consistency and, where possible, run. Browser-driven checks need Playwright browsers. The starter specs were run once, in Chromium, against a starter template that has since been removed (`starter-tests/README.md`); every other browser, device, template and project is **not yet executed** until you run it. Do not report a check as passed unless it was run on the project in question.

Consistency of these documents with the workflow, agents and skills: `python3 -I documentation/qa/check_qa_docs.py` (standard library only).
