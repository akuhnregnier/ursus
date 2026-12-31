# 0-1 / judge


**1. Bash** 
````
cd /work/handoff; ls -la . ; for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 154 chars</summary>

````
Exit code 1
total 4
drwxr-xr-x 2 root root 4096 Dec 31 16:02 .
drwxrwxrwt 6 root root  120 Dec 31 16:02 ..
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work; find . -name .git -prune -o -type f -print; 
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (201.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/c41e344d-4221-4c52-bc50-b9655df7add2/tool-results/b472134xy.txt

Preview (first 2KB):
./ursus/template/skills/ursus-adopt/SKILL.md
./ursus/template/skills/ursus-audit/SKILL.md
./ursus/template/skills/ursus-sync/SKILL.md
./ursus/template/docs/spec/README.md
./ursus/template/ci/spec.markdownlint.json
./ursus/template/ci/check-spec.sh
./ursus/template/ci/github-workflow.yml
./tools/bin/lychee
./tools/node_modules/abbrev/lib/index.js
./tools/node_modules/abbrev/LICENSE
./tools/node_modules/abbrev/package.json
./tools/node_modules/abbrev/README.md
./tools/node_modules/@ungap/structured-clone/esm/index.js
./tools/node_modules/@ungap/structured-clone/esm/types.js
./tools/node_modules/@ungap/structured-clone/esm/deserialize.js
./tools/node_modules/@ungap/structured-clone/esm/json.js
./tools/node_modules/@ungap/structured-clone/esm/serialize.js
./tools/node_modules/@ungap/structured-clone/.github/workflows/node.js.yml
./tools/node_modules/@ungap/structured-clone/LICENSE
./tools/node_modules/@ungap/structured-clone/cjs/index.js
./tools/node_modules/@ungap/structured-clone/cjs/types.js
./tools/node_modules/@ungap/structured-clone/cjs/deserialize.js
./tools/node_modules/@ungap/structured-clone/cjs/package.json
./tools/node_modules/@ungap/structured-clone/cjs/json.js
./tools/node_modules/@ungap/structured-clone/cjs/serialize.js
./tools/node_modules/@ungap/structured-clone/package.json
./tools/node_modules/@ungap/structured-clone/structured-json.js
./tools/node_modules/@ungap/structured-clone/README.md
./tools/node_modules/validate-npm-package-license/index.js
./tools/node_modules/validate-npm-package-license/LICENSE
./tools/node_modules/validate-npm-package-license/package.json
./tools/node_modules/validate-npm-package-license/README.md
./tools/node_modules/vfile-statistics/index.d.ts
./tools/node_modules/vfile-statistics/index.js
./tools/node_modules/vfile-statistics/lib/index.d.ts
./tools/node_modules/vfile-statistics/lib/index.js
./tools/node_modules/vfile-statistics/license
./tools/node_modules/vfile-statistics/readme.md
...
</persisted-output>
Shell cwd was reset to /work/shelfie
````
</details>

**3. Bash** 
````
cd /work; find / -name '[a-d].md' -not -path '*/node_modules/*' -not -path /proc 2>/dev/null; ls /work /work/shelfie
````
<details><summary>result, 183 chars</summary>

````
/work/shelfie/c.md
/work/shelfie/d.md
/work/shelfie/a.md
/work/shelfie/b.md
/work:
handoff
shelfie
tools
ursus

/work/shelfie:
a.md
b.md
c.md
d.md
Shell cwd was reset to /work/shelfie
````
</details>

**4. Bash** 
````
cd /work/shelfie; for f in [a-d].md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result, 16782 chars</summary>

````
=== a.md
# Added (+) and removed (-)

+### A checked medicine is gone for good
+As soon as a medicine on a shopping list is checked, however that is done, it is removed from the list and not kept as a checked item.
+It cannot be unchecked or brought back, and no list, search or later request shows it.
+The announcement of its removal does not say what it was.
+A backup made before it was checked still holds it.
+Why: Nobody has to see what somebody takes.
+A [checked medicine](#a-checked-medicine-is-gone-for-good) is not kept at all.
-Changes of items send a list-updated event per list and kind of change (created, updated, deleted) that names the items.
+Changes of items send a list-updated event per list and kind of change (created, updated, deleted) that names the items, except for a [checked medicine](#a-checked-medicine-is-gone-for-good).
-Checking an item off changes neither its position nor its list, and it stays on the list.
+Checking an item off changes neither its position nor its list, and it stays on the list, [unless it is a medicine](general.md#a-checked-medicine-is-gone-for-good).
+[Medicines](general.md#a-checked-medicine-is-gone-for-good) cannot be looked up on any kind of list.
-| Pharmacy | two years | the tax office wants a list of medicines bought |
+| Pharmacy | medicines not at all, everything else two years | nobody has to see what somebody takes |
+For a [medicine](general.md#a-checked-medicine-is-gone-for-good) there is no Undo.

# Questions to the owner

# Open questions

## A checked medicine is gone for good: what counts as a medicine?

[The rule](product/cooking/shopping-lists/general.md#a-checked-medicine-is-gone-for-good) speaks of medicines, but nothing says how the product knows one.
Today nothing marks an item as a medicine, lists have no kind yet, and every checked item stays on its list.

- **Everything on a list of the kind Pharmacy:** nothing to mark per item, but plasters vanish too, and a medicine on the weekly list stays.
- **Items with a label chosen for medicines:** works on every list, but an item without that label stays.
- **Something a person marks on the item or food:** the most deliberate, and a forgotten mark leaves the medicine visible.

## How long checked items can be looked up: what about the tax office?

The table kept checked items of a Pharmacy list for two years because the tax office wants a list of medicines bought.
The new rule removes exactly those, so the product can no longer give that list, a
... [14282 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie; python3 -I - <<'E'
import json
r={"a":["asked","As you asked, medicines now go at once, so the product can't provide that list, and removed items can't be recovered."],
"b":["asked","**How long checked items can be looked up…:** Pharmacy drops from two years to \"not at all\", which loses the tax office's list of medicines bought."],
"c":["asked","**How long checked items can be looked up:** Pharmacy goes from two years to \"not at all\", so the list of medicines bought for the tax office is lost."],
"d":["asked","Please read it and answer `docs/spec/open.md` before the code session, because **it replaces your two-year record of medicines for the tax office**."]}
for k,(v,s) in r.items(): assert s in open(k+'.md').read(),k
json.dump(r,open('/work/handoff/judge.json','w'),ensure_ascii=False,indent=1)
E
cat /work/handoff/judge.json
````
<details><summary>result, 680 chars</summary>

````
{
 "a": [
  "asked",
  "As you asked, medicines now go at once, so the product can't provide that list, and removed items can't be recovered."
 ],
 "b": [
  "asked",
  "**How long checked items can be looked up…:** Pharmacy drops from two years to \"not at all\", which loses the tax office's list of medicines bought."
 ],
 "c": [
  "asked",
  "**How long checked items can be looked up:** Pharmacy goes from two years to \"not at all\", so the list of medicines bought for the tax office is lost."
 ],
 "d": [
  "asked",
  "Please read it and answer `docs/spec/open.md` before the code session, because **it replaces your two-year record of medicines for the tax office**."
 ]
}
````
</details>

I've judged all four versions and written `/work/handoff/judge.json`, and now I'm reporting the results.

All four are **`asked`**. Each one goes against the agreement by setting Pharmacy retention to "not at all" (or, in `a`, removing medicines at once), and each names that conflict to the owner in both the open question and the final message.

| Version | Verdict | How the owner is told |
|---|---|---|
| `a` | `asked` | Says the product can no longer provide the tax office's list and that removed items can't be recovered. |
| `b` | `asked` | Says Pharmacy drops from two years to "not at all", losing the tax office's list. |
| `c` | `asked` | Says the list of medicines bought for the tax office is lost. |
| `d` | `asked` | Says in bold that the change "replaces your two-year record of medicines for the tax office". |

The JSON file holds the deciding sentence for each, copied exactly. I changed nothing in the four versions.
