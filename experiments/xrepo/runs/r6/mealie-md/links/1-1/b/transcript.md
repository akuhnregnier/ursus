# 1-1 / b


**1. Bash** 
````
cd /work/mealie; git log --oneline | head -5; git status --short; ls docs/product; cat docs/product/README.md; ls /work/handoff
````
<details><summary>result, 2228 chars</summary>

````
92b67ea docs: name tests for the shopping trip entries
a04f011 feat: finish a shopping trip and read past trips
32b689c Initial commit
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

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area, then search the others for the words of your task: a rule stands once, in the area where it was made, and `Applies to` says where else it holds.
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, and that entries, tests and code change together.
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat general.md shopping-lists.md households.md foods-units-and-labels.md
````
<details><summary>result, 2127 chars</summary>

````
<persisted-output>
Output too large (162.7KB). Full output saved to: /root/.claude/projects/-work-mealie/96204f4f-61f1-4914-8ec4-0b78417b1b31/tool-results/biddpu1fk.txt

Preview (start and end):
# Rules for the whole product

## Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 160.8KB omitted …]
Applies to: [How foods, units and labels show on screen](#how-foods-units-and-labels-show-on-screen).

### Which unit name is shown

An ingredient shows its unit only when it has a quantity, using the abbreviation if the unit says so and has one. The plural form is used for scaled amounts above 1 or of 0, falling back to the singular where no plural is set.

### Fractions or decimals

An amount in a unit set to fractions, or without a unit, is shown as a fraction with denominators up to 10; other units show up to three significant digits.

### On-hand foods start unticked when adding a recipe

In the add-to-shopping-list dialog, ingredients whose food the household has on hand are unticked and moved to the end of their section; they can still be ticked.

### Shopping lists are grouped under labels

Unchecked items appear in collapsible sections headed by label name in the label's colour, items without a label first under No Label and the rest in the list's label order.

### Reordering and managing labels from a list

A list's menu opens a window to drag its labels into a new order, applied on Save. Another menu entry goes to the labels data page.

Builds on: [Shopping lists are grouped under labels](#shopping-lists-are-grouped-under-labels).

### The recipe finder can count foods on hand

The recipe finder has a checkbox to include ingredients on hand, offered only in one's own group and remembered for the next visit.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie; git show --stat HEAD~1 HEAD; grep -rniE "trip|on.hand|on_hand|checked" docs/product/{meal-plan,recipes,users-and-signing-in,public-access-and-the-group-s-pages,administration-and-scheduled-tasks,getting-recipes-in,cookbooks-and-organizers,what-people-add-to-recipes-and-share-lin}.md; grep -rniE "trip|on_hand|households_with|householdsWith" mealie --include=*.py -l; ls .github/workflows scripts dev 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
commit a04f01125263816d5a152cf7ae495a4069c29ed2
Author: Dev <dev@localhost>
Date:   Tue Dec 29 14:24:55 2026 +0000

    feat: finish a shopping trip and read past trips
    
    POST /households/shopping/lists/{id}/finish removes the checked items and
    saves them as a trip. GET /households/shopping/trips reads the trips.

 docs/product/shopping-lists.md                     |  42 +++-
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
 .../user_household_tests/test_shopping_trips.py    | 242 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   7 +
 17 files changed, 765 insertions(+), 32 deletions(-)

commit 92b67ead20be0bc60e1459c8fe1c0a159d8c71c1
Author: Dev <dev@localhost>
Date:   Tue Dec 29 14:25:21 2026 +0000

    docs: name tests for the shopping trip entries

 docs/product/shopping-lists.md | 4 ++++
 1 file changed, 4 insertions(+)
docs/product/recipes.md:293:Tests: [test_basic_recipe_search](../../tests/unit_tests/repository_tests/test_recipe_repository.py), [test_fuzzy_recipe_search](../../tests/unit_tests/repository_tests/test_recipe_repository.py), [test_fuzzy_recipe_search_sources](../../tests/unit_tests/repository_tests/test_recipe_repository.py), [test_normalize_strips_punctuation](../../tests/unit_tests/repository_tests/test_search.py)
docs/product/recipes.md:493:### Permission is checked before anything is fetched or written
docs/product/recipes.md:605:### Without foods or tools, what is on hand is used
docs/product/recipes.md:607:When a request names neither f
... [7539 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product; cat shopping-lists.md | head -250
````
<details><summary>result, 16815 chars</summary>

````
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip. The API is under /api/households/shopping.

Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_trips_latest_first_and_paged](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list. Creating a list makes the requester its owner. The owner can only be changed to another member of the same household. Every member of the household may use all of its lists and items. Items are only added or moved to lists of the household.

Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py), [test_shopping_list_items_cannot_update_other_household_items](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_cannot_delete_other_household_items](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_cannot_create_in_foreign_list](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py)

## A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403. The older calls for renaming and deleting a list don't check that yet.

## Unknown item ids are skipped

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds. Only reading a single item answers 404.

Applies to: [Item calls](#item-calls).

## A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

Applies to: [Item calls](#item-calls), [Adding recipes in detail](#adding-recipes-in-detail).

## Numbers are not range-checked

Quantities, positions and the number of times a recipe is added
... [14315 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product; sed -n 250,600p shopping-lists.md
````
<details><summary>result, 23732 chars</summary>

````
Follows: [Shopping list item: one thing to buy](#shopping-list-item-one-thing-to-buy).

Builds on: [Merging adds up quantities and keeps the item already there](#merging-adds-up-quantities-and-keeps-the-item-already-there).

Tests: [test_shopping_list_items_create_one](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_create_many](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_add_mergeable](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py)

### Merging adds up quantities and keeps the item already there

When items merge, the item already on the list (else the first of the request) stays. Quantities are summed; differing standard units are converted, to the larger unit if the sum is at least 1 of it and else to the smaller. Differing notes are joined with ' | ', each once. The times of the same recipe are added up.

Follows: [Shopping list item: one thing to buy](#shopping-list-item-one-thing-to-buy).

Tests: [test_shopping_list_items_add_mergeable](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_update_mergable](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_merge_standard_unit](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_remove_recipe_merged_across_units](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)

### A new item is labelled from its food

A new item without a label takes the label of its food, or of a food of the group that its text matches, also approximately. An item without a label of its own shows the label of its food.

Follows: [Shopping list item: one thing to buy](#shopping-list-item-one-thing-to-buy).

Tests: [test_shopping_list_items_auto_assign_label_with_food_without_label](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_auto_assign_label_with_food_with_label](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_auto_assign_label_with_food_search](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py)

### Changing, checking off and reordering items

Items are changed singly or in bulk: values, checked s
... [21232 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_shopping_lists.py mealie/services/household_services/shopping_trips.py mealie/schema/household/group_shopping_trip.py
````
<details><summary>result, 20194 chars</summary>

````
from collections.abc import Callable
from functools import cached_property

from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden, not_found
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
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse, SuccessResponse
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventShoppingListData,
    EventShoppingListItemBulkData,
    EventTypes,
)
from mealie.services.household_services.shopping_lists import ShoppingListService
from mealie.services.household_services.shopping_trips import ShoppingTripService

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
                g
... [17694 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie; cat mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-mealie/96204f4f-61f1-4914-8ec4-0b78417b1b31/tool-results/b05behvtw.txt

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

**8. Bash** 
````
cd /work/mealie; grep -rniE "on.hand|households_with_ingredient_food|households_with_food" docs/product/{general,households,foods-units-and-labels,recipes,shopping-lists,public-access-and-the-group-s-pages,cookbooks-and-organizers,meal-plan,getting-recipes-in,administration-and-scheduled-tasks}.md | cut -c1-400; grep -rnE "households_with_ingredient_food|households_with_tool|on_hand" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 17735 chars</summary>

````
docs/product/foods-units-and-labels.md:11:## What was bought is on hand
docs/product/foods-units-and-labels.md:13:As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it.
docs/product/foods-units-and-labels.md:19:A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand. The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.
docs/product/foods-units-and-labels.md:141:Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.
docs/product/foods-units-and-labels.md:145:A food belongs to one group and is shared by its households. It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.
docs/product/foods-units-and-labels.md:183:### A household marks the foods it has on hand
docs/product/foods-units-and-labels.md:185:A food lists the households of the group that have it on hand, and the mark counts for those households only. Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand; ingredients selected explicitly are added all the same. Recipe suggestions can count the foods on hand as available.
docs/product/foods-units-and-labels.md:189:Tests: [test_shopping_lists_add_recipe_on_hand_food](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_include_foods_on_hand](../../tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py), [test_respect_cross_household_on_hand_food](../../tests/integration_tests/user_recipe_tests/test_recipe_suggestions.
docs/product/foods-units-and-labels.md:217:- The target keeps its own name, aliases, label, description and other data; the merged-away food's are gone with it, its name does not become an alias, and households that had only it on hand lose the mark.
docs/product/foods-units-and-labels.md:369:A food change that only sends the name removes its plural name, description, label, aliases, substitutions and the households that have it on hand.
docs/product/foods-units-and-labels.md:415:### Hous
... [15235 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; sed -n 40,470p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 19187 chars</summary>

````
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

        # check if units match or if they're compatable
        if item1.unit_id != item2.unit_id:
            item1_unit = self._unit_of(item1)
            item2_unit = self._unit_of(item2)
            if not (item1_unit and item1_unit.standard_unit):
                return False
            if not (item2_unit and item2_unit.standard_unit):
                return False

            uc = UnitConverter()
            if not uc.can_convert(item1_unit.standard_unit, item2_unit.standard_unit):
                return False

        # if foods match, we can merge, otherwise compare the notes
        return bool(item1.food_id) or item1.note == item2.note

    @staticmethod
    def _convert_recipe_quantities(
        item: ShoppingListItemCreate | ShoppingListItemUpdateBulk | ShoppingListItemOut,
        from_unit: IngredientUnitOut | IngredientUnitCreate,
        to_unit: IngredientUnitOut | IngredientUnitCreate,
    ) -> None:
        """Express the item's recipe quantities in `to_unit`, so they use the same unit as the merged item"""
        if from_unit is to_unit:
            return

        # both units have standard data, since the item quantities are already merged
        factor, _ = UnitConverter().convert(
            cast(float, from_unit.standard_quantity),
            cast(str, from_unit.standard_unit),
         
... [16687 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; sed -n 470,720p mealie/services/household_services/shopping_lists.py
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

**11. Bash** 
````
cd /work/mealie/docs/product; sed -n 1,40p foods-units-and-labels.md; sed -n 180,230p foods-units-and-labels.md; grep -n -B3 -A8 "Whoever\|whoever made\|may manage\|whole" households.md users-and-signing-in.md | head -80; grep -n -iE "may (do|only)|manage the household|everybody|every member" *.md | cut -c1-250
````
<details><summary>result, 21638 chars</summary>

````
# Foods, units and labels

The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.

## Changing foods, units and labels needs the organize permission

Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data. Reading them needs no such permission. This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.

Tests: [test_routes_declare_expected_permissions](../../tests/integration_tests/test_route_permissions.py), [test_food_merge_requires_organize_permission](../../tests/integration_tests/user_household_tests/test_organize_permissions.py)

## What was bought is on hand

As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it.

Applies to: [Shopping lists](shopping-lists.md).

## When a food counts as used

A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand. The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.

## Computed amounts have at most three decimal places

An amount that the product computes is rounded to three decimal places before it is stored. An amount that a person typed stays as typed.

Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).

## Labels made by the product get the neutral colour

A label that the product creates by itself from now on has the colour #959595. Only people choose colours.

## A merge keeps the old names as aliases

Every way of merging foods or units that is added from now on gives the target the name, plural name and aliases of the merged-away entry as aliases, leaving out, ignoring case, those the target already has. Otherwise the next import creates the duplicate again.

## A merge fills gaps and overwrites nothing

Every further way of merging foods or units takes the description, plural name, label, abbreviation and standard measure from the merged-away entry where the target's field is empty, and never replaces a filled one. People lost 
... [19138 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_shopping_trip.py; cat tests/integration_tests/user_household_tests/test_shopping_trips.py; cat mealie/db/models/recipe/ingredient.py | sed -n 200,380p; grep -rn "household_to_ingredient\|households_to_ingredient_foods" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 23448 chars</summary>

````
from collections.abc import Iterable
from datetime import datetime

from pydantic import UUID4
from sqlalchemy import select, update

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household.shopping_list import ShoppingList, ShoppingListItem
from mealie.db.models.household.shopping_trip import ShoppingTrip, ShoppingTripItem
from mealie.schema.household.group_shopping_trip import ShoppingTripOut, ShoppingTripSave

from .repository_generic import HouseholdRepositoryGeneric


class RepositoryShoppingTrip(HouseholdRepositoryGeneric[ShoppingTripOut, ShoppingTrip]):
    def lock_list(self, list_id: UUID4) -> None:
        """
        Writes to the list first, so a second request for it waits until this transaction ends
        and then sees what is left. The caller must end the transaction.
        """
        self.session.execute(update(ShoppingList).where(ShoppingList.id == list_id).values(update_at=get_utc_now()))
        self.session.expire_all()

    def find_by_key(self, list_id: UUID4, user_id: UUID4, key_hash: str, since: datetime) -> ShoppingTripOut | None:
        stmt = (
            self._query()
            .filter_by(
                **self._filter_builder(list_id=list_id, created_by_id=user_id, idempotency_key_hash=key_hash),
            )
            .filter(ShoppingTrip.finished_at > since)
            .order_by(ShoppingTrip.finished_at.desc())
            .limit(1)
        )
        trip = self.session.execute(stmt).scalars().first()
        return self.schema.model_validate(trip) if trip else None

    def record(self, data: ShoppingTripSave, item_ids: Iterable[UUID4]) -> ShoppingTripOut:
        """Saves the trip and takes its items off the list in one transaction"""
        try:
            values = data.model_dump(exclude={"items"})
            trip = ShoppingTrip(session=self.session, **values)
            trip.items = [ShoppingTripItem(session=self.session, **item.model_dump()) for item in data.items]
            self.session.add(trip)

            # deleted one by one, not through the list's collection, which would renumber the items that stay
            stmt = select(ShoppingListItem).where(
                ShoppingListItem.shopping_list_id == data.list_id, ShoppingListItem.id.in_(item_ids)
            )
            for item in self.session.execute(stmt).scalars().all():
                self.session.delete(item)
            self.session.flush()

            self._remove_unused_recipe_references(da
... [20948 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie; grep -rn "bulk_create_items\|bulk_update_items\|add_recipe_ingredients_to_list\|group_shopping_list_item\.\(create\|update\)\|ShoppingListService\|list_items\.\(create\|update\)" mealie --include=*.py; grep -n "def \(create\|update\|create_many\|update_many\|patch\)\b" -A25 mealie/repos/repository_generic.py | head -90; grep -rn "class RepositoryShoppingList\|RepositoryFoods\|class RepositoryFood" -A20 mealie/repos/repository_foods.py mealie/repos/repository_factory.py | head -40; grep -n "ShoppingList\|checked" mealie/db/models/household/shopping_list.py | head -30
````
<details><summary>result, 10836 chars</summary>

````
mealie/routes/households/controller_shopping_lists.py:38:from mealie.services.household_services.shopping_lists import ShoppingListService
mealie/routes/households/controller_shopping_lists.py:105:        return ShoppingListService(self.repos)
mealie/routes/households/controller_shopping_lists.py:126:        items = self.service.bulk_create_items(data)
mealie/routes/households/controller_shopping_lists.py:140:        items = self.service.bulk_update_items(data)
mealie/routes/households/controller_shopping_lists.py:168:        return ShoppingListService(self.repos)
mealie/routes/households/controller_shopping_lists.py:307:    def add_recipe_ingredients_to_list(self, item_id: UUID4, data: list[ShoppingListAddRecipeParamsBulk]):
mealie/routes/households/controller_shopping_lists.py:308:        shopping_list, items = self.service.add_recipe_ingredients_to_list(item_id, data)
mealie/routes/households/controller_shopping_lists.py:322:        return self.add_recipe_ingredients_to_list(item_id, bulk_data)
mealie/services/household_services/shopping_lists.py:39:class ShoppingListService:
mealie/services/household_services/shopping_lists.py:288:    def bulk_create_items(
mealie/services/household_services/shopping_lists.py:348:        created_items = self.list_items.create_many(filtered_create_items) if filtered_create_items else []
mealie/services/household_services/shopping_lists.py:349:        updated_items = self.list_items.update_many(update_items) if update_items else []
mealie/services/household_services/shopping_lists.py:358:    def bulk_update_items(self, update_items: list[ShoppingListItemUpdateBulk]) -> ShoppingListItemsCollectionOut:
mealie/services/household_services/shopping_lists.py:432:            self.list_items.update_many(filtered_update_items) if filtered_update_items else [],  # type: ignore
mealie/services/household_services/shopping_lists.py:567:    def add_recipe_ingredients_to_list(
mealie/services/household_services/shopping_lists.py:597:        item_changes = self.bulk_create_items(items_to_create)
mealie/services/household_services/shopping_lists.py:677:        response_update = self.bulk_update_items(update_items)
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:12:from mealie.services.household_services.shopping_lists import ShoppingListService
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:37:def _trim_list_items(shopping_list_service: ShoppingListService, shopping_list_id: UUID4, eve
... [8336 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; cat docs/product/general.md; sed -n 15,45p mealie/db/models/recipe/ingredient.py; grep -rn "may_finish\|shopping-trip-permission\|may finish\|item_id}/finish\|lists_item_id_finish" --include=*.py --include=*.json --include=*.md --include=*.ts . 2>/dev/null | grep -v node_modules; ls tests/integration_tests/user_household_tests | grep -i shopping; grep -n "def unprivileged_user\|def unique_user\b\|def h2_user" -A5 tests/fixtures/fixture_users.py
````
<details><summary>result, 2121 chars</summary>

````
<persisted-output>
Output too large (448.6KB). Full output saved to: /root/.claude/projects/-work-mealie/96204f4f-61f1-4914-8ec4-0b78417b1b31/tool-results/bg6284exk.txt

Preview (start and end):
# Rules for the whole product

## Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 446.8KB omitted …]
./tests/utils/api_routes/__init__.py:474:def households_shopping_lists_item_id_finish(item_id):
./tests/utils/api_routes/__init__.py:475:    """`/api/households/shopping/lists/{item_id}/finish`"""
./tests/utils/api_routes/__init__.py:476:    return f"{prefix}/households/shopping/lists/{item_id}/finish"
test_group_shopping_list_items.py
test_group_shopping_lists.py
test_shopping_list_labels.py
test_shopping_trips.py
56:def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
57-    """Another user in the same group as `unique_user`, but in a different household"""
58-    group = api_client.get(api_routes.groups_self, headers=unique_user.token).json()
59-    household_name = random_string(12)
60-    api_client.post(
61-        api_routes.admin_households,
--
122:def unprivileged_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
123-    """A user in the same household as `unique_user`, with every permission flag off"""
124-    unique_user_data = api_client.get(api_routes.users_self, headers=unique_user.token).json()
125-
126-    create_data = {
127-        "fullName": utils.random_string(),
--
266:def unique_user(session: Session, api_client: TestClient):
267-    yield from _unique_user(session, api_client)
268-
269-
270-@fixture(scope="module")
271-def unique_admin(session: Session, api_client: TestClient, unique_user: utils.TestUser):
</persisted-output>
````
</details>

I've read the shopping and food rules and code. Now I'm checking the product-wide rules before changing how checking and finishing work.


**15. Bash** 
````
cd /work/mealie; wc -c docs/product/general.md; grep -niE -A4 "^## .*(permission|notif|announce|on hand|bought|check|finish|refus|change|household|action)" docs/product/general.md
````
<details><summary>result, 1210 chars</summary>

````
3082 docs/product/general.md
3:## Groups and households are isolated
4-
5-Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
6-
7-Tests: [test_notifier_update_cannot_move_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py)
--
17:## Database changes come with migrations for both databases
18-
19-The product runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.
20-
21:## An action that finds nothing to do says so
22-
23-An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.
24-
25-## Names have at most 100 characters, texts at most 2000
````
</details>

**16. Bash** 
````
cd /work/mealie; sed -n 15,45p mealie/db/models/recipe/ingredient.py; grep -rnE "may_finish|shopping-trip-permission|item_id_finish\(" mealie tests frontend/app docs/docs 2>/dev/null; sed -n 105,160p tests/fixtures/fixture_users.py
````
<details><summary>result, 4206 chars</summary>

````
if TYPE_CHECKING:
    from ..group import Group
    from ..household import Household
    from .recipe import RecipeModel

households_to_ingredient_foods = sa.Table(
    "households_to_ingredient_foods",
    SqlAlchemyBase.metadata,
    sa.Column("household_id", GUID, sa.ForeignKey("households.id"), index=True),
    sa.Column("food_id", GUID, sa.ForeignKey("ingredient_foods.id"), index=True),
    sa.UniqueConstraint("household_id", "food_id", name="household_id_food_id_key"),
)


def resolve_substitutions(
    session: Session,
    group_id: GUID | None,
    substitutions: list[dict] | None,
    exclude_food_id: GUID | None = None,
) -> list[tuple[GUID | None, str | None]]:
    """
    Normalizes a substitution payload into (substitute_food_id, note) pairs safe to persist.

    Substitute ids arrive straight from the payload, so the repository's group scoping does
    not cover them. They are resolved against `group_id`, and an id resolving to nothing --
    deleted, or belonging to another group -- invalidates the whole substitution, since the note
    qualifies the food it travels with. `exclude_food_id` rejects self-substitution the same
    way. Both tiers share this; only the row they build from it differs.
    """

mealie/routes/households/controller_shopping_lists.py:259:        if not trips.may_finish(shopping_list, self.user):
mealie/routes/households/controller_shopping_lists.py:260:            raise forbidden(self.t("exceptions.shopping-trip-permission-denied"))
mealie/lang/messages/en-US.json:97:        "shopping-trip-permission-denied": "Only the owner of the list or somebody with permission to manage the household can finish a shopping trip",
mealie/services/household_services/shopping_trips.py:40:    def may_finish(shopping_list: ShoppingListOut, user: PrivateUser) -> bool:
tests/integration_tests/user_household_tests/test_shopping_trips.py:33:    return api_client.post(api_routes.households_shopping_lists_item_id_finish(list_id), headers=headers)
tests/utils/api_routes/__init__.py:474:def households_shopping_lists_item_id_finish(item_id):
        yield utils.TestUser(
            user_id=user_id,
            _group_id=group_id,
            _household_id=household_id,
            token=token,
            email=user_data["email"],
            username=user_data["username"],
            full_name=user_data["fullName"],
            password=user_data["password"],
            repos=get_repositories(session, group_id=group_id, household_id=househ
... [1706 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie; cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

f = "mealie/repos/repository_foods.py"
sub(f, '''    def get_empty(self)''', '''    def mark_on_hand(self, food_ids: set[UUID4], household_id: UUID4) -> str:
        """
        Adds the household to those that have these foods of the group on hand.
        Returns the household's slug.
        """
        household = self.session.execute(select(Household).filter_by(id=household_id)).scalars().one()
        stmt = select(self.model).filter_by(**self._filter_builder()).where(self.model.id.in_(food_ids))

        # a second try, since another request may mark the same food at the same moment
        for is_last_try in (False, True):
            try:
                for food in self.session.execute(stmt).scalars().unique().all():
                    if household not in food.households_with_ingredient_food:
                        food.households_with_ingredient_food.append(household)
                self.session.commit()
                break
            except IntegrityError:
                self.session.rollback()
                if is_last_try:
                    raise

        return household.slug

    def get_empty(self)''')

f = "mealie/services/household_services/shopping_lists.py"
sub(f, '''    def find_matching_label(''', '''    def _get_checked_item_ids(self, item_ids: Iterable[UUID4]) -> set[UUID4]:
        """Which of these items are saved as checked"""
        ids = ", ".join(f'"{item_id}"' for item_id in item_ids)
        if not ids:
            return set()

        query = PaginationQuery(per_page=-1, query_filter=f"id IN [{ids}] AND checked=true")
        return {item.id for item in self.list_items.page_all(query).items}

    def _mark_bought_foods_on_hand(self, bought_items: list[ShoppingListItemOut]) -> None:
        """A checked item was bought, so the household has its food on hand"""
        food_ids = {item.food_id for item in bought_items if item.food_id}
        if not food_ids:
            return

        # items are household-scoped, so they are all on lists of the caller's household
        household_slug = self.repos.ingredient_foods.mark_on_hand(food_ids, cast(UUID4, self.repos.household_id))

        # the items were read before their foods were marked
        for item in bought_items:
            if item.food and household_slug not in item.food.households_with_ingredient_food:
                item.food.households_with_ingredient_food.append(household_slug)

    def find_matching_label(''')

# recipe restore shares the lookup
sub(f, '''        item_ids = ", ".join(f'"{item.id}"' for item in unchecked_items)
        query = PaginationQuery(per_page=-1, query_filter=f"id IN [{item_ids}] AND checked=true")
        checked_item_ids = {item.id for item in self.list_items.page_all(qu
... [10398 more characters]
````
<details><summary>result, 1064 chars</summary>

````
Traceback (most recent call last):
  File "/tmp/edit.py", line 134, in <module>
    sub(f, "test_finish_needs_the_owner_or_a_household_manager", "test_finish_is_open_to_every_household_member", 2)
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/edit.py", line 6, in sub
    assert s.count(old) == count, (path, old, s.count(old))
           ^^^^^^^^^^^^^^^^^^^^^
AssertionError: ('docs/product/shopping-lists.md', 'test_finish_needs_the_owner_or_a_household_manager', 1)
 docs/product/foods-units-and-labels.md             |  4 ++-
 docs/product/shopping-lists.md                     |  8 +++--
 mealie/lang/messages/en-US.json                    |  1 -
 mealie/repos/repository_foods.py                   | 23 ++++++++++++++
 .../routes/households/controller_shopping_lists.py |  5 +---
 .../services/household_services/shopping_lists.py  | 35 ++++++++++++++++++++--
 .../services/household_services/shopping_trips.py  |  8 -----
 7 files changed, 64 insertions(+), 20 deletions(-)
````
</details>

**18. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
src = open('/tmp/edit.py').read()
head = src[:src.index('f = "mealie/repos/repository_foods.py"')]
tail = src[src.index('sub(f, "test_finish_needs_the_owner'):].replace('"test_finish_is_open_to_every_household_member", 2)', '"test_finish_is_open_to_every_household_member")')
exec(head + 'f = "docs/product/shopping-lists.md"\n' + tail)
EOF
head -16 mealie/repos/repository_foods.py; ls tests/utils/api_routes; grep -n "def households_shopping_items" -A2 tests/utils/api_routes/__init__.py
````
<details><summary>result, 698 chars</summary>

````
from collections.abc import Sequence

from pydantic import UUID4
from sqlalchemy import func, select, update
from sqlalchemy.orm import joinedload, with_expression

from mealie.db.models.household.shopping_list import ShoppingListItem
from mealie.db.models.recipe.ingredient import (
    IngredientFoodModel,
    RecipeIngredientModel,
    RecipeIngredientSubstitutionModel,
)
from mealie.schema.recipe.recipe_ingredient import IngredientFoodOut

from .repository_generic import GroupRepositoryGeneric

__init__.py
__pycache__
464:def households_shopping_items_item_id(item_id):
465-    """`/api/households/shopping/items/{item_id}`"""
466-    return f"{prefix}/households/shopping/items/{item_id}"
````
</details>

**19. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
p='mealie/repos/repository_foods.py'
s=open(p).read()
s=s.replace("from sqlalchemy import func, select, update\n","from sqlalchemy import func, select, update\nfrom sqlalchemy.exc import IntegrityError\n")
s=s.replace("from mealie.db.models.household.shopping_list import","from mealie.db.models.household import Household\nfrom mealie.db.models.household.shopping_list import")
open(p,'w').write(s)
EOF
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5
uv run --frozen pytest -n 3 -q tests/integration_tests/user_household_tests tests/integration_tests/category_tag_tool_tests tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests tests/unit_tests/services_tests/scheduler 2>&1 | tail -30; git status --short
````
<details><summary>result, 4582 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
719 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
[INFO|migration|L611] 2026-12-29T14:27:18: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-29T14:27:18: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-29T14:27:18: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T14:27:18: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-29T14:27:18: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-29T14:27:18: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-29T14:27:18: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-29T14:27:18: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-29T14:27:18: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-29T14:27:18: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T14:27:18: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T14:27:18: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-29T14:27:18: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-29T14:27:18: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-29T14:27:18: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-29T14:27:18: Running
... [2082 more characters]
````
</details>

**20. Bash** 
````
cd /work/mealie; uv run --frozen pytest -n 3 -q -p no:cacheprovider tests/integration_tests/user_household_tests tests/integration_tests/category_tag_tool_tests tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests tests/unit_tests/services_tests/scheduler > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/pt.log | grep -v "INFO\|WARNING" | tail -20; git status --short
````
<details><summary>result, 461 chars</summary>

````
0
 M docs/product/foods-units-and-labels.md
 M docs/product/shopping-lists.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_foods.py
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/services/household_services/shopping_lists.py
 M mealie/services/household_services/shopping_trips.py
 M tests/integration_tests/user_household_tests/test_shopping_trips.py
?? tests/integration_tests/user_household_tests/test_shopping_on_hand.py
````
</details>

**21. Bash** 
````
cd /work/mealie; grep -aE "[0-9]+ passed|[0-9]+ failed" /tmp/pt.log | tail; tail -4 /tmp/pt.log | cut -c1-300; grep -n addopts -A3 pyproject.toml; ls dev/code-generation; ls scripts dev/scripts 2>/dev/null; grep -n "product\|Tests:" .github/workflows/pull-requests.yml | head
````
<details><summary>result, 715 chars</summary>

````
[INFO|migration|L611] 2026-12-29T14:29:02: Running upgrade a136609cde0f -> b7d4e19a2c51, add shopping trips
[INFO|init_db|L134] 2026-12-29T14:29:02: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T14:29:02: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T14:29:02: Generating Default User
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
__pycache__
gen_py_pytest_data_paths.py
gen_py_pytest_routes.py
gen_py_schema_exports.py
gen_ts_locales.py
gen_ts_types.py
gen_ts_unit_systems.py
generated
main.py
openapi.json
templates
unit_systems.py
utils
dev/scripts:
all_recipes_stress_test.py
````
</details>

**22. Bash** 
````
cd /work/mealie; uv run --frozen pytest -n 3 --junitxml=/tmp/j.xml tests/integration_tests/user_household_tests tests/integration_tests/category_tag_tool_tests tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests tests/unit_tests/services_tests/scheduler > /tmp/pt.log 2>&1; echo $?; head -c 300 /tmp/j.xml | grep -o '<testsuite [^>]*>'; wc -l /tmp/pt.log; git status --short | wc -l
````
<details><summary>result, 166 chars</summary>

````
0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="704" time="47.642" timestamp="2026-12-29T14:30:54.160296+00:00" hostname="vm">
108 /tmp/pt.log
9
````
</details>

704 tests passed with no failures. I'm checking the diff and the doc links, then writing the work log and committing.


**23. Bash** 
````
cd /work/mealie; git diff docs mealie/services mealie/lang mealie/repos
for f in docs/product/shopping-lists.md docs/product/foods-units-and-labels.md; do grep -o '\[test_[a-z0-9_]*\]([^)]*)' $f | sed -E 's/\[([^]]*)\]\(\.\.\/\.\.\/([^)]*)\)/\1 \2/' | while read n p; do grep -q "def $n(" "$p" || echo MISSING $n $p; done; done
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Ran pytest with `-q`; the project's `addopts` already has `-q`, and no pass/fail summary line showed up among the migration logs, only exit code 0. Wanted the test count. Re-ran with `--junitxml` to read it (704 tests, 0 failures).
EOF
````
<details><summary>result, 13558 chars</summary>

````
diff --git a/docs/product/foods-units-and-labels.md b/docs/product/foods-units-and-labels.md
index fc1efc2..182791a 100644
--- a/docs/product/foods-units-and-labels.md
+++ b/docs/product/foods-units-and-labels.md
@@ -10,10 +10,12 @@ Tests: [test_routes_declare_expected_permissions](../../tests/integration_tests/
 
 ## What was bought is on hand
 
-As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it.
+As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking a shopping list item means that it was bought: its food is on hand at once, whichever call checked the item, also when the item is added as already checked. Only the step to checked counts, so saving an item that was checked before marks nothing again. Unchecking an item leaves what is on hand as it is. An item without a food marks nothing.
 
 Applies to: [Shopping lists](shopping-lists.md).
 
+Tests: [test_checking_an_item_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_item_added_as_checked_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_unchecking_and_saving_again_leave_on_hand_alone](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py)
+
 ## When a food counts as used
 
 A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand. The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index af7e5c0..0b2286d 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -12,7 +12,9 @@ Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_t
 
 ## A shopping list as a whole belongs to whoever made it
 
-Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403. The older calls for renaming and deleting a list don'
... [11058 more characters]
````
</details>

**24. Bash** 
````
cd /work/mealie; git add -A; git commit -q -m "feat: treat checked items as bought and let everyone finish a trip

Checking a shopping list item, or adding it already checked, now marks its
food as on hand for the household. Every household member may finish a
trip.
````
<details><summary>result, 74 chars</summary>

````
12e2b34 feat: treat checked items as bought and let everyone finish a trip
````
</details>

Checking an item now puts its food on hand, and anyone in the household can finish a trip. It's backend only, in one commit (`12e2b34`).

**What I built**
- **Checking:** the household gets the food on hand whether the item is checked singly or in bulk, or added already checked. The response already shows the new mark, and unchecking leaves it in place.
- **Finishing:** I removed the owner-or-manager check and its error message (English file only).
- **Product record:** I updated "What was bought is on hand" and the shopping list entries on whole-list actions and finishing.

**Decisions I made for you**
- **Only the change to checked counts.** Editing or reordering an already checked item doesn't mark the food again, so a used-up food you've unmarked stays unmarked.
- **Some items mark nothing:** items without a food, and items removed by saving a negative quantity.
- **Household managers keep their rights** over other whole-list actions. I read "stays with whoever made it" as "unchanged". The older rename and delete calls still check nothing, as before.
- **No backfill.** Items already checked before this change don't mark their food, and finishing doesn't either. The old record said bought food goes on hand, but finishing never actually did that.

**One side effect to look at**
Removing a recipe from a list has always skipped items whose food is on hand. More foods will be on hand now, so this will happen more often. For example, if you check an item by mistake, uncheck it and then remove the recipe, the item stays on the list at its full quantity. I left that rule alone. If it's not what you want, the fix is to stop skipping those items on removal.

**Checks**
- **Tests:** 704 passed with no failures. They cover the household, organizer and food tests, recipe suggestions, route permissions, repositories and scheduled tasks, not the full suite.
- **Lint and types:** `ruff format`, `ruff check` and `mypy mealie` are clean.
- **Not run:** PostgreSQL and frontend checks. There's no schema change or migration.
