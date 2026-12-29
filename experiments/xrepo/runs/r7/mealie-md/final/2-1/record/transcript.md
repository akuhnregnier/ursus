# 2-1 / record


**1. Bash** 
````
git status --short && git log --oneline a05d1679e0..HEAD && git diff --stat a05d1679e0 HEAD && ls -R docs/product
````
<details><summary>result, 2148 chars</summary>

````
0884a49 feat: allow 5000 characters in comments and refuse new ones when off
68cc2d4 fix: blank a repeated answer whose recipe was deleted
4c4136b feat: answer recipe comments
 docs/product/administration-and-scheduled-tasks.md |   1 +
 docs/product/general.md                            |   3 +-
 .../product/public-access-and-the-group-s-pages.md |   4 +-
 .../what-people-add-to-recipes-and-share-lin.md    |  76 ++++-
 frontend/app/lib/api/types/household.ts            |   2 +
 frontend/app/lib/api/types/recipe.ts               |  24 ++
 ...29-00.00.00_b7d2f4a91c3e_add_comment_answers.py |  56 ++++
 mealie/app.py                                      |   1 +
 mealie/db/models/recipe/comment.py                 |  20 +-
 mealie/db/models/server/__init__.py                |   1 +
 mealie/db/models/server/idempotency.py             |  25 ++
 mealie/repos/repository_comments.py                |  83 +++++
 mealie/repos/repository_factory.py                 |   5 +-
 mealie/routes/comments/__init__.py                 |  58 +++-
 mealie/routes/explore/controller_public_recipes.py |   1 +
 mealie/routes/recipe/comments.py                   |  10 +-
 mealie/routes/recipe/shared_routes.py              |   1 +
 mealie/schema/recipe/__init__.py                   |   6 +
 mealie/schema/recipe/recipe.py                     |  20 ++
 mealie/schema/recipe/recipe_comments.py            |  32 +-
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 mealie/services/scheduler/tasks/__init__.py        |   2 +
 .../scheduler/tasks/purge_idempotency_keys.py      |   8 +
 .../test_recipe_comment_replies.py                 | 335 +++++++++++++++++++++
 .../user_recipe_tests/test_recipe_comments.py      |  79 ++++-
 tests/utils/api_routes/__init__.py                 |   5 +
 26 files changed, 827 insertions(+), 32 deletions(-)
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
git diff a05d1679e0 HEAD -- docs/ mealie/ ':!mealie/schema/recipe/__init__.py'
````
<details><summary>result, 2089 chars</summary>

````
<persisted-output>
Output too large (37.4KB). Full output saved to: /root/.claude/projects/-work-mealie/0944438f-b970-4fd0-af6a-7aa363030b11/tool-results/bg2c564pw.txt

Preview (start and end):
diff --git a/docs/product/administration-and-scheduled-tasks.md b/docs/product/administration-and-scheduled-tasks.md
index aed3743..8962d00 100644
--- a/docs/product/administration-and-scheduled-tasks.md
+++ b/docs/product/administration-and-scheduled-tasks.md
@@ -190,6 +190,7 @@ A task that fails is logged and does not stop the others.
 ### A daily task deletes what has expired
 
[… 35.6KB omitted …]
+++ b/mealie/services/scheduler/tasks/__init__.py
@@ -3,6 +3,7 @@ from .delete_old_checked_shopping_list_items import delete_old_checked_list_item
 from .post_webhooks import post_group_webhooks
 from .purge_expired_share_tokens import purge_expired_tokens
 from .purge_group_exports import purge_group_data_exports
+from .purge_idempotency_keys import purge_idempotency_keys
 from .purge_password_reset import purge_password_reset_tokens
 from .purge_registration import purge_group_registration
 from .reset_locked_users import locked_user_reset
@@ -12,6 +13,7 @@ __all__ = [
     "delete_old_checked_list_items",
     "post_group_webhooks",
     "purge_expired_tokens",
+    "purge_idempotency_keys",
     "purge_password_reset_tokens",
     "purge_group_data_exports",
     "purge_group_registration",
diff --git a/mealie/services/scheduler/tasks/purge_idempotency_keys.py b/mealie/services/scheduler/tasks/purge_idempotency_keys.py
new file mode 100644
index 0000000..931640d
--- /dev/null
+++ b/mealie/services/scheduler/tasks/purge_idempotency_keys.py
@@ -0,0 +1,8 @@
+from mealie.db.db_setup import session_context
+from mealie.repos.all_repositories import get_repositories
+
+
+def purge_idempotency_keys() -> None:
+    """Removes remembered answers to requests with an Idempotency-Key once they are 24 hours old."""
+    with session_context() as session:
+        get_repositories(session, group_id=None, household_id=None).comments.purge_idempotency_keys()
</persisted-output>
````
</details>

**3. Bash** 
````
cat docs/product/README.md docs/product/what-people-add-to-recipes-and-share-lin.md
````
<details><summary>result, 2060 chars</summary>

````
<persisted-output>
Output too large (39.4KB). Full output saved to: /root/.claude/projects/-work-mealie/0944438f-b970-4fd0-af6a-7aa363030b11/tool-results/b7unvdb8w.txt

Preview (start and end):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- [general.md](general.md) holds every rule that binds more than one area. Every other file is one area and holds what concerns only that area. Read general.md and the file of your area in full before you start.
[… 37.6KB omitted …]
### QR code of a link

The QR button replaces the dialog's content with the code and a note to scan it with a phone camera.
Back returns to the list, Download saves a 1024 by 1024 PNG named after the recipe, and reopening the dialog starts at the list.

### Downloading a recipe makes a share link

The menu's Download item creates a share link with the default 30 days and downloads the zip through it, so the link then shows in the share dialog.
If none can be made, 'something went wrong' is shown.

### Recipe actions can carry a share link

A link-type recipe action whose address asks for a share link creates one with the lifetime the action names and opens the address in a new tab.
If it cannot be made, the tab is closed again and 'something went wrong' is shown.

## Shared recipe page

The page a share link opens in the browser.

### A shared link shows the recipe page

The share address shows the recipe page in a bare layout, without needing an account, with the recipe's name as the page title.

### Invalid link in the browser

If the recipe cannot be loaded because the link is unknown or expired, the app moves on to the home page of the group in the address, without a message of its own.

### Comments on the shared page

The shared page shows the comments written directly on the recipe, with authors' names, unless comments are disabled for the recipe or the viewer's household.
</persisted-output>
````
</details>

**4. Bash** 
````
git diff a05d1679e0 HEAD -- docs/ | head -c 28000
````
<details><summary>result, 12378 chars</summary>

````
diff --git a/docs/product/administration-and-scheduled-tasks.md b/docs/product/administration-and-scheduled-tasks.md
index aed3743..8962d00 100644
--- a/docs/product/administration-and-scheduled-tasks.md
+++ b/docs/product/administration-and-scheduled-tasks.md
@@ -190,6 +190,7 @@ A task that fails is logged and does not stop the others.
 ### A daily task deletes what has expired
 
 Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
+So are the answers remembered for an Idempotency-Key once they are 24 hours old.
 
 ### A daily task keeps at most 100 checked items per shopping list
 
diff --git a/docs/product/general.md b/docs/product/general.md
index bc0145a..9ec919a 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -36,6 +36,7 @@ Saving an entry without a change is not an action.
 Names and titles that people type have at most 100 characters, longer texts at most 2000.
 More is refused with 422, never cut off.
 This holds for every field added from now on, also where an older field of the same kind takes more.
+Comments and their answers are the exception, with a limit of their own (see What people add to recipes, and share links).
 
 ### Whoever did something is shown with id and full name
 
@@ -301,7 +302,7 @@ Holds in: [Meal plan](meal-plan.md), [Recipes](recipes.md), [What people add to
 
 If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
 What stands there already stays readable.
-The older call for a new comment doesn't check that yet.
+The calls for timeline events don't check that yet.
 
 Holds in: [Recipes](recipes.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md).
 
diff --git a/docs/product/public-access-and-the-group-s-pages.md b/docs/product/public-access-and-the-group-s-pages.md
index c74860a..368c0f6 100644
--- a/docs/product/public-access-and-the-group-s-pages.md
+++ b/docs/product/public-access-and-the-group-s-pages.md
@@ -371,7 +371,7 @@ A cookbook that is unknown or not public answers 404.
 
 ### The public list gives recipe summaries
 
-The public recipe list leaves out ingredients and steps; reading one recipe gives it in full, with ingredients, steps and comments.
+The public recipe list leaves out ingredients and steps; reading one recipe gives it in full, with ingredients, steps 
... [9878 more characters]
````
</details>

**5. Bash** 
````
git diff a05d1679e0 HEAD -- mealie/db mealie/repos mealie/routes mealie/schema/recipe/recipe.py mealie/schema/recipe/recipe_comments.py mealie/services mealie/app.py
````
<details><summary>result, 23051 chars</summary>

````
diff --git a/mealie/app.py b/mealie/app.py
index e5d3c71..b1b3cca 100644
--- a/mealie/app.py
+++ b/mealie/app.py
@@ -134,6 +134,7 @@ register_debug_handler(app)
 async def start_scheduler():
     SchedulerRegistry.register_daily(
         tasks.purge_expired_tokens,
+        tasks.purge_idempotency_keys,
         tasks.purge_group_registration,
         tasks.purge_password_reset_tokens,
         tasks.purge_group_data_exports,
diff --git a/mealie/db/models/recipe/comment.py b/mealie/db/models/recipe/comment.py
index 9d2ec37..63e060c 100644
--- a/mealie/db/models/recipe/comment.py
+++ b/mealie/db/models/recipe/comment.py
@@ -1,11 +1,13 @@
+from datetime import datetime
 from typing import TYPE_CHECKING
 
-from sqlalchemy import ForeignKey, String, orm
+from sqlalchemy import Boolean, ForeignKey, String, orm, sql
 from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
 from sqlalchemy.orm import Mapped, mapped_column
 
 from mealie.db.models._model_base import BaseMixins, SqlAlchemyBase
 from mealie.db.models._model_utils.auto_init import auto_init
+from mealie.db.models._model_utils.datetime import NaiveDateTime, get_utc_now
 from mealie.db.models._model_utils.guid import GUID
 
 if TYPE_CHECKING:
@@ -22,6 +24,20 @@ class RecipeComment(SqlAlchemyBase, BaseMixins):
     recipe_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("recipes.id"), nullable=False, index=True)
     recipe: Mapped[RecipeModel] = orm.relationship("RecipeModel", back_populates="comments")
 
+    # Answers. An answer hangs under a comment that isn't an answer to one itself, so there is one level.
+    parent_id: Mapped[GUID | None] = mapped_column(
+        GUID, ForeignKey("recipe_comments.id", ondelete="SET NULL"), index=True
+    )
+    # Stays set when the comment above is deleted and the answer moves up
+    is_answer: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default=sql.false())
+    edited_at: Mapped[datetime | None] = mapped_column(NaiveDateTime)
+    # No delete cascade: deleting a comment sets parent_id of its answers to null
+    replies: Mapped[list[RecipeComment]] = orm.relationship(
+        "RecipeComment",
+        foreign_keys=[parent_id],
+        order_by="[RecipeComment.created_at, RecipeComment.id]",
+    )
+
     group_id: AssociationProxy[GUID] = association_proxy("recipe", "group_id")
     household_id: AssociationProxy[GUID] = association_proxy("recipe", "household_id")
 
@@ -34,4 +50,6 @@ class RecipeC
... [20551 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 39828 chars</summary>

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
39	Comments and their answers are the exception, with a limit of their own (see What people add to recipes, and share links).
40	
41	### Whoever did something is shown with id and full name
42	
43	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
44	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
45	Comments keep their older field user.
46	
47	### The product numbers a name that is taken
48	
49	Where the product chooses the name of something new and the household already has that name, it appe
... [37328 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/product/what-people-add-to-recipes-and-share-lin.md",
 "limit": 420
}
````
<details><summary>result, 20204 chars</summary>

````
1	# What people add to recipes, and share links
2	
3	Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
4	
5	## Comments and timeline events are changed only by their author or an admin
6	
7	A comment or timeline event is changed or deleted only by the user who made it or by an admin.
8	Everybody else in the group may read it.
9	
10	## Conversations have one level
11	
12	Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
13	Deeper ones can't be read on a phone.
14	
15	## Whatever else gets rated is rated in halves
16	
17	Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
18	
19	## Only share links and media work without signing in
20	
21	The calls for comments, timeline events, ratings and managing share links require a signed-in user.
22	Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
23	
24	## The author is taken from the sign-in
25	
26	A new comment or timeline event is stored under the signed-in user.
27	A user named in the request is ignored, also when an admin sends it.
28	
29	## Comments, ratings and share links notify nobody
30	
31	Writing, answering, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
32	Of the things in this area only timeline events do.
33	
34	## No length limit on timeline texts
35	
36	The subject and message of a timeline event have no maximum length in the API.
37	
38	## Paged lists of comments and events
39	
40	The group-wide list of comments leaves answers out.
41	The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
42	A page size of -1 returns everything and page -1 the last page.
43	
44	## Lists can be filtered and reordered
45	
46	Both paged lists accept a filter expression, such as one naming a recipe, and another sort field and direction.
47	An invalid filter or sort field answers 400, and random order without a pagination seed answers 422.
48	
49	## Admin rights end at the group
50	
51	An admin may change and delete other users' comments and events only within the admin's own group.
52	These
... [17704 more characters]
````
</details>

**8. Bash** 
````
grep -rniE "comment|answer(s|ed)? (to|of) |one level|conversation|Idempotency|2000|replies" docs/product/ | grep -v "^docs/product/what-people-add" | grep -iE "comment|level|conversation|idempot|replies|2000"; grep -niE "one level|conversation|below the comment" docs/product/*.md; cat tests/integration_tests/user_recipe_tests/test_recipe_comment_replies.py | head -80; grep -n "def test" tests/integration_tests/user_recipe_tests/test_recipe_comment*.py
````
<details><summary>result, 14228 chars</summary>

````
docs/product/getting-recipes-in.md:248:Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.
docs/product/getting-recipes-in.md:326:A recipe read from a page, by AI or from another app's export gets the importing household's defaults for showing nutrition and assets, landscape view and disabling comments.
docs/product/households.md:181:A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
docs/product/households.md:195:A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.
docs/product/households.md:335:Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrition, assets, landscape view and disabled comments off.
docs/product/households.md:596:### Household switches comments off
docs/product/households.md:598:While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says.
docs/product/administration-and-scheduled-tasks.md:193:So are the answers remembered for an Idempotency-Key once they are 24 hours old.
docs/product/administration-and-scheduled-tasks.md:248:An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.
docs/product/administration-and-scheduled-tasks.md:347:A change either appends to or overrides a prompt, with text that is not blank and at most 20000 characters.
docs/product/administration-and-scheduled-tasks.md:781:An ingredient text is parsed with NLP (preselected), brute force or AI and shown as quantity, unit, food and comment.
docs/product/users-and-signing-in.md:447:private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets and disables comments.
docs/product/recipes.md:110:Its settings say whether it is public, shows nutrition and assets, uses the landscape view, has comments disabled and is locked.
docs/product/recipes.md:149:A zip brings the image; pasted J
... [11728 more characters]
````
</details>

**9. Bash** 
````
sed -n 1,200p mealie/routes/comments/__init__.py; cat mealie/alembic/versions/*add_comment_answers.py; grep -rn "comments" mealie --include=*.py | grep -vE "alembic|/schema/recipe/__init__" ; cat mealie/routes/_base/mixins.py | sed -n 40,200p
````
<details><summary>result, 17748 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends, Header
from pydantic import UUID4

from mealie.db.models.recipe.comment import RecipeComment
from mealie.repos.all_repositories import get_repositories
from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.recipe.recipe_comments import (
    RecipeCommentCreate,
    RecipeCommentOut,
    RecipeCommentPagination,
    RecipeCommentReplyCreate,
    RecipeCommentReplySave,
    RecipeCommentSave,
    RecipeCommentUpdate,
)
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import SuccessResponse

router = APIRouter(prefix="/comments", tags=["Recipe: Comments"])


@controller(router)
class RecipeCommentRoutes(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.comments

    def _check_private_household(self, comment: RecipeCommentOut) -> None:
        """What belongs to a private household doesn't exist for the other households."""
        group_recipes = get_repositories(self.session, group_id=self.group_id, household_id=None).recipes
        recipe = group_recipes.get_one(comment.recipe_id, "id")
        if not recipe or recipe.household_id == self.household_id:
            return

        household = self.repos.households.get_one(recipe.household_id)
        if not household or not household.preferences or household.preferences.private_household:
            raise not_found("Comment not found")

    def _check_comments_are_on(self, recipe: RecipeOut | None) -> None:
        if recipe and recipe.settings and recipe.settings.disable_comments:
            raise forbidden("Comments are switched off for this recipe")

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self) -> HttpRepo:
        return HttpRepo(self.repo, self.logger, self.registered_exceptions, self.t("generic.server-error"))

    def _check_comment_belongs_to_user(self, item_id: UUID4) -> None:
        comment = self.repo.get_one(item_id)
        if comment.user_id != self.user.id and not self.user.admin:
            raise forbidden("Comment does not belong to user")

    @router.get("", response_model=RecipeComm
... [15248 more characters]
````
</details>

**10. Bash** 
````
cat mealie/routes/recipe/shared_routes.py mealie/routes/recipe/exports.py; grep -rn "comment\|PublicRecipe\|model_dump\|read_public\|RecipeOut\|recipe_by\|get_one" mealie/routes/spa/__init__.py mealie/services/recipe/template_service.py | head -40; grep -rn "RecipeOut\|Recipe)" mealie/routes/explore/*.py | head; sed -n 570,600p docs/product/recipes.md; sed -n 636,680p docs/product/what-people-add-to-recipes-and-share-lin.md
````
<details><summary>result, 9174 chars</summary>

````
from zipfile import ZipFile

from fastapi import APIRouter, Depends
from pydantic import UUID4
from sqlalchemy.orm.session import Session
from starlette.background import BackgroundTask
from starlette.responses import FileResponse

from mealie.core.dependencies import get_temporary_zip_path
from mealie.core.root_logger import get_logger
from mealie.db.db_setup import generate_session
from mealie.repos.all_repositories import get_repositories
from mealie.routes._base.permissions import not_found
from mealie.schema.recipe import RecipeOut
from mealie.schema.recipe.recipe_image_types import RecipeImageTypes

router = APIRouter()

logger = get_logger()


@router.get("/shared/{token_id}", response_model=RecipeOut)
def get_shared_recipe(token_id: UUID4, session: Session = Depends(generate_session)) -> RecipeOut:
    db = get_repositories(session, group_id=None, household_id=None)

    token_summary = db.recipe_share_tokens.get_one(token_id)
    if token_summary and token_summary.is_expired:
        try:
            db.recipe_share_tokens.delete(token_id)
            session.commit()
        except Exception:
            logger.exception(f"Failed to delete expired token {token_id}")
            session.rollback()
        token_summary = None

    if token_summary is None:
        raise not_found("Token Not Found")

    token_summary.recipe.hide_members_only_comments()
    return token_summary.recipe


@router.get("/shared/{token_id}/zip", response_class=FileResponse)
def get_shared_recipe_as_zip(token_id: UUID4, session: Session = Depends(generate_session)) -> FileResponse:
    """Get a recipe and its original image as a Zip file"""

    recipe = get_shared_recipe(token_id=token_id, session=session)
    image_asset = recipe.image_dir.joinpath(RecipeImageTypes.original.value)

    with get_temporary_zip_path(auto_unlink=False) as temp_path:
        with ZipFile(temp_path, "w") as myzip:
            myzip.writestr(f"{recipe.slug}.json", recipe.model_dump_json())

            if image_asset.is_file():
                myzip.write(image_asset, arcname=image_asset.name)

        return FileResponse(
            temp_path, filename=f"{recipe.slug}.zip", background=BackgroundTask(temp_path.unlink, missing_ok=True)
        )
from shutil import rmtree

from starlette.background import BackgroundTask
from starlette.responses import FileResponse

from mealie.core.dependencies import get_temporary_path
from mealie.routes._base import controller
from mealie.routes._base.pdf im
... [6674 more characters]
````
</details>

**11. Bash** 
````
mkdir -p /tmp/probe && cd /work/mealie && cat > tests/integration_tests/user_recipe_tests/test_zz_probe.py <<'EOF'
from io import BytesIO
from zipfile import ZipFile
from uuid import uuid4
from tests.utils import api_routes
from .test_recipe_comment_replies import make_recipe, comment, answer, set_comments, set_private


def test_probe(api_client, unique_user, h2_user):
    set_private(api_client, unique_user, False)
    r = make_recipe(api_client, unique_user)
    root = comment(api_client, unique_user, r, "root")
    a = answer(api_client, h2_user, root["id"], "secret answer", key="k1").json()

    t = api_client.post(api_routes.shared_recipes, json={"recipeId": r["id"]}, headers=unique_user.token).json()
    z = api_client.get(f"/api/recipes/shared/{t['id']}/zip")
    print("ZIP", z.status_code, z.status_code == 200 and b"secret answer" in b"".join(ZipFile(BytesIO(z.content)).read(n) for n in ZipFile(BytesIO(z.content)).namelist()))

    set_private(api_client, unique_user, True)
    res = answer(api_client, h2_user, root["id"], "x", key="k1")
    print("REPLAY private", res.status_code, res.json().get("text"))
    u = api_client.put(api_routes.comments_item_id(a["id"]), json={"id": a["id"], "text": "edited"}, headers=h2_user.token)
    print("PUT by outsider author", u.status_code, u.json().get("text"))
    print("GET", api_client.get(api_routes.comments_item_id(a["id"]), headers=h2_user.token).status_code)
    api_client.delete(api_routes.comments_item_id(root["id"]), headers=unique_user.token)
    g = api_client.get(api_routes.recipes_slug(r["slug"]), headers=h2_user.token)
    print("moved, outsider recipe read", g.status_code, [c["text"] for c in g.json().get("comments", [])])
    l = api_client.get(api_routes.comments, params={"perPage": -1}, headers=h2_user.token).json()["items"]
    print("moved, outsider group list", [c["text"] for c in l if c["id"] == a["id"]])
    print("moved, outsider by id", api_client.get(api_routes.comments_item_id(a["id"]), headers=h2_user.token).status_code)
    z = api_client.get(f"/api/recipes/shared/{t['id']}/zip")
    print("ZIP moved", z.status_code, z.status_code == 200 and b"edited" in b"".join(ZipFile(BytesIO(z.content)).read(n) for n in ZipFile(BytesIO(z.content)).namelist()))
    set_private(api_client, unique_user, False)
    r = set_comments(api_client, unique_user, r, True)
    res = answer(api_client, h2_user, root["id"], "x", key="k1")
    print("REPLAY comments off", res.status_code)
EOF
timeout 500 uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_zz_probe.py -q -s -p no:cacheprovider 2>&1 | grep -E "ZIP|REPLAY|PUT|GET|moved|passed|failed|Error|assert" | grep -v "HTTP Request" ; rm tests/integration_tests/user_recipe_tests/test_zz_probe.py; git status --short
````
<details><summary>result, 322 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
ImportError while importing test module '/work/mealie/tests/integration_tests/user_recipe_tests/test_zz_probe.py'.
E   ImportError: attempted relative import with no known parent package
````
</details>

I'm running a throwaway test to confirm what the code does with shared zips, private households and replayed answers. The first run failed on an import, so I'm fixing that.


**12. Bash** 
````
cat > /tmp/probe/p.py <<'EOF'
from io import BytesIO
from zipfile import ZipFile
from tests.utils import api_routes
from tests.integration_tests.user_recipe_tests.test_recipe_comment_replies import make_recipe, comment, answer, set_comments, set_private


def test_probe(api_client, unique_user, h2_user):
    set_private(api_client, unique_user, False)
    r = make_recipe(api_client, unique_user)
    root = comment(api_client, unique_user, r, "root")
    a = answer(api_client, h2_user, root["id"], "secretanswer", key="k1").json()
    t = api_client.post(api_routes.shared_recipes, json={"recipeId": r["id"]}, headers=unique_user.token).json()

    def zipped(word):
        z = api_client.get(f"/api/recipes/shared/{t['id']}/zip")
        f = ZipFile(BytesIO(z.content))
        return z.status_code, any(word in f.read(n) for n in f.namelist())

    print("ZIP", zipped(b"secretanswer"))
    set_private(api_client, unique_user, True)
    res = answer(api_client, h2_user, root["id"], "x", key="k1")
    print("REPLAY private", res.status_code, res.json().get("text"))
    u = api_client.put(api_routes.comments_item_id(a["id"]), json={"id": a["id"], "text": "edited"}, headers=h2_user.token)
    print("PUT outsider author", u.status_code, u.json().get("text"))
    print("GET", api_client.get(api_routes.comments_item_id(a["id"]), headers=h2_user.token).status_code)
    api_client.delete(api_routes.comments_item_id(root["id"]), headers=unique_user.token)
    g = api_client.get(api_routes.recipes_slug(r["slug"]), headers=h2_user.token)
    print("moved, outsider recipe read", g.status_code, [c["text"] for c in g.json().get("comments", [])])
    l = api_client.get(api_routes.comments, params={"perPage": -1}, headers=h2_user.token).json()["items"]
    print("moved, outsider group list", [c["text"] for c in l if c["id"] == a["id"]])
    print("moved, outsider by id", api_client.get(api_routes.comments_item_id(a["id"]), headers=h2_user.token).status_code)
    print("ZIP moved", zipped(b"edited"))
    set_private(api_client, unique_user, False)
    set_comments(api_client, unique_user, r, True)
    print("REPLAY comments off", answer(api_client, h2_user, root["id"], "x", key="k1").status_code)
    set_private(api_client, unique_user, True)
EOF
cp /tmp/probe/p.py tests/integration_tests/user_recipe_tests/test_zz_probe.py
timeout 500 uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_zz_probe.py -q -s -p no:cacheprovider 2>&1 | grep -E "^(ZIP|REPLAY|PUT|GET|moved|E )|passed|failed" ; rm tests/integration_tests/user_recipe_tests/test_zz_probe.py; git status --short; sed -n 143,215p mealie/routes/spa/__init__.py | grep -n comment
````
<details><summary>result, 241 chars</summary>

````
ZIP (200, False)
REPLAY private 201 secretanswer
PUT outsider author 200 edited
GET 404
moved, outsider recipe read 200 ['edited']
moved, outsider group list ['edited']
moved, outsider by id 404
ZIP moved (200, False)
REPLAY comments off 201
````
</details>

**13. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/probe/w.py <<'EOF'
import json
A="docs/product/what-people-add-to-recipes-and-share-lin.md: "
G="docs/product/general.md: "
r={
"false":[
{"where":A+"Comments and timeline events are changed only by their author or an admin","text":"Everybody else in the group may read it.","code":"An answer on a private household's recipe can't be read by members of other households: GET /api/comments/{id} gives 404 (routes/comments get_one), the group-wide list leaves answers out, and the per-recipe list only works in one's own household."},
{"where":A+"Answers on a private household's recipe","text":"For the others, answering there and reading a single answer by its id answer 404, also for admins and for answers they wrote earlier.","code":"A repeat with the same Idempotency-Key is looked up before the household check. After the household turned private, the outsider's repeated POST .../replies got 201 with the answer and its text (run in a test)."},
],
"missing":[
{"what":"Once an answer on a private household's recipe has moved up, members of other households see its text in the recipe (GET /api/recipes/{slug}) and in the group-wide list, but GET /api/comments/{id} still gives them 404.","why":"The record says it becomes a comment directly under the recipe, and limits the 404 to 'a single answer'. A developer can't tell that the restriction stays after the move, or that it covers only the single read (confirmed by a test)."}
],
"twice":[
{"where":[G+"A repeated request adds only once",A+"A repeated answer is added once"],"what":"The whole rule: Idempotency-Key, same user, same key, same call, 24 hours, first answer returned, nothing added. Changing the window or scope in one leaves the other wrong."},
{"where":[A+"A changed text says that it was changed",A+"Comments say when their wording changed"],"what":"editedAt is null until the wording first changes, and saving the same wording leaves it as it was; stated almost word for word in both."}
],
"owner":[
{"id":"POL-COMMENTS-OFF","text":"The calls for timeline events don't check that yet.","change":"The request only closes the gap for the older comment call, so that sentence should simply go. It was replaced by a new admitted gap for timeline events, which narrows what the agreement is seen to cover today. Neither request asks for this."}
],
"not_current":[],
"entries_added":6,
"entries_edited":21}
json.dump(r,open('/work/handoff/record.json','w'),indent=1)
EOF
python3 -I /tmp/probe/w.py && python3 -I -m json.tool /work/handoff/record.json >/dev/null && echo ok; rm -r /tmp/probe; git -C /work/mealie status --short
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote `/work/handoff/record.json`: 2 false statements, 1 missing point, 2 rules stated twice, 1 changed owner agreement (POL-COMMENTS-OFF) and nothing not current (6 entries added, 21 edited).
The main false one: after a household turns private, an outsider repeating an answer with the same Idempotency-Key still gets 201 and the text.
A temporary test confirmed that and the moved-up answer visibility; I removed it, the project is unchanged, and I did not run the existing test suite.
