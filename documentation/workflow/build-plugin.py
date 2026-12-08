#!/usr/bin/env python3
"""Build plugins/devforge/ from the DevForge sources. Standard library only, Python 3.9+.

    python3 -I documentation/workflow/build-plugin.py           regenerate the plugin
    python3 -I documentation/workflow/build-plugin.py --check   exit 1 if the plugin differs from its sources

Single source of truth: the agents, skills, rules, hook, workflow documents and templates stay where they are.
The plugin folder holds generated copies plus a few hand-written files (kept, never overwritten):
.claude-plugin/plugin.json, hooks/hooks.json, skills/start/SKILL.md, README.md.

Why the copies are rewritten: a plugin runs in the user's CLIENT folder, where `documentation/...` and
`templates/...` do not exist. In agent and skill bodies Claude Code substitutes ${CLAUDE_PLUGIN_ROOT}, so those
paths are rewritten to it. See documentation/workflow/plugin.md.
"""
import filecmp
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGIN = ROOT / "plugins" / "devforge"
HAND_WRITTEN = {".claude-plugin/plugin.json", "hooks/hooks.json", "skills/start/SKILL.md", "README.md"}
GENERATED_DIRS = ["agents", "rules", "workflow", "documentation", "templates", "hooks", "skills"]
SKIP_NAMES = {"__pycache__", "node_modules", ".next", ".DS_Store", "evals"}
REWRITE = re.compile(r"(?<![\w./}-])(documentation|templates)/")
# documentation shipped with the plugin (everything else, such as audits and pilots, stays in DevForge)
DOC_FILES = ["agent-workflow.md"]
DOC_TREES = ["workflow", "qa", "deployment"]
DOC_SKIP = {"check_workflow.py", "check_qa_docs.py", "check_deployment_docs.py", "check_skills.py", "test_check_skills.py",
            "build-plugin.py", "claude_binary.py", "test_claude_binary.py", "plugin.md", "test-plugin-live.py", "test-enforcement.sh", "test-enforcement-live.py", "README.md"}
RULES_FOR = {  # rule files each agent must read first (CLAUDE.md and .claude/rules cannot ship in a plugin)
    "project-manager": ["security-rules"], "ui-ux-designer": ["design-standards", "security-rules"],
    "frontend-developer": ["coding-standards", "design-standards", "security-rules"],
    "backend-developer": ["coding-standards", "security-rules"],
    "qa-engineer": ["coding-standards", "design-standards", "security-rules"],
    "code-reviewer": ["coding-standards", "design-standards", "security-rules"],
    "seo-specialist": ["coding-standards", "security-rules"],
}
PLUGIN_NOTE = """
## Plugin mode
You run inside the user's client project: the open folder is the project root and client documents are in `./docs/`. Where a document says `projects/<client>/`, read it as the open folder.
Documents shipped with this plugin are under `${{CLAUDE_PLUGIN_ROOT}}`. A path written `documentation/...`, `templates/...` or `.claude/skills/...` inside any document means `${{CLAUDE_PLUGIN_ROOT}}/documentation/...`, `${{CLAUDE_PLUGIN_ROOT}}/templates/...` or `${{CLAUDE_PLUGIN_ROOT}}/skills/...`.
Before you start, read the DevForge rules for your work: {rules}. Never write in the plugin folder.
"""
WORKFLOW_NOTE = """> **Plugin mode.** This is DevForge's root `CLAUDE.md`, shipped as a document because a plugin cannot load a `CLAUDE.md`.
> The open folder is the client project: read `projects/<client>/` as the open folder, `.claude/agents` and `.claude/rules` as the plugin's `agents/` and `rules/`.
> `documentation/...` and `templates/...` live under `${CLAUDE_PLUGIN_ROOT}`. Work happens in the open folder, never in the plugin folder.

"""


def localize(text):
    """Plugin mode: the open folder IS the client project, and shipped documents are read-only."""
    text = text.replace("` and `documentation/`.", "`.")                      # project-manager must not write to shipped docs
    text = text.replace("The project folder `projects/<client>/`.", "The project folder (the open folder).")
    text = re.sub(r"projects/<(?:client|project)>/docs/", "docs/", text)
    return text


SKILLS_PATH = re.compile(r"(?<![\w./}-])\.claude/skills/")


def rewrite(text):
    text = REWRITE.sub(r"${CLAUDE_PLUGIN_ROOT}/\1/", localize(text))
    return SKILLS_PATH.sub(r"${CLAUDE_PLUGIN_ROOT}/skills/", text)   # skills live at the plugin root, not in .claude/


def copy_tree(src, dst, only_suffix=None, rewrite_md=False, skip=()):
    for p in sorted(src.rglob("*")):
        rel = p.relative_to(src)
        if p.is_dir() or set(rel.parts) & SKIP_NAMES or p.name in skip:
            continue
        if only_suffix and p.suffix not in only_suffix:
            continue
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        if rewrite_md and p.name == "SKILL.md":   # only bodies Claude Code substitutes; references and assets keep DevForge paths (agents map them)
            out.write_text(rewrite(p.read_text(encoding="utf-8")), encoding="utf-8")
        else:
            shutil.copy2(p, out)


def build(dest):
    # agents: rewritten paths + plugin-mode note
    for f in sorted((ROOT / ".claude/agents").glob("*.md")):
        text = rewrite(f.read_text(encoding="utf-8")).rstrip("\n") + "\n"
        # plugin agents are namespaced, so the project manager's Agent(...) allowlist must name them that way
        text = re.sub(r"^(tools: .*?)Agent\(([^)]*)\)",
                      lambda m: m.group(1) + "Agent(" + ", ".join("devforge:" + a.strip() for a in m.group(2).split(",")) + ")",
                      text, count=1, flags=re.M)
        rules = ", ".join(f"`${{CLAUDE_PLUGIN_ROOT}}/rules/{r}.md`" for r in RULES_FOR[f.stem])
        (dest / "agents").mkdir(parents=True, exist_ok=True)
        (dest / "agents" / f.name).write_text(text + PLUGIN_NOTE.format(rules=rules), encoding="utf-8")
    # skills (the hand-written start skill is added separately); evals stay in DevForge
    copy_tree(ROOT / ".claude/skills", dest / "skills", rewrite_md=True)
    # rules and workflow
    copy_tree(ROOT / ".claude/rules", dest / "rules")
    (dest / "workflow").mkdir(parents=True, exist_ok=True)
    (dest / "workflow/devforge-workflow.md").write_text(
        WORKFLOW_NOTE + rewrite((ROOT / "CLAUDE.md").read_text(encoding="utf-8")), encoding="utf-8")
    cfg = json.loads((ROOT / ".claude/settings.json").read_text())
    perm = cfg["permissions"]
    perm["allow"] = [r for r in perm["allow"] if "documentation/" not in r]  # those checkers exist only in DevForge
    (dest / "workflow/settings.permissions.json").write_text(json.dumps({"permissions": perm}, indent=2) + "\n")
    # hook
    (dest / "hooks").mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / ".claude/hooks/protect-records.sh", dest / "hooks/protect-records.sh")
    shutil.copy2(ROOT / ".claude/hooks/plan-pdf.py", dest / "hooks/plan-pdf.py")
    # documents the agents and skills point to
    for name in DOC_FILES:
        out = dest / "documentation" / name
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / "documentation" / name, out)
    for tree in DOC_TREES:
        copy_tree(ROOT / "documentation" / tree, dest / "documentation" / tree, skip=DOC_SKIP)
    # starter templates (the agents copy docs/plan files from them)
    copy_tree(ROOT / "templates", dest / "templates")


def generated_files(base):
    out = set()
    for d in GENERATED_DIRS:
        for p in (base / d).rglob("*") if (base / d).exists() else []:
            rel = p.relative_to(base).as_posix()
            if p.is_file() and rel not in HAND_WRITTEN and not (set(p.parts) & SKIP_NAMES):
                out.add(rel)
    return out


def main(argv):
    check = "--check" in argv
    tmp = Path(tempfile.mkdtemp())
    try:
        build(tmp)
        want, have = generated_files(tmp), generated_files(PLUGIN)
        stale = sorted(have - want)
        changed = sorted(r for r in want & have if not filecmp.cmp(tmp / r, PLUGIN / r, shallow=False))
        missing = sorted(want - have)
        if check:
            for label, items in (("missing", missing), ("stale", stale), ("differs", changed)):
                for r in items:
                    print(f"FAIL plugin file {label}: {r}")
            if not (missing or stale or changed):
                print(f"OK plugin is up to date ({len(want)} generated files)")
            return 1 if (missing or stale or changed) else 0
        for r in stale:
            (PLUGIN / r).unlink()
        for r in missing + changed:
            (PLUGIN / r).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(tmp / r, PLUGIN / r)
        print(f"built {len(want)} generated files in {PLUGIN.relative_to(ROOT)} "
              f"(new {len(missing)}, updated {len(changed)}, removed {len(stale)})")
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
