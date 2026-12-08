# Production acceptance report — [Project name], release [version]

Written for the client. The qa-engineer fills it from `docs/qa/report.md`; it never invents a result. The final status is set by the user, not by this report.

**Status vocabulary** (every claim row uses exactly one): **Implemented** · **Tested and passed** · **Not tested** · **Not applicable** · **Client responsibility** · **Requires external configuration**. A row with no evidence reference can only say Not tested.

## Executive summary (one page, plain language)
- **What was delivered:** [two sentences]
- **Overall status:** [Recommended for acceptance | Recommended with conditions | Not recommended]
- **Three headline results:** [e.g. all main journeys tested on phone, tablet and desktop · no serious accessibility issues found by automated and manual checks · page speed measured at [x]]
- **Still open:** [count by severity, one line each, no technical detail]
- **What you need to do:** [accounts to own, settings to confirm, content to supply]

## 1. Details
1. **Project and release:** [name, version, date, commit]
2. **Website type and profile:** [corporate site | web application; profile S or A]
3. **Delivered features:** [list, each tied to a requirement id]

| # | Section | Claim | Status | Evidence ref |
|---|---|---|---|---|
| 4 | Security controls | [e.g. security headers set; forms validated on the server] | [status] | [report section or test name] |
| 5 | Functionality tested | [journeys, forms, links] | | |
| 6 | Responsive testing | [widths, browsers, devices tested] | | |
| 7 | Accessibility | [WCAG 2.2 AA checks run; manual checks] | | |
| 8 | Performance | [Core Web Vitals numbers, date, tool] | | |
| 9 | SEO checks | [titles, sitemap, structured data] | | |
| 10 | Backup and recovery | [backup set, restore tested, time] | | |
| 11 | Monitoring and deployment | [uptime, error tracking, rollback target] | | |

12. **Third-party services and dependencies:** [service, purpose, data shared, owner]
13. **Not applicable controls:** [each with its one-line reason from the profile]
14. **Known limitations:** [from `tasks.md` Later items and the profile]
15. **Outstanding findings:** [id, severity, plain description, owner, planned fix. No exploit steps]
16. **Client responsibilities:** [domain and hosting accounts, content updates, renewals, legal pages review, external settings]
17. **Final acceptance status:** [Recommended | Not recommended]. Accepted by client: [only the user records this in `docs/plan/approvals.md`]

## Technical appendix (for the client's administrator)
- **Controls by area:** [category, control, status, evidence ref]
- **External configuration:** [host protection, DNS, email domain, alerts: owner and status]
- **Test commands run and dates:** [command, result, date]
- **Not run:** [item and reason]

## Rules for this report
- Never write "100% secure", "fully compliant", "certified", "unhackable" or a ranking guarantee, unless independent evidence for that exact claim is attached.
- Passing technical checks is not legal compliance. Name any sector that needs the client's legal or specialist review.
- No secrets, internal URLs, stack traces, exploit steps or version-specific vulnerability detail.
