#!/bin/sh
# Every rule of template/ci/check-spec.sh in a small git repository: with the fault it is red and says why, without it green.   sh tests/check.sh
set -u
check=$(cd "$(dirname "$0")/../template/ci" && pwd)/check-spec.sh; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@localhost GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@localhost GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null
S=spec; P=$S/product
commit() { git add -A; git commit -qm "$1" ${2:+-m "$2"}; }
entry() { printf '\n### %s\n\n%s\n\nVerified by: %s\n' "$2" "$3" "${4:-unit test}" >> "$P/$1.md"; }
start() { # a project with a spec, on a branch `work`
    git init -q -b main; mkdir -p $P $S/technical src
    printf '# Spec\n\nHow it works.\n' > $S/README.md; printf '# The whole product\n\n## Rules\n' > $P/general.md; printf '# Orders\n\n## Goals\n\nAs a buyer I want to change my mind.\n\n## Rules\n' > $P/orders.md
    printf '# Everything technical\n\n## Constraints\n\n### It runs offline\n\nAlways.\n\nVerified by: static check\n\n## Decisions\n\n### Whole cents\n\nReason: sums.\n' > $S/technical/general.md; echo 1 > src/app; echo hello > README.md
    entry general "Prices are in euros" "No other currency."; entry orders "An order has an item" "An empty one is refused."; entry orders "Orders can be cancelled" "Until they are sent."
    commit start; git switch -qc work
}
try() { # try NAME green|red|stop "WHAT IT SAYS" COMMANDS: BASE and ENV may be set by the commands
    ( mkdir "$T/$1"; cd "$T/$1"; BASE=main; ENV=; start; eval "$4"
      out=$(env $ENV sh "$check" "$BASE" 2>&1); is=$?; case $2 in green) want=0;; red) want=1;; *) want=2;; esac
      if [ $is = $want ] && printf '%s' "$out" | grep -qF -- "$3"; then echo "ok   $1"; else echo "FAIL $1: exit $is, expected $want and \"$3\""; printf '%s\n' "$out" | sed 's/^/     /'; fi ) > "$T/$1.log" 2>&1 &
}
ignore='echo "{\"ignores\": [\"spec/**\"]}" > .markdownlint-cli2.jsonc; echo "exclude_path = [\"spec\"]" > lychee.toml; echo spec > .lycheeignore; echo spec/ > .gitignore; git add -f spec;'
code='echo 2 > src/app;'; spec='entry orders "Orders have a number" "It never changes.";'

try both            green "" "$code $spec commit both"
try one-after-other green "" "$code commit code; $spec commit spec"
try code-only       red "The code changed" "$code commit code"
try spec-only       red "spec changed and" "$spec commit spec"
try code-excused    green "" "$code commit typo 'Spec: none (typo)'"
try spec-excused    green "" "$spec commit words 'Code: none (wording)'"
try no-reason       red "The code changed" "$code commit typo 'Spec: none ()'"
try one-of-two      red "The code changed" "$code commit typo 'Spec: none (typo)'; echo 3 > src/app; commit more"
try excused-code    red "spec changed and" "$code commit typo 'Spec: none (typo)'; $spec commit spec"
try taken-back      green "" "$code commit code; echo 1 > src/app; commit back"
try no-code         green "" "echo bye > README.md; commit readme"
try instructions    green "" "echo More. >> $S/README.md; commit instructions"
try instructions-no-spec red "The code changed" "$code echo More. >> $S/README.md; commit both"
try own-code        red "The code changed" "echo bye > README.md; commit readme; ENV=CODE=README.md"
try one-folder      red "The code changed" "mkdir -p apps/web; echo 1 > apps/web/page; commit page; export CODE='apps/web :!*.md'"
try outside-folder  green "" "mkdir -p apps/web; echo 1 > apps/web/page; commit page; git branch -f main; echo x > other; echo x > apps/web/README.md; commit other; export CODE='apps/web :!*.md'"
try main-moved-on   green "" "$code $spec commit both; git switch -q main; echo x > src/other; commit other; git switch -q work; git merge -q --no-edit main"
try main-ahead      green "" "$code $spec commit both; git switch -q main; echo x > src/other; commit other; git switch -q work"

try merge-excused   green "" "$code commit refactor 'Spec: none (refactor)'; git switch -q main; echo x > src/other; commit other; git switch -q work; git merge -q --no-edit main"
try file-link       red "nowhere.md" "$code entry orders See '[x](nowhere.md)'; commit both"
try heading-link    red "general.md#gone" "$code entry orders See '[x](general.md#gone)'; commit both"
try own-settings-link  red "nowhere.md" "$ignore $code entry orders See '[x](nowhere.md)'; commit both"
try own-settings-twice red "MD024" "$ignore $code entry orders 'An order has an item' Again.; commit both"
try good-link       green "" "$code entry orders See '[x](general.md#prices-are-in-euros)'; commit both"
try twice           red "MD024" "$code entry orders 'An order has an item' Again.; commit both"
try table           green "" "$code printf '\n### Sizes\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\nVerified by: unit test\n' >> $P/orders.md; commit both"
try too-large       red "Larger than 20 KB" "$code i=0; while [ \$i -lt 700 ]; do echo 'A sentence of thirty letters..'; i=\$((i+1)); done >> $P/orders.md; commit both"
try larger-allowed  green "" "$code i=0; { printf '\n### Long\n\n'; while [ \$i -lt 700 ]; do echo 'A sentence of thirty letters..'; i=\$((i+1)); done; printf '\nVerified by: unit test\n'; } >> $P/orders.md; commit both; ENV=KB=40"
try own-level       red "The only" "$code printf '\n## Ideas\n\nMore.\n' >> $P/orders.md; commit both"
try decision-in-product red "The only" "$code printf '\n## Decisions\n\nRed.\n' >> $P/orders.md; commit both"
try rule-in-technical   red "The only" "$code printf '\n## Rules\n\nRed.\n' >> $S/technical/general.md; commit both"
try no-side         red "Neither in product/" "$code printf '# Notes\n' > $S/notes.md; commit both"
try no-technical    green "" "$code rm -r $S/technical; commit both"
try open-question   red "questions that the owner" "$code $spec printf '# Questions\n\nWhich?\n' > $S/open.md; commit both"

part="printf '\n## Appendix\n\n### Rates per country\n\n| a | b |\n|---|---|\n| 1 | 2 |\n' >> $P/orders.md;"; link="entry orders Taxes 'By [rate](#rates-per-country).';"
try appendix            green "" "$code $link $part commit both"
try appendix-technical  green "" "$code printf '\nSee [sizes](#sizes).\n\n## Appendix\n\n### Sizes\n\nOne.\n' >> $S/technical/general.md; commit both"
try appendix-elsewhere  green "" "$code entry general Taxes 'By [rate](orders.md#rates-per-country).'; $part commit both"
try appendix-unlinked   red "Rates per country" "$code $part commit both"
try appendix-plain      red "parts of an appendix: Appendix" "$code printf '\n## Appendix\n\nLoose.\n' >> $P/orders.md; commit both"
try appendix-not-last   red "Appendix as the last one" "$code $link $part printf '\n## Goals\n\nMore.\n' >> $P/orders.md; commit both"
try code-block          green "" "$code printf '\n### Format\n\n\`\`\`sh\n## no heading\n\`\`\`\n\nVerified by: unit test\n' >> $P/orders.md; commit both"
try glossary            green "" "$code printf '# Glossary\n\n## Terms\n\n### Buyer\n\nWho orders.\n' > $S/glossary.md; entry orders Who 'Every [buyer](../glossary.md#buyer).'; commit both"
try glossary-heading    red "Terms in glossary.md" "$code printf '# Glossary\n\n## Rules\n\n### Buyer\n\nWho orders.\n' > $S/glossary.md; commit both"
try glossary-term-gone  red "glossary.md#seller" "$code printf '# Glossary\n\n## Terms\n\n### Buyer\n\nWho orders.\n' > $S/glossary.md; entry orders Who 'Every [seller](../glossary.md#seller).'; commit both"

try verified-not        red "orders.md: ### Taxes" "$code printf '\n### Taxes\n\nIncluded.\n' >> $P/orders.md; commit both"
try verified-bare       red "orders.md: ### Taxes" "$code printf '\n### Taxes\n' >> $P/orders.md; commit both"
try verified-constraint red "general.md: ### It runs offline" "$code sed '/^Verified/d' $S/technical/general.md > x; mv x $S/technical/general.md; commit both"
try verified-in-between red "orders.md: ### Taxes" "$code printf '\n### Taxes\n\nVerified by: unit test\n\nIncluded.\n' >> $P/orders.md; commit both"
try verified-in-code    red "orders.md: ### Taxes" "$code printf '\n### Taxes\n\n\`\`\`text\nVerified by: unit test\n\`\`\`\n' >> $P/orders.md; commit both"
try verified-other-word red "orders.md: ### Taxes" "$code entry orders Taxes Included. 'visual inspection'; commit both"
try verified-by-name    red "orders.md: ### Taxes" "$code entry orders Taxes Included. 'unit test test_taxes'; commit both"
try verified-several    green "" "$code entry orders Taxes Included. 'unit test, end-to-end test, manual check (print): the receipt'; commit both"
try verified-manual     green "" "$code entry orders Taxes Included. 'manual check (taste): the receipt is easy to read'; commit both"
try verified-manual-why red "orders.md: ### Taxes" "$code entry orders Taxes Included. 'manual check: the receipt'; commit both"
try verified-manual-what red "orders.md: ### Taxes" "$code entry orders Taxes Included. 'manual check (taste)'; commit both"
try verified-nested     green "" "$code printf '\n### Taxes\n\n#### In shops\n\nIncluded.\n\nVerified by: unit test\n' >> $P/orders.md; commit both"
try verified-nested-not red "orders.md: #### In shops" "$code printf '\n### Taxes\n\n#### In shops\n\nIncluded.\n' >> $P/orders.md; commit both"

try seam               green "" "$code printf '# Seams\n\n## Constraints\n\n### A cancelled order is gone\n\nBetween: orders -> invoices, all\n\nAt once.\n\nVerified by: unit test\n\n## Decisions\n\n### One queue\n\nReason: order.\n' > $S/technical/seams.md; commit both"
try seam-nested        green "" "$code printf '# Seams\n\n## Constraints\n\n### Orders\n\n#### A cancelled order is gone\n\nBetween: orders -> invoices\nAt once.\n\nVerified by: unit test\n' > $S/technical/seams.md; commit both"
try seam-between-not   red "start with a line such as \`Between: lists -> reminders, statistics\`: ### A cancelled" "$code printf '# Seams\n\n## Constraints\n\n### A cancelled order is gone\n\nAt once.\n\nVerified by: unit test\n' > $S/technical/seams.md; commit both"
try seam-between-late  red "statistics\`: ### A cancelled" "$code printf '# Seams\n\n## Constraints\n\n### A cancelled order is gone\n\nAt once.\n\nBetween: orders -> invoices\n\nVerified by: unit test\n' > $S/technical/seams.md; commit both"
try seam-one-side      red "statistics\`: ### A cancelled" "$code printf '# Seams\n\n## Constraints\n\n### A cancelled order is gone\n\nBetween: orders ->\n\nVerified by: unit test\n' > $S/technical/seams.md; commit both"
try seam-in-code       red "statistics\`: ### A cancelled" "$code printf '# Seams\n\n## Constraints\n\n### A cancelled order is gone\n\n\`\`\`text\nBetween: orders -> invoices\n\`\`\`\n\nVerified by: unit test\n' > $S/technical/seams.md; commit both"
try web-link            green "" "$code entry orders Taxes 'See [the law](https://ursus.invalid/law).'; commit both"

move="mkdir $P/sales; { printf '# Orders in the shop\n\n'; sed -n '3,\$p' $P/orders.md; } > $P/sales/shop.md; rm $P/orders.md;"
moved="'Spec: moved
Code: none (moved)'"
try move            green "" "$move commit split $moved"
try move-sentence   red "only moves" "$move sed 's/Until they/Before they/' $P/sales/shop.md > x; mv x $P/sales/shop.md; commit split $moved"
try move-drops      red "only moves" "$move sed '/^Until they/d' $P/sales/shop.md > x; mv x $P/sales/shop.md; commit split $moved"
try move-rule       red "only moves" "$move sed 's/can be cancelled/are final/' $P/sales/shop.md > x; mv x $P/sales/shop.md; commit split $moved"
try move-level      red "only moves" "sed '/It runs offline/,/Verified/d' $S/technical/general.md > x; printf '\n### It runs offline\n\nAlways.\n\nVerified by: static check\n' >> x; mv x $S/technical/general.md; commit split $moved"
linked="entry orders Taxes 'By [rate](#rates-per-country), in [euros](general.md#prices-are-in-euros).'; $part commit links 'Code: none (links)';"; fix="sed 's/(general.md/(..\/general.md/' $P/sales/shop.md > x; mv x $P/sales/shop.md;"
try move-links      green "" "$linked $move $fix commit split $moved"
try move-link-elsewhere red "only moves" "$linked $move sed 's/(general.md#prices-are-in-euros/(#orders-can-be-cancelled/' $P/sales/shop.md > x; mv x $P/sales/shop.md; commit split $moved"
try move-to-appendix red "only moves" "$linked $move $fix sed '/^Until they/d' $P/sales/shop.md > x; mv x $P/sales/shop.md; printf '\nUntil they are sent.\n' >> $P/sales/shop.md; commit split $moved"
try move-no-excuse  red "spec changed and" "$move commit split 'Spec: moved'"
try move-is-no-spec red "The code changed" "$move commit split $moved; $code commit code"

try unknown-base    stop "is unknown" "$code commit code; BASE=1111111111111111111111111111111111111111"
try empty-base      stop "is unknown" "$code commit code; BASE="
try no-common       stop "is unknown" "git switch -q --orphan other; mkdir -p $S src; echo '# S' > $S/README.md; echo 1 > src/app; commit other"
try shallow         stop "history is incomplete" "$code commit code; git clone -q --depth 1 file://\$PWD clone; cd clone; BASE=HEAD"
try no-spec         stop "there is no spec/README.md" "rm -r $S; commit gone"
try misspelled      stop "no file counts as code" "$code commit code; ENV=CODE=scr"
try elsewhere       red "docs/spec changed and" "mkdir docs; git mv $S docs/spec; commit move 'Code: none (moved)'; git branch -f main; printf '\n### More\n' >> docs/spec/product/orders.md; commit spec; ENV=SPEC=docs/spec"
for tool in lychee markdownlint-cli2; do mkdir "$T/no-$tool"; for p in sh git dirname node lychee markdownlint-cli2; do [ $p = $tool ] || ln -s "$(command -v $p)" "$T/no-$tool/$p"; done; done
try lychee-missing       stop "lychee is not installed" "ENV=PATH=$T/no-lychee"
try markdownlint-missing stop "markdownlint-cli2 is not installed" "ENV=PATH=$T/no-markdownlint-cli2"
wait
cat "$T"/*.log; n=$(cat "$T"/*.log | grep -c '^ok'); all=$(grep -c '^try ' "$0"); echo "$n of $all"; [ "$n" = "$all" ]
