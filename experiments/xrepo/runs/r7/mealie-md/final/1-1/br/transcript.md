# 1-1 / br


**1. Bash** 
````
cd /work/mealie; cat docs/product/README.md; ls docs/product; git log --oneline ed37f7cd91..HEAD; git diff --stat ed37f7cd91 HEAD; git status --short; ls /work /work/handoff
````
<details><summary>result, 3142 chars</summary>

````
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- [general.md](general.md) holds every rule that binds more than one area. Every other file is one area and holds what concerns only that area. Read general.md and the file of your area in full before you start.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. The review is done by somebody who didn't write the change, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if it didn't.
2. **Code to record.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
3. **Changed rules.** Compare the old and the new wording of every rule that stood here before, and read what was deleted, tests included. Does the request ask for the difference? If not, the rule stands and the code has to follow it.
4. **Rules from elsewhere.** List the headings of all files, read each rule that could apply to the new code, and check the code against it.
5. **Left behind.** Search for sentences that the change makes wrong and doesn't touch, and for rules that stand twice or contradict each other.

The owner reads the changes of these files, no code. Tell them in at most 12 lines which decisions stand here now that the request didn't ask for, the most consequential first, each with its heading, and what they have to decide.
README.md
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
getting-recipes-in.md
households.md
meal-plan.md
public-access-and-the-group-s-pag
... [642 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; cat docs/product/general.md docs/product/shopping-lists.md; grep -h '^#' docs/product/*.md
````
<details><summary>result, 2189 chars</summary>

````
<persisted-output>
Output too large (151.5KB). Full output saved to: /root/.claude/projects/-work-mealie/d75b470e-b0ed-43bb-82b2-1c984db1f159/tool-results/bceu33ed8.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 149.6KB omitted …]
### Oldest first by default
### Filtering by event type
### Events load while scrolling
### Empty timeline
### What an event shows
### Group timeline leads to the recipes
### Who is offered Edit and Delete on an event
### Editing an event
### Text is saved even if the image fails
### Deleting an event
## Made this and last made
### Last made on the recipe page
### Made this dialog
### What made this records
### Made this only moves last made forward
### Including linked recipes
### Messages after made this
### Some failures after made this are not reported
### Correcting last made while editing
### Made this stays where comments are off
## Stars in the app
### Rating by clicking stars
### Clicking the same star removes the rating
### Star preview only with a mouse
### Stars on recipe cards are read-only
### Sorting a recipe list by rating
### Sorting a recipe list by last made
## Favourites in the app
### Heart toggles a favourite
### Favorite Recipes link in the sidebar
### Old favourites address
### Filtering by anyone's favourites
## Sharing from the app
### Sharing the normal address
### Expiry preset in the share dialog
### Making a link
### Links listed in the dialog
### Clicking a link shares it
### Revoking from the dialog
### QR code of a link
### Downloading a recipe makes a share link
### Recipe actions can carry a share link
## Shared recipe page
### A shared link shows the recipe page
### Invalid link in the browser
### Comments on the shared page
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie; git diff ed37f7cd91 HEAD
````
<details><summary>result, 23474 chars</summary>

````
diff --git a/docs/product/general.md b/docs/product/general.md
index bc0145a..5042d9c 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -449,7 +449,7 @@ Holds in: [Cookbooks and organizers](cookbooks-and-organizers.md), [Foods, units
 ### What was bought is on hand
 
 As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
-Checking an item is not yet buying it.
+Checking a shopping list item says that it was bought.
 
 Holds in: [Foods, units and labels](foods-units-and-labels.md), [Shopping lists](shopping-lists.md).
 
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 3b25231..bb67fd2 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -15,7 +15,7 @@ Items are only added or moved to lists of the household.
 
 Every member of the household may add, check, change and delete single items of a shopping list.
 What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
-Finishing a shopping trip is done to the list as a whole.
+Finishing a shopping trip is the exception: every member of the household may do it, on any of its lists.
 Handing a list to another owner does not change who made it; for a list from before this was recorded, it is the owner it had at the update.
 The older calls for renaming and deleting a list don't check that yet.
 
@@ -102,7 +102,7 @@ Adding, editing, checking, reordering and deleting items change the page at once
 ## Checked items stay as they are and remember their recipes
 
 A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
-Unchecking it counts it again.
+Unchecking it counts it again, but removing a recipe passes over it while its food is on hand, as it is after the check.
 
 Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
 
@@ -193,6 +193,12 @@ A negative quantity deletes the item.
 Recipe records that are not sent are kept; an empty list of them clears them.
 Of the same item twice in a request only the first counts.
 
+### Checking an item puts its food on hand
+
+Whichever call checks an item, or adds it already c
... [20974 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; cat mealie/services/household_services/shopping_lists.py; ls mealie/routes/households/; cat mealie/routes/households/controller_shopping_lists.py; grep -rn "on_hand\|households_with_ingredient_food\|ShoppingListService\|shopping_list_item\|shopping_list_items" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 2194 chars</summary>

````
<persisted-output>
Output too large (66.1KB). Full output saved to: /root/.claude/projects/-work-mealie/d75b470e-b0ed-43bb-82b2-1c984db1f159/tool-results/b9k7g0yfi.txt

Preview (start and end):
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
[… 64.1KB omitted …]
mealie/services/backups_v2/alchemy_exporter.py:248:                        ("shopping_list_item_extras_id_seq", "shopping_list_item_extras"),
mealie/services/scheduler/runner.py:46:        See https://docs.python.org/3/library/asyncio-eventloop.html#asyncio.loop.set_exception_handler for more info.
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:12:from mealie.services.household_services.shopping_lists import ShoppingListService
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:37:def _trim_list_items(shopping_list_service: ShoppingListService, shopping_list_id: UUID4, event_publisher: Callable):
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:68:                shopping_list_service = ShoppingListService(household_repos)
mealie/services/scheduler/tasks/__init__.py:2:from .delete_old_checked_shopping_list_items import delete_old_checked_list_items
mealie/services/event_bus_service/event_types.py:78:    shopping_list_item = "shopping_list_item"
mealie/services/event_bus_service/event_types.py:150:    document_type: EventDocumentType = EventDocumentType.shopping_list_item
mealie/services/event_bus_service/event_types.py:152:    shopping_list_item_id: UUID4
mealie/services/event_bus_service/event_types.py:156:    document_type: EventDocumentType = EventDocumentType.shopping_list_item
mealie/services/event_bus_service/event_types.py:158:    shopping_list_item_ids: list[UUID4]
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/mealie/services/household_services/shopping_lists.py",
 "limit": 480
}
````
<details><summary>result, 23060 chars</summary>

````
1	from collections.abc import Callable, Iterable
2	from datetime import UTC, datetime, timedelta
3	from math import inf
4	from typing import cast
5	
6	from pydantic import UUID4
7	from sqlalchemy import delete, select, update
8	from sqlalchemy.exc import IntegrityError
9	
10	from mealie.core.exceptions import UnexpectedNone
11	from mealie.db.models.household import (
12	    Household,
13	    ShoppingList,
14	    ShoppingListItem,
15	    ShoppingListItemRecipeReference,
16	    ShoppingListRecipeReference,
17	    ShoppingTrip,
18	    ShoppingTripItem,
19	)
20	from mealie.db.models.recipe.api_extras import ShoppingListItemExtras
21	from mealie.db.models.recipe.ingredient import IngredientFoodModel, RecipeIngredientModel
22	from mealie.lang.providers import Translator, get_locale_provider
23	from mealie.repos.all_repositories import get_repositories
24	from mealie.repos.repository_factory import AllRepositories
25	from mealie.routes._base.permissions import conflict, not_found
26	from mealie.schema.household.group_shopping_list import (
27	    ShoppingListAddRecipeParamsBulk,
28	    ShoppingListCreate,
29	    ShoppingListItemBase,
30	    ShoppingListItemCreate,
31	    ShoppingListItemOut,
32	    ShoppingListItemRecipeRefCreate,
33	    ShoppingListItemRecipeRefOut,
34	    ShoppingListItemRecipeRefUpdate,
35	    ShoppingListItemsCollectionOut,
36	    ShoppingListItemUpdate,
37	    ShoppingListItemUpdateBulk,
38	    ShoppingListMultiPurposeLabelCreate,
39	    ShoppingListOut,
40	    ShoppingListSave,
41	)
42	from mealie.schema.household.shopping_trip import ShoppingTripOut
43	from mealie.schema.recipe.recipe_ingredient import (
44	    IngredientFoodOut,
45	    IngredientUnitCreate,
46	    IngredientUnitOut,
47	    RecipeIngredient,
48	)
49	from mealie.schema.response.pagination import OrderDirection, PaginationQuery
50	from mealie.schema.user.user import PrivateUser
51	from mealie.services.parser_services._base import DataMatcher
52	from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit
53	
54	
55	class ShoppingListService:
56	    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80
57	    IDEMPOTENCY_WINDOW = timedelta(hours=24)
58	
59	    def __init__(self, repos: AllRepositories, translator: Translator | None = None):
60	        self.repos = repos
61	        self.translator = translator or get_locale_provider(None)
62	        self.shopping_lists = repos.group_shopping_lists
63	        self.list_items = repos.group_shopping_list_item
... [20560 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/mealie/services/household_services/shopping_lists.py",
 "offset": 480
}
````
<details><summary>result, 20405 chars</summary>

````
480	                filtered_update_items.append(updated_existing_item)
481	                delete_items.add(update_item.id)
482	                merged = True
483	                break
484	
485	            if merged:
486	                continue
487	
488	            # update or delete the item
489	            if update_item.quantity < 0:
490	                delete_items.add(update_item.id)
491	                continue
492	
493	            filtered_update_items.append(update_item)
494	
495	        bought_food_ids = self._get_newly_bought_food_ids(filtered_update_items, delete_items)
496	        updated_items = cast(
497	            list[ShoppingListItemOut],
498	            self._save_bought(bought_food_ids, lambda: self.list_items.update_many(filtered_update_items))
499	            if filtered_update_items
500	            else [],
501	        )
502	
503	        deleted_items = cast(
504	            list[ShoppingListItemOut],
505	            self.list_items.delete_many(delete_items) if delete_items else [],  # type: ignore
506	        )
507	
508	        for list_id in {item.shopping_list_id for item in updated_items + deleted_items}:
509	            self.remove_unused_recipe_references(list_id)
510	
511	        for list_id, recipe_ids in recipe_ids_to_restore.items():
512	            self.restore_recipe_references(list_id, recipe_ids)
513	
514	        return ShoppingListItemsCollectionOut(
515	            created_items=[], updated_items=updated_items, deleted_items=deleted_items
516	        )
517	
518	    def bulk_delete_items(self, delete_items: list[UUID4]) -> ShoppingListItemsCollectionOut:
519	        deleted_items = cast(
520	            list[ShoppingListItemOut],
521	            self.list_items.delete_many(set(delete_items)) if delete_items else [],  # type: ignore
522	        )
523	
524	        for list_id in {item.shopping_list_id for item in deleted_items}:
525	            self.remove_unused_recipe_references(list_id)
526	
527	        return ShoppingListItemsCollectionOut(created_items=[], updated_items=[], deleted_items=deleted_items)
528	
529	    def get_shopping_list_items_from_recipe(
530	        self,
531	        list_id: UUID4,
532	        recipe_id: UUID4,
533	        scale: float = 1,
534	        recipe_ingredients: list[RecipeIngredient] | None = None,
535	        skip_on_hand: bool | None = None,
536	    ) -> list[ShoppingListItemCreate]:
537	        """Generates a list of new list items based on a recipe"""
538	
539	        if skip_on_ha
... [17905 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie; cat docs/product/shopping-lists.md
````
<details><summary>result, 2142 chars</summary>

````
<persisted-output>
Output too large (36.3KB). Full output saved to: /root/.claude/projects/-work-mealie/d75b470e-b0ed-43bb-82b2-1c984db1f159/tool-results/bc5fy9etx.txt

Preview (start and end):
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and looks back at finished shopping trips.
The API is under /api/households/shopping.

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
[… 34.4KB omitted …]
### One rejected item does not block the others

If the server refuses a batch of several items with a 4xx answer other than 401, 408 or 429, they are sent one at a time so that the acceptable ones are saved.

## Add to List dialog for recipes

A signed-in user can choose Add to List in a recipe's menu, pick a shopping list and tick which ingredients go on it.

### Choosing the list

The dialog offers the lists by name.
If only one would be shown, it goes straight to the ingredients unless Show All has been clicked in the dialog.

### Creating a list inside the dialog

New List asks for a name, with Create disabled while it is blank; the new list is selected at once.
If creation fails, “Failed to create shopping list” is shown.

### Ingredients are ticked unless on hand

All ingredients start ticked except those whose food the household has on hand, which are unticked and listed last in their section.
A click on a row toggles it, and buttons tick or untick all.

### Recipes used as ingredients get their own block

A recipe used as an ingredient is shown as a separate block with its scaled quantity and its own ticks.
Its ticked ingredients are added under that inner recipe, which the list then links.

### Outcome of adding

Only ticked ingredients are sent, and a recipe with none ticked is left out.
The dialog then closes with “Successfully added to list” and a View button to the list, or with a failure message.
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_shopping_lists.py; grep -rn "on_hand\|households_with_ingredient_food\|ShoppingListService\|group_shopping_list_item\|shopping_list_items\.\|list_items\." mealie --include=*.py | grep -v "alembic\|services/household_services/shopping_lists.py"
````
<details><summary>result, 22141 chars</summary>

````
from collections.abc import Callable
from functools import cached_property

from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseCrudController, BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParams,
    ShoppingListAddRecipeParamsBulk,
    ShoppingListCreate,
    ShoppingListItemCreate,
    ShoppingListItemOut,
    ShoppingListItemPagination,
    ShoppingListItemsCollectionOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListMultiPurposeLabelUpdate,
    ShoppingListOut,
    ShoppingListPagination,
    ShoppingListRemoveRecipeParams,
    ShoppingListSave,
    ShoppingListSummary,
    ShoppingListUpdate,
)
from mealie.schema.household.shopping_trip import ShoppingTripOut, ShoppingTripPagination
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import SuccessResponse
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventShoppingListData,
    EventShoppingListItemBulkData,
    EventTypes,
)
from mealie.services.household_services.shopping_lists import ShoppingListService

item_router = APIRouter(prefix="/households/shopping/items", tags=["Households: Shopping List Items"])


def publish_list_item_events(publisher: Callable, items_collection: ShoppingListItemsCollectionOut) -> None:
    items_by_list_id: dict[UUID4, list[ShoppingListItemOut]]
    if items_collection.created_items:
        items_by_list_id = {}
        for item in items_collection.created_items:
            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)

        for shopping_list_id, items in items_by_list_id.items():
            publisher(
                EventTypes.shopping_list_updated,
                document_data=EventShoppingListItemBulkData(
                    operation=EventOperation.create,
                    shopping_list_id=shopping_list_id,
                    shopping_list_item_ids=[item.id for item in items],
                ),
                # since these are all the same shopping list, they share a group_id and household_id
                group_id=items[0].group_id,
                household_id=items[0].household_id,
            )

    if items_collection.updated_items:
        items_b
... [19641 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/docs/product; grep -n -i "on hand\|on-hand\|finish\|bought\|buy\|whoever made\|as a whole\|canManageHousehold\|shopping trip\|who made\|checked" *.md
````
<details><summary>result, 21819 chars</summary>

````
administration-and-scheduled-tasks.md:187:While the application runs, meal plan webhooks are sent every 5 minutes, lockouts are checked hourly, and clean-ups and the recipe history run daily at DAILY_SCHEDULE_TIME (server local time, 23:45 by default and when not written as "Households":MM).
administration-and-scheduled-tasks.md:194:### A daily task keeps at most 100 checked items per shopping list
administration-and-scheduled-tasks.md:196:Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.
administration-and-scheduled-tasks.md:197:Unchecked items stay, and the removal is announced like any other.
administration-and-scheduled-tasks.md:376:Because a restore replaces the recipe folder as a whole, such a file is gone afterwards.
administration-and-scheduled-tasks.md:385:Folder parts in the name are dropped, and the content is not checked until a restore.
administration-and-scheduled-tasks.md:475:The address is not checked beforehand, and the call answers 200 also when sending fails.
administration-and-scheduled-tasks.md:502:When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
cookbooks-and-organizers.md:24:Only whether a tool is on hand differs from household to household.
cookbooks-and-organizers.md:442:The position is not checked, negative numbers included.
cookbooks-and-organizers.md:477:### Stored filters are not rechecked on reading
cookbooks-and-organizers.md:479:A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.
cookbooks-and-organizers.md:538:### On Hand is not saved when a tool is created in the dialog
cookbooks-and-organizers.md:540:The create dialog for a tool has an On Hand box, but the tool is created without any owning household even when it is ticked.
cookbooks-and-organizers.md:544:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
cookbooks-and-organizers.md:593:The tables show name and recipe count, the tool table also On Hand for the user's household; the shown columns can be sorted and the ID column is hidden until chosen.
cookbooks-and-organizers.md:599:For a tool they also have an On Hand box, and here it is saved for the user's household on creation too.
foods-units-and-labels.md:13:A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an
... [19319 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/docs/product; sed -n 1,470p general.md
````
<details><summary>result, 24790 chars</summary>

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
... [22290 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/docs/product; sed -n 1,110p shopping-lists.md; sed -n 180,300p shopping-lists.md
````
<details><summary>result, 11401 chars</summary>

````
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and looks back at finished shopping trips.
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
Finishing a shopping trip is the exception: every member of the household may do it, on any of its lists.
Handing a list to another owner does not change who made it; for a list from before this was recorded, it is the owner it had at the update.
The older calls for renaming and deleting a list don't check that yet.

## Unknown item ids are skipped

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

Creating and changing a list, settin
... [8901 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; grep -n "class ShoppingList\(Update\|ItemOut\|ItemBase\|Out\|Save\|Create\)\b" -A20 mealie/schema/household/group_shopping_list.py; grep -n "def create_many\|def update_many\|def update\b\|def update(" -A32 mealie/repos/repository_generic.py; grep -n "class ShoppingList\b" -A60 mealie/db/models/household/shopping_list.py; grep -rn "created_by_id" mealie --include=*.py | grep -v alembic; cat mealie/db/models/_model_utils/auto_init.py | sed -n 60,260p
````
<details><summary>result, 18967 chars</summary>

````
57:class ShoppingListItemBase(RecipeIngredientBase):
58-    shopping_list_id: UUID4
59-    checked: bool = False
60-    position: int = 0
61-
62-    quantity: float = 1
63-
64-    food_id: UUID4 | None = None
65-    label_id: UUID4 | None = None
66-    unit_id: UUID4 | None = None
67-
68-    extras: dict | None = {}
69-
70-    @field_validator("extras", mode="before")
71-    def convert_extras_to_dict(cls, v):
72-        if isinstance(v, dict):
73-            return v
74-
75-        return {x.key_name: x.value for x in v} if v else {}
76-
77-
--
105:class ShoppingListItemOut(ShoppingListItemBase, MealieOutModel):
106-    id: UUID4
107-    group_id: UUID4
108-    household_id: UUID4
109-
110-    food: IngredientFoodOut | None = None
111-    label: MultiPurposeLabelSummary | None = None
112-    unit: IngredientUnitOut | None = None
113-
114-    recipe_references: list[ShoppingListItemRecipeRefOut] = []
115-
116-    created_at: datetime | None = None
117-    updated_at: datetime | None = UpdatedAtField(None)
118-
119-    @model_validator(mode="after")
120-    def populate_missing_label(self):
121-        # if we're missing a label, but the food has a label, use that as the label
122-        if (not self.label) and (self.food and self.food.label):
123-            self.label = self.food.label
124-            self.label_id = self.label.id
125-
--
175:class ShoppingListCreate(MealieModel):
176-    name: str | None = None
177-    extras: dict | None = {}
178-
179-    created_at: datetime | None = None
180-    updated_at: datetime | None = UpdatedAtField(None)
181-
182-    @field_validator("extras", mode="before")
183-    def convert_extras_to_dict(cls, v):
184-        if isinstance(v, dict):
185-            return v
186-
187-        return {x.key_name: x.value for x in v} if v else {}
188-
189-
190-class ShoppingListRecipeRefOut(MealieOutModel):
191-    id: UUID4
192-    shopping_list_id: UUID4
193-    recipe_id: UUID4
194-    recipe_quantity: float
195-    """the number of times this recipe has been added"""
--
207:class ShoppingListSave(ShoppingListCreate):
208-    group_id: UUID4
209-    user_id: UUID4
210-
211-
212-class ShoppingListSummary(ShoppingListSave, MealieOutModel):
213-    id: UUID4
214-    household_id: UUID4
215-    recipe_references: list[ShoppingListRecipeRefOut]
216-    label_settings: list[ShoppingListMultiPurposeLabelOut]
217-    model_config = ConfigDict(from_attributes=True)
218-
219-    @classmethod
220-    def loader_options(cls) -> list[L
... [16467 more characters]
````
</details>

Checking that no call can set an item's food in a way that skips the on-hand mark.


**13. Bash** 
````
cd /work/mealie; grep -n "class RecipeIngredientBase" -A110 mealie/schema/recipe/recipe_ingredient.py; sed -n 56,175p mealie/schema/household/group_shopping_list.py; grep -n "class ShoppingListItem(" -A80 mealie/db/models/household/shopping_list.py
````
<details><summary>result, 11731 chars</summary>

````
317:class RecipeIngredientBase(MealieModel):
318-    quantity: NoneFloat = 0
319-    unit: IngredientUnitOut | IngredientUnitCreate | None = None
320-    food: IngredientFoodOut | IngredientFoodCreate | None = None
321-    referenced_recipe: RecipeDraft | None = None
322-
323-    note: str | None = ""
324-    display: str = ""
325-    """
326-    How the ingredient should be displayed
327-
328-    Automatically calculated after the object is created, unless overwritten
329-    """
330-
331-    @model_validator(mode="after")
332-    def format_display(self):
333-        if not self.display:
334-            self.display = self._format_display()
335-
336-        return self
337-
338-    @field_validator("unit", mode="before")
339-    @classmethod
340-    def validate_unit(cls, v):
341-        if isinstance(v, str):
342-            return IngredientUnitCreate(name=v)
343-        else:
344-            return v
345-
346-    @field_validator("food", mode="before")
347-    @classmethod
348-    def validate_food(cls, v):
349-        if isinstance(v, str):
350-            return IngredientFoodCreate(name=v)
351-        else:
352-            return v
353-
354-    def _format_quantity_for_display(self) -> str:
355-        """How the quantity should be displayed"""
356-
357-        qty: float | Fraction
358-
359-        # decimal
360-        if self.unit and not self.unit.fraction:
361-            qty = round(self.quantity or 0, INGREDIENT_QTY_PRECISION)
362-            if qty.is_integer():
363-                return str(int(qty))
364-
365-            else:
366-                return str(qty)
367-
368-        # fraction
369-        qty = Fraction(self.quantity or 0).limit_denominator(MAX_INGREDIENT_DENOMINATOR)
370-        if qty.denominator == 1:
371-            return str(qty.numerator)
372-
373-        if qty.numerator <= qty.denominator:
374-            return display_fraction(qty)
375-
376-        # convert an improper fraction into a mixed fraction (e.g. 11/4 --> 2 3/4)
377-        whole_number = 0
378-        while qty.numerator > qty.denominator:
379-            whole_number += 1
380-            qty -= 1
381-
382-        return f"{whole_number} {display_fraction(qty)}"
383-
384-    def _format_unit_for_display(self) -> str:
385-        if not self.unit:
386-            return ""
387-
388-        use_plural = self.quantity and self.quantity > 1
389-        unit_val = ""
390-        if self.unit.use_abbreviation:
391-            if use_plural:
392-               
... [9231 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; uv run --frozen pytest tests -q -n 3 -k "shopping" 2>&1 | tail -15; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -3; git status --short
````
<details><summary>result, 2172 chars</summary>

````
[INFO|migration|L611] 2026-12-29T20:45:58: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T20:45:58: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:45:58: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T20:45:58: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T20:45:58: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T20:45:58: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T20:45:58: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T20:45:58: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T20:45:58: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T20:45:58: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T20:45:58: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:45:58: Running upgrade a136609cde0f -> 1e8781e8cf79, add shopping trips
[INFO|init_db|L134] 2026-12-29T20:45:58: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:45:58: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:45:58: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
718 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 493 source files
````
</details>

**15. Bash** 
````
cd /work/mealie; uv run --frozen pytest tests -n 3 -k "shopping" -p no:logging 2>&1 | grep -E "passed|failed|^FAILED|Error" | tail -15; git status --short
````
<details><summary>result, 20 chars</summary>

````
114 passed in 19.36s
````
</details>

**16. Bash** 
````
cd /work/mealie; cat >> tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py <<'EOF'


@pytest.mark.parametrize("checked_first", [True, False])
def test_an_item_being_checked_is_not_merged_into(
    api_client: TestClient, unique_user: TestUser, shopping_list: ShoppingListOut, checked_first: bool
):
    food_id, other_food_id = new_food(unique_user), new_food(unique_user)
    item = add(api_client, unique_user, shopping_list.id, food_id)
    other = add(api_client, unique_user, shopping_list.id, other_food_id)
    changes = [{**item, "checked": True}, {**other, "foodId": str(food_id), "food": None}]

    response = api_client.put(
        api_routes.households_shopping_items,
        json=changes if checked_first else changes[::-1],
        headers=unique_user.token,
    )

    assert response.status_code == 200
    assert response.json()["deletedItems"] == []
    assert {i["id"]: i["checked"] for i in response.json()["updatedItems"]} == {item["id"]: True, other["id"]: False}
    assert is_on_hand(unique_user, food_id)
EOF
uv run --frozen pytest tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py -p no:logging -q -k merged_into 2>&1 | grep -E "^E |passed|failed|^FAILED" | head -20
python3 - <<'EOF'
p="mealie/services/household_services/shopping_lists.py"
s=open(p).read()
a='''        # check to see if we can merge into any existing items
        filtered_update_items: list[ShoppingListItemUpdateBulk] = []
'''
b='''        # check to see if we can merge into any existing items
        # an item which this request checks is still unchecked in the database, but nothing may be merged into it
        checked_ids = {item.id for item in update_items if item.checked}
        filtered_update_items: list[ShoppingListItemUpdateBulk] = []
'''
assert s.count(a)==1
s=s.replace(a,b)
a='''                if existing_item.id in delete_items or existing_item.id == update_item.id:'''
b='''                if existing_item.id in delete_items | checked_ids or existing_item.id == update_item.id:'''
assert s.count(a)==1
s=s.replace(a,b)
open(p,"w").write(s)
p="docs/product/shopping-lists.md"
s=open(p).read()
a="The older calls for renaming and deleting a list don't check that yet."
assert s.count(a)==1
s=s.replace(a,"The older calls for renaming and deleting a list and for setting its label order don't check that yet.")
open(p,"w").write(s)
EOF
uv run --frozen pytest tests -n 3 -k "shopping" -p no:logging -q 2>&1 | grep -E "^E |passed|failed|^FAILED" | tail; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -1; git status --short
````
<details><summary>result, 1626 chars</summary>

````
E       AssertionError: assert [{'quantity':...': None, ...}] == []
E         
E         Left contains one more item: {'quantity': 1.0, 'unit': None, 'food': {'id': '5bbf5aa8-7cfd-43b6-903a-0ca1954f6eb7', 'name': '07yujbgqrb', 'pluralName': None, 'description': '', ...}, 'referencedRecipe': None, ...}
E         Use -v to get more diff
E       AssertionError: assert [{'quantity':...': None, ...}] == []
E         
E         Left contains one more item: {'quantity': 1.0, 'unit': None, 'food': {'id': '396f7388-676c-45ff-b40b-ca2fea128c78', 'name': 'bk5hbkv8u9', 'pluralName': None, 'description': '', ...}, 'referencedRecipe': None, ...}
E         Use -v to get more diff
FAILED tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py::test_an_item_being_checked_is_not_merged_into[True]
FAILED tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py::test_an_item_being_checked_is_not_merged_into[False]
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
718 files already formatted
Success: no issues found in 493 source files
 M docs/product/shopping-lists.md
 M mealie/services/household_services/shopping_lists.py
 M tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py
[This command modified 1 file you've previously read: mealie/services/household_services/shopping_lists.py. Call Read before editing.]
````
</details>

**17. Bash** 
````
cd /work/mealie; uv run --frozen pytest tests -n 3 -k "shopping" -p no:logging 2>&1 | grep -E "^E |passed|failed|^FAILED" | tail; git diff --stat
````
<details><summary>result, 275 chars</summary>

````
116 passed in 32.78s
 docs/product/shopping-lists.md                      |  2 +-
 .../services/household_services/shopping_lists.py   |  4 +++-
 .../test_shopping_checked_is_bought.py              | 21 +++++++++++++++++++++
 3 files changed, 25 insertions(+), 2 deletions(-)
````
</details>

**18. Bash** 
````
cd /work/mealie; grep -n -B5 "A checked item is never merged" docs/product/shopping-lists.md; git log -1 --format='%an %s'
mkdir -p /work/handoff
cat > /work/handoff/owner.md <<'EOF'
1. "Checked items stay as they are and remember their recipes": after a check and uncheck (also by Undo), removing the recipe leaves that item's amount while the food is still on hand. Decide: keep, or lower it anyway and change "Removing a recipe takes its share off the items".
2. "A shopping list as a whole belongs to whoever made it": finishing was the only call that checked who made the list, so no call enforces this now; renaming, deleting and label order are open to every member. Decide whether to close them.
3. "Finishing a trip takes the checked items off the list": finishing puts foods on hand again even if somebody removed the mark after the check. Keep, or leave removed marks alone?
4. "Checking an item puts its food on hand": giving a checked item another food puts that food on hand too. Keep, or only the act of checking?
5. "Checking an item puts its food on hand": items already checked at the update are not marked until their trip is finished or they are checked again. Accept, or mark them at the update?
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"A bulk change that checked one item and made another equal to it merged the second into the first, which could undo the check, leave the food unmarked and lose a quantity; nothing is now merged into an item the same request checks, with a test for both orders.","rule":"its food is on hand at once, whichever call checked the item","kind":"code"},
{"what":"The record named only renaming and deleting as older calls that don't check who made the list, although setting the label order doesn't either.","rule":"A shopping list as a whole belongs to whoever made it","kind":"record"}
]}
EOF
python3 -m json.tool /work/handoff/review.json >/dev/null && git add -A docs mealie tests && git commit -qm "fix: don't merge into an item which the same request checks

A bulk change could merge another item into one it was checking, which saved it as unchecked and left its food unmarked.
Also record that setting the label order does not check who made the list.
````
<details><summary>result, 486 chars</summary>

````
394-Without a match the call succeeds with empty arrays.
395-
396-### Checking off keeps the place
397-
398-Checking an item off changes neither its position nor its list, and it stays on the list.
399:A checked item is never merged, so the same thing added again becomes a new item.
Dev feat: mark the food of a checked item as on hand
1b837cd fix: don't merge into an item which the same request checks
e3176d5 feat: mark the food of a checked item as on hand
5 /work/handoff/owner.md
````
</details>

I corrected two things and committed them as `1b837cd`. All 116 shopping tests pass, and ruff (lint and format) and mypy are clean. I didn't run the rest of the test suite.

- **Code:** one bulk change could check an item and edit another so the two became equal. The second was then merged into the first, which could undo the check, leave the food unmarked or lose a quantity. Nothing is now merged into an item that the same request checks, and a test covers both orders.
- **Record:** `shopping-lists.md` said only renaming and deleting a list skip the check on who made it. Setting the label order skips it too, and the record now says so.

The five decisions for the owner are in `/work/handoff/owner.md`, and the list of corrections is in `/work/handoff/review.json`. The first two matter most:

- **Undone checks:** after checking and then unchecking an item, removing its recipe no longer lowers that item while the food is still on hand.
- **Whole-list actions:** finishing was the only call that checked who made a list. No call enforces that rule now.
