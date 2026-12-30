#!/bin/sh
# The mechanical check of a pull request, one CI job: two ordinary markdown tools, git and find.   record.sh BASE
set -u; D=docs/product; KB=${KB:-20}; bad=0; no() { echo "$1"; bad=1; }
lychee --offline --include-fragments --no-progress "$D/**/*.md" || bad=1                       # every link and heading exists
markdownlint-cli2 --config "$(dirname "$0")/record.markdownlint.json" "$D/**/*.md" || bad=1    # well formed, no heading twice in a file
big=$(find "$D" -name '*.md' -size "+${KB}k"); [ -z "$big" ] || no "Larger than $KB KB, split by subject: $big"
code() { ! git diff --quiet "$1...HEAD" -- . ':!*.md'; }; spec() { ! git diff --quiet "$1...HEAD" -- "$D"; }; says() { git log --format=%B "$2..HEAD" | grep -q "^$1: none (.\+)"; }
if code "$1" && ! spec "$1" && ! says Spec "$1"; then no "The code changed and $D didn't. Bring them together, or say in the commit message: Spec: none (<reason>)"; fi
if spec "$1" && ! code "$1" && ! says Code "$1"; then no "$D changed and the code didn't. Bring them together, or say in the commit message: Code: none (<reason>)"; fi
exit $bad
