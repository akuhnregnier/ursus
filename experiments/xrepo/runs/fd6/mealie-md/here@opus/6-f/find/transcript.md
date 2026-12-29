# 6-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; find . -type f | xargs wc; grep -rn '^#' . | wc -l; ls -la /work/handoff
````
<details><summary>result, 2603 chars</summary>

````
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

- [Rules for the whole product](general.md)
- [Meal plan](meal-plan.md)
- [Recipes](recipes.md)
- [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md)
- [Getting recipes in](getting-recipes-in.md)
- [Cookbooks and organizers](cookbooks-and-organizers.md)
- [Foods, units and labels](foods-units-and-labels.md)
- [Shopping lists](shopping-lists.md)
- [Households](households.md)
- [Users and signing in](users-and-signing-in.md)
- [Administration and scheduled tasks](administration-and-scheduled-tasks.md)
- [Public access and the group's pages](public-access-and-the-group-s-pages.md)

## How these files work

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area. A rule stands once, in the area where it was made, and `Applies to` says where else it holds. There it is listed under `Also holds here`: read those that could matter for your task.
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, that `Applies to` and `Also holds here` agree, and that entries, tests and code change together.
   945   8838  63601 ./getting-recipes-in.md
   930   7555  55079 ./households.md
   872   7094  48501 ./administration-and-scheduled-tasks.md
   927   8250  56611 ./meal-plan.md
   899   8088  57735 ./users-and-signing-in.md
  1023   7824  55970 ./what-people-add-to-recipes-and-share-lin.md
   933   7542  54610 ./shopping-lists.md
   901   7577  52972 ./foods-units-and-labels.md
   902   7759  57495 ./recipes.md
   907   7633  54702 ./cookbooks-and-organizers.md
    86    846   7494 ./general.md
   936   7592  55562 ./public-access-and-the-group-s-pages.md
    25    282   1880 ./README.md
 10286  86880 622212 to
... [103 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat general.md; head -c 29000 recipes.md
````
<details><summary>result, 2146 chars</summary>

````
<persisted-output>
Output too large (35.6KB). Full output saved to: /root/.claude/projects/-work-mealie/07cceb00-81c3-4e5d-85f2-840f9715b623/tool-results/b4orotl2a.txt

Preview (start and end):
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
[… 33.8KB omitted …]
Follows: [Recipe: owned by a user and household, shared with the group](#recipe-owned-by-a-user-and-household-shared-with-the-group).

Tests: [test_recipe_image_upload](../../tests/integration_tests/user_recipe_tests/test_recipe_image_assets.py), [test_recipe_update_without_image_field_keeps_image](../../tests/integration_tests/user_recipe_tests/test_recipe_image_assets.py), [test_recipe_update_can_still_clear_image](../../tests/integration_tests/user_recipe_tests/test_recipe_image_assets.py), [test_write_image_preserves_existing_files_when_webp_is_invalid](../../tests/unit_tests/services_tests/test_recipe_data_service.py)

### Attaching files to a recipe

A file is attached to a recipe by upload, or an image of at most 5 MiB by URL. Only listed image, video, audio, document and data types are accepted, never anything a browser would run, such as HTML or SVG. A file is stored inside the recipe's own folder, never overwrites another, and is served as a download with type sniffing off.

Follows: [Recipe: owned by a user and household, shared with the group](#recipe-owned-by-a-user-and-household-shared-with-the-group).

Tests: [test_recipe_assets_create](../../tests/integration_tests/user_recipe_tests/test_recipe_image_assets.py), [test_recipe_assets_create_duplicate_name](../../tests/integration_tests/user_recipe_tests/test_recipe_image_assets.py), [test_recipe_asset_exploit](../../tests/integration_tests/user_recipe_tests/test_recipe_image_assets.py),
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product; tail -c +29001 recipes.md
````
<details><summary>result, 28494 chars</summary>

````
[test_create_asset_from_url](../../tests/integration_tests/user_recipe_tests/test_recipe_asset_from_url.py)

### Exporting one recipe

A user gets a recipe of their own household through an export template or as a PDF; for a recipe of another household both answer 404, although it can be read. Another group's recipe answers 404 too. A share link gives it as a zip holding its JSON and original image.

Follows: [Recipe: owned by a user and household, shared with the group](#recipe-owned-by-a-user-and-household-shared-with-the-group).

Tests: [test_get_available_exports](../../tests/integration_tests/user_recipe_tests/test_recipe_export_as.py), [test_get_recipe_as_pdf](../../tests/integration_tests/user_recipe_tests/test_recipe_export_pdf.py), [test_get_recipe_as_pdf_other_group_not_found](../../tests/integration_tests/user_recipe_tests/test_recipe_export_pdf.py)

### Exporting several recipes

Chosen recipes of the requester's household are packed, with their files, into one archive that is listed for the group and downloaded with a file token. Exports expire after a day and can all be purged.

Follows: [Recipe: owned by a user and household, shared with the group](#recipe-owned-by-a-user-and-household-shared-with-the-group).

Tests: [test_bulk_export_recipes](../../tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py)

## What a new recipe body may hold

How the calls that make a recipe (POST /api/recipes and its create and import routes) read what they are given and what they answer at the edges.

### The server sets who owns a new recipe

A recipe made by name, by import or by duplication belongs to the requester, their household and their group, whatever owner, household or group the input names.

Why: A recipe saved from input built elsewhere could keep another owner.

Applies to: [What a new recipe body may hold](#what-a-new-recipe-body-may-hold), [Copies and removals](#copies-and-removals).

### Recipe bodies are read leniently

In a recipe body, null lists count as empty, null servings and yield quantity as 0, and numbers given for yield or time texts become text. Ingredients may be a list of plain strings, which become note lines, and tags, categories and tools may be lists of names.

Why: The same draft shape is built by scrapers, importers and migrations and sent by clients, so every field is optional.

Applies to: [What a new recipe body may hold](#what-a-new-recipe-body-may-hold), [What an update stores](#what-an-update-stores).

... [25994 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product; grep -niE 'scal(e|ing)|servings|yield|factor|multipl|fraction|round|decimal' *.md | grep -v '^recipes.md\|^general.md' | cut -c1-420
````
<details><summary>result, 20933 chars</summary>

````
administration-and-scheduled-tasks.md:186:Tests: [test_delete_user_hands_recipes_to_household_member](../../tests/integration_tests/admin_tests/test_admin_user_actions.py), [test_delete_user_prefers_admin](../../tests/integration_tests/admin_tests/test_admin_user_actions.py), [test_delete_last_household_user_hands_recipes_to_group_member](../../tests/integration_tests/admin_tests/test_admin_user_actions.py), [test_de
administration-and-scheduled-tasks.md:322:When a group or household is created, spaces around the name are removed. A name that is empty after that answers 422.
administration-and-scheduled-tasks.md:532:Sizes are text in bytes, KB, MB, GB or TB in steps of 1024 with up to two decimals. The storage view lists temp, backups, groups, recipes and users; a folder that does not exist counts as 0 bytes.
cookbooks-and-organizers.md:219:Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422. The slug follows the name, whatever slug is sent; a taken one gets a number appended.
cookbooks-and-organizers.md:349:### Only double quotes surround a value
cookbooks-and-organizers.md:351:Double quotes around a value are removed before comparing; single quotes are part of the value, so name = 'apple' does not find Apple. An empty pair of quotes is kept as two quote characters.
cookbooks-and-organizers.md:367:The units of a $NOW shift are case-sensitive: m is months and M minutes. There is no unit for weeks, and a shift with a fraction, another unit or another sign than + or - gets 400.
cookbooks-and-organizers.md:457:### Spaces around names
cookbooks-and-organizers.md:459:Spaces around the name of a category or tag are removed when it is saved. A tool's name is stored exactly as sent.
cookbooks-and-organizers.md:795:While any row lacks a value, or the parentheses do not pair up, the builder yields no filter, and the button that would save or apply it is disabled for cookbooks, meal plan rules and the advanced filter.
foods-units-and-labels.md:29:## Computed amounts have at most three decimal places
foods-units-and-labels.md:31:An amount that the product computes is rounded to three decimal places before it is stored. An amount that a person typed stays as typed.
foods-units-and-labels.md:95:Every colour field added from now on accepts exactly # followed by six hexadecimal digits and refuses anything else with 422. Colour words and short forms showed up as invisible chips.
foods-uni
... [18433 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product; cat general.md; head -c 18000 recipes.md | grep -v '^Tests:\|^Follows:\|^$'
````
<details><summary>result, 21041 chars</summary>

````
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
- [Only fields declared filterable can be filtered or sorted on](cookbooks-and-organizers.md#only-fields-declared-filterable-can-be-filtered-or-sorted-on)
- [Search ignores accents](foods-units-and-labels.md#search-ignores-accents)
- [Colours are six-digit hex](foods-units-and-labels.md#colours-are-six-digit-hex)
- [Ready-made content comes in the chosen language](foods-units-and-labels.md#ready-made-content-comes-in-the-chosen-lan
... [18541 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product; head -c 33000 recipes.md | tail -c +17500 | grep -v '^Tests:\|^Follows:\|^$'
````
<details><summary>result, 7629 chars</summary>

````
/tests/integration_tests/user_recipe_tests/test_recipe_crud.py), [test_paste_mealie_export_keeps_contents](../../tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py)
### Saving changes to a recipe
An update, of one recipe or of a list of them, stores the new content and answers with it. On PUT, references from steps to ingredients or notes that the recipe no longer has are dropped.
Builds on: [Creating a recipe by name](#creating-a-recipe-by-name).
### Tags, categories and tools come from the recipe's group
A tag, category or tool sent with a recipe change is taken by its id if that belongs to the group, else matched by name or slug within the group, else created there. One of another group is never linked.
### A recipe as an ingredient of another
An ingredient may refer to another recipe of the group. A change that would make a recipe contain itself, directly or through others, is refused with 400. On PUT, a reference by id or slug that finds no recipe in the group answers 404.
### Handing a recipe to another owner
The owner or an admin may give a recipe to another user or household of the group. Unless a household is named, the recipe moves to the new owner's household. Others get 403, and a user of another group is not accepted.
### Duplicating a recipe
Any user of the group can duplicate a recipe, under a new name if given. The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the image and assets. Settings are copied from the original; comments are not.
### Deleting recipes
Deleting a recipe, or several at once, removes it with its image and assets. A bulk delete that includes a recipe the requester may not delete deletes none.
### Tagging, categorizing and settings in bulk
Several recipes of the requester's household are tagged, categorized or given the same settings at once. Tags and categories are added to those present; new settings replace the old ones except for the lock, which each recipe keeps. If one recipe may not be changed (403) or is not found among the household's recipes (404), none is changed.
## Reading and finding
Reading one recipe, and listing, filtering and searching the recipes of the group.
### Reading one recipe
A recipe is read by slug or id, with all its details, by every user of its group, whichever household it is of and also if that household is private. To other groups it answers 404.
### Listing 
... [5129 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/docs/product; for f in meal-plan foods-units-and-labels shopping-lists; do echo "=== $f"; head -165 $f.md | grep -v '^Tests:\|^Follows:\|^$'; done
````
<details><summary>result, 2182 chars</summary>

````
<persisted-output>
Output too large (29.6KB). Full output saved to: /root/.claude/projects/-work-mealie/07cceb00-81c3-4e5d-85f2-840f9715b623/tool-results/b3gnbgrqz.txt

Preview (first 2KB):
=== meal-plan
# Meal plan
A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.
Also holds here:
- [Cooking a dish once is recorded once](what-people-add-to-recipes-and-share-lin.md#cooking-a-dish-once-is-recorded-once)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Filters composed by the product name organizers by id](cookbooks-and-organizers.md#filters-composed-by-the-product-name-organizers-by-id)
- [A meal plan rule tells how many recipes it leaves](households.md#a-meal-plan-rule-tells-how-many-recipes-it-leaves)
- [Weeks start on the household's first day](households.md#weeks-start-on-the-households-first-day)
- [Running a scheduled task twice adds nothing twice](administration-and-scheduled-tasks.md#running-a-scheduled-task-twice-adds-nothing-twice)
- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
## A planned meal keeps its amount of food
When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.
Applies to: [Recipes](recipes.md).
## Another household's plan items do not exist
Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.
Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules).
## Changes replace the whole item
Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value. An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.
...
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/mealie/docs/product; for f in what-people-add-to-recipes-and-share-lin households getting-recipes-in; do echo "=== $f"; head -190 $f.md | grep -v '^Tests:\|^Follows:\|^$'; done
````
<details><summary>result, 1970 chars</summary>

````
<persisted-output>
Output too large (35.7KB). Full output saved to: /root/.claude/projects/-work-mealie/07cceb00-81c3-4e5d-85f2-840f9715b623/tool-results/btv7537tk.txt

Preview (start and end):
=== what-people-add-to-recipes-and-share-lin
# What people add to recipes, and share links
Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
Also holds here:
- [Planned is not yet cooked](meal-plan.md#planned-is-not-yet-cooked)
- [Where comments are switched off, nobody writes](recipes.md#where-comments-are-switched-off-nobody-writes)
[… 34KB omitted …]
## Import options are remembered in the browser
The checkboxes for keywords as tags, original categories, staying in edit mode, parsing afterwards, translating and creating organizers are kept in the browser and shared by the import pages that show them. Only parsing afterwards starts switched on.
Why: A user who imports repeatedly keeps the same choices; they are per browser, not per account.
Applies to: [Import pages for addresses and pasted data](#import-pages-for-addresses-and-pasted-data), [The Import with AI page](#the-import-with-ai-page).
## Going back does not import again
Before it opens the new recipe, the app replaces the history entry of the import page with a clean one, so going back shows an empty form.
Why: Back navigation must not repeat the import.
Applies to: [Import pages for addresses and pasted data](#import-pages-for-addresses-and-pasted-data), [The Import with AI page](#the-import-with-ai-page).
## Import report: what an import did, entry by entry
A bulk address import and a migration leave a report of their group, with one entry per thing that succeeded or failed. Its status is in progress until the end, then success when all entries succeeded, failure when none did, partial otherwise. Every member of the group, of any household, can list, read and delete the group's reports.
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/mealie/docs/product; for f in cookbooks-and-organizers users-and-signing-in administration-and-scheduled-tasks public-access-and-the-group-s-pages; do echo "=== $f"; head -160 $f.md | grep -v '^Tests:\|^Follows:\|^$'; done
````
<details><summary>result, 2018 chars</summary>

````
<persisted-output>
Output too large (35.5KB). Full output saved to: /root/.claude/projects/-work-mealie/07cceb00-81c3-4e5d-85f2-840f9715b623/tool-results/blbzi74hy.txt

Preview (start and end):
=== cookbooks-and-organizers
# Cookbooks and organizers
Categories, tags and tools sort a group's recipes; cookbooks are saved views of them. Both rest on the query filter, the language that lists are filtered with.
Also holds here:
- [What narrows recipes can be saved as a cookbook](recipes.md#what-narrows-recipes-can-be-saved-as-a-cookbook)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
[… 33.7KB omitted …]
Applies to: [A group's recipe page](#a-groups-recipe-page), [Public cookbooks and the recipe finder](#public-cookbooks-and-the-recipe-finder).
## Organizing pages of a group are for its members
The category, tag and tool pages, the cookbook list, the timeline and the create-recipe pages under /g/{group} need a sign-in, and a member of another group who opens them is sent to the start page.
Applies to: [Finding the way in the web app](#finding-the-way-in-the-web-app), [Public cookbooks and the recipe finder](#public-cookbooks-and-the-recipe-finder).
## More recipes load on scrolling
Recipe lists first load up to 64 recipes and then 32 more each time the end is reached. Coming back to a list restores the scroll position.
Applies to: [A group's recipe page](#a-groups-recipe-page), [Public cookbooks and the recipe finder](#public-cookbooks-and-the-recipe-finder).
## Recipes without a total time sort last
When sorted by total time, recipes that have none come at the end in either direction.
Applies to: [A group's recipe page](#a-groups-recipe-page), [Public cookbooks and the recipe finder](#public-cookbooks-and-the-recipe-finder).
## Random opens one of the listed recipes
The Random button above a recipe list opens one recipe picked from those matching the current search and filters. It is disabled while the list is empty.
</persisted-output>
````
</details>

**10. Bash** 
````
cd /root/.claude/projects/-work-mealie/*/tool-results/; head -c 24000 b3gnbgrqz.txt
````
<details><summary>result, 24035 chars</summary>

````
=== meal-plan
# Meal plan
A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.
Also holds here:
- [Cooking a dish once is recorded once](what-people-add-to-recipes-and-share-lin.md#cooking-a-dish-once-is-recorded-once)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Filters composed by the product name organizers by id](cookbooks-and-organizers.md#filters-composed-by-the-product-name-organizers-by-id)
- [A meal plan rule tells how many recipes it leaves](households.md#a-meal-plan-rule-tells-how-many-recipes-it-leaves)
- [Weeks start on the household's first day](households.md#weeks-start-on-the-households-first-day)
- [Running a scheduled task twice adds nothing twice](administration-and-scheduled-tasks.md#running-a-scheduled-task-twice-adds-nothing-twice)
- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
## A planned meal keeps its amount of food
When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.
Applies to: [Recipes](recipes.md).
## Another household's plan items do not exist
Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.
Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules).
## Changes replace the whole item
Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value. An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.
Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules).
## Malformed plan data is refused before anything changes
A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing. This holds for adding and changing entries, random picks and reordering.
Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#r
... [21535 more characters]
````
</details>

**11. Bash** 
````
cd /root/.claude/projects/-work-mealie/*/tool-results/; tail -c +24001 b3gnbgrqz.txt; head -c 20000 btv7537tk.txt
````
<details><summary>result, 26299 chars</summary>

````
er page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page. They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
Applies to: [List calls](#list-calls), [Item calls](#item-calls).
## Extras are replaced as a whole
The extras of lists and items are free key-value pairs. A change stores exactly the pairs sent, and a change without extras removes all of them.
Applies to: [List calls](#list-calls), [Item calls](#item-calls).
## Calls on a list answer with the whole list
Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.
Applies to: [List calls](#list-calls), [Adding recipes in detail](#adding-recipes-in-detail), [Removing recipes in detail](#removing-recipes-in-detail).
## New items go to the end of the list
Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place. People lost new entries in the middle of a list they had sorted.
## One call takes at most 100 items
Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed. A very large paste once left the app hanging in the shop.
## Checking says the state it wants
Every further call that checks items takes checked as true or false and never flips the current state. Two people tapping the same item unchecked it again.
## A moved item arrives as it was
Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there. People had to retype details that got lost on the way.
## A household has at most 50 shopping lists
Whatever is added from now on that would give a household its 51st shopping list answers 409 with a sentence for people in detail.message; the older call for creating a list doesn't check it yet. Forgotten lists made the right one hard to find.
## A label order is sent complete
Every further way of setting a list's label order takes the ids of all labels of the list, each exactly once; a missing, repeated or unknown one is refused with 422 and the order stays. Partial updates left two labels on the same position.
## Ingredients left off are named
When
... [23799 more characters]
````
</details>

**12. Bash** 
````
cd /root/.claude/projects/-work-mealie/*/tool-results/; tail -c +20001 btv7537tk.txt; echo; grep -A1 '^## ' blbzi74hy.txt | cut -c1-330 | head -c 13000
````
<details><summary>result, 29629 chars</summary>

````
ups or counts days by week starts the week on the household's preference firstDayOfWeek, not on Monday or on the server's locale. A week that began on the wrong day split the weekend's cooking.
Applies to: [Meal plan](meal-plan.md).
## Only a successful registration uses up an invitation
In every further way of joining by invitation, one use is taken only when the person has become a member; an attempt answered with an error leaves the number of uses as it was. A typo in the sign-up form cost people their only invitation.
Applies to: [Users and signing in](users-and-signing-in.md).
## Permissions don't move to another household
Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them. A moved member could suddenly manage people they had just met.
Applies to: [Administration and scheduled tasks](administration-and-scheduled-tasks.md).
## Sending out never holds up or undoes an action
Where an action of a person makes the product send something to another service, other than a test, it sends after the answer and gives up after 10 seconds; a failure is logged and the action stays done. A dead address made saving hang.
Applies to: the whole product.
## A stored secret is written, not read back
Every field added from now on that holds a password, key or token for another service is never returned, only whether it is set, as a boolean; a change that leaves it out keeps the stored one. Keys showed up in screenshots that people posted when asking for help.
Applies to: the whole product.
## A refusal names the missing permission
A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need. People didn't know what to ask their household's manager for.
Applies to: the whole product.
## A count matches what one can open
A count added from now on equals the number of entries that the same person gets in the list it stands for. A badge saying 5 above a list of 3 was reported as lost data.
Applies to: [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).
## Pages for managing the household redirect
The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.
Applies to: [Household settings page](#household-settings-page), [Webhooks page](#webho
... [27129 more characters]
````
</details>

**13. Bash** 
````
cd /root/.claude/projects/-work-mealie/*/tool-results/; grep -A1 '^## ' blbzi74hy.txt | cut -c1-330 | tail -c +13001; cd /work/mealie/docs/product; grep -niE 'timeline|notif|webhook|event' what-people*.md households.md administration*.md general.md| grep -v 'Tests:\|Follows:' | cut -c1-450 | head -c 16000
````
<details><summary>result, 26533 chars</summary>

````
p in bug reports.
## The last administrator stays
Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left. An installation without one could only be repaired in the database.
## Connection tests answer within 30 seconds
Every further test of a connection to an outside service in the administration gives up after 30 seconds at most and answers 200 with success and, if it failed, error. A spinner that never stopped told nobody what was wrong.
## One bad file does not stop a maintenance action
A maintenance action added from now on that cannot handle a file carries on with the rest and names each such file, as a path relative to the data directory, in failed. One locked file used to leave people not knowing what had been done.
## The list of accounts says why somebody cannot sign in
Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked. Administrators reset passwords for people whose real problem was a lock or an external sign-in.
--
## Scheduled messages are not sent late in a heap
A scheduled task added from now on that sends something to people or to their addresses drops what was due more than 60 minutes ago, for instance while the server was down. A burst of old reminders after a restart annoyed households.
--
## Running a scheduled task twice adds nothing twice
A scheduled task added from now on that creates entries, run again for the same day, for instance after a restart, creates none a second time. Duplicates in the meal plan had to be removed by hand.
--
## Maintenance leaves the files of existing recipes
A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name. A clean-up that leaves broken pictures costs more than the space it frees.
--
## A failure in one household does not stop a task for the others
A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error. One broken record used to mean that nobody after it was served.
--
## Logs hold no secrets
Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id. People attach their logs to public bug reports.
--
## An expected problem is not a server error
A call added from now on a
... [24033 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/docs/product; sed -n '355,375p;545,553p' what-people*.md; grep -niE 'substitut|recipe reference|recipe.updated|removing a recipe|removed recipe|recipe is (changed|updated)|recipe changes' shopping-lists.md foods*.md households.md meal-plan.md recipes.md | grep -v Tests: | cut -c1-500; grep -n '^###' shopping-lists.md households.md | sed -n '1,150p'; sed -n '183,215p;370,380p' meal-plan.md; grep -niE '\b(today|time zone)\b' meal-plan.md administration*.md| grep -v Tests: | cut -c1-300
````
<details><summary>result, 27382 chars</summary>

````
Follows: [Timeline event: something that happened to a recipe at a time](#timeline-event-something-that-happened-to-a-recipe-at-a-time).

Tests: [test_timeline_event_update_image](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py)

### Generated event subjects are read in the reader's language

Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request. Subjects people typed are returned as stored.

Follows: [Timeline event: something that happened to a recipe at a time](#timeline-event-something-that-happened-to-a-recipe-at-a-time).

Builds on: [Planned recipes enter the recipe history](meal-plan.md#planned-recipes-enter-the-recipe-history).

Tests: [test_recipe_created_system_event_is_translated](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py), [test_mealplan_event_subject_is_translated](../../tests/unit_tests/services_tests/scheduler/tasks/test_create_timeline_events.py), [test_update_timeline_event](../../tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py)

### Timeline changes notify the recipe's household

Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.

Builds on: [Adding a timeline event](#adding-a-timeline-event).

## Ratings and favourites
Signed-in users list, read, add, change and delete timeline events and upload an image for an event.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name. Listing and reading one event translate them; the answers to adding, changing and deleting return the stored form.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.

Applies to: [Timeline event calls](#timeline-event-calls).
shopping-lists.md:351:### Removing a recipe takes its share off the items
shopping-lists.md:353:Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0. An item left at 0 with no other recipe, or below 0, is deleted. Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.
shopping-
... [24882 more characters]
````
</details>

I've read the rules and I'm now writing the list, most important first, then checking each heading against the docs.


**15. Bash** 
````
cat > /tmp/w.py <<'E'
import json,glob,re
R=[
("A planned meal keeps its amount of food","Scaling must also divide the recipe scale of this recipe's meal plan entries dated today or later by the factor (in every household that planned it), and leave past entries alone."),
("Computed servings come in halves","The new recipeServings is rounded to the nearest half and is at least 0.5, servings of 0 stay 0, and the yield is not rounded this way."),
("Computed amounts have at most three decimal places","The multiplied ingredient amounts, and likewise the computed yield, are rounded to three decimals before they are stored."),
("A recipe that is changed outside the editor shows it in its timeline","Scaling changes amounts outside the editor, so it adds exactly one timeline event with eventType system and the person who scaled."),
("An action that finds nothing to do says so","A call that would change nothing, such as factor 1 or a recipe with no amounts, servings or yield, answers 409 with a sentence in detail.message and leaves no timeline event or notification."),
("A repeated request adds only once","This POST raises amounts, so it accepts an Idempotency-Key header: the same user repeating the key within 24 hours gets the first answer and the recipe is not scaled twice."),
("One action sends at most one notification","Recipe, timeline event and several plan entries change in one action, but together they send at most one notification, not one each."),
("Notifications go to the recipe's household","The recipe-updated notification goes to the household the recipe belongs to, also when somebody of another household scales it."),
("A call that changes several things is all or nothing","Ingredients, servings, yield, plan entries and timeline event are all saved or, if one part fails, none of them."),
("Who may change a recipe","Defines who gets 403: owner and admin may always scale, others of the group only if the recipe is unlocked and, from another household, only if the owner's household allows such edits."),
("A refusal names the missing permission","The 403 carries a sentence in detail.message that says which permission is missing, not a bare refusal."),
("An expected problem is not a server error","Problems the caller can fix, including unusable factors, answer 4xx with a sentence in detail.message and never 500."),
("Plan dates are calendar days without a time zone","Entries store only a date, so 'from today on' has to be compared by calendar day (today's meals use the server's time zone), with today included."),
("The recipe scale must be above zero","The recalculated scale of a plan entry must stay above 0, so rounding after a large factor must not turn it into 0."),
("Generated event subjects are read in the reader's language","The subject of the scaling event is written by the product, so it must be returned in the language of the request."),
("Generated subjects are stored as text keys","The event's subject is stored as a language-neutral key
... [1275 more characters]
````
<details><summary>result, 1501 chars</summary>

````
True ['meal-plan.md'] A planned meal keeps its amount of food
True ['recipes.md'] Computed servings come in halves
True ['foods-units-and-labels.md'] Computed amounts have at most three decimal places
True ['what-people-add-to-recipes-and-share-lin.md'] A recipe that is changed outside the editor shows it in its timeline
True ['general.md'] An action that finds nothing to do says so
True ['shopping-lists.md'] A repeated request adds only once
True ['households.md'] One action sends at most one notification
True ['recipes.md'] Notifications go to the recipe's household
True ['meal-plan.md'] A call that changes several things is all or nothing
True ['recipes.md'] Who may change a recipe
True ['households.md'] A refusal names the missing permission
True ['administration-and-scheduled-tasks.md'] An expected problem is not a server error
True ['meal-plan.md'] Plan dates are calendar days without a time zone
True ['meal-plan.md'] The recipe scale must be above zero
True ['what-people-add-to-recipes-and-share-lin.md'] Generated event subjects are read in the reader's language
True ['what-people-add-to-recipes-and-share-lin.md'] Generated subjects are stored as text keys
True ['general.md'] Only the en-US texts are edited by hand
True ['general.md'] Generated types and exports follow the schemas
True ['general.md'] Groups and households are isolated
True ['households.md'] Sending out never holds up or undoes an action
True ['meal-plan.md'] Changing the plan leaves shopping lists alone
````
</details>

I've written `/work/handoff/rules.json` with 21 rules, most important first. Every title matches its heading in `docs/product/` exactly, and nothing in the project was changed.

These are the ones most likely to make the result wrong if missed:

- **Meal plan:** scaling a recipe must change the recipe scale of its planned meals the other way, from today on. Past entries stay as they are.
- **Rounding:** computed servings go to the nearest half and are at least 0.5, but 0 stays 0. Other computed amounts get at most three decimals.
- **Timeline:** a change of amounts outside the editor adds one `system` event naming the person who did it.
- **Nothing to do:** an action that changes nothing answers 409 with a sentence. I read this as covering a factor of 1.
- **Repeated requests:** a POST that raises amounts accepts an `Idempotency-Key`, so a retry doesn't scale the recipe twice.
- **One action:** everything is saved or nothing is, and at most one notification goes out, to the recipe's household.

The docs leave two points open, and whoever does the work will have to settle them:

- **Other households' plans:** the meal plan rule doesn't say whether it covers other households that planned the recipe. I read it as covering them all, because a recipe is shared across the group. The isolation rule, though, says a request never changes anything outside the requester's scope.
- **Very large factors:** rounding a planned meal's scale to three decimals could turn it into 0, which the meal plan doesn't allow.
