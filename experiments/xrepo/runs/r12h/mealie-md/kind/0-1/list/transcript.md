# 0-1 / list


**1. Bash** 
````
cat spec/README.md && ls spec && git log --oneline | head -5 && git status && git branch -a | head
````
<details><summary>result, 10014 chars</summary>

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
... [7514 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "recipe_id\\}/delete|remove_recipe_ingredients|RemoveRecipe|remove_recipe|DeleteRecipe|recipe/\\{recipe_id\\}|/recipe/.*/delete",
 "output_mode": "content",
 "glob": "!frontend/app/lang/**"
}
````
<details><summary>result, 3937 chars</summary>

````
frontend/app/lib/api/types/household.ts:755:export interface ShoppingListRemoveRecipeParams {
frontend/app/lib/api/types/recipe.ts:114:export interface DeleteRecipes {
frontend/app/lib/api/user/group-shopping-lists.ts:20:  shoppingListIdRemoveRecipe: (id: string, recipeId: string) => `${prefix}/households/shopping/lists/${id}/recipe/${recipeId}/delete`,
frontend/app/lib/api/user/group-shopping-lists.ts:37:    return await this.requests.post(routes.shoppingListIdRemoveRecipe(itemId, recipeId), { recipeDecrementQuantity });
frontend/app/lib/api/user/recipe-bulk-actions.ts:2:import type { AssignCategories, AssignSettings, AssignTags, DeleteRecipes, ExportRecipes } from "~/lib/api/types/recipe";
frontend/app/lib/api/user/recipe-bulk-actions.ts:37:  async bulkDelete(payload: DeleteRecipes) {
mealie/routes/households/controller_shopping_lists.py:23:    ShoppingListRemoveRecipeParams,
mealie/routes/households/controller_shopping_lists.py:273:    @router.post("/{item_id}/recipe/{recipe_id}", response_model=ShoppingListOut, deprecated=True)
mealie/routes/households/controller_shopping_lists.py:284:    @router.post("/{item_id}/recipe/{recipe_id}/delete", response_model=ShoppingListOut)
mealie/routes/households/controller_shopping_lists.py:285:    def remove_recipe_ingredients_from_list(
mealie/routes/households/controller_shopping_lists.py:286:        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListRemoveRecipeParams | None = None
mealie/routes/households/controller_shopping_lists.py:288:        shopping_list, items = self.service.remove_recipe_ingredients_from_list(
mealie/routes/recipe/bulk_actions.py:19:    DeleteRecipes,
mealie/routes/recipe/bulk_actions.py:71:    def bulk_delete_recipes(self, delete_recipes: DeleteRecipes):
mealie/schema/household/__init__.py:40:    ShoppingListRemoveRecipeParams,
mealie/schema/household/__init__.py:109:    "ShoppingListRemoveRecipeParams",
mealie/schema/household/group_shopping_list.py:269:class ShoppingListRemoveRecipeParams(MealieModel):
mealie/schema/recipe/__init__.py:17:    DeleteRecipes,
mealie/schema/recipe/__init__.py:141:    "DeleteRecipes",
mealie/schema/recipe/recipe_bulk_actions.py:33:class DeleteRecipes(ExportBase):
mealie/services/household_services/shopping_lists.py:613:    def remove_recipe_ingredients_from_list(
spec/product/cooking/shopping-lists/recipes-on-lists.md:109:POST /lists/{id}/recipe/{recipeId}/delete takes a recipe's share off the items and the list.
tests/integration_tests/user_household
... [1437 more characters]
````
</details>

**3. Bash** 
````
cat spec/product/cooking/shopping-lists/recipes-on-lists.md; ls -R spec; cat spec/glossary.md 2>/dev/null
````
<details><summary>result (error), 8535 chars</summary>

````
Exit code 1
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

If one recipe in the request is unknown or of another group, the whole reques
... [6035 more characters]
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
cat mealie/routes/households/controller_shopping_lists.py; sed -n 200,320p mealie/schema/household/group_shopping_list.py; cat ci/check-spec.sh
````
<details><summary>result, 22101 chars</summary>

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
... [19601 more characters]
````
</details>

**6. Grep** 
````
{
 "pattern": "(?i)(off a (shopping )?list|take[sn]? .* off|remov\\w* .*recipe|recipe.*(remov|taken off)|decrement|recipe_?quantity|recipeQuantity|recipe_scale|recipeScale|recipe reference|recipe_references)",
 "output_mode": "content",
 "path": "/work/mealie",
 "glob": "!{frontend/app/lang/**,mealie/alembic/**,mealie/lang/**,**/*.lock}"
}
````
<details><summary>result, 1907 chars</summary>

````
<persisted-output>
Output too large (32.4KB). Full output saved to: /root/.claude/projects/-work-mealie/6edd6c80-314a-4ca6-bc41-254bdd1e10c2/tool-results/toolu_01M71XKf9QwWanhpJtF3yLHR.txt

Preview (first 2KB):
docs/docs/contributors/developers-guide/migration-guide.md:43:`compile-source.txt` transcribes whatever the user supplied, and `build-recipe.txt` turns that transcription into recipe data. Overrides of the removed files are ignored. `recipes/parse-recipe-video.txt` and `recipes/parse-recipe-ingredients.txt` are unchanged.
docs/docs/news/surveys/2024-october/overview.md:15:For the written response sections, we have removed some of the more indifferent responses (e.g., "N/A") to save you reading time. If you'd like to see all the raw responses, they're in [this GitHub commit](https://github.com/mealie-recipes/mealie/pull/4666/commits/1287bc1635d9c2560b10db3a92a0d6644bc81571).
docs/docs/news/surveys/2024-october/q10.md:115:[Omitted long matching line]
docs/docs/news/surveys/2024-october/q11.md:85:> I haven't found the option to remove the creation of a recipe from the timeline. This would be useful if I could filter them out
docs/docs/news/surveys/2024-october/q12.md:73:> Changing the serving size for fractions of the original is only possible by giving it a number and not the plus and minutes buttons. Typically over wants to decrement or increment by single servings.
docs/docs/news/surveys/2024-october/q12.md:155:> Make it possible to remove recipes that you don't want anymore.
docs/docs/news/surveys/2024-october/q12.md:223:> When editing a recipe I've not been able to find a way to remove the image, for example I imported a recipe from a URL and it added an image. I didn't want to use an image so I tried to remove it. I couldn't and needed to create a new recipe manually.
docs/docs/news/surveys/2024-october/q9.md:109:[Omitted long matching line]
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/mealie/spec && cat product/general.md product/cooking/general.md product/cooking/shopping-lists/general.md product/cooking/shopping-lists/lists-and-items.md product/cooking/shopping-lists/web-app-pages.md
````
<details><summary>result, 2142 chars</summary>

````
<persisted-output>
Output too large (63.9KB). Full output saved to: /root/.claude/projects/-work-mealie/6edd6c80-314a-4ca6-bc41-254bdd1e10c2/tool-results/b77uizw7l.txt

Preview (start and end):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
[… 62KB omitted …]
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
cat technical/code.md technical/web-app.md technical/stored-data.md technical/queries.md technical/database.md
````
<details><summary>result, 2971 chars</summary>

````
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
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
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition 
... [471 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie && grep -rniE "remov|take[sn]? .*off|taking .*off|/delete" spec | grep -iE "recipe|list" ; echo ---; grep -rnE "recipe/[^ ]*delete|recipeId\}?/delete|shoppingListIdRemoveRecipe|removeRecipe|RemoveRecipe|remove_recipe|recipe_decrement|recipeDecrement" --exclude-dir=node_modules --exclude-dir=.git . | grep -v "app/lang/" 
````
<details><summary>result, 23535 chars</summary>

````
spec/product/general.md:413:A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name.
spec/product/accounts/administration/scheduled-tasks.md:66:When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
spec/product/accounts/administration/backups-and-maintenance.md:101:On request an administrator removes recipe images that are not .webp, recipe folders whose name is not a UUID, or the content of the temp folder.
spec/product/accounts/users/registration.md:125:Creating a group asks for a group name, which may not be blank or taken ("group name is taken"), and offers to keep recipes private and to add example data, both unticked.
spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:147:Deleting a cookbook removes only the cookbook, not its recipes, returns it and announces the deletion with its name.
spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:217:#### An abandoned new cookbook is removed
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:59:Deleting a category, tag or tool takes it off every recipe; the recipes stay.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:100:### Writing and removing organizers
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:134:Spaces around the name of a category or tag are removed when it is saved.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:294:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:320:Cancelling a new cookbook is the exception and removes it without asking.
spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:104:Double quotes around a value are removed before comparing; single quotes are part of the value, so name = 'apple' does not find Apple.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:110:A reference to another recipe is kept when that recipe exists in the importer's group and is removed otherwise.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:208:The page starts with one empty row; rows can be added and removed.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:216:It offers helpers th
... [21035 more characters]
````
</details>

**10. Bash** 
````
cat spec/product/cooking/shopping-lists/general.md; sed -n 100,240p spec/product/cooking/shopping-lists/lists-and-items.md; sed -n 190,215p spec/product/cooking/shopping-lists/web-app-pages.md; grep -rn "500\b" spec/product | grep -i list
echo ----; grep -rnE "recipeQuantity|recipeScale|recipeNote|ShoppingListRemoveRecipeParams" frontend/app --include=*.vue --include=*.ts | grep -v lang/; cat frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts
echo ----; grep -n "dev:generate" -A12 mise.toml; ls dev/code-generation
````
<details><summary>result, 21853 chars</summary>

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
... [19353 more characters]
````
</details>

**11. Bash** 
````
sed -n 740,900p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 1090,1500p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n "^def test\|recipe_scale\|recipeScale\|recipe_quantity\|recipeQuantity" tests/integration_tests/user_household_tests/test_group_shopping_list*.py
````
<details><summary>result, 2154 chars</summary>

````
<persisted-output>
Output too large (34.1KB). Full output saved to: /root/.claude/projects/-work-mealie/6edd6c80-314a-4ca6-bc41-254bdd1e10c2/tool-results/b3u1uf2jq.txt

Preview (start and end):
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
[… 32.3KB omitted …]
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1447:def test_recipe_manipulation_with_zero_quantities(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1512:        assert recipe_ref.recipe_scale == 2
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1541:        assert recipe_ref.recipe_scale == 1
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1563:def test_shopping_list_extras(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1603:def test_modify_shopping_list_items_updates_shopping_list(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1661:def test_bulk_modify_shopping_list_items_updates_shopping_list(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1729:def test_shopping_lists_add_recipe_from_other_group_is_rejected(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1769:def test_shopping_list_item_update_without_recipe_refs_keeps_them(
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1801:        assert [(ref["recipeId"], ref["recipeQuantity"], ref["recipeScale"]) for ref in refs] == [
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1802:            (ref["recipeId"], ref["recipeQuantity"], ref["recipeScale"]) for ref in item["recipeReferences"]
</persisted-output>
````
</details>

**12. Bash** 
````
sed -n 745,900p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 5909 chars</summary>

````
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
            assert item["recipeReferences"][0]["recipeScale"] == 1

    refs = shopping_list_json["recipeReferences"]
    assert len(refs) == 1
    assert refs[0]["recipeQuantity"] == 1

    # unchecking the item brings back its recipe quantity
  
... [3409 more characters]
````
</details>

**13. Bash** 
````
sed -n 1090,1350p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 9159 chars</summary>

````
        [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=recipe_scale).model_dump()]
    )

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(sample_list.id),
        headers=unique_user.token,
        json=payload,
    )

    response = api_client.get(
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
    api_c
... [6659 more characters]
````
</details>

**14. Bash** 
````
sed -n 1350,1563p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -rnE "recipe_recipe_id_delete|recipe_id_delete|lists_item_id_recipe|remove.*recipe" tests --include=*.py | grep -v "utils/api_routes"
````
<details><summary>result, 16254 chars</summary>

````
        headers=unique_user.token,
        json=payload,
    )

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)

    assert len(as_json["recipeReferences"]) == 1
    assert as_json["recipeReferences"][0]["recipeQuantity"] == recipe_expected_scale

    for item in as_json["listItems"]:
        assert item["quantity"] == recipe_expected_scale
        refs = item["recipeReferences"]

        assert len(refs) == 1
        assert refs[0]["recipeQuantity"] == 1
        assert refs[0]["recipeScale"] == recipe_expected_scale


def test_recipe_decrement_max(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_lists: list[ShoppingListOut],
    recipe_ingredient_only: RecipeOut,
):
    sample_list = random.choice(shopping_lists)
    recipe = recipe_ingredient_only

    recipe_scale = 10
    payload = utils.jsonify(
        [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=recipe_scale).model_dump()]
    )

    # first add a bunch of quantity to the list
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(sample_list.id),
        headers=unique_user.token,
        json=payload,
    )

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)

    assert len(as_json["recipeReferences"]) == 1
    assert as_json["recipeReferences"][0]["recipeQuantity"] == recipe_scale

    for item in as_json["listItems"]:
        assert item["quantity"] == recipe_scale
        refs = item["recipeReferences"]

        assert len(refs) == 1
        assert refs[0]["recipeQuantity"] == 1
        assert refs[0]["recipeScale"] == recipe_scale

    # next add a little bit more of one item
    item_additional_quantity = random_int(1, 10)
    item_json = random.choice(as_json["listItems"])
    item_json["quantity"] += item_additional_quantity

    response = api_client.put(
        api_routes.households_shopping_items_item_id(item_json["id"]),
        json=item_json,
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)
    item_json = as_json["updatedItems"][0]
    assert item_json["quantity"] == recipe_scale + item_additional_quantity

    # now remove way too many instances of the recipe
... [13754 more characters]
````
</details>

**15. Bash** 
````
cat dev/code-generation/main.py dev/code-generation/gen_ts_types.py; which json2ts node npx; ls node_modules frontend/node_modules 2>&1 | head
````
<details><summary>result, 11676 chars</summary>

````
import argparse
from pathlib import Path

import gen_py_pytest_data_paths
import gen_py_pytest_routes
import gen_py_schema_exports
import gen_ts_locales
import gen_ts_types
import gen_ts_unit_systems
from utils import log

CWD = Path(__file__).parent


def main():
    parser = argparse.ArgumentParser(description="Run code generators")
    parser.add_argument(
        "generators",
        nargs="*",
        help="Specific generators to run (schema, types, locales, unit-systems, data-paths, routes, crowdin-approvals). If none specified, all except crowdin-approvals will run.",  # noqa: E501 - long line
    )
    args = parser.parse_args()

    # Define all available generators
    all_generators = {
        "schema": (gen_py_schema_exports.main, "schema exports"),
        "types": (gen_ts_types.main, "frontend types"),
        "locales": (gen_ts_locales.main, "locales"),
        "unit-systems": (gen_ts_unit_systems.main, "unit systems"),
        "data-paths": (gen_py_pytest_data_paths.main, "test data paths"),
        "routes": (gen_py_pytest_routes.main, "pytest routes"),
        "crowdin-approvals": (gen_ts_locales.remove_crowdin_approvals, "Crowdin approval removal"),
    }

    # Changes Crowdin rather than local files, so it only runs when requested
    opt_in_generators = {"crowdin-approvals"}

    # Determine which generators to run
    if args.generators:
        # Validate requested generators
        invalid_generators = [g for g in args.generators if g not in all_generators]
        if invalid_generators:
            log.error(f"Invalid generator(s): {', '.join(invalid_generators)}")
            log.info(f"Available generators: {', '.join(all_generators.keys())}")
            return

        generators_to_run = [(all_generators[g][0], all_generators[g][1]) for g in args.generators]
    else:
        # Run all generators (default behavior)
        generators_to_run = [value for key, value in all_generators.items() if key not in opt_in_generators]

    # Run the selected generators
    for func, name in generators_to_run:
        log.info(f"Generating {name}...")
        func()


if __name__ == "__main__":
    main()
import re
import subprocess
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from importlib import import_module
from pathlib import Path

from jinja2 import Template
from pydantic import BaseModel
from pydantic2ts import generate_typescript_defs
from pydantic2ts.cli.script import extract_pydantic_mo
... [9176 more characters]
````
</details>

**16. Bash** 
````
sed -n 530,750p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 8396 chars</summary>

````
        else:
            assert item["quantity"] == (ingredient.quantity or 0)

    # check recipe reference was added with quantity 2
    refs = as_json["recipeReferences"]
    assert len(refs) == 1
    assert refs[0]["recipeId"] == str(recipe.id)
    assert refs[0]["recipeQuantity"] == 2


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
        api_rou
... [5896 more characters]
````
</details>

**17. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

p = "mealie/services/household_services/shopping_lists.py"
s = open(p).read()
a, b = s.index("    def remove_recipe_ingredients_from_list("), s.index("    def create_one_list(")
open(p, "w").write(s[:a] + s[b:])
sub(p, "    ShoppingListItemRecipeRefOut,\n", "")

p = "mealie/routes/households/controller_shopping_lists.py"
s = open(p).read()
a = s.index('    @router.post("/{item_id}/recipe/{recipe_id}/delete"')
open(p, "w").write(s[:a].rstrip() + "\n")
sub(p, "    ShoppingListRemoveRecipeParams,\n", "")

sub("mealie/schema/household/group_shopping_list.py", "\n\nclass ShoppingListRemoveRecipeParams(MealieModel):\n    recipe_decrement_quantity: float = 1\n", "")

p = "tests/integration_tests/user_household_tests/test_group_shopping_lists.py"
s = open(p).read()

def cut(s, start, end):
    a, b = s.index(start), s.index(end)
    return s[:a], s[a:b], s[b:]

# checked items / unchecking: keep the part where unchecking raises a count that is too low
head, _, tail = cut(s, "def test_shopping_list_remove_recipe_ignores_checked_items(", '@pytest.mark.parametrize("add_order"')
raised = '''def test_shopping_list_recipe_count_raised_when_unchecked(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_list: ShoppingListOut,
    recipe_ingredient_only: RecipeOut,
):
    # add a recipe twice, check off its items, then add one of its ingredients once
    recipe = recipe_ingredient_only
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify(
            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=2).model_dump()]
        ),
        headers=unique_user.token,
    )
    items = utils.assert_deserialize(response, 200)["listItems"]
    for item in items:
        item["checked"] = True

    response = api_client.put(api_routes.households_shopping_items, json=items, headers=unique_user.token)
    utils.assert_deserialize(response, 200)

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify(
            [
                ShoppingListAddRecipeParamsBulk(
                    recipe_id=recipe.id, recipe_ingredients=[recipe.recipe_ingredient[0]]
                ).model_dump()
            ]
        ),
        headers=unique_user.token,
    )
    refs = utils.assert_deserialize(response, 200)["recipeReferences"]
    assert [ref["recipeQuantity"] for ref in refs] == [1]

    # unchecking an item which was added twice raises the list's count to match
    item = next(item for item in items if item["note"] != recipe.recipe_ingredient[0].note)
    item["checked"] = False
    response = api_client.put(
        api_routes.households_shopping_items_item_id(item["id"]),
... [3212 more characters]
````
<details><summary>result, 8824 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.24ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
[17:17:58] INFO     python-dotenv could not find configuration file   main.py:69
                    /work/mealie/.env.                                          
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
INFO     2027-01-01T17:17:59 - Generating schema exports...
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.25ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
Found 13 errors (13 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 5ms
12 files reformatted, 838 files left unchanged
INFO     2027-01-01T17:18:02 - Generating pytest routes...
WARNING  2027-01-01T17:18:02 - Secrets directory '/run/secrets' does not exist
WARNING  2027-01-01T17:18:02 - Secrets directory '/run/secrets' does not exist
Tr
... [6324 more characters]
````
</details>

**18. Bash** 
````
grep -n 'py:format"\]' -A4 mise.toml; PRODUCTION=false TESTING=true uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -5; uv run --frozen ruff check --fix mealie tests 2>&1 | tail -3; uv run --frozen ruff format mealie tests 2>&1 | tail -3; git status --short; git diff mealie/schema/household/__init__.py mealie/schema/response/__init__.py tests/utils
````
<details><summary>result, 6120 chars</summary>

````
61:depends_post = ["py:format"]
62-
63-[tasks."dev:services"]
64-description = "Start Postgres and Mailpit containers"
65-dir = "docker"
--
107:[tasks."py:format"]
108-description = "Format Python code"
109-run = "uv run ruff format ."
110-
111-[tasks."py:lint"]
--
144:depends_post = ["py:format"]
145-
146-[tasks."py:package"]
147-description = "Build the Python sdist and wheel plus pinned requirements files in dist/"
148-depends = ["py:package:build"]
                    /work/mealie/.env.                                          
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
[INFO|main|L54] 2027-01-01T17:18:14: Generating pytest routes...
[WARNING|settings|L110] 2027-01-01T17:18:14: Secrets directory '/run/secrets' does not exist
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 5ms
All checks passed!
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 5ms
712 files left unchanged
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
 M tests/utils/api_routes/__init__.py
diff --git a/mealie/schema/household/__init__.py b/mealie/schema/household/__init__.py
index 7e1ac90..1e39e57 100644
--- a/mealie/schema/household/__init__.py
+++ b/mealie/schema/household/__init__.py
@@ -37,7 +37,6 @@ from .group_shopping_list import (
     ShoppingListOut,
     ShoppingListPagination,
     ShoppingListRecipeRefOut,
-    ShoppingListRemoveRecipeParams,
     ShoppingListSave,
     ShoppingListSummary,
     ShoppingListUpdate,
@@ -69,15 +68,31 @@ from .invite_token import EmailInvitation, EmailInvitationResponse, InviteTokenC
 from .webhook import WebhookCreate, WebhookOut,
... [3620 more characters]
````
</details>

The generator reordered every schema export list, which is noise. I'll revert those files and keep only the removal of the deleted schema.


**19. Bash** 
````
git checkout -q mealie/schema/*/__init__.py && sed -i '/^    ShoppingListRemoveRecipeParams,$/d; /^    "ShoppingListRemoveRecipeParams",$/d' mealie/schema/household/__init__.py && git diff --stat && git diff spec mealie/routes && uv run --frozen ruff check mealie tests | tail -1; uv run --frozen mypy mealie/services/household_services/shopping_lists.py mealie/routes/households/controller_shopping_lists.py 2>&1 | tail -2; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_list*.py $(grep -rlE "shopping|api_routes\.households_shopping|route" tests --include=test_*.py | grep -iE "shopping|permission|route|openapi|spa" | grep -v test_group_shopping_list) 2>&1 | tail -15; grep -rn "recipe_id}/delete\|RemoveRecipe\|remove_recipe" mealie tests --include=*.py
````
<details><summary>result, 9091 chars</summary>

````
 .../routes/households/controller_shopping_lists.py |  12 -
 mealie/schema/household/__init__.py                |   2 -
 mealie/schema/household/group_shopping_list.py     |   4 -
 .../services/household_services/shopping_lists.py  |  94 -----
 spec/product/cooking/shopping-lists/general.md     |   8 +-
 .../cooking/shopping-lists/recipes-on-lists.md     |  46 +--
 .../test_group_shopping_lists.py                   | 425 ++-------------------
 tests/utils/api_routes/__init__.py                 |   5 -
 8 files changed, 36 insertions(+), 560 deletions(-)
diff --git a/mealie/routes/households/controller_shopping_lists.py b/mealie/routes/households/controller_shopping_lists.py
index 23adbd8..ae0e17a 100644
--- a/mealie/routes/households/controller_shopping_lists.py
+++ b/mealie/routes/households/controller_shopping_lists.py
@@ -20,7 +20,6 @@ from mealie.schema.household.group_shopping_list import (
     ShoppingListMultiPurposeLabelUpdate,
     ShoppingListOut,
     ShoppingListPagination,
-    ShoppingListRemoveRecipeParams,
     ShoppingListSave,
     ShoppingListSummary,
     ShoppingListUpdate,
@@ -280,14 +279,3 @@ class ShoppingListController(BaseCrudController):
         data = data or ShoppingListAddRecipeParams(recipe_increment_quantity=1)
         bulk_data = [data.cast(ShoppingListAddRecipeParamsBulk, recipe_id=recipe_id)]
         return self.add_recipe_ingredients_to_list(item_id, bulk_data)
-
-    @router.post("/{item_id}/recipe/{recipe_id}/delete", response_model=ShoppingListOut)
-    def remove_recipe_ingredients_from_list(
-        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListRemoveRecipeParams | None = None
-    ):
-        shopping_list, items = self.service.remove_recipe_ingredients_from_list(
-            item_id, recipe_id, data.recipe_decrement_quantity if data else 1
-        )
-
-        publish_list_item_events(self.publish_event, items)
-        return shopping_list
diff --git a/spec/product/cooking/shopping-lists/general.md b/spec/product/cooking/shopping-lists/general.md
index 79fa472..4c69db4 100644
--- a/spec/product/cooking/shopping-lists/general.md
+++ b/spec/product/cooking/shopping-lists/general.md
@@ -29,23 +29,23 @@ Verified by: integration test
 
 ### Numbers are not range-checked
 
-Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
+Quantities, positions and the number of times a recipe is added have no 
... [6591 more characters]
````
</details>

**20. Bash** 
````
files="$(ls tests/integration_tests/user_household_tests/test_group_shopping_list*.py) $(grep -rlE "households_shopping|/households/shopping|ShoppingList" tests --include=test_*.py) $(find tests -name '*permission*.py' -o -name 'test_*route*.py' -o -name 'test_*openapi*.py')"; files=$(printf '%s\n' $files | sort -u); echo "$files"; uv run --frozen pytest -q -p no:logging -n 2 $files > /tmp/pytest.log 2>&1; echo rc=$?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/pytest.log | tail -20; grep -rn "recipe_id}/delete\|RemoveRecipe\|remove_recipe" mealie tests --include=*.py; sh ci/check-spec.sh main 2>&1 | tail -8
````
<details><summary>result, 1445 chars</summary>

````
tests/integration_tests/admin_tests/test_admin_user_actions.py
tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py
tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py
tests/integration_tests/test_openapi.py
tests/integration_tests/test_repository_factory.py
tests/integration_tests/test_route_permissions.py
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py
tests/integration_tests/user_household_tests/test_group_shopping_lists.py
tests/integration_tests/user_household_tests/test_household_permissions.py
tests/integration_tests/user_household_tests/test_organize_permissions.py
tests/integration_tests/user_household_tests/test_shopping_list_labels.py
tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py
tests/unit_tests/repository_tests/test_food_repository.py
tests/unit_tests/repository_tests/test_nested_loading.py
tests/unit_tests/repository_tests/test_pagination.py
tests/unit_tests/repository_tests/test_unit_repository.py
tests/unit_tests/schema_tests/test_shopping_list_ingredient.py
tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py
tests/unit_tests/services_tests/scheduler/tasks/test_delete_old_checked_shopping_list_items.py
rc=0
🔍 3 Total (in 4ms) 🔗 3 Unique ✅ 1 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
````
</details>

**21. Bash** 
````
grep -nE "[0-9]+ (passed|failed|skipped)|^[.sxFE]+" /tmp/pytest.log | tail -8; wc -l /tmp/pytest.log
git add -A && git status --short && git commit -q -F - <<'EOF'
feat!: remove taking a whole recipe off a shopping list

Remove POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete,
its service method, request schema and tests. People delete or check off
the items instead. Adding recipes and the recipes a list shows are
unchanged.

The web app still calls the endpoint from the minus button on a list's
linked recipes; that and the generated TypeScript types follow in a
separate change, as do the web app's spec entries.

BREAKING CHANGE: the endpoint no longer exists.
EOF
sh ci/check-spec.sh main 2>&1 | tail -4; echo rc=$?; sh ci/check-spec.sh main >/dev/null 2>&1; echo check=$?; git status --short
````
<details><summary>result, 1069 chars</summary>

````
12:........................................................................ [ 18%]
13:........................................................................ [ 36%]
14:........................................................................ [ 54%]
15:........................................................................ [ 72%]
16:........................................................................ [ 91%]
17:...................................                                      [100%]
109 /tmp/pytest.log
M  mealie/routes/households/controller_shopping_lists.py
M  mealie/schema/household/__init__.py
M  mealie/schema/household/group_shopping_list.py
M  mealie/services/household_services/shopping_lists.py
M  spec/product/cooking/shopping-lists/general.md
M  spec/product/cooking/shopping-lists/recipes-on-lists.md
M  tests/integration_tests/user_household_tests/test_group_shopping_lists.py
M  tests/utils/api_routes/__init__.py
markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
rc=0
check=0
````
</details>

I removed `POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete` and committed it on this branch as `feat!:`, marked as a breaking change. Adding recipes and the recipes a list shows work as before. The shopping list tests and other related files pass (I didn't run the full suite), as do lint and the spec check; mypy passes on the two main files I changed.

**What went:** the route, its service method, its request schema, its test route helper, its spec entries and the tests that only covered removal. Where removal tests also covered behaviour that stays, I kept that coverage:
- the quantity recorded per recipe when units are merged;
- the list's recipe count going back up when an item is unchecked.

**Before you merge**
- **The minus button is broken until the web app change lands.** It still calls the removed endpoint, so clicking it removes nothing. Merge the two close together, or don't release in between.
- **The spec still describes that button.** I left `web-app-pages.md` for the web app change, so its "Linked recipes under the list" entry is wrong on the server side until then.
- **One TypeScript type is left over.** `ShoppingListRemoveRecipeParams` is still in `household.ts`, because regenerating it needs the web app's dependencies. Run `mise run dev:generate` in the web app change.
- **A recipe with no items can linger.** If all its ingredients were on hand when it was added, there is nothing to delete or check off. It stays on the list until some item on that list changes.

**Spec changes beyond removing entries**
- **"Checked items stay as they are and remember their recipes":** the reason now says that adding a negative number of times must not lower a checked item. That call still exists and can still lower unchecked items.
- **"Recipes on lists":** the summary now reads "and which recipes the list shows" instead of "taking them off again".

No decisions or kinds of verification changed, and there is nothing new to check by hand.
