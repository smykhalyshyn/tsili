#!/bin/bash
# Publish the app: stamp a fresh build id into index.html, commit and push.
# GitHub Pages serves this repo at https://smykhalyshyn.github.io/tsili/ .
# The new build id makes open copies of the app show the «Нова версія» screen
# (with the RELNOTES entries the user has not seen yet) and reload.
# Before running: add a RELNOTES entry in index.html for anything user-visible.
set -e
msg="$1"; [ -n "$msg" ] || { echo 'usage: dev/deploy.sh "commit message"'; exit 1; }
cd "$(dirname "$0")/.."
stamp=$(date -u +%Y%m%d%H%M%S)
sed -i -E "s/const BUILD='[^']*'/const BUILD='$stamp'/" index.html
grep -q "const BUILD='$stamp'" index.html
git add -A
git commit -qm "$msg"
git push 2>&1 | tail -1
echo "build $stamp"
