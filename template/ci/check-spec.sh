#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $0; sub(/^## */, "", h); sub(/ *$/, "", h); if (end || (h != a && h != b && h != "Appendix")) print FILENAME ":" FNR ": " $0; if (h == "Appendix") end = 1}' {} + 2>/dev/null; }
wrong="$(levels product Goals Rules)$(levels technical Constraints Decisions)$(levels glossary.md Terms Terms)"; [ -z "$wrong" ] || no "The only \`##\` headings are Goals and Rules in product/, Constraints and Decisions in technical/, Terms in glossary.md, and Appendix as the last one; entries stand below them: $wrong"
stray=$(find "$SPEC" -name '*.md' ! -path "$SPEC/product/*" ! -path "$SPEC/technical/*" ! -path "$SPEC/README.md" ! -path "$SPEC/glossary.md" ! -path "$SPEC/open.md"); [ -z "$stray" ] || no "Neither in product/ nor in technical/: $stray"

# The last line of every rule and constraint says how it is verified. A heading that only holds others needs none
unverified=$(find "$SPEC/product" "$SPEC/technical" -name '*.md' -exec awk '
    function finish(next_depth) { if (head != "" && !ok && (text || next_depth <= depth)) print file ": " head; head = ""; text = ok = 0 }
    FNR == 1 {finish(0); file = FILENAME; code = binds = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^#+ / {d = index($0, " ") - 1; finish(d); if (d == 2) binds = /^## +(Rules|Constraints) *$/; else if (binds && d > 2) {head = $0; depth = d}; next}
    binds && NF {text = 1; ok = !code && /^Verified by: ((unit test|integration test|end-to-end test|measurement|static check)(, (unit test|integration test|end-to-end test|measurement|static check))*(, manual check \([^)]*[^ )][^)]*\): .+)?|manual check \([^)]*[^ )][^)]*\): .+) *$/}
    END {finish(0)}' {} + 2>/dev/null)
[ -z "$unverified" ] || no "These don't end with a line such as \`Verified by: unit test\` (or integration test, end-to-end test, measurement, static check, or \`manual check (<why>): <what to look at>\`): $unverified"

# Every seam says first between which parts it stands
nobetween=$(find "$SPEC/technical/seams.md" -exec awk '/^ *(```|~~~)/ {code = !code} !code && /^#+ / {if (/^## /) binds = /^## +Constraints *$/; head = binds && /^###/ ? $0 : ""; next}
    head != "" && NF {if (code || !/^Between: [^ ].* -> [^ ]/) print head; head = ""}' {} + 2>/dev/null)
[ -z "$nobetween" ] || no "These seams don't start with a line such as \`Between: lists -> reminders, statistics\`: $nobetween"

# Something links to every part of an appendix, else nobody finds it. Headings and links are compared by their plain letters and digits
plain() { tr 'A-Z' 'a-z' | LC_ALL=C tr -cd 'a-z0-9\n'; }
linked=$(find "$SPEC" -name '*.md' -exec grep -oh ']([^)]*#[^)]*)' {} + | sed 's/.*#//' | plain)
parts=$(find "$SPEC" -name '*.md' ! -path "$SPEC/README.md" -exec awk 'FNR == 1 {code = part = 0} /^ *(```|~~~)/ {code = !code} !code && /^## / {part = /^## Appendix *$/; if (part) head = "Appendix"; next}
    part && !code && /^### / {head = substr($0, 5); print head; next} part && NF && head == "Appendix" {print head; head = ""}' {} + | sort -u)
lonely=$(echo "$parts" | while IFS= read -r p; do q=$(echo "$p" | plain); [ -z "$q" ] || echo "$linked" | grep -qx "$q" || echo "$p"; done); [ -z "$lonely" ] || no "No entry links to these parts of an appendix: $lonely"

# Code and spec change together. A commit that says `Spec: none (<reason>)` or `Code: none (<reason>)` is left out, and only that one
changed() { # changed WORD PATH...: the commits that change PATH and don't say `WORD: none (<reason>)`
    word=$1; shift; git diff --quiet "$base" HEAD -- "$@" && return
    for c in $(git log --no-merges --format=%h "$base..HEAD" -- "$@"); do git log -1 --format=%B "$c" | grep -q "^$word: none (..*)" || echo "$c"; done
}
code=$(changed Spec $CODE ":!$SPEC"); spec=$(changed Code "$SPEC" ":!$SPEC/README.md")
[ -z "$code" ] || [ -n "$spec" ] || no "The code changed and $SPEC didn't. Bring them together, or say in the commit message \`Spec: none (<reason>)\`:" $code
[ -z "$spec" ] || [ -n "$code" ] || no "$SPEC changed and the code didn't. Bring them together, or say in the commit message \`Code: none (<reason>)\`:" $spec

# A commit that says `Spec: moved` has the same sentences on the same levels, and the same entries, before and after, so nobody has to read it. Only the `#` headings that open a file and the paths in links may differ
lines() { git grep -h '' "$1" -- "$SPEC" ":!$SPEC/README.md" | awk '/^ *(```|~~~)/ {code = !code} code && /^#/ {$0 = " " $0} 1' | sed -E 's/\]\([^):#]*#/](#/g; s/\]\([^):#]*\/([^):#\/]*)\)/](\1)/g'; }
text() { lines "$1" | awk '/^# /{level=""} /^## /{level=$2} !/^#/ && NF {print level ": " $0}' | sort; }
heads() { lines "$1" | grep "^$2 " | sed 's/^#* *//' | sort -u; }
lost() { { heads "$1" '####*'; heads "$2" '##*'; heads "$2" '##*'; } | sort | uniq -u; } # the entries of one side that the other doesn't have
for c in $(git log --no-merges --format=%h --grep='^Spec: moved' "$base..HEAD"); do
    [ "$(text "$c~1")" = "$(text "$c")" ] && [ -z "$(lost "$c~1" "$c")$(lost "$c" "$c~1")" ] || no "$c says that it only moves, but it changes a sentence, an entry or its level"
done
exit $bad
