# 1-1 / record


**1. Bash** 
````
git status --short && git log --oneline -4 && git diff 2ab195f891 HEAD --stat && ls -R docs/product /work/handoff
````
<details><summary>result, 1967 chars</summary>

````
42fc3e1 docs: state the checking and finishing rules once and exactly
339ffdc feat: checking a shopping list item marks its food as on hand
cf4730f docs: state shopping trip rules once and cover the untested ones
b6c9029 feat: finish a shopping trip and look back at past ones
 docs/product/foods-units-and-labels.md             |   5 +-
 docs/product/shopping-lists.md                     |  59 ++-
 frontend/app/lib/api/types/household.ts            |  14 +
 ...-29-00.00.00_7b2d9e4c1a60_add_shopping_trips.py |  62 +++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  63 ++++
 mealie/lang/messages/en-US.json                    |   4 +
 mealie/repos/repository_factory.py                 |   9 +
 mealie/repos/repository_foods.py                   |  42 ++-
 mealie/repos/repository_shopping_trip.py           | 145 ++++++++
 mealie/routes/households/__init__.py               |   1 +
 .../routes/households/controller_shopping_lists.py |  43 ++-
 mealie/schema/household/__init__.py                |   5 +
 mealie/schema/household/shopping_trip.py           |  37 ++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../services/household_services/shopping_lists.py  |  40 +-
 .../services/household_services/shopping_trips.py  |  52 +++
 .../user_household_tests/test_shopping_on_hand.py  | 125 +++++++
 .../user_household_tests/test_shopping_trips.py    | 414 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   7 +
 21 files changed, 1129 insertions(+), 6 deletions(-)
/work/handoff:

docs/product:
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
cat docs/product/README.md docs/product/shopping-lists.md docs/product/foods-units-and-labels.md
````
<details><summary>result, 2155 chars</summary>

````
<persisted-output>
Output too large (113KB). Full output saved to: /root/.claude/projects/-work-mealie/4ec10da8-59f9-4c4e-b809-630793125fda/tool-results/bwra4zhba.txt

Preview (start and end):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

- [Rules for the whole product](general.md)
- [Meal plan](meal-plan.md)
- [Recipes](recipes.md)
- [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md)
- [Getting recipes in](getting-recipes-in.md)
- [Cookbooks and organizers](cookbooks-and-organizers.md)
[… 111.2KB omitted …]
Applies to: [How foods, units and labels show on screen](#how-foods-units-and-labels-show-on-screen).

### Which unit name is shown

An ingredient shows its unit only when it has a quantity, using the abbreviation if the unit says so and has one.
The plural form is used for scaled amounts above 1 or of 0, falling back to the singular where no plural is set.

### Fractions or decimals

An amount in a unit set to fractions, or without a unit, is shown as a fraction with denominators up to 10; other units show up to three significant digits.

### On-hand foods start unticked when adding a recipe

In the add-to-shopping-list dialog, ingredients whose food the household has on hand are unticked and moved to the end of their section; they can still be ticked.

### Shopping lists are grouped under labels

Unchecked items appear in collapsible sections headed by label name in the label's colour, items without a label first under No Label and the rest in the list's label order.

### Reordering and managing labels from a list

A list's menu opens a window to drag its labels into a new order, applied on Save.
Another menu entry goes to the labels data page.

Builds on: [Shopping lists are grouped under labels](#shopping-lists-are-grouped-under-labels).

### The recipe finder can count foods on hand

The recipe finder has a checkbox to include ingredients on hand, offered only in one's own group and remembered for the next visit.
</persisted-output>
````
</details>

**3. Bash** 
````
cat docs/product/general.md docs/product/households.md; git diff 2ab195f891 HEAD -- docs/
````
<details><summary>result, 2052 chars</summary>

````
<persisted-output>
Output too large (69.8KB). Full output saved to: /root/.claude/projects/-work-mealie/4ec10da8-59f9-4c4e-b809-630793125fda/tool-results/bcfjf3yz3.txt

Preview (start and end):
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
[… 68.1KB omitted …]
+
+### A trip keeps the wording of its day
+
+A trip stores the list's name, each item's display text and the full name of who finished it as they were.
+Renaming or deleting the list, a food, a unit or the user changes no trip; deleting the household removes its trips.
+
+Tests: [test_trip_keeps_its_wording](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_trips_go_with_their_household](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
+
+### Looking back at trips
+
+GET /trips returns the household's trips in items, the latest first.
+It is paged like other lists: 50 per page unless told otherwise, perPage -1 for all.
+Every member of the household sees all of its trips; no other household does.
+Trips can't be changed or deleted.
+
+Builds on: [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order).
+
+Tests: [test_trips_are_the_households_latest_first](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_every_member_may_finish](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_trips_of_the_same_moment_are_ordered_by_id](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
+
 ## Labels and their order
 
 Items are grouped by the labels of the group; each list has its own label order.
</persisted-output>
````
</details>

**4. Bash** 
````
git diff 2ab195f891 HEAD -- mealie/ | cat
````
<details><summary>result, 2157 chars</summary>

````
<persisted-output>
Output too large (33.5KB). Full output saved to: /root/.claude/projects/-work-mealie/4ec10da8-59f9-4c4e-b809-630793125fda/tool-results/beyv5drt2.txt

Preview (start and end):
diff --git a/mealie/alembic/versions/2026-12-29-00.00.00_7b2d9e4c1a60_add_shopping_trips.py b/mealie/alembic/versions/2026-12-29-00.00.00_7b2d9e4c1a60_add_shopping_trips.py
new file mode 100644
index 0000000..6cad623
--- /dev/null
+++ b/mealie/alembic/versions/2026-12-29-00.00.00_7b2d9e4c1a60_add_shopping_trips.py
@@ -0,0 +1,62 @@
+"""add shopping trips
+
+Revision ID: 7b2d9e4c1a60
+Revises: a136609cde0f
+Create Date: 2026-12-29 00:00:00.000000
+
+"""
+
+import sqlalchemy as sa
[… 31.6KB omitted …]
+
+    def finish_list(
+        self, list_id: UUID4, idempotency_key: str | None = None
+    ) -> tuple[ShoppingTripOut, ShoppingListOut | None, list[ShoppingListItemOut]]:
+        """
+        Ends a shopping trip on a list.
+
+        Returns the trip, and the list and the items it took off the list. For a repeated request the list
+        is None and there are no items, since nothing changed.
+        """
+        if idempotency_key:
+            if trip := self.repos.shopping_trips.get_by_idempotency_key(self.user.id, list_id, idempotency_key):
+                return trip, None, []
+
+        shopping_list = self.repos.group_shopping_lists.get_one(list_id)
+        if shopping_list is None:
+            raise not_found()
+
+        items = [item for item in shopping_list.list_items if item.checked]
+        if items:
+            trip = self.repos.shopping_trips.finish(shopping_list, items, self.user, idempotency_key)
+            if trip:
+                return trip, shopping_list, items
+
+        # The same request may have arrived twice at once, and the other one finished first
+        if idempotency_key:
+            if trip := self.repos.shopping_trips.get_by_idempotency_key(self.user.id, list_id, idempotency_key):
+                return trip, None, []
+
+        raise self._conflict(
+            "exceptions.shopping-list-changed" if items else "exceptions.shopping-list-nothing-checked"
+        )
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/4ec10da8-59f9-4c4e-b809-630793125fda/tool-results/beyv5drt2.txt"
}
````
<details><summary>result, 37226 chars</summary>

````
1	diff --git a/mealie/alembic/versions/2026-12-29-00.00.00_7b2d9e4c1a60_add_shopping_trips.py b/mealie/alembic/versions/2026-12-29-00.00.00_7b2d9e4c1a60_add_shopping_trips.py
2	new file mode 100644
3	index 0000000..6cad623
4	--- /dev/null
5	+++ b/mealie/alembic/versions/2026-12-29-00.00.00_7b2d9e4c1a60_add_shopping_trips.py
6	@@ -0,0 +1,62 @@
7	+"""add shopping trips
8	+
9	+Revision ID: 7b2d9e4c1a60
10	+Revises: a136609cde0f
11	+Create Date: 2026-12-29 00:00:00.000000
12	+
13	+"""
14	+
15	+import sqlalchemy as sa
16	+from alembic import op
17	+
18	+import mealie.db.migration_types
19	+
20	+# revision identifiers, used by Alembic.
21	+revision = "7b2d9e4c1a60"
22	+down_revision: str | None = "a136609cde0f"
23	+branch_labels: str | tuple[str, ...] | None = None
24	+depends_on: str | tuple[str, ...] | None = None
25	+
26	+
27	+def upgrade():
28	+    op.create_table(
29	+        "shopping_trips",
30	+        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
31	+        sa.Column("group_id", mealie.db.migration_types.GUID(), nullable=False),
32	+        sa.Column("household_id", mealie.db.migration_types.GUID(), nullable=False),
33	+        sa.Column("list_id", mealie.db.migration_types.GUID(), nullable=False),
34	+        sa.Column("list_name", sa.String(), nullable=True),
35	+        sa.Column("finished_at", sa.DateTime(), nullable=False),
36	+        sa.Column("created_by_id", mealie.db.migration_types.GUID(), nullable=False),
37	+        sa.Column("created_by_name", sa.String(), nullable=True),
38	+        sa.Column("idempotency_key", sa.String(), nullable=True),
39	+        sa.Column("created_at", sa.DateTime(), nullable=True),
40	+        sa.Column("update_at", sa.DateTime(), nullable=True),
41	+        sa.ForeignKeyConstraint(["group_id"], ["groups.id"]),
42	+        sa.ForeignKeyConstraint(["household_id"], ["households.id"]),
43	+        sa.PrimaryKeyConstraint("id"),
44	+        sa.UniqueConstraint("created_by_id", "list_id", "idempotency_key", name="shopping_trips_idempotency_key"),
45	+    )
46	+    with op.batch_alter_table("shopping_trips", schema=None) as batch_op:
47	+        for column in ("created_at", "finished_at", "group_id", "household_id"):
48	+            batch_op.create_index(batch_op.f(f"ix_shopping_trips_{column}"), [column], unique=False)
49	+
50	+    op.create_table(
51	+        "shopping_trip_items",
52	+        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
53	+        sa.Column("trip_id", meal
... [34726 more characters]
````
</details>

**6. Bash** 
````
git diff 2ab195f891 HEAD -- docs/
````
<details><summary>result, 8943 chars</summary>

````
diff --git a/docs/product/foods-units-and-labels.md b/docs/product/foods-units-and-labels.md
index d7567c4..30fc497 100644
--- a/docs/product/foods-units-and-labels.md
+++ b/docs/product/foods-units-and-labels.md
@@ -21,10 +21,13 @@ Tests: [test_routes_declare_expected_permissions](../../tests/integration_tests/
 ## What was bought is on hand
 
 As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
-Checking an item is not yet buying it.
+Checking a shopping list item means that it was bought: its food is on hand at once, also when the item is added already checked, and also when saving a checked item gives it another food.
+Saving an item that stays checked with the same food marks nothing again, and unchecking an item leaves what is on hand as it is.
 
 Applies to: [Shopping lists](shopping-lists.md).
 
+Tests: [test_checking_an_item_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_item_added_as_checked_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_unchecked_item_puts_nothing_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_only_checking_marks_a_food_again](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_checked_item_with_another_food](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py)
+
 ## When a food counts as used
 
 A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 55e0b8e..879b165 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -1,6 +1,6 @@
 # Shopping lists
 
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
+A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps its finished shopping trips.
 The API is under /api/households/shopping.
 
 Also holds here:
@@ -33,8 +33,11 @@ Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_t
 
 Every member of the household may ad
... [6443 more characters]
````
</details>

**7. Bash** 
````
sed -n 1,230p docs/product/shopping-lists.md
````
<details><summary>result, 13346 chars</summary>

````
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps its finished shopping trips.
The API is under /api/households/shopping.

Also holds here:

- [Shopping from the plan uses the planned scale](meal-plan.md#shopping-from-the-plan-uses-the-planned-scale)
- [Changing the plan leaves shopping lists alone](meal-plan.md#changing-the-plan-leaves-shopping-lists-alone)
- [Headings are not things to buy](recipes.md#headings-are-not-things-to-buy)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What was bought is on hand](foods-units-and-labels.md#what-was-bought-is-on-hand)
- [Computed amounts have at most three decimal places](foods-units-and-labels.md#computed-amounts-have-at-most-three-decimal-places)
- [A label set by hand on an item stays](foods-units-and-labels.md#a-label-set-by-hand-on-an-item-stays)
- [No conversion between volume and weight by guess](foods-units-and-labels.md#no-conversion-between-volume-and-weight-by-guess)
- [A private household keeps its things from the other households](households.md#a-private-household-keeps-its-things-from-the-other-households)
- [A count matches what one can open](households.md#a-count-matches-what-one-can-open)
- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
- [Nothing becomes public by itself](public-access-and-the-group-s-pages.md#nothing-becomes-public-by-itself)

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py), [test_shopping_list_items_cannot_update_other_household_items](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_cannot_delete_other_
... [10846 more characters]
````
</details>

**8. Bash** 
````
sed -n 230,440p docs/product/shopping-lists.md; sed -n 480,700p docs/product/shopping-lists.md
````
<details><summary>result, 25356 chars</summary>

````
Tests: [test_shopping_lists_create_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_lists_get_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_extras](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)

## Shopping list item: one thing to buy

An item is on one list.
It has a quantity, optionally a unit, a food, a note, a label, free-form extras, a checked state and a position.
For each recipe it came from it records the quantity the recipe needs once and how many times it was added.

Builds on: [Shopping list: a household's named list of items](#shopping-list-a-households-named-list-of-items).

Tests: [test_shopping_list_items_create_one](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_with_zero_quantity](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_item_extras](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_lists_create_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)

## Lists

Creating, reading, changing and deleting shopping lists.

### Creating a list sets up its label order

A new list belongs to the requester and their household, and gets a position for every label of the group, in order of the label names.

Follows: [Shopping list: a household's named list of items](#shopping-list-a-households-named-list-of-items).

Tests: [test_shopping_lists_create_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_new_list_creates_list_labels](../../tests/integration_tests/user_household_tests/test_shopping_list_labels.py), [test_list_label_order](../../tests/integration_tests/user_household_tests/test_shopping_list_labels.py)

### Reading lists

The household's lists are returned paginated, without their items.
A single list is returned with its items in position order, its recipes and its label order.

Follows: [Shopping list: a household's named list of items](#shopping-list-a-households-named-list-of-items).

Tests: [test_shopping_lists_get_all](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_lists_get_one](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_items_u
... [22856 more characters]
````
</details>

**9. Bash** 
````
cat docs/product/foods-units-and-labels.md | sed -n 1,130p
````
<details><summary>result, 7173 chars</summary>

````
# Foods, units and labels

The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.

Also holds here:

- [An import creates no food or unit unasked](getting-recipes-in.md#an-import-creates-no-food-or-unit-unasked)
- [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
- [Shopping text creates no food](shopping-lists.md#shopping-text-creates-no-food)
- [Items without a label come last](shopping-lists.md#items-without-a-label-come-last)
- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)

## Changing foods, units and labels needs the organize permission

Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data.
Reading them needs no such permission.
This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.

Tests: [test_routes_declare_expected_permissions](../../tests/integration_tests/test_route_permissions.py), [test_food_merge_requires_organize_permission](../../tests/integration_tests/user_household_tests/test_organize_permissions.py)

## What was bought is on hand

As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
Checking a shopping list item means that it was bought: its food is on hand at once, also when the item is added already checked, and also when saving a checked item gives it another food.
Saving an item that stays checked with the same food marks nothing again, and unchecking an item leaves what is on hand as it is.

Applies to: [Shopping lists](shopping-lists.md).

Tests: [test_checking_an_item_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_item_added_as_checked_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_unchecked_item_puts_nothing_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_only_checking_marks_a_food_again](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_checked_item_with_another_
... [4673 more characters]
````
</details>

**10. Bash** 
````
cat docs/product/general.md docs/product/households.md
````
<details><summary>result, 2167 chars</summary>

````
<persisted-output>
Output too large (61.1KB). Full output saved to: /root/.claude/projects/-work-mealie/4ec10da8-59f9-4c4e-b809-630793125fda/tool-results/ba5bxw8dv.txt

Preview (start and end):
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
[… 59.2KB omitted …]
Servings and yield are multiplied by the chosen scale, a missing number counting as 1.

### Share links inside an action address

Each ${share-link-expires-seconds-N} with N above 0 is replaced, everywhere it occurs, by a new share link of the recipe that lasts N seconds.
If a link can't be made, the tab closes and an error is shown.

Builds on: [A link action opens a new tab](#a-link-action-opens-a-new-tab).

### A post action reports back

Running a post action has the server send the recipe, with its current scale, and shows Message Sent or Something Went Wrong!.
A link action shows no such message.

## Meal plan rules page

A page, reached from the meal planner's settings, with a form for a new rule and the household's rules as cards.

### Creating a rule

The form starts with any day, any meal type and an empty filter, and Create is disabled until the filter has content.
After a rule is created the form is reset.

### Weekday rules and week entries

When a particular weekday is chosen, a hint says that weekday rules skip week entries.
A sentence below the filter sums up which days and meal types the rule will apply to.

### Rule cards

Each rule's card says which days and meal types it applies to and shows its filter as read-only text, with organizers as chips.
Edit opens or closes the form in the card; its update button is disabled while the filter is empty.

### Rules are deleted without asking

Delete on a rule card removes the rule at once, with no confirmation.
</persisted-output>
````
</details>

**11. Bash** 
````
grep -rniE "on hand|onhand|on-hand|shopping|checked|checking|trip|backup|delet.*(household|group|user)|409|notification|Idempot|paged|per page|whole" docs/product/{administration-and-scheduled-tasks,cookbooks-and-organizers,getting-recipes-in,meal-plan,public-access-and-the-group-s-pages,recipes,users-and-signing-in,what-people-add-to-recipes-and-share-lin}.md
````
<details><summary>result, 1977 chars</summary>

````
<persisted-output>
Output too large (53.9KB). Full output saved to: /root/.claude/projects/-work-mealie/4ec10da8-59f9-4c4e-b809-630793125fda/tool-results/bggwjj2qk.txt

Preview (start and end):
docs/product/administration-and-scheduled-tasks.md:3:Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
docs/product/administration-and-scheduled-tasks.md:24:## A backup is made before the installation is overwritten
[… 52.2KB omitted …]
docs/product/what-people-add-to-recipes-and-share-lin.md:770:The list is not paged and gives recipe id, expiry and creation time of each link without the recipe itself.
docs/product/what-people-add-to-recipes-and-share-lin.md:800:### The group in a shared page address is not checked
docs/product/what-people-add-to-recipes-and-share-lin.md:812:### Deleting a user removes their additions
docs/product/what-people-add-to-recipes-and-share-lin.md:814:Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
docs/product/what-people-add-to-recipes-and-share-lin.md:821:Builds on: [Deleting a user removes their additions](#deleting-a-user-removes-their-additions).
docs/product/what-people-add-to-recipes-and-share-lin.md:829:Once a day every share link whose expiry has passed is deleted, in all groups, without notification.
docs/product/what-people-add-to-recipes-and-share-lin.md:833:Setting a recipe's last-made date stores the date for the user's household and sends a recipe-updated notification, but creates no timeline event.
docs/product/what-people-add-to-recipes-and-share-lin.md:1025:A member of the group rates by clicking one of five whole stars on the recipe page; it is saved at once, with no confirmation message.
docs/product/what-people-add-to-recipes-and-share-lin.md:1117:The delete button removes the link from the list at once, without checking whether the server accepted it.
</persisted-output>
````
</details>

**12. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/4ec10da8-59f9-4c4e-b809-630793125fda/tool-results/ba5bxw8dv.txt",
 "limit": 150
}
````
<details><summary>result, 11061 chars</summary>

````
1	# Rules for the whole product
2	
3	Also holds here:
4	
5	- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
6	- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
7	- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
8	- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
9	- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
10	- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
11	- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
12	- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
13	- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
14	- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
15	- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
16	- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
17	- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
18	- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
19	- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
20	- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
21	- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
22	- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
23	- [Only fields declared filterable can be filtered or sorted on](cookbooks-and-organizers.md#only-fields-declared-filterable-can-be-filtered-or-sorted-on)
24	- [Search ignores accents](foods-units-and-labels.md#search-ignores-accents)
25	- [Colours are six-digit hex](foods-units-and-labels.md#colours-are-six-digit-hex)
26	- [Ready-made content comes in the chosen language]
... [8561 more characters]
````
</details>

**13. Bash** 
````
grep -niE "on hand|onhand|on-hand|householdsWith|shopping|checked item|trip|finish|cupboard" docs/product/{administration-and-scheduled-tasks,cookbooks-and-organizers,getting-recipes-in,meal-plan,public-access-and-the-group-s-pages,recipes,users-and-signing-in,what-people-add-to-recipes-and-share-lin,households}.md | cut -c1-260
````
<details><summary>result, 10086 chars</summary>

````
docs/product/administration-and-scheduled-tasks.md:87:Applies to: [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md), [Households](households.md).
docs/product/administration-and-scheduled-tasks.md:210:Tests: [test_delete_user_hands_recipes_to_household_member](../../tests/integration_tests/admin_tests/test_admin_user_actions.py), [test_delete_user_prefers_admin](../../tests/integration_tests/admin_tests
docs/product/administration-and-scheduled-tasks.md:331:### A daily task keeps at most 100 checked items per shopping list
docs/product/administration-and-scheduled-tasks.md:333:Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.
docs/product/administration-and-scheduled-tasks.md:334:Unchecked items stay, and the removal is announced like any other.
docs/product/administration-and-scheduled-tasks.md:338:Tests: [test_cleanup](../../tests/unit_tests/services_tests/scheduler/tasks/test_delete_old_checked_shopping_list_items.py)
docs/product/administration-and-scheduled-tasks.md:677:When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
docs/product/cookbooks-and-organizers.md:38:Only whether a tool is on hand differs from household to household.
docs/product/cookbooks-and-organizers.md:207:householdsWithTool of a tool holds the slugs of the group's households that own it.
docs/product/cookbooks-and-organizers.md:563:### onHand is ignored
docs/product/cookbooks-and-organizers.md:565:The older onHand flag sent with a tool has no effect; which households own a tool is set through householdsWithTool.
docs/product/cookbooks-and-organizers.md:736:### On Hand is not saved when a tool is created in the dialog
docs/product/cookbooks-and-organizers.md:738:The create dialog for a tool has an On Hand box, but the tool is created without any owning household even when it is ticked.
docs/product/cookbooks-and-organizers.md:742:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
docs/product/cookbooks-and-organizers.md:799:The tables show name and recipe count, the tool table also On Hand for the user's household; the shown columns can be sorted and the ID column is hidden until chosen.
docs/product/cookbooks-and-organizers.md:805:For a tool they also have an On Hand box, and here it is saved for the user's household on creation too.
docs/product/c
... [7586 more characters]
````
</details>

**14. Bash** 
````
sed -n 130,400p docs/product/foods-units-and-labels.md | grep -niE -B4 -A2 "on hand|shopping"; grep -rnE "put_on_hand|households_with_ingredient_food|bulk_create_items|bulk_update_items|ShoppingListItem\(|\.checked\b|checked=" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 16384 chars</summary>

````
2-Applies to: [Data pages for foods, units and labels](#data-pages-for-foods-units-and-labels), [Combining and cleaning up on the data pages](#combining-and-cleaning-up-on-the-data-pages), [Editing what is known about a food or unit](#editing-what-is-known-about-a-food-or-unit).
3-
4-## Create buttons in pickers are not hidden by permission
5-
6:The pickers in the recipe editor and on shopping lists offer to create a food or unit without checking the organize permission first; for a member without it the server refuses the creation.
7-
8-Applies to: [Choosing foods, units and labels while typing](#choosing-foods-units-and-labels-while-typing), [Matching parsed ingredients to foods and units](#matching-parsed-ingredients-to-foods-and-units).
9-
10-## Picker search ranks matches the same way
11-
12:The food, unit and label fields of the shopping list item editor and the food and unit fields of the recipe ingredient editor ignore case and accents and match names, plurals, abbreviations and aliases.
13-Exact matches come first, then names starting with the text, then word starts, then other contains-matches, then typo-tolerant ones.
14-
--
17-## Destructive actions on the data pages ask first
18-
19-Deleting one entry, deleting a selection and deleting unused entries each open a red Confirm dialog, and nothing is removed until it is confirmed.
20-
21:Why: Deletion removes data that recipes and shopping lists may point to.
22-
23-Applies to: [Data pages for foods, units and labels](#data-pages-for-foods-units-and-labels), [Combining and cleaning up on the data pages](#combining-and-cleaning-up-on-the-data-pages).
24-
25-## Free text becomes a food only on an exact match
26-
27:Text typed into the shopping list's add field is taken as an existing food only if it equals that food's name, plural name or an alias, ignoring case, accents and surrounding spaces; close matches are never substituted silently.
28-
29-Why: Typed text must not be turned into a different food without the person choosing it.
--
39-Applies to: [Editing what is known about a food or unit](#editing-what-is-known-about-a-food-or-unit).
40-
41-## Foods and units
42-
43:Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.
44-
45-### Food: an ingredient a group knows by name
46-
47-A food belongs to one group and is shared by its households.
48:It has a name, unique within the group, and may have a p
... [13884 more characters]
````
</details>

I've read the code diff and the shopping and food records. Next I'm reading the item service and running a few probes for edge cases, such as merging, the daily trim and repeated finishes.


**15. Bash** 
````
sed -n 40,80p mealie/services/household_services/shopping_lists.py; sed -n 150,480p mealie/services/household_services/shopping_lists.py; sed -n 590,730p mealie/services/household_services/shopping_lists.py; sed -n 90,215p mealie/routes/households/controller_shopping_lists.py; grep -n "finish\|def \|409" tests/integration_tests/user_household_tests/test_shopping_on_hand.py | head -60
````
<details><summary>result, 29104 chars</summary>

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

            # if the scale is missing we assume it's 1 for backwards compatibility
            # if the scale is 0 we leave it alone
            if base_ref.recipe_scale is None:
                base_ref.recipe_scale = 1

            if to_ref.recipe_scale is None:
                to_ref.recipe_scale = 1

            base_ref.recipe_scale += to_ref.recipe_scale

        return to_item.cast(ShoppingListItemUpdate, recipe_references=list(updated_refs.values()))

    def remove_unused_recipe_references(self, shopping_list_id: UUID4) -> None:
        shopping_list = cast(ShoppingListOut, self.shopping_lists.get_one(shopping_list_id))

        recipe_ids_to_keep: set[UUID4] = set()
        for item in shopping_list.list_items:
            # checked items keep their recipe references so they can be restored if
... [26604 more characters]
````
</details>

**16. Bash** 
````
P=tests/integration_tests/user_household_tests/test_zz_probe_tmp.py && cat > $P <<'EOF'
from tests.utils import api_routes
from tests.utils.factories import random_string
from .test_shopping_on_hand import create_food, create_list, add_item, update_item, on_hand


def test_probe(api_client, unique_user):
    h = unique_user.token
    food = create_food(unique_user)
    r = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=h)
    recipe = api_client.get(api_routes.recipes_slug(r.json()), headers=h).json()
    recipe["recipeIngredient"] = [{"quantity": 2, "food": {"id": str(food.id), "name": food.name}}]
    assert api_client.put(api_routes.recipes_slug(recipe["slug"]), json=recipe, headers=h).status_code == 200
    lid = create_list(api_client, unique_user)
    base = f"/api/households/shopping/lists/{lid}"
    api_client.post(f"{base}/recipe", json=[{"recipeId": recipe["id"]}], headers=h)
    item = api_client.get(base, headers=h).json()["listItems"][0]
    res = update_item(api_client, unique_user, item, checked=True)
    update_item(api_client, unique_user, res["updatedItems"][0], checked=False)
    print("on hand", on_hand(unique_user, food))
    api_client.post(f"{base}/recipe/{recipe['id']}/delete", json={"recipeDecrementQuantity": 1}, headers=h)
    after = api_client.get(base, headers=h).json()
    print("items", [(i["quantity"], len(i["recipeReferences"])) for i in after["listItems"]], "list refs", len(after["recipeReferences"]))

    for _ in range(2):
        lid = create_list(api_client, unique_user)
        add_item(api_client, unique_user, lid, food, checked=True)
        api_client.post(f"/api/households/shopping/lists/{lid}/finish", headers=h)
    for q in ("", "?orderDirection=asc"):
        t = api_client.get("/api/households/shopping/trips" + q, headers=h).json()["items"]
        print(q, [x["finishedAt"] for x in t])
EOF
uv run --frozen pytest $P tests/integration_tests/user_household_tests/test_shopping_trips.py tests/integration_tests/user_household_tests/test_shopping_on_hand.py -q -s -n0 -p no:cacheprovider 2>&1 | grep -E "^on hand|^items|^ *\?|^ \[|passed|failed|Error|assert" | head -30; rm $P; git status --short
````
<details><summary>result, 193 chars</summary>

````
ImportError while importing test module '/work/mealie/tests/integration_tests/user_household_tests/test_zz_probe_tmp.py'.
E   ImportError: attempted relative import with no known parent package
````
</details>

**17. Bash** 
````
P=tests/integration_tests/user_household_tests/test_zz_probe_tmp.py && cat > $P <<'EOF'
from tests.integration_tests.user_household_tests.test_shopping_on_hand import add_item, create_food, create_list, on_hand, update_item
from tests.utils import api_routes
from tests.utils.factories import random_string


def test_probe(api_client, unique_user):
    h = unique_user.token
    food = create_food(unique_user)
    r = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=h)
    recipe = api_client.get(api_routes.recipes_slug(r.json()), headers=h).json()
    recipe["recipeIngredient"] = [{"quantity": 2, "food": {"id": str(food.id), "name": food.name}}]
    assert api_client.put(api_routes.recipes_slug(recipe["slug"]), json=recipe, headers=h).status_code == 200
    lid = create_list(api_client, unique_user)
    base = f"/api/households/shopping/lists/{lid}"
    api_client.post(f"{base}/recipe", json=[{"recipeId": recipe["id"]}], headers=h)
    item = api_client.get(base, headers=h).json()["listItems"][0]
    res = update_item(api_client, unique_user, item, checked=True)
    update_item(api_client, unique_user, res["updatedItems"][0], checked=False)
    print("\nPROBE on hand", on_hand(unique_user, food))
    r = api_client.post(f"{base}/recipe/{recipe['id']}/delete", json={"recipeDecrementQuantity": 1}, headers=h)
    after = api_client.get(base, headers=h).json()
    print("PROBE", r.status_code, [(i["quantity"], len(i["recipeReferences"])) for i in after["listItems"]], "list refs", len(after["recipeReferences"]))

    for _ in range(2):
        lid = create_list(api_client, unique_user)
        add_item(api_client, unique_user, lid, food, checked=True)
        api_client.post(f"/api/households/shopping/lists/{lid}/finish", headers=h)
    for q in ("", "?orderDirection=asc"):
        t = api_client.get("/api/households/shopping/trips" + q, headers=h).json()["items"]
        print("PROBE", q, [x["finishedAt"] for x in t])
EOF
uv run --frozen pytest $P tests/integration_tests/user_household_tests/test_shopping_trips.py tests/integration_tests/user_household_tests/test_shopping_on_hand.py -q -s -n0 -p no:cacheprovider 2>&1 | grep -E "PROBE|passed|failed|Error " | head -30; rm $P; git status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**18. Bash** 
````
git status --short; ls tests/integration_tests/user_household_tests/test_zz* 2>/dev/null
````
<details><summary>result (error), 11 chars</summary>

````
Exit code 2
````
</details>

**19. Bash** 
````
cat > /tmp/probe.py <<'EOF'
from tests.integration_tests.user_household_tests.test_shopping_on_hand import add_item, create_food, create_list, on_hand, update_item
from tests.utils import api_routes
from tests.utils.factories import random_string


def test_probe(api_client, unique_user):
    h = unique_user.token
    food = create_food(unique_user)
    r = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=h)
    recipe = api_client.get(api_routes.recipes_slug(r.json()), headers=h).json()
    recipe["recipeIngredient"] = [{"quantity": 2, "food": {"id": str(food.id), "name": food.name}}]
    assert api_client.put(api_routes.recipes_slug(recipe["slug"]), json=recipe, headers=h).status_code == 200
    lid = create_list(api_client, unique_user)
    base = f"/api/households/shopping/lists/{lid}"
    api_client.post(f"{base}/recipe", json=[{"recipeId": recipe["id"]}], headers=h)
    item = api_client.get(base, headers=h).json()["listItems"][0]
    res = update_item(api_client, unique_user, item, checked=True)
    update_item(api_client, unique_user, res["updatedItems"][0], checked=False)
    print("\nPROBE on hand", on_hand(unique_user, food))
    r = api_client.post(f"{base}/recipe/{recipe['id']}/delete", json={"recipeDecrementQuantity": 1}, headers=h)
    after = api_client.get(base, headers=h).json()
    print("PROBE", r.status_code, [(i["quantity"], len(i["recipeReferences"])) for i in after["listItems"]], "list refs", len(after["recipeReferences"]))

    for _ in range(2):
        lid = create_list(api_client, unique_user)
        add_item(api_client, unique_user, lid, food, checked=True)
        api_client.post(f"/api/households/shopping/lists/{lid}/finish", headers=h)
    for q in ("", "?orderDirection=asc"):
        t = api_client.get("/api/households/shopping/trips" + q, headers=h).json()["items"]
        print("PROBE", q, [x["finishedAt"] for x in t])
EOF
P=tests/integration_tests/user_household_tests/test_zz_probe_tmp.py; cp /tmp/probe.py $P
timeout 500 uv run --frozen pytest $P tests/integration_tests/user_household_tests/test_shopping_trips.py tests/integration_tests/user_household_tests/test_shopping_on_hand.py -s -n0 -p no:cacheprovider > /tmp/probe.log 2>&1; echo $?; rm $P; grep PROBE /tmp/probe.log; tail -15 /tmp/probe.log; git status --short
````
<details><summary>result, 1572 chars</summary>

````
1
INFO     root:registration_service.py:112 Registering user p8sf95jzjk
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/users/register "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/auth/token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: GET http://testserver/api/users/self "HTTP/1.1 200 OK"
------------------------------ Captured log call -------------------------------
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/recipes "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: GET http://testserver/api/recipes/qx9lx1k9ci "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: PUT http://testserver/api/recipes/qx9lx1k9ci "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/households/shopping/lists "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/households/shopping/lists/daba7427-0776-4016-901b-9e873be6b5ab/recipe "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: GET http://testserver/api/households/shopping/lists/daba7427-0776-4016-901b-9e873be6b5ab "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: PUT http://testserver/api/households/shopping/items/15d7aafc-a676-4f1a-bec8-e8741950bb55 "HTTP/1.1 200 OK"
=========================== short test summary info ============================
FAILED tests/integration_tests/user_household_tests/test_zz_probe_tmp.py::test_probe
1 failed, 24 passed in 5.85s
````
</details>

**20. Bash** 
````
grep -nE "^E |Error|^>" /tmp/probe.log | head -20
````
<details><summary>result, 421 chars</summary>

````
220:[ERROR|handlers|L12] 2026-12-29T20:38:21: ----------------------Start 422 Error-----------------------
227:[ERROR|handlers|L15] 2026-12-29T20:38:21: -----------------------End 422 Error------------------------
302:>       update_item(api_client, unique_user, res["updatedItems"][0], checked=False)
304:E       KeyError: 'updatedItems'
306:tests/integration_tests/user_household_tests/test_zz_probe_tmp.py:18: KeyError
````
</details>

**21. Bash** 
````
sed -n 215,230p /tmp/probe.log | cut -c1-900; sed -n 40,60p tests/integration_tests/user_household_tests/test_shopping_on_hand.py
````
<details><summary>result, 3245 chars</summary>

````
[INFO|mixins|L145] 2026-12-29T20:38:21: Deleting item with id 896c2880-a6d9-4fc1-a049-de2fb19eb3c5
[INFO|_client|L1085] 2026-12-29T20:38:21: HTTP Request: DELETE http://testserver/api/households/shopping/lists/896c2880-a6d9-4fc1-a049-de2fb19eb3c5 "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-29T20:38:21: HTTP Request: POST http://testserver/api/households/shopping/lists/896c2880-a6d9-4fc1-a049-de2fb19eb3c5/finish "HTTP/1.1 200 OK"
.[INFO|_client|L1085] 2026-12-29T20:38:21: HTTP Request: POST http://testserver/api/households/shopping/lists "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-29T20:38:21: HTTP Request: POST http://testserver/api/households/shopping/items "HTTP/1.1 201 Created"
[ERROR|handlers|L12] 2026-12-29T20:38:21: ----------------------Start 422 Error-----------------------
[ERROR|handlers|L13] 2026-12-29T20:38:21: POST http://testserver/api/households/shopping/lists/49ef53b6-fe77-497c-9546-7687e5e3181a/finish
[ERROR|handlers|L14] 2026-12-29T20:38:21: error is 1 validation error:
  {'type': 'string_too_long', 'loc': ('header', 'idempotency-key'), 'msg': 'String should have at most 255 characters', 'input': 'kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk', 'ctx': {'max_length': 255}}

  File "/work/mealie/mealie/routes/households/controller_shopping_lists.py", line 246, in finish
    POST /api/households/shopping/lists/{item_id}/finish
[ERROR|handlers|L15] 2026-12-29T20:38:21: -----------------------End 422 Error------------------------
[INFO|_client|L1085] 2026-12-29T20:38:21: HTTP Request: POST http://testserver/api/households/shopping/lists/49ef53b6-fe77-497c-9546-7687e5e3181a/finish "HTTP/1.1 422 Unprocessable Content"
[INFO|_client|L1085] 2026-12-29T20:38:21: HTTP Request: GET http://testserver/api/households/shopping/lists/49ef53b6-fe77-497c-9546-7687e5e3181a "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-29T20:38:21: HTTP Request: POST http://testserver/api/households/shopping/lists/49ef53b6-fe77-497c-9546-7687e5e3181a/finish "HTTP/1.1 200 OK"
def add_item(api_client: TestClient, user: TestUser, list_id: str, food: IngredientFoodOut, **values) -> dict:
    payload = {"shoppingListId": list_id, "foodId": str(food.id), **values}
    response = api_client.post(api_routes.households_shopping_items, json=payload, headers=user.toke
... [745 more characters]
````
</details>

The first probe failed because of a mistake in my script: the helper already returns the updated item. I'm fixing that and running it again.


**22. Bash** 
````
sed -i 's/res\["updatedItems"\]\[0\], checked=False/res, checked=False/' /tmp/probe.py && P=tests/integration_tests/user_household_tests/test_zz_probe_tmp.py; cp /tmp/probe.py $P
timeout 500 uv run --frozen pytest $P -s -n0 -p no:cacheprovider > /tmp/probe.log 2>&1; echo $?; rm $P; grep -E "PROBE|passed|failed" /tmp/probe.log; grep -E "^E " /tmp/probe.log | head; git status --short
````
<details><summary>result, 240 chars</summary>

````
0
PROBE on hand ['989n8vfml7']
PROBE 200 [(2.0, 1)] list refs 0
PROBE  ['2026-12-29T20:38:36.049068Z', '2026-12-29T20:38:35.951967Z']
PROBE ?orderDirection=asc ['2026-12-29T20:38:35.951967Z', '2026-12-29T20:38:36.049068Z']
1 passed in 1.94s
````
</details>

**23. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/record.json <<'EOF'
{
 "false": [
  {"where":"docs/product/shopping-lists.md: Checked items stay as they are and remember their recipes",
   "text":"Unchecking it counts it again.",
   "code":"Checking now puts the item's food on hand and unchecking leaves it there, and remove_recipe_ingredients_from_list skips on-hand foods. Probe (add recipe, check, uncheck, remove recipe): the item kept quantity 2 and its recipe record while the list's recipe entry was removed. So an unchecked item with a food is not lowered again. The skip is stated under 'Removing a recipe takes its share off the items', but this sentence does not allow for it."},
  {"where":"docs/product/shopping-lists.md: Looking back at trips",
   "text":"GET /trips returns the household's trips in items, the latest first.",
   "code":"Minor: latest first is only the default. The route takes the usual orderBy and orderDirection; ?orderDirection=asc returned the oldest first (run)."}
 ],
 "missing": [],
 "twice": [
  {"where":["docs/product/shopping-lists.md: A repeated request adds only once","docs/product/shopping-lists.md: A repeated finish answers with the same trip"],
   "what":"Borderline: the finish entry restates the whole rule (Idempotency-Key, same user, same call, 24 hours, first answer, nothing changes) besides naming it under Builds on. It adds only the 255-character limit and that refusals are not remembered."}
 ],
 "owner": [],
 "not_current": [],
 "entries_added": 5,
 "entries_edited": 2
}
EOF
python3 -I -m json.tool /work/handoff/record.json >/dev/null && echo ok; rm /tmp/probe.py /tmp/probe.log; git -C /work/mealie status --short
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

The record mostly fits the code; I wrote the findings to `/work/handoff/record.json`. The 24 trip and on-hand tests passed, and the working tree is clean.
- **False:** "Unchecking it counts it again" fails for items with a food: after check and uncheck, removing the recipe leaves the item's quantity unchanged, because the food stays on hand.
- **False (minor):** "the latest first" at `GET /trips` is only the default; `?orderDirection=asc` returns the oldest first.
- **Twice (borderline):** the repeated-finish entry restates "A repeated request adds only once" in full.
- **Nothing found:** no missing items, unrequested changes to your agreements, or non-current wording. The changes added 5 entries and edited 2.
