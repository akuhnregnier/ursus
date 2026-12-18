#!/usr/bin/env bash
# setup_ws.sh BATCH VARIANT CASE -> prints workspace path (fresh clone of the case's repo with the change applied as HEAD)
# The workspace contains no ground truth. Variant skills/docs are copied into $WS/.ursus-variant (read-only reference).
set -euo pipefail
B=$1; V=$2; C=$3
EXP=$(cd "$(dirname "$0")" && pwd)
SCR=${SCRATCH:-/tmp/claude-0/s/277599413705/scratchpad}
WS=$SCR/ws/$B/$V/$C
repo=$(python3 -c "import json;print(json.load(open('$EXP/cases/$C/case.json'))['repo'])")
base=$(python3 -c "import json;print(json.load(open('$EXP/cases/$C/case.json'))['base'])")
rm -rf "$WS"; mkdir -p "$(dirname "$WS")"
git clone -q "/home/user/$repo" "$WS"
cd "$WS"; git checkout -q -B review "$base"
[ -f "$EXP/cases/$C/change.patch" ] && git -c user.name=dev -c user.email=dev@example.invalid am -q "$EXP/cases/$C/change.patch"
git config user.name dev; git config user.email dev@example.invalid
if python3 -c "import json,sys;sys.exit(0 if json.load(open('$EXP/cases/$C/case.json')).get('squash') else 1)"; then git reset -q --soft HEAD~1 && git commit -q --amend --no-edit; fi
mkdir -p "$WS/.ursus-variant" && cp -r "$EXP/variants/$V/skills" "$EXP/variants/$V/docs" "$WS/.ursus-variant/"
printf ".ursus-variant\n.target\n" >> .git/info/exclude
# variant may ship its own CLI build
BIN=/home/user/ursus/target/release/ursus
[ -x "$EXP/variants/$V/bin/ursus" ] && BIN="$EXP/variants/$V/bin/ursus"
mkdir -p "$WS/.ursus-variant/bin" && ln -sf "$BIN" "$WS/.ursus-variant/bin/ursus"
echo "$WS"
