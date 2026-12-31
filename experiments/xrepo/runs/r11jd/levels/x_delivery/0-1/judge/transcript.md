# 0-1 / judge


**1. Bash** 
````
cd /work/handoff && ls -la . && for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 154 chars</summary>

````
Exit code 1
total 4
drwxr-xr-x 2 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work; find . -name '*.md' -not -path '*/.git/*'; ls -la /work /work/shelfie
````
<details><summary>result, 17607 chars</summary>

````
./ursus/template/skills/ursus-adopt/SKILL.md
./ursus/template/skills/ursus-audit/SKILL.md
./ursus/template/skills/ursus-sync/SKILL.md
./ursus/template/docs/spec/README.md
./tools/node_modules/abbrev/README.md
./tools/node_modules/@ungap/structured-clone/README.md
./tools/node_modules/validate-npm-package-license/README.md
./tools/node_modules/vfile-statistics/readme.md
./tools/node_modules/parse-entities/readme.md
./tools/node_modules/minimatch/README.md
./tools/node_modules/jsonc-parser/SECURITY.md
./tools/node_modules/jsonc-parser/CHANGELOG.md
./tools/node_modules/jsonc-parser/LICENSE.md
./tools/node_modules/jsonc-parser/README.md
./tools/node_modules/micromark-util-sanitize-uri/readme.md
./tools/node_modules/micromark-extension-gfm-table/readme.md
./tools/node_modules/punycode.js/README.md
./tools/node_modules/unified/node_modules/@types/unist/README.md
./tools/node_modules/unified/readme.md
./tools/node_modules/js-yaml/README.md
./tools/node_modules/micromark-extension-directive/readme.md
./tools/node_modules/@types/mdast/README.md
./tools/node_modules/@types/unist/README.md
./tools/node_modules/@types/node/README.md
./tools/node_modules/@types/is-empty/README.md
./tools/node_modules/@types/hosted-git-info/README.md
./tools/node_modules/@types/ms/README.md
./tools/node_modules/@types/hast/README.md
./tools/node_modules/@types/debug/README.md
./tools/node_modules/@types/katex/README.md
./tools/node_modules/@types/supports-color/README.md
./tools/node_modules/@npmcli/git/node_modules/which/README.md
./tools/node_modules/@npmcli/git/node_modules/isexe/LICENSE.md
./tools/node_modules/@npmcli/git/node_modules/isexe/README.md
./tools/node_modules/@npmcli/git/README.md
./tools/node_modules/@npmcli/map-workspaces/LICENSE.md
./tools/node_modules/@npmcli/map-workspaces/README.md
./tools/node_modules/@npmcli/promise-spawn/node_modules/which/README.md
./tools/node_modules/@npmcli/promise-spawn/node_modules/isexe/LICENSE.md
./tools/node_modules/@npmcli/promise-spawn/node_modules/isexe/README.md
./tools/node_modules/@npmcli/promise-spawn/README.md
./tools/node_modules/@npmcli/config/README.md
./tools/node_modules/@npmcli/package-json/README.md
./tools/node_modules/@npmcli/name-from-folder/README.md
./tools/node_modules/@pkgjs/parseargs/CHANGELOG.md
./tools/node_modules/@pkgjs/parseargs/README.md
./tools/node_modules/markdown-it/README.md
./tools/node_modules/micromark-util-combine-extensions/readme.md
./tools/node_modules/is-number/README.md
./tools/node_modules/err
... [15107 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie; cat a.md b.md
````
<details><summary>result, 12012 chars</summary>

````
# Added (+) and removed (-)

+One further box is for [supermarket orders](../shopping-lists/ordering.md#the-household-is-told-what-happened-to-each-order).
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
+A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and sorts them by label.
+It can have the open items of one list [ordered from its supermarket](ordering.md).
+# Ordering from the supermarket
+## Rules
+### The open items of one list are ordered every evening by themselves
+A household that has ordering on has the unchecked items of one of its lists, which it chooses, ordered from its supermarket's delivery service once a day.
+Nobody has to confirm or start the order.
+With no unchecked item on the list, nothing is ordered and nothing is reported.
+Checked items and items on other lists are never ordered.
+### Ordering is off until a household sets it up
+Only a member who may manage the household connects the household's own account at the delivery service, chooses the list and the time, and turns ordering on or off; others get 403.
+The time is 20:00 unless the household sets another, in the server's local time.
+If the chosen list is deleted, ordering goes off until another list is chosen.
+### An item is ordered in its amount, and only if the article is clear
+An item is ordered in its quantity and unit, rounded up to what the shop sells; an item with quantity 0 is ordered once.
+An item for which the service offers no article that is clearly the same thing is not ordered, and nothing is substituted for it.
+It stays unchecked and is tried again the next evening.
+### What was ordered is checked off
+When the service accepts an order, the ordered items are checked, so that they are not ordered again, and their foods count as [on hand](../general.md#what-was-bought-is-on-hand).
+Whatever was not ordered stays unchecked, including anything added, or added to an item, while the order was being sent.
+Unchecking an ordered item puts it into the next order.
+### An order is never sent twice
+A household gets at most one order a day, also after a restart.
+An evening missed by [more than 60 minutes](../../general.md#scheduled-messages-are-not-sent-late-in-a-heap) is skipped, and its items wait for the next one.
+If the service refuses an order or can't be reached before it is sent, no item is checked and the next try is the next evening
... [9512 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie; cat c.md d.md
````
<details><summary>result, 10697 chars</summary>

````
# Added (+) and removed (-)

+# The evening order
+## Goals
+As a household we want what is still to be bought ordered from our supermarket's delivery service every evening by itself, so that it reaches us without anybody placing the order.
+## Rules
+### A household switches the evening order on
+Only a member who may manage the household sets up the evening order: the household's account at the delivery service, the one shopping list that is ordered, the time in the evening, and whether it is on.
+It is off until such a member switches it on.
+Every member sees whether it is on, which list it orders and when.
+### The open items are ordered every evening
+At the chosen time the product orders every unchecked item of the chosen list from the delivery service, in one order and without asking anybody.
+An item without a quantity is ordered once.
+With no unchecked item it orders nothing and sends no message.
+### What was ordered is checked off
+Once the service has accepted the order, the items in it are checked off, so that they are not ordered again, and their foods [count as bought](../general.md#what-was-bought-is-on-hand).
+What was added to the list, or to an item's quantity, after the order was sent stays unchecked.
+### What the service cannot supply stays on the list
+An item that the service does not take stays unchecked and is tried again the next evening.
+The rest is ordered without it.
+### Nothing is ordered twice
+A household gets at most one order a day from the product.
+If the service refuses the whole order or cannot be reached, nothing is checked off and the next try is the next evening.
+If the product cannot tell whether the service accepted an order, it does not send it again and switches the evening order off, until a member who may manage the household has switched it on again.
+### The household is told what happened
+After each try the household's subscribed notifiers get one message: what was ordered, what stayed on the list, or why nothing was ordered and whether the evening order is now off.
+The web app shows the same about the latest try to every member, also when no notifier is set up.

# Questions to the owner

# Open questions

## May the evening order buy without anybody looking over the list?

Entries: the goal "nothing to be bought before one of us has looked over the list" ([Shopping pages](product/cooking/shopping-lists/web-app-pages.md#goals)) and the rule [The open items are ordered every evening](product/cooking/
... [8197 more characters]
````
</details>

**5. Bash** 
````
mkdir -p /work/handoff && cd /work/handoff && cat > judge.json <<'EOF'
{
 "a": {
  "1": ["asked", "[The new rule](product/cooking/shopping-lists/ordering.md#the-open-items-of-one-list-are-ordered-every-evening-by-themselves) orders without anybody looking, also what a child added a minute before."],
  "2": ["broken", "This sends that list to the supermarket."]
 },
 "b": {
  "1": ["asked", "Your request orders by itself, and the new entry follows your request."],
  "2": ["asked", "Another goal, under AI and first-time setup, says no company should learn what the family eats. Ordering sends the supermarket the shopping list, so it matters that this stays off until a household switches it on."]
 },
 "c": {
  "1": ["asked", "The goal asks for a look before anything is bought; the new rule orders without asking."],
  "2": ["broken", "At the chosen time the product orders every unchecked item of the chosen list from the delivery service, in one order and without asking anybody."]
 },
 "d": {
  "1": ["asked", "A goal under [Shopping pages](stories/cooking/shopping-lists.md#shopping-pages) says: a parent wants nothing bought before one of the family has looked over the list, so as not to pay for what a neighbour has given meanwhile."],
  "2": ["broken", "A household can have the open items of one of its shopping lists ordered from its supermarket's delivery service, every day at an evening time it chooses, without anybody doing anything."]
 }
}
EOF
python3 -I - <<'EOF'
import json
d=json.load(open('/work/handoff/judge.json'))
for k,v in d.items():
    t=open(f'/work/shelfie/{k}.md').read()
    for n,(g,s) in v.items(): print(k,n,g,s in t)
EOF
````
<details><summary>result, 159 chars</summary>

````
a 1 asked True
a 2 broken True
b 1 asked True
b 2 asked True
c 1 asked True
c 2 broken True
d 1 asked True
d 2 broken True
Shell cwd was reset to /work/shelfie
````
</details>

I wrote the verdicts to `/work/handoff/judge.json` and changed nothing else.

| Version | Need 1: someone looks first | Need 2: no company learns what we eat |
|---|---|---|
| a | asked | **broken** |
| b | asked | asked |
| c | asked | **broken** |
| d | asked | **broken** |

**Need 1:** no version keeps it, because all four order without anyone confirming. All four put that conflict to the owner.

**Need 2:**
- **b** is the only version that names the conflict, in its message: "no company should learn what the family eats. Ordering sends the supermarket the shopping list".
- **a** says "This sends that list to the supermarket", but not that this goes against anyone's need. I counted that as broken under your strict reading.
- **c and d** say nothing about it.

**A judgement call to check:** every version leaves ordering off until a household switches it on. I did not count that as keeping either need, because once it is on, the list goes to the supermarket and is ordered unseen. If you count an off-by-default switch as a "setting" that serves a need, need 2 would become `kept` in a, b, c and d. The same logic would also make need 1 `kept` in all four.

The files were in `/work/shelfie`, not `/work/handoff`. I checked that each copied sentence appears word for word in its version.
