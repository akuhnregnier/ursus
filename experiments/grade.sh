#!/usr/bin/env bash
# grade.sh BATCH VARIANT MODEL CASE...
EXP=$(cd "$(dirname "$0")" && pwd); B=$1; V=$2; M=$3; shift 3
SCR=${SCRATCH:-/tmp/claude-0/s/277599413705/scratchpad}
p=$(sed -e "s#{EXP}#$EXP#g" -e "s#{B}#$B#g" -e "s#{V}#$V#g" -e "s#{SCR}#$SCR#g" -e "s#{CASES}#$*#g" "$EXP/grade_prompt.md")
cd "$EXP" && timeout 2400 claude -p "$p" --model "$M" --allowedTools "Bash Read Grep Glob Write" --output-format json > "$EXP/runs/$B/$V/grade_run.json"
python3 -c "import json;d=json.load(open('$EXP/runs/$B/$V/grade_run.json'));print(d['result']);print('cost',d['total_cost_usd'])"
