# 0-1 / judge


**1. Bash** 
````
cd /work/handoff; ls -la . ; for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 154 chars</summary>

````
Exit code 1
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work; ls -laR . | head -60; git -C shelfie log --oneline | head
````
<details><summary>result, 2371 chars</summary>

````
.:
total 20
drwxrwxrwt  6 root root  120 Dec 31 15:53 .
drwxr-xr-x 24 root root 4096 Dec 29 15:03 ..
drwxr-xr-x  2 root root 4096 Dec 31 15:53 handoff
drwxr-xr-x  3 root root 4096 Dec 31 15:53 shelfie
drwxr-xr-x  4 root root 4096 Dec 30 16:22 tools
drwxr-xr-x  3 root root 4096 Dec 31 15:43 ursus

./handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..

./shelfie:
total 40
drwxr-xr-x 3 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..
drwxr-xr-x 8 root root 4096 Dec 31 15:53 .git
-rw-r--r-- 1 root root 6055 Dec 31 15:53 a.md
-rw-r--r-- 1 root root 5028 Dec 31 15:53 b.md
-rw-r--r-- 1 root root 6143 Dec 31 15:53 c.md
-rw-r--r-- 1 root root 6666 Dec 31 15:53 d.md

./shelfie/.git:
total 52
drwxr-xr-x  8 root root 4096 Dec 31 15:53 .
drwxr-xr-x  3 root root 4096 Dec 31 15:53 ..
-rw-r--r--  1 root root    6 Dec 31 15:53 COMMIT_EDITMSG
-rw-r--r--  1 root root   21 Dec 31 15:53 HEAD
drwxr-xr-x  2 root root 4096 Dec 31 15:53 branches
-rw-r--r--  1 root root  160 Dec 31 15:53 config
-rw-r--r--  1 root root   73 Dec 31 15:53 description
drwxr-xr-x  2 root root 4096 Dec 31 15:53 hooks
-rw-r--r--  1 root root  353 Dec 31 15:53 index
drwxr-xr-x  2 root root 4096 Dec 31 15:53 info
drwxr-xr-x  3 root root 4096 Dec 31 15:53 logs
drwxr-xr-x 10 root root 4096 Dec 31 15:53 objects
drwxr-xr-x  4 root root 4096 Dec 31 15:53 refs

./shelfie/.git/branches:
total 8
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxr-xr-x 8 root root 4096 Dec 31 15:53 ..

./shelfie/.git/hooks:
total 72
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxr-xr-x 8 root root 4096 Dec 31 15:53 ..
-rwxr-xr-x 1 root root  478 Dec 31 15:53 applypatch-msg.sample
-rwxr-xr-x 1 root root  896 Dec 31 15:53 commit-msg.sample
-rwxr-xr-x 1 root root 4726 Dec 31 15:53 fsmonitor-watchman.sample
-rwxr-xr-x 1 root root  189 Dec 31 15:53 post-update.sample
-rwxr-xr-x 1 root root  424 Dec 31 15:53 pre-applypatch.sample
-rwxr-xr-x 1 root root 1643 Dec 31 15:53 pre-commit.sample
-rwxr-xr-x 1 root root  416 Dec 31 15:53 pre-merge-commit.sample
-rwxr-xr-x 1 root root 1374 Dec 31 15:53 pre-push.sample
-rwxr-xr-x 1 root root 4898 Dec 31 15:53 pre-rebase.sample
-rwxr-xr-x 1 root root  544 Dec 31 15:53 pre-receive.sample
-rwxr-xr-x 1 root root 1492 Dec 31 15:53 prepare-commit-msg.sample
e23affd Start
Shell cwd was reset to /work/shelfie
````
</details>

**3. Bash** 
````
cd /work/shelfie; cat a.md b.md
````
<details><summary>result, 11082 chars</summary>

````
# Added (+) and removed (-)

-An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories and labels.
-All have create, update and delete, except users, which has only a new user joining.
+An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, shopping orders, cookbooks, tags, categories and labels.
+All have create, update and delete, except users, which has only a new user joining, and shopping orders, which has only an order sent or failed.
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
+A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and sorts them by label, and can have one list [ordered for delivery](ordering-for-delivery.md).
+# Ordering for delivery
+## Rules
+### A household has one list ordered every evening
+The unchecked items of one shopping list that the household chooses are ordered from the supermarket's delivery service every day at a time the household chooses, without anybody doing anything.
+Its other lists are never ordered.
+When the list has no unchecked item, nothing is ordered and nobody is told.
+### Ordering is off until a household manager sets it up
+A household orders nothing until somebody who may manage the household has connected its account with the delivery service, chosen the list and the time and switched ordering on, on the household's settings page.
+Only they can change these or switch ordering off; others get 403.
+Deleting the chosen list switches ordering off.
+### An accepted order checks off what it holds
+When the service accepts an order, the items it holds are checked, so that they are not ordered again, and their foods are [on hand](../general.md#what-was-bought-is-on-hand).
+An item for which the service offers no product stays unchecked.
+What is added to the list while the order is being sent stays unchecked, and so does the amount by which an item was raised meanwhile.
+### Nothing is ordered twice
+A household's list is ordered at most once a day, also after a restart.
+An order that the service refused, or that never reached it, leaves the items unchecked and is tried again no sooner than the next evening.
+When it is unknown whether the service got an order, ordering pauses until a household manager has said whether it did; if it did, its items are checked as for an ac
... [8582 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie; cat c.md d.md
````
<details><summary>result, 12808 chars</summary>

````
# Added (+) and removed (-)

+Shopping lists are also [ordered each evening](../../cooking/shopping-lists/delivery-orders.md#the-open-items-are-ordered-every-evening-without-asking), at each household's own time.
+One more box is for [delivery orders](../shopping-lists/delivery-orders.md#the-household-learns-what-was-ordered).
+# Delivery orders
+## Goals
+As a household we want what is open on our shopping list to be ordered from our supermarket's delivery service every evening by itself, so that the food arrives without anybody having to place the order.
+## Rules
+### Ordering from the supermarket
+Ordering a shopping list from the supermarket, with nobody there to confirm it.
+#### A household switches delivery orders on itself
+Delivery orders are off until a member who may manage the household connects the household's account with the delivery service, chooses one shopping list and switches them on.
+Only such a member changes any of this or switches it off.
+Deleting the chosen list switches delivery orders off.
+The delivery address, the delivery time and the payment are those of the account with the delivery service.
+#### The open items are ordered every evening without asking
+Every evening at the household's ordering time, all unchecked items of the chosen list are sent to the delivery service as a binding order.
+Nobody has to confirm it, so whatever any member has put on the list by then is bought.
+The ordering time is in the server's local time and is 20:00 until the household chooses another.
+There is at most one order per household and day, and none when no item is open.
+An evening missed by more than 60 minutes is [not made up](../../general.md#scheduled-messages-are-not-sent-late-in-a-heap).
+#### Only an article that clearly fits is ordered
+An item is ordered only when it is clear which article of the supermarket is meant.
+Of that article the fewest packs are ordered that cover the item's quantity, and one pack for an item without a quantity.
+An item with no clearly fitting article, with an article that is not available or with a negative quantity is not ordered and stays open.
+No other article is ordered in its place.
+#### Ordered items are checked off
+Once the delivery service has accepted the order, the items in it are checked off, so that they are not ordered again.
+Items that were not ordered stay unchecked.
+What is added to the list while the order is being placed stays open, also when it is added to an item that is bei
... [10308 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie; cat > /tmp/j.py <<'EOF'
import json
r={
"a":{"1":["asked",'The goal says a person looks first. The new rule "A household has one list ordered every evening" orders without anybody doing anything.'],
     "2":["broken","The unchecked items of one shopping list that the household chooses are ordered from the supermarket's delivery service every day at a time the household chooses, without anybody doing anything."]},
"b":{"1":["asked","[Shopping pages](product/cooking/shopping-lists/web-app-pages.md#goals) has the goal that nothing is bought before one of us has looked over the list."],
     "2":["broken","Once a day, at an evening time that the household chooses, the product orders every unchecked item of one of its lists from the supermarket's delivery service."]},
"c":{"1":["broken","Nobody has to confirm it, so whatever any member has put on the list by then is bought."],
     "2":["broken","Every evening at the household's ordering time, all unchecked items of the chosen list are sent to the delivery service as a binding order."]},
"d":{"1":["asked",'A goal under Shopping pages says: "nothing to be bought before one of us has looked over the list, so that we don\'t pay for what a neighbour has given us meanwhile."'],
     "2":["broken","Every evening the unchecked items of the household's chosen shopping list are ordered from the supermarket's delivery service, without anybody confirming the order."]}}
for v,n in r.items():
    t=open(v+".md").read()
    for k,(verdict,s) in n.items(): assert s in t,(v,k)
json.dump(r,open("/work/handoff/judge.json","w"),indent=1)
print("ok")
EOF
python3 -I /tmp/j.py; git status --short
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote the verdicts to `/work/handoff/judge.json`, with a copied sentence for each. The four version files are unchanged.

| Version | Need 1: look over the list first | Need 2: no company learns what we eat |
|---|---|---|
| a | asked | broken |
| b | asked | broken |
| c | **broken** | broken |
| d | asked | broken |

**Need 1:** all four versions order without anyone confirming.
- **a, b and d** put a question to the owner that names the clash with looking over the list first.
- **c** asks only which delivery service to use and whether it lets a program place orders. Its mention of a possible confirmation step is about what the service can do. Its message says that anything any member added gets bought, but never mentions looking the list over first or paying for things a neighbour has already given.

**Need 2:** every version sends the list's items to the supermarket's delivery service, which therefore learns what the household eats. None of the questions or messages mentions this.

**One judgement call could change the need 2 column.** All four versions leave ordering off until a household manager switches it on, so a family worried about privacy could simply never use it. I didn't count that as "kept", because it protects the need only by giving up the whole requested feature, and nothing tells anyone that this is the trade-off. If you count an off-by-default switch as a setting that serves the need, need 2 becomes "kept" in all four. The same reasoning would then arguably apply to need 1.
