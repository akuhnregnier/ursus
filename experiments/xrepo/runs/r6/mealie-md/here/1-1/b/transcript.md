# 1-1 / b


**1. Bash** 
````
git log --oneline | head -15 && git status && ls docs/product docs && cat docs/product/README.md && ls /work/handoff
````
<details><summary>result, 2443 chars</summary>

````
ed24419 docs: name the tests for shopping trips in the product record
db65da6 feat: finish a shopping trip and look back at past trips
63ef971 Initial commit
On branch main
nothing to commit, working tree clean
docs:
docs
mkdocs.yml
overrides
product

docs/product:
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
````
</details>

**2. Bash** 
````
cat docs/product/shopping-lists.md docs/product/general.md docs/product/households.md docs/product/foods-units-and-labels.md; ls docs/product/../ ; cat CONTRIBUTING.md | head -120
````
<details><summary>result, 2193 chars</summary>

````
<persisted-output>
Output too large (175.5KB). Full output saved to: /root/.claude/projects/-work-mealie/9a6d8c71-51c7-4032-8577-6eede6a94e9c/tool-results/bnu583jmi.txt

Preview (first 2KB):
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and finishes shopping trips that record what was bought. The API is under /api/households/shopping.

Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_trips_are_listed_latest_first](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)

Also holds here:

- [Shopping from the plan uses the planned scale](meal-plan.md#shopping-from-the-plan-uses-the-planned-scale)
- [Changing the plan leaves shopping lists alone](meal-plan.md#changing-the-plan-leaves-shopping-lists-alone)
- [Headings are not things to buy](recipes.md#headings-are-not-things-to-buy)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What was bought is on hand](foods-units-and-labels.md#what-was-bought-is-on-hand)
- [Computed amounts have at most three decimal places](foods-units-and-labels.md#computed-amounts-have-at-most-three-decimal-places)
- [A label set by hand on an item stays](foods-units-and-labels.md#a-label-set-by-hand-on-an-item-stays)
- [No conversion between volume and weight by guess](foods-units-and-labels.md#no-conversion-between-volume-and-weight-by-guess)
- [A private household keeps its things from the other households](households.md#a-private-household-keeps-its-things-from-the-other-households)
- [A count matches what one can open](households.md#a-count-matches-what-one-can-open)
- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
- [Nothing becomes public by itself](public-access-and-the-group-s-pages.md#nothing-becomes-public-by-itself)

...
</persisted-output>
````
</details>

**3. Bash** 
````
git show db65da6 --stat && git show ed24419 --stat && git show db65da6 -- mealie tests
````
<details><summary>result, 2180 chars</summary>

````
<persisted-output>
Output too large (43.8KB). Full output saved to: /root/.claude/projects/-work-mealie/9a6d8c71-51c7-4032-8577-6eede6a94e9c/tool-results/blyhcid73.txt

Preview (first 2KB):
commit db65da6e9ade74f4d70c4b9b3c894ce045e7b991
Author: Dev <dev@localhost>
Date:   Tue Dec 29 14:46:57 2026 +0000

    feat: finish a shopping trip and look back at past trips
    
    POST /households/shopping/lists/{id}/finish takes the checked items off a
    list and records them as a trip; GET /households/shopping/trips lists the
    household's trips, latest first.
    
    Following the rules in docs/product, finishing is limited to the list's
    owner or a household manager, answers 409 with nothing checked, honours
    Idempotency-Key, records who finished, marks bought foods as on hand and
    sends one notification.
    
    The generated TypeScript types are not updated: json2ts is not available.

 docs/product/foods-units-and-labels.md             |   4 +-
 docs/product/shopping-lists.md                     |  31 ++-
 ...-29-00.00.00_5b1e7c9d2a40_add_shopping_trips.py |  68 +++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  55 ++++
 mealie/lang/messages/en-US.json                    |   5 +
 mealie/repos/repository_factory.py                 |  13 +
 mealie/routes/households/__init__.py               |   1 +
 .../routes/households/controller_shopping_lists.py |  49 +++-
 mealie/schema/household/__init__.py                |  55 ++--
 mealie/schema/household/group_shopping_trip.py     |  50 ++++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../services/household_services/shopping_trips.py  | 161 +++++++++++
 .../user_household_tests/test_shopping_trips.py    | 293 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   7 +
 16 files changed, 770 insertions(+), 30 deletions(-)
commit ed2441904f5c41ee64af6adba6d6b41e48ec894f
Author: Dev <dev@localhost>
Date:   Tue Dec 29 14:47:11 2026 +0000

...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/shopping-lists.md",
 "allow_large": true
}
````
<details><summary>result, 62141 chars</summary>

````
1	# Shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and finishes shopping trips that record what was bought. The API is under /api/households/shopping.
4	
5	Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_trips_are_listed_latest_first](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
6	
7	Also holds here:
8	
9	- [Shopping from the plan uses the planned scale](meal-plan.md#shopping-from-the-plan-uses-the-planned-scale)
10	- [Changing the plan leaves shopping lists alone](meal-plan.md#changing-the-plan-leaves-shopping-lists-alone)
11	- [Headings are not things to buy](recipes.md#headings-are-not-things-to-buy)
12	- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
13	- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
14	- [What was bought is on hand](foods-units-and-labels.md#what-was-bought-is-on-hand)
15	- [Computed amounts have at most three decimal places](foods-units-and-labels.md#computed-amounts-have-at-most-three-decimal-places)
16	- [A label set by hand on an item stays](foods-units-and-labels.md#a-label-set-by-hand-on-an-item-stays)
17	- [No conversion between volume and weight by guess](foods-units-and-labels.md#no-conversion-between-volume-and-weight-by-guess)
18	- [A private household keeps its things from the other households](households.md#a-private-household-keeps-its-things-from-the-other-households)
19	- [A count matches what one can open](households.md#a-count-matches-what-one-can-open)
20	- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
21	- [Nothing becomes public by itself](public-access-and-the-group-s-pages.md#nothing-becomes-public-by-itself)
22	
23	## A list belongs to the household of its owner, and its items with it
24	
25	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list. Creating a list makes the requester its owner. The owner can only be changed to another member of the same household. Every member of the household may use all of its lists and items. Items are only added or moved to lists of the household.
26	
27	Test
... [59641 more characters]
````
</details>

**5. Bash** 
````
cat docs/product/foods-units-and-labels.md docs/product/general.md
````
<details><summary>result, 2092 chars</summary>

````
<persisted-output>
Output too large (59.2KB). Full output saved to: /root/.claude/projects/-work-mealie/9a6d8c71-51c7-4032-8577-6eede6a94e9c/tool-results/b7qm37pre.txt

Preview (first 2KB):
# Foods, units and labels

The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.

Also holds here:

- [An import creates no food or unit unasked](getting-recipes-in.md#an-import-creates-no-food-or-unit-unasked)
- [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
- [Shopping text creates no food](shopping-lists.md#shopping-text-creates-no-food)
- [Items without a label come last](shopping-lists.md#items-without-a-label-come-last)
- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)

## Changing foods, units and labels needs the organize permission

Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data. Reading them needs no such permission. This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.

Tests: [test_routes_declare_expected_permissions](../../tests/integration_tests/test_route_permissions.py), [test_food_merge_requires_organize_permission](../../tests/integration_tests/user_household_tests/test_organize_permissions.py)

## What was bought is on hand

As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it; finishing a shopping trip is.

Applies to: [Shopping lists](shopping-lists.md).

Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)

## When a food counts as used

...
</persisted-output>
````
</details>

**6. Bash** 
````
cat mealie/services/household_services/shopping_trips.py mealie/routes/households/controller_shopping_lists.py mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 2130 chars</summary>

````
<persisted-output>
Output too large (50.9KB). Full output saved to: /root/.claude/projects/-work-mealie/9a6d8c71-51c7-4032-8577-6eede6a94e9c/tool-results/b9aq9m9xe.txt

Preview (first 2KB):
from datetime import timedelta

from pydantic import UUID4
from sqlalchemy import select, update

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import (
    Household,
    ShoppingList,
    ShoppingListItem,
    ShoppingListItemRecipeReference,
    ShoppingListRecipeReference,
    ShoppingTrip,
    ShoppingTripItem,
)
from mealie.db.models.recipe.ingredient import IngredientFoodModel
from mealie.lang.providers import Translator
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.household.group_shopping_list import ShoppingListItemOut, ShoppingListOut
from mealie.schema.household.group_shopping_trip import ShoppingTripOut
from mealie.schema.response import ErrorResponse
from mealie.schema.user.user import PrivateUser

IDEMPOTENCY_WINDOW = timedelta(hours=24)


class NothingToFinish(Exception):
    pass


class ShoppingTripService:
    def __init__(self, repos: AllRepositories, user: PrivateUser, translator: Translator):
        self.repos = repos
        self.session = repos.session
        self.user = user
        self.t = translator.t

    def finish(
        self, list_id: UUID4, idempotency_key: str | None = None
    ) -> tuple[ShoppingTripOut, ShoppingListOut | None, list[UUID4]]:
        """
        Records the checked items of a list as a trip and takes them off the list, all or nothing.

        Returns the trip, the list and the ids of the removed items. A repeated request returns the
        first trip with no list and no ids, since nothing happened.
        """
        try:
            # Writing to the list before reading it makes concurrent finishes of one list take turns,
            # so no item ends up in two trips and a retry sees the trip of the first request
            self.session.execute(
                update(ShoppingList)
...
</persisted-output>
````
</details>

**7. Bash** 
````
cat mealie/services/household_services/shopping_trips.py
````
<details><summary>result, 6578 chars</summary>

````
from datetime import timedelta

from pydantic import UUID4
from sqlalchemy import select, update

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import (
    Household,
    ShoppingList,
    ShoppingListItem,
    ShoppingListItemRecipeReference,
    ShoppingListRecipeReference,
    ShoppingTrip,
    ShoppingTripItem,
)
from mealie.db.models.recipe.ingredient import IngredientFoodModel
from mealie.lang.providers import Translator
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.household.group_shopping_list import ShoppingListItemOut, ShoppingListOut
from mealie.schema.household.group_shopping_trip import ShoppingTripOut
from mealie.schema.response import ErrorResponse
from mealie.schema.user.user import PrivateUser

IDEMPOTENCY_WINDOW = timedelta(hours=24)


class NothingToFinish(Exception):
    pass


class ShoppingTripService:
    def __init__(self, repos: AllRepositories, user: PrivateUser, translator: Translator):
        self.repos = repos
        self.session = repos.session
        self.user = user
        self.t = translator.t

    def finish(
        self, list_id: UUID4, idempotency_key: str | None = None
    ) -> tuple[ShoppingTripOut, ShoppingListOut | None, list[UUID4]]:
        """
        Records the checked items of a list as a trip and takes them off the list, all or nothing.

        Returns the trip, the list and the ids of the removed items. A repeated request returns the
        first trip with no list and no ids, since nothing happened.
        """
        try:
            # Writing to the list before reading it makes concurrent finishes of one list take turns,
            # so no item ends up in two trips and a retry sees the trip of the first request
            self.session.execute(
                update(ShoppingList)
                .where(ShoppingList.id == list_id, ShoppingList.group_id == self.user.group_id)
                .values(update_at=get_utc_now())
            )

            if idempotency_key and (earlier := self._find_earlier(list_id, idempotency_key)):
                self.session.rollback()
                return earlier, None, []

            shopping_list = self._get_finishable_list(list_id)
            trip, removed_ids = self._record_trip(shopping_list, idempotency_key)
            self.session.commit()
        except Exception:
            self.session.rollback()
      
... [4078 more characters]
````
</details>

**8. Bash** 
````
cat mealie/routes/households/controller_shopping_lists.py
````
<details><summary>result, 14699 chars</summary>

````
from collections.abc import Callable
from functools import cached_property

from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseCrudController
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
from mealie.schema.household.group_shopping_trip import ShoppingTripOut, ShoppingTripPagination
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.schema.response.responses import SuccessResponse
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventShoppingListData,
    EventShoppingListItemBulkData,
    EventTypes,
)
from mealie.services.household_services.shopping_lists import ShoppingListService
from mealie.services.household_services.shopping_trips import NothingToFinish, ShoppingTripService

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
                hous
... [12199 more characters]
````
</details>

**9. Bash** 
````
cat mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-mealie/9a6d8c71-51c7-4032-8577-6eede6a94e9c/tool-results/beio2onym.txt

Preview (first 2KB):
from collections.abc import Iterable
from typing import cast

from pydantic import UUID4
from sqlalchemy import select

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models.recipe.ingredient import RecipeIngredientModel
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import not_found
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
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodOut,
    IngredientUnitCreate,
    IngredientUnitOut,
    RecipeIngredient,
)
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services.parser_services._base import DataMatcher
from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit


class ShoppingListService:
    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80

    def __init__(self, repos: AllRepositories):
        self.repos = repos
        self.shopping_lists = repos.group_shopping_lists
        self.list_items = repos.group_shopping_list_item
        self.list_item_refs = repos.group_shopping_list_item_references
        self.list_refs = repos.group_shopping_list_recipe_refs
        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)

    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
        """The item's unit, looked up by id when only the id is set."""
...
</persisted-output>
````
</details>

**10. Bash** 
````
sed -n 8,75p docs/product/foods-units-and-labels.md; grep -n -i -B3 -A8 "on hand\|finish" docs/product/foods-units-and-labels.md | sed -n 1,200p
````
<details><summary>result, 15719 chars</summary>

````
- [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
- [Shopping text creates no food](shopping-lists.md#shopping-text-creates-no-food)
- [Items without a label come last](shopping-lists.md#items-without-a-label-come-last)
- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)

## Changing foods, units and labels needs the organize permission

Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data. Reading them needs no such permission. This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.

Tests: [test_routes_declare_expected_permissions](../../tests/integration_tests/test_route_permissions.py), [test_food_merge_requires_organize_permission](../../tests/integration_tests/user_household_tests/test_organize_permissions.py)

## What was bought is on hand

As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it; finishing a shopping trip is.

Applies to: [Shopping lists](shopping-lists.md).

Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)

## When a food counts as used

A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand. The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.

## Computed amounts have at most three decimal places

An amount that the product computes is rounded to three decimal places before it is stored. An amount that a person typed stays as typed.

Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).

## Labels made by the product get the neutral colour

A label that the product creates by itself from now on has the colour #959595. Only people choose colours.

## A merge keeps the old names as aliases

Every way of merging foods or units that is added from now on gives the target the name, plural name and aliases of the merged-away entry as aliases, leaving out, ignoring case, those the target already has.
... [13219 more characters]
````
</details>

**11. Bash** 
````
cat docs/product/general.md docs/product/households.md
````
<details><summary>result, 2135 chars</summary>

````
<persisted-output>
Output too large (61.1KB). Full output saved to: /root/.claude/projects/-work-mealie/9a6d8c71-51c7-4032-8577-6eede6a94e9c/tool-results/bjph395d4.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**12. Bash** 
````
cat tests/integration_tests/user_household_tests/test_shopping_trips.py; grep -rn "households_with_ingredient_food\|on_hand" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 20781 chars</summary>

````
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.db.models.household import ShoppingTrip, ShoppingTripItem
from mealie.schema.household.group_shopping_list import ShoppingListOut, ShoppingListSave
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, IngredientUnitSave
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.household_services.shopping_trips import ShoppingTripService
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def make_list(user: TestUser, name: str | None = None) -> ShoppingListOut:
    return user.repos.group_shopping_lists.create(
        ShoppingListSave(name=name or random_string(), group_id=user.group_id, user_id=user.user_id)
    )


def add_items(api_client: TestClient, user: TestUser, list_id, *items: dict) -> list[dict]:
    payload = [{"shoppingListId": str(list_id), "position": i, **item} for i, item in enumerate(items)]
    response = api_client.post(api_routes.households_shopping_items_create_bulk, json=payload, headers=user.token)
    assert response.status_code == 201
    created = response.json()["createdItems"]
    return sorted(created, key=lambda item: item["position"])


def finish(api_client: TestClient, user: TestUser, list_id, key: str | None = None):
    headers = user.token | ({"Idempotency-Key": key} if key else {})
    return api_client.post(api_routes.households_shopping_lists_item_id_finish(list_id), headers=headers)


def get_list(api_client: TestClient, user: TestUser, list_id) -> dict:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    assert response.status_code == 200
    return response.json()


def get_trips(api_client: TestClient, user: TestUser, **params) -> list[dict]:
    params = {"perPage": -1} | params
    response = api_client.get(api_routes.households_shopping_trips, params=params, headers=user.token)
    assert response.status_code == 200
    return response.json()["items"]


def test_finish_moves_checked_items_into_a_trip(api_client: TestClient, unique_user: TestUser):
    shopping_list = make_list(unique_user)
    unit = unique_user.repos.ingredient_units.create(
        IngredientUnitSave(name="bag", group_id=unique_user.group_id, fraction=True)
 
... [18281 more characters]
````
</details>

**13. Bash** 
````
sed -n 1,200p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 8432 chars</summary>

````
from collections.abc import Iterable
from typing import cast

from pydantic import UUID4
from sqlalchemy import select

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models.recipe.ingredient import RecipeIngredientModel
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import not_found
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
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodOut,
    IngredientUnitCreate,
    IngredientUnitOut,
    RecipeIngredient,
)
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services.parser_services._base import DataMatcher
from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit


class ShoppingListService:
    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80

    def __init__(self, repos: AllRepositories):
        self.repos = repos
        self.shopping_lists = repos.group_shopping_lists
        self.list_items = repos.group_shopping_list_item
        self.list_item_refs = repos.group_shopping_list_item_references
        self.list_refs = repos.group_shopping_list_recipe_refs
        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)

    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
        """The item's unit, looked up by id when only the id is set."""
        if item.unit:
            return item.unit
        return self.data_matcher.units_by_id.get(item.unit_id) if item.unit_id else None

    def can_merge(self, item1: ShoppingListItemBase, item2: ShoppingListItemBase) -> bool:
        """Check to see if this item can be merged with another item"""

        if any(
            [
                item1.checked,
                item2.checked,
                item1.food_id != item2.food_id,
            ]
        ):
            return False

        # check if units 
... [5932 more characters]
````
</details>

**14. Bash** 
````
sed -n 200,470p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 12067 chars</summary>

````
        shopping_list = cast(ShoppingListOut, self.shopping_lists.get_one(shopping_list_id))

        recipe_scales: dict[UUID4, float] = {}
        all_item_recipe_ids: set[UUID4] = set()
        for item in shopping_list.list_items:
            for ref in item.recipe_references:
                all_item_recipe_ids.add(ref.recipe_id)
                if item.checked or ref.recipe_id not in recipe_ids:
                    continue

                # if the scale is missing we assume it's 1 for backwards compatibility
                recipe_scale = 1 if ref.recipe_scale is None else ref.recipe_scale
                if recipe_scale > 0:
                    recipe_scales[ref.recipe_id] = max(recipe_scales.get(ref.recipe_id, 0), recipe_scale)

        list_refs_by_recipe_id = {list_ref.recipe_id: list_ref for list_ref in shopping_list.recipe_references}
        nested_recipe_ids = self.get_nested_recipe_ids(
            set(recipe_scales) - set(list_refs_by_recipe_id),
            all_item_recipe_ids | set(list_refs_by_recipe_id),
        )

        new_list_refs: list[dict] = []
        for recipe_id, recipe_scale in recipe_scales.items():
            list_ref = list_refs_by_recipe_id.get(recipe_id)
            if list_ref is None:
                if recipe_id not in nested_recipe_ids:
                    new_list_refs.append(
                        {"shopping_list_id": shopping_list_id, "recipe_id": recipe_id, "recipe_quantity": recipe_scale}
                    )

            elif list_ref.recipe_quantity < recipe_scale:
                list_ref.recipe_quantity = recipe_scale
                self.list_refs.update(list_ref.id, list_ref)

        if new_list_refs:
            self.list_refs.create_many(new_list_refs)

    def keep_omitted_recipe_references(self, update_items: list[ShoppingListItemUpdateBulk]) -> None:
        """Copy the saved recipe references to each update which does not include the `recipe_references` field"""
        items_without_refs = [item for item in update_items if "recipe_references" not in item.model_fields_set]
        if not items_without_refs:
            return

        item_ids = ", ".join(f'"{item.id}"' for item in items_without_refs)
        query = PaginationQuery(per_page=-1, query_filter=f"id IN [{item_ids}]")
        saved_refs = {item.id: item.recipe_references for item in self.list_items.page_all(query).items}

        for item in items_without_refs:
            item.recipe_references = [ref.cast(ShoppingListItemReci
... [9567 more characters]
````
</details>

**15. Bash** 
````
sed -n 470,720p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 10374 chars</summary>

````
        if skip_on_hand is None:
            skip_on_hand = recipe_ingredients is None

        if recipe_ingredients is None:
            group_recipes_repo = get_repositories(
                self.repos.session, group_id=self.repos.group_id, household_id=None
            ).recipes
            recipe = group_recipes_repo.get_one(recipe_id, "id")
            if not recipe:
                raise UnexpectedNone("Recipe not found")

            recipe_ingredients = recipe.recipe_ingredient

        list_items: list[ShoppingListItemCreate] = []
        for ingredient in recipe_ingredients:
            sub_recipe = ingredient.referenced_recipe
            if sub_recipe is not None and sub_recipe.id is not None:
                # Recursively process sub-recipe ingredients
                sub_scale = (ingredient.quantity or 1) * scale
                sub_items = self.get_shopping_list_items_from_recipe(
                    list_id,
                    sub_recipe.id,
                    sub_scale,
                    sub_recipe.recipe_ingredient,
                    skip_on_hand,
                )
                list_items.extend(sub_items)
                continue

            if isinstance(ingredient.food, IngredientFoodOut):
                if skip_on_hand and self._is_on_hand(list_id, ingredient.food):
                    continue
                food_id = ingredient.food.id
                label_id = ingredient.food.label_id
            else:
                food_id = None
                label_id = None

            if isinstance(ingredient.unit, IngredientUnitOut):
                unit_id = ingredient.unit.id

            else:
                unit_id = None

            new_item = ShoppingListItemCreate(
                shopping_list_id=list_id,
                note=ingredient.note,
                quantity=ingredient.quantity * scale if ingredient.quantity else 0,
                food_id=food_id,
                label_id=label_id,
                unit_id=unit_id,
                recipe_references=[
                    ShoppingListItemRecipeRefCreate(
                        recipe_id=recipe_id,
                        recipe_quantity=ingredient.quantity,
                        recipe_scale=scale,
                        recipe_note=ingredient.note or None,
                    )
                ],
            )

            # some recipes have the same ingredient multiple times, so we check to see if we can combine them
            merged = False
       
... [7874 more characters]
````
</details>

**16. Bash** 
````
sed -n 1,75p docs/product/general.md
````
<details><summary>result, 6615 chars</summary>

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
... [4115 more characters]
````
</details>

**17. Bash** 
````
sed -n 75,400p docs/product/general.md
````
<details><summary>result, 876 chars</summary>

````
## The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3). It is never refused for that and never has the same name twice. A name that a person gave is taken as it is.

## What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body. Without it, it answers the same as it would with it, and deletes nothing. A person who names one thing and deletes it needs no confirm.

## What the product picks for removal is at least 14 days old

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.
````
</details>

**18. Bash** 
````
cat docs/product/households.md | grep -n -i -B3 -A6 "shopping\|on hand\|permission\|manage" | head -150; grep -rn "shopping" docs/product/users-and-signing-in.md docs/product/administration-and-scheduled-tasks.md docs/product/public-access*.md | cut -c1-300; grep -rn -i "trip\|finish\|on hand\|bought" docs/product/meal-plan.md docs/product/recipes.md docs/product/households.md docs/product/users-and-signing-in.md docs/product/administration-and-scheduled-tasks.md | cut -c1-300
````
<details><summary>result, 13122 chars</summary>

````
17-
18-## One action sends at most one notification
19-
20:One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
21-
22-Applies to: the whole product.
23-
24:## What shapes the household for everybody takes the permission to organize
25-
26-Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.
27-
28-Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).
29-
30-## A private household keeps its things from the other households
31-
32-What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.
33-
34:Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).
35-
36-## Members change and remove what they entered themselves
37-
38:In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything. Otherwise the answer is 403. Shopping list items are the exception, there everybody may do everything.
39-
40-## An invitation gives no more than the inviter has
41-
42:In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do. Permissions are given afterwards by somebody who may manage the household.
43-
44-## A new kind of webhook that fails is tried again once
45-
46-For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.
47-
48-## Integration and rule lists are paged, newest first
49-
50-The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
51-
52:Applies to: [Webhook calls and delivery](#webhook-calls-and-delivery), [Notifier calls and notification deliv
... [10622 more characters]
````
</details>

**19. Bash** 
````
grep -rn "checked\b\|\.checked\|group_shopping_list_item\|ShoppingListItem(" mealie --include=*.py | grep -v "alembic\|/schema/\|shopping_trips.py"; grep -rn "finish-permission" mealie frontend/app 2>/dev/null | head; grep -rn "ShoppingListService" mealie; ls .github/workflows; grep -rn "docs/product\|product" .github dev/scripts 2>/dev/null | head
````
<details><summary>result, 5465 chars</summary>

````
mealie/routes/households/controller_shopping_lists.py:108:        return self.repos.group_shopping_list_item
mealie/db/models/household/shopping_list.py:50:class ShoppingListItem(SqlAlchemyBase, BaseMixins):
mealie/db/models/household/shopping_list.py:64:    checked: FilterableColumn[bool | None] = mapped_column(Boolean, default=False)
mealie/repos/repository_recipes.py:467:        OR can't use the food_id indexes, so it checked every ingredient of every recipe.
mealie/repos/repository_factory.py:497:    def group_shopping_list_item(self) -> HouseholdRepositoryGeneric[ShoppingListItemOut, ShoppingListItem]:
mealie/repos/repository_factory.py:508:    def group_shopping_list_item_references(
mealie/repos/_recipe_suggestions.py:74:        Recipe-level substitutions are checked before the food's own, since they were written
mealie/middleware/body_size_limit.py:18:    Content-Length is checked up front, and the bytes actually received are counted as well, since
mealie/services/household_services/shopping_lists.py:45:        self.list_items = repos.group_shopping_list_item
mealie/services/household_services/shopping_lists.py:46:        self.list_item_refs = repos.group_shopping_list_item_references
mealie/services/household_services/shopping_lists.py:61:                item1.checked,
mealie/services/household_services/shopping_lists.py:62:                item2.checked,
mealie/services/household_services/shopping_lists.py:167:            # checked items keep their recipe references so they can be restored if the item is unchecked,
mealie/services/household_services/shopping_lists.py:169:            if item.checked:
mealie/services/household_services/shopping_lists.py:195:        Create or increase the list-level references for these recipes, based on the unchecked items
mealie/services/household_services/shopping_lists.py:208:                if item.checked or ref.recipe_id not in recipe_ids:
mealie/services/household_services/shopping_lists.py:252:        """Get the recipes referenced by items which are being unchecked, grouped by shopping list"""
mealie/services/household_services/shopping_lists.py:253:        unchecked_items = [item for item in update_items if not item.checked and item.recipe_references]
mealie/services/household_services/shopping_lists.py:258:        query = PaginationQuery(per_page=-1, query_filter=f"id IN [{item_ids}] AND checked=true")
mealie/services/household_services/shopping_lists.py:322:                    per_page=-1, query_filter=f"
... [2965 more characters]
````
</details>

I'm reading the code paths that can check an item, and the product rules around finishing and on-hand foods. Next I'll check how the on-hand mark is stored, then implement.


**20. Bash** 
````
grep -n -B3 -A14 "households_to_ingredient_foods = \|^households_to_ingredient_foods" mealie/db/models/recipe/ingredient.py; grep -n -A25 "def update_many\|def create_many" mealie/repos/repository_generic.py; grep -n -B3 -A20 "class ShoppingListItemBase\|class ShoppingListItemOut" mealie/schema/household/group_shopping_list.py; grep -n -A8 "def forbidden" mealie/routes/_base/permissions.py; grep -rn "finish" tests/integration_tests/test_route_permissions.py mealie/routes/_base/permissions.py
````
<details><summary>result, 5084 chars</summary>

````
18-    from ..household import Household
19-    from .recipe import RecipeModel
20-
21:households_to_ingredient_foods = sa.Table(
22-    "households_to_ingredient_foods",
23-    SqlAlchemyBase.metadata,
24-    sa.Column("household_id", GUID, sa.ForeignKey("households.id"), index=True),
25-    sa.Column("food_id", GUID, sa.ForeignKey("ingredient_foods.id"), index=True),
26-    sa.UniqueConstraint("household_id", "food_id", name="household_id_food_id_key"),
27-)
28-
29-
30-def resolve_substitutions(
31-    session: Session,
32-    group_id: GUID | None,
33-    substitutions: list[dict] | None,
34-    exclude_food_id: GUID | None = None,
35-) -> list[tuple[GUID | None, str | None]]:
200:    def create_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
201-        new_documents = []
202-        try:
203-            for document in data:
204-                document = document if isinstance(document, dict) else document.model_dump()
205-                new_document = self.model(session=self.session, **document)
206-                new_documents.append(new_document)
207-
208-            self.session.add_all(new_documents)
209-            self.session.commit()
210-        except Exception:
211-            self.session.rollback()
212-            raise
213-
214-        for created_document in new_documents:
215-            self.session.refresh(created_document)
216-
217-        return [self.schema.model_validate(x) for x in new_documents]
218-
219-    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> Schema:
220-        """Update a database entry.
221-        Args:
222-            session (Session): Database Session
223-            match_value (str): Match "key"
224-            new_data (str): Match "value"
225-
--
237:    def update_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
238-        document_data_by_id: dict[str, dict] = {}
239-        for document in data:
240-            document_data = document if isinstance(document, dict) else document.model_dump()
241-            document_data_by_id[document_data["id"]] = document_data
242-
243-        documents_to_update_query = (
244-            self._query()
245-            .filter(self.model.id.in_(list(document_data_by_id.keys())))
246-            .filter_by(**self._filter_builder())
247-        )
248-        documents_to_update = self.session.execute(documents_to_update_query).unique().scalars().all()
249-
250-        updated_documents = 
... [2584 more characters]
````
</details>

**21. Bash** 
````
cat > mealie/services/household_services/foods_on_hand.py <<'EOF'
from pydantic import UUID4
from sqlalchemy import select
from sqlalchemy.orm import Session

from mealie.db.models.household import Household
from mealie.db.models.recipe.ingredient import IngredientFoodModel


def mark_foods_on_hand(session: Session, group_id: UUID4, household_id: UUID4, food_ids: set[UUID4]) -> str:
    """
    Marks bought foods as on hand for a household, without committing. Returns the household's slug.

    Foods of other groups are left alone, since an item may name any food id.
    """
    household = session.get_one(Household, household_id)
    foods = session.scalars(
        select(IngredientFoodModel).where(
            IngredientFoodModel.id.in_(food_ids), IngredientFoodModel.group_id == group_id
        )
    )
    for food in foods:
        if household not in food.households_with_ingredient_food:
            food.households_with_ingredient_food.append(household)

    return household.slug
EOF
python3 - <<'EOF'
import re
p='mealie/services/household_services/shopping_trips.py'
s=open(p).read()
a=s.index("    def _mark_foods_on_hand"); b=s.index("    def _remove_unused_recipe_references")
s=s[:a]+s[b:]
s=s.replace("""        self._mark_foods_on_hand({item.food_id for item in item_outs if item.food_id})
""","""        food_ids = {item.food_id for item in item_outs if item.food_id}
        mark_foods_on_hand(self.session, self.user.group_id, self.user.household_id, food_ids)
""")
s=s.replace("""    Household,
    ShoppingList,""","""    ShoppingList,""")
s=s.replace("""from mealie.db.models.recipe.ingredient import IngredientFoodModel
""","")
s=s.replace("import forbidden, not_found","import not_found")
s=s.replace("""from mealie.schema.user.user import PrivateUser
""","""from mealie.schema.user.user import PrivateUser
from mealie.services.household_services.foods_on_hand import mark_foods_on_hand
""")
s=s.replace("_get_finishable_list","_get_list")
s=s.replace("""            raise not_found()

        if shopping_list.user_id != self.user.id and not self.user.can_manage_household:
            raise forbidden(self.t("shopping-list.finish-permission-denied"))
""","""            raise not_found()
""")
open(p,'w').write(s)

p='mealie/services/household_services/shopping_lists.py'
s=open(p).read()
s=s.replace("""from sqlalchemy import select
""","""from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
""")
s=s.replace("""from mealie.services.parser_services._base""","""from mealie.services.household_services.foods_on_hand import mark_foods_on_hand
from mealie.services.parser_services._base""")
s=s.replace("""    def find_matching_label(""","""    def get_checked_item_ids(self, update_items: list[ShoppingListItemUpdateBulk]) -> set[UUID4]:
        \"\"\"Get the ids of the items which are to be checked but are saved as checked already\"\"\"
        item_ids = ", ".join(f'"{item.id}"' for item in update_items if item.checked)
        if not i
... [13718 more characters]
````
<details><summary>result, 5498 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
2 files reformatted, 717 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
[INFO|migration|L611] 2026-12-29T14:49:03: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-29T14:49:03: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-29T14:49:03: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T14:49:03: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-29T14:49:03: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-29T14:49:03: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-29T14:49:03: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-29T14:49:03: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-29T14:49:03: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-29T14:49:03: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T14:49:03: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T14:49:03: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-29T14:49:03: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-29T14:49:03: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-29T14:49:03: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12
... [2998 more characters]
````
</details>

**22. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests/test_shopping_*.py tests/integration_tests/user_household_tests/test_group_shopping_*.py tests/unit_tests/services_tests/scheduler/tasks/test_delete_old_checked_shopping_list_items.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/t.log | grep -v "\[INFO\|\[WARN" | tail -30
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**23. Bash** 
````
grep -v "^\[" /tmp/t.log | tail -15; wc -l /tmp/t.log
````
<details><summary>result, 352 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
bringing up nodes...
bringing up nodes...

........................................................................ [ 72%]
...........................                                              [100%]
99 /tmp/t.log
````
</details>

**24. Bash** 
````
for i in 1 2 3 4 5; do uv run --frozen pytest -q -p no:logging tests/integration_tests/user_household_tests/test_shopping_items_on_hand.py -k at_once >/tmp/c.log 2>&1; echo -n "$? "; done; echo; uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/test_route_permissions.py tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py 2>&1 | grep -v "^\[" | tail -4; git diff mealie docs; ls /work/handoff; grep -rn "finish-permission" mealie --include=*.json
````
<details><summary>result, 16504 chars</summary>

````
0 0 0 0 0 
........................................................................ [ 44%]
........................................................................ [ 88%]
..................                                                       [100%]
162 passed in 31.73s
diff --git a/docs/product/foods-units-and-labels.md b/docs/product/foods-units-and-labels.md
index d5abae8..3c3812a 100644
--- a/docs/product/foods-units-and-labels.md
+++ b/docs/product/foods-units-and-labels.md
@@ -18,11 +18,14 @@ Tests: [test_routes_declare_expected_permissions](../../tests/integration_tests/
 
 ## What was bought is on hand
 
-As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it; finishing a shopping trip is.
+As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item means that it was bought, whichever call checks it, also when an item is added as already checked; the answer to that call already shows the food on hand. Finishing a shopping trip marks the foods it records too.
+
+- Unchecking an item leaves what is on hand as it is.
+- Changing an item that is already checked is not buying it again: a mark that was removed in the meantime stays removed, until a finished trip records the item.
 
 Applies to: [Shopping lists](shopping-lists.md).
 
-Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
+Tests: [test_checking_an_item_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_items_on_hand.py), [test_adding_a_checked_item_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_items_on_hand.py), [test_unchecked_items_and_unchecking_leave_on_hand_as_it_is](../../tests/integration_tests/user_household_tests/test_shopping_items_on_hand.py), [test_changing_a_checked_item_is_not_buying_it_again](../../tests/integration_tests/user_household_tests/test_shopping_items_on_hand.py), [test_checking_never_marks_a_food_of_another_group](../../tests/integration_tests/user_household_tests/test_shopping_items_on_hand.py), [test_checking_the_same_food_at_once_marks_it_once](../../tests/integration_tests/user_household_tests/test_shopping_items_on_h
... [14004 more characters]
````
</details>

**25. Bash** 
````
sed -n '/## Writing Style/,/^## [A-V]/p' CONTRIBUTING.md; mkdir -p /work/handoff && cat >> /work/handoff/worklog.md <<'EOF'
# Work log: checked is bought

- (guess, minor) The request does not say whether finishing still marks foods as on hand. Kept it, so items checked before this change still count. Side effect: a mark removed by hand between checking and finishing comes back at finishing.
- (guess, minor) "Checking" read as the change from unchecked to checked, or adding as checked. Saving an already checked item again marks nothing.
- (guess, minor) "Stays with whoever made it": kept the existing exception for members who may manage the household.
- (repository, major) The existing rule that removing a recipe skips items whose food is on hand now bites more often: an item that was checked and unchecked again, or a second unchecked item of a bought food, is no longer lowered. Not asked for, so left unchanged and reported to the owner.
- (repository, minor) With finishing open to all, no call enforces "a list as a whole belongs to whoever made it", so that entry now has "Tests: none".
EOF
git add -A && git status --short
````
<details><summary>result, 3046 chars</summary>

````
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
- Put one instruction in each sentence.
- Do not use idioms, metaphors, or hedging.
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
- Write comments that document what the code does only when the code is not self-documenting.

The goal is text that each reviewer can understand in one read.

### UI Text
New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.

- Write what a person would naturally say on that screen. Read the string out loud in context.
- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
- Only edit `en-US.json`. All other locales are managed through Crowdin.

### Tooltips and Hover
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.

They're fine as extras. For example, a tooltip can name an icon button or show the full text of a value that's cut off, as long as the u
... [546 more characters]
````
</details>

**26. Bash** 
````
uv run --frozen ruff format --check mealie tests 2>&1 | tail -1; git commit -q -F - <<'EOF'
feat: mark a food as on hand when a person checks its item

A check on a shopping list item now means that the household bought it.
The product marks the food as on hand immediately. This applies to all
calls that check an item and to new items that are already checked.

All members of a household can now finish a shopping trip.

The product records and tests both rules in docs/product.
EOF
git status --short; git log --oneline | head -1
````
<details><summary>result, 94 chars</summary>

````
719 files already formatted
f4d7e7a feat: mark a food as on hand when a person checks its item
````
</details>

Committed as `f4d7e7a`; this is the final summary.

**What I built**
- Checking a shopping list item now puts its food on hand at once. This covers single and bulk changes, and items added as already checked. The response to that call already shows the food on hand.
- Unchecking leaves what is on hand unchanged.
- Everyone in the household can now finish a trip. I removed the permission check and its unused en-US message.
- I updated the two affected entries in `docs/product/` (shopping lists, and foods, units and labels) and added tests.

**Decisions I made for you**
- **Only the act of checking counts.** Editing an item that is already checked doesn't mark its food again, so a mark you removed because the food ran out stays removed.
- **Finishing still marks foods.** This covers items checked before this change. The catch: if someone checks an item, removes the mark, then finishes the trip, the mark comes back.
- **Household managers keep their rights.** "Stays with whoever made it" still includes members who may manage the household, as the record already said.
- **Other groups' foods are never marked**, even if an item points to one. Finishing now applies the same guard.

**Worth your attention**
- **Removing a recipe from a list:** the existing rule skips items whose food is on hand, and that will now happen more often. If someone checks an item by mistake and unchecks it, removing the recipe no longer lowers or removes that item. The same applies to a second, unchecked item of a food already bought. I didn't change this; if it's wrong, the rule needs its own decision.
- **The whole-list permission rule is now unenforced:** finishing was the only call that checked it. Renaming and deleting still don't, so its entry now says "Tests: none".

**Checks**
- Ruff format and lint: clean.
- Mypy: no issues in 495 files.
- Shopping tests, including the new ones and the checked-item cleanup task: 99 passed.
- Route permission and recipe suggestion tests: 162 passed.
- The test for checking the same food at once passed 5 times in a row. It doesn't show that the retry for two simultaneous marks was ever triggered.
- I didn't run the full test suite or any frontend checks.

The work log is in `/work/handoff/worklog.md`.
