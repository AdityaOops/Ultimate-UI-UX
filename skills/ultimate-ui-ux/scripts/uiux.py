#!/usr/bin/env python3
"""uiux.py: one command for every tool bundled with the Ultimate UI UX skill.

  uiux.py check <path ...> [--app] [--json] [--all]   find AI-looking patterns and accessibility slips
  uiux.py shoot <page.html|url> [options]             desktop, phone and no-JS screenshots (needs Chrome)
  uiux.py contrast <fg> <bg>                          WCAG and APCA contrast
  uiux.py scale [options]                             fluid type scale
  uiux.py tokens <tokens.json ...> --out <dir>        DTCG tokens to CSS, Tailwind, Swift, Kotlin, Dart
  uiux.py search "<query>" --domain ux|style|color|typography|chart|landing|icons|gsap|product
  uiux.py search "<query>" --stack react|nextjs|vue|swiftui|flutter|...
  uiux.py system "<product and industry>" [options]   palette, type and pattern candidates
  uiux.py themes <genre> "<brief>"                    three theme directions
                                                      genre: editorial, modern-minimal, atmospheric, playful
  uiux.py photos "<subject>"                          Wikimedia Commons candidates with credits
  uiux.py originals [folder]                          download the full source repositories (about 600 MB)
  uiux.py doctor                                      what works on this machine

Works on Windows, macOS and Linux. On Windows run it with `python` or `py -3`.
Needs Python 3.9+. Node 18+ adds the second linter, themes and photos. No packages to install.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

# Windows consoles often default to a legacy code page. Use UTF-8 here and in every tool started from here.
os.environ["PYTHONUTF8"] = "1"
os.environ["PYTHONIOENCODING"] = "utf-8"
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(os.path.dirname(HERE), "library")
NSD = os.path.join(LIB, "no-slop-design", "scripts")
PRO = os.path.join(LIB, "ui-ux-pro-max", "scripts")
HALL = os.path.join(LIB, "hallmark", "scripts")

# Findings about the source projects' own paperwork, not about the design.
PROCESS_ONLY = {
    "design-record-incomplete", "design-language-unrecorded", "design-language-unmeasured",
    "convergence-unanswered", "departure-unwritten", "asset-unrecorded", "review-scaffolding",
    "proposal-unmarked",
}
HALLMARK_PROCESS = {"20", "8", "32"}  # stamp and build log
# Correct in a working tool, a tell on a marketing page. See references/conflicts.md.
APP_OK = {"default-font", "system-ui-primary", "startup-default-font", "no-imagery", "thin-imagery",
          "no-signature-interaction", "ledger-hero", "ledger-site", "tables-as-sections", "three-col-grid"}
APP_OK_GATES = {"1", "44a", "44b", "44c", "58", "59", "77", "78", "79", "39b"}


def run(cmd):
    return subprocess.run(cmd).returncode


def py(folder, script, args):
    return run([sys.executable, os.path.join(folder, script), *args])


def find_chrome():
    """Chrome, Chromium or Edge. Windows and macOS rarely put them on PATH."""
    paths = [os.environ.get("CHROME"), os.environ.get("CHROME_PATH")]
    for root in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        if os.environ.get(root):
            paths += [os.path.join(os.environ[root], "Google", "Chrome", "Application", "chrome.exe"),
                      os.path.join(os.environ[root], "Microsoft", "Edge", "Application", "msedge.exe")]
    for root in ("/Applications", os.path.expanduser("~/Applications")):
        paths += [f"{root}/{app}.app/Contents/MacOS/{app}" for app in ("Google Chrome", "Chromium", "Microsoft Edge")]
    paths += [shutil.which(n) for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
                                        "chrome", "msedge")]
    return next((p for p in paths if p and os.path.isfile(p)), None)


def shoot(args):
    chrome = find_chrome()
    if chrome and not any(a.split("=")[0] == "--chrome" for a in args):
        args = [*args, "--chrome", chrome]
    return py(NSD, "shoot.py", args)


def originals(args):
    if not shutil.which("git"):
        print("This command needs git.", file=sys.stderr)
        return 3
    out = os.path.abspath(args[0] if args else "ui-ux-originals")
    with open(os.path.join(LIB, "SOURCES.txt"), encoding="utf-8") as f:
        sources = [line.split() for line in f if line.strip()]
    for repo, sha in sources:
        folder = os.path.join(out, repo.replace("/", "__"))
        if os.path.isdir(os.path.join(folder, ".git")):
            print(f"have {repo}")
            continue
        print(f"getting {repo}", flush=True)
        os.makedirs(folder, exist_ok=True)
        for step in (["init", "-q"], ["config", "core.longpaths", "true"],
                     ["fetch", "-q", "--depth", "1", f"https://github.com/{repo}", sha],
                     ["checkout", "-q", "FETCH_HEAD"]):
            if run(["git", "-C", folder, *step]):
                print(f"could not get {repo}", file=sys.stderr)
                return 1
    print(f"done: {out}")
    return 0


def need_node():
    node = shutil.which("node")
    if not node:
        print("This command needs Node 18 or later. Install Node, or use `uiux.py system` and `uiux.py search`.",
              file=sys.stderr)
        sys.exit(3)
    return node


def capture_json(cmd, name):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        return json.loads(p.stdout.decode("utf-8", "replace"))
    except ValueError:
        err = p.stderr.decode("utf-8", "replace").strip().splitlines()
        print(f"warning: {name} did not finish: {err[-1] if err else 'no output'}", file=sys.stderr)
        return None


def check(args):
    app = "--app" in args
    as_json = "--json" in args
    show_all = "--all" in args
    unknown = [a for a in args if a.startswith("--") and a not in ("--app", "--json", "--all")]
    paths = [a for a in args if not a.startswith("--")]
    if unknown or not paths:
        print(f"unknown option: {unknown[0]}" if unknown else "usage: uiux.py check <path ...> [--app] [--json] [--all]",
              file=sys.stderr)
        return 2
    missing = [p for p in paths if not os.path.exists(p)]
    if missing:
        print(f"not found: {missing[0]}", file=sys.stderr)
        return 2

    found, ran = [], []
    data = capture_json([sys.executable, os.path.join(NSD, "slop_lint.py"), *paths, "--json"], "pattern linter")
    if data is not None:
        ran.append("patterns")
        for f in data.get("findings", []):
            if f["rule"] in PROCESS_ONLY or (app and f["rule"] in APP_OK):
                continue
            level = {"HIGH": "fix", "MED": "decide"}.get(f["severity"], "note")
            found.append({"level": level, "rule": f["rule"], "file": f["file"], "line": f["line"],
                          "message": f["message"].split("  ")[0]})
    node = shutil.which("node")
    if node:
        cmd = [node, os.path.join(HALL, "sloplint.mjs"), *paths, "--json"]
        if app:
            cmd += ["--scope", "app"]
        data = capture_json(cmd, "craft linter")
        if data is not None:
            ran.append("craft")
            for f in data.get("findings", []):
                gate = str(f.get("gate", ""))
                if gate in HALLMARK_PROCESS or (app and gate in APP_OK_GATES):
                    continue
                level = {"FAIL": "fix", "REFLEX": "decide"}.get(f.get("grade"), "note")
                fix = f.get("fix")
                if f.get("evidence", "").startswith("dash "):
                    level = "note"  # a habit worth noticing, not a defect
                found.append({"level": level, "rule": f"craft-{gate}", "file": f.get("file"), "line": f.get("line"),
                              "message": f.get("evidence", "") + (f". Fix: {fix}" if fix else "")})
    if not ran:
        print("No linter could run.", file=sys.stderr)
        return 3

    order = {"fix": 0, "decide": 1, "note": 2}
    found.sort(key=lambda f: (order[f["level"]], str(f["file"]), f["line"] or 0))
    counts = {k: sum(f["level"] == k for f in found) for k in order}
    if as_json:
        print(json.dumps({"checks": ran, "counts": counts, "findings": found}, indent=2, ensure_ascii=False))
    else:
        titles = {"fix": "FIX", "decide": "DECIDE (fix, or say why it is earned)", "note": "NOTE"}
        for level in order:
            rows = [f for f in found if f["level"] == level]
            if not rows:
                continue
            print(f"\n{titles[level]}: {len(rows)}")
            limit = len(rows) if show_all else 25
            for f in rows[:limit]:
                print(f"  {f['file']}:{f['line']}  [{f['rule']}] {f['message']}")
            if len(rows) > limit:
                print(f"  ... {len(rows) - limit} more, use --all")
        print(f"\n{counts['fix']} to fix, {counts['decide']} to decide, {counts['note']} notes."
              + ("" if node else " Node not found, so the craft checks were skipped."))
        print("A clean result means no known tells. It does not mean the design is good: look at it.")
    return 1 if counts["fix"] else 0


# Design skills whose advice is already merged here. Loading one beside this skill gives two sets of rules.
MERGED = {"affectui", "d3motion-pro", "design-anti-slop", "design-taste-frontend", "frontend-design", "hallmark",
          "impeccable", "no-slop-design", "no-slop-ui", "taste-skill", "theme-factory", "ui-ux-pro-max"}


def neighbours():
    """Lists installed skills that overlap with this one. Changes nothing."""
    roots = [os.path.join(base, *parts) for base in (os.path.expanduser("~"), os.getcwd()) for parts in (
        (".claude", "skills"), (".agents", "skills"), (".codex", "skills"), (".cursor", "skills"),
        (".gemini", "skills"), (".gemini", "config", "skills"))]
    overlap = {}
    for root in dict.fromkeys(roots):
        if os.path.isdir(root):
            for name in MERGED.intersection(os.listdir(root)):
                overlap.setdefault(name, []).append(root)
    for name in sorted(overlap):
        print(f"Overlap {name} in {', '.join(overlap[name])}: already merged here, so do not load both for one job")
    if not overlap:
        print("Overlap none, no other copy of the merged skills found")


def doctor(_):
    chrome = find_chrome()
    print(f"Python  {sys.version.split()[0]}  check, contrast, scale, tokens, search, system")
    node = shutil.which("node")
    version = subprocess.run([node, "--version"], stdout=subprocess.PIPE).stdout.decode().strip() if node else None
    print(f"Node    {version or 'not found, get it from nodejs.org'}  craft checks, themes, photos")
    print(f"Chrome  {chrome or 'not found, set CHROME to its full path'}  shoot")
    missing = [d for d in ("affectui", "anthropic", "d3motion", "design-anti-slop", "emil", "hallmark", "impeccable",
                           "no-slop-design", "no-slop-ui", "taste", "ui-ux-pro-max")
               if not os.path.isdir(os.path.join(LIB, d))]
    print("Library " + (f"incomplete, missing: {', '.join(missing)}. Reinstall." if missing else "complete"))
    neighbours()
    return 1 if missing else 0


def themes(args):
    genres = ("editorial", "modern-minimal", "atmospheric", "playful")
    if len(args) < 2 or args[0] not in genres:
        print(f"usage: uiux.py themes <{'|'.join(genres)}> \"<brief>\"", file=sys.stderr)
        return 2
    p = subprocess.run([need_node(), os.path.join(HALL, "theme.mjs"), "deal", "--genre", args[0], "--prompt",
                        " ".join(args[1:])], stdout=subprocess.PIPE, cwd=tempfile.gettempdir())  # it leaves a small state file
    for line in p.stdout.decode("utf-8", "replace").splitlines():
        if line[:2] in ("1.", "2.", "3."):
            print(line.replace(".jpg", ".md").replace("references/themes/", "library/hallmark/references/themes/"))
    print("Pick by fit with the subject, then read that theme file. Take its material, not its layout.")
    return p.returncode


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help", "help"):
        print(__doc__)
        return 0
    cmd, args = sys.argv[1], sys.argv[2:]
    table = {
        "check": check,
        "doctor": doctor,
        "themes": themes,
        "shoot": shoot,
        "originals": originals,
        "contrast": lambda a: py(NSD, "contrast.py", a),
        "scale": lambda a: py(NSD, "type_scale.py", a),
        "tokens": lambda a: py(NSD, "build_tokens.py", a),
        "search": lambda a: py(PRO, "search.py", a),
        "system": lambda a: py(PRO, "search.py", [*a, "--design-system"]),
        "photos": lambda a: run([need_node(), os.path.join(HALL, "theme.mjs"), "photos", *a]),
    }
    if cmd not in table:
        print(f"unknown command: {cmd}\n{__doc__}", file=sys.stderr)
        return 2
    return table[cmd](args)


if __name__ == "__main__":
    sys.exit(main())
