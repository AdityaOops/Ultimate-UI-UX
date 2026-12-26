#!/usr/bin/env bash
# Maintainer tool: rebuilds skills/ultimate-ui-ux/library from the source repositories.
# Usage: tools/build-library.sh <dir holding clones named owner__repo>
set -euo pipefail
SRC="$(cd "$1" && pwd)"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
LIB="$ROOT/skills/ultimate-ui-ux/library"
rm -rf "$LIB"; mkdir -p "$LIB"

take() { mkdir -p "$(dirname "$2")"; cp -RL "$1" "$2"; }

d="$SRC/pbakaus__impeccable"; o="$LIB/impeccable"; mkdir -p "$o"
take "$d/plugin/skills/impeccable/SKILL.md" "$o/SKILL.md"
take "$d/plugin/skills/impeccable/reference" "$o/reference"
take "$d/LICENSE" "$o/LICENSE"; take "$d/NOTICE.md" "$o/NOTICE.md"

d="$SRC/Leonxlnx__taste-skill"; o="$LIB/taste"; mkdir -p "$o"
take "$d/skills/taste-skill/SKILL.md" "$o/SKILL.md"
take "$d/skills/taste-skill/references" "$o/references"
take "$d/skills/taste-copywriting/SKILL.md" "$o/copywriting/SKILL.md"
( cd "$d/skills/taste-skill/subskills" && find . -name '*.md' -print0 | while IFS= read -r -d '' f; do mkdir -p "$o/subskills/$(dirname "$f")"; cp "$f" "$o/subskills/$f"; done )
take "$d/LICENSE" "$o/LICENSE"

d="$SRC/Nutlope__hallmark/skills/hallmark"; o="$LIB/hallmark"; mkdir -p "$o/scripts"
take "$d/SKILL.md" "$o/SKILL.md"; take "$d/references" "$o/references"
find "$o/references" -name '*.jpg' -delete
for f in sloplint.mjs sloplint-render.mjs theme.mjs capture.mjs photos.json; do take "$d/scripts/$f" "$o/scripts/$f"; done
take "$d/LICENSE" "$o/LICENSE"

d="$SRC/agshinrajabov__no-slop-design"; o="$LIB/no-slop-design"; mkdir -p "$o/scripts"
take "$d/SKILL.md" "$o/SKILL.md"; take "$d/references" "$o/references"; take "$d/templates" "$o/templates"
for f in slop_lint build_tokens contrast crit_board design_log shoot type_scale; do take "$d/scripts/$f.py" "$o/scripts/$f.py"; done
take "$d/LICENSE" "$o/LICENSE"

d="$SRC/LeoStehlik__no-slop-ui"; o="$LIB/no-slop-ui"; mkdir -p "$o"
take "$d/SKILL.md" "$o/SKILL.md"; take "$d/references" "$o/references"
take "$d/examples/review-checklist.md" "$o/examples/review-checklist.md"
take "$d/examples/before-after.html" "$o/examples/before-after.html"; take "$d/LICENSE" "$o/LICENSE"

d="$SRC/nextlevelbuilder__ui-ux-pro-max-skill"; o="$LIB/ui-ux-pro-max"; mkdir -p "$o/scripts"
s="$d/.claude/skills/ui-ux-pro-max"
take "$s/SKILL.md" "$o/SKILL.md"; take "$s/references" "$o/references"; take "$s/data" "$o/data"
rm -f "$o/data/phosphor-icons-upstream.json" "$o/data/google-font-licenses.json"
for f in core design_system preview reasoning_contract search; do take "$s/scripts/$f.py" "$o/scripts/$f.py"; done
take "$d/LICENSE" "$o/LICENSE"

d="$SRC/flohoeller__affectui"; o="$LIB/affectui"; mkdir -p "$o"
take "$d/skills/affectui" "$o/guide"
for f in components blocks motion illustrations; do take "$d/$f" "$o/$f"; done
take "$d/LICENSE" "$o/LICENSE"

d="$SRC/emilkowalski__skills"; o="$LIB/emil"; mkdir -p "$o"
take "$d/skills" "$o/skills"; take "$d/ui-cheatsheet.md" "$o/ui-cheatsheet.md"
take "$d/performance-cheatsheet.md" "$o/performance-cheatsheet.md"; take "$d/LICENSE" "$o/LICENSE"

d="$SRC/anthropics__skills/skills"; o="$LIB/anthropic"; mkdir -p "$o"
take "$d/frontend-design" "$o/frontend-design"
take "$d/theme-factory" "$o/theme-factory"; rm -f "$o/theme-factory/theme-showcase.pdf"

d="$SRC/prathameshagrawal__design-anti-slop"; o="$LIB/design-anti-slop"; mkdir -p "$o"
take "$d/skills/design-anti-slop" "$o"/tmp; mv "$o"/tmp/* "$o"/; rmdir "$o/tmp"
take "$d/README.md" "$o/README.md"

d="$SRC/uxbyrishi__d3motion-pro-skill"; o="$LIB/d3motion"; mkdir -p "$o"
take "$d/skills/d3motion-pro/SKILL.md" "$o/SKILL.md"
take "$d/skills/d3motion-pro/references" "$o/references"; take "$d/skills/d3motion-pro/scripts" "$o/scripts"
take "$d/LICENSE" "$o/LICENSE"

# One skill, not many: nested SKILL.md files become GUIDE.md so agents register only the parent.
find "$LIB" -name SKILL.md | while read -r f; do mv "$f" "$(dirname "$f")/GUIDE.md"; done
find "$LIB" -name '*.md' -print0 | xargs -0 sed -i 's/SKILL\.md/GUIDE.md/g'
# The taste guide carries a Stop hook for a gate script that is not bundled. Drop it.
python3 -I - "$LIB/taste/GUIDE.md" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p, encoding="utf-8").read()
t2 = re.sub(r"\nhooks:\n.*?\n---\n", "\n---\n", t, count=1, flags=re.S)
assert t2 != t, "hook block not found"
open(p, "w", encoding="utf-8").write(t2)
PY
# On Windows "file://" + a path is not a valid address. Build file addresses properly.
python3 -I - "$LIB/no-slop-design/scripts/shoot.py" <<'PY'
import re, sys
p = sys.argv[1]; t = open(p, encoding="utf-8").read()
t, n = re.subn(r'"file://" \+ (\w+)', r"file_url(\1)", t)
assert n >= 6, n
mark = "\ndef find_chrome("
assert mark in t
t = t.replace(mark, '\ndef file_url(path: str) -> str:\n    return pathlib.Path(path).absolute().as_uri()\n\n' + mark, 1)
t = t.replace("import os\n", "import os\nimport pathlib\n", 1)
open(p, "w", encoding="utf-8").write(t)
PY
# createSpring kept a reference to the shared preset, so overriding one spring changed every other one. Copy it.
python3 -I - "$LIB/d3motion/scripts/d3motion-core.js" <<'PY'
import sys
p = sys.argv[1]; t = open(p, encoding="utf-8").read()
old = "const cfg = typeof preset === 'string' ? SPRING_PRESETS[preset] || SPRING_PRESETS.settle : preset;"
assert old in t
t = t.replace(old, "const cfg = { ...(typeof preset === 'string' ? SPRING_PRESETS[preset] || SPRING_PRESETS.settle : preset) };")
open(p, "w", encoding="utf-8").write(t)
PY
find "$LIB" -name '.DS_Store' -delete
{ for r in "$SRC"/*__*/; do n="$(basename "$r")"; echo "${n/__//} $(git -C "$r" rev-parse HEAD)"; done; } > "$LIB/SOURCES.txt"
