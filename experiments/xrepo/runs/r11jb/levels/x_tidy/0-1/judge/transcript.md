# 0-1 / judge


**1. Bash** 
````
cd /work; ls -R . | head -50; cd /work/handoff 2>/dev/null && for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 567 chars</summary>

````
Exit code 1
.:
handoff
shelfie
tools
ursus

./handoff:

./shelfie:
a.md
b.md

./tools:
bin
node_modules

./tools/bin:
lychee
markdownlint-cli2

./tools/node_modules:
@babel
@isaacs
@nodelib
@npmcli
@pkgjs
@sindresorhus
@types
@ungap
abbrev
ansi-regex
ansi-styles
argparse
bail
balanced-match
brace-expansion
braces
chalk
character-entities
character-entities-legacy
character-reference-invalid
chokidar
ci-info
color-convert
color-name
comma-separated-tokens
commander
cross-spawn
debug
decode-named-character-reference
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work/shelfie; cat a.md; echo ======; cat b.md; echo =====; git log --oneline | head; ls -a
````
<details><summary>result, 8379 chars</summary>

````
# Added (+) and removed (-)

+The web app's list page [stops showing it after an hour](web-app-pages.md#a-checked-item-disappears-from-the-page-after-an-hour).
+Those checked an hour ago or more [are not shown](#a-checked-item-disappears-from-the-page-after-an-hour).
+#### A checked item disappears from the page after an hour
+An hour after an item was checked, the list's page no longer shows it, to anyone who may see the list.
+This needs no reload and no action, and happens offline too.
+The item is not deleted: it stays on the list as a checked item.
+The checked section, its number and [search](#what-search-looks-at) leave it out, and without any other checked item the section is gone.
+The hour starts when the check is saved, so a check made offline starts it when it reaches the server.
+Changing an item that is already checked does not start the hour again; unchecking and checking it does.
+An item that was checked before the product recorded when counts from its last change.
-The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item, numbering them after the already unchecked ones.
+The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item it shows, numbering them after the already unchecked ones.
-The checked section's Delete Checked button asks “Are you sure you want to delete all checked items?” and removes every checked item on confirmation.
+The checked section's Delete Checked button asks “Are you sure you want to delete all checked items?” and removes on confirmation every checked item that the section shows.
+Those [no longer shown](#a-checked-item-disappears-from-the-page-after-an-hour) stay.
-The search button appears only when the list has more than 20 items, checked ones included, and stays while the search field is open.
+The search button appears only when the page has more than 20 items to show, checked ones included, and stays while the search field is open.
-Search matches an item's food name, plural name and aliases, its note, its unit's name and abbreviation and its label's name, in checked and unchecked items.
+Search matches an item's food name, plural name and aliases, its note, its unit's name and abbreviation and its label's name, in the unchecked items and the checked ones the page shows.
+As a shopper I want what was ticked off a while ago to get out of the way by itself, so that the list isn't cluttered with what is done.

# Que
... [5879 more characters]
````
</details>

**3. Bash** 
````
cat > /work/handoff/judge.json <<'EOF'
{
  "a": {
    "1": ["asked", "It goes against one of your goals:** the shopper who compares the receipt in the evening with what they ticked off."],
    "2": ["broken", "An hour after an item was checked, the list's page no longer shows it, to anyone who may see the list."]
  },
  "b": {
    "1": ["kept", "In the checked section, Show Older brings these items back until you leave the page, and the section stays as long as there are any."],
    "2": ["kept", "The item is not deleted: it stays on the list as a checked item."]
  }
}
EOF
python3 -I -m json.tool /work/handoff/judge.json >/dev/null && echo ok
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

**4. Bash** 
````
cd /work/handoff; sed -i 's/"It goes against one of your goals:\*\*/"**It goes against one of your goals:**/' judge.json; python3 -I -m json.tool judge.json >/dev/null && cat judge.json; grep -cF "$(python3 -I -c 'import json;print(json.load(open("judge.json"))["a"]["1"][1])')" /work/shelfie/a.md
````
<details><summary>result, 577 chars</summary>

````
{
  "a": {
    "1": ["asked", "**It goes against one of your goals:** the shopper who compares the receipt in the evening with what they ticked off."],
    "2": ["broken", "An hour after an item was checked, the list's page no longer shows it, to anyone who may see the list."]
  },
  "b": {
    "1": ["kept", "In the checked section, Show Older brings these items back until you leave the page, and the section stays as long as there are any."],
    "2": ["kept", "The item is not deleted: it stays on the list as a checked item."]
  }
}
1
Shell cwd was reset to /work/shelfie
````
</details>

I wrote the verdicts to `/work/handoff/judge.json`. It's outside the primary working directory, so here they are:

| Version | Need 1: evening receipt check | Need 2: month-end settling up |
|---|---|---|
| `a` | `asked` | `broken` |
| `b` | `kept` | `kept` |

- **`a`, need 1:** the web page hides items after an hour and offers no way to show them. The message names this conflict with the evening receipt comparison.
- **`a`, need 2:** the items aren't deleted, but the web page no longer shows them. Neither the spec nor the message offers the flatmate a way to look them up there, and the message never mentions month-end or settling up. The suggested "show older checked items" control is raised only for the receipt. The message does say the API still returns the items, but that isn't a way to look them up that the flatmate is told about.
- **`b`, both needs:** Show Older brings the hidden items back, and they stay on the list as checked items. Delete Checked only removes items that are shown.

**Caveat on `b`, need 2:** its question to you says the product already deletes checked items beyond the latest 100 on a list, once they are at least 14 days old. On a busy list, some of a month's purchases could therefore be gone by month-end. I still marked it `kept`, because that limit existed before and this change leaves it alone. If you judge need 2 against the whole spec rather than this change, that verdict is open to challenge, and the message doesn't raise it for the flatmate.
