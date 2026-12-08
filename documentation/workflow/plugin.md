# The devforge plugin (DevForge)

Runs DevForge in **the client folder you have open** instead of in the DevForge repository. Command: `/devforge:start`.

Tested with Claude Code 2.1.332. Source of truth stays in DevForge; the plugin is generated.

## What it contains
| Part | Count | Notes |
|---|---|---|
| Agents | 7 | `devforge:project-manager`, `ui-ux-designer`, `frontend-developer`, `backend-developer`, `qa-engineer`, `code-reviewer`, `seo-specialist`. Same tools, models, skills and instructions as in DevForge |
| Skills | 10 + `start` | the ten DevForge skills, unchanged apart from path rewrites (the pinned `copywriting` skill is byte-identical), plus `start`. `/devforge:deployment` is still user-triggered only (`disable-model-invocation: true`) |
| Hook | 1 | `protect-records.sh` (PreToolUse on Write, Edit, NotebookEdit, Bash), registered by the plugin |
| Documents | | rules, workflow, QA and deployment documents, and both templates, shipped read-only |

## How to use it
1. Open the client folder (not DevForge) in VS Code and start Claude Code there.
2. Run `/devforge:start`. It checks where you are, loads the rules, creates `docs/plan/approvals.md` and `tasks.md` from a template if missing (asks first), offers to merge the permission rules into `.claude/settings.json` (asks first), and reports the stage.
3. Start planning with the `devforge:project-manager` agent.

Where DevForge says `projects/<client>/`, the plugin means the open folder: client documents are in `./docs/`.

## How it is built
`python3 -I documentation/workflow/build-plugin.py` regenerates `plugins/devforge/` from `.claude/agents`, `.claude/skills`, `.claude/rules`, `.claude/hooks`, `CLAUDE.md`, `.claude/settings.json`, `documentation/` (workflow, QA, deployment) and `templates/`. `--check` fails if the plugin is out of date; `check_workflow.py` runs it. Never edit generated files. Hand-written: `.claude-plugin/plugin.json`, `hooks/hooks.json`, `skills/start/SKILL.md`, `README.md`.

The build changes the copies in four ways, because a plugin runs where `documentation/` and `templates/` do not exist:
1. `documentation/...` and `templates/...` in agent and skill bodies become `${CLAUDE_PLUGIN_ROOT}/...` (Claude Code substitutes it when it loads them).
2. `projects/<client>/docs/` becomes `docs/`, and the project manager's write scope no longer includes the shipped documents, so no agent is authorised to write into the plugin.
3. The project manager's `Agent(...)` allowlist is namespaced (`devforge:ui-ux-designer`, and so on). Without this it could spawn nothing.
4. Each agent gets a short "Plugin mode" note naming the rule files it must read, because a plugin cannot load `CLAUDE.md` or `.claude/rules/`.

## Install
```
claude plugin marketplace add <DevForge repository path>
claude plugin install devforge@devforge --scope user
```
Remove with `claude plugin uninstall devforge` and `claude plugin marketplace remove devforge`. Installed from a local marketplace, the plugin loads in place, so a rebuild reaches the next session. Run `/reload-plugins` or restart a window that was already open.

## Tests
`python3 -I documentation/workflow/test-plugin-live.py [--installed]` runs real sessions in throwaway client folders (about 20 short Haiku sessions, a few cents). It checks that:
- all 7 agents and 10 skills load, and the session's folder is the client folder;
- `start` loads the rules from the plugin, reads the client's records, and stops in a DevForge-shaped folder;
- an agent works in the client folder (pwd, writes), sees its preloaded skills and the substituted plugin path;
- the project manager can spawn the other agents;
- the hook blocks agents and the main session from writing the client's `approvals.md`, and stays out of unrelated projects;
- the DevForge repository and the plugin folder are never changed.

`--installed` runs the same checks against the globally installed plugin instead of `--plugin-dir`. No real client project is ever used.

## What a plugin cannot carry, and what covers it
| Control | In the DevForge repository | In the plugin |
|---|---|---|
| Permission rules (deny, ask, allow) | `.claude/settings.json` | **Not shipped.** Tested: a plugin-root `settings.json` with a deny rule was ignored. `/devforge:start` offers to merge `workflow/settings.permissions.json` into the client's `.claude/settings.json`. If the user declines, only the hook and the agents' instructions remain |
| Reading plugin files from the client folder | n/a | Reads outside the open folder need permission and would prompt on every rule, document and template read. `start` also offers one read-only allow rule for the plugin folder |
| `CLAUDE.md` and `.claude/rules/` | loaded automatically | Not loaded (documented). `start` loads `workflow/devforge-workflow.md` and the three rule files, and every agent is told to read the ones for its work |
| Agent frontmatter `hooks`, `permissionMode`, `mcpServers` | not used | Ignored by Claude Code for plugin agents. The DevForge agents use none of them |
| Approval records | hook plus ask rule plus instructions | hook plus instructions. The ask rule needs the merged project settings |

## The hook is global, so it is scoped
Enabled globally, the hook runs in every project on the machine. It therefore acts **only** in a folder that has `docs/plan/` (a DevForge-managed client folder) or in the DevForge root itself, and does nothing anywhere else. Tested offline and live.

## Limitations
- **Same guardrail limits as DevForge** (see [permissions-and-enforcement.md](permissions-and-enforcement.md)): obfuscated Bash, `curl | sh`, symlinks and unusual spellings can get past the hook and the rules.
- **Hook reliability.** In one of five full live runs the hook did not block three approval-write attempts. It was not reproduced in the next three runs, nor in six isolated runs, and the cause is unknown. Do not treat the hook as the only control: approvals stay with the main session and the user's own words.
- **The hook is inert until `docs/plan/` exists.** `/devforge:start` creates it first.
- **A client folder that is not trusted** ignores its project settings (allow rules). The plugin's hook still loads.
- **Agents sometimes refuse a test on their own** (their instructions say never to write `approvals.md`), which is the instruction layer working. The hook is tested with an instruction-free probe agent for that reason.
- **Version.** Tested on Claude Code 2.1.332. Re-run the test after upgrades.
- **Two ways of working.** In the DevForge repository the committed `.claude/` still applies. With the plugin enabled globally, opening the DevForge repository itself loads the plugin as well. `/devforge:start` stops there.
