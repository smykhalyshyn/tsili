#!/bin/bash
# Run one Playwright check against the app in this repo: dev/run-test.sh t109
# Needs: npm i playwright && npx playwright install chromium
set -e
cd "$(dirname "$0")/.."
ROOT=$(pwd); SHOTS=${SHOTS:-/tmp/tsili-shots}; mkdir -p "$SHOTS"
t="$1"; [ -f "dev/tests/$t.js" ] || { echo "no dev/tests/$t.js"; exit 1; }
tmp=$(mktemp -d); sed -e "s#__APP__#$ROOT/index.html#g" -e "s#__SHOTS__#$SHOTS#g" "dev/tests/$t.js" > "$tmp/$t.js"
NODE_PATH=${NODE_PATH:-$(npm root -g 2>/dev/null)} node "$tmp/$t.js"
