# 0-2 / list


**1. Bash** 
````
cat spec/README.md && ls spec && git status && git log --oneline | head -5
````
<details><summary>result, 10090 chars</summary>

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
... [7590 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "remove_recipe|recipe/\\{recipe_id\\}/delete|RemoveRecipe|recipe_delete|delete_recipe_from|shopping.*recipe.*delete",
 "output_mode": "content",
 "-i": true,
 "glob": "!frontend/app/lang/**"
}
````
<details><summary>result, 8237 chars</summary>

````
docs/docs/news/surveys/2024-october/q9.md:285:[Omitted long matching line]
frontend/app/components/Domain/Cookbook/CookbookPage.vue:60:          @delete="removeRecipe"
frontend/app/components/Domain/Cookbook/CookbookPage.vue:86:const { recipes, appendRecipes, assignSorted, removeRecipe, replaceRecipes } = useLazyRecipes(isOwnGroup.value ? null : groupSlug.value);
frontend/app/composables/recipes/use-recipes.ts:83:  function removeRecipe(slug: string) {
frontend/app/composables/recipes/use-recipes.ts:110:    removeRecipe,
frontend/app/composables/shopping-list-page/__tests__/use-shopping-list-page.test.ts:7:const removeRecipe = vi.fn().mockResolvedValue(({ data: true }));
frontend/app/composables/shopping-list-page/__tests__/use-shopping-list-page.test.ts:11:    shopping: { lists: { addRecipes, removeRecipe } },
frontend/app/composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-recipes.test.ts:8:const removeRecipe = vi.fn().mockResolvedValue(({ data: true }));
frontend/app/composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-recipes.test.ts:12:    shopping: { lists: { addRecipes, removeRecipe } },
frontend/app/composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-recipes.test.ts:24:    removeRecipeReferenceToList,
frontend/app/composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-recipes.test.ts:40:    ["removing recipes", removeRecipeReferenceToList, removeRecipe] as const,
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts:31:  async function removeRecipeReferenceToList(recipeId: string) {
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts:38:    const { data } = await userApi.shopping.lists.removeRecipe(shoppingList.value.id, recipeId);
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts:49:    removeRecipeReferenceToList,
frontend/app/lib/api/types/household.ts:755:export interface ShoppingListRemoveRecipeParams {
frontend/app/lib/api/user/group-shopping-lists.ts:20:  shoppingListIdRemoveRecipe: (id: string, recipeId: string) => `${prefix}/households/shopping/lists/${id}/recipe/${recipeId}/delete`,
frontend/app/lib/api/user/group-shopping-lists.ts:36:  async removeRecipe(itemId: string, recipeId: string, recipeDecrementQuantity = 1) {
frontend/app/lib/api/user/group-shopping-lists.ts:37:    return await this.requests.post(routes.shoppingListIdRemoveRecipe(ite
... [5737 more characters]
````
</details>

**3. Bash** 
````
find spec -type f | xargs wc -c && grep -rn "^##\|^###" spec | head -150; grep -rniE "shopping|recipe.*list" spec -l
````
<details><summary>result, 18425 chars</summary>

````
  9816 spec/README.md
   731 spec/technical/outgoing-requests.md
   200 spec/technical/database.md
  1016 spec/technical/sign-in.md
   443 spec/technical/code.md
   688 spec/technical/queries.md
   697 spec/technical/stored-data.md
   289 spec/technical/translations.md
   944 spec/technical/web-app.md
   523 spec/technical/ai-imports.md
 18325 spec/product/general.md
  2358 spec/product/accounts/administration/general.md
  2343 spec/product/accounts/administration/scheduled-tasks.md
  5092 spec/product/accounts/administration/ai-and-first-time-setup.md
 15233 spec/product/accounts/administration/backups-and-maintenance.md
 16390 spec/product/accounts/administration/managing-users-and-households.md
 14248 spec/product/accounts/users/sign-in-and-sessions.md
  3493 spec/product/accounts/users/general.md
  5672 spec/product/accounts/users/external-sign-in.md
  5557 spec/product/accounts/users/passwords-and-api-tokens.md
  8139 spec/product/accounts/users/registration.md
  9679 spec/product/accounts/users/accounts-and-profiles.md
  1127 spec/product/accounts/general.md
  1720 spec/product/cooking/recipes/cookbooks-organizers/general.md
 10279 spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
 14293 spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 15158 spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  3267 spec/product/cooking/recipes/general.md
  9899 spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
  7112 spec/product/cooking/recipes/importing/general.md
 12783 spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6308 spec/product/cooking/recipes/importing/ingredient-parsing.md
 11109 spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 12245 spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5521 spec/product/cooking/recipes/comments-ratings-sharing/comments.md
  7628 spec/product/cooking/recipes/comments-ratings-sharing/general.md
  6985 spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  8812 spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
  7439 spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4144 spec/product/cooking/recipes/recipe-basics/general.md
 10822 spec/product/cooking/recipes/recipe-basics/recipe-page.md
 12134 spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7308 spec/product/cooking/recipes/recipe-basics/pictures-
... [15925 more characters]
````
</details>

**4. Bash** 
````
cat mealie/services/household_services/shopping_lists.py && cat mealie/routes/households/controller_shopping_lists.py && sed -n 180,320p mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 2203 chars</summary>

````
<persisted-output>
Output too large (45.4KB). Full output saved to: /root/.claude/projects/-work-mealie/bd390061-b1c8-4ea6-881e-22134841651f/tool-results/b6n9kzegv.txt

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
[… 43.5KB omitted …]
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

**5. Bash** 
````
cat mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-mealie/bd390061-b1c8-4ea6-881e-22134841651f/tool-results/b343274fi.txt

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

**6. Bash** 
````
cat spec/product/cooking/shopping-lists/recipes-on-lists.md spec/product/cooking/shopping-lists/general.md
````
<details><summary>result, 9585 chars</summary>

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
... [7085 more characters]
````
</details>

**7. Bash** 
````
cat spec/product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 16654 chars</summary>

````
# Lists and items

## Rules

### Unknown item ids are skipped

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
Only reading a single item answers 404.

Verified by: integration test

### A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

Verified by: integration test

### Paged reads of lists and items

Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.

Verified by: end-to-end test

### Extras are replaced as a whole

The extras of lists and items are free key-value pairs.
A change stores exactly the pairs sent, and a change without extras removes all of them.

Verified by: integration test

### New items go to the end of the list

Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
People lost new entries in the middle of a list they had sorted.

Verified by: integration test

### One call takes at most 100 items

Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
A very large paste once left the app hanging in the shop.

Verified by: end-to-end test

### Checking says the state it wants

Every further call that checks items takes checked as true or false and never flips the current state.
Two people tapping the same item unchecked it again.

Verified by: integration test

### A moved item arrives as it was

Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
People had to retype details that got lost on the way.

Verified by: integration test

### A household has at most 50 shopping lists

Whatever is added from now on that would give a household its 51st shopping list answers 409 with a sentence for people in detail.message; the older call for creating a list doesn't check it yet.
Forgotten lists made the right one hard to find.

Verifi
... [14154 more characters]
````
</details>

**8. Bash** 
````
cat spec/product/cooking/shopping-lists/web-app-pages.md
````
<details><summary>result, 14159 chars</summary>

````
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
Surrounding spaces are removed and Create stays disabled while the name is empty; after a successful creation the cards are reloaded.

Verified by: end-to-end test

#### Deleting a list asks first

The bin button on a list card asks “Are you sure you want to delete this item?” and deletes the list only on confirmation.

Verified by: end-to-end test

#### Changing a list's owner

The person button on a card opens an Edit User dialog with a choice of the household's members, sorted by full name, with the current owner preselected.
Confirming the same owner changes nothing.

Verified by: end-to-end test

#### Owner and delete
... [11659 more characters]
````
</details>

**9. Bash** 
````
cat spec/technical/code.md spec/technical/web-app.md spec/technical/queries.md spec/technical/stored-data.md; cat ci/check-spec.sh; ls ci; grep -rniE "take[sn]? .{0,20}(off|back)|recipe.{0,40}(remov|take)|(remov|take|taking).{0,60}recipe|decrement" spec --include=*.md | grep -iE "list|shop"
````
<details><summary>result, 14995 chars</summary>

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
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### G
... [12495 more characters]
````
</details>

**10. Bash** 
````
sed -n 1,215p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 9181 chars</summary>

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
... [6681 more characters]
````
</details>

**11. Bash** 
````
sed -n 215,440p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 10115 chars</summary>

````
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
            item.recipe_references = [ref.cast(ShoppingListItemRecipeRefUpdate) for ref in saved_refs.get(item.id, [])]

    def get_recipe_ids_to_restore(self, update_items: list[ShoppingListItemUpdateBulk]) -> dict[UUID4, set[UUID4]]:
        """Get the recipes referenced by items which are being unchecked, grouped by shopping list"""
        unchecked_items = [item for item in update_items if not item.checked and item.recipe_references]
        if not unchecked_items:
            return {}

        item_ids = ", ".join(f'"{item.id}"' for item in unchecked_items)
        query = PaginationQuery(per_page=-1, query_filter=f"id IN [{item_ids}] AND checked=true")
        checked_item_ids = {item.id for item in self.list_items.page_all(query).items}

        recipe_ids_by_list: dict[UUID4, set[UUID4]] = {}
 
... [7615 more characters]
````
</details>

**12. Bash** 
````
sed -n 440,800p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 11668 chars</summary>

````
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

            if isinstance(in
... [9168 more characters]
````
</details>

**13. Bash** 
````
sed -n 200,320p mealie/routes/households/controller_shopping_lists.py; sed -n 215,250p spec/product/cooking/general.md
````
<details><summary>result, 5957 chars</summary>

````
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
                group_id=shopping_list.group_id,
                household_id=shopping_list.household_id,
                message=self.t("notifications.generic-deleted", name=shopping_list.name),
            )

        return shopping_list

    # =======================================================================
    # Other Operations

    @router.put("/{item_id}/label-settings", response_model=ShoppingListOut)
    def update_label_settings(self, item_id: UUID4, data: list[ShoppingListMultiPurposeLabelUpdate]):
        for setting in data:
            if setting.shopping_list_id != item_id:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"object {setting.id} has an invalid shopping list id",
                )

        self.repos.shopping_list_multi_purpose_labels.update_many(data)
     
... [3457 more characters]
````
</details>

**14. Bash** 
````
sed -n 700,900p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 1090,1560p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n "^def \|recipe_recipe_id_delete" tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -rn "recipe_recipe_id\|recipeDecrement\|remove_recipe\|ShoppingListRemove" tests mealie dev
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (466.3KB). Full output saved to: /root/.claude/projects/-work-mealie/bd390061-b1c8-4ea6-881e-22134841651f/tool-results/b4kb5lzmg.txt

Preview (start and end):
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
[… 464.4KB omitted …]
 ""}, "url": {"type": "string", "title": "Url", "default": ""}, "webhookType": {"$ref": "#/components/schemas/WebhookType", "default": "mealplan"}, "scheduledTime": {"type": "string", "format": "time", "title": "Scheduledtime"}, "groupId": {"type": "string", "format": "uuid4", "title": "Groupid"}, "householdId": {"type": "string", "format": "uuid4", "title": "Householdid"}, "id": {"type": "string", "format": "uuid4", "title": "Id"}}, "type": "object", "required": ["enabled", "name", "url", "webhookType", "scheduledTime", "groupId", "householdId", "id"], "title": "WebhookOut"}, "WebhookPagination": {"properties": {"page": {"type": "integer", "title": "Page", "default": 1}, "per_page": {"type": "integer", "title": "Per Page", "default": 10}, "total": {"type": "integer", "title": "Total", "default": 0}, "total_pages": {"type": "integer", "title": "Total Pages", "default": 0}, "items": {"items": {"$ref": "#/components/schemas/WebhookOut"}, "type": "array", "title": "Items"}, "next": {"anyOf": [{"type": "string"}, {"type": "null"}], "title": "Next"}, "previous": {"anyOf": [{"type": "string"}, {"type": "null"}], "title": "Previous"}}, "type": "object", "required": ["page", "per_page", "total", "total_pages", "items", "next", "previous"], "title": "WebhookPagination"}, "WebhookType": {"type": "string", "enum": ["mealplan"], "title": "WebhookType"}}, "securitySchemes": {"OAuth2PasswordBearer": {"type": "oauth2", "flows": {"password": {"scopes": {}, "tokenUrl": "/api/auth/token"}}}}}}
</persisted-output>
````
</details>

**15. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; awk '/^def /{name=$0; n=NR} /recipe_recipe_id_delete/{print n": "name}' $f | sort -u; wc -l $f; grep -rn "recipe_id}/delete\|lists/{item_id}/recipe\|shopping/lists" tests --include=*.py | grep -v "^tests/utils/api_routes" | head -20; ls dev/code-generation; grep -n "dev:generate" -A8 mise.toml; grep -n "generat" -i ci/github-workflow.yml
````
<details><summary>result, 1016 chars</summary>

````
1162: def test_shopping_lists_remove_recipe(
1226: def test_shopping_lists_remove_recipe_multiple_quantity(
1281: def test_shopping_list_remove_recipe_scale(
1352: def test_recipe_decrement_max(
1427: def test_recipe_manipulation_with_zero_quantities(
751: def test_shopping_list_remove_recipe_ignores_checked_items(
832: def test_shopping_list_remove_recipe_merged_across_units(
1855 tests/integration_tests/user_household_tests/test_group_shopping_lists.py
__pycache__
gen_py_pytest_data_paths.py
gen_py_pytest_routes.py
gen_py_schema_exports.py
gen_ts_locales.py
gen_ts_types.py
gen_ts_unit_systems.py
main.py
openapi.json
templates
unit_systems.py
utils
58:[tasks."dev:generate"]
59-description = "Run code generators (TypeScript types, schema exports, test helpers)"
60-run = "uv run python dev/code-generation/main.py"
61-depends_post = ["py:format"]
62-
63-[tasks."dev:services"]
64-description = "Start Postgres and Mailpit containers"
65-dir = "docker"
66-run = "docker compose -f docker-compose.dev.yml up"
````
</details>

**16. Bash** 
````
cat frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts; cat dev/code-generation/main.py; git log -3 --format='%B---'
````
<details><summary>result, 4932 chars</summary>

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
        "crowdin-approvals": (gen_ts_locales.remove_crowdin
... [2432 more characters]
````
</details>

I'm removing the route and its server code. First I'm checking how earlier server-only removals in this repo handled the spec and generated types.


**17. Bash** 
````
git show --stat HEAD~1 HEAD~2 | cat; git show HEAD~2 -- spec frontend | head -150; git show HEAD~1 -- spec | head -80
````
<details><summary>result, 14281 chars</summary>

````
commit 214a1f4ca9142bbc8c07e67ecddce161a2fd71c6
Author: Dev <dev@localhost>
Date:   Fri Jan 1 17:02:54 2027 +0000

    feat!: always append when the meal plan is copied
    
    A copy now always puts the entries after the entries on the target days.
    
    BREAKING CHANGE: POST /api/households/mealplans/copy has no "mode" field.
    The server ignores a "mode" that an older app sends. An app that sends
    "replace" or "skip" gets the "append" result. The response no longer has
    "skippedDays".
    
    The web app changes follow in a separate change.

 mealie/repos/repository_meals.py                   |  23 +---
 mealie/routes/households/controller_mealplan.py    |   4 +-
 mealie/schema/meal_plan/__init__.py                |   2 -
 mealie/schema/meal_plan/new_meal.py                |  10 --
 .../cooking/meal-plan/entries-and-copies.md        |  34 +----
 .../test_group_mealplan_copy.py                    | 149 ++++++---------------
 6 files changed, 53 insertions(+), 169 deletions(-)

commit 6fb19ae54eacbecf848f0e5552f655c8c0943149
Author: Dev <dev@localhost>
Date:   Fri Jan 1 16:57:41 2027 +0000

    feat!: remove creating a recipe from an export zip
    
    Removes POST /api/recipes/create/zip and the service code and limits that
    only served it. Pasting a Mealie export, recipe zip downloads and the
    migrations are unchanged. Tests of rules that still hold for pasted
    exports now go through the paste route.
    
    The web app's zip import page is removed separately; until then every
    upload there fails.

 mealie/routes/recipe/recipe_crud_routes.py         |  24 ---
 mealie/services/recipe/recipe_service.py           |  50 +----
 .../foods-units-labels/matching-and-measures.md    |   6 +-
 spec/product/cooking/recipes/importing/general.md  |   2 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |  19 +-
 .../importing/web-pages-and-pasted-input.md        |  14 +-
 .../recipes/recipe-basics/writing-and-deleting.md  |  11 +-
 .../test_recipe_create_from_mealie_export.py       |   2 +-
 .../user_recipe_tests/test_recipe_crud.py          | 218 +++++++--------------
 .../user_recipe_tests/test_recipe_import_as.py     |  68 -------
 .../user_recipe_tests/test_recipe_step_duration.py |  10 +-
 tests/utils/api_routes/__init__.py                 |   2 -
 12 files changed, 87 insertions(+), 339 deletions(-)
... [11781 more characters]
````
</details>

**18. Bash** 
````
sed -n 700,900p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 7680 chars</summary>

````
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
    
... [5180 more characters]
````
</details>

**19. Bash** 
````
sed -n 1155,1560p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 14006 chars</summary>

````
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
    as_json = utils.assert_deserialize(response, 200)
    assert len(as_json["listItems"]) == 0
    assert len(as_json["recipeReferences"]) == 0


def test_shopping_l
... [11506 more characters]
````
</details>

**20. Bash** 
````
cat frontend/app/plugins/axios.ts; grep -rn "recipeQuantity\|recipeScale" frontend/app --include=*.vue | head; grep -n "spa\|mount_spa\|404" mealie/app.py mealie/routes/spa/__init__.py | head -20
````
<details><summary>result, 9708 chars</summary>

````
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

/** A failed read shows up as missing content, and some are expected to fail, so only writes get the generic notice. */
const READ_METHODS = ["get", "head", "options"];

type RetriableConfig = InternalAxiosRequestConfig & { _retriedAfterRefresh?: boolean };

/**
 * Whether a failed request needs the generic notice because nothing else reports it.
 *
 * Mealie's own errors carry a message the interceptor shows. A write rejected before it reaches Mealie
 * (by a reverse proxy, a dropped connection, a redirect the browser cannot follow) carries none, and the
 * user would otherwise see nothing happen. A 401 is left to the session handling.
 */
function isUnreportedWriteFailure(error: any, config: RetriableConfig | undefined): boolean {
  if (!config || config.suppressAlert || axios.isCancel(error)) {
    return false;
  }

  if (READ_METHODS.includes(config.method?.toLowerCase() ?? "get")) {
    return false;
  }

  return error?.response?.status !== 401;
}

function getErrorDetailMessage(detail: unknown): string | null {
  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
    return detail.message;
  }

  if (Array.isArray(detail)) {
    const messages = detail
      .map((item) => {
        if (!item || typeof item !== "object" || typeof item.msg !== "string") {
          return null;
        }

        const location = Array.isArray(item.loc)
          ? item.loc.filter((part: unknown): part is string | number => typeof part === "string" || typeof part === "number")
          : [];
        if (["body", "query", "path", "header", "cookie"].includes(location[0])) {
          location.shift();
        }
        const field = location.join(".");
        return field ? `${field}: ${item.msg}` : item.msg;
      })
      .filter((message): message is string => 
... [7208 more characters]
````
</details>

**21. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path
def sub(p, old, new, count=1):
    t = Path(p).read_text()
    assert t.count(old) == count, (p, old, t.count(old))
    Path(p).write_text(t.replace(old, new))
def cut(p, start, end):
    t = Path(p).read_text()
    a, b = t.index(start), t.index(end) if end else len(t)
    Path(p).write_text(t[:a] + t[b:])

s = "mealie/services/household_services/shopping_lists.py"
cut(s, "    def remove_recipe_ingredients_from_list(", "    def create_one_list(")
sub(s, "    ShoppingListItemRecipeRefOut,\n", "")
c = "mealie/routes/households/controller_shopping_lists.py"
t = Path(c).read_text()
a = t.index('    @router.post("/{item_id}/recipe/{recipe_id}/delete"')
m = t.find("\n    @router.", a + 10)
Path(c).write_text(t[:a].rstrip() + "\n" + (t[m:] if m != -1 else ""))
sub(c, "    ShoppingListRemoveRecipeParams,\n", "")
sc = "mealie/schema/household/group_shopping_list.py"
sub(sc, "class ShoppingListRemoveRecipeParams(MealieModel):\n    recipe_decrement_quantity: float = 1\n", "")
t = Path(sc).read_text(); Path(sc).write_text(re.sub(r"\n\n\n\n+", "\n\n\n", t).rstrip() + "\n")

sp = "spec/product/cooking/shopping-lists/"
r = sp + "recipes-on-lists.md"
sub(r, "Putting the ingredients of recipes on a list and taking them off again.", "Putting the ingredients of recipes on a list.")
cut(r, "#### Removing a recipe takes its share off the items", "#### A list shows a recipe while")
cut(r, "### Removing recipes in detail", "### Add to List dialog for recipes")
g = sp + "general.md"
sub(g, "the number of times a recipe is added or removed have", "the number of times a recipe is added have")
sub(g, "adding or removing recipes all answer", "adding recipes all answer")
sub(g, "adding or removing recipes does not change it.", "adding recipes does not change it.")
w = sp + "web-app-pages.md"
sub(w, "a card for each with the times it was added, a minus button that removes it once and a plus button that adds it once more.\n",
 "a card for each with the times it was added, a minus button and a plus button that adds it once more.\nThe server takes no call to remove a recipe, so the minus button changes nothing.\n")

tf = "tests/integration_tests/user_household_tests/test_group_shopping_lists.py"
sub(tf, "def test_shopping_list_remove_recipe_ignores_checked_items(", "def test_shopping_list_add_recipe_ignores_checked_items(")
sub(tf, '''    # remove one instance of the recipe; only the unchecked items should change
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
        headers=unique_user.token,
    )
''', '''    # add the recipe a negative number of times; only the unchecked items should change
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify(
            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=-1).mo
... [1944 more characters]
````
<details><summary>result, 7036 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 1ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 2ms
[17:09:09] INFO     python-dotenv could not find configuration file   main.py:69
                    /work/mealie/.env.                                          
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
INFO     2027-01-01T17:09:10 - Generating schema exports...
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 13 errors (13 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
12 files reformatted, 837 files left unchanged
INFO     2027-01-01T17:09:10 - Generating pytest routes...
WARNING  2027-01-01T17:09:11 - Secrets directory '/run/secrets' does not exist
WARNING  2027-01-01T17:09:11 - Secrets directory '/run/secrets' does not exist
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/main.py", line 59, in <module>
    main()
    ~~~~^^
  File "/work/mealie/dev/code-generation/main.py", line 55, in main
    func()
    ~~~~^^
  File "/work/mealie/dev/code-generation/gen_py_pytest_routes.py", line 76, in main
    from mealie.app import app
  File "/work/mealie/mealie/app.py", line 26, in <module>
    from mealie.routes import router, spa, utility_routes
  File "/work/mealie/mealie/routes/__init__.py", line 3, in <module>
    from . import (
    ...<14 lines>...
    )
  File "/work/mealie/mealie/routes/admin/__init__.py", line 1, in <module>
    from mealie.routes._base.routers import AdminAPIRouter
  File "/work/mealie/mealie/routes/_base/__init__.py", line 1, in <module>
    from .base_controllers import *
  File "/work/mealie/mealie/routes/_base/base_controllers.py", line 9, in <module>
    from mealie.core.dependencies.dependencie
... [4536 more characters]
````
</details>

**22. Bash** 
````
git diff mealie/schema/household/__init__.py mealie/schema/user/__init__.py; grep -n "ruff\|subprocess" dev/code-generation/gen_py_schema_exports.py dev/code-generation/utils/*.py; grep -n 'tasks."py:format"' -A4 mise.toml
````
<details><summary>result, 4101 chars</summary>

````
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
 from .webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave, WebhookType
 
 __all__ = [
-    "HouseholdPreferencesCreate",
-    "HouseholdPreferencesOut",
-    "HouseholdPreferencesSave",
-    "HouseholdPreferencesUpdate",
+    "HouseholdAdminUpdate",
+    "HouseholdCreate",
+    "HouseholdOut",
+    "HouseholdPagination",
+    "HouseholdRecipeBase",
+    "HouseholdRecipeCreate",
+    "HouseholdRecipeOut",
+    "HouseholdRecipeSummary",
+    "HouseholdRecipeUpdate",
+    "HouseholdSave",
+    "HouseholdSummary",
+    "HouseholdUpdate",
+    "HouseholdUserSummary",
     "WebhookCreate",
     "WebhookOut",
     "WebhookPagination",
     "WebhookSave",
     "WebhookType",
+    "HouseholdStatistics",
+    "GroupRecipeActionCreate",
+    "GroupRecipeActionOut",
+    "GroupRecipeActionPagination",
+    "GroupRecipeActionPayload",
+    "GroupRecipeActionSave",
+    "GroupRecipeActionType",
     "GroupEventNotifierCreate",
     "GroupEventNotifierOptions",
     "GroupEventNotifierOptionsOut",
@@ -86,7 +101,11 @@ __all__ = [
     "GroupEventNotifierSave",
     "GroupEventNotifierUpdate",
     "GroupEventPagination",
-    "HouseholdStatistics",
+    "HouseholdPreferencesCreate",
+    "HouseholdPreferencesOut",
+    "HouseholdPreferencesSave",
+    "HouseholdPreferencesUpdate",
+    "SetPermissions",
     "ShoppingListAddRecipeParams",
     "ShoppingListAddRecipeParamsBulk",
     "ShoppingListCreate",
@@ -106,33 +125,12 @@ __all__ = [
     "ShoppingListOut",
     "ShoppingListPagination",
     "ShoppingListRecipeRefOut",
-    "ShoppingListRemoveRecipeParams",
     "ShoppingListSave",
     "ShoppingListSummary",
     "ShoppingListUpdate",
-    "HouseholdAdminUpdate",
-    "HouseholdCreate",
-    "HouseholdOut",
-    "HouseholdPagination",
-    "HouseholdRecipeBase",
-    "HouseholdRecipeCreate",
-    "HouseholdRecipeOut",
-    "HouseholdRecipeSummary",
-    "HouseholdRecipeUpdate",
-    "HouseholdSave",
-    "H
... [1601 more characters]
````
</details>

The generator also reordered unrelated export lists, so I'm reverting that noise and keeping only the removed export. Then I'll regenerate the test route helpers.


**23. Bash** 
````
git checkout -q -- 'mealie/schema/*/__init__.py' && sed -i '/ShoppingListRemoveRecipeParams/d' mealie/schema/household/__init__.py && PRODUCTION=False TESTING=True uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -3; git status --short; git diff tests/utils mealie/routes
````
<details><summary>result, 2871 chars</summary>

````
                    /work/mealie/.env.                                          
[INFO|main|L54] 2027-01-01T17:09:19: Generating pytest routes...
[WARNING|settings|L110] 2027-01-01T17:09:20: Secrets directory '/run/secrets' does not exist
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/group_shopping_list.py
 M mealie/services/household_services/shopping_lists.py
 M spec/product/cooking/shopping-lists/general.md
 M spec/product/cooking/shopping-lists/recipes-on-lists.md
 M spec/product/cooking/shopping-lists/web-app-pages.md
 M tests/integration_tests/user_household_tests/test_group_shopping_lists.py
 M tests/utils/api_routes/__init__.py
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
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 3d8dcc2..e691ef6 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -482,11 +482,6 @@ def households_shopping_lists_item_id_recipe_recipe_id(item_id, recipe_id):
     return f"{prefix}/households/shopping/lists/{item_id}/recipe/{recipe_id}"
 
 
-def households_shopping_li
... [371 more characters]
````
</details>

**24. Bash** 
````
uv run --frozen ruff format --check mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie/services/household_services/shopping_lists.py mealie/routes/households/controller_shopping_lists.py 2>&1 | tail -3
grep -rln "shopping/lists\|households_shopping" tests | grep "\.py$" | grep -v utils/api
cat > /tmp/test_tmp_gone.py <<'EOF'
def test_gone(api_client, unique_user):
    r = api_client.post("/api/households/shopping/lists/00000000-0000-4000-8000-000000000000/recipe/00000000-0000-4000-8000-000000000000/delete", headers=unique_user.token)
    print("STATUS", r.status_code, r.text[:100])
EOF
cp /tmp/test_tmp_gone.py tests/integration_tests/test_tmp_gone.py; uv run --frozen pytest -q -s -p no:logging tests/integration_tests/test_tmp_gone.py 2>&1 | grep -E "STATUS|passed|failed"; rm tests/integration_tests/test_tmp_gone.py
````
<details><summary>result, 1057 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
711 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 2 source files
tests/integration_tests/admin_tests/test_admin_user_actions.py
tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py
tests/integration_tests/user_household_tests/test_shopping_list_labels.py
tests/integration_tests/user_household_tests/test_group_shopping_lists.py
tests/integration_tests/user_household_tests/test_group_shopping_list_items.py
tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py
tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py
STATUS 404 {"detail":"Not Found"}
````
</details>

**25. Bash** 
````
sed -i 's/^The server takes no call to remove a recipe, so the minus button changes nothing\.$/The server takes no call to remove a recipe, so the minus button changes nothing and a notice says that the request failed./' spec/product/cooking/shopping-lists/web-app-pages.md && grep -n "minus" spec/product/cooking/shopping-lists/web-app-pages.md; ls tests; grep -rniE "minus|recipe.*delete|removeRecipe" tests/e2e 2>/dev/null | head; grep -rn "request-failed-with-status\"" frontend/app/lang/messages/en-US.json
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py tests/integration_tests/user_household_tests/test_shopping_list_labels.py tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py $(grep -rlE "permission" tests --include='test_*route*.py') 2>&1 | tail -8
````

**26. Bash** 
````
grep -rln "households/shopping/lists" tests --include=*.py --include=*.json | grep -v utils/api; git diff spec
````
<details><summary>result, 1585 chars</summary>

````
202:If recipes are linked, the page shows their number and a card for each with the times it was added, a minus button and a plus button that adds it once more.
203:The server takes no call to remove a recipe, so the minus button changes nothing and a notice says that the request failed.
402:The linked recipes and their plus and minus buttons are disabled.
__init__.py
__pycache__
conftest.py
data
e2e
fixtures
integration_tests
multitenant_tests
unit_tests
utils
184:    "request-failed-with-status": "The request failed with status {status}. Your changes may not have been saved.",
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T17:10:00: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T17:10:00: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T17:10:00: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:10:00: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:10:00: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:10:00: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:10:00: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:10:00: Generating Default User
[This command modified 1 file you've previously read: spec/product/cooking/shopping-lists/web-app-pages.md. Call Read before editing.]
````
</details>
<details><summary>result, 5318 chars</summary>

````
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
 
-A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
+A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding recipes does not change it.
 Unchecking it counts it again.
 
 Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
diff --git a/spec/product/cooking/shopping-lists/recipes-on-lists.md b/spec/product/cooking/shopping-lists/recipes-on-lists.md
index 9dbf333..ac443e8 100644
--- a/spec/product/cooking/shopping-lists/recipes-on-lists.md
+++ b/spec/product/cooking/shopping-lists/recipes-on-lists.md
@@ -4,7 +4,7 @@
 
 ### Recipes on lists
 
-Putting the ingredients of recipes on a list and taking them off again.
+Putting the ingredients of recipes on a list.
 
 Verified by: integration test
 
@@ -31,14 +31,6 @@ The items record the inner recipe; the list records only the recipe that was add
 
 Verified by: integration test
 
-#### Removing a recipe takes its share off the items
-
-Removing a recipe a number of times (default 1) lowers each unchecked item that records it by
... [2818 more characters]
````
</details>

**27. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py tests/integration_tests/user_household_tests/test_shopping_list_labels.py tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED" /tmp/t.log | tail -10; grep -rlE "can_organize|canOrganize|AdminAPIRouter" tests | grep -i "route\|permission"
````
<details><summary>result, 513 chars</summary>

````
0
tests/integration_tests/test_route_permissions.py
tests/integration_tests/__pycache__/test_route_permissions.cpython-314-pytest-9.2.0.pyc
tests/integration_tests/user_household_tests/test_organize_permissions.py
tests/integration_tests/user_household_tests/__pycache__/test_household_permissions.cpython-314-pytest-9.2.0.pyc
tests/integration_tests/user_household_tests/__pycache__/test_organize_permissions.cpython-314-pytest-9.2.0.pyc
tests/integration_tests/user_household_tests/test_household_permissions.py
````
</details>

**28. Bash** 
````
uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/test_route_permissions.py tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/user_household_tests/test_group_shopping_list_items.py tests/integration_tests/user_household_tests/test_shopping_list_labels.py tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py tests/integration_tests/admin_tests/test_admin_user_actions.py -o addopts="" -q 2>&1 | grep -E "passed|failed|^FAILED|^ERROR" | tail -10
git commit -qam 'feat!: remove taking a recipe off a shopping list

People delete or check off the items instead, and the numbers confused
them.

BREAKING CHANGE: POST
/api/households/shopping/lists/{id}/recipe/{recipe_id}/delete is gone and
now answers 404. Adding recipes and the recipes that a list shows are
unchanged. Tests of behaviour that stays, such as checked items and
merging across units, now get there by adding recipes.

The web app follows in a separate change; until then its minus button on
a linked recipe only shows a failure notice. Its generated types still
have ShoppingListRemoveRecipeParams.
````
<details><summary>result, 769 chars</summary>

````
229 passed in 113.72s (0:01:53)
🔍 4 Total (in 30ms) 🔗 4 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
 .../test_group_shopping_lists.py                   | 345 +--------------------
 tests/utils/api_routes/__init__.py                 |   5 -
 9 files changed, 22 insertions(+), 495 deletions(-)
  copy-change  214a1f4 feat!: always append when the meal plan is copied
* list-change  ce7ea0f feat!: remove taking a recipe off a shopping list
  main         7894dd0 feat!: refuse to delete a user who owns recipes
  users-change 7894dd0 feat!: refuse to delete a user who owns recipes
  zip-change   6fb19ae feat!: remove creating a recipe from an export zip
````
</details>

I removed `POST /api/households/shopping/lists/{id}/recipe/{recipe_id}/delete`, which now answers 404, and committed it on `list-change`. The 229 tests in the files I ran passed, including the route permission test, and the spec check reported no problems. I didn't run the full test suite.

**Until the web app change lands**
- The minus button on a linked recipe is still there. Clicking it changes nothing and shows a "request failed with status 404" notice.
- The web app's generated types still include `ShoppingListRemoveRecipeParams`. I didn't regenerate them, since you asked for server only and the web app's dependencies aren't installed.

**What changed**
- **Server:** the route, the service method behind it, its request schema and the test route helper are gone. Adding recipes and the list's recipe handling are unchanged.
- **Tests:** I deleted the tests that only covered removal. Where a test also covered something that stays (checked items, merging across units, zero quantities), I rewrote or trimmed it.
- **Generator:** it also reordered unrelated export lists, so I left those out of the commit.

**Spec changes you didn't ask for**
- **Linked recipes under the list:** now says the minus button changes nothing and shows a failure notice. The web app change needs to update this.

No decisions or kinds of verification changed, and there's nothing new to check by hand. The other spec edits only delete or trim wording about removing recipes.
