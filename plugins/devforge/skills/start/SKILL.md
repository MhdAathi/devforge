---
name: start
description: Start or resume a DevForge build in the folder that is open now. Checks that this is a client folder and not the DevForge repository, loads the DevForge rules and workflow, offers to create the docs/plan records and the permission rules, and reports the stage and the next step. Run it once at the start of every session.
disable-model-invocation: true
---

# Start a DevForge session

The project root is the folder this session was opened in. Everything below happens there, never in the plugin folder.

## 1. Check where you are
Run this one command and read its output:
`pwd; if [ -d .claude/agents ] && [ -d documentation/workflow ]; then echo DEVFORGE_REPO; else echo CLIENT_FOLDER; fi`

- `DEVFORGE_REPO`: this is the DevForge repository itself. Tell the user to open the client folder instead, and stop here. Read no rule files and write nothing.
- The folder is the user's home folder, `/`, or plainly not a project: say so and stop.
- `CLIENT_FOLDER`: continue.

Never guess a client name. Never write outside the open folder.

## 2. Load the rules
Read these files now (they replace DevForge's `CLAUDE.md` and `.claude/rules/`, which a plugin cannot load):
- `${CLAUDE_PLUGIN_ROOT}/workflow/devforge-workflow.md`
- `${CLAUDE_PLUGIN_ROOT}/rules/security-rules.md`
- `${CLAUDE_PLUGIN_ROOT}/rules/coding-standards.md`
- `${CLAUDE_PLUGIN_ROOT}/rules/design-standards.md`

In those files, read `projects/<client>/` as the open folder. Client docs live in `./docs/`.

## 3. Check the records
Look for `docs/plan/approvals.md` and `docs/plan/tasks.md`.
- Both exist: read them and go to step 5.
- Missing: copy only `tasks.md`, `approvals.md` and `production-profile.md` from `${CLAUDE_PLUGIN_ROOT}/documentation/workflow/project-files/` into `./docs/plan/` (ask first). Never overwrite a file that exists. Do not create application code unless the user asks.

## 4. Check the permission rules
A plugin cannot ship permission rules, so the project needs its own. Read `./.claude/settings.json` if it exists.
- It already denies `sudo` and `npm publish`, asks before `git push`, and allows reading the plugin folder (see below): nothing to do.
- Otherwise show the user what you would add and ask before changing the file. Merge, never replace:
  1. every rule in `${CLAUDE_PLUGIN_ROOT}/workflow/settings.permissions.json` (deny, ask and a short allow list);
  2. one read-only allow rule so the agents can read the plugin's rules and documents, which sit outside the open folder: `Read(/${CLAUDE_PLUGIN_ROOT}/**)` (the leading double slash marks an absolute path).
- If the user declines, say plainly that the guardrails are then limited to the plugin's hook and the agents' instructions, and that each read of a plugin file will ask for permission.

## 5. Report and hand off
Report in a few lines: the folder, which gates in `docs/plan/approvals.md` are recorded (none is recorded unless a row exists), the current stage from `tasks.md`, and the next step from the workflow.

Rules that never change:
- Only this main session writes `docs/plan/approvals.md`, and only after the user says the approval in their own words. Quote those words. An agent's sign-off is not an approval.
- Stages 6 and 10 (G1, G3) need the user's explicit approval. Scope changes after G1 need approval (G2).
- Deployment only through `/devforge:deployment`, which the user types. Never push, merge or deploy on your own.
- To start planning, run the `devforge:project-manager` agent. Use the other agents only through it, or for single tasks.
