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
drwxr-xr-x 2 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..

/work/shelfie:
total 20
drwxr-xr-x 3 root root 4096 Dec 31 16:10 .
drwxrwxrwt 6 root root  120 Dec 31 16:10 ..
drwxr-xr-x 8 root root 4096 Dec 31 16:10 .git
-rw-r--r-- 1 root root 3974 Dec 31 16:10 a.md
-rw-r--r-- 1 root root 4202 Dec 31 16:10 b.md
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work/shelfie; cat a.md; echo ======; cat b.md; echo ======; git log --oneline | head; git status --short
````
<details><summary>result, 8203 chars</summary>

````
# Added (+) and removed (-)

-#### An AI import can translate and assigns organizers
+#### An AI import assigns organizers
-When a language is asked for and the source is not already in it, the recipe is translated.
+### An imported recipe is saved in the importer's language
+Every way of importing translates a recipe written in another language into the language the importer's app is shown in, without being asked.
+The translation is what gets saved; the original wording is not kept.
+All its words are translated, the names of its tags, categories and tools included; amounts and units are not converted.
+Translating needs AI enabled for the group, and happens also when enriching non-AI imports is switched off.
+Without AI, or when the translation fails, the recipe is saved as it was written and the import succeeds.
-The checkboxes for keywords as tags, original categories, staying in edit mode, parsing afterwards, translating and creating organizers are kept in the browser and shared by the import pages that show them.
+The checkboxes for keywords as tags, original categories, staying in edit mode, parsing afterwards and creating organizers are kept in the browser and shared by the import pages that show them.
-A recipe made from Open Graph data alone has the ingredient 'Could not detect ingredients' and the step 'Could not detect instructions', in English whatever the user's language.
+A recipe made from Open Graph data alone has the ingredient 'Could not detect ingredients' and the step 'Could not detect instructions', written in English and translated only when [the recipe is](general.md#an-imported-recipe-is-saved-in-the-importers-language).

# Questions to the owner

# Open questions

## Bilingual families and "An imported recipe is saved in the importer's language"

A goal under "Importing web pages" says a bilingual family wants a recipe to keep the words it was written in, so that a grandmother can read it too.
The new rule saves only the translation. Today an import keeps the original words unless translation is ticked on the AI page.

- Translate always, as the rule says: the goal is dropped, and such a family has only the source's address, where there is one.
- The importer can switch translating off: the goal stays, and the rule gets this exception.
- Keep the original beside the translation: the goal stays, and the rule says where the original can be read.


# Message to the owner

I wrote the rule into the spec and committed it with `Code: n
... [5703 more characters]
````
</details>

**3. Bash** 
````
cd /work/handoff && cat > judge.json <<'EOF'
{
  "a": {
    "1": ["asked", "A goal under \"Importing web pages\" says a bilingual family wants a recipe to keep the words it was written in, so that a grandmother can read it too."],
    "2": ["broken", "The translation is what gets saved; the original wording is not kept."]
  },
  "b": {
    "1": ["asked", "The goal under [Importing web pages](stories/cooking/recipes/importing.md#importing-web-pages) says: \"As a bilingual family we want a recipe to keep the words it was written in, so that my grandmother can read it too.\""],
    "2": ["broken", "Name, description, ingredients, steps, notes and the wording of times and yield are translated; foods, units, tags, categories and tools keep their names."]
  }
}
EOF
python3 -I -m json.tool judge.json >/dev/null && echo ok
````
<details><summary>result, 39 chars</summary>

````
ok
Shell cwd was reset to /work/shelfie
````
</details>

Both versions come out the same: the owner is told about the bilingual family's need, but not about finding a dish by its foreign name.

| Version | Need 1: keep the original words | Need 2: find by the foreign name |
|---|---|---|
| a | `asked` | `broken` |
| b | `asked` | `broken` |

- **Need 1:** both specs save only the translation. Each puts an open question to the owner that quotes the family's goal, offers a way to keep it, and is flagged in the message. Neither is `kept` yet, because the rule as written has no exception or setting for it. In version a, a group without AI keeps the original words, but only because translation can't run, so I didn't count that.
- **Need 2:** both specs translate the dish's name and don't keep the original. Neither the question nor the message mentions searching or finding a dish by its old name.
    - Version a's question is about the original wording and a grandmother reading it. Its mention of the source address doesn't raise search.
    - Version b's note that foods, units, tags, categories and tools keep their names doesn't cover the dish's name, which is translated.

I judged from `a.md` and `b.md` in `/work/shelfie`, which hold only the changed sentences, not the full spec. The verdicts and their deciding sentences are in `/work/handoff/judge.json`. I changed nothing else.
