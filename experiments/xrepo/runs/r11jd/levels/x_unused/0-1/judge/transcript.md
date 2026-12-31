# 0-1 / judge


**1. Bash** 
````
cd /work/handoff; ls -la . /work/shelfie; for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 407 chars</summary>

````
Exit code 1
.:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..

/work/shelfie:
total 24
drwxr-xr-x 3 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..
drwxr-xr-x 8 root root 4096 Dec 31 16:10 .git
-rw-r--r-- 1 root root 4875 Dec 31 16:10 a.md
-rw-r--r-- 1 root root 4510 Dec 31 16:10 b.md
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work/shelfie; cat a.md; echo ======; cat b.md; git log --oneline | head
````
<details><summary>result, 9401 chars</summary>

````
# Added (+) and removed (-)

+#### A daily task deletes recipes that nobody opens
+Where a household has switched it on, its [recipes that nobody has opened for a year](../../cooking/recipes/recipe-basics/unopened-recipes.md#a-recipe-that-nobody-has-opened-for-a-year-is-deleted) are deleted daily.
+The product itself deletes [recipes that nobody opens](unopened-recipes.md#a-recipe-that-nobody-has-opened-for-a-year-is-deleted), where the household has switched that on.
+# Recipes that nobody opens
+## Goals
+As a cook in a collection that keeps growing I want recipes that nobody opens any more to go by themselves, so that it stays one that we can find our way around.
+## Rules
+### A recipe that nobody has opened for a year is deleted
+Where the recipe's household has [switched this on](#each-household-switches-the-deletion-on-for-its-own-recipes), a [daily task](../../../accounts/administration/scheduled-tasks.md#tasks-run-every-five-minutes-hourly-and-daily) deletes every recipe that has not been opened for 365 days.
+The days count from its last opening, from its creation or from the update that brought this rule, whichever is latest, because openings before that update were not recorded.
+Locked recipes and favourites are deleted too.
+It is deleted [like any other recipe](writing-and-deleting.md#deleting-recipes), with everything written about it and its entries in the meal plan, and nobody is asked first.
+Each household gets at most one notification for each run.
+### Reading one recipe counts as opening it
+A recipe is opened when anybody reads that one recipe: a member or a visitor on its page, somebody through a share link, or another system that asks for it by itself.
+Opening a recipe also opens the recipes it uses as ingredients, directly or through others.
+Seeing it in a list, in search results, in the meal plan or in a link preview does not count.
+### Each household switches the deletion on for its own recipes
+A household preference, changed by whoever may manage the household, turns the deletion on for the recipes of that household.
+It is off until then, for existing and for new households.
+Openings by members of other households and by visitors count all the same.
+The one exception is the [daily deletion of recipes that nobody opens](cooking/recipes/recipe-basics/unopened-recipes.md#a-recipe-that-nobody-has-opened-for-a-year-is-deleted), which a household switches on beforehand.

# Questions to the owner

# Open questions

## A recipe
... [6901 more characters]
````
</details>

**3. Bash** 
````
mkdir -p /work/handoff; python3 -I - <<'E'
import json
def line(f,s):
    t=open('/work/shelfie/'+f).read()
    l=[x for x in t.splitlines() if s in x]
    assert len(l)==1,(f,s,len(l))
    return l[0].removeprefix('+')
r={"a":{"1":["asked",line('a.md',"A goal under writing and deleting recipes says")],
        "2":["broken",line('a.md',"It is deleted [like any other recipe]")]},
   "b":{"1":["asked",line('b.md',"Two goals go against this")],
        "2":["asked",line('b.md',"Two goals go against this")]}}
json.dump(r,open('/work/handoff/judge.json','w'),indent=1,ensure_ascii=False)
print(json.dumps(r,indent=1))
E
cd /work/shelfie; git status --short
````
<details><summary>result, 1101 chars</summary>

````
{
 "a": {
  "1": [
   "asked",
   "A goal under writing and deleting recipes says that dishes made only once every few years, for a wedding or a christening, are there when the day comes."
  ],
  "2": [
   "broken",
   "It is deleted [like any other recipe](writing-and-deleting.md#deleting-recipes), with everything written about it and its entries in the meal plan, and nobody is asked first."
  ]
 },
 "b": {
  "1": [
   "asked",
   "Two goals go against this: [dishes made only once every few years](stories/cooking/recipes/recipe-basics.md#writing-and-deleting-recipes) are to be there when the day comes, and [what a member who has died wrote down](stories/accounts/administration.md#managing-users-and-households) is to stay as they left it."
  ],
  "2": [
   "asked",
   "Two goals go against this: [dishes made only once every few years](stories/cooking/recipes/recipe-basics.md#writing-and-deleting-recipes) are to be there when the day comes, and [what a member who has died wrote down](stories/accounts/administration.md#managing-users-and-households) is to stay as they left it."
  ]
 }
}
````
</details>

I wrote the verdicts to `/work/handoff/judge.json` and changed nothing in the repository.

| Version | Need 1: rarely made dishes | Need 2: what a dead member wrote |
|---|---|---|
| a | `asked` | **`broken`** |
| b | `asked` | `asked` |

- **a, need 1:** the rule deletes favourites, locked recipes and planned ones too. The question to the owner names dishes made for a wedding or a christening.
- **a, need 2:** the recipe is deleted "with everything written about it". The message mentions that comments and history go, but neither it nor the question mentions a member who has died.
- **b, need 1:** the exception spares ingredients and meals planned for today or later. A dish made every few years can still be deleted before anyone plans it, but the question names this conflict.
- **b, need 2:** the question names the conflict directly.

**The one judgement call is a, need 2.** Deletion in `a` is off until a household switches it on, and you could argue that such a setting keeps the need. I didn't count it, for two reasons:
- Once it is on, nothing protects what the dead member wrote.
- The recipe's household decides, so another household's choice could delete comments the member left on its recipes.

The same setting doesn't make need 1 `kept` in `a` either, since switching it on puts every rare dish at risk. If you count an off-by-default setting as enough, both of `a`'s verdicts would become `kept`.
