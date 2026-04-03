#!/bin/bash
set -e
OC="$HOME/.openclaw"
BD="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$OC"
cp -r "$BD/openclaw-config/agents-cfg" "$OC/" 2>/dev/null
cp -r "$BD/openclaw-config/hooks" "$OC/" 2>/dev/null
cp -r "$BD/openclaw-config/cron" "$OC/" 2>/dev/null
[ -f "$BD/openclaw-config/openclaw.json" ] && cp "$BD/openclaw-config/openclaw.json" "$OC/"
echo "Done. Fill credentials per CREDENTIALS.md, then: openclaw gateway start"
