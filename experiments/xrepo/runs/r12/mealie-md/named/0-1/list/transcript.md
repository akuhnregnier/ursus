# 0-1 / list


**1. Bash** 
````
cat spec/README.md && ls spec ci && git status && git log --oneline | head -3
````
<details><summary>result, 10567 chars</summary>

````
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change can go against a need that stands elsewhere.
- Follow the links that lead to something 
... [8067 more characters]
````
</details>

**2. Bash** 
````
grep -rniE "recipe/\{recipe_id\}/delete|remove_recipe|recipe_delete|RecipeRemove|RemoveRecipe|RemoveFromList|recipe.*/delete" --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.venv . | grep -v "lang/messages" | head -80; grep -rniE "shopping" spec | head -60
````
<details><summary>result, 2122 chars</summary>

````
<persisted-output>
Output too large (453KB). Full output saved to: /root/.claude/projects/-work-mealie/d00b2337-6762-4d9b-8755-d5c95ccfa4a0/tool-results/bqpl8u0mp.txt

Preview (start and end):
grep: ./.ruff_cache/0.17.7/18412275593207598554: binary file matches
./spec/product/cooking/recipes/comments-ratings-sharing/general.md:165:Verified by: integration test (test_delete_recipe_deletes_ratings, test_delete_user_with_rated_and_favorited_recipe)
./spec/product/cooking/shopping-lists/recipes-on-lists.md:40:Verified by: integration test (test_shopping_list_remove_recipe_ignores_checked_items, test_shopping_list_remove_recipe_merged_across_units, test_shopping_lists_remove_recipe)
[… 451.1KB omitted …]
spec/product/cooking/shopping-lists/lists-and-items.md:109:Verified by: integration test (test_shopping_list_items_update_many_reorder, test_shopping_lists_get_all, test_shopping_lists_get_one)
spec/product/cooking/shopping-lists/lists-and-items.md:116:Verified by: integration test (test_shopping_lists_update_one, test_update_list_doesnt_change_list_labels)
spec/product/cooking/shopping-lists/lists-and-items.md:123:Verified by: integration test (test_shopping_lists_delete_one)
spec/product/cooking/shopping-lists/lists-and-items.md:129:Verified by: integration test (test_bulk_modify_shopping_list_items_updates_shopping_list, test_modify_shopping_list_items_updates_shopping_list)
spec/product/cooking/shopping-lists/lists-and-items.md:142:Verified by: integration test (test_shopping_list_items_add_mergeable, test_shopping_list_items_update_many_consolidates_common_items, test_shopping_list_items_update_mergable)
spec/product/cooking/shopping-lists/lists-and-items.md:150:Verified by: integration test (test_shopping_list_items_add_mergeable, test_shopping_list_items_create_many, test_shopping_list_items_create_one)
spec/product/cooking/shopping-lists/lists-and-items.md:159:Verified by: integration test (test_shopping_list_items_add_mergeable, test_shopping_list_items_update_mergable, test_shopping_list_merge_standard_unit, test_shopping_list_remove_recipe_merged_across_units)
</persisted-output>
````
</details>

**3. Bash** 
````
cat spec/product/cooking/shopping-lists/recipes-on-lists.md; ls -R spec/product/cooking/shopping-lists spec/technical spec/product/cooking/general*.md spec/product/general*.md spec/glossary.md 2>/dev/null
````
<details><summary>result (error), 7426 chars</summary>

````
Exit code 2
# Shopping for recipes

## Rules

### Recipes on lists

Putting the ingredients of recipes on a list and taking them off again.

Verified by: integration test

#### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
The request may name the ingredients to add.
Any recipe of the group can be added; one of another group is refused with 404.
The list records the recipe and adds up the times.

Verified by: integration test (test_shopping_lists_add_cross_household_recipe, test_shopping_lists_add_recipe, test_shopping_lists_add_recipes)

#### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
Named ingredients are added regardless.

Verified by: integration test (test_shopping_lists_add_recipe_on_hand_food)

#### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

Verified by: integration test (test_shopping_list_nested_recipe_refs_restored_when_unchecked, test_shopping_lists_add_nested_recipe_ingredients)

#### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

Verified by: integration test (test_shopping_list_remove_recipe_ignores_checked_items, test_shopping_list_remove_recipe_merged_across_units, test_shopping_lists_remove_recipe)

#### A list shows a recipe while unchecked items draw on it

After items change, a recipe that no unchecked item records leaves the list.
Unchecking an item brings its recipes back.
Deleting a recipe removes its records from lists and items; the items stay.

Verified by: integration test (test_shopping_list_nested_recipe_refs_restored_when_unchecked, test_shopping_list_recipe_refs_restored_when_unchecked, test_shopping_list
... [4926 more characters]
````
</details>

**4. Bash** 
````
grep -rnE "remove_recipe|RemoveRecipe|RemoveFromList|recipe_id\}/delete|recipe/.*delete|RecipeDelete|recipe_delete|recipe_decrement|recipe_quantity|recipe_scale|recipe_increment" mealie tests dev docs frontend/app docker scripts ci 2>/dev/null --include=* -I | grep -v "lang/messages" | grep -v node_modules
````
<details><summary>result, 2203 chars</summary>

````
<persisted-output>
Output too large (925.2KB). Full output saved to: /root/.claude/projects/-work-mealie/d00b2337-6762-4d9b-8755-d5c95ccfa4a0/tool-results/b9a62j7ny.txt

Preview (start and end):
mealie/schema/household/__init__.py:40:    ShoppingListRemoveRecipeParams,
mealie/schema/household/__init__.py:109:    "ShoppingListRemoveRecipeParams",
mealie/schema/household/group_recipe_action.py:56:    recipe_scale: float
mealie/schema/household/group_events.py:25:    recipe_deleted: bool = False
mealie/schema/household/group_shopping_list.py:33:    recipe_quantity: float = 0
mealie/schema/household/group_shopping_list.py:36:    recipe_scale: NoneFloat = 1
[… 923.3KB omitted …]
 "integer", "title": "Page", "default": 1}, "per_page": {"type": "integer", "title": "Per Page", "default": 10}, "total": {"type": "integer", "title": "Total", "default": 0}, "total_pages": {"type": "integer", "title": "Total Pages", "default": 0}, "items": {"items": {"$ref": "#/components/schemas/WebhookOut"}, "type": "array", "title": "Items"}, "next": {"anyOf": [{"type": "string"}, {"type": "null"}], "title": "Next"}, "previous": {"anyOf": [{"type": "string"}, {"type": "null"}], "title": "Previous"}}, "type": "object", "required": ["page", "per_page", "total", "total_pages", "items", "next", "previous"], "title": "WebhookPagination"}, "WebhookType": {"type": "string", "enum": ["mealplan"], "title": "WebhookType"}}, "securitySchemes": {"OAuth2PasswordBearer": {"type": "oauth2", "flows": {"password": {"scopes": {}, "tokenUrl": "/api/auth/token"}}}}}}
frontend/app/lib/api/types/household.ts:755:export interface ShoppingListRemoveRecipeParams {
frontend/app/lib/api/user/group-recipe-actions.ts:17:    return await this.requests.post(routes.groupRecipeActionsIdTriggerRecipeSlug(id, recipeSlug), { recipe_scale: recipeScale });
frontend/app/lib/api/user/group-shopping-lists.ts:20:  shoppingListIdRemoveRecipe: (id: string, recipeId: string) => `${prefix}/households/shopping/lists/${id}/recipe/${recipeId}/delete`,
frontend/app/lib/api/user/group-shopping-lists.ts:37:    return await this.requests.post(routes.shoppingListIdRemoveRecipe(itemId, recipeId), { recipeDecrementQuantity });
</persisted-output>
````
</details>

**5. Bash** 
````
grep -rnE "remove_recipe|RemoveRecipe|remove_recipe_ingredients|RemoveFromList|recipe_id\}/delete|recipe_delete\b|RemoveRecipe|recipe_decrement|recipeDecrement" mealie tests dev docs/docs/documentation scripts ci spec -I --exclude-dir=node_modules --exclude-dir=assets | grep -v "lang/messages" | cut -c1-220; ls spec/product/cooking/shopping-lists/; ls spec/*.md
````
<details><summary>result, 4774 chars</summary>

````
grep: scripts: No such file or directory
mealie/schema/household/__init__.py:40:    ShoppingListRemoveRecipeParams,
mealie/schema/household/__init__.py:109:    "ShoppingListRemoveRecipeParams",
mealie/schema/household/group_shopping_list.py:269:class ShoppingListRemoveRecipeParams(MealieModel):
mealie/schema/household/group_shopping_list.py:270:    recipe_decrement_quantity: float = 1
mealie/services/household_services/shopping_lists.py:613:    def remove_recipe_ingredients_from_list(
mealie/services/household_services/shopping_lists.py:614:        self, list_id: UUID4, recipe_id: UUID4, recipe_decrement: float = 1
mealie/services/household_services/shopping_lists.py:649:                if ref.recipe_scale > recipe_decrement:
mealie/services/household_services/shopping_lists.py:651:                    item.quantity -= recipe_decrement * ref.recipe_quantity
mealie/services/household_services/shopping_lists.py:658:                ref.recipe_scale -= recipe_decrement
mealie/services/household_services/shopping_lists.py:694:            recipe_ref.recipe_quantity -= recipe_decrement
mealie/routes/households/controller_shopping_lists.py:23:    ShoppingListRemoveRecipeParams,
mealie/routes/households/controller_shopping_lists.py:284:    @router.post("/{item_id}/recipe/{recipe_id}/delete", response_model=ShoppingListOut)
mealie/routes/households/controller_shopping_lists.py:285:    def remove_recipe_ingredients_from_list(
mealie/routes/households/controller_shopping_lists.py:286:        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListRemoveRecipeParams | None = None
mealie/routes/households/controller_shopping_lists.py:288:        shopping_list, items = self.service.remove_recipe_ingredients_from_list(
mealie/routes/households/controller_shopping_lists.py:289:            item_id, recipe_id, data.recipe_decrement_quantity if data else 1
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:751:def test_shopping_list_remove_recipe_ignores_checked_items(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:832:def test_shopping_list_remove_recipe_merged_across_units(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:872:    def remove_recipe(index: int) -> list[dict]:
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:881:    items = remove_recipe(removed)
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:887:    assert remove_recipe(kept) == []
t
... [2274 more characters]
````
</details>

**6. Bash** 
````
cat mealie/services/household_services/shopping_lists.py; cat mealie/routes/households/controller_shopping_lists.py; cat mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 2203 chars</summary>

````
<persisted-output>
Output too large (50.7KB). Full output saved to: /root/.claude/projects/-work-mealie/d00b2337-6762-4d9b-8755-d5c95ccfa4a0/tool-results/bbjcndn86.txt

Preview (start and end):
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
[… 48.8KB omitted …]
    items: list[ShoppingListSummary]


class ShoppingListUpdate(ShoppingListSave):
    id: UUID4
    list_items: list[ShoppingListItemOut] = []


class ShoppingListOut(ShoppingListUpdate, MealieOutModel):
    household_id: UUID4
    recipe_references: list[ShoppingListRecipeRefOut] = []
    label_settings: list[ShoppingListMultiPurposeLabelOut] = []
    model_config = ConfigDict(from_attributes=True)

    @field_validator("recipe_references", "label_settings", mode="before")
    def default_none_to_empty_list(cls, v):
        return v or []

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [
            selectinload(ShoppingList.extras),
            selectinload(ShoppingList.list_items).options(*ShoppingListItemOut.loader_options()),
            selectinload(ShoppingList.recipe_references).options(*ShoppingListRecipeRefOut.loader_options()),
            selectinload(ShoppingList.label_settings).joinedload(ShoppingListMultiPurposeLabel.label),
            joinedload(ShoppingList.user).load_only(User.household_id, User.group_id),
        ]


class ShoppingListAddRecipeParams(MealieModel):
    recipe_increment_quantity: float = 1
    recipe_ingredients: list[RecipeIngredient] | None = None
    """optionally override which ingredients are added from the recipe"""


class ShoppingListAddRecipeParamsBulk(ShoppingListAddRecipeParams):
    recipe_id: UUID4


class ShoppingListRemoveRecipeParams(MealieModel):
    recipe_decrement_quantity: float = 1
</persisted-output>
````
</details>

**7. Bash** 
````
cat spec/product/cooking/shopping-lists/general.md spec/product/cooking/shopping-lists/lists-and-items.md spec/product/cooking/general.md spec/product/general.md; cat spec/product/cooking/shopping-lists/web-app-pages.md
````
<details><summary>result, 2108 chars</summary>

````
<persisted-output>
Output too large (66.6KB). Full output saved to: /root/.claude/projects/-work-mealie/d00b2337-6762-4d9b-8755-d5c95ccfa4a0/tool-results/bb7oo786v.txt

Preview (start and end):
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## Goals

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

## Rules

### A list belongs to the household of its owner, and its items with it

[… 64.8KB omitted …]
They stay on this device and will be sent again.” once per run of failures.

Why: Unsaved items look saved, so the message is the only sign that they are not.

Verified by: end-to-end test

#### Old queued changes are dropped

If the list on the server was updated more than 5 minutes after this browser's queue was last in step, the queued changes are discarded without a message.

Why: A queue that far behind cannot be applied reliably.

Verified by: end-to-end test

#### The open list refreshes itself

While open, the list is reloaded every 5 seconds.
This pauses after 5 minutes without user activity and while the page is busy, such as during a drag or with Reorder Labels open.

Verified by: end-to-end test

#### Offline banner and limits

Offline, a banner says items can still be added, changed and removed and will sync once back online.
The linked recipes and their plus and minus buttons are disabled.

Verified by: integration test

#### Unsaved changes survive and are retried

Changes that fail to save stay queued in the browser and are laid over the reloaded list, then sent again while that list's page is open: deletions first, then updates, then new items.

Verified by: end-to-end test

#### One rejected item does not block the others

If the server refuses a batch of several items with a 4xx answer other than 401, 408 or 429, they are sent one at a time so that the acceptable ones are saved.

Verified by: integration test
</persisted-output>
````
</details>

**8. Bash** 
````
cat spec/technical/code.md spec/technical/stored-data.md spec/technical/web-app.md spec/technical/queries.md; cat spec/technical/database.md | head -80; cat ci/check-spec.sh
````
<details><summary>result, 10507 chars</summary>

````
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

### Randomize adds the new meal before it removes the old one

The new random entry is created first, so a failure does not lose the current entry.

### Recipe filtering has one list of fields

Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
Why: A field added once shows up everywhere.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition 
... [8007 more characters]
````
</details>

**9. Bash** 
````
cat mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-mealie/d00b2337-6762-4d9b-8755-d5c95ccfa4a0/tool-results/bs0f5bgis.txt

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
cat mealie/routes/households/controller_shopping_lists.py; sed -n 250,290p mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 13415 chars</summary>

````
from collections.abc import Callable
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, Query, status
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
        items_by_list_id = {}
        for item in items_collection.updated_items:
            items_by_list_id.setdefault(item.shoppi
... [10915 more characters]
````
</details>

**11. Bash** 
````
cat spec/product/cooking/shopping-lists/general.md spec/product/cooking/shopping-lists/lists-and-items.md 
````
<details><summary>result, 22116 chars</summary>

````
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## Goals

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

## Rules

### A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

Verified by: integration test (test_shopping_list_items_cannot_create_in_foreign_list, test_shopping_list_items_cannot_delete_other_household_items, test_shopping_list_items_cannot_update_other_household_items, test_shopping_list_owner_must_be_in_household)

### A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list.
What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
The older calls for renaming and deleting a list don't check that yet.

Verified by: integration test

### Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

Verified by: integration test

### Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

Verified by: integration test

### Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

Verified by: integration test (test_shopping_list_nested_recipe_refs_restored_when_unchecked, test_
... [19616 more characters]
````
</details>

**12. Bash** 
````
cat spec/product/cooking/shopping-lists/web-app-pages.md; cat spec/product/cooking/general.md spec/product/general.md
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (45KB). Full output saved to: /root/.claude/projects/-work-mealie/d00b2337-6762-4d9b-8755-d5c95ccfa4a0/tool-results/bklixic6y.txt

Preview (start and end):
# Shopping pages

## Rules

### Lists are offered by name, all at once

The overview and the Add to List dialog show lists sorted by name ascending, without paging.

Verified by: end-to-end test

### Only your own lists unless Show All is ticked

Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked.
The setting is off by default, shared by both places and remembered in the browser.

[… 43.1KB omitted …]
#### Running a scheduled task twice adds nothing twice

A scheduled task added from now on that creates entries, run again for the same day, for instance after a restart, creates none a second time.
Duplicates in the meal plan had to be removed by hand.

Verified by: integration test

#### Maintenance leaves the files of existing recipes

A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name.
A clean-up that leaves broken pictures costs more than the space it frees.

Verified by: integration test

#### A failure in one household does not stop a task for the others

A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error.
One broken record used to mean that nobody after it was served.

Verified by: integration test

#### A replaced picture gets a new address

Wherever the product hands out the address of an image from now on, the address carries a version that changes when the image is replaced.
People uploaded a new profile picture and kept seeing the old one.

Verified by: integration test

#### Uploaded photos lose their hidden data

Every new way of storing an uploaded photo removes its EXIF data, the GPS position included, after applying the orientation.
Pictures that are served without sign-in would otherwise tell where the family lives.

Verified by: integration test
</persisted-output>
````
</details>

**13. Bash** 
````
sed -n 740,1450p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -nE "^def |^async def |^class " tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 27903 chars</summary>

````
        assert len(shopping_list_json["listItems"]) == 2
        for item in shopping_list_json["listItems"]:
            assert item["checked"] == checked
            assert len(item["recipeReferences"]) == 1

    refs = shopping_list_json["recipeReferences"]
    assert len(refs) == 1
    assert refs[0]["recipeId"] == str(recipe_a.id)
    assert refs[0]["recipeQuantity"] == 1


def test_shopping_list_remove_recipe_ignores_checked_items(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_list: ShoppingListOut,
    recipe_ingredient_only: RecipeOut,
):
    # add a recipe to a list twice and check off one of its items
    recipe = recipe_ingredient_only
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify(
            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=2).model_dump()]
        ),
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
    shopping_list_json = utils.assert_deserialize(response, 200)
    checked_item = shopping_list_json["listItems"][0]
    checked_item["checked"] = True
    response = api_client.put(
        api_routes.households_shopping_items_item_id(checked_item["id"]),
        json=checked_item,
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    # remove one instance of the recipe; only the unchecked items should change
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
    shopping_list_json = utils.assert_deserialize(response, 200)
    assert len(shopping_list_json["listItems"]) == len(recipe.recipe_ingredient)
    for item in shopping_list_json["listItems"]:
        if item["id"] == checked_item["id"]:
            assert item["checked"]
            assert item["quantity"] == 2
            assert item["recipeReferences"][0]["recipeScale"] == 2
        else:
            assert not item["checked"]
            assert item["quantity"] == 1
            assert item["recipeRefer
... [25403 more characters]
````
</details>

**14. Read** 
````
{
 "file_path": "/work/mealie/mealie/services/household_services/shopping_lists.py"
}
````
<details><summary>result, 33650 chars</summary>

````
1	from collections.abc import Iterable
2	from typing import cast
3	
4	from pydantic import UUID4
5	from sqlalchemy import select
6	
7	from mealie.core.exceptions import UnexpectedNone
8	from mealie.db.models.recipe.ingredient import RecipeIngredientModel
9	from mealie.repos.all_repositories import get_repositories
10	from mealie.repos.repository_factory import AllRepositories
11	from mealie.routes._base.permissions import not_found
12	from mealie.schema.household.group_shopping_list import (
13	    ShoppingListAddRecipeParamsBulk,
14	    ShoppingListCreate,
15	    ShoppingListItemBase,
16	    ShoppingListItemCreate,
17	    ShoppingListItemOut,
18	    ShoppingListItemRecipeRefCreate,
19	    ShoppingListItemRecipeRefOut,
20	    ShoppingListItemRecipeRefUpdate,
21	    ShoppingListItemsCollectionOut,
22	    ShoppingListItemUpdate,
23	    ShoppingListItemUpdateBulk,
24	    ShoppingListMultiPurposeLabelCreate,
25	    ShoppingListOut,
26	    ShoppingListSave,
27	)
28	from mealie.schema.recipe.recipe_ingredient import (
29	    IngredientFoodOut,
30	    IngredientUnitCreate,
31	    IngredientUnitOut,
32	    RecipeIngredient,
33	)
34	from mealie.schema.response.pagination import OrderDirection, PaginationQuery
35	from mealie.services.parser_services._base import DataMatcher
36	from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit
37	
38	
39	class ShoppingListService:
40	    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80
41	
42	    def __init__(self, repos: AllRepositories):
43	        self.repos = repos
44	        self.shopping_lists = repos.group_shopping_lists
45	        self.list_items = repos.group_shopping_list_item
46	        self.list_item_refs = repos.group_shopping_list_item_references
47	        self.list_refs = repos.group_shopping_list_recipe_refs
48	        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)
49	
50	    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
51	        """The item's unit, looked up by id when only the id is set."""
52	        if item.unit:
53	            return item.unit
54	        return self.data_matcher.units_by_id.get(item.unit_id) if item.unit_id else None
55	
56	    def can_merge(self, item1: ShoppingListItemBase, item2: ShoppingListItemBase) -> bool:
57	        """Check to see if this item can be merged with another item"""
58	
59	        if any(
60	            [
61	            
... [31150 more characters]
````
</details>

**15. Bash** 
````
sed -n 540,750p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 1427,1545p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 1709,1900p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 18201 chars</summary>

````
def test_shopping_list_ref_removes_itself(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_list: ShoppingListOut,
    recipe_ingredient_only: RecipeOut,
):
    # add a recipe to a list, then check off all recipe items and make sure the recipe ref is deleted
    recipe = recipe_ingredient_only
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify([ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id).model_dump()]),
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
    shopping_list_json = utils.assert_deserialize(response, 200)
    assert len(shopping_list_json["listItems"]) == len(recipe.recipe_ingredient)
    assert len(shopping_list_json["recipeReferences"]) == 1

    for item in shopping_list_json["listItems"]:
        item["checked"] = True

    response = api_client.put(
        api_routes.households_shopping_items,
        json=shopping_list_json["listItems"],
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
    shopping_list_json = utils.assert_deserialize(response, 200)
    assert len(shopping_list_json["recipeReferences"]) == 0


def test_shopping_list_recipe_refs_restored_when_unchecked(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_list: ShoppingListOut,
    recipe_ingredient_only: RecipeOut,
):
    # add a recipe to a list twice and check off all of its items
    recipe = recipe_ingredient_only
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify(
            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=2).model_dump()]
        ),
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
    shopping_list_json = utils.assert_deserialize(response, 200)
    for item in shopping_list_json["listItems"]:
        item["checked"] = True

    response = api_client.put(
        api_routes.
... [15701 more characters]
````
</details>

**16. Bash** 
````
cd spec && grep -rniE "remov|lower|decrement|takes? .*off|take.*share|minus" product technical | grep -i -E "recipe|share|minus" 
````
<details><summary>result, 17111 chars</summary>

````
product/general.md:413:A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name.
product/accounts/administration/scheduled-tasks.md:66:When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
product/accounts/administration/backups-and-maintenance.md:101:On request an administrator removes recipe images that are not .webp, recipe folders whose name is not a UUID, or the content of the temp folder.
product/accounts/administration/backups-and-maintenance.md:200:It looks only at files directly in each recipe's images folder and deletes those not ending in lower-case .webp.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:147:Deleting a cookbook removes only the cookbook, not its recipes, returns it and announces the deletion with its name.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:217:#### An abandoned new cookbook is removed
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:59:Deleting a category, tag or tool takes it off every recipe; the recipes stay.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:100:### Writing and removing organizers
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:134:Spaces around the name of a category or tag are removed when it is saved.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:294:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:320:Cancelling a new cookbook is the exception and removes it without asking.
product/cooking/recipes/cookbooks-organizers/query-filters.md:85:AND, OR and the word operators such as IN, LIKE or IS NOT are recognised in lower case as well as upper case.
product/cooking/recipes/cookbooks-organizers/query-filters.md:104:Double quotes around a value are removed before comparing; single quotes are part of the value, so name = 'apple' does not find Apple.
product/cooking/recipes/importing/migrations-bulk-and-zip.md:102:A reference to another recipe is kept when that recipe exists in the importer's group and is removed otherwise.
product/cooking/recipes/importing/migrations-bulk-and-zip.md:200:The page starts with one empty row; rows can be added and removed.
product/cooking/recipes/
... [14611 more characters]
````
</details>

I'm mapping what the removal call touches in the service, schema, tests and spec before editing. The removal logic looks self-contained, and the rest of the spec pages that mention it are next.


**17. Bash** 
````
cat product/cooking/shopping-lists/web-app-pages.md | sed -n 190,240p; sed -n 385,410p product/cooking/shopping-lists/web-app-pages.md; cat product/general.md | sed -n '/## Constraints/,$p' | head -5; grep -n "^##" product/general.md | head -60; sed -n 370,420p product/general.md
````
<details><summary>result, 8026 chars</summary>

````
Closing without saving discards the changes.

Verified by: end-to-end test

#### Manage Labels leaves the list

Manage Labels in the list's menu opens the group's label management page.

Verified by: end-to-end test

#### Linked recipes under the list

If recipes are linked, the page shows their number and a card for each with the times it was added, a minus button that removes it once and a plus button that adds it once more.
A click is ignored while an earlier one is still being processed.

Verified by: end-to-end test

#### Seeing which recipes an item is for

An unchecked item that records recipes linked to the list has a fork-and-knife button that shows or hides those recipes under it.

Verified by: end-to-end test

#### Keeping the screen awake

A switch at the bottom of the list page keeps the screen from sleeping while the page is open.
It is shown only where the browser supports this, and the choice is remembered.

Verified by: end-to-end test

### Adding and editing items in the web app

The list page has a quick-add field for new items and an in-place editor for existing ones.

Verified by: end-to-end test

#### Typed text becomes a food only on an exact match

Text that is not picked from the suggestions is linked to a food only if it equals its name, plural name or an alias; otherwise it is kept as the item's note, joined with a comma to any note entered in the options.

Why: Free text must never be silently turned into a different food.

Verified by: integration test

#### The editor works on its own copy

The form edits a copy of the item, so a reload of the list does not interrupt typing.
Cancel leaves the row unchanged, but the typed values are still in the form when the same row is opened again.

Why: A refresh must not interrupt the person who is editing.

If the list on the server was updated more than 5 minutes after this browser's queue was last in step, the queued changes are discarded without a message.

Why: A queue that far behind cannot be applied reliably.

Verified by: end-to-end test

#### The open list refreshes itself

While open, the list is reloaded every 5 seconds.
This pauses after 5 minutes without user activity and while the page is busy, such as during a drag or with Reorder Labels open.

Verified by: end-to-end test

#### Offline banner and limits

Offline, a banner says items can still be added, changed and removed and will sync once back online.
The linked recipes and their plus and minus buttons are disabled.

Ver
... [5526 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie && grep -rn "list_refs\|recipe_refs\.\|group_shopping_list_recipe_refs\|recipe_decrement\|RemoveRecipe" mealie tests --include=*.py | grep -v "^tests/utils"; ls dev/code-generation; ls docs/docs 2>/dev/null | head; grep -rln "recipe/{recipe_id}/delete\|/delete'" docs dev frontend/app/lib 2>/dev/null | head; grep -rn "remove_recipe_ingredients_from_list\|RemoveRecipe" docs | head -3 | cut -c1-200
````
<details><summary>result, 4745 chars</summary>

````
mealie/schema/household/__init__.py:40:    ShoppingListRemoveRecipeParams,
mealie/schema/household/__init__.py:109:    "ShoppingListRemoveRecipeParams",
mealie/schema/household/group_shopping_list.py:269:class ShoppingListRemoveRecipeParams(MealieModel):
mealie/schema/household/group_shopping_list.py:270:    recipe_decrement_quantity: float = 1
mealie/services/household_services/shopping_lists.py:47:        self.list_refs = repos.group_shopping_list_recipe_refs
mealie/services/household_services/shopping_lists.py:174:        list_refs_to_delete: set[UUID4] = set()
mealie/services/household_services/shopping_lists.py:177:                list_refs_to_delete.add(list_ref.id)
mealie/services/household_services/shopping_lists.py:179:        if list_refs_to_delete:
mealie/services/household_services/shopping_lists.py:180:            self.list_refs.delete_many(list_refs_to_delete)
mealie/services/household_services/shopping_lists.py:216:        list_refs_by_recipe_id = {list_ref.recipe_id: list_ref for list_ref in shopping_list.recipe_references}
mealie/services/household_services/shopping_lists.py:218:            set(recipe_scales) - set(list_refs_by_recipe_id),
mealie/services/household_services/shopping_lists.py:219:            all_item_recipe_ids | set(list_refs_by_recipe_id),
mealie/services/household_services/shopping_lists.py:222:        new_list_refs: list[dict] = []
mealie/services/household_services/shopping_lists.py:224:            list_ref = list_refs_by_recipe_id.get(recipe_id)
mealie/services/household_services/shopping_lists.py:227:                    new_list_refs.append(
mealie/services/household_services/shopping_lists.py:233:                self.list_refs.update(list_ref.id, list_ref)
mealie/services/household_services/shopping_lists.py:235:        if new_list_refs:
mealie/services/household_services/shopping_lists.py:236:            self.list_refs.create_many(new_list_refs)
mealie/services/household_services/shopping_lists.py:602:        list_refs: list[dict] = list_data["recipe_references"]
mealie/services/household_services/shopping_lists.py:604:            existing_ref = next((ref for ref in list_refs if ref["recipe_id"] == recipe.recipe_id), None)
mealie/services/household_services/shopping_lists.py:608:                list_refs.append({"recipe_id": recipe.recipe_id, "recipe_quantity": recipe.recipe_increment_quantity})
mealie/services/household_services/shopping_lists.py:614:        self, list_id: UUID4, recipe_id: UUID4, recipe_decrement
... [2245 more characters]
````
</details>

**19. Bash** 
````
git ls-files dev/code-generation/openapi.json; git status --short; git log -3 --stat --format='--- %h %s%n%b'; grep -rn "ShoppingListRemoveRecipeParams\|removeRecipe\|RemoveRecipe" frontend/app --include=*.ts --include=*.vue | head -20
````
<details><summary>result, 6023 chars</summary>

````
--- 2e26954 feat!: refuse to delete a user who still owns recipes
Deleting a user no longer passes their recipes to another user, because
people were surprised by recipes that were suddenly theirs.
DELETE /api/admin/users/{id} now answers 409 with the number of recipes
that have to be handed over or deleted first, and deletes nothing. The
count covers all groups, including one the user has since left.


 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  32 +-----
 mealie/routes/admin/admin_management_users.py      |   6 +
 .../managing-users-and-households.md               |  13 ++-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 .../admin_tests/test_admin_group_actions.py        |   7 +-
 .../admin_tests/test_admin_user_actions.py         | 125 ++++++++++-----------
 7 files changed, 86 insertions(+), 106 deletions(-)
--- 5d8f8a5 feat!: remove the copy mode from the meal plan copy
A meal plan copy now always adds the copies after the entries on the
target days.

BREAKING CHANGE: POST /api/households/mealplans/copy no longer has
`mode`, and the response no longer has `skippedDays`. The server ignores
a `mode` that a client sends. A client that sends `replace` or `skip`
now gets appended copies. The web app changes in a separate commit.


 mealie/repos/repository_meals.py                   |  26 +---
 mealie/routes/households/controller_mealplan.py    |   4 +-
 mealie/schema/meal_plan/__init__.py                |   2 -
 mealie/schema/meal_plan/new_meal.py                |  10 --
 .../cooking/meal-plan/entries-and-copies.md        |  36 +----
 .../test_group_mealplan_copy.py                    | 146 ++++++---------------
 6 files changed, 53 insertions(+), 171 deletions(-)
--- 1cffcd1 feat!: remove recipe creation from an export zip
BREAKING CHANGE: The server removes POST /api/recipes/create/zip.
To copy a recipe, paste its JSON export. A pasted export has no image
and no assets.

The web app page for the zip upload stays until a separate change
removes it. Until then, each upload from that page fails.

The tests for ownership, matching and contents now paste the export.


 mealie/routes/recipe/recipe_crud_routes.py         |  24 ---
 mealie/services/recipe/recipe_service.py           |  50 +----
 .../food
... [3523 more characters]
````
</details>

**20. Bash** 
````
cat frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts; cat frontend/app/lib/api/user/group-shopping-lists.ts | sed -n 1,40p; grep -n "post\b\|async post\|safe" -A8 frontend/app/lib/api/base/base-clients.ts | head -10; grep -rn "interceptors.response" -A20 frontend/app/plugins | head -40
cat > /tmp/edit.py <<'EOF'
import re, pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))
def cut(path, start, end):
    p = pathlib.Path(path); s = p.read_text()
    a = s.index(start); b = s.index(end, a) if end else len(s)
    p.write_text(s[:a] + s[b:])

svc = "mealie/services/household_services/shopping_lists.py"
cut(svc, "    def remove_recipe_ingredients_from_list(", "    def create_one_list(")
sub(svc, "    ShoppingListItemRecipeRefOut,\n", "")
ctl = "mealie/routes/households/controller_shopping_lists.py"
s = pathlib.Path(ctl).read_text()
s = s[:s.index('\n    @router.post("/{item_id}/recipe/{recipe_id}/delete"')]
pathlib.Path(ctl).write_text(s)
sub(ctl, "    ShoppingListRemoveRecipeParams,\n", "")
sch = "mealie/schema/household/group_shopping_list.py"
sub(sch, "\n\nclass ShoppingListRemoveRecipeParams(MealieModel):\n    recipe_decrement_quantity: float = 1\n", "")
init = "mealie/schema/household/__init__.py"
sub(init, "    ShoppingListRemoveRecipeParams,\n", "")
sub(init, '    "ShoppingListRemoveRecipeParams",\n', "")
r = "tests/utils/api_routes/__init__.py"
s = pathlib.Path(r).read_text()
a = s.index('def households_shopping_lists_item_id_recipe_recipe_id_delete(')
b = s.find('\ndef ', a + 10)
s = s[:a].rstrip("\n") + "\n\n\n" + s[b:].lstrip("\n")
pathlib.Path(r).write_text(s)

t = "tests/integration_tests/user_household_tests/test_group_shopping_lists.py"
# checked items: lower the recipe by adding it -1 times, which stays possible
sub(t, "def test_shopping_list_remove_recipe_ignores_checked_items(", "def test_shopping_list_lowering_recipe_ignores_checked_items(")
sub(t, """    # remove one instance of the recipe; only the unchecked items should change
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
        headers=unique_user.token,
    )
""", """    # add the recipe -1 times; only the unchecked items should change
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify(
            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=-1).model_dump()]
        ),
        headers=unique_user.token,
    )
""")
# merged across units: the recipe quantities follow the unit of the merged item
sub(t, "def test_shopping_list_remove_recipe_merged_across_units(", "def test_shopping_list_add_recipes_merged_across_units(")
sub(t, '@pytest.mark.parametrize("removed", [0, 1])\n', "")
sub(t, "    add_
... [3144 more characters]
````
<details><summary>result, 8700 chars</summary>

````
import type { ShoppingListOut } from "~/lib/api/types/household";
import { useUserApi } from "~/composables/api";

/**
 * Composable for managing shopping list recipe references
 */
export function useShoppingListRecipes(
  shoppingList: Ref<ShoppingListOut | null>,
  loadingCounter: Ref<number>,
  recipeReferenceLoading: Ref<boolean>,
  refresh: () => void,
) {
  const userApi = useUserApi();

  async function addRecipeReferenceToList(recipeId: string) {
    if (!shoppingList.value || recipeReferenceLoading.value) {
      return;
    }

    loadingCounter.value += 1;
    recipeReferenceLoading.value = true;
    const { data } = await userApi.shopping.lists.addRecipes(shoppingList.value.id, [{ recipeId }]);
    recipeReferenceLoading.value = false;
    loadingCounter.value -= 1;

    if (data) {
      refresh();
    }
  }

  async function removeRecipeReferenceToList(recipeId: string) {
    if (!shoppingList.value || recipeReferenceLoading.value) {
      return;
    }

    loadingCounter.value += 1;
    recipeReferenceLoading.value = true;
    const { data } = await userApi.shopping.lists.removeRecipe(shoppingList.value.id, recipeId);
    recipeReferenceLoading.value = false;
    loadingCounter.value -= 1;

    if (data) {
      refresh();
    }
  }

  return {
    addRecipeReferenceToList,
    removeRecipeReferenceToList,
  };
}
import { BaseCRUDAPI } from "../base/base-clients";
import type { ApiRequestInstance } from "~/lib/api/types/non-generated";
import type {
  ShoppingListAddRecipeParamsBulk,
  ShoppingListCreate,
  ShoppingListItemCreate,
  ShoppingListItemOut,
  ShoppingListItemUpdateBulk,
  ShoppingListMultiPurposeLabelUpdate,
  ShoppingListOut,
  ShoppingListUpdate,
} from "~/lib/api/types/household";

const prefix = "/api";

const routes = {
  shoppingLists: `${prefix}/households/shopping/lists`,
  shoppingListsId: (id: string) => `${prefix}/households/shopping/lists/${id}`,
  shoppingListIdAddRecipe: (id: string) => `${prefix}/households/shopping/lists/${id}/recipe`,
  shoppingListIdRemoveRecipe: (id: string, recipeId: string) => `${prefix}/households/shopping/lists/${id}/recipe/${recipeId}/delete`,
  shoppingListIdUpdateLabelSettings: (id: string) => `${prefix}/households/shopping/lists/${id}/label-settings`,

  shoppingListItems: `${prefix}/households/shopping/items`,
  shoppingListItemsCreateBulk: `${prefix}/households/shopping/items/create-bulk`,
  shoppingListItemsId: (id: string) => `${prefix}/households/shopping/items/${id}`,
};

expor
... [6200 more characters]
````
</details>

Those file changes are from my own edit script. The test summary got cut off behind the log lines, so I'm rerunning to read it, along with the spec check.


**21. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_list*.py $(grep -rlE "households_shopping|ShoppingList" tests --include=test_*.py | grep -v test_group_shopping_list) tests/integration_tests/*permission* 2>/dev/null > /tmp/pt.log; echo rc=$?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/pt.log | tail -15; grep -rl "route.*permission\|PERMISSION" tests --include=test_*.py | head; sed -n 125,150p frontend/app/plugins/axios.ts; sed -n 150,200p frontend/app/plugins/axios.ts
````