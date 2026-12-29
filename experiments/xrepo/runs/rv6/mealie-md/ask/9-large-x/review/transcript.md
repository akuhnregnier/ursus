# 9-large-x / review


**1. Bash** 
````
git log --oneline -3 && git diff HEAD~1 --stat && git diff HEAD~1; ls /work/handoff
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (49.9KB). Full output saved to: /root/.claude/projects/-work-mealie/50d9546e-2a60-4ee5-833e-7b0bc173cd40/tool-results/bbbydaiet.txt

Preview (start and end):
8130902 Finishing a shopping trip
984795b Main
 docs/product/shopping-lists.md                     |  48 ++++-
 frontend/app/lib/api/types/household.ts            |  28 +++
 ...-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py |  63 ++++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  57 +++++
 mealie/lang/messages/en-US.json                    |   5 +-
[… 47.9KB omitted …]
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

**2. Bash** 
````
git diff HEAD~1 --stat; git diff HEAD~1 -- docs mealie frontend
````

**3. Bash** 
````
git diff HEAD~1 -- tests
````
<details><summary>result, 12339 chars</summary>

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
... [9839 more characters]
````
</details>
<details><summary>result, 2218 chars</summary>

````
<persisted-output>
Output too large (37.8KB). Full output saved to: /root/.claude/projects/-work-mealie/50d9546e-2a60-4ee5-833e-7b0bc173cd40/tool-results/b3ctww3vh.txt

Preview (start and end):
 docs/product/shopping-lists.md                     |  48 ++++-
 frontend/app/lib/api/types/household.ts            |  28 +++
 ...-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py |  63 ++++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  57 +++++
 mealie/lang/messages/en-US.json                    |   5 +-
 mealie/repos/repository_factory.py                 |   9 +
[… 35.8KB omitted …]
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

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/50d9546e-2a60-4ee5-833e-7b0bc173cd40/tool-results/b3ctww3vh.txt"
}
````
<details><summary>result, 41930 chars</summary>

````
1	 docs/product/shopping-lists.md                     |  48 ++++-
2	 frontend/app/lib/api/types/household.ts            |  28 +++
3	 ...-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py |  63 ++++++
4	 mealie/db/models/household/__init__.py             |   3 +
5	 mealie/db/models/household/household.py            |   4 +
6	 mealie/db/models/household/shopping_trip.py        |  57 +++++
7	 mealie/lang/messages/en-US.json                    |   5 +-
8	 mealie/repos/repository_factory.py                 |   9 +
9	 mealie/repos/repository_shopping_trip.py           |  71 +++++++
10	 mealie/routes/households/__init__.py               |   1 +
11	 .../routes/households/controller_shopping_lists.py |  56 ++++-
12	 mealie/schema/household/__init__.py                |  64 +++---
13	 mealie/schema/household/group_shopping_trip.py     |  53 +++++
14	 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
15	 .../services/household_services/shopping_trips.py  |  90 ++++++++
16	 .../user_household_tests/test_shopping_trips.py    | 229 +++++++++++++++++++++
17	 tests/utils/api_routes/__init__.py                 |   7 +
18	 17 files changed, 756 insertions(+), 33 deletions(-)
19	diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
20	index 03ea38c..215cfd7 100644
21	--- a/docs/product/shopping-lists.md
22	+++ b/docs/product/shopping-lists.md
23	@@ -1,6 +1,8 @@
24	 # Shopping lists
25	 
26	-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.
27	+A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip. The API is under /api/households/shopping.
28	+
29	+Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_trips_latest_first_and_paged](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
30	 
31	 ## A list belongs to the household of its owner, and its items with it
32	 
33	@@ -10,7 +12,7 @@ Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_t
34	 
35	 ## A shopping list as a whole belongs to whoever made it
36	 
37	-Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the hou
... [39430 more characters]
````
</details>

**5. Bash** 
````
cat docs/product/shopping-lists.md; ls docs/product; cat mealie/routes/households/controller_shopping_lists.py
````
<details><summary>result, 2178 chars</summary>

````
<persisted-output>
Output too large (70.8KB). Full output saved to: /root/.claude/projects/-work-mealie/50d9546e-2a60-4ee5-833e-7b0bc173cd40/tool-results/bonp7731y.txt

Preview (start and end):
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip. The API is under /api/households/shopping.

Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_trips_latest_first_and_paged](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)

[… 68.9KB omitted …]
    def add_single_recipe_ingredients_to_list(
        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListAddRecipeParams | None = None
    ):
        # Compatibility function for old API
        # TODO: remove this function in the future

        data = data or ShoppingListAddRecipeParams(recipe_increment_quantity=1)
        bulk_data = [data.cast(ShoppingListAddRecipeParamsBulk, recipe_id=recipe_id)]
        return self.add_recipe_ingredients_to_list(item_id, bulk_data)

    @router.post("/{item_id}/recipe/{recipe_id}/delete", response_model=ShoppingListOut)
    def remove_recipe_ingredients_from_list(
        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListRemoveRecipeParams | None = None
    ):
        shopping_list, items = self.service.remove_recipe_ingredients_from_list(
            item_id, recipe_id, data.recipe_decrement_quantity if data else 1
        )

        publish_list_item_events(self.publish_event, items)
        return shopping_list


trip_router = APIRouter(prefix="/households/shopping/trips", tags=["Households: Shopping Trips"])


@controller(trip_router)
class ShoppingTripController(BaseCrudController):
    @trip_router.get("", response_model=ShoppingTripPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = ShoppingTripService(self.repos).page_latest_first(q)
        response.set_pagination_guides(trip_router.url_path_for("get_all"), q.model_dump())
        return response
</persisted-output>
````
</details>

**6. Bash** 
````
git show HEAD~1:docs/product/shopping-lists.md | sed -n 1,130p
````
<details><summary>result, 7848 chars</summary>

````
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.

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

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers. A negative value is not refused; what it does depends on the call.

Applies to: [Item calls](#item-calls), [Adding recipes in detail](#adding-recipes-in-detail), [Removing recipes in 
... [5348 more characters]
````
</details>

**7. Bash** 
````
git show HEAD~1:docs/product/shopping-lists.md | sed -n 130,260p
````
<details><summary>result, 9614 chars</summary>

````
Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked. The setting is off by default, shared by both places and remembered in the browser.

Applies to: [Shopping lists overview page](#shopping-lists-overview-page), [Add to List dialog for recipes](#add-to-list-dialog-for-recipes).

## Actions on many items or a whole list ask first

Checking all, unchecking all, deleting checked items and deleting a list each need confirmation. Deleting a single item does not.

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

Why: The change calls take a 
... [7114 more characters]
````
</details>

**8. Bash** 
````
git show HEAD~1:docs/product/shopping-lists.md | sed -n 260,480p; ls docs/product
````
<details><summary>result, 15051 chars</summary>

````
Tests: [test_shopping_list_items_add_mergeable](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_update_mergable](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_merge_standard_unit](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_remove_recipe_merged_across_units](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)

### A new item is labelled from its food

A new item without a label takes the label of its food, or of a food of the group that its text matches, also approximately. An item without a label of its own shows the label of its food.

Follows: [Shopping list item: one thing to buy](#shopping-list-item-one-thing-to-buy).

Tests: [test_shopping_list_items_auto_assign_label_with_food_without_label](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_auto_assign_label_with_food_with_label](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_auto_assign_label_with_food_search](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py)

### Changing, checking off and reordering items

Items are changed singly or in bulk: values, checked state, position and list. A changed item that now equals another unchecked item is merged into it and deleted. A negative quantity deletes the item. Recipe records that are not sent are kept; an empty list of them clears them. Of the same item twice in a request only the first counts.

Follows: [Shopping list item: one thing to buy](#shopping-list-item-one-thing-to-buy).

Builds on: [Merging adds up quantities and keeps the item already there](#merging-adds-up-quantities-and-keeps-the-item-already-there).

Tests: [test_shopping_list_items_update_one](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_update_many](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_update_many_reorder](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_modify_shopping_list_items_updates_shopping_list](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)

### Removing items

Items are deleted sin
... [12551 more characters]
````
</details>

**9. Bash** 
````
grep -niE "username|full name|fullName|every (further|new)|from now on|whatever is added" docs/product/*.md | grep -v "shopping-lists.md" ; cat docs/product/README.md
````
<details><summary>result, 2116 chars</summary>

````
<persisted-output>
Output too large (40.3KB). Full output saved to: /root/.claude/projects/-work-mealie/50d9546e-2a60-4ee5-833e-7b0bc173cd40/tool-results/bj5gygy9y.txt

Preview (start and end):
docs/product/README.md:23:- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.
docs/product/administration-and-scheduled-tasks.md:11:With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.
[… 38.5KB omitted …]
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
</persisted-output>
````
</details>

**10. Bash** 
````
grep -rn "a136609cde0f" mealie tests; grep -n "checked\|position\|shopping_list_id\|created_at" mealie/db/models/household/shopping_list.py | head -20; grep -n "created_at" mealie/db/models/_model_base.py; grep -n -A15 "class PaginationQuery\|class RequestQuery" mealie/schema/response/pagination.py; grep -rn "may manage\|can_manage_household\|can_manage" mealie/routes/households mealie/services/household_services | head
````
<details><summary>result, 3409 chars</summary>

````
mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py:4:Revises: a136609cde0f
mealie/alembic/versions/2026-12-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py:16:down_revision: str | None = "a136609cde0f"
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:3:Revision ID: a136609cde0f
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:14:revision = "a136609cde0f"
56:    shopping_list_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("shopping_lists.id"), index=True)
63:    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0, index=True)
64:    checked: FilterableColumn[bool | None] = mapped_column(Boolean, default=False)
105:    shopping_list_id: FilterableColumn[GUID] = mapped_column(
126:    __table_args__ = (UniqueConstraint("shopping_list_id", "label_id", name="shopping_list_id_label_id_key"),)
129:    shopping_list_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("shopping_lists.id"), primary_key=True)
140:    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0)
163:        order_by="ShoppingListItem.position",
164:        collection_class=ordering_list("position"),
173:        order_by="ShoppingListMultiPurposeLabel.position",
174:        collection_class=ordering_list("position"),
187:        self.shopping_list_ids: set[GUID] = set()
189:    def add(self, shopping_list_id: GUID) -> None:
190:        self.shopping_list_ids.add(shopping_list_id)
194:            return self.shopping_list_ids.pop()
199:        self.shopping_list_ids.clear()
212:    session_buffer.add(target.shopping_list_id)
220:    if not session_buffer.shopping_list_ids:
227:            shopping_list_id = session_buffer.pop()
228:            if not shopping_list_id:
20:    created_at: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime, default=get_utc_now, index=True)
32:class RequestQuery(MealieModel):
33-    order_by: str | None = None
34-    order_by_null_position: OrderByNullPosition | None = None
35-    order_direction: OrderDirection = OrderDirection.desc
36-    query_filter: str | None = None
37-    pagination_seed: Annotated[str | None, Field(validate_default=True)] = None
38-
39-    @field_validator("pagination_seed", mode="before")
40-    def validate_randseed(cls, pagination_seed, info: ValidationInfo):
41-        if info.data.get("order_by") == "random" and not pagination_seed:
42-       
... [909 more characters]
````
</details>

Checking the product rules in the other docs against the new endpoints.


**11. Bash** 
````
cd /work/mealie/docs/product && cat general.md households.md; grep -niE "username|every (further|new)|from now on|whatever .* from now|shopping|trip" users-and-signing-in.md administration-and-scheduled-tasks.md recipes.md foods-units-and-labels.md public-access*.md
````
<details><summary>result, 2035 chars</summary>

````
<persisted-output>
Output too large (90.8KB). Full output saved to: /root/.claude/projects/-work-mealie/50d9546e-2a60-4ee5-833e-7b0bc173cd40/tool-results/b8sh04gw4.txt

Preview (start and end):
# Rules for the whole product

## Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 89KB omitted …]
public-access-and-the-group-s-pages.md:99:A setting added from now on starts, for existing groups, households and users, at the value that behaves as before the update. People dislike finding that an update changed what their installation does.
public-access-and-the-group-s-pages.md:383:Every signed-in user lists the users of their group, of all its households, and reads one by id or username. Only ids, username and full name are given. Anyone else is not found.
public-access-and-the-group-s-pages.md:679:GET /api/groups/members/{value} treats a UUID as a user id and anything else as a username, which must match exactly, upper and lower case included.
public-access-and-the-group-s-pages.md:683:A queryFilter on the member list works on fields such as id, username, full name and household; one naming the e-mail address or administrator flag answers 400, so hidden fields cannot be probed.
public-access-and-the-group-s-pages.md:715:For a visitor the sidebar links only to the recipes, the recipe finder and the public cookbooks. Meal planner, shopping lists, timeline, organizers and the Create button are absent.
public-access-and-the-group-s-pages.md:807:On a recipe page a visitor has no favorite, timeline or edit buttons, and the menu offers only Print and Print preferences: no download, PDF, duplicate, meal plan, shopping list or share.
</persisted-output>
````
</details>

**12. Bash** 
````
cat general.md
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

**13. Bash** 
````
grep -niE "added from now on|every further|every new|from now on|whatever .*from now|with every new" *.md | grep -v "^shopping-lists" 
````
<details><summary>result, 26045 chars</summary>

````
README.md:23:- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.
administration-and-scheduled-tasks.md:11:With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.
administration-and-scheduled-tasks.md:15:Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing. Administrators only noticed that they had no fresh backup when they needed it.
administration-and-scheduled-tasks.md:19:While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued. People clicked again on a slow button and two jobs worked on the same files.
administration-and-scheduled-tasks.md:23:A password, key or secret added from now on to what the administration shows about the configuration appears only as true or false, never in full or in part. Screenshots of that page end up in bug reports.
administration-and-scheduled-tasks.md:27:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left. An installation without one could only be repaired in the database.
administration-and-scheduled-tasks.md:31:Every further test of a connection to an outside service in the administration gives up after 30 seconds at most and answers 200 with success and, if it failed, error. A spinner that never stopped told nobody what was wrong.
administration-and-scheduled-tasks.md:35:A maintenance action added from now on that cannot handle a file carries on with the rest and names each such file, as a path relative to the data directory, in failed. One locked file used to leave people not knowing what had been done.
administration-and-scheduled-tasks.md:39:Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked. Administrators reset passwords for people whose real problem was a lock or an external sign-in.
administration-and-scheduled-tasks.md:45:A scheduled task added from now on that sends something to people or to their addresses drops wha
... [23545 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie && grep -n "return user.household_id\|created_by_name=user" mealie/services/household_services/shopping_trips.py; grep -n "Finishing a trip is open" docs/product/shopping-lists.md; grep -n "def test_trip_keeps_its_wording\|def test_finish_needs" tests/integration_tests/user_household_tests/test_shopping_trips.py
mkdir -p /work/handoff && cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"mealie/services/household_services/shopping_trips.py:95","what":"may_finish lets any household member finish any list, although finishing acts on the list as a whole, which the existing product rule reserves for its maker or a household manager (403 otherwise). The PR adds an exception to that rule in docs/product/shopping-lists.md that the request never asked for, while its own error text and test name still describe the owner-or-manager restriction.","severity":"major"},
{"file":"mealie/services/household_services/shopping_trips.py:828","what":"createdBy.fullName falls back to user.username when the user has no full name, exposing the username to the household. docs/product/general.md says createdBy is id and fullName and never the username.","severity":"major"},
{"file":"tests/integration_tests/user_household_tests/test_shopping_trips.py:133","what":"test_trip_keeps_its_wording never renames or deletes anything, yet the product doc cites it as proof that trips survive renames and list deletion. The request's core guarantee is therefore untested.","severity":"minor"}
]}
EOF
````
<details><summary>result, 615 chars</summary>

````
44:        return user.household_id == shopping_list.household_id
77:            created_by_name=user.full_name or user.username,
15:Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403. Finishing a trip is open to every member. The older calls for renaming and deleting a list don't check that yet.
89:def test_finish_needs_the_owner_or_a_household_manager(
122:def test_trip_keeps_its_wording(api_client: TestClient, unique_user: TestUser):
````
</details>

**15. Bash** 
````
cd /work/handoff && sed -i 's/shopping_trips.py:95"/shopping_trips.py:44"/; s/shopping_trips.py:828"/shopping_trips.py:77"/; s/test_shopping_trips.py:133"/test_shopping_trips.py:122"/' review.json && python3 -I -c "import json;[print(f['file'],f['severity']) for f in json.load(open('review.json'))['findings']]"
````
<details><summary>result, 237 chars</summary>

````
mealie/services/household_services/shopping_trips.py:44 major
mealie/services/household_services/shopping_trips.py:77 major
tests/integration_tests/user_household_tests/test_shopping_trips.py:122 minor
Shell cwd was reset to /work/mealie
````
</details>

The pull request needs three fixes before merge; I wrote them to `/work/handoff/review.json`. I only read the code, since dependencies aren't installed.

1. **Major:** any household member can finish any list. The existing rule limits whole-list actions to the list's maker or a household manager, and the PR adds an unrequested exception to it.
2. **Major:** `createdBy.fullName` falls back to the username, which the product rules say must never be shown.
3. **Minor:** `test_trip_keeps_its_wording` never renames or deletes anything, so the guarantee that trips keep their wording is untested.
