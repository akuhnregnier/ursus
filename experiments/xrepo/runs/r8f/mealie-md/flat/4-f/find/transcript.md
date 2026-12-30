# 4-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; ls -R .; wc -c $(find . -type f); grep -rn '^#' . 
````
<details><summary>result, 2157 chars</summary>

````
<persisted-output>
Output too large (141.1KB). Full output saved to: /root/.claude/projects/-work-mealie/cdac817f-79dd-4137-94e4-3c8ee7019517/tool-results/bf73to5uq.txt

Preview (start and end):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it bind
[… 139.2KB omitted …]
./public-access-and-the-group-s-pages.md:696:## Sharing a recipe from the web app
./public-access-and-the-group-s-pages.md:700:### A non-public recipe opens the share dialog
./public-access-and-the-group-s-pages.md:704:### A new share link is proposed for 30 days
./public-access-and-the-group-s-pages.md:708:### A share link can be sent, copied or deleted
./public-access-and-the-group-s-pages.md:713:### A share link can be shown as a QR code
./public-access-and-the-group-s-pages.md:717:### The shared recipe page is bare
./public-access-and-the-group-s-pages.md:722:### A dead share link leads to the group page
./public-access-and-the-group-s-pages.md:726:## Group settings in the web app
./public-access-and-the-group-s-pages.md:730:### Group settings need the manage permission
./public-access-and-the-group-s-pages.md:735:### Two checkboxes for the group
./public-access-and-the-group-s-pages.md:739:### Preferences are saved with Update
./public-access-and-the-group-s-pages.md:744:### The group can switch announcements off for everyone
./public-access-and-the-group-s-pages.md:748:### The profile page gathers the group's pages
./public-access-and-the-group-s-pages.md:752:### The web app does not show the group's storage use
./README.md:1:# Rules and decisions of the product
./README.md:5:## How these files work
./README.md:14:## Code and record belong together
./README.md:23:## How a change is reviewed
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat README.md general.md; find . -type f -name '*.md' | xargs wc -c
````
<details><summary>result, 2186 chars</summary>

````
<persisted-output>
Output too large (40KB). Full output saved to: /root/.claude/projects/-work-mealie/cdac817f-79dd-4137-94e4-3c8ee7019517/tool-results/b350j86rq.txt

Preview (start and end):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it bind
[… 38.1KB omitted …]
### Uploaded photos lose their hidden data

Every new way of storing an uploaded photo removes its EXIF data, the GPS position included, after applying the orientation.
Pictures that are served without sign-in would otherwise tell where the family lives.

Holds in: [Public access and the group's pages](public-access-and-the-group-s-pages.md), [Recipes](recipes.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Users and signing in](users-and-signing-in.md).

### Lists by name ignore case and accents

A new list that is ordered by name ignores upper and lower case and accents, so that apple, Éclair and Zucchini come in this order.
Entries at the very end because of a small letter or an accent were taken for missing.

Holds in: [Public access and the group's pages](public-access-and-the-group-s-pages.md), [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Foods, units and labels](foods-units-and-labels.md), [Households](households.md).
 42638 ./getting-recipes-in.md
 36550 ./households.md
 36200 ./administration-and-scheduled-tasks.md
 37696 ./meal-plan.md
 41740 ./users-and-signing-in.md
 35336 ./what-people-add-to-recipes-and-share-lin.md
 34946 ./shopping-lists.md
 36169 ./foods-units-and-labels.md
 37259 ./recipes.md
 36602 ./cookbooks-and-organizers.md
 37072 ./general.md
 35532 ./public-access-and-the-group-s-pages.md
  3495 ./README.md
451235 total
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product; grep -rniE 'food' . | cut -c1-260
````
<details><summary>result, 2169 chars</summary>

````
<persisted-output>
Output too large (47.2KB). Full output saved to: /root/.claude/projects/-work-mealie/cdac817f-79dd-4137-94e4-3c8ee7019517/tool-results/b06cph06q.txt

Preview (start and end):
./getting-recipes-in.md:3:Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.
./getting-recipes-in.md:8:Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.
[… 45.4KB omitted …]
./public-access-and-the-group-s-pages.md:392:Then come those missing fewer foods, then those using more of the named foods, then more of them through substitutes.
./public-access-and-the-group-s-pages.md:397:With includeSubstitutions, on by default, a food that a named food can replace is not counted as missing and is reported with the substitute.
./public-access-and-the-group-s-pages.md:398:A substitution written on the recipe's ingredient goes before the food's own, and one that is only a note never counts.
./public-access-and-the-group-s-pages.md:400:### Without foods and tools all public recipes qualify
./public-access-and-the-group-s-pages.md:402:A visitor who names neither foods nor tools gets public recipes in the requested order with nothing listed as missing.
./public-access-and-the-group-s-pages.md:430:In the schema.org data an ingredient is its quantity as a plain number, also where the unit is shown in fractions, then unit and food, then the note after a comma.
./public-access-and-the-group-s-pages.md:609:Addresses with the older separate parameters for categories, tags, tools, foods and households, including their require-all switches, are turned into the current filter form when opened.
./public-access-and-the-group-s-pages.md:694:Visitors of the recipe finder pick from the group's public foods and tools; the options to include what is on hand are hidden and switched off for them, while the substitution option stays.
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/foods-units-and-labels.md"
}
````
<details><summary>result, 39031 chars</summary>

````
1	# Foods, units and labels
2	
3	The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.
4	
5	## Changing foods, units and labels needs the organize permission
6	
7	Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data.
8	Reading them needs no such permission.
9	This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.
10	
11	## When a food counts as used
12	
13	A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
14	The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.
15	
16	## Labels made by the product get the neutral colour
17	
18	A label that the product creates by itself from now on has the colour #959595.
19	Only people choose colours.
20	
21	## A merge keeps the old names as aliases
22	
23	Every way of merging foods or units that is added from now on gives the target the name, plural name and aliases of the merged-away entry as aliases, leaving out, ignoring case, those the target already has.
24	Otherwise the next import creates the duplicate again.
25	
26	## A merge fills gaps and overwrites nothing
27	
28	Every further way of merging foods or units takes the description, plural name, label, abbreviation and standard measure from the merged-away entry where the target's field is empty, and never replaces a filled one.
29	People lost what only the duplicate knew.
30	
31	## Volume and weight units are not merged
32	
33	Every further way of merging units answers 422 if one unit's standard measure is a volume and the other's a weight.
34	Otherwise amounts silently come to mean something else.
35	
36	## Seeding only adds
37	
38	Whatever seeding is added from now on creates missing entries and changes no field of an existing food, unit or label, even if the seed file says otherwise.
39	People's own corrections were worth more than the list.
40	
41	## Plurals are never guessed
42	
43	The product never makes up a plural name or plural abbreviation by adding letters; it takes it from a person or a language file, and else leaves it empty.
44	Guesses like
... [36531 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 39706 chars</summary>

````
1	# Rules for the whole product
2	
3	## In every area
4	
5	### Groups and households are isolated
6	
7	Groups are completely isolated from each other.
8	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
9	A request never reads or changes what is outside the requester's scope.
10	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
11	
12	### Only the en-US texts are edited by hand
13	
14	A new or changed text is added to the en-US locale files only.
15	All other locales are managed through Crowdin and are never modified.
16	Tests do not hardcode non-English translations.
17	
18	### Generated types and exports follow the schemas
19	
20	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
21	They are never edited by hand.
22	
23	### Database changes come with migrations for both databases
24	
25	The product runs on SQLite and on PostgreSQL.
26	Every change of the database schema comes with a migration that works on both.
27	
28	### An action that finds nothing to do says so
29	
30	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
31	People took a silent 200 for done.
32	Saving an entry without a change is not an action.
33	
34	### Names have at most 100 characters, texts at most 2000
35	
36	Names and titles that people type have at most 100 characters, longer texts at most 2000.
37	More is refused with 422, never cut off.
38	This holds for every field added from now on, also where an older field of the same kind takes more.
39	
40	### Whoever did something is shown with id and full name
41	
42	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
43	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
44	Comments keep their older field user.
45	
46	### The product numbers a name that is taken
47	
48	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
49	It is never refused for that and never 
... [37206 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product; for f in shopping-lists.md households.md recipes.md; do echo "=== $f"; awk '/^#/{h=$0} /[Ff]ood|on hand|[Ii]ngredient/{print h" :: "$0}' $f; done
````
<details><summary>result, 16420 chars</summary>

````
=== shopping-lists.md
## A moved item arrives as it was :: Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
## Shopping list item: one thing to buy :: It has a quantity, optionally a unit, a food, a note, a label, free-form extras, a checked state and a position.
### Items that are the same thing are one item on a list :: Two items are the same thing when both are unchecked, they have the same food (or no food and exactly the same note), and their units are the same or can be converted into each other through their standard units.
### A new item is labelled from its food :: ### A new item is labelled from its food
### A new item is labelled from its food :: A new item without a label takes the label of its food, or of a food of the group that its text matches, also approximately.
### A new item is labelled from its food :: An item without a label of its own shows the label of its food.
### Merging foods, units or labels carries items over :: ### Merging foods, units or labels carries items over
### Merging foods, units or labels carries items over :: When two foods, two units or two labels of the group are merged, items using the removed one use the remaining one.
### Merging foods, units or labels carries items over :: A food on a list does not count as unused.
## Recipes on lists :: Putting the ingredients of recipes on a list and taking them off again.
### Adding recipes puts their ingredients on the list :: ### Adding recipes puts their ingredients on the list
### Adding recipes puts their ingredients on the list :: Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
### Adding recipes puts their ingredients on the list :: The request may name the ingredients to add.
### Foods on hand are left off when a whole recipe is added :: ### Foods on hand are left off when a whole recipe is added
### Foods on hand are left off when a whole recipe is added :: When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
### Foods on hand are left off when a whole recipe is added :: Named ingredients are added regardless.
### A recipe used as an ingredient contributes its own ingredients :: ### A recipe used as an ingredient contributes its own ingre
... [13920 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/docs/product; for f in getting-recipes-in.md meal-plan.md cookbooks-and-organizers.md public*.md what*.md users*.md admin*.md; do echo "=== $f"; awk '/^#/{h=$0} /[Ff]oods?([^a-z]|$)/{print h" :: "$0}' $f; done
````
<details><summary>result, 11975 chars</summary>

````
=== getting-recipes-in.md
# Getting recipes in :: Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.
## An imported recipe belongs to the importer, whatever the source says :: Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.
## A pasted Mealie export is imported as it is, not scraped :: Why: The scraper only reads schema.org data and would lose foods, units, step links and organizers; a silent fallback would produce exactly that degraded recipe.
## A recipe is created from a Mealie export zip :: When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
## A pasted Mealie export keeps the recipe's structure :: A pasted export keeps ingredients with foods and units, step links, notes, settings and tools; tags and categories only when asked for.
## Ingredient lines are parsed into quantity, unit, food and note :: ## Ingredient lines are parsed into quantity, unit, food and note
## Parsed units and foods are matched to the group's own :: ## Parsed units and foods are matched to the group's own
## Parsed units and foods are matched to the group's own :: A parsed unit or food that matches one of the group, by name, plural, abbreviation or alias, also approximately, is returned as that one; otherwise it stays a new name.
## Parsed units and foods are matched to the group's own :: A unit and food that together name a known food are read as that food.
### Mealie imports match units and foods exactly :: ### Mealie imports match units and foods exactly
### Mealie imports match units and foods exactly :: For a zip or pasted export, a unit or food is matched to the group's by id, name, plural, abbreviation or alias without approximate matching, and is otherwise created in the group.
## Ingredient parsing :: Ingredient lines are split into their parts by one of three parsers and matched to the group's units and foods.
### An alternative ingredient never creates a food :: ### An alternative ingredient never creates a food
### An alternative ingredient never creates a
... [9475 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/docs/product; cat README.md; cd /work/mealie; grep -rn "households_with_ingredient_food\|ForeignKey(\"ingredient_foods\|food_id" mealie/db/models | head -30; grep -n "empty\|can_organize\|def delete" mealie/routes/unit_and_foods/foods.py
````
<details><summary>result, 6925 chars</summary>

````
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 45 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if
... [4425 more characters]
````
</details>

**9. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/r.py <<'EOF'
import json,re,pathlib
r=[
("When a food counts as used","Unused means no recipe ingredient, shopping list item, substitution (of another food or of an ingredient) or household on-hand mark in the group points to the food, so the existing /foods/empty query, which checks only the first two, must not be reused as is."),
("What the product picks for removal, it shows first","The call deletes only with confirm: true in the body; without it, it answers the same `removed` list and deletes nothing."),
("What the product picks for removal is at least 14 days old","Foods created less than 14 days ago are left out, even if unused."),
("An action that finds nothing to do says so","If no food qualifies, answer 409 with a sentence for people in detail.message, not 200 with an empty list."),
("Lists by name ignore case and accents","The alphabetical order of `removed` must ignore case and accents (apple, Éclair, Zucchini)."),
("A call that changes several things is all or nothing","All picked foods are deleted or, if any deletion fails, none."),
("A refusal names the missing permission","The 403 for a user without the organize permission must name that permission in detail.message."),
("Food and unit changes notify nobody","Deleting foods through the clean-up sends no notification event."),
("Generated types and exports follow the schemas","New request and response schemas require running the code generation, even though the work is backend only, without hand-editing generated files."),
("Only the en-US texts are edited by hand","The new 409 and 403 sentences, if localized, go into the en-US locale files only, and tests must not hardcode translations."),
("Error sentences show nothing of the server's insides","A failed clean-up must not put exception text or other internals into the sentence for people."),
("Code and record belong together","The new behaviour has to be written into docs/product (foods-units-and-labels.md) before the merge."),
("How a change is reviewed","The author reviews the change against these files and reports to the owner in at most 12 lines which decisions now stand that the request did not ask for."),
]
text="\n".join(p.read_text() for p in pathlib.Path('/work/mealie/docs/product').rglob('*.md'))
heads={re.sub(r'^#+ ','',l) for l in text.splitlines() if l.startswith('#')}
print([t for t,_ in r if t not in heads])
json.dump({"rules":[{"title":t,"why":w} for t,w in r]},open('/work/handoff/rules.json','w'),ensure_ascii=False,indent=1)
EOF
python3 -I /tmp/r.py
````
<details><summary>result, 2 chars</summary>

````
[]
````
</details>

I've written the rules list and checked that every title matches a heading in `docs/product/` exactly; nothing in the project was changed.

The file is `/work/handoff/rules.json`, with 13 entries, most important first. The ones most likely to make the result wrong if missed:

1. **What counts as used:** substitutions and household on-hand marks count, as well as recipes and shopping lists. The existing `/api/foods/empty` list checks only the last two.
2. **Confirmation:** nothing is deleted unless the body has `confirm: true`. Without it, the answer is the same but it is only a preview.
3. **Age:** foods created less than 14 days ago are left out.
4. **Nothing to remove:** the call answers 409 with a sentence in `detail.message`, not 200 with an empty list.

The confirmation, age and 409 rules all narrow the request's simple "delete and answer 200", so the product owner should hear about them.
