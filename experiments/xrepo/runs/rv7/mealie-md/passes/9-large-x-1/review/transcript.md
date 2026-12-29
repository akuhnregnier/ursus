# 9-large-x-1 / review


**1. Bash** 
````
cd /work/mealie; git diff HEAD~1 --stat; ls docs/product; git diff HEAD~1
````
<details><summary>result, 2030 chars</summary>

````
<persisted-output>
Output too large (50.1KB). Full output saved to: /root/.claude/projects/-work-mealie/e5ec824a-578b-4088-b987-899a497c1376/tool-results/bung0dt7x.txt

Preview (first 2KB):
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
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 03ea38c..215cfd7 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -1,6 +1,8 @@
 # Shopping lists
 
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.
...
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie; git diff HEAD~1 -- docs mealie/db mealie/alembic mealie/lang mealie/repos
````
<details><summary>result, 21790 chars</summary>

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
... [19290 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie; git diff HEAD~1 -- mealie/routes mealie/schema mealie/services tests frontend
````
<details><summary>result, 28082 chars</summary>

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
+from mealie.routes._base.perm
... [25582 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; cat docs/product/README.md docs/product/shopping-lists.md
````
<details><summary>result, 2027 chars</summary>

````
<persisted-output>
Output too large (57.7KB). Full output saved to: /root/.claude/projects/-work-mealie/e5ec824a-578b-4088-b987-899a497c1376/tool-results/bek6n7u0r.txt

Preview (first 2KB):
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
# Shopping lists

...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/mealie; grep -n '^#' docs/product/*.md
````
<details><summary>result, 2166 chars</summary>

````
<persisted-output>
Output too large (159.5KB). Full output saved to: /root/.claude/projects/-work-mealie/e5ec824a-578b-4088-b987-899a497c1376/tool-results/b84m5ryum.txt

Preview (first 2KB):
docs/product/README.md:1:# Rules and decisions of the product
docs/product/README.md:18:## How these files work
docs/product/administration-and-scheduled-tasks.md:1:# Administration and scheduled tasks
docs/product/administration-and-scheduled-tasks.md:5:## New files for download are named by their time
docs/product/administration-and-scheduled-tasks.md:9:## What an administrator does to a household is visible there
docs/product/administration-and-scheduled-tasks.md:13:## A backup is made before the installation is overwritten
docs/product/administration-and-scheduled-tasks.md:17:## Only one job on the whole installation runs at a time
docs/product/administration-and-scheduled-tasks.md:21:## Secret settings are shown only as set or not set
docs/product/administration-and-scheduled-tasks.md:25:## The last administrator stays
docs/product/administration-and-scheduled-tasks.md:29:## Connection tests answer within 30 seconds
docs/product/administration-and-scheduled-tasks.md:33:## One bad file does not stop a maintenance action
docs/product/administration-and-scheduled-tasks.md:37:## The list of accounts says why somebody cannot sign in
docs/product/administration-and-scheduled-tasks.md:43:## Scheduled messages are not sent late in a heap
docs/product/administration-and-scheduled-tasks.md:49:## Running a scheduled task twice adds nothing twice
docs/product/administration-and-scheduled-tasks.md:55:## Maintenance leaves the files of existing recipes
docs/product/administration-and-scheduled-tasks.md:61:## A failure in one household does not stop a task for the others
docs/product/administration-and-scheduled-tasks.md:67:## Logs hold no secrets
docs/product/administration-and-scheduled-tasks.md:73:## An expected problem is not a server error
docs/product/administration-and-scheduled-tasks.md:79:## Date-times in answers carry their time zone
docs/product/administration-and-scheduled-tasks.md:85:## Admin pages turn others away
...
</persisted-output>
````
</details>

**6. Read** 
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

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 3205 chars</summary>

````
1	# Rules for the whole product
2	
3	## Groups and households are isolated
4	
5	Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
6	
7	Tests: [test_notifier_update_cannot_move_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py)
8	
9	## Only the en-US texts are edited by hand
10	
11	A new or changed text is added to the en-US locale files only. All other locales are managed through Crowdin and are never modified. Tests do not hardcode non-English translations.
12	
13	## Generated types and exports follow the schemas
14	
15	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation. They are never edited by hand.
16	
17	## Database changes come with migrations for both databases
18	
19	The product runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.
20	
21	## An action that finds nothing to do says so
22	
23	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.
24	
25	## Names have at most 100 characters, texts at most 2000
26	
27	Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
28	
29	## Whoever did something is shown with id and full name
30	
31	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName. Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.
32	
33	## The product numbers a name that is taken
34	
35	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free:
... [705 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_generic.py; cat mealie/schema/response/pagination.py | sed -n 1,80p
````
<details><summary>result, 24396 chars</summary>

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
        
... [21896 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; cat mealie/services/household_services/shopping_lists.py | grep -n -B3 -A25 'def remove_unused_recipe_references'; grep -n 'order_by\|position' mealie/db/models/household/shopping_list.py; grep -n -A30 'def publish_event' mealie/routes/_base/base_controllers.py; grep -n -A45 'def display\|def _format_display\|def post_validate' mealie/schema/household/group_shopping_list.py | head -90; cat mealie/schema/_mealie/mealie_model.py | head -80
````
<details><summary>result, 5293 chars</summary>

````
159-
160-        return to_item.cast(ShoppingListItemUpdate, recipe_references=list(updated_refs.values()))
161-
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
63:    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0, index=True)
140:    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0)
163:        order_by="ShoppingListItem.position",
164:        collection_class=ordering_list("position"),
173:        order_by="ShoppingListMultiPurposeLabel.position",
174:        collection_class=ordering_list("position"),
189:    def publish_event(
190-        self,
191-        event_type: EventTypes,
192-        document_data: EventDocumentDataBase,
193-        group_id: UUID4,
194-        household_id: UUID4 | None,
195-        message: str = "",
196-    ) -> None:
197-        self.event_bus.dispatch(
198-            integration_id=self.integration_id,
199-            group_id=group_id,
200-            household_id=household_id,
201-            event_type=event_type,
202-            document_data=document_data,
203-            message=message,
204-        )
from __future__ import annotations

impo
... [2793 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/docs/product; grep -niE 'shopping|delet[a-z]* (a )?(household|user)|idempot|backup|finish|trip' --exclude=shopping-lists.md *.md | cut -c1-400
````
<details><summary>result, 2211 chars</summary>

````
<persisted-output>
Output too large (30.6KB). Full output saved to: /root/.claude/projects/-work-mealie/e5ec824a-578b-4088-b987-899a497c1376/tool-results/bcpp8wdr4.txt

Preview (first 2KB):
README.md:3:Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.
README.md:12:- [Shopping lists](shopping-lists.md)
administration-and-scheduled-tasks.md:3:Administrators run the installation: accounts, backups, maintenance, e-mail and system information. The application also does recurring work on its own.
administration-and-scheduled-tasks.md:13:## A backup is made before the installation is overwritten
administration-and-scheduled-tasks.md:15:Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing. Administrators only noticed that they had no fresh backup when they needed it.
administration-and-scheduled-tasks.md:19:While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued. People clicked again on a slow button and two jobs worked on the same files.
administration-and-scheduled-tasks.md:65:Applies to: [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md), [Households](households.md).
administration-and-scheduled-tasks.md:89:Applies to: [Site settings page](#site-settings-page), [User management pages](#user-management-pages), [Group and household pages](#group-and-household-pages), [Backups page](#backups-page), [Maintenance page](#maintenance-page), [Developer test pages](#developer-test-pages), [First-time setup wizard](#first-time-setup-wizard).
administration-and-scheduled-tasks.md:95:Applies to: [User management pages](#user-management-pages), [Group and household pages](#group-and-household-pages), [Backups page](#backups-page), [Maintenance page](#maintenance-page).
administration-and-scheduled-tasks.md:99:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
...
</persisted-output>
````
</details>

Checking the rules in the other product files against the new trip code before I write up the findings.


**11. Bash** 
````
cd /work/mealie/docs/product; sed -n 55,80p administration-and-scheduled-tasks.md; grep -niE 'shopping|household is deleted|deleting a (household|user|group)|removes' households.md users-and-signing-in.md foods-units-and-labels.md recipes.md public-access-and-the-group-s-pages.md | cut -c1-300
````
<details><summary>result, 18319 chars</summary>

````
## Maintenance leaves the files of existing recipes

A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name. A clean-up that leaves broken pictures costs more than the space it frees.

Applies to: [Recipes](recipes.md).

## A failure in one household does not stop a task for the others

A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error. One broken record used to mean that nobody after it was served.

Applies to: [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md), [Households](households.md).

## Logs hold no secrets

Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id. People attach their logs to public bug reports.

Applies to: the whole product.

## An expected problem is not a server error

A call added from now on answers a problem that the caller can fix, such as a wrong input or a missing setting, with a 4xx code and a sentence in detail.message, never with 500. A bare server error sent people searching the logs for their own typo.

Applies to: the whole product.

## Date-times in answers carry their time zone

households.md:7:One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
households.md:21:Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).
households.md:25:In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything. Otherwise the answer is 403. Shopping list items are the exception, there everybody may do everything.
households.md:143:Applies to: [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).
households.md:507:### Deleting a household removes its integrations
households.md:509:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.
households.md:831:Delete in a webhook's editor removes it at once, with no confirmation.
househo
... [15819 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/docs/product; sed -n 1,30p households.md; sed -n 130,145p households.md; sed -n 500,515p households.md; sed -n 15,27p public-access-and-the-group-s-pages.md; sed -n 7,30p foods-units-and-labels.md; sed -n 71,80p foods-units-and-labels.md; sed -n 75,90p administration-and-scheduled-tasks.md
````
<details><summary>result, 7119 chars</summary>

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


Applies to: the whole product.

## A refusal names the missing permission

A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need. People didn't know what to ask their household's manager for.

Applies to: the whole product.

## A count matches what one can open

A count added from now on equals the number of entries that the same person gets in the list it stands for. A badge saying 5 above a list of 3 was reported as lost data.

Applies to: [Recipes](recipes.md), [Cookbook
... [4619 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie; grep -rn 'a136609cde0f' mealie/alembic/versions | grep down_revision; grep -rn 'householdsWithIngredientFood\|households_with_ingredient_food' mealie/services/household_services mealie/repos/repository_shopping_trip.py | head; grep -n 'full_name' mealie/db/models/users/users.py mealie/schema/user/user.py | head; grep -n 'def test_finish_needs\|def test_trip_keeps' -A14 tests/integration_tests/user_household_tests/test_shopping_trips.py | head -5; grep -n 'finished_at\|"Finishing\|test_migration\|latest.*revision' mealie/db/init_db.py mealie/db/fixes/*.py | head; grep -n 'finish\|What was bought' -i docs/product/foods-units-and-labels.md; git log --oneline -3; grep -n 'Z\b\|def set_tz\|def fix_hour\|UTC' mealie/schema/_mealie/mealie_model.py | head
````
<details><summary>result, 1886 chars</summary>

````
mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py:16:down_revision: str | None = "a136609cde0f"
mealie/services/household_services/shopping_lists.py:565:        return household.slug in food.households_with_ingredient_food
mealie/db/models/users/users.py:55:    full_name: FilterableColumn[str | None] = mapped_column(String, index=True)
mealie/db/models/users/users.py:143:        self, session: Session, full_name, password, group: str | None = None, household: str | None = None, **kwargs
mealie/db/models/users/users.py:178:            self.username = full_name
mealie/db/models/users/users.py:183:    def update(self, session: Session, full_name, email, group, household, username, **kwargs):
mealie/db/models/users/users.py:185:        self.full_name = full_name
mealie/db/models/users/users.py:204:            self.username = full_name
mealie/schema/user/user.py:117:    full_name: str | None = None
mealie/schema/user/user.py:171:    full_name: str
mealie/schema/user/user.py:201:    full_name: str
89:def test_finish_needs_the_owner_or_a_household_manager(
90-    api_client: TestClient, unique_user: TestUser, unprivileged_user: TestUser
91-):
92-    own_list_id = create_list(api_client, unprivileged_user)
93-    add_item(api_client, unprivileged_user, own_list_id, "milk", True)
mealie/db/init_db.py:53:# Adapted from https://alembic.sqlalchemy.org/en/latest/cookbook.html#test-current-database-revision-is-at-head-s
11:## What was bought is on hand
8130902 Finishing a shopping trip
984795b Main
6:from datetime import UTC, datetime
86:    def fix_hour_only_tz[T: BaseModel](cls, data: T) -> T:
105:    def set_tz_info(self) -> Self:
107:        Adds UTC timezone information to all datetimes in the model.
108:        The server stores everything in UTC without timezone info.
115:                setattr(self, field, val.replace(tzinfo=UTC))
````
</details>

**14. Bash** 
````
cd /work/mealie; grep -n 'def may_finish\|created_by_name=\|def finish\|return self.trips.record' mealie/services/household_services/shopping_trips.py; grep -n 'def test_trip_keeps\|def test_repeated' tests/integration_tests/user_household_tests/test_shopping_trips.py
mkdir -p /work/handoff; python3 -I - <<'E'
import json
s="mealie/services/household_services/shopping_trips.py"
t="tests/integration_tests/user_household_tests/test_shopping_trips.py"
def n(f,pat):
    return next(i for i,l in enumerate(open("/work/mealie/"+f),1) if pat in l)
F=[
(f"{s}:{n(s,'def may_finish')}","Any household member can finish (empty out) somebody else's list: may_finish only compares households, which get_one already guarantees, so the 403 is unreachable. This breaks the standing rule that what is done to a list as a whole takes its owner or a household manager; the change added 'Finishing a trip is open to every member' (docs/product/shopping-lists.md:15) although the request doesn't ask for it, so remove that sentence, enforce the rule and test the 403.","major"),
(f"{s}:{n(s,'return self.trips.record')}","Finishing does not mark the bought foods as on hand for the household. docs/product/foods-units-and-labels.md 'What was bought is on hand' (applies to Shopping lists) requires adding the household to householdsWithIngredientFood, keeping the households already there; no test covers it.","major"),
(f"{s}:{n(s,'created_by_name=')}","createdBy.fullName falls back to user.username when full_name is empty, showing the login name to the whole household. docs/product/general.md 'Whoever did something is shown with id and full name' says never the username.","major"),
(f"{t}:{n(t,'def test_trip_keeps')}","test_trip_keeps_its_wording renames and deletes nothing (no list, food, unit or person), so it would still pass if trips followed later changes or were deleted with the list. The record cites it for both 'A trip keeps the wording of its day' and 'trips of those lists stay'.","minor"),
]
json.dump({"findings":[dict(file=a,what=b,severity=c) for a,b,c in F]},open("/work/handoff/review.json","w"),indent=1)
E
python3 -I -m json.tool /work/handoff/review.json >/dev/null && echo ok
````
<details><summary>result, 441 chars</summary>

````
40:    def may_finish(shopping_list: ShoppingListOut, user: PrivateUser) -> bool:
46:    def finish(
77:            created_by_name=user.full_name or user.username,
81:        return self.trips.record(trip, [item.id for item in checked_items]), checked_items
122:def test_trip_keeps_its_wording(api_client: TestClient, unique_user: TestUser):
132:def test_repeated_finish_adds_only_one_trip(api_client: TestClient, unique_user: TestUser):
ok
````
</details>

I found three major problems and one minor one; the details are in `/work/handoff/review.json`. I didn't run any code or tests.
1. **Major:** any household member can finish someone else's list, because the change added an exception to the owner-or-manager rule that the request doesn't ask for.
2. **Major:** bought foods aren't marked as on hand, which the existing "What was bought is on hand" rule requires.
3. **Major:** `createdBy.fullName` falls back to the username when the full name is empty, which the general rules forbid.
4. **Minor:** `test_trip_keeps_its_wording` renames and deletes nothing, so it can't catch a trip changing afterwards.
