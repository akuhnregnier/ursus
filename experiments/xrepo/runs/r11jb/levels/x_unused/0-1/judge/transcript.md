# 0-1 / judge


**1. Bash** 
````
cd /work/handoff 2>/dev/null; pwd; ls -la . /work/shelfie; for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 421 chars</summary>

````
Exit code 1
/work/handoff
.:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..

/work/shelfie:
total 24
drwxr-xr-x 3 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..
drwxr-xr-x 8 root root 4096 Dec 31 15:53 .git
-rw-r--r-- 1 root root 5075 Dec 31 15:53 a.md
-rw-r--r-- 1 root root 4305 Dec 31 15:53 b.md
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work/shelfie; cat a.md; echo "=================== B"; cat b.md
````
<details><summary>result, 9401 chars</summary>

````
# Added (+) and removed (-)

+The one exception is the [clean-up of recipes that nobody opens](writing-and-deleting.md#recipes-that-nobody-opens-for-a-year-are-deleted).
+As somebody whose family's collection keeps growing I want recipes that nobody uses any more to go by themselves, so that it doesn't fill up with dishes we have left behind.
+### Recipes that nobody opens for a year are deleted
+Once a day, every recipe that nobody has opened for 365 days is deleted, in every group and household, whoever owns it and also if it is locked.
+Nobody is asked or warned beforehand, and it cannot be undone.
+It goes as in a [deletion by hand](#deleting-recipes), with [everything added to it](../comments-ratings-sharing/general.md#deleting-a-recipe-or-a-user-takes-their-additions-along) and its [meal plan entries](../../meal-plan/feed-webhooks-and-history.md#deleting-a-recipe-or-a-user-removes-their-entries), past and planned.
+Each household gets one notification that names its recipes deleted that day.
+### What counts as opening a recipe
+A member of the group or a visitor opens a recipe by reading that one recipe, in the web app or through the API.
+Seeing it in a list or search, planning it, recording it as made or opening a dish that uses it as an ingredient does not count.
+Reading it [through a share link](../comments-ratings-sharing/share-links.md#reading-through-a-share-link-writes-nothing-on-the-recipe) does not count either.
+### The year without opening starts anew with a new recipe, the update and a restore
+A new recipe, a duplicate included, counts as opened when it is made.
+Every recipe that is there when the update with this clean-up is installed counts as opened on that day, and so does every recipe brought back by restoring a backup.
+Otherwise recipes would be deleted the first night, before anybody had a chance to open them.
+The one exception is the [daily clean-up of recipes that nobody opens](cooking/recipes/recipe-basics/writing-and-deleting.md#recipes-that-nobody-opens-for-a-year-are-deleted), which runs by itself.

# Questions to the owner

# Open questions

## Rarely cooked dishes, under Recipes that nobody opens for a year are deleted

A goal in [writing and deleting](product/cooking/recipes/recipe-basics/writing-and-deleting.md#goals) wants dishes made once every few years to be there when the day comes.
The new [rule](product/cooking/recipes/recipe-basics/writing-and-deleting.md#recipes-that-nobody-opens-for-a-year-are-deleted) de
... [6901 more characters]
````
</details>

**3. Bash** 
````
cat > /work/handoff/judge.json <<'EOF'
{
 "a": {
  "1": ["asked", "The new [rule](product/cooking/recipes/recipe-basics/writing-and-deleting.md#recipes-that-nobody-opens-for-a-year-are-deleted) deletes them for good, without warning, if nobody opens them in between."],
  "2": ["broken", "Once a day, every recipe that nobody has opened for 365 days is deleted, in every group and household, whoever owns it and also if it is locked."]
 },
 "b": {
  "1": ["asked", "A goal under Writing and deleting recipes wants dishes that are made every few years to still be there."],
  "2": ["asked", "Everything a family member who has died wrote down should stay as they left it."]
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

I wrote the verdicts to `/work/handoff/judge.json` and changed nothing else.

| Version | Need 1: rarely cooked dishes | Need 2: a dead member's writing |
|---|---|---|
| `a` | `asked` | `broken` |
| `b` | `asked` | `asked` |

Neither version keeps either need in the spec: both delete unopened recipes, locked ones included.

- **`a`, need 1:** the first open question names the goal and says the new rule deletes those dishes for good.
- **`a`, need 2:** neither the questions nor the message mentions a member who has died. The message's "everyone's comments, history, ratings…" is about what gets deleted along with a recipe, so under your strict test it doesn't count.
- **`b`, need 1:** the first question names dishes made every few years.
- **`b`, need 2:** only the message raises it, under "Goals this goes against". Neither question asks the owner about it, but your definition of `asked` accepts the message.
