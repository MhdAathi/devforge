# DevForge checks: how to run them on a fresh Mac

Everything here lives in the repo. Nothing depends on a Claude account, a synced plugin or a scratchpad folder.

## What you need
| Need | Why | Check |
|---|---|---|
| macOS with Python 3.9 or newer | Every checker is standard-library Python, no `pip install` | `python3 --version` |
| Bash and Git | The enforcement tests | already on macOS (Git may prompt to install Xcode command line tools) |
| Node 22 and npm | Only for the lint, type and build checks of the projects you build | `node --version` |
| Claude Code 2.1.325 or newer | Only for the live permission tests | `claude --version` |

If `python3` is missing, run `xcode-select --install` or install Python from python.org. Nothing else is installed, and nothing is downloaded when the checks run.

## Run the checks
From the DevForge root (the folder that holds `CLAUDE.md`):
```
python3 -I documentation/workflow/check_skills.py             # skill validator (all skills)
python3 -I documentation/workflow/test_check_skills.py        # the validator's own regression tests
python3 -I documentation/workflow/test_claude_binary.py       # the live tests' Claude Code binary selection and version check (offline)
python3 -I documentation/workflow/check_workflow.py           # agents, workflow docs, approval wiring
python3 -I documentation/qa/check_qa_docs.py                  # QA documentation
python3 -I documentation/deployment/check_deployment_docs.py  # deployment documentation
bash documentation/workflow/test-enforcement.sh               # permission hook, offline, no API calls
```
Each exits 0 on success and 1 on any failure. `-I` stops Python from loading stray modules from the current folder.

## What each one proves
| Tool | Proves | Does not prove |
|---|---|---|
| `check_skills.py` | Frontmatter, names, size limits, references, no placeholders, vendored skill unmodified | That a skill is good. Only that it is well-formed |
| `test_check_skills.py` | The validator catches 20 deliberate defects on temp copies, and real skills are never touched | |
| `check_workflow.py` | Agent files parse, owners and tools are consistent, approval and deployment rules are intact | Runtime behaviour |
| `check_qa_docs.py`, `check_deployment_docs.py` | The QA and deployment documents agree with the agents and skills | A deployment works |
| `test-enforcement.sh` | The record-protection hook allows and denies the right tool calls (offline) | That Claude Code runs the hook. See [permissions-and-enforcement.md](permissions-and-enforcement.md) |
| `build-plugin.py` (`--check`) | Regenerates `plugins/devforge/` from the DevForge sources; `--check` fails on drift. See [plugin.md](plugin.md) | That the plugin works in a client folder |
| `python3 -I documentation/workflow/test-plugin-live.py [--installed]` | The plugin works in a throwaway client folder: agents, skills, `start`, hook, nothing leaked into DevForge (about 20 short Haiku sessions, a few cents). Uses the explicit path or `CLAUDE_BIN`, else the newest VS Code extension binary, else `claude` on PATH, and aborts below 2.1.325 | Not run by default |
| `bash documentation/workflow/test-enforcement.sh --live` | Real Claude Code sessions obey the settings and the hook (about 28 short Haiku sessions, a few cents) | Not run by default |

## The skill validator's limits
It uses a small built-in frontmatter parser instead of a YAML library, so it works with no installs. The parser **fails closed**: lists, block scalars, nested maps deeper than one level, and plain values containing `: ` or ` #` are reported as errors. Quote the value, or extend the parser deliberately.

Adding a vendored skill that may exceed the size limits needs two things: its SHA-256 in `VENDORED` in `check_skills.py`, and your approval. Editing it later voids the exemption.

## Task tracking and approvals
See [task-tracking.md](task-tracking.md), [approval-gates.md](approval-gates.md) and [handover-format.md](handover-format.md).
