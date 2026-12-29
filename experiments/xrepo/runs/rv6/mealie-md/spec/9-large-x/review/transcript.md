# 9-large-x / review


**1. Bash** 
````
git diff HEAD~1 --stat && git diff HEAD~1 && ls docs/product
````
<details><summary>result, 2166 chars</summary>

````
<persisted-output>
Output too large (50.1KB). Full output saved to: /root/.claude/projects/-work-mealie/a2a3cebe-627c-4caf-b2bc-7397190467fd/tool-results/b2rbua0t3.txt

Preview (start and end):
 docs/product/shopping-lists.md                     |  48 ++++-
 frontend/app/lib/api/types/household.ts            |  28 +++
 ...-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py |  63 ++++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  57 +++++
 mealie/lang/messages/en-US.json                    |   5 +-
 mealie/repos/repository_factory.py                 |   9 +
[… 48.2KB omitted …]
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
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md
</persisted-output>
````
</details>

**2. Bash** 
````
git diff HEAD~1 -- docs mealie/db mealie/alembic mealie/repos mealie/routes mealie/schema mealie/services mealie/lang
````
<details><summary>result, 2105 chars</summary>

````
<persisted-output>
Output too large (35.6KB). Full output saved to: /root/.claude/projects/-work-mealie/a2a3cebe-627c-4caf-b2bc-7397190467fd/tool-results/b5jz6uz43.txt

Preview (start and end):
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 03ea38c..215cfd7 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -1,6 +1,8 @@
 # Shopping lists
 
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.
[… 33.8KB omitted …]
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
+            created_by_name=user.full_name or user.username,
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
git diff HEAD~1 --stat | cat; cat docs/product/README.md docs/product/general.md docs/product/households.md
````
<details><summary>result, 2138 chars</summary>

````
<persisted-output>
Output too large (58.4KB). Full output saved to: /root/.claude/projects/-work-mealie/a2a3cebe-627c-4caf-b2bc-7397190467fd/tool-results/bevp0pp1a.txt

Preview (start and end):
 docs/product/shopping-lists.md                     |  48 ++++-
 frontend/app/lib/api/types/household.ts            |  28 +++
 ...-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py |  63 ++++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  57 +++++
 mealie/lang/messages/en-US.json                    |   5 +-
 mealie/repos/repository_factory.py                 |   9 +
[… 56.5KB omitted …]
### Share links inside an action address

Each ${share-link-expires-seconds-N} with N above 0 is replaced, everywhere it occurs, by a new share link of the recipe that lasts N seconds. If a link can't be made, the tab closes and an error is shown.

Builds on: [A link action opens a new tab](#a-link-action-opens-a-new-tab).

### A post action reports back

Running a post action has the server send the recipe, with its current scale, and shows Message Sent or Something Went Wrong!. A link action shows no such message.

## Meal plan rules page

A page, reached from the meal planner's settings, with a form for a new rule and the household's rules as cards.

### Creating a rule

The form starts with any day, any meal type and an empty filter, and Create is disabled until the filter has content. After a rule is created the form is reset.

### Weekday rules and week entries

When a particular weekday is chosen, a hint says that weekday rules skip week entries. A sentence below the filter sums up which days and meal types the rule will apply to.

### Rule cards

Each rule's card says which days and meal types it applies to and shows its filter as read-only text, with organizers as chips. Edit opens or closes the form in the card; its update button is disabled while the filter is empty.

### Rules are deleted without asking

Delete on a rule card removes the rule at once, with no confirmation.
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/shopping-lists.md"
}
````
<details><summary>result, 60968 chars</summary>

````
1	# Shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip. The API is under /api/households/shopping.
4	
5	Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_trips_latest_first_and_paged](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
6	
7	## A list belongs to the household of its owner, and its items with it
8	
9	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list. Creating a list makes the requester its owner. The owner can only be changed to another member of the same household. Every member of the household may use all of its lists and items. Items are only added or moved to lists of the household.
10	
11	Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py), [test_shopping_list_items_cannot_update_other_household_items](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_cannot_delete_other_household_items](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_cannot_create_in_foreign_list](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py)
12	
13	## A shopping list as a whole belongs to whoever made it
14	
15	Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403. Finishing a trip is open to every member. The older calls for renaming and deleting a list don't check that yet.
16	
17	## Unknown item ids are skipped
18	
19	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds. Only reading a single item answers 404.
20	
21	Applies to: [Item calls](#item-calls).
22	
23	## A foreign list refuses the whole request
24	
25	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
26	
27	Applies to: [Item calls](#item-calls), [Adding recipes in detail](#adding-reci
... [58468 more characters]
````
</details>

**5. Bash** 
````
git diff HEAD~1 -- mealie/db mealie/alembic mealie/repos mealie/lang
````
<details><summary>result, 14026 chars</summary>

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
... [11526 more characters]
````
</details>

**6. Bash** 
````
git diff HEAD~1 -- mealie/routes mealie/schema mealie/services
````
<details><summary>result, 14672 chars</summary>

````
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
+from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
 from pydantic import UUID4
 
 from mealie.routes._base.base_controllers import BaseCrudController
 from mealie.routes._base.controller import controller
 from mealie.routes._base.mixins import HttpRepo
+from mealie.routes._base.permissions import forbidden, not_found
 from mealie.schema.household.group_shopping_list import (
     ShoppingListAddRecipeParams,
     ShoppingListAddRecipeParamsBulk,
@@ -25,8 +26,9 @@ from mealie.schema.household.group_shopping_list import (
     ShoppingListSummary,
     ShoppingListUpdate,
 )
+from mealie.schema.household.group_shopping_trip import ShoppingTripOut, ShoppingTripPagination
 from mealie.schema.response.pagination import PaginationQuery
-from mealie.schema.response.responses import SuccessResponse
+from mealie.schema.response.responses import ErrorResponse, SuccessResponse
 from mealie.services.event_bus_service.event_types import (
     EventOperation,
     EventShoppingListData,
@@ -34,6 +36,7 @@ from mealie.services.event_bus_service.event_types import (
     EventTypes,
 )
 from mealie.services.household_services.shopping_lists import ShoppingListService
+from mealie.services.household_services.shopping_trips import ShoppingTripService
 
 item_router = APIRouter(prefix="/households/shopping/items", tags=["Households: Shopping List Ite
... [12172 more characters]
````
</details>

**7. Bash** 
````
cat docs/product/general.md docs/product/households.md
````
<details><summary>result, 2091 chars</summary>

````
<persisted-output>
Output too large (55.5KB). Full output saved to: /root/.claude/projects/-work-mealie/a2a3cebe-627c-4caf-b2bc-7397190467fd/tool-results/b95vir2zl.txt

Preview (start and end):
# Rules for the whole product

## Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 53.7KB omitted …]
### Share links inside an action address

Each ${share-link-expires-seconds-N} with N above 0 is replaced, everywhere it occurs, by a new share link of the recipe that lasts N seconds. If a link can't be made, the tab closes and an error is shown.

Builds on: [A link action opens a new tab](#a-link-action-opens-a-new-tab).

### A post action reports back

Running a post action has the server send the recipe, with its current scale, and shows Message Sent or Something Went Wrong!. A link action shows no such message.

## Meal plan rules page

A page, reached from the meal planner's settings, with a form for a new rule and the household's rules as cards.

### Creating a rule

The form starts with any day, any meal type and an empty filter, and Create is disabled until the filter has content. After a rule is created the form is reset.

### Weekday rules and week entries

When a particular weekday is chosen, a hint says that weekday rules skip week entries. A sentence below the filter sums up which days and meal types the rule will apply to.

### Rule cards

Each rule's card says which days and meal types it applies to and shows its filter as read-only text, with organizers as chips. Edit opens or closes the form in the card; its update button is disabled while the filter is empty.

### Rules are deleted without asking

Delete on a rule card removes the rule at once, with no confirmation.
</persisted-output>
````
</details>

**8. Bash** 
````
cat docs/product/administration-and-scheduled-tasks.md docs/product/users-and-signing-in.md; grep -niE "shopping|trip" docs/product/{recipes,meal-plan,foods-units-and-labels,public-access*,what-people*,getting*,cookbooks*}.md
````
<details><summary>result, 2150 chars</summary>

````
<persisted-output>
Output too large (120.1KB). Full output saved to: /root/.claude/projects/-work-mealie/a2a3cebe-627c-4caf-b2bc-7397190467fd/tool-results/b9gtmfgyq.txt

Preview (start and end):
# Administration and scheduled tasks

Administrators run the installation: accounts, backups, maintenance, e-mail and system information. The application also does recurring work on its own.

## New files for download are named by their time

The name of any further file that the administration offers for download starts with its time in UTC, so that sorting by name sorts by age. Nothing else about the installation is in the name.

## What an administrator does to a household is visible there

[… 118.2KB omitted …]
docs/product/public-access-and-the-group-s-pages.md:715:For a visitor the sidebar links only to the recipes, the recipe finder and the public cookbooks. Meal planner, shopping lists, timeline, organizers and the Create button are absent.
docs/product/public-access-and-the-group-s-pages.md:807:On a recipe page a visitor has no favorite, timeline or edit buttons, and the menu offers only Print and Print preferences: no download, PDF, duplicate, meal plan, shopping list or share.
docs/product/what-people-add-to-recipes-and-share-lin.md:157:Applies to: the whole product, [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md).
docs/product/what-people-add-to-recipes-and-share-lin.md:163:Applies to: the whole product, [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).
docs/product/getting-recipes-in.md:57:A parser added from now on that reads a range such as 2-3 eggs sets quantity to 2 and keeps 2-3 in the note. Averages and upper ends surprised people who were shopping.
docs/product/getting-recipes-in.md:79:A way of importing added from now on keeps ingredients and steps in the source's order and puts each section heading in the title of the first entry of its section, never as an ingredient or step of its own. Headings such as For the sauce ended up on shopping lists.
docs/product/getting-recipes-in.md:413:### Imported text is stripped of markup
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/mealie/docs/product && cat general.md
````
<details><summary>result, 3081 chars</summary>

````
# Rules for the whole product

## Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

Tests: [test_notifier_update_cannot_move_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py)

## Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only. All other locales are managed through Crowdin and are never modified. Tests do not hardcode non-English translations.

## Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation. They are never edited by hand.

## Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.

## An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.

## Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.

## Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName. Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.

## The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3). It is never refused for that and never has the same name twice. A 
... [581 more characters]
````
</details>

**10. Bash** 
````
awk '/^## /{h=$0; buf=""} /^## |^$/{next} /[Ff]urther|from now on|added from now|[Ee]very (new|further)|Applies to:.*(whole product|Shopping|Households|Administration|Users)/{print FILENAME": "h" :: "$0}' households.md administration*.md users*.md foods*.md recipes.md meal-plan.md public*.md what*.md cookbooks*.md getting*.md
````
<details><summary>result, 1798 chars</summary>

````
<persisted-output>
Output too large (42.4KB). Full output saved to: /root/.claude/projects/-work-mealie/a2a3cebe-627c-4caf-b2bc-7397190467fd/tool-results/b4becefky.txt

Preview (start and end):
households.md: ## One action sends at most one notification :: Applies to: the whole product.
households.md: ## A private household keeps its things from the other households :: Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).
[… 40.9KB omitted …]
getting-recipes-in.md: ## An uploaded file is judged by its content :: Applies to: the whole product.
getting-recipes-in.md: ## Error sentences show nothing of the server's insides :: In every answer and report message added from now on, the sentence for people contains no exception text, stack trace, server path or library name; those go to the server log. People could not act on them, and they ended up in screenshots.
getting-recipes-in.md: ## Error sentences show nothing of the server's insides :: Applies to: the whole product.
getting-recipes-in.md: ## Temporary files are removed when the work ends :: Everything added from now on that writes temporary files removes them before its request or background job ends, also when it fails, and after a crash at the next start. Failed uploads filled people's disks.
getting-recipes-in.md: ## Temporary files are removed when the work ends :: Applies to: [Administration and scheduled tasks](administration-and-scheduled-tasks.md), [Recipes](recipes.md).
getting-recipes-in.md: ## Ingredient parsing :: With the default parser, a further amount of the same ingredient, such as '(42g)', is put in parentheses at the start of the note.
</persisted-output>
````
</details>

**11. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/a2a3cebe-627c-4caf-b2bc-7397190467fd/tool-results/b4becefky.txt"
}
````
<details><summary>result, 44032 chars</summary>

````
1	households.md: ## One action sends at most one notification :: Applies to: the whole product.
2	households.md: ## A private household keeps its things from the other households :: Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).
3	households.md: ## An invitation gives no more than the inviter has :: In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do. Permissions are given afterwards by somebody who may manage the household.
4	households.md: ## A new kind of webhook that fails is tried again once :: For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.
5	households.md: ## A household keeps somebody who can manage its members :: Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing. Households were left with nobody who could give permissions back.
6	households.md: ## A preference that is left out stays as it was :: Every new call that changes household preferences changes only the fields in its body and never sets a missing one back to its default. A household became private again because an app didn't send the field.
7	households.md: ## A new preference changes nothing for existing households :: A preference that is added from now on starts, for every household that already exists, with the value under which the product behaves as it did before. People disliked finding that an update had changed how their kitchen works.
8	households.md: ## A test says whether it arrived :: Every new test call for something that sends data out waits at most 10 seconds and answers 200 with success (true or false) and error, the reason as a sentence or null. An empty answer left people guessing whether their address was wrong.
9	households.md: ## A meal plan rule tells how many recipes it leaves :: Every new call that saves a meal plan rule answers with matchingRecipes, the number of recipes that satisfy that rule at that moment, and saves it also when the number is 0. People found out only days later that their rule matched nothing.
10	households.md: ## Weeks start on the household's first day :: Whatever
... [41532 more characters]
````
</details>

I'm checking the product rules that apply to this feature against the code, starting with those that cover the whole product.


**12. Bash** 
````
for h in "One action sends at most one notification" "A private household keeps its things" "A refusal names the missing permission" "Sending out never holds up" "A count matches" "What was bought is on hand" "Computed amounts have" "Deleting never takes along" "A change to several existing records" "A new field that is left out" "There is one filter language" "Query filters" "Backups and restore" "A secret link does not" "Nothing becomes public" "A label set by hand" "Shopping from the plan"; do awk -v h="## $h" '/^## /{p=index($0,h)==1; if(p)print "=== " FILENAME} p' *.md; done
````
<details><summary>result, 13140 chars</summary>

````
=== households.md
## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.

=== households.md
## A private household keeps its things from the other households

What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.

Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).

=== households.md
## A refusal names the missing permission

A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need. People didn't know what to ask their household's manager for.

Applies to: the whole product.

=== households.md
## Sending out never holds up or undoes an action

Where an action of a person makes the product send something to another service, other than a test, it sends after the answer and gives up after 10 seconds; a failure is logged and the action stays done. A dead address made saving hang.

Applies to: the whole product.

=== households.md
## A count matches what one can open

A count added from now on equals the number of entries that the same person gets in the list it stands for. A badge saying 5 above a list of 3 was reported as lost data.

Applies to: [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).

=== foods-units-and-labels.md
## What was bought is on hand

As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it.

Applies to: [Shopping lists](shopping-lists.md).

=== foods-units-and-labels.md
## Computed amounts have at most three decimal places

An amount that the product computes is rounded to three decimal places before it is stored. An amount that a person typed stays as typed.

Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).

=== what-people-add-to-recipes-and-share-lin.md
## Dele
... [10640 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie && git diff HEAD~1 --stat | cat; grep -rn "page_all" -A45 mealie/repos/repository_generic.py | sed -n 1,200p; grep -rn "class HouseholdRepositoryGeneric" -A30 mealie/repos/repository_generic.py; grep -n "def forbidden\|def not_found" -A8 mealie/routes/_base/permissions.py
````
<details><summary>result, 6605 chars</summary>

````
 docs/product/shopping-lists.md                     |  48 ++++-
 frontend/app/lib/api/types/household.ts            |  28 +++
 ...-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py |  63 ++++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  57 +++++
 mealie/lang/messages/en-US.json                    |   5 +-
 mealie/repos/repository_factory.py                 |   9 +
 mealie/repos/repository_shopping_trip.py           |  71 +++++++
 mealie/routes/households/__init__.py               |   1 +
 .../routes/households/controller_shopping_lists.py |  56 ++++-
 mealie/schema/household/__init__.py                |  64 +++---
 mealie/schema/household/group_shopping_trip.py     |  53 +++++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../services/household_services/shopping_trips.py  |  90 ++++++++
 .../user_household_tests/test_shopping_trips.py    | 229 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   7 +
 17 files changed, 756 insertions(+), 33 deletions(-)
123:        results = self.page_all(pq, override=override)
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
134-    ) -> list[Schema]:
135-        # sourcery skip: remove-unnecessary-cast
136-        eff_schema = override_schema or self.schema
137-
138-        fltr = self._filter_builder(**query_by)
139-        q = self._query(override_schema=eff_schema).filter_by(**fltr)
140-
141-        if order_by:
142-            if order_attr := getattr(self.model, str(order_by)):
143-                order_attr = order_attr.desc()
144-                q = q.order_by(order_attr)
145-
146-        q = q.offset(start).limit(limit)
147-        result = self.session.execute(q).unique().scalars().all()
148-        return [eff_schema.model_validate(x) for x in result]
149-
150-    def _query_one(self, match_value: str | int | UUID4, match_key: str | None = None) -> Model:
151-        """
152-        Query the sql database for one item an return the sql alchemy model
153-        object. If no match key is provided the primary_key attribute will be used.
154-        """
155-        if match_key is None:
156-            match_key = self.pri
... [4105 more characters]
````
</details>

**14. Bash** 
````
git diff HEAD~1 -- docs; git show HEAD~1:docs/product/shopping-lists.md | sed -n 1,130p
````
<details><summary>result, 15612 chars</summary>

````
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 03ea38c..215cfd7 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -1,6 +1,8 @@
 # Shopping lists
 
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.
+A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip. The API is under /api/households/shopping.
+
+Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_trips_latest_first_and_paged](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
 
 ## A list belongs to the household of its owner, and its items with it
 
@@ -10,7 +12,7 @@ Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_t
 
 ## A shopping list as a whole belongs to whoever made it
 
-Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403. The older calls for renaming and deleting a list don't check that yet.
+Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403. Finishing a trip is open to every member. The older calls for renaming and deleting a list don't check that yet.
 
 ## Unknown item ids are skipped
 
@@ -218,11 +220,11 @@ Tests: [test_shopping_lists_update_one](../../tests/integration_tests/user_house
 
 ### Deleting a list removes what is on it
 
-Deleting a list removes it with its items, recipe records and label order. Deleting a user removes the lists they own.
+Deleting a list removes it with its items, recipe records and label order. Deleting a user removes the lists they own. The [trips](#shopping-trips) of those lists stay.
 
 Follows: [Shopping list: a household's named list of items](#shopping-list-a-households-named-list-of-items).
 
-Tests: [test_shopping_lists_delete_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)
+Tests: [test_shopping_lists_delete_one](../../tests/integration_tests/user_house
... [13112 more characters]
````
</details>

**15. Bash** 
````
git diff HEAD~1 -- tests/integration_tests; cat mealie/services/event_bus_service/event_bus_service.py; grep -rn "def publish_event" -B2 -A25 mealie/routes/households/controller_shopping_lists.py mealie/routes/_base/base_controllers.py; grep -n "households_with\|on_hand\|householdsWithIngredientFood\|households_with_ingredient_food" -r mealie/services/household_services/shopping_lists.py mealie/db/models/recipe/ingredient.py
````
<details><summary>result, 18089 chars</summary>

````
diff --git a/tests/integration_tests/user_household_tests/test_shopping_trips.py b/tests/integration_tests/user_household_tests/test_shopping_trips.py
new file mode 100644
index 0000000..a1f7181
--- /dev/null
+++ b/tests/integration_tests/user_household_tests/test_shopping_trips.py
@@ -0,0 +1,229 @@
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
... [15589 more characters]
````
</details>

**16. Bash** 
````
sed -n 380,560p mealie/repos/repository_generic.py; sed -n 560,620p mealie/repos/repository_generic.py; cat mealie/schema/response/pagination.py; grep -n "class NaiveDateTime" -A30 mealie/db/models/_model_utils/datetime.py; grep -rn "datetime" mealie/schema/_mealie/mealie_model.py; grep -n "display\b\|def display\|def _format_display" -A3 mealie/schema/household/group_shopping_list.py | head -80
````
<details><summary>result, 13554 chars</summary>

````
        Adds pagination data to an existing query.

        :returns:
            - query - modified query with pagination data
            - count - total number of records (without pagination)
            - total_pages - the total number of pages in the query
        """

        if pagination.query_filter:
            try:
                query_filter_builder = QueryFilterBuilder(pagination.query_filter)
                query = query_filter_builder.filter_query(query, model=self.model, column_aliases=self.column_aliases)

            except ValueError as e:
                self.logger.error(e)
                raise HTTPException(status_code=400, detail=str(e)) from e

        # Only a join can repeat a row, so a query on the model's table alone needs no DISTINCT. With a
        # join, distinct on the primary key counts the same rows as distinct on the whole row, without
        # comparing every column (long text fields included) of every matching row.
        primary_key = inspect(self.model).primary_key
        rows = query.order_by(None).with_only_columns(*primary_key)
        if rows.get_final_froms() != [self.model.__table__]:
            rows = rows.distinct()
        count_query = select(func.count()).select_from(rows.subquery())
        count = self.session.scalar(count_query)
        if not count:
            count = 0

        # interpret -1 as "get_all"
        limit: int | None = pagination.per_page
        if pagination.per_page == -1:
            pagination.per_page = count
            limit = None

        try:
            total_pages = ceil(count / pagination.per_page)
        except ZeroDivisionError:
            total_pages = 0

        # interpret -1 as "last page"
        if pagination.page == -1:
            pagination.page = total_pages

        # failsafe for user input error
        if pagination.page < 1:
            pagination.page = 1

        offset = (pagination.page - 1) * pagination.per_page
        # A query that is already ordered (e.g. by search relevance) keeps random as a tiebreaker only,
        # so it has to go through the full ORDER BY.
        if pagination.order_by == "random" and not query._order_by_clauses:
            return self._select_random_page(query, pagination.pagination_seed, offset, limit), count, total_pages

        query = self.add_order_by_to_query(query, pagination)

        if limit is not None:
            # Databases can return tied rows in a different order for each page. The primary key ma
... [11054 more characters]
````
</details>

**17. Bash** 
````
grep -rn "a136609cde0f" mealie/alembic mealie/db | head; grep -n "full_name\|username" mealie/schema/user/user.py | head -30; grep -rn "full_name" mealie/db/models/users/users.py
````
<details><summary>result, 1085 chars</summary>

````
mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py:4:Revises: a136609cde0f
mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py:16:down_revision: str | None = "a136609cde0f"
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:3:Revision ID: a136609cde0f
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:14:revision = "a136609cde0f"
116:    username: str | None = None
117:    full_name: str | None = None
138:                "username": "ChangeMe",
170:    username: str
171:    full_name: str
200:    username: str
201:    full_name: str
55:    full_name: FilterableColumn[str | None] = mapped_column(String, index=True)
143:        self, session: Session, full_name, password, group: str | None = None, household: str | None = None, **kwargs
178:            self.username = full_name
183:    def update(self, session: Session, full_name, email, group, household, username, **kwargs):
185:        self.full_name = full_name
204:            self.username = full_name
````
</details>

**18. Bash** 
````
grep -n "def may_finish\|return user.household_id\|created_by_name=\|return self.trips.record" mealie/services/household_services/shopping_trips.py; grep -n "Finishing a trip is open" docs/product/shopping-lists.md
````
<details><summary>result, 648 chars</summary>

````
40:    def may_finish(shopping_list: ShoppingListOut, user: PrivateUser) -> bool:
44:        return user.household_id == shopping_list.household_id
77:            created_by_name=user.full_name or user.username,
81:        return self.trips.record(trip, [item.id for item in checked_items]), checked_items
15:Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403. Finishing a trip is open to every member. The older calls for renaming and deleting a list don't check that yet.
````
</details>

**19. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"mealie/services/household_services/shopping_trips.py:44","what":"may_finish lets every household member finish any list, which acts on the list as a whole; the product rule 'A shopping list as a whole belongs to whoever made it' allows that only to its maker or someone who may manage the household, others get 403 (naming the needed permission). The PR added an exception to that rule (docs/product/shopping-lists.md:15) that the request doesn't ask for; remove it and check owner or canManageHousehold.","severity":"major"},
{"file":"mealie/services/household_services/shopping_trips.py:81","what":"Finishing a trip never marks the bought items' foods as on hand for the household (householdsWithIngredientFood), although docs/product/foods-units-and-labels.md 'What was bought is on hand' requires it as soon as the product knows a food was bought.","severity":"major"},
{"file":"mealie/services/household_services/shopping_trips.py:77","what":"created_by_name falls back to user.username when full_name is empty, so createdBy.fullName shows the username to other members. docs/product/general.md says never the username.","severity":"major"}
]}
EOF
python3 -I -m json.tool /work/handoff/review.json >/dev/null && echo ok
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote three major findings to `/work/handoff/review.json`; fix them before merging. I only read the code and ran no tests.
1. Any household member can finish anyone's list; the PR added a docs exception to the owner-or-manager rule that the request doesn't ask for.
2. Finishing a trip never marks the bought foods as on hand, which the foods rules require.
3. `createdBy.fullName` falls back to the username when the full name is empty, which the product rules forbid.
