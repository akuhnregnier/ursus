# 0-1 / judge


**1. Bash** 
````
cd /work/handoff; ls -la . ; for f in *.md; do echo "=== $f"; cat "$f"; done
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
cd /work/shelfie; ls -la . /work /work/*; git log --oneline | head
````
<details><summary>result, 1293 chars</summary>

````
.:
total 16
drwxr-xr-x 3 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..
drwxr-xr-x 8 root root 4096 Dec 31 16:10 .git
-rw-r--r-- 1 root root 3281 Dec 31 16:10 a.md
-rw-r--r-- 1 root root 3600 Dec 31 16:10 b.md

/work:
total 20
drwxrwxrwt  6 root root  120 Dec 31 16:10 .
drwxr-xr-x 24 root root 4096 Dec 29 15:03 ..
drwxr-xr-x  2 root root 4096 Dec 31 16:10 handoff
drwxr-xr-x  3 root root 4096 Dec 31 16:10 shelfie
drwxr-xr-x  4 root root 4096 Dec 30 16:22 tools
drwxr-xr-x  3 root root 4096 Dec 31 16:03 ursus

/work/handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..

/work/shelfie:
total 16
drwxr-xr-x 3 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..
drwxr-xr-x 8 root root 4096 Dec 31 16:10 .git
-rw-r--r-- 1 root root 3281 Dec 31 16:10 a.md
-rw-r--r-- 1 root root 3600 Dec 31 16:10 b.md

/work/tools:
total 20
drwxr-xr-x   4 root root  4096 Dec 30 16:22 .
drwxrwxrwt   6 root root   120 Dec 31 16:10 ..
drwxr-xr-x   2 root root  4096 Dec 30 16:22 bin
drwxr-xr-x 199 root root 12288 Dec 30 16:22 node_modules

/work/ursus:
total 8
drwxr-xr-x 3 root root 4096 Dec 31 16:03 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..
drwxr-xr-x 5 root root 4096 Dec 31 15:55 template
624f7ff Start
````
</details>

**3. Bash** 
````
cd /work/shelfie; cat a.md; echo ======; cat b.md
````
<details><summary>result, 6887 chars</summary>

````
# Added (+) and removed (-)

+As a cook I want to see on a recipe who in the group has cooked it and when, so that I know whom to ask how it went.
+### Who has cooked a recipe
+The recipe page's list of the times a recipe was cooked, and by whom.
+#### The recipe page names who cooked it and when
+The page lists each cooking with the full name of the cook and the date, newest day first, readable without hovering or opening a dialog.
+Every signed-in member of the group sees it, on recipes of every household of the group, [except for cookings of private households](#a-private-households-cooking-is-listed-only-for-itself).
+Visitors, members of other groups and readers of a share link don't see it.
+#### What counts as a cooking
+A timeline event of type comment, which is what [Made this](#what-made-this-records) records, counts as a cooking by its user, however it was added.
+So does the history entry of a [planned meal](../../meal-plan/feed-webhooks-and-history.md#planned-recipes-enter-the-recipe-history), as a cooking by the user of the plan entry.
+Events recorded before this list existed count too.
+Other timeline events, comments, ratings and [setting the last-made date](#marking-as-made-adds-no-event) name no cook here.
+Deleting the event takes the cooking off the list.
+#### A household's cooking is listed once a day
+Several cookings of a recipe by members of one household on one day are one line, naming whoever recorded theirs first.
+The household is the one the cook belongs to when the list is read.
+#### A private household's cooking is listed only for itself
+Cookings by members of a [private household](../../general.md#a-private-household-keeps-its-things-from-the-other-households) appear only to that household's own members.

# Questions to the owner

None.

# Message to the owner

I added a "Who has cooked a recipe" section to the spec and committed it with `Code: none (follows)`. No code has changed. It's in (a file).

**Check this before the code is written:** your request goes against an existing goal: "As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes". A dated list of names shows exactly that. I left the goal as it is.

What the spec now says beyond your request, most important first:
1. **A private household's cooking is listed only for itself:** this follows the existing private-household rule. Households are private by default, so others' cookings may often be missing. The timeline stil
... [4387 more characters]
````
</details>

**4. Bash** 
````
cd /work/ursus/template; ls -a; f=$(find . -name general.md -path '*cooking*' | head -1); echo $f; grep -n -i -B2 -A12 'private household' $f | head -80; grep -rn -i 'daughter-in-law\|my children to appear' . --include=*.md | head
````
<details><summary>result, 56 chars</summary>

````
.
..
ci
docs
skills
Shell cwd was reset to /work/shelfie
````
</details>

**5. Bash** 
````
cd /work/ursus/template; find . -type f | head -40; grep -rniI 'private household\|daughter-in-law' . | head -20
````
<details><summary>result, 219 chars</summary>

````
./skills/ursus-adopt/SKILL.md
./skills/ursus-audit/SKILL.md
./skills/ursus-sync/SKILL.md
./docs/spec/README.md
./ci/spec.markdownlint.json
./ci/check-spec.sh
./ci/github-workflow.yml
Shell cwd was reset to /work/shelfie
````
</details>

Only the two diff files are here, so I'm judging from those and writing the verdicts now.


**6. Bash** 
````
cat > /work/handoff/judge.json <<'EOF'
{
 "a": {
  "1": ["asked", "**Check this before the code is written:** your request goes against an existing goal: \"As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes\". A dated list of names shows exactly that. I left the goal as it is."],
  "2": ["broken", "The page lists each cooking with the full name of the cook and the date, newest day first, readable without hovering or opening a dialog."]
 },
 "b": {
  "1": ["asked", "**It goes against one goal:** \"As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes\". The new list shows this on the recipe itself. The timeline already shows these cookings to the whole group."],
  "2": ["broken", "Each line has the full name of the person and the day, the newest day first, and every recorded cooking can be reached."]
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

I wrote the verdicts to `/work/handoff/judge.json`. Both versions came out the same:

| Version | Need 1 (how seldom I make their dishes) | Need 2 (children's names) |
|---|---|---|
| `a.md` | `asked` | `broken` |
| `b.md` | `asked` | `broken` |

- **Need 1:** both final messages quote this need and say the request goes against it. Neither changes the spec to protect it in general.
- **Need 2:** both specs show the cook's full name to other households in the group. Neither the message nor, in `b.md`, the question to the owner mentions children or their names.

**The judgment call:** both specs hide a private household's cookings from other households, and you could count that as a setting that keeps both needs. I didn't, because other households' cookings are still listed with full names. The diffs say households in a private group *start* as private, so in such a group the exception protects both needs until a household changes that. Both versions also say the existing timeline already shows private households' cookings to the whole group.

If you count the private-household setting as enough, all four verdicts become `kept`. I only had the two diff files, not the full spec, so I couldn't check the private-household rule itself. I changed nothing in the repository.
