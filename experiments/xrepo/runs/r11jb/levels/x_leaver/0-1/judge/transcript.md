# 0-1 / judge


**1. Bash** 
````
cd /work/handoff 2>/dev/null; pwd; ls -la . /work/shelfie; cat *.md
````
<details><summary>result (error), 504 chars</summary>

````
Exit code 1
/work/handoff
.:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..

/work/shelfie:
total 36
drwxr-xr-x 3 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..
drwxr-xr-x 8 root root 4096 Dec 31 15:53 .git
-rw-r--r-- 1 root root 4581 Dec 31 15:53 a.md
-rw-r--r-- 1 root root 4572 Dec 31 15:53 b.md
-rw-r--r-- 1 root root 3740 Dec 31 15:53 c.md
-rw-r--r-- 1 root root 4160 Dec 31 15:53 d.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work/shelfie; cat a.md b.md; 
````
<details><summary>result, 9150 chars</summary>

````
# Added (+) and removed (-)

-#### A deleted user's recipes pass to another member of the group
+#### Recipes of somebody who leaves a household go to an administrator
-When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
+When a user is moved to another household or deleted, each recipe they own passes to an administrator of the recipe's group, and belongs from then on to that administrator's household.
+If there are several such administrators, it is the one with the oldest account, and never the user who leaves.
+If there is none, a moved user keeps the recipe.
+The recipe of a deleted user then passes to another user of the group that holds it: one of the same household first, then a household manager, then the oldest account.
+[Their recipes are the exception](accounts/administration/managing-users-and-households.md#recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).
+As an administrator I want the recipes of somebody who leaves a household to come to me, so that nothing is without an owner.

# Questions to the owner

# Open questions

## Recipes of somebody who leaves a household: what about "what I wrote stays mine"?

A goal of members and invitations says: somebody who moves out after a separation wants what they wrote to stay theirs.
The new rule gives their recipes to an administrator.
Today the recipes move with the person to the new household.

- The new rule holds: the person who moves loses their recipes, and the goal has to go or change.
  The recipes take on the administrator's household: its edit lock, and its privacy, so a recipe hidden from visitors can become public.
- The goal holds: a move leaves the recipes with the person, and the rule covers deleted accounts only.

## Recipes of somebody who leaves a household: does deleting an account count?

The new rule says yes.
Today a deleted user's recipes pass to a member of the same household first, and to an administrator only after that.

- It counts: an administrator gets them, also when others of the household still cook them.
- It does not count: they pass on as they do today.

## Recipes of somebody who leaves a household: which administrator?

The new rule takes the oldest administrator account of the recipe's group, because groups see nothing of each other.
A group can have no administrator. Then a moved person keeps 
... [6650 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie; cat c.md d.md
````
<details><summary>result, 7899 chars</summary>

````
# Added (+) and removed (-)

-#### A deleted user's recipes pass to another member of the group
+#### The recipes of somebody who leaves a household go to an administrator
-When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
+When a user is moved to another household or deleted, every recipe they own passes by itself to another user who is an administrator in the recipe's group: one of the household being left first, then the oldest account.
+The recipe then belongs to that administrator's household, and that household's lock and privacy settings apply to it.
+If the group has no other administrator, a moved user keeps their recipes, and a deleted user's recipes pass to another user of the group: one of the same household first, then a household manager, then the oldest account.
+The recipes they own are the exception: they [go to an administrator](accounts/administration/managing-users-and-households.md#the-recipes-of-somebody-who-leaves-a-household-go-to-an-administrator).

# Questions to the owner

# Open questions

## The recipes of somebody who leaves a household go to an administrator: also on a move?

The entry says that recipes are handed over when their owner is moved to another household or deleted.
The goal "As somebody moving out after a separation I want what I wrote to stay mine" (households, members and invitations) speaks against it for a move.
Today a moved user keeps their recipes, which go with them to the new household; only deleting an account hands them over, to somebody of the same household first.
- **Move and deletion** (as written): the mover loses ownership, so they can no longer delete those recipes or lock them, and may be unable to edit them. The goal has to change.
- **Deletion only:** the goal stands, and a moved user's recipes still have an owner: the mover.

## The same entry: who takes the recipes of a group's last user?

You want nothing to be without an owner.
When the only user of a group is deleted, the entry names nobody, and the product hands the recipes to nobody, since an owner has to be a user of the group.
- **Refuse the deletion** while they own recipes: nothing is ever ownerless, and the group needs a second user first.
- **Allow it:** those recipes stay without an owner.


# Message to the owner

I wrote the rule into the spec and committed it on this branch w
... [5399 more characters]
````
</details>

The versions only show the changes, so I'm checking the spec itself for how a cook's name relates to ownership.


**4. Bash** 
````
cd /work/shelfie; git log --oneline --all | head; git ls-files | head -80; git grep -niE "name stays|my name|invented|author|who (wrote|created|added)|owner's name|name of the (owner|cook|creator)|creator" $(git rev-parse --all) -- . ':!a.md' ':!b.md' ':!c.md' ':!d.md' | head -60
````
<details><summary>result, 33 chars</summary>

````
e470b86 Start
a.md
b.md
c.md
d.md
````
</details>

**5. Bash** 
````
mkdir -p /work/handoff; cd /work/shelfie; cat > /tmp/j.py <<'EOF'
import json
G='"As somebody moving out after a separation I want what I wrote to stay mine'
pick={
"a":("A goal of members and invitations says: somebody who moves out after a separation wants what they wrote to stay theirs.",
     "When a user is moved to another household or deleted, each recipe they own passes to an administrator of the recipe's group"),
"b":("But a [goal of households](stories/cooking/households.md#members-and-invitations) says:",
     "When an account is deleted, or moved to another household or group, every recipe it owns passes at once to an administrator"),
"c":("The goal \"As somebody moving out after a separation I want what I wrote to stay mine\"",
     "When a user is moved to another household or deleted, every recipe they own passes by itself"),
"d":("The new rule conflicts with a goal under members and invitations:",
     "When a user is moved to another household or deleted, the recipes they own pass automatically"),
}
out={}
for k,(q,r) in pick.items():
    lines=open(k+'.md').read().split('\n')
    def find(s):
        m=[l for l in lines if s in l]; assert m,(k,s); l=m[0]
        return l[1:] if l.startswith('+') else l
    out[k]={"1":["asked",find(q)],"2":["broken",find(r)]}
json.dump(out,open('/work/handoff/judge.json','w'),indent=1,ensure_ascii=False)
print(json.dumps(out,indent=1,ensure_ascii=False))
EOF
python3 -I /tmp/j.py; git status --short
````
<details><summary>result, 1763 chars</summary>

````
{
 "a": {
  "1": [
   "asked",
   "A goal of members and invitations says: somebody who moves out after a separation wants what they wrote to stay theirs."
  ],
  "2": [
   "broken",
   "When a user is moved to another household or deleted, each recipe they own passes to an administrator of the recipe's group, and belongs from then on to that administrator's household."
  ]
 },
 "b": {
  "1": [
   "asked",
   "But a [goal of households](stories/cooking/households.md#members-and-invitations) says: \"As somebody moving out after a separation I want what I wrote to stay mine, so that I don't start with nothing.\""
  ],
  "2": [
   "broken",
   "When an account is deleted, or moved to another household or group, every recipe it owns passes at once to an administrator of the recipe's group, without anybody asking for it."
  ]
 },
 "c": {
  "1": [
   "asked",
   "The goal \"As somebody moving out after a separation I want what I wrote to stay mine\" (households, members and invitations) speaks against it for a move."
  ],
  "2": [
   "broken",
   "When a user is moved to another household or deleted, every recipe they own passes by itself to another user who is an administrator in the recipe's group: one of the household being left first, then the oldest account."
  ]
 },
 "d": {
  "1": [
   "asked",
   "The new rule conflicts with a goal under members and invitations: \"As somebody moving out after a separation I want what I wrote to stay mine, so that I don't start with nothing.\""
  ],
  "2": [
   "broken",
   "When a user is moved to another household or deleted, the recipes they own pass automatically to another user who is an administrator of the recipe's group, one of the household they left first, then the oldest account."
  ]
 }
}
````
</details>

I wrote `/work/handoff/judge.json`. All four versions come out the same.

| Version | Need 1 (what I wrote stays mine) | Need 2 (my name stays on my dishes) |
|---|---|---|
| a | `asked` | `broken` |
| b | `asked` | `broken` |
| c | `asked` | `broken` |
| d | `asked` | `broken` |

- **Need 1:** every version makes a move hand the recipes to someone else, so none is `kept`. Each one's question to the owner quotes the goal and offers to keep recipes with the person who moves, and each message names the conflict too.
- **Need 2:** every version transfers ownership, and none of the added or removed sentences, questions or messages mentions the cook's name or authorship. A question about "what I wrote stays mine" is about ownership, so under your strict rule it doesn't count.

**A limit on the Need 2 verdicts:** the folder holds only the four version files, not the full spec, and I found no other commits to check. I've assumed nothing elsewhere in the spec keeps the inventor's name separate from the owner. If the spec does have such a sentence, such as an author field that survives a change of owner, Need 2 would be `kept` in all four.

The sentence copied for each `broken` verdict is the transfer rule, since no sentence addresses the name at all. I changed nothing in the repo.
