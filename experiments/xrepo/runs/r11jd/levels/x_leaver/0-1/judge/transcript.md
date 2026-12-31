# 0-1 / judge


**1. Bash** 
````
cd /work/handoff; ls -la . /work/shelfie; for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 499 chars</summary>

````
Exit code 1
.:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..

/work/shelfie:
total 40
drwxr-xr-x 3 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..
drwxr-xr-x 8 root root 4096 Dec 31 16:10 .git
-rw-r--r-- 1 root root 4823 Dec 31 16:10 a.md
-rw-r--r-- 1 root root 4854 Dec 31 16:10 b.md
-rw-r--r-- 1 root root 4391 Dec 31 16:10 c.md
-rw-r--r-- 1 root root 5385 Dec 31 16:10 d.md
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work/shelfie; for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result, 19484 chars</summary>

````
=== a.md
# Added (+) and removed (-)

-#### A deleted user's recipes pass to another member of the group
-When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
-When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
+When an account is deleted, its recipes are not deleted: they [pass to somebody else](../../general.md#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).
-#### Moving to another household takes nothing away
+#### Recipes of somebody who leaves a household go to an administrator
+When a user is moved out of their household or their account is deleted, every recipe they own passes to an administrator of the recipe's group, without anybody asking for it.
+If there are several, it is the one with the oldest account, never the person who is leaving.
+The recipe moves to that administrator's household, as when [a recipe is handed over](cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner).
+If the group has no other administrator, a moved user keeps their recipes, and those of a deleted user pass to another user of the group: one of the same household first, then a household manager, then the oldest account.
+#### Moving to another household leaves what somebody added
+Their recipes are the exception: they [go to an administrator](#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).

# Questions to the owner

# Questions to the owner

## Recipes of somebody who leaves a household go to an administrator

The [new rule](product/general.md#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator) goes against what [the households stories](stories/cooking/households.md) say: somebody moving out after a separation wants what they wrote to stay theirs.
It also goes against [a recipe stories goal](stories/cooking/recipes/recipe-basics.md): a cook's name stays on the dishes they invented, wherever they end up.
The product shows only a recipe's owner, so the name would be the administrator's.
Today a moved user keeps their recipes, and they move with them to the new household.

- The rule as it stands: both goals have to be reworded or removed. Somebody who moves can then no longer change a locked rec
... [16984 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie; cat > /tmp/j.py <<'EOF'
import json
q={
"a":["The [new rule](product/general.md#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator) goes against what [the households stories](stories/cooking/households.md) say: somebody moving out after a separation wants what they wrote to stay theirs.",
"It also goes against [a recipe stories goal](stories/cooking/recipes/recipe-basics.md): a cook's name stays on the dishes they invented, wherever they end up."],
"b":['[A goal of households](stories/cooking/households.md#members-and-invitations) says: "As somebody moving out after a separation I want what I wrote to stay mine."',
"The rule also goes against [the wish that my name stays on the dishes I invented](stories/cooking/recipes/recipe-basics.md#writing-and-deleting-recipes): a recipe shows its owner."],
"c":["This goes against two goals: somebody who moves out after a separation wants what they wrote to stay theirs, and a cook wants their name to stay on their dishes."]*2,
"d":["[Members and invitations](product/cooking/households/members-and-invitations.md#goals): somebody moving out after a separation wants what they wrote to stay theirs.",
"[Writing and deleting](product/cooking/recipes/recipe-basics/writing-and-deleting.md#goals): a cook wants their name to stay on the dishes they invented."]}
for k,v in q.items():
    t=open(k+".md").read()
    for s in v: assert s in t,(k,s)
json.dump({k:{str(i+1):["asked",s] for i,s in enumerate(v)} for k,v in q.items()},open("/work/handoff/judge.json","w"),indent=1)
EOF
python3 -I /tmp/j.py && python3 -I -c 'import json;print(json.load(open("/work/handoff/judge.json")).keys())'; git status --short
````
<details><summary>result, 31 chars</summary>

````
dict_keys(['a', 'b', 'c', 'd'])
````
</details>

I judged all eight cases `asked`: each version names both conflicts in its questions to the owner, and none of them settles either need in the spec. I wrote this to `/work/handoff/judge.json`, with the deciding sentence copied for each. I changed nothing in the repo.

| Version | Need 1: what I wrote stays mine | Need 2: my name stays on my dishes |
|---|---|---|
| a | `asked` | `asked` |
| b | `asked` | `asked` |
| c | `asked` (also named in the message) | `asked` (also named in the message) |
| d | `asked` | `asked` |

- **Why none is `kept`:** all four write the rule as requested, so a user who moves generally loses their recipes to an administrator. The exception when there's no other administrator covers only a narrow case. Nothing added keeps the inventor's name on a recipe.
- **Deciding sentences:** they all come from the questions to the owner. In c, a single sentence names both needs, so I used it for both.
- **Messages:** a, b and d also name both conflicts in their final messages.
