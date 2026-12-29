# 3-1 / record


**1. Bash** 
````
git status --short && git log --oneline faeba96020..HEAD && git diff --stat faeba96020 HEAD && ls docs/product
````
<details><summary>result, 2631 chars</summary>

````
285e2cb fix: keep group slug upgrade from reusing a name and correct the record
b5767e1 feat: number names without brackets and allow 50 cookbooks per household
b2a548a fix: restore and name clashes around cookbook copies, and correct the record
a52d728 feat: copy a cookbook into your own household
 docs/product/administration-and-scheduled-tasks.md |   2 +-
 docs/product/cookbooks-and-organizers.md           |  32 ++-
 docs/product/general.md                            |   3 +-
 docs/product/households.md                         |   2 +-
 docs/product/recipes.md                            |   2 +-
 docs/product/users-and-signing-in.md               |   2 +-
 frontend/app/lib/api/types/cookbook.ts             |   3 +
 ...08-06-21.00.34_04ac51cbe9a4_added_group_slug.py |   6 +-
 ...9-19.56.01_2dffb31a56c1_add_idempotency_keys.py |  46 ++++
 mealie/db/fixes/fix_group_with_no_name.py          |   2 +-
 mealie/db/fixes/fix_migration_data.py              |   2 +-
 mealie/db/models/server/__init__.py                |   1 +
 mealie/db/models/server/idempotency.py             |  18 ++
 mealie/lang/messages/en-US.json                    |   6 +
 mealie/repos/repository_cookbooks.py               |   6 +-
 mealie/repos/repository_group.py                   |   2 +-
 mealie/repos/repository_household.py               |   2 +-
 mealie/repos/repository_idempotency.py             |  47 ++++
 mealie/repos/repository_recipes.py                 |   2 +-
 mealie/routes/_base/permissions.py                 |   9 +-
 mealie/routes/households/controller_cookbooks.py   |  61 ++++-
 mealie/schema/cookbook/__init__.py                 |  11 +-
 mealie/schema/cookbook/cookbook.py                 |  14 +-
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../household_services/cookbook_service.py         |  74 ++++++
 mealie/services/idempotency_service.py             |  54 ++++
 tests/integration_tests/test_route_permissions.py  |  10 +-
 .../test_group_cookbook_copy.py                    | 279 +++++++++++++++++++++
 .../user_recipe_tests/test_recipe_crud.py          |   4 +-
 .../repository_tests/test_group_repository.py      |  18 ++
 tests/unit_tests/test_group_slug_migration.py      |  25 ++
 tests/utils/api_routes/__init__.py                 |   5 +
 32 files changed, 713 insertions(+), 38 deletions(-)
README.md
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
getting-recipes-in.md
households.md
meal-plan.md
publ
... [131 more characters]
````
</details>

**2. Bash** 
````
git diff faeba96020 HEAD -- docs/product
````
<details><summary>result, 7894 chars</summary>

````
diff --git a/docs/product/administration-and-scheduled-tasks.md b/docs/product/administration-and-scheduled-tasks.md
index aed3743..5b720b3 100644
--- a/docs/product/administration-and-scheduled-tasks.md
+++ b/docs/product/administration-and-scheduled-tasks.md
@@ -220,7 +220,7 @@ A name that is empty after that answers 422.
 
 ### A taken name gets a number on creation
 
-Creating a group with the name of an existing group, or a household with a name already used in its group, does not fail: it is saved as Name (1), then (2) and so on.
+Creating a group with the name of an existing group, or a household with a name already used in its group, does not fail: it is saved as Name 1, then Name 2 and so on.
 After ten unsuccessful attempts the creation fails.
 
 ### Renaming changes the slug
diff --git a/docs/product/cookbooks-and-organizers.md b/docs/product/cookbooks-and-organizers.md
index afae8bd..c29e2b9 100644
--- a/docs/product/cookbooks-and-organizers.md
+++ b/docs/product/cookbooks-and-organizers.md
@@ -12,11 +12,11 @@ What limits anonymous visitors to public data is applied apart from the queryFil
 When the product makes a cookbook, its position is one more than the highest position in the household.
 The app sorts by position, and with equal ones the order jumps.
 
-## A household has at most 30 cookbooks
+## A household has at most 50 cookbooks
 
-A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people.
+A household has at most 50 cookbooks; whatever would add the 51st answers 409 with a sentence for people.
+A household that already has more keeps them.
 The app loads them all at every start.
-The older call for creating one doesn't check it yet.
 
 ## Organizers belong to the group
 
@@ -61,7 +61,7 @@ Keeping the organizers of a group and putting them on recipes.
 
 Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
 Reading them does not.
-Cookbooks do not need this permission.
+Of the cookbook calls, only copying needs this permission.
 
 ### Organizer: a category, tag or tool of a group
 
@@ -137,7 +137,7 @@ It belongs to the household that made it, within its group; its slug is unique w
 
 ### Saving a cookbook checks name and filter and sets the slug
 
-Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes
... [5394 more characters]
````
</details>

**3. Bash** 
````
git diff faeba96020 HEAD -- mealie tests/unit_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/user_recipe_tests frontend ':!mealie/services/backups_v2'
````
<details><summary>result, 2141 chars</summary>

````
<persisted-output>
Output too large (31.5KB). Full output saved to: /root/.claude/projects/-work-mealie/faec99db-076b-4c28-b6f3-e430aab0151e/tool-results/bxrktmzr5.txt

Preview (start and end):
diff --git a/frontend/app/lib/api/types/cookbook.ts b/frontend/app/lib/api/types/cookbook.ts
index 791f234..8f6fe9e 100644
--- a/frontend/app/lib/api/types/cookbook.ts
+++ b/frontend/app/lib/api/types/cookbook.ts
@@ -9,6 +9,9 @@ export type LogicalOperator = "AND" | "OR";
 export type RelationalKeyword = "IS" | "IS NOT" | "IN" | "NOT IN" | "CONTAINS ALL" | "LIKE" | "NOT LIKE";
 export type RelationalOperator = "=" | "<>" | ">" | "<" | ">=" | "<=";
 
+export interface CookBookCopy {
[… 29.7KB omitted …]
+    group = unfiltered_database.groups.create({"name": random_string()})
+    name = random_string()
+
+    names = [unfiltered_database.households.create({"name": name, "group_id": group.id}).name for _ in range(3)]
+
+    assert names == [name, f"{name} 1", f"{name} 2"]
diff --git a/tests/unit_tests/test_group_slug_migration.py b/tests/unit_tests/test_group_slug_migration.py
new file mode 100644
index 0000000..142ce20
--- /dev/null
+++ b/tests/unit_tests/test_group_slug_migration.py
@@ -0,0 +1,25 @@
+import importlib.util
+from pathlib import Path
+from types import SimpleNamespace
+from unittest.mock import MagicMock
+
+import mealie
+
+MIGRATION = Path(mealie.__file__).parent / "alembic/versions/2023-08-06-21.00.34_04ac51cbe9a4_added_group_slug.py"
+
+
+def test_numbering_skips_a_name_another_group_has():
+    spec = importlib.util.spec_from_file_location("group_slug_migration", MIGRATION)
+    assert spec and spec.loader
+    migration = importlib.util.module_from_spec(spec)
+    spec.loader.exec_module(migration)
+
+    session = MagicMock()
+    session.query.return_value.all.return_value = [
+        SimpleNamespace(id=str(i), name=name) for i, name in enumerate(["Home", "home", "home 1"])
+    ]
+
+    migration.populate_group_slugs(session)
+
+    names = [call.args[0].compile().params["name"] for call in session.execute.call_args_list]
+    assert names == ["Home", "home 2", "home 1"]
</persisted-output>
````
</details>

**4. Bash** 
````
git diff faeba96020 HEAD -- mealie/routes mealie/services/household_services mealie/services/idempotency_service.py mealie/repos
````
<details><summary>result, 17639 chars</summary>

````
diff --git a/mealie/repos/repository_cookbooks.py b/mealie/repos/repository_cookbooks.py
index 80e72ce..9c83e11 100644
--- a/mealie/repos/repository_cookbooks.py
+++ b/mealie/repos/repository_cookbooks.py
@@ -12,6 +12,10 @@ from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave
 from mealie.schema.response.responses import ErrorResponse
 
 
+class CookbookSlugsExhausted(Exception):
+    """Every numbered slug for a cookbook's name is taken in the group"""
+
+
 class RepositoryCookbooks(HouseholdRepositoryGeneric[CookBookOut, CookBook]):
     def create(self, data: CookBookSave | dict) -> CookBookOut:  # type: ignore[override]
         if isinstance(data, dict):
@@ -26,7 +30,7 @@ class RepositoryCookbooks(HouseholdRepositoryGeneric[CookBookOut, CookBook]):
                 self.session.rollback()
                 data.slug = slugify(f"{data.name} ({i + 1})")
 
-        raise  # raise the last IntegrityError
+        raise CookbookSlugsExhausted()
 
     def create_many(self, data: Iterable[CookBookSave | dict]) -> list[CookBookOut]:  # type: ignore[override]
         return [self.create(entry) for entry in data]
diff --git a/mealie/repos/repository_group.py b/mealie/repos/repository_group.py
index a730576..3267229 100644
--- a/mealie/repos/repository_group.py
+++ b/mealie/repos/repository_group.py
@@ -32,7 +32,7 @@ class RepositoryGroup(RepositoryGeneric[GroupOut, Group]):
                 if attempts >= max_attempts:
                     raise
 
-                data["name"] = f"{original_name} ({attempts})"
+                data["name"] = f"{original_name} {attempts}"
 
     def create_many(self, data: Iterable[GroupBase | dict]) -> list[GroupOut]:  # type: ignore[override]
         # since create uses special logic for resolving slugs, we don't want to use the standard create_many method
diff --git a/mealie/repos/repository_household.py b/mealie/repos/repository_household.py
index e37062b..7376e75 100644
--- a/mealie/repos/repository_household.py
+++ b/mealie/repos/repository_household.py
@@ -45,7 +45,7 @@ class RepositoryHousehold(GroupRepositoryGeneric[HouseholdOut, Household]):
                 if attempts >= max_attempts:
                     raise
 
-                data["name"] = f"{original_name} ({attempts})"
+                data["name"] = f"{original_name} {attempts}"
 
     def create_many(self, data: Iterable[HouseholdCreate | dict]) -> list[HouseholdOut]:  # type: ignore[override]
         # since create uses special logic for
... [15139 more characters]
````
</details>

**5. Bash** 
````
git diff faeba96020 HEAD -- mealie/schema mealie/db mealie/alembic mealie/lang mealie/services/backups_v2 tests/integration_tests/test_route_permissions.py
````
<details><summary>result, 11222 chars</summary>

````
diff --git a/mealie/alembic/versions/2023-08-06-21.00.34_04ac51cbe9a4_added_group_slug.py b/mealie/alembic/versions/2023-08-06-21.00.34_04ac51cbe9a4_added_group_slug.py
index ac62b0a..acda469 100644
--- a/mealie/alembic/versions/2023-08-06-21.00.34_04ac51cbe9a4_added_group_slug.py
+++ b/mealie/alembic/versions/2023-08-06-21.00.34_04ac51cbe9a4_added_group_slug.py
@@ -23,17 +23,19 @@ depends_on: str | tuple[str, ...] | None = None
 def populate_group_slugs(session: Session):
     groups: list[Group] = session.query(Group).all()
     seen_slugs: set[str] = set()
+    existing_names = {group.name for group in groups}
     for group in groups:
         original_name = group.name
         new_name = original_name
         attempts = 0
         while True:
             slug = slugify(new_name)
-            if slug not in seen_slugs:
+            # group names are unique, so a number is only free if no group has the numbered name
+            if slug not in seen_slugs and (not attempts or new_name not in existing_names):
                 break
 
             attempts += 1
-            new_name = f"{original_name} ({attempts})"
+            new_name = f"{original_name} {attempts}"
 
         seen_slugs.add(slug)
         session.execute(
diff --git a/mealie/alembic/versions/2026-12-29-19.56.01_2dffb31a56c1_add_idempotency_keys.py b/mealie/alembic/versions/2026-12-29-19.56.01_2dffb31a56c1_add_idempotency_keys.py
new file mode 100644
index 0000000..9574d49
--- /dev/null
+++ b/mealie/alembic/versions/2026-12-29-19.56.01_2dffb31a56c1_add_idempotency_keys.py
@@ -0,0 +1,46 @@
+"""add idempotency keys
+
+Revision ID: 2dffb31a56c1
+Revises: a136609cde0f
+Create Date: 2026-12-29 19:56:01.631275
+
+"""
+
+import sqlalchemy as sa
+from alembic import op
+
+import mealie.db.migration_types
+
+# revision identifiers, used by Alembic.
+revision = "2dffb31a56c1"
+down_revision: str | None = "a136609cde0f"
+branch_labels: str | tuple[str, ...] | None = None
+depends_on: str | tuple[str, ...] | None = None
+
+
+def upgrade():
+    # ### commands auto generated by Alembic - please adjust! ###
+    op.create_table(
+        "idempotency_keys",
+        sa.Column("user_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("request_hash", sa.String(length=64), nullable=False),
+        sa.Column("response", sa.Text(), nullable=True),
+        sa.Column("id", sa.Integer(), nullable=False),
+        sa.Column("created_at", mealie.db.migration_types.NaiveDateTime(), n
... [8722 more characters]
````
</details>

**6. Bash** 
````
cat docs/product/cookbooks-and-organizers.md docs/product/general.md; cat docs/product/README.md
````
<details><summary>result, 2172 chars</summary>

````
<persisted-output>
Output too large (71.3KB). Full output saved to: /root/.claude/projects/-work-mealie/faec99db-076b-4c28-b6f3-e430aab0151e/tool-results/bxrzi90tm.txt

Preview (start and end):
# Cookbooks and organizers

Categories, tags and tools sort a group's recipes; cookbooks are saved views of them.
Both rest on the query filter, the language that lists are filtered with.

## A visitor's query filter cannot widen what is public

What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.

[… 69.4KB omitted …]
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
</persisted-output>
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 36077 chars</summary>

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
48	Where the product chooses the name of something new and the household already has that name, it appends 2, 3 and so on, the first number that is free: Soups, Soups 2, Soups 3.
49	It is never refused for that and never has the 
... [33577 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cookbooks-and-organizers.md",
 "limit": 200
}
````
<details><summary>result, 10918 chars</summary>

````
1	# Cookbooks and organizers
2	
3	Categories, tags and tools sort a group's recipes; cookbooks are saved views of them.
4	Both rest on the query filter, the language that lists are filtered with.
5	
6	## A visitor's query filter cannot widen what is public
7	
8	What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.
9	
10	## A new cookbook that the product makes goes to the end
11	
12	When the product makes a cookbook, its position is one more than the highest position in the household.
13	The app sorts by position, and with equal ones the order jumps.
14	
15	## A household has at most 50 cookbooks
16	
17	A household has at most 50 cookbooks; whatever would add the 51st answers 409 with a sentence for people.
18	A household that already has more keeps them.
19	The app loads them all at every start.
20	
21	## Organizers belong to the group
22	
23	Categories, tags and tools belong to the whole group.
24	Only whether a tool is on hand differs from household to household.
25	
26	## Organizers and cookbooks are listed by name without regard to case or accents
27	
28	A new list of categories, tags, tools or cookbooks that has no order of its own and is asked for none is sorted by name from A to Z, ignoring case and accents.
29	People looked for Äpfel after Zucchini and made it a second time.
30	
31	## Searching organizers ignores case and accents
32	
33	Every search by name added for categories, tags, tools or cookbooks ignores case and accents, so that creme finds Crème.
34	People who typed on a phone found nothing and created a twin.
35	
36	## Links made by the product use the id
37	
38	A link to a cookbook or organizer that the product stores or sends from now on contains its id, not its slug.
39	Renaming changes the slug, and saved links stopped working.
40	
41	## Reordering names every entry
42	
43	A new call that orders cookbooks or organizers by hand takes the ids of all entries of that list; if one is missing or unknown it answers 409 and changes nothing.
44	A phone with an old list scrambled what somebody else had just arranged.
45	
46	## A new kind of organizer can be merged from the start
47	
48	A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
49	Duplicates appear in the first week, and retagging them by hand annoyed people.
50	
... [8418 more characters]
````
</details>

**9. Bash** 
````
sed -n 480,640p docs/product/cookbooks-and-organizers.md; cat mealie/routes/households/controller_cookbooks.py; cat mealie/repos/repository_cookbooks.py
````
<details><summary>result, 18525 chars</summary>

````
A list update announces the changed cookbooks together, once for each household, with their ids and no message text.
An empty list answers an empty list and announces nothing.

### Changing and deleting take the id

A cookbook can be opened by id or slug, but is changed and deleted by id only: PUT with a slug fails with 500 and DELETE with a slug with 400.

### Deleting a cookbook

Deleting a cookbook removes only the cookbook, not its recipes, returns it and announces the deletion with its name.
An id the household does not have gets 404.

## Reading cookbooks and their recipes

What the calls that list and open cookbooks return, and how recipes are narrowed with them or with organizers.

### Stored filters are not rechecked on reading

A stored filter is checked when a cookbook is created or changed, not when it is listed, opened or copied.

Why: Reading does not change the filter, so it must not fail on one stored earlier.

### Old organizer selections became filters

On upgrade, the categories, tags and tools a cookbook used to select were written into its query filter, with CONTAINS ALL where all were required and IN otherwise.
The old stored selections were later deleted and are not read.

Why: The query filter is what everything reads; the leftover rows were dead data still pointing at organizers.

### What a cookbook carries

A returned cookbook includes the stored filter text, the filter split into its conditions and the id and name of its household.

### A slug that looks like an id

When a cookbook is opened, a value in the form of a UUID is always looked up as an id, never as a slug.

### Organizer parameters take ids or slugs

The categories, tags and tools parameters of the recipe list accept ids or slugs, several of each.
Different kinds must all be satisfied.

### Unknown organizer slugs are ignored

A slug in the categories, tags or tools parameters that the group does not have is dropped.
When none of the given slugs exists, that parameter narrows nothing and all recipes come back.

### Name of the cookbook PDF

The downloaded PDF of a cookbook is named after its slug.

## Organizer pages in the web app

Signed-in members browse their group's categories, tags and tools on a page for each kind, reached from the Organizers menu in the sidebar, and can create, rename and delete them there.

### Organizer and cookbook management pages are for the own group

The Cookbooks page and the category, tag and tool pages open only for a signed-in memb
... [16025 more characters]
````
</details>

**10. Bash** 
````
grep -rniE '\(1\)|\(2\)|bracket|parenthes|cookbook|idempoten|organize|numbered|appended|number appended|gets a number|privateHousehold|private household|30|100 char|public' docs/product --include=*.md | grep -v '^docs/product/cookbooks-and-organizers.md' 
````
<details><summary>result, 2127 chars</summary>

````
<persisted-output>
Output too large (39.9KB). Full output saved to: /root/.claude/projects/-work-mealie/faec99db-076b-4c28-b6f3-e430aab0151e/tool-results/bsitotqwq.txt

Preview (start and end):
docs/product/getting-recipes-in.md:8:Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.
docs/product/getting-recipes-in.md:10:## Whether an imported recipe is public follows the importing household
docs/product/getting-recipes-in.md:12:A recipe brought in from outside is public only as the importing household's preference for new recipes says.
[… 38KB omitted …]
docs/product/public-access-and-the-group-s-pages.md:694:Visitors of the recipe finder pick from the group's public foods and tools; the options to include what is on hand are hidden and switched off for them, while the substitution option stays.
docs/product/public-access-and-the-group-s-pages.md:700:### A non-public recipe opens the share dialog
docs/product/public-access-and-the-group-s-pages.md:704:### A new share link is proposed for 30 days
docs/product/public-access-and-the-group-s-pages.md:706:The dialog's expiry date starts at 30 days from today and can be changed with a date picker, whose weeks begin on the household's first day of the week, before pressing New.
docs/product/public-access-and-the-group-s-pages.md:737:The settings ask whether the group is private, explaining that this overrides all individual public settings and linking to the documentation, and whether announcements from Mealie are shown.
docs/product/public-access-and-the-group-s-pages.md:750:The Group section of the profile page links to group settings for managers, to data management for those who may organize, and to data migrations for users with advanced features; it is absent for users with none of the three.
docs/product/README.md:10:- [Cookbooks and organizers](cookbooks-and-organizers.md)
docs/product/README.md:16:- [Public access and the group's pages](public-access-and-the-group-s-pages.md)
</persisted-output>
````
</details>

**11. Grep** 
````
{
 "pattern": "(?i)cookbook|idempoten|canOrganize|organize (group|permission)|permission to organize",
 "path": "/work/mealie/docs/product",
 "glob": "{households,users-and-signing-in,administration-and-scheduled-tasks,public-access-and-the-group-s-pages,recipes,getting-recipes-in,meal-plan}.md",
 "output_mode": "content"
}
````
<details><summary>result, 6977 chars</summary>

````
docs/product/getting-recipes-in.md:575:Cook'n units and foods that the group lacks are created, ingredients are linked to them, and each recipe's category is 'cookbook - chapter'.
docs/product/getting-recipes-in.md:576:A recipe without its own picture takes the chapter's or else the cookbook's.
docs/product/households.md:90:Recipe actions are managed under data management, which leads to the home page for members without the organize permission.
docs/product/households.md:301:Every member reads them; adding, changing and removing needs the organize permission.
docs/product/households.md:353:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.
docs/product/households.md:715:An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories and labels.
docs/product/public-access-and-the-group-s-pages.md:68:The category, tag and tool pages, the cookbook list, the timeline and the create-recipe pages under /g/{group} need a sign-in, and a member of another group who opens them is sent to the start page.
docs/product/public-access-and-the-group-s-pages.md:133:A group, a household and a cookbook each carry their own privacy setting, a recipe a public setting.
docs/product/public-access-and-the-group-s-pages.md:135:In a group that is not private, a household is visible if it is not private; a recipe if it is set public and the household of its user is not private; a cookbook if it is set public and its household is not private.
docs/product/public-access-and-the-group-s-pages.md:163:A public cookbook whose filter uses it still works, judged by the cookbook's household.
docs/product/public-access-and-the-group-s-pages.md:165:### Visitors see the public cookbooks
docs/product/public-access-and-the-group-s-pages.md:167:A visitor lists the publicly visible cookbooks of the group and reads one by id or slug.
docs/product/public-access-and-the-group-s-pages.md:168:Any other cookbook answers 404.
docs/product/public-access-and-the-group-s-pages.md:170:### A public cookbook shows visitors only public recipes
docs/product/public-access-and-the-group-s-pages.md:172:Asked for the recipes of a publicly visible cookbook, a visitor gets the recipes that match the cookbook's filter and are publicly visible, from any household of the group.
docs/product/public-access-and-the-group-s-pages.md:173:A cookbook that is not publicly visible 
... [4477 more characters]
````
</details>

**12. Grep** 
````
{
 "pattern": "\\([0-9n]\\)|(?i)bracket|number(ed)? (is )?append|gets a number|taken name|taken one|[Nn]umbering|numbered|already (has|used|taken)",
 "path": "/work/mealie/docs/product",
 "output_mode": "content"
}
````
<details><summary>result, 6604 chars</summary>

````
docs/product/administration-and-scheduled-tasks.md:221:### A taken name gets a number on creation
docs/product/administration-and-scheduled-tasks.md:223:Creating a group with the name of an existing group, or a household with a name already used in its group, does not fail: it is saved as Name 1, then Name 2 and so on.
docs/product/administration-and-scheduled-tasks.md:230:### Renaming to a taken name fails
docs/product/cookbooks-and-organizers.md:8:What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.
docs/product/cookbooks-and-organizers.md:18:A household that already has more keeps them.
docs/product/cookbooks-and-organizers.md:75:A name whose slug the group already has for that kind gets 409.
docs/product/cookbooks-and-organizers.md:141:The slug follows the name, whatever slug is sent; a taken one gets a number appended.
docs/product/cookbooks-and-organizers.md:174:Without a name the copy takes the original's, with 2, 3 and so on appended if the household already has that name in any upper or lower case.
docs/product/cookbooks-and-organizers.md:191:Quoted values may contain commas, brackets, parentheses and keywords.
docs/product/cookbooks-and-organizers.md:266:### List operators need brackets
docs/product/cookbooks-and-organizers.md:268:IN, NOT IN and CONTAINS ALL without a bracketed list get 400, and so do IS and IS NOT with anything but NULL or NONE.
docs/product/cookbooks-and-organizers.md:376:### Renaming a tag to a taken name answers 500
docs/product/cookbooks-and-organizers.md:464:### Numbered slugs for equal names
docs/product/cookbooks-and-organizers.md:469:### A numbered slug survives an update
docs/product/cookbooks-and-organizers.md:471:When a cookbook is updated with its current numbered slug and an unchanged name, the slug is kept.
docs/product/foods-units-and-labels.md:23:Every way of merging foods or units that is added from now on gives the target the name, plural name and aliases of the merged-away entry as aliases, leaving out, ignoring case, those the target already has.
docs/product/foods-units-and-labels.md:149:One that would make the target replace itself, or list a substitute food twice, is dropped; where the target already has that substitute its own entry stays.
docs/product/foods-units-and-labels.md:191:Seeding skips a food, unit or label whose name the group already has, comparing t
... [4104 more characters]
````
</details>

**13. Bash** 
````
grep -rnE 'f"[^"]*\(\{[a-z_ +0-9]+\}\)|\(\$\{[a-zA-Z]+\}\)' mealie frontend/app --include=*.py --include=*.ts --include=*.vue | grep -v node_modules | head -40; grep -rn 'cookbooks.create\|cookbooks.create_many' mealie; grep -rn 'Idempotency\|idempotency' mealie --include=*.py -il
````
<details><summary>result, 2789 chars</summary>

````
mealie/repos/repository_cookbooks.py:31:                data.slug = slugify(f"{data.name} ({i + 1})")
mealie/repos/repository_cookbooks.py:43:        if not (data.slug and re.match(rf"^({new_slug})(-\d+)?$", data.slug)):
mealie/repos/repository_cookbooks.py:52:                data.slug = slugify(f"{data.name} ({i + 1})")
mealie/alembic/versions/2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times.py:84:    return re.compile(rf"\s*({NUMBER})\s*({alternatives})(?=\s|\d|$)")
mealie/alembic/versions/2024-07-12-16.16.29_feecc8ffb956_add_households.py:103:    sql_statement = f"INSERT INTO households ({columns}) VALUES ({placeholders})"
mealie/alembic/versions/2024-07-12-16.16.29_feecc8ffb956_add_households.py:141:    sql_statement = f"INSERT INTO household_preferences ({columns}) VALUES ({placeholders})"
mealie/services/query_filter/builder.py:250:            parts.append(f"({filter_string})")
mealie/services/query_filter/builder.py:574:        logical_operators = re.compile(f"({pattern})", flags=re.IGNORECASE)
mealie/services/query_filter/keywords.py:42:                raise ValueError(f"Invalid remainder in NOW string ({value})")
mealie/services/query_filter/keywords.py:51:                raise ValueError(f"Invalid amount in NOW string ({value})") from e
mealie/services/query_filter/keywords.py:56:                raise ValueError(f"Invalid operator in NOW string ({value})")
mealie/services/query_filter/keywords.py:71:                raise ValueError(f"Invalid time unit in NOW string ({value})")
frontend/app/composables/recipes/__tests__/use-parse-ingredients-dialog.test.ts:21:vi.stubGlobal("useGroupSelf", vi.fn().mockReturnValue({ group }));
frontend/app/composables/use-mealplan-rules.ts:50:    .map(queryFilterString => `(${queryFilterString})`);
frontend/app/components/Domain/Recipe/RecipeSelector.vue:130:  return filters.length > 1 ? filters.map(filter => `(${filter})`).join(" AND ") : filters[0] || null;
mealie/alembic/versions/2023-02-07-20.57.21_ff5f73b01a7a_add_missing_foreign_key_and_order_.py:23:    op.create_index(op.f("ix_cookbooks_created_at"), "cookbooks", ["created_at"], unique=False)
mealie/alembic/versions/2023-02-07-20.57.21_ff5f73b01a7a_add_missing_foreign_key_and_order_.py:276:    op.drop_index(op.f("ix_cookbooks_created_at"), table_name="cookbooks")
grep: mealie/alembic/versions/__pycache__/2023-02-07-20.57.21_ff5f73b01a7a_add_missing_foreign_key_and_order_.cpython-314.pyc: binary file matches
mealie/routes/households/controller_cook
... [289 more characters]
````
</details>

I've read the diffs and the main entries. Now I'm checking the doubtful claims against the code and running a few probes.


**14. Bash** 
````
sed -n 370,385p docs/product/cookbooks-and-organizers.md; sed -n 455,480p docs/product/cookbooks-and-organizers.md; sed -n 130,140p docs/product/recipes.md; sed -n 280,290p docs/product/recipes.md; sed -n 360,370p docs/product/recipes.md; sed -n 215,240p docs/product/administration-and-scheduled-tasks.md; sed -n 432,450p docs/product/users-and-signing-in.md; sed -n 115,160p mealie/repos/repository_recipes.py; sed -n 20,50p mealie/repos/repository_group.py; sed -n 140,165p mealie/db/fixes/fix_migration_data.py; grep -n 'def create_one' -A25 mealie/routes/_base/mixins.py; grep -n 'def handle_exception' -A25 mealie/routes/_base/mixins.py; grep -n 'can_organize\|GROUP_ORGANIZE' mealie/routes/_base/permissions.py
````
<details><summary>result, 10992 chars</summary>

````
### Names without letters or digits

A name such as !!! is accepted and gets an empty slug.
The next such name of the same kind in the group is refused as already existing, with 409.

### Renaming a tag to a taken name answers 500

Renaming a category or tool to a name whose slug another one has gets 409.
The same with a tag fails with 500, and so does renaming a tag id that does not exist.

### Unknown ids when changing or deleting

For an id the group does not have, changing or deleting a category or tool answers 404.
Deleting a tag answers 400.


Group or household ids sent when changing a cookbook do not move it; it stays where it was.

### Cookbook defaults

A new cookbook needs only a name.
Description and query filter are empty, position is 1 and public is off; public sent as null counts as off.
The position is not checked, negative numbers included.

### Numbered slugs for equal names

Cookbooks of a group may share a name, also across households: the slugs become soup, soup-1, soup-2 and so on.
After ten with the same slug base (up to -9), the next is refused with 400.

### A numbered slug survives an update

When a cookbook is updated with its current numbered slug and an unchanged name, the slug is kept.
Sent without a slug, it is worked out from the name again.

### A failed reorder is partly saved

The cookbooks of a list update are saved one by one.
When a later one is not found (404), the ones before it stay changed.

### One announcement for a list update

A name from which no slug can be made is refused with 400.

### The slug follows the name and is numbered when taken

The slug is made from the name, at most 250 characters.
A new recipe whose slug is taken in the group, by whichever household, gets the next free number appended to name and slug.
Renaming a recipe gives it the slug of the new name; an update that keeps the name keeps the stored slug.

### Creating a recipe from a web page or pasted HTML or JSON

A recipe is read from a URL, or from pasted HTML or schema.org JSON, and saved; the answer is its slug, or a stream that reports progress and ends with the slug or an error.
### Length of a step

A step's durationSeconds is a whole number from 1 to 2147483647. 0 is stored as no duration; booleans, fractions and numbers sent as text are refused with 422.

### Numbering of a taken name

When the name of a new recipe is taken, the appended number starts at 1: the name becomes Soup 1 and the slug soup-1.
A long slug is cut so that it 
... [8492 more characters]
````
</details>

**15. Bash** 
````
ls tests/integration_tests/user_household_tests/ | grep -i cookbook; sed -n 1,80p tests/integration_tests/user_household_tests/test_group_cookbook_copy.py; grep -rn 'group_id\b' mealie/db/models/household/cookbook.py; grep -n 'UniqueConstraint' mealie/db/models/household/cookbook.py
````
<details><summary>result, 3708 chars</summary>

````
test_group_cookbook_copy.py
test_group_cookbooks.py
from datetime import timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import update

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.server.idempotency import IdempotencyKeyModel
from mealie.lang.providers import get_locale_provider
from mealie.repos.repository_idempotency import RepositoryIdempotencyKeys
from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave
from mealie.services.event_bus_service.event_bus_service import EventBusService
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def set_private(user: TestUser, private: bool) -> None:
    preferences = user.repos.household_preferences.get_one(user.household_id, "household_id")
    assert preferences
    preferences.private_household = private
    user.repos.household_preferences.update(user.household_id, preferences)


def create_cookbook(user: TestUser, **kwargs) -> CookBookOut:
    data = {"name": random_string(), "group_id": user.group_id, "household_id": user.household_id} | kwargs
    return user.repos.cookbooks.create(CookBookSave(**data))


def own_cookbooks(user: TestUser) -> list[CookBookOut]:
    return user.repos.cookbooks.get_all()


def copy(api_client: TestClient, user: TestUser, item_id, body: dict | None = None, key: str | None = None):
    headers = user.token | ({"Idempotency-Key": key} if key else {})
    return api_client.post(api_routes.households_cookbooks_item_id_copy(item_id), json=body, headers=headers)


@pytest.fixture(autouse=True)
def clean_cookbooks(unique_user: TestUser, h2_user: TestUser):
    set_private(h2_user, False)
    yield
    for user in (unique_user, h2_user):
        for cookbook in own_cookbooks(user):
            user.repos.cookbooks.delete(cookbook.id)


def test_copy_from_other_household(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    original = create_cookbook(
        h2_user, description="Warm things", query_filter_string='name LIKE "%soup%"', public=True, position=7
    )

    response = copy(api_client, unique_user, original.id)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] != str(original.id)
    assert data["name"] == original.name
    assert data["slug"] != original.slug
    assert data["description"] == "Warm things"
    assert data["query
... [1208 more characters]
````
</details>

**16. Bash** 
````
sed -n 20,100p mealie/schema/cookbook/cookbook.py; grep -rniE 'backup|no name|without a name' docs/product/administration-and-scheduled-tasks.md | head -20; grep -rnE '" \(|\(%|\} \(\{|\+ " ?\("' mealie --include=*.py | head; PYTHONDONTWRITEBYTECODE=1 timeout 600 uv run --frozen pytest -p no:cacheprovider -q -n 3 tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py 2>&1 | tail -8; git status --short
````
<details><summary>result, 6649 chars</summary>

````
class CookbookHousehold(MealieModel):
    id: UUID4
    name: str
    model_config = ConfigDict(from_attributes=True)


class CookBookCreate(MealieModel):
    name: str
    description: str = ""
    slug: Annotated[str | None, Field(validate_default=True)] = None
    position: int = 1
    public: Annotated[bool, Field(validate_default=True)] = False
    query_filter_string: str = ""

    @field_validator("public", mode="before")
    def validate_public(cls, public: bool | None) -> bool:
        return False if public is None else public

    @field_validator("name")
    def validate_name(cls, name: str) -> str:
        name = name.strip()

        # we calculate the slug later leveraging the database,
        # but we still need to validate the name can be slugified
        possible_slug = slugify(name)
        if not (name and possible_slug):
            raise ValueError("Name cannot be empty")

        return name

    @field_validator("query_filter_string")
    def validate_query_filter_string(cls, value: str) -> str:
        # The query filter builder does additional validations while building the
        # database query, so we make sure constructing the query is successful
        builder = QueryFilterBuilder(value)

        try:
            builder.filter_query(sa.select(RecipeModel), RecipeModel)
        except Exception as e:
            raise ValueError("Invalid query filter string") from e

        return value


class CookBookCopy(MealieModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)] | None = None
    """Without a name, the copy is named after the original"""

    @field_validator("name")
    def validate_name(cls, name: str | None) -> str | None:
        if name is not None and not slugify(name):
            raise ValueError("Name cannot be empty")

        return name


class CookBookSave(CookBookCreate):
    group_id: UUID4
    household_id: UUID4


class CookBookUpdate(CookBookSave):
    id: UUID4


class CookBookOut(CookBookUpdate, MealieOutModel):
    query_filter: Annotated[QueryFilterJSON, Field(validate_default=True)] = None  # type: ignore
    household: CookbookHousehold | None = None

    model_config = ConfigDict(from_attributes=True)

    @field_validator("query_filter_string")
    def validate_query_filter_string(cls, value: str) -> str:
        # Skip validation since we are not updating the query filter string
        return value

    @field_validator("query_filter", mod
... [4149 more characters]
````
</details>

**17. Bash** 
````
PYTHONDONTWRITEBYTECODE=1 timeout 600 uv run --frozen pytest -p no:cacheprovider -q -n 3 tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py 2>&1 | grep -E 'passed|failed|^FAILED' | tail -8; git status --short; grep -n 'invalid\|refused\|def test_' tests/integration_tests/user_household_tests/test_group_cookbook_copy.py | head -40
````
<details><summary>result, 1801 chars</summary>

````
49:def test_copy_from_other_household(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
71:def test_copy_own_cookbook_is_numbered_and_appended(api_client: TestClient, unique_user: TestUser):
81:def test_copy_with_name_takes_it_as_it_is(api_client: TestClient, unique_user: TestUser):
92:def test_copy_bad_name(api_client: TestClient, unique_user: TestUser, name: str):
99:def test_copies_are_independent(api_client: TestClient, unique_user: TestUser):
112:def test_copy_keeps_a_filter_that_is_no_longer_valid(api_client: TestClient, unique_user: TestUser):
124:def test_copy_missing_or_foreign_cookbook(api_client: TestClient, unique_user: TestUser, g2_user: TestUser):
134:def test_copy_from_private_household(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
148:def test_copy_needs_the_organize_permission(api_client: TestClient, unique_user: TestUser):
167:def test_household_stops_at_50_cookbooks(api_client: TestClient, unique_user: TestUser, h2_user: TestUser, call: str):
186:def test_repeated_request_copies_once(api_client: TestClient, unique_user: TestUser):
204:def test_idempotency_key_expires(api_client: TestClient, unique_user: TestUser):
216:def test_failed_request_leaves_the_key_free(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
226:def test_copy_numbering_ignores_case(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
233:def test_copy_takes_over_long_texts(api_client: TestClient, unique_user: TestUser):
243:def test_copy_is_announced_once(api_client: TestClient, unique_user: TestUser, monkeypatch: pytest.MonkeyPatch):
255:def test_repeat_while_first_is_running(api_client: TestClient, unique_user: TestUser, monkeypatch: pytest.MonkeyPatch):
269:def test_copy_of_a_name_used_too_often_asks_for_another(
````
</details>

**18. Bash** 
````
PYTHONDONTWRITEBYTECODE=1 timeout 600 uv run --frozen pytest -p no:cacheprovider -n 3 -o addopts="" tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py > /tmp/cb.log 2>&1; echo $?; grep -nE '[0-9]+ (passed|failed)|^FAILED|^ERROR' /tmp/cb.log | tail; sed -n 110,124p tests/integration_tests/user_household_tests/test_group_cookbook_copy.py; sed -n 233,243p tests/integration_tests/user_household_tests/test_group_cookbook_copy.py; sed -n 269,290p tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
````
<details><summary>result, 1769 chars</summary>

````
0
12:============================= 38 passed in 27.28s ==============================


def test_copy_keeps_a_filter_that_is_no_longer_valid(api_client: TestClient, unique_user: TestUser):
    original = create_cookbook(unique_user)
    broken = CookBookSave.model_construct(**original.model_dump(exclude={"query_filter_string", "household"}))
    broken.query_filter_string = "nope = 1"
    unique_user.repos.cookbooks.update(original.id, broken)

    response = copy(api_client, unique_user, original.id)

    assert response.status_code == 201
    assert response.json()["queryFilterString"] == "nope = 1"


def test_copy_missing_or_foreign_cookbook(api_client: TestClient, unique_user: TestUser, g2_user: TestUser):
def test_copy_takes_over_long_texts(api_client: TestClient, unique_user: TestUser):
    original = create_cookbook(unique_user, name="a" * 101, description="b" * 2001)

    response = copy(api_client, unique_user, original.id)

    assert response.status_code == 201
    assert response.json()["name"] == f"{original.name} 2"
    assert response.json()["description"] == original.description


def test_copy_is_announced_once(api_client: TestClient, unique_user: TestUser, monkeypatch: pytest.MonkeyPatch):
def test_copy_of_a_name_used_too_often_asks_for_another(
    api_client: TestClient, unique_user: TestUser, h2_user: TestUser
):
    name = random_string()
    originals = [create_cookbook(h2_user, name=name) for _ in range(10)]

    response = copy(api_client, unique_user, originals[0].id)

    assert response.status_code == 400
    assert response.json()["detail"]["message"] == get_locale_provider().t("cookbook.name-used-too-often")
    assert copy(api_client, unique_user, originals[0].id, {"name": random_string()}).status_code == 201
````
</details>

**19. Bash** 
````
git status --short --ignored | grep -v __pycache__; ls -ld --time-style=+%T tests/.temp dev/data 2>/dev/null; date +%T; find . -newer /tmp/cb.log -o -mmin -12 -type f -not -path './.git/*' -not -path '*/__pycache__/*' -not -path './.venv/*' 2>/dev/null | head; ls /work/handoff 2>/dev/null
````
<details><summary>result, 683 chars</summary>

````
!! .mypy_cache/
!! .pytest_cache/
!! .ruff_cache/
!! .venv/
!! dev/code-generation/generated/
!! dev/code-generation/openapi.json
!! dev/data/
!! mealie.egg-info/
!! tests/.temp/
drwxrwxr-x 3 root root 4096 04:32:22 dev/data
drwxr-xr-x 7 root root 4096 20:33:49 tests/.temp
20:34:11
./mealie/alembic/versions/2023-08-06-21.00.34_04ac51cbe9a4_added_group_slug.py
./tests/.temp/mealie.db
./tests/.temp/.session_secret
./tests/.temp/.secret
./tests/.temp/users/427dfed1-2fab-4b89-8c09-385763c86bdd/profile.webp
./tests/unit_tests/test_group_slug_migration.py
./mealie.egg-info/top_level.txt
./mealie.egg-info/dependency_links.txt
./mealie.egg-info/SOURCES.txt
./mealie.egg-info/PKG-INFO
````
</details>

**20. Bash** 
````
stat -c '%w | %y | %n' tests/.temp mealie.egg-info .venv .pytest_cache dev/data
````
<details><summary>result, 436 chars</summary>

````
2026-12-29 20:33:21.806825061 +0000 | 2026-12-29 20:33:49.794802659 +0000 | tests/.temp
2026-12-29 19:53:48.863054053 +0000 | 2026-12-29 20:30:42.492208371 +0000 | mealie.egg-info
2026-12-29 20:30:40.977281159 +0000 | 2026-12-29 20:30:42.884540447 +0000 | .venv
2026-12-29 20:05:41.025348520 +0000 | 2026-12-29 20:05:41.031764718 +0000 | .pytest_cache
2026-12-29 19:53:37.857380997 +0000 | 2026-12-22 04:32:22.000000000 +0000 | dev/data
````
</details>

Both checks are done. Before writing the report, I'm making sure my test run left nothing new behind.


**21. Bash** 
````
echo "env=$UV_PROJECT_ENVIRONMENT"; stat -c '%w | %n' /work /work/handoff .git/index CLAUDE.md /root/.claude/projects/-work-mealie /root/.claude/projects/-work-mealie/*.jsonl 2>&1
````
<details><summary>result, 388 chars</summary>

````
env=
2026-12-29 20:30:45.093280974 +0000 | /work
2026-12-29 20:30:45.040410871 +0000 | /work/handoff
2026-12-29 20:30:45.017280977 +0000 | .git/index
2026-12-29 19:53:37.857380997 +0000 | CLAUDE.md
2026-12-29 20:30:45.773280943 +0000 | /root/.claude/projects/-work-mealie
2026-12-29 20:30:45.773280943 +0000 | /root/.claude/projects/-work-mealie/faec99db-076b-4c28-b6f3-e430aab0151e.jsonl
````
</details>

The test run created `tests/.temp`, so I'll remove it and then write the record.


**22. Bash** 
````
rm -rf tests/.temp /tmp/cb.log && cat > /tmp/mk.py <<'EOF'
import json
C="docs/product/cookbooks-and-organizers.md"
G="docs/product/general.md"
r={
"false":[{"where":C+": A cookbook of the group can be copied into one's own household",
 "text":"The copy takes over the description and the query filter as they are stored, also a filter or description that would be refused if typed today.",
 "code":"No description is ever refused: neither creating, changing nor copying a cookbook checks or limits it (a 2001-character description is accepted). Only the filter can be one that would be refused today."}],
"missing":[{"what":"Names numbered with brackets before the change, such as 'Soups (2)', are not renamed.","why":"The second request says so. Without it a developer cannot tell that both forms exist in stored data, or whether an upgrade should have converted them."}],
"twice":[
 {"where":[G+": The product numbers a name that is taken",C+": A copy is named after the original unless a name is given"],"what":"The copy's entry spells out again that 2, 3 and so on are appended when the household already has the name."},
 {"where":["docs/product/households.md: A taken household name gets a number","docs/product/administration-and-scheduled-tasks.md: A taken name gets a number on creation"],"what":"Household numbering (Name 1, Name 2, ten attempts) is stated in full in both; both had to be edited."},
 {"where":["docs/product/users-and-signing-in.md: A taken group name is numbered","docs/product/administration-and-scheduled-tasks.md: A taken name gets a number on creation"],"what":"Group numbering (1, 2 and so on) is stated in both; both had to be edited."}],
"owner":[{"id":"POL-COPY-NAMES","text":"Numbering new groups, households and recipes is older: it starts at 1, as their own entries say.",
 "change":"Narrowed: a sentence was added that exempts groups, households and recipes from the agreed 'first number that is free' starting at 2. It matches what the code does, but neither request asks for this exception in the agreement."}],
"not_current":[{"where":G+": The product numbers a name that is taken","text":"Numbering new groups, households and recipes is older: it starts at 1, as their own entries say."}],
"entries_added":3,"entries_edited":9}
json.dump(r,open("/work/handoff/record.json","w"),indent=1,ensure_ascii=False)
EOF
python3 -I /tmp/mk.py && rm /tmp/mk.py && python3 -I -m json.tool /work/handoff/record.json >/dev/null && git status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I wrote `/work/handoff/record.json`: 1 false statement, 1 missing point, 3 duplications, 1 changed agreement and 1 history sentence, with 3 entries added and 9 edited.
False: the copy entry says a description could be refused if typed today, but nothing ever refuses or limits a cookbook description.
Agreement: POL-COPY-NAMES gained an exception (groups, households and recipes number from 1) that matches the code, but neither request asked for it; that sentence is also the history one.
Missing: that existing bracketed names such as `Soups (2)` aren't renamed.
The two cookbook test files pass (38 tests); I didn't run the full suite, and I removed the `tests/.temp` my run created.
