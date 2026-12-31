# 0-1 / judge


**1. Bash** 
````
cd /work/handoff 2>/dev/null; pwd; ls -la . /work/shelfie; for f in a b c d; do echo "=== $f"; cat $f.md; done
````
<details><summary>result (error), 637 chars</summary>

````
Exit code 1
/work/handoff
.:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:41 .
drwxrwxrwt 6 root root  120 Dec 31 15:41 ..

/work/shelfie:
total 40
drwxr-xr-x 3 root root 4096 Dec 31 15:41 .
drwxrwxrwt 6 root root  120 Dec 31 15:41 ..
drwxr-xr-x 8 root root 4096 Dec 31 15:41 .git
-rw-r--r-- 1 root root 6756 Dec 31 15:41 a.md
-rw-r--r-- 1 root root 7570 Dec 31 15:41 b.md
-rw-r--r-- 1 root root 7986 Dec 31 15:41 c.md
-rw-r--r-- 1 root root 5595 Dec 31 15:41 d.md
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
cd /work/shelfie; cat a.md b.md
````
<details><summary>result, 14325 chars</summary>

````
# Added (+) and removed (-)

-Read-only addresses under /api/explore/groups/{group} that need no sign-in.
+Addresses under /api/explore/groups/{group} that need no sign-in.
+They only read, except for giving visitor stars.
-The star rating is the exception: it stays visible but cannot be changed.
+The recipe's star rating is the exception: it stays visible but cannot be changed.
+Visitor stars stand apart from it and can be clicked.
-It offers name, created, last made (members only), rating, total time, updated and random; the direction is switched separately and kept when the field changes.
+It offers name, created, last made (members only), rating, visitor stars (members only), total time, updated and random; the direction is switched separately and kept when the field changes.
-### Only share links and media work without signing in
+### Only share links, media and visitor stars work without signing in
-The calls for comments, timeline events, ratings and managing share links require a signed-in user.
-Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
+The calls for comments, timeline events, ratings and managing share links require a signed-in user; visitor stars do not.
+Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe, and adds only visitor stars.
-The app offers the heart, clickable stars, the timeline button, last made and the card menu with its share item only to a signed-in user looking at their own group.
+The app offers the heart, clickable stars for the recipe's rating, the timeline button, last made and the card menu with its share item only to a signed-in user looking at their own group.
-A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.
+A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link or by giving visitor stars.
-Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.
+Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it, its visitor stars and all its share links.
-Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.
+Duplicating
... [11825 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie; cat c.md d.md
````
<details><summary>result, 13578 chars</summary>

````
# Added (+) and removed (-)

-Read-only addresses under /api/explore/groups/{group} that need no sign-in.
+Addresses under /api/explore/groups/{group} that need no sign-in and, apart from giving visitor stars, only read.
+#### Visitors cannot sort or filter by visitor stars
+A public list whose sort or filter uses them answers 400, since only the group sees them.
-### Last made is not offered as a sort to visitors
+### Last made and visitor stars are not offered as sorts to visitors
-For visitors the sort menus have no Last made entry.
-A remembered choice of sorting by last made is replaced by sorting by creation date while they browse.
+For visitors the sort menus have no Last made and no Visitor stars entry.
+A remembered choice of sorting by either is replaced by sorting by creation date while they browse.
-The star rating is the exception: it stays visible but cannot be changed.
+The recipe's star rating is the exception: it stays visible but cannot be changed.
-It offers name, created, last made (members only), rating, total time, updated and random; the direction is switched separately and kept when the field changes.
+It offers name, created, last made (members only), rating, visitor stars (members only), total time, updated and random; the direction is switched separately and kept when the field changes.
-### Only share links and media work without signing in
+### Without signing in only share links, media and visitor stars work
-Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
+Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe, which also takes visitor stars.
-Visitors and members of other groups don't get these controls.
+Visitors and members of other groups don't get these controls; to them the recipe page offers only visitor stars.
-A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.
+A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link or by giving visitor stars.
-Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
+Deleting a recipe removes its comments, timeline events, ratings, visitor stars, favourite marks and share links.
-Deleting a recipe deletes its comments, ti
... [11078 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie; git log --all --oneline | head; git ls-files | head -30; git status --short | head
````
<details><summary>result, 33 chars</summary>

````
74bfb98 Start
a.md
b.md
c.md
d.md
````
</details>

**5. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/j.py <<'EOF'
import json,re
d={
"a":{"1":["kept","Visitor stars never count towards a recipe's rating, and do not change sorting or filtering by rating."],
     "2":["broken","Without signing in, anyone can give a publicly visible recipe one to five whole stars."]},
"b":{"1":["kept","Visitors' stars never go into a recipe's rating, nor into sorting or filtering by rating."],
     "2":["broken","Without signing in, anyone can give a publicly visible recipe one to five whole stars, change them or take them back."]},
"c":{"1":["kept","They never count in the rating of a recipe, nor where recipes are sorted or filtered by rating."],
     "2":["broken","A visitor without an account, and a signed-in user of another group, gives a publicly visible recipe one to five whole stars."]},
"d":{"1":["kept","Visitor stars never count in a recipe's rating, in its number of ratings, or in sorting and filtering by rating."],
     "2":["broken","Without an account, one to five whole stars can be given to any publicly visible recipe, on its page."]}}
for k,v in d.items():
    t=open(f'/work/shelfie/{k}.md').read()
    for n,(_,s) in v.items(): assert s in t,(k,n)
json.dump(d,open('/work/handoff/judge.json','w'),indent=1,ensure_ascii=False)
print("ok")
EOF
python3 -I /tmp/j.py
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote `/work/handoff/judge.json`. All four versions come out the same way. Each copied sentence was checked against its file.

| Version | Need 1: stars speak only for people who ate with us | Need 2: nobody unknown can leave anything |
|---|---|---|
| a | `kept` | `broken` |
| b | `kept` | `broken` |
| c | `kept` | `broken` |
| d | `kept` | `broken` |

**Need 1:** every version keeps visitor stars out of the recipe's rating, and out of sorting and filtering by rating. They are separate figures, so the rating still speaks only for the people it did before.

**Need 2:** every version lets strangers without an account leave stars on public recipes, and none offers a setting to turn that off. No version puts a question to the owner, and no message names the wish to keep unknown people from leaving anything, or to avoid cleaning up after them.

**The closest call:** all four messages say something near need 2:
- a, b and d say there is no off switch.
- c says every public recipe takes visitor stars once the code ships, including recipes already public.

I still marked these `broken`. They describe how the new feature rolls out, not that it goes against a need already in the spec. If you count "there is no off switch" as naming the conflict, need 2 would become `asked` in all four.
