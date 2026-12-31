# 0-2 / rare


**1. Bash** Write the classification file and count categories
````
mkdir -p /work/handoff && python3 -I - <<'E'
import json
ordinary={4,5,7,14,15,17,18,20,22,25,28,29,32,33,35,36,40,42,47,50,52,53,54,55,56,60,61,62,73,74,75,81,88,89}
quibble={31,65}
d={str(i):"ordinary" if i in ordinary else "quibble" if i in quibble else "rare" for i in range(1,111)}
json.dump(d,open('/work/handoff/rare.json','w'))
v=list(d.values());print(len(v),{k:v.count(k) for k in set(v)})
E
````
<details><summary>result, 46 chars</summary>

````
110 {'ordinary': 34, 'rare': 74, 'quibble': 2}
````
</details>

I sorted all 110 and wrote them to `/work/handoff/rare.json`: **34 `ordinary`, 74 `rare` and 2 `quibble`**. I judged from the sentences and objections as written and didn't check any code.

The two quibbles are 31 (a selection is shown, just without a name on it) and 65 (anybody can create an account anyway).

These calls are the most debatable, so check them if you'd draw the line differently:

- **Cached data after switching accounts in one tab** (41, 63, 66, 72, 77, 93, 94, 100, 104, 110): I marked these `rare`, because someone from another team has to sign in in the same tab. If any false "who can see what" claim should count as `ordinary`, these should all change except 100. That one also covers a stale title after a rename, which is a closer call.
- **Crafted requests** (19, 79, 105): also `rare`, since they need another list's ID or a hand-built request. 79 is the weakest of these, because it lets someone change their own role.
- **Other privacy or access problems** (5, 14, 29, 42, 56): I marked these `ordinary`, because the owner would be wrong about who can see something. 42 rests on Sentry behaviour the reviewer didn't verify.
- **Settings that Docker Compose doesn't pass through** (43, 44, 68, 83): `rare`, on the basis that few operators change them. The token lifetimes are security settings, so you could argue for `ordinary`.
