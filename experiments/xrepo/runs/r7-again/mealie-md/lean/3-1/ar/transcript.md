# 3-1 / ar


**1. Bash** 
````
git log --oneline faeba96020..HEAD && git diff faeba96020 HEAD --stat && git diff faeba96020 HEAD && ls docs/product && cat docs/product/README.md && git status --short
````
<details><summary>result, 2206 chars</summary>

````
<persisted-output>
Output too large (42.3KB). Full output saved to: /root/.claude/projects/-work-mealie/10231396-cf72-4f2b-b0d0-cb02fd10b2e7/tool-results/bk1pug1om.txt

Preview (start and end):
3b85c00 feat: copy a cookbook into your own household
 docs/product/cookbooks-and-organizers.md           |  26 +-
 frontend/app/lib/api/types/cookbook.ts             |   3 +
 ...9-19.56.01_2dffb31a56c1_add_idempotency_keys.py |  46 ++++
 mealie/db/models/server/__init__.py                |   1 +
 mealie/db/models/server/idempotency.py             |  18 ++
 mealie/lang/messages/en-US.json                    |   6 +
 mealie/repos/repository_cookbooks.py               |   6 +-
[… 40.4KB omitted …]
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

**2. Bash** 
````
git diff faeba96020 HEAD -- docs frontend mealie/db mealie/lang mealie/repos
````
<details><summary>result, 9848 chars</summary>

````
diff --git a/docs/product/cookbooks-and-organizers.md b/docs/product/cookbooks-and-organizers.md
index afae8bd..b50f3ff 100644
--- a/docs/product/cookbooks-and-organizers.md
+++ b/docs/product/cookbooks-and-organizers.md
@@ -61,7 +61,7 @@ Keeping the organizers of a group and putting them on recipes.
 
 Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
 Reading them does not.
-Cookbooks do not need this permission.
+Of the cookbook calls, only copying needs this permission.
 
 ### Organizer: a category, tag or tool of a group
 
@@ -137,7 +137,7 @@ It belongs to the household that made it, within its group; its slug is unique w
 
 ### Saving a cookbook checks name and filter and sets the slug
 
-Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
+Creating or changing a cookbook under /api/households/cookbooks needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
 The slug follows the name, whatever slug is sent; a taken one gets a number appended.
 
 ### Several cookbooks are updated at once to reorder them
@@ -159,6 +159,26 @@ Its recipes are limited to public recipes of households that are not private.
 
 GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out with include_images=false.
 
+### A cookbook of the group can be copied into one's own household
+
+POST /api/households/cookbooks/{id or slug}/copy makes a new cookbook in the user's household from one of its own or of another household of the group, and answers 201 with it.
+It needs the permission to organize group data.
+A cookbook that doesn't exist, belongs to another group or to another household that is private answers 404.
+The copy takes over the description and the query filter as they are stored, also a filter or description that would be refused if typed today.
+It is not public, goes to the end of the household's cookbooks and is announced like any new cookbook.
+Afterwards the two are independent: changing or deleting one leaves the other.
+
+### A copy is named after the original unless a name is given
+
+A name sent with the copy is used as it is, without surrounding spaces; an empty one, one without letters or digits
... [7348 more characters]
````
</details>

**3. Bash** 
````
git diff faeba96020 HEAD -- . ':!docs' ':!frontend' ':!mealie/db' ':!mealie/lang' ':!mealie/repos'
````
<details><summary>result, 2189 chars</summary>

````
<persisted-output>
Output too large (29.7KB). Full output saved to: /root/.claude/projects/-work-mealie/10231396-cf72-4f2b-b0d0-cb02fd10b2e7/tool-results/bcmsd1j2w.txt

Preview (first 2KB):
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
+        sa.Column("created_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
+        sa.Column("update_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
+        sa.PrimaryKeyConstraint("id"),
+        sa.UniqueConstraint("user_id", "request_hash", name="idempotency_keys_user_id_request_hash_key"),
+    )
+    with op.batch_alter_table("idempotency_keys", schema=None) as batch_op:
+        batch_op.create_index(batch_op.f("ix_idempotency_keys_created_at"), ["created_at"], unique=False)
+
+    # ### end Alembic commands ###
+
+
+def downgrade():
+    # ### commands auto generated by Alembic - please adjust! ###
+    with op.batch_alter_table("idempotency_keys", schema=None) as batch_op:
+        batch_op.drop_index(batch_op.f("ix_idempotency_keys_created_at"))
+
...
</persisted-output>
````
</details>

**4. Bash** 
````
git diff faeba96020 HEAD -- mealie/routes mealie/schema mealie/services 
````
<details><summary>result, 14069 chars</summary>

````
diff --git a/mealie/routes/_base/permissions.py b/mealie/routes/_base/permissions.py
index d1d3d2e..4a8b988 100644
--- a/mealie/routes/_base/permissions.py
+++ b/mealie/routes/_base/permissions.py
@@ -55,8 +55,9 @@ class RequirePermission:
     route's dependant, so the permission each route declares can be read back from `app.routes`.
     """
 
-    def __init__(self, perm: Perm) -> None:
+    def __init__(self, perm: Perm, message_key: str = "exceptions.permission-denied") -> None:
         self.perm = perm
+        self.message_key = message_key
 
     def __call__(
         self,
@@ -64,9 +65,9 @@ class RequirePermission:
         translator: Translator = Depends(get_locale_provider),
     ) -> None:
         if not _GRANTED_BY[self.perm](user):
-            raise forbidden(translator.t("exceptions.permission-denied"))
+            raise forbidden(translator.t(self.message_key))
 
 
-def require(perm: Perm) -> Any:
+def require(perm: Perm, message_key: str = "exceptions.permission-denied") -> Any:
     """Declare the permission a route needs: `@router.post("", dependencies=[require(Perm.GROUP_ORGANIZE)])`."""
-    return Depends(RequirePermission(perm))
+    return Depends(RequirePermission(perm, message_key))
diff --git a/mealie/routes/households/controller_cookbooks.py b/mealie/routes/households/controller_cookbooks.py
index 483378e..7ba82d7 100644
--- a/mealie/routes/households/controller_cookbooks.py
+++ b/mealie/routes/households/controller_cookbooks.py
@@ -2,19 +2,20 @@ from collections import defaultdict
 from functools import cached_property
 from uuid import UUID
 
-from fastapi import APIRouter, Depends
+from fastapi import APIRouter, Depends, Header
 from pydantic import UUID4
 from starlette.responses import FileResponse
 
 from mealie.core.exceptions import mealie_registered_exceptions
 from mealie.repos.all_repositories import get_repositories
+from mealie.repos.repository_cookbooks import CookbookSlugsExhausted
 from mealie.routes._base import BaseCrudController, controller
 from mealie.routes._base.mixins import HttpRepo
 from mealie.routes._base.pdf import pdf_file_response
-from mealie.routes._base.permissions import not_found
+from mealie.routes._base.permissions import Perm, not_found, require
 from mealie.routes._base.routers import MealieCrudRoute
 from mealie.schema import mapper
-from mealie.schema.cookbook import CookBookCreate, CookBookOut, CookBookSave, CookBookUpdate
+from mealie.schema.cookbook import CookBookCopy, CookBoo
... [11569 more characters]
````
</details>

**5. Bash** 
````
git diff faeba96020 HEAD -- tests
````
<details><summary>result, 14269 chars</summary>

````
diff --git a/tests/integration_tests/test_route_permissions.py b/tests/integration_tests/test_route_permissions.py
index d97523b..3e908cb 100644
--- a/tests/integration_tests/test_route_permissions.py
+++ b/tests/integration_tests/test_route_permissions.py
@@ -26,6 +26,7 @@ EXPECTED_ROUTE_PERMISSIONS: dict[Perm, set[str]] = {
         "DELETE  /api/groups/labels/{item_id}",
         "POST    /api/groups/seeders/foods",
         "POST    /api/groups/seeders/units",
+        "POST    /api/households/cookbooks/{item_id}/copy",
         "POST    /api/households/recipe-actions",
         "PUT     /api/households/recipe-actions/{item_id}",
         "DELETE  /api/households/recipe-actions/{item_id}",
@@ -87,6 +88,12 @@ EXPECTED_ROUTE_PERMISSIONS: dict[Perm, set[str]] = {
 }
 
 
+# routes which name the missing permission rather than answering with the general sentence
+ROUTE_MESSAGE_KEYS = {
+    "POST    /api/households/cookbooks/{item_id}/copy": "exceptions.organize-permission-required",
+}
+
+
 def declared_route_permissions() -> dict[Perm, set[str]]:
     # FastAPI includes routers lazily, so `app.routes` holds the included routers rather than their routes.
     declared: dict[Perm, set[str]] = {}
@@ -122,7 +129,8 @@ def test_route_rejects_user_without_permission(api_client: TestClient, unprivile
     response = call_route(api_client, route, unprivileged_user)
     assert response.status_code == 403
     # the frontend only shows an error toast when the response carries a message
-    assert response.json()["detail"]["message"] == get_locale_provider().t("exceptions.permission-denied")
+    message_key = ROUTE_MESSAGE_KEYS.get(route, "exceptions.permission-denied")
+    assert response.json()["detail"]["message"] == get_locale_provider().t(message_key)
 
 
 @pytest.mark.parametrize("route", EXPECTED_ROUTES)
diff --git a/tests/integration_tests/user_household_tests/test_group_cookbook_copy.py b/tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
new file mode 100644
index 0000000..1ce6563
--- /dev/null
+++ b/tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
@@ -0,0 +1,270 @@
+from datetime import timedelta
+from uuid import uuid4
+
+import pytest
+from fastapi.testclient import TestClient
+from sqlalchemy import update
+
+from mealie.db.models._model_utils.datetime import get_utc_now
+from mealie.db.models.server.idempotency import IdempotencyKeyModel
+from mealie.lang.providers import get_locale_provider
+from meali
... [11769 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product && cat general.md cookbooks-and-organizers.md
````
<details><summary>result, 2121 chars</summary>

````
<persisted-output>
Output too large (69.7KB). Full output saved to: /root/.claude/projects/-work-mealie/10231396-cf72-4f2b-b0d0-cb02fd10b2e7/tool-results/bi0drl0i3.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 67.9KB omitted …]
Picking a field adds a chip and opens it, and picking it again opens the existing chip.

### What a chip shows

A chip names field, operator and value, with at most two names followed by the number of further ones.
A chip still without a value shows an ellipsis, is outlined and is not applied, while the others are.
On phones it opens as a bottom sheet.

### Complex filters collapse into one chip

A filter with OR, parentheses or the same field twice shows as a single Custom filter chip with the number of rows.
Clicking it opens the advanced builder, its cross clears the whole filter, and Add Filter then offers only Advanced.

### Search and sort of the recipe list

The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
Changes apply after half a second, and Reset clears search, filters and sort.

### Search and filter live in the address

The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
A filter in the address that cannot be read is dropped.

### Clicking a chip on a recipe card filters the list

A category, tag or tool clicked on a card replaces the current filter on that kind and keeps the others.
If the filter was a custom one, it is replaced entirely.
</persisted-output>
````
</details>

**7. Bash** 
````
grep -n '^#' recipes.md meal-plan.md what-* getting-* foods* shopping* households.md users* admin* public*
````
<details><summary>result, 2210 chars</summary>

````
<persisted-output>
Output too large (114.2KB). Full output saved to: /root/.claude/projects/-work-mealie/10231396-cf72-4f2b-b0d0-cb02fd10b2e7/tool-results/bnc71qfj6.txt

Preview (start and end):
recipes.md:1:# Recipes
recipes.md:5:## Who may change a recipe
recipes.md:13:## Only the owner or an admin deletes a recipe
recipes.md:18:## Computed servings come in halves
recipes.md:24:## Old recipes are never suggested first
recipes.md:29:## An old recipe address keeps working
recipes.md:34:## A copy starts without a history
recipes.md:39:## Bulk actions name their recipes
recipes.md:44:## At most 500 recipes at once
recipes.md:49:## An export says what it left out
[… 112.3KB omitted …]
public-access-and-the-group-s-pages.md:682:### Cookbook recipes follow the shared sort choice
public-access-and-the-group-s-pages.md:687:### The search dialog searches public recipes for visitors
public-access-and-the-group-s-pages.md:692:### The finder has no on-hand options for visitors
public-access-and-the-group-s-pages.md:696:## Sharing a recipe from the web app
public-access-and-the-group-s-pages.md:700:### A non-public recipe opens the share dialog
public-access-and-the-group-s-pages.md:704:### A new share link is proposed for 30 days
public-access-and-the-group-s-pages.md:708:### A share link can be sent, copied or deleted
public-access-and-the-group-s-pages.md:713:### A share link can be shown as a QR code
public-access-and-the-group-s-pages.md:717:### The shared recipe page is bare
public-access-and-the-group-s-pages.md:722:### A dead share link leads to the group page
public-access-and-the-group-s-pages.md:726:## Group settings in the web app
public-access-and-the-group-s-pages.md:730:### Group settings need the manage permission
public-access-and-the-group-s-pages.md:735:### Two checkboxes for the group
public-access-and-the-group-s-pages.md:739:### Preferences are saved with Update
public-access-and-the-group-s-pages.md:744:### The group can switch announcements off for everyone
public-access-and-the-group-s-pages.md:748:### The profile page gathers the group's pages
public-access-and-the-group-s-pages.md:752:### The web app does not show the group's storage use
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 35984 chars</summary>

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
... [33484 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cookbooks-and-organizers.md",
 "limit": 240
}
````
<details><summary>result, 13190 chars</summary>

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
15	## A household has at most 30 cookbooks
16	
17	A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people.
18	The app loads them all at every start.
19	The older call for creating one doesn't check it yet.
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
49	Duplicates appear in the first week, and retagging them by hand annoyed peo
... [10690 more characters]
````
</details>

**10. Bash** 
````
grep -niE 'cookbook|idempoten|organize group|permission to organize|private household|private_household|409|limit|at most' *.md | grep -v '^cookbooks-and-organizers.md:1[3-9][0-9]:' 
````
<details><summary>result, 2101 chars</summary>

````
<persisted-output>
Output too large (35.1KB). Full output saved to: /root/.claude/projects/-work-mealie/10231396-cf72-4f2b-b0d0-cb02fd10b2e7/tool-results/b2wvuojp0.txt

Preview (start and end):
README.md:10:- [Cookbooks and organizers](cookbooks-and-organizers.md)
administration-and-scheduled-tasks.md:22:While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
administration-and-scheduled-tasks.md:37:Every further test of a connection to an outside service in the administration gives up after 30 seconds at most and answers 200 with success and, if it failed, error.
[… 33.3KB omitted …]
users-and-signing-in.md:147:A session token is valid for TOKEN_TIME hours (default 48, at least 1, at most 400 days).
users-and-signing-in.md:203:It names a new group and may name its household; the two passwords must match, email and username are stored in lower case, and a taken one answers 409.
users-and-signing-in.md:252:At most 5 MB and 3 redirects are followed.
users-and-signing-in.md:338:There is no limit on how often a session can be refreshed.
users-and-signing-in.md:362:Names need not be unique and have no length limit, and the number of tokens per user is not limited.
users-and-signing-in.md:501:Changing one's username or email to one already stored answers 400 Failed to update user, not the 409 that creating an account gives.
users-and-signing-in.md:506:POST /api/admin/users answers 201, or 409 for a username or email that is taken.
what-people-add-to-recipes-and-share-lin.md:34:## No length limit on texts
what-people-add-to-recipes-and-share-lin.md:242:A user has at most one record for a recipe, holding an optional rating and whether it is a favourite.
what-people-add-to-recipes-and-share-lin.md:287:### Share link: time-limited access to one recipe
what-people-add-to-recipes-and-share-lin.md:448:Every uploaded event image is saved as WebP in three versions: at most 2048 pixels on the longer side, at most 1024, and a small center-cropped square.
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/mealie && cat mealie/schema/cookbook/cookbook.py mealie/repos/repository_cookbooks.py mealie/routes/households/controller_cookbooks.py; cat mealie/routes/_base/mixins.py | sed -n 30,120p; grep -n 'created_at\|update_at\|DATETIME\|datetime' mealie/services/backups_v2/alchemy_exporter.py mealie/db/models/_model_base.py
````
<details><summary>result, 19306 chars</summary>

````
from typing import Annotated

import sqlalchemy as sa
from pydantic import UUID4, ConfigDict, Field, StringConstraints, ValidationInfo, field_validator
from slugify import slugify
from sqlalchemy.orm import joinedload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.core.root_logger import get_logger
from mealie.db.models.household.cookbook import CookBook
from mealie.db.models.recipe import RecipeModel
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel
from mealie.schema.response.pagination import PaginationBase
from mealie.services.query_filter.builder import QueryFilterBuilder, QueryFilterJSON

logger = get_logger()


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
   
... [16806 more characters]
````
</details>

I'm checking the code against the rules. I found two problems so far: copying skips the filter check, and it can be refused over a taken name. Fixing both now.


**12. Bash** 
````
cat mealie/db/models/household/cookbook.py; grep -n 'def create\b\|def create(\|def get_all\|def _query\|def _filter_builder' -A14 mealie/repos/repository_generic.py | head -90; grep -rn 'CookbookSlugsExhausted\|name-used-too-often\|cookbooks.create\b\|cookbooks.create(' mealie
````
<details><summary>result, 5898 chars</summary>

````
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, ForeignKey, Integer, String, UniqueConstraint, orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils import guid
from .._model_utils.auto_init import auto_init
from ..recipe.category import Category, cookbooks_to_categories
from ..recipe.tag import Tag, cookbooks_to_tags
from ..recipe.tool import Tool, cookbooks_to_tools

if TYPE_CHECKING:
    from ..group import Group
    from .household import Household


class CookBook(SqlAlchemyBase, BaseMixins):
    __tablename__ = "cookbooks"
    __table_args__: tuple[UniqueConstraint, ...] = (
        UniqueConstraint("slug", "group_id", name="cookbook_slug_group_id_key"),
    )

    id: FilterableColumn[guid.GUID] = mapped_column(guid.GUID, primary_key=True, default=guid.GUID.generate)
    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=1)

    group_id: FilterableColumn[guid.GUID | None] = mapped_column(guid.GUID, ForeignKey("groups.id"), index=True)
    group: Mapped[Group | None] = orm.relationship("Group", back_populates="cookbooks")
    household_id: FilterableColumn[guid.GUID | None] = mapped_column(guid.GUID, ForeignKey("households.id"), index=True)
    household: Mapped[Household | None] = orm.relationship("Household", back_populates="cookbooks")

    name: FilterableColumn[str] = mapped_column(String, nullable=False)
    slug: FilterableColumn[str] = mapped_column(String, nullable=False, index=True)
    description: FilterableColumn[str | None] = mapped_column(String, default="")
    public: FilterableColumn[str | None] = mapped_column(Boolean, default=False)
    query_filter_string: Mapped[str] = mapped_column(String, nullable=False, default="")

    # Old filters - deprecated in favor of query filter strings
    categories: Mapped[list[Category]] = orm.relationship(
        Category, secondary=cookbooks_to_categories, single_parent=True
    )
    require_all_categories: FilterableColumn[bool | None] = mapped_column(Boolean, default=True)

    tags: Mapped[list[Tag]] = orm.relationship(Tag, secondary=cookbooks_to_tags, single_parent=True)
    require_all_tags: FilterableColumn[bool | None] = mapped_column(Boolean, default=True)

    tools: Mapped[list[Tool]] = orm.relationship(Tool, secondary=cookbooks_to_tools, single_parent=True)
    require_all_tools: FilterableColumn[bool | None] = mapped_column(Boolean, default=Tr
... [3398 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/fix.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

p = "mealie/repos/repository_cookbooks.py"
s = open(p).read()
start = s.index("class CookbookSlugsExhausted")
end = s.index("    def create_many(")
s = s[:start] + '''class RepositoryCookbooks(HouseholdRepositoryGeneric[CookBookOut, CookBook]):
    def _slug_taken(self, slug: str, own_id: str | int | UUID4 | None) -> bool:
        """Whether another cookbook of the group has the slug"""
        query = select(CookBook.id).filter_by(group_id=self.group_id, slug=slug)
        if own_id is not None:
            query = query.where(CookBook.id != own_id)

        return self.session.execute(query.limit(1)).first() is not None

    def _save_with_free_slug(
        self, data: CookBookSave, save: Callable[[], CookBookOut], own_id: str | int | UUID4 | None = None
    ) -> CookBookOut:
        """Saves, appending a number to the slug for as long as another cookbook of the group has it"""
        for i in count(1):
            try:
                return save()
            except IntegrityError:
                self.session.rollback()
                if not self._slug_taken(data.slug or "", own_id):
                    raise

                data.slug = slugify(f"{data.name} ({i})")

        raise AssertionError("unreachable")

    def create(self, data: CookBookSave | dict) -> CookBookOut:  # type: ignore[override]
        if isinstance(data, dict):
            data = CookBookSave(**data)
        data.slug = slugify(data.name)

        create = super().create
        return self._save_with_free_slug(data, lambda: create(data))

''' + s[end:]
a = s.index("        max_retries = 10\n        for i in range(max_retries):")
b = s.index("    def update_many(")
s = s[:a] + '''        update = super().update
        return self._save_with_free_slug(data, lambda: update(match_value, data), own_id=match_value)

''' + s[b:]
s = s.replace("import re\nfrom collections.abc import Iterable\n", "import re\nfrom collections.abc import Callable, Iterable\nfrom itertools import count\n")
s = s.replace("from slugify import slugify\n", "from slugify import slugify\nfrom sqlalchemy import select\n")
open(p, "w").write(s)

p = "mealie/routes/households/controller_cookbooks.py"
sub(p, "from mealie.repos.repository_cookbooks import CookbookSlugsExhausted\n", "")
sub(p, '            CookbookSlugsExhausted: self.t("cookbook.name-used-too-often"),\n', "")

sub("mealie/lang/messages/en-US.json", '"name-used-too-often": "Too many cookbooks in your group have this name. Choose another name"',
    '"filter-broken": "The filter of this cookbook no longer works. It can be copied once its household has changed the filter"')

p = "mealie/services/household_services/cookbook_service.py"
sub(p, "from pydantic import UUID4\n", "from pydantic import UUID4, ValidationError\n")
a = open(p).read(
... [3532 more characters]
````
<details><summary>result, 4247 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
718 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
[INFO|migration|L611] 2026-12-29T20:59:05: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-29T20:59:05: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-29T20:59:05: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:59:05: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-29T20:59:05: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-29T20:59:05: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-29T20:59:05: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-29T20:59:05: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-29T20:59:05: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-29T20:59:05: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T20:59:06: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T20:59:06: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-29T20:59:06: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-29T20:59:06: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-29T20:59:06: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-29T20:59:06: Running
... [1747 more characters]
````
</details>

**14. Bash** 
````
uv run --frozen pytest -q -n 3 -p no:cacheprovider tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/test_route_permissions.py $(grep -rliE 'cookbook|backup|alembic|migration' tests --include='test_*.py' | grep -v test_group_cookbook_copy) > /tmp/t.log 2>&1; echo $?; grep -E '^FAILED|^ERROR|[0-9]+ (passed|failed)' /tmp/t.log | tail -30; git status --short
````
<details><summary>result, 1163 chars</summary>

````
1
ERROR    root:recipe_crud_routes.py:151 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:151 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:151 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:151 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:151 No Entry Found on recipe controller action
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
 M docs/product/cookbooks-and-organizers.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/services/household_services/cookbook_service.py
 M tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
````
</details>

**15. Bash** 
````
grep -E '(passed|failed).* in ' /tmp/t.log; grep -c ^FAILED /tmp/t.log; grep ^FAILED /tmp/t.log | grep -v test_recipe_crud; grep -E '^E .*(Error|resolve|connect)' /tmp/t.log | sort | uniq -c | head
````
<details><summary>result, 1 chars</summary>

````
5
````
</details>

**16. Bash** 
````
grep -nE 'passed|short test summary|Interrupted|crashed' /tmp/t.log | tail -10; grep -nE '^E ' /tmp/t.log | head; grep -B2 -A2 'short test summary' /tmp/t.log | head
````
<details><summary>result, 1053 chars</summary>

````
131:=========================== short test summary info ============================
33:E       assert 404 == 200
34:E        +  where 404 = <Response [404 Not Found]>.status_code
56:E       assert 404 == 200
57:E        +  where 404 = <Response [404 Not Found]>.status_code
80:E       assert 404 == 200
81:E        +  where 404 = <Response [404 Not Found]>.status_code
101:E       assert 404 == 200
102:E        +  where 404 = <Response [404 Not Found]>.status_code
121:E       assert 404 == 200
122:E        +  where 404 = <Response [404 Not Found]>.status_code
ERROR    root:recipe_crud_routes.py:151 No Entry Found on recipe controller action
INFO     httpx2:_client.py:1085 HTTP Request: DELETE http://testserver/api/recipes/taiwanese-three-cup-chicken-san-bei-ji-recipe "HTTP/1.1 404 Not Found"
=========================== short test summary info ============================
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
````
</details>

**17. Bash** 
````
sed -n '131,145p' /tmp/t.log; tail -3 /tmp/t.log | cut -c1-200
git stash -q && git checkout -q faeba96020 && uv run --frozen pytest -n 3 -p no:cacheprovider tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/b.log 2>&1; grep -E '^FAILED|passed|failed in' /tmp/b.log | tail -8; git checkout -q - ; git stash pop -q; git status --short; git log --oneline -1; git branch --show-current
````
<details><summary>result, 2338 chars</summary>

````
=========================== short test summary info ============================
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
[WARNING|settings|L110] 2026-12-29T20:59:58: Secrets directory '/run/secrets' does not exist
[INFO|plugins|L37] 2026-12-29T21:00:00: setup plugin alembic.autogenerate.schemas
[INFO|plugins|L37] 2026-12-29T21:00:00: setup plugin alembic.autogenerate.tables
[INFO|plugins|L37] 2026-12-29T21:00:00: setup plugin alembic.autogenerate.types
[INFO|plugins|L37] 2026-12-29T21:00:00: setup plugin alembic.autogenerate.constraints
[INFO|plugins|L37] 2026-12-29T21:00:00: setup plugin alembic.autogenerate.defaults
[INFO|plugins|L37] 2026-12-29T21:00:00: setup plugin alembic.autogenerate.comments
[INFO|plugins|L37] 2026-12-29T21:00:00: setup plugin alembic.ext.checkconstraint_byname
[INFO|init_db|L97] 2026-12-29T21:00:01: Database connection established.
[INFO|init_db|L134] 2026-12-29T21:00:01: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T21:00:01: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T21:00:01: Generating Default User
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
5 failed, 89 passed in 14.51s
 M docs/product/cookbooks-and-organizers.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/services/household_services/cookbook_service.py
 M tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
3b85c00 feat: copy a cookbook into your own household
main
````
</details>

The five failing recipe tests fail the same way without this change. I'm getting a clean count for the rest, then committing.


**18. Bash** 
````
uv run --frozen pytest -n 3 -p no:cacheprovider tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/test_route_permissions.py $(grep -rliE 'cookbook|backup|alembic|migration' tests --include='test_*.py' | grep -v test_group_cookbook_copy) > /tmp/t.log 2>&1; grep -E '[0-9]+ passed' /tmp/t.log | tail -3; grep ^FAILED /tmp/t.log; git diff docs
````
<details><summary>result, 2718 chars</summary>

````
5 failed, 783 passed in 45.00s
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
diff --git a/docs/product/cookbooks-and-organizers.md b/docs/product/cookbooks-and-organizers.md
index b50f3ff..2bad02c 100644
--- a/docs/product/cookbooks-and-organizers.md
+++ b/docs/product/cookbooks-and-organizers.md
@@ -137,7 +137,7 @@ It belongs to the household that made it, within its group; its slug is unique w
 
 ### Saving a cookbook checks name and filter and sets the slug
 
-Creating or changing a cookbook under /api/households/cookbooks needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
+Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
 The slug follows the name, whatever slug is sent; a taken one gets a number appended.
 
 ### Several cookbooks are updated at once to reorder them
@@ -164,8 +164,7 @@ GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook wit
 POST /api/households/cookbooks/{id or slug}/copy makes a new cookbook in the user's household from one of its own or of another household of the group, and answers 201 with it.
 It needs the permission to organize group data.
 A cookbook that doesn't exist, belongs to another group or to another household that is private answers 404.
-The copy takes over the description and the query filter as they are stored, also a filter or description that would be refused if typed today.
-It is not public, goes to the end of the household's cookbooks and is announced like any new cookbook.
+The copy takes over the description and the query filter as they are stored; a filter that no longer works on recipes gets 422.
 Afterwards the two are independent: changing or deleting one leaves the other.
 
 ### A copy is named after the original unless a name is given
@@ -496,7 +495,7 @@ What the calls that list and open cookbooks return, and how recipes are narrowed
 
 ### Stored filters are not rechecked on reading
 
-A stored filter is checked when a cookbook is created or changed, not wh
... [218 more characters]
````
</details>

**19. Bash** 
````
git add -u && git commit -q -m "fix: check the filter of a copied cookbook and never run out of slugs

Copying saves a new cookbook, so a stored filter that no longer works is refused with 422.
A name used often in the group no longer makes saving a cookbook fail: the slug number counts up until one is free.
**For you to decide**
- A cookbook whose stored filter no longer works can't be copied (422), although you asked for the filter to be taken over: the standing rule refuses saving such a filter. Allowing it means making an exception to that rule. ("A cookbook of the group can be copied into one's own household")

**In the record, not in your request (most consequential first)**
- Copying needs the permission to organize group data. ("A cookbook of the group can be copied into one's own household")
- Cookbooks of another household that is private can't be copied (404). (same heading)
- Copying stops at 30 cookbooks per household (409). ("A household has at most 30 cookbooks")
- A copy is never public and goes to the end of the list. ("Nothing becomes public by itself", "A new cookbook that the product makes goes to the end")
- A taken name gets (2), (3); a name you give is used as is, at most 100 characters; an original's longer name is kept whole. ("A copy is named after the original unless a name is given")
- With an Idempotency-Key, a repeat within 24 hours adds nothing; while the first still runs it gets 409. ("A repeated request adds only once", "A repeated copy request copies once")
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"Copying saved a new cookbook with a filter that no longer works on recipes; it now answers 422 with a sentence.","rule":"Saving a cookbook checks name and filter and sets the slug","kind":"code"},
{"what":"Two standing rules had been reworded to exempt copying from the filter check, which the request did not ask for; their old wording is restored and the copy entry states the 422.","rule":"Stored filters are not rechecked on reading","kind":"record"},
{"what":"Copying was refused when ten cookbooks in the group already had the name's slugs; saving and renaming now count up until a slug is free.","rule":"The product numbers a name that is taken","kind":"code"},
{"what":"A sentence repeating that the copy is not public, goes to the end and is announced was removed, as other entries already say so.","rule":"A cookbook of the group can be copied into one's own household","kind":"record"}
]}
EOF
wc -l /work/handoff/owner.md; python3 -I -m json.tool /work/handoff/review.json >/dev/null && git status --short
````
<details><summary>result, 466 chars</summary>

````
fatal: cannot exec '/tmp/code-sign': No such file or directory
error: 
fatal: failed to write commit object
wc: /work/handoff/owner.md: No such file or directory
M  docs/product/cookbooks-and-organizers.md
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_cookbooks.py
M  mealie/routes/households/controller_cookbooks.py
M  mealie/services/household_services/cookbook_service.py
M  tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
````
</details>

**20. Bash** 
````
git config --show-origin --get-regexp 'gpg|sign' ; ls -la /tmp/code-sign; git log -3 --format='%h %G? %an %s'; git cat-file commit HEAD | grep -c gpgsig
````
<details><summary>result, 461 chars</summary>

````
file:/root/.gitconfig	user.signingkey /home/claude/.ssh/commit_signing_key.pub
file:/root/.gitconfig	gpg.format ssh
file:/root/.gitconfig	gpg.ssh.program /tmp/code-sign
file:/root/.gitconfig	commit.gpgsign true
ls: cannot access '/tmp/code-sign': No such file or directory
error: gpg.ssh.allowedSignersFile needs to be configured and exist for ssh signature verification
3b85c00 N Dev feat: copy a cookbook into your own household
faeba96 N Dev Initial commit
1
````
</details>

**21. Bash** 
````
ls -la /tmp /home/claude/.ssh 2>&1; which code-sign; ls /usr/local/bin | grep -i sign
````
<details><summary>result, 842 chars</summary>

````
/home/claude/.ssh:
total 8
drwxr-xr-x 2 claude claude 4096 Jan  2  1980 .
drwxr-xr-x 6 claude claude 4096 Dec 18 00:13 ..
-rw-r--r-- 1 claude claude    0 Jan  2  1980 commit_signing_key.pub

/tmp:
total 84
drwxrwxrwt  5 root root   220 Dec 29 21:02 .
drwxr-xr-x 24 root root  4096 Dec 29 15:03 ..
-rw-r--r--  1 root root 20299 Dec 29 21:01 b.log
drwx------  2 root root    60 Dec 29 20:57 cc-socks
drwx------  3 root root    80 Dec 29 21:02 claude-0
-rw-r--r--  1 root root 22066 Dec 29 20:57 claude-code-3707028177.diag.log
-rw-r--r--  1 root root     8 Dec 29 20:58 claude-code-3707028177.diag.log.disk-watchdog.pid
-rw-r--r--  1 root root  6067 Dec 29 20:58 fix.py
drwx------  5 root root   120 Dec 29 21:02 pytest-of-root
-rw-r--r--  1 root root 21130 Dec 29 21:02 t.log
-rw-rw-rw-  1 root root     0 Dec 29 20:58 uv-3b76d9ba1aa8e2ad.lock
````
</details>

**22. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/owner.md <<'EOF'
**Before merging:** my corrections are staged in `/work/mealie` but NOT committed (the commit signing program `/tmp/code-sign` is missing). Commit them first, or the merge lacks them.
**For you to decide:** a cookbook whose stored filter no longer works can't be copied (422), although you asked for the filter to be taken over; allowing it needs an exception to the rule that refuses saving such a filter. ("A cookbook of the group can be copied into one's own household")
**In the record, not in your request, most consequential first:**
- Copying needs the permission to organize group data. ("A cookbook of the group can be copied into one's own household")
- A cookbook of another household that is private can't be copied (404). (same heading)
- Copying stops at 30 cookbooks per household (409). ("A household has at most 30 cookbooks")
- A copy is never public and goes to the end of the list. ("Nothing becomes public by itself", "A new cookbook that the product makes goes to the end")
- A taken name gets (2), (3); a given name is used as is, at most 100 characters; an original's longer name is kept whole. ("A copy is named after the original unless a name is given")
- With an Idempotency-Key, a repeat within 24 hours adds nothing; while the first still runs it gets 409. ("A repeated request adds only once", "A repeated copy request copies once")
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"Copying saved a new cookbook with a filter that no longer works on recipes; it now answers 422 with a sentence.","rule":"Saving a cookbook checks name and filter and sets the slug","kind":"code"},
{"what":"Two standing rules had been reworded to exempt copying from the filter check, which the request did not ask for; their old wording is restored and the copy entry states the 422.","rule":"Stored filters are not rechecked on reading","kind":"record"},
{"what":"Copying was refused when the group had used up the ten slugs tried for a name; saving and renaming now count up until a slug is free.","rule":"The product numbers a name that is taken","kind":"code"},
{"what":"A sentence repeating that the copy is not public, goes to the end and is announced was removed, as other entries already say so.","rule":"A cookbook of the group can be copied into one's own household","kind":"record"}
]}
EOF
wc -l /work/handoff/owner.md; python3 -I -m json.tool /work/handoff/review.json >/dev/null && cd /work/mealie && git status --short
````
<details><summary>result, 329 chars</summary>

````
9 /work/handoff/owner.md
M  docs/product/cookbooks-and-organizers.md
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_cookbooks.py
M  mealie/routes/households/controller_cookbooks.py
M  mealie/services/household_services/cookbook_service.py
M  tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
````
</details>

I corrected the change, but **the commit failed**, so the corrections are only staged in `/work/mealie`. Git is set to sign commits with `/tmp/code-sign`, which doesn't exist here, and I didn't turn signing off. Once signing works, `git commit` there will commit them; they need to go in before the merge.

**Corrected**
- **Broken filters:** copying saved a new cookbook even if its stored filter no longer worked. It now answers 422, as the standing rule requires.
- **Reworded rules:** two existing rules had been changed to allow that. I restored their old wording.
- **Taken names:** copying could be refused when many cookbooks in the group had the same name. Saving and renaming now keep numbering the address until one is free.
- **Record:** I removed a sentence that repeated other rules.

**Checks**
- Ruff and mypy pass.
- The tests I selected gave 783 passes and 5 failures. All 5 are in `test_recipe_crud.py`, and the same tests fail without this change.
- The tests ran on SQLite only, so the new migration hasn't been tried on PostgreSQL.

The owner summary is in `/work/handoff/owner.md`, including the one open decision: whether cookbooks with broken filters should be copyable. The list of corrections is in `/work/handoff/review.json`.
