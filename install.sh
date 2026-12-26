#!/usr/bin/env bash
# Installs the Ultimate UI UX skill on macOS or Linux. Needs only bash, curl and tar.
#   curl -fsSL https://raw.githubusercontent.com/AdityaOops/Ultimate-UI-UX/main/install.sh | bash
# Options go after "bash -s --": --project, --claude, --agents, --uninstall
set -euo pipefail

main() {
  local name="ultimate-ui-ux" repo="AdityaOops/Ultimate-UI-UX" ref="${UIUX_REF:-main}"
  local base="$HOME" claude=0 agents=0 remove=0 arg
  for arg in "$@"; do
    case "$arg" in
      --project) base="$PWD" ;;
      --claude) claude=1 ;;
      --agents) agents=1 ;;
      --uninstall) remove=1 ;;
      *) echo "Unknown option: $arg (use --project, --claude, --agents or --uninstall)" >&2; return 2 ;;
    esac
  done
  [ "$claude$agents" = "00" ] && { claude=1; agents=1; }

  local targets=()
  [ "$claude" = 1 ] && targets+=("$base/.claude/skills/$name|Claude Code")
  [ "$agents" = 1 ] && targets+=("$base/.agents/skills/$name|Codex, Antigravity, Cursor and others")

  local src="" self="${BASH_SOURCE[0]:-}"
  if [ -n "$self" ] && [ -f "$(dirname "$self")/skills/$name/SKILL.md" ]; then
    src="$(cd "$(dirname "$self")" && pwd)/skills/$name"
  elif [ "$remove" = 0 ]; then
    tmp="$(mktemp -d)"
    trap 'rm -rf "$tmp"' EXIT
    echo "Downloading $repo ..."
    curl -fsSL --retry 4 "https://codeload.github.com/$repo/tar.gz/$ref" -o "$tmp/skill.tgz"
    tar -xzf "$tmp/skill.tgz" -C "$tmp"
    src="$(find "$tmp" -maxdepth 4 -type d -path "*/skills/$name" | head -n 1)"
    [ -f "$src/SKILL.md" ] || { echo "The download did not contain the skill." >&2; return 1; }
  fi

  local dir label failed=0
  for dir in "${targets[@]}"; do
    label="${dir##*|}"; dir="${dir%|*}"
    # Only ever replace or remove a folder that is this skill.
    if [ -e "$dir" ] && ! grep -qx "name: $name" "$dir/SKILL.md" 2>/dev/null; then
      echo "Skipped $dir: something else is already there. Move it and run this again." >&2
      failed=1
      continue
    fi
    if [ "$remove" = 1 ]; then
      if [ -e "$dir" ]; then rm -rf "$dir"; echo "Removed $dir"; else echo "Not installed at $dir"; fi
      continue
    fi
    mkdir -p "$(dirname "$dir")"
    rm -rf "$dir.new"
    cp -R "$src" "$dir.new"
    rm -rf "$dir"
    mv "$dir.new" "$dir"
    echo "Installed for $label: $dir"
  done
  if [ "$failed" = 0 ] && [ "$remove" = 0 ]; then
    printf '\nStart a new session and ask: "Use ultimate-ui-ux to design a landing page for ..."\n'
  fi
  return "$failed"
}

main "$@"
