"""Consistency check for the QA and security framework in documentation/qa/.
Standard library only: python3 -I documentation/qa/check_qa_docs.py   (exit 1 on any failure)
Checks coverage of the required topics, shared vocabulary, checklist ids, links, starter specs,
agent wiring and honesty labels. It does not run tests."""
import re, sys
from pathlib import Path

R = Path(__file__).resolve().parents[2]
Q = R / "documentation/qa"
read = lambda p: p.read_text()
docs = {f.name: read(f) for f in Q.glob("*.md")}
specs = {f.name: read(f) for f in (Q / "starter-tests").glob("*.ts")}
all_docs = "\n".join(docs.values()).lower()
fails, passes = [], []
def check(name, ok, detail=""):
    (passes if ok else fails).append(name + (f": {detail}" if detail and not ok else ""))

# 1. every document the README promises exists
for name in ("test-strategy.md", "testing-checklist.md", "security-checklist.md", "bug-report-format.md", "qa-approval-checklist.md", "rules-checklist.md", "production-readiness-checklist.md", "acceptance-report-template.md"):
    check(f"1 document exists: {name}", name in docs)

# 2. required topics are all covered (A to F of the brief)
topics = {
 "unit testing": "unit", "integration testing": "integration", "end-to-end": "end-to-end", "responsive": "responsive",
 "api and form testing": "api and forms", "regression": "regression", "desktop/tablet/mobile": "tablet",
 "navigation": "navigation", "form submission": "valid submit", "loading/error/empty states": "empty state",
 "console errors": "console", "broken links": "broken links", "broken images": "broken images",
 "wcag": "wcag", "keyboard": "keyboard", "focus visibility": "focus is always visible", "form labels": "visible label",
 "accessible errors": "aria-describedby", "colour contrast": "contrast", "automated accessibility": "axe",
 "authentication": "authentication", "authorisation": "authorisation", "input validation": "input validation",
 "sql injection": "sql", "xss": "xss", "csrf": "csrf", "open redirect": "open redirect", "secrets": "secret",
 "environment variables": "environment", "security headers": "content-security-policy", "server action protection": "server action",
 "dependency checks": "npm audit", "recording bugs": "bug entry", "severity": "severity", "priority": "priority",
 "responsible agent": "owner", "retest": "retest", "regression checks": "regression test", "unresolved issues": "unresolved issues",
 "final qa approval checklist": "qa pass",
}
for label, needle in topics.items():
    check(f"2 covers {label}", needle in all_docs)

# 3. checklist item ids: unique, and every id cited anywhere exists
defined = {}
for fname in ("testing-checklist.md", "security-checklist.md"):
    for m in re.finditer(r"^- ((?:B|R|F|ST|A|G)-\d\d|SEC-[A-Z]\d+)\b", docs[fname], re.M):
        defined.setdefault(m.group(1), []).append(fname)
dups = [k for k, v in defined.items() if len(v) > 1]
check("3a checklist ids are unique", not dups, str(dups))
cited = set(re.findall(r"\b((?:B|R|F|ST|A|G)-\d\d|SEC-[A-Z]\d+)\b", "\n".join(docs.values()) + "\n".join(specs.values())))
ranges_ok = {c for c in cited if c in defined}
missing = sorted(c for c in cited if c not in defined and not re.match(r"SEC-[A-Z]\d+$", c) is None or (c not in defined and c[0] in "BRFAG"))
check("3b every cited id exists", not missing, str(missing))
check("3c at least 60 checklist items", len(defined) >= 60, str(len(defined)))

# 3d. the rules checklist covers every file in .claude/rules/ and the QA agent and skill require it
rc = docs.get("rules-checklist.md", "")
for rf in sorted((R / ".claude/rules").glob("*.md")):
    check(f"3d rules checklist covers {rf.name}", rf.name in rc)
check("3d qa-engineer and responsive-testing require the rules checklist", "rules-checklist.md" in read(R / ".claude/agents/qa-engineer.md") and "rules-checklist.md" in read(R / ".claude/skills/responsive-testing/SKILL.md"))

# 3e. production-readiness catalogue: unique ids, six columns, valid severity and owner, profile template and report template agree
cat = read(R / ".claude/skills/production-readiness/references/requirements.md")
rows = [ln.split("|")[1:-1] for ln in cat.splitlines() if re.match(r"\| PR-[A-Z]+-\d\d ", ln)]
ids = [r[0].strip() for r in rows]
check("3e catalogue ids are unique", len(ids) == len(set(ids)), str([i for i in ids if ids.count(i) > 1]))
check("3e catalogue has at least 30 requirements", len(ids) >= 30, str(len(ids)))
check("3e every catalogue row has six columns, a severity and an owner", all(len(r) == 6 and r[5].strip() in ("critical", "high", "medium", "low") and r[4].strip() for r in rows))
tpl = read(R / ".claude/skills/production-readiness/assets/production-profile-template.md")
check("3e profile template covers every catalogue area", all(f"PR-{a}-" in tpl for a in sorted({i.split("-")[1] for i in ids})))
ar = docs.get("acceptance-report-template.md", "")
check("3e acceptance report defines the six statuses", all(t in ar for t in ("Implemented", "Tested and passed", "Not tested", "Not applicable", "Client responsibility", "Requires external configuration")))
check("3e acceptance report has an executive summary, a technical appendix and the banned-claim rule", "Executive summary" in ar and "Technical appendix" in ar and "100% secure" in ar)
check("3e bug format defines informational", "| **informational**" in docs["bug-report-format.md"])
check("3e production checklist points at the catalogue and the evidence block", "requirements.md" in docs.get("production-readiness-checklist.md", "") and "Evidence block" in docs.get("production-readiness-checklist.md", ""))

# 4. security checklist covers each section of security-rules.md
rules = read(R / ".claude/rules/security-rules.md")
sections = {"Secrets and environment variables": "SEC-E", "Input validation": "SEC-V", "XSS": "SEC-X", "APIs and Server Actions": "SEC-P",
            "Authentication and authorisation": "SEC-A", "Database": "SEC-D", "Dependencies and supply chain": "SEC-S", "Privacy": "SEC-R"}
for heading, prefix in sections.items():
    check(f"4 rules section '{heading}' has {prefix} items", f"## {heading}" in rules and any(k.startswith(prefix) for k in defined))
check("4 CSRF/redirect and headers have items", any(k.startswith("SEC-C") for k in defined) and any(k.startswith("SEC-H") for k in defined))

# 5. one severity vocabulary everywhere
sev = ("critical", "high", "medium", "low")
bf = docs["bug-report-format.md"]
check("5a bug format defines the four severities", all(f"| **{s}**" in bf for s in sev))
check("5b bug format defines P0 to P3", all(f"**P{i}**" in bf for i in range(4)))
check("5c security checklist uses [c][h][m][l]", all(t in docs["security-checklist.md"] for t in ("[c]", "[h]", "[m]", "[l]")))
check("5d approval checklist blocks on critical, high and security medium", all(t in docs["qa-approval-checklist.md"].lower() for t in ("no open critical", "no open high", "medium or above")))
skill = read(R / ".claude/skills/responsive-testing/references/test-patterns.md")
m = re.search(r"BUG-\d+ · severity: (\w+)", skill)
check("5e the responsive-testing skill's bug example uses a defined severity", bool(m) and m.group(1) in sev, str(m and m.group(1)))
for state in ("open", "in-progress", "fixed", "verified", "closed"):
    check(f"5f lifecycle state '{state}' defined", f"`{state}`" in bf)

# 6. widths and browsers consistent with the rules and skill
ds = read(R / ".claude/rules/design-standards.md")
for w in ("375", "768", "1280", "1536"):
    check(f"6 width {w} in design rules and QA docs", w in ds and w in docs["testing-checklist.md"] and w in docs["test-strategy.md"])
check("6 starter specs name no other widths", not re.search(r"\b(414|1024|1440|1920)\b", "\n".join(specs.values())))

# 7. links resolve
for name, text in docs.items():
    for link in re.findall(r"\]\(([^)#\s]+)\)", text):
        if link.startswith("http"): continue
        check(f"7 link {name} -> {link}", (Q / link).resolve().exists())

# 8. starter specs: exist, are listed, avoid known anti-patterns, use only defined ids
readme = read(Q / "starter-tests/README.md")
for f in specs:
    check(f"8 starter {f} is listed in its README", f in readme)
check("8 no fixed waits in starter specs", "waitForTimeout" not in "\n".join(specs.values()))
check("8 no hard-coded credentials in starter specs", not re.search(r"(password|secret|token)\s*[:=]\s*['\"][^'\"]{6,}", "\n".join(specs.values()), re.I))
check("8 specs import only project-routes or Playwright", all(set(re.findall(r"from \"([^\"]+)\"", t)) <= {"@playwright/test", "./project-routes"} for t in specs.values()))
check("8 browser spec status is stated with its date and scope (executed, or not executed)", re.search(r"console-links-images.spec.ts.*(Executed \d{4}-\d{2}-\d{2}.*Chromium only|Not executed)", readme.replace("\n", " "), re.S) is not None)

# 9. agent and workflow wiring
qa = read(R / ".claude/agents/qa-engineer.md")
check("9a qa-engineer file: recommends, never approves", "never approve" in qa and "documentation/qa/" in qa)
check("9b qa-engineer file: widths include 1536", "1536" in qa)
check("9c qa-engineer cannot write approvals.md", "approvals.md" in qa and "Never write" in qa)
wf = read(R / "documentation/agent-workflow.md")
check("9d workflow stage 8 points to documentation/qa and the verification", "qa/README.md" in wf and "QA pass recorded by the main session" in wf)
check("9e approval gates readiness requires the verified QA pass", "QA pass recorded by the main session" in read(R / "documentation/workflow/approval-gates.md"))
check("9f project-manager does not accept QA on the agent's word", "QA as passed on the qa-engineer's word" in read(R / ".claude/agents/project-manager.md"))
check("9g tests/** is qa-owned in the ownership map", re.search(r"qa-engineer:.*tests/\*\*", wf) is not None)
check("9h QA pass is not recorded in the user's Gate record", "never written in the Gate record" in docs["qa-approval-checklist.md"])
for t in ("corporate-website", "web-application"):
    check(f"9i {t} tasks.md still has the stage 8 row", re.search(r"^\| 8 \|", read(R / f"templates/{t}/docs/plan/tasks.md"), re.M) is not None)

# 10. honesty: nothing claims browser or database results that were not produced
check("10a docs state browser checks need installed browsers", "not yet executed" in all_docs or "not executed" in all_docs)
check("10b security checklist marks database items as n/a until run", "n/a until run" in docs["security-checklist.md"])
check("10c approval checklist forbids 'should pass'", "should pass" in docs["qa-approval-checklist.md"].lower())

print(f"PASS {len(passes)}   FAIL {len(fails)}")
for f in fails: print("  FAIL", f)
sys.exit(1 if fails else 0)
