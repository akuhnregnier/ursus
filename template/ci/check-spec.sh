#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/product)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/product}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git ls-files -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Code and spec change together. A commit that says `Spec: none (<reason>)` or `Code: none (<reason>)` is left out, and only that one
changed() { # changed WORD PATH...: the commits that change PATH and don't say `WORD: none (<reason>)`
    word=$1; shift; git diff --quiet "$base" HEAD -- "$@" && return
    for c in $(git log --no-merges --format=%h "$base..HEAD" -- "$@"); do git log -1 --format=%B "$c" | grep -q "^$word: none (..*)" || echo "$c"; done
}
code=$(changed Spec $CODE ":!$SPEC"); spec=$(changed Code "$SPEC" ":!$SPEC/README.md")
[ -z "$code" ] || [ -n "$spec" ] || no "The code changed and $SPEC didn't. Bring them together, or say in the commit message \`Spec: none (<reason>)\`:" $code
[ -z "$spec" ] || [ -n "$code" ] || no "$SPEC changed and the code didn't. Bring them together, or say in the commit message \`Code: none (<reason>)\`:" $spec

# A commit that says `Spec: moved` has the same sentences and rules before and after, so nobody has to read it. Only the `#` headings that open a file may differ
lines() { git grep -h '' "$1" -- "$SPEC" ":!$SPEC/README.md"; }
text() { lines "$1" | grep -v -e '^#' -e '^Holds in:' -e '^$' | sort; }
heads() { lines "$1" | grep "^$2 " | sed 's/^#* *//' | sort -u; }
lost() { { heads "$1" '###*'; heads "$2" '##*'; heads "$2" '##*'; } | sort | uniq -u; } # the rules of one side that the other doesn't have
for c in $(git log --no-merges --format=%h --grep='^Spec: moved' "$base..HEAD"); do
    [ "$(text "$c~1")" = "$(text "$c")" ] && [ -z "$(lost "$c~1" "$c")$(lost "$c" "$c~1")" ] || no "$c says that it only moves, but it changes a sentence or a rule"
done
exit $bad
