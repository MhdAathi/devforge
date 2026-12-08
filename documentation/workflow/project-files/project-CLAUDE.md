# <Client name>: project instructions

Copy to the project root as `CLAUDE.md`. It loads when working in that folder and overrides defaults in DevForge `CLAUDE.md`, but never the security rules.

## Project
- Client: [[name]]. Type: [[corporate website | web application | other]]. Production URL: [[url]].
- Brief and requirements: `docs/plan/brief.md`, `docs/plan/requirements.md`. Architecture: `docs/plan/architecture.md`. Production profile: `docs/plan/production-profile.md`. Design system: `docs/design/design-system.md`. Progress: `docs/plan/tasks.md`. Approvals: `docs/plan/approvals.md` (main session only).

## Decisions
- Stack deviations from the DevForge default: [[none]].
- Languages and locale: [[en-GB]].
- If the project has a database: provider and project refs for development and production (never share credentials between them), auth settings and roles.

## Constraints
- Never run destructive or migration commands against a non-local database without explicit approval.
- Nothing is deployed without `/deployment` and the stage 10 approval (G3) recorded in `docs/plan/approvals.md`.
