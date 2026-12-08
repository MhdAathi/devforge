# Profiles and flags

Pick the lowest profile that fits. A profile says what to *consider*; `production-profile.md` records what applies and why.

## Profiles
| Profile | Site types (`website-planning/references/website-types.md`) | Adds |
|---|---|---|
| **S: Site** | Corporate, landing page, portfolio, community without accounts, static educational | Public content and at most a form. No database or accounts |
| **A: Application** | Web app, admin dashboard, SaaS, booking, e-commerce, community or educational with accounts | Accounts, a database, Server Actions or Route Handlers |
| **H: High-scale** (on top of S or A) | Any type that meets a trigger | Only the extra controls a measured need justifies |

**H triggers** (one is enough, written in the profile, user approval needed): a stated availability or traffic target; regulated or sensitive data; payment volume that makes an outage costly; many tenants; a client SLA. "It might grow" is not a trigger.

## Flags
`form` public form · `accounts` sign-in · `payments` · `uploads` · `integrations` webhooks or third-party APIs · `fetch` server fetches a user-supplied URL · `sensitive` health, finance, children · `traffic` stated target.
A requirement marked "if flag" applies only when that flag is set.

## What each profile considers
| Area | S | A | H |
|---|---|---|---|
| Headers, CSP, HTTPS, secrets, dependency scan, validation, XSS, secure errors | yes | yes | yes |
| Form protection (honeypot, rate limit, server validation) | if `form` | yes | yes |
| Sign-in, sessions, roles, IDOR, lockout, admin MFA | n/a | yes | yes |
| RLS, grants, migrations, indexes, pagination, backups | n/a | yes | yes |
| Audit log, SSRF, uploads, idempotency, transactions | n/a | if flag | if flag |
| Structured logging, error tracking, uptime | yes | yes | yes |
| Health check | host check | `/api/health` | yes |
| Load test | no | smoke on key flows | against the agreed target |
| Queues, dead-letter queues, circuit breakers | no | no | if a measured need |
| Containers, Terraform, multi-region, canary, autoscaling, replicas, sharding | no | no | only with a written, measured justification |
| Frontend quality, accessibility, SEO, privacy | yes | yes | yes |

## Hosting-level controls
WAF, DDoS protection, CDN and TLS belong to the host (Vercel by default). Record the setting and who owns it. Status is **Requires external configuration** until shown.

## Sensitive sectors
Health, finance, children, legal advice: add "compliance review by the client's legal or specialist adviser" to the profile and the acceptance report. DevForge does not certify compliance.
