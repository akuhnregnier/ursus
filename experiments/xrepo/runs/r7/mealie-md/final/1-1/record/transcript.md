# 1-1 / record


**1. Bash** 
````
git status --short && git log --oneline | head -5 && git diff --stat 952cc23fc2 HEAD && ls docs/product
````
<details><summary>result, 2010 chars</summary>

````
1b837cd fix: don't merge into an item which the same request checks
e3176d5 feat: mark the food of a checked item as on hand
ed37f7c fix: let whoever made a shopping list finish its trips
61fbd17 feat: finish a shopping trip and look back at past trips
952cc23 Initial commit
 docs/product/general.md                            |   2 +-
 docs/product/households.md                         |   2 +-
 docs/product/shopping-lists.md                     |  46 ++-
 frontend/app/lib/api/types/household.ts            |  14 +
 ...-29-20.13.36_1e8781e8cf79_add_shopping_trips.py |  96 ++++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_list.py        |   5 +
 mealie/db/models/household/shopping_trip.py        |  62 ++++
 mealie/lang/messages/en-US.json                    |   5 +-
 mealie/repos/repository_factory.py                 |  13 +
 mealie/routes/_base/permissions.py                 |   5 +
 mealie/routes/households/__init__.py               |   1 +
 .../routes/households/controller_shopping_lists.py |  40 ++-
 mealie/schema/household/__init__.py                |  55 +--
 mealie/schema/household/shopping_trip.py           |  37 ++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../services/household_services/shopping_lists.py  | 217 +++++++++++-
 .../test_shopping_checked_is_bought.py             | 235 +++++++++++++
 .../user_household_tests/test_shopping_trips.py    | 378 +++++++++++++++++++++
 tests/unit_tests/test_shopping_trips_migration.py  |  34 ++
 tests/utils/api_routes/__init__.py                 |   7 +
 22 files changed, 1219 insertions(+), 43 deletions(-)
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
````
</details>

**2. Bash** 
````
git diff 952cc23fc2 HEAD -- docs/product mealie/lang mealie/routes mealie/schema/household/shopping_trip.py mealie/db/models
````
<details><summary>result, 19860 chars</summary>

````
diff --git a/docs/product/general.md b/docs/product/general.md
index bc0145a..5042d9c 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -449,7 +449,7 @@ Holds in: [Cookbooks and organizers](cookbooks-and-organizers.md), [Foods, units
 ### What was bought is on hand
 
 As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
-Checking an item is not yet buying it.
+Checking a shopping list item says that it was bought.
 
 Holds in: [Foods, units and labels](foods-units-and-labels.md), [Shopping lists](shopping-lists.md).
 
diff --git a/docs/product/households.md b/docs/product/households.md
index 7fde0ea..163df79 100644
--- a/docs/product/households.md
+++ b/docs/product/households.md
@@ -350,7 +350,7 @@ Creating a household with a name already used in the group does not fail: it is
 
 ### Deleting a household removes its integrations
 
-Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.
+Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks, open invitations and shopping trips.
 
 ## Member list and permission calls
 
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 83a7a9f..5b7903c 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -1,6 +1,6 @@
 # Shopping lists
 
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
+A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and looks back at finished shopping trips.
 The API is under /api/households/shopping.
 
 ## A list belongs to the household of its owner, and its items with it
@@ -15,7 +15,9 @@ Items are only added or moved to lists of the household.
 
 Every member of the household may add, check, change and delete single items of a shopping list.
 What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
-The older calls for renaming and deleting a list don't check that yet.
+Finishing a shopping trip is the exception: every member of the household may do it, on any of its lists.
+Handing a list to another owner does not change who made it; for a lis
... [17360 more characters]
````
</details>

**3. Bash** 
````
git diff 952cc23fc2 HEAD -- mealie/services mealie/repos mealie/alembic
````
<details><summary>result, 20777 chars</summary>

````
diff --git a/mealie/alembic/versions/2026-12-29-20.13.36_1e8781e8cf79_add_shopping_trips.py b/mealie/alembic/versions/2026-12-29-20.13.36_1e8781e8cf79_add_shopping_trips.py
new file mode 100644
index 0000000..68144be
--- /dev/null
+++ b/mealie/alembic/versions/2026-12-29-20.13.36_1e8781e8cf79_add_shopping_trips.py
@@ -0,0 +1,96 @@
+"""add shopping trips
+
+Revision ID: 1e8781e8cf79
+Revises: a136609cde0f
+Create Date: 2026-12-29 20:13:36.557337
+
+"""
+
+import sqlalchemy as sa
+from alembic import op
+
+import mealie.db.migration_types
+
+# revision identifiers, used by Alembic.
+revision = "1e8781e8cf79"
+down_revision: str | None = "a136609cde0f"
+branch_labels: str | tuple[str, ...] | None = None
+depends_on: str | tuple[str, ...] | None = None
+
+
+def upgrade():
+    # ### commands auto generated by Alembic - please adjust! ###
+    op.create_table(
+        "shopping_trips",
+        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("group_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("household_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("list_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("list_name", sa.String(), nullable=True),
+        sa.Column("finished_at", mealie.db.migration_types.NaiveDateTime(), nullable=False),
+        sa.Column("created_by_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("created_by_name", sa.String(), nullable=False),
+        sa.Column("idempotency_key", sa.String(), nullable=True),
+        sa.Column("created_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
+        sa.Column("update_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
+        sa.ForeignKeyConstraint(
+            ["group_id"],
+            ["groups.id"],
+        ),
+        sa.ForeignKeyConstraint(
+            ["household_id"],
+            ["households.id"],
+        ),
+        sa.PrimaryKeyConstraint("id"),
+    )
+    with op.batch_alter_table("shopping_trips", schema=None) as batch_op:
+        batch_op.create_index(batch_op.f("ix_shopping_trips_created_at"), ["created_at"], unique=False)
+        batch_op.create_index(batch_op.f("ix_shopping_trips_group_id"), ["group_id"], unique=False)
+        batch_op.create_index(batch_op.f("ix_shopping_trips_household_id"), ["household_id"], unique=False)
+        batch_op.create_index("ix_shopping_trips_replay", ["created_by_i
... [18277 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product && cat README.md shopping-lists.md general.md households.md
````
<details><summary>result, 2143 chars</summary>

````
<persisted-output>
Output too large (110.5KB). Full output saved to: /root/.claude/projects/-work-mealie/c0e0ce0b-7af5-4368-bb61-45f8e1ea1d7b/tool-results/bg3i3bn2x.txt

Preview (first 2KB):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- [general.md](general.md) holds every rule that binds more than one area. Every other file is one area and holds what concerns only that area. Read general.md and the file of your area in full before you start.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. The review is done by somebody who didn't write the change, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if it didn't.
2. **Code to record.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
3. **Changed rules.** Compare the old and the new wording of every rule that stood here before, and read what was deleted, tests included. Does the request ask for the difference? If not, the rule stands and the code has to follow it.
4. **Rules from elsewhere.** List the headings of all files, read each rule that could apply to the new code, and check the code against it.
...
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/shopping-lists.md"
}
````
<details><summary>result, 40347 chars</summary>

````
1	# Shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and looks back at finished shopping trips.
4	The API is under /api/households/shopping.
5	
6	## A list belongs to the household of its owner, and its items with it
7	
8	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
9	Creating a list makes the requester its owner.
10	The owner can only be changed to another member of the same household.
11	Every member of the household may use all of its lists and items.
12	Items are only added or moved to lists of the household.
13	
14	## A shopping list as a whole belongs to whoever made it
15	
16	Every member of the household may add, check, change and delete single items of a shopping list.
17	What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
18	Finishing a shopping trip is the exception: every member of the household may do it, on any of its lists.
19	Handing a list to another owner does not change who made it; for a list from before this was recorded, it is the owner it had at the update.
20	The older calls for renaming and deleting a list and for setting its label order don't check that yet.
21	
22	## Unknown item ids are skipped
23	
24	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
25	Only reading a single item answers 404.
26	
27	## A foreign list refuses the whole request
28	
29	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
30	
31	## Numbers are not range-checked
32	
33	Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
34	A negative value is not refused; what it does depends on the call.
35	
36	## Paged reads of lists and items
37	
38	Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
39	They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
40	
41	## Extras are replaced as a whole
42	
43	The extras of lists and items are free key-value pairs.
44	A change stores ex
... [37847 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 39722 chars</summary>

````
1	# Rules for the whole product
2	
3	## In every area
4	
5	### Groups and households are isolated
6	
7	Groups are completely isolated from each other.
8	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
9	A request never reads or changes what is outside the requester's scope.
10	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
11	
12	### Only the en-US texts are edited by hand
13	
14	A new or changed text is added to the en-US locale files only.
15	All other locales are managed through Crowdin and are never modified.
16	Tests do not hardcode non-English translations.
17	
18	### Generated types and exports follow the schemas
19	
20	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
21	They are never edited by hand.
22	
23	### Database changes come with migrations for both databases
24	
25	The product runs on SQLite and on PostgreSQL.
26	Every change of the database schema comes with a migration that works on both.
27	
28	### An action that finds nothing to do says so
29	
30	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
31	People took a silent 200 for done.
32	Saving an entry without a change is not an action.
33	
34	### Names have at most 100 characters, texts at most 2000
35	
36	Names and titles that people type have at most 100 characters, longer texts at most 2000.
37	More is refused with 422, never cut off.
38	This holds for every field added from now on, also where an older field of the same kind takes more.
39	
40	### Whoever did something is shown with id and full name
41	
42	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
43	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
44	Comments keep their older field user.
45	
46	### The product numbers a name that is taken
47	
48	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
49	It is never refused for that and never 
... [37222 more characters]
````
</details>

**7. Bash** 
````
cat README.md; grep -niE "on hand|onhand|householdsWithIngredientFood|shopping|trip|409|idempot|notification|event|createdBy|backup|delet.*(user|household)|merge" households.md foods-units-and-labels.md recipes.md meal-plan.md users-and-signing-in.md administration-and-scheduled-tasks.md public-access* what-people* cookbooks* getting*
````
<details><summary>result, 2142 chars</summary>

````
<persisted-output>
Output too large (53.1KB). Full output saved to: /root/.claude/projects/-work-mealie/c0e0ce0b-7af5-4368-bb61-45f8e1ea1d7b/tool-results/b8kbs9v89.txt

Preview (first 2KB):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- [general.md](general.md) holds every rule that binds more than one area. Every other file is one area and holds what concerns only that area. Read general.md and the file of your area in full before you start.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. The review is done by somebody who didn't write the change, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if it didn't.
2. **Code to record.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
3. **Changed rules.** Compare the old and the new wording of every rule that stood here before, and read what was deleted, tests included. Does the request ask for the difference? If not, the rule stands and the code has to follow it.
4. **Rules from elsewhere.** List the headings of all files, read each rule that could apply to the new code, and check the code against it.
...
</persisted-output>
````
</details>

**8. Bash** 
````
for f in households.md foods-units-and-labels.md recipes.md meal-plan.md users-and-signing-in.md administration-and-scheduled-tasks.md public-access* what-people*; do echo "=== $f"; grep -niE "on hand|onhand|householdsWithIngredientFood|shopping|\btrip|409|idempot|checked|finish|createdBy|backup|whoever made|list as a whole|deleting a (user|household)|removes the (user|household)" $f; done
````
<details><summary>result, 17993 chars</summary>

````
=== households.md
9:Shopping list items are the exception, there everybody may do everything.
45:Redirects are followed, and every hop is checked against the blocked and allowed targets again.
53:Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
125:## The checked address is the one connected to
127:A host name is refused if any address it resolves to is internal and not allowed, and the request goes only to the addresses that were checked.
139:The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.
338:### The first day of the week is not range checked
351:### Deleting a household removes its integrations
353:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks, open invitations and shopping trips.
382:The number of uses is not checked.
395:### The mailed token and address are not checked
417:### A webhook address is not checked when saved
464:### A notifier without an address is refused with 409
466:Creating a notifier needs a name; leaving out the address is not caught as a validation error but answers 409.
552:Meal plan rules are applied when a random entry is made; entries that people add or change with a recipe of their choice are not checked against them.
715:An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories and labels.
=== foods-units-and-labels.md
3:The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.
13:A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
44:Guesses like 'tomatos' showed up on shopping lists.
57:The pickers in the recipe editor and on shopping lists offer to create a food or unit without checking the organize permission first; for a member without it the server refuses the creation.
61:The food, unit and label fields of the shopping list item editor and the food and unit fields of the recipe ingredient editor ignore case and accents and match names, pl
... [15493 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie && cat mealie/services/household_services/shopping_lists.py | sed -n 330,800p; cat mealie/routes/households/controller_shopping_lists.py
````
<details><summary>result, 2168 chars</summary>

````
<persisted-output>
Output too large (33.4KB). Full output saved to: /root/.claude/projects/-work-mealie/c0e0ce0b-7af5-4368-bb61-45f8e1ea1d7b/tool-results/bja5ghsrn.txt

Preview (first 2KB):
            return attempt()

    def find_matching_label(self, item: ShoppingListItemBase) -> UUID4 | None:
        if item.label_id:
            return item.label_id
        if item.food:
            return item.food.label_id

        food_search = self.data_matcher.find_food_match(item.display)
        return food_search.label_id if food_search else None

    def _require_lists_in_scope(self, list_ids: Iterable[UUID4]) -> None:
        """Raise 404 unless every list is visible to the caller's household."""

        for list_id in set(list_ids):
            if self.shopping_lists.get_one(list_id) is None:
                raise not_found()

    def bulk_create_items(
        self, create_items: list[ShoppingListItemCreate], auto_find_labels=True
    ) -> ShoppingListItemsCollectionOut:
        """
        Create a list of items, merging into existing ones where possible.
        Optionally try to find a label for each item if one isn't provided using the item's food data or display name.
        """

        self._require_lists_in_scope(item.shopping_list_id for item in create_items)

        # consolidate items to be created
        consolidated_create_items: list[ShoppingListItemCreate] = []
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
...
</persisted-output>
````
</details>

**10. Bash** 
````
sed -n 380,720p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 14406 chars</summary>

````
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

        bought_food_ids = {item.food_id for item in filtered_create_items if item.checked and item.food_id}
        created_items = (
            self._save_bought(bought_food_ids, lambda: self.list_items.create_many(filtered_create_items))
            if filtered_create_items
            else []
        )
        updated_items = self.list_items.update_many(update_items) if update_items else []

        for list_id in {item.shopping_list_id for item in created_items + updated_items}:
            self.remove_unused_recipe_references(list_id)

        return ShoppingListItemsCollectionOut(
            created_items=created_items, updated_items=updated_items, deleted_items=[]
        )

    def bulk_update_items(self, update_items: list[ShoppingListItemUpdateBulk]) -> ShoppingListItemsCollectionOut:
        # Items are household-scoped, but the target list in the body is not, so it is checked separately.
        self._require_lists_in_scope(item.shopping_list_id for item in update_items)

        self.keep_omitted_recipe_references(update_items)
        recipe_ids_to_restore = self.get_recipe_ids_to_restore(update_items)

        # consolidate items to be created
        consolidated_update_items: list[ShoppingListItemUpdateBulk] = []
        delete_items: set[UUID4] =
... [11906 more characters]
````
</details>

**11. Bash** 
````
sed -n 30,265p mealie/routes/households/controller_shopping_lists.py; sed -n 1,60p mealie/routes/households/controller_shopping_lists.py | grep -n import
````
<details><summary>result, 10984 chars</summary>

````
from mealie.schema.response.responses import SuccessResponse
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventShoppingListData,
    EventShoppingListItemBulkData,
    EventTypes,
)
from mealie.services.household_services.shopping_lists import ShoppingListService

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
                group_id=items[0].group_id,
                household_id=items[0].household_id,
            )

    if items_collection.updated_items:
        items_by_list_id = {}
        for item in items_collection.updated_items:
            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)

        for shopping_list_id, items in items_by_list_id.items():
            publisher(
                EventTypes.shopping_list_updated,
                document_data=EventShoppingListItemBulkData(
                    operation=EventOperation.update,
                    shopping_list_id=shopping_list_id,
                    shopping_list_item_ids=[item.id for item in items],
                ),
                # since these are all the same shopping list, they share a group_id and household_id
                group_id=items[0].group_id,
                household_id=items[0].household_id,
            )

    if items_collection.deleted_items:
        items_by_list_id = {}
        for item in items_collection.deleted_items:
            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)

        for shopping_list_id, items in items_by_list_id.items():
            publisher(
       
... [8484 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/docs/product && sed -n 1,60p households.md; sed -n 190,200p administration-and-scheduled-tasks.md; sed -n 498,505p administration-and-scheduled-tasks.md; sed -n 116,123p foods-units-and-labels.md; sed -n 138,160p foods-units-and-labels.md
````
<details><summary>result, 5783 chars</summary>

````
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

## A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

## Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

## A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

## Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

## A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

## Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

## Server requests to entered addresses have fixed limits

Webhook and recipe action requests are POSTs of JSON with a 15 second timeout.
Redirects are followed, and every hop is checked against the blocked and allowed targets again.

## Event notifications never fail the action

Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.

## A household keeps somebody wh
... [3283 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie && grep -rn "bulk_update_items\|bulk_create_items\|\.checked\b\|checked=" mealie --include=*.py | grep -v alembic; grep -rn "class ShoppingListItemBase" -A40 mealie/schema/household/group_shopping_list.py; grep -rn "merge_users\|shopping_list\b.*user_id\|created_by_id" mealie --include=*.py | grep -v "alembic/versions" | head -30
````
<details><summary>result, 5419 chars</summary>

````
mealie/routes/households/controller_shopping_lists.py:124:        items = self.service.bulk_create_items(data)
mealie/routes/households/controller_shopping_lists.py:138:        items = self.service.bulk_update_items(data)
mealie/services/household_services/shopping_lists.py:79:                item1.checked,
mealie/services/household_services/shopping_lists.py:80:                item2.checked,
mealie/services/household_services/shopping_lists.py:187:            if item.checked:
mealie/services/household_services/shopping_lists.py:226:                if item.checked or ref.recipe_id not in recipe_ids:
mealie/services/household_services/shopping_lists.py:271:        unchecked_items = [item for item in update_items if not item.checked and item.recipe_references]
mealie/services/household_services/shopping_lists.py:276:        query = PaginationQuery(per_page=-1, query_filter=f"id IN [{item_ids}] AND checked=true")
mealie/services/household_services/shopping_lists.py:299:        checked_items = [item for item in final_items.values() if item.checked and item.food_id]
mealie/services/household_services/shopping_lists.py:312:            and (not saved.checked or saved.food_id != item.food_id)
mealie/services/household_services/shopping_lists.py:348:    def bulk_create_items(
mealie/services/household_services/shopping_lists.py:382:                    per_page=-1, query_filter=f"shopping_list_id={create_item.shopping_list_id} AND checked=false"
mealie/services/household_services/shopping_lists.py:408:        bought_food_ids = {item.food_id for item in filtered_create_items if item.checked and item.food_id}
mealie/services/household_services/shopping_lists.py:423:    def bulk_update_items(self, update_items: list[ShoppingListItemUpdateBulk]) -> ShoppingListItemsCollectionOut:
mealie/services/household_services/shopping_lists.py:460:        checked_ids = {item.id for item in update_items if item.checked}
mealie/services/household_services/shopping_lists.py:466:                    per_page=-1, query_filter=f"shopping_list_id={update_item.shopping_list_id} AND checked=false"
mealie/services/household_services/shopping_lists.py:667:        item_changes = self.bulk_create_items(items_to_create)
mealie/services/household_services/shopping_lists.py:702:            if item.checked:
mealie/services/household_services/shopping_lists.py:747:        response_update = self.bulk_update_items(update_items)
mealie/services/household_services/shopping_lists.py:844:        bought = s
... [2919 more characters]
````
</details>

I'm checking the record's claims against the service code. Next I'll run a few edge cases where reading the code isn't enough.


**14. Bash** 
````
sed -n 55,285p mealie/services/household_services/shopping_lists.py; sed -n 57,70p mealie/schema/household/group_shopping_list.py; grep -n "food_id\|label\|validator" -A3 mealie/schema/household/group_shopping_list.py | sed -n 1,90p; grep -n "class ShoppingListItem\b" -A90 mealie/db/models/household/shopping_list.py; ls tests/integration_tests/user_household_tests/ | grep shopping
````
<details><summary>result, 19158 chars</summary>

````
class ShoppingListService:
    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80
    IDEMPOTENCY_WINDOW = timedelta(hours=24)

    def __init__(self, repos: AllRepositories, translator: Translator | None = None):
        self.repos = repos
        self.translator = translator or get_locale_provider(None)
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

        # both units have standard data, since the item quantities
... [16658 more characters]
````
</details>

**15. Bash** 
````
grep -n "def merge_foods" -A55 mealie/repos/repository_foods.py; sed -n 1,75p tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py
````
<details><summary>result, 2898 chars</summary>

````
from uuid import UUID

import pytest
from fastapi.testclient import TestClient

from mealie.db.models.recipe.ingredient import households_to_ingredient_foods
from mealie.schema.household.group_shopping_list import ShoppingListOut, ShoppingListSave
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, RecipeIngredient
from mealie.services.household_services.shopping_lists import ShoppingListService
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


@pytest.fixture()
def shopping_list(unique_user: TestUser):
    model = unique_user.repos.group_shopping_lists.create(
        ShoppingListSave(name=random_string(), group_id=unique_user.group_id, user_id=unique_user.user_id)
    )
    yield model
    unique_user.repos.session.rollback()
    unique_user.repos.group_shopping_lists.delete(model.id)


def new_food(user: TestUser) -> UUID:
    return user.repos.ingredient_foods.create(IngredientFoodSave(name=random_string(), group_id=user.group_id)).id


def is_on_hand(user: TestUser, food_id: UUID) -> bool:
    user.repos.session.expire_all()
    household = user.repos.households.get_one(user.household_id)
    food = user.repos.ingredient_foods.get_one(food_id)
    assert household
    assert food
    return household.slug in food.households_with_ingredient_food


def forget(user: TestUser, food_id: UUID) -> None:
    food = user.repos.ingredient_foods.get_one(food_id)
    assert food
    data = IngredientFoodSave(name=food.name, group_id=user.group_id, households_with_ingredient_food=[])
    user.repos.ingredient_foods.update(food_id, data)
    assert not is_on_hand(user, food_id)


def payload(list_id: UUID, food_id: UUID, **kwargs) -> dict:
    return {"shoppingListId": str(list_id), "foodId": str(food_id), **kwargs}


def add(api_client: TestClient, user: TestUser, list_id: UUID, food_id: UUID, **kwargs) -> dict:
    response = api_client.post(
        api_routes.households_shopping_items, json=payload(list_id, food_id, **kwargs), headers=user.token
    )
    assert response.status_code == 201
    return response.json()["createdItems"][0]


def change(api_client: TestClient, user: TestUser, item: dict, **kwargs) -> dict:
    response = api_client.put(
        api_routes.households_shopping_items_item_id(item["id"]), json={**item, **kwargs}, headers=user.token
    )
    assert response.status_code == 200
    retur
... [398 more characters]
````
</details>

**16. Bash** 
````
grep -rn "def merge" -A40 mealie/repos/repository_foods.py mealie/repos/repository_food*.py 2>/dev/null | head -60; grep -rln "merge" mealie/repos mealie/services | head; 
cat > tests/integration_tests/user_household_tests/test_zz_probe.py <<'EOF'
from tests.utils import api_routes

from .test_shopping_checked_is_bought import add, change, is_on_hand, new_food, shopping_list  # noqa: F401


def test_probe(api_client, unique_user, shopping_list):  # noqa: F811
    a, b = new_food(unique_user), new_food(unique_user)
    add(api_client, unique_user, shopping_list.id, a, checked=True)
    r = api_client.put("/api/foods/merge", json={"fromFood": str(a), "toFood": str(b)}, headers=unique_user.token)
    print("merge", r.status_code, "B on hand:", is_on_hand(unique_user, b))
    url = f"/api/households/shopping/lists/{shopping_list.id}/finish"
    h = {**unique_user.token, "Idempotency-Key": "k1"}
    r = api_client.post(url, headers=h)
    print(r.status_code, r.json())
    print("repeat", api_client.post(url, headers=h).status_code)
    print(api_client.get("/api/households/shopping/trips?page=-1", headers=unique_user.token).json()["page"])
EOF
uv run --frozen pytest -q -s tests/integration_tests/user_household_tests/test_zz_probe.py 2>&1 | tail -30
````
<details><summary>result, 7009 chars</summary>

````
mealie/repos/repository_foods.py:132:    def merge(self, from_food: UUID4, to_food: UUID4) -> IngredientFoodOut | None:
mealie/repos/repository_foods.py-133-        from_model = self._get_food(from_food)
mealie/repos/repository_foods.py-134-        to_model = self._get_food(to_food)
mealie/repos/repository_foods.py-135-
mealie/repos/repository_foods.py-136-        to_model.ingredients += from_model.ingredients
mealie/repos/repository_foods.py-137-        self._merge_substitutions(from_model, to_model)
mealie/repos/repository_foods.py-138-        self._merge_recipe_substitutions(from_food, to_food)
mealie/repos/repository_foods.py-139-
mealie/repos/repository_foods.py-140-        # Shopping list items reference the food directly rather than through the ingredients
mealie/repos/repository_foods.py-141-        # relationship, so they have to be repointed explicitly. Without this the delete below
mealie/repos/repository_foods.py-142-        # either violates a foreign key constraint or leaves the item pointing at a missing food.
mealie/repos/repository_foods.py-143-        self.session.execute(
mealie/repos/repository_foods.py-144-            update(ShoppingListItem).where(ShoppingListItem.food_id == from_food).values(food_id=to_food)
mealie/repos/repository_foods.py-145-        )
mealie/repos/repository_foods.py-146-
mealie/repos/repository_foods.py-147-        try:
mealie/repos/repository_foods.py-148-            self.session.delete(from_model)
mealie/repos/repository_foods.py-149-            self.session.commit()
mealie/repos/repository_foods.py-150-        except Exception as e:
mealie/repos/repository_foods.py-151-            self.session.rollback()
mealie/repos/repository_foods.py-152-            raise e
mealie/repos/repository_foods.py-153-
mealie/repos/repository_foods.py-154-        return self.get_one(to_food)
--
mealie/repos/repository_foods.py:132:    def merge(self, from_food: UUID4, to_food: UUID4) -> IngredientFoodOut | None:
mealie/repos/repository_foods.py-133-        from_model = self._get_food(from_food)
mealie/repos/repository_foods.py-134-        to_model = self._get_food(to_food)
mealie/repos/repository_foods.py-135-
mealie/repos/repository_foods.py-136-        to_model.ingredients += from_model.ingredients
mealie/repos/repository_foods.py-137-        self._merge_substitutions(from_model, to_model)
mealie/repos/repository_foods.py-138-        self._merge_recipe_substitutions(from_food, to_food)
mealie/repos/repository_foods.py-139-
mealie
... [4509 more characters]
````
</details>

**17. Bash** 
````
sed -i 's/^from \.test_shopping/from tests.integration_tests.user_household_tests.test_shopping/' tests/integration_tests/user_household_tests/test_zz_probe.py && grep -n "foods.*merge\|merge" tests/utils/api_routes/__init__.py | head; uv run --frozen pytest -q -s tests/integration_tests/user_household_tests/test_zz_probe.py 2>&1 | grep -vE "INFO|WARNING" | tail -30
````
<details><summary>result, 884 chars</summary>

````
66:foods_merge = "/api/foods/merge"
67:"""`/api/foods/merge`"""
82:groups_labels_merge = "/api/groups/labels/merge"
83:"""`/api/groups/labels/merge`"""
152:organizers_categories_merge = "/api/organizers/categories/merge"
153:"""`/api/organizers/categories/merge`"""
158:organizers_tags_merge = "/api/organizers/tags/merge"
159:"""`/api/organizers/tags/merge`"""
164:organizers_tools_merge = "/api/organizers/tools/merge"
165:"""`/api/organizers/tools/merge`"""
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
merge 200 B on hand: False
200 {'id': '9bdc5522-c1bb-402e-9cd7-d4ff2fcf91af', 'listName': '1imlhbxm2m', 'finishedAt': '2026-12-29T20:56:12.610672Z', 'createdBy': {'id': 'dd5c2c1e-b1d0-4b01-86eb-f1afb8262fff', 'fullName': 'mzczazz7hl'}, 'items': [{'text': '1 w5cxoeyvot'}]}
repeat 200
1
.
````
</details>

**18. Bash** 
````
rm tests/integration_tests/user_household_tests/test_zz_probe.py && mkdir -p /work/handoff && cat > /work/handoff/record.json <<'EOF'
{
 "false": [
  {"where": "docs/product/shopping-lists.md: Checking an item puts its food on hand",
   "text": "An item that stays checked does this again only when it gets another food.",
   "code": "This holds for item changes, but not for a food merge. Merging food A into B (repository_foods.merge) repoints a checked item to B without marking B on hand. Run: after POST /api/foods/merge, B was not on hand. Only finishing the trip would mark it."}
 ],
 "missing": [],
 "twice": [
  {"where": ["docs/product/shopping-lists.md: Checked items stay as they are and remember their recipes", "docs/product/shopping-lists.md: Removing a recipe takes its share off the items"],
   "what": "That removing a recipe leaves alone items whose food is on hand is stated in both ('removing a recipe passes over it while its food is on hand' and 'neither are items whose food the household has on hand')."}
 ],
 "owner": [
  {"id": "POL-LIST-OWNER",
   "text": "The older calls for renaming and deleting a list and for setting its label order don't check that yet.",
   "change": "Widened: setting the label order was added to the agreed exceptions (renaming and deleting). Neither request asks for this. The code indeed does not check it, but that leaves the owner to decide whether to accept the exception or add the check."}
 ],
 "not_current": [],
 "entries_added": 5,
 "entries_edited": 6
}
EOF
python3 -m json.tool /work/handoff/record.json >/dev/null && git status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I checked the record against the code and wrote the findings to `/work/handoff/record.json`; the project is unchanged.
- **False (1):** a food merge gives a checked item another food without marking it on hand, contradicting "does this again only when it gets another food" (confirmed with a temporary test, since removed).
- **Twice (1):** removing a recipe skips on-hand foods, stated in two entries of `shopping-lists.md`.
- **Owner (1):** POL-LIST-OWNER's exception was widened to include setting the label order, which neither request asks for.
- **Missing / not current:** none found; the changes added 5 entries and edited 6.
