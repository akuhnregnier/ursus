# 0-2 / list


**1. Bash** 
````
cat spec/README.md && ls spec ci && git status && git log --oneline | head -5 && cat ci/check-spec.sh && grep -rniE "recipe.{0,40}(delete|remov)|remove.{0,20}recipe|recipe_id\}/delete" spec mealie tests docs --include=* -I | grep -iE "shop|list|scale|quantity" | head -60
````
<details><summary>result, 25962 chars</summary>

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
- Before you start, read every file of this folder in full, also those on other parts of the product. Above all you need:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change
... [23462 more characters]
````
</details>

**2. Bash** 
````
cat spec/product/cooking/shopping-lists/recipes-on-lists.md spec/product/cooking/shopping-lists/general.md; find spec -name '*.md' | xargs wc -c
````
<details><summary>result, 13599 chars</summary>

````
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

Verified by: integration test

#### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
Named ingredients are added regardless.

Verified by: integration test

#### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

Verified by: integration test

#### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

Verified by: integration test

#### A list shows a recipe while unchecked items draw on it

After items change, a recipe that no unchecked item records leaves the list.
Unchecking an item brings its recipes back.
Deleting a recipe removes its records from lists and items; the items stay.

Verified by: integration test

### Adding recipes in detail

POST /lists/{id}/recipe turns the ingredients of one or more recipes into items and records the recipes on the list.

Verified by: integration test

#### On hand is judged by the list's household

Whether a food is on hand is decided by the household of the list, also when the recipe belongs to another household of the group, and for ingredients of recipes used inside it.

Verified by: integration test

#### All recipes are checked before adding

If one recipe in the request is unknown or of another group, the whole request answers 40
... [11099 more characters]
````
</details>

**3. Bash** 
````
cat mealie/services/household_services/shopping_lists.py; sed -n 220,320p mealie/routes/households/controller_shopping_lists.py; sed -n 1,50p mealie/routes/households/controller_shopping_lists.py; sed -n 240,300p mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (36.6KB). Full output saved to: /root/.claude/projects/-work-mealie/363fb248-d03b-4ce7-8c5a-d1a2224525bf/tool-results/bxchxpbim.txt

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

**4. Read** 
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

**5. Bash** 
````
sed -n 1,60p mealie/routes/households/controller_shopping_lists.py; sed -n 225,310p mealie/routes/households/controller_shopping_lists.py; sed -n 225,300p mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 7204 chars</summary>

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

        return shopping_list

    @router.delete("/{item_id}", response_model=ShoppingListOut)
    def delete_one(self, item_id: UUID4):
        shopping_list = self.mixins
... [4704 more characters]
````
</details>

**6. Bash** 
````
grep -rnE "recipe_recipe_id_delete|RemoveRecipe|remove_recipe|remove_unused_recipe|recipe/\{?recipe|/delete\b" --include=* -I mealie tests dev docs frontend/app spec | grep -v "lang/messages" | grep -iE "shop|recipe_ref|RemoveRecipe|remove_recipe|recipe.*delete" | cut -c1-220; grep -rniE "remov|take[sn]? .*off|recipe" spec/product/cooking/shopping-lists/web-app-pages.md spec/product/cooking/shopping-lists/lists-and-items.md spec/product/general.md spec/technical spec/product/cooking/general.md spec/product/cooking/households/webhooks-notifiers-actions.md
````
<details><summary>result, 25612 chars</summary>

````
mealie/schema/household/__init__.py:40:    ShoppingListRemoveRecipeParams,
mealie/schema/household/__init__.py:109:    "ShoppingListRemoveRecipeParams",
mealie/schema/household/group_shopping_list.py:269:class ShoppingListRemoveRecipeParams(MealieModel):
mealie/services/household_services/shopping_lists.py:162:    def remove_unused_recipe_references(self, shopping_list_id: UUID4) -> None:
mealie/services/household_services/shopping_lists.py:352:            self.remove_unused_recipe_references(list_id)
mealie/services/household_services/shopping_lists.py:441:            self.remove_unused_recipe_references(list_id)
mealie/services/household_services/shopping_lists.py:457:            self.remove_unused_recipe_references(list_id)
mealie/services/household_services/shopping_lists.py:613:    def remove_recipe_ingredients_from_list(
mealie/routes/recipe/bulk_actions.py:70:    @router.post("/delete")
mealie/routes/households/controller_shopping_lists.py:23:    ShoppingListRemoveRecipeParams,
mealie/routes/households/controller_shopping_lists.py:273:    @router.post("/{item_id}/recipe/{recipe_id}", response_model=ShoppingListOut, deprecated=True)
mealie/routes/households/controller_shopping_lists.py:284:    @router.post("/{item_id}/recipe/{recipe_id}/delete", response_model=ShoppingListOut)
mealie/routes/households/controller_shopping_lists.py:285:    def remove_recipe_ingredients_from_list(
mealie/routes/households/controller_shopping_lists.py:286:        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListRemoveRecipeParams | None = None
mealie/routes/households/controller_shopping_lists.py:288:        shopping_list, items = self.service.remove_recipe_ingredients_from_list(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:751:def test_shopping_list_remove_recipe_ignores_checked_items(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:784:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:832:def test_shopping_list_remove_recipe_merged_across_units(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:872:    def remove_recipe(index: int) -> list[dict]:
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:874:            api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipes[index].id),
tests/integrat
... [23112 more characters]
````
</details>

**7. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 540,900p $f; sed -n 1060,1560p $f
````
<details><summary>result, 2167 chars</summary>

````
<persisted-output>
Output too large (30.4KB). Full output saved to: /root/.claude/projects/-work-mealie/363fb248-d03b-4ce7-8c5a-d1a2224525bf/tool-results/b619ezapa.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**8. Bash** 
````
cd spec/product/cooking/shopping-lists && sed -n 150,215p web-app-pages.md; sed -n 125,200p lists-and-items.md; sed -n 355,440p lists-and-items.md; cd /work/mealie; cat dev/code-generation/main.py; grep -n "ShoppingListRemoveRecipeParams\|recipeDecrement" -r frontend/app; git check-ignore -v dev/code-generation/openapi.json; grep -rn "recipe.*delete\|RemoveRecipe\|remove.*recipe.*list" docs tests --include=*.md --include=*.py -i | grep -i shop | grep -v test_group_shopping_lists.py | head
````
<details><summary>result, 13726 chars</summary>

````
The menu on an item's drag handle offers Edit and Delete.
Delete removes the item at once, without confirmation.

Verified by: end-to-end test

#### Checking all items

Check All Items asks for confirmation and then checks every unchecked item.
With nothing left to check, the button opens no dialog.

Verified by: end-to-end test

#### Unchecking all items

The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item, numbering them after the already unchecked ones.

Verified by: end-to-end test

#### Deleting checked items

The checked section's Delete Checked button asks “Are you sure you want to delete all checked items?” and removes every checked item on confirmation.

Verified by: end-to-end test

#### Copying the list

The list can be copied as text or as Markdown; only unchecked items are taken, section by section as shown.
Text headings read “`[Label]`”; Markdown uses “# Label” and “- `[ ]` item” lines.

Verified by: end-to-end test

#### No heading for a wholly unlabelled list

If none of the unchecked items has a label, the copy has no “No Label” heading, only the items.

Verified by: integration test

#### Reorder Labels dialog

Reorder Labels shows the list's labels to be dragged into order; Save stores the order for this list and regroups the items.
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
#### A change of items counts as a change of the list

Adding, changing or deleting items moves the list's last-updated time forward.

Verified by: integration test

### Items

What is on a list: adding, changing, merging, checking off and removing items.

Verified by: integration test

#### Items that are the same
... [11226 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_household_tests/test_group_shopping_lists.py",
 "offset": 745,
 "limit": 150
}
````
<details><summary>result, 6228 chars</summary>

````
745	    refs = shopping_list_json["recipeReferences"]
746	    assert len(refs) == 1
747	    assert refs[0]["recipeId"] == str(recipe_a.id)
748	    assert refs[0]["recipeQuantity"] == 1
749	
750	
751	def test_shopping_list_remove_recipe_ignores_checked_items(
752	    api_client: TestClient,
753	    unique_user: TestUser,
754	    shopping_list: ShoppingListOut,
755	    recipe_ingredient_only: RecipeOut,
756	):
757	    # add a recipe to a list twice and check off one of its items
758	    recipe = recipe_ingredient_only
759	    response = api_client.post(
760	        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
761	        json=utils.jsonify(
762	            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=2).model_dump()]
763	        ),
764	        headers=unique_user.token,
765	    )
766	    utils.assert_deserialize(response, 200)
767	
768	    response = api_client.get(
769	        api_routes.households_shopping_lists_item_id(shopping_list.id),
770	        headers=unique_user.token,
771	    )
772	    shopping_list_json = utils.assert_deserialize(response, 200)
773	    checked_item = shopping_list_json["listItems"][0]
774	    checked_item["checked"] = True
775	    response = api_client.put(
776	        api_routes.households_shopping_items_item_id(checked_item["id"]),
777	        json=checked_item,
778	        headers=unique_user.token,
779	    )
780	    utils.assert_deserialize(response, 200)
781	
782	    # remove one instance of the recipe; only the unchecked items should change
783	    response = api_client.post(
784	        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
785	        headers=unique_user.token,
786	    )
787	    utils.assert_deserialize(response, 200)
788	
789	    response = api_client.get(
790	        api_routes.households_shopping_lists_item_id(shopping_list.id),
791	        headers=unique_user.token,
792	    )
793	    shopping_list_json = utils.assert_deserialize(response, 200)
794	    assert len(shopping_list_json["listItems"]) == len(recipe.recipe_ingredient)
795	    for item in shopping_list_json["listItems"]:
796	        if item["id"] == checked_item["id"]:
797	            assert item["checked"]
798	            assert item["quantity"] == 2
799	            assert item["recipeReferences"][0]["recipeScale"] == 2
800	        else:
801	            assert not item["checked"]
802	            assert item["quantity"] == 1
803	           
... [3728 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_household_tests/test_group_shopping_lists.py",
 "offset": 1080,
 "limit": 470
}
````
<details><summary>result, 18507 chars</summary>

````
1080	        assert len(refs) == 1
1081	
1082	        # base recipe quantity is 1
1083	        assert refs[0]["recipeQuantity"] == 1
1084	
1085	        # scale was unspecified, which defaults to 1
1086	        assert refs[0]["recipeScale"] == 1
1087	
1088	    recipe_scale = round(random.uniform(1, 10), 5)
1089	    payload = utils.jsonify(
1090	        [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=recipe_scale).model_dump()]
1091	    )
1092	
1093	    response = api_client.post(
1094	        api_routes.households_shopping_lists_item_id_recipe(sample_list.id),
1095	        headers=unique_user.token,
1096	        json=payload,
1097	    )
1098	
1099	    response = api_client.get(
1100	        api_routes.households_shopping_lists_item_id(sample_list.id),
1101	        headers=unique_user.token,
1102	    )
1103	    as_json = utils.assert_deserialize(response, 200)
1104	
1105	    assert len(as_json["recipeReferences"]) == 1
1106	    assert as_json["recipeReferences"][0]["recipeQuantity"] == 1 + recipe_scale
1107	
1108	    for item in as_json["listItems"]:
1109	        assert item["quantity"] == 1 + recipe_scale
1110	        refs = item["recipeReferences"]
1111	
1112	        assert len(refs) == 1
1113	        assert refs[0]["recipeQuantity"] == 1
1114	        assert refs[0]["recipeScale"] == 1 + recipe_scale
1115	
1116	
1117	def test_shopping_list_add_recipe_scale_merges_duplicate_foods(
1118	    api_client: TestClient,
1119	    unique_user: TestUser,
1120	    shopping_list: ShoppingListOut,
1121	):
1122	    database = unique_user.repos
1123	    food = database.ingredient_foods.create(IngredientFoodSave(name=random_string(10), group_id=unique_user.group_id))
1124	    recipe: RecipeOut = database.recipes.create(
1125	        RecipeDraft(
1126	            name=random_string(10),
1127	            user_id=unique_user.user_id,
1128	            group_id=unique_user.group_id,
1129	            recipe_ingredient=[
1130	                RecipeIngredient(note="batter", food=food, quantity=1),
1131	                RecipeIngredient(note="topping", food=food, quantity=2),
1132	            ],
1133	        )
1134	    )
1135	
1136	    response = api_client.post(
1137	        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
1138	        json=utils.jsonify(
1139	            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=2).model_dump()]
1140	        ),
1141	        headers=unique_user.token,
1142	 
... [16007 more characters]
````
</details>

**11. Bash** 
````
grep -n "^def test\|^@" tests/integration_tests/user_household_tests/test_group_shopping_lists.py; wc -l tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -rn "recipe_scale\|recipe_quantity\|recipeQuantity\|recipeScale" tests/integration_tests/user_household_tests/test_group_shopping_list_items.py | head
````
<details><summary>result, 2243 chars</summary>

````
22:def test_shopping_lists_get_all(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
35:def test_shopping_lists_create_one(api_client: TestClient, unique_user: TestUser):
49:def test_shopping_lists_get_one(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
67:def test_shopping_lists_update_one(
97:def test_shopping_lists_delete_one(
115:def test_shopping_lists_add_recipe(
177:def test_shopping_lists_add_recipes(
249:def test_shopping_lists_add_nested_recipe_ingredients(
364:@pytest.mark.parametrize("is_private_household", [True, False])
365:@pytest.mark.parametrize("household_lock_recipe_edits", [True, False])
366:def test_shopping_lists_add_cross_household_recipe(
425:def test_shopping_lists_add_one_with_zero_quantity(
487:def test_shopping_lists_add_custom_recipe_items(
540:def test_shopping_list_ref_removes_itself(
581:def test_shopping_list_recipe_refs_restored_when_unchecked(
679:def test_shopping_list_nested_recipe_refs_restored_when_unchecked(
751:def test_shopping_list_remove_recipe_ignores_checked_items(
830:@pytest.mark.parametrize("add_order", [(0, 1), (1, 0)])
831:@pytest.mark.parametrize("removed", [0, 1])
832:def test_shopping_list_remove_recipe_merged_across_units(
890:def test_shopping_lists_add_recipe_with_merge(
972:def test_shopping_lists_add_recipes_with_merge(
1051:def test_shopping_list_add_recipe_scale(
1117:def test_shopping_list_add_recipe_scale_merges_duplicate_foods(
1162:def test_shopping_lists_remove_recipe(
1226:def test_shopping_lists_remove_recipe_multiple_quantity(
1281:def test_shopping_list_remove_recipe_scale(
1352:def test_recipe_decrement_max(
1427:def test_recipe_manipulation_with_zero_quantities(
1543:def test_shopping_list_extras(
1583:def test_modify_shopping_list_items_updates_shopping_list(
1641:def test_bulk_modify_shopping_list_items_updates_shopping_list(
1709:def test_shopping_lists_add_recipe_on_hand_food(
1774:def test_shopping_lists_add_recipe_from_other_group_is_rejected(
1813:@pytest.mark.parametrize("use_bulk_route", [False, True])
1814:def test_shopping_list_item_update_without_recipe_refs_keeps_them(
1855 tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
</details>

I'm removing the route and the code behind it, then updating the tests and spec to match.


**12. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(p, old, new, n=1):
    s = open(p).read()
    assert s.count(old) == n, (p, old, s.count(old))
    open(p, "w").write(s.replace(old, new))
def cut(p, start, end):
    s = open(p).read()
    a, b = s.index(start), s.index(end) if end else len(s)
    open(p, "w").write(s[:a] + s[b:])

svc = "mealie/services/household_services/shopping_lists.py"
cut(svc, "    def remove_recipe_ingredients_from_list(", "    def create_one_list(")
sub(svc, "    ShoppingListItemRecipeRefOut,\n", "")
ctl = "mealie/routes/households/controller_shopping_lists.py"
s = open(ctl).read()
open(ctl, "w").write(s[:s.index('\n    @router.post("/{item_id}/recipe/{recipe_id}/delete"')])
sub(ctl, "    ShoppingListRemoveRecipeParams,\n", "")
sch = "mealie/schema/household/group_shopping_list.py"
sub(sch, "\n\nclass ShoppingListRemoveRecipeParams(MealieModel):\n    recipe_decrement_quantity: float = 1\n", "")

t = "tests/integration_tests/user_household_tests/test_group_shopping_lists.py"
# checked items: adding again leaves them alone
sub(t, "def test_shopping_list_remove_recipe_ignores_checked_items(", "def test_shopping_list_add_recipe_ignores_checked_items(")
sub(t, "    # add a recipe to a list twice and check off one of its items\n", "    # add a recipe to a list twice, check off one of its items, and add it once more\n")
s = open(t).read()
a = s.index("    # remove one instance of the recipe; only the unchecked items should change")
b = s.index('@pytest.mark.parametrize("add_order"', a)
new = '''    # add the recipe once more; the checked item stays as it is and a new item takes its place
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify([ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id).model_dump()]),
        headers=unique_user.token,
    )
    shopping_list_json = utils.assert_deserialize(response, 200)
    assert len(shopping_list_json["listItems"]) == len(recipe.recipe_ingredient) + 1

    item = next(i for i in shopping_list_json["listItems"] if i["id"] == checked_item["id"])
    assert item["checked"]
    assert item["quantity"] == 2
    assert item["recipeReferences"][0]["recipeScale"] == 2


'''
s = s[:a] + new + s[b:]

# merged across units: keep the check of the converted per-recipe quantities
a = s.index('@pytest.mark.parametrize("removed", [0, 1])')
s = s[:a] + s[a:].replace('@pytest.mark.parametrize("removed", [0, 1])\n', "", 1)
s = s.replace("def test_shopping_list_remove_recipe_merged_across_units(", "def test_shopping_list_add_recipes_merged_across_units(")
s = s.replace("    add_order: tuple[int, int],\n    removed: int,\n", "    add_order: tuple[int, int],\n")
a = s.index("    utils.assert_deserialize(response, 200)\n\n    def remove_recipe(index")
b = s.index("def test_shopping_lists_add_recipe_with_merge(")
new = '''    items = utils.assert_deserialize(response, 200)["listItems"]

    # the item and each recipe's share are
... [1793 more characters]
````
<details><summary>result, 1218 chars</summary>

````
18:from tests.utils.factories import random_int, random_string
70:    sample_list = random.choice(shopping_lists)
100:    sample_list = random.choice(shopping_lists)
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/group_shopping_list.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/household_services/shopping_lists.py
 M spec/product/cooking/shopping-lists/general.md
 M spec/product/cooking/shopping-lists/recipes-on-lists.md
 M tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
</details>