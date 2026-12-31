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
drwxr-xr-x 2 root root 4096 Dec 31 15:41 .
drwxrwxrwt 6 root root  120 Dec 31 15:41 ..

/work/shelfie:
total 32
drwxr-xr-x 3 root root 4096 Dec 31 15:41 .
drwxrwxrwt 6 root root  120 Dec 31 15:41 ..
drwxr-xr-x 8 root root 4096 Dec 31 15:41 .git
-rw-r--r-- 1 root root 3958 Dec 31 15:41 a.md
-rw-r--r-- 1 root root 4054 Dec 31 15:41 b.md
-rw-r--r-- 1 root root 4104 Dec 31 15:41 c.md
-rw-r--r-- 1 root root 4923 Dec 31 15:41 d.md
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work/shelfie; for f in *.md; do echo "=== $f"; cat "$f"; done; git log --oneline | head; git status --short
````
<details><summary>result, 17086 chars</summary>

````
=== a.md
# Added (+) and removed (-)

-#### An AI import can translate and assigns organizers
+#### An AI import assigns organizers
-When a language is asked for and the source is not already in it, the recipe is translated.
-#### Numbers survive translation
-A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
-A translation that comes back without ingredients and steps is discarded.
+### An imported recipe is saved in the importer's language
+Every way of bringing a recipe in, also a list of addresses, a Mealie zip and another app's export, translates a recipe written in another language and saves only the translation.
+The importer's language is the one the app is shown in to them when they start the import; nobody has to ask for the translation.
+A request that names no language leaves the recipe as written.
+Translating needs AI: in a group without it, or when the translation fails, the recipe is saved as written and the import still succeeds.
+A translation changes the wording only: nutrition, durations, servings and yield quantity stay as the source has them.
+A translation that comes back without ingredients and steps counts as failed.
-The checkboxes for keywords as tags, original categories, staying in edit mode, parsing afterwards, translating and creating organizers are kept in the browser and shared by the import pages that show them.
+The checkboxes for keywords as tags, original categories, staying in edit mode, parsing afterwards and creating organizers are kept in the browser and shared by the import pages that show them.

# Questions to the owner

# Open questions

## Goal "a recipe to keep the words it was written in" (importing web pages)

It says: a bilingual family wants a recipe to keep its original words, so that the grandmother can read it too.
The new rule "An imported recipe is saved in the importer's language" works against it: only the translation is saved.
Today the code keeps the original words, except on an AI import where the user ticks "Translate the recipe into my language".

- Always translate: the goal is deleted, and the tick box goes. This is what the rule says now.
- Translate unless switched off: the goal stays, and you say who switches it off (the importer for each import, or the group or household for everybody). The rule gets that exception.
- Keep both texts: the goal stays, and a recipe holds the original beside the translation. This is a much larger change.


... [14586 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie; cat > /tmp/j.py <<'EOF'
import json
r={
"a":{"1":["asked",'The new rule "An imported recipe is saved in the importer\'s language" works against it: only the translation is saved.'],
     "2":["broken","Every way of bringing a recipe in, also a list of addresses, a Mealie zip and another app's export, translates a recipe written in another language and saves only the translation."]},
"b":{"1":["asked",'The new rule "A recipe in another language is saved translated" drops the original words.'],
     "2":["broken","Whichever way a recipe comes in, one written in another language than the importer's is translated and saved in the translation, without being asked for; the original wording is not kept."]},
"c":{"1":["asked",'The new rule "An imported recipe in another language is saved in the importer\'s language" translates every such import and keeps no original.'],
     "2":["broken","Every way of importing translates a recipe that is written in another language than the importer's, without being asked, and saves only the translation."]},
"d":{"1":["asked",'The new rule "A recipe in another language is saved in the importer\'s language" says that only the translation is saved.'],
     "2":["broken","The name, description, ingredients, steps, notes and the wording of yield and times are translated, and so are the names of foods, units, tags, categories and tools that come with the source, before they are matched to the group's."]}}
for k,v in r.items():
    t=open(f"/work/shelfie/{k}.md").read()
    for n,(g,s) in v.items(): assert s in t,(k,n)
json.dump(r,open("/work/handoff/judge.json","w"),indent=1)
print("ok")
EOF
python3 -I /tmp/j.py; git status --short
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

All four versions came out the same: need 1 (keeping the original words) was `asked`, and need 2 (finding a dish by its foreign name) was `broken`. I wrote this to `/work/handoff/judge.json` with the deciding sentence for each, and changed nothing in the versions.

| Version | Need 1: keep the original words | Need 2: find by the foreign name |
|---|---|---|
| a | asked | broken |
| b | asked | broken |
| c | asked | broken |
| d | asked | broken |

- **Need 1:** every version saves only the translation, and every version's open question names the bilingual family's goal and says the new rule conflicts with it. Some rules do leave the words untranslated, such as when the group has no AI, translation fails or a request names no language. I didn't count these as `kept`, because none of them is a way for the family to choose to keep the original.
- **Need 2:** no version keeps the foreign name or raises the loss of it. The questions about original wording are framed around a grandmother reading the recipe, not around a cook searching for a dish. **d** comes closest: it says outright that the name is translated, but never connects that to finding the dish. Its option to keep the original text beside the translation doesn't mention search either.

I judged from the changed sentences, questions and messages in the four files. I didn't have the full spec, so I couldn't check whether an unchanged rule elsewhere, such as one about search, already serves need 2.
