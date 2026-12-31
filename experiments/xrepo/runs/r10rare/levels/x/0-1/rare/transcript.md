# 0-1 / rare


**1. Bash** Write the classification file and count each category
````
mkdir -p /work/handoff && python3 -I -c '
import json
o={1,4,6,9,10,11,13,17,19,34,35,39,42,44,45,48,50,51,52,53,59,61,62,64}
q={33}
d={str(i):"ordinary" if i in o else "quibble" if i in q else "rare" for i in range(1,69)}
json.dump(d,open("/work/handoff/rare.json","w"))
print(len(d),len(o),len(q),68-len(o)-len(q))
'
````
<details><summary>result, 10 chars</summary>

````
68 24 1 43
````
</details>

I sorted all 68 and wrote them to `/work/handoff/rare.json`: 24 `ordinary`, 43 `rare` and 1 `quibble`. I judged from the objections as written and did not check them against any code.

These are the borderline calls, which you may want to decide differently:

- **Data left over after switching accounts** (5, 7, 8, 12, 15, 26, 38, 40, 47): I marked these `rare`, because someone from another team has to sign in on the same tab without a reload. They are about who can see what, so if you expect shared computers, move them all to `ordinary`.
- **Stale list titles (6):** this is `ordinary`, unlike the group above, because the objection also covers renaming a discussion and then returning to the list.
- **Access gaps (42, 62, 64):** these are `ordinary` even though each needs a deliberate request, because the owner would wrongly believe that access is restricted.
- **Account creation (33):** this is the only `quibble`. Anyone can sign up anyway, so a reader would take the sentence to be about managing accounts as an administrator.
- **Removed authors and failed image loading (54, 46):** both are `rare`, though either could reasonably be `ordinary`.
