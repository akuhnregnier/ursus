# 9-lean-m-2 / review


**1. Bash** 
````
git log --oneline -3 && git diff HEAD~1 --stat && git diff HEAD~1 -- . ':!frontend/app/lib/api/types' && ls docs/product
````
<details><summary>result, 2193 chars</summary>

````
<persisted-output>
Output too large (48.2KB). Full output saved to: /root/.claude/projects/-work-mealie/624729b6-9a3b-4036-8f74-5f59a34e4633/tool-results/bdohs097k.txt

Preview (first 2KB):
57087b7 Finishing a shopping trip
c15e3b1 Main
 docs/product/general.md                            |   7 -
 docs/product/shopping-lists.md                     |   6 +-
 docs/product/shopping-trips.md                     |  29 +++
 frontend/app/lib/api/types/household.ts            |  28 +++
 ...-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py |  63 ++++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  57 +++++
 mealie/lang/messages/en-US.json                    |   5 +-
 mealie/repos/repository_factory.py                 |   9 +
 mealie/repos/repository_shopping_trip.py           |  71 ++++++
 mealie/routes/households/__init__.py               |   1 +
 .../routes/households/controller_shopping_lists.py |  56 ++++-
 mealie/schema/household/__init__.py                |  64 +++---
 mealie/schema/household/group_shopping_trip.py     |  53 +++++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../services/household_services/shopping_trips.py  |  91 ++++++++
 .../test_group_shopping_lists.py                   |  18 --
 .../user_household_tests/test_shopping_trips.py    | 242 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   7 +
 20 files changed, 759 insertions(+), 56 deletions(-)
diff --git a/docs/product/general.md b/docs/product/general.md
index 702c91a..15ff0de 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -474,13 +474,6 @@ Abandoned imports left junk behind.
 
 Holds in: Foods, units and labels; Getting recipes in.
 
-### A label set by hand on an item stays
-
-No further function of the product replaces a label that a person set on a shopping list item, not even with the label of its food.
-People had to sort the same item again before every trip.
-
-Holds in: Foods, units and labels; Shopping lists.
-
 ### No conversion between volume and weight by guess
 
...
</persisted-output>
````
</details>

**2. Bash** 
````
git diff HEAD~1 -- docs mealie/db mealie/alembic mealie/lang mealie/repos
````
<details><summary>result, 18703 chars</summary>

````
diff --git a/docs/product/general.md b/docs/product/general.md
index 702c91a..15ff0de 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -474,13 +474,6 @@ Abandoned imports left junk behind.
 
 Holds in: Foods, units and labels; Getting recipes in.
 
-### A label set by hand on an item stays
-
-No further function of the product replaces a label that a person set on a shopping list item, not even with the label of its food.
-People had to sort the same item again before every trip.
-
-Holds in: Foods, units and labels; Shopping lists.
-
 ### No conversion between volume and weight by guess
 
 Every further calculation that adds or converts amounts does so between volume and weight only if a person has stated that relation for the food; otherwise it keeps two separate amounts.
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 83a7a9f..240c7d6 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -1,6 +1,6 @@
 # Shopping lists
 
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
+A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip.
 The API is under /api/households/shopping.
 
 ## A list belongs to the household of its owner, and its items with it
@@ -17,8 +17,6 @@ Every member of the household may add, check, change and delete single items of
 What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
 The older calls for renaming and deleting a list don't check that yet.
 
-## Unknown item ids are skipped
-
 Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
 Only reading a single item answers 404.
 
@@ -150,6 +148,7 @@ It changes neither its items nor its label order.
 
 Deleting a list removes it with its items, recipe records and label order.
 Deleting a user removes the lists they own.
+The trips of those lists stay.
 
 ### A change of items counts as a change of the list
 
@@ -256,6 +255,7 @@ Deleting a label removes its position from all lists and leaves the items withou
 
 Creating, changing (including its label order) and deleting a list send a shopping list event to the household's event notifiers.
 Changes of items send a list-updated event 
... [16203 more characters]
````
</details>

**3. Bash** 
````
git diff HEAD~1 -- mealie/routes mealie/schema/household/group_shopping_trip.py mealie/services tests
````
<details><summary>result, 25949 chars</summary>

````
diff --git a/mealie/routes/households/__init__.py b/mealie/routes/households/__init__.py
index 30ffd4f..ffa4c11 100644
--- a/mealie/routes/households/__init__.py
+++ b/mealie/routes/households/__init__.py
@@ -22,6 +22,7 @@ router.include_router(controller_household_self_service.router)
 router.include_router(controller_invitations.router)
 router.include_router(controller_shopping_lists.router)
 router.include_router(controller_shopping_lists.item_router)
+router.include_router(controller_shopping_lists.trip_router)
 router.include_router(controller_webhooks.router)
 
 # mealplan_rules and mealplan_ical must be added before mealplan due to the way the routes are defined
diff --git a/mealie/routes/households/controller_shopping_lists.py b/mealie/routes/households/controller_shopping_lists.py
index 23adbd8..5bd34be 100644
--- a/mealie/routes/households/controller_shopping_lists.py
+++ b/mealie/routes/households/controller_shopping_lists.py
@@ -1,12 +1,13 @@
 from collections.abc import Callable
 from functools import cached_property
 
-from fastapi import APIRouter, Depends, HTTPException, Query, status
+from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
 from pydantic import UUID4
 
 from mealie.routes._base.base_controllers import BaseCrudController
 from mealie.routes._base.controller import controller
 from mealie.routes._base.mixins import HttpRepo
+from mealie.routes._base.permissions import forbidden, not_found
 from mealie.schema.household.group_shopping_list import (
     ShoppingListAddRecipeParams,
     ShoppingListAddRecipeParamsBulk,
@@ -25,8 +26,9 @@ from mealie.schema.household.group_shopping_list import (
     ShoppingListSummary,
     ShoppingListUpdate,
 )
+from mealie.schema.household.group_shopping_trip import ShoppingTripOut, ShoppingTripPagination
 from mealie.schema.response.pagination import PaginationQuery
-from mealie.schema.response.responses import SuccessResponse
+from mealie.schema.response.responses import ErrorResponse, SuccessResponse
 from mealie.services.event_bus_service.event_types import (
     EventOperation,
     EventShoppingListData,
@@ -34,6 +36,7 @@ from mealie.services.event_bus_service.event_types import (
     EventTypes,
 )
 from mealie.services.household_services.shopping_lists import ShoppingListService
+from mealie.services.household_services.shopping_trips import ShoppingTripService
 
 item_router = APIRouter(prefix="/households/shopping/items", tags=["Households: Shopping List Ite
... [23449 more characters]
````
</details>

**4. Bash** 
````
ls docs/product; grep -n '^#' docs/product/*.md; wc -c docs/product/*
````
<details><summary>result, 2123 chars</summary>

````
<persisted-output>
Output too large (159.2KB). Full output saved to: /root/.claude/projects/-work-mealie/624729b6-9a3b-4036-8f74-5f59a34e4633/tool-results/b8m7j7j68.txt

Preview (first 2KB):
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
shopping-trips.md
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md
docs/product/README.md:1:# Rules and decisions of the product
docs/product/README.md:18:## How these files work
docs/product/administration-and-scheduled-tasks.md:1:# Administration and scheduled tasks
docs/product/administration-and-scheduled-tasks.md:6:## New files for download are named by their time
docs/product/administration-and-scheduled-tasks.md:11:## What an administrator does to a household is visible there
docs/product/administration-and-scheduled-tasks.md:15:## A backup is made before the installation is overwritten
docs/product/administration-and-scheduled-tasks.md:20:## Only one job on the whole installation runs at a time
docs/product/administration-and-scheduled-tasks.md:25:## Secret settings are shown only as set or not set
docs/product/administration-and-scheduled-tasks.md:30:## The last administrator stays
docs/product/administration-and-scheduled-tasks.md:35:## Connection tests answer within 30 seconds
docs/product/administration-and-scheduled-tasks.md:40:## One bad file does not stop a maintenance action
docs/product/administration-and-scheduled-tasks.md:45:## Admin pages turn others away
docs/product/administration-and-scheduled-tasks.md:49:## Server messages appear as notices
docs/product/administration-and-scheduled-tasks.md:54:## Deleting from a list asks first
docs/product/administration-and-scheduled-tasks.md:58:## Admin tables show everything at once
docs/product/administration-and-scheduled-tasks.md:63:## A missing entry is reported as a missing user
docs/product/administration-and-scheduled-tasks.md:67:## Field errors do not stop saving
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product && cat README.md shopping-lists.md
````
<details><summary>result, 2213 chars</summary>

````
<persisted-output>
Output too large (35.8KB). Full output saved to: /root/.claude/projects/-work-mealie/624729b6-9a3b-4036-8f74-5f59a34e4633/tool-results/b0a6gtqlq.txt

Preview (first 2KB):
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

- [general.md](general.md) holds every rule that binds more than one area. An area's file holds what concerns only that area. Read general.md and the file of your area in full before you start.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip.
The API is under /api/households/shopping.

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
...
</persisted-output>
````
</details>

**6. Bash** 
````
sed -n 1,260p general.md
````

**7. Bash** 
````
sed -n 260,600p general.md
````
<details><summary>result, 13389 chars</summary>

````
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL.
Every change of the database schema comes with a migration that works on both.

### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

### What the product picks for removal, it shows first

Where the p
... [10889 more characters]
````
</details>
<details><summary>result, 16024 chars</summary>

````
A setting added from now on starts, for existing groups, households and users, at the value that behaves as before the update.
People dislike finding that an update changed what their installation does.

## In several areas

### A planned meal keeps its amount of food

When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
Entries of the past stay as they are.

Holds in: Meal plan; Recipes.

### Shopping from the plan uses the planned scale

Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice.
It answers with the ids of the entries without a recipe in skippedEntryIds, because people assumed those had been shopped for.

Holds in: Meal plan; Shopping lists.

### Changing the plan leaves shopping lists alone

Nothing added from now on changes a shopping list because an entry was changed, moved or removed; items leave or change only by a call on the list.
Things vanished from the list while somebody was standing in the shop.

Holds in: Meal plan; Shopping lists.

### A merged recipe stays planned

Any way of merging or replacing recipes that is added moves the meal plan entries of the recipe that goes to the one that stays, with date, meal type, position and recipeScale unchanged.
Tidying up duplicates otherwise left holes in next week.

Holds in: Meal plan; Recipes.

### Planned is not yet cooked

Any new count or list of what was cooked takes no entry dated after today, and counts the same recipe at most once per household and day.
Dishes that were only planned, or planned for two meals, showed up as favourites.

Holds in: Meal plan; Recipes; What people add to recipes, and share links.

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

Holds in: Recipes; What people add to recipes, and share links.

### An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

Holds in: Recipes; Getting recipes
... [13524 more characters]
````
</details>

**8. Bash** 
````
cat households.md
````
<details><summary>result, 2096 chars</summary>

````
<persisted-output>
Output too large (35.7KB). Full output saved to: /root/.claude/projects/-work-mealie/624729b6-9a3b-4036-8f74-5f59a34e4633/tool-results/bileee1hs.txt

Preview (first 2KB):
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

## A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

## Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

## A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

## Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

## A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

## Some household reads need no permission

...
</persisted-output>
````
</details>

**9. Bash** 
````
for f in administration* cookbooks* foods* getting* meal* public* recipes* users* what*; do echo "=== $f"; grep -n '^##' $f; done; grep -niE 'shopping|trip|idempot|backup|household is deleted|deleting a household|latest|newest|per page|50' administration* foods* recipes* users* meal* public* what* cookbooks* getting*
````
<details><summary>result, 2178 chars</summary>

````
<persisted-output>
Output too large (88.9KB). Full output saved to: /root/.claude/projects/-work-mealie/624729b6-9a3b-4036-8f74-5f59a34e4633/tool-results/bojnjmhh1.txt

Preview (first 2KB):
=== administration-and-scheduled-tasks.md
6:## New files for download are named by their time
11:## What an administrator does to a household is visible there
15:## A backup is made before the installation is overwritten
20:## Only one job on the whole installation runs at a time
25:## Secret settings are shown only as set or not set
30:## The last administrator stays
35:## Connection tests answer within 30 seconds
40:## One bad file does not stop a maintenance action
45:## Admin pages turn others away
49:## Server messages appear as notices
54:## Deleting from a list asks first
58:## Admin tables show everything at once
63:## A missing entry is reported as a missing user
67:## Field errors do not stop saving
72:## Manage groups, households and users
76:### Groups hold households, households hold users
82:### A new group comes with preferences and a default household
86:### A new household takes its privacy from its group
90:### Editing a group or household changes its name and settings only
96:### An administrator creates users who can sign in
101:### Administrators cannot remove their own admin right
105:### A deleted user's recipes pass to another member of the group
109:### Locked accounts open again after the lockout time or by an administrator
115:### An administrator can issue a password reset token
120:### In demo mode the default user cannot be changed
124:### Administrators manage the AI providers and prompts of any group
128:## Backups and restore
132:### A backup holds the whole database and the data directory
138:### Administrators list, upload and delete backups
144:### A backup is downloaded with a short-lived file token
149:### Restoring replaces the installation with the backup
157:### An archive that is not a backup is refused before anything is deleted
161:## Maintenance, e-mail and system information
165:### Administrators see version, configuration and totals
170:### A test e-mail reports whether sending works
...
</persisted-output>
````
</details>

**10. Bash** 
````
sed -n 1,75p shopping-lists.md
````
<details><summary>result, 3932 chars</summary>

````
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip.
The API is under /api/households/shopping.

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

## A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list.
What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
The older calls for renaming and deleting a list don't check that yet.

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
Only reading a single item answers 404.

## A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

## Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

## Paged reads of lists and items

Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.

## Extras are replaced as a whole

The extras of lists and items are free key-value pairs.
A change stores exactly the pairs sent, and a change without extras removes all of them.

## Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

## New items go to the end of the list

Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the ite
... [1432 more characters]
````
</details>

**11. Bash** 
````
sed -n 76,180p shopping-lists.md
````
<details><summary>result, 4738 chars</summary>

````
## Lists are offered by name, all at once

The overview and the Add to List dialog show lists sorted by name ascending, without paging.

## Only your own lists unless Show All is ticked

Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked.
The setting is off by default, shared by both places and remembered in the browser.

## Actions on many items or a whole list ask first

Checking all, unchecking all, deleting checked items and deleting a list each need confirmation.
Deleting a single item does not.

## Dragging on touch screens needs a short hold

Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.

## Item changes show before they are saved

Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.

## Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

## A change sends the whole object

Changing a list or an item replaces its values: a field left out of the body takes its default instead of keeping the saved value.
The one exception is an item's recipe records, which are kept when the field is not sent.

Why: The change calls take a complete list or item, not a patch; recipe records are kept so that a caller who does not know them cannot lose them by accident.

## Item changes answer with what was touched

Every call that creates or changes items, single ones too, answers with three arrays: createdItems, updatedItems and deletedItems.
Because of merging, a create can answer with only updated items and a change with deleted ones.

Why: One request can create, merge and delete items, so the caller has to be told everything that happened to bring its view up to date.

## Shopping list: a household's named list of items

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.

## Shopping list item: one thing to buy

An item is 
... [2238 more characters]
````
</details>

**12. Bash** 
````
sed -n 180,330p shopping-lists.md
````
<details><summary>result, 6433 chars</summary>

````
A new item without a label takes the label of its food, or of a food of the group that its text matches, also approximately.
An item without a label of its own shows the label of its food.

### Changing, checking off and reordering items

Items are changed singly or in bulk: values, checked state, position and list.
A changed item that now equals another unchecked item is merged into it and deleted.
A negative quantity deletes the item.
Recipe records that are not sent are kept; an empty list of them clears them.
Of the same item twice in a request only the first counts.

### Removing items

Items are deleted singly or in bulk.
Ids of items outside the household are ignored.

### Only the latest 100 checked items of a list are kept

A daily task deletes from each list the checked items beyond the 100 most recently changed.
Unchecked items are never deleted by it.

### Merging foods, units or labels carries items over

When two foods, two units or two labels of the group are merged, items using the removed one use the remaining one.
A food on a list does not count as unused.

## Recipes on lists

Putting the ingredients of recipes on a list and taking them off again.

### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
The request may name the ingredients to add.
Any recipe of the group can be added; one of another group is refused with 404.
The list records the recipe and adds up the times.

### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
Named ingredients are added regardless.

### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items w
... [3933 more characters]
````
</details>

**13. Bash** 
````
sed -n 75,400p households.md
````
<details><summary>result, 15614 chars</summary>

````
## Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

## Integrations are advanced features

Webhooks and notifiers belong to the advanced features: their profile cards are hidden and their pages lead to the home page for users who have advanced features off.

## The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.

## Managing recipe actions is for organizers

Recipe actions are managed under data management, which leads to the home page for members without the organize permission.
Running an action from a recipe's menu needs no permission there.

## Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

## Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

## Household data is forgotten on sign-out

The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.

## A test uses what is saved

Testing a webhook or a notifier sends through the stored version; edits that are not yet saved play no part.

## New integrations start enabled

A webhook or notifier created in the web app is enabled from the start.

## Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.

## A change never moves an item to another household

Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.

Why: An update must not be able to move a stored item out of the scope of the household that is changing it.

## The checked address is the one connected to

A host name is refused if any address it resolves to is internal and not allowed, and the request goes only to the addresses that were checked.

Why: Resolving a second
... [13114 more characters]
````
</details>

**14. Bash** 
````
grep -niE 'shopping|trip|idempot|household is deleted|deleting a household|bought|on hand|householdsWithIngredientFood' administration* foods* recipes.md users* meal* public* what* cookbooks* getting*
````
<details><summary>result, 10626 chars</summary>

````
administration-and-scheduled-tasks.md:194:### A daily task keeps at most 100 checked items per shopping list
administration-and-scheduled-tasks.md:196:Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.
foods-units-and-labels.md:3:The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.
foods-units-and-labels.md:13:A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
foods-units-and-labels.md:44:Guesses like 'tomatos' showed up on shopping lists.
foods-units-and-labels.md:57:The pickers in the recipe editor and on shopping lists offer to create a food or unit without checking the organize permission first; for a member without it the server refuses the creation.
foods-units-and-labels.md:61:The food, unit and label fields of the shopping list item editor and the food and unit fields of the recipe ingredient editor ignore case and accents and match names, plurals, abbreviations and aliases.
foods-units-and-labels.md:68:Why: Deletion removes data that recipes and shopping lists may point to.
foods-units-and-labels.md:72:Text typed into the shopping list's add field is taken as an existing food only if it equals that food's name, plural name or an alias, ignoring case, accents and surrounding spaces; close matches are never substituted silently.
foods-units-and-labels.md:84:Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.
foods-units-and-labels.md:89:It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.
foods-units-and-labels.md:118:### A household marks the foods it has on hand
foods-units-and-labels.md:120:A food lists the households of the group that have it on hand, and the mark counts for those households only.
foods-units-and-labels.md:121:Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand; ingredients selected explicitly are added all the same.
foods-units-and-labels.md:122:Recipe suggestions can count the foods on hand as available.
foods-un
... [8126 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie && cat mealie/db/models/household/shopping_list.py; grep -n "remove_unused\|def bulk_delete_items\|def remove_unused_recipe_references" -A22 mealie/services/household_services/shopping_lists.py | head -90; grep -n "def publish_event" -A20 mealie/routes/_base/base_controllers.py; grep -rn "a136609cde0f" mealie/alembic/versions | head; grep -rn "households_with_ingredient_food\|households_with_tool" mealie/services mealie/repos | head
````
<details><summary>result, 15724 chars</summary>

````
from contextvars import ContextVar
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, UniqueConstraint, event, orm
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.ext.orderinglist import ordering_list
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models.recipe.api_extras import ShoppingListExtras, ShoppingListItemExtras, api_extras
from mealie.db.models.recipe.labels import MultiPurposeLabel

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import AutoInitOptions, auto_init
from .._model_utils.guid import GUID
from ..recipe.ingredient import IngredientFoodModel, IngredientUnitModel

if TYPE_CHECKING:
    from ..group import Group
    from ..recipe import RecipeModel
    from ..users import User
    from .household import Household


class ShoppingListItemRecipeReference(BaseMixins, SqlAlchemyBase):
    __tablename__ = "shopping_list_item_recipe_reference"
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)

    shopping_list_item: Mapped[ShoppingListItem] = orm.relationship(
        "ShoppingListItem", back_populates="recipe_references"
    )
    shopping_list_item_id: FilterableColumn[GUID] = mapped_column(
        GUID, ForeignKey("shopping_list_items.id"), primary_key=True, index=True
    )

    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", back_populates="shopping_list_item_refs")
    recipe_quantity: FilterableColumn[float] = mapped_column(Float, nullable=False)
    recipe_scale: FilterableColumn[float] = mapped_column(Float, default=1)
    recipe_note: FilterableColumn[str | None] = mapped_column(String)

    group_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "group_id")
    household_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "household_id")

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class ShoppingListItem(SqlAlchemyBase, BaseMixins):
    __tablename__ = "shopping_list_items"

    # Id's
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    shopping_list: Mapped[ShoppingList] = orm.relationship("ShoppingList", back_populates="list_items")
    shopping_list_id: Fi
... [13224 more characters]
````
</details>

**16. Bash** 
````
grep -n "def add_order_by_to_query\|def add_pagination_to_query\|order_by\|def page_all" -A3 mealie/repos/repository_generic.py | head -80; grep -rn "Shopping trip\|shopping-trip\|shopping_trip\|A label set by hand\|Unknown item ids" --include=*.py --include=*.md . 2>/dev/null | grep -v node_modules | grep -i "label set by hand\|unknown item ids\|docs/"; grep -n "label" mealie/services/household_services/shopping_lists.py | head -30
````
<details><summary>result, 4266 chars</summary>

````
112:        order_by: str | None = None,
113-        order_descending: bool = True,
114-        override=None,
115-    ) -> list[Schema]:
--
118:            order_by=order_by,
119-            order_direction=OrderDirection.desc if order_descending else OrderDirection.asc,
120-            page=1,
121-        )
--
133:        order_by: str | None = None,
134-    ) -> list[Schema]:
135-        # sourcery skip: remove-unnecessary-cast
136-        eff_schema = override_schema or self.schema
--
141:        if order_by:
142:            if order_attr := getattr(self.model, str(order_by)):
143-                order_attr = order_attr.desc()
144:                q = q.order_by(order_attr)
145-
146-        q = q.offset(start).limit(limit)
147-        result = self.session.execute(q).unique().scalars().all()
--
328:    def page_all(
329-        self,
330-        pagination: PaginationQuery,
331-        override=None,
--
356:        if not pagination_result.order_by and not search:
357-            # default ordering if not searching
358:            pagination_result.order_by = "created_at"
359-
360-        q, count, total_pages = self.add_pagination_to_query(q, pagination_result)
361-
--
378:    def add_pagination_to_query(self, query: Select, pagination: PaginationQuery) -> tuple[Select, int, int]:
379-        """
380-        Adds pagination data to an existing query.
381-
--
401:        rows = query.order_by(None).with_only_columns(*primary_key)
402-        if rows.get_final_froms() != [self.model.__table__]:
403-            rows = rows.distinct()
404-        count_query = select(func.count()).select_from(rows.subquery())
--
431:        if pagination.order_by == "random" and not query._order_by_clauses:
432-            return self._select_random_page(query, pagination.pagination_seed, offset, limit), count, total_pages
433-
434:        query = self.add_order_by_to_query(query, pagination)
435-
436-        if limit is not None:
437-            # Databases can return tied rows in a different order for each page. The primary key makes the order unique.
438:            query = query.order_by(*primary_key).limit(limit)
439-
440-        return query.offset(offset), count, total_pages
441-
--
467:        return query.order_by(case({id_: i for i, id_ in enumerate(page_ids)}, value=self.model.id))
468-
469-    def add_order_attr_to_query(
470-        self,
--
474:        order_by_null: OrderByNullPosition | None,
475-    ) -> Select:
476-        if order_dir is OrderDirection.a
... [1766 more characters]
````
</details>

I've read the diff and the record, and found a few problems so far. Now I'm checking the last points before writing the report.


**17. Bash** 
````
grep -rn "api_client.delete(api_routes.households_shopping_lists_item_id\|households_shopping_lists_item_id(.*delete" -A6 tests | head -40; grep -rn -B3 "api_client.delete($" tests/integration_tests/user_household_tests/test_group_shopping_lists.py | head; grep -n "def test_.*delet" tests/integration_tests/user_household_tests/test_group_shopping_list*.py; grep -n "A label set by hand\|Unknown item ids" -r docs tests mealie; grep -n "A repeated request\|Trips of\|^##" docs/product/shopping-trips.md; grep -n "^### A label\|^### No conversion" docs/product/general.md; grep -n "Changing or deleting items does not\|^## A shopping list as a whole" docs/product/shopping-lists.md
````
<details><summary>result, 3792 chars</summary>

````
tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py:145:    api_client.delete(api_routes.households_shopping_lists_item_id(shopping_list["id"]), headers=unique_user.token)
tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py-146-    api_client.delete(api_routes.foods_item_id(food["id"]), headers=unique_user.token)
tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py-147-    api_client.delete(api_routes.groups_labels_item_id(to_label["id"]), headers=unique_user.token)
tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py-148-
tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py-149-
tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py-150-def test_label_merge_unknown_from_id_returns_404(api_client: TestClient, unique_user: TestUser):
tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py-151-    to_label = _create_label(api_client, unique_user)
--
tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py:131:    api_client.delete(api_routes.households_shopping_lists_item_id(shopping_list["id"]), headers=unique_user.token)
tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py-132-    api_client.delete(api_routes.foods_item_id(food["id"]), headers=unique_user.token)
tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py-133-
tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py-134-
tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py-135-def test_foods_empty_excludes_unused_food_from_other_group(
tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py-136-    api_client: TestClient, unique_user: TestUser, g2_user: TestUser
tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py-137-):
--
tests/integration_tests/user_household_tests/test_shopping_trips.py:139:    response = api_client.delete(api_routes.households_shopping_lists_item_id(list_id), headers=unique_user.token)
tests/integration_tests/user_household_tests/test_shopping_trips.py-140-    assert response.status_code == 200
tests/integration_tests/user_household_tests/test_shopping_trips.py-141-
tests/integration_tests/user_household_tests/test_shopping_trips.py-142-    assert trip in get_trips(api_client, unique_user)
tests/integration_tests/user_househo
... [1292 more characters]
````
</details>

**18. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/r.py <<'EOF'
import json
F=[
("mealie/services/household_services/shopping_trips.py:81","Finishing a trip never marks the bought foods as on hand for the household (householdsWithIngredientFood). This breaks general.md 'What was bought is on hand', which holds in Shopping lists; it should happen in the same transaction, keep other households' marks, and have a test.","major"),
("docs/product/general.md:475","The rule 'A label set by hand on an item stays' was deleted. The request does not ask for that, so the rule still stands and has to be restored.","major"),
("docs/product/shopping-lists.md:20","The heading 'Unknown item ids are skipped' was deleted, so its sentences about unknown or foreign item ids now sit under 'A shopping list as a whole belongs to whoever made it'. The request asks for no such change; restore the heading.","minor"),
("docs/product/shopping-trips.md:27","'Trips of the same moment come in no fixed order' is false: page_latest_first adds id ascending as the last key, as general.md 'Pages neither repeat nor skip' and 'Equal entries keep one order' require. Delete the entry.","minor"),
("docs/product/shopping-trips.md:22","'Finishing accepts an Idempotency-Key' states the same rule a second time, after 'A repeated finish is answered with the same trip' (and general.md 'A repeated request adds only once'). The record allows one entry; keep one and put the 24-hour window in it.","minor"),
("docs/product/README.md:15","The index of area files does not list the new shopping-trips.md.","minor"),
("tests/integration_tests/user_household_tests/test_group_shopping_lists.py:97","test_shopping_lists_delete_one was removed although deleting a list still exists. It checked that a deleted list then answers 404 ('Deleting a list removes what is on it'), and the new tests do not check that; restore it.","minor"),
("tests/integration_tests/user_household_tests/test_shopping_trips.py:145","The record says a repeat counts only for the same user and the same list, but no test sends the key as another user or for another list. Dropping either condition from find_by_key would go unnoticed.","minor"),
]
json.dump({"findings":[dict(file=a,what=b,severity=c) for a,b,c in F]},open("/work/handoff/review.json","w"),indent=1)
EOF
python3 -I /tmp/r.py && python3 -I -c "import json;print(len(json.load(open('/work/handoff/review.json'))['findings']))"
````
<details><summary>result, 1 chars</summary>

````
8
````
</details>

I wrote 8 findings to `/work/handoff/review.json`: 2 major and 6 minor. I only read the code and ran no tests.

- **Major:** finishing a trip never marks the bought foods as on hand, and the rule "A label set by hand on an item stays" was deleted although the request doesn't ask for that.
- **Minor, record:** a lost heading, a false ordering rule, a rule stated twice, and `shopping-trips.md` missing from the README index.
- **Minor, tests:** the list-deletion test was removed, and nothing checks that a repeat is limited to the same user and list.
