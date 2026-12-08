# Security Rules

Non-negotiable for every project. If a task conflicts with these rules, stop and report it. Do not work around it.

## Secrets and environment variables
- Secrets live only in environment variables. Never hard-code them in source, tests, docs, or comments.
- `.env*` files (except `.env.example`) must be in `.gitignore` **before** the first commit. Verify with `git check-ignore .env.local`.
- Maintain `.env.example` with every variable name and a dummy value. Never real values.
- Only variables prefixed `NEXT_PUBLIC_` reach the browser. Never put a secret, token, or private key in one.
- Keep server-only code out of the client bundle (`import "server-only"` in modules that read secrets).
- Never log, print, or return secrets, tokens, passwords, or full request headers. Redact them in error output.
- Log through one server-side logger that redacts secrets and personal data and records request id, route and status, never bodies. Audit-log sensitive admin and data-changing actions (who, what, when, target) to an append-only record.
- Never read or output the contents of `.env*`, keys, or credential files unless the user explicitly asks.
- If a secret is committed or leaked: rotate it immediately, then remove it from history. Deleting the file is not enough.

## Never commit secrets to GitHub
- Before any commit, check staged files for keys, tokens, passwords, `.env` files, private certificates, and service-account JSON.
- Use `git add <specific files>`, not `git add -A`, when unsure what is in the working tree.
- Prefer a secret scanner (for example `gitleaks`) in CI or as a pre-commit hook when the project is set up for it.

## Input validation
- Treat all external input as untrusted: request bodies, query strings, params, headers, cookies, uploaded files, webhooks, and third-party API responses.
- Validate on the server with a schema (Zod) at every boundary. Client-side validation is UX only.
- Reject unknown fields, enforce types, length, range, and format. Use allowlists over denylists.
- File uploads: check type by content as well as extension, limit size, store outside the web root or in object storage, and never execute uploaded files.

## XSS
- Never render untrusted HTML. React escapes by default. Don't bypass it.
- `dangerouslySetInnerHTML` only with sanitised content (for example DOMPurify), and only with approval. Never with user input directly.
- Validate URLs before using them in `href` or `src` (allow `http`, `https`, `mailto`, `tel` only; block `javascript:`).
- Set security headers in `next.config` (`headers()`) or the request interceptor (`proxy.ts` on Next.js 16+, `middleware.ts` on 15 and earlier): `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `X-Frame-Options` or `frame-ancestors`, and `Strict-Transport-Security` in production.
- JSON-LD is serialised with `JSON.stringify` and every `<` escaped, for example `.replace(/</g, '\\u003c')`.

## APIs and Server Actions
- Every Route Handler and Server Action is a public endpoint. Authenticate and authorise inside each one, not just in the UI or in `proxy.ts`/`middleware.ts`.
- Check the HTTP method, validate input, and return typed responses with correct status codes (400, 401, 403, 404, 429, 500).
- Return generic error messages to clients. Log details server-side.
- Rate-limit login, signup, password reset, contact forms, and any expensive or public endpoint.
- Protect state-changing requests from CSRF (Server Actions do this by default. For Route Handlers use SameSite cookies and an origin check or token).
- CORS: allow specific origins only. Never `*` with credentials.
- Verify webhook signatures before processing.
- Every outbound call has a timeout and a retry limit with backoff. Writes that must happen once (payment, booking, stock, email) are idempotent and run in one transaction with a unique constraint or lock that rejects a duplicate or conflicting write.
- Never fetch a user-supplied URL on the server without a host allowlist and a block on private, loopback and metadata addresses (SSRF).
- Contact and lead forms: add a honeypot or bot protection and validate server-side.

## Authentication and authorisation
- Use a maintained library (for example Auth.js) or a managed provider. Do not write your own crypto or session handling.
- Never authorise on the server from an unverified session object. With Supabase:
  - **`getClaims()`** verifies the JWT signature and expiry. Use it for identity on each request.
  - **`getUser()`** asks the Auth server for a fresh, server-confirmed user. Use it where a revoked session must be detected, such as account, payment, or admin actions.
  - **`getSession()`** returns raw session data only, and its user object must not be trusted on the server.
- Hash passwords with argon2id or bcrypt. Never store or log plaintext.
- Session cookies: `HttpOnly`, `Secure`, `SameSite=Lax` or stricter, with expiry and rotation on login.
- Enforce authorisation on the server for every protected resource: check **who** is asking and **what** they may do (role and ownership), not just that they're logged in. Prevent IDOR by scoping queries to the current user or tenant.
- Default deny. New routes and endpoints are protected unless explicitly made public.
- Add account lockout or throttling for repeated failed logins. Use generic login error messages.
- Admin routes and data are separated and role-checked. Require MFA for admin accounts where the provider supports it.
- Password reset links are single-use and short-lived, and do not reveal whether an account exists. Users can delete their account and data, and sessions are revoked on password change.

## Database
- Use an ORM or parameterised queries only. Never concatenate user input into SQL (this prevents SQL injection). The same applies to NoSQL query objects.
- Connect with a least-privilege database user. The app user must not own the schema or be a superuser.
- Use separate databases and credentials for local, staging, and production.
- Never run destructive commands (drop, truncate, reset, forced migration) against a non-local database.
- Encrypt sensitive fields where required. Never store card data. Use the payment provider's hosted fields.
- Backups are configured and tested before launch. Migrations are reviewed before they run in production.
- Select only needed columns and never return password hashes or internal fields in API responses.

## AI features (only when the brief asks)
- Keys stay server-side. Treat prompts, user text and model output as untrusted: validate with a schema, never render as HTML, never execute as code, SQL or commands.
- Give a model only the data the current user may see. Rate limit, set spend limits, and keep a human in the loop for output that reaches customers, changes data or affects a person.

## Dependencies and supply chain
- Commit the lockfile. Install only what is needed. Prefer well-maintained packages.
- Run `npm audit` before release and fix high and critical issues.
- Don't run scripts or install packages from untrusted sources. Review the install scripts of new dependencies.
- Load third-party scripts (analytics, chat, tag managers) only when needed, from known origins, with `async`/`defer`, and list them in the CSP.

## Privacy
- Collect the minimum personal data needed. State why in the privacy policy.
- Corporate sites in the UK/EU: cookie consent before non-essential analytics or marketing scripts.
- Never log personal data, payment data, or auth credentials.
- Passing technical checks is not legal compliance. Escalate health, finance and children's data to the client's legal or specialist adviser.
- Define retention and deletion for each kind of personal data, and disclose third-party processors and trackers in the privacy policy.
- Publish privacy, terms and refund or cancellation information where the site collects data or takes payments. Record font, image and library licences in `architecture.md`.
