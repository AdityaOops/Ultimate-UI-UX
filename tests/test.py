#!/usr/bin/env python3
"""Checks the skill, its tools and its installers on Windows, macOS and Linux. Uses temporary folders only."""
import filecmp
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "ultimate-ui-ux")
NAME = "ultimate-ui-ux"
WIN = os.name == "nt"
T = tempfile.mkdtemp(prefix="uiux ")  # a space in every path, on purpose
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def call(cmd, ok=True, **kw):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, **kw)
    out = p.stdout.decode("utf-8", "replace")
    if ok is not None and (p.returncode == 0) != ok:
        raise SystemExit(f"FAIL {cmd}\nexit {p.returncode}\n{out[-3000:]}")
    return out


def passed(name):
    print(f"ok   {name}", flush=True)


def skill_files():
    found = [f for f in glob.glob(f"{ROOT}/**/SKILL.md", recursive=True) if "node_modules" not in f]
    assert len(found) == 1, found
    text = read(f"{SKILL}/SKILL.md")
    assert len(re.search(r'^description: "(.*)"$', text, re.M).group(1)) <= 1024
    bad = []
    for f in [f"{SKILL}/SKILL.md", *glob.glob(f"{SKILL}/references/*.md")]:
        bad += [(f, p) for p in re.findall(r"`((?:references|library|scripts)/[^`<>*\s]+)`", read(f))
                if not os.path.exists(f"{SKILL}/{p}")]
    names = "|".join(d for d in os.listdir(f"{SKILL}/library") if os.path.isdir(f"{SKILL}/library/{d}"))
    bad += [p for p in re.findall(rf"`((?:{names})/[^`<>*\s]+)`", read(f"{SKILL}/references/library-index.md"))
            if not os.path.exists(f"{SKILL}/library/{p}")]
    assert not bad, bad
    longest = max(len(os.path.relpath(os.path.join(d, f), SKILL)) for d, _, fs in os.walk(SKILL) for f in fs)
    assert longest < 120, f"{longest} characters is too long for Windows"
    version = json.loads(read(f"{ROOT}/package.json"))["version"]
    assert f'version: "{version}"' in text
    assert json.loads(read(f"{ROOT}/.claude-plugin/plugin.json"))["version"] == version
    assert json.loads(read(f"{ROOT}/.claude-plugin/marketplace.json"))["plugins"][0]["version"] == version
    listed = set(re.findall(r"^\| `(\S+?)` \|", read(f"{ROOT}/THIRD_PARTY_NOTICES.md"), re.M))
    assert listed == set(names.split("|")), listed ^ set(names.split("|"))
    passed("skill files")


def tools():
    copy = os.path.join(T, "my skill")
    shutil.copytree(SKILL, copy)
    base = [sys.executable, os.path.join(copy, "scripts", "uiux.py")]
    u = lambda *a, ok=True: call([*base, *a], ok, cwd=T)
    page = os.path.join(ROOT, "tests", "generic.html")
    print(u("doctor"))
    assert "purple-gradient" in u("check", page, ok=False)
    data = json.loads(u("check", page, "--json", ok=False))
    assert data["counts"]["fix"] > 5
    assert data["checks"] == (["patterns", "craft"] if shutil.which("node") else ["patterns"]), data["checks"]
    u("check", os.path.join(ROOT, "examples", "bike-repair.html"))
    passed("check")
    assert "AA" in u("contrast", "#111111", "#ffffff")
    assert "clamp" in u("scale", "--format", "css")
    assert "Result 1" in u("search", "focus visible", "--domain", "ux", "-n", "1")
    assert "Result 1" in u("search", "suspense", "--stack", "nextjs", "-n", "1")
    assert "RECOMMENDED DESIGN SYSTEM" in u("system", "bakery")
    tok = os.path.join(copy, "library", "no-slop-design", "templates", "tokens")
    u("tokens", os.path.join(tok, "primitives.json"), os.path.join(tok, "semantic.json"), "--format", "css",
      "--out", os.path.join(T, "tok"))
    assert os.listdir(os.path.join(T, "tok"))
    passed("contrast, scale, search, system, tokens")
    if shutil.which("node"):
        assert "\n3." in u("themes", "editorial", "bakery").replace("\r", "")
        assert "credit" in u("photos", "bakery")
        passed("themes, photos")
        core = os.path.join(T, "core.mjs")
        shutil.copy(os.path.join(copy, "library", "d3motion", "scripts", "d3motion-core.js"), core)
        call(["node", "--input-type=module", "-e", """
          import assert from 'node:assert';
          const m = await import('./core.mjs');
          for (const f of [m.spring, m.soft, m.expo, m.io]) { assert.equal(f(0), 0); assert.equal(f(1), 1); }
          const before = JSON.stringify(m.SPRING_PRESETS), s = m.createSpring(0, 'follow');
          s.setTarget(1, 'settle');
          for (let i = 0; i < 240; i++) s.step(1 / 60);
          assert(s.isSettled());
          assert.equal(JSON.stringify(m.SPRING_PRESETS), before);
          const at = (t) => m.tw(t, 2, 0.5, [0, 10, 20], 0.6), first = at(3);
          at(0.5);
          assert.equal(at(3), first);
        """], cwd=T)
        passed("springs")
    sys.path.insert(0, os.path.join(copy, "scripts"))
    import uiux
    if uiux.find_chrome():
        shots = os.path.join(T, "shots")
        out = call([*base, "shoot", os.path.join(ROOT, "examples", "bike-repair.html"), "--out", shots], None, cwd=T)
        for f in ("desktop-1280.png", "phone-375.png", "nojs-1280.png"):
            assert os.path.getsize(os.path.join(shots, f)) > 20000, out
        assert "type-poster" in out, out  # the page was really loaded and measured
        passed("screenshots")
    else:
        assert os.environ.get("CI") is None, "Chrome should be found on the test machines"
        print("skip screenshots, no Chrome")


def same(a, b):
    c = filecmp.dircmp(a, b, ignore=["__pycache__"])
    assert not (c.left_only or c.right_only or c.diff_files), (c.left_only, c.right_only, c.diff_files)
    for d in c.common_dirs:
        same(os.path.join(a, d), os.path.join(b, d))


def installer(label, cmd, style):
    opt = (lambda o: "-" + o.capitalize()) if style == "ps" else (lambda o: "--" + o)
    home = os.path.join(T, "home " + label)
    os.makedirs(home)
    env = {**os.environ, "HOME": home, "USERPROFILE": home}
    run = lambda *o, ok=True, cwd=T: call([*cmd, *map(opt, o)], ok, env=env, cwd=cwd)
    at = lambda base, d: os.path.join(base, d, "skills", NAME)
    run()
    run()  # again, as an update
    for d in (".claude", ".agents"):
        same(SKILL, at(home, d))
        assert os.listdir(os.path.dirname(at(home, d))) == [NAME]
    run("uninstall")
    assert not os.path.exists(at(home, ".claude")) and not os.path.exists(at(home, ".agents"))
    os.makedirs(at(home, ".claude"))
    keep = os.path.join(at(home, ".claude"), "keep.txt")
    open(keep, "w").close()
    run("claude", ok=False)
    run("claude", "uninstall", ok=False)
    assert os.path.exists(keep), "someone else's folder must survive"
    project = os.path.join(T, "project " + label)
    os.makedirs(project)
    run("project", "claude", cwd=project)
    assert os.path.exists(os.path.join(at(project, ".claude"), "SKILL.md"))
    assert not os.path.exists(at(project, ".agents"))
    passed(f"installer: {label}")


def installers():
    if shutil.which("node"):
        installer("node", ["node", os.path.join(ROOT, "installer", "install.mjs")], "sh")
    if not WIN:
        installer("bash", ["/bin/bash", os.path.join(ROOT, "install.sh")], "sh")
    for shell in ("powershell", "pwsh"):
        if shutil.which(shell):
            installer(shell, [shell, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                              os.path.join(ROOT, "install.ps1")], "ps")


try:
    skill_files()
    tools()
    installers()
    print("all passed")
finally:
    shutil.rmtree(T, ignore_errors=True)
