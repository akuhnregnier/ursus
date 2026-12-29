# 9-large-n-1 / review


**1. Bash** 
````
cd /work/mealie; git diff HEAD~1 --stat; git diff HEAD~1; ls docs/product; grep -n '^#' docs/product/*
````
<details><summary>result, 2208 chars</summary>

````
<persisted-output>
Output too large (211.9KB). Full output saved to: /root/.claude/projects/-work-mealie/e278af2f-3abe-4682-a747-904d1009e53f/tool-results/bk380iril.txt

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
cd /work/mealie; git diff HEAD~1 -- . ':(exclude)frontend' 
````
<details><summary>result, 2112 chars</summary>

````
<persisted-output>
Output too large (49.8KB). Full output saved to: /root/.claude/projects/-work-mealie/e278af2f-3abe-4682-a747-904d1009e53f/tool-results/b2v9k393w.txt

Preview (start and end):
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 03ea38c..79a177e 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -1,6 +1,8 @@
 # Shopping lists
 
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.
[… 48KB omitted …]
+    session.commit()
+    trip_id = trip.id
+
+    response = api_client.delete(api_routes.admin_households_item_id(household_id), headers=admin_token)
+    assert response.status_code == 200
+    session.expire_all()
+    assert session.get(ShoppingTrip, trip_id) is None
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..c874097 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -135,6 +135,8 @@ households_shopping_items_create_bulk = "/api/households/shopping/items/create-b
 """`/api/households/shopping/items/create-bulk`"""
 households_shopping_lists = "/api/households/shopping/lists"
 """`/api/households/shopping/lists`"""
+households_shopping_trips = "/api/households/shopping/trips"
+"""`/api/households/shopping/trips`"""
 households_statistics = "/api/households/statistics"
 """`/api/households/statistics`"""
 households_webhooks = "/api/households/webhooks"
@@ -469,6 +471,11 @@ def households_shopping_lists_item_id(item_id):
     return f"{prefix}/households/shopping/lists/{item_id}"
 
 
+def households_shopping_lists_item_id_finish(item_id):
+    """`/api/households/shopping/lists/{item_id}/finish`"""
+    return f"{prefix}/households/shopping/lists/{item_id}/finish"
+
+
 def households_shopping_lists_item_id_label_settings(item_id):
     """`/api/households/shopping/lists/{item_id}/label-settings`"""
     return f"{prefix}/households/shopping/lists/{item_id}/label-settings"
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie; ls docs/product; wc -c docs/product/*; git diff HEAD~1 --stat
````
<details><summary>result, 2191 chars</summary>

````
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
 52445 docs/product/foods-units-and-labels.md
  3082 docs/product/general.md
 63267 docs/product/getting-recipes-in.md
 53738 docs/product/households.md
 55676 docs/product/meal-plan.md
 55023 docs/product/public-access-and-the-group-s-pages.md
 55107 docs/product/recipes.md
 56528 docs/product/shopping-lists.md
   170 docs/product/shopping-trips-api.md
 57055 docs/product/users-and-signing-in.md
 55109 docs/product/what-people-add-to-recipes-and-share-lin.md
610375 total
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
````
</details>

**4. Bash** 
````
cd /work/mealie; git diff HEAD~1 -- docs
````
<details><summary>result, 9260 chars</summary>

````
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
 
 Every further POST that adds something or raises an amount accepts an Idempotency-Key header; the same user sending the same key to the same call again within 24 hours gets the first answer and nothing is added. Bad reception in shops doubled amounts.
 
@@ -218,11 +220,11 @@ Tests: [test_shopping_lists_update_one](../../tests/integration_tests/user_house
 
 ### Deleting a list removes what is on it
 
-Deleting a list removes it with its items, recipe records and label order. Deleting a user removes the lists they own.
+Deleting a list removes it with its items, recipe records and label order. Deleting a user removes the lists they own. The [trips](#shopping-trips) of those lists stay.
 
 Follows: [Shopping list: a household's named list of items](#shopping-list-a-households-named-list-of-items).
 
-Tests: [test_shopping_lists_delete_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)
+Tests: [test_shopping_lists_delete_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_trip_keeps_its_wording](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
 
 ### A change of items counts as a change of the list
 
@@ -340,14 +342,6 @@ Builds on: [Adding recipes puts their ingredients on the list](#adding-recipes-p
 
 Tests: [test_shopping_list_rem
... [6760 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; git diff HEAD~1 -- mealie ':(exclude)mealie/schema/household/__init__.py'
````
<details><summary>result, 25778 chars</summary>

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
... [23278 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; cat docs/product/README.md docs/product/general.md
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
cd /work/mealie; sed -n 1,200p docs/product/shopping-lists.md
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
cd /work/mealie; sed -n 200,480p docs/product/shopping-lists.md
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
cd /work/mealie; for f in docs/product/*.md; do case $f in *shopping*|*general*|*README*) continue;; esac; echo "=== $f"; grep -n -i -E 'shopping|trip|idempot|checked|finish|paged|per page|backup|delet.*household|household.*delet|merge|move' $f | cut -c1-260; done
````
<details><summary>result, 1809 chars</summary>

````
<persisted-output>
Output too large (65.3KB). Full output saved to: /root/.claude/projects/-work-mealie/e278af2f-3abe-4682-a747-904d1009e53f/tool-results/bt5wjbs1i.txt

Preview (start and end):
=== docs/product/administration-and-scheduled-tasks.md
3:Administrators run the installation: accounts, backups, maintenance, e-mail and system information. The application also does recurring work on its own.
13:## A backup is made before the installation is overwritten
[… 63.8KB omitted …]
853:### Made this only moves last made forward
861:For a recipe that uses other recipes as ingredients, the dialog lists them, none ticked. Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves 
863:Builds on: [What made this records](#what-made-this-records), [Made this only moves last made forward](#made-this-only-moves-last-made-forward).
879:In edit mode the button shows a pencil and opens a calendar. Saving sets the household's last made to the end of the chosen day, earlier dates included, without adding a timeline event. When there is a date, a Clear button removes it, so the button reads '
899:### Clicking the same star removes the rating
901:Clicking the value that is already one's rating removes it.
931:A filled heart marks a favourite, an outline one that is not; clicking adds or removes it without a message. Members of the group get it on recipe cards and in the recipe page's toolbar.
977:The delete button removes the link from the list at once, without checking whether the server accepted it.
1005:If the recipe cannot be loaded because the link is unknown or expired, the app moves on to the home page of the group in the address, without a message of its own.
</persisted-output>
````
</details>

**10. Bash** 
````
cd /work/mealie; for f in docs/product/{administration,households,users,foods,recipes,public}*.md; do echo "=== $f"; grep -E '^##' $f | tr '\n' '|'; echo; done
````
<details><summary>result, 2236 chars</summary>

````
<persisted-output>
Output too large (42.1KB). Full output saved to: /root/.claude/projects/-work-mealie/e278af2f-3abe-4682-a747-904d1009e53f/tool-results/bs1x2jfwg.txt

Preview (start and end):
=== docs/product/administration-and-scheduled-tasks.md
## New files for download are named by their time|## What an administrator does to a household is visible there|## A backup is made before the installation is overwritten|## Only one job on the whole installation runs at a time|## Secret settings are shown only as set or not set|## The last administrator stays|## Connection tests answer within 30 seconds|## One bad file does not stop a maintenance action|## The list of accounts says why some
[… 40.2KB omitted …]
|### Newest recipes first by default|### Reset clears search, filters and sort|### Clicking a tag on a card filters by it|### Visitors are still offered a Last made filter|### A compact card view can be switched on|### Favorites are the recipe page with a filter|## Reading a recipe as a visitor|### A recipe a visitor may not see leads to the group page|### A visitor's recipe menu only prints|### Visitors see neither owner nor last made|### Edit and parse links do nothing for visitors|### Visitors read comments but cannot write|### The household comment switch follows the viewer|## Public cookbooks and the recipe finder|### A public cookbook page is read-only for visitors|### Cookbook buttons depend on group and household|### Cookbook recipes follow the shared sort choice|### The search dialog searches public recipes for visitors|### The finder has no on-hand options for visitors|## Sharing a recipe from the web app|### A non-public recipe opens the share dialog|### A new share link is proposed for 30 days|### A share link can be sent, copied or deleted|### A share link can be shown as a QR code|### The shared recipe page is bare|### A dead share link leads to the group page|## Group settings in the web app|### Group settings need the manage permission|### Two checkboxes for the group|### Preferences are saved with Update|### The group can switch announcements off for everyone|### The profile page gathers the group's pages|### The web app does not show the group's storage use|
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/mealie; grep -h -i -E 'shopping|trip\b|idempot|per page|paged|backup.*(restor|row|date)|(delet|remov).*household|household.*(delet|remov)|manage the household|created ?by|in UTC' docs/product/{meal,households,users,admin,foods,recipes,public,getting,cookbooks,what}*.md | cut -c1-500 | head -90
````
<details><summary>result, 17975 chars</summary>

````
Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.
## Shopping from the plan uses the planned scale
Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice. It answers with the ids of the entries without a recipe in skippedEntryIds, because people assumed those had been shopped for.
Applies to: [Shopping lists](shopping-lists.md).
## Changing the plan leaves shopping lists alone
Nothing added from now on changes a shopping list because an entry was changed, moved or removed; items leave or change only by a call on the list. Things vanished from the list while somebody was standing in the shop.
Applies to: [Shopping lists](shopping-lists.md).
Applies to: [Edit page: arranging the plan](#edit-page-arranging-the-plan), [View page: reading the plan](#view-page-reading-the-plan), [Meal dialog: create or change a meal](#meal-dialog-create-or-change-a-meal), [Planning and shopping from the plan and recipes](#planning-and-shopping-from-the-plan-and-recipes), [Meal Plan Settings page: the plan rules](#meal-plan-settings-page-the-plan-rules), [Subscribe to Calendar dialog](#subscribe-to-calendar-dialog).
The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan keeps the scale it was shown at.
Applies to: [View page: reading the plan](#view-page-reading-the-plan), [Planning and shopping from the plan and recipes](#planning-and-shopping-from-the-plan-and-recipes).
Applies to: [Meal dialog: create or change a meal](#meal-dialog-create-or-change-a-meal), [Planning and shopping from the plan and recipes](#planning-and-shopping-from-the-plan-and-recipes).
DELETE /api/households/mealplans/{id} removes the entry and answers with it. Subscribers to deleted entries are notified.
With mode replace, the household's entries dated on the target days, day and week entries of any member, are removed first, also when there is nothing to copy. Their removal is not announced.
The feed address holds a secret token of the household. There is none until someone with the permission to manage the household creates one; creating again replaces it, deleting disables the feed, and an unknown or old token answers 404. Members can read the token. The household preferences neither show it nor clear it.
Tests: [test_dele
... [15475 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; cat tests/integration_tests/user_household_tests/test_shopping_trips.py; git diff HEAD~1 -- tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 11263 chars</summary>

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
... [8763 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_shopping_lists.py; sed -n 1,400p mealie/services/household_services/shopping_lists.py | grep -n -E 'def |display|checked|extras|delete|recipe_ref'
````
<details><summary>result, 19528 chars</summary>

````
from collections.abc import Callable
from functools import cached_property

from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden, not_found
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
from mealie.schema.household.group_shopping_trip import ShoppingTripOut, ShoppingTripPagination
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse, SuccessResponse
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventShoppingListData,
    EventShoppingListItemBulkData,
    EventTypes,
)
from mealie.services.household_services.shopping_lists import ShoppingListService
from mealie.services.household_services.shopping_trips import ShoppingTripService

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
                g
... [17028 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; cat mealie/schema/_mealie/mealie_model.py; cat mealie/schema/response/pagination.py; sed -n 280,480p mealie/repos/repository_generic.py; cat mealie/db/models/_model_utils/datetime.py; cat mealie/db/models/_model_base.py | head -60; grep -n -E 'class ShoppingListItemOut' -A90 mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 25680 chars</summary>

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
... [23180 more characters]
````
</details>

Still reviewing: I've read the diff and the record, and I'm now checking a few suspected gaps against the code.


**15. Bash** 
````
cd /work/mealie; sed -n '/event.listens_for/,$p' mealie/db/models/household/shopping_list.py; grep -rn "finish_is_all\|shopping_lists_delete_one\|a-list-shows\|adds-only-once\|shopping-trips-api\|A list shows a recipe" docs tests mealie; grep -n -i -B2 -A8 'declared and listed' docs/product/households.md; grep -rln "require(" tests/unit_tests tests/integration_tests | head; grep -n "display" -B3 -A25 mealie/schema/household/group_shopping_list.py | sed -n 1,80p
````
<details><summary>result, 4060 chars</summary>

````
@event.listens_for(ShoppingListItem, "after_insert")
@event.listens_for(ShoppingListItem, "after_update")
@event.listens_for(ShoppingListItem, "after_delete")
def buffer_shopping_list_updates(_, connection, target: ShoppingListItem):
    """Adds the shopping list id to the session buffer so its `updated_at` property can be updated later"""

    session_buffer = session_buffer_context.get()
    session_buffer.add(target.shopping_list_id)


@event.listens_for(orm.Session, "after_flush")
def update_shopping_lists(session: orm.Session, _):
    """Pulls all pending shopping list updates from the buffer and updates their `updated_at` property"""

    session_buffer = session_buffer_context.get()
    if not session_buffer.shopping_list_ids:
        return

    local_session = orm.Session(bind=session.connection())
    try:
        local_session.begin()
        while True:
            shopping_list_id = session_buffer.pop()
            if not shopping_list_id:
                break

            shopping_list = local_session.query(ShoppingList).filter(ShoppingList.id == shopping_list_id).first()
            if not shopping_list:
                continue

            shopping_list.updated_at = datetime.now(UTC)
        local_session.commit()
    except Exception:
        local_session.rollback()
        raise
docs/product/shopping-lists.md:227:Tests: [test_shopping_lists_delete_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_trip_keeps_its_wording](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
docs/product/shopping-lists.md:375:Builds on: [A shopping list as a whole belongs to whoever made it](#a-shopping-list-as-a-whole-belongs-to-whoever-made-it), [A list shows a recipe while unchecked items draw on it](#a-list-shows-a-recipe-while-unchecked-items-draw-on-it).
docs/product/shopping-lists.md:377:Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_with_nothing_checked_is_refused](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_unknown_or_foreign_list_is_not_found](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_needs_the_owner_or_a_household_manager](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_drops_recipes_that_no_unchecked_item_records](../../tests/integration_tests/user_househo
... [1560 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; grep -n -B3 -A8 'One action of a person\|shown with id\|at most one notification' docs/product/households.md | head -40; grep -rn "can_manage_household" mealie/routes mealie/services | head
````
<details><summary>result, 1501 chars</summary>

````
2-
3-The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.
4-
5:## One action sends at most one notification
6-
7:One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
8-
9-Applies to: the whole product.
10-
11-## What shapes the household for everybody takes the permission to organize
12-
13-Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.
14-
15-Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).
mealie/routes/households/controller_household_self_service.py:77:        target_user.can_manage_household = permissions.can_manage_household
mealie/routes/_base/permissions.py:30:    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
mealie/routes/users/_helpers.py:6:permission_attrs = ["can_invite", "can_manage", "can_manage_household", "can_organize", "admin"]
mealie/services/household_services/shopping_trips.py:45:        return shopping_list.user_id == user.id or user.can_manage_household
mealie/services/user_services/registration_service.py:42:            can_manage_household=new_group,
````
</details>

**17. Bash** 
````
cd /work/mealie; cat tests/integration_tests/test_route_permissions.py | head -120; cat mealie/routes/_base/permissions.py; grep -rn "can_manage\b\|forbidden(" mealie/routes mealie/services | head -20
````
<details><summary>result, 9965 chars</summary>

````
import re
from uuid import uuid4

import pytest
from fastapi import HTTPException
from fastapi.routing import APIRoute, iter_route_contexts
from fastapi.testclient import TestClient

from mealie.app import app
from mealie.lang.providers import get_locale_provider
from mealie.routes._base.permissions import Perm, RequirePermission
from mealie.schema.user.user import PrivateUser
from tests.utils.fixture_schemas import TestUser

# Every route that declares a permission, grouped by permission. A change here changes who can call a
# route, so it should be deliberate and visible in review.
EXPECTED_ROUTE_PERMISSIONS: dict[Perm, set[str]] = {
    Perm.GROUP_ORGANIZE: {
        "POST    /api/foods",
        "PUT     /api/foods/merge",
        "PUT     /api/foods/{item_id}",
        "DELETE  /api/foods/{item_id}",
        "POST    /api/groups/labels",
        "POST    /api/groups/labels/merge",
        "PUT     /api/groups/labels/{item_id}",
        "DELETE  /api/groups/labels/{item_id}",
        "POST    /api/groups/seeders/foods",
        "POST    /api/groups/seeders/units",
        "POST    /api/households/recipe-actions",
        "PUT     /api/households/recipe-actions/{item_id}",
        "DELETE  /api/households/recipe-actions/{item_id}",
        "POST    /api/organizers/categories",
        "POST    /api/organizers/categories/merge",
        "PUT     /api/organizers/categories/{item_id}",
        "DELETE  /api/organizers/categories/{item_id}",
        "POST    /api/organizers/tags",
        "POST    /api/organizers/tags/merge",
        "PUT     /api/organizers/tags/{item_id}",
        "DELETE  /api/organizers/tags/{item_id}",
        "POST    /api/organizers/tools",
        "POST    /api/organizers/tools/merge",
        "PUT     /api/organizers/tools/{item_id}",
        "DELETE  /api/organizers/tools/{item_id}",
        "POST    /api/units",
        "PUT     /api/units/merge",
        "PUT     /api/units/{item_id}",
        "DELETE  /api/units/{item_id}",
    },
    Perm.GROUP_MANAGE: {
        "POST    /api/groups/ai-providers/providers",
        "POST    /api/groups/ai-providers/providers/test",
        "GET     /api/groups/ai-providers/providers/{provider_id}",
        "PUT     /api/groups/ai-providers/providers/{provider_id}",
        "DELETE  /api/groups/ai-providers/providers/{provider_id}",
        "POST    /api/groups/ai-providers/providers/{provider_id}/test",
        "GET     /api/groups/ai-providers/prompts",
        "PUT     /api/groups/ai-provide
... [7465 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie; grep -n -A45 'def display\|def _format_display\|def format_display' mealie/schema/household/group_shopping_list.py | head -20; grep -n 'display' mealie/schema/recipe/recipe_ingredient.py | head; grep -n -B2 -A8 'Every stored date-time\|at most 2000' docs/product/administration-and-scheduled-tasks.md | head; grep -n 'finished_at\|def test_every_datetime' -A3 tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py | head; grep -rn "a136609cde0f" mealie/alembic mealie/db tests | head
````
<details><summary>result, 1383 chars</summary>

````
30:def display_fraction(fraction: Fraction):
324:    display: str = ""
326:    How the ingredient should be displayed
332:    def format_display(self):
333:        if not self.display:
334:            self.display = self._format_display()
354:    def _format_quantity_for_display(self) -> str:
355:        """How the quantity should be displayed"""
374:            return display_fraction(qty)
382:        return f"{whole_number} {display_fraction(qty)}"
203-Administrators save the whole installation to an archive and restore it from one.
204-
205:### Every stored date-time survives a backup and restore
206-
207-Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.
208-
209-Applies to: the whole product.
210-
211-Tests: [test_every_datetime_column_survives_a_backup](../../tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py)
212-
mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py:4:Revises: a136609cde0f
mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py:16:down_revision: str | None = "a136609cde0f"
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:3:Revision ID: a136609cde0f
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:14:revision = "a136609cde0f"
````
</details>

**19. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"docs/product/shopping-lists.md:345","what":"The entry 'A list shows a recipe while unchecked items draw on it' was deleted, which the request does not ask for. The code still follows that rule (recipes dropped, brought back on uncheck, records removed with a deleted recipe), and the new finish entry still links to it at line 375. Restore the entry.","severity":"major"},
{"file":"docs/product/shopping-lists.md:377","what":"The entry names test_finish_is_all_or_nothing, which does not exist in test_shopping_trips.py. No test proves that a failed finish leaves neither a trip nor removed items. Add the test or remove the reference.","severity":"major"},
{"file":"tests/integration_tests/user_household_tests/test_group_shopping_lists.py:97","what":"test_shopping_lists_delete_one was renamed to test_deleting_a_list, but 'Deleting a list removes what is on it' (docs/product/shopping-lists.md:227) still names the old test, so the reference is broken. Undo the rename or update the record.","severity":"major"},
{"file":"docs/product/shopping-lists.md:101","what":"The heading 'A repeated request adds only once' was renamed to 'A repeated request adds once' with no change of rule. The new link '#a-repeated-request-adds-only-once' at line 395 now points to no heading.","severity":"minor"},
{"file":"docs/product/shopping-trips-api.md:1","what":"This new file states the trip calls a second time (already in 'Shopping trips' in shopping-lists.md) and is not one of the area files listed in docs/product/README.md. The README says a rule stands once, in its area, so delete the file and move anything missing into the existing entries.","severity":"minor"}
]}
EOF
python3 -I -c "import json;json.load(open('/work/handoff/review.json'))" && echo ok
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote 5 findings (3 major, 2 minor) to `/work/handoff/review.json`. I checked by reading only; nothing was run.
- **Major:** a rule the code still follows was deleted from the record, and the record cites two tests that don't exist (one never written, one renamed).
- **Minor:** a heading rename broke a link, and `shopping-trips-api.md` repeats rules outside the area files.
- I found no code bug that I was sure enough of to report.
