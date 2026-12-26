#!/usr/bin/env bash
# Optional: download the ten original repositories at the exact versions this skill was built from.
# Usage: fetch-originals.sh [target folder]   (about 500 MB; default ./ui-ux-originals)
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="${1:-ui-ux-originals}"
mkdir -p "$OUT"
while read -r repo sha; do
  [ -n "$repo" ] || continue
  dir="$OUT/${repo/\//__}"
  [ -d "$dir/.git" ] && { echo "have $repo"; continue; }
  echo "getting $repo"
  git init -q "$dir"
  git -C "$dir" fetch -q --depth 1 "https://github.com/$repo" "$sha"
  git -C "$dir" checkout -q FETCH_HEAD
done < "$HERE/../library/SOURCES.txt"
