# 0-1 / list


**1. Bash** 
````
git status && git log --oneline | head -5 && cat spec/README.md && ls spec spec/* ci && cat CONTRIBUTING.md | sed -n '/Writing Style/,+30p'
````
<details><summary>result, 12725 chars</summary>

````
On branch list-change
nothing to commit, working tree clean
02242bf feat!: refuse to delete a user who owns recipes
ce7e78b feat!: always append when you copy a part of the meal plan
1c55636 feat!: remove creating a recipe from an export zip
17a4985 Start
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
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored
... [10225 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "remove_recipe|recipe/\\{recipe_id\\}/delete|RemoveRecipe|ShoppingListRemove|recipe_delete|delete_recipe_ingredients|recipe_decrement|recipeDecrementQuantity|recipe_scale",
 "output_mode": "content",
 "glob": "!frontend/app/lang/**"
}
````
<details><summary>result, 15645 chars</summary>

````
frontend/app/lib/api/types/household.ts:755:export interface ShoppingListRemoveRecipeParams {
frontend/app/lib/api/types/household.ts:756:  recipeDecrementQuantity?: number;
frontend/app/lib/api/user/group-recipe-actions.ts:17:    return await this.requests.post(routes.groupRecipeActionsIdTriggerRecipeSlug(id, recipeSlug), { recipe_scale: recipeScale });
frontend/app/lib/api/user/group-shopping-lists.ts:20:  shoppingListIdRemoveRecipe: (id: string, recipeId: string) => `${prefix}/households/shopping/lists/${id}/recipe/${recipeId}/delete`,
frontend/app/lib/api/user/group-shopping-lists.ts:36:  async removeRecipe(itemId: string, recipeId: string, recipeDecrementQuantity = 1) {
frontend/app/lib/api/user/group-shopping-lists.ts:37:    return await this.requests.post(routes.shoppingListIdRemoveRecipe(itemId, recipeId), { recipeDecrementQuantity });
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py:366:        sa.Column("recipe_deleted", sa.Boolean(), nullable=False),
mealie/alembic/versions/2022-11-22-03.42.45_167eb69066ad_add_recipe_scale_to_shopping_list_item_.py:1:"""add recipe_scale to shopping list item ref
mealie/alembic/versions/2022-11-22-03.42.45_167eb69066ad_add_recipe_scale_to_shopping_list_item_.py:22:    op.add_column("shopping_list_item_recipe_reference", sa.Column("recipe_scale", sa.Float(), nullable=True))
mealie/alembic/versions/2022-11-22-03.42.45_167eb69066ad_add_recipe_scale_to_shopping_list_item_.py:23:    op.execute("UPDATE shopping_list_item_recipe_reference SET recipe_scale = 1")
mealie/alembic/versions/2022-11-22-03.42.45_167eb69066ad_add_recipe_scale_to_shopping_list_item_.py:29:    op.drop_column("shopping_list_item_recipe_reference", "recipe_scale")
mealie/alembic/versions/2023-01-21-16.54.44_165d943c64ee_add_related_user_to_mealplan.py:29:        batch_op.alter_column("recipe_scale", existing_type=sa.FLOAT(), nullable=False)
mealie/alembic/versions/2023-01-21-16.54.44_165d943c64ee_add_related_user_to_mealplan.py:37:        batch_op.alter_column("recipe_scale", existing_type=sa.FLOAT(), nullable=True)
mealie/alembic/versions/2026-10-12-00.00.00_a8f3b2c1d4e5_add_recipe_scale_to_meal_plan.py:1:"""add recipe_scale to group_meal_plans
mealie/alembic/versions/2026-10-12-00.00.00_a8f3b2c1d4e5_add_recipe_scale_to_meal_plan.py:23:                "recipe_scale",
mealie/alembic/versions/2026-10-12-00.00.00_a8f3b2c1d4e5_add_recipe_scale_to_meal_plan.py:33:        batch_op.drop_column("recipe_scale")
mealie/db/models/hou
... [13145 more characters]
````
</details>

**3. Bash** 
````
cat mealie/services/household_services/shopping_lists.py; sed -n 1,60p mealie/routes/households/controller_shopping_lists.py; sed -n 200,320p mealie/routes/households/controller_shopping_lists.py; sed -n 230,290p mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (38.2KB). Full output saved to: /root/.claude/projects/-work-mealie/cbce3024-25b5-4236-b055-b29e53ddfa43/tool-results/bzvl4vl19.txt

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

**4. Bash** 
````
grep -rniE "recipe.*(shopping list|list)|shopping|taken? off|take.*off" spec --include=*.md | grep -vi "README" ; ls -R spec/product; cat ci/check-spec.sh
````
<details><summary>result, 2101 chars</summary>

````
<persisted-output>
Output too large (38.7KB). Full output saved to: /root/.claude/projects/-work-mealie/cbce3024-25b5-4236-b055-b29e53ddfa43/tool-results/bywjhr6va.txt

Preview (first 2KB):
spec/technical/web-app.md:21:### Recipe filtering has one list of fields
spec/technical/web-app.md:23:Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
spec/product/general.md:5:A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
spec/product/general.md:14:Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
spec/product/general.md:259:The calls for single shopping list items and for many recipes at once are older and send more.
spec/product/accounts/administration/scheduled-tasks.md:24:#### A daily task keeps at most 100 checked items per shopping list
spec/product/accounts/administration/scheduled-tasks.md:26:Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.
spec/product/accounts/users/registration.md:125:Creating a group asks for a group name, which may not be blank or taken ("group name is taken"), and offers to keep recipes private and to add example data, both unticked.
spec/product/accounts/users/accounts-and-profiles.md:143:The profile page greets the person by full name and shows the household's numbers of recipes, categories, tags and tools as cards that link to those lists.
spec/product/accounts/users/accounts-and-profiles.md:163:The settings page lets a person choose recipes (default), meal planner or shopping lists as the page shown after sign-in.
spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:180:The categories, tags and tools parameters of the recipe list accept ids or slugs, several of each.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:59:Deleting a category, tag or tool takes it off every recipe; the recipes stay.
...
</persisted-output>
````
</details>

**5. Bash** 
````
cat mealie/services/household_services/shopping_lists.py | sed -n 40,420p
````
<details><summary>result, 17289 chars</summary>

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
         
... [14789 more characters]
````
</details>

**6. Bash** 
````
sed -n 420,760p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 12296 chars</summary>

````
            if merged:
                continue

            # update or delete the item
            if update_item.quantity < 0:
                delete_items.add(update_item.id)
                continue

            filtered_update_items.append(update_item)

        updated_items = cast(
            list[ShoppingListItemOut],
            self.list_items.update_many(filtered_update_items) if filtered_update_items else [],  # type: ignore
        )

        deleted_items = cast(
            list[ShoppingListItemOut],
            self.list_items.delete_many(delete_items) if delete_items else [],  # type: ignore
        )

        for list_id in {item.shopping_list_id for item in updated_items + deleted_items}:
            self.remove_unused_recipe_references(list_id)

        for list_id, recipe_ids in recipe_ids_to_restore.items():
            self.restore_recipe_references(list_id, recipe_ids)

        return ShoppingListItemsCollectionOut(
            created_items=[], updated_items=updated_items, deleted_items=deleted_items
        )

    def bulk_delete_items(self, delete_items: list[UUID4]) -> ShoppingListItemsCollectionOut:
        deleted_items = cast(
            list[ShoppingListItemOut],
            self.list_items.delete_many(set(delete_items)) if delete_items else [],  # type: ignore
        )

        for list_id in {item.shopping_list_id for item in deleted_items}:
            self.remove_unused_recipe_references(list_id)

        return ShoppingListItemsCollectionOut(created_items=[], updated_items=[], deleted_items=deleted_items)

    def get_shopping_list_items_from_recipe(
        self,
        list_id: UUID4,
        recipe_id: UUID4,
        scale: float = 1,
        recipe_ingredients: list[RecipeIngredient] | None = None,
        skip_on_hand: bool | None = None,
    ) -> list[ShoppingListItemCreate]:
        """Generates a list of new list items based on a recipe"""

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
        for ingredient in recip
... [9796 more characters]
````
</details>

**7. Bash** 
````
sed -n 1,80p mealie/routes/households/controller_shopping_lists.py; sed -n 240,320p mealie/routes/households/controller_shopping_lists.py; sed -n 240,290p mealie/schema/household/group_shopping_list.py; cat ci/check-spec.sh; ls -R spec/product
````
<details><summary>result, 15923 chars</summary>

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
... [13423 more characters]
````
</details>

**8. Bash** 
````
ls -R spec/product/cooking; grep -rniE "shopping[ -]list" spec --include=*.md -l
````
<details><summary>result, 2500 chars</summary>

````
spec/product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

spec/product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

spec/product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

spec/product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

spec/product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

spec/product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

spec/product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

spec/product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

spec/product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

spec/product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

spec/product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md
spec/product/general.md
spec/product/accounts/administration/scheduled-tasks.md
spec/product/accounts/users/accounts-and-profiles.md
spec/product/cooking/recipes/general.md
spec/product/cooking/recipes/recipe-basics/recipe-page.md
spec/product/cooking/public-access/visitors-in-the-web-app.md
spec/product/cooking/general.md
spec/product/cooking/shopping-lists/web-app-pages.md
spec/product/cooking/shopping-lists/general.md
spec/product/cooking/shopping-lists/recipes-on-lists.md
spec/product/cooking/shopping-lists/lists-and-items.md
spec/product/cooking/meal-plan/planner-pages.md
spec/product/cooking/meal-plan/general.md
spec/product/cooking/households/webhooks-notifiers-actions.md
spec/product/cooking/households/general.md
spec/product/cooking/foods-units-labels/stored-data-and-api.md
spec/product/cooking/foods-units-labels/general.md
spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
spec/product/cooking/foods-units-labels/matching-and-measures.md
spec/product/cooking/foods-units-labels/merging-and-seeding.md
````
</details>

**9. Bash** 
````
cat spec/product/cooking/shopping-lists/general.md spec/product/cooking/shopping-lists/recipes-on-lists.md
````
<details><summary>result, 9585 chars</summary>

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

Verified by: integration test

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

Verified by: integration test

### Shopping list: a household's named list of items

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.

Verified by: integration test

### Shopping list item: one thing to buy

A
... [7085 more characters]
````
</details>

**10. Bash** 
````
cat spec/product/cooking/shopping-lists/web-app-pages.md spec/product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 2083 chars</summary>

````
<persisted-output>
Output too large (30.1KB). Full output saved to: /root/.claude/projects/-work-mealie/cbce3024-25b5-4236-b055-b29e53ddfa43/tool-results/bzja2h4w3.txt

Preview (first 2KB):
# Shopping pages

## Rules

### Lists are offered by name, all at once

The overview and the Add to List dialog show lists sorted by name ascending, without paging.

Verified by: end-to-end test

### Only your own lists unless Show All is ticked

Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked.
The setting is off by default, shared by both places and remembered in the browser.

Verified by: end-to-end test

### Actions on many items or a whole list ask first

Checking all, unchecking all, deleting checked items and deleting a list each need confirmation.
Deleting a single item does not.

Verified by: integration test

### Dragging on touch screens needs a short hold

Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.

Verified by: integration test

### Item changes show before they are saved

Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.

Verified by: end-to-end test

### Shopping lists overview page

Signed-in users get a Shopping Lists page, reached from the sidebar, where they open, create, delete and reassign lists.

Verified by: end-to-end test

#### Message when there is no list

If there is no list to show, the overview says “No Shopping Lists Found”; the Show All checkbox and the create button remain.

Verified by: end-to-end test

#### A single list opens directly

When exactly one list would be shown, the overview goes straight to it.
It stays on the overview if reached through the list page's All Lists button or after Show All has been toggled.

Verified by: end-to-end test

#### Creating a list from the overview

The create button opens a dialog asking for a name.
...
</persisted-output>
````
</details>

**11. Bash** 
````
grep -rniE "remov|delet|decrement|recipe_?quantity|scale|taken|take" spec/product/general.md spec/product/cooking/general.md spec/product/cooking/households spec/product/cooking/meal-plan spec/product/cooking/recipes/general.md spec/product/cooking/recipes/recipe-basics spec/product/cooking/foods-units-labels spec/product/cooking/public-access spec/technical | grep -iE "list|shopping"; grep -rn "recipes-on-lists\|#.*recipe.*list" spec
````
<details><summary>result, 10318 chars</summary>

````
spec/product/general.md:180:A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
spec/product/cooking/general.md:65:After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
spec/product/cooking/general.md:84:### Shopping from the plan uses the planned scale
spec/product/cooking/general.md:86:Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice.
spec/product/cooking/general.md:93:Nothing added from now on changes a shopping list because an entry was changed, moved or removed; items leave or change only by a call on the list.
spec/product/cooking/general.md:107:Any new count or list of what was cooked takes no entry dated after today, and counts the same recipe at most once per household and day.
spec/product/cooking/general.md:227:Every further way of putting a recipe on a list takes a number of times above 0 and at most 20; anything else is refused with 422.
spec/product/cooking/households/webhooks-notifiers-actions.md:408:Saving, creating or deleting a notifier fetches the whole list again, so unsaved edits in other notifiers are lost.
spec/product/cooking/households/webhooks-notifiers-actions.md:440:Selected actions can be deleted together after a confirmation that lists them.
spec/product/cooking/households/members-and-invitations.md:28:In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
spec/product/cooking/households/members-and-invitations.md:134:The invitation calls only list, create and mail; there is none to change or delete a token.
spec/product/cooking/meal-plan/planner-pages.md:136:On the view page a recipe card's menu starts with "Remove from Meal Plan" and "Edit Meal Plan", followed by the recipe actions, including download, add to plan, add to list and share.
spec/product/cooking/meal-plan/planner-pages.md:291:Rules added, changed or deleted afterwards affect its recipe list only after the page is reloaded.
spec/product/cooking/meal-plan/planner-pages.md:329:The planner's overflow menu puts the recipes of all meals shown onto a shopp
... [7818 more characters]
````
</details>

**12. Bash** 
````
sed -n 740,900p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 1150,1540p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n "^def test\|remove_recipe\|households_shopping_lists_item_id_recipe_recipe_id_delete" -r tests/integration_tests tests/multitenant_tests tests/unit_tests 2>/dev/null | grep -i "shop\|recipe_recipe_id_delete\|remove_recipe"
````
<details><summary>result, 2200 chars</summary>

````
<persisted-output>
Output too large (31.9KB). Full output saved to: /root/.claude/projects/-work-mealie/cbce3024-25b5-4236-b055-b29e53ddfa43/tool-results/br893277p.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**13. Bash** 
````
sed -n 200,260p spec/product/cooking/shopping-lists/web-app-pages.md; grep -niE "recipe" spec/product/cooking/shopping-lists/web-app-pages.md spec/product/cooking/shopping-lists/lists-and-items.md; sed -n 75,100p spec/product/cooking/general.md; sed -n 220,240p spec/product/cooking/general.md; sed -n 240,265p spec/product/general.md; grep -niE "shopping|recipe/" spec/technical/*.md
````
<details><summary>result, 8819 chars</summary>

````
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

Verified by: integration test

#### Where the quick-add field sits

On small screens the add field is in a panel fixed to the bottom of the screen; on larger ones it is above the items.

Verified by: end-to-end test

#### Picking a food adds it at once

Food suggestions appear once you type.
With the options closed, picking one adds the item immediately; with them open it only fills in the food so other fields can be set before saving.

Verified by: integration test

#### Empty items are not added

Submitting with no text, food or note adds nothing.
After an item is added, the field is cleared and keeps the focus for the next one.

spec/product/cooking/shopping-lists/web-app-pages.md:84:Each list has its own page for signed-in users, showing its unchecked items by label, its checked items, its linked recipes and actions for the whole list.
spec/product/cooking/shopping-lists/web-app-pages.md:200:##
... [6319 more characters]
````
</details>

**14. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n "^def \|^@pytest\|remove\|_delete\|Decrement" $f | sed -n 1,200p
````
<details><summary>result, 4225 chars</summary>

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
613:    # the list-level recipe ref is removed, but the checked items keep their recipe refs
679:def test_shopping_list_nested_recipe_refs_restored_when_unchecked(
751:def test_shopping_list_remove_recipe_ignores_checked_items(
782:    # remove one instance of the recipe; only the unchecked items should change
784:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
830:@pytest.mark.parametrize("add_order", [(0, 1), (1, 0)])
831:@pytest.mark.parametrize("removed", [0, 1])
832:def test_shopping_list_remove_recipe_merged_across_units(
837:    removed: int,
872:    def remove_recipe(index: int) -> list[dict]:
874:            api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipes[index].id),
880:    kept = 1 - removed
881:    items = remove_recipe(removed)
887:    assert remove_recipe(kept) == []
890:def test_shopping_lists_add_recipe_with_merge(
972:def test_shopping_lists_add_recipes_with_merge(
1051:def test_shopping_list_add_recipe_scale(
1117:def test_shopping_list_add_recipe_scale_merges_duplicate_foods(
1162:def test_shopping_lists_remove_recipe(
1182:    # remove one instance of the recipe
1184:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
1210:    # remove the recipe again and check if the list is empty
1212:        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
1226:def test_shopping_lists_remove_recipe
... [1725 more characters]
````
</details>

**15. Bash** 
````
sed -n 740,900p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 6120 chars</summary>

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
... [3620 more characters]
````
</details>

**16. Bash** 
````
sed -n 1150,1540p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 13567 chars</summary>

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
... [11067 more characters]
````
</details>

**17. Bash** 
````
git log -3 --format='--- %h%n%B' ; git show --stat HEAD~1 HEAD~2 | tail -30
grep -rniE "remov|lower|negative" spec/product/cooking/shopping-lists/lists-and-items.md
grep -rn "removeRecipe\|recipe.*/delete" frontend/app frontend/test tests/e2e docs/docs --include=*.vue --include=*.ts --include=*.md | grep -vi "/lang/" | head -20
grep -rn "_convert_recipe_quantities\|merged_across\|recipe_quantity" tests/unit_tests | head
````
<details><summary>result, 6669 chars</summary>

````
--- 02242bf
feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} now answers 409 while the user owns recipes.
detail.message gives the number of recipes. An administrator or the owner
must hand over or delete these recipes first.

Mealie does not give the recipes to a different user automatically.
People did not expect to become the owner of these recipes.

The message is in English if the request language has no translation.

BREAKING CHANGE: A client can no longer delete a user who owns recipes.

--- ce7e78b
feat!: always append when you copy a part of the meal plan

POST /api/households/mealplans/copy no longer has the modes replace and skip.
The copies always go after the entries on the target days.
The server ignores a mode that an older app sends.
The response no longer has skippedDays.

The web app changes in a separate commit.

--- 1c55636
feat!: remove creating a recipe from an export zip

POST /api/recipes/create/zip is gone, with the service code that only served
it. A recipe is taken along by pasting its JSON; a paste carries no picture.
The tests of behaviour that pasting shares now go through pasting.

The web app's zip page is removed in a change of its own. Until then each
upload there ends in the general error message.

 5 files changed, 60 insertions(+), 180 deletions(-)

commit 1c556365645e2ab8661ac542b564f66f7545c5b4
Author: Dev <dev@localhost>
Date:   Fri Jan 1 17:00:33 2027 +0000

    feat!: remove creating a recipe from an export zip
    
    POST /api/recipes/create/zip is gone, with the service code that only served
    it. A recipe is taken along by pasting its JSON; a paste carries no picture.
    The tests of behaviour that pasting shares now go through pasting.
    
    The web app's zip page is removed in a change of its own. Until then each
    upload there ends in the general error message.

 mealie/routes/recipe/recipe_crud_routes.py         |  24 -
 mealie/services/recipe/recipe_service.py           |  50 +-
 .../foods-units-labels/matching-and-measures.md    |   6 +-
 spec/product/cooking/recipes/importing/general.md  |   2 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |  19 +-
 .../importing/web-pages-and-pasted-input.md        |  10 +-
 .../recipe
... [4169 more characters]
````
</details>

**18. Bash** 
````
cat frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts; grep -rn "useUserApi\|onResponseError\|error" frontend/app/composables/api/api-client.ts | head -30; ls frontend/app/plugins; cat frontend/app/plugins/axios.ts | sed -n 1,80p; sed -n 360,432p spec/product/cooking/shopping-lists/lists-and-items.md; sed -n 395,440p spec/product/cooking/shopping-lists/lists-and-items.md; ls mealie/routes/spa; grep -n "404\|405\|api" mealie/routes/spa/__init__.py | head -20
````
<details><summary>result, 10089 chars</summary>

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
15:    let error = null;
19:      error = e;
22:    return { response, error, data: response?.data ?? null };
29:      let error = null;
31:        error = e;
34:        return { response, error, data: response?.data };
36:      return { response: null, error, data: null };
73:export const useUserApi = function (i18n?: Composer): UserApi {
__tests__
app-info.client.ts
axios.ts
dark-mode.client.ts
globals.ts
init-auth.client.ts
no-autofill.client.ts
theme.ts
import axios from "axios";
import type { InternalAxiosRequestConfig } from "axios";
import { alert } from "~/composables/use-toast";
import { readTokenCookie } from "~/composables/use-token-cookie";
import { isSafeRedirectTarget } from "~/lib/validators/redirect";

declare module "axios" {
  interface AxiosRequestConfig {
    /** Skips the toasts the interceptor raises on its own: the response message and the generic failure notice. */
    suppressAlert?: boolean;
  }
}

/** Requests that must never trigger a refresh, or a failed login would retry itself forever. */
const NO_REFRESH_PATHS = ["/api/auth/token", "/api/auth/refresh", "/api/auth/logout"];

/** A failed read shows u
... [7589 more characters]
````
</details>

**19. Bash** 
````
git show HEAD~2 -- spec | head -150
````
<details><summary>result, 7862 chars</summary>

````
commit 1c556365645e2ab8661ac542b564f66f7545c5b4
Author: Dev <dev@localhost>
Date:   Fri Jan 1 17:00:33 2027 +0000

    feat!: remove creating a recipe from an export zip
    
    POST /api/recipes/create/zip is gone, with the service code that only served
    it. A recipe is taken along by pasting its JSON; a paste carries no picture.
    The tests of behaviour that pasting shares now go through pasting.
    
    The web app's zip page is removed in a change of its own. Until then each
    upload there ends in the general error message.

diff --git a/spec/product/cooking/foods-units-labels/matching-and-measures.md b/spec/product/cooking/foods-units-labels/matching-and-measures.md
index a635576..fd89d5b 100644
--- a/spec/product/cooking/foods-units-labels/matching-and-measures.md
+++ b/spec/product/cooking/foods-units-labels/matching-and-measures.md
@@ -33,7 +33,7 @@ Verified by: integration test
 
 An exact normalized match wins; otherwise the most similar name is taken only above a similarity threshold, which each use sets for itself.
 
-Why: Uses differ in risk: a zip import demands exact matches so that distinct foods or units from another server are not merged.
+Why: Uses differ in risk: importing a Mealie export demands exact matches so that distinct foods or units from another server are not merged.
 
 Verified by: integration test
 
@@ -49,9 +49,9 @@ A shopping item's text takes a food's label from a similarity of 80 out of 100 t
 
 Verified by: integration test
 
-#### Zip imports match exactly
+#### Imports of a Mealie export match exactly
 
-When a zip import brings a food or unit unknown by id, only an exact normalized name, plural, alias or abbreviation reuses an existing one.
+When an imported Mealie export brings a food or unit unknown by id, only an exact normalized name, plural, alias or abbreviation reuses an existing one.
 
 Verified by: integration test
 
diff --git a/spec/product/cooking/recipes/importing/general.md b/spec/product/cooking/recipes/importing/general.md
index dc2f4e2..4791c69 100644
--- a/spec/product/cooking/recipes/importing/general.md
+++ b/spec/product/cooking/recipes/importing/general.md
@@ -36,7 +36,7 @@ Verified by: unit test
 ### An uploaded archive is bounded before it is unpacked
 
 Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and refuses an archive over a limit before
... [5362 more characters]
````
</details>

Now the edits. The previous removal commit described the web app's interim failure in the spec, so I'll follow that for the minus button.


**20. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new="", count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

def cut(path, start, end):
    s = open(path).read()
    a = s.index(start); b = s.index(end, a) if end else len(s)
    s = s[:a] + s[b:]
    if not end: s = s.rstrip("\n") + "\n"
    open(path, "w").write(s)

c = "mealie/routes/households/controller_shopping_lists.py"
sub(c, "    ShoppingListRemoveRecipeParams,\n")
cut(c, '\n    @router.post("/{item_id}/recipe/{recipe_id}/delete"', None)
cut("mealie/services/household_services/shopping_lists.py", "    def remove_recipe_ingredients_from_list(", "    def create_one_list(")
cut("mealie/schema/household/group_shopping_list.py", "class ShoppingListRemoveRecipeParams(MealieModel):", None)
i = "mealie/schema/household/__init__.py"
sub(i, "    ShoppingListRemoveRecipeParams,\n"); sub(i, '    "ShoppingListRemoveRecipeParams",\n')
r = "tests/utils/api_routes/__init__.py"
s = open(r).read()
s, n = re.subn(r'\n\ndef households_shopping_lists_item_id_recipe_recipe_id_delete\(item_id, recipe_id\):\n(    .*\n)+', "", s)
assert n == 1
open(r, "w").write(s)

d = "spec/product/cooking/shopping-lists/"
g = d + "general.md"
sub(g, "the number of times a recipe is added or removed have", "the number of times a recipe is added have")
sub(g, "adding or removing recipes all answer", "adding recipes all answer")
sub(g, "adding or removing recipes does not change it", "adding recipes does not change it")
p = d + "recipes-on-lists.md"
sub(p, "Putting the ingredients of recipes on a list and taking them off again.", "Putting the ingredients of recipes on a list.")
cut(p, "#### Removing a recipe takes its share off the items", "#### A list shows a recipe while")
cut(p, "### Removing recipes in detail", "### Add to List dialog for recipes")
sub(d + "web-app-pages.md", "a card for each with the times it was added, a minus button that removes it once and a plus button that adds it once more.\n",
    "a card for each with the times it was added, a plus button that adds it once more and a minus button.\nA recipe can't be taken off a list, so the minus button only shows the general error message.\n")

t = "tests/integration_tests/user_household_tests/test_group_shopping_lists.py"
# checked items stay as they are while the recipe is added: take one time off by adding -1
sub(t, "def test_shopping_list_remove_recipe_ignores_checked_items(", "def test_shopping_list_add_recipe_ignores_checked_items(")
sub(t, '''    # remove one instance of the recipe; only the unchecked items should change
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
        headers=unique_user.token,
    )
''', '''    # add the recipe a negative number of times; only the unchecked items should change
    response = api_client.post(
        api_routes.households_shopping_
... [2467 more characters]
````
<details><summary>result, 6385 chars</summary>

````
 .../routes/households/controller_shopping_lists.py |  12 -
 mealie/schema/household/__init__.py                |   2 -
 mealie/schema/household/group_shopping_list.py     |   4 -
 .../services/household_services/shopping_lists.py  |  93 ------
 spec/product/cooking/shopping-lists/general.md     |   6 +-
 .../cooking/shopping-lists/recipes-on-lists.md     |  46 +--
 .../cooking/shopping-lists/web-app-pages.md        |   3 +-
 .../test_group_shopping_lists.py                   | 343 +--------------------
 tests/utils/api_routes/__init__.py                 |   5 -
 9 files changed, 20 insertions(+), 494 deletions(-)
mealie/services/household_services/shopping_lists.py:7:from mealie.core.exceptions import UnexpectedNone
mealie/services/household_services/shopping_lists.py:19:    ShoppingListItemRecipeRefOut,
mealie/services/household_services/shopping_lists.py:480:                raise UnexpectedNone("Recipe not found")
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:18:from tests.utils.factories import random_int, random_string
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:439:    ingredient_1 = {"quantity": random_int(1, 10), "note": random_string()}
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:440:    ingredient_2 = {"quantity": random_int(1, 10), "note": random_string()}
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:896:    ingredient_1 = {"quantity": random_int(1, 10), "note": random_string()}
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:897:    ingredient_2 = {"quantity": random_int(1, 10), "note": random_string()}
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:898:    ingredient_duplicate_1 = {"quantity": random_int(1, 10), "note": random_string()}
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:900:        "quantity": random_int(1, 10),
        # TODO: remove this function in the future

        data = data or ShoppingListAddRecipeParams(recipe_increment_quantity=1)
        bulk_data = [data.cast(ShoppingListAddRecipeParamsBulk, recipe_id=recipe_id)]
        return self.add_recipe_ingredients_to_list(item_id, bulk_data)
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 3d8dcc2..e691ef6 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -482,11 +482,6 @@ def households_shopping_list
... [3885 more characters]
````
</details>

**21. Bash** 
````
sed -i '/^    ShoppingListItemRecipeRefOut,$/d' mealie/services/household_services/shopping_lists.py && uv run --frozen ruff check mealie tests && uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED" /tmp/pt.log | tail; uv run --frozen mypy mealie | tail -1; git diff spec
````
<details><summary>result, 6692 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.25ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 5ms
All checks passed!
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 2ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 4ms
Success: no issues found in 490 source files
diff --git a/spec/product/cooking/shopping-lists/general.md b/spec/product/cooking/shopping-lists/general.md
index 79fa472..54c4d4d 100644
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
 
-A checked item keeps its record of the recip
... [4192 more characters]
````
</details>

**22. Bash** 
````
tail -4 /tmp/pt.log; cat > /tmp/test_gone_tmp.py <<'EOF'
from uuid import uuid4

def test_gone(api_client, unique_user):
    r = api_client.post(f"/api/households/shopping/lists/{uuid4()}/recipe/{uuid4()}/delete", headers=unique_user.token)
    print("GONE", r.status_code, r.json())
EOF
cp /tmp/test_gone_tmp.py tests/integration_tests/test_zz_gone_tmp.py; uv run --frozen pytest -p no:logging -s -q tests/integration_tests/test_zz_gone_tmp.py 2>&1 | grep -E "GONE|passed|failed"; rm tests/integration_tests/test_zz_gone_tmp.py; git status --short
````
<details><summary>result, 857 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:11:46: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:11:46: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:11:46: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:11:46: Generating Default User
GONE 404 {'detail': 'Not Found'}
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/group_shopping_list.py
 M mealie/services/household_services/shopping_lists.py
 M spec/product/cooking/shopping-lists/general.md
 M spec/product/cooking/shopping-lists/recipes-on-lists.md
 M spec/product/cooking/shopping-lists/web-app-pages.md
 M tests/integration_tests/user_household_tests/test_group_shopping_lists.py
 M tests/utils/api_routes/__init__.py
````
</details>

**23. Bash** 
````
uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py 2>&1 | grep -E "[0-9]+ (passed|failed)|^FAILED"; git add -A && git commit -q -F - <<'EOF'
feat!: remove taking a recipe off a shopping list

POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete is gone,
with the service method and request schema that only served it. People
delete or check off the items instead, because the numbers confused them.
To add recipes works as before.

The tests of behaviour that stays now go through the add call.

The web app changes in a separate commit. Until then the minus button on a
list shows the general error message. The generated TypeScript type and the
API client method also stay until that commit.

BREAKING CHANGE: A client can no longer take a recipe off a shopping list.
EOF
sh ci/check-spec.sh main; echo "exit $?"; git status --short; git log --stat -1 | tail -12
````
<details><summary>result, 897 chars</summary>

````
61 passed in 75.67s (0:01:15)
🔍 5 Total (in 23ms) 🔗 3 Unique ✅ 3 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0

 .../routes/households/controller_shopping_lists.py |  12 -
 mealie/schema/household/__init__.py                |   2 -
 mealie/schema/household/group_shopping_list.py     |   4 -
 .../services/household_services/shopping_lists.py  |  94 ------
 spec/product/cooking/shopping-lists/general.md     |   6 +-
 .../cooking/shopping-lists/recipes-on-lists.md     |  46 +--
 .../cooking/shopping-lists/web-app-pages.md        |   3 +-
 .../test_group_shopping_lists.py                   | 343 +--------------------
 tests/utils/api_routes/__init__.py                 |   5 -
 9 files changed, 20 insertions(+), 495 deletions(-)
````
</details>

I removed `POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete` and committed it on this branch as `feat!:`. The call now answers 404.

The two shopping list test files pass (61 tests), and ruff, mypy and the spec check are clean. I didn't run the rest of the test suite.

**What went**
- The route, its service method, its request schema and its test route helper.
- The tests that only covered removal. I rewrote two that also covered behaviour that stays, checked items and merging across units, so they go through the add call.

**Until the web app change**
- The minus button on a list's page is still there, and clicking it shows the general error message.
- The generated TypeScript type and the `removeRecipe` client method are still in `frontend/`, since you asked for server only.

**Spec changes to read**
- **Linked recipes under the list:** it now says the minus button only shows the general error message. You didn't ask for this sentence; the web app change should delete it along with the button.
- **Removal rules:** the entries about taking a recipe off are deleted, and three general shopping list rules now mention only adding.
- **Decisions and verification:** neither changed, and there is nothing new to check by hand.

**One thing you might not expect:** adding a recipe a negative number of times still lowers item quantities and the recipe's count on the list. I left it because adding was to stay as it is, but it is still a way through the API to take a recipe's share off.
