#!/usr/bin/env bash
# Installs (or updates) every TMG Shorts style skill into Claude Code on Mac or Linux.
#   bash install.sh
# Optional: bash install.sh "<folder>" to install somewhere other than ~/.claude/skills
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
target="${1:-$HOME/.claude/skills}"
mkdir -p "$target"
for d in "$here"/skills/*/; do
  name="$(basename "$d")"
  rm -rf "${target:?}/$name"
  cp -R "$d" "$target/$name"
  echo "installed  $name  ->  $target/$name"
done
echo
echo "Done. Restart Claude Code, then ask it: 'check my setup for the red italic style'."
