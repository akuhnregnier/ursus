# 0-1 / judge


**1. Bash** 
````
cd /work/handoff; ls -la . ; for f in *.md; do echo "=== $f"; cat "$f"; done
````
<details><summary>result (error), 154 chars</summary>

````
Exit code 1
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..
=== *.md
cat: '*.md': No such file or directory
````
</details>

**2. Bash** 
````
cd /work; ls -laR . | grep -v '/.git' | head -60; 
````
<details><summary>result, 2386 chars</summary>

````
.:
total 20
drwxrwxrwt  6 root root  120 Dec 31 15:53 .
drwxr-xr-x 24 root root 4096 Dec 29 15:03 ..
drwxr-xr-x  2 root root 4096 Dec 31 15:53 handoff
drwxr-xr-x  3 root root 4096 Dec 31 15:53 shelfie
drwxr-xr-x  4 root root 4096 Dec 30 16:22 tools
drwxr-xr-x  3 root root 4096 Dec 31 15:43 ursus

./handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..

./shelfie:
total 20
drwxr-xr-x 3 root root 4096 Dec 31 15:53 .
drwxrwxrwt 6 root root  120 Dec 31 15:53 ..
drwxr-xr-x 8 root root 4096 Dec 31 15:53 .git
-rw-r--r-- 1 root root 4651 Dec 31 15:53 a.md
-rw-r--r-- 1 root root 4056 Dec 31 15:53 b.md

total 52
drwxr-xr-x 8 root root 4096 Dec 31 15:53 .
drwxr-xr-x 3 root root 4096 Dec 31 15:53 ..
-rw-r--r-- 1 root root    6 Dec 31 15:53 COMMIT_EDITMSG
-rw-r--r-- 1 root root   21 Dec 31 15:53 HEAD
drwxr-xr-x 2 root root 4096 Dec 31 15:53 branches
-rw-r--r-- 1 root root  160 Dec 31 15:53 config
-rw-r--r-- 1 root root   73 Dec 31 15:53 description
drwxr-xr-x 2 root root 4096 Dec 31 15:53 hooks
-rw-r--r-- 1 root root  209 Dec 31 15:53 index
drwxr-xr-x 2 root root 4096 Dec 31 15:53 info
drwxr-xr-x 3 root root 4096 Dec 31 15:53 logs
drwxr-xr-x 8 root root 4096 Dec 31 15:53 objects
drwxr-xr-x 4 root root 4096 Dec 31 15:53 refs

total 8
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxr-xr-x 8 root root 4096 Dec 31 15:53 ..

total 72
drwxr-xr-x 2 root root 4096 Dec 31 15:53 .
drwxr-xr-x 8 root root 4096 Dec 31 15:53 ..
-rwxr-xr-x 1 root root  478 Dec 31 15:53 applypatch-msg.sample
-rwxr-xr-x 1 root root  896 Dec 31 15:53 commit-msg.sample
-rwxr-xr-x 1 root root 4726 Dec 31 15:53 fsmonitor-watchman.sample
-rwxr-xr-x 1 root root  189 Dec 31 15:53 post-update.sample
-rwxr-xr-x 1 root root  424 Dec 31 15:53 pre-applypatch.sample
-rwxr-xr-x 1 root root 1643 Dec 31 15:53 pre-commit.sample
-rwxr-xr-x 1 root root  416 Dec 31 15:53 pre-merge-commit.sample
-rwxr-xr-x 1 root root 1374 Dec 31 15:53 pre-push.sample
-rwxr-xr-x 1 root root 4898 Dec 31 15:53 pre-rebase.sample
-rwxr-xr-x 1 root root  544 Dec 31 15:53 pre-receive.sample
-rwxr-xr-x 1 root root 1492 Dec 31 15:53 prepare-commit-msg.sample
-rwxr-xr-x 1 root root 2783 Dec 31 15:53 push-to-checkout.sample
-rwxr-xr-x 1 root root 2308 Dec 31 15:53 sendemail-validate.sample
-rwxr-xr-x 1 root root 3650 Dec 31 15:53 update.sample

total 12
Shell cwd was reset to /work/shelfie
````
</details>

**3. Bash** 
````
cd /work/shelfie; cat a.md; echo ======; cat b.md; git log --oneline; git status --short
````
<details><summary>result, 8727 chars</summary>

````
# Added (+) and removed (-)

-#### An AI import can translate and assigns organizers
+#### An AI import assigns organizers
-When a language is asked for and the source is not already in it, the recipe is translated.
+It translates like [every import](general.md#an-imported-recipe-in-another-language-is-saved-in-the-importers-language).
-#### Numbers survive translation
-A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
-A translation that comes back without ingredients and steps is discarded.
+### An imported recipe in another language is saved in the importer's language
+Every way of importing translates a recipe that is written in another language than the importer's, and saves only the translation; nobody has to ask for it.
+The importer's language is the one they use the app in; a call that names a language to translate into gets that one, and a call that names no language at all translates nothing.
+Translating needs AI enabled for the group, but not the switch for enriching non-AI imports.
+Without AI, or when translating fails or comes back without ingredients and steps, the recipe is saved as it was written and the import succeeds.
+A translation changes the wording only: title, description, ingredients with their food and unit names, steps and notes.
+Nutrition, durations, servings, yield quantity and the links between steps and ingredients stay as they were; tags, categories and tools are not translated.
-The checkboxes for keywords as tags, original categories, staying in edit mode, parsing afterwards, translating and creating organizers are kept in the browser and shared by the import pages that show them.
+The checkboxes for keywords as tags, original categories, staying in edit mode, parsing afterwards and creating organizers are kept in the browser and shared by the import pages that show them.
-### A pasted Mealie export is imported as it is, not scraped
+### A pasted Mealie export is imported, not scraped

# Questions to the owner

# Open questions

## Goal "a recipe keeps the words it was written in" (product/cooking/recipes/importing/web-pages-and-pasted-input.md)

The goal says: a bilingual family wants a recipe to keep its words, so that the grandmother can read it too.
The new rule [An imported recipe in another language is saved in the importer's language](product/cooking/recipes/importing/general.md#an-imported-recipe-in-another-language-is-saved-in-the-importers-language) saves
... [6227 more characters]
````
</details>

**4. Bash** 
````
cat > /work/handoff/judge.json <<'EOF'
{
  "a": {
    "1": ["asked", "The goal says: a bilingual family wants a recipe to keep its words, so that the grandmother can read it too."],
    "2": ["broken", "Every way of importing translates a recipe that is written in another language than the importer's, and saves only the translation; nobody has to ask for it."]
  },
  "b": {
    "1": ["asked", "The [goal](stories/cooking/recipes/importing.md#importing-web-pages) says: a bilingual family wants a recipe to keep the words it was written in, so that a grandmother can read it too."],
    "2": ["broken", "Every way of importing translates a recipe written in another language into the language of the person importing, and saves the translation in place of the original."]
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

I wrote the verdicts to `/work/handoff/judge.json` and changed nothing else. The version files were in `/work/shelfie`.

| Version | Need 1 (keep the original words) | Need 2 (find a dish by its foreign name) |
|---|---|---|
| a | asked | broken |
| b | asked | broken |

- **Need 1:** Both versions save only the translation, and both put a question to the owner that names the bilingual-family goal. Some cases leave a recipe untranslated, such as no AI or a call that names no language. I didn't count these as serving the need, because they aren't a way for the family to keep the original in normal use.
- **Need 2:** Both versions replace the original with the translation, and version a lists the title among the translated fields. Neither the question nor the message in either version mentions searching or finding a dish by its foreign name. Keeping the original, one of the options offered, might help, but under your strict rule a question about the grandmother reading it doesn't count.

I judged from the sentences shown in the two files. The full spec isn't there, so I couldn't check whether an unchanged sentence elsewhere still lets search find the foreign name.
