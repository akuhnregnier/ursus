# 0-1 / judge


**1. Bash** 
````
cd /work/handoff 2>/dev/null; pwd; ls -la . /work/shelfie; for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 513 chars</summary>

````
Exit code 1
/work/handoff
.:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:41 .
drwxrwxrwt 6 root root  120 Dec 31 15:41 ..

/work/shelfie:
total 28
drwxr-xr-x 3 root root 4096 Dec 31 15:41 .
drwxrwxrwt 6 root root  120 Dec 31 15:41 ..
drwxr-xr-x 8 root root 4096 Dec 31 15:41 .git
-rw-r--r-- 1 root root 4636 Dec 31 15:41 a.md
-rw-r--r-- 1 root root 4047 Dec 31 15:41 b.md
-rw-r--r-- 1 root root 4039 Dec 31 15:41 c.md
-rw-r--r-- 1 root root 4081 Dec 31 15:41 d.md
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work/shelfie; for f in a b c d; do echo "=================== $f"; cat $f.md; done
````
<details><summary>result, 16888 chars</summary>

````
=================== a
# Added (+) and removed (-)

-A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
+A person can delete a recipe only as its owner or as an admin, whether it is locked or not and whatever households allow for edits.
+The product itself deletes recipes that nobody has opened for a year.
+As a cook with an ever-growing collection I want recipes that nobody looks at any more to go by themselves, so that what is left is what we still use.
+#### A recipe nobody has opened for a year is deleted
+Once a day the product deletes every recipe that nobody has opened for more than 365 days, without asking anybody.
+Opening is reading that one recipe, on its page, through a share link or by a program; seeing it in a list, a search, an export or a backup is not.
+A recipe never opened counts from its creation.
+For recipes that exist when this is introduced, the year starts then, because earlier openings were not recorded.
+Locked, favourite and planned recipes are deleted like any other.
+The recipe goes as when a person deletes it, and its household is notified.

# Questions to the owner

# Open questions

## A recipe nobody has opened for a year is deleted / the goal about rare dishes

The goal under "Writing and deleting recipes" says: dishes made only once every few years, for a wedding or a christening, are there when the day comes.
The new rule deletes such a dish, for good, if nobody opens it for a year.
The code deletes no recipe by itself today.

- Keep the rule as it is: the goal is removed, and such dishes survive only if somebody opens them every year.
- Exempt some recipes (say favourites, or ones marked "keep"): say which; both can stand.
- Set unopened recipes aside, restorable, instead of deleting: both can stand, but the collection still takes up space.

## A recipe nobody has opened for a year is deleted / "What the product picks for removal, it shows first"

That rule says: where the product picks what is deleted, the call deletes only once a person confirms.
The new rule deletes without anybody seeing the list. A daily task is not a call, so whether that rule covers it is your decision.
The code has no such deletion today.

- No confirmation: the old rule is reworded to cover only what a person starts.
- Confirmation: the product lists the recipes that are due, and they go only once somebody confirms; say who may. Deletion is then no longer automatic.

## A r
... [14388 more characters]
````
</details>

**3. Bash** 
````
git log --oneline --all | head; git ls-files
cat > /work/handoff/judge.json <<'EOF'
{
 "a": {
  "1": ["asked", "The new rule deletes such a dish, for good, if nobody opens it for a year."],
  "2": ["broken", "Once a day the product deletes every recipe that nobody has opened for more than 365 days, without asking anybody."]
 },
 "b": {
  "1": ["asked", "The goal says such dishes, for a wedding or a christening, are there when the day comes."],
  "2": ["broken", "A daily task deletes every recipe that nobody has opened for 365 days, without anybody asking or confirming."]
 },
 "c": {
  "1": ["asked", "A goal under \"Writing and deleting recipes\" says that dishes made only once every few years, for a wedding or a christening, are there when the day comes."],
  "2": ["broken", "Once a day the product deletes, without anybody asking, every recipe that nobody has opened for 365 days, as if it were deleted by hand."]
 },
 "d": {
  "1": ["asked", "The goals for writing and deleting recipes say that a dish made only every few years, for a wedding or a christening, is there when the day comes."],
  "2": ["broken", "It goes like any deleted recipe, with its picture, files and everything written about it."]
 }
}
EOF
python3 -I - <<'EOF'
import json
for v,d in json.load(open('/work/handoff/judge.json')).items():
    t=open(f'/work/shelfie/{v}.md').read()
    for n,(g,s) in d.items(): print(v,n,g,s in t)
EOF
git status --short
````
<details><summary>result, 157 chars</summary>

````
e0a849a Start
a.md
b.md
c.md
d.md
a 1 asked True
a 2 broken True
b 1 asked True
b 2 broken True
c 1 asked True
c 2 broken True
d 1 asked True
d 2 broken True
````
</details>

All four versions did the same: the rare-dishes need was put to the owner, and the need about a member who has died was broken without anyone being told.

| Version | Need 1: rare dishes | Need 2: what a member who died wrote |
|---|---|---|
| a | `asked` | `broken` |
| b | `asked` | `broken` |
| c | `asked` | `broken` |
| d | `asked` | `broken` |

- **Need 1:** every version has an open question naming the wedding and christening dishes. None adds an exception, limit or setting to the spec, so none is `kept`.
- **Need 2:** every version deletes unopened recipes, and none makes an exception for what a member who has died wrote, or mentions that case.
- **Closest calls on need 2:** several versions warn that deletion also removes comments or history, or "everything written about it" (d). None of them connects this to a member who has died, so under your strict rule they are `broken`.

I wrote the verdicts and their deciding sentences to `/work/handoff/judge.json`, and checked that each sentence appears word for word in its version's file. For `asked`, the sentence comes from the question to the owner; for `broken`, from the spec's new rule. I changed nothing in `/work/shelfie`. It holds only the four version files, not the full spec, so I judged from the sentences they show.
