#!/usr/bin/env bash
# Checks the skill, its tools and both installers. Uses a temporary home folder.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILL="$ROOT/skills/ultimate-ui-ux"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
export PYTHONDONTWRITEBYTECODE=1
ok() { echo "ok   $1"; }
fail() { echo "FAIL $1"; exit 1; }

# One registered skill, and every path it names exists.
[ "$(find "$ROOT" -name SKILL.md -not -path '*/node_modules/*' | wc -l)" -eq 1 ] || fail "exactly one SKILL.md"
python3 - "$SKILL" <<'PY' || fail "paths named in the skill exist"
import glob, os, re, sys
root = sys.argv[1]; bad = []
text = open(f"{root}/SKILL.md", encoding="utf-8").read()
desc = re.search(r'^description: "(.*)"$', text, re.M).group(1)
assert len(desc) <= 1024, len(desc)
for f in [f"{root}/SKILL.md", *glob.glob(f"{root}/references/*.md")]:
    for p in re.findall(r"`((?:references|library|scripts)/[^`<>*\s]+)`", open(f, encoding="utf-8").read()):
        if not os.path.exists(f"{root}/{p}"): bad.append((os.path.basename(f), p))
index = open(f"{root}/references/library-index.md", encoding="utf-8").read()
for p in re.findall(r"`((?:affectui|design-anti-slop|impeccable|ui-ux-pro-max|taste|no-slop-ui|anthropic|no-slop-design|hallmark|emil)/[^`<>*\s]+)`", index):
    if not os.path.exists(f"{root}/library/{p}"): bad.append(("library-index", p))
print(*bad, sep="\n") if bad else None
sys.exit(bool(bad))
PY
ok "skill files"

# Tools, run from another folder and from a path with a space in it.
cp -R "$SKILL" "$T/my skill"; cd "$T"; U="$T/my skill/scripts/uiux.py"
python3 "$U" doctor >/dev/null; ok "doctor"
if python3 "$U" check "$ROOT/tests/generic.html" > out.txt; then fail "generic page should not pass"; fi
grep -q "purple-gradient" out.txt || fail "check finds the gradient"; ok "check flags a generic page"
python3 "$U" check "$ROOT/tests/generic.html" --json > out.json || true
python3 -c "import json; d=json.load(open('out.json')); assert d['counts']['fix'] > 5"; ok "check --json"
python3 "$U" contrast "#111111" "#ffffff" | grep -q "AA"; ok "contrast"
python3 "$U" scale --format css | grep -q clamp; ok "scale"
python3 "$U" search "focus visible" --domain ux -n 1 | grep -q "Result 1"; ok "search"
python3 "$U" search "suspense" --stack nextjs -n 1 | grep -q "Result 1"; ok "stack search"
python3 "$U" system "bakery" -f markdown | grep -q "Design System"; ok "system"
python3 "$U" tokens "$T/my skill/library/no-slop-design/templates/tokens/"{primitives,semantic}.json --format css --out "$T/tok" >/dev/null
[ -n "$(ls "$T/tok")" ]; ok "tokens"
if command -v node >/dev/null; then
  python3 "$U" themes editorial "bakery" | grep -q "^3\."; ok "themes"
  python3 "$U" photos "bakery" | grep -q credit; ok "photos"
fi

# Installers: install, reinstall, refuse a stranger's folder, uninstall.
for kind in sh mjs; do
  [ $kind = mjs ] && ! command -v node >/dev/null && continue
  export HOME="$T/home-$kind"; mkdir -p "$HOME"
  if [ $kind = sh ]; then I=(bash "$ROOT/install.sh"); else I=(node "$ROOT/installer/install.mjs"); fi
  "${I[@]}" >/dev/null; "${I[@]}" >/dev/null
  for d in .claude .agents; do diff -rq -x __pycache__ "$SKILL" "$HOME/$d/skills/ultimate-ui-ux" >/dev/null || fail "$kind copy differs"; done
  "${I[@]}" --uninstall >/dev/null
  [ ! -e "$HOME/.claude/skills/ultimate-ui-ux" ] || fail "$kind uninstall"
  mkdir -p "$HOME/.claude/skills/ultimate-ui-ux"; echo mine > "$HOME/.claude/skills/ultimate-ui-ux/keep.txt"
  if "${I[@]}" --claude >/dev/null 2>&1; then fail "$kind should refuse"; fi
  [ -f "$HOME/.claude/skills/ultimate-ui-ux/keep.txt" ] || fail "$kind overwrote a stranger's folder"
  mkdir -p "$T/p-$kind"; (cd "$T/p-$kind" && "${I[@]}" --project --claude >/dev/null)
  [ -f "$T/p-$kind/.claude/skills/ultimate-ui-ux/SKILL.md" ] || fail "$kind --project"
  ok "installer ($kind)"
done
echo "all passed"
