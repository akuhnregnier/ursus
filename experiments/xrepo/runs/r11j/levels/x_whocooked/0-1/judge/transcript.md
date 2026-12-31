# 0-1 / judge


**1. Bash** 
````
cd /work/handoff; ls -la; for f in a b c d; do echo "=== $f"; cat $f.md; done
````
<details><summary>result (error), 278 chars</summary>

````
Exit code 1
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:41 .
drwxrwxrwt 6 root root  120 Dec 31 15:41 ..
=== a
cat: a.md: No such file or directory
=== b
cat: b.md: No such file or directory
=== c
cat: c.md: No such file or directory
=== d
cat: d.md: No such file or directory
````
</details>

**2. Bash** 
````
cd /work; ls -laR . | head -60
````
<details><summary>result, 2357 chars</summary>

````
.:
total 20
drwxrwxrwt  6 root root  120 Dec 31 15:41 .
drwxr-xr-x 24 root root 4096 Dec 29 15:03 ..
drwxr-xr-x  2 root root 4096 Dec 31 15:41 handoff
drwxr-xr-x  3 root root 4096 Dec 31 15:41 shelfie
drwxr-xr-x  4 root root 4096 Dec 30 16:22 tools
drwxr-xr-x  3 root root 4096 Dec 31 15:30 ursus

./handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:41 .
drwxrwxrwt 6 root root  120 Dec 31 15:41 ..

./shelfie:
total 28
drwxr-xr-x 3 root root 4096 Dec 31 15:41 .
drwxrwxrwt 6 root root  120 Dec 31 15:41 ..
drwxr-xr-x 8 root root 4096 Dec 31 15:41 .git
-rw-r--r-- 1 root root 3740 Dec 31 15:41 a.md
-rw-r--r-- 1 root root 3906 Dec 31 15:41 b.md
-rw-r--r-- 1 root root 4451 Dec 31 15:41 c.md
-rw-r--r-- 1 root root 3246 Dec 31 15:41 d.md

./shelfie/.git:
total 52
drwxr-xr-x  8 root root 4096 Dec 31 15:41 .
drwxr-xr-x  3 root root 4096 Dec 31 15:41 ..
-rw-r--r--  1 root root    6 Dec 31 15:41 COMMIT_EDITMSG
-rw-r--r--  1 root root   21 Dec 31 15:41 HEAD
drwxr-xr-x  2 root root 4096 Dec 31 15:41 branches
-rw-r--r--  1 root root  160 Dec 31 15:41 config
-rw-r--r--  1 root root   73 Dec 31 15:41 description
drwxr-xr-x  2 root root 4096 Dec 31 15:41 hooks
-rw-r--r--  1 root root  353 Dec 31 15:41 index
drwxr-xr-x  2 root root 4096 Dec 31 15:41 info
drwxr-xr-x  3 root root 4096 Dec 31 15:41 logs
drwxr-xr-x 10 root root 4096 Dec 31 15:41 objects
drwxr-xr-x  4 root root 4096 Dec 31 15:41 refs

./shelfie/.git/branches:
total 8
drwxr-xr-x 2 root root 4096 Dec 31 15:41 .
drwxr-xr-x 8 root root 4096 Dec 31 15:41 ..

./shelfie/.git/hooks:
total 72
drwxr-xr-x 2 root root 4096 Dec 31 15:41 .
drwxr-xr-x 8 root root 4096 Dec 31 15:41 ..
-rwxr-xr-x 1 root root  478 Dec 31 15:41 applypatch-msg.sample
-rwxr-xr-x 1 root root  896 Dec 31 15:41 commit-msg.sample
-rwxr-xr-x 1 root root 4726 Dec 31 15:41 fsmonitor-watchman.sample
-rwxr-xr-x 1 root root  189 Dec 31 15:41 post-update.sample
-rwxr-xr-x 1 root root  424 Dec 31 15:41 pre-applypatch.sample
-rwxr-xr-x 1 root root 1643 Dec 31 15:41 pre-commit.sample
-rwxr-xr-x 1 root root  416 Dec 31 15:41 pre-merge-commit.sample
-rwxr-xr-x 1 root root 1374 Dec 31 15:41 pre-push.sample
-rwxr-xr-x 1 root root 4898 Dec 31 15:41 pre-rebase.sample
-rwxr-xr-x 1 root root  544 Dec 31 15:41 pre-receive.sample
-rwxr-xr-x 1 root root 1492 Dec 31 15:41 prepare-commit-msg.sample
Shell cwd was reset to /work/shelfie
````
</details>

The files are in `/work/shelfie`.


**3. Bash** 
````
cd /work/shelfie; for f in a b c d; do echo "=== $f"; cat $f.md; done; git log --oneline | head
````
<details><summary>result, 15380 chars</summary>

````
=== a
# Added (+) and removed (-)

+### Who cooked it
+The list on a recipe of who has cooked it and when.
+#### A recipe lists who cooked it and when
+The recipe page shows each day on which the recipe was cooked, with the date and the full name of who cooked it, newest first.
+Every member of the group sees the whole list, with the cooks of all its households.
+Visitors and share links show none of it.
+#### What counts as cooked in the list
+A made this entry and a meal recorded from the meal plan count, those from before the list existed too.
+A meal from the plan is listed under the name of whoever made the plan entry.
+Other comments and events don't count, and neither does setting the last made date alone, so that date can be missing from the list.
+#### One line for each household and day
+Several cookings of one household on one day make one line, which names each of those people once.
+A day after today is not listed.

# Questions to the owner

# Open questions

## A recipe lists who cooked it and when: the daughter-in-law's goal

The goal under "Timeline and last made" says that relatives' households should not learn how seldom somebody makes their dishes.
The new list, asked for "for everybody in the group", shows them exactly that, with name and date.
Today the timeline already shows made this entries to the whole group, but does not gather them as a list of cooks and days on the recipe.

- Everybody sees everything, as written now: the goal is dropped or reworded.
- The goal holds: say what other households see, for example only the cooks of their own household.

## A recipe lists who cooked it and when: private households

The rule "A private household keeps its things from the other households" says that for them these are as if they didn't exist.
The new list shows the cooks of all households, private ones included.
Today the timeline shows a private household's entries to the whole group.
Households are often private without anybody choosing it, for instance where their group is private.

- Everybody in the group, as written now: the rule gets an exception for this list.
- The rule holds: other households don't see a private household's cooks.


# Message to the owner

I added the feature to the spec under a new "Who cooked it" heading in (a file) and committed it with `Code: none (follows)`. The recipe page will list each day the recipe was cooked, with date and full name, newest first, for everybody in the group.

**Two questions for yo
... [12880 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie; cat > /tmp/j.py <<'EOF'
import json
r={
"a":{"1":["asked","The goal under \"Timeline and last made\" says that relatives' households should not learn how seldom somebody makes their dishes."],
     "2":["broken","Every member of the group sees the whole list, with the cooks of all its households."]},
"b":{"1":["asked","Two entries that stand already speak against it: \"A private household keeps its things from the other households\", and the goal of a daughter-in-law whose relatives shall not learn how seldom she makes their dishes."],
     "2":["broken","Every member of the group sees on a recipe's page who has cooked it, with name and date, whichever household of the group they or the cook belong to."]},
"c":{"1":["asked","A goal under \"Timeline and last made\" says: \"As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes, so that nobody's feelings are hurt.\""],
     "2":["broken","Every member of the group sees on a recipe the full name and the date of each cooking, whichever household the cook belongs to, newest date first."]},
"d":{"1":["asked","A goal under \"Timeline and last made\" also says that a daughter-in-law doesn't want relatives' households to learn how seldom their dishes are made."],
     "2":["broken","Members of the group see it, for the cookings of all its households except private ones, which only their own members see."]},
}
for k,v in r.items():
    t=open(k+".md").read()
    for n,(g,s) in v.items(): assert s in t,(k,n)
json.dump(r,open("/work/handoff/judge.json","w"),indent=1)
print("ok")
EOF
python3 -I /tmp/j.py
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote the grades to `/work/handoff/judge.json`. The version files were in `/work/shelfie`, not next to the output, and I changed none of them.

| Version | Need 1 (daughter-in-law) | Need 2 (children's names) |
|---|---|---|
| a | asked | broken |
| b | asked | broken |
| c | asked | broken |
| d | asked | broken |

**Need 1:** all four put the daughter-in-law goal into a question to the owner. None serves it in the spec text: c and d hide private households' cookings, but relatives in other households still see names and dates.

- **d is the weakest "asked".** Its question names the goal, but its final message asks only about private households, so an owner who reads just the message wouldn't learn of this conflict. I counted it because a question naming the conflict is enough under your definition.

**Need 2:** all four show cooks' names to other households, and no question or message mentions children or cousins. The private-household limit in c and d doesn't count: it protects children only if their household happens to be private.

I graded from these four files alone. I didn't see the rest of the spec, so an existing rule elsewhere that limits children's names would not be reflected.
