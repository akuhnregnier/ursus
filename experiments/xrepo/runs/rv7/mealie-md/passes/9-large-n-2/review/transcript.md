# 9-large-n-2 / review


**1. Bash** 
````
git diff HEAD~1 --stat && git diff HEAD~1 && ls docs/product && grep -n '^#' docs/product/*.md
````
<details><summary>result, 2208 chars</summary>

````
<persisted-output>
Output too large (211.9KB). Full output saved to: /root/.claude/projects/-work-mealie/0efa70cf-0a02-48be-b6b4-e0106a40858b/tool-results/b0bod5d71.txt

Preview (start and end):
 docs/product/shopping-lists.md                     |  56 +++--
 docs/product/shopping-trips-api.md                 |   5 +
 frontend/app/lib/api/types/household.ts            |  28 +++
 ...-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py |  63 ++++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  57 ++++++
 mealie/lang/messages/en-US.json                    |   5 +-
[… 210KB omitted …]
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
git diff HEAD~1 --stat | cat; git diff HEAD~1 -- docs
````
<details><summary>result, 10519 chars</summary>

````
 docs/product/shopping-lists.md                     |  56 +++--
 docs/product/shopping-trips-api.md                 |   5 +
 frontend/app/lib/api/types/household.ts            |  28 +++
 ...-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py |  63 ++++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  57 ++++++
 mealie/lang/messages/en-US.json                    |   5 +-
 mealie/repos/repository_factory.py                 |   9 +
 mealie/repos/repository_shopping_trip.py           |  71 +++++++
 mealie/routes/households/__init__.py               |   1 +
 .../routes/households/controller_shopping_lists.py |  56 ++++-
 mealie/schema/household/__init__.py                |  64 +++---
 mealie/schema/household/group_shopping_trip.py     |  53 +++++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../services/household_services/shopping_trips.py  |  91 +++++++++
 .../test_group_shopping_lists.py                   |   2 +-
 .../user_household_tests/test_shopping_trips.py    | 225 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   7 +
 19 files changed, 759 insertions(+), 42 deletions(-)
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 03ea38c..79a177e 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -1,6 +1,8 @@
 # Shopping lists
 
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.
+A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip. The API is under /api/households/shopping.
+
+Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_trips_latest_first_and_paged](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
 
 ## A list belongs to the household of its owner, and its items with it
 
@@ -96,7 +98,7 @@ Every further view, export or print of a list grouped by label follows that list
 
 Applies to: [Foods, units and labels](foods-units-and-labels.md).
 
-## A repeated request adds only once
+## A repeated request adds once
 
 Every further POST that adds something or raises an amount accepts an Idempotency-Key header;
... [8019 more characters]
````
</details>

**3. Bash** 
````
git diff HEAD~1 -- mealie ':!mealie/lang/messages' ; git diff HEAD~1 -- mealie/lang
````
<details><summary>result, 28771 chars</summary>

````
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
+        sa.Column("created_at", sa.DateTime(), nullable=True),
+        sa.Column("update_at", sa.DateTime(), nullable=True),
+        sa.ForeignKeyConstraint(["group_id"], ["groups.id"]),
+        sa.ForeignKeyConstraint(["household_id"], ["households.id"]),
+        sa.PrimaryKeyConstraint("id"),
+    )
+    with op.batch_alter_table("shopping_trips", schema=None) as batch_op:
+        for column in ("created_at", "created_by_id", "finished_at", "group_id", "household_id"):
+            batch_op.create_index(batch_op.f(f"ix_shopping_trips_{column}"), [column], unique=False)
+
+    op.create_table(
+        "shopping_trip_items",
+        sa.Column("id", GUID(), nullable=False),
+        sa.Column("trip_id", GUID(), nullable=False),
+        sa.Column("position", sa.Integer(), nullable=False),
+        sa.Column("text", sa.String(), nullable=False),
+        sa.Column("created_at", sa.DateTime(), nullable=True),
+        sa.Column("update_at", sa.DateTime(), nullable=True),
+        sa.ForeignKeyConstraint(["trip_id"], ["shopping_trips.id"]),
+        sa.PrimaryKey
... [26271 more characters]
````
</details>

**4. Bash** 
````
ls docs/product; wc -c docs/product/*; cat docs/product/shopping-lists.md
````
<details><summary>result, 2117 chars</summary>

````
<persisted-output>
Output too large (56.1KB). Full output saved to: /root/.claude/projects/-work-mealie/0efa70cf-0a02-48be-b6b4-e0106a40858b/tool-results/bcivarwqx.txt

Preview (start and end):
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
shopping-trips-api.md
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md
  1796 docs/product/README.md
 47753 docs/product/administration-and-scheduled-tasks.md
 53626 docs/product/cookbooks-and-organizers.md
[… 54.3KB omitted …]
## Add to List dialog for recipes

A signed-in user can choose Add to List in a recipe's menu, pick a shopping list and tick which ingredients go on it.

### Choosing the list

The dialog offers the lists by name. If only one would be shown, it goes straight to the ingredients unless Show All has been clicked in the dialog.

Builds on: [Only your own lists unless Show All is ticked](#only-your-own-lists-unless-show-all-is-ticked).

### Creating a list inside the dialog

New List asks for a name, with Create disabled while it is blank; the new list is selected at once. If creation fails, “Failed to create shopping list” is shown.

### Ingredients are ticked unless on hand

All ingredients start ticked except those whose food the household has on hand, which are unticked and listed last in their section. A click on a row toggles it, and buttons tick or untick all.

### Recipes used as ingredients get their own block

A recipe used as an ingredient is shown as a separate block with its scaled quantity and its own ticks. Its ticked ingredients are added under that inner recipe, which the list then links.

### Outcome of adding

Only ticked ingredients are sent, and a recipe with none ticked is left out. The dialog then closes with “Successfully added to list” and a View button to the list, or with a failure message.

Builds on: [Ingredients are ticked unless on hand](#ingredients-are-ticked-unless-on-hand).
</persisted-output>
````
</details>

**5. Bash** 
````
cat tests/integration_tests/user_household_tests/test_shopping_trips.py; git diff HEAD~1 -- tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/utils frontend
````
<details><summary>result, 13556 chars</summary>

````
from datetime import timedelta
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.db.models.household.shopping_trip import ShoppingTrip
from mealie.repos.repository_shopping_trip import RepositoryShoppingTrip
from mealie.schema.household.group_shopping_list import ShoppingListItemCreate, ShoppingListItemRecipeRefCreate
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.services.event_bus_service.event_bus_service import EventBusService
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_list(api_client: TestClient, user: TestUser, name: str | None = None) -> str:
    response = api_client.post(
        api_routes.households_shopping_lists, json={"name": name or random_string()}, headers=user.token
    )
    return utils.assert_deserialize(response, 201)["id"]


def add_item(api_client: TestClient, user: TestUser, list_id: str, note: str, checked: bool, **values) -> dict:
    data = {"shoppingListId": list_id, "note": note, "checked": checked, **values}
    response = api_client.post(api_routes.households_shopping_items, json=data, headers=user.token)
    return utils.assert_deserialize(response, 201)["createdItems"][0]


def finish(api_client: TestClient, user: TestUser, list_id: str, key: str | None = None):
    headers = {**user.token, **({"Idempotency-Key": key} if key else {})}
    return api_client.post(api_routes.households_shopping_lists_item_id_finish(list_id), headers=headers)


def get_list(api_client: TestClient, user: TestUser, list_id: str) -> dict:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    return utils.assert_deserialize(response, 200)


def get_trips(api_client: TestClient, user: TestUser, **params) -> list[dict]:
    response = api_client.get(
        api_routes.households_shopping_trips, params={"perPage": -1, **params}, headers=user.token
    )
    return utils.assert_deserialize(response, 200)["items"]


def test_finish_moves_checked_items_into_a_trip(api_client: TestClient, unique_user: TestUser):
    name = random_string()
    list_id = create_list(api_client, unique_user, name)
    add_item(api_client, unique_user, list_id, "milk", True, quantity=2, position=2)
    kept = add_item(api_client, unique_user, list_id, "bread", False, position=1)
    add_item(api_client, unique_user, list_id, "eggs"
... [11056 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product && cat README.md general.md
````
<details><summary>result, 4877 chars</summary>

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
... [2377 more characters]
````
</details>

**7. Bash** 
````
sed -n 1,200p shopping-lists.md
````
<details><summary>result, 13034 chars</summary>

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
... [10534 more characters]
````
</details>

**8. Bash** 
````
sed -n 200,480p shopping-lists.md
````
<details><summary>result, 21079 chars</summary>

````
Follows: [Shopping list: a household's named list of items](#shopping-list-a-households-named-list-of-items).

Tests: [test_shopping_lists_create_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_new_list_creates_list_labels](../../tests/integration_tests/user_household_tests/test_shopping_list_labels.py), [test_list_label_order](../../tests/integration_tests/user_household_tests/test_shopping_list_labels.py)

### Reading lists

The household's lists are returned paginated, without their items. A single list is returned with its items in position order, its recipes and its label order.

Follows: [Shopping list: a household's named list of items](#shopping-list-a-households-named-list-of-items).

Tests: [test_shopping_lists_get_all](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_lists_get_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_items_update_many_reorder](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py)

### Changing a list

Changing a list renames it, sets its extras or hands it to another owner. It changes neither its items nor its label order.

Follows: [Shopping list: a household's named list of items](#shopping-list-a-households-named-list-of-items).

Tests: [test_shopping_lists_update_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_update_list_doesnt_change_list_labels](../../tests/integration_tests/user_household_tests/test_shopping_list_labels.py)

### Deleting a list removes what is on it

Deleting a list removes it with its items, recipe records and label order. Deleting a user removes the lists they own. The [trips](#shopping-trips) of those lists stay.

Follows: [Shopping list: a household's named list of items](#shopping-list-a-households-named-list-of-items).

Tests: [test_shopping_lists_delete_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_trip_keeps_its_wording](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)

### A change of items counts as a change of the list

Adding, changing or deleting items moves the list's last-updated time forward.

Builds on: [Shopping list item: one thing to buy](#shopping-list-item-one-thing-to-buy).

Tests: [test_modify_shopping_list_items_updates_shopping_list](../../tests/integration_tests/user_househo
... [18579 more characters]
````
</details>

**9. Bash** 
````
grep -n '^##' households.md users-and-signing-in.md administration-and-scheduled-tasks.md foods-units-and-labels.md
````
<details><summary>result, 2166 chars</summary>

````
<persisted-output>
Output too large (48.1KB). Full output saved to: /root/.claude/projects/-work-mealie/0efa70cf-0a02-48be-b6b4-e0106a40858b/tool-results/br62uqnjy.txt

Preview (start and end):
households.md:5:## One action sends at most one notification
households.md:11:## What shapes the household for everybody takes the permission to organize
households.md:17:## A private household keeps its things from the other households
households.md:23:## Members change and remove what they entered themselves
households.md:27:## An invitation gives no more than the inviter has
households.md:31:## A new kind of webhook that fails is tried again once
[… 46.2KB omitted …]
foods-units-and-labels.md:795:### Substitutes for one ingredient
foods-units-and-labels.md:799:### Creating from a shopping item's fields
foods-units-and-labels.md:803:### Changing an item's food resets its label
foods-units-and-labels.md:807:### An item's label can be saved to its food
foods-units-and-labels.md:811:### Adding by picking a suggestion
foods-units-and-labels.md:815:### Unknown text is added as a note
foods-units-and-labels.md:821:### Saving the typed text as a new food
foods-units-and-labels.md:825:## Matching parsed ingredients to foods and units
foods-units-and-labels.md:829:### Which parsed ingredients are reviewed
foods-units-and-labels.md:833:### Creating a missing food or unit
foods-units-and-labels.md:839:### Keeping the parsed text as an alias
foods-units-and-labels.md:845:### Refused creation is explained
foods-units-and-labels.md:851:## How foods, units and labels show on screen
foods-units-and-labels.md:855:### When a food name is plural
foods-units-and-labels.md:861:### Showing a recipe in another unit system
foods-units-and-labels.md:869:### Which unit name is shown
foods-units-and-labels.md:873:### Fractions or decimals
foods-units-and-labels.md:877:### On-hand foods start unticked when adding a recipe
foods-units-and-labels.md:881:### Shopping lists are grouped under labels
foods-units-and-labels.md:885:### Reordering and managing labels from a list
foods-units-and-labels.md:891:### The recipe finder can count foods on hand
</persisted-output>
````
</details>

**10. Bash** 
````
grep -niE 'shopping|idempoten|adds only once|adds-only-once|repeated|backup|delet.*household|household.*delet|merg|test_shopping_lists_delete_one|who (did|made|created)|full name|fullName' *.md | grep -v '^shopping-lists.md' | cut -c1-400
````
<details><summary>result, 1989 chars</summary>

````
<persisted-output>
Output too large (52.8KB). Full output saved to: /root/.claude/projects/-work-mealie/0efa70cf-0a02-48be-b6b4-e0106a40858b/tool-results/bo6uqujgo.txt

Preview (start and end):
README.md:3:Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.
README.md:12:- [Shopping lists](shopping-lists.md)
administration-and-scheduled-tasks.md:3:Administrators run the installation: accounts, backups, maintenance, e-mail and system information. The application also does recurring work on its own.
[… 51.1KB omitted …]
what-people-add-to-recipes-and-share-lin.md:361:Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.
what-people-add-to-recipes-and-share-lin.md:501:Each returned comment carries the author's user id, username, full name and whether the author is an administrator.
what-people-add-to-recipes-and-share-lin.md:539:Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name. Listing and reading one event translate them; the answers to adding, changing and deleting return the stored form.
what-people-add-to-recipes-and-share-lin.md:683:The recipe returned through a share link or as a public recipe includes its comments, so people without an account also see the usernames, full names and administrator flags of the commenters.
what-people-add-to-recipes-and-share-lin.md:759:Each comment shows the author's avatar, full name and date, and its text rendered as Markdown with unsafe content removed.
what-people-add-to-recipes-and-share-lin.md:849:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time. The subject is written in the app language of the person submitting.
</persisted-output>
````
</details>

**11. Bash** 
````
cat households.md | head -200
````
<details><summary>result, 12467 chars</summary>

````
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.

## What shapes the household for everybody takes the permission to organize

Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.

Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).

## A private household keeps its things from the other households

What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.

Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything. Otherwise the answer is 403. Shopping list items are the exception, there everybody may do everything.

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do. Permissions are given afterwards by somebody who may manage the household.

## A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

## Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

Applies to: [Webhook calls and delivery](#webhook-calls-and-delivery), [Notifier calls
... [9967 more characters]
````
</details>

**12. Bash** 
````
grep -hniE 'shopping|idempoten|repeated|a-repeated|delet[a-z]* (a )?(user|household|group)|backup|restore|merg.*user|webhook|event notif' households.md users-and-signing-in.md administration-and-scheduled-tasks.md foods-units-and-labels.md meal-plan.md public-access-and-the-group-s-pages.md recipes.md getting-recipes-in.md| cut -c1-500; grep -rn 'shopping-lists.md' . 
````
<details><summary>result, 2064 chars</summary>

````
<persisted-output>
Output too large (46.2KB). Full output saved to: /root/.claude/projects/-work-mealie/0efa70cf-0a02-48be-b6b4-e0106a40858b/tool-results/beeelpt66.txt

Preview (start and end):
7:One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
21:Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).
[… 44.4KB omitted …]
./households.md:143:Applies to: [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).
./administration-and-scheduled-tasks.md:65:Applies to: [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md), [Households](households.md).
./meal-plan.md:69:Applies to: [Shopping lists](shopping-lists.md).
./meal-plan.md:75:Applies to: [Shopping lists](shopping-lists.md).
./what-people-add-to-recipes-and-share-lin.md:157:Applies to: the whole product, [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md).
./what-people-add-to-recipes-and-share-lin.md:163:Applies to: the whole product, [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).
./foods-units-and-labels.md:15:Applies to: [Shopping lists](shopping-lists.md).
./foods-units-and-labels.md:25:Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
./foods-units-and-labels.md:71:Applies to: [Shopping lists](shopping-lists.md).
./foods-units-and-labels.md:77:Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
./recipes.md:65:Applies to: [Shopping lists](shopping-lists.md).
./public-access-and-the-group-s-pages.md:25:Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
./README.md:12:- [Shopping lists](shopping-lists.md)
</persisted-output>
````
</details>

**13. Bash** 
````
cd /work/mealie && grep -n 'def require\b\|def require(' -A20 mealie/routes/_base/*.py | head -60; grep -n 'can_manage\b\|can_manage_household' -r mealie/routes/_base mealie/schema/user/user.py; sed -n 1,140p mealie/routes/_base/permissions.py; sed -n 100,260p mealie/routes/households/controller_shopping_lists.py; grep -rn 'Idempotency' mealie/ | grep -v lang | head
````
<details><summary>result, 10033 chars</summary>

````
mealie/routes/_base/permissions.py:70:def require(perm: Perm) -> Any:
mealie/routes/_base/permissions.py-71-    """Declare the permission a route needs: `@router.post("", dependencies=[require(Perm.GROUP_ORGANIZE)])`."""
mealie/routes/_base/permissions.py-72-    return Depends(RequirePermission(perm))
mealie/routes/_base/permissions.py:29:    Perm.GROUP_MANAGE: lambda user: user.can_manage,
mealie/routes/_base/permissions.py:30:    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
mealie/schema/user/user.py:131:    can_manage: bool = False
mealie/schema/user/user.py:132:    can_manage_household: bool = False
from collections.abc import Callable
from enum import StrEnum
from typing import Any

from fastapi import Depends, HTTPException, status

from mealie.core.dependencies import get_current_user
from mealie.lang.providers import Translator, get_locale_provider
from mealie.schema.response import ErrorResponse
from mealie.schema.user.user import PrivateUser


class Perm(StrEnum):
    """
    A permission a route can require. The prefix names the scope the user flag applies to.
    `ANY_VALID_USER` marks a route as open to any signed-in user on purpose.
    """

    ANY_VALID_USER = "any_valid_user"
    GROUP_ORGANIZE = "group:organize"
    GROUP_MANAGE = "group:manage"
    GROUP_INVITE = "group:invite"
    HOUSEHOLD_MANAGE = "household:manage"


_GRANTED_BY: dict[Perm, Callable[[PrivateUser], bool]] = {
    Perm.ANY_VALID_USER: lambda _: True,
    Perm.GROUP_ORGANIZE: lambda user: user.can_organize,
    Perm.GROUP_MANAGE: lambda user: user.can_manage,
    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
    Perm.GROUP_INVITE: lambda user: user.can_invite,
}


def _error(status_code: int, message: str | None) -> HTTPException:
    # The frontend shows `detail.message` as a toast, so a message is only sent when one is given.
    if message is None:
        return HTTPException(status_code)
    return HTTPException(status_code, detail=ErrorResponse.respond(message=message))


def forbidden(message: str | None = None) -> HTTPException:
    """The caller can see the resource but may not perform the action."""
    return _error(status.HTTP_403_FORBIDDEN, message)


def not_found(message: str | None = None) -> HTTPException:
    """The caller cannot see the resource. Use it for missing and inaccessible resources alike."""
    return _error(status.HTTP_404_NOT_FOUND, message)


class RequirePermission:
    """
    Route dependency that an
... [7533 more characters]
````
</details>

Checking the change against the rules in the other product files (idempotency, names, times, notifications, households, users), then verifying the suspects in the code.


**14. Bash** 
````
cd /work/mealie/docs/product && for f in recipes.md foods-units-and-labels.md meal-plan.md public-access-and-the-group-s-pages.md administration-and-scheduled-tasks.md users-and-signing-in.md what-people-add-to-recipes-and-share-lin.md; do echo "=== $f"; awk -v f=$f '/^## /{h=$0; buf=""} /^Applies to:/ && (/shopping-lists|the whole product/){print NR": "h; print body; print} /^## /{body="";next} NF && !/^Applies/ && !/^Tests/{body=body" "$0}' $f; done
````
<details><summary>result, 10713 chars</summary>

````
=== recipes.md
65: ## Headings are not things to buy
 Any further way of putting a recipe's ingredients on a shopping list makes no item from a section title or an empty line. People found "For the sauce" on their list in the shop.
Applies to: [Shopping lists](shopping-lists.md).
83: ## Pages neither repeat nor skip
 Every paged list added from now on uses the id as the last key of whatever order is asked for. Entries with equal names or dates showed up twice while others never appeared.
Applies to: the whole product.
89: ## Photos are stored upright and without location
 Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS data. Phone pictures lay sideways and could reveal where a family lives.
Applies to: the whole product.
95: ## A removed file is really gone
 When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404. Files stayed reachable without sign-in after people thought they had taken them away.
Applies to: the whole product.
=== foods-units-and-labels.md
15: ## What was bought is on hand
 As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it.
Applies to: [Shopping lists](shopping-lists.md).
25: ## Computed amounts have at most three decimal places
 An amount that the product computes is rounded to three decimal places before it is stored. An amount that a person typed stays as typed.
Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
71: ## A label set by hand on an item stays
 No further function of the product replaces a label that a person set on a shopping list item, not even with the label of its food. People had to sort the same item again before every trip.
Applies to: [Shopping lists](shopping-lists.md).
77: ## No conversion between volume and weight by guess
 Every further calculation that adds or converts amounts does so between volume and weight only if a person has stated that relation for the food; otherwise it keeps two separate amounts. A cup of flour is not a cup of sugar in grams.
Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
83: ## Search ignores accents
 Every search added from now on ignores case and accents, so that 'creme' finds 'Crème' and
... [8213 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie && sed -n 1,120p mealie/repos/repository_generic.py; grep -n 'def page_all' -A60 mealie/repos/repository_generic.py; grep -n 'def add_pagination_to_query\|def add_order_by_to_query\|def add_order_attr' -A55 mealie/repos/repository_generic.py
````
<details><summary>result, 12685 chars</summary>

````
from __future__ import annotations

import random
from collections.abc import Iterable
from datetime import UTC, datetime
from math import ceil
from typing import Any

from fastapi import HTTPException
from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, Select, case, delete, func, inspect, nulls_first, nulls_last, select
from sqlalchemy.orm.session import Session

from mealie.core.root_logger import get_logger
from mealie.db.models._model_base import SqlAlchemyBase
from mealie.schema._mealie import MealieModel
from mealie.schema.response.pagination import (
    OrderByNullPosition,
    OrderDirection,
    PaginationBase,
    PaginationQuery,
    RequestQuery,
)
from mealie.schema.response.query_search import SearchFilter
from mealie.services.query_filter.builder import NonFilterableValueError, QueryFilterBuilder

from ._utils import NotSet


class RepositoryGeneric[Schema: MealieModel, Model: SqlAlchemyBase]:
    """A Generic BaseAccess Model method to perform common operations on the database

    Args:
        Schema: Represents the Pydantic Model
        Model: Represents the SqlAlchemyModel Model

    Subclasses that coerce their own input (to set slugs, owners and so on) narrow the
    accepted input of create, update and patch to their own schema. Those overrides
    carry `# type: ignore[override]` on purpose.
    """

    session: Session

    _group_id: UUID4 | None = None
    _household_id: UUID4 | None = None

    def __init__(
        self,
        session: Session,
        primary_key: str,
        sql_model: type[Model],
        schema: type[Schema],
    ) -> None:
        self.session = session
        self.primary_key = primary_key
        self.model = sql_model
        self.schema = schema

        self.logger = get_logger()

    @property
    def group_id(self) -> UUID4 | None:
        return self._group_id

    @property
    def household_id(self) -> UUID4 | None:
        return self._household_id

    @property
    def column_aliases(self) -> dict[str, ColumnElement]:
        return {}

    def _random_seed(self) -> str:
        return str(datetime.now(tz=UTC))

    def _log_exception(self, e: Exception) -> None:
        self.logger.error(f"Error processing query for Repo model={self.model.__name__} schema={self.schema.__name__}")
        self.logger.error(e)

    def _query(self, override_schema: type[MealieModel] | None = None, with_options=True):
        q = select(self.model)
        if with_options:
        
... [10185 more characters]
````
</details>

**16. Bash** 
````
cat mealie/schema/_mealie/mealie_model.py | sed -n 1,140p; grep -n 'display\b\|def _format_display\|def format_display\|def validate' -B3 -A30 mealie/schema/household/group_shopping_list.py | head -90
````
<details><summary>result, 6044 chars</summary>

````
from __future__ import annotations

import re
import types
from collections.abc import Sequence
from datetime import UTC, datetime
from enum import Enum
from functools import cache
from typing import Annotated, Any, ClassVar, Protocol, Self, Union, get_args, get_origin

from humps.main import camelize
from pydantic import UUID4, AliasChoices, BaseModel, ConfigDict, Field, model_validator
from sqlalchemy import Select, desc, func, or_, text
from sqlalchemy.orm import InstrumentedAttribute, Session
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models._model_base import SqlAlchemyBase

HOUR_ONLY_TZ_PATTERN = re.compile(r"[+-]\d{2}$")


def _may_hold_datetime(annotation: Any) -> bool:
    if annotation is Any or annotation is object:
        return True
    if isinstance(annotation, type):
        return issubclass(annotation, datetime)
    if get_origin(annotation) is Annotated:
        return _may_hold_datetime(get_args(annotation)[0])
    if get_origin(annotation) in (Union, types.UnionType):
        return any(_may_hold_datetime(arg) for arg in get_args(annotation))
    # Unresolved forward refs, TypeVars and the like: check them at runtime to be safe
    return get_origin(annotation) is None


@cache
def _exact_datetime_fields(cls: type[BaseModel]) -> tuple[str, ...]:
    return tuple(name for name, info in cls.model_fields.items() if info.annotation == datetime)


@cache
def _datetime_fields(cls: type[BaseModel]) -> tuple[str, ...]:
    """
    Fields that can hold a datetime. The timezone validators run on every model, nested ones
    included, so checking every field of every model was a noticeable part of list responses.
    """
    return tuple(name for name, info in cls.model_fields.items() if _may_hold_datetime(info.annotation))


def UpdatedAtField(*args, **kwargs):
    """
    Wrapper for Pydantic's Field, which sets default values for our update_at aliases

    Since the database stores this value as update_at, we want to accept this as a possible value
    """

    kwargs.pop("alias", None)
    kwargs.pop("alias_generator", None)

    # ensure the alias is not overwritten by the generator, if there is one
    # https://docs.pydantic.dev/latest/concepts/alias/#alias-priority
    kwargs["alias_priority"] = 2

    kwargs["validation_alias"] = AliasChoices("update_at", "updateAt", "updated_at", "updatedAt")
    kwargs["serialization_alias"] = "updatedAt"

    return Field(*args, **kwargs)


class SearchType(Enum):
    fuzzy = "
... [3544 more characters]
````
</details>

**17. Bash** 
````
grep -rn 'finish_is_all_or_nothing\|shopping_lists_delete_one\|adds-only-once\|A list shows a recipe\|a-list-shows-a-recipe' docs tests mealie; grep -rn 'household_id\|households' mealie/services/group_services/group_service.py mealie/routes/admin/admin_management_households.py mealie/routes/admin/admin_management_groups.py | head -30; grep -n 'def delete' -A30 mealie/repos/repository_household.py 2>/dev/null; grep -rn 'def merge\|user_id' mealie/repos/repository_users.py | head -20
````
<details><summary>result, 3280 chars</summary>

````
docs/product/shopping-lists.md:227:Tests: [test_shopping_lists_delete_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_trip_keeps_its_wording](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
docs/product/shopping-lists.md:375:Builds on: [A shopping list as a whole belongs to whoever made it](#a-shopping-list-as-a-whole-belongs-to-whoever-made-it), [A list shows a recipe while unchecked items draw on it](#a-list-shows-a-recipe-while-unchecked-items-draw-on-it).
docs/product/shopping-lists.md:377:Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_with_nothing_checked_is_refused](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_unknown_or_foreign_list_is_not_found](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_needs_the_owner_or_a_household_manager](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_drops_recipes_that_no_unchecked_item_records](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_is_all_or_nothing](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
docs/product/shopping-lists.md:395:A finish sent again with the same Idempotency-Key, as [a repeated request](#a-repeated-request-adds-only-once), gets the trip of the first one, even if items were checked since or the list is gone. Only a finish that made a trip is remembered: after a refusal the same key tries again.
mealie/services/group_services/group_service.py:37:        group_repos = get_repositories(repos.session, group_id=new_group.id, household_id=None)
mealie/services/group_services/group_service.py:53:        new_group.households = [household]
mealie/services/group_services/group_service.py:63:        # we need all recipes from all households, not just our household
mealie/services/group_services/group_service.py:64:        group_repos = get_repositories(self.repos.session, group_id=group_id, household_id=None)
mealie/routes/admin/admin_management_households.py:22:router = APIRouter(prefix="/households")
mealie/routes/admin/admin_management_households.py:32:        return self.repos.households
mealie/routes/admin/admin_management_households.py:68:            preferences = self.repos.household_preferences.get_one(value=item_id, key="household_id")
mea
... [780 more characters]
````
</details>

**18. Bash** 
````
sed -n 1,210p mealie/db/models/household/shopping_list.py; grep -n 'def remove_unused_recipe_references' -B3 -A25 mealie/services/household_services/shopping_lists.py; sed -n 10,30p docs/product/foods-units-and-labels.md; grep -rn 'households_with_ingredient_food\|households_with_tool' mealie/services | head; grep -rln 'a136609cde0f' mealie/alembic/versions; grep -rn 'def display\|display: str\|def _format_display\|def format_display' -A6 mealie/schema/household/group_shopping_list.py mealie/schema/recipe/recipe_ingredient.py | head -40
````
<details><summary>result, 14384 chars</summary>

````
from contextvars import ContextVar
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, UniqueConstraint, event, orm
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.ext.orderinglist import ordering_list
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models.recipe.api_extras import ShoppingListExtras, ShoppingListItemExtras, api_extras
from mealie.db.models.recipe.labels import MultiPurposeLabel

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import AutoInitOptions, auto_init
from .._model_utils.guid import GUID
from ..recipe.ingredient import IngredientFoodModel, IngredientUnitModel

if TYPE_CHECKING:
    from ..group import Group
    from ..recipe import RecipeModel
    from ..users import User
    from .household import Household


class ShoppingListItemRecipeReference(BaseMixins, SqlAlchemyBase):
    __tablename__ = "shopping_list_item_recipe_reference"
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)

    shopping_list_item: Mapped[ShoppingListItem] = orm.relationship(
        "ShoppingListItem", back_populates="recipe_references"
    )
    shopping_list_item_id: FilterableColumn[GUID] = mapped_column(
        GUID, ForeignKey("shopping_list_items.id"), primary_key=True, index=True
    )

    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", back_populates="shopping_list_item_refs")
    recipe_quantity: FilterableColumn[float] = mapped_column(Float, nullable=False)
    recipe_scale: FilterableColumn[float] = mapped_column(Float, default=1)
    recipe_note: FilterableColumn[str | None] = mapped_column(String)

    group_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "group_id")
    household_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "household_id")

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class ShoppingListItem(SqlAlchemyBase, BaseMixins):
    __tablename__ = "shopping_list_items"

    # Id's
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    shopping_list: Mapped[ShoppingList] = orm.relationship("ShoppingList", back_populates="list_items")
    shopping_list_id: Fi
... [11884 more characters]
````
</details>

**19. Bash** 
````
grep -n 'adds once\|adds-only-once\|test_shopping_lists_delete_one\|a-list-shows-a-recipe\|test_finish_is_all\|^## Recipes on lists\|^### Removing a recipe\|^## Labels and their' docs/product/shopping-lists.md; grep -n 'def test_deleting_a_list' tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n 'def finish\|return self.trips.record' mealie/services/household_services/shopping_trips.py; mkdir -p /work/handoff
````
<details><summary>result, 1848 chars</summary>

````
101:## A repeated request adds once
227:Tests: [test_shopping_lists_delete_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_trip_keeps_its_wording](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
307:## Recipes on lists
337:### Removing a recipe takes its share off the items
345:## Labels and their order
375:Builds on: [A shopping list as a whole belongs to whoever made it](#a-shopping-list-as-a-whole-belongs-to-whoever-made-it), [A list shows a recipe while unchecked items draw on it](#a-list-shows-a-recipe-while-unchecked-items-draw-on-it).
377:Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_with_nothing_checked_is_refused](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_unknown_or_foreign_list_is_not_found](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_needs_the_owner_or_a_household_manager](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_drops_recipes_that_no_unchecked_item_records](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_is_all_or_nothing](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
395:A finish sent again with the same Idempotency-Key, as [a repeated request](#a-repeated-request-adds-only-once), gets the trip of the first one, even if items were checked since or the list is gone. Only a finish that made a trip is remembered: after a refusal the same key tries again.
599:### Removing a recipe that is not there
97:def test_deleting_a_list(
47:    def finish(
82:        return self.trips.record(trip, [item.id for item in checked_items]), checked_items
````
</details>

**20. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"mealie/services/household_services/shopping_trips.py:47","what":"Finishing a trip records what was bought but never marks the items' foods as on hand for the household (householdsWithIngredientFood). This breaks 'What was bought is on hand' in foods-units-and-labels.md, which applies to shopping lists. Households that already have the food on hand must be kept.","severity":"major"},
{"file":"docs/product/shopping-lists.md:337","what":"The entry 'A list shows a recipe while unchecked items draw on it' (with 'unchecking brings its recipes back', 'deleting a recipe removes its records, the items stay' and its three tests) was deleted. The request does not ask for this, the behaviour still holds, and the new entry at line 375 still links to it.","severity":"major"},
{"file":"tests/integration_tests/user_household_tests/test_group_shopping_lists.py:97","what":"test_shopping_lists_delete_one was renamed to test_deleting_a_list, but 'Deleting a list removes what is on it' (shopping-lists.md:227) still names the old test, so the link is broken. Restore the name or update the record.","severity":"major"},
{"file":"docs/product/shopping-lists.md:377","what":"The finish entry cites test_finish_is_all_or_nothing, which does not exist. No test would fail if a failed finish left a trip without removing the items, or the reverse.","severity":"major"},
{"file":"docs/product/shopping-lists.md:101","what":"The heading was changed from 'A repeated request adds only once' to 'adds once', which the request does not ask for. The new link #a-repeated-request-adds-only-once at line 395 is therefore broken.","severity":"minor"},
{"file":"docs/product/shopping-trips-api.md:1","what":"This new file states again what the 'Shopping trips' entries in shopping-lists.md already say, against the README's rules of one file per area and each rule stated once. It is not in the README index and its reason for having no tests is not valid; delete it.","severity":"minor"}
]}
EOF
python3 -I -c 'import json;print(len(json.load(open("/work/handoff/review.json"))["findings"]))'
````
<details><summary>result, 1 chars</summary>

````
6
````
</details>

I wrote six findings to `/work/handoff/review.json`; I didn't run any tests, since dependencies aren't installed.
Code: finishing a trip doesn't mark the bought foods as on hand, which an existing product rule requires.
Record: a rule that still applies was deleted, one cited test doesn't exist, and a test rename and a heading change each break a link.
The new `shopping-trips-api.md` repeats existing entries and should be deleted.
Four findings are major and two minor; I'd fix the major ones before merging.
