#!/usr/bin/env bash
# run_batch.sh BATCH VARIANT MODEL PROMPT_TEMPLATE PARALLEL CASE...
# Headless reviewer runs. Template placeholders: {WS} {OUT}. Writes runs/BATCH/VARIANT/CASE.md (report) and CASE.json (usage).
set -uo pipefail
B=$1; V=$2; M=$3; T=$4; P=$5; shift 5
EXP=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$EXP/runs/$B/$V"
run_one() {
  c=$1
  ws=$("$EXP/setup_ws.sh" "$B" "$V" "$c") || { echo "setup failed $c"; return; }
  out="$EXP/runs/$B/$V/$c.md"
  prompt=$(python3 -c "import sys,os;t=open(sys.argv[1]).read();tf=sys.argv[4];task=open(tf).read() if os.path.exists(tf) else '';print(t.replace('{WS}',sys.argv[2]).replace('{OUT}',sys.argv[3]).replace('{TASK}',task))" "$EXP/$T" "$ws" "$out" "$EXP/cases/$c/task.md")
  ( cd "$ws" && CARGO_TARGET_DIR="$ws/.target" timeout 1800 claude -p "$prompt" < /dev/null --model "$M" \
      --allowedTools "Bash Read Grep Glob Write Edit" --output-format json > "$EXP/runs/$B/$V/$c.json" 2> "$EXP/runs/$B/$V/$c.err" )
  python3 - "$EXP/runs/$B/$V/$c.json" "$out" <<'EOF'
import json,sys,os
try: d=json.load(open(sys.argv[1]))
except Exception as e: print("bad json", sys.argv[1]); sys.exit()
if not os.path.exists(sys.argv[2]) or os.path.getsize(sys.argv[2])==0: open(sys.argv[2],'w').write(d.get('result',''))
EOF
  [ "${KEEP_TARGET:-0}" = 1 ] || rm -rf "$ws/.target"
  echo "done $V $c"
}
export -f run_one; export B V M T EXP
printf '%s\n' "$@" | xargs -P "$P" -I{} bash -c 'run_one {}'
