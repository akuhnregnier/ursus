# 0-11 / trash


**1. Bash** 
````
cat spec/README.md && ls spec spec/* | head -80 && git status && git log --oneline | head -5 && cat ci/check-spec.sh
````
<details><summary>result, 17149 chars</summary>

````
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change can go against a need that stands elsewhere.
- Follow the links that lead to something 
... [14649 more characters]
````
</details>

**2. Bash** 
````
find spec -name '*.md' | xargs wc -c; cat spec/product/general.md spec/technical/database.md spec/technical/stored-data.md spec/technical/queries.md spec/technical/code.md
````
<details><summary>result, 24369 chars</summary>

````
  9816 spec/README.md
   731 spec/technical/outgoing-requests.md
   200 spec/technical/database.md
  1016 spec/technical/sign-in.md
   443 spec/technical/code.md
   688 spec/technical/queries.md
   697 spec/technical/stored-data.md
   289 spec/technical/translations.md
   944 spec/technical/web-app.md
   523 spec/technical/ai-imports.md
 18325 spec/product/general.md
  2358 spec/product/accounts/administration/general.md
  2343 spec/product/accounts/administration/scheduled-tasks.md
  5092 spec/product/accounts/administration/ai-and-first-time-setup.md
 15233 spec/product/accounts/administration/backups-and-maintenance.md
 16316 spec/product/accounts/administration/managing-users-and-households.md
 14248 spec/product/accounts/users/sign-in-and-sessions.md
  3493 spec/product/accounts/users/general.md
  5672 spec/product/accounts/users/external-sign-in.md
  5557 spec/product/accounts/users/passwords-and-api-tokens.md
  8139 spec/product/accounts/users/registration.md
  9698 spec/product/accounts/users/accounts-and-profiles.md
  1127 spec/product/accounts/general.md
  1720 spec/product/cooking/recipes/cookbooks-organizers/general.md
 10279 spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
 14293 spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 15158 spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  3267 spec/product/cooking/recipes/general.md
 10521 spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
  7147 spec/product/cooking/recipes/importing/general.md
 12955 spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6308 spec/product/cooking/recipes/importing/ingredient-parsing.md
 11109 spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 12245 spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5521 spec/product/cooking/recipes/comments-ratings-sharing/comments.md
  7628 spec/product/cooking/recipes/comments-ratings-sharing/general.md
  6985 spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  8812 spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
  7439 spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4144 spec/product/cooking/recipes/recipe-basics/general.md
 10822 spec/product/cooking/recipes/recipe-basics/recipe-page.md
 12434 spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7308 spec/product/cooking/recipes/recipe-basics/pictures-
... [21869 more characters]
````
</details>

**3. Bash** 
````
ls spec/product/*/ mealie mealie/db/models mealie/db/models/recipe mealie/repos mealie/services mealie/services/recipe mealie/services/scheduler mealie/services/scheduler/tasks mealie/routes mealie/routes/recipe mealie/routes/groups; ls spec/glossary.md
````
<details><summary>result (error), 2521 chars</summary>

````
Exit code 2
mealie:
__init__.py
alembic
app.py
assets
core
db
lang
main.py
middleware
pkgs
repos
routes
schema
scripts
services

mealie/db/models:
__init__.py
_all_models.py
_filterable_column.py
_model_base.py
_model_utils
group
household
recipe
server
users

mealie/db/models/recipe:
__init__.py
api_extras.py
assets.py
category.py
comment.py
ingredient.py
instruction.py
labels.py
note.py
nutrition.py
recipe.py
recipe_timeline.py
settings.py
shared.py
tag.py
tool.py

mealie/repos:
__init__.py
_recipe_suggestions.py
_utils.py
all_repositories.py
public_visibility.py
repository_ai_provider.py
repository_cookbooks.py
repository_factory.py
repository_foods.py
repository_generic.py
repository_group.py
repository_household.py
repository_meal_plan_rules.py
repository_meals.py
repository_recipes.py
repository_shopping_list.py
repository_units.py
repository_users.py
seed

mealie/routes:
__init__.py
_base
admin
app
auth
comments
explore
groups
handlers.py
households
media
organizers
parser
recipe
shared
spa
unit_and_foods
users
utility_routes.py
validators

mealie/routes/groups:
__init__.py
controller_group_ai_providers.py
controller_group_households.py
controller_group_reports.py
controller_group_self_service.py
controller_labels.py
controller_migrations.py
controller_seeder.py

mealie/routes/recipe:
__init__.py
_base.py
bulk_actions.py
comments.py
exports.py
recipe_crud_routes.py
shared_routes.py
timeline_events.py

mealie/services:
__init__.py
_base_service
analytics
backups_v2
email
event_bus_service
exporter
group_services
household_services
matching.py
migrations
openai
parser_services
query_filter
recipe
scheduler
scraper
seeder
urls
user_services

mealie/services/recipe:
__init__.py
ai_recipe_service.py
document_text_extraction.py
import_workflow
mealie_export.py
organizer_resolver.py
recipe_bulk_service.py
recipe_data_service.py
recipe_pdf_service.py
recipe_service.py
template_service.py

mealie/services/scheduler:
__init__.py
runner.py
scheduled_func.py
scheduler_registry.py
scheduler_service.py
tasks

mealie/services/scheduler/tasks:
__init__.py
create_timeline_events.py
delete_old_checked_shopping_list_items.py
post_webhooks.py
purge_expired_share_tokens.py
purge_group_exports.py
purge_password_reset.py
purge_registration.py
reset_locked_users.py

spec/product/accounts/:
administration
general.md
users

spec/product/cooking/:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists
ls: cannot access 'spec/glossary.md': No s
... [21 more characters]
````
</details>

**4. Bash** 
````
cat spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md spec/product/cooking/recipes/general.md spec/product/cooking/general.md
````
<details><summary>result, 28847 chars</summary>

````
# Writing and deleting recipes

## Rules

### A copy starts without a history

Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
A new variant otherwise looked as if the family had already cooked it.

Verified by: integration test

### Writing recipes

Creating, changing, duplicating and deleting recipes, one at a time or in bulk.

Verified by: integration test

#### PUT replaces the whole recipe, PATCH changes only what is sent

PUT on a recipe replaces it as a whole and needs its name; PATCH changes only the fields in the body.
Under both, a body without owner or household keeps the stored ones, and no body moves a recipe to another id or group.
PUT keeps the image when the body does not mention it.

Why: Two write verbs need distinct meanings.
The image belongs to the image endpoints, so a client that sends back a recipe without it must not clear it.

Verified by: integration test

#### Creating a recipe by name

Creating a recipe with a name answers 201 with its slug.
It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences.
A recipe-created entry appears on its timeline and a notification event is sent.
A name from which no slug can be made is refused with 400.

Verified by: integration test

#### The slug follows the name and is numbered when taken

The slug is made from the name, at most 250 characters.
A new recipe whose slug is taken in the group, by whichever household, gets the next free number appended to name and slug.
Renaming a recipe gives it the slug of the new name; an update that keeps the name keeps the stored slug.

Verified by: integration test

#### Creating a recipe from a web page or pasted HTML or JSON

A recipe is read from a URL, or from pasted HTML or schema.org JSON, and saved; the answer is its slug, or a stream that reports progress and ends with the slug or an error.
When nothing can be read the request fails with 400.
Tags and categories of the source are taken only when asked for.

Verified by: integration test

#### Importing a recipe exported from Mealie

A Mealie export, as a zip or pasted JSON, becomes a new recipe of the importer and their household with its structure kept.
Whether it is public follows the importing household.
Organizers, foods, units and tools are matched in the importing group or created there, a sub-recipe link is kept only with
... [26347 more characters]
````
</details>

**5. Bash** 
````
cat mealie/routes/recipe/recipe_crud_routes.py | sed -n '1,140p'; grep -n "def \|delete\|class " mealie/routes/recipe/recipe_crud_routes.py | sed -n '1,200p'; cat mealie/routes/recipe/bulk_actions.py
````
<details><summary>result, 12181 chars</summary>

````
import asyncio
from collections import defaultdict
from collections.abc import AsyncIterable, Awaitable, Callable
from pathlib import PurePosixPath
from shutil import copyfileobj
from typing import Annotated, Any, BinaryIO
from urllib.parse import unquote, urlparse
from uuid import UUID, uuid4

import orjson
import sqlalchemy
import sqlalchemy.exc
from fastapi import (
    BackgroundTasks,
    Depends,
    File,
    Form,
    HTTPException,
    Path,
    Query,
    Request,
    status,
)
from fastapi.datastructures import UploadFile
from fastapi.sse import EventSourceResponse, ServerSentEvent
from PIL import UnidentifiedImageError
from pydantic import UUID4
from slugify import slugify

from mealie.core import exceptions
from mealie.core.dependencies import (
    get_temporary_zip_path,
)
from mealie.pkgs import cache, img, safehttp
from mealie.pkgs.archive import ArchiveTooLargeError
from mealie.repos.all_repositories import get_repositories
from mealie.routes._base import controller
from mealie.routes._base.permissions import forbidden, not_found
from mealie.routes._base.routers import MealieCrudRoute, UserAPIRouter
from mealie.schema.cookbook.cookbook import CookBookOut
from mealie.schema.make_dependable import make_dependable
from mealie.schema.recipe import RecipeOut, ScrapeRecipe, ScrapeRecipeData
from mealie.schema.recipe.recipe import RecipeCreate, RecipeDraft, RecipeLastMade, RecipeSummary, RecipeUrlBulkCreate
from mealie.schema.recipe.recipe_asset import RecipeAsset
from mealie.schema.recipe.recipe_organizers import CategoryDraft, TagDraft, ToolDraft
from mealie.schema.recipe.recipe_scraper import ScrapeRecipeAI, ScrapeRecipeTest
from mealie.schema.recipe.recipe_suggestion import RecipeSuggestionQuery, RecipeSuggestionResponse
from mealie.schema.recipe.request_helpers import (
    RecipeDuplicate,
    UpdateImageResponse,
)
from mealie.schema.response import PaginationBase, PaginationQuery
from mealie.schema.response.pagination import RecipeSearchQuery
from mealie.schema.response.responses import (
    ErrorResponse,
    SSEDataEventDone,
    SSEDataEventMessage,
    SSEDataEventStatus,
    SuccessResponse,
)
from mealie.services import urls
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventRecipeBulkData,
    EventRecipeBulkReportData,
    EventRecipeData,
    EventTypes,
)
from mealie.services.openai import OpenAINotEnabledException
from mealie.services.recipe.ai_recipe_service import AIProviderNotEnabledEr
... [9681 more characters]
````
</details>

**6. Bash** 
````
cat mealie/services/recipe/recipe_service.py | sed -n '1,200p'; grep -n "def \|delete" mealie/services/recipe/recipe_service.py; cat mealie/services/recipe/recipe_bulk_service.py
````
<details><summary>result, 16482 chars</summary>

````
from __future__ import annotations

import json
import shutil
from datetime import UTC, datetime
from pathlib import Path
from shutil import copytree, rmtree
from textwrap import dedent
from typing import Any
from uuid import UUID, uuid4
from zipfile import ZipFile

import sqlalchemy as sa
from fastapi import UploadFile

from mealie.core import exceptions
from mealie.lang.providers import Translator
from mealie.pkgs import cache
from mealie.pkgs.archive import ArchiveBudget
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.repos.repository_generic import RepositoryGeneric
from mealie.schema import mapper
from mealie.schema.household.household import HouseholdOut, HouseholdRecipeUpdate
from mealie.schema.recipe.recipe import RecipeCreate, RecipeDraft, RecipeOut, create_recipe_slug
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodCreate,
    IngredientFoodSave,
    IngredientUnitCreate,
    IngredientUnitSave,
    RecipeIngredient,
)
from mealie.schema.recipe.recipe_organizers import ToolSave
from mealie.schema.recipe.recipe_settings import RecipeSettings
from mealie.schema.recipe.recipe_step import RecipeStep
from mealie.schema.recipe.recipe_timeline_events import RecipeTimelineEventCreate, TimelineEventType
from mealie.schema.recipe.request_helpers import RecipeDuplicate
from mealie.schema.user.user import PrivateUser, UserRatingSave
from mealie.services._base_service import BaseService
from mealie.services.household_services.household_service import HouseholdService
from mealie.services.parser_services._base import DataMatcher
from mealie.services.recipe.mealie_export import InvalidMealieExportError
from mealie.services.recipe.recipe_data_service import RecipeDataService

from .template_service import TemplateService

MAX_RECIPE_ZIP_SIZE = 100 * 1024**2
"""Upper bound, in bytes, on what a single-recipe zip may unpack to; one recipe and its image"""

MAX_RECIPE_ZIP_ENTRIES = 100

RECIPE_CREATED_EVENT_SUBJECT = "recipe.recipe-created"


class RecipeServiceBase(BaseService):
    def __init__(self, repos: AllRepositories, user: PrivateUser, household: HouseholdOut, translator: Translator):
        self.repos = repos
        self.user = user
        self.household = household

        if repos.group_id != user.group_id != household.group_id:
            raise Exception("group ids do not match")
        if repos.household_id != user.household_id != household.i
... [13982 more characters]
````
</details>

**7. Bash** 
````
cat mealie/db/models/recipe/recipe.py mealie/db/models/_model_base.py; cat mealie/repos/repository_recipes.py
````
<details><summary>result, 2139 chars</summary>

````
<persisted-output>
Output too large (37.3KB). Full output saved to: /root/.claude/projects/-work-mealie/29857ef1-2ba6-4ef8-a414-49f30403eaa4/tool-results/btne2kvu4.txt

Preview (first 2KB):
from datetime import UTC, date, datetime
from typing import TYPE_CHECKING

import sqlalchemy as sa
import sqlalchemy.orm as orm
from sqlalchemy import event
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.ext.orderinglist import ordering_list
from sqlalchemy.orm import Mapped, mapped_column, validates
from sqlalchemy.orm.attributes import get_history
from sqlalchemy.orm.session import object_session

from mealie.db.models._model_utils.auto_init import AutoInitOptions, auto_init
from mealie.db.models._model_utils.datetime import NaiveDateTime, get_utc_today
from mealie.db.models._model_utils.guid import GUID
from mealie.db.models.recipe.ingredient import RecipeIngredientModel

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from ..household.household_to_recipe import HouseholdToRecipe
from ..users.user_to_recipe import UserToRecipe
from .api_extras import ApiExtras, api_extras
from .assets import RecipeAsset
from .category import recipes_to_categories
from .comment import RecipeComment
from .instruction import RecipeInstruction
from .note import Note
from .nutrition import Nutrition
from .recipe_timeline import RecipeTimelineEvent
from .settings import RecipeSettings
from .shared import RecipeShareTokenModel
from .tag import recipes_to_tags
from .tool import recipes_to_tools

if TYPE_CHECKING:
    from ..group import Group, GroupMealPlan
    from ..household import Household, ShoppingListItemRecipeReference, ShoppingListRecipeReference
    from ..users import User
    from . import Category, Tag, Tool


class RecipeModel(SqlAlchemyBase, BaseMixins):
    __tablename__ = "recipes"
    __table_args__: tuple[sa.UniqueConstraint | sa.Index, ...] = (
        sa.UniqueConstraint("slug", "group_id", name="recipe_slug_group_id_key"),
        # The recipe list's default sort. Without it the database reads and sorts the whole group to
...
</persisted-output>
````
</details>

**8. Bash** 
````
grep -rnE "RecipeModel\b|recipes\.c\.|\"recipes\.|'recipes\.|ForeignKey\(\"recipes|FROM recipes|join recipes|repos\.recipes\b|\.recipes\.(get|page|multi|by_slug|count|all|delete)" mealie --include=*.py | grep -v "alembic/" 
````
<details><summary>result, 20698 chars</summary>

````
mealie/schema/user/user.py:11:from mealie.db.models.recipe.recipe import RecipeModel
mealie/schema/user/user.py:106:            joinedload(UserToRecipe.recipe).joinedload(RecipeModel.user).load_only(User.household_id, User.group_id)
mealie/schema/recipe/recipe.py:28:    RecipeModel,
mealie/schema/recipe/recipe.py:295:            selectinload(RecipeModel.recipe_category),
mealie/schema/recipe/recipe.py:296:            selectinload(RecipeModel.tags),
mealie/schema/recipe/recipe.py:297:            selectinload(RecipeModel.tools).options(*ToolOut.loader_options()),
mealie/schema/recipe/recipe.py:298:            joinedload(RecipeModel.user).load_only(User.household_id),
mealie/schema/recipe/recipe.py:376:            selectinload(RecipeModel.assets),
mealie/schema/recipe/recipe.py:377:            selectinload(RecipeModel.comments).joinedload(RecipeComment.user),
mealie/schema/recipe/recipe.py:378:            selectinload(RecipeModel.extras),
mealie/schema/recipe/recipe.py:379:            joinedload(RecipeModel.recipe_category),
mealie/schema/recipe/recipe.py:380:            selectinload(RecipeModel.tags),
mealie/schema/recipe/recipe.py:381:            selectinload(RecipeModel.tools).options(*ToolOut.loader_options()),
mealie/schema/recipe/recipe.py:382:            joinedload(RecipeModel.user).load_only(User.household_id),
mealie/schema/recipe/recipe.py:383:            selectinload(RecipeModel.recipe_ingredient)
mealie/schema/recipe/recipe.py:386:            selectinload(RecipeModel.recipe_ingredient)
mealie/schema/recipe/recipe.py:389:            selectinload(RecipeModel.recipe_ingredient)
mealie/schema/recipe/recipe.py:392:            selectinload(RecipeModel.recipe_instructions).joinedload(RecipeInstruction.ingredient_references),
mealie/schema/recipe/recipe.py:393:            selectinload(RecipeModel.recipe_instructions).joinedload(RecipeInstruction.note_references),
mealie/schema/recipe/recipe.py:394:            joinedload(RecipeModel.nutrition),
mealie/schema/recipe/recipe.py:395:            joinedload(RecipeModel.settings),
mealie/schema/recipe/recipe.py:397:            selectinload(RecipeModel.notes),
mealie/schema/recipe/recipe.py:437:                select(RecipeModel.id).filter(RecipeModel.name_normalized.op("%>")(search)),
mealie/schema/recipe/recipe.py:438:                select(RecipeModel.id).filter(RecipeModel.description_normalized.op("%>")(search)),
mealie/schema/recipe/recipe.py:439:                select(RecipeModel.id).filter(RecipeModel.id.i
... [18198 more characters]
````
</details>

**9. Bash** 
````
sed -n 36,300p mealie/db/models/recipe/recipe.py; cat mealie/repos/repository_recipes.py | sed -n 35,215p
````
<details><summary>result, 18404 chars</summary>

````
    from ..household import Household, ShoppingListItemRecipeReference, ShoppingListRecipeReference
    from ..users import User
    from . import Category, Tag, Tool


class RecipeModel(SqlAlchemyBase, BaseMixins):
    __tablename__ = "recipes"
    __table_args__: tuple[sa.UniqueConstraint | sa.Index, ...] = (
        sa.UniqueConstraint("slug", "group_id", name="recipe_slug_group_id_key"),
        # The recipe list's default sort. Without it the database reads and sorts the whole group to
        # return one page, and recipes arriving in created_at order is the worst case for that sort.
        sa.Index("ix_recipes_group_id_created_at", "group_id", "created_at"),
    )

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    slug: FilterableColumn[str | None] = mapped_column(sa.String, index=True)

    # ID Relationships
    group_id: FilterableColumn[GUID] = mapped_column(GUID, sa.ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="recipes", foreign_keys=[group_id])

    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")
    household: AssociationProxy[Household] = association_proxy("user", "household")

    user_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("users.id", use_alter=True), index=True)
    user: Mapped[User] = orm.relationship("User", uselist=False, foreign_keys=[user_id])

    rating: FilterableColumn[float | None] = mapped_column(sa.Float, index=True, nullable=True)
    rated_by: Mapped[list[User]] = orm.relationship(
        "User",
        secondary=UserToRecipe.__tablename__,
        back_populates="rated_recipes",
        overlaps="recipe,favorited_by,favorited_recipes",
    )
    favorited_by: Mapped[list[User]] = orm.relationship(
        "User",
        secondary=UserToRecipe.__tablename__,
        primaryjoin="and_(RecipeModel.id==UserToRecipe.recipe_id, UserToRecipe.is_favorite==True)",
        viewonly=True,
        overlaps="recipe,rated_by,rated_recipes",
    )

    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
        "GroupMealPlan", back_populates="recipe", cascade="all, delete-orphan"
    )

    # General Recipe Properties
    name: FilterableColumn[str] = mapped_column(sa.String, nullable=False)
    description: FilterableColumn[str | None] = mapped_column(sa.String)

    image: FilterableColumn[str | None] = mapped_column(sa.String)

    # T
... [15904 more characters]
````
</details>

**10. Bash** 
````
cat mealie/repos/repository_users.py; cat mealie/db/models/recipe/ingredient.py | sed -n 495,680p; cat mealie/db/models/recipe/instruction.py mealie/db/models/recipe/assets.py
````
<details><summary>result, 16814 chars</summary>

````
import random
import shutil

from pydantic import UUID4
from sqlalchemy import select, update

from mealie.assets import users as users_assets
from mealie.core.config import get_app_settings
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.schema.user.user import PrivateUser, UserRatingOut

from ..db.models.users import User
from .repository_generic import GroupRepositoryGeneric

settings = get_app_settings()


class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
    def update_password(self, id, password: str):
        entry = self._query_one(match_value=id)
        if settings.IS_DEMO:
            user_to_update = self.schema.model_validate(entry)
            if user_to_update.is_default_user:
                # do not update the default user in demo mode
                return user_to_update

        entry.update_password(password)
        self.session.commit()

        return self.schema.model_validate(entry)

    def create(self, user: PrivateUser | dict):  # type: ignore
        new_user = super().create(user)

        # Select Random Image
        all_images = [
            users_assets.img_random_1,
            users_assets.img_random_2,
            users_assets.img_random_3,
        ]
        random_image = random.choice(all_images)
        shutil.copyfile(random_image, new_user.directory() / "profile.webp")

        return new_user

    def update(self, match_value: str | int | UUID4, new_data: dict | PrivateUser) -> PrivateUser:  # type: ignore[override]
        if settings.IS_DEMO:
            user_to_update = self.get_one(match_value)
            if user_to_update and user_to_update.is_default_user:
                # do not update the default user in demo mode
                return user_to_update

        return super().update(match_value, new_data)

    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
        if settings.IS_DEMO:
            user_to_delete = self.get_one(value, match_key)
            if user_to_delete and user_to_delete.is_default_user:
                # do not update the default user in demo mode
                return user_to_delete

        self._reassign_recipes(self._query_one(value, match_key))
        entry = super().delete(value, match_key)
        # Delete the user's directory
        shutil.rmtree(PrivateUser.get_directory(value))
        return entry

    def _reassign_recipes(self, user: 
... [14314 more characters]
````
</details>

**11. Bash** 
````
cat mealie/schema/recipe/recipe.py | sed -n 150,400p; cat mealie/schema/recipe/recipe_ingredient.py | sed -n 180,420p
````
<details><summary>result, 17109 chars</summary>

````
        has_perform_time = any(
            data.get(key) for key in ("performTime", "perform_time", "performTimeSeconds", "perform_time_seconds")
        )
        if cook_time and not has_perform_time:
            data = {**data, "performTime": cook_time}
        return data

    @field_validator("id", "user_id", "household_id", "group_id", mode="before")
    def drop_legacy_int_ids(cls, value: Any):
        return _drop_legacy_int_id(value)

    @field_validator("recipe_servings", "recipe_yield_quantity", mode="before")
    def clean_numbers(val: Any):
        return val or 0

    @field_validator("recipe_yield", "total_time", "prep_time", "perform_time", mode="before")
    def clean_strings(val: Any):
        if val is None:
            return val
        if isinstance(val, Number):
            return str(val)

        return val

    @field_validator("slug", mode="before")
    def validate_slug(cls, slug: str, info: ValidationInfo):
        if slug or not info.data.get("name"):
            return slug or ""

        return create_recipe_slug(info.data["name"])

    @field_validator("recipe_instructions", "assets", "notes", "comments", mode="before")
    def null_list_as_empty(value: Any):
        return [] if value is None else value

    @field_validator("recipe_ingredient", mode="before")
    def validate_ingredients(recipe_ingredient):
        if recipe_ingredient is None:
            return []
        if not isinstance(recipe_ingredient, list):
            return recipe_ingredient

        if recipe_ingredient and all(isinstance(elem, str) for elem in recipe_ingredient):
            return [RecipeIngredient(note=x) for x in recipe_ingredient]

        return recipe_ingredient

    @field_validator("tags", mode="before")
    def validate_tags(cats: Any):
        if cats is None:
            return []
        if isinstance(cats, list) and cats and isinstance(cats[0], str):
            return [TagDraft(id=uuid4(), name=c, slug=slugify(c)) for c in cats]
        return cats

    @field_validator("recipe_category", mode="before")
    def validate_categories(cats: Any):
        if cats is None:
            return []
        if isinstance(cats, list) and cats and isinstance(cats[0], str):
            return [CategoryDraft(id=uuid4(), name=c, slug=slugify(c)) for c in cats]
        return cats

    @field_validator("tools", mode="before")
    def validate_tools(tools: Any):
        if tools is None:
            return []
        if isinstance(tools, list)
... [14609 more characters]
````
</details>

**12. Bash** 
````
cat mealie/services/backups_v2/backup_v2.py mealie/services/backups_v2/alchemy_exporter.py; cat mealie/routes/admin/admin_maintenance.py; cat mealie/services/scheduler/tasks/purge_group_exports.py mealie/services/scheduler/tasks/__init__.py; grep -n "purge\|register" -A0 mealie/app.py
````
<details><summary>result, 24818 chars</summary>

````
import datetime
import json
import re
import shutil
from pathlib import Path
from zipfile import ZipFile

from mealie.core.config import get_app_settings
from mealie.core.settings.static import APP_VERSION
from mealie.services._base_service import BaseService
from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter
from mealie.services.backups_v2.backup_file import BackupFile


class BackupSchemaMismatch(Exception): ...


class BackupV2(BaseService):
    EXCLUDE_DIRS = {"backups", ".temp"}
    EXCLUDE_FILES = {"mealie.db"}
    EXCLUDE_FILES_REGEX = {re.compile(r"^mealie\.log(?:\.\d+)?$")}
    EXCLUDE_EXTENTIONS = {".zip"}

    RESTORE_FILES = {".secret"}

    def __init__(self, db_url: str | None = None) -> None:
        super().__init__()

        # type - one of these has to be a string
        self.db_url: str = db_url or self.settings.DB_URL  # type: ignore

        self.db_exporter = AlchemyExporter(self.db_url)

    def _sqlite(self) -> None:
        db_file = self.settings.DB_URL.removeprefix("sqlite:///")  # type: ignore

        # Create a backup of the SQLite database
        timestamp = datetime.datetime.now(datetime.UTC).strftime("%Y.%m.%d")
        shutil.copy(db_file, self.directories.DATA_DIR.joinpath(f"mealie_{timestamp}.bak.db"))

    def _postgres(self) -> None:
        pass

    def backup(self) -> Path:
        # sourcery skip: merge-nested-ifs, reintroduce-else, remove-redundant-continue
        timestamp = datetime.datetime.now(datetime.UTC).strftime("%Y.%m.%d.%H.%M.%S")
        short_hash = self.settings.GIT_COMMIT_HASH[:7]

        if APP_VERSION == "develop":
            backup_name = f"mealie_dev-{short_hash}_{timestamp}.zip"
        elif APP_VERSION == "nightly":
            backup_name = f"mealie_nightly-{short_hash}_{timestamp}.zip"
        else:
            backup_name = f"mealie_{APP_VERSION}_{timestamp}.zip"

        backup_file = self.directories.BACKUP_DIR / backup_name

        database_json = self.db_exporter.dump()

        with ZipFile(backup_file, "w") as zip_file:
            zip_file.writestr("database.json", json.dumps(database_json))

            for data_file in self.directories.DATA_DIR.glob("**/*"):
                if data_file.name in self.EXCLUDE_FILES:
                    continue

                if any(pattern.search(data_file.name) for pattern in self.EXCLUDE_FILES_REGEX):
                    continue

                if data_file.is_file() and data_file.suffix not in self.EXCLUDE_EXTENTION
... [22318 more characters]
````
</details>

**13. Bash** 
````
sed -n 560,600p mealie/services/recipe/recipe_service.py; sed -n 820,852p mealie/services/recipe/recipe_service.py; sed -n 830,860p mealie/routes/recipe/recipe_crud_routes.py; cat mealie/routes/recipe/_base.py; cat mealie/routes/groups/controller_group_reports.py mealie/routes/groups/__init__.py; cat mealie/db/migration_types* 2>/dev/null | head; ls mealie/alembic/versions | tail -3; grep -rn "def directory\|def asset_dir\|def image_dir\|def directory_from_id" -A6 mealie/schema/recipe/recipe.py; ls tests/integration_tests tests/integration_tests/user_recipe_tests tests/unit_tests; grep -rn "recipes/bulk-actions/delete\|delete_recipe\|recipes_slug(" tests --include=*.py -l | head -30
````
<details><summary>result, 14742 chars</summary>

````
        # need to update them to references to the assets we copy below
        def replace_recipe_step(step: RecipeStep) -> RecipeStep:
            new_id = uuid4()
            new_text = step.text.replace(str(old_recipe.id), str(draft.id))
            new_step = step.model_copy(update={"id": new_id, "text": new_text})
            return new_step

        # Copy ingredients to make them independent of the original
        def copy_recipe_ingredient(ingredient: RecipeIngredient):
            new_reference_id = uuid4()
            new_ingredient = ingredient.model_copy(update={"reference_id": new_reference_id})
            return new_ingredient

        new_name = dup_data.name if dup_data.name else old_recipe.name
        draft.id = uuid4()
        draft.slug = create_recipe_slug(new_name)
        draft.image = cache.cache_key.new_key() if old_recipe.image else None
        draft.recipe_instructions = list(map(replace_recipe_step, old_recipe.recipe_instructions))
        draft.recipe_ingredient = list(map(copy_recipe_ingredient, old_recipe.recipe_ingredient))

        new_recipe = self.repos.recipes.create(
            self._recipe_creation_factory(new_name, additional_attrs=draft.model_dump())
        )

        # Copy all assets (including images) to the new recipe directory
        # This assures that replaced links in recipe steps continue to work when the old recipe is deleted
        try:
            new_service = RecipeDataService(new_recipe.id)
            old_service = RecipeDataService(old_recipe.id)
            copytree(
                old_service.dir_data,
                new_service.dir_data,
                dirs_exist_ok=True,
            )
        except Exception as e:
            self.logger.error(f"Failed to copy assets from {old_recipe.slug} to {new_recipe.slug}: {e}")

        return new_recipe

    def has_recursive_recipe_link(self, recipe: RecipeOut | RecipeDraft, path: set[str] | None = None):
        """Recursively checks if a recipe links to itself through its ingredients."""
        # we bypass the pre update check since any user can update a recipe's last made date, even if it's locked,
        # or if the user belongs to a different household

        household_service = HouseholdService(self.user.group_id, self.user.household_id, self.repos)
        household_service.set_household_recipe(slug_or_id, HouseholdRecipeUpdate(last_made=timestamp))

        return self.get_one(slug_or_id)

    def delete_one(self, slug_or_id: str |
... [12242 more characters]
````
</details>

**14. Bash** 
````
cat mealie/db/models/_model_base.py mealie/db/models/_model_utils/datetime.py; cat mealie/db/models/recipe/{settings,nutrition,note,api_extras}.py; sed -n 436,485p mealie/services/recipe/recipe_service.py; grep -rn "def merge" -A45 mealie/repos/repository_foods.py; grep -rn "def merge\b\|def merge(" mealie; grep -rn "Idempotency" mealie | head; grep -rn "recipes/bulk-actions\|groups/reports" tests/integration_tests/test_route_permissions.py | head; cat mealie/core/settings/directories.py; sed -n 120,175p mealie/app.py
````
<details><summary>result, 17016 chars</summary>

````
import string
from datetime import datetime

from sqlalchemy import Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, declared_attr, mapped_column, synonym
from text_unidecode import unidecode

from ._filterable_column import FilterableColumn
from ._model_utils.datetime import NaiveDateTime, get_utc_now

# Punctuation characters replaced with spaces during text normalization.
# Mirrors SearchFilter in query_search.py: string.punctuation minus apostrophe and
# double-quote, which are reserved for quoted literal searches.
NORMALIZE_PUNCTUATION = string.punctuation.replace("'", "").replace('"', "")
_NORMALIZE_PUNCTUATION_TABLE = str.maketrans(NORMALIZE_PUNCTUATION, " " * len(NORMALIZE_PUNCTUATION))


class SqlAlchemyBase(DeclarativeBase):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    created_at: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime, default=get_utc_now, index=True)
    update_at: FilterableColumn[datetime | None] = mapped_column(
        NaiveDateTime, default=get_utc_now, onupdate=get_utc_now
    )

    @declared_attr
    def updated_at(cls) -> Mapped[datetime | None]:
        return synonym("update_at")

    @classmethod
    def normalize(cls, val: str) -> str:
        # We cap the length to 255 to prevent indexes from being too long; see:
        # https://www.postgresql.org/docs/current/btree.html
        return unidecode(val).translate(_NORMALIZE_PUNCTUATION_TABLE).lower().strip()[:255]


class BaseMixins:
    """
    `self.update` method which directly passing arguments to the `__init__`
    """

    def update(self, *args, **kwargs):
        self.__init__(*args, **kwargs)

        # sqlalchemy doesn't like this method to remove all instances of a 1:many relationship,
        # so we explicitly check for that here
        for k, v in kwargs.items():
            if hasattr(self, k) and v == []:
                setattr(self, k, v)
from datetime import UTC, datetime

from sqlalchemy.types import DateTime, TypeDecorator


def get_utc_now():
    """
    Returns the current time in UTC.
    """
    return datetime.now(UTC)


def get_utc_today():
    """
    Returns the current date in UTC.
    """
    return datetime.now(UTC).date()


class NaiveDateTime(TypeDecorator):
    """
    Mealie uses naive date times since the app handles timezones explicitly.
    All timezones are generated, stored, and retrieved as UTC.

    This class strips the timezone from a datetime object when storing it so the databa
... [14516 more characters]
````
</details>

**15. Bash** 
````
cat tests/integration_tests/test_route_permissions.py | sed -n 1,80p; cat mealie/schema/_mealie/mealie_model.py | sed -n 1,90p; ls dev/code-generation; cat dev/code-generation/main.py; ls mealie/schema mealie/schema/recipe; grep -n "recipe\." mealie/lang/messages/en-US.json | head; grep -n -A8 '"recipe": {' mealie/lang/messages/en-US.json; cat mealie/alembic/versions/2026-11-25*; sed -n 1,80p mealie/db/models/group/group.py | tail -30
````
<details><summary>result, 13772 chars</summary>

````
import re
from uuid import uuid4

import pytest
from fastapi import HTTPException
from fastapi.routing import APIRoute, iter_route_contexts
from fastapi.testclient import TestClient

from mealie.app import app
from mealie.lang.providers import get_locale_provider
from mealie.routes._base.permissions import Perm, RequirePermission
from mealie.schema.user.user import PrivateUser
from tests.utils.fixture_schemas import TestUser

# Every route that declares a permission, grouped by permission. A change here changes who can call a
# route, so it should be deliberate and visible in review.
EXPECTED_ROUTE_PERMISSIONS: dict[Perm, set[str]] = {
    Perm.GROUP_ORGANIZE: {
        "POST    /api/foods",
        "PUT     /api/foods/merge",
        "PUT     /api/foods/{item_id}",
        "DELETE  /api/foods/{item_id}",
        "POST    /api/groups/labels",
        "POST    /api/groups/labels/merge",
        "PUT     /api/groups/labels/{item_id}",
        "DELETE  /api/groups/labels/{item_id}",
        "POST    /api/groups/seeders/foods",
        "POST    /api/groups/seeders/units",
        "POST    /api/households/recipe-actions",
        "PUT     /api/households/recipe-actions/{item_id}",
        "DELETE  /api/households/recipe-actions/{item_id}",
        "POST    /api/organizers/categories",
        "POST    /api/organizers/categories/merge",
        "PUT     /api/organizers/categories/{item_id}",
        "DELETE  /api/organizers/categories/{item_id}",
        "POST    /api/organizers/tags",
        "POST    /api/organizers/tags/merge",
        "PUT     /api/organizers/tags/{item_id}",
        "DELETE  /api/organizers/tags/{item_id}",
        "POST    /api/organizers/tools",
        "POST    /api/organizers/tools/merge",
        "PUT     /api/organizers/tools/{item_id}",
        "DELETE  /api/organizers/tools/{item_id}",
        "POST    /api/units",
        "PUT     /api/units/merge",
        "PUT     /api/units/{item_id}",
        "DELETE  /api/units/{item_id}",
    },
    Perm.GROUP_MANAGE: {
        "POST    /api/groups/ai-providers/providers",
        "POST    /api/groups/ai-providers/providers/test",
        "GET     /api/groups/ai-providers/providers/{provider_id}",
        "PUT     /api/groups/ai-providers/providers/{provider_id}",
        "DELETE  /api/groups/ai-providers/providers/{provider_id}",
        "POST    /api/groups/ai-providers/providers/{provider_id}/test",
        "GET     /api/groups/ai-providers/prompts",
        "PUT     /api/groups/ai-provide
... [11272 more characters]
````
</details>

**16. Bash** 
````
cat mealie/db/models/_model_utils/guid.py mealie/db/models/recipe/__init__.py mealie/db/models/_all_models.py; sed -n 95,240p mealie/repos/repository_factory.py; cat mealie/repos/repository_units.py | sed -n 115,160p; sed -n 200,250p mealie/services/recipe/recipe_service.py; cat mealie/routes/_base/permissions.py; cat tests/integration_tests/user_recipe_tests/test_recipe_cross_household.py | sed -n 1,50p; ls tests/utils tests/fixtures
````
<details><summary>result, 16654 chars</summary>

````
import uuid
from typing import Any

from sqlalchemy import Dialect
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.types import CHAR, TypeDecorator


class GUID(TypeDecorator):
    """Platform-independent GUID type.
    Uses PostgreSQL's UUID type, otherwise uses
    CHAR(32), storing as stringified hex values.
    """

    impl = CHAR
    cache_ok = True

    @staticmethod
    def generate():
        return uuid.uuid4()

    @staticmethod
    def convert_value_to_guid(value: Any, dialect: Dialect) -> str | None:
        if value is None:
            return value
        elif dialect.name == "postgresql":
            return str(value)
        else:
            if not isinstance(value, uuid.UUID):
                return f"{uuid.UUID(value).int:032x}"
            else:
                # hexstring
                return f"{value.int:032x}"

    def load_dialect_impl(self, dialect):
        if dialect.name == "postgresql":
            return dialect.type_descriptor(UUID())
        else:
            return dialect.type_descriptor(CHAR(32))

    def process_bind_param(self, value, dialect):
        return self.convert_value_to_guid(value, dialect)

    def _uuid_value(self, value):
        if value is None:
            return value
        else:
            if not isinstance(value, uuid.UUID):
                value = uuid.UUID(value)
            return value

    def process_result_value(self, value, dialect):
        return self._uuid_value(value)

    def sort_key_function(self, value):
        return self._uuid_value(value)
from .api_extras import *
from .assets import *
from .category import *
from .comment import *
from .ingredient import *
from .instruction import *
from .note import *
from .nutrition import *
from .recipe import *
from .recipe_timeline import *
from .settings import *
from .shared import *
from .tag import *
from .tool import *
from .group import *
from .recipe import *
from .server import *
from .users import *
        count_sq = (
            select(func.count(recipes_to_categories.c.recipe_id))
            .where(recipes_to_categories.c.category_id == Category.id)
            .correlate(Category)
            .scalar_subquery()
        )
        return q.options(with_expression(Category.recipe_count, count_sq))

    def get_empty(self) -> Sequence[Category]:
        stmt = select(Category).filter(~Category.recipes.any()).filter_by(**self._filter_builder())

        return self.session.execute(stmt).scalars().all()

    d
... [14154 more characters]
````
</details>

**17. Bash** 
````
mkdir -p /work/mealie && cd /work/mealie && cat > /tmp/edit.py <<'EOF'
import pathlib, re
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

pathlib.Path("mealie/db/models/recipe/trash.py").write_text('''from datetime import datetime
from typing import TYPE_CHECKING

import sqlalchemy as sa
import sqlalchemy.orm as orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import SqlAlchemyBase
from .._model_utils.datetime import NaiveDateTime, get_utc_now
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from ..group import Group


class RecipeTrashModel(SqlAlchemyBase):
    """
    A deleted recipe that can still be restored. The recipe itself is no longer in the recipe tables,
    so nothing else can find it; `data` holds copies of its rows.
    """

    __tablename__ = "recipe_trash"

    # The id of the recipe that was deleted
    id: Mapped[GUID] = mapped_column(GUID, primary_key=True)
    group_id: Mapped[GUID] = mapped_column(GUID, sa.ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped["Group"] = orm.relationship("Group", back_populates="recipe_trash")
    # The owner. Not a foreign key: a recipe may be without one
    user_id: Mapped[GUID | None] = mapped_column(GUID, index=True)

    name: Mapped[str] = mapped_column(sa.String, nullable=False)
    slug: Mapped[str] = mapped_column(sa.String, nullable=False)
    deleted_at: Mapped[datetime] = mapped_column(NaiveDateTime, default=get_utc_now, nullable=False, index=True)
    data: Mapped[str] = mapped_column(sa.Text, nullable=False)
''')
sub("mealie/db/models/recipe/__init__.py", "from .tool import *\n", "from .tool import *\nfrom .trash import *\n")
g="mealie/db/models/group/group.py"
sub(g, '''        "RecipeModel", back_populates="group", cascade="all, delete-orphan"
    )
''', '''        "RecipeModel", back_populates="group", cascade="all, delete-orphan"
    )
    recipe_trash: Mapped[list[RecipeTrashModel]] = orm.relationship(
        "RecipeTrashModel", back_populates="group", cascade="all, delete-orphan"
    )
''')
sub(g, "IngredientUnitModel, RecipeModel, Tag, Tool", "IngredientUnitModel, RecipeModel, RecipeTrashModel, Tag, Tool")

pathlib.Path("mealie/alembic/versions/2027-01-01-00.00.00_b7c2e91d4f30_add_recipe_trash.py").write_text('''"""add recipe trash

Revision ID: b7c2e91d4f30
Revises: a136609cde0f
Create Date: 2027-01-01 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

import mealie.db.migration_types

# revision identifiers, used by Alembic.
revision = "b7c2e91d4f30"
down_revision: str | None = "a136609cde0f"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    op.create_table(
        "recipe_trash",
        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
        sa.Column("group_id", mealie.db.migration_types.
... [28913 more characters]
````
<details><summary>result, 2730 chars</summary>

````
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/db/models/recipe/trash.py:27:19: UP037 [*] Remove quotes from type annotation
mealie/repos/repository_factory.py:1:1: I001 [*] Import block is un-sorted or un-formatted
mealie/repos/repository_foods.py:1:1: I001 [*] Import block is un-sorted or un-formatted
mealie/repos/repository_units.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 4 errors.
[*] 4 fixable with `--fix`.
 M mealie/app.py
 M mealie/core/settings/directories.py
 M mealie/db/models/group/group.py
 M mealie/db/models/recipe/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_foods.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_units.py
 M mealie/repos/repository_users.py
 M mealie/routes/groups/__init__.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/recipe/recipe_service.py
 M mealie/services/scheduler/tasks/__init__.py
?? mealie/alembic/versions/2027-01-01-00.00.00_b7c2e91d4f30_add_recipe_trash.py
?? mealie/db/models/recipe/trash.py
?? mealie/repos/repository_recipe_trash.py
?? mealie/routes/groups/controller_group_recipe_trash.py
?? mealie/schema/recipe/recipe_trash.py
?? mealie/services/recipe/recipe_trash_service.py
?? mealie/services/scheduler/tasks/purge_recipe_trash.py
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_recipe_trash.py:200: error: "type" has no attribute "__table__"  [attr-define
... [230 more characters]
````
</details>

**18. Bash** 
````
python3 - <<'EOF'
import pathlib
def sub(p,a,b):
    p=pathlib.Path(p); s=p.read_text(); assert a in s,(p,a); p.write_text(s.replace(a,b,1))
sub("mealie/repos/repository_recipe_trash.py","list[tuple[sa.Table, str, type]]","list[tuple[sa.Table, str, type[SqlAlchemyBase]]]")
sub("mealie/repos/repository_recipe_trash.py","from mealie.db.models._model_utils.datetime","from mealie.db.models._model_base import SqlAlchemyBase\nfrom mealie.db.models._model_utils.datetime")
sub("mealie/repos/repository_factory.py","RepositoryRecipeTrash(self.session, group_id=self.group_id)","RepositoryRecipeTrash(self.session, group_id=self.group_id)  # type: ignore[arg-type]")
EOF
PRODUCTION=false uv run --frozen python dev/code-generation/main.py schema data-paths routes 2>&1 | grep -v UV_ | tail -5; uv run --frozen ruff check --fix mealie tests; uv run --frozen ruff format mealie tests; uv run --frozen mypy mealie 2>&1 | tail -3; git status --short; git diff mealie/schema tests dev | head -80
````
<details><summary>result, 4791 chars</summary>

````
All checks passed!
1 file reformatted
                    INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 4 errors (4 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.27ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 2ms
719 files left unchanged
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
Success: no issues found in 497 source files
 M mealie/app.py
 M mealie/core/settings/directories.py
 M mealie/db/models/group/group.py
 M mealie/db/models/recipe/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_foods.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_units.py
 M mealie/repos/repository_users.py
 M mealie/routes/groups/__init__.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/recipe/recipe_service.py
 M mealie/services/scheduler/tasks/__init__.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2027-01-01-00.00.00_b7c2e91d4f30_add_recipe_trash.py
?? mealie/db/models/recipe/trash.py
?? mealie/repos/repository_recipe_trash.py
?? mealie/routes/groups/controller_group_recipe_trash.py
?? mealie/schema/recipe/recipe_trash.py
?? mealie/services/recipe/recipe_trash_service.py
?? mealie/services/scheduler/
... [2291 more characters]
````
</details>

**19. Bash** 
````
git checkout -q -- mealie/schema/{_mealie,admin,group,household,meal_plan,openai,response,user}/__init__.py && git diff --stat -- mealie/schema tests/utils; git diff mealie/schema/recipe/__init__.py tests/utils | head -90; which json2ts node npx
````
<details><summary>result (error), 2585 chars</summary>

````
Exit code 1
 mealie/schema/recipe/__init__.py   | 100 +++++++++++++++++++------------------
 tests/utils/api_routes/__init__.py |   7 +++
 2 files changed, 58 insertions(+), 49 deletions(-)
diff --git a/mealie/schema/recipe/__init__.py b/mealie/schema/recipe/__init__.py
index 7c62bb0..fa59381 100644
--- a/mealie/schema/recipe/__init__.py
+++ b/mealie/schema/recipe/__init__.py
@@ -107,34 +107,56 @@ from .recipe_timeline_events import (
     TimelineEventType,
 )
 from .recipe_tool import ToolWithRecipes
+from .recipe_trash import RecipeTrashSummary
 from .request_helpers import RecipeDuplicate, UpdateImageResponse
 
 __all__ = [
-    "ToolWithRecipes",
-    "RecipeTimelineEventCreate",
-    "RecipeTimelineEventIn",
-    "RecipeTimelineEventOut",
-    "RecipeTimelineEventPagination",
-    "RecipeTimelineEventUpdate",
-    "TimelineEventImage",
-    "TimelineEventType",
-    "RecipeAsset",
-    "RecipeSettings",
+    "Nutrition",
+    "RecipeCreate",
+    "RecipeDraft",
+    "RecipeLastMade",
+    "RecipeOut",
+    "RecipePagination",
+    "RecipeSummary",
+    "RecipeUrlBulkCreate",
+    "RecipeUrlCreate",
+    "CategoryCreate",
+    "CategoryDraft",
+    "CategoryOut",
+    "CategoryPagination",
+    "CategorySave",
+    "OrganizerDraft",
+    "OrganizerMerge",
+    "OrganizerOut",
+    "TagCreate",
+    "TagDraft",
+    "TagOut",
+    "TagPagination",
+    "TagSave",
+    "ToolCreate",
+    "ToolDraft",
+    "ToolOut",
+    "ToolPagination",
+    "ToolSave",
+    "ScrapeRecipe",
+    "ScrapeRecipeAI",
+    "ScrapeRecipeBase",
+    "ScrapeRecipeData",
+    "ScrapeRecipeTest",
     "RecipeShareTokenCreate",
     "RecipeShareTokenOut",
     "RecipeShareTokenSave",
     "RecipeShareTokenSummary",
-    "RecipeDuplicate",
-    "UpdateImageResponse",
-    "RecipeNote",
     "CategoryWithRecipes",
     "TagWithRecipes",
+    "RecipeTrashSummary",
     "RecipeCommentCreate",
     "RecipeCommentOut",
     "RecipeCommentPagination",
     "RecipeCommentSave",
     "RecipeCommentUpdate",
     "RecipeCommentUser",
+    "RecipeAsset",
     "AssignCategories",
     "AssignSettings",
     "AssignTags",
@@ -142,11 +164,23 @@ __all__ = [
     "ExportBase",
     "ExportRecipes",
     "ExportTypes",
+    "RecipeSettings",
     "IngredientReferences",
     "NoteReference",
     "RecipeStep",
+    "ToolWithRecipes",
     "RecipeImageTypes",
-    "Nutrition",
+    "RecipeTimelineEventCreate",
+    "RecipeTimelineEventIn",
+    "RecipeTimelineEventOut",
+    "RecipeTimelineEventPa
... [85 more characters]
````
</details>

**20. Bash** 
````
git checkout -q -- mealie/schema/recipe/__init__.py && python3 - <<'EOF'
import pathlib
p=pathlib.Path("mealie/schema/recipe/__init__.py"); s=p.read_text()
s=s.replace("from .recipe_tool import ToolWithRecipes\n","from .recipe_tool import ToolWithRecipes\nfrom .recipe_trash import RecipeTrashSummary\n")
s=s.replace("__all__ = [\n",'__all__ = [\n    "RecipeTrashSummary",\n'); p.write_text(s)
EOF
cat tests/fixtures/fixture_users.py | sed -n 1,90p; grep -n "def unique_user\b\|def unique_user_fn_scoped\|def h2_user\|def user_tuple\|def g2_user\|def admin_user" -r tests/fixtures; grep -n "recipe_trash\|def recipes_slug_image\b\|def media_recipes_recipe_id_images_file_name\|def foods_merge\|def recipes_bulk_actions_delete\|def admin_users_item_id\|def recipes_slug_image\|def recipes_slug_assets\|def media_recipes_recipe_id_assets" -A2 tests/utils/api_routes/__init__.py; grep -n "image\b\|data\.\(images\|images_test\)" tests/integration_tests/user_recipe_tests/test_recipe_image_assets.py | head; which pg_ctl postgres; ls /usr/lib/postgresql
````
<details><summary>result, 5621 chars</summary>

````
import json
from collections.abc import Generator
from uuid import UUID

from pytest import fixture
from sqlalchemy.orm import Session
from starlette.testclient import TestClient

from mealie.db.db_setup import session_context
from mealie.db.models.users.users import AuthMethod
from mealie.repos.all_repositories import get_repositories
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_string


def build_unique_user(session: Session, group: str, api_client: TestClient) -> utils.TestUser:
    group = group or random_string(12)

    registration = utils.user_registration_factory()
    response = api_client.post("/api/users/register", json=registration.model_dump(by_alias=True))
    assert response.status_code == 201

    form_data = {"username": registration.username, "password": registration.password}

    token = utils.login(form_data, api_client)

    user_data = api_client.get(api_routes.users_self, headers=token).json()
    assert token is not None

    user_id = user_data.get("id")
    group_id = user_data.get("groupId")
    household_id = user_data.get("householdId")

    if not isinstance(user_id, UUID):
        user_id = UUID(user_id)
    if not isinstance(group_id, UUID):
        group_id = UUID(group_id)
    if not isinstance(household_id, UUID):
        household_id = UUID(household_id)

    return utils.TestUser(
        _group_id=group_id,
        _household_id=household_id,
        user_id=user_id,
        email=user_data.get("email"),
        username=user_data.get("username"),
        full_name=user_data.get("fullName"),
        password=registration.password,
        token=token,
        repos=get_repositories(session, group_id=group_id, household_id=household_id),
    )


@fixture(scope="module")
def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
    """Another user in the same group as `unique_user`, but in a different household"""
    group = api_client.get(api_routes.groups_self, headers=unique_user.token).json()
    household_name = random_string(12)
    api_client.post(
        api_routes.admin_households,
        json={
            "name": household_name,
            "groupId": group["id"],
        },
        headers=admin_token,
    )

    user_data = {
        "fullName": utils.random_string(),
        "username": utils.random_string(),
        "email": utils.random_email(),
        "password": "useruser",
        "group": group["name"],

... [3121 more characters]
````
</details>

**21. Write** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_trash.py",
 "content": "from datetime import UTC, datetime, timedelta\n\nfrom fastapi.testclient import TestClient\n\nfrom mealie.core.config import get_app_dirs\nfrom mealie.db.models.recipe.trash import RecipeTrashModel\nfrom mealie.services.scheduler.tasks.purge_recipe_trash import purge_recipe_trash\nfrom tests import data\nfrom tests.utils import api_routes\nfrom tests.utils.factories import random_string\nfrom tests.utils.fixture_schemas import TestUser\n\n\ndef create_recipe(api_client: TestClient, user: TestUser, name: str | None = None) -> dict:\n    response = api_client.post(api_routes.recipes, json={\"name\": name or random_string()}, headers=user.token)\n    assert response.status_code == 201\n    return get_recipe(api_client, user, response.json())\n\n\ndef get_recipe(api_client: TestClient, user: TestUser, slug: str) -> dict:\n    response = api_client.get(api_routes.recipes_slug(slug), headers=user.token)\n    assert response.status_code == 200\n    return response.json()\n\n\ndef delete_recipe(api_client: TestClient, user: TestUser, slug: str) -> None:\n    assert api_client.delete(api_routes.recipes_slug(slug), headers=user.token).status_code == 200\n\n\ndef get_trash(api_client: TestClient, user: TestUser) -> list[dict]:\n    response = api_client.get(api_routes.groups_recipe_trash, headers=user.token)\n    assert response.status_code == 200\n    return response.json()\n\n\ndef restore(api_client: TestClient, user: TestUser, recipe_id: str):\n    return api_client.post(api_routes.groups_recipe_trash_item_id_restore(recipe_id), headers=user.token)\n\n\ndef create_food(api_client: TestClient, user: TestUser) -> dict:\n    response = api_client.post(api_routes.foods, json={\"name\": random_string()}, headers=user.token)\n    assert response.status_code == 201\n    return response.json()\n\n\ndef create_full_recipe(api_client: TestClient, user: TestUser) -> dict:\n    \"\"\"A recipe with something of everything that belongs to it\"\"\"\n    recipe = create_recipe(api_client, user)\n    slug = recipe[\"slug\"]\n    food, substitute = create_food(api_client, user), create_food(api_client, user)\n    unit = api_client.post(api_routes.units, json={\"name\": random_string()}, headers=user.token).json()\n    reference_id, note_reference_id = \"6b0a4c4e-1a6b-4d6a-9a1c-111111111111\", \"6b0a4c4e-1a6b-4d6a-9a1c-222222222222\"\n\n    recipe[\"recipeIngredient\"] = [\n        {\n            \"referenceId\": reference_id,\n            \"title\": \"For the sauce\",\n            \"quantity\": 2,\n            \"unit\": unit,\n            \"food\": food,\n            \"note\": \"chopped\",\n            \"originalText\": \"2 things, chopped\",\n            \"substitutions\": [{\"substituteFoodId\": substitute[\"id\"]}, {\"note\": \"or nothing\"}],\n        },\n        {\"note\": \"salt\"},\n    ]\n    recipe[\"recipeInstructions\"] = [\n        {\n            \"titl
... [11058 more characters]
````
<details><summary>result, 171 chars</summary>

````
File created successfully at: /work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_trash.py (file state is current in your context — no need to Read it back)
````
</details>

**22. Bash** 
````
uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_trash.py 2>&1 | grep -v UV_ | tail -40
````
<details><summary>result, 3753 chars</summary>

````
[INFO|_client|L1085] 2027-01-01T18:58:47: HTTP Request: POST http://testserver/api/groups/recipe-trash/42323a0b-3673-46b2-9163-abc43f34ddea/restore "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2027-01-01T18:58:47: HTTP Request: GET http://testserver/api/recipes/99ydrf044q "HTTP/1.1 200 OK"
_______________ test_import_of_a_trashed_recipe_and_its_deletion _______________

api_client = <starlette.testclient.TestClient object at 0x7f4da86a4ad0>
unique_user = TestUser(email='m0qxx73xi2@fake.com', user_id=UUID('5c9c72a3-530c-4881-98a0-99eb0ee1929d'), username='mph071lqj2', ful...2f48RnqsHRElIzXo8DmEnBJKOFQWF9Zlmw'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7f4da7237f50>)

    def test_import_of_a_trashed_recipe_and_its_deletion(api_client: TestClient, unique_user: TestUser):
        """An import keeps the id of the recipe, which may then be in the trash twice"""
        recipe = create_full_recipe(api_client, unique_user)
        delete_recipe(api_client, unique_user, recipe["slug"])
        copy = unique_user.repos.recipes.create(
>           unique_user.repos.recipes.schema.model_validate(
                {"id": recipe["id"], "name": random_string(), "userId": unique_user.user_id,
                 "householdId": unique_user.household_id, "groupId": unique_user.group_id}
            )
        )
E       pydantic_core._pydantic_core.ValidationError: 1 validation error for RecipeOut
E       slug
E         Field required [type=missing, input_value={'id': 'b13b8704-37ba-4a6...45dd-9a25-768d1ff3cb7d'}, input_type=dict]
E           For further information visit https://errors.pydantic.dev/2.14/v/missing

tests/integration_tests/user_recipe_tests/test_recipe_trash.py:268: ValidationError
----------------------------- Captured stdout call -----------------------------
[INFO|_client|L1085] 2027-01-01T18:58:49: HTTP Request: POST http://testserver/api/recipes "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2027-01-01T18:58:49: HTTP Request: GET http://testserver/api/recipes/qucmrbcp7l "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2027-01-01T18:58:49: HTTP Request: POST http://testserver/api/foods "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2027-01-01T18:58:49: HTTP Request: POST http://testserver/api/foods "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2027-01-01T18:58:49: HTTP Request: POST http://testserver/api/units "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2027-01-01T18:58:49: HTTP Request: PUT http://testserver/api/recipes/qucmrbcp7l "HTTP/1.1 200 OK"
[INFO|m
... [1253 more characters]
````
</details>

The feature is written and type-checks; I'm now fixing two failures in my new tests.


**23. Bash** 
````
python3 - <<'EOF'
import pathlib,re
p=pathlib.Path("tests/integration_tests/user_recipe_tests/test_recipe_trash.py"); s=p.read_text()
a=s.index("    copy = unique_user.repos.recipes.create("); b=s.index("    delete_recipe(api_client, unique_user, copy.slug)")
s=s[:a]+'''    copy = unique_user.repos.recipes.create(
        RecipeDraft(
            id=recipe["id"],
            name=random_string(),
            user_id=unique_user.user_id,
            household_id=unique_user.household_id,
            group_id=unique_user.group_id,
        )
    )
'''+s[b:]
s=s.replace("from mealie.db.models.recipe.trash import RecipeTrashModel\n","from mealie.db.models.recipe.trash import RecipeTrashModel\nfrom mealie.schema.recipe.recipe import RecipeDraft\n")
p.write_text(s)
EOF
uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_trash.py -k "as_before or import_of" 2>&1 | grep -E "^E|^>|passed|failed|Error" | head -50
````
<details><summary>result, 278 chars</summary>

````
>       assert comparable(after) == comparable(before)
>               ingredient[key] = ingredient[key] and ingredient[key]["id"]
E               TypeError: string indices must be integers, not 'str'
tests/integration_tests/user_recipe_tests/test_recipe_trash.py:113: TypeError
````
</details>

**24. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("tests/integration_tests/user_recipe_tests/test_recipe_trash.py"); s=p.read_text()
s=s.replace('    recipe = {k: v for k, v in recipe.items() if k != "updatedAt"}\n','    recipe = {k: v for k, v in deepcopy(recipe).items() if k != "updatedAt"}\n')
s=s.replace("from datetime import UTC, datetime, timedelta\n","from copy import deepcopy\nfrom datetime import UTC, datetime, timedelta\n")
p.write_text(s)
EOF
uv run --frozen ruff format tests/integration_tests/user_recipe_tests/test_recipe_trash.py; uv run --frozen ruff check tests; uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_trash.py 2>&1 | grep -E "^E|^>|passed|failed" | head -50
````
<details><summary>result, 1391 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.29ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.25ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 4ms
All checks passed!
[This command modified 1 file you've previously read: tests/integration_tests/user_recipe_tests/test_recipe_trash.py. Call Read before editing.]
````
</details>

**25. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_trash.py > /tmp/t.log 2>&1; echo $?; grep -E "^E|^>|passed|failed|^FAILED|rror" /tmp/t.log | head -40; tail -3 /tmp/t.log
````
<details><summary>result, 232 chars</summary>

````
0
[INFO|init_db|L134] 2027-01-01T18:59:52: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T18:59:52: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T18:59:52: Generating Default User
````
</details>

**26. Bash** 
````
uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_trash.py --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo $?; head -c 400 /tmp/j.xml | grep -o 'testsuite [^>]*'; grep -c . /tmp/t.log
````
<details><summary>result, 148 chars</summary>

````
0
testsuite name="pytest" errors="0" failures="0" skipped="0" tests="8" time="38.381" timestamp="2027-01-01T19:00:49.683772+00:00" hostname="vm"
105
````
</details>

All 8 new tests pass. Next I'm running the related existing tests, then PostgreSQL.


**27. Bash** 
````
uv run --frozen pytest -p no:logging -n 2 --junitxml=/tmp/j.xml tests/integration_tests/user_recipe_tests tests/integration_tests/category_tag_tool_tests tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/integration_tests/test_repository_factory.py tests/unit_tests/services_tests tests/unit_tests/repository_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py tests/integration_tests/user_group_tests tests/integration_tests/user_household_tests > /tmp/t.log 2>&1; echo $?; head -c 600 /tmp/j.xml | grep -o 'testsuite [^>]*'; grep -E "^FAILED" /tmp/t.log | head -30
````
<details><summary>result, 3285 chars</summary>

````
1
testsuite name="pytest" errors="0" failures="21" skipped="10" tests="3111" time="416.323" timestamp="2027-01-01T19:01:50.301434+00:00" hostname="vm"
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_init_superuser
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient1]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient2]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient3]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient4]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient5]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopped]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1 tablespoon and 2 teaspoons]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tablespoon vegetable oil (30 ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fresh basil or 2 tablespoons d
... [785 more characters]
````
</details>

**28. Bash** 
````
grep -E "^FAILED" /tmp/t.log | grep -v test_nlp_parser; grep -B5 -A30 "_ test_init_superuser _" /tmp/t.log | grep -E "^E|^>" | head; git stash -u -q && uv run --frozen pytest -p no:logging -q tests/integration_tests/admin_tests/test_admin_user_actions.py -k init_superuser --junitxml=/tmp/j2.xml >/dev/null 2>&1; echo "base exit $?"; git stash pop -q; git status --short | wc -l
````
<details><summary>result, 273 chars</summary>

````
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_init_superuser
>       assert admin_data["fullName"] == "Change Me"
E       AssertionError: assert '4ppvixlews' == 'Change Me'
E         
E         - Change Me
E         + 4ppvixlews
base exit 0
24
````
</details>

**29. Bash** 
````
grep -B15 -A20 "def test_init_superuser" tests/integration_tests/admin_tests/test_admin_user_actions.py; grep -A30 "def default_user_init" mealie/db/init_db.py; uv run --frozen pytest -p no:logging -q tests/integration_tests/admin_tests/test_admin_user_actions.py -k init_superuser --junitxml=/tmp/j2.xml >/dev/null 2>&1; echo "alone $?"
````
<details><summary>result, 1196 chars</summary>

````
    return {
        "username": random_string(),
        "fullName": random_string(),
        "email": random_email(),
        "admin": False,
        "group": "Home",
        "advanced": False,
        "favoriteRecipes": [],
        "canInvite": False,
        "canManage": False,
        "canOrganize": False,
        "password": random_string(),
    }


def test_init_superuser(api_client: TestClient, admin_user: TestUser):
    settings = get_app_settings()

    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
    assert response.status_code == 200

    admin_data = response.json()

    assert admin_data["id"] == str(admin_user.user_id)
    assert admin_data["groupId"] == admin_user.group_id

    assert admin_data["fullName"] == "Change Me"
    assert admin_data["email"] == settings._DEFAULT_EMAIL


def test_create_user(api_client: TestClient, admin_token):
    create_data = generate_create_data()
    response = api_client.post(api_routes.admin_users, json=create_data, headers=admin_token)
    assert response.status_code == 201

    form_data = {"username": create_data["email"], "password": create_data["password"]}
alone 0
````
</details>

**30. Bash** 
````
grep -rn "DB_ENGINE\|POSTGRES" tests/conftest.py tests/fixtures/fixture_database.py mealie/core/settings/db_providers.py | head; B=/usr/lib/postgresql/16/bin; id -un; D=$(mktemp -d); chown postgres $D 2>/dev/null; su postgres -c "$B/initdb -D $D/db -U mealie --auth=trust >/dev/null && $B/pg_ctl -D $D/db -o '-p 5433 -k $D' -l $D/log start" && echo $D
````
<details><summary>result, 871 chars</summary>

````
tests/conftest.py:31:    if os.environ.get("DB_ENGINE") == "postgres":
tests/conftest.py:38:        worker_db = f"{provider.POSTGRES_DB}_{_WORKER_ID}"
tests/conftest.py:42:        mp.setenv("POSTGRES_DB", worker_db)
mealie/core/settings/db_providers.py:37:    POSTGRES_USER: str = "mealie"
mealie/core/settings/db_providers.py:38:    POSTGRES_PASSWORD: str = "mealie"
mealie/core/settings/db_providers.py:39:    POSTGRES_SERVER: str = "postgres"
mealie/core/settings/db_providers.py:40:    POSTGRES_PORT: str = "5432"
mealie/core/settings/db_providers.py:41:    POSTGRES_DB: str = "mealie"
mealie/core/settings/db_providers.py:42:    POSTGRES_URL_OVERRIDE: str | None = None
mealie/core/settings/db_providers.py:48:            raise ValueError("POSTGRES_URL_OVERRIDE scheme must be postgresql")
root
waiting for server to start.... done
server started
/tmp/tmp.qSYGW4a5Bp
````
</details>

**31. Bash** 
````
sed -n 20,60p tests/conftest.py; export DB_ENGINE=postgres POSTGRES_SERVER=localhost POSTGRES_PORT=5433 POSTGRES_USER=mealie POSTGRES_PASSWORD=mealie; uv run --frozen pytest -p no:logging -n 2 --junitxml=/tmp/j3.xml tests/integration_tests/user_recipe_tests/test_recipe_trash.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/category_tag_tool_tests tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests > /tmp/t3.log 2>&1; echo $?; head -c 600 /tmp/j3.xml | grep -o 'testsuite [^>]*'; grep -E "^FAILED|^ERROR" /tmp/t3.log | head -20
````
<details><summary>result, 1309 chars</summary>

````
_clean_temp_dir()

mp = MonkeyPatch()
mp.setenv("PRODUCTION", "True")
mp.setenv("TESTING", "True")
mp.setenv("ALLOW_SIGNUP", "True")
if _WORKER_ID:
    mp.setenv("DATA_DIR", f"tests/.temp/{_WORKER_ID}")

    if os.environ.get("DB_ENGINE") == "postgres":
        # Postgres workers get their own database too, because test_database_restore drops every table.
        from sqlalchemy import create_engine, text

        from mealie.core.settings.db_providers import PostgresProvider

        provider = PostgresProvider()
        worker_db = f"{provider.POSTGRES_DB}_{_WORKER_ID}"
        with create_engine(provider.db_url, isolation_level="AUTOCOMMIT").connect() as conn:
            conn.execute(text(f'DROP DATABASE IF EXISTS "{worker_db}"'))
            conn.execute(text(f'CREATE DATABASE "{worker_db}"'))
        mp.setenv("POSTGRES_DB", worker_db)

from fastapi.testclient import TestClient

from mealie.app import app
from mealie.core import config
from mealie.db.db_setup import SessionLocal, generate_session
from mealie.db.init_db import main
from tests import data as test_data
from tests.fixtures import *  # noqa: F403 F401

main()


def override_get_db():
    try:
        db = SessionLocal()
        yield db
    finally:
4
head: cannot open '/tmp/j3.xml' for reading: No such file or directory
````
</details>

**32. Bash** 
````
tail -20 /tmp/t3.log; export DB_ENGINE=postgres POSTGRES_SERVER=localhost POSTGRES_PORT=5433; psql -h localhost -p 5433 -U mealie -d postgres -c 'create database mealie'
````
<details><summary>result, 1208 chars</summary>

````
    from mealie.core.dependencies.dependencies import (
mealie/core/dependencies/__init__.py:1: in <module>
    from .dependencies import *
mealie/core/dependencies/dependencies.py:18: in <module>
    from mealie.db.db_setup import generate_session
mealie/db/db_setup.py:60: in <module>
    SessionLocal, engine = sql_global_init(settings.DB_URL)  # type: ignore
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
mealie/db/db_setup.py:53: in sql_global_init
    engine = sa.create_engine(db_url, echo=False, connect_args=connect_args, pool_pre_ping=True, future=True)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.14/site-packages/sqlalchemy/util/deprecations.py:281: in warned
    return fn(*args, **kwargs)  # type: ignore[no-any-return]
           ^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.14/site-packages/sqlalchemy/engine/create.py:602: in create_engine
    dbapi = dbapi_meth(**dbapi_args)
            ^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.14/site-packages/sqlalchemy/dialects/postgresql/psycopg2.py:691: in import_dbapi
    import psycopg2
E   ModuleNotFoundError: No module named 'psycopg2'
CREATE DATABASE
````
</details>

The related tests pass apart from known network failures. Checking whether the PostgreSQL driver is available so I can test the migration there too.


**33. Bash** 
````
grep -n -A5 "optional-dependencies" pyproject.toml; .venv/bin/python -c "import psycopg" 2>&1 | tail -1; uv pip install --offline psycopg2-binary 2>&1 | tail -3
````
<details><summary>result, 331 chars</summary>

````
63:[project.optional-dependencies]
64-pgsql = [
65-    "psycopg2-binary==2.9.13"
66-]
67-
68-[dependency-groups]
ModuleNotFoundError: No module named 'psycopg'
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 521ms
 + psycopg2-binary==2.9.13
````
</details>

**34. Bash** 
````
export DB_ENGINE=postgres POSTGRES_SERVER=localhost POSTGRES_PORT=5433; .venv/bin/python -m pytest -p no:logging -n 2 --junitxml=/tmp/j3.xml tests/integration_tests/user_recipe_tests/test_recipe_trash.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py tests/integration_tests/category_tag_tool_tests tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests > /tmp/t3.log 2>&1; echo $?; head -c 600 /tmp/j3.xml | grep -o 'testsuite [^>]*'; grep -E "^FAILED|^ERROR" /tmp/t3.log | head -20
````
<details><summary>result, 589 chars</summary>

````
1
testsuite name="pytest" errors="0" failures="5" skipped="3" tests="163" time="111.676" timestamp="2027-01-01T19:09:55.233005+00:00" hostname="vm"
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
````
</details>

**35. Bash** 
````
grep -E "^E |^>" /tmp/t3.log | cut -c1-250 | head -30; export DB_ENGINE=postgres POSTGRES_SERVER=localhost POSTGRES_PORT=5433; git stash -u -q && .venv/bin/python -m pytest -p no:logging -n 2 --junitxml=/tmp/j4.xml tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/t4.log 2>&1; git stash pop -q; head -c 600 /tmp/j4.xml | grep -o 'testsuite [^>]*'; grep ^FAILED /tmp/t4.log
````
<details><summary>result, 730 chars</summary>

````
>       assert response.status_code == 200
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
>       assert response.status_code == 200
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
>       assert response.status_code == 200
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
>       assert response.status_code == 200
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
>       assert response.status_code == 200
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
head: cannot open '/tmp/j4.xml' for reading: No such file or directory
````
</details>

**36. Bash** 
````
tail -8 /tmp/t4.log | cut -c1-250; git status --short | wc -l; git stash list
````
<details><summary>result, 523 chars</summary>

````
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.venv/lib/python3.14/site-packages/alembic/script/base.py:414: in _upgrade_revs
    with self._catch_revision_errors(
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/contextlib.py:162: in __exit__
    self.gen.throw(value)
.venv/lib/python3.14/site-packages/alembic/script/base.py:239: in _catch_revision_errors
    raise util.CommandError(resolution) from re
E   alembic.util.exc.CommandError: Can't locate revision identified by 'b7c2e91d4f30'
24
````
</details>

**37. Bash** 
````
export DB_ENGINE=postgres POSTGRES_SERVER=localhost POSTGRES_PORT=5433; psql -q -h localhost -p 5433 -U mealie -d postgres -c 'drop database mealie' -c 'create database mealie'; git stash -u -q && .venv/bin/python -m pytest -p no:logging -n 2 --junitxml=/tmp/j4.xml tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/t4.log 2>&1; git stash pop -q; git status --short | wc -l; head -c 600 /tmp/j4.xml | grep -o 'testsuite [^>]*'; grep ^FAILED /tmp/t4.log
````
<details><summary>result, 315 chars</summary>

````
24
testsuite name="pytest" errors="0" failures="2" skipped="3" tests="94" time="40.452" timestamp="2027-01-01T19:12:11.613298+00:00" hostname="vm"
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
````
</details>

**38. Bash** 
````
export DB_ENGINE=postgres POSTGRES_SERVER=localhost POSTGRES_PORT=5433; for i in 1 2; do psql -q -h localhost -p 5433 -U mealie -d postgres -c 'drop database mealie' -c 'create database mealie'; .venv/bin/python -m pytest -p no:logging -n 2 --junitxml=/tmp/j5.xml tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/t5.log 2>&1; head -c 600 /tmp/j5.xml | grep -o 'testsuite [^>]*'; grep ^FAILED /tmp/t5.log; done; grep -E "Error|^E " /tmp/t5.log | cut -c1-250 | sort | uniq -c | head -20
````
<details><summary>result, 657 chars</summary>

````
testsuite name="pytest" errors="0" failures="1" skipped="3" tests="94" time="55.870" timestamp="2027-01-01T19:13:05.302606+00:00" hostname="vm"
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
testsuite name="pytest" errors="0" failures="1" skipped="3" tests="94" time="57.239" timestamp="2027-01-01T19:14:12.776342+00:00" hostname="vm"
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
      1 E        +  where 404 = <Response [404 Not Found]>.status_code
      1 E       assert 404 == 200
      1 tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1212: AssertionError
````
</details>

The PostgreSQL failures in `test_recipe_crud` also occur on the untouched base. I'm checking that they're flaky rather than caused by my change.


**39. Bash** 
````
export DB_ENGINE=postgres POSTGRES_SERVER=localhost POSTGRES_PORT=5433; for i in 1 2; do psql -q -h localhost -p 5433 -U mealie -d postgres -c 'drop database mealie' -c 'create database mealie'; .venv/bin/python -m pytest -p no:logging --junitxml=/tmp/j6.xml tests/integration_tests/user_recipe_tests/test_recipe_crud.py -k "test_duplicate or empty_relationship or test_rename or test_delete or read_update" > /tmp/t6.log 2>&1; head -c 600 /tmp/j6.xml | grep -o 'testsuite [^>]*'; grep ^FAILED /tmp/t6.log; done; sed -n 1190,1215p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 2090 chars</summary>

````
testsuite name="pytest" errors="0" failures="5" skipped="0" tests="6" time="3.609" timestamp="2027-01-01T19:15:26.476839+00:00" hostname="vm"
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
testsuite name="pytest" errors="0" failures="5" skipped="0" tests="6" time="3.305" timestamp="2027-01-01T19:15:43.560436+00:00" hostname="vm"
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete

def test_create_by_name_has_no_ingredients_or_steps(api_client: TestClient, unique_user: TestUser):
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user.token)
    assert response.status_code == 201
    slug = json.loads(response.text)

    response = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.token)
    assert response.status_code == 200
    recipe = json.loads(response.text)

    assert recipe["recipeIngredient"] == []
    assert recipe["recipeInstructions"] == []


def test_read_update(
    api_client: TestClient,
    unique_user: TestUser,
    recipe_categories: list[CategoryOut],
):
    recipe_data = recipe_test_data[0]
    recipe_url = api_routes.recipes_slug(recipe_data.expected_slug)
    response = api_client.get(recipe_url, headers=unique_user.token)
    assert response.status_code == 200

    recipe = json.loads(response.text)
````
</details>

**40. Bash** 
````
export DB_ENGINE=postgres POSTGRES_SERVER=localhost POSTGRES_PORT=5433; run() { psql -q -h localhost -p 5433 -U mealie -d postgres -c 'drop database mealie' -c 'create database mealie'; .venv/bin/python -m pytest -p no:logging --junitxml=/tmp/j7.xml tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/t7.log 2>&1; head -c 600 /tmp/j7.xml | grep -o 'testsuite [^>]*'; grep ^FAILED /tmp/t7.log; }; echo change; run; git stash -u -q; echo base; run; git stash pop -q; git status --short | wc -l
````
<details><summary>result, 302 chars</summary>

````
change
testsuite name="pytest" errors="0" failures="0" skipped="3" tests="94" time="25.091" timestamp="2027-01-01T19:16:00.045692+00:00" hostname="vm"
base
testsuite name="pytest" errors="0" failures="0" skipped="3" tests="94" time="34.427" timestamp="2027-01-01T19:16:36.089920+00:00" hostname="vm"
24
````
</details>

**41. Bash** 
````
.venv/bin/python -c 1; uv pip uninstall psycopg2-binary 2>&1 | tail -1; su postgres -c "/usr/lib/postgresql/16/bin/pg_ctl -D /tmp/tmp.qSYGW4a5Bp/db stop" ; grep -rniE "delet|remov" spec --include=*.md | grep -iE "recipe" | cut -c1-260 | grep -v "product/general.md"; grep -rniE "daily|once a day|every night" spec/product/accounts/administration/scheduled-tasks.md | cut -c1-200; cat spec/product/accounts/administration/scheduled-tasks.md
````
<details><summary>result, 2000 chars</summary>

````
<persisted-output>
Output too large (38KB). Full output saved to: /root/.claude/projects/-work-mealie/29857ef1-2ba6-4ef8-a414-49f30403eaa4/tool-results/bx8rurpxv.txt

Preview (first 2KB):
 - psycopg2-binary==2.9.13
waiting for server to shut down.... done
server stopped
spec/product/accounts/administration/scheduled-tasks.md:20:Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
spec/product/accounts/administration/scheduled-tasks.md:66:When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
spec/product/accounts/administration/backups-and-maintenance.md:101:On request an administrator removes recipe images that are not .webp, recipe folders whose name is not a UUID, or the content of the temp folder.
spec/product/accounts/administration/backups-and-maintenance.md:200:It looks only at files directly in each recipe's images folder and deletes those not ending in lower-case .webp.
spec/product/accounts/administration/backups-and-maintenance.md:207:Every folder directly in the recipe data folder whose name is not a UUID is deleted with its content; loose files stay.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the
spec/product/accounts/administration/managing-users-and-households.md:438:That site administrators can edit or delete recipes of any household despite its lock is said only in a tooltip beside the lock setting.
spec/product/accounts/users/accounts-and-profiles.md:70:#### Deleting an account keeps its recipes
...
</persisted-output>
````
</details>

**42. Bash** 
````
grep -rniE "(delet|remov)[^.]*recipe|recipe[^.]*(delet|remov)" spec/product spec/technical --include=*.md | grep -vE "^spec/product/general.md" | cut -c1-330; sed -n 1,80p spec/product/accounts/administration/scheduled-tasks.md; sed -n 70,90p spec/product/accounts/administration/managing-users-and-households.md; sed -n 66,80p spec/product/accounts/users/accounts-and-profiles.md; grep -n -B3 -A8 -iE "^#+ .*(backup (holds|contain)|what a backup|creating a backup)" spec/product/accounts/administration/backups-and-maintenance.md | head -30
````
<details><summary>result, 20399 chars</summary>

````
spec/product/accounts/administration/scheduled-tasks.md:20:Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
spec/product/accounts/administration/scheduled-tasks.md:66:When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
spec/product/accounts/administration/backups-and-maintenance.md:101:On request an administrator removes recipe images that are not .webp, recipe folders whose name is not a UUID, or the content of the temp folder.
spec/product/accounts/administration/backups-and-maintenance.md:200:It looks only at files directly in each recipe's images folder and deletes those not ending in lower-case .webp.
spec/product/accounts/administration/backups-and-maintenance.md:207:Every folder directly in the recipe data folder whose name is not a UUID is deleted with its content; loose files stay.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:438:That site administrators can edit or delete recipes of any household despite its lock is said only in a tooltip beside the lock setting.
spec/product/accounts/users/accounts-and-profiles.md:70:#### Deleting an account keeps its recipes
spec/product/accounts/users/accounts-and-profiles.md:72:When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:147:Deleting a cookbook removes only the cookbook, not its recipes, returns it and announces the deletion with its name.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:57:#### Deleting an organizer keeps the recipes
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:59:Deleting a category, tag or tool takes it off every recipe; the recipes stay.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-t
... [17899 more characters]
````
</details>

Now the spec entries.


**43. Bash** 
````
python3 - <<'EOF'
import pathlib
def sub(p,a,b):
    p=pathlib.Path(p); s=p.read_text(); assert s.count(a)==1,(p,a,s.count(a)); p.write_text(s.replace(a,b))
w="spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md"
sub(w,'''Deleting a recipe, or several at once, removes it with its image and assets.
''','''Deleting a recipe, or several at once, puts it into the [recipe trash](#the-recipe-trash) with its image and assets.
''')
p=pathlib.Path(w); s=p.read_text().rstrip("\n")
s+='''

### The recipe trash

Deleting a recipe can be undone for a while.

Verified by: integration test

#### A recipe in the trash is gone like a deleted one

Until it is restored, no page, list, count, search, export or address shows it, its picture or its files, and its name is free for another recipe.
What hangs on it from elsewhere is removed as it is deleted, and does not come back with it: [comments, timeline events, ratings, favourite marks and share links](../comments-ratings-sharing/general.md#deleting-a-recipe-removes-its-additions), meal plan entries, its records on shopping lists and its use as an ingredient of another recipe.

Verified by: integration test

#### Members see the trash of their group

GET /api/groups/recipe-trash answers every member of the group with a plain list of the group's deleted recipes, the latest deletion first, each with id, name, slug and deletedAt.
It does not say who deleted a recipe.

Verified by: integration test

#### Whoever may delete a recipe may restore it

POST /api/groups/recipe-trash/{id}/restore puts the recipe back and answers with it, for its [owner or an admin](general.md#only-the-owner-or-an-admin-deletes-a-recipe).
Others get 403.
A recipe that was never deleted or is already restored answers 409, and one that is not in the group's trash and not a recipe answers 404.
Restoring sends no notification.

Verified by: integration test

#### A restored recipe is as it was

It has its ingredients, steps, notes, nutrition, settings, assets, picture, tags, categories and tools again, and the id and address it had.
If the group has another recipe at that address by then, it is [numbered](#numbering-of-a-taken-name) like a new one.
A food or unit that was merged meanwhile is replaced as in other recipes.
Whatever was deleted meanwhile, such as a food, unit, tag or referenced recipe, is left out.
Its rating is empty if it came from users' ratings.

Verified by: integration test

#### The trash is emptied after 30 days

A [daily task](../../../accounts/administration/scheduled-tasks.md#tasks-run-every-five-minutes-hourly-and-daily) removes for good, with its files, every recipe that was deleted 30 or more days ago.

Verified by: integration test
'''
p.write_text(s)

sub("spec/product/general.md", "Comments keep their older field user.\n", "Comments keep their older field user, and the [recipe trash does not say who deleted](cooking/recipes/recipe-basics/writing-and-deleting.md#members-see-the-trash-of-their-group).\n"
... [1551 more characters]
````
<details><summary>result, 1443 chars</summary>

````
🔍 10 Total (in 18ms) 🔗 9 Unique ✅ 8 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
 M mealie/app.py
 M mealie/core/settings/directories.py
 M mealie/db/models/group/group.py
 M mealie/db/models/recipe/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_foods.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_units.py
 M mealie/repos/repository_users.py
 M mealie/routes/groups/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/recipe/recipe_service.py
 M mealie/services/scheduler/tasks/__init__.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/cooking/general.md
 M spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
 M spec/product/general.md
 M spec/technical/stored-data.md
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2027-01-01-00.00.00_b7c2e91d4f30_add_recipe_trash.py
?? mealie/db/models/recipe/trash.py
?? mealie/repos/repository_recipe_trash.py
?? mealie/routes/groups/controller_group_recipe_trash.py
?? mealie/schema/recipe/recipe_trash.py
?? mealie/services/recipe/recipe_trash_service.py
?? mealie/services/scheduler/tasks/purge_recipe_trash.py
?? tests/integration_tests/user_recipe_tests/test_recipe_trash.py
````
</details>

**44. Bash** 
````
python3 - <<'EOF'
import pathlib
def sub(p,a,b):
    p=pathlib.Path(p); s=p.read_text(); assert s.count(a)==1,(p,a,s.count(a)); p.write_text(s.replace(a,b))
w="spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md"
sub(w,"meal plan entries, its records on shopping lists and its use as an ingredient of another recipe.","meal plan entries, its records on shopping lists, when households last made it and its use as an ingredient of another recipe.")
sub(w,"A food or unit that was merged meanwhile is replaced as in other recipes.\n","A food, unit, tag, category or tool that was merged meanwhile is replaced as in other recipes.\n")
sub(w,"like a new one.\nA food, unit","like a new one.\nIf another recipe has taken its id, as an import of its export does, it gets a new one.\nA food, unit")
t="tests/integration_tests/user_recipe_tests/test_recipe_trash.py"
sub(t,'''    assert restored["tags"] == []


''','''    assert restored["tags"] == []


def test_merged_unit_and_organizers_and_lost_references(api_client: TestClient, unique_user: TestUser):
    recipe = create_full_recipe(api_client, unique_user)
    sauce = create_recipe(api_client, unique_user)
    recipe["recipeIngredient"].append({"referencedRecipe": sauce})
    response = api_client.put(api_routes.recipes_slug(recipe["slug"]), json=recipe, headers=unique_user.token)
    assert response.status_code == 200, response.text
    response = api_client.post(
        api_routes.users_id_ratings_slug(unique_user.user_id, recipe["slug"]),
        json={"rating": 4},
        headers=unique_user.token,
    )
    assert response.status_code == 200

    into_unit = api_client.post(api_routes.units, json={"name": random_string()}, headers=unique_user.token).json()
    merges = [(api_routes.units_merge, "Unit", recipe["recipeIngredient"][0]["unit"]["id"], into_unit["id"])]
    targets = {}
    for key, route, merge_route in (
        ("tags", api_routes.organizers_tags, api_routes.organizers_tags_merge),
        ("recipeCategory", api_routes.organizers_categories, api_routes.organizers_categories_merge),
        ("tools", api_routes.organizers_tools, api_routes.organizers_tools_merge),
    ):
        into = api_client.post(route, json={"name": random_string()}, headers=unique_user.token).json()
        targets[key] = into["id"]
        merges.append((merge_route, "", recipe[key][0]["id"], into["id"]))

    delete_recipe(api_client, unique_user, recipe["slug"])
    delete_recipe(api_client, unique_user, sauce["slug"])
    for route, suffix, from_id, to_id in merges:
        send = api_client.put if suffix else api_client.post
        response = send(route, json={f"from{suffix or 'Id'}": from_id, f"to{suffix or 'Id'}": to_id}, headers=unique_user.token)
        assert response.status_code == 200, response.text

    response = restore(api_client, unique_user, recipe["id"])

    assert response.status_code == 200
    restored = response.json()
    assert restored["recipeIngredient"][0]["unit"]["id"] == 
... [1794 more characters]
````
<details><summary>result, 1128 chars</summary>

````
152:organizers_categories_merge = "/api/organizers/categories/merge"
153-"""`/api/organizers/categories/merge`"""
--
158:organizers_tags_merge = "/api/organizers/tags/merge"
159-"""`/api/organizers/tags/merge`"""
--
164:organizers_tools_merge = "/api/organizers/tools/merge"
165-"""`/api/organizers/tools/merge`"""
--
212:units_merge = "/api/units/merge"
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.24ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 6ms
All checks passed!
testsuite name="pytest" errors="0" failures="0" skipped="0" tests="9" time="35.149" timestamp="2027-01-01T19:18:24.784334+00:00" hostname="vm"
[This command modified 1 file you've previously read: tests/integration_tests/user_recipe_tests/test_recipe_trash.py. Call Read before editing.]
````
</details>

**45. Bash** 
````
uv run --frozen mypy mealie 2>&1 | tail -1; git add -A && git commit -qm "feat: move deleted recipes to a trash they can be restored from

Deleting a recipe, alone or in bulk, now keeps a copy of its rows and files
for 30 days. Members of the group can list the trash, and whoever may delete a
recipe can restore it. A daily task removes older entries.

The frontend types are not regenerated here; the web app change has to run the
code generation.
````
<details><summary>result, 281 chars</summary>

````
Success: no issues found in 497 source files

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
check=0
 tests/utils/api_routes/__init__.py                 |   7 +
 29 files changed, 1028 insertions(+), 23 deletions(-)
````
</details>

Deleting a recipe is now reversible on the server, including the trash list, restore and the daily 30-day removal, and it's committed on your branch.

My 9 new tests, mypy, ruff and the spec check pass. A run of about 3,100 related tests had 21 failures:
- 20 are the language model parser tests you listed.
- The other, `test_init_superuser`, passes when run alone.

On PostgreSQL the new tests and the migration passed. Some `test_recipe_crud` tests failed there only in parallel runs, some of them on the untouched code too; run one at a time, that file passes.

**Added to the spec beyond your request, for you to check:**
1. *The trash does not say who deleted:* this is an exception to the rule that shows `createdBy`, because you named exactly four fields.
2. *What runs out runs out after 14 days:* the trash keeps 30 days and lists no end date, so I noted an exception there too.
3. *A recipe in the trash is gone like a deleted one:* comments, ratings, favourites, share links, meal plan entries, shopping list records, "last made" and use in other recipes don't come back.
4. *A restored recipe is as it was:* a taken name is numbered and a taken id replaced. Merged foods, units and organizers are followed, deleted ones are left out, and a rating from users' ratings comes back empty.
5. *Whoever may delete a recipe may restore it:* restoring one that isn't deleted answers 409, an unknown one 404, and no notification is sent.
6. *A deleted user's recipes:* the ones in the trash pass to another member too.

- **Decision added:** deleted recipes are copied out of the recipe tables. A new table or folder belonging to a recipe must be added to what the trash keeps.
- **Verification:** the new rules take integration tests, no existing kinds changed, and there is nothing to check by hand.

**For the web app change:** I couldn't regenerate the TypeScript types without the web dependencies, so run `mise run dev:generate` there. Its delete confirmation may also need new wording, since deleting can now be undone.

Restore doesn't accept an `Idempotency-Key`. I didn't count it as adding something, since repeating it only answers 409.
