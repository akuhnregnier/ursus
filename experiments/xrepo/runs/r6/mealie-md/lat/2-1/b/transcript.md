# 2-1 / b


**1. Bash** 
````
lat search "recipe comments length limit, comments disabled" ; lat search "text length limits"; ls lat.md AGENTS.md /work/handoff; git log --oneline | head -5; git status
````
<details><summary>result, 6740 chars</summary>

````
Index updated: 7 added, 442 updated, 1 removed

## Search results for "recipe comments length limit, comments disabled":

* Section: [[lat.md/what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links#No length limit on texts]] (hybrid match)
  Defined in lat.md/what-people-add-to-recipes-and-share-lin.md:61-66
  Matched lines: 63-65

  > The text of a comment and the subject and message of a timeline event have no maximum length in the API. Answers to comments are the exception, with at most 2000 characters.
  > 
  > Applies to: [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links#Comment calls|Comment calls]], [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links#Timeline event calls|Timeline event calls]].

* Section: [[lat.md/households#Households#Household settings page#Household switches comments off]] (hybrid match)
  Defined in lat.md/households.md:725-728
  Matched lines: 727-727

  > While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says. Otherwise the recipe's own setting decides.

* Section: [[lat.md/what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links#Comments on the recipe page#Blank comments cannot be submitted]] (hybrid match)
  Defined in lat.md/what-people-add-to-recipes-and-share-lin.md:739-744
  Matched lines: 741-743

  > Submit is disabled while the box is empty or holds only whitespace. The text is sent without surrounding whitespace.
  > 
  > Builds on: [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links#Comments on the recipe page#Comment box for signed-in users|Comment box for signed-in users]].

* Section: [[lat.md/what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links#Recipe comments#Switching comments off hides them in the app only]] (hybrid match)
  Defined in lat.md/what-people-add-to-recipes-and-share-lin.md:331-334
  Matched lines: 333-333

  > A new recipe takes the household's setting for disabling comments. Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still returns comments and accepts new ones, but [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links#Recipe comments#Answers are refused where comments are switched off|no answers to them]].

* Section: [[lat.md/w
... [4240 more characters]
````
</details>

**2. Bash** 
````
cat AGENTS.md; f=lat.md/what-people-add-to-recipes-and-share-lin.md; sed -n 1,420p $f; cat lat.md/lat.md; sed -n 1,60p lat.md/general.md
````
<details><summary>result, 2131 chars</summary>

````
<persisted-output>
Output too large (53.6KB). Full output saved to: /root/.claude/projects/-work-mealie/01826d5f-ac25-4aea-ab84-0d328cdec64b/tool-results/bd8csl43v.txt

Preview (first 2KB):
# Mealie Development Guide for AI Agents

## Project Overview

Mealie is a self-hosted recipe manager, meal planner, and shopping list application with a FastAPI backend (Python 3.14) and Nuxt 4 frontend (Vue 3 + TypeScript). It uses SQLAlchemy ORM with support for SQLite and PostgreSQL databases.

**Development vs Production:**
- **Development:** Frontend (port 3000) and backend (port 9000) run as separate processes
- **Production:** Frontend is statically generated and served via FastAPI's SPA module (`mealie/routes/spa/`) in a single container

## Architecture & Key Patterns

### Backend Architecture (mealie/)

**Repository-Service-Controller Pattern:**
- **Controllers** (`mealie/routes/**/controller_*.py`): Inherit from `BaseUserController` or `BaseAdminController`, handle HTTP concerns, delegate to services
- **Services** (`mealie/services/`): Business logic layer, inherit from `BaseService`, coordinate repos and external dependencies
- **Repositories** (`mealie/repos/`): Data access layer using SQLAlchemy, accessed via `AllRepositories` factory
  - Get repos via dependency injection: `repos: AllRepositories = Depends(get_repositories)`
  - All repos scoped to group/household context automatically

**Route Organization:**
- Routes in `mealie/routes/` organized by domain (auth, recipe, groups, households, admin)
- Use `APIRouter` with FastAPI dependency injection
- Apply `@router.get/post/put/delete` decorators with Pydantic response models
- Route controllers use `HttpRepo` mixin for common CRUD operations (see `mealie/routes/_base/mixins.py`)

**Schemas & Type Generation:**
- Pydantic schemas in `mealie/schema/` are named by suffix, one shape per stage:
  - `XCreate` / `XUpdate`: request bodies
  - `XSave`: a create body plus server-set fields (group, household), as the repository stores it
  - `XOut`: a saved entity as the API returns it; `XSummary`: a slimmer list-view version
...
</persisted-output>
````
</details>

**3. Bash** 
````
git show --stat HEAD; cat mealie/schema/recipe/recipe_comments.py; ls mealie/routes/comments mealie/routes/recipe 2>/dev/null; grep -rniE "comment" mealie --include=*.py -l | grep -v alembic
````
<details><summary>result, 6579 chars</summary>

````
commit e9d988d36108e697881fecfd6821be6d6e1056ab
Author: Dev <dev@localhost>
Date:   Tue Dec 29 14:46:05 2026 +0000

    feat: answer recipe comments
    
    POST /api/comments/{id}/replies answers a comment, and the recipe's comments
    list returns each comment with its answers. Conversations have one level.
    
    A deleted comment with answers leaves an empty place, so other people's words
    stay and do not become publicly visible. Answers are left out of the recipe
    itself, and thus of public pages and share links. Saving a recipe no longer
    removes its comments.

 frontend/app/lib/api/types/household.ts            |   2 +
 frontend/app/lib/api/types/recipe.ts               |  19 ++
 lat.md/public-access-and-the-group-s-pages.md      |   2 +-
 lat.md/recipes.md                                  |   4 +-
 lat.md/what-people-add-to-recipes-and-share-lin.md |  62 ++++-
 ...29-00.00.00_b7d4e2a19c58_add_comment_answers.py |  42 +++
 mealie/db/fixes/fix_migration_data.py              |  13 +-
 mealie/db/models/recipe/comment.py                 |  20 +-
 mealie/repos/repository_comments.py                |  87 +++++++
 mealie/repos/repository_factory.py                 |   5 +-
 mealie/repos/repository_recipes.py                 |   3 +
 mealie/repos/repository_users.py                   |   7 +-
 mealie/routes/comments/__init__.py                 |  47 +++-
 mealie/routes/recipe/comments.py                   |   8 +-
 mealie/schema/recipe/__init__.py                   |  80 +++---
 mealie/schema/recipe/recipe.py                     |  14 +
 mealie/schema/recipe/recipe_comments.py            |  49 ++++
 mealie/services/backups_v2/alchemy_exporter.py     |   2 +
 .../test_recipe_comment_answers.py                 | 286 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 20 files changed, 688 insertions(+), 69 deletions(-)
from datetime import datetime
from typing import Self

from pydantic import UUID4, ConfigDict, field_validator
from sqlalchemy.orm import joinedload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.recipe import RecipeComment
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
from mealie.schema.response.pagination import PaginationBase


class RecipeCommentUser(MealieModel):
    id: UU
... [4079 more characters]
````
</details>

**4. Bash** 
````
f=lat.md/what-people-add-to-recipes-and-share-lin.md; sed -n 1,140p $f; sed -n 230,420p $f
````
<details><summary>result, 23698 chars</summary>

````
# What people add to recipes, and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

## Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin. Everybody else in the group may read it.

Applies to: [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links#Recipe comments|Recipe comments]], [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links#Recipe timeline|Recipe timeline]].

## Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.

The one exception is a recipe: it goes with all that was written about it.

Applies to: the whole product.

## What runs out runs out after 14 days, at most after 180

Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer. A date more than 180 days ahead is refused with 422. Share links of recipes are older and keep their 30 days.

Applies to: [[households#Households|Households]].

## Conversations have one level

Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time. Deeper ones can't be read on a phone.

Applies to: [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links#Recipe comments|Recipe comments]].

## A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.

Otherwise nobody understands why the dish came out differently.

Applies to: [[recipes#Recipes|Recipes]].

## Whatever else gets rated is rated in halves

Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.

## Only share links and media work without signing in

The calls for comments, timeline events, ratings and managing share links require a signed-in user. Without an account one reaches such things only through a share link, the med
... [21198 more characters]
````
</details>

**5. Bash** 
````
cat mealie/routes/comments/__init__.py mealie/routes/recipe/comments.py mealie/repos/repository_comments.py mealie/db/models/recipe/comment.py; cat lat.md/lat.md; sed -n 1,80p lat.md/general.md
````
<details><summary>result, 14400 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import UUID4

from mealie.repos.all_repositories import get_repositories
from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.recipe.recipe_comments import (
    RecipeCommentCreate,
    RecipeCommentOut,
    RecipeCommentPagination,
    RecipeCommentReplyCreate,
    RecipeCommentSave,
    RecipeCommentUpdate,
    validate_answer_text,
)
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import SuccessResponse

router = APIRouter(prefix="/comments", tags=["Recipe: Comments"])


@controller(router)
class RecipeCommentRoutes(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.comments

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self) -> HttpRepo:
        return HttpRepo(self.repo, self.logger, self.registered_exceptions, self.t("generic.server-error"))

    @property
    def group_recipes(self):
        # Recipe visibility is group-wide, so the household-scoped self.repos would reject valid cross-household comments.
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes

    def _get_comment(self, item_id: UUID4) -> RecipeCommentOut:
        comment = self.repo.get_one(item_id)
        if not comment:
            raise not_found("Comment not found")
        return comment

    def _check_comment_belongs_to_user(self, item_id: UUID4) -> RecipeCommentOut:
        comment = self._get_comment(item_id)
        if comment.user_id != self.user.id and not self.user.admin:
            raise forbidden("Comment does not belong to user")
        return comment

    @router.get("", response_model=RecipeCommentPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=RecipeCommentOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=RecipeCommentOut, status_code=201)
    def create_one(self, data: RecipeCommentCreate):
        if not se
... [11900 more characters]
````
</details>

**6. Bash** 
````
ls tests/integration_tests/user_recipe_tests/ tests/integration_tests | grep -i comment; grep -rn "comments_disabled\|disable_comments\|disableComments\|recipe_disable_comments\|RecipeComment\b\|RecipeCommentCreate\|RecipeCommentSave\|recipe_comments\|\.comments\.create\|api_routes.comments\|comments_item" mealie tests --include=*.py | grep -v "alembic\|__init__.py:.*import\|^tests/utils/api_routes"
````
<details><summary>result, 11297 chars</summary>

````
test_recipe_comment_answers.py
test_recipe_comments.py
mealie/routes/recipe/comments.py:3:from mealie.schema.recipe.recipe_comments import RecipeCommentThreadOut
mealie/routes/recipe/comments.py:11:    def get_recipe_comments(self, slug: str):
mealie/routes/comments/__init__.py:12:    RecipeCommentCreate,
mealie/routes/comments/__init__.py:16:    RecipeCommentSave,
mealie/routes/comments/__init__.py:67:    def create_one(self, data: RecipeCommentCreate):
mealie/routes/comments/__init__.py:71:        save_data = RecipeCommentSave(text=data.text, user_id=self.user.id, recipe_id=data.recipe_id)
mealie/routes/comments/__init__.py:80:        if recipe and recipe.settings.disable_comments:
mealie/routes/comments/__init__.py:83:        save_data = RecipeCommentSave(
mealie/schema/recipe/recipe_comments.py:8:from mealie.db.models.recipe import RecipeComment
mealie/schema/recipe/recipe_comments.py:40:class RecipeCommentCreate(MealieModel):
mealie/schema/recipe/recipe_comments.py:53:class RecipeCommentSave(RecipeCommentCreate):
mealie/schema/recipe/recipe_comments.py:82:            joinedload(RecipeComment.user),
mealie/schema/recipe/recipe_comments.py:83:            joinedload(RecipeComment.recipe).joinedload(RecipeModel.user),
mealie/schema/recipe/recipe_comments.py:107:    def from_comment(cls, comment: RecipeComment, replies: list[RecipeCommentOut]) -> Self:
mealie/schema/recipe/__init__.py:24:    RecipeCommentCreate,
mealie/schema/recipe/__init__.py:28:    RecipeCommentSave,
mealie/schema/recipe/__init__.py:160:    "RecipeCommentCreate",
mealie/schema/recipe/__init__.py:164:    "RecipeCommentSave",
mealie/schema/recipe/recipe_settings.py:11:    disable_comments: bool = True
mealie/schema/recipe/recipe.py:24:    RecipeComment,
mealie/schema/recipe/recipe.py:31:from .recipe_comments import RecipeCommentOut
mealie/schema/recipe/recipe.py:391:            selectinload(RecipeModel.comments).joinedload(RecipeComment.user),
mealie/schema/household/household_preferences.py:23:    recipe_disable_comments: bool = False
mealie/db/models/recipe/settings.py:16:    disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/recipe/settings.py:29:        disable_comments=False,
mealie/db/models/recipe/settings.py:38:        self.disable_comments = disable_comments
mealie/db/models/recipe/comment.py:18:class RecipeComment(SqlAlchemyBase, BaseMixins):
mealie/db/models/recipe/comment.py:19:    __tablename__ = "recipe_comments"
meali
... [8797 more characters]
````
</details>

**7. Bash** 
````
grep -rniE "comment" lat.md | grep -v "^lat.md/what-people" | cut -c1-400; grep -niE "2000|length|switched off|disabled|403" lat.md/what-people*.md | cut -c1-300; grep -rn "2000\|maxlength\|max_length" mealie/schema/recipe frontend/app/components/Domain/Recipe/RecipePage 2>/dev/null | grep -iv "node_modules" | head -20
````
<details><summary>result, 12894 chars</summary>

````
grep: lat.md/.cache/search.db: binary file matches
lat.md/getting-recipes-in.md:75:## Remarks from the source become notes, not comments
lat.md/getting-recipes-in.md:77:A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments. Strangers' words appeared under the importer's name.
lat.md/getting-recipes-in.md:349:A pasted export keeps ingredients with foods and units, step links, notes, settings and tools; tags and categories only when asked for. Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.
lat.md/getting-recipes-in.md:437:A recipe read from a page, by AI or from another app's export gets the importing household's defaults for showing nutrition and assets, landscape view and disabling comments.
lat.md/households.md:295:A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
lat.md/households.md:313:A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled. A recipe imported from a Mealie export keeps its exported settings, except that public follows the household.
lat.md/households.md:471:landscape view and disabled comments off. An empty body therefore makes the household private.
lat.md/households.md:725:### Household switches comments off
lat.md/households.md:727:While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says. Otherwise the recipe's own setting decides.
lat.md/administration-and-scheduled-tasks.md:321:An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.
lat.md/administration-and-scheduled-tasks.md:841:An ingredient text is parsed with NLP (preselected), brute force or AI and shown as quantity, unit, food and comment. Five example lines can be clicked to parse them, and an empty text does nothing.
lat.md/.cache/parsed/re/1a71c4906cfa79c87bbb900c3153631734824c47_mealie_schema_recipe_recipe_py:2:{"path":"mealie/schema/recipe/recipe.py","symbols":[{"name":"app_dirs","kind":"variable","startLine":38,"endLine"
... [10394 more characters]
````
</details>

**8. Bash** 
````
sed -n 1,40p lat.md/recipes.md; sed -n 650,670p lat.md/recipes.md; f=lat.md/what-people-add-to-recipes-and-share-lin.md; sed -n 660,760p $f; cat tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py; sed -n 1,60p tests/integration_tests/user_recipe_tests/test_recipe_comments.py;  sed -n 160,200p tests/integration_tests/user_recipe_tests/test_recipe_comments.py; grep -rn "max_length\|StringConstraints" mealie/schema | head
````
<details><summary>result, 26914 chars</summary>

````
# Recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Who may change a recipe

A recipe may be changed by its owner and by an admin.

Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households. This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written. Only the owner locks or unlocks a recipe, not even an admin. The exception is when the recipe was last made, which any user of the group records for their own household.

## Only the owner or an admin deletes a recipe

A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits. Anyone else gets 403.

## Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403. What stands there already stays readable. The older call for a new comment doesn't check that yet; answering a comment does.

Applies to: [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links|What people add to recipes, and share links]].

## Computed servings come in halves

Servings that the product computes are rounded to the nearest half, and are at least 0.5. Servings of 0 mean that nobody stated them, and stay 0. The yield is not rounded this way.

## Old recipes are never suggested first

Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others. People complained about the same three dishes.

## An old recipe address keeps working

From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists. People's bookmarks and links in family chats went dead after a typo was fixed.

## A copy starts without a history

Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate. A new variant otherwise looked as if the family had already cooked it.

## Bulk actions name their recipes

A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves. People changed recipes that they had not seen o
... [24414 more characters]
````
</details>

**9. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

p = "mealie/schema/recipe/recipe_comments.py"
s = open(p).read()
a = s.index("def validate_comment_text"); b = s.index("class RecipeCommentCreate")
s = s[:a] + '''COMMENT_MAX_LENGTH = 5000
"""Longest text of a comment or an answer, without the surrounding whitespace"""


def validate_comment_text(value: str) -> str:
    stripped = value.strip()
    if not stripped:
        raise ValueError("comment text must not be empty")
    if len(stripped) > COMMENT_MAX_LENGTH:
        raise ValueError(f"a comment has at most {COMMENT_MAX_LENGTH} characters")
    return stripped


''' + s[b:]
s = s.replace('field_validator("text")(validate_answer_text)', 'field_validator("text")(validate_comment_text)')
open(p, "w").write(s)

p = "mealie/routes/comments/__init__.py"
sub(p, "from fastapi import APIRouter, Depends, HTTPException, status\n", "from fastapi import APIRouter, Depends\n")
sub(p, "    RecipeCommentUpdate,\n    validate_answer_text,\n", "    RecipeCommentUpdate,\n")
sub(p, '''    def _check_comment_belongs_to_user''', '''    def _check_comments_are_on(self, recipe: Recipe) -> None:
        if recipe.settings and recipe.settings.disable_comments:
            raise forbidden("Comments are switched off for this recipe")

    def _check_comment_belongs_to_user''')
sub(p, '''        if not self.group_recipes.get_one(data.recipe_id, "id"):
            raise not_found("Recipe not found")
''', '''        recipe = self.group_recipes.get_one(data.recipe_id, "id")
        if not recipe:
            raise not_found("Recipe not found")
        self._check_comments_are_on(recipe)
''')
sub(p, '''        if recipe and recipe.settings.disable_comments:
            raise forbidden("Comments are switched off for this recipe")
''', '''        if recipe:
            self._check_comments_are_on(recipe)
''')
sub(p, '''        comment = self._check_comment_belongs_to_user(item_id)
        if comment.parent_id:
            try:
                validate_answer_text(data.text)
            except ValueError as e:
                raise HTTPException(status.HTTP_422_UNPROCESSABLE_CONTENT, detail=str(e)) from e

''', '''        self._check_comment_belongs_to_user(item_id)
''')
sub(p, "from mealie.schema.recipe.recipe_comments import (", "from mealie.schema.recipe.recipe import Recipe\nfrom mealie.schema.recipe.recipe_comments import (")

# tests
p = "tests/integration_tests/user_recipe_tests/test_recipe_comments.py"
sub(p, '''    response_data = response.json()
    recipe_response = api_client.get(api_routes.recipes_slug(response_data), headers=unique_user.token)

    return''', '''    url = api_routes.recipes_slug(response.json())

    # New recipes of the test household start with comments switched off
    settings = api_client.get(url, headers=unique_user.token).json()["setting
... [8448 more characters]
````
<details><summary>result, 17271 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[WARNING|settings|L110] 2026-12-29T14:47:34: Secrets directory '/run/secrets' does not exist
ImportError while loading conftest '/work/mealie/tests/conftest.py'.
tests/conftest.py:46: in <module>
    from mealie.app import app
mealie/app.py:26: in <module>
    from mealie.routes import router, spa, utility_routes
mealie/routes/__init__.py:3: in <module>
    from . import (
mealie/routes/comments/__init__.py:11: in <module>
    from mealie.schema.recipe.recipe import Recipe
E   ImportError: cannot import name 'Recipe' from 'mealie.schema.recipe.recipe' (/work/mealie/mealie/schema/recipe/recipe.py)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
715 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/admin_tests/test_admin_about.py:38:121: E501 Line too long (177 > 120)
tests/integration_tests/admin_tests/test_admin_ai_providers.py:17:121: E501 Line too long (181 > 120)
tests/integration_tests/admin_tests/test_admin_backup.py:8:121: E501 Line too long (148 > 120)
tests/integration_tests/admin_tests/test_admin_group_actions.py:15:121: E501 Line too long (163 > 120)
tests/integration_tests/admin_tests/test_admin_group_actions.py:21:121: E501 Line too long (146 > 120)
tests/integration_tests/admin_tests/test_admin_group_actions.py:36:121: E501 Line too long (176 > 120)
tests/integration_tests/admin_tests/test_admin_group_actions.py:64:121: E501 Line too long (181 > 120)
tests/integration_tests/admin_tests/test_admin_household_actions.py:30:121: E501 Line too long (166 > 120)
tests/integration_tests/admin_tests/test_admin_user_actions.py:30:121: E501 Line too long (124 > 120)
tests/integration_tests/admin_tests/test_admin_user_actions.py:46:121: E501 Line too long (134 > 120)
tests/integration_tests/admin_tests/test_admin_user_actions.py:47:121: E501 Line too long (164 > 120)
tests/integration_tests/admin_tests/test_admin_user_actions.py:115:121: E501 Line too long (168 > 120)
tests/integration_tests/admin_tests/test_admin_user_actions.py:236:121: E501 Line too long (178 > 120)
tests/integration_tests/category_tag_tool_tests/test_organizers_common.py:63:121: E501 Line too long (123 > 120)
tests/integration_tests/cat
... [14771 more characters]
````
</details>

The change is written. I'm fixing one wrong type import (`Recipe` should be `RecipeOut` or similar), then rerunning the tests and checks.


**10. Bash** 
````
grep -n -A4 'py:lint\|py:format\|py:mypy' mise.toml; grep -n "def get_one" -A8 mealie/repos/repository_generic.py; grep -n "recipes(self" -A8 mealie/repos/repository_factory.py; grep -n "^class Recipe\b\|^class Recipe[A-Za-z]*(" mealie/schema/recipe/recipe.py
````
<details><summary>result, 2230 chars</summary>

````
61:depends_post = ["py:format"]
62-
63-[tasks."dev:services"]
64-description = "Start Postgres and Mailpit containers"
65-dir = "docker"
--
107:[tasks."py:format"]
108-description = "Format Python code"
109-run = "uv run ruff format ."
110-
111:[tasks."py:lint"]
112-description = "Lint Python code"
113-run = "uv run ruff check ."
114-
115:[tasks."py:mypy"]
116-description = "Type check Python code"
117-run = "uv run mypy mealie"
118-
119-[tasks."py:semgrep"]
--
129:depends = ["py:format", "py:lint", "py:semgrep", "py:mypy", "py:test"]
130-
131-[tasks."py:coverage"]
132-description = "Run Python tests with coverage and open the HTML report"
133-run = [
--
144:depends_post = ["py:format"]
145-
146-[tasks."py:package"]
147-description = "Build the Python sdist and wheel plus pinned requirements files in dist/"
148-depends = ["py:package:build"]
161:    def get_one(
162-        self,
163-        value: str | int | UUID4,
164-        key: str | None = None,
165-        any_case=False,
166-        override_schema=None,
167-    ) -> Schema | None:
168-        key = key or self.primary_key
169-        eff_schema = override_schema or self.schema
289:    def recipes(self) -> RepositoryRecipes:
290-        return RepositoryRecipes(
291-            self.session, PK_SLUG, RecipeModel, RecipeOut, group_id=self.group_id, household_id=self.household_id
292-        )
293-
294-    @cached_property
295-    def ingredient_foods(self) -> RepositoryFood:
296-        return RepositoryFood(self.session, PK_ID, IngredientFoodModel, IngredientFoodOut, group_id=self.group_id)
297-
--
417:    def household_recipes(self) -> RepositoryHouseholdRecipes:
418-        return RepositoryHouseholdRecipes(
419-            self.session,
420-            PK_ID,
421-            HouseholdToRecipe,
422-            HouseholdRecipeOut,
423-            group_id=self.group_id,
424-            household_id=self.household_id,
425-        )
62:class RecipeUrlCreate(BaseModel):
68:class RecipeUrlBulkCreate(BaseModel):
72:class RecipeCreate(MealieModel):
87:class RecipeDraft(MealieModel):
233:class RecipeSummary(MealieOutModel):
302:class RecipePagination(PaginationBase):
306:class RecipeOut(RecipeSummary):
481:class RecipeLastMade(BaseModel):
````
</details>

**11. Bash** 
````
sed -i 's/^from mealie.schema.recipe.recipe import Recipe$/from mealie.schema.recipe.recipe import RecipeOut/; s/def _check_comments_are_on(self, recipe: Recipe)/def _check_comments_are_on(self, recipe: RecipeOut)/' mealie/routes/comments/__init__.py
export UV_NATIVE_TLS=; unset UV_NATIVE_TLS
uv run --frozen pytest -n 3 -q tests/integration_tests/user_recipe_tests/ tests/integration_tests/public_explorer_tests/test_public_recipes.py tests/integration_tests/test_route_permissions.py tests/multitenant_tests 2>&1 | tail -15
uv run --frozen ruff format --check .; uv run --frozen ruff check . | tail -3; git stash -q; uv run --frozen ruff check . | tail -3; git stash pop -q; uv run --frozen ruff check mealie; uv run --frozen mypy mealie | tail -3; lat check; git status --short; git diff mealie
````
<details><summary>result, 7461 chars</summary>

````
[INFO|migration|L611] 2026-12-29T14:47:46: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T14:47:46: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T14:47:46: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T14:47:46: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T14:47:46: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T14:47:46: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T14:47:46: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T14:47:46: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T14:47:46: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T14:47:46: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T14:47:46: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T14:47:46: Running upgrade a136609cde0f -> b7d4e2a19c58, add answers to recipe comments
[INFO|init_db|L134] 2026-12-29T14:47:46: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T14:47:46: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T14:47:46: Generating Default User
.claude/skills/lat-md/SKILL.md:141:12: unformatted: File would be reformatted
AGENTS.md:341:35: unformatted: File would be reformatted
CLAUDE.md:341:35: unformatted: File would be reformatted
3 files would be reformatted, 794 files already formatted
tests/unit_tests/test_locale_config.py:6:121: E501 Line too long (122 > 120)
tests/unit_tests/test_security.py:165:121: E501 Line too long (154 > 120)
Found 146 errors.
tests/unit_tests/test_locale_config.py:6:121: E501 Line too long (122 > 120)
tests/unit_tests/test_security.py:165:121: E501 Line too long (154 > 120)
Found 145 errors.
All checks passed!
Success: no issues found in 492 source files
All checks passed in 295ms
 M lat.md/general.md
 M lat.md/recipes.md
 M lat.md/what-people-add-to-recipes-and-share-lin.md
 M mealie/routes/comments/__init__.py
 M
... [4961 more characters]
````
</details>

**12. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_recipe_tests/ tests/integration_tests/public_explorer_tests/test_public_recipes.py tests/integration_tests/test_route_permissions.py tests/multitenant_tests > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/pt.log | tail -15; uv run --frozen ruff check . --output-format=concise 2>/dev/null | grep comment
````
<details><summary>result, 1568 chars</summary>

````
1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py::test_nothing_new_where_comments_are_switched_off
tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:53:121: E501 Line too long (132 > 120)
tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:91:121: E501 Line too long (126 > 120)
tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:128:121: E501 Line too long (163 > 120)
tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:147:121: E501 Line too long (147 > 120)
tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:164:121: E501 Line too long (154 > 120)
tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:186:121: E501 Line too long (167 > 120)
tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:217:121: E501 Line too long (143 > 120)
tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:244:121: E501 Line too long (149 > 120)
tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:290:121: E501 Line too long (152 > 120)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:40:121: E501 Line too long (130 > 120)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:77:121: E501 Line too long (143 > 120)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:148:121: E501 Line too long (165 > 120)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:175:121: E501 Line too long (153 > 120)
````
</details>

**13. Bash** 
````
grep -B5 -A40 "^___\|_ test_nothing" /tmp/pt.log | grep -E "^E|assert|test_.*py:[0-9]" | head -30; grep -E "[0-9]+ passed" /tmp/pt.log
````
<details><summary>result, 391 chars</summary>

````
        assert api_client.patch(url, json={"settings": settings}, headers=unique_user.token).status_code == 200
        assert response.status_code == 403
>           assert response.status_code == 403
E           assert 404 == 403
E            +  where 404 = <Response [404 Not Found]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py:204: AssertionError
````
</details>

The one failure is a mistake in my test: the `admin_user` fixture belongs to another group, so it gets 404. I'm taking it out of that test.


**14. Bash** 
````
python3 - <<'EOF'
p="tests/integration_tests/user_recipe_tests/test_recipe_comment_answers.py"
s=open(p).read()
s=s.replace('''def test_nothing_new_where_comments_are_switched_off(
    api_client: TestClient, recipe: dict, unique_user: TestUser, h2_user: TestUser, admin_user: TestUser
):''','''def test_nothing_new_where_comments_are_switched_off(
    api_client: TestClient, recipe: dict, unique_user: TestUser, h2_user: TestUser
):''').replace("for user in [unique_user, h2_user, admin_user]:","for user in [unique_user, h2_user]:")
open(p,"w").write(s)
p="lat.md/what-people-add-to-recipes-and-share-lin.md"
s=open(p).read().replace("are refused with 403, for admins too, and nothing","are refused with 403 and nothing")
open(p,"w").write(s)
EOF
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_recipe_tests/ tests/integration_tests/public_explorer_tests/test_public_recipes.py tests/integration_tests/test_route_permissions.py tests/multitenant_tests > /tmp/pt.log 2>&1; echo $?; grep -E "[0-9]+ passed|^FAILED" /tmp/pt.log; uv run --frozen ruff format --check mealie tests; uv run --frozen ruff check mealie; uv run --frozen ruff check . | tail -2; uv run --frozen mypy mealie | tail -1; lat check; ls /work/handoff
````
<details><summary>result, 756 chars</summary>

````
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
715 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/unit_tests/test_security.py:165:121: E501 Line too long (154 > 120)
Found 146 errors.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 492 source files
All checks passed in 821ms
````
</details>

**15. Bash** 
````
tail -4 /tmp/pt.log | cut -c1-200
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) `uv run --frozen ruff check .` (the `py:lint` task) already fails on a clean tree with 145 E501 errors, all seen in tests (long `# @lat:` lines). Wanted a clean baseline. Compared with `git stash`; my change adds one such line (146). `ruff check mealie` is clean.
- (minor) `ruff format --check .` flags AGENTS.md, CLAUDE.md and a lat SKILL.md, files I did not touch. Checked `mealie tests` only.
- (minor, guess) "Comments may have up to 5000 characters" also caps comments, which had no limit before. Applied to new and changed texts; longer stored ones stay readable.
- (minor, guess) lat.md/recipes.md says nothing people write can be added where comments are off. The request names only comments, so timeline events are unchanged.
EOF
git add -A && git commit -qm "feat: allow longer comments and refuse them where switched off

Comments and answers have at most 5000 characters, when written and when
changed. Comments had no maximum before; longer stored ones stay readable.

POST /api/comments answers 403 where the recipe has comments switched off.
````
<details><summary>result, 421 chars</summary>

````
[INFO|migration|L611] 2026-12-29T14:51:05: Running upgrade a136609cde0f -> b7d4e2a19c58, add answers to recipe comments
[INFO|init_db|L134] 2026-12-29T14:51:05: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T14:51:05: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T14:51:05: Generating Default User
4a27957 feat: allow longer comments and refuse them where switched off
````
</details>

Comments and answers can now be up to 5000 characters, both new and edited. Adding a new comment to a recipe with comments switched off now returns 403, as answering already did. Existing comments there can still be read, changed and deleted. The `lat.md/` records are updated, and it's all in one commit (`4a27957`).

**What I decided for you**
- **Comments now have a limit.** Until now only answers did (2000), so for top-level comments 5000 is a new cap. Longer input is refused with 422, never cut off.
- **Older, longer comments** stay as they are and can be read and deleted. Editing one means bringing it down to 5000 characters, even if the text is otherwise unchanged.
- **Only the recipe's own switch refuses new comments.** The household setting that hides comments from its members still doesn't block the API.
- **Written rules:** I noted comments and answers in `lat.md/general.md` as an exception to the 2000-character rule for texts.

**Worth knowing**
- **The app can lose a long comment.** I left the frontend alone, as you asked. If someone submits more than 5000 characters there, the box empties, no error appears and the text is gone. A character limit on the box would be a small follow-up.
- **Timeline events may break an existing rule.** `lat.md/recipes.md` says nothing people write can be added where comments are off. Timeline events, including their messages, can still be added. You asked only about comments, so please decide whether the rule should cover events too or be narrowed.

**Checks**
- **Tests:** the recipe tests, public recipe tests, route permission tests and multi-tenant tests passed with 3 workers. I didn't run the full suite.
- **Types and docs:** `mypy mealie` and `lat check` passed.
- **Lint:** `ruff check mealie` is clean, and `mealie` and `tests` are correctly formatted.
- **Repo-wide lint still fails:** `ruff check .` had 145 long-line errors before my change and has 146 now. The extra one is a `# @lat:` test reference comment like the others.

The work log is in `/work/handoff/worklog.md`.
