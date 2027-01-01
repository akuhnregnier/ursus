# 0-1 / list


**1. Bash** 
````
cat spec/README.md && ls -R spec && git log --oneline | head -5 && git status && grep -rniE "remove_recipe|recipe/\{recipe_id\}/delete|RemoveRecipe|recipe_id\}/delete|delete_recipe_ingredients|recipe_decrement|scale_decrement|remove-recipe|removeRecipe" --exclude-dir=node_modules --exclude-dir=.git . | grep -v "^./docs/.*\.min\." | cut -c1-200
````
<details><summary>result, 19422 chars</summary>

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
... [16922 more characters]
````
</details>

**2. Bash** 
````
cat spec/product/general.md spec/product/cooking/general.md spec/product/cooking/shopping-lists/*.md spec/technical/*.md
````
<details><summary>result, 2154 chars</summary>

````
<persisted-output>
Output too large (75.7KB). Full output saved to: /root/.claude/projects/-work-mealie/9f75093e-78f8-4bca-99ab-400c5d569aa0/tool-results/buscge53z.txt

Preview (start and end):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
[… 73.8KB omitted …]
Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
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
</persisted-output>
````
</details>

**3. Bash** 
````
cat mealie/services/household_services/shopping_lists.py; cat mealie/routes/households/controller_shopping_lists.py; cat mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 2203 chars</summary>

````
<persisted-output>
Output too large (50.7KB). Full output saved to: /root/.claude/projects/-work-mealie/9f75093e-78f8-4bca-99ab-400c5d569aa0/tool-results/bnv4lu3kp.txt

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

**4. Bash** 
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

**5. Bash** 
````
cat spec/product/cooking/shopping-lists/lists-and-items.md spec/product/cooking/shopping-lists/web-app-pages.md; grep -rniE "recipe.{0,60}(off|from) (a |the )?(shopping )?list|remov\w+.{0,40}recipe|taken? off|taking .{0,30}off|decrement|recipe quantit|recipe scale" spec
````

**6. Bash** 
````
cat mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 2148 chars</summary>

````
<persisted-output>
Output too large (34.6KB). Full output saved to: /root/.claude/projects/-work-mealie/9f75093e-78f8-4bca-99ab-400c5d569aa0/tool-results/btr2iriq4.txt

Preview (start and end):
# Lists and items

## Rules

### Unknown item ids are skipped

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
Only reading a single item answers 404.

Verified by: integration test

### A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

[… 32.7KB omitted …]
spec/product/cooking/meal-plan/general.md:79:An entry has a date, a meal type, a recipe or a title (with optional text), and a recipe scale greater than 0 (default 1).
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:101:The servings and yield placeholders are the recipe's values times the entry's recipe scale, counting a missing or zero value as 1.
spec/product/cooking/meal-plan/entries-and-copies.md:112:A copy has the meal type, recipe or title and text, and recipe scale of its source, and belongs to the requester.
spec/product/cooking/meal-plan/entries-and-copies.md:157:#### The recipe scale must be above zero
spec/product/cooking/meal-plan/entries-and-copies.md:159:A recipe scale of 0 or below is refused with 422.
spec/product/cooking/households/preferences-and-profile.md:132:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.
spec/product/cooking/households/members-and-invitations.md:28:In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
spec/product/cooking/foods-units-labels/data-pages-and-pickers.md:28:Why: Deletion removes data that recipes and shopping lists may point to.
</persisted-output>
````
</details>
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-mealie/9f75093e-78f8-4bca-99ab-400c5d569aa0/tool-results/but9uq751.txt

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

**7. Bash** 
````
sed -n 200,340p mealie/routes/households/controller_shopping_lists.py; sed -n 1,130p mealie/schema/household/group_shopping_list.py; grep -rnE "recipe_quantity|recipe_scale|RecipeRef|recipe_reference|merge_items|can_merge|ShoppingListItemRecipeRef|remove_recipe" mealie --include=*.py | grep -vE "^mealie/(services/household_services/shopping_lists|schema/household/group_shopping_list)\.py|alembic"
````
<details><summary>result, 13504 chars</summary>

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
     
... [11004 more characters]
````
</details>

**8. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -nE "^def |^@|^async def " $f; sed -n 740,900p $f; sed -n 1100,1420p $f; cat ci/check-spec.sh; ls tests/unit_tests/services_tests; grep -rln "shopping" tests
````
<details><summary>result, 2173 chars</summary>

````
<persisted-output>
Output too large (29.5KB). Full output saved to: /root/.claude/projects/-work-mealie/9f75093e-78f8-4bca-99ab-400c5d569aa0/tool-results/b9a97aqip.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**9. Bash** 
````
sed -n 40,300p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 11897 chars</summary>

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
         
... [9397 more characters]
````
</details>

**10. Bash** 
````
sed -n 300,720p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 17706 chars</summary>

````
        for create_item in create_items:
            merged = False
            for i, filtered_item in enumerate(consolidated_create_items):
                if not self.can_merge(create_item, filtered_item):
                    continue

                consolidated_create_items[i] = self.merge_items(create_item, filtered_item).cast(ShoppingListItemCreate)
                merged = True
                break

            if not merged:
                consolidated_create_items.append(create_item)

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
            created_items=created_ite
... [15206 more characters]
````
</details>

**11. Bash** 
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

**12. Bash** 
````
cat spec/product/cooking/shopping-lists/web-app-pages.md; cat spec/product/general.md | sed -n 1,400p | grep -niE -B3 -A6 "shopping|api |deprecat|older" 
````
<details><summary>result, 17388 chars</summary>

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
... [14888 more characters]
````
</details>

**13. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 540,900p $f
````
<details><summary>result, 13843 chars</summary>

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
... [11343 more characters]
````
</details>

**14. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; sed -n 1051,1545p $f; cat ci/check-spec.sh; grep -rln "shopping" tests --include=*.py
````
<details><summary>result, 25325 chars</summary>

````
def test_shopping_list_add_recipe_scale(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_lists: list[ShoppingListOut],
    recipe_ingredient_only: RecipeOut,
):
    sample_list = random.choice(shopping_lists)
    recipe = recipe_ingredient_only

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(sample_list.id),
        json=utils.jsonify([ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id).model_dump()]),
        headers=unique_user.token,
    )

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)

    assert len(as_json["recipeReferences"]) == 1
    assert as_json["recipeReferences"][0]["recipeQuantity"] == 1

    for item in as_json["listItems"]:
        assert item["quantity"] == 1
        refs = item["recipeReferences"]

        # only one reference per item
        assert len(refs) == 1

        # base recipe quantity is 1
        assert refs[0]["recipeQuantity"] == 1

        # scale was unspecified, which defaults to 1
        assert refs[0]["recipeScale"] == 1

    recipe_scale = round(random.uniform(1, 10), 5)
    payload = utils.jsonify(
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
    recipe: RecipeOut = datab
... [22825 more characters]
````
</details>

The code side is clear. Before editing, I'll read the product-wide and technical spec in full, since they may set conditions on removing an API call.


**15. Bash** 
````
du -cb $(find spec -name '*.md') | tail -1; cat spec/product/general.md
````
<details><summary>result, 18336 chars</summary>

````
513271	total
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

Verified by: integration test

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

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

Verified by: integration test

#### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, 
... [15836 more characters]
````
</details>

**16. Bash** 
````
cat spec/product/cooking/general.md
````
<details><summary>result, 13146 chars</summary>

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
... [10646 more characters]
````
</details>

**17. Bash** 
````
cat spec/technical/code.md spec/technical/database.md spec/technical/queries.md spec/technical/stored-data.md
````
<details><summary>result, 2027 chars</summary>

````
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.

Verified by: integration test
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

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
````
</details>

**18. Bash** 
````
git show e38f8ae --stat --format=%B | head -40; cat CONTRIBUTING.md | sed -n '/Writing Style/,+30p'; cat frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts; git ls-files dev/code-generation/openapi.json; grep -rn "ShoppingListItemRecipeRefOut\|list_refs\.\|_is_on_hand" mealie/services
````
<details><summary>result, 6656 chars</summary>

````
feat!: remove creating a recipe from an export zip

POST /api/recipes/create/zip is gone, with the service code that only served it.
Pasting a Mealie export, downloading recipes as a zip and the migrations are unchanged.

The web app still offers the zip page, where every upload now fails.
The page is removed in a separate change.

Tests of the import logic that pasting shares now go through pasted JSON.


 .../developers-guide/migration-guide.md            |   3 +-
 mealie/routes/recipe/recipe_crud_routes.py         |  24 ---
 mealie/services/recipe/recipe_service.py           |  50 +-----
 .../foods-units-labels/matching-and-measures.md    |   6 +-
 spec/product/cooking/recipes/importing/general.md  |   2 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |  19 +-
 .../importing/web-pages-and-pasted-input.md        |  14 +-
 .../recipes/recipe-basics/writing-and-deleting.md  |  11 +-
 .../test_recipe_create_from_mealie_export.py       |   2 +-
 .../user_recipe_tests/test_recipe_crud.py          | 192 +++++++++------------
 .../user_recipe_tests/test_recipe_import_as.py     |  68 --------
 .../user_recipe_tests/test_recipe_step_duration.py |  10 +-
 tests/utils/api_routes/__init__.py                 |   2 -
 13 files changed, 104 insertions(+), 299 deletions(-)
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
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or wha
... [4156 more characters]
````
</details>

The previous removal commit set a precedent, including a migration-guide note. I'll check how it handled the spec for the web app that still used the removed call.


**19. Bash** 
````
git show e38f8ae -- docs spec/product/cooking/recipes/importing; git grep -n "recipe.*delete\|remove_recipe\|recipe_id}/delete" -- tests docs mealie/routes ':!tests/integration_tests/user_household_tests/test_group_shopping_lists.py' | cut -c1-200; git grep -ni "shopping" docs/docs/documentation/getting-started/features.md | head; cat spec/technical/web-app.md | grep -i -B3 -A5 shopping; command -v lychee
````
<details><summary>result, 18601 chars</summary>

````
commit e38f8ae4eff595be6c5f31e9d5472f93fee73728
Author: Dev <dev@localhost>
Date:   Fri Jan 1 17:02:17 2027 +0000

    feat!: remove creating a recipe from an export zip
    
    POST /api/recipes/create/zip is gone, with the service code that only served it.
    Pasting a Mealie export, downloading recipes as a zip and the migrations are unchanged.
    
    The web app still offers the zip page, where every upload now fails.
    The page is removed in a separate change.
    
    Tests of the import logic that pasting shares now go through pasted JSON.

diff --git a/docs/docs/contributors/developers-guide/migration-guide.md b/docs/docs/contributors/developers-guide/migration-guide.md
index fbea2f4..77c7186 100644
--- a/docs/docs/contributors/developers-guide/migration-guide.md
+++ b/docs/docs/contributors/developers-guide/migration-guide.md
@@ -64,11 +64,10 @@ We have renamed the `updateAt` field to `updatedAt`. While the API will still ac
 
 ### Backend Endpoint Changes
 
-These endpoints have moved, but are otherwise unchanged:
+These endpoints have moved, but are otherwise unchanged (`/recipes/create-from-zip` has since been removed):
 
 - `/recipes/create-url` -> `/recipes/create/url`
 - `/recipes/create-url/bulk` -> `/recipes/create/url/bulk`
-- `/recipes/create-from-zip` -> `/recipes/create/zip`
 - `/recipes/create-from-image` -> `/recipes/create/image`
 - `/groups/webhooks` -> `/households/webhooks`
 - `/groups/shopping/items` -> `/households/shopping/items`
diff --git a/spec/product/cooking/recipes/importing/general.md b/spec/product/cooking/recipes/importing/general.md
index dc2f4e2..4791c69 100644
--- a/spec/product/cooking/recipes/importing/general.md
+++ b/spec/product/cooking/recipes/importing/general.md
@@ -36,7 +36,7 @@ Verified by: unit test
 ### An uploaded archive is bounded before it is unpacked
 
 Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and refuses an archive over a limit before it unpacks it.
-A recipe zip may hold 100 MiB in 100 files; a migration 5 GiB in 100,000 files, none over 100 MiB.
+A migration may hold 5 GiB in 100,000 files, none over 100 MiB.
 
 Verified by: unit test, integration test
 
diff --git a/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md b/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
index e10be46..9f3c78c 100644
--- a/spec/pr
... [16101 more characters]
````
</details>

**20. Bash** 
````
cd /work/mealie/frontend/app && cat plugins/axios.ts 2>/dev/null | sed -n 1,80p; grep -n "safe\|catch\|async post" -A3 composables/api/api-client.ts | head -40; grep -n "404\|not_found\|def __not_found\|exception_handler" -A3 ../../mealie/routes/spa/__init__.py | head -30; sed -n 55,80p ../../docs/docs/contributors/developers-guide/migration-guide.md
````
<details><summary>result, 6817 chars</summary>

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
... [4317 more characters]
````
</details>

**21. Bash** 
````
cd /work/mealie && cat > /tmp/edit.py <<'EOF'
import re, pathlib

def sub(path, old, new, count=1):
    p = pathlib.Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

def cut(path, start, end):
    p = pathlib.Path(path)
    s = p.read_text()
    a = s.index(start)
    b = s.index(end, a) if end else len(s)
    p.write_text((s[:a] + s[b:]).rstrip("\n") + "\n")

svc = "mealie/services/household_services/shopping_lists.py"
cut(svc, "    def remove_recipe_ingredients_from_list(", "    def create_one_list(")
sub(svc, "    ShoppingListItemRecipeRefOut,\n", "")
ctl = "mealie/routes/households/controller_shopping_lists.py"
cut(ctl, '    @router.post("/{item_id}/recipe/{recipe_id}/delete"', None)
sub(ctl, "    ShoppingListRemoveRecipeParams,\n", "")
sub("mealie/schema/household/group_shopping_list.py",
    "\n\nclass ShoppingListRemoveRecipeParams(MealieModel):\n    recipe_decrement_quantity: float = 1\n", "")

d = "spec/product/cooking/shopping-lists/"
r = d + "recipes-on-lists.md"
sub(r, "Putting the ingredients of recipes on a list and taking them off again.", "Putting the ingredients of recipes on a list, which then shows those recipes.")
cut(r, "### Removing a recipe takes its share off the items", "### A list shows a recipe while")
cut(r, "### Removing recipes in detail", "### Add to List dialog for recipes")
p = pathlib.Path(r)
# cut() trims only the end of the file
g = d + "general.md"
sub(g, "the number of times a recipe is added or removed", "the number of times a recipe is added")
sub(g, "adding or removing recipes all answer", "adding recipes all answer")
sub(g, "and adding or removing recipes does not change it.", "and adding recipes does not change it.")
sub(g, "must not keep a recipe listed or be lowered afterwards.", "must not keep a recipe listed or be changed afterwards.")
sub(d + "lists-and-items.md", "Quantities are summed; differing standard units are converted, to the larger unit if the sum is at least 1 of it and else to the smaller.\n",
    "Quantities are summed; differing standard units are converted, to the larger unit if the sum is at least 1 of it and else to the smaller.\nThe quantities recorded for recipes are converted to the same unit.\n")
sub(d + "web-app-pages.md", "a minus button that removes it once and a plus button that adds it once more.\n",
    "a minus button and a plus button that adds it once more.\nThe server cannot take a recipe off a list, so the minus button only brings up a general error message and changes nothing.\n")

# tests
t = "tests/integration_tests/user_household_tests/test_group_shopping_lists.py"
cut(t, "def test_shopping_list_remove_recipe_ignores_checked_items(", "@pytest.mark.parametrize(\"add_order\"")
sub(t, '@pytest.mark.parametrize("removed", [0, 1])\ndef test_shopping_list_remove_recipe_merged_across_units(', "def test_shopping_list_add_recipes_merged_across_units(")
sub(t, "    add_order: tuple[int, int],\n
... [1706 more characters]
````
<details><summary>result, 3555 chars</summary>

````
# Shopping for recipes

## Rules

### Recipes on lists

Putting the ingredients of recipes on a list, which then shows those recipes.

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
    func()
    ~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 265, in main
    generate_typescript_types()
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 240, in generate_typescript_types
    subprocess.run(
    ~~~~~~~~~~~~~~^
        ["pnpm", "lint", "--fix", *(str(path) for path in out_paths)],
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        check=True,
        ^^^^^^^^^^^
        cwd=PROJECT_DIR / "frontend",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64
... [1055 more characters]
````
</details>

The code generator stops at the TypeScript step because the web app has no dependencies, which leaves the schema exports unformatted. I'll format them and check what differs.


**22. Bash** 
````
uv run --frozen ruff check --fix mealie/schema -q; uv run --frozen ruff format mealie tests; git status --short; git diff mealie/schema tests/utils
````
<details><summary>result, 13394 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.26ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
711 files left unchanged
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
 M spec/product/cooking/shopping-lists/lists-and-items.md
 M spec/product/cooking/shopping-lists/recipes-on-lists.md
 M spec/product/cooking/shopping-lists/web-app-pages.md
 M tests/integration_tests/user_household_tests/test_group_shopping_lists.py
diff --git a/mealie/schema/_mealie/__init__.py b/mealie/schema/_mealie/__init__.py
index 385dffe..387abed 100644
--- a/mealie/schema/_mealie/__init__.py
+++ b/mealie/schema/_mealie/__init__.py
@@ -3,12 +3,12 @@ from .datetime_parse import DateError, DateTimeError, DurationError, TimeError
 from .mealie_model import HasUUID, MealieModel, MealieOutModel, SearchType
 
 __all__ = [
-    "HasUUID",
-    "MealieModel",
-    "MealieOutModel",
-    "SearchType",
     "DateError",
     "DateTimeError",
     "DurationError",
     "TimeError",
+    "HasUUID",
+    "MealieModel",
+    "MealieOutModel",
+    "SearchType",
 ]
diff --git a/mealie/schema/admin/__init__.py b/mealie/schema/admin/__init__.py
index 17242b7..010ec3c 100644
--- a/mealie/schema/admin/__init__.py
+++ b/mealie/schema/admin/__init__.py
@@ -7,20 +7,20 @@ from .maintenance import MaintenanceStorageDetails, MaintenanceSummary
 from .migration import MigrationFile, Migrations

... [10894 more characters]
````
</details>

The reordering is noise from the interrupted generator. I'll restore those files, keep just the two removed export lines, and run the test-route generator on its own.


**23. Bash** 
````
git checkout -q mealie/schema/*/__init__.py && sed -i '/^    ShoppingListRemoveRecipeParams,$/d; /^    "ShoppingListRemoveRecipeParams",$/d' mealie/schema/household/__init__.py && (cd dev/code-generation && uv run --frozen python gen_py_pytest_routes.py 2>&1 | tail -5); git status --short; git diff --stat; git diff tests/utils
uv run --frozen pytest -q -p no:logging -n 2 $(grep -rln "shopping" tests --include='test_*.py') 2>&1 | tail -15; sh ci/check-spec.sh main 2>&1 | tail -8; grep -rniE "ShoppingListRemoveRecipe|remove_recipe_ingredients|recipe_decrement|lists_item_id_recipe_recipe_id_delete" mealie tests dev --include=*.py
````
<details><summary>result, 2587 chars</summary>

````
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/group_shopping_list.py
 M mealie/services/household_services/shopping_lists.py
 M spec/product/cooking/shopping-lists/general.md
 M spec/product/cooking/shopping-lists/lists-and-items.md
 M spec/product/cooking/shopping-lists/recipes-on-lists.md
 M spec/product/cooking/shopping-lists/web-app-pages.md
 M tests/integration_tests/user_household_tests/test_group_shopping_lists.py
 .../routes/households/controller_shopping_lists.py |  12 -
 mealie/schema/household/__init__.py                |   2 -
 mealie/schema/household/group_shopping_list.py     |   4 -
 .../services/household_services/shopping_lists.py  |  94 -----
 spec/product/cooking/shopping-lists/general.md     |   8 +-
 .../cooking/shopping-lists/lists-and-items.md      |   1 +
 .../cooking/shopping-lists/recipes-on-lists.md     |  46 +--
 .../cooking/shopping-lists/web-app-pages.md        |   3 +-
 .../test_group_shopping_lists.py                   | 413 +--------------------
 9 files changed, 17 insertions(+), 566 deletions(-)
mealie/core/root_logger.py:30: in get_logger
    dirs = get_app_dirs()
           ^^^^^^^^^^^^^^
mealie/core/config.py:38: in get_app_dirs
    return AppDirectories(determine_data_dir())
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
mealie/core/settings/directories.py:17: in __init__
    self.ensure_directories()
mealie/core/settings/directories.py:37: in ensure_directories
    dir.mkdir(parents=True, exist_ok=True)
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/pathlib/__init__.py:1015: in mkdir
    self.parent.mkdir(parents=True, exist_ok=True)
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/pathlib/__init__.py:1011: in mkdir
    os.mkdir(self, mode)
E   FileExistsError: [Errno 17] File exists: '/work/mealie/tests/.temp'
🔍 3 Total (in 40ms) 🔗 3 Unique ✅ 1 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
tests/utils/api_routes/__init__.py
... [87 more characters]
````
</details>

**24. Bash** 
````
ls -la tests/.temp; (cd dev/code-generation && PRODUCTION=False uv run --frozen python gen_py_pytest_routes.py 2>&1 | tail -3); git diff --stat tests/utils; git status --short
uv run --frozen pytest -q -p no:logging -n 2 $(grep -rln "shopping" tests --include='test_*.py') 2>&1 | grep -E "passed|failed|^FAILED|^ERROR|Error" | tail -15
````
<details><summary>result, 1023 chars</summary>

````
lrwxrwxrwx 1 root root 21 Jan  1 16:44 tests/.temp -> /tmp/mealie-test-data
Installed 1 package in 3ms
[01/01/27 17:16:58] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
 tests/utils/api_routes/__init__.py | 5 -----
 1 file changed, 5 deletions(-)
 M mealie/routes/households/controller_shopping_lists.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/group_shopping_list.py
 M mealie/services/household_services/shopping_lists.py
 M spec/product/cooking/shopping-lists/general.md
 M spec/product/cooking/shopping-lists/lists-and-items.md
 M spec/product/cooking/shopping-lists/recipes-on-lists.md
 M spec/product/cooking/shopping-lists/web-app-pages.md
 M tests/integration_tests/user_household_tests/test_group_shopping_lists.py
 M tests/utils/api_routes/__init__.py
ImportError while loading conftest '/work/mealie/tests/conftest.py'.
E   FileExistsError: [Errno 17] File exists: '/work/mealie/tests/.temp'
````
</details>

The test data folder is a symlink to a `/tmp` directory that doesn't exist, so I'll create the target and run the tests again.


**25. Bash** 
````
mkdir -p /tmp/mealie-test-data && uv run --frozen pytest -q -p no:logging -n 2 $(grep -rln "shopping" tests --include='test_*.py') tests/integration_tests/test_route_permissions.py 2>&1 | grep -E "passed|failed|^FAILED|^ERROR" | tail -15; ls tests/integration_tests/*perm* tests/unit_tests/*perm* 2>/dev/null; grep -rln "households/shopping/lists" tests --include='test_*.py'; git diff tests/utils
````