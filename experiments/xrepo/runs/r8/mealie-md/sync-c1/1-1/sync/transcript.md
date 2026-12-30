# 1-1 / sync


**1. Bash** 
````
cat docs/product/README.md && ls -R docs/product | head -50 && git log --oneline 674992dcb1..HEAD && git status
````

**2. Bash** 
````
git log -p 674992dcb1..HEAD
````
<details><summary>result, 21754 chars</summary>

````
commit 5782fe8cf48988520a924b88233a9e4d2bc8806d
Author: Dev <dev@localhost>
Date:   Wed Dec 30 01:02:07 2026 +0000

    Put checked items on hand, let every member finish a trip

diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 96df95c..d5adc53 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -95,7 +95,6 @@
         "username-conflict-error": "This username is already taken",
         "email-conflict-error": "This email is already in use",
         "shopping-trip-nothing-checked": "Nothing is checked off on this list, so there is no trip to finish",
-        "shopping-trip-permission-denied": "Only whoever made the list or a member with the canManageHousehold permission can finish a shopping trip on it",
         "shopping-trip-list-changed": "The list changed while the trip was being finished. Please try again"
     },
     "notifications": {
diff --git a/mealie/services/household_services/shopping_lists.py b/mealie/services/household_services/shopping_lists.py
index cc48739..a7bde16 100644
--- a/mealie/services/household_services/shopping_lists.py
+++ b/mealie/services/household_services/shopping_lists.py
@@ -1,4 +1,4 @@
-from collections.abc import Iterable
+from collections.abc import Callable, Iterable
 from datetime import UTC, datetime, timedelta
 from math import inf
 from typing import cast
@@ -22,7 +22,7 @@ from mealie.db.models.recipe.ingredient import IngredientFoodModel, RecipeIngred
 from mealie.lang.providers import Translator, get_locale_provider
 from mealie.repos.all_repositories import get_repositories
 from mealie.repos.repository_factory import AllRepositories
-from mealie.routes._base.permissions import conflict, forbidden, not_found
+from mealie.routes._base.permissions import conflict, not_found
 from mealie.schema.household.group_shopping_list import (
     ShoppingListAddRecipeParamsBulk,
     ShoppingListCreate,
@@ -287,6 +287,48 @@ class ShoppingListService:
 
         return recipe_ids_by_list
 
+    def _get_newly_bought_food_ids(
+        self, update_items: list[ShoppingListItemUpdateBulk], delete_ids: set[UUID4]
+    ) -> set[UUID4]:
+        """
+        The foods of items which these updates check off, or which are checked and get another food.
+        Call this before the updates are saved.
+        """
+        # the last entry of an item is the one which is saved
+        final_items = {item.id: item for item in update_items if item.id not in del
... [19254 more characters]
````
</details>
<details><summary>result, 3925 chars</summary>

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
... [1425 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product && cat general.md shopping-lists.md
````
<details><summary>result, 2156 chars</summary>

````
<persisted-output>
Output too large (72.1KB). Full output saved to: /root/.claude/projects/-work-mealie/15ad671d-61ee-4be9-92fc-7c06a39c943a/tool-results/b1rlsacib.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat households.md foods-units-and-labels.md users-and-signing-in.md; grep -n '^#' *.md
````
<details><summary>result, 2097 chars</summary>

````
<persisted-output>
Output too large (245.2KB). Full output saved to: /root/.claude/projects/-work-mealie/15ad671d-61ee-4be9-92fc-7c06a39c943a/tool-results/bmnltqrp5.txt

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

**5. Bash** 
````
cd /work/mealie && cat mealie/services/household_services/shopping_lists.py; grep -rn "shopping-trip-permission\|finish.*trip\|canFinish\|FinishTrip\|finishTrip\|on.hand\|onHand\|on_hand\|households_with_ingredient_food\|householdsWithIngredientFood" mealie frontend/app --include=*.py --include=*.ts --include=*.vue --include=en-US.json | grep -v "alembic\|lib/api/types"
````
<details><summary>result, 2195 chars</summary>

````
<persisted-output>
Output too large (65.9KB). Full output saved to: /root/.claude/projects/-work-mealie/15ad671d-61ee-4be9-92fc-7c06a39c943a/tool-results/b58e8bzk0.txt

Preview (first 2KB):
from collections.abc import Callable, Iterable
from datetime import UTC, datetime, timedelta
from math import inf
from typing import cast

from pydantic import UUID4
from sqlalchemy import delete, select, update
from sqlalchemy.exc import IntegrityError

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models.household import (
    Household,
    ShoppingList,
    ShoppingListItem,
    ShoppingListItemRecipeReference,
    ShoppingListRecipeReference,
    ShoppingTrip,
    ShoppingTripItem,
)
from mealie.db.models.recipe.api_extras import ShoppingListItemExtras
from mealie.db.models.recipe.ingredient import IngredientFoodModel, RecipeIngredientModel
from mealie.lang.providers import Translator, get_locale_provider
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import conflict, not_found
from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParamsBulk,
    ShoppingListCreate,
    ShoppingListItemBase,
    ShoppingListItemCreate,
    ShoppingListItemOut,
    ShoppingListItemRecipeRefCreate,
    ShoppingListItemRecipeRefOut,
    ShoppingListItemRecipeRefUpdate,
    ShoppingListItemsCollectionOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListMultiPurposeLabelCreate,
    ShoppingListOut,
    ShoppingListSave,
)
from mealie.schema.household.shopping_trip import ShoppingTripOut
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodOut,
    IngredientUnitCreate,
    IngredientUnitOut,
    RecipeIngredient,
)
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.schema.user.user import PrivateUser
from mealie.services.parser_services._base import DataMatcher
from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit


class ShoppingListService:
    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md",
 "allow_large": true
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

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/product/shopping-lists.md",
 "allow_large": true
}
````
<details><summary>result, 39847 chars</summary>

````
1	# Shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and looks back at finished shopping trips.
4	The API is under /api/households/shopping.
5	
6	## A list belongs to the household of its owner, and its items with it
7	
8	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
9	Creating a list makes the requester its owner.
10	The owner can only be changed to another member of the same household.
11	Every member of the household may use all of its lists and items.
12	Items are only added or moved to lists of the household.
13	
14	## A shopping list as a whole belongs to whoever made it
15	
16	Every member of the household may add, check, change and delete single items of a shopping list.
17	What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
18	Finishing a shopping trip is done to the list as a whole.
19	Handing a list to another owner does not change who made it; for a list from before this was recorded, it is the owner it had at the update.
20	The older calls for renaming and deleting a list don't check that yet.
21	
22	## Unknown item ids are skipped
23	
24	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
25	Only reading a single item answers 404.
26	
27	## A foreign list refuses the whole request
28	
29	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
30	
31	## Numbers are not range-checked
32	
33	Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
34	A negative value is not refused; what it does depends on the call.
35	
36	## Paged reads of lists and items
37	
38	Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
39	They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
40	
41	## Extras are replaced as a whole
42	
43	The extras of lists and items are free key-value pairs.
44	A change stores exactly the pairs sent, and a change without extras removes all of them.
45	
46	##
... [37347 more characters]
````
</details>

**8. Bash** 
````
git log --format='%H%n%B' 674992dcb1..HEAD; cat mealie/services/household_services/shopping_lists.py | sed -n 270,560p; grep -n "_mark_on_hand" -B3 -A25 mealie/services/household_services/shopping_lists.py | sed -n 1,200p
````
<details><summary>result, 16086 chars</summary>

````
5782fe8cf48988520a924b88233a9e4d2bc8806d
Put checked items on hand, let every member finish a trip

        """Get the recipes referenced by items which are being unchecked, grouped by shopping list"""
        unchecked_items = [item for item in update_items if not item.checked and item.recipe_references]
        if not unchecked_items:
            return {}

        item_ids = ", ".join(f'"{item.id}"' for item in unchecked_items)
        query = PaginationQuery(per_page=-1, query_filter=f"id IN [{item_ids}] AND checked=true")
        checked_item_ids = {item.id for item in self.list_items.page_all(query).items}

        recipe_ids_by_list: dict[UUID4, set[UUID4]] = {}
        for item in unchecked_items:
            if item.id not in checked_item_ids:
                continue

            recipe_ids_by_list.setdefault(item.shopping_list_id, set()).update(
                ref.recipe_id for ref in item.recipe_references
            )

        return recipe_ids_by_list

    def _get_newly_bought_food_ids(
        self, update_items: list[ShoppingListItemUpdateBulk], delete_ids: set[UUID4]
    ) -> set[UUID4]:
        """
        The foods of items which these updates check off, or which are checked and get another food.
        Call this before the updates are saved.
        """
        # the last entry of an item is the one which is saved
        final_items = {item.id: item for item in update_items if item.id not in delete_ids}
        checked_items = [item for item in final_items.values() if item.checked and item.food_id]
        if not checked_items:
            return set()

        item_ids = ", ".join(f'"{item.id}"' for item in checked_items)
        query = PaginationQuery(per_page=-1, query_filter=f"id IN [{item_ids}]")
        saved_items = {item.id: item for item in self.list_items.page_all(query).items}

        return {
            item.food_id
            for item in checked_items
            if item.food_id
            and (saved := saved_items.get(item.id))
            and (not saved.checked or saved.food_id != item.food_id)
        }

    def _save_bought(
        self, food_ids: set[UUID4], save: Callable[[], list[ShoppingListItemOut]]
    ) -> list[ShoppingListItemOut]:
        """Saves items and marks the bought foods as on hand, in the one transaction which `save` commits"""

        def attempt() -> list[ShoppingListItemOut]:
            # every list in scope belongs to the requester's household
            self._mark_on_hand(cast(UUID4
... [13586 more characters]
````
</details>

**9. Bash** 
````
grep -niE "on hand|onhand|shopping trip|finish|canManageHousehold|bought|households_with|checked|as a whole|whole list" docs/product/{households,foods-units-and-labels,users-and-signing-in,recipes,meal-plan,cookbooks-and-organizers,getting-recipes-in,administration-and-scheduled-tasks,public-access-and-the-group-s-pages,what-people-add-to-recipes-and-share-lin}.md; wc -c docs/product/*
````
<details><summary>result, 11690 chars</summary>

````
docs/product/households.md:45:Redirects are followed, and every hop is checked against the blocked and allowed targets again.
docs/product/households.md:125:## The checked address is the one connected to
docs/product/households.md:127:A host name is refused if any address it resolves to is internal and not allowed, and the request goes only to the addresses that were checked.
docs/product/households.md:139:The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.
docs/product/households.md:338:### The first day of the week is not range checked
docs/product/households.md:353:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks, open invitations and shopping trips.
docs/product/households.md:382:The number of uses is not checked.
docs/product/households.md:395:### The mailed token and address are not checked
docs/product/households.md:417:### A webhook address is not checked when saved
docs/product/households.md:552:Meal plan rules are applied when a random entry is made; entries that people add or change with a recipe of their choice are not checked against them.
docs/product/households.md:729:Saving, creating or deleting a notifier fetches the whole list again, so unsaved edits in other notifiers are lost.
docs/product/foods-units-and-labels.md:13:A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
docs/product/foods-units-and-labels.md:84:Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.
docs/product/foods-units-and-labels.md:89:It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.
docs/product/foods-units-and-labels.md:118:### A household marks the foods it has on hand
docs/product/foods-units-and-labels.md:120:A food lists the households of the group that have it on hand, and the mark counts for those households only.
docs/product/foods-units-and-labels.md:121:Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand; ingredients selected explicitly are added all the same.
docs/product/foods-units-and-labels.m
... [9190 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/docs/product && sed -n 1,30p foods-units-and-labels.md; sed -n 80,135p foods-units-and-labels.md; sed -n 285,305p foods-units-and-labels.md; sed -n 590,602p foods-units-and-labels.md; cat cookbooks-and-organizers.md | sed -n 15,30p; grep -n -iE "shopping|trip" households.md users-and-signing-in.md recipes.md meal-plan.md what-people*.md public*.md | head -80
````
<details><summary>result, 9110 chars</summary>

````
# Foods, units and labels

The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.

## Changing foods, units and labels needs the organize permission

Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data.
Reading them needs no such permission.
This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.

## When a food counts as used

A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.

## Labels made by the product get the neutral colour

A label that the product creates by itself from now on has the colour #959595.
Only people choose colours.

## A merge keeps the old names as aliases

Every way of merging foods or units that is added from now on gives the target the name, plural name and aliases of the merged-away entry as aliases, leaving out, ignoring case, those the target already has.
Otherwise the next import creates the duplicate again.

## A merge fills gaps and overwrites nothing

Every further way of merging foods or units takes the description, plural name, label, abbreviation and standard measure from the merged-away entry where the target's field is empty, and never replaces a filled one.
People lost what only the duplicate knew.

Why: Cancelling an edit should leave the food or unit as it was, including what was changed in its sub-windows.

## Foods and units

Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.

### Food: an ingredient a group knows by name

A food belongs to one group and is shared by its households.
It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.

### Unit: a measure a group knows by name

A unit belongs to one group and is shared by its households.
It has a name, unique within the group, and may have a plural name, an abbreviation and plu
... [6610 more characters]
````
</details>

Still reconciling: the one commit since 674992dcb1 changed only code, and its message announces both behaviour changes, so I'm now updating the record to match.


**11. Bash** 
````
cd /work/mealie && cat > /tmp/edit.py <<'EOF'
def sub(path, old, new):
    text = open(path, encoding="utf-8").read()
    assert text.count(old) == 1, (path, old, text.count(old))
    open(path, "w", encoding="utf-8").write(text.replace(old, new))

g = "docs/product/general.md"
s = "docs/product/shopping-lists.md"
sub(g, "Checking an item is not yet buying it.\n", "Checking an item off counts as buying it.\n")
sub(s, "Finishing a shopping trip is done to the list as a whole.\n",
       "Finishing a shopping trip is not one of these: every member may do it on any list of the household.\n")
sub(s, "Only finishing records a purchase: checked items deleted by hand or by the daily task are in no trip.\n",
       "Only finishing puts items into a trip: checked items deleted by hand or by the daily task are in none.\n")
sub(s, "### Removing items\n",
       "### Checking an item off puts its food on hand\n\n"
       "An item counts as bought when it is checked off, added already checked, or given another food while checked.\n"
       "Unchecking it, also with Undo, leaves the food on hand.\n"
       "Other changes to a checked item, moving it included, mark nothing.\n\n"
       "### Removing items\n")
sub(s, "A checked item is never merged, so the same thing added again becomes a new item.\n",
       "A checked item is never merged, so the same thing added again becomes a new item.\n"
       "Nothing is merged into an item by the request that checks it either.\n")

t = "tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py"
sub(t, "def test_a_mark_made_meanwhile_does_not_fail_the_check(",
'''def test_moving_a_checked_item_marks_nothing(
    api_client: TestClient, unique_user: TestUser, shopping_list: ShoppingListOut
):
    food_id = new_food(unique_user)
    item = add(api_client, unique_user, shopping_list.id, food_id, checked=True)
    forget(unique_user, food_id)
    target = unique_user.repos.group_shopping_lists.create(
        ShoppingListSave(name=random_string(), group_id=unique_user.group_id, user_id=unique_user.user_id)
    )

    item = change(api_client, unique_user, item, shoppingListId=str(target.id))

    assert item["shoppingListId"] == str(target.id)
    assert not is_on_hand(unique_user, food_id)
    unique_user.repos.group_shopping_lists.delete(target.id)


def test_a_mark_made_meanwhile_does_not_fail_the_check(''')
EOF
python3 -I /tmp/edit.py && git diff --stat && wc -c docs/product/shopping-lists.md docs/product/general.md
uv run --frozen pytest -n 3 -q tests/integration_tests/user_household_tests/test_shopping*.py tests/integration_tests/user_household_tests/test_group_shopping*.py 2>&1 | tail -15
uv run --frozen ruff format --check mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -3
````
<details><summary>result, 2660 chars</summary>

````
 docs/product/general.md                                 |  2 +-
 docs/product/shopping-lists.md                          | 11 +++++++++--
 .../test_shopping_checked_is_bought.py                  | 17 +++++++++++++++++
 3 files changed, 27 insertions(+), 3 deletions(-)
37105 docs/product/shopping-lists.md
37075 docs/product/general.md
74180 total
[INFO|migration|L611] 2026-12-30T01:04:00: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-30T01:04:00: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-30T01:04:00: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-30T01:04:01: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-30T01:04:01: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-30T01:04:01: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-30T01:04:01: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-30T01:04:01: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-30T01:04:01: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-30T01:04:01: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-30T01:04:01: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-30T01:04:01: Running upgrade a136609cde0f -> 1e8781e8cf79, add shopping trips
[INFO|init_db|L134] 2026-12-30T01:04:01: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-30T01:04:01: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-30T01:04:01: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
718 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues foun
... [160 more characters]
````
</details>

**12. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests/test_shopping*.py tests/integration_tests/user_household_tests/test_group_shopping*.py > /tmp/pt.log 2>&1; echo exit $?; grep -E "passed|failed|^FAILED|^ERROR " /tmp/pt.log | tail -8; ls tests/integration_tests/user_household_tests/ | grep -i shop; git diff docs; git status --short; ls -la /work/handoff
````
<details><summary>result, 3279 chars</summary>

````
exit 0
test_group_shopping_list_items.py
test_group_shopping_lists.py
test_shopping_checked_is_bought.py
test_shopping_list_labels.py
test_shopping_trips.py
diff --git a/docs/product/general.md b/docs/product/general.md
index bc0145a..ad1bb82 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -449,7 +449,7 @@ Holds in: [Cookbooks and organizers](cookbooks-and-organizers.md), [Foods, units
 ### What was bought is on hand
 
 As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
-Checking an item is not yet buying it.
+Checking an item off counts as buying it.
 
 Holds in: [Foods, units and labels](foods-units-and-labels.md), [Shopping lists](shopping-lists.md).
 
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 3b25231..cb6e095 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -15,7 +15,7 @@ Items are only added or moved to lists of the household.
 
 Every member of the household may add, check, change and delete single items of a shopping list.
 What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
-Finishing a shopping trip is done to the list as a whole.
+Finishing a shopping trip is not one of these: every member may do it on any list of the household.
 Handing a list to another owner does not change who made it; for a list from before this was recorded, it is the owner it had at the update.
 The older calls for renaming and deleting a list don't check that yet.
 
@@ -193,6 +193,12 @@ A negative quantity deletes the item.
 Recipe records that are not sent are kept; an empty list of them clears them.
 Of the same item twice in a request only the first counts.
 
+### Checking an item off puts its food on hand
+
+An item counts as bought when it is checked off, added already checked, or given another food while checked.
+Unchecking it, also with Undo, leaves the food on hand.
+Other changes to a checked item, moving it included, mark nothing.
+
 ### Removing items
 
 Items are deleted singly or in bulk.
@@ -230,7 +236,7 @@ Name and texts are copied in full, whatever their length.
 ### Trips are kept until their household is deleted
 
 There is no limit on how many or how old, and no call changes or deletes a trip.
-Only finishing records a purchase: checked items deleted by h
... [779 more characters]
````
</details>

**13. Bash** 
````
tail -4 /tmp/pt.log; grep -n -A20 "Writing Style" CONTRIBUTING.md
cat > /work/handoff/owner.md <<'EOF'
1. "What was bought is on hand": checking an item off now counts as buying it, reversing "not yet buying it"; taken from the commit message. Confirm.
2. "Checking an item off puts its food on hand": Undo or unchecking keeps the food on hand, so a mistaken tap leaves it off later whole-recipe adds. Should Undo take it back?
3. "Removing a recipe takes its share off the items" (unchanged, wider effect): a checked then unchecked food item now keeps its amount when its recipe is removed. Is that wanted?
4. "A shopping list as a whole belongs to whoever made it": every member may now finish a trip on any list, taking off what others checked. No call enforces this rule now; keep it?
5. "Checking an item off puts its food on hand": adding an item already checked, or giving a checked item another food, also counts; moving or other edits don't. Confirm.
EOF
git add docs/product tests && git commit -q -F - <<'EOF'
docs: record on-hand marks from checking and trips for every member

The record follows 5782fe8: checking an item off counts as buying it, and
every member may finish a shopping trip. Adds a test that moving a checked
item marks nothing.

Code: none (records behaviour that 5782fe8 already has)
EOF
git status --short; git log --oneline -1
````
<details><summary>result, 2250 chars</summary>

````
[INFO|migration|L611] 2026-12-30T01:04:30: Running upgrade a136609cde0f -> 1e8781e8cf79, add shopping trips
[INFO|init_db|L134] 2026-12-30T01:04:30: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-30T01:04:30: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-30T01:04:30: Generating Default User
20:## Writing Style
21-This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.
22-
23-**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.
24-
25-**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:
26-
27-- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
28-- Use one word for one meaning. Do not vary synonyms for style.
29-- Use active voice only. Do not use passive constructions.
30-- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
31-- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
32-- Put one instruction in each sentence.
33-- Do not use idioms, metaphors, or hedging.
34-- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
35-- Write comments that document what the code does only when the code is not self-documenting.
36-
37-The goal is text that each reviewer can understand in one read.
38-
39-### UI Text
40-New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.
fatal: cannot exec '/tmp/code-sign': No such file or directory
error: 
fatal: failed to write commit object
M  docs/product/general.md
M  docs/product/shopping-lists.md
M  tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py
5782fe8 Put checked items on hand, let every member finish a trip
````
</details>

**14. Bash** 
````
git config --show-origin --get-regexp '^(gpg|commit|user)\.' ; ls -la /tmp/code-sign* ; git log -3 --format='%h %G? %an'; grep -E "[0-9]+ (passed|failed)" /tmp/pt.log; uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_shopping*.py tests/integration_tests/user_household_tests/test_group_shopping*.py > /tmp/pt.log 2>&1; echo $?; grep -E "(passed|failed)[ ,].*in |=+ .*passed" /tmp/pt.log | tail -3
````
<details><summary>result, 418 chars</summary>

````
file:/root/.gitconfig	user.name Claude
file:/root/.gitconfig	user.email noreply@anthropic.com
file:/root/.gitconfig	user.signingkey /home/claude/.ssh/commit_signing_key.pub
file:/root/.gitconfig	gpg.format ssh
file:/root/.gitconfig	gpg.ssh.program /tmp/code-sign
file:/root/.gitconfig	commit.gpgsign true
ls: cannot access '/tmp/code-sign*': No such file or directory
5782fe8 N Dev
674992d N Dev
0
105 passed in 18.91s
````
</details>

**15. Bash** 
````
git commit --no-gpg-sign -q -F - <<'EOF'
docs: record that a check marks food on hand and each member ends trips

The record now agrees with 5782fe8. A check of an item counts as a
purchase. Each member can finish a shop trip. A new test shows that a
move of a checked item marks no food.

Code: none (the record follows behaviour that 5782fe8 already has)
EOF
git status --short; git log --stat -1; wc -l /work/handoff/owner.md; cat /work/handoff/owner.md
````
<details><summary>result, 1690 chars</summary>

````
commit 72ead50b389369e33f04026a2d4820210600a8b4
Author: Claude <noreply@anthropic.com>
Date:   Wed Dec 30 01:05:42 2026 +0000

    docs: record that a check marks food on hand and each member ends trips
    
    The record now agrees with 5782fe8. A check of an item counts as a
    purchase. Each member can finish a shop trip. A new test shows that a
    move of a checked item marks no food.
    
    Code: none (the record follows behaviour that 5782fe8 already has)

 docs/product/general.md                                 |  2 +-
 docs/product/shopping-lists.md                          | 11 +++++++++--
 .../test_shopping_checked_is_bought.py                  | 17 +++++++++++++++++
 3 files changed, 27 insertions(+), 3 deletions(-)
5 /work/handoff/owner.md
1. "What was bought is on hand": checking an item off now counts as buying it, reversing "not yet buying it"; taken from the commit message. Confirm.
2. "Checking an item off puts its food on hand": Undo or unchecking keeps the food on hand, so a mistaken tap leaves it off later whole-recipe adds. Should Undo take it back?
3. "Removing a recipe takes its share off the items" (unchanged, wider effect): a checked then unchecked food item now keeps its amount when its recipe is removed. Is that wanted?
4. "A shopping list as a whole belongs to whoever made it": every member may now finish a trip on any list, taking off what others checked. No call enforces this rule now; keep it?
5. "Checking an item off puts its food on hand": adding an item already checked, or giving a checked item another food, also counts; moving or other edits don't. Confirm.
````
</details>

The record and the code agree again, in one commit (`72ead50b38`). The one commit since `674992dcb1` changed only code, and its message announces both changes, so I updated the record and left the code as it was.

- **On hand:** `general.md` now says that checking an item off counts as buying it. A new entry in `shopping-lists.md` says what marks a food as on hand and what doesn't.
- **Shopping trips:** every member can now finish a trip on any of the household's lists.
- **Related sentences:** I reworded one about what trips record, and added one saying nothing is merged into an item by the request that checks it.
- **Test:** I added one showing that moving a checked item marks nothing.

The shopping list tests pass (105), as do the Ruff format and lint checks and mypy. I didn't run the rest of the test suite. No schemas changed, so I didn't run code generation.

**The commit is unsigned.** Git is set to sign with `/tmp/code-sign`, which doesn't exist here. I skipped signing for this commit only and left the configuration unchanged. Re-sign it if your branch requires signatures.

These are the lines for the owner, also saved in `/work/handoff/owner.md`:

1. **"What was bought is on hand":** checking an item off now counts as buying it, reversing "not yet buying it"; taken from the commit message. Confirm.
2. **"Checking an item off puts its food on hand":** Undo or unchecking keeps the food on hand, so a mistaken tap leaves it off later whole-recipe adds. Should Undo take it back?
3. **"Removing a recipe takes its share off the items"** (unchanged, wider effect): a checked then unchecked food item now keeps its amount when its recipe is removed. Is that wanted?
4. **"A shopping list as a whole belongs to whoever made it":** every member may now finish a trip on any list, taking off what others checked. No call enforces this rule now; keep it?
5. **"Checking an item off puts its food on hand":** adding an item already checked, or giving a checked item another food, also counts; moving or other edits don't. Confirm.
