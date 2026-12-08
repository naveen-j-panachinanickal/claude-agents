#!/usr/bin/env bash
# Installs Rio's agents for every Claude Code session on this Mac (or Linux) computer.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/.claude/agents"
mkdir -p "$DEST"
cp "$HERE"/.claude/agents/*.md "$DEST"/
echo "Installed these agents into $DEST:"
ls "$HERE"/.claude/agents/ | sed 's/\.md$//; s/^/  - /'
echo
echo "Start your assistant with:   claude --agent ambaan"
echo "Or talk to one area directly inside any session, e.g. 'ask Mukundan Unni to ...'"
