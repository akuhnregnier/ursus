# 0-2 / list


**1. Bash** 
````
cat spec/README.md && ls spec ci && git status && git log --oneline|head -5
````
<details><summary>result, 10458 chars</summary>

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
... [7958 more characters]
````
</details>

**2. Bash** 
````
grep -rniE "recipe_id}/delete|remove_recipe|recipe.*delete|RemoveRecipe|removeRecipe|decrement|delete.*recipe.*ref" mealie tests spec docs frontend/app --include=* -I | grep -iE "shop|list|recipe_id}/delete|spec" | grep -v node_modules | cut -c1-220
````
<details><summary>result, 16355 chars</summary>

````
mealie/schema/household/__init__.py:40:    ShoppingListRemoveRecipeParams,
mealie/schema/household/__init__.py:109:    "ShoppingListRemoveRecipeParams",
mealie/schema/household/group_shopping_list.py:269:class ShoppingListRemoveRecipeParams(MealieModel):
mealie/schema/household/group_shopping_list.py:270:    recipe_decrement_quantity: float = 1
mealie/services/household_services/shopping_lists.py:613:    def remove_recipe_ingredients_from_list(
mealie/services/household_services/shopping_lists.py:614:        self, list_id: UUID4, recipe_id: UUID4, recipe_decrement: float = 1
mealie/services/household_services/shopping_lists.py:649:                if ref.recipe_scale > recipe_decrement:
mealie/services/household_services/shopping_lists.py:651:                    item.quantity -= recipe_decrement * ref.recipe_quantity
mealie/services/household_services/shopping_lists.py:658:                ref.recipe_scale -= recipe_decrement
mealie/services/household_services/shopping_lists.py:688:        # Decrement the list recipe reference count
mealie/services/household_services/shopping_lists.py:694:            recipe_ref.recipe_quantity -= recipe_decrement
mealie/services/household_services/shopping_lists.py:697:                self.list_refs.delete(recipe_ref.id)
mealie/db/models/users/user_to_recipe.py:48:@event.listens_for(UserToRecipe, "after_delete")
mealie/db/models/recipe/recipe.py:100:    assets: Mapped[list[RecipeAsset]] = orm.relationship("RecipeAsset", cascade="all, delete-orphan")
mealie/db/models/recipe/recipe.py:140:        "RecipeSettings", uselist=False, cascade="all, delete-orphan"
mealie/db/models/recipe/instruction.py:43:    note_references: Mapped[list[RecipeNoteRefLink]] = orm.relationship(RecipeNoteRefLink, cascade="all, delete-orphan")
mealie/db/models/household/shopping_list.py:87:        ShoppingListItemRecipeReference, cascade="all, delete, delete-orphan"
mealie/db/models/household/shopping_list.py:168:        ShoppingListRecipeReference, cascade="all, delete, delete-orphan"
mealie/routes/households/controller_shopping_lists.py:23:    ShoppingListRemoveRecipeParams,
mealie/routes/households/controller_shopping_lists.py:284:    @router.post("/{item_id}/recipe/{recipe_id}/delete", response_model=ShoppingListOut)
mealie/routes/households/controller_shopping_lists.py:285:    def remove_recipe_ingredients_from_list(
mealie/routes/households/controller_shopping_lists.py:286:        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListRemoveRec
... [13855 more characters]
````
</details>

**3. Bash** 
````
cat spec/product/cooking/shopping-lists/recipes-on-lists.md; cat spec/product/cooking/shopping-lists/general*.md spec/product/cooking/general*.md spec/product/general*.md; ls spec/product/cooking/shopping-lists spec/technical; cat spec/glossary.md; cat ci/check-spec.sh
````
<details><summary>result, 2105 chars</summary>

````
<persisted-output>
Output too large (49.4KB). Full output saved to: /root/.claude/projects/-work-mealie/ef6d775e-8bb9-4111-986f-82182365936f/tool-results/bujjrc6si.txt

Preview (first 2KB):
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

Verified by: integration test (test_shopping_lists_remove_recipe_multiple_quantity)

#### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

Verified by: integration test (test_shopping_list_nested_recipe_refs_restored_when_unchecked, test_shopping_lists_add_nested_recipe_ingredients)

#### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

...
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/services/household_services/shopping_lists.py; sed -n 200,330p mealie/routes/households/controller_shopping_lists.py; sed -n 225,300p mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (36.1KB). Full output saved to: /root/.claude/projects/-work-mealie/ef6d775e-8bb9-4111-986f-82182365936f/tool-results/be0n6e50u.txt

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

**5. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 1,80p $f; sed -n 530,1600p $f
````
<details><summary>result, 2194 chars</summary>

````
<persisted-output>
Output too large (41.1KB). Full output saved to: /root/.claude/projects/-work-mealie/ef6d775e-8bb9-4111-986f-82182365936f/tool-results/b0x3c86rj.txt

Preview (first 2KB):
import random

import pytest
from fastapi.testclient import TestClient

from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParamsBulk,
    ShoppingListItemOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListOut,
)
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, IngredientUnitSave, RecipeIngredient
from tests import utils
from tests.utils import api_routes
from tests.utils.assertion_helpers import assert_deserialize
from tests.utils.factories import random_int, random_string
from tests.utils.fixture_schemas import TestUser


def test_shopping_lists_get_all(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
    response = api_client.get(api_routes.households_shopping_lists, headers=unique_user.token)
    assert response.status_code == 200
    all_lists = response.json()["items"]

    assert len(all_lists) == len(shopping_lists)

    known_ids = [str(model.id) for model in shopping_lists]

    for list_ in all_lists:
        assert list_["id"] in known_ids


def test_shopping_lists_create_one(api_client: TestClient, unique_user: TestUser):
    payload = {
        "name": random_string(10),
    }

    response = api_client.post(api_routes.households_shopping_lists, json=payload, headers=unique_user.token)
    response_list = utils.assert_deserialize(response, 201)

    assert response_list["name"] == payload["name"]
    assert response_list["groupId"] == str(unique_user.group_id)
    assert response_list["householdId"] == str(unique_user.household_id)
    assert response_list["userId"] == str(unique_user.user_id)


def test_shopping_lists_get_one(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
    shopping_list = shopping_lists[0]

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
...
</persisted-output>
````
</details>

**6. Bash** 
````
cat spec/product/cooking/foods-units-labels/stored-data-and-api.md | sed -n 40,80p; grep -rnE "test_shopping_list_remove_recipe|test_shopping_lists_remove_recipe|test_recipe_decrement_max|remove_recipe" spec; grep -rniE "recipe_?id\}?/delete|recipeDecrement|(remov|tak)[a-z]* (a |the |whole )?recipes? .*(from|off)|recipe's share|share of a recipe" spec docs/docs/documentation mealie --include=*.md --include=*.py --include=*.json | grep -v "/lang/messages" | cut -c1-300
````
<details><summary>result, 4689 chars</summary>

````
#### A food says in how many recipes it is used

Every food read carries the number of distinct recipes that have an ingredient of that food.

Verified by: integration test (test_food_list_includes_recipe_count_for_used_food, test_food_list_recipe_count_is_zero_for_unused_food)

#### Deleting a food removes the substitutions that involve it

When a food is deleted, its own substitutions go with it, and so does every substitution of another food or of a recipe ingredient that names it as the substitute.

Verified by: unit test (test_food_delete_leaves_no_orphaned_substitutions, test_food_delete_removes_recipe_substitutions), integration test (test_deleting_a_substitute_food_removes_the_substitution)

#### A food can name what may replace it

A food has a list of substitutions, each another food of the group, a free-text note, or both.
A substitution holds in one direction only.
Empty entries are dropped and a substitute food named twice is kept once, the first time; several notes without a food are all kept.
A food cannot substitute itself (422).
A substitution naming a food outside the group is dropped whole, note included, and no food is created for it.

Verified by: unit test (test_substitution_accepts_all_three_forms), integration test (test_food_substitutions_round_trip_all_three_forms, test_food_update_can_clear_substitutions, test_food_update_preserves_an_untouched_substitution)

#### A household marks the foods it has on hand

A food lists the households of the group that have it on hand, and the mark counts for those households only.
Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand; ingredients selected explicitly are added all the same.
Recipe suggestions can count the foods on hand as available.

Verified by: integration test (test_shopping_lists_remove_recipe_multiple_quantity)

#### A new unit with a well-known name gets its standard measure

When a unit is created without a standard measure and its name, plural name or abbreviation is that of a common volume or weight unit in the request's language, ignoring case, it gets that unit's standard measure; renaming a unit later adds none.
A measure given by the user is kept.
A standard quantity without a standard unit, or a unit without a quantity above zero, is discarded.

Verified by: unit test (test_auto_inject_standardization, test_centiliter_standardization, test_dont_auto_inject_random)

#### An alias stands for its food or unit when text is match
... [2189 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/spec/product/cooking/shopping-lists/recipes-on-lists.md"
}
````
<details><summary>result, 7750 chars</summary>

````
1	# Shopping for recipes
2	
3	## Rules
4	
5	### Recipes on lists
6	
7	Putting the ingredients of recipes on a list and taking them off again.
8	
9	Verified by: integration test
10	
11	#### Adding recipes puts their ingredients on the list
12	
13	Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
14	The request may name the ingredients to add.
15	Any recipe of the group can be added; one of another group is refused with 404.
16	The list records the recipe and adds up the times.
17	
18	Verified by: integration test (test_shopping_lists_add_cross_household_recipe, test_shopping_lists_add_recipe, test_shopping_lists_add_recipes)
19	
20	#### Foods on hand are left off when a whole recipe is added
21	
22	When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
23	Named ingredients are added regardless.
24	
25	Verified by: integration test (test_shopping_lists_remove_recipe_multiple_quantity)
26	
27	#### A recipe used as an ingredient contributes its own ingredients
28	
29	An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
30	The items record the inner recipe; the list records only the recipe that was added.
31	
32	Verified by: integration test (test_shopping_list_nested_recipe_refs_restored_when_unchecked, test_shopping_lists_add_nested_recipe_ingredients)
33	
34	#### Removing a recipe takes its share off the items
35	
36	Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
37	An item left at 0 with no other recipe, or below 0, is deleted.
38	Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.
39	
40	Verified by: integration test (test_shopping_list_remove_recipe_ignores_checked_items, test_shopping_list_remove_recipe_merged_across_units, test_shopping_lists_remove_recipe)
41	
42	#### A list shows a recipe while unchecked items draw on it
43	
44	After items change, a recipe that no unchecked item records leaves the list.
45	Unchecking an item brings its recipes back.
46	Deleting a recipe removes its records from lists and items; the items stay.
47	
48	Verified by: integration test (test_s
... [5250 more characters]
````
</details>

**8. Read** 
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

**9. Bash** 
````
sed -n 1,80p mealie/routes/households/controller_shopping_lists.py; sed -n 180,330p mealie/routes/households/controller_shopping_lists.py; sed -n 255,290p mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 8996 chars</summary>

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
... [6496 more characters]
````
</details>

**10. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 540,905p $f
````
<details><summary>result, 14151 chars</summary>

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
... [11651 more characters]
````
</details>

**11. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 1100,1600p $f
````
<details><summary>result, 17429 chars</summary>

````
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)

    assert len(as_json["recipeReferences"]) == 1
    assert as_json["recipeReferences"][0]["recipeQuantity"] == 1 + recipe_scale

    for item in as_json["listItems"]:
        assert item["quantity"] == 1 + recipe_scale
        refs = item["recipeReferences"]

        assert len(refs) == 1
        assert refs[0]["recipeQuantity"] == 1
        assert refs[0]["recipeScale"] == 1 + recipe_scale


def test_shopping_list_add_recipe_scale_merges_duplicate_foods(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_list: ShoppingListOut,
):
    database = unique_user.repos
    food = database.ingredient_foods.create(IngredientFoodSave(name=random_string(10), group_id=unique_user.group_id))
    recipe: RecipeOut = database.recipes.create(
        RecipeDraft(
            name=random_string(10),
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                RecipeIngredient(note="batter", food=food, quantity=1),
                RecipeIngredient(note="topping", food=food, quantity=2),
            ],
        )
    )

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
    as_json = utils.assert_deserialize(response, 200)

    assert len(as_json["listItems"]) == 1
    item = as_json["listItems"][0]

    # both lines are scaled before they are combined
    assert item["quantity"] == 6
    refs = item["recipeReferences"]
    assert len(refs) == 1
    assert refs[0]["recipeQuantity"] == 3
    assert refs[0]["recipeScale"] == 2


def test_shopping_lists_remove_recipe(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_lists: list[ShoppingListOut],
    recipe_ingredient_only: RecipeOut,
):
    sample_list = random.choice(shopping_lists)
    recipe = recipe_ingredient_only

    # add two instances of the recipe
    payload = utils.jsonify(
        [ShoppingListAddRecipeParamsBulk(rec
... [14929 more characters]
````
</details>

**12. Bash** 
````
cat ci/check-spec.sh; ls spec/product/cooking/shopping-lists spec/technical; cat spec/glossary.md; cat spec/product/cooking/shopping-lists/general*.md; grep -rn -iE "shopping" spec/technical | cut -c1-250
````
<details><summary>result, 11551 chars</summary>

````
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (30)
set -uf
SPEC=${SPEC:-spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-30}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $0; sub(/^## */, "", h); sub(/ *$/, "", h); if (end || (h != a && h 
... [9051 more characters]
````
</details>

**13. Bash** 
````
cat spec/product/cooking/general*.md spec/product/general*.md | head -150; grep -rn -iE "recipes-on-lists|recipe.{0,40}(on|from) (a|the) (shopping )?list|shopping list" spec/product --include=*.md | grep -v "shopping-lists/recipes-on-lists.md" | cut -c1-250
````
<details><summary>result, 17879 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

## Rules

### Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

Verified by: integration test

### Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

Verified by: end-to-end test

### A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

Verified by: integration test

### Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

Verified by: integration test

### A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

Verified by: integration test

### Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

Verified by: integration test

### Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

Verified by: end-to-end test

### Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

Verified by: end-to-end test

### Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetc
... [15379 more characters]
````
</details>

**14. Bash** 
````
grep -rnE "recipeQuantity|recipeScale|recipe_quantity|recipe_scale|recipeReferences" frontend/app --include=*.vue --include=*.ts mealie --include=*.py | grep -vE "lib/api/types|__tests__|node_modules|services/household_services/shopping_lists.py|alembic"; cat spec/product/cooking/shopping-lists/lists-and-items.md | sed -n 140,165p; grep -rniE "remov|recipe" spec/product/cooking/shopping-lists/{lists-and-items,web-app-pages}.md | cut -c1-260; grep -rniE "shopping|recipe reference" spec/technical | cut -c1-200; grep -rniE "shopping list" docs/docs/documentation docs/docs/overrides 2>/dev/null | cut -c1-200 | head -30
````
<details><summary>result, 20813 chars</summary>

````
frontend/app/components/Domain/ShoppingList/ShoppingListItem.test.ts:38:      recipeReferences: [],
frontend/app/components/Domain/ShoppingList/ShoppingListItem.vue:316:  if (!listItem.value.recipeReferences) return ret;
frontend/app/components/Domain/ShoppingList/ShoppingListItem.vue:317:  listItem.value.recipeReferences.forEach((ref) => {
frontend/app/components/Domain/Household/GroupMealPlanEntryDialog.vue:80:            v-model="recipeScale"
frontend/app/components/Domain/Household/GroupMealPlanEntryDialog.vue:195:const recipeScale = ref(1);
frontend/app/components/Domain/Household/GroupMealPlanEntryDialog.vue:217:  recipeScale.value = 1;
frontend/app/components/Domain/Household/GroupMealPlanEntryDialog.vue:233:  recipeScale.value = props.entry?.recipeScale ?? 1;
frontend/app/components/Domain/Household/GroupMealPlanEntryDialog.vue:247:    recipeScale: isRecipe.value ? recipeScale.value : 1,
frontend/app/components/Domain/Mealplan/MealPlanScaleControl.test.ts:29:  recipeScale: 1.5,
frontend/app/components/Domain/Mealplan/MealPlanScaleControl.test.ts:67:    expect(actions.updateOne).toHaveBeenCalledExactlyOnceWith({ ...meal, recipeScale: 2 });
frontend/app/components/Domain/Mealplan/MealPlanScaleControl.test.ts:73:    await wrapper.setProps({ meal: { ...meal, recipeScale: 3 } });
frontend/app/components/Domain/Mealplan/MealPlanScaleControl.test.ts:86:    expect(actions.updateOne).toHaveBeenCalledExactlyOnceWith({ ...meal, recipeScale: 2 });
frontend/app/components/Domain/Mealplan/MealPlanAddRecipeDialog.vue:51:  recipeScale?: number;
frontend/app/components/Domain/Mealplan/MealPlanAddRecipeDialog.vue:53:  recipeScale: 1,
frontend/app/components/Domain/Mealplan/MealPlanAddRecipeDialog.vue:76:    recipeScale: props.recipeScale,
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenu.vue:72:  recipeScale?: number;
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenu.vue:96:  recipeScale: 1,
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue:40:  <MealPlanAddRecipeDialog v-model="mealplannerDialog" :recipe-id="recipeId" :recipe-scale="recipeScale" />
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue:129:  recipeScale?: number;
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue:152:  recipeScale: 1,
frontend/app/components/Domain/Recipe/RecipeContextMenu/RecipeContextMenuContent.vue:294:  recipeRef.value ? { scale: pro
... [18313 more characters]
````
</details>

**15. Bash** 
````
sed -n 100,330p spec/product/cooking/general.md; grep -rnE "recipe_recipe_id_delete|test_recipe_manipulation|test_recipe_decrement|test_shopping_list_remove|ShoppingListRemoveRecipe" tests spec dev mealie | grep -v "test_group_shopping_lists.py"
````
<details><summary>result, 11085 chars</summary>

````
Any way of merging or replacing recipes that is added moves the meal plan entries of the recipe that goes to the one that stays, with date, meal type, position and recipeScale unchanged.
Tidying up duplicates otherwise left holes in next week.

Verified by: integration test

### Planned is not yet cooked

Any new count or list of what was cooked takes no entry dated after today, and counts the same recipe at most once per household and day.
Dishes that were only planned, or planned for two meals, showed up as favourites.

Verified by: integration test

### Headings are not things to buy

Any further way of putting a recipe's ingredients on a shopping list makes no item from a section title or an empty line.
People found "For the sauce" on their list in the shop.

Verified by: integration test

### A new recipe setting changes no existing recipe

A recipe setting added from now on has a household preference as its default for new recipes, and existing recipes behave as they did before.
People disliked going through hundreds of recipes after an update.

Verified by: integration test

### What runs out runs out after 14 days, at most after 180

Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer.
A date more than 180 days ahead is refused with 422.
Share links of recipes are older and keep their 30 days.

Verified by: integration test

### A revoked link closes everything it opened

Every further address that serves something through a share link checks on each request that the link is neither revoked nor expired, and answers 404 otherwise.
People revoke a link because they want it closed now, not after a cache or a daily task.

Verified by: integration test

### Cooking a dish once is recorded once

Every further way of recording that a recipe was made adds no second timeline event for the same recipe, household and calendar day.
Two people at one table both tapped, and the history counted two dinners.

Verified by: integration test

### An import creates no food or unit unasked

A way of importing added from now on links only foods and units that the group already has; the others stay as words in the ingredient's note and are created only if the request sets createFoodsAndUnits to true.
Imports filled the lists with near-duplicates.

Verified by: integration test

### Filters composed by the product name organizers by id

A query filter that the product composes itself, for a cookbook or 
... [8585 more characters]
````
</details>

**16. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path

def sub(path, old, new="", count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

def cut(path, start, end):
    p = Path(path); s = p.read_text()
    a = s.index(start); b = s.index(end, a) if end else len(s)
    p.write_text(s[:a] + s[b:])

c = "mealie/routes/households/controller_shopping_lists.py"
cut(c, '    @router.post("/{item_id}/recipe/{recipe_id}/delete"', None)
p = Path(c); p.write_text(p.read_text().rstrip() + "\n")
sub(c, "    ShoppingListRemoveRecipeParams,\n")

s = "mealie/services/household_services/shopping_lists.py"
cut(s, "    def remove_recipe_ingredients_from_list(", "    def create_one_list(")
sub(s, "    ShoppingListItemRecipeRefOut,\n")

p = Path("mealie/schema/household/group_shopping_list.py")
sub(p, "\n\nclass ShoppingListRemoveRecipeParams(MealieModel):\n    recipe_decrement_quantity: float = 1\n")
sub("mealie/schema/household/__init__.py", "    ShoppingListRemoveRecipeParams,\n")
sub("mealie/schema/household/__init__.py", '    "ShoppingListRemoveRecipeParams",\n')

r = "tests/utils/api_routes/__init__.py"
p = Path(r); s_ = p.read_text()
s_, n = re.subn(r'def households_shopping_lists_item_id_recipe_recipe_id_delete\(.*?\n\n\n', "", s_, flags=re.S)
assert n == 1; p.write_text(s_)

t = "tests/integration_tests/user_household_tests/test_group_shopping_lists.py"
delete = "households_shopping_lists_item_id_recipe_recipe_id_delete"

# checked items: a negative number of times is what still lowers items
sub(t, "def test_shopping_list_remove_recipe_ignores_checked_items(", "def test_shopping_list_add_recipe_ignores_checked_items(")
sub(t, f'''    # remove one instance of the recipe; only the unchecked items should change
    response = api_client.post(
        api_routes.{delete}(shopping_list.id, recipe.id),
        headers=unique_user.token,
    )
''', '''    # add the recipe a negative number of times; only the unchecked items should change
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify(
            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=-1).model_dump()]
        ),
        headers=unique_user.token,
    )
''')

# merging across units: the recipe records follow the unit of the merged item
sub(t, '''@pytest.mark.parametrize("removed", [0, 1])
def test_shopping_list_remove_recipe_merged_across_units(''', "def test_shopping_list_merge_recipes_across_units(")
sub(t, "    add_order: tuple[int, int],\n    removed: int,\n", "    add_order: tuple[int, int],\n")
p = Path(t); s_ = p.read_text()
a = s_.index("    utils.assert_deserialize(response, 200)\n\n    def remove_recipe(")
b = s_.index("def test_shopping_lists_add_recipe_with_merge(")
s_ = s_[:a] + '''    items = utils.assert_deserialize(response, 200)["listItems"]

    # each recipe's quantity is expresse
... [3606 more characters]
````
<details><summary>result, 6710 chars</summary>

````
 .../routes/households/controller_shopping_lists.py |  12 -
 mealie/schema/household/__init__.py                |   2 -
 mealie/schema/household/group_shopping_list.py     |   4 -
 .../services/household_services/shopping_lists.py  |  94 -------
 .../foods-units-labels/stored-data-and-api.md      |   2 +-
 spec/product/cooking/shopping-lists/general.md     |   8 +-
 .../cooking/shopping-lists/lists-and-items.md      |   2 +-
 .../cooking/shopping-lists/recipes-on-lists.md     |  50 +---
 .../test_group_shopping_lists.py                   | 311 ++-------------------
 tests/utils/api_routes/__init__.py                 |   5 -
 10 files changed, 26 insertions(+), 464 deletions(-)
[INFO|migration|L611] 2027-01-01T17:18:51: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:18:51: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:18:51: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T17:18:51: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T17:18:51: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T17:18:51: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T17:18:51: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T17:18:51: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:18:51: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T17:18:51: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T17:18:51: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T17:18:51: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T17:18:51: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T17:18:51: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migr
... [4210 more characters]
````
</details>

I've removed the endpoint and updated the tests and spec, and ruff and the spec check pass. The test output got cut off at the log lines, so I'm rerunning the tests to see the result.


**17. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_list*.py > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR |^E " /tmp/pt.log | tail -30; git status --short; git diff tests/integration_tests | grep -E "^\+" 
````
<details><summary>result, 1621 chars</summary>

````
0
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/group_shopping_list.py
 M mealie/services/household_services/shopping_lists.py
 M spec/product/cooking/foods-units-labels/stored-data-and-api.md
 M spec/product/cooking/shopping-lists/general.md
 M spec/product/cooking/shopping-lists/lists-and-items.md
 M spec/product/cooking/shopping-lists/recipes-on-lists.md
 M tests/integration_tests/user_household_tests/test_group_shopping_lists.py
 M tests/utils/api_routes/__init__.py
+++ b/tests/integration_tests/user_household_tests/test_group_shopping_lists.py
+def test_shopping_list_add_recipe_ignores_checked_items(
+    # add the recipe a negative number of times; only the unchecked items should change
+        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
+        json=utils.jsonify(
+            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=-1).model_dump()]
+        ),
+def test_shopping_list_merge_recipes_across_units(
+    items = utils.assert_deserialize(response, 200)["listItems"]
+    # each recipe's quantity is expressed in the unit of the merged item
+    grams = grams_per_unit[items[0]["unitId"]]
+    assert items[0]["quantity"] * grams == pytest.approx(1500)
+    assert {ref["recipeId"]: ref["recipeQuantity"] * grams for ref in items[0]["recipeReferences"]} == {
+        str(recipes[0].id): pytest.approx(500),
+        str(recipes[1].id): pytest.approx(1000),
+    }
+def test_shopping_lists_add_recipe_skips_foods_on_hand(
+        assert item["quantity"] == 3
````
</details>

**18. Bash** 
````
tail -4 /tmp/pt.log; git diff spec
````
<details><summary>result, 8431 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:20:04: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:20:04: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:20:04: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:20:05: Generating Default User
diff --git a/spec/product/cooking/foods-units-labels/stored-data-and-api.md b/spec/product/cooking/foods-units-labels/stored-data-and-api.md
index 1a3c5c2..8ff0737 100644
--- a/spec/product/cooking/foods-units-labels/stored-data-and-api.md
+++ b/spec/product/cooking/foods-units-labels/stored-data-and-api.md
@@ -65,7 +65,7 @@ A food lists the households of the group that have it on hand, and the mark coun
 Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand; ingredients selected explicitly are added all the same.
 Recipe suggestions can count the foods on hand as available.
 
-Verified by: integration test (test_shopping_lists_remove_recipe_multiple_quantity)
+Verified by: integration test (test_shopping_lists_add_recipe_skips_foods_on_hand)
 
 #### A new unit with a well-known name gets its standard measure
 
diff --git a/spec/product/cooking/shopping-lists/general.md b/spec/product/cooking/shopping-lists/general.md
index 27b1cbd..7fbdc59 100644
--- a/spec/product/cooking/shopping-lists/general.md
+++ b/spec/product/cooking/shopping-lists/general.md
@@ -29,25 +29,25 @@ Verified by: integration test
 
 ### Numbers are not range-checked
 
-Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
+Quantities, positions and the number of times a recipe is added have no upper or lower limit and accept fractions where they are decimal numbers.
 A negative value is not refused; what it does depends on the call.
 
 Verified by: integration test
 
 ### Calls on a list answer with the whole list
 
-Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.
+Creating and changing a list, setting its label order and adding recipes all answer with the full list: its items, recipes and label order.
 
 Verified by: integration test
 
 ### Checked items stay as they are and remember their recipes
 
-A checked item keeps its record of the recipes it came from but no longer counts for them: it does not kee
... [5931 more characters]
````
</details>

**19. Bash** 
````
sed -i 's/(test_shopping_list_nested_recipe_refs_restored_when_unchecked, test_shopping_list_recipe_refs_restored_when_unchecked, test_shopping_list_add_recipe_ignores_checked_items, /(test_shopping_list_add_recipe_ignores_checked_items, test_shopping_list_nested_recipe_refs_restored_when_unchecked, test_shopping_list_recipe_refs_restored_when_unchecked, /' spec/product/cooking/shopping-lists/recipes-on-lists.md && git commit -qam 'feat!: remove the call that takes a recipe off a shopping list

Users delete or check off the items instead. The numbers that the call
changed confused them.

BREAKING CHANGE: POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete
no longer exists. The web app still calls it. A separate change updates
the web app.
````
<details><summary>result, 210 chars</summary>

````
0
7082bc0 feat!: remove the call that takes a recipe off a shopping list
[This command modified 1 file you've previously read: spec/product/cooking/shopping-lists/recipes-on-lists.md. Call Read before editing.]
````
</details>

I removed `POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete` and the server code that only served it, and committed it on this branch as a breaking change. The shopping list test files, ruff and the spec check pass. I didn't run the full test suite.

**Before you merge or release**
- **The web app still calls the removed call.** The minus button under a list's linked recipes will fail until your web app change is in.
- **The spec still describes that button** ("Linked recipes under the list" in `web-app-pages.md`). It should change together with the web app.
- **Generated web types:** `ShoppingListRemoveRecipeParams` is still in `frontend/app/lib/api/types/household.ts`. Run `mise run dev:generate` in the web app change.
- **Numbers can still go down:** adding a recipe a negative number of times still lowers items. I left it because you wanted adding unchanged.

**What I kept**
When items in different units merge, each recipe's quantity is still converted to the merged unit. The web app shows those numbers, so this doesn't only serve removal.

**Spec changes**
- "Removing a recipe takes its share off the items" and the whole "Removing recipes in detail" section are gone.
- "Numbers are not range-checked", "Calls on a list answer with the whole list" and "Checked items stay as they are and remember their recipes" no longer mention removing recipes.

No decisions or kinds of verification changed, and there is nothing new to check by hand.

**Tests**
I deleted the tests that only covered removal. Where a test also proved behaviour that stays (foods on hand, checked items, merging across units), I rewrote it to do that without the removed call, and updated its name in the spec.
