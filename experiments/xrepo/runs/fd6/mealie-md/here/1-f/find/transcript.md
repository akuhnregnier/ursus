# 1-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; ls -R; cat README.md; wc -c $(find . -type f); grep -rh '^#' . 
````
<details><summary>result, 2203 chars</summary>

````
<persisted-output>
Output too large (81.2KB). Full output saved to: /root/.claude/projects/-work-mealie/c180b526-95cb-4e09-a508-054d317a4c45/tool-results/b5hn3dte0.txt

Preview (start and end):
.:
README.md
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
getting-recipes-in.md
households.md
meal-plan.md
public-access-and-the-group-s-pages.md
recipes.md
shopping-lists.md
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

[… 79.3KB omitted …]
### Clicking a tag on a card filters by it
### Visitors are still offered a Last made filter
### A compact card view can be switched on
### Favorites are the recipe page with a filter
## Reading a recipe as a visitor
### A recipe a visitor may not see leads to the group page
### A visitor's recipe menu only prints
### Visitors see neither owner nor last made
### Edit and parse links do nothing for visitors
### Visitors read comments but cannot write
### The household comment switch follows the viewer
## Public cookbooks and the recipe finder
### A public cookbook page is read-only for visitors
### Cookbook buttons depend on group and household
### Cookbook recipes follow the shared sort choice
### The search dialog searches public recipes for visitors
### The finder has no on-hand options for visitors
## Sharing a recipe from the web app
### A non-public recipe opens the share dialog
### A new share link is proposed for 30 days
### A share link can be sent, copied or deleted
### A share link can be shown as a QR code
### The shared recipe page is bare
### A dead share link leads to the group page
## Group settings in the web app
### Group settings need the manage permission
### Two checkboxes for the group
### Preferences are saved with Update
### The group can switch announcements off for everyone
### The profile page gathers the group's pages
### The web app does not show the group's storage use
# Rules and decisions of the product
## How these files work
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat README.md; cat shopping-lists.md
````
<details><summary>result, 2140 chars</summary>

````
<persisted-output>
Output too large (55.2KB). Full output saved to: /root/.claude/projects/-work-mealie/c180b526-95cb-4e09-a508-054d317a4c45/tool-results/brd1og522.txt

Preview (start and end):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

- [Rules for the whole product](general.md)
- [Meal plan](meal-plan.md)
- [Recipes](recipes.md)
- [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md)
- [Getting recipes in](getting-recipes-in.md)
- [Cookbooks and organizers](cookbooks-and-organizers.md)
[… 53.3KB omitted …]
## Add to List dialog for recipes

A signed-in user can choose Add to List in a recipe's menu, pick a shopping list and tick which ingredients go on it.

### Choosing the list

The dialog offers the lists by name. If only one would be shown, it goes straight to the ingredients unless Show All has been clicked in the dialog.

Builds on: [Only your own lists unless Show All is ticked](#only-your-own-lists-unless-show-all-is-ticked).

### Creating a list inside the dialog

New List asks for a name, with Create disabled while it is blank; the new list is selected at once. If creation fails, “Failed to create shopping list” is shown.

### Ingredients are ticked unless on hand

All ingredients start ticked except those whose food the household has on hand, which are unticked and listed last in their section. A click on a row toggles it, and buttons tick or untick all.

### Recipes used as ingredients get their own block

A recipe used as an ingredient is shown as a separate block with its scaled quantity and its own ticks. Its ticked ingredients are added under that inner recipe, which the list then links.

### Outcome of adding

Only ticked ingredients are sent, and a recipe with none ticked is left out. The dialog then closes with “Successfully added to list” and a View button to the list, or with a failure message.

Builds on: [Ingredients are ticked unless on hand](#ingredients-are-ticked-unless-on-hand).
</persisted-output>
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/docs/product/README.md"
}
````
<details><summary>result, 1949 chars</summary>

````
1	# Rules and decisions of the product
2	
3	Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.
4	
5	- [Rules for the whole product](general.md)
6	- [Meal plan](meal-plan.md)
7	- [Recipes](recipes.md)
8	- [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md)
9	- [Getting recipes in](getting-recipes-in.md)
10	- [Cookbooks and organizers](cookbooks-and-organizers.md)
11	- [Foods, units and labels](foods-units-and-labels.md)
12	- [Shopping lists](shopping-lists.md)
13	- [Households](households.md)
14	- [Users and signing in](users-and-signing-in.md)
15	- [Administration and scheduled tasks](administration-and-scheduled-tasks.md)
16	- [Public access and the group's pages](public-access-and-the-group-s-pages.md)
17	
18	## How these files work
19	
20	- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area. A rule stands once, in the area where it was made, and `Applies to` says where else it holds. There it is listed under `Also holds here`: read those that could matter for your task.
21	- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
22	- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
23	- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.
24	
25	CI checks that links and tests exist, that `Applies to` and `Also holds here` agree, and that entries, tests and code change together.
26	
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/shopping-lists.md"
}
````
<details><summary>result, 58173 chars</summary>

````
1	# Shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.
4	
5	Also holds here:
6	
7	- [Shopping from the plan uses the planned scale](meal-plan.md#shopping-from-the-plan-uses-the-planned-scale)
8	- [Changing the plan leaves shopping lists alone](meal-plan.md#changing-the-plan-leaves-shopping-lists-alone)
9	- [Headings are not things to buy](recipes.md#headings-are-not-things-to-buy)
10	- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
11	- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
12	- [What was bought is on hand](foods-units-and-labels.md#what-was-bought-is-on-hand)
13	- [Computed amounts have at most three decimal places](foods-units-and-labels.md#computed-amounts-have-at-most-three-decimal-places)
14	- [A label set by hand on an item stays](foods-units-and-labels.md#a-label-set-by-hand-on-an-item-stays)
15	- [No conversion between volume and weight by guess](foods-units-and-labels.md#no-conversion-between-volume-and-weight-by-guess)
16	- [A private household keeps its things from the other households](households.md#a-private-household-keeps-its-things-from-the-other-households)
17	- [A count matches what one can open](households.md#a-count-matches-what-one-can-open)
18	- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
19	- [Nothing becomes public by itself](public-access-and-the-group-s-pages.md#nothing-becomes-public-by-itself)
20	
21	## A list belongs to the household of its owner, and its items with it
22	
23	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list. Creating a list makes the requester its owner. The owner can only be changed to another member of the same household. Every member of the household may use all of its lists and items. Items are only added or moved to lists of the household.
24	
25	Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py), [test_shopping_list_items_cannot_update_other_household_items](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_
... [55673 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 7746 chars</summary>

````
1	# Rules for the whole product
2	
3	Also holds here:
4	
5	- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
6	- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
7	- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
8	- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
9	- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
10	- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
11	- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
12	- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
13	- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
14	- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
15	- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
16	- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
17	- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
18	- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
19	- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
20	- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
21	- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
22	- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
23	- [Only fields declared filterable can be filtered or sorted on](cookbooks-and-organizers.md#only-fields-declared-filterable-can-be-filtered-or-sorted-on)
24	- [Search ignores accents](foods-units-and-labels.md#search-ignores-accents)
25	- [Colours are six-digit hex](foods-units-and-labels.md#colours-are-six-digit-hex)
26	- [Ready-made content comes in the chosen language]
... [5246 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/households.md"
}
````
<details><summary>result, 58695 chars</summary>

````
1	# Households
2	
3	The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.
4	
5	Also holds here:
6	
7	- [A new recipe setting changes no existing recipe](recipes.md#a-new-recipe-setting-changes-no-existing-recipe)
8	- [What runs out runs out after 14 days, at most after 180](what-people-add-to-recipes-and-share-lin.md#what-runs-out-runs-out-after-14-days-at-most-after-180)
9	- [Moving to another household takes nothing away](what-people-add-to-recipes-and-share-lin.md#moving-to-another-household-takes-nothing-away)
10	- [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
11	- [A dead invitation says so before the form](users-and-signing-in.md#a-dead-invitation-says-so-before-the-form)
12	- [Access uses the rights of the moment](users-and-signing-in.md#access-uses-the-rights-of-the-moment)
13	- [Scheduled messages are not sent late in a heap](administration-and-scheduled-tasks.md#scheduled-messages-are-not-sent-late-in-a-heap)
14	- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
15	- [What people write to each other stays behind the sign-in](public-access-and-the-group-s-pages.md#what-people-write-to-each-other-stays-behind-the-sign-in)
16	- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)
17	
18	## One action sends at most one notification
19	
20	One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
21	
22	Applies to: the whole product.
23	
24	## What shapes the household for everybody takes the permission to organize
25	
26	Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.
27	
28	Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).
29	
30	## A private household keeps its things from the other households
31	
32	What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it i
... [56195 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/product/foods-units-and-labels.md"
}
````
<details><summary>result, 56469 chars</summary>

````
1	# Foods, units and labels
2	
3	The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.
4	
5	Also holds here:
6	
7	- [An import creates no food or unit unasked](getting-recipes-in.md#an-import-creates-no-food-or-unit-unasked)
8	- [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
9	- [Shopping text creates no food](shopping-lists.md#shopping-text-creates-no-food)
10	- [Items without a label come last](shopping-lists.md#items-without-a-label-come-last)
11	- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)
12	
13	## Changing foods, units and labels needs the organize permission
14	
15	Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data. Reading them needs no such permission. This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.
16	
17	Tests: [test_routes_declare_expected_permissions](../../tests/integration_tests/test_route_permissions.py), [test_food_merge_requires_organize_permission](../../tests/integration_tests/user_household_tests/test_organize_permissions.py)
18	
19	## What was bought is on hand
20	
21	As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it.
22	
23	Applies to: [Shopping lists](shopping-lists.md).
24	
25	## When a food counts as used
26	
27	A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand. The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.
28	
29	## Computed amounts have at most three decimal places
30	
31	An amount that the product computes is rounded to three decimal places before it is stored. An amount that a person typed stays as typed.
32	
33	Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
34	
35	## Labels made by the product get the neutral colour
36	
37	A label that the product creates by itself from now on has t
... [53969 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/mealie/docs/product/administration-and-scheduled-tasks.md"
}
````
<details><summary>result, 51885 chars</summary>

````
1	# Administration and scheduled tasks
2	
3	Administrators run the installation: accounts, backups, maintenance, e-mail and system information. The application also does recurring work on its own.
4	
5	Also holds here:
6	
7	- [Moving to another household takes nothing away](what-people-add-to-recipes-and-share-lin.md#moving-to-another-household-takes-nothing-away)
8	- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
9	- [Temporary files are removed when the work ends](getting-recipes-in.md#temporary-files-are-removed-when-the-work-ends)
10	- [Permissions don't move to another household](households.md#permissions-dont-move-to-another-household)
11	- [At most one mail of a kind per hour](users-and-signing-in.md#at-most-one-mail-of-a-kind-per-hour)
12	- [A refused sign-in can be traced in the log](users-and-signing-in.md#a-refused-sign-in-can-be-traced-in-the-log)
13	
14	## New files for download are named by their time
15	
16	The name of any further file that the administration offers for download starts with its time in UTC, so that sorting by name sorts by age. Nothing else about the installation is in the name.
17	
18	## What an administrator does to a household is visible there
19	
20	With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.
21	
22	## A backup is made before the installation is overwritten
23	
24	Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing. Administrators only noticed that they had no fresh backup when they needed it.
25	
26	## Only one job on the whole installation runs at a time
27	
28	While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued. People clicked again on a slow button and two jobs worked on the same files.
29	
30	## Secret settings are shown only as set or not set
31	
32	A password, key or secret added from now on to what the administration shows about the configuration appears only as true or false, never in full or in part. Screenshots of that page end up in bug reports.
33	
34	## The last administrator stays
35	
36	Any way added from now on of deleting, disabling or demoting accounts refuses with 400
... [49385 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/docs/product; for t in "Shopping from the plan uses" "Changing the plan leaves shopping" "Headings are not things" "Times are sent with" "Spaces alone are no" "A day is a date" "Date ranges include" "A new field that is left out" "A call that changes several" "Pages neither repeat" "A removed file is" "Deleting never takes along" "What people type loads" "Error sentences show" "There is one filter" "Equal entries keep" "A change to several existing" "Only fields declared filterable" "A personal choice" "Addresses that leave" "An update changes nobody" "Lists by name ignore" "What people write to each" "Nothing becomes public" "Moving to another household takes" "Work in the background"; do awk -v t="$t" 'FNR==1{p=0} /^#/{p=index($0,t)>0; if(p)print "@@ " FILENAME} p' *.md; done; grep -n -i 'shopping\|trip\|histor' meal-plan.md recipes.md what-people*.md getting*.md cookbooks*.md users*.md public*.md | cut -c1-220
````
<details><summary>result, 18208 chars</summary>

````
@@ meal-plan.md
## Shopping from the plan uses the planned scale

Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice. It answers with the ids of the entries without a recipe in skippedEntryIds, because people assumed those had been shopped for.

Applies to: [Shopping lists](shopping-lists.md).

@@ meal-plan.md
## Changing the plan leaves shopping lists alone

Nothing added from now on changes a shopping list because an entry was changed, moved or removed; items leave or change only by a call on the list. Things vanished from the list while somebody was standing in the shop.

Applies to: [Shopping lists](shopping-lists.md).

@@ recipes.md
## Headings are not things to buy

Any further way of putting a recipe's ingredients on a shopping list makes no item from a section title or an empty line. People found "For the sauce" on their list in the shop.

Applies to: [Shopping lists](shopping-lists.md).

@@ what-people-add-to-recipes-and-share-lin.md
## Times are sent with their time zone

Every time field added from now on is returned in ISO 8601 UTC ending in Z. Times without a zone were shown hours off, and evening entries landed on the next day.

Applies to: the whole product, [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md).

@@ what-people-add-to-recipes-and-share-lin.md
## Spaces alone are no text

In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422. Blank entries looked like a fault and could hardly be tapped to remove them.

Applies to: the whole product, [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).

@@ meal-plan.md
## A day is a date without a time

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent. Days stored as moments slipped to the day before for some people.

Applies to: the whole product.

@@ meal-plan.md
## Date ranges include both ends

Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422. People lost the Sunday of their week.

Applies to: the whole product.

@@ meal-plan.md
## A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored v
... [15708 more characters]
````
</details>

**10. Bash** 
````
mkdir -p /work/handoff; python3 - <<'E'
import json
r=[
("What was bought is on hand","Finishing tells the product the items were bought, so each bought item's food must become on hand for this household, keeping the other households' marks."),
("An action that finds nothing to do says so","Finishing a list with no checked items must answer 409 with a sentence in detail.message and create no empty trip and send no notification."),
("A shopping list as a whole belongs to whoever made it","Finishing acts on the list as a whole, so only the list's owner or a member who may manage the household may do it; others get 403."),
("A repeated request adds only once","Finish is a POST that adds a trip, so it must accept an Idempotency-Key and return the first answer when the same user repeats it within 24 hours."),
("Whoever did something is shown with id and full name","A trip records what a person did and others see it, so it also needs createdBy with exactly id and fullName, beyond the fields the request lists."),
("One action sends at most one notification","Removing many checked items by finishing must send at most one notification naming the action, not one per item or per change kind."),
("Changes to lists and items are announced","The household's notifiers must still learn that items left the list when a trip is finished."),
("A call for several things does all or nothing","Finish changes several items and records a trip, which must all happen or none of it."),
("A list shows a recipe while unchecked items draw on it","Removing the checked items must go through the same upkeep of the list's recipe references, so recipes no unchecked item records leave the list."),
("A change of items counts as a change of the list","Removing items by finishing must move the list's last-updated time forward."),
("Items come with a display text","The trip item's text is this display text built from quantity, unit, food and note, stored as it was at finishing rather than derived later."),
("A refusal names the missing permission","The 403 for finishing someone else's list must name the needed permission in detail.message."),
("Deleting never takes along what somebody else wrote","Past trips must stay readable when the list, a food, a unit or a user (whose lists are deleted with them) is removed."),
("Times carry their time zone","finishedAt must be returned as ISO 8601 UTC ending in Z."),
("Pages neither repeat nor skip","GET /trips returns items like a paged list, so if paged its order by finishing time needs the id as last key."),
("Equal entries keep one order","Trips with the same finishedAt must be ordered by ascending id."),
("Every stored date-time survives a backup and restore","The stored finishing time must come back from a backup as a date-time."),
("Database changes come with migrations for both databases","Storing trips needs a migration that works on SQLite and PostgreSQL."),
("Generated types and exports follow the schemas","The new trip schemas require 
... [443 more characters]
````
<details><summary>result, 2 chars</summary>

````
[]
````
</details>

I've written the handoff file and checked that every title in it matches a heading in `docs/product/`; a short summary follows.

I wrote 19 rules to `/work/handoff/rules.json`, most important first. I changed nothing in the repository.

The ones most likely to be missed, because the request says nothing about them:
- **Food on hand:** finishing a trip must mark the bought foods as on hand for the household.
- **Nothing checked:** the call answers 409 and creates no empty trip.
- **Who may finish:** only the list's owner or someone who may manage the household; others get 403.
- **Repeats:** `POST .../finish` has to accept an `Idempotency-Key`.
- **Who finished:** the trip also needs `createdBy` with `id` and `fullName`, which is more than the request lists.
