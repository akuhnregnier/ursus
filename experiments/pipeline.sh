#!/usr/bin/env bash
# pipeline.sh BATCH VARIANT MODEL PARALLEL CASE...  implement -> independent review -> fix (if incoherent), all MODEL.
# Leaves the final commit in the workspace; writes runs/BATCH/VARIANT/CASE.{impl,review,fix}.{md,json}
set -uo pipefail
B=$1; V=$2; M=$3; P=$4; shift 4; RM=${REVIEW_MODEL:-$M}
EXP=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$EXP/runs/$B/$V"
one() {
  c=$1; R="$EXP/runs/$B/$V"
  ws=$("$EXP/setup_ws.sh" "$B" "$V" "$c") || return
  sub() { python3 -c "import sys;t=open(sys.argv[1]).read();print(t.replace('{WS}',sys.argv[2]).replace('{OUT}',sys.argv[3]).replace('{TASK}',open(sys.argv[4]).read()))" "$@"; }
  cl() { ( cd "$ws" && CARGO_TARGET_DIR="$ws/.target" timeout 1800 claude -p "$1" < /dev/null --model "${3:-$M}" --allowedTools "Bash Read Grep Glob Write Edit" --output-format json > "$2" 2>/dev/null ); }
  cl "$(sub "$EXP/implement_prompt.md" "$ws" "$R/$c.impl.md" "$EXP/cases/$c/task.md")" "$R/$c.impl.json"
  cl "$(sub "$EXP/coherence_prompt.md" "$ws" "$R/$c.review.md" "$EXP/cases/$c/task.md")" "$R/$c.review.json" "$RM"
  if grep -qiE 'verdict[^a-z]{0,12}(incoherent|unsure)' "$R/$c.review.md" 2>/dev/null; then
    printf 'You are the developer of the commit HEAD in %s (task below). An independent reviewer wrote the report below. Fix every blocking finding you can confirm (code, tests, nodes), following the skills in %s/.ursus-variant/skills/ (ursus-implement, ursus-author). Keep exactly one commit: amend HEAD (`git commit --amend`), keep the message accurate (update Open decisions). Findings you reject: say why in the commit body under `Review:`. CARGO_TARGET_DIR is preset; use --offline. Write a short summary to %s.\n\nTASK:\n%s\n\nREVIEW:\n%s\n' \
      "$ws" "$ws" "$R/$c.fix.md" "$(cat "$EXP/cases/$c/task.md")" "$(cat "$R/$c.review.md")" > "$R/$c.fixprompt.txt"
    cl "$(cat "$R/$c.fixprompt.txt")" "$R/$c.fix.json"
  fi
  rm -rf "$ws/.target"; echo "done $c"
}
export -f one; export B V M RM EXP
printf '%s\n' "$@" | xargs -P "$P" -I{} bash -c 'one {}'
