#!/usr/bin/env python3
"""Keep two readable PDFs in step with their Markdown sources:
  docs/plan/stage-1-brief-and-requirements.pdf  from brief.md + requirements.md
  docs/qa/acceptance-report.pdf                 from acceptance-report.md

Two ways to run it:
  - PostToolUse hook (Write|Edit): reads the hook JSON on stdin and rebuilds a PDF only when the edited file is one
    of the sources above.
  - By hand: python3 plan-pdf.py <path to docs/plan or docs/qa>   (a stage finished, or a manual refresh)

Needs pandoc and a Chromium-based browser (Chrome, Edge, Brave, Chromium, or the one Playwright installs).
It never fails the tool call: problems come back as a note to the agent. Limits: tables wider than a page
shrink to fit; there is no table of contents or page numbering.
"""
import glob, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

# folder name -> (source files in order, PDF name, title suffix)
JOBS = {
    "plan": (["brief.md", "requirements.md"], "stage-1-brief-and-requirements.pdf", "brief and requirements"),
    "qa": (["acceptance-report.md"], "acceptance-report.pdf", "production acceptance report"),
}
CSS = """<style>
body{font:11pt/1.5 -apple-system,"Segoe UI",Helvetica,Arial,sans-serif;max-width:none;margin:0;color:#111}
h1{font-size:22pt;margin:0 0 .4em}h2{font-size:15pt;margin-top:1.4em;border-bottom:1px solid #ccc;padding-bottom:.2em}
h3{font-size:12pt}table{border-collapse:collapse;width:100%;font-size:9.5pt;margin:.8em 0}
th,td{border:1px solid #bbb;padding:4px 7px;text-align:left;vertical-align:top}th{background:#f0f0f0}
code{background:#f3f3f3;padding:0 3px;font-size:90%}tr,li{break-inside:avoid}h1,h2,h3{break-after:avoid}
@page{size:A4;margin:18mm}
</style>"""
BROWSERS = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "~/Library/Caches/ms-playwright/chromium*/chrome-mac*/*.app/Contents/MacOS/*",
    "~/Library/Caches/ms-playwright/chromium_headless_shell*/chrome-headless-shell-mac*/chrome-headless-shell",
    "~/.cache/ms-playwright/chromium*/chrome-linux*/chrome",
    "~/.cache/ms-playwright/chromium_headless_shell*/chrome-headless-shell-linux*/chrome-headless-shell",
    "C:/Program Files/Google/Chrome/Application/chrome.exe",
    "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
]


def find_browser():
    for name in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge", "chrome"):
        if shutil.which(name):
            return shutil.which(name)
    for pattern in BROWSERS:
        hits = sorted(glob.glob(os.path.expanduser(pattern)))
        if hits and os.access(hits[-1], os.X_OK):
            return hits[-1]
    return None


def build(plan_dir: Path) -> str:
    if plan_dir.name not in JOBS:
        return f"No PDF job for {plan_dir.name}; use docs/plan or docs/qa."
    names, out_name, label = JOBS[plan_dir.name]
    sources = [plan_dir / s for s in names if (plan_dir / s).is_file()]
    if not sources:
        return f"No {' or '.join(names)} yet, so no PDF."
    if not shutil.which("pandoc"):
        return "PDF not updated: pandoc is missing (macOS: brew install pandoc)."
    browser = find_browser()
    if not browser:
        return "PDF not updated: no Chromium-based browser found (install Chrome, or run npx playwright install chromium)."
    with tempfile.TemporaryDirectory() as tmp:
        md, html, pdf = Path(tmp, "in.md"), Path(tmp, "in.html"), Path(tmp, "out.pdf")
        md.write_text("\n\n<div style=\"break-after:page\"></div>\n\n".join(s.read_text(encoding="utf-8") for s in sources),
                      encoding="utf-8")
        head = Path(tmp, "head.html")
        head.write_text(CSS, encoding="utf-8")
        title = f"{plan_dir.parent.parent.name}: {label}"
        r = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", "-s", "--metadata", f"pagetitle={title}",
                            "-H", str(head), "-o", str(html), str(md)], capture_output=True, text=True)
        if r.returncode:
            return "PDF not updated: pandoc failed: " + r.stderr.strip()[:300]
        r = subprocess.run([browser, "--headless", "--disable-gpu", "--no-pdf-header-footer", "--no-sandbox",
                            f"--print-to-pdf={pdf}", html.as_uri()], capture_output=True, text=True, timeout=90)
        if not pdf.is_file():
            return "PDF not updated: browser failed: " + r.stderr.strip()[-300:]
        shutil.copyfile(pdf, plan_dir / out_name)
    return f"Updated {plan_dir / out_name} from {', '.join(s.name for s in sources)}."


def main():
    if len(sys.argv) > 1:
        print(build(Path(sys.argv[1]).resolve()))
        return
    try:
        path = Path(json.load(sys.stdin)["tool_input"]["file_path"])
    except (ValueError, KeyError, TypeError):
        return
    job = JOBS.get(path.parent.name)
    if job and path.name in job[0] and path.parent.parent.name == "docs":
        note = build(path.parent.resolve())
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": note}}))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # a PDF problem must never block the work
        print(f"PDF not updated: {type(e).__name__}: {e}", file=sys.stderr)
    sys.exit(0)
