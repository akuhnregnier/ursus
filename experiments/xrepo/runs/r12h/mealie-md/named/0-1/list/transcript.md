# 0-1 / list


**1. Bash** 
````
git status && git log --oneline -5 && cat spec/README.md && ls spec spec/* ci && cat ci/check-spec.sh && grep -rniE "recipe_id\}/delete|remove_recipe|recipe.*delete|/delete" mealie tests spec frontend/app --include=* -I | grep -iE "shopping|list|recipe_ref|spec/" | head -80
````
<details><summary>result, 1949 chars</summary>

````
<persisted-output>
Output too large (820.8KB). Full output saved to: /root/.claude/projects/-work-mealie/52fb5bd5-b576-4541-a3a7-9f0caed7e298/tool-results/boz3a9rxu.txt

Preview (first 2KB):
On branch list-change
nothing to commit, working tree clean
a4ae964 fix!: refuse to delete a user who still owns recipes
55a2ffb Start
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

...
</persisted-output>
````
</details>

**2. Bash** 
````
cat spec/README.md; ls -R spec ci; cat ci/check-spec.sh
````
<details><summary>result, 19872 chars</summary>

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
... [17372 more characters]
````
</details>

**3. Bash** 
````
grep -rniE "remove_recipe|recipe.*/delete|RemoveRecipe|removeRecipe|recipe_id/delete|ShoppingListRemove|recipeDelete" mealie tests spec frontend/app dev docs/docs --exclude=*.json --exclude=*.js --exclude-dir=node_modules
````
<details><summary>result, 7528 chars</summary>

````
mealie/schema/household/__init__.py:40:    ShoppingListRemoveRecipeParams,
mealie/schema/household/__init__.py:109:    "ShoppingListRemoveRecipeParams",
grep: mealie/schema/household/__pycache__/group_shopping_list.cpython-314.pyc: binary file matches
grep: mealie/schema/household/__pycache__/__init__.cpython-314.pyc: binary file matches
mealie/schema/household/group_shopping_list.py:269:class ShoppingListRemoveRecipeParams(MealieModel):
grep: mealie/services/household_services/__pycache__/shopping_lists.cpython-314.pyc: binary file matches
mealie/services/household_services/shopping_lists.py:613:    def remove_recipe_ingredients_from_list(
grep: mealie/routes/households/__pycache__/controller_shopping_lists.cpython-314.pyc: binary file matches
mealie/routes/households/controller_shopping_lists.py:23:    ShoppingListRemoveRecipeParams,
mealie/routes/households/controller_shopping_lists.py:284:    @router.post("/{item_id}/recipe/{recipe_id}/delete", response_model=ShoppingListOut)
mealie/routes/households/controller_shopping_lists.py:285:    def remove_recipe_ingredients_from_list(
mealie/routes/households/controller_shopping_lists.py:286:        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListRemoveRecipeParams | None = None
mealie/routes/households/controller_shopping_lists.py:288:        shopping_list, items = self.service.remove_recipe_ingredients_from_list(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:751:def test_shopping_list_remove_recipe_ignores_checked_items(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:832:def test_shopping_list_remove_recipe_merged_across_units(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:872:    def remove_recipe(index: int) -> list[dict]:
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:881:    items = remove_recipe(removed)
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:887:    assert remove_recipe(kept) == []
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1162:def test_shopping_lists_remove_recipe(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1226:def test_shopping_lists_remove_recipe_multiple_quantity(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1301:def test_shopping_list_remove_recipe_scale(
tests/utils/api_routes/__init__.py:172:recipes_bulk_actions_delete = "/api/recipes/bulk-actions/dele
... [5028 more characters]
````
</details>

**4. Bash** 
````
cat mealie/services/household_services/shopping_lists.py; sed -n 180,340p mealie/routes/households/controller_shopping_lists.py; sed -n 1,60p mealie/routes/households/controller_shopping_lists.py; sed -n 230,300p mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 2190 chars</summary>

````
<persisted-output>
Output too large (39KB). Full output saved to: /root/.claude/projects/-work-mealie/52fb5bd5-b576-4541-a3a7-9f0caed7e298/tool-results/bdpy5v185.txt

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
cat spec/product/cooking/shopping-lists/recipes-on-lists.md; cat spec/product/cooking/shopping-lists/general.md spec/product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 29242 chars</summary>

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

Verified by: integration test (test_shopping_list_remove_recipe_ignores_checked_items, test_shopping_list_remove_recipe_merged_across_units, test_shopping_lists_remove_recipe)

#### A list shows a recipe while unchecked items draw on it

After items change, a recipe that no unchecked item records leaves the list.
Unchecking an item brings its recipes back.
Deleting a recipe removes its records from lists and items; the items stay.

Verified by: integration test (test_shopping_list_nested_recipe_refs_restored_when_unchecked, test_shopping_list_recipe_refs_restored_when_unchecked, test_shopping_list_ref
... [26742 more characters]
````
</details>

**6. Bash** 
````
cat spec/product/general.md spec/product/cooking/general.md spec/product/cooking/foods-units-labels/stored-data-and-api.md spec/technical/code.md spec/technical/web-app.md spec/technical/stored-data.md spec/technical/database.md spec/technical/queries.md; grep -rniE "recipes-on-lists|(take|taken|taking|remov)[a-z]*.{0,80}(recipe|list)|recipe.{0,80}(take|taken|remov)|share" spec --include=*.md | grep -iE "list|shopping"
````
<details><summary>result, 2185 chars</summary>

````
<persisted-output>
Output too large (58.8KB). Full output saved to: /root/.claude/projects/-work-mealie/52fb5bd5-b576-4541-a3a7-9f0caed7e298/tool-results/bmusuwz9u.txt

Preview (first 2KB):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

Verified by: integration test (test_copy_mealplan_is_household_scoped, test_notifier_update_cannot_move_household)

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

Verified by: integration test

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

Verified by: integration test

#### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

Verified by: integration test

#### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

Verified by: end-to-end test

...
</persisted-output>
````
</details>

**7. Bash** 
````
sed -n 700,1420p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -rn "recipe_id}/delete\|_recipe_recipe_id_delete\|ShoppingListRemoveRecipe\|recipe_decrement\|recipeDecrement\|recipe/{\|_delete(.*recipe" tests mealie dev docs --include=*.py --include=*.md --include=*.yml --include=*.sh
````
<details><summary>result, 2153 chars</summary>

````
<persisted-output>
Output too large (31KB). Full output saved to: /root/.claude/projects/-work-mealie/52fb5bd5-b576-4541-a3a7-9f0caed7e298/tool-results/butinsq77.txt

Preview (first 2KB):
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                RecipeIngredient(note=food_a.name, food=food_a, quantity=3),
                RecipeIngredient(note="nested recipe b", referenced_recipe=recipe_b),
            ],
        )
    )

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify([ShoppingListAddRecipeParamsBulk(recipe_id=recipe_a.id).model_dump()]),
        headers=unique_user.token,
    )
    utils.assert_deserialize(response, 200)

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
    shopping_list_json = utils.assert_deserialize(response, 200)
    assert len(shopping_list_json["listItems"]) == 2

    # check off and uncheck every item; only the recipe that was added to the list should be restored
    for checked in [True, False]:
        for item in shopping_list_json["listItems"]:
            item["checked"] = checked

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
        assert len(shopping_list_json["listItems"]) == 2
        for item in shopping_list_json["listItems"]:
            assert item["checked"] == checked
            assert len(item["recipeReferences"]) == 1

    refs = shopping_list_json["recipeReferences"]
    assert len(refs) == 1
    assert refs[0]["recipeId"] == str(recipe_a.id)
    assert refs[0]["recipeQuantity"] == 1


...
</persisted-output>
````
</details>

**8. Bash** 
````
cat mealie/services/household_services/shopping_lists.py | sed -n 40,340p
````
<details><summary>result, 13727 chars</summary>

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
         
... [11227 more characters]
````
</details>

**9. Bash** 
````
sed -n 340,720p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 15860 chars</summary>

````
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

        # consolidate items to be created
        consolidated_update_items: list[ShoppingListItemUpdateBulk] = []
        delete_items: set[UUID4] = set()
        seen_update_ids: set[UUID4] = set()
        for update_item in update_items:
            # if the same item appears multiple times in one request, ignore all but the first instance
            if update_item.id in seen_update_ids:
                continue

            seen_update_ids.add(update_item.id)

            merged = False
            for i, filtered_item in enumerate(consolidated_update_items):
                if not self.can_merge(update_item, filtered_item):
                    continue

                consolidated_update_items[i] = self.merge_items(update_item, filtered_item).cast(
                    ShoppingListItemUpdateBulk, id=filtered_item.id
                )
                delete_items.add(update_item.id)
                merged = True
                break

            if not merged:
                consolidated_update_items.append(update_item)

        update_items = consolidated_update_items

        # check to see if we can merge into any existing items
        filtered_update_items: list[ShoppingListItemUpdateBulk] = []
        existing_items_map: dict[UUID4, list[ShoppingListItemOut]] = {}
        for update_item in update_items:
  
... [13360 more characters]
````
</details>

**10. Bash** 
````
sed -n 180,340p mealie/routes/households/controller_shopping_lists.py; sed -n 230,300p mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 6778 chars</summary>

````
        response = self.repo.page_all(
            pagination=q,
            override=ShoppingListSummary,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=ShoppingListOut, status_code=201)
    def create_one(self, data: ShoppingListCreate):
        shopping_list = self.service.create_one_list(data, self.user.id)
        if shopping_list:
            self.publish_event(
                event_type=EventTypes.shopping_list_created,
                document_data=EventShoppingListData(operation=EventOperation.create, shopping_list_id=shopping_list.id),
                group_id=shopping_list.group_id,
                household_id=shopping_list.household_id,
                message=self.t("notifications.generic-created", name=shopping_list.name),
            )

        return shopping_list

    @router.get("/{item_id}", response_model=ShoppingListOut)
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)

    @router.put("/{item_id}", response_model=ShoppingListOut)
    def update_one(self, item_id: UUID4, data: ShoppingListUpdate):
        # The list belongs to its owner's household, so a new owner would move it to their household
        owner = self.repos.users.get_one(data.user_id)
        if owner is None or owner.household_id != self.household_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="the list owner must be a member of your household",
            )

        shopping_list = self.mixins.update_one(data, item_id)
        self.publish_event(
            event_type=EventTypes.shopping_list_updated,
            document_data=EventShoppingListData(operation=EventOperation.update, shopping_list_id=shopping_list.id),
            group_id=shopping_list.group_id,
            household_id=shopping_list.household_id,
            message=self.t("notifications.generic-updated", name=shopping_list.name),
        )

        return shopping_list

    @router.delete("/{item_id}", response_model=ShoppingListOut)
    def delete_one(self, item_id: UUID4):
        shopping_list = self.mixins.delete_one(item_id)  # type: ignore
        if shopping_list:
            self.publish_event(
                event_type=EventTypes.shopping_list_deleted,
                document_data=EventShoppingListData(operation=EventOperation.delete, shopping_list_id=shopping_list.id),
    
... [4278 more characters]
````
</details>

**11. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n "^def \|^@" $f | sed -n 1,80p; sed -n 730,900p $f
````
<details><summary>result, 8608 chars</summary>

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
1301:def test_shopping_list_remove_recipe_scale(
1372:def test_recipe_decrement_max(
1447:def test_recipe_manipulation_with_zero_quantities(
1563:def test_shopping_list_extras(
1603:def test_modify_shopping_list_items_updates_shopping_list(
1661:def test_bulk_modify_shopping_list_items_updates_shopping_list(
1729:def test_shopping_lists_add_recipe_from_other_group_is_rejected(
1768:@pytest.mark.parametrize("use_bulk_route", [False, True])
1769:def test_shopping_list_item_update_without_recipe_refs_keeps_them(
            json=shopping_list_json["listItems"],
            headers=unique_user.token,
        )
        utils.assert_deserialize(response, 200)

        response = api_client.get(
            api_routes.households_shopping_lists_item_id(shopping_list.id),
            headers=unique_user.token,
        )
        shopping_list_json = utils.assert_deserialize(response, 200)
        asse
... [6108 more characters]
````
</details>

**12. Bash** 
````
sed -n 1150,1420p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 9308 chars</summary>

````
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
        [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=2).model_dump()]
    )
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(sample_list.id),
        json=payload,
        headers=unique_user.token,
    )
    assert response.status_code == 200

    # remove one instance of the recipe
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
        headers=unique_user.token,
    )
    assert response.status_code == 200

    # get list and verify items against ingredients
    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)
    assert len(as_json["listItems"]) == len(recipe.recipe_ingredient)

    known_ingredients = {ingredient.note: ingredient for ingredient in recipe.recipe_ingredient}
    for item in as_json["listItems"]:
        assert item["note"] in known_ingredients

        ingredient = known_ingredients[item["note"]]
        assert item["quantity"] == (ingredient.quantity or 0)

    # check recipe reference was reduced to 1
    refs = as_json["recipeReferences"]
    assert len(refs) == 1
    assert refs[0]["recipeId"] == str(recipe.id)
    assert refs[0]["recipeQuantity"] == 1

    # remove the recipe again and check if the list is empty
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
        headers=unique_user.token,
    )
    assert response.status_code == 200

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserial
... [6808 more characters]
````
</details>

**13. Bash** 
````
cat spec/product/cooking/foods-units-labels/stored-data-and-api.md | sed -n 50,80p; grep -rniE "remov|taken? .*off|taking" spec | grep -iE "recipe|list|share|count|on hand" 
````
<details><summary>result, 24742 chars</summary>

````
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

#### An alias stands for its food or unit when text is matched

Where the product looks up a food or unit by a written name, the name, plural name and every alias find it, and for a unit also the abbreviation and plural abbreviation.
spec/product/general.md:413:A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name.
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirm
... [22242 more characters]
````
</details>

**14. Bash** 
````
grep -rn "recipe_id_delete\|ShoppingListRemove\|ShoppingListItemRecipeRefOut" --include=*.py mealie tests dev; f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 540,680p $f; sed -n 1372,1565p $f; sed -n 1769,1830p $f
````
<details><summary>result, 17561 chars</summary>

````
mealie/schema/household/__init__.py:29:    ShoppingListItemRecipeRefOut,
mealie/schema/household/__init__.py:40:    ShoppingListRemoveRecipeParams,
mealie/schema/household/__init__.py:98:    "ShoppingListItemRecipeRefOut",
mealie/schema/household/__init__.py:109:    "ShoppingListRemoveRecipeParams",
mealie/schema/household/group_shopping_list.py:53:class ShoppingListItemRecipeRefOut(ShoppingListItemRecipeRefUpdate, MealieOutModel):
mealie/schema/household/group_shopping_list.py:114:    recipe_references: list[ShoppingListItemRecipeRefOut] = []
mealie/schema/household/group_shopping_list.py:269:class ShoppingListRemoveRecipeParams(MealieModel):
mealie/services/household_services/shopping_lists.py:19:    ShoppingListItemRecipeRefOut,
mealie/services/household_services/shopping_lists.py:638:            refs = cast(list[ShoppingListItemRecipeRefOut], item.recipe_references)
mealie/repos/repository_factory.py:55:    ShoppingListItemRecipeRefOut,
mealie/repos/repository_factory.py:497:    ) -> HouseholdRepositoryGeneric[ShoppingListItemRecipeRefOut, ShoppingListItemRecipeReference]:
mealie/repos/repository_factory.py:502:            ShoppingListItemRecipeRefOut,
mealie/routes/households/controller_shopping_lists.py:23:    ShoppingListRemoveRecipeParams,
mealie/routes/households/controller_shopping_lists.py:286:        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListRemoveRecipeParams | None = None
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:784:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:874:            api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipes[index].id),
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1184:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1212:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1278:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1349:        api_routes.households_shopping_lists_item_id_recipe_re
... [15061 more characters]
````
</details>

**15. Bash** 
````
sed -n 100,145p spec/product/cooking/shopping-lists/recipes-on-lists.md; sed -n 190,230p spec/product/cooking/shopping-lists/web-app-pages.md; which mise; ls dev/code-generation; cat dev/code-generation/main.py; grep -rn "recipeQuantity\|recipeScale" frontend/app --include=*.vue --include=*.ts | grep -v lib/api/types
````
<details><summary>result, 14785 chars</summary>

````
#### Older single-recipe add call

The deprecated POST /lists/{id}/recipe/{recipeId} still works: its body is optional, the number of times defaults to 1, and it behaves like the call for several recipes.

Verified by: integration test

### Removing recipes in detail

POST /lists/{id}/recipe/{recipeId}/delete takes a recipe's share off the items and the list.

Verified by: integration test

#### Removal can merge and announce

The remaining items are saved like any item change, so items that are the same thing merge, and the updated and deleted items are announced.

Verified by: integration test

#### Removing a recipe that is not there

Removing a recipe that no item and no list entry records changes nothing and answers 200 with the list.

Verified by: integration test

#### Removing from an unknown list fails

The remove call for a list that does not exist or is another household's answers 500, not 404.

Verified by: integration test

#### Checked items do not hold up the count

Removing lowers the list's count even when every item of the recipe is checked and therefore keeps its quantity and record.

Verified by: integration test

#### Rounding leftovers count as zero

A quantity left within a billionth of zero after a removal, as unit conversion can leave, is treated as zero.

Verified by: integration test

### Add to List dialog for recipes

A signed-in user can choose Add to List in a recipe's menu, pick a shopping list and tick which ingredients go on it.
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


... [12285 more characters]
````
</details>

**16. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

def cut(path, start, end, new=""):
    s = open(path).read()
    a = s.index(start); b = s.index(end, a) if end else len(s)
    open(path, "w").write(s[:a] + new + s[b:])

p = "mealie/services/household_services/shopping_lists.py"
cut(p, "    def remove_recipe_ingredients_from_list(", "    def create_one_list(")
sub(p, "    ShoppingListItemRecipeRefOut,\n", "")

p = "mealie/routes/households/controller_shopping_lists.py"
s = open(p).read()
s = s[:s.index('    @router.post("/{item_id}/recipe/{recipe_id}/delete"')].rstrip() + "\n"
open(p, "w").write(s)
sub(p, "    ShoppingListRemoveRecipeParams,\n", "")

sub("mealie/schema/household/group_shopping_list.py", "\n\nclass ShoppingListRemoveRecipeParams(MealieModel):\n    recipe_decrement_quantity: float = 1\n", "")

# tests
p = "tests/integration_tests/user_household_tests/test_group_shopping_lists.py"
# checked items: adding again leaves them alone, unchecking raises the list's count
cut(p, "def test_shopping_list_remove_recipe_ignores_checked_items(", '@pytest.mark.parametrize("add_order"', '''def test_shopping_list_add_recipe_ignores_checked_items(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_list: ShoppingListOut,
    recipe_ingredient_only: RecipeOut,
):
    recipe = recipe_ingredient_only

    def add_recipe(times: int) -> dict:
        response = api_client.post(
            api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
            json=utils.jsonify(
                [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=times).model_dump()]
            ),
            headers=unique_user.token,
        )
        return utils.assert_deserialize(response, 200)

    # add a recipe to a list twice and check off all of its items
    items = add_recipe(2)["listItems"]
    for item in items:
        item["checked"] = True
    response = api_client.put(api_routes.households_shopping_items, json=items, headers=unique_user.token)
    utils.assert_deserialize(response, 200)

    # adding the recipe again leaves the checked items alone
    shopping_list_json = add_recipe(1)
    checked_items = [item for item in shopping_list_json["listItems"] if item["checked"]]
    assert len(checked_items) == len(recipe.recipe_ingredient)
    for item in checked_items:
        assert item["quantity"] == 2
        assert item["recipeReferences"][0]["recipeScale"] == 2

    refs = shopping_list_json["recipeReferences"]
    assert len(refs) == 1
    assert refs[0]["recipeQuantity"] == 1

    # unchecking an item counts it again and raises the recipe's count
    checked_item = checked_items[0]
    checked_item["checked"] = False
    response = api_client.put(
        api_routes.households_shopping_items_item_id(checked_item["id"]),
        json=checked_
... [4401 more characters]
````
<details><summary>result, 4639 chars</summary>

````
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
 M spec/product/cooking/foods-units-labels/stored-data-and-api.md
 M spec/product/cooking/shopping-lists/general.md
 M spec/product/cooking/shopping-lists/lists-and-items.md
 M spec/product/cooking/shopping-lists/recipes-on-lists.md
 M tests/integration_tests/user_household_tests/test_group_shopping_lists.py
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.25ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
712 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used 
... [2139 more characters]
````
</details>

**17. Bash** 
````
git checkout -q mealie/schema/ && git diff --stat; python3 - <<'EOF'
for p, old in [("mealie/schema/household/__init__.py", ["    ShoppingListRemoveRecipeParams,\n", '    "ShoppingListRemoveRecipeParams",\n'])]:
    s = open(p).read()
    for o in old:
        assert s.count(o) == 1
        s = s.replace(o, "")
    open(p, "w").write(s)
EOF
git checkout -q mealie/schema/household/group_shopping_list.py 2>/dev/null
python3 - <<'EOF'
p="mealie/schema/household/group_shopping_list.py"
s=open(p).read(); o="\n\nclass ShoppingListRemoveRecipeParams(MealieModel):\n    recipe_decrement_quantity: float = 1\n"
assert o in s; open(p,"w").write(s.replace(o,""))
EOF
PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -5; git status --short; git diff --stat; git diff tests/utils mealie/schema
````
<details><summary>result, 4105 chars</summary>

````
 .../routes/households/controller_shopping_lists.py |  12 -
 .../services/household_services/shopping_lists.py  |  94 -----
 .../foods-units-labels/stored-data-and-api.md      |   2 +-
 spec/product/cooking/shopping-lists/general.md     |   6 +-
 .../cooking/shopping-lists/lists-and-items.md      |   2 +-
 .../cooking/shopping-lists/recipes-on-lists.md     |  50 +--
 .../test_group_shopping_lists.py                   | 377 +++------------------
 7 files changed, 48 insertions(+), 495 deletions(-)
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
[01/01/27 17:18:19] INFO     Generating pytest routes...              main.py:54
[01/01/27 17:18:20] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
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
 .../routes/households/controller_shopping_lists.py |  12 -
 mealie/schema/household/__init__.py                |   2 -
 mealie/schema/household/group_shopping_list.py     |   4 -
 .../services/household_services/shopping_lists.py  |  94 -----
 .../foods-units-labels/stored-data-and-api.md      |   2 +-
 spec/product/cooking/shopping-lists/general.md     |   6 +-
 .../cooking/shopping-lists/lists-and-items.md      |   2 +-
 .../cooking/shopping-lists/recipes-on-lists.md     |  50 +--
 .../test_group_shopping_lists.py                   | 377 +++------------------
 tests/utils/api_routes/__init__.py                 |   5 -
 10 files changed, 48 insertions(+), 506 deletions(-)
diff --git a/mealie/schema/household/__init__.py b/mealie/schema/household/__init__.py
index 7e1ac90..a0e838f 100644
--- a/mealie/schema/household/__init__.py
+++ b/mealie/schema/household/__init__.py
@@ -37,7 +37,6 @@ from .group_shopping_list import (
     ShoppingListOut,
     ShoppingListPagination,
     ShoppingListRecipeRefOut,
-    ShoppingListRemoveR
... [1605 more characters]
````
</details>

**18. Bash** 
````
uv run --frozen ruff format --check mealie tests | tail -3; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie/services/household_services/shopping_lists.py mealie/routes/households/controller_shopping_lists.py 2>&1 | tail -3; files=$(grep -rlE "shopping" tests --include=test_*.py); echo $files | wc -w; uv run --frozen pytest -q -p no:logging -n 2 $files 2>&1 | tail -15; grep -rnE "remove_recipe|recipe_id_delete|recipeDecrement|recipe_decrement|RemoveRecipe" mealie tests spec docs dev --include=*.py --include=*.md; grep -n "^def test_add_recipe_with_zero" -A95 tests/integration_tests/user_household_tests/test_group_shopping_lists.py | tail -20
````
<details><summary>result, 3391 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.37ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
712 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 2 source files
16
[INFO|migration|L611] 2027-01-01T17:18:38: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T17:18:38: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T17:18:38: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:18:38: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T17:18:38: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T17:18:38: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T17:18:38: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T17:18:38: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T17:18:38: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T17:18:38: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:18:38: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:18:38: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:18:38: Database contains
... [891 more characters]
````
</details>

**19. Bash** 
````
files=$(grep -rlE "shopping" tests --include=test_*.py); uv run --frozen pytest -q -p no:logging -n 2 $files > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/t.log | tail -15; sed -n '/def test_add_recipe_with_zero/,/^def test_shopping_list_extras/p' tests/integration_tests/user_household_tests/test_group_shopping_lists.py | tail -15; git diff spec
````
<details><summary>result, 7917 chars</summary>

````
0
            continue

        assert item.quantity == 0

        recipe_ref = item.recipe_references[0]
        assert recipe_ref.recipe_scale == 2

        found = True
        break

    if not found:
        raise Exception("Did not find item with no quantity in shopping list")


def test_shopping_list_extras(
diff --git a/spec/product/cooking/foods-units-labels/stored-data-and-api.md b/spec/product/cooking/foods-units-labels/stored-data-and-api.md
index 1a3c5c2..9768e38 100644
--- a/spec/product/cooking/foods-units-labels/stored-data-and-api.md
+++ b/spec/product/cooking/foods-units-labels/stored-data-and-api.md
@@ -65,7 +65,7 @@ A food lists the households of the group that have it on hand, and the mark coun
 Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand; ingredients selected explicitly are added all the same.
 Recipe suggestions can count the foods on hand as available.
 
-Verified by: integration test (test_shopping_lists_remove_recipe_multiple_quantity)
+Verified by: integration test (test_shopping_lists_add_recipe_skips_on_hand_foods)
 
 #### A new unit with a well-known name gets its standard measure
 
diff --git a/spec/product/cooking/shopping-lists/general.md b/spec/product/cooking/shopping-lists/general.md
index 27b1cbd..9aaa0c4 100644
--- a/spec/product/cooking/shopping-lists/general.md
+++ b/spec/product/cooking/shopping-lists/general.md
@@ -29,20 +29,20 @@ Verified by: integration test
 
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
 
-A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the li
... [5417 more characters]
````
</details>

**20. Bash** 
````
grep -av "^\[" /tmp/t.log | tail -8; git commit -qam 'feat!: remove the call that takes a recipe off a shopping list

People delete or check off the items instead. The numbers of the removal
confused them.

BREAKING CHANGE: POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete
no longer exists. The web app still calls it. A separate change updates the web app.
````
<details><summary>result, 572 chars</summary>

````
Installed 1 package in 1ms
bringing up nodes...
bringing up nodes...

........................................................................ [ 28%]
........................................................................ [ 56%]
........................................................................ [ 84%]
.........................................                                [100%]
🔍 5 Total (in 6ms) 🔗 3 Unique ✅ 3 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
check 0
````
</details>

I removed `POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete` and the server code that only served it, and committed it on this branch as a breaking change. The 16 test files that mention shopping pass (257 tests), as do ruff and the spec check. I ran mypy on the changed service and controller only, and did not run the full test suite.

**Until the web app change lands**
- The minus button on a list's linked recipes, and the web app's other remove-recipe action, still call this endpoint and will fail. If the two changes ship separately, release them together.
- `spec/product/cooking/shopping-lists/web-app-pages.md` still describes the minus button. I left it for the web app change, so that sentence is wrong for now.
- The generated `frontend/app/lib/api/types/household.ts` still has `ShoppingListRemoveRecipeParams`, because I didn't touch the frontend.

**Still possible:** adding a recipe a negative number of times still lowers matching items and the list's count. It is part of adding, which you asked me to keep. If taking recipes off should be impossible altogether, that needs its own change.

**Tests**
- I deleted the tests that only covered removal.
- Some removal tests also proved behaviour that stays: leaving out foods on hand, leaving checked items alone, merging across units and zero quantities. I rewrote or trimmed those to prove it by adding recipes only.

**Spec**
- **What's gone:** the rule "Removing a recipe takes its share off the items" and the section "Removing recipes in detail".
- **What's reworded:** "Recipes on lists", "Numbers are not range-checked", "Calls on a list answer with the whole list" and "Checked items stay as they are" no longer mention removal.
- **Decisions and verification:** no decisions or kinds of verification changed. Some entries now name the rewritten tests, and there is nothing new to check by hand.
