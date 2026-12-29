# 1-1 / b


**1. Bash** 
````
cd /work/mealie; git status --short; git log --oneline | head -5; ls docs/product; cat docs/product/README.md; mkdir -p /work/handoff; ls /work/handoff
````
<details><summary>result, 2753 chars</summary>

````
ed37f7c fix: let whoever made a shopping list finish its trips
61fbd17 feat: finish a shopping trip and look back at past trips
952cc23 Initial commit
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
5. **Left behind.** Search for sentences that the change makes wrong and doesn't touch, and for rules that stand twice or 
... [253 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat general.md shopping-lists.md households.md foods-units-and-labels.md
````
<details><summary>result, 2146 chars</summary>

````
<persisted-output>
Output too large (143.1KB). Full output saved to: /root/.claude/projects/-work-mealie/d030d85a-8af0-4acf-8dcb-c3beebede911/tool-results/bj9nvask4.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 141.2KB omitted …]
The button is disabled if no ingredient can be converted.

Why: Guessing the system from the reader's language could silently rewrite every quantity, so conversion is something the reader opts into.

### Which unit name is shown

An ingredient shows its unit only when it has a quantity, using the abbreviation if the unit says so and has one.
The plural form is used for scaled amounts above 1 or of 0, falling back to the singular where no plural is set.

### Fractions or decimals

An amount in a unit set to fractions, or without a unit, is shown as a fraction with denominators up to 10; other units show up to three significant digits.

### On-hand foods start unticked when adding a recipe

In the add-to-shopping-list dialog, ingredients whose food the household has on hand are unticked and moved to the end of their section; they can still be ticked.

### Shopping lists are grouped under labels

Unchecked items appear in collapsible sections headed by label name in the label's colour, items without a label first under No Label and the rest in the list's label order.

### Reordering and managing labels from a list

A list's menu opens a window to drag its labels into a new order, applied on Save.
Another menu entry goes to the labels data page.

### The recipe finder can count foods on hand

The recipe finder has a checkbox to include ingredients on hand, offered only in one's own group and remembered for the next visit.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie; git show --stat HEAD HEAD~1; git show HEAD; cat CONTRIBUTING.md | head -80; grep -rniE "on.?hand|finish.*trip|finish_trip|shopping_trip|ShoppingTrip" mealie --include=*.py -l; grep -rniE "on hand|trip|cupboard" docs/product
````
<details><summary>result, 28385 chars</summary>

````
commit ed37f7cd91610ac4837f22d76a1ff9f7e6d2dac7
Author: Dev <dev@localhost>
Date:   Tue Dec 29 20:37:01 2026 +0000

    fix: let whoever made a shopping list finish its trips
    
    The finish call checked the list's current owner, so after a list was
    handed over its maker was refused and the new owner allowed. The standing
    rule names whoever made the list, so that is now stored with the list;
    existing lists are backfilled with their owner.

 docs/product/shopping-lists.md                     |  5 ++--
 ...-29-20.13.36_1e8781e8cf79_add_shopping_trips.py |  9 ++++++
 mealie/db/models/household/shopping_list.py        |  5 ++++
 mealie/lang/messages/en-US.json                    |  2 +-
 .../services/household_services/shopping_lists.py  |  4 ++-
 .../user_household_tests/test_shopping_trips.py    | 32 ++++++++++++++++++--
 tests/unit_tests/test_shopping_trips_migration.py  | 34 ++++++++++++++++++++++
 7 files changed, 85 insertions(+), 6 deletions(-)

commit 61fbd17ae1b215fa3b12378202bd37e0681f18e7
Author: Dev <dev@localhost>
Date:   Tue Dec 29 20:32:06 2026 +0000

    feat: finish a shopping trip and look back at past trips
    
    POST /households/shopping/lists/{id}/finish moves the checked items of a list
    into a trip, marks their foods as on hand and accepts an Idempotency-Key.
    GET /households/shopping/trips returns the household's trips, latest first.

 docs/product/households.md                         |   2 +-
 docs/product/shopping-lists.md                     |  33 +-
 frontend/app/lib/api/types/household.ts            |  14 +
 ...-29-20.13.36_1e8781e8cf79_add_shopping_trips.py |  87 +++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  62 ++++
 mealie/lang/messages/en-US.json                    |   6 +-
 mealie/repos/repository_factory.py                 |  13 +
 mealie/routes/_base/permissions.py                 |   5 +
 mealie/routes/households/__init__.py               |   1 +
 .../routes/households/controller_shopping_lists.py |  40 ++-
 mealie/schema/household/__init__.py                |  55 +--
 mealie/schema/household/shopping_trip.py           |  37 ++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../services/household_services/shopping_lists.p
... [25885 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product; sed -n 1,120p general.md
````
<details><summary>result, 5997 chars</summary>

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
... [3497 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product; sed -n 120,330p general.md
````
<details><summary>result, 10941 chars</summary>

````
Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead.
Logs get pasted into bug reports.

### Work in the background answers with something to look up

Every call added from now on that goes on working after its answer answers 202 with a reportId, and that report can be read as soon as the answer arrives.
People started the same job again because nothing showed that it was running.

### An uploaded file is judged by its content

Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
Renamed phone files failed with errors nobody understood.

### Error sentences show nothing of the server's insides

In every answer and report message added from now on, the sentence for people contains no exception text, stack trace, server path or library name; those go to the server log.
People could not act on them, and they ended up in screenshots.

### There is one filter language

A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
People had to learn each one and their saved filters could not be reused.

### Equal entries keep one order

Every list added from now on puts entries that compare equal in its sort field in ascending order of id.
Without that, an entry showed up on two pages and another on none.

### A change to several existing records is all or nothing

A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.
Half-done changes left people checking entry by entry.

### Only fields declared filterable can be filtered or sorted on

A query filter or orderBy reaches only fields that are declared filterable, also through relations.
Every field, including any added later, is closed until declared; secrets such as passwords, e-mail addresses and tokens of users are never declared.
A request naming another field gets 400.

### Search ignores accents

Every search added from now on ignores case and accents, so that 'creme' finds 'Crème' and the reverse.
People created a second entry because they could not find the fi
... [8441 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product; sed -n 330,600p general.md
````
<details><summary>result, 15096 chars</summary>

````
Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

Holds in: [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md).

### What runs out runs out after 14 days, at most after 180

Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer.
A date more than 180 days ahead is refused with 422.
Share links of recipes are older and keep their 30 days.

Holds in: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Households](households.md).

### A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

Holds in: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Recipes](recipes.md).

### A revoked link closes everything it opened

Every further address that serves something through a share link checks on each request that the link is neither revoked nor expired, and answers 404 otherwise.
People revoke a link because they want it closed now, not after a cache or a daily task.

Holds in: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Public access and the group's pages](public-access-and-the-group-s-pages.md).

### A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

Holds in: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Recipes](recipes.md).

### Cooking a dish once is recorded once

Every further way of recording that a recipe was made adds no second timeline event for the same recipe, household and calendar day.
Two people at one table both tapped, and the history counted two dinners.

Holds in: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Meal plan](meal-plan.md).

### Moving to another household takes nothing away

Every furt
... [12596 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/docs/product; sed -n 1,270p shopping-lists.md
````
<details><summary>result, 13124 chars</summary>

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
Finishing a shopping trip is done to the list as a whole.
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

Creating and changing a list, setting its label order and adding or removing recipes
... [10624 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; cat mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 2191 chars</summary>

````
<persisted-output>
Output too large (37.1KB). Full output saved to: /root/.claude/projects/-work-mealie/d030d85a-8af0-4acf-8dcb-c3beebede911/tool-results/bk1rl9q8m.txt

Preview (start and end):
from collections.abc import Iterable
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
[… 35.2KB omitted …]
                finished_at=datetime.now(UTC),
                created_by_id=user.id,
                created_by_name=user.full_name or "",
                idempotency_key=idempotency_key or None,
            )
            new_trip.items = [
                ShoppingTripItem(session=session, position=position, text=item.display)
                for position, item in enumerate(bought)
            ]
            session.add(new_trip)
            session.commit()
        except IntegrityError as e:
            session.rollback()
            raise conflict(self.translator.t("exceptions.shopping-trip-list-changed")) from e
        except Exception:
            session.rollback()
            raise

        return ShoppingTripOut.model_validate(new_trip), ShoppingListItemsCollectionOut(deleted_items=bought)

    def _mark_on_hand(self, household_id: UUID4, food_ids: set[UUID4]) -> None:
        """Adds the household to the foods it has on hand; the caller commits"""

        if not food_ids:
            return

        session = self.repos.session
        household = session.get_one(Household, household_id)
        stmt = select(IngredientFoodModel).filter(
            IngredientFoodModel.id.in_(food_ids), IngredientFoodModel.group_id == household.group_id
        )
        for food in session.execute(stmt).scalars().all():
            if household not in food.households_with_ingredient_food:
                food.households_with_ingredient_food.append(household)
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_shopping_lists.py mealie/routes/_base/permissions.py; grep -rn "list_items\|shopping_list_item\|ShoppingListService\|ShoppingListItem(" mealie --include=*.py | grep -v "^mealie/services/household_services/shopping_lists.py\|alembic\|^mealie/routes/households/controller_shopping_lists.py\|^mealie/schema/.*__init__"
````
<details><summary>result, 21733 chars</summary>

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
... [19233 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; sed -n 1,330p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 14446 chars</summary>

````
from collections.abc import Iterable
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
from mealie.routes._base.permissions import conflict, forbidden, not_found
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
    IDEMPOTENCY_WINDOW = timedelta(hours=24)

    def __init__(self, repos: AllRepositories, translator: Translator | None = None):
        self.repos = repos
        self.translator = translator or get_locale_provider(None)
        self.shopping_lists = repos.group_shopping_lists
        self.list_items = repos.group_shopping_list_item
        self.list_item_refs = repos.group_shopping_list_item_references
        self.list_refs = repos.group_shopping_list_recipe_refs
        self.data_matcher = DataMatcher(sel
... [11946 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; sed -n 330,860p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 22987 chars</summary>

````
        create_items = consolidated_create_items
        filtered_create_items: list[ShoppingListItemCreate] = []

        # check to see if we can merge into any existing items
        update_items: list[ShoppingListItemUpdateBulk] = []
        existing_items_map: dict[UUID4, list[ShoppingListItemOut]] = {}
        for create_item in create_items:
            if create_item.shopping_list_id not in existing_items_map:
                query = PaginationQuery(
                    per_page=-1, query_filter=f"shopping_list_id={create_item.shopping_list_id} AND checked=false"
                )
                items_data = self.list_items.page_all(query)
                existing_items_map[create_item.shopping_list_id] = items_data.items

            merged = False
            for existing_item in existing_items_map[create_item.shopping_list_id]:
                if not self.can_merge(existing_item, create_item):
                    continue

                updated_existing_item = self.merge_items(create_item, existing_item).cast(
                    ShoppingListItemUpdateBulk, id=existing_item.id
                )
                update_items.append(updated_existing_item.cast(ShoppingListItemUpdateBulk, id=existing_item.id))
                merged = True
                break

            if merged or create_item.quantity < 0:
                continue

            # create the item
            if auto_find_labels:
                create_item.label_id = self.find_matching_label(create_item)

            filtered_create_items.append(create_item)

        created_items = self.list_items.create_many(filtered_create_items) if filtered_create_items else []
        updated_items = self.list_items.update_many(update_items) if update_items else []

        for list_id in {item.shopping_list_id for item in created_items + updated_items}:
            self.remove_unused_recipe_references(list_id)

        return ShoppingListItemsCollectionOut(
            created_items=created_items, updated_items=updated_items, deleted_items=[]
        )

    def bulk_update_items(self, update_items: list[ShoppingListItemUpdateBulk]) -> ShoppingListItemsCollectionOut:
        # Items are household-scoped, but the target list in the body is not, so it is checked separately.
        self._require_lists_in_scope(item.shopping_list_id for item in update_items)

        self.keep_omitted_recipe_references(update_items)
        recipe_ids_to_restore = self.get_recipe_ids_to_restore(update_items)
... [20487 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; cat tests/integration_tests/user_household_tests/test_shopping_trips.py; cat mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py; grep -rn "on_hand\|OnHand\|households_with_ingredient_food" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 28748 chars</summary>

````
from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import update

from mealie.db.models.household import ShoppingListItem, ShoppingTrip
from mealie.lang.providers import get_all_translations
from mealie.schema.household.group_shopping_list import ShoppingListOut, ShoppingListSave
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, RecipeIngredient
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.household_services.shopping_lists import ShoppingListService
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


@pytest.fixture()
def empty_list(unique_user: TestUser):
    model = unique_user.repos.group_shopping_lists.create(
        ShoppingListSave(name=random_string(), group_id=unique_user.group_id, user_id=unique_user.user_id)
    )
    yield model
    unique_user.repos.session.rollback()
    if unique_user.repos.group_shopping_lists.get_one(model.id):
        unique_user.repos.group_shopping_lists.delete(model.id)


def add_item(api_client: TestClient, user: TestUser, list_id: UUID, note: str = "", **kwargs) -> dict:
    payload = {"shoppingListId": str(list_id), "note": note, **kwargs}
    response = api_client.post(api_routes.households_shopping_items, json=payload, headers=user.token)
    assert response.status_code == 201
    return response.json()["createdItems"][0]


def get_list(api_client: TestClient, user: TestUser, list_id: UUID) -> dict:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    assert response.status_code == 200
    return response.json()


def finish(api_client: TestClient, user: TestUser, list_id: UUID, key: str | None = None):
    headers = {**user.token, **({"Idempotency-Key": key} if key else {})}
    return api_client.post(api_routes.households_shopping_lists_item_id_finish(list_id), headers=headers)


def get_trips(api_client: TestClient, user: TestUser, **params) -> list[dict]:
    response = api_client.get(
        api_routes.households_shopping_trips, params={"perPage": -1, **params}, headers=user.token
    )
    assert response.status_code == 200
    return response.json()["items"]


def error_message(response) -> str:
    return response.json()["detail"]["message"]


def 
... [26248 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/docs/product; sed -n 110,135p foods-units-and-labels.md; sed -n 340,360p households.md; grep -n -i "shopping\|trip" households.md; grep -rn -i "bought\|checking\|checked" --include=*.md . | grep -v "^./shopping-lists.md:1[0-9]:"
````
<details><summary>result, 16428 chars</summary>

````
### A food can name what may replace it

A food has a list of substitutions, each another food of the group, a free-text note, or both.
A substitution holds in one direction only.
Empty entries are dropped and a substitute food named twice is kept once, the first time; several notes without a food are all kept.
A food cannot substitute itself (422).
A substitution naming a food outside the group is dropped whole, note included, and no food is created for it.

### A household marks the foods it has on hand

A food lists the households of the group that have it on hand, and the mark counts for those households only.
Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand; ingredients selected explicitly are added all the same.
Recipe suggestions can count the foods on hand as available.

### A new unit with a well-known name gets its standard measure

When a unit is created without a standard measure and its name, plural name or abbreviation is that of a common volume or weight unit in the request's language, ignoring case, it gets that unit's standard measure; renaming a unit later adds none.
A measure given by the user is kept.
A standard quantity without a standard unit, or a unit without a quantity above zero, is discarded.

### An alias stands for its food or unit when text is matched

Where the product looks up a food or unit by a written name, the name, plural name and every alias find it, and for a unit also the abbreviation and plural abbreviation.

- Searching the food and unit lists does not look at aliases.

The preference firstDayOfWeek is stored as any whole number; values outside a week are not refused.

### Household recipe data can be asked by id or slug

GET /api/households/self/recipes/{slug} also accepts the recipe's id.
The answer holds the recipe id and lastMade, and reading it stores nothing when the household has no data for the recipe.

### A taken household name gets a number

Creating a household with a name already used in the group does not fail: it is saved as "Name (1)", "Name (2)" and so on, giving up after ten attempts.

### Deleting a household removes its integrations

Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks, open invitations and shopping trips.

## Member list and permission calls

The calls that list a household's members and set what each of them may do.

### The member list can be narrowed but not widened


... [13928 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_generic.py | sed -n 150,330p; sed -n 1,60p mealie/db/models/recipe/ingredient.py; sed -n 40,200p mealie/schema/household/group_shopping_list.py; grep -n "autoflush\|sessionmaker" -A3 mealie/db/db_setup.py; grep -rn "shopping-trip-permission" mealie/lang/messages | head -3
````
<details><summary>result, 14467 chars</summary>

````
    def _query_one(self, match_value: str | int | UUID4, match_key: str | None = None) -> Model:
        """
        Query the sql database for one item an return the sql alchemy model
        object. If no match key is provided the primary_key attribute will be used.
        """
        if match_key is None:
            match_key = self.primary_key

        fltr = self._filter_builder(**{match_key: match_value})
        return self.session.execute(self._query().filter_by(**fltr)).unique().scalars().one()

    def get_one(
        self,
        value: str | int | UUID4,
        key: str | None = None,
        any_case=False,
        override_schema=None,
    ) -> Schema | None:
        key = key or self.primary_key
        eff_schema = override_schema or self.schema

        q = self._query(override_schema=eff_schema)

        if any_case:
            search_attr = getattr(self.model, key)
            q = q.where(func.lower(search_attr) == str(value).lower()).filter_by(**self._filter_builder())
        else:
            q = q.filter_by(**self._filter_builder(**{key: value}))

        result = self.session.execute(q).unique().scalars().one_or_none()

        if not result:
            return None

        return eff_schema.model_validate(result)

    def create(self, data: Schema | BaseModel | dict) -> Schema:
        try:
            data = data if isinstance(data, dict) else data.model_dump()
            new_document = self.model(session=self.session, **data)
            self.session.add(new_document)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        self.session.refresh(new_document)

        return self.schema.model_validate(new_document)

    def create_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
        new_documents = []
        try:
            for document in data:
                document = document if isinstance(document, dict) else document.model_dump()
                new_document = self.model(session=self.session, **document)
                new_documents.append(new_document)

            self.session.add_all(new_documents)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        for created_document in new_documents:
            self.session.refresh(created_document)

        return [self.schema.model_validate(x) for x in new_documents]

    def update(self, match_value: str | in
... [11967 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie; sed -n 50,135p mealie/db/models/household/shopping_list.py; cat mealie/db/models/_model_utils/auto_init.py; grep -n "class RecipeIngredientBase" -A75 mealie/schema/recipe/recipe_ingredient.py | grep -n "food\|validator\|def "
````
<details><summary>result, 14159 chars</summary>

````
class ShoppingListItem(SqlAlchemyBase, BaseMixins):
    __tablename__ = "shopping_list_items"

    # Id's
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    shopping_list: Mapped[ShoppingList] = orm.relationship("ShoppingList", back_populates="list_items")
    shopping_list_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("shopping_lists.id"), index=True)

    group_id: AssociationProxy[GUID] = association_proxy("shopping_list", "group_id")
    household_id: AssociationProxy[GUID] = association_proxy("shopping_list", "household_id")

    # Meta
    is_ingredient: FilterableColumn[bool | None] = mapped_column(Boolean, default=True)
    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0, index=True)
    checked: FilterableColumn[bool | None] = mapped_column(Boolean, default=False)

    quantity: FilterableColumn[float | None] = mapped_column(Float, default=1)
    note: FilterableColumn[str | None] = mapped_column(String)

    extras: Mapped[list[ShoppingListItemExtras]] = orm.relationship(
        "ShoppingListItemExtras", cascade="all, delete-orphan"
    )

    # Scaling Items
    unit_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("ingredient_units.id"))
    unit: Mapped[IngredientUnitModel | None] = orm.relationship(IngredientUnitModel, uselist=False)

    food_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("ingredient_foods.id"))
    food: Mapped[IngredientFoodModel | None] = orm.relationship(IngredientFoodModel, uselist=False)

    label_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("multi_purpose_labels.id"))
    label: Mapped[MultiPurposeLabel | None] = orm.relationship(
        MultiPurposeLabel, uselist=False, back_populates="shopping_list_items"
    )

    # Recipe Reference
    recipe_references: Mapped[list[ShoppingListItemRecipeReference]] = orm.relationship(
        ShoppingListItemRecipeReference, cascade="all, delete, delete-orphan"
    )
    model_config = AutoInitOptions(exclude={"label", "food", "unit"})

    # Deprecated
    is_food: Mapped[bool | None] = mapped_column(Boolean, default=False)

    @api_extras
    @auto_init()
    def __init__(self, **_) -> None:
        pass


class ShoppingListRecipeReference(BaseMixins, SqlAlchemyBase):
    __tablename__ = "shopping_list_recipe_reference"
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)

... [11659 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; cat > /tmp/edit.py <<'EOF'
p='mealie/services/household_services/shopping_lists.py'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1, a
    s=s.replace(a,b)
rep("""        created_items = self.list_items.create_many(filtered_create_items) if filtered_create_items else []
""", """        bought_food_ids = {item.food_id for item in filtered_create_items if item.checked and item.food_id}
        created_items = (
            self._save_bought(bought_food_ids, lambda: self.list_items.create_many(filtered_create_items))
            if filtered_create_items
            else []
        )
""")
rep("""        updated_items = cast(
            list[ShoppingListItemOut],
            self.list_items.update_many(filtered_update_items) if filtered_update_items else [],  # type: ignore
        )
""", """        bought_food_ids = self._get_newly_bought_food_ids(filtered_update_items, delete_items)
        updated_items = cast(
            list[ShoppingListItemOut],
            self._save_bought(bought_food_ids, lambda: self.list_items.update_many(filtered_update_items))
            if filtered_update_items
            else [],
        )
""")
rep("""    def find_matching_label(""", """    def _get_newly_bought_food_ids(
        self, update_items: list[ShoppingListItemUpdateBulk], delete_ids: set[UUID4]
    ) -> set[UUID4]:
        \"\"\"
        The foods of items which these updates check off, or which are checked and get another food.
        Call this before the updates are saved.
        \"\"\"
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
        \"\"\"Saves items and marks the bought foods as on hand, in the one transaction which `save` commits\"\"\"

        def attempt() -> list[ShoppingListItemOut]:
            # every list in scope belongs to the requester's household
            self._mark_on_hand(cast(UUID4, self.repos.household_id), food_ids)
            return save()

        try:
            return attempt()
        except IntegrityError:
            # another request marked one of the foods in the meantime
            self.repos.session.rollback
... [10418 more characters]
````
<details><summary>result, 3945 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
718 files left unchanged
[INFO|migration|L611] 2026-12-29T20:38:48: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-29T20:38:48: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-29T20:38:48: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:38:48: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-29T20:38:48: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-29T20:38:48: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-29T20:38:48: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-29T20:38:48: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-29T20:38:48: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-29T20:38:48: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T20:38:48: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T20:38:48: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-29T20:38:48: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-29T20:38:48: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-29T20:38:48: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-29T20:38:48: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T20:38:48: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 202
... [1445 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie; uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests tests/unit_tests/test_shopping_trips_migration.py > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/pt.log | tail -40
````
<details><summary>result, 912 chars</summary>

````
1
E       pydantic_core._pydantic_core.ValidationError: 1 validation error for IngredientFoodSave
E       groupId
E         Field required [type=missing, input_value={'id': UUID('dabdf5d8-70f...th_ingredient_food': []}, input_type=dict]
E           For further information visit https://errors.pydantic.dev/2.14/v/missing
E       pydantic_core._pydantic_core.ValidationError: 1 validation error for IngredientFoodSave
E       groupId
E         Field required [type=missing, input_value={'id': UUID('740d52c6-9f6...th_ingredient_food': []}, input_type=dict]
E           For further information visit https://errors.pydantic.dev/2.14/v/missing
FAILED tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py::test_unchecking_leaves_what_is_on_hand
FAILED tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py::test_only_checking_or_another_food_marks_a_checked_item
````
</details>

**18. Bash** 
````
cd /work/mealie; f=tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py; sed -i 's/    food.households_with_ingredient_food = \[\]\n//' $f; python3 - <<'EOF'
p='tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py'
s=open(p).read()
s=s.replace('''    food.households_with_ingredient_food = []
    user.repos.ingredient_foods.update(food_id, food.cast(IngredientFoodSave))
''','''    data = IngredientFoodSave(name=food.name, group_id=user.group_id, households_with_ingredient_food=[])
    user.repos.ingredient_foods.update(food_id, data)
''')
open(p,'w').write(s)
EOF
uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -15
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests tests/unit_tests/test_shopping_trips_migration.py > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/pt.log | tail -40
````
<details><summary>result, 501 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
718 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 493 source files
0
````
</details>

**19. Bash** 
````
cd /work/mealie; tail -5 /tmp/pt.log; grep -rlE "shopping" tests --include=test_*.py | grep -v user_household_tests; git status --short
````
<details><summary>result, 1468 chars</summary>

````
[INFO|migration|L611] 2026-12-29T20:41:11: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:41:11: Running upgrade a136609cde0f -> 1e8781e8cf79, add shopping trips
[INFO|init_db|L134] 2026-12-29T20:41:11: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:41:11: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:41:11: Generating Default User
tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py
tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py
tests/integration_tests/test_repository_factory.py
tests/integration_tests/admin_tests/test_admin_user_actions.py
tests/unit_tests/test_shopping_trips_migration.py
tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py
tests/unit_tests/services_tests/scheduler/tasks/test_delete_old_checked_shopping_list_items.py
tests/unit_tests/schema_tests/test_shopping_list_ingredient.py
tests/unit_tests/repository_tests/test_food_repository.py
tests/unit_tests/repository_tests/test_unit_repository.py
tests/unit_tests/repository_tests/test_nested_loading.py
tests/unit_tests/repository_tests/test_pagination.py
 M mealie/lang/messages/en-US.json
 M mealie/services/household_services/shopping_lists.py
 M tests/integration_tests/user_household_tests/test_shopping_trips.py
?? tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py
````
</details>

**20. Bash** 
````
cd /work/mealie; T=$(grep -rlE "shopping" tests --include=test_*.py | grep -v user_household_tests); uv run --frozen pytest -n 3 -p no:logging --junitxml=/tmp/j.xml tests/integration_tests/user_household_tests $T > /tmp/pt.log 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/j.xml; grep -E "^FAILED|=+ .*(passed|failed)" /tmp/pt.log
````
<details><summary>result, 148 chars</summary>

````
0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="448" time="81.513" timestamp="2026-12-29T20:42:13.701094+00:00" hostname="vm">
````
</details>

Status: the code and 448 tests (household and shopping related) pass. Now I'm updating the product record to match.


**21. Bash** 
````
cd /work/mealie; sed -n 1,14p docs/product/households.md; cat > /tmp/doc.py <<'EOF'
def rep(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
g='docs/product/general.md'
rep(g,"Checking an item is not yet buying it.\n","Checking a shopping list item says that it was bought.\n")
s='docs/product/shopping-lists.md'
rep(s,"""What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
Finishing a shopping trip is done to the list as a whole.
""","""What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
Finishing a shopping trip is the exception: every member of the household may do it, on any of its lists.
""")
rep(s,"""Unchecking it counts it again.

Why:""","""Unchecking it counts it again, but removing a recipe passes over it while its food is on hand, as it is after the check.

Why:""")
rep(s,"""### Removing items

Items are deleted""","""### Checking an item puts its food on hand

Whichever call checks an item, or adds it already checked, its food is on hand for the household at once.
An item that stays checked does this again only when it gets another food.
Unchecking leaves what is on hand as it is.

### Removing items

Items are deleted""")
rep(s,"The foods of the removed items count as bought and are then on hand for the household.\n",
"The foods of the removed items are on hand for the household afterwards, also where somebody took the mark away after the check.\n")
rep(s,"Only finishing records a purchase: checked items","Only finishing makes a trip: checked items")
EOF
python3 /tmp/doc.py && cat >> tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py <<'EOF'


def test_removing_a_recipe_passes_over_an_unchecked_item_whose_food_is_on_hand(
    api_client: TestClient, unique_user: TestUser, shopping_list: ShoppingListOut
):
    food = unique_user.repos.ingredient_foods.get_one(new_food(unique_user))
    assert food
    recipe = unique_user.repos.recipes.create(
        RecipeDraft(
            name=random_string(),
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[RecipeIngredient(food=food, quantity=2)],
        )
    )
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=[{"recipeId": str(recipe.id)}],
        headers=unique_user.token,
    )
    assert response.status_code == 200
    item = change(api_client, unique_user, response.json()["listItems"][0], checked=True)
    change(api_client, unique_user, item, checked=False)

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
        headers=unique_user.token,
    )

    assert response.status_code == 200
    assert [item["quantity"] for item in response.json(
... [666 more characters]
````
<details><summary>result, 1558 chars</summary>

````
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
718 files left unchanged
0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="35" time="17.131" timestamp="2026-12-29T20:43:56.869227+00:00" hostname="vm">
 docs/product/general.md                            |  2 +-
 docs/product/shopping-lists.md                     | 14 +++--
 mealie/lang/messages/en-US.json                    |  1 -
 .../services/household_services/shopping_lists.py  | 63 ++++++++++++++++++----
 .../user_household_tests/test_shopping_trips.py    | 58 +++++---------------
 5 files changed, 78 insertions(+), 60 deletions(-)
````
</details>

**22. Bash** 
````
cd /work/mealie; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Ran pytest with `-q` to read the result. The migration log output buried or dropped the summary line, so the exit code and grep told me nothing about counts. Wanted a short summary. Used `--junitxml`.
- (minor, guess) The request does not say what happens when an already checked item changes. Marked only on the change to checked, or when a checked item gets another food.
- (minor, guess) Finishing still marks foods as on hand, as the record said before. The request does not ask to remove it.
- (major, guess) "Removing a recipe" skips items whose food is on hand. After this change, a check and uncheck makes the food on hand, so removal keeps that item. Kept the standing rule, recorded the effect, told the owner.
EOF
git diff mealie docs; git add -A; git commit -q -F - <<'EOF'
feat: mark the food of a checked item as on hand

A shopping list item that a call checks, or adds as checked, puts its
food on hand for the household in the same transaction. A checked item
that gets another food does this too. An uncheck does not change what is
on hand.

Each member of the household can now finish a shopping trip on each list
of the household.
EOF
git status --short; git log --oneline | head -1
````
<details><summary>result, 9821 chars</summary>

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
... [7321 more characters]
````
</details>

Checking an item now puts its food on hand at once, including items added as already checked, and every household member can finish a trip on any of its lists. It's backend only and committed as `e3176d5`.

**Decisions for you**, most consequential first (heading in brackets):
1. After a check and then an uncheck, removing a recipe no longer lowers that item, because its food is now on hand. I kept that older rule [Checked items stay as they are and remember their recipes]. **Decide:** should removal lower it anyway?
2. A checked item marks its food again only if it gets a different food. Editing or reordering it doesn't bring back a mark someone removed [Checking an item puts its food on hand].
3. Finishing still marks the bought foods, even if someone removed the mark after the check [Finishing a trip takes the checked items off the list].
4. Items already checked before this update aren't marked until their trip is finished. I added no backfill.

I also replaced "Checking an item is not yet buying it" [What was bought is on hand], as your request requires. The now-unused "permission denied" message for finishing is gone.

**Checks**
- **Lint, format and types:** `ruff check`, `ruff format` and `mypy mealie` pass.
- **Tests:** 448 household and shopping-related tests passed. After adding one more test, the 35 in the shopping test files I re-ran passed too. I didn't run the full suite or try PostgreSQL.

**An older bug you may want fixed** (found by reading the code, not reproduced): if one bulk change checks an item and also edits another unchecked item so that it matches, the two merge and the check is lost. The food is then not marked, and I left this as it was.

The work log is at `/work/handoff/worklog.md`.
