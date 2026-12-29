# 9-readme-m-1 / review


**1. Bash** 
````
cat docs/product/README.md; ls docs/product; git log --oneline -3; git diff HEAD~1 --stat
````
<details><summary>result, 4456 chars</summary>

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

- [general.md](general.md) holds every rule that binds more than one area. An area's file holds what concerns only that area. Read general.md and the file of your area in full before you start.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.

## How changes are reviewed

These files describe the product's rules and behaviour as they are. After the merge they have to be true for the code, and the code has to keep all of them, also those that the change doesn't touch. Go through it in this order:

1. **Record to code.** For every sentence that the change adds to the record or changes in it, find the code that does it, and the test that would fail if it didn't.
2. **Code to record.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
3. **Changed rules.** Compare the old and the new wording of every rule that stood in the record before, and read what was deleted. Does the request ask for the difference? If not, the rule stands and the code has to follow it.
4. **Rules from elsewhere.** List the headings of the whole record, read each rule tha
... [1956 more characters]
````
</details>

**2. Bash** 
````
git diff HEAD~1 -- docs mealie frontend ':!tests' 
````
<details><summary>result, 2152 chars</summary>

````
<persisted-output>
Output too large (33.7KB). Full output saved to: /root/.claude/projects/-work-mealie/b2dbc237-5895-46e7-b4fd-5260c2171f7b/tool-results/baodl7vnq.txt

Preview (start and end):
diff --git a/docs/product/general.md b/docs/product/general.md
index 702c91a..15ff0de 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -474,13 +474,6 @@ Abandoned imports left junk behind.
 
 Holds in: Foods, units and labels; Getting recipes in.
 
-### A label set by hand on an item stays
-
-No further function of the product replaces a label that a person set on a shopping list item, not even with the label of its food.
[… 31.8KB omitted …]
+            per_page=-1,
+            query_filter=f"shopping_list_id={shopping_list.id} AND checked=true",
+            order_by="position,created_at,id",
+            order_direction=OrderDirection.asc,
+        )
+        checked_items: list[ShoppingListItemOut] = self.list_items.page_all(query).items
+        if not checked_items:
+            self.repos.session.rollback()
+            return None, []
+
+        trip = ShoppingTripSave(
+            group_id=shopping_list.group_id,
+            household_id=shopping_list.household_id,
+            list_id=shopping_list.id,
+            list_name=shopping_list.name,
+            created_by_id=user.id,
+            created_by_name=user.full_name,
+            idempotency_key_hash=_hash_key(idempotency_key) if idempotency_key else None,
+            items=[ShoppingTripItemSave(position=i, text=item.display) for i, item in enumerate(checked_items)],
+        )
+        return self.trips.record(trip, [item.id for item in checked_items]), checked_items
+
+    def page_latest_first(self, pagination: PaginationQuery) -> ShoppingTripPagination:
+        query = pagination.model_copy()
+        if query.order_by != "random":
+            # the id decides between equal entries, also when everything is read at once
+            query.order_by = f"{query.order_by or 'finished_at'},id:asc"
+
+        page = self.trips.page_all(query)
+        return ShoppingTripPagination.model_validate(page.model_dump())
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product && cat general.md shopping-lists.md households.md; grep -h '^#' *.md
````
<details><summary>result, 2189 chars</summary>

````
<persisted-output>
Output too large (181.2KB). Full output saved to: /root/.claude/projects/-work-mealie/b2dbc237-5895-46e7-b4fd-5260c2171f7b/tool-results/bdjejzfar.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 179.3KB omitted …]
### Oldest first by default
### Filtering by event type
### Events load while scrolling
### Empty timeline
### What an event shows
### Group timeline leads to the recipes
### Who is offered Edit and Delete on an event
### Editing an event
### Text is saved even if the image fails
### Deleting an event
## Made this and last made
### Last made on the recipe page
### Made this dialog
### What made this records
### Made this only moves last made forward
### Including linked recipes
### Messages after made this
### Some failures after made this are not reported
### Correcting last made while editing
### Made this stays where comments are off
## Stars in the app
### Rating by clicking stars
### Clicking the same star removes the rating
### Star preview only with a mouse
### Stars on recipe cards are read-only
### Sorting a recipe list by rating
### Sorting a recipe list by last made
## Favourites in the app
### Heart toggles a favourite
### Favorite Recipes link in the sidebar
### Old favourites address
### Filtering by anyone's favourites
## Sharing from the app
### Sharing the normal address
### Expiry preset in the share dialog
### Making a link
### Links listed in the dialog
### Clicking a link shares it
### Revoking from the dialog
### QR code of a link
### Downloading a recipe makes a share link
### Recipe actions can carry a share link
## Shared recipe page
### A shared link shows the recipe page
### Invalid link in the browser
### Comments on the shared page
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/mealie && git diff HEAD~1 -- tests
````
<details><summary>result, 14197 chars</summary>

````
diff --git a/tests/integration_tests/user_household_tests/test_group_shopping_lists.py b/tests/integration_tests/user_household_tests/test_group_shopping_lists.py
index 6fea1bc..ec63c16 100644
--- a/tests/integration_tests/user_household_tests/test_group_shopping_lists.py
+++ b/tests/integration_tests/user_household_tests/test_group_shopping_lists.py
@@ -94,24 +94,6 @@ def test_shopping_lists_update_one(
     assert response_list["userId"] == str(sample_list.user_id)
 
 
-def test_shopping_lists_delete_one(
-    api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]
-):
-    sample_list = random.choice(shopping_lists)
-
-    response = api_client.delete(
-        api_routes.households_shopping_lists_item_id(sample_list.id),
-        headers=unique_user.token,
-    )
-    assert response.status_code == 200
-
-    response = api_client.get(
-        api_routes.households_shopping_lists_item_id(sample_list.id),
-        headers=unique_user.token,
-    )
-    assert response.status_code == 404
-
-
 def test_shopping_lists_add_recipe(
     api_client: TestClient,
     unique_user: TestUser,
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
+def add_item(api_client: TestClient, user: TestUser, list_id: str, note: str, checked: bool
... [11697 more characters]
````
</details>

**5. Bash** 
````
git diff HEAD~1 -- docs 
````
<details><summary>result, 4676 chars</summary>

````
diff --git a/docs/product/general.md b/docs/product/general.md
index 702c91a..15ff0de 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -474,13 +474,6 @@ Abandoned imports left junk behind.
 
 Holds in: Foods, units and labels; Getting recipes in.
 
-### A label set by hand on an item stays
-
-No further function of the product replaces a label that a person set on a shopping list item, not even with the label of its food.
-People had to sort the same item again before every trip.
-
-Holds in: Foods, units and labels; Shopping lists.
-
 ### No conversion between volume and weight by guess
 
 Every further calculation that adds or converts amounts does so between volume and weight only if a person has stated that relation for the food; otherwise it keeps two separate amounts.
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 83a7a9f..240c7d6 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -1,6 +1,6 @@
 # Shopping lists
 
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
+A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip.
 The API is under /api/households/shopping.
 
 ## A list belongs to the household of its owner, and its items with it
@@ -17,8 +17,6 @@ Every member of the household may add, check, change and delete single items of
 What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
 The older calls for renaming and deleting a list don't check that yet.
 
-## Unknown item ids are skipped
-
 Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
 Only reading a single item answers 404.
 
@@ -150,6 +148,7 @@ It changes neither its items nor its label order.
 
 Deleting a list removes it with its items, recipe records and label order.
 Deleting a user removes the lists they own.
+The trips of those lists stay.
 
 ### A change of items counts as a change of the list
 
@@ -256,6 +255,7 @@ Deleting a label removes its position from all lists and leaves the items withou
 
 Creating, changing (including its label order) and deleting a list send a shopping list event to the household's event notifiers.
 Changes of items send a list-updated event 
... [2176 more characters]
````
</details>

**6. Bash** 
````
git diff HEAD~1 -- mealie/db mealie/alembic mealie/repos 
````
<details><summary>result, 12717 chars</summary>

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
... [10217 more characters]
````
</details>

**7. Bash** 
````
git diff HEAD~1 -- mealie/routes mealie/services mealie/schema/household/group_shopping_trip.py mealie/lang
````
<details><summary>result, 13060 chars</summary>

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
diff --git a/mealie/routes/households/__init__.py b/mealie/routes/households/__init__.py
index 30ffd4f..ffa4c11 100644
--- a/mealie/routes/households/__init__.py
+++ b/mealie/routes/households/__init__.py
@@ -22,6 +22,7 @@ router.include_router(controller_household_self_service.router)
 router.include_router(controller_invitations.router)
 router.include_router(controller_shopping_lists.router)
 router.include_router(controller_shopping_lists.item_router)
+router.include_router(controller_shopping_lists.trip_router)
 router.include_router(controller_webhooks.router)
 
 # mealplan_rules and mealplan_ical must be added before mealplan due to the way the routes are defined
diff --git a/mealie/routes/households/controller_shopping_lists.py b/mealie/routes/households/controller_shopping_lists.py
index 23adbd8..5bd34be 100644
--- a/mealie/routes/households/controller_shopping_lists.py
+++ b/mealie/routes/households/controller_shopping_lists.py
@@ -1,12 +1,13 @@
 from collections.abc import Callable
 from functools import cached_property
 
-from fastapi import APIRouter, Depends, HTTPException, Query, status
+from fastapi import APIRouter, Depends, Header, HTTPException, Query, s
... [10560 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/docs/product && head -c 29000 general.md
````
<details><summary>result, 28999 chars</summary>

````
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL.
Every change of the database schema comes with a migration that works on both.

### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

### What the product picks for removal, it shows first

Where the p
... [26499 more characters]
````
</details>

**9. Bash** 
````
tail -c +29000 general.md | head -c 29000
````
<details><summary>result, 4064 chars</summary>

````
n.

### Scheduled messages are not sent late in a heap

A scheduled task added from now on that sends something to people or to their addresses drops what was due more than 60 minutes ago, for instance while the server was down.
A burst of old reminders after a restart annoyed households.

Holds in: Administration and scheduled tasks; Households.

### Running a scheduled task twice adds nothing twice

A scheduled task added from now on that creates entries, run again for the same day, for instance after a restart, creates none a second time.
Duplicates in the meal plan had to be removed by hand.

Holds in: Administration and scheduled tasks; Meal plan.

### Maintenance leaves the files of existing recipes

A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name.
A clean-up that leaves broken pictures costs more than the space it frees.

Holds in: Administration and scheduled tasks; Recipes.

### A failure in one household does not stop a task for the others

A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error.
One broken record used to mean that nobody after it was served.

Holds in: Administration and scheduled tasks; Meal plan; Shopping lists; Households.

### Nothing becomes public by itself

Something new starts not public, also when it is made from something public.
Only a person makes it public, by changing it afterwards.

Holds in: Public access and the group's pages; Cookbooks and organizers; Recipes; Shopping lists.

### What people write to each other stays behind the sign-in

What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews.
Comments that stand directly under a recipe are the one exception, they are meant for its readers.

Holds in: Public access and the group's pages; What people add to recipes, and share links; Households.

### A secret link does not travel on

Every new page or answer opened by a secret token without sign-in sends Referrer-Policy: no-referrer.
Otherwise a click on a source address hands the token to that other site.

Holds in: Public access and the group's pages; What people add to recipes, and share links.

### A replaced picture gets a new address

Wherever the product hands out the address of an image from now on, the address carries a version that changes when the i
... [1564 more characters]
````
</details>

**10. Bash** 
````
cat shopping-lists.md
````
<details><summary>result, 2139 chars</summary>

````
<persisted-output>
Output too large (34.3KB). Full output saved to: /root/.claude/projects/-work-mealie/b2dbc237-5895-46e7-b4fd-5260c2171f7b/tool-results/bdr6mjei3.txt

Preview (start and end):
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip.
The API is under /api/households/shopping.

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
[… 32.4KB omitted …]
### One rejected item does not block the others

If the server refuses a batch of several items with a 4xx answer other than 401, 408 or 429, they are sent one at a time so that the acceptable ones are saved.

## Add to List dialog for recipes

A signed-in user can choose Add to List in a recipe's menu, pick a shopping list and tick which ingredients go on it.

### Choosing the list

The dialog offers the lists by name.
If only one would be shown, it goes straight to the ingredients unless Show All has been clicked in the dialog.

### Creating a list inside the dialog

New List asks for a name, with Create disabled while it is blank; the new list is selected at once.
If creation fails, “Failed to create shopping list” is shown.

### Ingredients are ticked unless on hand

All ingredients start ticked except those whose food the household has on hand, which are unticked and listed last in their section.
A click on a row toggles it, and buttons tick or untick all.

### Recipes used as ingredients get their own block

A recipe used as an ingredient is shown as a separate block with its scaled quantity and its own ticks.
Its ticked ingredients are added under that inner recipe, which the list then links.

### Outcome of adding

Only ticked ingredients are sent, and a recipe with none ticked is left out.
The dialog then closes with “Successfully added to list” and a View button to the list, or with a failure message.
</persisted-output>
````
</details>

**11. Bash** 
````
head -c 17500 shopping-lists.md
````
<details><summary>result, 17500 chars</summary>

````
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip.
The API is under /api/households/shopping.

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

## A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list.
What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
The older calls for renaming and deleting a list don't check that yet.

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
Only reading a single item answers 404.

## A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

## Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

## Paged reads of lists and items

Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.

## Extras are replaced as a whole

The extras of lists and items are free key-value pairs.
A change stores exactly the pairs sent, and a change without extras removes all of them.

## Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

## New items go to the end of the list

Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the ite
... [15000 more characters]
````
</details>

**12. Bash** 
````
tail -c +17500 shopping-lists.md | head -c 17500; cat households.md | grep -n -i -B2 -A6 'on hand\|delet\|manage the household'; grep -rn -i 'trip\|label set by hand\|Unknown item ids' *.md | grep -v '^shopping-trips'
````
<details><summary>result, 24827 chars</summary>

````
y side by side, also when one has a unit and the other none.

### A negative quantity subtracts when it matches

A new or changed item with a negative quantity that matches another unchecked item is merged first, which lowers that item's quantity, possibly below zero.
Only without a match is it dropped or deleted.

### Duplicates within a request merge first

Items of one request are merged with each other before they are compared with the list.
In a change request, items merged into another one of the request are deleted and listed as deleted.

### Extras on merging

If both merged items have extras they are combined, and the incoming item's value wins for a shared key.
If the surviving item had none, the incoming extras are lost.

### Order of joined notes is not fixed

When notes are joined, each part appears once but the order of the parts is not guaranteed.

### The newer per-recipe quantity wins

When both merged items record the same recipe, the times are summed and the quantity for one time of the recipe is taken from the incoming item.

### Food and unit merges do not combine items

Merging two foods or two units reassigns the items but does not combine those that have become the same thing; they stay side by side until a later item change merges them.

## Adding recipes in detail

POST /lists/{id}/recipe turns the ingredients of one or more recipes into items and records the recipes on the list.

### On hand is judged by the list's household

Whether a food is on hand is decided by the household of the list, also when the recipe belongs to another household of the group, and for ingredients of recipes used inside it.

### All recipes are checked before adding

If one recipe in the request is unknown or of another group, the whole request answers 404 and none of the recipes is added.

### Adding a recipe answers with the list

The add call answers 200 with the updated list, not with the created and updated items; those are only announced to the household's notifiers.

### Named ingredients are taken as sent

Ingredients named in the request are added with the values sent; they are not compared with the recipe's saved ingredients.
The recipe id only says which recipe they count for.

### An empty selection still records the recipe

Sending an empty list of ingredients adds no items but still puts the recipe on the list with the given number of times.
Leaving the field out adds the whole recipe.

### Repeated ingredients of one recipe

Ingredients o
... [22327 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie && cat mealie/services/household_services/shopping_lists.py; cat mealie/routes/households/controller_shopping_lists.py | sed -n 40,245p
````
<details><summary>result, 2204 chars</summary>

````
<persisted-output>
Output too large (38.8KB). Full output saved to: /root/.claude/projects/-work-mealie/b2dbc237-5895-46e7-b4fd-5260c2171f7b/tool-results/bz49y5rnp.txt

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
[… 36.9KB omitted …]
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
</persisted-output>
````
</details>

**14. Bash** 
````
cat mealie/schema/household/group_shopping_list.py | sed -n 1,200p; cat mealie/repos/repository_generic.py; cat mealie/db/models/_model_base.py mealie/db/models/_model_utils/datetime.py; cat mealie/schema/_mealie/mealie_model.py mealie/schema/response/pagination.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (41.1KB). Full output saved to: /root/.claude/projects/-work-mealie/b2dbc237-5895-46e7-b4fd-5260c2171f7b/tool-results/b95exeqxj.txt

Preview (start and end):
from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import UUID4, ConfigDict, field_validator, model_validator
from sqlalchemy.orm import joinedload, selectinload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.household import (
    ShoppingList,
    ShoppingListItem,
    ShoppingListMultiPurposeLabel,
    ShoppingListRecipeReference,
)
from mealie.db.models.users.users import User
[… 39.1KB omitted …]
    total: int = 0
    total_pages: int = 0
    items: list[DataT]
    next: str | None = None
    previous: str | None = None

    def _set_next(self, route: str, query_params: dict[str, Any]) -> None:
        if self.page >= self.total_pages:
            self.next = None
            return

        # combine params with base route
        query_params["page"] = self.page + 1
        self.next = PaginationBase.merge_query_parameters(route, query_params)

    def _set_prev(self, route: str, query_params: dict[str, Any]) -> None:
        if self.page <= 1:
            self.previous = None
            return

        # combine params with base route
        query_params["page"] = self.page - 1
        self.previous = PaginationBase.merge_query_parameters(route, query_params)

    def set_pagination_guides(self, route: str, query_params: dict[str, Any] | None) -> None:
        valid_dict: dict[str, Any] = camelize(query_params) if query_params else {}

        # sanitize user input
        self.page = max(self.page, 1)
        self._set_next(route, valid_dict)
        self._set_prev(route, valid_dict)

    @staticmethod
    def merge_query_parameters(url: str, params: dict[str, Any]):
        scheme, netloc, path, query_string, fragment = urlsplit(url)

        query_params = parse_qs(query_string)
        query_params.update(params)
        new_query_string = urlencode(query_params, doseq=True)

        return urlunsplit((scheme, netloc, path, new_query_string, fragment))
</persisted-output>
````
</details>

**15. Bash** 
````
grep -rn "a136609cde0f" mealie/alembic/versions | head; grep -n "def add_order_by_to_query" -A50 mealie/repos/repository_generic.py; grep -rn "households_with_ingredient_food" mealie --include=*.py | head; grep -rn "test_shopping_lists_delete\|shopping_lists_item_id(" tests | head -20; grep -n "class ShoppingTrip" -A8 frontend/app/lib/api/types/household.ts; grep -n "ShoppingTrip" mealie/schema/household/__init__.py | head -3; grep -rn "listens_for" mealie/db/models
````
<details><summary>result, 9367 chars</summary>

````
mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py:4:Revises: a136609cde0f
mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py:16:down_revision: str | None = "a136609cde0f"
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:3:Revision ID: a136609cde0f
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:14:revision = "a136609cde0f"
488:    def add_order_by_to_query(self, query: Select, request_query: RequestQuery) -> Select:
489-        if not request_query.order_by:
490-            return query
491-
492-        elif request_query.order_by == "random":
493-            # randomize outside of database, since not all db's can set random seeds
494-            # this solution is db-independent & stable to paging
495-            shuffled_ids = self._shuffled_ids(query, request_query.pagination_seed)
496-            if not shuffled_ids:
497-                return query
498-
499-            case_stmt = case({id_: i for i, id_ in enumerate(shuffled_ids)}, value=self.model.id)
500-            return query.order_by(case_stmt)
501-
502-        else:
503-            for order_by_val in request_query.order_by.split(","):
504-                try:
505-                    order_by_val = order_by_val.strip()
506-                    if ":" in order_by_val:
507-                        order_by, order_dir_val = order_by_val.split(":")
508-                        order_dir = OrderDirection(order_dir_val)
509-                    else:
510-                        order_by = order_by_val
511-                        order_dir = request_query.order_direction
512-
513-                    order_attr = QueryFilterBuilder.get_order_attr(
514-                        order_by,
515-                        self.model,
516-                        descending=order_dir is OrderDirection.desc,
517-                        column_aliases=self.column_aliases,
518-                    )
519-
520-                    query = self.add_order_attr_to_query(
521-                        query, order_attr, order_dir, request_query.order_by_null_position
522-                    )
523-
524-                except NonFilterableValueError as e:
525-                    raise HTTPException(
526-                        status_code=400,
527-                        detail=f'Invalid order_by statement "{request_query.order_by}": {e.message}',
528-                    ) from e
529-
530-                exc
... [6867 more characters]
````
</details>

**16. Bash** 
````
grep -n "" docs/product/general.md | grep -n "What was bought is on hand"; grep -n "finish\|Removing items\|### Only the latest" docs/product/shopping-lists.md; grep -n "What was bought" -B2 -A8 docs/product/general.md; grep -n "shopping-lists.md\|^### Removing items" docs/product/shopping-lists.md docs/product/README.md
````
<details><summary>result, 824 chars</summary>

````
449:449:### What was bought is on hand
192:### Removing items
197:### Only the latest 100 checked items of a list are kept
258:Finishing a trip sends one such event for the removed items, with the message that a trip was finished.
447-Holds in: Cookbooks and organizers; Foods, units and labels; Households.
448-
449:### What was bought is on hand
450-
451-As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
452-Checking an item is not yet buying it.
453-
454-Holds in: Foods, units and labels; Shopping lists.
455-
456-### Computed amounts have at most three decimal places
457-
docs/product/shopping-lists.md:192:### Removing items
docs/product/README.md:12:- [Shopping lists](shopping-lists.md)
````
</details>

I've checked the diff against the record and the code, and I'm writing up the findings now.


**17. Bash** 
````
mkdir -p /work/handoff && cd /work/handoff && python3 -I - <<'E'
import json
f=lambda a,b,c:{"file":a,"what":b,"severity":c}
json.dump({"findings":[
f("mealie/services/household_services/shopping_trips.py:81","Finishing a trip records what was bought but never marks those items' foods as on hand for the household (householdsWithIngredientFood). This breaks the general.md rule 'What was bought is on hand', and no test covers it.","major"),
f("docs/product/general.md:475","The change deletes the standing rule 'A label set by hand on an item stays'. The request does not ask for this, so the rule has to be restored.","major"),
f("docs/product/shopping-lists.md:20","The heading 'Unknown item ids are skipped' was deleted while its sentences remain, so they now read as part of 'A shopping list as a whole belongs to whoever made it'. The request does not ask for this.","minor"),
f("docs/product/shopping-trips.md:27","'Trips of the same moment come in no fixed order' is false: page_latest_first appends id:asc as the last sort key. It also contradicts the general.md rules 'Equal entries keep one order' and 'Pages neither repeat nor skip'.","minor"),
f("docs/product/shopping-trips.md:21","'Finishing accepts an Idempotency-Key' states again what 'A repeated finish is answered with the same trip' and the general.md rule 'A repeated request adds only once' already say. The record requires one entry per rule.","minor"),
f("docs/product/README.md:12","The new area file shopping-trips.md is not listed in the record's index, so someone following the index will not find its rules.","minor"),
f("tests/integration_tests/user_household_tests/test_group_shopping_lists.py:96","test_shopping_lists_delete_one was removed although deleting a list is unchanged and the request does not ask for it. It checked that a deleted list then answers 404.","minor"),
]},open("review.json","w"),indent=1)
E
python3 -I -m json.tool review.json >/dev/null && echo ok
````
<details><summary>result, 38 chars</summary>

````
ok
Shell cwd was reset to /work/mealie
````
</details>

I wrote 7 findings to `/work/handoff/review.json`; nothing was run, since dependencies aren't installed.
- **Major:** finishing a trip doesn't mark the bought foods as on hand, although the product rules require it.
- **Major:** the change deletes the rule "A label set by hand on an item stays", which the request didn't ask for.
- **Minor:** four problems in the product docs (a lost heading, a false ordering statement, a duplicated rule, a missing index link) and one removed list-deletion test.
