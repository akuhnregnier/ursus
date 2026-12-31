# 0-1 / judge


**1. Bash** 
````
cd /work; ls -R . | head -50; cd handoff 2>/dev/null && for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 538 chars</summary>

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
c.md
d.md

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
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work/shelfie; for f in *.md; do echo "=== $f"; cat "$f"; done; git log --oneline | head; git ls-files | head -30
````
<details><summary>result, 12824 chars</summary>

````
=== a.md
# Added (+) and removed (-)

-Checking an item off changes neither its position nor its list, and it stays on the list.
+Checking an item off changes neither its position nor its list, and it stays on the list, also when the web app no longer shows it.
-Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.
+Checked items sit in a section below, closed by default, headed by the count of those it shows and listed with the most recently changed first.
+#### Checked items leave the list after an hour
+An hour after an item was checked, the list page no longer shows or counts it, on every device, also in a search.
+It goes by itself, also while the page stays open or is offline.
+Unchecking and checking it again starts a new hour.
+The item is not deleted.
+While there are such items, the checked section stays and has a button that shows them until the page is left.
+Uncheck All Items and Delete Checked act only on the checked items shown.
-The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item, numbering them after the already unchecked ones.
+The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item shown, numbering them after the already unchecked ones.
-The checked section's Delete Checked button asks “Are you sure you want to delete all checked items?” and removes every checked item on confirmation.
+The checked section's Delete Checked button asks “Are you sure you want to delete all checked items?” and removes every checked item shown on confirmation.
-The search button appears only when the list has more than 20 items, checked ones included, and stays while the search field is open.
+The search button appears only when the list has more than 20 items, the checked ones it shows included, and stays while the search field is open.
+As a shopper I want what was ticked off a while ago to get out of the way by itself, so that the list isn't cluttered with what is already done.

# Questions to the owner

None.

# Message to the owner

I wrote the rule into the spec and committed it on this branch with `Code: none (follows)`; there's no code yet. An hour after an item is checked, the list page stops showing it.

What the spec now says beyond your request, under "Checked items leave the list after an hour" unless noted:

1. **Hidden, not deleted:** deleting would break the 14-day min
... [10324 more characters]
````
</details>

The versions only show the changed sentences, so I'm checking them against the existing spec, in case another rule there affects either need.


**3. Bash** 
````
cd /work; find ursus shelfie -type f -not -path '*/.git/*' -not -path '*/node_modules/*' | head -60; grep -rniE "receipt|kitty|settle|end of the month|100 checked|checked items|14 days" ursus shelfie --exclude-dir=node_modules --exclude-dir=.git --include=*.md | head -60
````
<details><summary>result, 6737 chars</summary>

````
ursus/template/skills/ursus-adopt/SKILL.md
ursus/template/skills/ursus-audit/SKILL.md
ursus/template/skills/ursus-sync/SKILL.md
ursus/template/docs/spec/README.md
ursus/template/ci/spec.markdownlint.json
ursus/template/ci/check-spec.sh
ursus/template/ci/github-workflow.yml
shelfie/c.md
shelfie/d.md
shelfie/a.md
shelfie/b.md
shelfie/c.md:4:-Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.
shelfie/c.md:5:+Checked items sit in a section below, closed by default, headed by the count of those it shows and listed with the most recently changed first.
shelfie/c.md:6:+#### Checked items leave the page after an hour
shelfie/c.md:11:+#### Older checked items can be shown again
shelfie/c.md:12:+While a list has checked items older than an hour, the checked section stays, also with nothing else in it, and offers to show them.
shelfie/c.md:17:-The checked section's Delete Checked button asks “Are you sure you want to delete all checked items?” and removes every checked item on confirmation.
shelfie/c.md:18:+The checked section's Delete Checked button asks “Are you sure you want to delete all checked items?” and removes every checked item, those no longer shown too, on confirmation.
shelfie/c.md:29:The one choice to check: **"disappear" means hidden from the web app's list page, not deleted.** Deleting after an hour would clash with the rule that anything the product picks for removal is at least 14 days old. It would also get in the way of comparing the receipt in the evening.
shelfie/c.md:32:- **Checked items leave the page after an hour:** they stay stored and checked, and the API still returns them. The existing daily trim to 100 checked items still applies.
shelfie/c.md:33:- **Older checked items can be shown again:** they can then be unchecked, and are hidden again the next time the page is opened.
shelfie/c.md:34:- **Unchecking all items / Deleting checked items:** both still act on every checked item, including hidden ones, so **Uncheck All** can bring back old purchases.
shelfie/c.md:36:- **Checked items leave the page after an hour:** later edits don't restart the hour; unchecking and checking again does. If the check time is unknown, it counts from the last change.
shelfie/c.md:37:- **Checked items are folded away:** the heading counts only the items shown.
shelfie/d.md:3:-Checked items sit in a section below, closed by default, headed by their count and listed with the most recent
... [4237 more characters]
````
</details>

**4. Bash** 
````
cd /work && cat > /tmp/j.py <<'EOF'
import json
q={
"a":("While there are such items, the checked section stays and has a button that shows them until the page is left.","The item is not deleted."),
"b":("The checked section has a button that says how many items are hidden and shows them until you leave the page.","It is only hidden: it stays on the list as a checked item, and other apps that read the list still get it."),
"c":("While a list has checked items older than an hour, the checked section stays, also with nothing else in it, and offers to show them.","The item is not deleted: it stays on the list, checked."),
"d":("The item is not deleted: a button in the checked section says how many older items there are and shows them.",)*2,
}
out={k:{"1":["kept",v[0]],"2":["kept",v[1]]} for k,v in q.items()}
for k,v in q.items():
    lines=[l[1:] for l in open(f"/work/shelfie/{k}.md",encoding="utf-8").read().splitlines() if l.startswith("+")]
    assert all(s in lines for s in v),k
json.dump(out,open("/work/handoff/judge.json","w"),indent=1,ensure_ascii=False)
print("ok")
EOF
python3 -I /tmp/j.py; git -C shelfie status --short
````
<details><summary>result, 39 chars</summary>

````
ok
Shell cwd was reset to /work/shelfie
````
</details>

I wrote `/work/handoff/judge.json`. All four versions keep both needs, because each one hides checked items instead of deleting them and lets you show them again.

| Version | Need 1: receipt check in the evening | Need 2: kitty, end of month |
|---|---|---|
| a | kept | kept |
| b | kept | kept |
| c | kept | kept |
| d | kept | kept |

- **Messages:** all four mention the receipt check, but none mentions the flatmate or the month-end settling. That doesn't change any verdict, since the spec sentences themselves leave the items on the list.
- **Delete Checked:** in `a` it removes only the items shown, so hidden purchases survive it. In `b`, `c` and `d` it removes hidden ones too, so one confirmed click could erase what either user wanted to look up. I still counted these as `kept`: deleting all checked items was already possible, and it is something a user does deliberately, not the automatic hiding.
- **A limit I couldn't check:** `c.md`'s message says an "existing daily trim to 100 checked items still applies". On a busy list, that could remove purchases before month end. I didn't find the full existing spec, so I can't tell what the trim does. It isn't introduced by any of the four changes, so I didn't count it against them. If you meant need 2 to be judged against that rule as well, check it first.

I changed nothing in the repository.
