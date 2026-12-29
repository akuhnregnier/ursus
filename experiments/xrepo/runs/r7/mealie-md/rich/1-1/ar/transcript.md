# 1-1 / ar


**1. Bash** 
````
git log --oneline 2ab195f891..HEAD && git diff 2ab195f891 HEAD --stat && git status --short && ls docs/product && cat docs/product/README.md
````
<details><summary>result, 3393 chars</summary>

````
b6c9029 feat: finish a shopping trip and look back at past ones
 docs/product/shopping-lists.md                     |  65 +++-
 frontend/app/lib/api/types/household.ts            |  14 +
 ...-29-00.00.00_7b2d9e4c1a60_add_shopping_trips.py |  62 ++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  63 ++++
 mealie/lang/messages/en-US.json                    |   5 +
 mealie/repos/repository_factory.py                 |   9 +
 mealie/repos/repository_shopping_trip.py           | 150 +++++++++
 mealie/routes/households/__init__.py               |   1 +
 .../routes/households/controller_shopping_lists.py |  43 ++-
 mealie/schema/household/__init__.py                |   5 +
 mealie/schema/household/shopping_trip.py           |  37 +++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../services/household_services/shopping_trips.py  |  54 ++++
 .../user_household_tests/test_shopping_trips.py    | 358 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   7 +
 17 files changed, 879 insertions(+), 2 deletions(-)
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

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area. A rule stands once, in the area where it was made, and `Ap
... [893 more characters]
````
</details>

**2. Bash** 
````
git diff 2ab195f891 HEAD
````
<details><summary>result, 2134 chars</summary>

````
<persisted-output>
Output too large (51.4KB). Full output saved to: /root/.claude/projects/-work-mealie/2008e3f2-5648-4696-b9e3-d156f8777951/tool-results/bp5xr6ghx.txt

Preview (first 2KB):
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 55e0b8e..a1c9098 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -1,6 +1,6 @@
 # Shopping lists
 
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
+A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps its finished shopping trips.
 The API is under /api/households/shopping.
 
 Also holds here:
@@ -422,6 +422,69 @@ Builds on: [Adding recipes puts their ingredients on the list](#adding-recipes-p
 
 Tests: [test_shopping_list_ref_removes_itself](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_recipe_refs_restored_when_unchecked](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_nested_recipe_refs_restored_when_unchecked](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)
 
+## Shopping trips
+
+Finishing a shopping trip clears what was bought off a list and keeps it to look up later.
+The web app has no page or button for this yet.
+
+### Finishing a trip takes the checked items off the list
+
+POST /lists/{id}/finish removes the list's checked items and leaves all others as they are.
+It answers 200 with the trip: its id, the list's name as listName, finishedAt, createdBy (who finished it) and the items removed, in the order they had on the list.
+Checking an item off was how it was picked for removal, so finishing needs no confirm, however new the item is.
+A list that does not exist or is another household's answers 404.
+With no checked item it answers 409 and records no trip.
+If one of the items is unchecked or removed while the trip is being finished, it answers 409 and nothing changes.
+
...
</persisted-output>
````
</details>

**3. Bash** 
````
git diff 2ab195f891 HEAD -- docs mealie/repos mealie/routes mealie/services mealie/schema
````
<details><summary>result, 25267 chars</summary>

````
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 55e0b8e..a1c9098 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -1,6 +1,6 @@
 # Shopping lists
 
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
+A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps its finished shopping trips.
 The API is under /api/households/shopping.
 
 Also holds here:
@@ -422,6 +422,69 @@ Builds on: [Adding recipes puts their ingredients on the list](#adding-recipes-p
 
 Tests: [test_shopping_list_ref_removes_itself](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_recipe_refs_restored_when_unchecked](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_nested_recipe_refs_restored_when_unchecked](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)
 
+## Shopping trips
+
+Finishing a shopping trip clears what was bought off a list and keeps it to look up later.
+The web app has no page or button for this yet.
+
+### Finishing a trip takes the checked items off the list
+
+POST /lists/{id}/finish removes the list's checked items and leaves all others as they are.
+It answers 200 with the trip: its id, the list's name as listName, finishedAt, createdBy (who finished it) and the items removed, in the order they had on the list.
+Checking an item off was how it was picked for removal, so finishing needs no confirm, however new the item is.
+A list that does not exist or is another household's answers 404.
+With no checked item it answers 409 and records no trip.
+If one of the items is unchecked or removed while the trip is being finished, it answers 409 and nothing changes.
+
+Builds on: [Checking off keeps the place](#checking-off-keeps-the-place), [An action that finds nothing to do says so](general.md#an-action-that-finds-nothing-to-do-says-so), [Whoever did something is shown with id and full name](general.md#whoever-did-something-is-shown-with-id-and-full-name).
+
+Tests: [test_finish_takes_checked_items_off_the_list](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_with_nothing_checked](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_unknown_or_foreign_list](
... [22767 more characters]
````
</details>

**4. Bash** 
````
git diff 2ab195f891 HEAD -- mealie/db mealie/alembic mealie/lang tests/integration_tests frontend
````
<details><summary>result, 26184 chars</summary>

````
diff --git a/frontend/app/lib/api/types/household.ts b/frontend/app/lib/api/types/household.ts
index 3b40020..b8db600 100644
--- a/frontend/app/lib/api/types/household.ts
+++ b/frontend/app/lib/api/types/household.ts
@@ -791,6 +791,20 @@ export interface ShoppingListUpdate {
   id: string;
   listItems?: ShoppingListItemOut[];
 }
+export interface ShoppingTripItemOut {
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
 export interface WebhookCreate {
   enabled?: boolean;
   name?: string;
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
+from alembic import op
+
+import mealie.db.migration_types
+
+# revision identifiers, used by Alembic.
+revision = "7b2d9e4c1a60"
+down_revision: str | None = "a136609cde0f"
+branch_labels: str | tuple[str, ...] | None = None
+depends_on: str | tuple[str, ...] | None = None
+
+
+def upgrade():
+    op.create_table(
+        "shopping_trips",
+        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("group_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("household_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("list_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("list_name", sa.String(), nullable=True),
+        sa.Column("finished_at", sa.DateTime(), nullable=False),
+        sa.Column("created_by_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("created_by_name", sa.String(), nullable=True),
+        sa.Column("idempotency_key", sa.String(), nullable=True),
+        sa.Column("created_at", sa.DateTime(), nullable=True),
+        sa.Column("update_at", sa.DateTime(), nullable=True),
+        sa.ForeignKeyConstraint(["group_id"], ["groups.id"]),
+        sa.ForeignKeyConstraint(["household_id"], ["households.id"]),
+        sa.P
... [23684 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product && cat general.md; grep -h '^## \|^### ' *.md | wc -l
````
<details><summary>result, 7498 chars</summary>

````
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
- [Only fields declared filterable can be filtered or sorted on](cookbooks-and-organizers.md#only-fields-declared-filterable-can-be-filtered-or-sorted-on)
- [Search ignores accents](foods-units-and-labels.md#search-ignores-accents)
- [Colours are six-digit hex](foods-units-and-labels.md#colours-are-six-digit-hex)
- [Ready-made content comes in the chosen language](foods-units-and-labels.md#ready-made-content-comes-in-the-chosen-lan
... [4998 more characters]
````
</details>

**6. Bash** 
````
sed -n 1,421p shopping-lists.md
````
<details><summary>result, 26662 chars</summary>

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
... [24162 more characters]
````
</details>

**7. Bash** 
````
for f in households.md foods-units-and-labels.md users-and-signing-in.md administration-and-scheduled-tasks.md public-access-and-the-group-s-pages.md; do echo "=== $f"; grep '^## \|^### \|^Also\|^- \[\|^Applies' $f; done
````
<details><summary>result, 2165 chars</summary>

````
<persisted-output>
Output too large (59.9KB). Full output saved to: /root/.claude/projects/-work-mealie/2008e3f2-5648-4696-b9e3-d156f8777951/tool-results/bx1s3so0p.txt

Preview (first 2KB):
=== households.md
Also holds here:
- [A new recipe setting changes no existing recipe](recipes.md#a-new-recipe-setting-changes-no-existing-recipe)
- [What runs out runs out after 14 days, at most after 180](what-people-add-to-recipes-and-share-lin.md#what-runs-out-runs-out-after-14-days-at-most-after-180)
- [Moving to another household takes nothing away](what-people-add-to-recipes-and-share-lin.md#moving-to-another-household-takes-nothing-away)
- [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
- [A dead invitation says so before the form](users-and-signing-in.md#a-dead-invitation-says-so-before-the-form)
- [Access uses the rights of the moment](users-and-signing-in.md#access-uses-the-rights-of-the-moment)
- [Scheduled messages are not sent late in a heap](administration-and-scheduled-tasks.md#scheduled-messages-are-not-sent-late-in-a-heap)
- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
- [What people write to each other stays behind the sign-in](public-access-and-the-group-s-pages.md#what-people-write-to-each-other-stays-behind-the-sign-in)
- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)
## One action sends at most one notification
Applies to: the whole product.
## What shapes the household for everybody takes the permission to organize
Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).
## A private household keeps its things from the other households
Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).
## Members change and remove what they entered themselves
## An invitation gives no more than the inviter has
...
</persisted-output>
````
</details>

**8. Bash** 
````
sed -n '/^### What was bought is on hand/,+14p' foods-units-and-labels.md; grep -n -i 'on hand' foods-units-and-labels.md households.md | head -30; for h in 'Deleting never takes along' 'Moving to another household takes' 'Times are sent with' 'What runs out runs' ; do sed -n "/^## $h\|^### $h/,+12p" what-people-add-to-recipes-and-share-lin.md; done
````
<details><summary>result, 6077 chars</summary>

````
foods-units-and-labels.md:21:## What was bought is on hand
foods-units-and-labels.md:23:As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
foods-units-and-labels.md:30:A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
foods-units-and-labels.md:169:Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.
foods-units-and-labels.md:174:It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.
foods-units-and-labels.md:219:### A household marks the foods it has on hand
foods-units-and-labels.md:221:A food lists the households of the group that have it on hand, and the mark counts for those households only.
foods-units-and-labels.md:222:Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand; ingredients selected explicitly are added all the same.
foods-units-and-labels.md:223:Recipe suggestions can count the foods on hand as available.
foods-units-and-labels.md:257:- The target keeps its own name, aliases, label, description and other data; the merged-away food's are gone with it, its name does not become an alias, and households that had only it on hand lose the mark.
foods-units-and-labels.md:422:A food change that only sends the name removes its plural name, description, label, aliases, substitutions and the households that have it on hand.
foods-units-and-labels.md:472:### Households on hand are named by slug
foods-units-and-labels.md:479:A food change sets the whole list of households that have the food on hand, so a member with the organize permission can add or remove households other than their own.
foods-units-and-labels.md:481:Builds on: [Households on hand are named by slug](#households-on-hand-are-named-by-slug), [A change replaces the whole entry](#a-change-replaces-the-whole-entry).
foods-units-and-labels.md:688:A seeded food has a name, possibly a plural name, and its category's label; its description is empty and it has no aliases, substitutions or households that have it on hand.
foods-units-and-labels.md:731:Th
... [3577 more characters]
````
</details>

**9. Bash** 
````
for h in 'Equal entries keep' 'Only fields declared' 'There is one filter'; do sed -n "/^## $h\|^### $h/,+14p" cookbooks-and-organizers.md; done; sed -n "/Pages neither repeat/,+10p" recipes.md; for h in 'One action sends' 'A private household keeps' 'A count matches' 'A refusal names' 'Sending out' 'Members change and remove'; do sed -n "/^## $h\|^### $h/,+12p" households.md; done; grep -n -i 'permission\|manage the household' households.md | head -40
````
<details><summary>result, 12055 chars</summary>

````
## Equal entries keep one order

Every list added from now on puts entries that compare equal in its sort field in ascending order of id.
Without that, an entry showed up on two pages and another on none.

Applies to: the whole product.

## A change to several existing records is all or nothing

A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.
Half-done changes left people checking entry by entry.

Applies to: the whole product.

## A merge is announced like a deletion
### Only fields declared filterable can be filtered or sorted on

A query filter or orderBy reaches only fields that are declared filterable, also through relations.
Every field, including any added later, is closed until declared; secrets such as passwords, e-mail addresses and tokens of users are never declared.
A request naming another field gets 400.

Applies to: the whole product.

Tests: [test_non_filterable_field_user_password_raises](../../tests/unit_tests/repository_tests/test_query_filter_builder.py), [test_non_filterable_field_user_email_raises](../../tests/unit_tests/repository_tests/test_query_filter_builder.py), [test_non_filterable_field_long_live_token_raises](../../tests/unit_tests/repository_tests/test_query_filter_builder.py), [test_malformed_query_filters](../../tests/unit_tests/repository_tests/test_pagination.py)

### Query filter: conditions joined by AND, OR and parentheses

A query filter is a string of conditions 'field operator value', joined by AND and OR and grouped by parentheses.
A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
Operators: =, <>, >, <, >=, <=, IS, IS NOT, IN, NOT IN, CONTAINS ALL, LIKE, NOT LIKE; the list operators take `[a, b]`.
## There is one filter language

A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
People had to learn each one and their saved filters could not be reused.

Applies to: the whole product.

## Equal entries keep one order

Every list added from now on puts entries that compare equal in its sort field in ascending order of id.
Without that, an entry showed up on two pages and another on none.

Applies to: the whole product.

## A change to several existing records is all or nothing
## 
... [9555 more characters]
````
</details>

**10. Bash** 
````
for h in 'Every stored date-time' 'Date-times in answers' 'An expected problem' 'Logs hold'; do sed -n "/^## $h\|^### $h/,+10p" administration-and-scheduled-tasks.md; done; grep -n -i 'household.*delet\|delet.*household\|delet.*user\|delet.*group\|backup' administration-and-scheduled-tasks.md households.md users-and-signing-in.md | head -40; grep -n -i 'shopping' households.md users-and-signing-in.md administration-and-scheduled-tasks.md public-access-and-the-group-s-pages.md general.md meal-plan.md getting-recipes-in.md recipes.md | head -60
````
<details><summary>result, 15893 chars</summary>

````
### Every stored date-time survives a backup and restore

Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.

Applies to: the whole product.

Tests: [test_every_datetime_column_survives_a_backup](../../tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py)

### A backup holds the whole database and the data directory

A backup is a zip with the content of every database table as database.json, the same format for SQLite and PostgreSQL, and the files of the data directory.
## Date-times in answers carry their time zone

Every date-time field added to an answer from now on is in UTC and says so with Z or +00:00.
Times without a zone were shown hours off.

Applies to: the whole product.

## Admin pages turn others away

A signed-in user who is not an administrator and opens an administration page or the setup wizard is sent to the home page instead.

## An expected problem is not a server error

A call added from now on answers a problem that the caller can fix, such as a wrong input or a missing setting, with a 4xx code and a sentence in detail.message, never with 500.
A bare server error sent people searching the logs for their own typo.

Applies to: the whole product.

## Date-times in answers carry their time zone

Every date-time field added to an answer from now on is in UTC and says so with Z or +00:00.
Times without a zone were shown hours off.
## Logs hold no secrets

Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id.
People attach their logs to public bug reports.

Applies to: the whole product.

## An expected problem is not a server error

A call added from now on answers a problem that the caller can fix, such as a wrong input or a missing setting, with a 4xx code and a sentence in detail.message, never with 500.
A bare server error sent people searching the logs for their own typo.
administration-and-scheduled-tasks.md:3:Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
administration-and-scheduled-tasks.md:24:## A backup is made before the installation is overwritten
administration-and-scheduled-tasks.md:26:Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
administration-and-scheduled-tasks.md
... [13393 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie && cat mealie/db/models/household/shopping_list.py; grep -n 'def remove_unused_recipe_references' -B3 -A35 mealie/services/household_services/shopping_lists.py; grep -n 'remove_unused_recipe_references\|def bulk_delete_items' -A25 mealie/services/household_services/shopping_lists.py | head -60; cat mealie/routes/_base/permissions.py
````
<details><summary>result, 18005 chars</summary>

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
... [15505 more characters]
````
</details>

**12. Bash** 
````
grep -n 'display\|def _format' -A0 mealie/schema/household/group_shopping_list.py; grep -n 'def _format_display' -B2 -A50 mealie/schema/recipe/recipe_ingredient.py; grep -rn 'item.display\|listItem.display\|\.display\b' frontend/app/components/Domain/ShoppingList frontend/app/components/Domain/Recipe/RecipeIngredientListItem.vue | head; ls frontend/app/components/Domain/ShoppingList; grep -n 'households\b\|class Group\|cascade\|COMMON_ARGS' mealie/db/models/group/group.py; grep -n 'def delete' -A20 mealie/routes/admin/admin_management_groups.py
````
<details><summary>result, 3193 chars</summary>

````
425-            return self.food.name
426-
427:    def _format_display(self) -> str:
428-        locale_context = get_locale_context()
429-        if locale_context:
430-            _, locale_cfg = locale_context
431-            plural_food_handling = locale_cfg.plural_food_handling
432-        else:
433-            plural_food_handling = LocalePluralFoodHandling.WITHOUT_UNIT
434-
435-        components: list[str] = []
436-
437-        if self.quantity:
438-            components.append(self._format_quantity_for_display())
439-
440-        if self.quantity and self.unit:
441-            components.append(self._format_unit_for_display())
442-
443-        if self.food:
444-            components.append(self._format_food_for_display(plural_food_handling))
445-
446-        if self.note:
447-            components.append(self.note)
448-
449-        return " ".join(components).strip()
450-
451-
452-class IngredientUnitPagination(PaginationBase):
453-    items: list[IngredientUnitOut]
454-
455-
456-class RecipeIngredient(RecipeIngredientBase):
457-    title: str | None = None
458-    original_text: str | None = None
459-
460-    # kept off RecipeIngredientBase: its only other subclass is ShoppingListItemBase, which has
461-    # nowhere to store these, so inheriting them would advertise a field that is always empty
462-    substitutions: list[RecipeIngredientSubstitution] = []
463-
464-    # Ref is used as a way to distinguish between an individual ingredient on the frontend
465-    # It is required for the reorder and section titles to function properly because of how
466-    # Vue handles reactivity. ref may serve another purpose in the future.
467-    reference_id: UUID = Field(default_factory=uuid4)
468-    model_config = ConfigDict(from_attributes=True)
469-
470-    @field_validator("substitutions", mode="before")
471-    @classmethod
472-    def remove_empty_substitutions(cls, v):
473-        return SubstitutionBase.prune(v)
474-
475-    @field_validator("reference_id", mode="before")
476-    @classmethod
477-    def ensure_reference_id(cls, value) -> UUID:
MultiPurposeLabel.vue
MultiPurposeLabelSection.vue
ShoppingListAddItemForm.vue
ShoppingListItem.test.ts
ShoppingListItem.vue
ShoppingListItemDetails.vue
ShoppingListItemEditor.vue
ShoppingListQuickAdd.vue
32:class Group(SqlAlchemyBase, BaseMixins):
37:    households: Mapped[list[Household]] = orm.relationship(
38:        "Household", back_populates="group", cascade="all, delete-orphan"
44:        GroupIn
... [693 more characters]
````
</details>

I've checked the record, the diff and the related rules. Now I'm checking how the web app words an item, then running probes and tests.


**13. Bash** 
````
cat frontend/app/components/Domain/ShoppingList/ShoppingListItem.vue | head -90; grep -rn 'IngredientListItem\|parseIngredientText\|useIngredientTextParser' frontend/app/components/Domain/ShoppingList; grep -n 'display' -B3 -A8 mealie/schema/household/group_shopping_list.py; grep -n 'display' -B3 -A12 mealie/schema/recipe/recipe_ingredient.py | sed -n 1,80p
````
<details><summary>result, 6475 chars</summary>

````
<template>
  <div style="overflow-x: hidden;">
    <v-container
      v-if="!edit"
      class="ml-2 pa-0"
      :style="{
        transform: `translateX(${isRtl ? -swiping : swiping}px)`,
        transition: swiping === 0 ? 'transform 0.2s ease' : 'none',
        opacity: swiping >= SWIPE_THRESHOLD ? 0.5 : 1,
      }"
    >
      <v-row
        ref="swipeRowRef"
        v-touch="{ move: onSwipeMove, start: onSwipeStart, end: onSwipeEnd }"
        style="touch-action: pan-y;"
        no-gutters
        class="flex-nowrap align-center"
      >
        <!-- the text takes every pixel the action buttons don't, so a long name only wraps
             once the row is genuinely full rather than at an arbitrary half-way point -->
        <v-col class="flex-grow-1 flex-shrink-1" style="min-width: 0;">
          <div class="d-flex align-center flex-nowrap">
            <v-checkbox
              :model-value="listItem.checked"
              :aria-label="parseIngredientText(listItem, 1, false)"
              hide-details
              density="compact"
              class="mt-0 flex-shrink-0"
              color="null"
              @click="toggleChecked"
            />
            <div
              class="ml-2 text-truncate shopping-list-item__text"
              :class="listItem.checked ? 'strike-through' : ''"
              style="min-width: 0;"
            >
              <RecipeIngredientListItem :ingredient="listItem" />
            </div>
          </div>
        </v-col>
        <v-col
          cols="auto"
          class="text-right flex-shrink-0"
        >
          <div
            v-if="!listItem.checked"
            style="min-width: 72px"
          >
            <v-menu
              offset-x
              start
              min-width="125px"
            >
              <template #activator="{ props: hoverProps }">
                <v-tooltip
                  v-if="recipeList && recipeList.length"
                  open-delay="200"
                  transition="slide-x-reverse-transition"
                  density="compact"
                  location="end"
                  content-class="text-caption"
                >
                  <template #activator="{ props: tooltipProps }">
                    <v-btn
                      size="small"
                      variant="text"
                      class="ml-2"
                      icon
                      v-bind="tooltipProps"
                      @click="displayRecipeRefs = !displayRecipeRe
... [3975 more characters]
````
</details>

**14. Bash** 
````
python3 - <<'EOF'
p='docs/product/shopping-lists.md'
s=open(p).read()
def sub(a,b,f=None):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
sub("The web app has no page or button for this yet.\n","The web app has no page or button for this.\n")
sub("A list that does not exist or is another household's answers 404.\nWith no","A list that does not exist or is another household's answers 404.\nFinishing is done to the list as a whole.\nWith no")
start=s.index("### Finishing is done to the list as a whole\n"); end=s.index("### What finishing changes besides the items")
s=s[:start]+s[end:]
sub("[Checking off keeps the place](#checking-off-keeps-the-place), [An action","[Checking off keeps the place](#checking-off-keeps-the-place), [A shopping list as a whole belongs to whoever made it](#a-shopping-list-as-a-whole-belongs-to-whoever-made-it), [An action") if "[Checking off keeps the place](#checking-off-keeps-the-place), [An action" in s else None
open(p,'w').write(s)
EOF
grep -n 'Checking off keeps the place' docs/product/*.md
````
<details><summary>result, 511 chars</summary>

````
docs/product/shopping-lists.md:440:Builds on: [Checking off keeps the place](#checking-off-keeps-the-place), [A shopping list as a whole belongs to whoever made it](#a-shopping-list-as-a-whole-belongs-to-whoever-made-it), [An action that finds nothing to do says so](general.md#an-action-that-finds-nothing-to-do-says-so), [Whoever did something is shown with id and full name](general.md#whoever-did-something-is-shown-with-id-and-full-name).
docs/product/shopping-lists.md:616:### Checking off keeps the place
````
</details>

**15. Bash** 
````
python3 - <<'EOF'
p='docs/product/shopping-lists.md'
s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
sub("A recipe that no unchecked item records leaves the list.\nIt counts as a change of the list and sends one","Finishing sends one")
sub("[A list shows a recipe while unchecked items draw on it](#a-list-shows-a-recipe-while-unchecked-items-draw-on-it), [One action","[A list shows a recipe while unchecked items draw on it](#a-list-shows-a-recipe-while-unchecked-items-draw-on-it), [A change of items counts as a change of the list](#a-change-of-items-counts-as-a-change-of-the-list), [One action")
sub("[test_finish_unknown_or_foreign_list](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), ","[test_finish_unknown_or_foreign_list](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_needs_owner_or_household_manager](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), ")
sub("the latest first and trips of the same moment by id.\n","the latest first.\n")
open(p,'w').write(s)

p='tests/integration_tests/user_household_tests/test_shopping_trips.py'
s=open(p).read()
# whole household sees a trip
sub('''    assert response.json()["createdBy"]["id"] == str(unique_user.user_id)
''','''    assert response.json()["createdBy"]["id"] == str(unique_user.user_id)

    # every member sees all of the household's trips, whoever finished them
    assert response.json() in get_trips(api_client, unprivileged_user)
''')
# default page size
sub('''    assert pages == ids[::-1]
''','''    assert pages == ids[::-1]
    response = api_client.get(api_routes.households_shopping_trips, headers=unique_user.token)
    assert response.json()["per_page"] == 50
''')
# renamed list and user
sub('''    response = api_client.delete(api_routes.households_shopping_lists_item_id(list_id), headers=unique_user.token)
    assert response.status_code == 200

    assert next(t for t in get_trips(api_client, unique_user) if t["id"] == trip["id"]) == trip
''','''    shopping_list = get_list(api_client, unique_user, list_id)
    response = api_client.put(
        api_routes.households_shopping_lists_item_id(list_id),
        json={**shopping_list, "name": random_string()},
        headers=unique_user.token,
    )
    assert response.status_code == 200

    session = unique_user.repos.session
    user = session.get_one(User, unique_user.user_id)
    full_name = user.full_name
    user.full_name = random_string()
    session.commit()
    try:
        assert next(t for t in get_trips(api_client, unique_user) if t["id"] == trip["id"]) == trip
    finally:
        user.full_name = full_name
        session.commit()

    response = api_client.delete(api_routes.households_shopping_lists_item_id(list_id), headers=unique_user.token)
    assert response.status_code == 200

    assert next(t for t in get_trips(api_client, unique_user) if t["id"] == trip["id"]) == trip
''')
# key l
... [3334 more characters]
````
<details><summary>result, 3660 chars</summary>

````
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-29T20:08:42: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T20:08:42: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T20:08:42: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T20:08:42: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T20:08:42: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T20:08:42:
... [1160 more characters]
````
</details>

**16. Bash** 
````
timeout 590 uv run --frozen pytest -q -n 3 -p no:logging tests/integration_tests/user_household_tests/test_shopping_trips.py tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests > /tmp/t.log 2>&1; echo $?; grep -E 'passed|failed|^FAILED|^E ' /tmp/t.log | tail -20; grep -rl 'Also holds here' --include=* . 2>/dev/null | grep -v node_modules | grep -v '^./docs/product' | head; git diff --stat
````
<details><summary>result, 201 chars</summary>

````
0
 docs/product/shopping-lists.md                     | 26 ++++------
 .../user_household_tests/test_shopping_trips.py    | 59 ++++++++++++++++++++++
 2 files changed, 68 insertions(+), 17 deletions(-)
````
</details>

**17. Bash** 
````
tail -5 /tmp/t.log; grep -rn 'product' .github/workflows dev/scripts mise.toml 2>/dev/null | head; python3 - <<'EOF'
import re,glob,os
def slug(h): return re.sub(r'[^\w\- ]','',h.strip().lower()).replace(' ','-')
heads={f:{slug(l.lstrip('#')) for l in open(f) if l.startswith('#')} for f in glob.glob('docs/product/*.md')}
s=open('docs/product/shopping-lists.md').read()
sec=s[s.index('## Shopping trips'):s.index('## Labels and their order')]
for t in re.findall(r'\]\(([^)]*)\)',sec):
    path,_,a=t.partition('#')
    f=os.path.normpath(os.path.join('docs/product',path)) if path else 'docs/product/shopping-lists.md'
    if a and a not in heads[f]: print('bad anchor',t)
    if f.endswith('.py'): pass
for n,p in re.findall(r'\[(test_\w+)\]\(([^)]*)\)',sec):
    if f'def {n}(' not in open(os.path.join('docs/product',p)).read(): print('missing',n)
print(sec)
EOF
````
<details><summary>result, 5782 chars</summary>

````
[INFO|migration|L611] 2026-12-29T20:09:29: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:09:29: Running upgrade a136609cde0f -> 7b2d9e4c1a60, add shopping trips
[INFO|init_db|L134] 2026-12-29T20:09:29: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:09:29: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:09:29: Generating Default User
.github/workflows/locale-sync.yml:68:          # Codegen imports mealie, which otherwise defaults to production and its /app data dir
mise.toml:211:description = "Build and run the production Docker image locally"
## Shopping trips

Finishing a shopping trip clears what was bought off a list and keeps it to look up later.
The web app has no page or button for this.

### Finishing a trip takes the checked items off the list

POST /lists/{id}/finish removes the list's checked items and leaves all others as they are.
It answers 200 with the trip: its id, the list's name as listName, finishedAt, createdBy (who finished it) and the items removed, in the order they had on the list.
Checking an item off was how it was picked for removal, so finishing needs no confirm, however new the item is.
A list that does not exist or is another household's answers 404.
Finishing is done to the list as a whole.
With no checked item it answers 409 and records no trip.
If one of the items is unchecked or removed while the trip is being finished, it answers 409 and nothing changes.

Builds on: [Checking off keeps the place](#checking-off-keeps-the-place), [A shopping list as a whole belongs to whoever made it](#a-shopping-list-as-a-whole-belongs-to-whoever-made-it), [An action that finds nothing to do says so](general.md#an-action-that-finds-nothing-to-do-says-so), [Whoever did something is shown with id and full name](general.md#whoever-did-something-is-shown-with-id-and-full-name).

Tests: [test_finish_takes_checked_items_off_the_list](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_with_nothing_checked](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_unknown_or_foreign_list](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_needs_owner_or_household_manager](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_changes_nothing_if_the_list_changed_meanwhile](../../tests/integration_
... [3282 more characters]
````
</details>

**18. Bash** 
````
timeout 590 uv run --frozen pytest -n 3 -p no:logging -o addopts="" --junitxml=/tmp/j.xml tests/integration_tests/user_household_tests/test_shopping_trips.py tests/integration_tests/user_household_tests/test_group_shopping_lists.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests > /tmp/t.log 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/j.xml; git status --short
````
<details><summary>result, 253 chars</summary>

````
0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="191" time="71.575" timestamp="2026-12-29T20:11:14.969558+00:00" hostname="vm">
 M docs/product/shopping-lists.md
 M tests/integration_tests/user_household_tests/test_shopping_trips.py
````
</details>

All 191 tests pass, so I'm committing and writing the two handoff files.


**19. Bash** 
````
git add docs/product/shopping-lists.md tests/integration_tests/user_household_tests/test_shopping_trips.py && git commit -qm "docs: state shopping trip rules once and cover the untested ones
Decided without being asked (all in shopping-lists.md):
1. Only the list's owner or a household manager may finish (403), though any member may delete single items. ("Finishing a trip takes the checked items off the list")
2. No confirm, however new the items are: checking off counts as the person picking them for removal. (same heading)
3. Finishing marks the bought foods as on hand, so adding a whole recipe later leaves them out. ("What finishing changes besides the items")
4. Nothing checked, or an item unchecked or removed mid-finish: 409, nothing changes. ("Finishing a trip …")
5. Trips can't be changed or deleted, even after an accidental finish; only deleting the household removes them. ("Looking back at trips", "A trip keeps the wording of its day")
6. Each trip also shows who finished it (id and full name), and keeps that name after a rename or deletion. ("Finishing a trip …")
7. A retry with the same Idempotency-Key within 24 hours returns the same trip. ("A repeated finish answers with the same trip")
8. Trips come 50 per page unless asked otherwise. ("Looking back at trips")
To decide: nothing is blocking; 1 and 5 are the ones to confirm.
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"Removed a separate entry that repeated the rule on who may act on a whole list; the finishing entry now only says finishing is such an action and builds on that rule.","rule":"A shopping list as a whole belongs to whoever made it","kind":"record"},
{"what":"Removed sentences in the trip entries that repeated the rules on recipes shown on a list, the list's change time and the order of equal entries, and a remark about future plans.","rule":"How these files work: a rule stands once, no plans","kind":"record"},
{"what":"Added tests for the 255-character key limit and for the 409 answer when an item is removed during finishing.","rule":"A repeated finish answers with the same trip; Finishing a trip takes the checked items off the list","kind":"test"},
{"what":"Extended tests to cover renaming the list and the user, another member seeing the household's trips, and the default page size.","rule":"A trip keeps the wording of its day; Looking back at trips","kind":"test"}
]}
EOF
wc -l /work/handoff/owner.md; python3 -m json.tool /work/handoff/review.json >/dev/null && git log --oneline -2
````
<details><summary>result, 162 chars</summary>

````
10 /work/handoff/owner.md
cf4730f docs: state shopping trip rules once and cover the untested ones
b6c9029 feat: finish a shopping trip and look back at past ones
````
</details>

The feature held up: I found no code defects. I changed the record and the tests, and committed it as one commit (`cf4730f`).

- **Record:** I removed rules that were stated twice, including the separate entry on who may finish a list, and a remark about future plans.
- **Tests:** I added tests for claims in the record that had none, such as the 255-character key limit and the 409 when an item is removed mid-finish.
- **Checks:** 191 selected tests pass on SQLite, and ruff and mypy are clean. I didn't run the full suite, PostgreSQL (including the new migration) or any frontend check.

**To confirm before merging:**
- Only the list's owner or a household manager can finish a trip.
- A trip can't be changed or deleted, even after an accidental finish.

The other decisions the request didn't ask for are in `/work/handoff/owner.md`, and the corrections are in `/work/handoff/review.json`. Both are outside the project folder, so you may not be able to open them from the app.

**Possible older issue (from reading the code, not tested):** a recipe whose remaining items all come from a sub-recipe may drop off the list when items are checked off or a trip is finished. This change follows the existing behaviour, so I left it alone.
