# 0-211 / review


**1. Bash** 
````
cat spec/README.md && git status && git log --oneline -5 && git diff main...HEAD --stat
````
<details><summary>result, 10574 chars</summary>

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
... [8074 more characters]
````
</details>

**2. Bash** 
````
git diff main...HEAD -- . ':!tests/integration_tests'; git log main..HEAD --format='%B'
````
<details><summary>result, 13433 chars</summary>

````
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
diff --git a/mealie/schema/household/__init__.py b/mealie/schema/household/__init__.py
index 7e1ac90..a0e838f 100644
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
@@ -106,7 +105,6 @@ __all__ = [
     "ShoppingListOut",
     "ShoppingListPagination",
     "ShoppingListRecipeRefOut",
-    "ShoppingListRemoveRecipeParams",
     "ShoppingListSave",
     "ShoppingListSummary",
     "ShoppingListUpdate",
diff --git a/mealie/schema/household/group_shopping_list.py b/mealie/schema/household/group_shopping_list.py
index 77e81fe..662fdad 100644
--- a/mealie/schema/household/group_shopping_list.py
+++ b/mealie/schema/household/group_shopping_list.py
@@ -264,7 +264,3 @@ class ShoppingListAddRecipeParams(MealieModel):
 
 class ShoppingListAddRecipeParamsBulk(ShoppingListAddRecipeParams):
     recipe_id: UUID4
-
-
-class ShoppingListRemoveReci
... [10933 more characters]
````
</details>

**3. Bash** 
````
git diff main...HEAD -- tests/integration_tests
````
<details><summary>result, 19209 chars</summary>

````
diff --git a/tests/integration_tests/user_household_tests/test_group_shopping_lists.py b/tests/integration_tests/user_household_tests/test_group_shopping_lists.py
index 4e8f5fd..be01d12 100644
--- a/tests/integration_tests/user_household_tests/test_group_shopping_lists.py
+++ b/tests/integration_tests/user_household_tests/test_group_shopping_lists.py
@@ -748,13 +748,13 @@ def test_shopping_list_nested_recipe_refs_restored_when_unchecked(
     assert refs[0]["recipeQuantity"] == 1
 
 
-def test_shopping_list_remove_recipe_ignores_checked_items(
+def test_shopping_list_recipe_count_raised_when_unchecked(
     api_client: TestClient,
     unique_user: TestUser,
     shopping_list: ShoppingListOut,
     recipe_ingredient_only: RecipeOut,
 ):
-    # add a recipe to a list twice and check off one of its items
+    # add a recipe twice, check off its items, then add one of its ingredients once
     recipe = recipe_ingredient_only
     response = api_client.post(
         api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
@@ -763,55 +763,33 @@ def test_shopping_list_remove_recipe_ignores_checked_items(
         ),
         headers=unique_user.token,
     )
-    utils.assert_deserialize(response, 200)
+    items = utils.assert_deserialize(response, 200)["listItems"]
+    for item in items:
+        item["checked"] = True
 
-    response = api_client.get(
-        api_routes.households_shopping_lists_item_id(shopping_list.id),
-        headers=unique_user.token,
-    )
-    shopping_list_json = utils.assert_deserialize(response, 200)
-    checked_item = shopping_list_json["listItems"][0]
-    checked_item["checked"] = True
-    response = api_client.put(
-        api_routes.households_shopping_items_item_id(checked_item["id"]),
-        json=checked_item,
-        headers=unique_user.token,
-    )
+    response = api_client.put(api_routes.households_shopping_items, json=items, headers=unique_user.token)
     utils.assert_deserialize(response, 200)
 
-    # remove one instance of the recipe; only the unchecked items should change
     response = api_client.post(
-        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(shopping_list.id, recipe.id),
-        headers=unique_user.token,
-    )
-    utils.assert_deserialize(response, 200)
-
-    response = api_client.get(
-        api_routes.households_shopping_lists_item_id(shopping_list.id),
+        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
+        
... [16709 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/spec && ls -R . | head -60; cat product/cooking/shopping-lists/general.md product/cooking/shopping-lists/recipes-on-lists.md
````
<details><summary>result, 8996 chars</summary>

````
.:
README.md
product
technical

./product:
accounts
cooking
general.md

./product/accounts:
administration
general.md
users

./product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

./product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

./product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

./product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

./product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

./product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

./product/cooking/public-access:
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

Quantities, positions and the number of times a recipe is added have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

Verified by: integration test

### Calls on a list answer 
... [6496 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie && grep -rniE "remov|taking|take[sn]? .*off|decrement|lower" spec glossary* --include=*.md | grep -v "recipes-on-lists.md" | head -80; echo ----; grep -rniE "recipe/\{?[a-z_]*\}?/delete|remove_recipe|RemoveRecipe|removeRecipe|recipe_decrement|recipeDecrement|_is_on_hand" --exclude-dir={node_modules,.git,.venv,.nuxt,.output} . 
````
<details><summary>result, 15497 chars</summary>

````
grep: glossary*: No such file or directory
spec/technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
spec/product/general.md:58:#### What the product picks for removal, it shows first
spec/product/general.md:66:#### What the product picks for removal is at least 14 days old
spec/product/general.md:95:Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it.
spec/product/general.md:114:#### A removed file is really gone
spec/product/general.md:116:When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404.
spec/product/general.md:138:In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422.
spec/product/general.md:139:Blank entries looked like a fault and could hardly be tapped to remove them.
spec/product/general.md:251:For every name or title field added from now on that is required, spaces at both ends are removed before saving, and a value that is then empty is refused with 422.
spec/product/general.md:362:#### Temporary files are removed when the work ends
spec/product/general.md:364:Everything added from now on that writes temporary files removes them before its request or background job ends, also when it fails, and after a crash at the next start.
spec/product/general.md:407:Duplicates in the meal plan had to be removed by hand.
spec/product/general.md:413:A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name.
spec/product/general.md:434:Every new way of storing an uploaded photo removes its EXIF data, the GPS position included, after applying the orientation.
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/scheduled-tasks.md:27:Unchecked items stay, and the removal is announced like any other.
spec/product/accounts/administration/scheduled-tasks.md:66:When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
spec/product/accounts/administration/ai-and-first-time-setup.md:109:The AI step lets providers be added, changed and removed, each sav
... [12997 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/spec && grep -rniE "recipe" product/cooking/shopping-lists/ | grep -v "general.md:\|recipes-on-lists.md"; ls product/cooking/shopping-lists technical; grep -rniE "shopping|on hand|on-hand" --include=*.md technical product | grep -v "product/cooking/shopping-lists/" 
````
<details><summary>result, 19681 chars</summary>

````
product/cooking/shopping-lists/web-app-pages.md:84:Each list has its own page for signed-in users, showing its unchecked items by label, its checked items, its linked recipes and actions for the whole list.
product/cooking/shopping-lists/web-app-pages.md:200:#### Linked recipes under the list
product/cooking/shopping-lists/web-app-pages.md:202:If recipes are linked, the page shows their number and a card for each with the times it was added, a minus button that removes it once and a plus button that adds it once more.
product/cooking/shopping-lists/web-app-pages.md:207:#### Seeing which recipes an item is for
product/cooking/shopping-lists/web-app-pages.md:209:An unchecked item that records recipes linked to the list has a fork-and-knife button that shows or hides those recipes under it.
product/cooking/shopping-lists/web-app-pages.md:401:The linked recipes and their plus and minus buttons are disabled.
product/cooking/shopping-lists/lists-and-items.md:55:Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
product/cooking/shopping-lists/lists-and-items.md:77:The one exception is an item's recipe records, which are kept when the field is not sent.
product/cooking/shopping-lists/lists-and-items.md:79:Why: The change calls take a complete list or item, not a patch; recipe records are kept so that a caller who does not know them cannot lose them by accident.
product/cooking/shopping-lists/lists-and-items.md:107:A single list is returned with its items in position order, its recipes and its label order.
product/cooking/shopping-lists/lists-and-items.md:120:Deleting a list removes it with its items, recipe records and label order.
product/cooking/shopping-lists/lists-and-items.md:157:The times of the same recipe are added up.
product/cooking/shopping-lists/lists-and-items.md:173:Recipe records that are not sent are kept; an empty list of them clears them.
product/cooking/shopping-lists/lists-and-items.md:234:Each entry of the paged list read carries the list's name, owner, extras, recipes and label order, but no items and no item count.
product/cooking/shopping-lists/lists-and-items.md:254:A list change may carry listItems, as a list that was read does, but they are not saved; recipes and label order stay as they are too.
product/cooking/shopping-lists/lists-and-items.md:348:The old list keeps show
... [17181 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie && sed -n 440,620p mealie/services/household_services/shopping_lists.py; grep -n "remove_unused\|def bulk_\|recipe_scale\|recipe_quantity\|def \|checked" mealie/services/household_services/shopping_lists.py; cat spec/technical/general*.md | head -150
````
<details><summary>result, 12149 chars</summary>

````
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

            if isinstance(ingredient.food, IngredientFoodOut):
                if skip_on_hand and self._is_on_hand(li
... [9649 more characters]
````
</details>

**8. Bash** 
````
grep -rniE "on_hand|onhand|households_with_ingredient_food|households_with" tests/ | head -40; f=tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n "^def test\|recipe_increment_quantity\|recipeQuantity" $f; sed -n 160,180p mealie/services/household_services/shopping_lists.py; sed -n 102,160p mealie/services/household_services/shopping_lists.py; sed -n 320,356p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 14080 chars</summary>

````
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:25:def create_food(user: TestUser, on_hand: bool = False):
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:26:    if on_hand:
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:35:            id=uuid4(), name=random_string(), group_id=user.group_id, households_with_ingredient_food=households
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:40:def create_tool(user: TestUser, on_hand: bool = False):
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:41:    if on_hand:
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:50:            id=uuid4(), name=random_string(), group_id=user.group_id, on_hand=on_hand, households_with_tool=households
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:109:        api_params["includeFoodsOnHand"] = False
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:141:            params={"maxMissingFoods": 1, "includeFoodsOnHand": False, "foods": [str(food_1.id)]},
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:170:            params={"maxMissingTools": 1, "includeToolsOnHand": False, "tools": [str(tool_1.id)]},
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:240:@pytest.mark.parametrize("include_on_hand", [True, False])
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:241:def test_include_foods_on_hand(api_client: TestClient, unique_user: TestUser, include_on_hand: bool):
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:242:    on_hand_food = create_food(unique_user, on_hand=True)
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:243:    off_hand_food = create_food(unique_user, on_hand=False)
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:244:    recipe = create_recipe(unique_user, foods=[on_hand_food, off_hand_food])
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:252:                "includeFoodsOnHand": include_on_hand,
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:260:        if not include_on_hand:
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:272:@pytest.mark.parametrize("include_on_hand", [True, False])
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:273:def test_include_tools_on_hand(api_client: TestClient, unique_user:
... [11580 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/spec && sed -n 190,215p product/cooking/shopping-lists/web-app-pages.md; sed -n 385,410p product/cooking/shopping-lists/web-app-pages.md; sed -n 360,372p product/cooking/shopping-lists/lists-and-items.md; cat product/general.md | sed -n 1,30p; sed -n 250,265p product/general.md; grep -niE "shopping|recipe/|delete" technical/web-app.md technical/code.md technical/stored-data.md technical/database.md technical/queries.md | head -30; grep -rn "recipe/{recipeId}\|/delete" product/cooking/shopping-lists
````
<details><summary>result, 4530 chars</summary>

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


Checking an item off changes neither its position nor its list, and it stays on the list.
A checked item is never merged, so the same thing added again becomes a new item.

Verified by: integration test

#### Unchecking restores the recipe count

When unchecking brings a recipe back, the list's count is raised to the largest number of times any unchecked item records it, and never lowered.
A recipe that was only used inside another does not get an entry of its own.

Verified by: integration test

# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after 
... [2030 more characters]
````
</details>

I'm checking whether any test deleted with the removal was also the only test of a rule that still stands. I'll do that by breaking those rules in a throwaway copy.


**10. Bash** Mutate a temporary copy and run shopping list tests
````
d=$(mktemp -d) && cd /work/mealie && git archive HEAD | tar x -C "$d" && cd "$d" && f=mealie/services/household_services/shopping_lists.py && t=tests/integration_tests/user_household_tests/test_group_shopping_lists.py
run(){ PYTHONDONTWRITEBYTECODE=1 /work/mealie/.venv/bin/python -m pytest -q -p no:logging -p no:cacheprovider -n 2 "$@" 2>&1 | tail -6; }
cp $f /tmp/orig.$$
echo "== A: on-hand foods no longer skipped"; sed -i 's/if skip_on_hand and self._is_on_hand(list_id, ingredient.food):/if False:/' $f; git diff --no-index --stat /tmp/orig.$$ $f; run $t
cp /tmp/orig.$$ $f
echo "== B: adding merges into checked items"; python3 - <<'E'
p='mealie/services/household_services/shopping_lists.py'
s=open(p).read()
a=s.index('def bulk_create_items'); b=s.index('def bulk_update_items')
m=s[a:b].replace(' AND checked=false','')
m=m.replace('if not self.can_merge(existing_item, create_item):','if not self.can_merge(existing_item.model_copy(update={"checked": False}), create_item):')
open(p,'w').write(s[:a]+m+s[b:])
E
run $t
cp /tmp/orig.$$ $f; rm /tmp/orig.$$
echo "== unchanged copy"; run $t; echo "$d"; grep -n "mealie.__file__" /dev/null
````
<details><summary>result, 2039 chars</summary>

````
== A: on-hand foods no longer skipped
 /tmp/orig.190 => mealie/services/household_services/shopping_lists.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
[INFO|migration|L611] 2027-01-01T17:27:18: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:27:18: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:27:18: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:27:18: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:27:18: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:27:18: Generating Default User
== B: adding merges into checked items
[INFO|migration|L611] 2027-01-01T17:27:52: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:27:52: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:27:52: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:27:52: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:27:52: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:27:52: Generating Default User
== unchanged copy
[INFO|migration|L611] 2027-01-01T17:28:26: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:28:26: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:28:26: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:28:26: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:28:26: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:28:26: Generating Default User
/tmp/tmp.idrjQYrPqE
````
</details>

**11. Bash** Rerun mutation checks showing only test summaries
````
cd /tmp/tmp.idrjQYrPqE && f=mealie/services/household_services/shopping_lists.py && cp $f /tmp/orig.x
export PYTHONDONTWRITEBYTECODE=1
run(){ /work/mealie/.venv/bin/python -m pytest -q -p no:logging -p no:cacheprovider -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py 2>&1 | grep -E "^FAILED|passed|failed" | tail -12; }
/work/mealie/.venv/bin/python -c "import mealie;print(mealie.__file__)"
echo "== A: on hand not skipped"; sed -i 's/if skip_on_hand and self._is_on_hand(list_id, ingredient.food):/if False:/' $f; grep -c "if False:" $f; run; cp /tmp/orig.x $f
echo "== B: adding touches checked items"; python3 -I - <<'E'
p='mealie/services/household_services/shopping_lists.py'
s=open(p).read()
a=s.index('def bulk_create_items'); b=s.index('def bulk_update_items')
m=s[a:b].replace(' AND checked=false','').replace('self.can_merge(existing_item, create_item)','self.can_merge(existing_item.model_copy(update={"checked": False}), create_item)')
open(p,'w').write(s[:a]+m+s[b:])
E
run; cp /tmp/orig.x $f
echo "== unchanged"; run
````
<details><summary>result, 150 chars</summary>

````
/tmp/tmp.idrjQYrPqE/mealie/__init__.py
== A: on hand not skipped
1
== B: adding touches checked items
== unchanged
Shell cwd was reset to /work/mealie
````
</details>

**12. Bash** 
````
cd /tmp/tmp.idrjQYrPqE; export PYTHONDONTWRITEBYTECODE=1; /work/mealie/.venv/bin/python -m pytest -p no:cacheprovider -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py > /tmp/out.txt 2>&1; echo $?; grep -vE "^\[(INFO|DEBUG|WARN)" /tmp/out.txt | tail -30
````
<details><summary>result, 180 chars</summary>

````
0
bringing up nodes...
bringing up nodes...

...............................                                          [100%]
31 passed in 22.67s
Shell cwd was reset to /work/mealie
````
</details>

**13. Bash** Run both mutation checks with full output captured
````
cd /tmp/tmp.idrjQYrPqE; export PYTHONDONTWRITEBYTECODE=1; f=mealie/services/household_services/shopping_lists.py; cp /tmp/orig.x $f
run(){ /work/mealie/.venv/bin/python -m pytest -p no:cacheprovider -n 2 tests/integration_tests/user_household_tests/test_group_shopping_lists.py > /tmp/out.txt 2>&1; echo "exit $?"; grep -E "^FAILED|[0-9]+ (passed|failed)" /tmp/out.txt | tail -8; }
echo A; sed -i 's/if skip_on_hand and self._is_on_hand(list_id, ingredient.food):/if False:/' $f; run; cp /tmp/orig.x $f
echo B; python3 -I - <<'E'
p='mealie/services/household_services/shopping_lists.py'
s=open(p).read()
a=s.index('def bulk_create_items'); b=s.index('def bulk_update_items')
m=s[a:b].replace(' AND checked=false','').replace('self.can_merge(existing_item, create_item)','self.can_merge(existing_item.model_copy(update={"checked": False}), create_item)')
assert m!=s[a:b]
open(p,'w').write(s[:a]+m+s[b:])
E
run; cp /tmp/orig.x $f
````
<details><summary>result, 93 chars</summary>

````
A
exit 0
31 passed in 22.85s
B
exit 0
31 passed in 21.53s
Shell cwd was reset to /work/mealie
````
</details>

**14. Bash** Find other recipe-adding tests and clean up
````
grep -rln "households_shopping_lists_item_id_recipe\b" tests --include=test_*.py; rm -rf /tmp/tmp.idrjQYrPqE /tmp/orig.* /tmp/out.txt; git status --short
````
<details><summary>result, 73 chars</summary>

````
tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
</details>

Two things to put right before the merge, both in the tests. I found nothing wrong in the server code or in the spec text about the server.

1. **`tests/integration_tests/user_household_tests/test_group_shopping_lists.py`: nothing tests that foods on hand are left off any more.** This affects "Foods on hand are left off when a whole recipe is added" in `recipes-on-lists.md`, a rule that stays. Its check was in the deleted `test_shopping_lists_remove_recipe_multiple_quantity`, which had a salt food on hand. With the skip switched off in a throwaway copy, all 31 tests in the file still pass, and no other test file adds recipes to lists. Restore that part as an add-only test.

2. **Same file: nothing tests that adding a recipe leaves checked items alone.** The change rewrote this sentence under "Checked items stay as they are and remember their recipes" in `general.md`, including the new reason about adding a negative number of times. When I let adding merge into checked items, all 31 tests still passed. `test_shopping_list_recipe_count_raised_when_unchecked` already adds to a list with checked items. It could also assert that their quantities and records don't change, and cover a negative number.

**Not a fix for this branch, but know it before merging:** the web app's minus button on linked recipes still calls the removed endpoint, so it will fail until the follow-up lands. Until then, "Linked recipes under the list" in `web-app-pages.md` is also untrue. You asked for server only and the commit message says the rest follows, so I haven't counted it.

**For the spec owner:**
- **Checked items stay as they are and remember their recipes:** the reason now speaks of adding a negative number of times instead of removal.
- **Recipes on lists:** it now covers adding and which recipes a list shows.
- **Everything else:** the other edits only take removal out.
- **Decisions changed:** none.
- **Kinds of verification changed:** none, and there is nothing new to check by hand.

I changed nothing in the repository; the test experiments ran in a temporary copy that I've deleted.
