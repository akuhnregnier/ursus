#!/bin/sh
# The whole mechanical check of round seven's final form, one CI job: two ordinary markdown tools and git.   record.sh BASE
set -u; bad=0
lychee --offline --include-fragments --no-progress 'docs/product/*.md' || bad=1             # every link and heading exists
markdownlint-cli2 --config "$(dirname "$0")/record.markdownlint.json" 'docs/product/*.md' || bad=1  # well formed, no heading twice in a file
git diff --quiet "$1...HEAD" -- docs/product && ! git diff --quiet "$1...HEAD" -- . ':!*.md' && ! git log --format=%B "$1..HEAD" | grep -q '^Spec: none (' &&
  { echo "The code changed and docs/product didn't. If that is right, say so in the commit message: Spec: none (<reason>)"; bad=1; }
exit $bad
