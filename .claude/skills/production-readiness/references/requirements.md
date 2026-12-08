# Requirement catalogue

New `PR-` requirements fill gaps. Anything already checked by an existing item is listed once under "Already covered" and is not repeated. **Applies** uses the profiles in `profiles.md` (S, A, H; "if x" means that flag). **Fail** is the severity of an open failure (`bug-report-format.md`).

## Already covered (use these ids as the requirement)
| Need | Existing items |
|---|---|
| Headers, CSP, HTTPS, CORS | `SEC-H` |
| Validation, XSS, CSRF, redirects | `SEC-V`, `SEC-X`, `SEC-C` |
| Secrets and environment | `SEC-E` |
| Sign-in, sessions, roles, IDOR, admin MFA | `SEC-A` |
| API and Server Action protection, rate limits | `SEC-P` |
| Database, RLS, grants | `SEC-D` |
| Dependencies, supply chain | `SEC-S` |
| Privacy basics | `SEC-R` |
| Navigation, links, images, console, 404, media, admin | `B-01` to `B-16` |
| Responsive, overflow, tap targets | `R-01` to `R-07` |
| Forms and validation | `F-01` to `F-08` |
| Accessibility | `A-` items and `RUL-D04`, `RUL-D05` |
| Coding, design and project records | `RUL-C`, `RUL-D`, `RUL-P` |
| Backups restored, monitoring on, email auth, legal pages | `handover-and-maintenance.md` "Before launch" |

## Security gaps
| ID | Requirement | Applies | Verify | Owner | Fail |
|---|---|---|---|---|---|
| PR-SEC-01 | Sensitive admin and data-changing actions write who, what, when and target to an append-only audit record, with no secrets or message bodies | A, H | Do the action, read the record; an update or delete as the app user is refused | backend-developer | high |
| PR-SEC-02 | Server-side fetches of a user-supplied URL use a host allowlist and block private, loopback and metadata addresses | if `fetch` | Request `http://127.0.0.1` and `http://169.254.169.254`: both refused | backend-developer | high |
| PR-SEC-03 | One server logger redacts secrets and personal data; request id, route and status are logged, bodies are not | S, A, H | `grep` for `console.log` of request data; a sample log has no secret or personal data | backend-developer | medium |
| PR-SEC-04 | Error tracking and uptime monitoring are on and alert a named person | S, A, H | A forced test error and a test alert arrive | main session (external) | medium |
| PR-SEC-05 | Rate limits use a shared store in production, not per-instance memory | if `form`, `accounts` | Config shows the store; repeated requests across two instances are limited | backend-developer | medium |
| PR-SEC-06 | Uploads: type checked by content, size capped, server-generated names, stored outside the web root, never executed | if `uploads` | Upload a wrong type, an oversize file and a renamed script: all refused | backend-developer | high |
| PR-SEC-07 | Host protection (WAF, DDoS, bot rules) is recorded with its owner | S, A, H | Setting shown, or status "Requires external configuration" | main session (external) | low |

## Reliability
| ID | Requirement | Applies | Verify | Owner | Fail |
|---|---|---|---|---|---|
| PR-REL-01 | Every outbound call has a timeout, a retry limit with backoff, and a defined failure behaviour that keeps the user's input | if `integrations`, `form` | Stub a slow and a failing provider: message shown, input kept, no endless retry | backend-developer | medium |
| PR-REL-02 | Webhook handlers verify the signature and are idempotent | if `integrations` | Replay one event twice: one effect. A bad signature is rejected | backend-developer | high |
| PR-REL-03 | Once-only flows (payment, booking, stock) run in one transaction with a constraint or lock | if `payments`, booking | Two concurrent requests for the last item: one wins, one gets a clear message | backend-developer | high |
| PR-REL-04 | Duplicate submits are stopped in the UI and on the server (key or constraint) | if `form`, `accounts` | Double-click and a replayed request create one record | frontend + backend | medium |
| PR-REL-05 | Each third-party service has a recorded behaviour when it is down | if `integrations` | `architecture.md` has the entry; the stub test passes | backend-developer | medium |
| PR-REL-06 | A health check responds without secrets | A: `/api/health`; S: host check | `curl` returns 200 and no internal detail | backend-developer | low |
| PR-REL-07 | Background jobs retry, then dead-letter, and alert | H, if jobs exist | Force a failing job: it is retried, parked and an alert fires | backend-developer | medium |
| PR-REL-08 | Database connections go through the provider's pooler; none are opened per request | A, H | Config review | backend-developer | medium |

## Data
| ID | Requirement | Applies | Verify | Owner | Fail |
|---|---|---|---|---|---|
| PR-DB-01 | A backup was restored into a throwaway project and the time recorded | A, H | Restore log and time in the report | main session | high |
| PR-DB-02 | Every migration has a reviewed rollback or recovery note before production | A, H | Note beside each migration | backend-developer | medium |
| PR-DB-03 | Every list is paginated with a maximum page size | A, H | Request an oversized page: it is clamped | backend-developer | medium |
| PR-DB-04 | Filtered, joined and sorted columns are indexed; no N+1 queries | A, H | Query review; code-reviewer reads the data layer | backend-developer | medium |
| PR-DB-05 | Retention and deletion are defined per data type and account deletion works | A, H | Delete a test account: data and sessions are gone | backend-developer | medium |
| PR-DB-06 | Read replicas, partitioning or sharding only with measured need | H | Measurements in the profile | backend-developer | low |

## Frontend and performance
| ID | Requirement | Applies | Verify | Owner | Fail |
|---|---|---|---|---|---|
| PR-FE-01 | Favicon and app icon exist; every page has a unique title and description; the logo links home | S, A, H | Files present; per-route check | frontend-developer | low |
| PR-FE-02 | No dead UI: every button, link, nav item, footer link and control works; phone and email are `tel:` and `mailto:` links | S, A, H | A click-through spec over each nav and footer link | frontend-developer | medium |
| PR-FE-03 | Fixed bars respect device safe areas; print styles exist where printing is a use case | S, A, H | Viewport check; print preview if applicable | frontend-developer | low |
| PR-PERF-01 | Core Web Vitals measured on the home page and the heaviest route (mobile Lighthouse): LCP under 2.5 s, CLS under 0.1, INP under 200 ms | S, A, H | Report with the numbers | qa-engineer | medium |
| PR-PERF-02 | Caching and invalidation chosen per route and recorded | S, A, H | `architecture.md` entry | frontend-developer | medium |
| PR-PERF-03 | Smoke load on key flows (about 20 concurrent users, 1 minute): p95 latency and error rate recorded. H: a test against the agreed target | A, H | Tool, command and numbers in the report | qa-engineer | medium |
| PR-PERF-04 | First-load JavaScript per route recorded; unexplained growth is a finding | S, A, H | Build output in the report | frontend-developer | low |

## Operations and privacy
| ID | Requirement | Applies | Verify | Owner | Fail |
|---|---|---|---|---|---|
| PR-OPS-01 | CI runs lint, type-check, build, audit and the env-file check on every pull request | S, A, H | `ci.yml` present and a green run | main session | medium |
| PR-OPS-02 | Environment variables are validated at startup; errors name the variable, never the value | S, A, H | Start with one missing: a clear failure | backend-developer | medium |
| PR-OPS-03 | After deployment: key routes, forms and sign-in are smoke-tested, TLS is valid, robots and sitemap resolve | S, A, H | Smoke results in `tasks.md` | main session | high |
| PR-OPS-04 | Spend alerts or limits exist on paid services | A, H | Setting shown | main session (external) | low |
| PR-OPS-05 | Docker, Kubernetes, Terraform, multi-region, canary, autoscaling | H only | Written measured justification and user approval | main session | low |
| PR-PRV-01 | A data map lists each personal field, purpose, storage place, processor and retention | S, A, H | Entry in `architecture.md` | project-manager | medium |
| PR-PRV-02 | No personal data or secrets in URLs, logs or analytics | S, A, H | `grep` and a log sample | backend-developer | high |
| PR-PRV-03 | Non-essential scripts load only after consent where required; third-party processors are in the privacy policy and CSP | S, A, H | Network panel before and after consent | frontend-developer | medium |
| PR-PRV-04 | Sensitive sector recorded with "legal or specialist review by the client" | if `sensitive` | Line in the profile and report | project-manager | medium |

## Search
| ID | Requirement | Applies | Verify | Owner | Fail |
|---|---|---|---|---|---|
| PR-SEO-01 | `docs/seo/audit.md` is complete; structured data matches visible content; no ranking guarantee anywhere | S, A, H | Audit file; rich-result check | seo-specialist | medium |
