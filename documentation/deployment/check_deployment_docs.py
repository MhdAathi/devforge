"""Offline checks of the deployment restrictions and the GitHub and Vercel documents.
Standard library only: python3 -I documentation/deployment/check_deployment_docs.py   (exit 1 on any failure)
It reads files and, if the Vercel CLI is installed, runs ONLY `vercel ... --help`, in a throwaway home folder and,
on macOS, inside a sandbox that denies all network access. It never logs in, links, builds, deploys or pushes.
It cannot test GitHub or Vercel behaviour."""
import hashlib, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

R = Path(__file__).resolve().parents[2]
D = R / "documentation/deployment"
read = lambda p: Path(p).read_text()
fails, passes, skipped = [], [], []
def check(name, ok, detail=""):
    (passes if ok else fails).append(name + (f": {detail}" if detail and not ok else ""))

agents = {}
for f in sorted((R / ".claude/agents").glob("*.md")):
    t = read(f); fm = t.split("---")[1]
    agents[f.stem] = dict(text=t, tools=re.search(r"^tools: (.+)$", fm, re.M).group(1),
                          skills=re.findall(r"^  - (.+)$", fm.split("skills:")[1], re.M) if "skills:" in fm else [])
skill = read(R / ".claude/skills/deployment/SKILL.md")
claude = read(R / "CLAUDE.md")
docs = {f.name: read(f) for f in D.glob("*.md")}
all_docs = "\n".join(docs.values())

# A. Restrictions
check("A1 /deployment is user-invoked only", "disable-model-invocation: true" in skill)
check("A2 /deployment skill file unchanged", hashlib.sha256(skill.encode()).hexdigest() == "50daf7b9e8f99ef28750ad3ebc52d214d56e83913b46e67fdc2a6573138aa12c")
check("A3 no agent preloads deployment or has the Skill tool", all("deployment" not in a["skills"] and not re.search(r"\bSkill\b", a["tools"]) for a in agents.values()))
bash_agents = {n for n, a in agents.items() if re.search(r"\bBash\b", a["tools"])}
check("A4 exactly four agents have Bash", bash_agents == {"frontend-developer", "backend-developer", "qa-engineer", "code-reviewer"}, str(bash_agents))
for n in sorted(bash_agents):
    t = agents[n]["text"]
    check(f"A5 {n} is told never to push, commit, merge or deploy", re.search(r"Never run `git push`.*`vercel`.*deploys", t) is not None)
for n in ("project-manager", "ui-ux-designer", "seo-specialist"):
    check(f"A6 {n} has no shell", n in agents and "Bash" not in agents[n]["tools"])
bad = [n for n, a in agents.items() for line in a["text"].splitlines() if re.search(r"vercel (deploy|--prod|promote)|git push origin|gh pr merge", line) and "never" not in line.lower()]
check("A7 no agent file tells anyone to deploy or push", not bad, str(bad))
for phrase in ("`/deployment` is the only way to deploy", "Production needs its own explicit confirmation", "Never deploy automatically", "disable-model-invocation: true"):
    check(f"A8 CLAUDE.md keeps: {phrase}", phrase in claude)
check("A9 CLAUDE.md names G2 and the workflow document", "G2, scope changes" in claude and "documentation/agent-workflow.md" in claude)
wf = list((R / ".github").rglob("*")) if (R / ".github").exists() else []
check("A10 DevForge has no .github workflows", not wf)
check("A11 no vercel.json, .vercel or deploy config in the repo or templates", not [p for p in list(R.rglob("vercel.json")) + list(R.rglob(".vercel")) if "node_modules" not in p.parts])
settings = [p for p in (R / ".claude").glob("settings*.json")]
bad_settings = []
for p in settings:
    cfg = json.loads(read(p))
    cmds = [h.get("command", "") for ev in cfg.get("hooks", {}).values() for m in ev for h in m.get("hooks", [])]
    allow = cfg.get("permissions", {}).get("allow", [])
    if any(not (c.endswith("protect-records.sh") or c.endswith("plan-pdf.py")) for c in cmds) or any(re.search(r"vercel|git push|npm publish|\bdeploy\b", r) for r in allow):
        bad_settings.append(p.name)
check("A12 settings run only the record-protection and PDF hooks and never allow deploy, push or publish commands", not bad_settings, str(bad_settings))
ci = read(D / "templates/ci.yml")
ci_code = "\n".join(l for l in ci.splitlines() if not l.lstrip().startswith("#"))  # comments may explain the rules
check("A13 CI template never deploys or reads secrets", not re.search(r"vercel|deploy|secrets\.|pull_request_target|workflow_dispatch|environment:|id-token", ci_code, re.I))
check("A14 CI template is read-only and pins actions to commit SHAs", "contents: read" in ci and all(re.search(r"@[0-9a-f]{40}\b", l) for l in ci.splitlines() if "uses:" in l))
check("A15 CI template installs without scripts", "npm ci --ignore-scripts" in ci)
for t in ("corporate-website", "web-application"):
    g = read(R / f"templates/{t}/.gitignore")
    check(f"A16 {t} .gitignore covers .vercel and .env*", re.search(r"^\.vercel$", g, re.M) and ".env*" in g and "!.env.example" in g)
    check(f"A17 {t} has no CI or deploy files", not (R / f"templates/{t}/.github").exists())
check("A18 DevForge .gitignore keeps client projects out", re.search(r"^/projects/\*$", read(R / ".gitignore"), re.M) is not None)
secretish = re.search(r"(sk_live_|BEGIN [A-Z ]*PRIVATE KEY|vercel_[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|eyJ[A-Za-z0-9_-]{20,})", all_docs + ci + read(R / ".claude/settings.json"))
check("A19 no secret-like strings in the deployment documents", not secretish)

# B. Documents agree with the rules and cover the brief
gates = read(R / "documentation/workflow/approval-gates.md")
for g in ("G1", "G2", "G3", "G4", "G5"):
    check(f"B1 {g} defined in approval-gates.md and used in gates-and-safety.md", f"**{g}" in gates and f"**{g}" in docs["gates-and-safety.md"])
check("B2 only the user approves, agents never record", "Nothing is recorded by an agent" in gates and re.search(r"No agent records", docs["gates-and-safety.md"]) is not None)
check("B3 G5 is separate from G4 and from the word production", "separately" in docs["gates-and-safety.md"].lower() and "is not G5" in docs["gates-and-safety.md"])
for topic, needle in {"repository setup": "repository setup", "branch naming": "branch names", "commit conventions": "conventional commits", "feature branches": "feature branches",
                      "pull requests": "pull requests", "code review before merge": "review before merging", "protected main": "protect `main`", "secrets": "handling secrets"}.items():
    check(f"B4 GitHub workflow covers {topic}", needle in docs["github-workflow.md"].lower())
for topic, needle in {"connect": "connect a project to vercel", "preview": "preview deployments", "environment variables": "environment variables", "build checks": "build checks",
                      "production": "production deployment", "custom domains": "custom domains", "verification": "verify a deployment", "rollback": "rollback"}.items():
    check(f"B5 Vercel workflow covers {topic}", needle in docs["vercel-workflow.md"].lower())
check("B6 rollback document covers app, data, secret, DNS and recording", all(k in docs["rollback-and-recovery.md"] for k in ("Instant Rollback", "forward-fix", "A secret leaked", "DNS", "After any incident")))
check("B7 the staged-production setting is explained and checked at readiness", "Auto-assign Custom Production Domains" in docs["vercel-workflow.md"] and "staged production is on" in gates.lower())
check("B8 secrets rules: no env pull/run, no tokens in CI", "vercel env pull" in docs["vercel-workflow.md"] and "vercel env run" in docs["vercel-workflow.md"] and "Vercel token" in docs["gates-and-safety.md"])
check("B9 the skill also forbids env pull", "vercel env pull" in skill)
check("B10 branch protection limit is stated", "Upgrade to GitHub Pro" in docs["github-workflow.md"])
check("B11 Node 22 matches the go-live checklist", "Node.js 22" in docs["vercel-workflow.md"] and "Node 22" in read(R / ".claude/skills/deployment/references/go-live-checklist.md"))
check("B12 verification of a staged build uses the QA starter specs", "starter-tests" in docs["vercel-workflow.md"])
perm = json.loads(read(R / ".claude/settings.json"))["permissions"]
check("B13 settings.json is valid JSON and bypass mode is disabled", perm.get("disableBypassPermissionsMode") == "disable" and not (R / ".claude/settings.local.json").exists())
check("B14 settings ask before push, gh, vercel; deny env pull and force pushes", all(any(r.startswith(x) for r in perm["ask"]) for x in ("Bash(git push", "Bash(gh", "Bash(vercel")) and any("env pull" in r for r in perm["deny"]) and any("--force" in r for r in perm["deny"]))
wfdoc = read(R / "documentation/agent-workflow.md")
check("B15 workflow stage 11 and the gates document point to the deployment documents", "deployment/README.md" in wfdoc and "deployment/gates-and-safety.md" in gates)
for name, text in docs.items():
    for link in re.findall(r"\]\(([^)#\s]+)\)", text):
        if not link.startswith("http"):
            check(f"B16 link {name} -> {link}", (D / link).resolve().exists())

# C. Vercel CLI names used in the documents exist (offline --help only)
vercel = shutil.which("vercel")
_home = tempfile.TemporaryDirectory()
_sandbox = ["sandbox-exec", "-p", "(version 1)(allow default)(deny network*)"] if sys.platform == "darwin" and shutil.which("sandbox-exec") else []
_cache = {}
def helptext(*args):
    env = {"PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": _home.name, "NO_UPDATE_NOTIFIER": "1", "VERCEL_TELEMETRY_DISABLED": "1", "DO_NOT_TRACK": "1"}
    key = args
    if key not in _cache:  # each CLI start is slow, so ask once per command
        try:
            r = subprocess.run([*_sandbox, vercel, *args, "--help"], capture_output=True, text=True, timeout=45, env=env)
            _cache[key] = r.stdout + r.stderr  # this CLI prints --help to stderr and exits 2
        except subprocess.TimeoutExpired:
            _cache[key] = ""  # the checks below then fail with a clear name instead of hanging
    return _cache[key]
if vercel:
    check("C0 the CLI help printed usage (run with network denied)" if _sandbox else "C0 the CLI help printed usage", "vercel deploy [project-path]" in helptext("deploy"))
    top = helptext()
    for cmd in sorted(set(re.findall(r"`vercel (inspect|logs|env|domains|promote|rollback|deploy|link)\b", all_docs))):
        check(f"C1 vercel {cmd} exists in the installed CLI", re.search(rf"\b{cmd}\b", top) is not None)
    dep = helptext("deploy")
    for flag in ("--prod", "--skip-domain", "--prebuilt"):
        check(f"C2 vercel deploy offers {flag}", flag in dep)
    check("C3 vercel env has add and list", all(w in helptext("env") for w in ("add", "list")))
    check("C4 vercel domains has add, inspect and verify", all(w in helptext("domains") for w in ("add", "inspect", "verify")))
else:
    skipped.append("C (Vercel CLI not installed)")

print(f"PASS {len(passes)}   FAIL {len(fails)}   SKIPPED {len(skipped)}")
for f in fails: print("  FAIL", f)
for s in skipped: print("  SKIPPED", s)
sys.exit(1 if fails else 0)
