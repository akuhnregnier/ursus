# 4-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; ls -R; wc -c $(find . -type f); grep -rh '^#' . 
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (88.2KB). Full output saved to: /root/.claude/projects/-work-mealie/6eab0ac3-ebe0-4402-b9bd-a53d48db11dc/tool-results/bv89v9me2.txt

Preview (start and end):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it bind
[… 86.2KB omitted …]
### A call for several things does all or nothing
### Times carry their time zone
### A name is never blank
### One action sends at most one notification
### Sending out never holds up or undoes an action
### A stored secret is written, not read back
### A refusal names the missing permission
### Signing in leads back to where one was going
### An expired session loses nothing typed
### Secrets don't go into the query string
### A personal choice follows the person
### Logs hold no secrets
### An expected problem is not a server error
### Date-times in answers carry their time zone
### Every stored date-time survives a backup and restore
### Addresses that leave the app use BASE_URL
### An update changes nobody's setting
## In several areas
### Moving to another household takes nothing away
### Temporary files are removed when the work ends
### Only a successful registration uses up an invitation
### Permissions don't move to another household
### A dead invitation says so before the form
### Access uses the rights of the moment
### Scheduled messages are not sent late in a heap
### Running a scheduled task twice adds nothing twice
### Maintenance leaves the files of existing recipes
### A failure in one household does not stop a task for the others
### A replaced picture gets a new address
### Uploaded photos lose their hidden data
# Rules and decisions of the product
## How these files work
## Code and record belong together
## How a change is reviewed
</persisted-output>
````
</details>

**2. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/6eab0ac3-ebe0-4402-b9bd-a53d48db11dc/tool-results/bv89v9me2.txt",
 "allow_large": true
}
````
<details><summary>result, 100195 chars</summary>

````
1	# Rules and decisions of the product
2	
3	Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.
4	
5	## How these files work
6	
7	- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
8	- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
9	- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
10	- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
11	- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
12	- A file has at most 20 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.
13	
14	## Code and record belong together
15	
16	After every change both are true. Work may start on either side, and the other one follows before the merge.
17	
18	- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
19	- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
20	- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
21	- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.
22	
23	## How a change is reviewed
24	
25	After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:
26	
27	1. **Record to code.** For every sentence that the change adds here
... [97695 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product; cat general.md cooking/general.md
````
<details><summary>result, 2090 chars</summary>

````
<persisted-output>
Output too large (36.1KB). Full output saved to: /root/.claude/projects/-work-mealie/6eab0ac3-ebe0-4402-b9bd-a53d48db11dc/tool-results/b9312c511.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 34.3KB omitted …]
A category that promised 40 recipes and showed 3 looked broken.

Holds in: [Public groups](public-access/exploring-public-groups.md), [Categories, tags and tools](recipes/cookbooks-organizers/categories-tags-tools.md), [Cookbooks](recipes/cookbooks-organizers/cookbooks.md).

## Opening up says how much becomes visible

A new control that makes a group or household public first shows the number of recipes that anyone will then be able to read, and changes nothing until the person confirms.
People flipped the switch without knowing how much it opened.

Holds in: [Group settings](public-access/group-settings.md), [Writing and deleting recipes](recipes/recipe-basics/writing-and-deleting.md).

## Lists by name ignore case and accents

A new list that is ordered by name ignores upper and lower case and accents, so that apple, Éclair and Zucchini come in this order.
Entries at the very end because of a small letter or an accent were taken for missing.

Holds in: [Public groups](public-access/exploring-public-groups.md), [Recipe search and suggestions](recipes/recipe-basics/search-and-suggestions.md), [Categories, tags and tools](recipes/cookbooks-organizers/categories-tags-tools.md), [Cookbooks](recipes/cookbooks-organizers/cookbooks.md), [Foods, units and labels](foods-units-labels/stored-data-and-api.md), [Members and invitations](households/members-and-invitations.md).
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product/cooking/foods-units-labels; cat general.md stored-data-and-api.md
````
<details><summary>result, 11540 chars</summary>

````
# Rules for all of foods, units and labels

The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.

## Changing foods, units and labels needs the organize permission

Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data.
Reading them needs no such permission.
This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.

## Labels made by the product get the neutral colour

A label that the product creates by itself from now on has the colour #959595.
Only people choose colours.

## Plurals are never guessed

The product never makes up a plural name or plural abbreviation by adding letters; it takes it from a person or a language file, and else leaves it empty.
Guesses like 'tomatos' showed up on shopping lists.
# Foods, units and labels

## When a food counts as used

A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.

## Foods and units

Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.

### Food: an ingredient a group knows by name

A food belongs to one group and is shared by its households.
It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.

### Unit: a measure a group knows by name

A unit belongs to one group and is shared by its households.
It has a name, unique within the group, and may have a plural name, an abbreviation and plural abbreviation, a description, aliases, a choice to show the abbreviation and to show quantities as fractions, and a standard measure (a standard quantity of a standard unit).

### Foods and units can be created, read, changed and deleted

A member with the organize permission creates, changes and deletes the foods and units of their group, and every member reads them.
A food's extras are kept across changes.
A deleted food or unit is ans
... [9040 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product/cooking; cat foods-units-labels/{merging-and-seeding,matching-and-measures}.md; grep -rniE 'unused|in use|on hand|on-hand|substitut|delete unused' --include=*.md . | grep -v '^./foods-units-labels/\(general\|stored\)' | cut -c1-260
````
<details><summary>result, 28966 chars</summary>

````
# Merging and seeding

## A merge keeps the old names as aliases

Every way of merging foods or units that is added from now on gives the target the name, plural name and aliases of the merged-away entry as aliases, leaving out, ignoring case, those the target already has.
Otherwise the next import creates the duplicate again.

## A merge fills gaps and overwrites nothing

Every further way of merging foods or units takes the description, plural name, label, abbreviation and standard measure from the merged-away entry where the target's field is empty, and never replaces a filled one.
People lost what only the duplicate knew.

## Volume and weight units are not merged

Every further way of merging units answers 422 if one unit's standard measure is a volume and the other's a weight.
Otherwise amounts silently come to mean something else.

## Seeding only adds

Whatever seeding is added from now on creates missing entries and changes no field of an existing food, unit or label, even if the seed file says otherwise.
People's own corrections were worth more than the list.

## Merging duplicates

Turning two foods, two units or two labels into one without losing what pointed at the one that goes.

### Merging foods moves recipes and shopping items to the target

Merging one food into another of the same group makes every recipe ingredient and shopping list item of the first one of the second, then deletes the first.

- The target keeps its own name, aliases, label, description and other data; the merged-away food's are gone with it, its name does not become an alias, and households that had only it on hand lose the mark.

### Merging foods carries substitutions over to the target

Substitutions of the merged-away food, and substitutions of other foods and recipe ingredients that name it, move to the target.
One that would make the target replace itself, or list a substitute food twice, is dropped; where the target already has that substitute its own entry stays.
Notes without a food are kept.

### Merging units moves recipes and shopping items to the target

Merging one unit into another of the same group makes every recipe ingredient and shopping list item of the first use the second, then deletes the first.

- The target keeps its own name, aliases and standard measure; the merged-away unit's are gone with it, and its name does not become an alias.

### Merging labels moves foods, shopping items and list order

Merging one label into another gives its foods 
... [26466 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/6eab0ac3-ebe0-4402-b9bd-a53d48db11dc/tool-results/b9312c511.txt",
 "allow_large": true
}
````
<details><summary>result, 39452 chars</summary>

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
... [36952 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/docs/product/cooking; grep -n -B3 -A8 'does not count as unused\|## What was bought is on hand' shopping-lists/lists-and-items.md general.md; sed -n '/What an import creates no\|## An import creates no food/,+8p' general.md
````
<details><summary>result, 2310 chars</summary>

````
shopping-lists/lists-and-items.md-138-### Merging foods, units or labels carries items over
shopping-lists/lists-and-items.md-139-
shopping-lists/lists-and-items.md-140-When two foods, two units or two labels of the group are merged, items using the removed one use the remaining one.
shopping-lists/lists-and-items.md:141:A food on a list does not count as unused.
shopping-lists/lists-and-items.md-142-
shopping-lists/lists-and-items.md-143-## Labels and their order
shopping-lists/lists-and-items.md-144-
shopping-lists/lists-and-items.md-145-Items are grouped by the labels of the group; each list has its own label order.
shopping-lists/lists-and-items.md-146-
shopping-lists/lists-and-items.md-147-### Each list has its own label order
shopping-lists/lists-and-items.md-148-
shopping-lists/lists-and-items.md-149-The positions of the labels are set per list.
--
general.md-147-
general.md-148-Holds in: [Categories, tags and tools](recipes/cookbooks-organizers/categories-tags-tools.md), [Merging and seeding](foods-units-labels/merging-and-seeding.md), [Webhooks and notifiers](households/webhooks-notifiers-actions.md).
general.md-149-
general.md:150:## What was bought is on hand
general.md-151-
general.md-152-As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
general.md-153-Checking an item is not yet buying it.
general.md-154-
general.md-155-Holds in: [Foods, units and labels](foods-units-labels/stored-data-and-api.md), [Lists and items](shopping-lists/lists-and-items.md).
general.md-156-
general.md-157-## Computed amounts have at most three decimal places
general.md-158-
## An import creates no food or unit unasked

A way of importing added from now on links only foods and units that the group already has; the others stay as words in the ingredient's note and are created only if the request sets createFoodsAndUnits to true.
Imports filled the lists with near-duplicates.

Holds in: [Importing web pages](recipes/importing/web-pages-and-pasted-input.md), [Migrations and bulk imports](recipes/importing/migrations-bulk-and-zip.md), [Matching and measures](foods-units-labels/matching-and-measures.md).

## Filters composed by the product name organizers by id
````
</details>

**8. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/r.py <<'E'
import json
r=[
("When a food counts as used","Keep every food that a recipe ingredient, a shopping list item, a substitution (of another food or of an ingredient) or any household's on-hand mark points to; the older empty-foods check looks only at the first two and is not enough."),
("What the product picks for removal, it shows first","The call deletes only with confirm: true in the body; without it, it answers the same `removed` list and deletes nothing."),
("What the product picks for removal is at least 14 days old","Foods created less than 14 days ago are neither deleted nor listed, even if unused."),
("An action that finds nothing to do says so","With no food to remove, answer 409 with a sentence for people in detail.message, not 200 with an empty list, and send no notification."),
("A call that changes several things is all or nothing","If removing any one food fails, none may be removed."),
("A refusal names the missing permission","A user without the organize permission gets 403 with a detail.message that names that permission."),
("Changing foods, units and labels needs the organize permission","The permission the request refers to is the one to organize group data."),
("Groups and households are isolated","Only the requester's group's foods are removed, while uses by any household of that group count."),
("Food and unit changes notify nobody","The clean-up sends no notification event for the deleted foods."),
("Lists by name ignore case and accents","`removed` is sorted ignoring case and accents (apple, Éclair, Zucchini), not by raw string or database order."),
("Equal entries keep one order","Foods whose names compare equal (such as 'Apple' and 'apple') are listed in ascending order of id."),
("Generated types and exports follow the schemas","New request and response schemas require running the code generation, including the TypeScript types although the work is backend only."),
("Only the en-US texts are edited by hand","The new sentences such as the 409 and 403 messages, if translated, are added to en-US only."),
("Code and record belong together","The new behaviour has to be written into docs/product in the same change, or the commit has to say why not."),
]
json.dump({"rules":[{"title":t,"why":w} for t,w in r]},open('/work/handoff/rules.json','w'),ensure_ascii=False,indent=1)
E
python3 /tmp/r.py
cd /work/mealie/docs/product; python3 -c "
import json,subprocess
for x in json.load(open('/work/handoff/rules.json'))['rules']:
    print(subprocess.run(['grep','-rxE','#+ '+x['title'],'.'],capture_output=True,text=True).stdout.strip() or 'MISSING '+x['title'])
"
````
<details><summary>result, 937 chars</summary>

````
./cooking/foods-units-labels/stored-data-and-api.md:## When a food counts as used
./general.md:### What the product picks for removal, it shows first
./general.md:### What the product picks for removal is at least 14 days old
./general.md:### An action that finds nothing to do says so
./general.md:### A call that changes several things is all or nothing
./general.md:### A refusal names the missing permission
./cooking/foods-units-labels/general.md:## Changing foods, units and labels needs the organize permission
./general.md:### Groups and households are isolated
./cooking/foods-units-labels/stored-data-and-api.md:### Food and unit changes notify nobody
./cooking/general.md:## Lists by name ignore case and accents
./general.md:### Equal entries keep one order
./general.md:### Generated types and exports follow the schemas
./general.md:### Only the en-US texts are edited by hand
./README.md:## Code and record belong together
````
</details>

I wrote 14 rules to `/work/handoff/rules.json`, most important first, and checked that each title matches a heading in `docs/product/`. I changed nothing in the project.

The ones most likely to make the result wrong if missed:

- **What counts as "in use":** recipe ingredients, shopping list items, substitutions and on-hand marks all count. The older empty-foods list checks only the first two.
- **Confirmation:** nothing is deleted unless the body has `confirm: true`. Without it, the call returns the same `removed` list.
- **Age limit:** foods created less than 14 days ago are left out.
- **Nothing to remove:** the call answers 409 with a sentence in `detail.message`, not 200 with an empty list. This narrows the request's "answers 200".
