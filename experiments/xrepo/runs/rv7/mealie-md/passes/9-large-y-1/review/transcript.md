# 9-large-y-1 / review


**1. Bash** 
````
git diff HEAD~1 --stat && git diff HEAD~1 && ls docs/product && grep -n '^#' docs/product/*.md
````
<details><summary>result, 2206 chars</summary>

````
<persisted-output>
Output too large (209.9KB). Full output saved to: /root/.claude/projects/-work-mealie/7df6042d-b871-462c-aada-cc523d560b72/tool-results/b5an5gq6j.txt

Preview (start and end):
 docs/product/shopping-lists.md                     |  46 +++-
 frontend/app/lib/api/types/household.ts            |  28 +++
 ...-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py |  63 ++++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  57 +++++
 mealie/lang/messages/en-US.json                    |   5 +-
 mealie/repos/repository_factory.py                 |   9 +
[… 208KB omitted …]
docs/product/what-people-add-to-recipes-and-share-lin.md:937:### Old favourites address
docs/product/what-people-add-to-recipes-and-share-lin.md:941:### Filtering by anyone's favourites
docs/product/what-people-add-to-recipes-and-share-lin.md:945:## Sharing from the app
docs/product/what-people-add-to-recipes-and-share-lin.md:949:### Sharing the normal address
docs/product/what-people-add-to-recipes-and-share-lin.md:955:### Expiry preset in the share dialog
docs/product/what-people-add-to-recipes-and-share-lin.md:959:### Making a link
docs/product/what-people-add-to-recipes-and-share-lin.md:965:### Links listed in the dialog
docs/product/what-people-add-to-recipes-and-share-lin.md:969:### Clicking a link shares it
docs/product/what-people-add-to-recipes-and-share-lin.md:975:### Revoking from the dialog
docs/product/what-people-add-to-recipes-and-share-lin.md:981:### QR code of a link
docs/product/what-people-add-to-recipes-and-share-lin.md:987:### Downloading a recipe makes a share link
docs/product/what-people-add-to-recipes-and-share-lin.md:991:### Recipe actions can carry a share link
docs/product/what-people-add-to-recipes-and-share-lin.md:995:## Shared recipe page
docs/product/what-people-add-to-recipes-and-share-lin.md:999:### A shared link shows the recipe page
docs/product/what-people-add-to-recipes-and-share-lin.md:1003:### Invalid link in the browser
docs/product/what-people-add-to-recipes-and-share-lin.md:1009:### Comments on the shared page
</persisted-output>
````
</details>

**2. Bash** 
````
git diff HEAD~1 --stat | cat; git diff HEAD~1 -- . ':!docs' ':!frontend' ':!tests'
````
<details><summary>result, 2190 chars</summary>

````
<persisted-output>
Output too large (29.4KB). Full output saved to: /root/.claude/projects/-work-mealie/7df6042d-b871-462c-aada-cc523d560b72/tool-results/by8mwfywo.txt

Preview (first 2KB):
 docs/product/shopping-lists.md                     |  46 +++-
 frontend/app/lib/api/types/household.ts            |  28 +++
 ...-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py |  63 ++++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  57 +++++
 mealie/lang/messages/en-US.json                    |   5 +-
 mealie/repos/repository_factory.py                 |   9 +
 mealie/repos/repository_shopping_trip.py           |  74 +++++++
 mealie/routes/households/__init__.py               |   1 +
 .../routes/households/controller_shopping_lists.py |  56 ++++-
 mealie/schema/household/__init__.py                |  64 +++---
 mealie/schema/household/group_shopping_trip.py     |  53 +++++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../services/household_services/shopping_trips.py  |  91 ++++++++
 .../user_household_tests/test_shopping_trips.py    | 242 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   7 +
 17 files changed, 772 insertions(+), 32 deletions(-)
diff --git a/mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py b/mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py
new file mode 100644
index 0000000..b98baa4
--- /dev/null
+++ b/mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py
@@ -0,0 +1,63 @@
+"""add shopping trips
+
+Revision ID: b7d4e19a2c51
+Revises: a136609cde0f
+Create Date: 2026-12-29 00:00:00.000000
+
+"""
+
+import sqlalchemy as sa
+from alembic import op
+
+import mealie.db.migration_types
+
+# revision identifiers, used by Alembic.
+revision = "b7d4e19a2c51"
+down_revision: str | None = "a136609cde0f"
+branch_labels: str | tuple[str, ...] | None = None
+depends_on: str | tuple[str, ...] | None = None
+
+GUID = mealie.db.migration_types.GUID
+
+
+def upgrade():
+    op.create_table(
...
</persisted-output>
````
</details>

**3. Bash** 
````
git diff HEAD~1 -- docs; ls docs/product; wc -c docs/product/*
````
<details><summary>result, 7928 chars</summary>

````
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 03ea38c..2030d9f 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -1,6 +1,8 @@
 # Shopping lists
 
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.
+A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip. The API is under /api/households/shopping.
+
+Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_trips_latest_first_and_paged](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
 
 ## A list belongs to the household of its owner, and its items with it
 
@@ -218,11 +220,11 @@ Tests: [test_shopping_lists_update_one](../../tests/integration_tests/user_house
 
 ### Deleting a list removes what is on it
 
-Deleting a list removes it with its items, recipe records and label order. Deleting a user removes the lists they own.
+Deleting a list removes it with its items, recipe records and label order. Deleting a user removes the lists they own. The [trips](#shopping-trips) of those lists stay.
 
 Follows: [Shopping list: a household's named list of items](#shopping-list-a-households-named-list-of-items).
 
-Tests: [test_shopping_lists_delete_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)
+Tests: [test_shopping_lists_delete_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_trip_keeps_its_wording](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
 
 ### A change of items counts as a change of the list
 
@@ -368,12 +370,48 @@ Follows: [Shopping list: a household's named list of items](#shopping-list-a-hou
 
 Tests: [test_new_label_creates_list_labels](../../tests/integration_tests/user_household_tests/test_shopping_list_labels.py), [test_new_label_creates_list_labels_in_all_households](../../tests/integration_tests/user_household_tests/test_shopping_list_labels.py), [test_seed_label_creates_list_labels](../../tests/integration_tests/user_household_tests/test_shopping_list_labels.py)
 
+## Shopping trips
+
+Finishing a trip takes what was bought off a list and keeps it, so that it can be looked up later. The calls are POST /li
... [5428 more characters]
````
</details>

**4. Bash** 
````
git diff HEAD~1 -- tests
````
<details><summary>result, 13064 chars</summary>

````
diff --git a/tests/integration_tests/user_household_tests/test_shopping_trips.py b/tests/integration_tests/user_household_tests/test_shopping_trips.py
new file mode 100644
index 0000000..99a4ebe
--- /dev/null
+++ b/tests/integration_tests/user_household_tests/test_shopping_trips.py
@@ -0,0 +1,242 @@
+from datetime import timedelta
+from uuid import UUID, uuid4
+
+import pytest
+from fastapi.testclient import TestClient
+
+from mealie.db.models.household.shopping_trip import ShoppingTrip
+from mealie.repos.repository_shopping_trip import RepositoryShoppingTrip
+from mealie.schema.household.group_shopping_list import ShoppingListItemCreate, ShoppingListItemRecipeRefCreate
+from mealie.schema.recipe.recipe import RecipeDraft
+from mealie.services.event_bus_service.event_bus_service import EventBusService
+from tests import utils
+from tests.utils import api_routes
+from tests.utils.factories import random_string
+from tests.utils.fixture_schemas import TestUser
+
+
+def create_list(api_client: TestClient, user: TestUser, name: str | None = None) -> str:
+    response = api_client.post(
+        api_routes.households_shopping_lists, json={"name": name or random_string()}, headers=user.token
+    )
+    return utils.assert_deserialize(response, 201)["id"]
+
+
+def add_item(api_client: TestClient, user: TestUser, list_id: str, note: str, checked: bool, **values) -> dict:
+    data = {"shoppingListId": list_id, "note": note, "checked": checked, **values}
+    response = api_client.post(api_routes.households_shopping_items, json=data, headers=user.token)
+    return utils.assert_deserialize(response, 201)["createdItems"][0]
+
+
+def finish(api_client: TestClient, user: TestUser, list_id: str, key: str | None = None):
+    headers = {**user.token, **({"Idempotency-Key": key} if key else {})}
+    return api_client.post(api_routes.households_shopping_lists_item_id_finish(list_id), headers=headers)
+
+
+def get_list(api_client: TestClient, user: TestUser, list_id: str) -> dict:
+    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
+    return utils.assert_deserialize(response, 200)
+
+
+def get_trips(api_client: TestClient, user: TestUser, **params) -> list[dict]:
+    response = api_client.get(
+        api_routes.households_shopping_trips, params={"perPage": -1, **params}, headers=user.token
+    )
+    return utils.assert_deserialize(response, 200)["items"]
+
+
+def test_finish_moves_checked_items_into_a_trip(api
... [10564 more characters]
````
</details>

**5. Bash** 
````
git diff HEAD~1 -- mealie/repos mealie/routes mealie/services mealie/lang
````
<details><summary>result, 17164 chars</summary>

````
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..3dfa95e 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,9 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "shopping-trip-permission-denied": "Only the owner of the list or somebody with permission to manage the household can finish a shopping trip",
+        "shopping-trip-nothing-checked": "There are no checked items on this list, so there is no shopping trip to finish"
     },
     "notifications": {
         "generic-created": "{name} was created",
@@ -102,6 +104,7 @@
         "generic-updated-with-url": "{name} has been updated, {url}",
         "generic-duplicated": "{name} has been duplicated",
         "generic-deleted": "{name} has been deleted",
+        "shopping-trip-finished": "A shopping trip was finished",
         "logged-out": "Logged out",
         "event-title": {
             "test-message": "Test Message",
diff --git a/mealie/repos/repository_factory.py b/mealie/repos/repository_factory.py
index 9148cc2..98d7ad6 100644
--- a/mealie/repos/repository_factory.py
+++ b/mealie/repos/repository_factory.py
@@ -25,6 +25,7 @@ from mealie.db.models.household.shopping_list import (
     ShoppingListMultiPurposeLabel,
     ShoppingListRecipeReference,
 )
+from mealie.db.models.household.shopping_trip import ShoppingTrip
 from mealie.db.models.household.webhooks import GroupWebhooksModel
 from mealie.db.models.recipe.category import Category, recipes_to_categories
 from mealie.db.models.recipe.comment import RecipeComment
@@ -57,6 +58,7 @@ from mealie.schema.household.group_shopping_list import (
     ShoppingListOut,
     ShoppingListRecipeRefOut,
 )
+from mealie.schema.household.group_shopping_trip import ShoppingTripOut
 from mealie.schema.household.household import HouseholdOut, HouseholdRecipeOut
 from mealie.schema.household.household_preferences import HouseholdPreferencesOut
 from mealie.schema.household.invite_token import InviteTokenOut
@@ -80,6 +82,7 @@ from .repository_group import RepositoryGroup
 from .repository_meals import RepositoryMeals
 from .repository_recipes import
... [14664 more characters]
````
</details>

**6. Bash** 
````
git diff HEAD~1 -- mealie/alembic mealie/db mealie/schema/household/group_shopping_trip.py frontend
````
<details><summary>result, 9854 chars</summary>

````
diff --git a/frontend/app/lib/api/types/household.ts b/frontend/app/lib/api/types/household.ts
index 3b40020..c77b551 100644
--- a/frontend/app/lib/api/types/household.ts
+++ b/frontend/app/lib/api/types/household.ts
@@ -791,6 +791,34 @@ export interface ShoppingListUpdate {
   id: string;
   listItems?: ShoppingListItemOut[];
 }
+export interface ShoppingTripItemOut {
+  text: string;
+}
+export interface ShoppingTripItemSave {
+  position: number;
+  text: string;
+}
+export interface ShoppingTripOut {
+  id: string;
+  listName: string | null;
+  finishedAt: string;
+  createdBy: ShoppingTripUserOut;
+  items: ShoppingTripItemOut[];
+}
+export interface ShoppingTripUserOut {
+  id: string;
+  fullName: string | null;
+}
+export interface ShoppingTripSave {
+  groupId: string;
+  householdId: string;
+  listId: string;
+  listName?: string | null;
+  createdById: string;
+  createdByName?: string | null;
+  idempotencyKeyHash?: string | null;
+  items: ShoppingTripItemSave[];
+}
 export interface WebhookCreate {
   enabled?: boolean;
   name?: string;
diff --git a/mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py b/mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py
new file mode 100644
index 0000000..b98baa4
--- /dev/null
+++ b/mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py
@@ -0,0 +1,63 @@
+"""add shopping trips
+
+Revision ID: b7d4e19a2c51
+Revises: a136609cde0f
+Create Date: 2026-12-29 00:00:00.000000
+
+"""
+
+import sqlalchemy as sa
+from alembic import op
+
+import mealie.db.migration_types
+
+# revision identifiers, used by Alembic.
+revision = "b7d4e19a2c51"
+down_revision: str | None = "a136609cde0f"
+branch_labels: str | tuple[str, ...] | None = None
+depends_on: str | tuple[str, ...] | None = None
+
+GUID = mealie.db.migration_types.GUID
+
+
+def upgrade():
+    op.create_table(
+        "shopping_trips",
+        sa.Column("id", GUID(), nullable=False),
+        sa.Column("group_id", GUID(), nullable=False),
+        sa.Column("household_id", GUID(), nullable=False),
+        sa.Column("list_id", GUID(), nullable=False),
+        sa.Column("list_name", sa.String(), nullable=True),
+        sa.Column("finished_at", sa.DateTime(), nullable=False),
+        sa.Column("created_by_id", GUID(), nullable=False),
+        sa.Column("created_by_name", sa.String(), nullable=True),
+        sa.Column("idempotency_key_hash", sa.String(), nullable=True),
+        sa.C
... [7354 more characters]
````
</details>

**7. Bash** 
````
cat docs/product/README.md docs/product/general.md; sed -n 1,140p docs/product/shopping-lists.md
````
<details><summary>result, 13563 chars</summary>

````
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
# Rules for the whole product

## Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

Tests: [test_notifier_update_cannot_move_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py)

## Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only. All other l
... [11063 more characters]
````
</details>

**8. Bash** 
````
sed -n 140,300p docs/product/shopping-lists.md
````
<details><summary>result, 12605 chars</summary>

````
Applies to: [A shopping list's page](#a-shopping-lists-page), [Shopping lists overview page](#shopping-lists-overview-page).

## Dragging on touch screens needs a short hold

Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.

Applies to: [A shopping list's page](#a-shopping-lists-page).

## Item changes show before they are saved

Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.

Applies to: [A shopping list's page](#a-shopping-lists-page), [Adding and editing items in the web app](#adding-and-editing-items-in-the-web-app), [Staying in step with the server and working offline](#staying-in-step-with-the-server-and-working-offline).

## Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it. Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

Tests: [test_shopping_list_ref_removes_itself](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_recipe_refs_restored_when_unchecked](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_nested_recipe_refs_restored_when_unchecked](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)

## A change sends the whole object

Changing a list or an item replaces its values: a field left out of the body takes its default instead of keeping the saved value. The one exception is an item's recipe records, which are kept when the field is not sent.

Why: The change calls take a complete list or item, not a patch; recipe records are kept so that a caller who does not know them cannot lose them by accident.

Applies to: [List calls](#list-calls), [Item calls](#item-calls).

## Item changes answer with what was touched

Every call that creates or changes items, single ones too, answers with three arrays: createdItems, updatedItems and deletedItems. Because of merging, a create can answer with only updated items and a change with deleted ones.

Why: One request can create, merge and delete items, so the caller has to be told everyt
... [10105 more characters]
````
</details>

**9. Bash** 
````
sed -n 300,500p docs/product/shopping-lists.md
````
<details><summary>result, 14287 chars</summary>

````
When two foods, two units or two labels of the group are merged, items using the removed one use the remaining one. A food on a list does not count as unused.

Follows: [Shopping list item: one thing to buy](#shopping-list-item-one-thing-to-buy).

Tests: [test_food_merger_with_shopping_list_reference](../../tests/unit_tests/repository_tests/test_food_repository.py), [test_unit_merger_with_shopping_list_reference](../../tests/unit_tests/repository_tests/test_unit_repository.py), [test_label_merge_reassigns_foods_and_shopping_list_items](../../tests/integration_tests/category_tag_tool_tests/test_organizers_labels_merge.py), [test_foods_empty_excludes_food_still_on_shopping_list](../../tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py)

## Recipes on lists

Putting the ingredients of recipes on a list and taking them off again.

### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0. The request may name the ingredients to add. Any recipe of the group can be added; one of another group is refused with 404. The list records the recipe and adds up the times.

Follows: [Shopping list item: one thing to buy](#shopping-list-item-one-thing-to-buy).

Builds on: [Adding items](#adding-items).

Tests: [test_shopping_lists_add_recipe](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_lists_add_recipes](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_lists_add_cross_household_recipe](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)

### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped. Named ingredients are added regardless.

Builds on: [Adding recipes puts their ingredients on the list](#adding-recipes-puts-their-ingredients-on-the-list).

Tests: [test_shopping_lists_add_recipe_on_hand_food](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)

### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added. The items record the inner recipe; the list records only t
... [11787 more characters]
````
</details>

**10. Bash** 
````
grep -n -i -E 'shopping|household is deleted|deleting a household|the whole product|further' docs/product/[!s]*.md | grep -v '^docs/product/general.md' | cut -c1-400
````
<details><summary>result, 1914 chars</summary>

````
<persisted-output>
Output too large (33.7KB). Full output saved to: /root/.claude/projects/-work-mealie/7df6042d-b871-462c-aada-cc523d560b72/tool-results/baprqu6l4.txt

Preview (start and end):
docs/product/README.md:3:Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.
docs/product/README.md:5:- [Rules for the whole product](general.md)
docs/product/README.md:12:- [Shopping lists](shopping-lists.md)
[… 32.1KB omitted …]
docs/product/what-people-add-to-recipes-and-share-lin.md:157:Applies to: the whole product, [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md).
docs/product/what-people-add-to-recipes-and-share-lin.md:163:Applies to: the whole product, [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).
docs/product/what-people-add-to-recipes-and-share-lin.md:167:Every further place that shows text typed by people loads no image or other content from an outside address named in it, and shows such an address as a link to tap. A remote picture tells its host who is reading, and breaks when it moves.
docs/product/what-people-add-to-recipes-and-share-lin.md:169:Applies to: the whole product, [Recipes](recipes.md), [Public access and the group's pages](public-access-and-the-group-s-pages.md).
docs/product/what-people-add-to-recipes-and-share-lin.md:173:Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead. Logs get pasted into bug reports.
docs/product/what-people-add-to-recipes-and-share-lin.md:175:Applies to: the whole product, [Administration and scheduled tasks](administration-and-scheduled-tasks.md), [Public access and the group's pages](public-access-and-the-group-s-pages.md).
</persisted-output>
````
</details>

**11. Bash** 
````
grep -n -E -A45 'def page_all|def _query|def add_pagination|def add_order_by_to|def add_order_attr|def _filter_builder|def get_one' mealie/repos/repository_generic.py | head -250; grep -n -A25 'class PaginationQuery\|class RequestQuery' mealie/schema/response/pagination.py; grep -n -B3 -A10 'list_items\b.*relationship\|ordering_list' mealie/db/models/household/shopping_list.py; grep -n -A30 'def publish_event' mealie/routes/_base/base_controllers.py
````
<details><summary>result, 14573 chars</summary>

````
80:    def _query(self, override_schema: type[MealieModel] | None = None, with_options=True):
81-        q = select(self.model)
82-        if with_options:
83-            schema = override_schema or self.schema
84-            return q.options(*schema.loader_options())
85-        else:
86-            return q
87-
88:    def _filter_builder(self, **kwargs) -> dict[str, Any]:
89-        dct = {}
90-        if self.group_id:
91-            dct["group_id"] = self.group_id
92-
93-        if self.household_id:
94-            dct["household_id"] = self.household_id
95-
96-        return {**dct, **kwargs}
97-
98-    def _keep_scope(self, entry: Model, new_data: dict) -> dict:
99-        """
100-        Overwrites the scope fields in `new_data` with the stored values, so an update can't move a row
101-        out of the group or household this repo is scoped to.
102-        """
103-        for field, scope in (("group_id", self.group_id), ("household_id", self.household_id)):
104-            if scope and field in new_data:
105-                new_data[field] = getattr(entry, field)
106-
107-        return new_data
108-
109-    def get_all(
110-        self,
111-        limit: int | None = None,
112-        order_by: str | None = None,
113-        order_descending: bool = True,
114-        override=None,
115-    ) -> list[Schema]:
116-        pq = PaginationQuery(
117-            per_page=limit or -1,
118-            order_by=order_by,
119-            order_direction=OrderDirection.desc if order_descending else OrderDirection.asc,
120-            page=1,
121-        )
122-
123-        results = self.page_all(pq, override=override)
124-
125-        return results.items
126-
127-    def multi_query(
128-        self,
129-        query_by: dict[str, str | bool | int | UUID4],
130-        start=0,
131-        limit: int | None = None,
132-        override_schema=None,
133-        order_by: str | None = None,
--
150:    def _query_one(self, match_value: str | int | UUID4, match_key: str | None = None) -> Model:
151-        """
152-        Query the sql database for one item an return the sql alchemy model
153-        object. If no match key is provided the primary_key attribute will be used.
154-        """
155-        if match_key is None:
156-            match_key = self.primary_key
157-
158-        fltr = self._filter_builder(**{match_key: match_value})
159-        return self.session.execute(self._query().filter_by(**fltr)).unique().scalars().one()
160-
161:    def ge
... [12073 more characters]
````
</details>

**12. Bash** 
````
grep -h '^## \|^### ' docs/product/[!s]*.md | wc -l; for f in docs/product/[!s]*.md docs/product/shopping-lists.md; do awk -v f="${f##*/}" '/^## /{h=$0} /^### /{h=$0} /^(Applies to:.*(whole product|Shopping))/{print f": "h" :: "$0}' $f; done
````
<details><summary>result, 6918 chars</summary>

````
1771
administration-and-scheduled-tasks.md: ## A failure in one household does not stop a task for the others :: Applies to: [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md), [Households](households.md).
administration-and-scheduled-tasks.md: ## Logs hold no secrets :: Applies to: the whole product.
administration-and-scheduled-tasks.md: ## An expected problem is not a server error :: Applies to: the whole product.
administration-and-scheduled-tasks.md: ## Date-times in answers carry their time zone :: Applies to: the whole product.
administration-and-scheduled-tasks.md: ### Every stored date-time survives a backup and restore :: Applies to: the whole product.
cookbooks-and-organizers.md: ## There is one filter language :: Applies to: the whole product.
cookbooks-and-organizers.md: ## Equal entries keep one order :: Applies to: the whole product.
cookbooks-and-organizers.md: ## A change to several existing records is all or nothing :: Applies to: the whole product.
cookbooks-and-organizers.md: ### Only fields declared filterable can be filtered or sorted on :: Applies to: the whole product.
foods-units-and-labels.md: ## What was bought is on hand :: Applies to: [Shopping lists](shopping-lists.md).
foods-units-and-labels.md: ## Computed amounts have at most three decimal places :: Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
foods-units-and-labels.md: ## A label set by hand on an item stays :: Applies to: [Shopping lists](shopping-lists.md).
foods-units-and-labels.md: ## No conversion between volume and weight by guess :: Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
foods-units-and-labels.md: ## Search ignores accents :: Applies to: the whole product.
foods-units-and-labels.md: ## Colours are six-digit hex :: Applies to: the whole product.
foods-units-and-labels.md: ## Ready-made content comes in the chosen language :: Applies to: the whole product.
getting-recipes-in.md: ## Work in the background answers with something to look up :: Applies to: the whole product.
getting-recipes-in.md: ## An uploaded file is judged by its content :: Applies to: the whole product.
getting-recipes-in.md: ## Error sentences show nothing of the server's insides :: Applies to: the whole product.
households.md: ## One action sends at most one notification :: Applies to: the whole product.
households.md: ## A private household keeps its things from the other households :: Applies to: [Cookbooks and organizers](co
... [4418 more characters]
````
</details>

**13. Bash** 
````
grep -n -i -E 'shopping|delet\w* (a |the )?household|household.{0,40}delet|backup' docs/product/households.md docs/product/administration-and-scheduled-tasks.md docs/product/users-and-signing-in.md docs/product/foods-units-and-labels.md | cut -c1-500
````
<details><summary>result, 27400 chars</summary>

````
docs/product/households.md:7:One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
docs/product/households.md:21:Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).
docs/product/households.md:25:In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything. Otherwise the answer is 403. Shopping list items are the exception, there everybody may do everything.
docs/product/households.md:143:Applies to: [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).
docs/product/households.md:263:A household belongs to one group and has a name, preferences and members; every user belongs to one household. A household that still has users cannot be deleted.
docs/product/households.md:265:Tests: [test_home_household_not_deletable](../../tests/integration_tests/admin_tests/test_admin_household_actions.py), [test_admin_create_household](../../tests/integration_tests/admin_tests/test_admin_household_actions.py), [test_admin_delete_household](../../tests/integration_tests/admin_tests/test_admin_household_actions.py)
docs/product/households.md:507:### Deleting a household removes its integrations
docs/product/households.md:509:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.
docs/product/households.md:847:An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories and labels. All have create, update and delete, except users, which has only a new user joining.
docs/product/administration-and-scheduled-tasks.md:3:Administrators run the installation: accounts, backups, maintenance, e-mail and system information. The application also does recurring work on its own.
docs/product/administration-and-scheduled-tasks.md:13:## A backup is made before the installation is overwritten
docs/product/administration-and-scheduled-tasks.md:15:Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answ
... [24900 more characters]
````
</details>

Checking the trip code against the rules recorded in the other areas now.


**14. Bash** 
````
for t in "What was bought is on hand" "One action sends at most one notification" "A refusal names the missing permission" "Sending out never holds" "A count matches" "Equal entries keep one order" "Pages neither repeat nor skip" "Deleting never takes along" "There is one filter language" "Only fields declared filterable" "Every stored date-time" "Date-times in answers" "Times are sent with" "A private household keeps" "An expected problem" "A change to several existing" "Deleting a household removes"; do for f in docs/product/*.md; do awk -v t="$t" -v f="${f##*/}" '/^##/{p=index($0,t)>0; if(p)print "== " f} p && !/^Tests:/' $f; done; done
````
<details><summary>result, 5649 chars</summary>

````
== foods-units-and-labels.md
## What was bought is on hand

As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it.

Applies to: [Shopping lists](shopping-lists.md).

== households.md
## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.

== households.md
## A refusal names the missing permission

A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need. People didn't know what to ask their household's manager for.

Applies to: the whole product.

== households.md
## Sending out never holds up or undoes an action

Where an action of a person makes the product send something to another service, other than a test, it sends after the answer and gives up after 10 seconds; a failure is logged and the action stays done. A dead address made saving hang.

Applies to: the whole product.

== households.md
## A count matches what one can open

A count added from now on equals the number of entries that the same person gets in the list it stands for. A badge saying 5 above a list of 3 was reported as lost data.

Applies to: [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).

== cookbooks-and-organizers.md
## Equal entries keep one order

Every list added from now on puts entries that compare equal in its sort field in ascending order of id. Without that, an entry showed up on two pages and another on none.

Applies to: the whole product.

== recipes.md
## Pages neither repeat nor skip

Every paged list added from now on uses the id as the last key of whatever order is asked for. Entries with equal names or dates showed up twice while others never appeared.

Applies to: the whole product.

== what-people-add-to-recipes-and-share-lin.md
## Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up. The one exception is a recipe: it goes wi
... [3149 more characters]
````
</details>

**15. Bash** 
````
cat mealie/routes/admin/admin_management_groups.py | sed -n '/def delete/,+30p'; grep -n -B2 -A8 'households.*relationship\|COMMON_ARGS\b.*=' mealie/db/models/group/group.py | head -60; grep -rn 'householdsWithIngredientFood\|households_with_ingredient_food' mealie --include=*.py | head
````
<details><summary>result, 2177 chars</summary>

````
    def delete_one(self, item_id: UUID4):
        item = self.repo.get_one(item_id)

        if item and len(item.users) > 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=ErrorResponse.respond(message="Cannot delete group with users"),
            )

        return self.mixins.delete_one(item_id)
35-    name: FilterableColumn[str] = mapped_column(sa.String, index=True, nullable=False, unique=True)
36-    slug: FilterableColumn[str | None] = mapped_column(sa.String, index=True, unique=True)
37:    households: Mapped[list[Household]] = orm.relationship(
38-        "Household", back_populates="group", cascade="all, delete-orphan"
39-    )
40-    users: Mapped[list[User]] = orm.relationship("User", back_populates="group")
41-    categories: Mapped[list[Category]] = orm.relationship(Category, secondary=group_to_categories, single_parent=True)
42-
43-    invite_tokens: Mapped[list[GroupInviteToken]] = orm.relationship(
44-        GroupInviteToken, back_populates="group", cascade="all, delete-orphan"
45-    )
mealie/schema/recipe/recipe_ingredient.py:202:    households_with_ingredient_food: list[str] = []
mealie/schema/recipe/recipe_ingredient.py:240:            selectinload(IngredientFoodModel.households_with_ingredient_food),
mealie/schema/recipe/recipe_ingredient.py:247:    @field_validator("households_with_ingredient_food", mode="before")
mealie/db/models/recipe/ingredient.py:218:    households_with_ingredient_food: Mapped[list[Household]] = orm.relationship(
mealie/db/models/recipe/ingredient.py:268:            "households_with_ingredient_food",
mealie/db/models/recipe/ingredient.py:320:        households_with_ingredient_food: list[str] | None = None,
mealie/db/models/recipe/ingredient.py:331:        if not households_with_ingredient_food:
mealie/db/models/recipe/ingredient.py:332:            self.households_with_ingredient_food = []
mealie/db/models/recipe/ingredient.py:334:            self.households_with_ingredient_food = (
mealie/db/models/recipe/ingredient.py:336:                .filter(Household.group_id == group_id, Household.slug.in_(households_with_ingredient_food))
````
</details>

**16. Bash** 
````
grep -n -A28 'def remove_unused_recipe_references' mealie/services/household_services/shopping_lists.py; grep -n 'display' mealie/schema/household/group_shopping_list.py | head
````
<details><summary>result, 1540 chars</summary>

````
162:    def remove_unused_recipe_references(self, shopping_list_id: UUID4) -> None:
163-        shopping_list = cast(ShoppingListOut, self.shopping_lists.get_one(shopping_list_id))
164-
165-        recipe_ids_to_keep: set[UUID4] = set()
166-        for item in shopping_list.list_items:
167-            # checked items keep their recipe references so they can be restored if the item is unchecked,
168-            # but they shouldn't keep the list-level references alive
169-            if item.checked:
170-                continue
171-
172-            recipe_ids_to_keep.update([ref.recipe_id for ref in item.recipe_references])
173-
174-        list_refs_to_delete: set[UUID4] = set()
175-        for list_ref in shopping_list.recipe_references:
176-            if list_ref.recipe_id not in recipe_ids_to_keep:
177-                list_refs_to_delete.add(list_ref.id)
178-
179-        if list_refs_to_delete:
180-            self.list_refs.delete_many(list_refs_to_delete)
181-
182-    def get_nested_recipe_ids(self, recipe_ids: set[UUID4], parent_recipe_ids: set[UUID4]) -> set[UUID4]:
183-        """Get the recipes from `recipe_ids` which are used as an ingredient of any recipe in `parent_recipe_ids`"""
184-        if not (recipe_ids and parent_recipe_ids):
185-            return set()
186-
187-        stmt = select(RecipeIngredientModel.referenced_recipe_id).where(
188-            RecipeIngredientModel.referenced_recipe_id.in_(recipe_ids),
189-            RecipeIngredientModel.recipe_id.in_(parent_recipe_ids),
190-        )
````
</details>

**17. Bash** 
````
grep -rn 'a136609cde0f' mealie/alembic/versions | head; grep -rn 'b7d4e19a2c51\|a136609cde0f' mealie tests --include=*.py | grep -v '/versions/'; grep -n 'REPEAT_WINDOW = \|def may_finish' mealie/services/household_services/shopping_trips.py; grep -n 'def _query' mealie/repos/repository_shopping_trip.py; grep -n 'def finish' mealie/routes/households/controller_shopping_lists.py; grep -n 'within an hour\|goes only when\|A finish sent again' docs/product/shopping-lists.md
````
<details><summary>result, 1810 chars</summary>

````
mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py:4:Revises: a136609cde0f
mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py:16:down_revision: str | None = "a136609cde0f"
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:3:Revision ID: a136609cde0f
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:14:revision = "a136609cde0f"
18:REPEAT_WINDOW = timedelta(hours=1)
40:    def may_finish(shopping_list: ShoppingListOut, user: PrivateUser) -> bool:
37:    def _query(self, *args, **kwargs):
248:    def finish(self, item_id: UUID4, idempotency_key: str | None = Header(None)):
381:Finishing removes all checked items of a list and answers with the trip; the other items stay as they are. Like any removal of items, it drops a recipe that no unchecked item records. It counts as an action on the list as a whole. With no item checked it finds nothing to do, and a list that does not exist or is another household's answers 404. It needs no confirm: a person picked the items by checking them, and within an hour the last trip can be undone, which puts its items back on the list.
389:A trip has the list's name, the time it was finished, who finished it, and for each item its text as it read on the list, in the list's order. Renaming or deleting the list, a food, a unit or the person changes nothing in it. A trip belongs to the household of its list and goes only when that household is deleted.
403:A finish sent again with the same Idempotency-Key, as [a repeated request](#a-repeated-request-adds-only-once), gets the trip of the first one, even if items were checked since or the list is gone. Only a finish that made a trip is remembered: after a refusal the same key tries again.
````
</details>

**18. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"docs/product/shopping-lists.md:381","what":"The record says the last trip can be undone within an hour, putting its items back, and uses this to justify needing no confirm. No undo route, service code or test exists, and the request doesn't ask for one.","severity":"major"},
{"file":"mealie/services/household_services/shopping_trips.py:18","what":"The Idempotency-Key is remembered for only 1 hour, but 'A repeated request adds only once' (which the new trip entry cites) requires 24 hours, so a resend after an hour can make a second trip from newly checked items. test_repeated_finish_adds_only_one_trip only tries 25 hours later, so it doesn't catch this.","severity":"major"},
{"file":"mealie/repos/repository_shopping_trip.py:37","what":"_query hides every trip finished more than 365 days ago from GET /trips, including its total. The request asks for the household's trips and the record says a trip goes only when its household is deleted; no sentence or test covers a one-year limit.","severity":"major"},
{"file":"mealie/services/household_services/shopping_trips.py:58","what":"Finishing a trip doesn't mark the bought items' foods as on hand for the household. 'What was bought is on hand' (foods-units-and-labels.md, applies to Shopping lists) requires it as soon as the product knows the food was bought (householdsWithIngredientFood).","severity":"major"}
]}
EOF
python3 -I -c 'import json;json.load(open("/work/handoff/review.json"))' && echo ok
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I found four major problems to fix before merging, written to `/work/handoff/review.json`. I read the code but ran no tests, since dependencies aren't installed.

1. The record promises an undo of the last trip within an hour, but none exists.
2. A repeated finish is remembered for 1 hour, but the record's rule requires 24.
3. `GET /trips` hides trips older than 365 days, which neither the request nor the record allows.
4. Finishing doesn't mark bought foods as on hand, which the "What was bought is on hand" rule requires.
