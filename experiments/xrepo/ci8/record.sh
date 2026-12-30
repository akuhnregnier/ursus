#!/bin/sh
# The mechanical check of a pull request, one CI job: two ordinary markdown tools, git and find.   record.sh BASE
set -u; D=docs/product; KB=${KB:-20}; bad=0; no() { echo "$1"; bad=1; }
lychee --offline --include-fragments --no-progress "$D/**/*.md" || bad=1                       # every link and heading exists
markdownlint-cli2 --config "$(dirname "$0")/record.markdownlint.json" "$D/**/*.md" || bad=1    # well formed, no heading twice in a file
big=$(find "$D" -name '*.md' -size "+${KB}k" | tr "\n" " "); [ -z "$big" ] || no "Larger than $KB KB, split by subject: $big"
code() { ! git diff --quiet "$1...HEAD" -- . ':!*.md'; }; spec() { ! git diff --quiet "$1...HEAD" -- "$D"; }; says() { git log --format=%B "$2..HEAD" | grep -q "^$1: none (.\+)"; }
if code "$1" && ! spec "$1" && ! says Spec "$1"; then no "The code changed and $D didn't. Bring them together, or say in the commit message: Spec: none (<reason>)"; fi
if spec "$1" && ! code "$1" && ! says Code "$1"; then no "$D changed and the code didn't. Bring them together, or say in the commit message: Code: none (<reason>)"; fi
[ ! -e "$D/open.md" ] || no "$D/open.md has questions that the owner has to answer first"
# a commit that says `Spec: moved` only moves: the same sentences before and after, so nobody has to read it
text() { git grep -h '' "$1" -- "$D" ":!$D/README.md" | grep -v -e '^#' -e '^Holds in:' -e '^$' | sort; }
for c in $(git log --format=%H --grep='^Spec: moved' "$1..HEAD"); do [ "$(text "$c~1")" = "$(text "$c")" ] || no "$(git log -1 --format=%h "$c") says that it only moves, but changes sentences"; done
exit $bad
