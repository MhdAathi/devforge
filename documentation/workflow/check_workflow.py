"""Consistency check for the agent workflow: agents, skills, rules, ownership map, gates, templates.
Standard library only. Run from anywhere: python3 -I documentation/workflow/check_workflow.py
The skill size check lives elsewhere; this one checks the workflow documents against the agent files,
CLAUDE.md, the two templates and the deployment skill. Exit code 1 means a failure."""
import re, sys, hashlib, fnmatch
from pathlib import Path
R = Path(__file__).resolve().parents[2]  # DevForge root
fails, passes = [], []
def check(name, ok, detail=""):
    (passes if ok else fails).append(name + (f": {detail}" if detail and not ok else ""))

doc = (R/"documentation/agent-workflow.md").read_text()
agents = {}
for f in sorted((R/".claude/agents").glob("*.md")):
    t = f.read_text(); fm = t.split("---")[1]
    name = re.search(r"^name: (.+)$", fm, re.M).group(1)
    model = re.search(r"^model: (.+)$", fm, re.M).group(1)
    skills = re.findall(r"^  - (.+)$", fm.split("skills:")[1], re.M) if "skills:" in fm else []
    tools = re.search(r"^tools: (.+)$", fm, re.M).group(1)
    agents[name] = dict(model=model, skills=skills, tools=tools, text=t)
skills_on_disk = {p.name for p in (R/".claude/skills").iterdir() if p.is_dir()}

# A. cards table matches agent files (model and skills)
cards = {}
for m in re.finditer(r"^\| \*\*([a-z-]+)\*\* \((\w+)\) \|(.*)$", doc, re.M):
    cols = [c.strip() for c in m.group(3).split("|")]
    cards[m.group(1)] = (m.group(2), cols)
check("A1 every agent has a card, no extra cards", set(cards) == set(agents), f"{set(agents)^set(cards)}")
for a, d in agents.items():
    if a in cards:
        check(f"A2 {a} model matches", cards[a][0] == d["model"], f"card={cards[a][0]} file={d['model']}")
        card_skills = re.sub(r"\(.*?\)", "", cards[a][1][3]); got = {s for s in skills_on_disk if s in card_skills}
        check(f"A3 {a} skills match frontmatter", got == set(d["skills"]), f"card={got} file={set(d['skills'])}")
# B. every skill named in doc exists
named = set(re.findall(r"\b(client-discovery|website-planning|ui-ux-design|nextjs-development|backend-development|responsive-testing|seo-optimization|deployment|copywriting)\b", doc))
check("B skills named in the workflow all exist", named <= skills_on_disk, f"{named - skills_on_disk}")
# C. stage table vs CLAUDE.md
cm = (R/"CLAUDE.md").read_text()
claude_stages = {int(n): s.strip() for n, s in re.findall(r"^\| (\d+) \| ([^|]+) \|", cm, re.M)}
doc_stages = {int(n) for n in re.findall(r"^\| (\d+)[a-z]? \|", doc, re.M)}  # 7a to 7d count as stage 7
check("C1 doc covers CLAUDE.md stages 1-11", set(claude_stages) <= doc_stages and len(claude_stages) == 11, f"{set(claude_stages)-doc_stages}")
check("C2 gates at 6 and 10 in both", "Human approval" in claude_stages[6] and "Final approval" in claude_stages[10] and "Gate G1" in doc and "Gate G3" in doc)
# D. ownership map resolves every template file to exactly one owner
block = re.search(r"```ownership\n(.*?)```", doc, re.S).group(1)
rules = []
for line in block.strip().splitlines():
    owner, pats = line.split(":", 1)
    for p in [x.strip() for x in pats.split(",")]:
        if p and not p.startswith("("): rules.append((p, owner.strip()))
valid_owners = set(agents) | {"shared", "main-session"}
check("D1 ownership owners are real agents", {o for _, o in rules} <= valid_owners, f"{ {o for _, o in rules} - valid_owners }")
def rx(p):
    out = ""; i = 0
    while i < len(p):
        if p.startswith("**/", i): out += "(?:.*/)?"; i += 3
        elif p.startswith("**", i): out += ".*"; i += 2
        elif p[i] == "*": out += "[^/]*"; i += 1
        else: out += re.escape(p[i]); i += 1
    return re.compile("^" + out + "$")
def rank(p):
    last = p.split("/")[-1]; prefix = re.split(r"[*]", p)[0]
    return (0 if "*" in last else 1, len(prefix))
def owner_of(path):
    hits = [(rank(p), p, o) for p, o in rules if rx(p).match(path)]
    if not hits: return None, []
    hits.sort(reverse=True); top = [h for h in hits if h[0] == hits[0][0]]
    return (top[0][2] if len({h[2] for h in top}) == 1 else "AMBIGUOUS"), hits
unowned, ambiguous, counts = [], [], {}
for t in ("corporate-website", "web-application"):
    base = R/"templates"/t
    for f in base.rglob("*"):
        if not f.is_file() or f.name == ".DS_Store" or "node_modules" in f.parts: continue
        rel = f.relative_to(base).as_posix()
        o, _ = owner_of(rel); counts[o] = counts.get(o, 0) + 1
        if o is None: unowned.append(f"{t}/{rel}")
        elif o == "AMBIGUOUS": ambiguous.append(f"{t}/{rel}")
check("D2 every template file has an owner", not unowned, f"{len(unowned)} unowned e.g. {unowned[:4]}")
check("D3 no template file has two equal owners", not ambiguous, f"{ambiguous[:4]}")
# E. agent files agree with the map and the rules
fe, be, seo, qa, pm = (agents[a]["text"] for a in ("frontend-developer","backend-developer","seo-specialist","qa-engineer","project-manager"))
check("E1 frontend file excludes Server Action files", "actions.ts" in fe)
check("E2 backend file claims Server Action files", "actions.ts" in be)
check("E3 seo file owns json-ld helper", "json-ld" in seo)
check("E4 qa tests the 4 required widths (design rules and responsive-testing skill)", "1536" in qa)
check("E5 PM file gates scope changes", re.search(r"scope change", pm, re.I) is not None and "G2" in pm)
check("E6 PM file points to the workflow doc", "agent-workflow.md" in pm)
check("E7 every ownership claim line points at the map", all("agent-workflow.md" in agents[a]["text"] for a in ("frontend-developer","backend-developer","seo-specialist")))
# F. gates, templates, deployment
for t in ("corporate-website", "web-application"):
    tt = (R/"templates"/t/"docs/plan/tasks.md").read_text()
    check(f"F1 {t} tasks.md has 11 stages", len(re.findall(r"^\| (?:[1-9]|10|11) \|", tt, re.M)) == 11)
    check(f"F2 {t} tasks.md has task table and change log, and no gate record", all(h in tt for h in ("Change log", "| ID |")) and "Gate record" not in tt, "")
    ap = (R/"templates"/t/"docs/plan/approvals.md").read_text()
    check(f"F2b {t} approvals.md has the gate record and says only the main session writes it", "Gate record" in ap and "Written only by the main session" in ap, "")
dep = (R/".claude/skills/deployment/SKILL.md").read_text()
check("F3 /deployment still user-only", "disable-model-invocation: true" in dep)
check("F4 deployment skill file unchanged", hashlib.sha256(dep.encode()).hexdigest() == "50daf7b9e8f99ef28750ad3ebc52d214d56e83913b46e67fdc2a6573138aa12c")  # update this hash only when /deployment is changed on purpose
check("F5 no agent preloads deployment, copywriting or runs deploy commands", not any(("deployment" in d["skills"] or "copywriting" in d["skills"]) for d in agents.values()) and not any(re.search(r"vercel (deploy|--prod)|git push", line) and "never" not in line.lower() for d in agents.values() for line in d["text"].splitlines()))
check("F6 no agent has the Skill tool or web tools", not any(re.search(r"\b(Skill|WebFetch|WebSearch)\b", d["tools"]) for d in agents.values()))
check("F7 approval record rule is explicit (agents never record)", "Nothing is recorded by an agent" in (R/"documentation/workflow/approval-gates.md").read_text())
# G. links resolve
for f in [R/"documentation/agent-workflow.md", *(R/"documentation/workflow").glob("*.md")]:
    for link in re.findall(r"\]\(([^)#]+)\)", f.read_text()):
        if link.startswith("http"): continue
        check(f"G link {f.name} -> {link}", (f.parent/link).resolve().exists())

# H. each stage's output is writable by the agent the workflow assigns to it
stage_outputs = [
 ("project-manager","docs/plan/brief.md"),("project-manager","docs/plan/requirements.md"),("project-manager","docs/plan/sitemap.md"),("project-manager","docs/plan/tasks.md"),
 ("project-manager","docs/plan/research.md"),("project-manager","docs/plan/architecture.md"),("project-manager","docs/plan/copy.md"),  # main session writes these three under the PM's folder
 ("ui-ux-designer","docs/design/design-system.md"),("ui-ux-designer","docs/design/wireframes/home.md"),("ui-ux-designer","docs/design/accessibility.md"),
 ("backend-developer","docs/api/contracts.md"),("backend-developer","supabase/migrations/001.sql"),("backend-developer","src/app/contact/actions.ts"),("backend-developer","src/server/auth.ts"),("backend-developer",".env.example"),
 ("frontend-developer","src/app/page.tsx"),("frontend-developer","src/components/ui/button.tsx"),("frontend-developer","src/content/services.ts"),("frontend-developer","src/app/globals.css"),
 ("qa-engineer","tests/e2e/home.spec.ts"),("qa-engineer","playwright.config.ts"),("qa-engineer","docs/qa/report.md"),("qa-engineer","docs/qa/bugs.md"),
 ("seo-specialist","docs/seo/audit.md"),("seo-specialist","src/app/sitemap.ts"),("seo-specialist","src/app/robots.ts"),("seo-specialist","src/lib/json-ld.ts"),
]
for agent, path in stage_outputs:
    o,_ = owner_of(path)
    check(f"H {agent} may write {path}", o == agent, f"map says {o}")
check("H code-reviewer owns nothing", all(o != "code-reviewer" for _, o in rules))
# H. enforcement files (H-1, H-2)
import json as _json, os as _os
st = R/".claude/settings.json"
check("H1 .claude/settings.json exists and is valid JSON", st.is_file() and bool(_json.loads(st.read_text())))
if st.is_file():
    perm = _json.loads(st.read_text())["permissions"]
    allow, ask, deny = perm.get("allow", []), perm.get("ask", []), perm.get("deny", [])
    check("H2 settings deny sudo, npm publish, global installs and force pushes", all(any(x in r for r in deny) for x in ("sudo", "npm publish", "install -g", "--force")))
    check("H2b settings deny reading and editing every common .env variant", all(f"{t}(**/{e})" in deny for t in ("Read", "Edit") for e in (".env", ".env.local", ".env.development", ".env.test", ".env.production", ".env.staging")))
    check("H3 settings ask before push, commit, rm, gh and vercel", all(any(r.startswith(x) for r in ask) for x in ("Bash(git push", "Bash(git commit", "Bash(rm", "Bash(gh", "Bash(vercel")))
    check("H4 settings ask on every write to approvals.md", any("approvals.md" in r and r.startswith("Edit(") for r in ask))
    check("H5 settings never allow push, deploy, publish or approvals.md", not any(x in r for r in allow for x in ("git push", "vercel", "publish", "approvals.md", "sudo")))
    check("H6 bypass permission mode is disabled", perm.get("disableBypassPermissionsMode") == "disable")
hook = R/".claude/hooks/protect-records.sh"
check("H7 protect-records hook exists and is executable", hook.is_file() and _os.access(hook, _os.X_OK))
check("H8 settings register the hook for Write, Edit and Bash", st.is_file() and "protect-records.sh" in st.read_text() and "Bash" in st.read_text())
check("H9 permissions-and-enforcement.md exists and states the limits", (R/"documentation/workflow/permissions-and-enforcement.md").is_file() and "not a security boundary" in (R/"documentation/workflow/permissions-and-enforcement.md").read_text().lower())

# L. frontend library catalogue (UI/UX and frontend enhancement)
CATP = R/".claude/skills/ui-ux-design/references/library-catalogue.md"
MOTP = R/".claude/skills/responsive-testing/references/motion-and-performance.md"
check("L1 library catalogue and motion/performance reference exist", CATP.is_file() and MOTP.is_file())
cat = CATP.read_text() if CATP.is_file() else ""
for a, ref in (("ui-ux-designer", "library-catalogue.md"), ("frontend-developer", "library-catalogue.md"), ("qa-engineer", "motion-and-performance.md")):
    check(f"L2 {a} references {ref}", ref in agents[a]["text"])
LIBS = ["shadcn", "Base UI", "Radix", "React Aria", "Magic UI", "React Bits", "Aceternity", "21st.dev", "Mantine", "Chakra", "Park UI",
        "Motion", "GSAP", "Lenis", "Embla", "Swiper", "Three.js", "React Three Fiber", "Rive", "dotLottie", "Theatre.js", "Spline",
        "Lucide", "Tabler", "Iconify", "Sonner", "Zod", "React Hook Form", "Zustand", "TanStack Query", "TanStack Table", "Recharts",
        "Google Fonts", "Fontsource", "Haikei", "Playwright", "axe", "Lighthouse", "Vitest", "React Testing Library"]
missing = [l for l in LIBS if l not in cat]
check("L3 catalogue covers every evaluated library", not missing, str(missing))
check("L4 catalogue keeps tiers, an Avoid list and the copy-in review checklist", all(x in cat for x in ("P1", "P2", "P3", "## Avoid", "Copy-in review checklist")))
TEMPLATE_DEPS = {"corporate-website": {"next", "react", "react-dom", "server-only", "zod"},
                 "web-application": {"@supabase/ssr", "@supabase/supabase-js", "next", "react", "react-dom", "server-only", "zod"}}
for t, want in TEMPLATE_DEPS.items():
    have = set(_j.loads((R/"templates"/t/"package.json").read_text())["dependencies"]) if "_j" in dir() else set(__import__("json").loads((R/"templates"/t/"package.json").read_text())["dependencies"])
    check(f"L5 {t} template gained no runtime dependency (catalogue libraries are per project)", have == want, str(sorted(have ^ want)))
check("L6 architecture template has a Libraries section", "## Libraries" in (R/".claude/skills/website-planning/assets/architecture-template.md").read_text())

# M. motion and interaction principles (19) in design standards, skills and agents
DSP = R/".claude/rules/design-standards.md"; MPP = R/".claude/skills/ui-ux-design/references/motion-principles.md"
ds = DSP.read_text(); mp = MPP.read_text() if MPP.is_file() else ""
PRINCIPLES = ["Exaggeration", "Origin", "Stagger", "Squash and stretch", "Rubber band", "Anticipation", "Slow in, slow out", "Follow through",
              "Arcs", "Timing", "Secondary action", "Doherty threshold", "Fitts's law", "Hick's law", "Interruptibility", "Von Restorff effect",
              "Solid drawing", "Frequency", "Peak-end rule"]
miss = [x for x in PRINCIPLES if x.lower() not in ds.lower()]
check("M1 design-standards documents all 19 motion and interaction principles", not miss, str(miss))
import re as _re
check("M2 design-standards numbers the principles 1 to 19", [int(n) for n in _re.findall(r"^(\d+)\. \*\*", ds, _re.M)] == list(range(1, 20)))
check("M3 motion-principles reference exists with timing, reduced motion and fallbacks", all(x in mp for x in ("## Timing and easing", "## Reduced motion", "## Static fallbacks", "Micro-interaction spec")))
for a, ref in (("ui-ux-designer", "motion-principles.md"), ("frontend-developer", "motion-principles.md"), ("qa-engineer", "motion-and-performance.md")):
    check(f"M4 {a} references {ref}", ref in agents[a]["text"])
mop = MOTP.read_text()
check("M5 QA reference covers smoothness, responsiveness, interruptibility, unnecessary motion and device projects", all(x in mop for x in ("## Smoothness", "## Input response", "## Interruptibility and keyboard", "## Unnecessary or distracting motion", "## Projects: desktop, tablet and mobile")))
check("M6 design-system template asks for motion principles, tokens and fallbacks", "Principles used" in (R/".claude/skills/ui-ux-design/assets/design-system-template.md").read_text())
check("M7 no rule keeps the old 150-300ms duration", "150–300ms" not in ds)

# N. professional standards coverage (discovery to maintenance) and T. token budgets
def _t(rel): return (R/rel).read_text() if (R/rel).is_file() else ""
SK = R/".claude/skills"
for ref, owner, skill in (("website-planning/references/website-types.md", "website-planning", "website-planning"),
                          ("backend-development/references/data-and-api-patterns.md", "backend-development", "backend-development"),
                          ("../../documentation/deployment/handover-and-maintenance.md", "deployment", "deployment")):
    check(f"N1 {ref} exists and its skill links it", (SK/ref).is_file() and ref.split("/")[-1] in _t(f".claude/skills/{skill}/SKILL.md") + _t(f".claude/skills/{skill}/references/go-live-checklist.md"))
wt = _t(".claude/skills/website-planning/references/website-types.md")
TYPES = ["Corporate", "Landing", "Portfolio", "E-commerce", "SaaS", "Full-stack", "dashboard", "Community", "Educational", "Booking", "Multilingual"]
check("N2 website-types covers every site type", all(x.lower() in wt.lower() for x in TYPES), str([x for x in TYPES if x.lower() not in wt.lower()]))
check("N3 CLAUDE.md points to website-types", "website-types.md" in _t("CLAUDE.md"))
qs = _t(".claude/skills/client-discovery/references/questionnaire.md").lower()
check("N4 discovery asks about languages, currencies, AI features, licences, exclusions and handover", all(x in qs for x in ("currencies", "ai features", "licences", "excluded", "handover")))
sr = _t(".claude/rules/security-rules.md")
check("N5 security rules cover AI features, MFA, password reset, retention and licences", all(x in sr for x in ("## AI features", "MFA", "Password reset", "retention", "licences")))
tc = _t("documentation/qa/testing-checklist.md")
check("N6 testing checklist covers Edge, zoom, network failure, throttling, placeholders, media and admin (B-10 to B-16)", all(f"B-{n}" in tc for n in range(10, 17)))
check("N7 backend pattern reference covers N+1, transactions, pagination, audit log, restore test and AI", all(x in _t(".claude/skills/backend-development/references/data-and-api-patterns.md") for x in ("N+1", "transaction", "paginates", "audit log", "restore", "AI features")))
check("N8 design standards cover media and forms data minimisation", "## Images, video and media" in _t(".claude/rules/design-standards.md") and "ask only for data you need" in _t(".claude/rules/design-standards.md"))
check("N9 SEO skill covers launch readiness (404, hreflang, local, Search Console)", all(x in _t(".claude/skills/seo-optimization/SKILL.md") for x in ("Launch readiness", "hreflang", "Search Console")))
# T. token budgets: guardrails against growth, not proof of savings (see documentation/workflow/token-efficiency.md)
ALWAYS_ON = len(_t("CLAUDE.md").encode()) + sum(len(p.read_bytes()) for p in (R/".claude/rules").glob("*.md"))
check("T1 always-on context (CLAUDE.md + rules) within 34 KB", ALWAYS_ON <= 34000, f"{ALWAYS_ON} bytes")
check("T2 every agent file within 6 KB", all(len(a["text"].encode()) <= 6000 for a in agents.values()), str({k: len(v["text"].encode()) for k, v in agents.items() if len(v["text"].encode()) > 6000}))
import re as _r2
check("T3 no agent preloads more than 2 skills", all(len(_r2.findall(r"^  - ", _r2.search(r"^skills:\n((?:  - .*\n)+)", a["text"], _r2.M).group(1), _r2.M)) <= 2 for a in agents.values() if _r2.search(r"^skills:\n", a["text"], _r2.M)))
check("T4 token-efficiency document exists and CLAUDE.md links it", (R/"documentation/workflow/token-efficiency.md").is_file() and "token-efficiency.md" in _t("CLAUDE.md"))

# P. plugin (plugins/devforge), generated from the sources above
import json as _j, subprocess as _sp
PL = R/"plugins/devforge"
chk = _sp.run([sys.executable, "-I", str(R/"documentation/workflow/build-plugin.py"), "--check"], capture_output=True, text=True)
check("P1 plugin is up to date with its sources (build-plugin.py --check)", chk.returncode == 0, chk.stdout.strip()[:200])
pj = _j.loads((PL/".claude-plugin/plugin.json").read_text())
check("P2 plugin manifest names devforge", pj.get("name") == "devforge")
pa = sorted(f.stem for f in (PL/"agents").glob("*.md"))
check("P3 plugin has the same 7 agents as DevForge", pa == sorted(agents), str(pa))
ps = sorted(d.name for d in (PL/"skills").iterdir() if d.is_dir())
check("P4 plugin has the 10 DevForge skills plus start", ps == sorted(skills_on_disk | {"start"}), str(ps))
hj = _j.loads((PL/"hooks/hooks.json").read_text())
hcmd = hj["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
check("P5 plugin registers protect-records.sh for Write, Edit and Bash, and it is executable", "protect-records.sh" in hcmd and "Bash" in hj["hooks"]["PreToolUse"][0]["matcher"] and _os.access(PL/"hooks/protect-records.sh", _os.X_OK))
check("P6 plugin hook is identical to the DevForge hook", (PL/"hooks/protect-records.sh").read_bytes() == (R/".claude/hooks/protect-records.sh").read_bytes())
ptext = {f.stem: f.read_text() for f in (PL/"agents").glob("*.md")}
check("P8 stage 1 PDF hook is registered in settings and the plugin, and the plugin copy is identical",
      "plan-pdf.py" in st.read_text() and "plan-pdf.py" in (PL/"hooks/hooks.json").read_text()
      and (PL/"hooks/plan-pdf.py").read_bytes() == (R/".claude/hooks/plan-pdf.py").read_bytes())
check("P7 no plugin agent uses frontmatter that plugins ignore (hooks, permissionMode, mcpServers)", not any(re.search(r"^(hooks|permissionMode|mcpServers):", t.split("---")[1], re.M) for t in ptext.values()))
check("P8 project-manager allowlist names the namespaced agents", "Agent(devforge:ui-ux-designer" in ptext["project-manager"] and "Agent(ui-ux-designer" not in ptext["project-manager"])
check("P9 no plugin agent may write into the plugin folder", not any("Write only to" in l and "CLAUDE_PLUGIN_ROOT" in l for t in ptext.values() for l in t.splitlines()))
check("P10 plugin keeps /deployment and /start user-triggered only", all("disable-model-invocation: true" in (PL/"skills"/n/"SKILL.md").read_text() for n in ("deployment", "start")))
check("P11 plugin keeps the pinned copywriting skill byte-identical", (PL/"skills/copywriting/SKILL.md").read_bytes() == (R/".claude/skills/copywriting/SKILL.md").read_bytes())
sk = _sp.run([sys.executable, "-I", str(R/"documentation/workflow/check_skills.py"), *[str(PL/"skills"/n) for n in ps]], capture_output=True, text=True)
check("P12 every plugin skill passes the skill validator", sk.returncode == 0, sk.stdout[-200:])
check("P13 marketplace lists the plugin", _j.loads((R/".claude-plugin/marketplace.json").read_text())["plugins"][0]["name"] == "devforge")
check("P14 plugin ships no settings.json (a plugin cannot enforce permission rules; start merges them)", not (PL/"settings.json").exists())

print(f"PASS {len(passes)}   FAIL {len(fails)}")
for x in fails: print("  FAIL", x)
print("owner counts:", counts)
sys.exit(1 if fails else 0)
