#!/usr/bin/env bash
# Make an Obsidian vault on Linux show the ai-tutor notes, matching the Windows setup.
#
# Windows: notes/Learning in the repo is a junction into the vault.
# Linux:   git doesn't follow symlinks, so the link goes the other way.
#          The repo keeps the real files, and <vault>/Learning is a symlink to them.
#
# Usage: scripts/link-vault-linux.sh ["/path/to/vault"]   (default: ~/Documents/Obsidian Vault)
# Safe to re-run. Never deletes or moves anything.
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$REPO/notes/Learning"
VAULT="${1:-$HOME/Documents/Obsidian Vault}"
DEST="$VAULT/Learning"

[ -d "$SRC" ] && [ ! -L "$SRC" ] || { echo "Expected a real folder at $SRC"; exit 1; }

if [ -L "$DEST" ]; then
  if [ "$(readlink -f "$DEST")" = "$(readlink -f "$SRC")" ]; then
    echo "Already linked: $DEST -> $SRC"; exit 0
  fi
  echo "$DEST is a symlink to $(readlink -f "$DEST"), not to $SRC. Left unchanged."; exit 1
fi

if [ -e "$DEST" ]; then
  echo "$DEST already exists as a real folder. Left unchanged."
  echo "Differences between the vault and the repo copy:"
  diff -rq "$DEST" "$SRC" || true
  echo "Merge anything newer into $SRC, move $DEST aside yourself, then re-run."
  exit 1
fi

mkdir -p "$VAULT"
ln -s "$SRC" "$DEST"
echo "Linked: $DEST -> $SRC"
echo "Open \"$VAULT\" in Obsidian (Open folder as vault) if it isn't a vault yet."
