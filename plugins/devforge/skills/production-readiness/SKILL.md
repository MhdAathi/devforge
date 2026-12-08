---
name: production-readiness
description: Decide which security, reliability, performance, accessibility, privacy and operations requirements apply to a client website or web app, build them in as features are written, verify them with evidence, and report them honestly to the client. Use when planning a project's quality and security tasks, choosing a risk profile (site, application, high-scale), checking whether a build is ready for release, preparing the QA evidence or the customer acceptance report, or when the user asks what is needed to make a site production-ready. Not for writing application code, visual design, or deploying (deployment).
---

# Production readiness

Runs through stages 1 to 11 of the workflow in `CLAUDE.md`. Security and quality are built with each feature, not added at the end. It selects requirements; the checklists in `${CLAUDE_PLUGIN_ROOT}/documentation/qa/` verify them.

## Inputs
- `docs/plan/brief.md`, `requirements.md` and the site type from `website-planning`.
- `references/profiles.md` (profiles and triggers) and `references/requirements.md` (the catalogue of `PR-` requirements).

## Outputs
| File | Built from | By |
|---|---|---|
| `docs/plan/production-profile.md` | `assets/production-profile-template.md` | project-manager, stage 3 |
| Quality and security tasks in `docs/plan/tasks.md`, each citing `PR-` ids | the profile | project-manager |
| `docs/qa/report.md` evidence per applicable item | `${CLAUDE_PLUGIN_ROOT}/documentation/qa/production-readiness-checklist.md` | qa-engineer, stage 8 |
| `docs/qa/acceptance-report.md` | `${CLAUDE_PLUGIN_ROOT}/documentation/qa/acceptance-report-template.md` | qa-engineer, from the evidence |

## Workflow
1. **Capture risk flags** at discovery: public form, accounts, payments, uploads, third-party integrations, server-side fetching of user URLs, sensitive data (health, finance, children), a stated traffic or uptime target.
2. **Choose the profile** with `references/profiles.md`: S (site), A (application), or H (high-scale) on top. H needs a trigger from the table and the user's approval, like a scope change.
3. **Write `production-profile.md`.** Mark every requirement `applies` or `n/a` with a one-line reason. "Not needed for this type" is a valid reason. Advanced infrastructure (Kubernetes, queues, multi-region, sharding) is `n/a` unless a measured need is written down.
4. **Plan.** Turn each applicable requirement into a task for its owner agent with the `PR-` id. Never leave all of them to the end.
5. **Build.** The owner implements the control in the same task as the feature. Requirements already covered by `SEC-`, `B-`, `R-`, `F-`, `A-` or `RUL-` items are not repeated.
6. **Verify (stage 8 and 9).** The qa-engineer tests only what the profile marks applicable and records evidence for each. The code-reviewer independently reads the high-risk code. Findings use the severity scale in `${CLAUDE_PLUGIN_ROOT}/documentation/qa/bug-report-format.md`.
7. **Report.** The qa-engineer fills the acceptance report from the evidence. Anything without evidence is written "Not tested".

## Evidence
Every result names one of: a command and its output, a file and line, a screenshot or report path, or `not run: <reason>`. Never write "should pass". An external setting (host WAF, uptime monitor, DNS) is **Requires external configuration**, not Implemented, until someone shows it.

## Never
- Approve anything. The qa-engineer recommends and the main session records; only the user gives approvals (`approval-gates.md`).
- Claim a site is "100% secure", "fully compliant", "certified" or guaranteed to rank, unless independent evidence for that exact claim exists.
- Claim legal compliance because technical checks pass. Health, finance and children's data go to the client's legal or specialist adviser.
- Put secrets, internal URLs or exploit steps in a customer report.
- Add an advanced requirement to a simple site to look thorough.

## Quality checks
- [ ] `production-profile.md` marks every `PR-` requirement applies or n/a with a reason.
- [ ] Each applicable requirement has an owner task and, later, evidence.
- [ ] No profile H without a written trigger and the user's approval.
- [ ] The acceptance report has no claim without an evidence reference.

## Report (10 lines or fewer)
Profile and flags · applicable and n/a counts · tasks created · open ▲ items · evidence gaps.
