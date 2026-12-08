# Production readiness checklist

Stage 8 and the release gate. The qa-engineer copies it into `docs/qa/report.md` and fills it against `docs/plan/production-profile.md`. The requirements are defined once, in `.claude/skills/production-readiness/references/requirements.md`; this file does not repeat them. It adds the order of work, the evidence format and the release criteria.

## 1. Read the profile first
Test only what `production-profile.md` marks **applies**. Every `n/a` keeps its reason and is listed in the acceptance report as Not applicable. If the profile is missing, stop and report it to the project manager.

## 2. Work in this order
| Step | Items | Where the detail is |
|---|---|---|
| 1. Project records and rules | `RUL-` items | [rules-checklist.md](rules-checklist.md) |
| 2. Functional, forms, browsers | `B-`, `F-` items | [testing-checklist.md](testing-checklist.md) |
| 3. Responsive | `R-` items | [testing-checklist.md](testing-checklist.md) |
| 4. Accessibility | `A-` items, axe | [testing-checklist.md](testing-checklist.md) |
| 5. Security | `SEC-` items, then `PR-SEC` | [security-checklist.md](security-checklist.md), the catalogue |
| 6. Reliability and data | `PR-REL`, `PR-DB` | the catalogue |
| 7. Performance | `PR-PERF` | the catalogue; Lighthouse and the build output |
| 8. Privacy and search | `PR-PRV`, `PR-SEO` | the catalogue; `docs/seo/audit.md` |
| 9. Operations | `PR-OPS`, handover "Before launch" | the catalogue; [handover-and-maintenance.md](../deployment/handover-and-maintenance.md) |

## 3. Evidence block (one per item or group)
```
Item:      PR-REL-02
Result:    pass | fail (BUG-id) | n/a (reason) | manual (how) | not run (reason)
Command:   [exact command or test name]
Output:    [the deciding lines, or a path to the trace or screenshot]
Commit:    [sha tested]   Date: [YYYY-MM-DD]   Environment: [local | preview]
```
A result without a command, a file and line, or a path is **Not tested**. External settings the host or client controls are **Requires external configuration** until someone shows them.

## 4. Production acceptance criteria
QA may recommend release only when all are true:
- [ ] Every applicable item has a result with evidence, and the profile matches the build.
- [ ] No open **critical** finding. No open **high** finding unless the user accepted it in writing at G3 (never for sign-in, authorisation, secrets or data exposure).
- [ ] Every **medium** finding is assigned and either fixed or accepted by the user in writing.
- [ ] `npm run lint`, `npx tsc --noEmit`, `npm run build` and `npm audit --audit-level=high` pass, with output recorded.
- [ ] axe has no serious or critical violation on any route; reduced motion and keyboard paths were checked.
- [ ] Core Web Vitals numbers are in the report (`PR-PERF-01`).
- [ ] The backup restore, monitoring and rollback target are recorded (`PR-DB-01`, `PR-SEC-04`, `rollback-and-recovery.md`).
- [ ] The acceptance report is complete: no claim without an evidence reference, no banned wording.
- [ ] The qa-engineer's report says "recommend", never "approved". The main session verifies and records the QA pass.

## 5. Findings
Classify with [bug-report-format.md](bug-report-format.md): critical, high, medium, low, or informational (reported, no bug id). Each finding names the owner agent, the `PR-` or checklist id, and steps to reproduce. The code-reviewer's independent findings use the same scale.
