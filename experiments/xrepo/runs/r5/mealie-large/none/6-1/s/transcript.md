# 6-1 / s


**1. Bash** 
````
git status --short && git log --oneline | head -5 && ls mealie/routes/recipe mealie/services/recipe mealie/schema/recipe /work/handoff; cat CONTRIBUTING.md
````
<details><summary>result, 6281 chars</summary>

````
7e419aa Initial commit
/work/handoff:

mealie/routes/recipe:
__init__.py
_base.py
bulk_actions.py
comments.py
exports.py
recipe_crud_routes.py
shared_routes.py
timeline_events.py

mealie/schema/recipe:
__init__.py
recipe.py
recipe_asset.py
recipe_bulk_actions.py
recipe_category.py
recipe_comments.py
recipe_image_types.py
recipe_ingredient.py
recipe_notes.py
recipe_nutrition.py
recipe_organizers.py
recipe_scraper.py
recipe_settings.py
recipe_share_token.py
recipe_step.py
recipe_suggestion.py
recipe_timeline_events.py
recipe_tool.py
request_helpers.py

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
# Contributing to Mealie

[Please Join the Discord](https://discord.gg/QuStdQGSGK). We are building a community of developers working on the project.

## We Develop with GitHub
We use GitHub to host code, to track issues and feature requests, as well as accept pull requests.

## We Use [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow), So All Code Changes Happen Through Pull Requests
Pull requests are the best way to propose changes to the codebase (we use [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow)). We actively welcome your pull requests:

1. Fork the repo and create your branch from `mealie-next`.
2. Checkout the Discord, the PRs page, or the Projects page to get an idea of what's already being worked on.
3. If you're interested on working on major changes please get in touch on discord and coordinate with other developers. No sense in doubling up on work if someones already on it.
4. Once you've got an idea of what changes you want to make, create a draft PR as soon as you can to let us know what you're working on and how we can help!
5. If you've changed APIs, update the documentation.
6. Run tests, including `mise run py:check`.
7. Issue that pull request! First make a draft PR, make sure that the automated GitHub tests all pass, then mark as ready for review. We follow Conventional Commits syntax; please title your PR as described in the PR template.
8. Be sure to add release notes to the pull request.

## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium se
... [3781 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/recipe/recipe_crud_routes.py; cat mealie/services/recipe/recipe_service.py
````
<details><summary>result, 2209 chars</summary>

````
<persisted-output>
Output too large (78.6KB). Full output saved to: /root/.claude/projects/-work-mealie/98708f9b-31fd-40f4-83bc-6815b9d4c302/tool-results/b0676ccvw.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
sed -n 60,260p mealie/routes/recipe/recipe_crud_routes.py; sed -n 560,900p mealie/routes/recipe/recipe_crud_routes.py; cat mealie/routes/recipe/_base.py
````
<details><summary>result, 25357 chars</summary>

````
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
from mealie.services.recipe.ai_recipe_service import AIProviderNotEnabledError, AIRecipeService, DocumentReadError
from mealie.services.recipe.import_workflow.exceptions import NoRecipeDataError
from mealie.services.recipe.mealie_export import InvalidMealieExportError, parse_mealie_export
from mealie.services.recipe.recipe_data_service import (
    InvalidDomainError,
    NotAnImageError,
    RecipeDataService,
)
from mealie.services.scraper.recipe_bulk_scraper import RecipeBulkScraperService
from mealie.services.scraper.scraped_extras import ScrapedExtras, ScraperContext
from mealie.services.scraper.scraper import create_from_html
from mealie.services.scraper.scraper_strategies import (
    ForceTimeoutException,
    RecipeScraperOpenAI,
    RecipeScraperPackage,
)

from ._base import BaseRecipeController, JSONBytes

ASSET_ALLOWED_EXTENSIONS = {
    # image
    "avif",
    "bmp",
    "gif",
    "heic",
    "heif",
    "jpg",
    "jpeg",
    "png",
    "webp",
    # video
    "m4v",
    "mov",
    "mp4",
    "webm",
    # audio
    "m4a",
    "mp3",
    # document
    "docx",
    "md",
    "odt",
    "pdf",
    "rtf",
    "txt",
    # data
    "csv",
    "json",
}

# A downloaded asset is stored as-is rather than re-encoded, so the download needs its own
# ceiling. Matches the budget `openid_provider` uses for remotely-fetched profile images.
ASSET_MAX_DOWNLOAD_BYTES = 5 * 1024 * 1024


def asset_name_from_url(url: str) -> str:
    """Derives an asset name from a URL's filename, e.g. `.../pancakes.jpg?v=2` -> `pancakes`."""
    stem = PurePosixPath(unquote(urlparse(url).path)).stem

    # The name is slugified into the filename, so a stem that slugifies to nothing (an
    # extensionless URL, or one whose filename is entirely non-ASCII) needs a fallback.
    return stem if slugify(stem) else "image"


router = UserAPIRouter(prefix="/recipes", route_class=MealieCrudRoute)


@controller(router)
class RecipeController(BaseRecipeController):
    def _require_can_update(self, slug: str) -> None:
        """Checked before any download or disk write, which the later update check cannot undo."""
        if not self.service.can_update([slug]):
            raise forbidden("Permission Denied")

    de
... [22857 more characters]
````
</details>

**4. Bash** 
````
grep -n "def \|^class " mealie/services/recipe/recipe_service.py; sed -n '/def _pre_update_check/,$p' mealie/services/recipe/recipe_service.py; sed -n '/def can_update\b/,+40p;/def can_lock/,+20p' mealie/services/recipe/recipe_service.py
````
<details><summary>result, 16837 chars</summary>

````
55:class RecipeServiceBase(BaseService):
56:    def __init__(self, repos: AllRepositories, user: PrivateUser, household: HouseholdOut, translator: Translator):
76:class RecipeService(RecipeServiceBase):
77:    def _get_recipe(self, data: str | UUID, key: str | None = None) -> RecipeOut:
83:    def can_delete(self, recipe_slugs: list[str]) -> bool:
100:    def can_update(self, recipe_slugs: list[str]) -> bool:
149:    def can_lock_unlock(self, recipe: RecipeOut) -> bool:
152:    def check_assets(self, recipe: RecipeOut, original_slug: str) -> None:
171:    def delete_assets(self, recipe: RecipeOut) -> None:
176:    def _recipe_creation_factory(self, name: str, additional_attrs: dict | None = None) -> RecipeDraft:
193:    def get_one(self, slug_or_id: str | UUID) -> RecipeOut:
206:    def create_one(self, create_data: RecipeDraft | RecipeCreate) -> RecipeOut:
250:    def _transform_user_id(self, user_id: str) -> str:
258:    def _transform_category_or_tag(self, data: dict, repo: RepositoryGeneric) -> dict | None:
274:    def _transform_tool(self, data: dict) -> dict | None:
293:    def _transform_referenced_recipe(self, data: dict) -> dict | None:
305:    def _get_data_matcher(self) -> DataMatcher:
316:    def _reset_data_matcher(self) -> None:
320:    def _non_empty_str(value: Any) -> str | None:
325:    def _transform_food(self, data: dict[str, Any] | Any) -> dict[str, Any] | None:
355:    def _transform_unit(self, data: dict[str, Any] | Any) -> dict[str, Any] | None:
395:    def _process_recipe_data(self, key: str, data: list | dict | Any) -> Any:
441:    def _replace_taken_id(self, recipe: dict[str, Any]) -> dict[str, Any]:
460:    def _parse_uuid(value: Any) -> UUID | None:
468:    def clean_recipe_dict(self, recipe: dict[str, Any]) -> dict[str, Any]:
474:    def _apply_household_visibility(self, recipe: RecipeDraft) -> None:
487:    def create_from_mealie_export(
514:    def create_from_zip(self, archive: UploadFile, temp_path: Path) -> RecipeOut:
552:    def duplicate_one(self, old_slug_or_id: str | UUID, dup_data: RecipeDuplicate) -> RecipeOut:
561:        def replace_recipe_step(step: RecipeStep) -> RecipeStep:
568:        def copy_recipe_ingredient(ingredient: RecipeIngredient):
599:    def has_recursive_recipe_link(self, recipe: RecipeOut | RecipeDraft, path: set[str] | None = None):
630:    def _pre_update_check(self, slug_or_id: str | UUID, new_data: RecipeDraft) -> RecipeOut:
662:    def _validate_reassignment(self, recipe: RecipeOut, new_data:
... [14337 more characters]
````
</details>

**5. Bash** 
````
cat mealie/schema/recipe/recipe_ingredient.py | sed -n 1,460p
````
<details><summary>result, 14583 chars</summary>

````
from __future__ import annotations

import datetime
import enum
from enum import StrEnum
from fractions import Fraction
from typing import Any, ClassVar
from uuid import UUID, uuid4

from pydantic import UUID4, ConfigDict, Field, field_validator, model_validator
from sqlalchemy.orm import joinedload, selectinload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.recipe import IngredientFoodModel, IngredientFoodSubstitutionModel, IngredientUnitModel
from mealie.lang.locale_config import LocalePluralFoodHandling
from mealie.lang.providers import get_locale_context
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
from mealie.schema._mealie.types import NoneFloat
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.response.pagination import PaginationBase

INGREDIENT_QTY_PRECISION = 3
MAX_INGREDIENT_DENOMINATOR = 32

SUPERSCRIPT = dict(zip("1234567890", "¹²³⁴⁵⁶⁷⁸⁹⁰", strict=False))
SUBSCRIPT = dict(zip("1234567890", "₁₂₃₄₅₆₇₈₉₀", strict=False))


def display_fraction(fraction: Fraction):
    return (
        "".join([SUPERSCRIPT[c] for c in str(fraction.numerator)])
        + "/"
        + "".join([SUBSCRIPT[c] for c in str(fraction.denominator)])
    )


class StandardizedUnitType(StrEnum):
    """
    An arbitrary list of standardized units supported by unit conversions.
    The backend doesn't really care what standardized unit you use, as long as it's recognized,
    but defining them here keeps it consistant with the frontend.
    """

    # Imperial
    FLUID_OUNCE = "fluid_ounce"
    CUP = "cup"

    OUNCE = "ounce"
    POUND = "pound"

    # Metric
    MILLILITER = "milliliter"
    LITER = "liter"

    GRAM = "gram"
    KILOGRAM = "kilogram"


class UnitFoodBase(MealieModel):
    id: UUID4 | None = None
    name: str
    plural_name: str | None = None
    description: str = ""
    extras: dict | None = {}

    @field_validator("id", mode="before")
    def convert_empty_id_to_none(cls, v):
        # sometimes the frontend will give us an empty string instead of null, so we convert it to None,
        # otherwise Pydantic will try to convert it to a UUID and fail
        if not v:
            v = None

        return v

    @field_validator("description", mode="before")
    def convert_none_description_to_empty(cls, v):
        return "" if v is None else v

    @field_validator("extras", mode="before")
    def convert_extras_to_dict(cls,
... [12083 more characters]
````
</details>

**6. Bash** 
````
cat mealie/schema/recipe/request_helpers.py; sed -n 1,400p mealie/schema/recipe/recipe.py; cat mealie/db/models/recipe/ingredient.py; grep -n "def update\|def patch\|def _\|^class" -A3 mealie/repos/repository_recipes.py | head -80; sed -n '/def update(/,+40p' mealie/repos/repository_generic.py
````
<details><summary>result, 2189 chars</summary>

````
<persisted-output>
Output too large (48.9KB). Full output saved to: /root/.claude/projects/-work-mealie/98708f9b-31fd-40f4-83bc-6815b9d4c302/tool-results/bxl6rwh4y.txt

Preview (first 2KB):
from pydantic import BaseModel

# TODO: Should these exist?!?!?!?!?


class UpdateImageResponse(BaseModel):
    image: str


class RecipeDuplicate(BaseModel):
    name: str | None = None
from __future__ import annotations

import datetime
from numbers import Number
from pathlib import Path
from typing import Annotated, Any, ClassVar
from uuid import uuid4

from pydantic import UUID4, BaseModel, ConfigDict, Field, field_validator, model_validator
from pydantic_core.core_schema import ValidationInfo
from slugify import slugify
from sqlalchemy import Select, desc, func, or_, select, text, union
from sqlalchemy.orm import Session, joinedload, selectinload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.core.config import get_app_dirs
from mealie.core.exceptions import SlugError
from mealie.db.models.users.users import User
from mealie.schema._mealie import MealieModel, SearchType
from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
from mealie.schema.response.pagination import PaginationBase

from ...db.models.recipe import (
    RecipeComment,
    RecipeIngredientModel,
    RecipeIngredientSubstitutionModel,
    RecipeInstruction,
    RecipeModel,
)
from .recipe_asset import RecipeAsset
from .recipe_comments import RecipeCommentOut
from .recipe_notes import RecipeNote
from .recipe_nutrition import Nutrition
from .recipe_organizers import CategoryDraft, CategoryOut, TagDraft, TagOut, ToolDraft, ToolOut
from .recipe_settings import RecipeSettings
from .recipe_step import RecipeStep

app_dirs = get_app_dirs()


def create_recipe_slug(name: str, max_length: int = 250) -> str:
    """Generate a slug from a recipe name, truncating to a reasonable length.

    Args:
        name: The recipe name to create a slug from
        max_length: Maximum length for the slug (default: 250)

    Returns:
        A truncated slug string

    Raises:
        ValueError: If the name cannot be converted to a valid slug
    """
...
</persisted-output>
````
</details>

**7. Bash** 
````
cat mealie/db/models/recipe/recipe.py; cat mealie/db/models/_model_utils/auto_init.py; ls tests/integration_tests/user_recipe_tests; grep -rn "scale" mealie --include=*.py | head -30
````
<details><summary>result, 27122 chars</summary>

````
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
        # return one page, and recipes arriving in created_at order is the worst case for that sort.
        sa.Index("ix_recipes_group_id_created_at", "group_id", "created_at"),
    )

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    slug: FilterableColumn[str | None] = mapped_column(sa.String, index=True)

    # ID Relationships
    group_id: FilterableColumn[GUID] = mapped_column(GUID, sa.ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="recipes"
... [24622 more characters]
````
</details>

**8. Bash** 
````
cat mealie/db/models/recipe/ingredient.py | sed -n '/class RecipeIngredientModel/,$p'; cat mealie/repos/repository_recipes.py | sed -n 1,200p; sed -n '/def _query(/,+25p;/def update(/,+40p;/def patch(/,+20p' mealie/repos/repository_generic.py; sed -n 460,640p mealie/schema/recipe/recipe_ingredient.py; grep -n "display\|quantity\|servings\|yield\|class \|def loader\|def get_one" mealie/schema/recipe/recipe.py; sed -n 193,206p mealie/services/recipe/recipe_service.py; cat mealie/db/models/_model_base.py; cat tests/fixtures/fixture_users.py | grep -n "^def \|fixture" 
````
<details><summary>result, 29365 chars</summary>

````
class RecipeIngredientModel(SqlAlchemyBase, BaseMixins):
    __tablename__ = "recipes_ingredients"
    id: FilterableColumn[int] = mapped_column(Integer, primary_key=True)
    position: FilterableColumn[int | None] = mapped_column(Integer, index=True)
    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)

    title: FilterableColumn[str | None] = mapped_column(String)  # Section Header - Shows if Present
    note: FilterableColumn[str | None] = mapped_column(String)  # Force Show Text - Overrides Concat

    # Scaling Items
    unit_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("ingredient_units.id"), index=True)
    unit: Mapped[IngredientUnitModel | None] = orm.relationship(IngredientUnitModel, uselist=False)

    food_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("ingredient_foods.id"), index=True)
    food: Mapped[IngredientFoodModel | None] = orm.relationship(IngredientFoodModel, uselist=False)
    quantity: FilterableColumn[float | None] = mapped_column(Float)

    original_text: FilterableColumn[str | None] = mapped_column(String)

    reference_id: FilterableColumn[GUID | None] = mapped_column(GUID)  # Reference Links

    # Recipe Reference
    referenced_recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    referenced_recipe: Mapped[RecipeModel] = orm.relationship(
        "RecipeModel", back_populates="referenced_ingredients", foreign_keys=[referenced_recipe_id]
    )

    substitutions: Mapped[list[RecipeIngredientSubstitutionModel]] = orm.relationship(
        "RecipeIngredientSubstitutionModel",
        back_populates="ingredient",
        cascade="all, delete, delete-orphan",
        order_by="RecipeIngredientSubstitutionModel.position",
        collection_class=ordering_list("position"),
    )

    # Automatically updated by sqlalchemy event, do not write to this manually
    note_normalized: FilterableColumn[str | None] = mapped_column(String, index=True)
    original_text_normalized: FilterableColumn[str | None] = mapped_column(String, index=True)

    model_config = AutoInitOptions(
        exclude={
            "id",
            # substitutions are resolved explicitly, since auto_init creates rows it can't find
            "substitutions",
        }
    )

    def _set_substitutions(self, session: Session, group_id: GUID | None, substitutions: list[dict] | None) -> None:
        """
        Buil
... [26865 more characters]
````
</details>

**9. Bash** 
````
sed -n 1,200p tests/integration_tests/user_recipe_tests/test_recipe_owner.py; sed -n 1,80p tests/integration_tests/user_recipe_tests/test_recipe_cross_household.py; grep -rn "def recipes_slug\b\|def recipes_slug_duplicate" -A3 tests/utils/api_routes/__init__.py; grep -n "api_routes\|test-routes\|routes" dev/code-generation/main.py; ls dev/code-generation; grep -rn "scale\|RecipeLastMade\|class RecipeDuplicate" frontend/app/lib/api/types/recipe.ts | head; ls docs/docs
````
<details><summary>result, 12700 chars</summary>

````
from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.repos.repository_factory import AllRepositories
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_settings import RecipeSettings
from mealie.services.recipe.recipe_service import RecipeDataService
from tests import data
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def test_ownership_on_new_with_admin(api_client: TestClient, admin_user: TestUser):
    recipe_name = random_string()
    response = api_client.post(api_routes.recipes, json={"name": recipe_name}, headers=admin_user.token)
    assert response.status_code == 201

    recipe = api_client.get(api_routes.recipes + f"/{recipe_name}", headers=admin_user.token).json()

    assert recipe["userId"] == str(admin_user.user_id)
    assert recipe["groupId"] == str(admin_user.group_id)


def test_ownership_on_new_with_user(api_client: TestClient, g2_user: TestUser):
    recipe_name = random_string()
    response = api_client.post(api_routes.recipes, json={"name": recipe_name}, headers=g2_user.token)
    assert response.status_code == 201

    response = api_client.get(api_routes.recipes + f"/{recipe_name}", headers=g2_user.token)

    assert response.status_code == 200

    recipe = response.json()

    assert recipe["userId"] == str(g2_user.user_id)
    assert recipe["groupId"] == str(g2_user.group_id)


def test_get_all_only_includes_group_recipes(api_client: TestClient, unique_user: TestUser):
    for _ in range(5):
        recipe_name = random_string()
        response = api_client.post(api_routes.recipes, json={"name": recipe_name}, headers=unique_user.token)

    response = api_client.get(api_routes.recipes, headers=unique_user.token)

    assert response.status_code == 200

    recipes = response.json()["items"]

    assert len(recipes) == 5

    for recipe in recipes:
        assert recipe["groupId"] == str(unique_user.group_id)
        assert recipe["userId"] == str(unique_user.user_id)


def test_unique_slug_by_group(api_client: TestClient, unique_user: TestUser, g2_user: TestUser) -> None:
    create_data = {"name": random_string()}

    response = api_client.post(api_routes.recipes, json=create_data, headers=unique_user.token)
    assert response.status_code == 201

    response = api_client.post(api_routes.recipes, json=cr
... [10200 more characters]
````
</details>

**10. Bash** 
````
python3 - <<'EOF'
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, (p, old)
    open(p, "w").write(s.replace(old, new))

p = "mealie/schema/recipe/request_helpers.py"
sub(p, "from pydantic import BaseModel\n", "from pydantic import BaseModel, Field\n\nfrom mealie.schema._mealie import MealieModel\n")
sub(p, "class RecipeDuplicate(BaseModel):", "class RecipeScale(MealieModel):\n    factor: float = Field(gt=0, allow_inf_nan=False)\n\n\nclass RecipeDuplicate(BaseModel):")

p = "mealie/repos/repository_recipes.py"
sub(p, "import re as re\n", "import math\nimport re as re\n")
sub(p, "    def _delete_recipe(self,", '''    def scale(self, slug: str, factor: float) -> RecipeOut:
        """
        Multiplies the ingredient amounts, servings, and yield quantity of a recipe.

        The rows change in place. `update` rebuilds every ingredient from a schema, which rounds the amounts.

        Raises:
            OverflowError: a result is too large to store
        """
        recipe = self._query_one(slug, "slug")

        def multiply(value: float | None) -> float | None:
            if not value:
                return value

            result = value * factor
            if not math.isfinite(result):
                raise OverflowError("The factor makes an amount too large")

            return result

        servings = multiply(recipe.recipe_servings)
        yield_quantity = multiply(recipe.recipe_yield_quantity)
        quantities = [multiply(ingredient.quantity) for ingredient in recipe.recipe_ingredient]

        recipe.recipe_servings = servings
        recipe.recipe_yield_quantity = yield_quantity
        for ingredient, quantity in zip(recipe.recipe_ingredient, quantities, strict=True):
            ingredient.quantity = quantity
        recipe.date_updated = datetime.now(UTC)

        self.session.commit()
        return self.schema.model_validate(recipe)

    def _delete_recipe(self,''')

p = "mealie/services/recipe/recipe_service.py"
sub(p, "    def update_last_made(self,", '''    def scale(self, slug_or_id: str | UUID, factor: float) -> RecipeOut:
        recipe = self.get_one(slug_or_id)

        if not self.can_update([recipe.slug]):
            raise exceptions.PermissionDenied("You do not have permission to edit this recipe.")

        return self.group_recipes.scale(recipe.slug, factor)

    def update_last_made(self,''')

p = "mealie/routes/recipe/recipe_crud_routes.py"
sub(p, """    RecipeDuplicate,
""", """    RecipeDuplicate,
    RecipeScale,
""")
sub(p, '''    @router.put("/{slug}", response_model=RecipeOut)''', '''    @router.post("/{slug}/scale", response_model=RecipeOut)
    def scale_one(self, slug: str, data: RecipeScale):
        """
        Permanently multiplies the ingredient amounts, servings, and yield quantity of a recipe by a factor.
        Texts and ingredients without an amount do not change.
        """
        try:
            recipe = self.service.scale(slug, data.factor)
        exce
... [1029 more characters]
````
<details><summary>result, 2122 chars</summary>

````
    func()
    ~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 265, in main
    generate_typescript_types()
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 240, in generate_typescript_types
    subprocess.run(
    ~~~~~~~~~~~~~~^
        ["pnpm", "lint", "--fix", *(str(path) for path in out_paths)],
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        check=True,
        ^^^^^^^^^^^
        cwd=PROJECT_DIR / "frontend",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix']' returned non-zero exit status 1.
 M mealie/repos/repository_recipes.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/request_helpers.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/recipe/recipe_service.py
 mealie/repos/repository_recipes.py         | 35 +++++++++++++
 mealie/routes/recipe/recipe_crud_routes.py | 31 ++++++++++++
 mealie/schema/_mealie/__init__.py          |  8 +--
 mealie/schema/admin/__init__.py            | 16 +++---
 mealie/schema/group/__init__.py            | 12 ++---
 mealie/schema/household/__init__.py        | 50 +++++++++----------
 mealie/schema/openai/__init__.py           |  4 +-
 mealie/schema/recipe/__init__.py           | 79 +++++++++++++++---------------
 mealie/schema/recipe/request_helpers.py    |  8 ++-
 mealie/schema/response/__init__.py         | 16 +++---
 mealie/schema/user/__init__.py             | 14 +++---
 mealie/services/recipe/recipe_service.py   |  8 +++
 12 files changed, 181 insertions(+), 100 deletions(-)
````
</details>

**11. Bash** 
````
uv run --frozen ruff check --fix mealie/schema >/dev/null; uv run --frozen ruff format mealie/schema; git status --short; git diff mealie/schema/recipe/__init__.py; uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -5; git status --short; uv run --frozen python dev/code-generation/main.py types 2>&1 | head -30; git status --short; grep -rn "RecipeDuplicate\b" -B2 -A4 frontend/app/lib/api/types/
````
<details><summary>result, 7780 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
83 files left unchanged
 M mealie/repos/repository_recipes.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/request_helpers.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/recipe/recipe_service.py
diff --git a/mealie/schema/recipe/__init__.py b/mealie/schema/recipe/__init__.py
index 7c62bb0..d0692bd 100644
--- a/mealie/schema/recipe/__init__.py
+++ b/mealie/schema/recipe/__init__.py
@@ -107,10 +107,9 @@ from .recipe_timeline_events import (
     TimelineEventType,
 )
 from .recipe_tool import ToolWithRecipes
-from .request_helpers import RecipeDuplicate, UpdateImageResponse
+from .request_helpers import RecipeDuplicate, RecipeScale, UpdateImageResponse
 
 __all__ = [
-    "ToolWithRecipes",
     "RecipeTimelineEventCreate",
     "RecipeTimelineEventIn",
     "RecipeTimelineEventOut",
@@ -118,35 +117,16 @@ __all__ = [
     "RecipeTimelineEventUpdate",
     "TimelineEventImage",
     "TimelineEventType",
-    "RecipeAsset",
-    "RecipeSettings",
-    "RecipeShareTokenCreate",
-    "RecipeShareTokenOut",
-    "RecipeShareTokenSave",
-    "RecipeShareTokenSummary",
-    "RecipeDuplicate",
-    "UpdateImageResponse",
-    "RecipeNote",
+    "ToolWithRecipes",
     "CategoryWithRecipes",
     "TagWithRecipes",
-    "RecipeCommentCreate",
-    "RecipeCommentOut",
-    "RecipeCommentPagination",
-    "RecipeCommentSave",
-    "RecipeCommentUpdate",
-    "RecipeCommentUser",
-    "AssignCategories",
-    "AssignSettings",
-    "AssignTags",
-    "DeleteRecipes",
-    "ExportBase",
-    "ExportRecipes",
-    "ExportTypes",
+    "RecipeImageTypes",
     "IngredientReferences",
     "NoteReference",
     "RecipeStep",
-    "RecipeImageTypes",
-    "Nutrition",
+    "RecipeDuplicate",
+    "RecipeScale",
+    "UpdateImageResponse",
     "IngredientConfidence",
     "IngredientFoodAlias",
     "IngredientFoodAliasCreate",
@@ -176,23 +156,28 @@ __all__ = [
     "StandardizedUnitType",
     "SubstitutionBase",
     "UnitF
... [5280 more characters]
````
</details>

I'm running the repo's code generator now. It reorders many unrelated export lists here, so I'll keep only the `RecipeScale` additions.


**12. Bash** 
````
git checkout -q -- mealie/schema/*/__init__.py && python3 - <<'EOF'
p="mealie/schema/recipe/__init__.py"
s=open(p).read()
s=s.replace("import RecipeDuplicate, UpdateImageResponse","import RecipeDuplicate, RecipeScale, UpdateImageResponse")
s=s.replace('    "RecipeDuplicate",\n','    "RecipeDuplicate",\n    "RecipeScale",\n')
open(p,"w").write(s)
EOF
export PRODUCTION=false
uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -5; git status --short
uv run --frozen python dev/code-generation/main.py types 2>&1 | tail -5; git status --short; git diff --stat -- frontend; git diff frontend tests | head -80
````
<details><summary>result, 1809 chars</summary>

````
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
[12/25/26 20:08:19] INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
 M mealie/repos/repository_recipes.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/request_helpers.py
 M mealie/services/recipe/recipe_service.py
 M tests/utils/api_routes/__init__.py
    ^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix']' returned non-zero exit status 1.
 M mealie/repos/repository_recipes.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/request_helpers.py
 M mealie/services/recipe/recipe_service.py
 M tests/utils/api_routes/__init__.py
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..9cf9da1 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -609,6 +609,11 @@ def recipes_slug_last_made(slug):
     return f"{prefix}/recipes/{slug}/last-made"
 
 
+def recipes_slug_scale(slug):
+    """`/api/recipes/{slug}/scale`"""
+    return f"{prefix}/recipes/{slug}/scale"
+
+
 def recipes_timeline_events_item_id(item_id):
     """`/api/recipes/timeline/events/{item_id}`"""
     return f"{prefix}/recipes/timeline/events/{item_id}"
````
</details>

**13. Bash** 
````
export PRODUCTION=false; uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iE "error|warn|json2ts|recipe" | head -20; which json2ts pnpm node; sed -n 195,245p dev/code-generation/gen_ts_types.py; git status --short
````
<details><summary>result, 3902 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
                    ERROR    Module Error:                   gen_ts_types.py:237
/opt/pnpm/bin/pnpm
/opt/node22/bin/node
        return ".".join(path.relative_to(PROJECT_DIR).parts)

    schema_path = PROJECT_DIR / "mealie" / "schema"
    types_dir = PROJECT_DIR / "frontend" / "app" / "lib" / "api" / "types"

    ignore_dirs = ["__pycache__", "static", "_mealie"]

    skipped_files: list[Path] = []
    skipped_dirs: list[Path] = []
    failed_modules: list[Path] = []

    generator_inputs = []
    for module in schema_path.iterdir():
        if module.is_dir() and module.stem in ignore_dirs:
            skipped_dirs.append(module)
            continue

        if not module.is_dir() or not module.joinpath("__init__.py").is_file():
            skipped_files.append(module)
            continue

        ts_out_name = module.name.replace("_", "-") + ".ts"
        out_path = types_dir.joinpath(ts_o
... [1402 more characters]
````
</details>

The TypeScript step needs frontend packages that aren't installed. I'll try installing them so the types come from the generator instead of a hand edit.


**14. Bash** 
````
cd /work/mealie/frontend && timeout 280 pnpm install --frozen-lockfile 2>&1 | tail -15; git -C .. status --short
````
<details><summary>result, 387 chars</summary>

````
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Already up to date
Done in 541ms using pnpm v11.28.12
 M mealie/repos/repository_recipes.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/request_helpers.py
 M mealie/services/recipe/recipe_service.py
 M tests/utils/api_routes/__init__.py
````
</details>

**15. Bash** 
````
cd /work/mealie && ls frontend/node_modules/.bin | grep -E "json2ts|eslint|vue-tsc"; export PRODUCTION=false; PATH="$PWD/frontend/node_modules/.bin:$PATH" uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -vE "WARN" | tail -25; git status --short; git diff frontend
````
<details><summary>result, 1370 chars</summary>

````
eslint
eslint-config-prettier
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/main.py", line 59, in <module>
    main()
    ~~~~^^
  File "/work/mealie/dev/code-generation/main.py", line 55, in main
    func()
    ~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 265, in main
    generate_typescript_types()
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 240, in generate_typescript_types
    subprocess.run(
    ~~~~~~~~~~~~~~^
        ["pnpm", "lint", "--fix", *(str(path) for path in out_paths)],
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        check=True,
        ^^^^^^^^^^^
        cwd=PROJECT_DIR / "frontend",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix']' returned non-zero exit status 1.
 M mealie/repos/repository_recipes.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/request_helpers.py
 M mealie/services/recipe/recipe_service.py
 M tests/utils/api_routes/__init__.py
````
</details>

`json2ts` isn't available, so the TypeScript types can't be generated here. I won't hand-edit them, and I'll report this. Next, the tests.


**16. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Schema export codegen** (minor): ran `dev/code-generation/main.py schema`. It reordered `__all__` in nine unrelated `__init__.py` files. I wanted a diff for the new class only. I restored the files and added the `RecipeScale` lines by hand.
- **Codegen environment** (minor): the `types` and `routes` steps failed with `PRODUCTION Field required`. The mise task sets this variable, but mise is not available. I set `PRODUCTION=false`, and `routes` then worked.
- **TypeScript types** (minor): the `types` step needs `json2ts` and frontend packages that are not installed. `pnpm install --frozen-lockfile` said "Already up to date" (pnpm 11 here, the project wants 12), but `json2ts` stayed absent. I did not edit `frontend/app/lib/api/types/` by hand. `RecipeScale` is missing from `recipe.ts` until someone runs `mise run dev:generate`.
EOF
cat > /work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_scale.py <<'EOF'
import pytest
from fastapi.testclient import TestClient

from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_recipe(api_client: TestClient, user: TestUser, **data) -> dict:
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.patch(api_routes.recipes_slug(slug), json=data, headers=user.token)
    assert response.status_code == 200
    return response.json()


def get_recipe(api_client: TestClient, user: TestUser, slug: str) -> dict:
    response = api_client.get(api_routes.recipes_slug(slug), headers=user.token)
    assert response.status_code == 200
    return response.json()


def test_scale_recipe(api_client: TestClient, unique_user: TestUser):
    recipe = create_recipe(
        api_client,
        unique_user,
        description="Serves 4",
        recipeServings=4,
        recipeYieldQuantity=12,
        recipeYield="12 pancakes",
        recipeIngredient=[
            {"title": "Batter", "quantity": 200, "note": "flour", "originalText": "200 g flour"},
            {"quantity": 0.5, "note": "milk"},
            {"quantity": 0, "note": "salt"},
            {"quantity": None, "note": "butter for 2 pans"},
        ],
        recipeInstructions=[{"text": "Fry 4 pancakes at a time."}],
    )

    response = api_client.post(
        api_routes.recipes_slug_scale(recipe["slug"]), json={"factor": 1.5}, headers=unique_user.token
    )
    assert response.status_code == 200
    scaled = response.json()

    assert scaled == get_recipe(api_client, unique_user, recipe["slug"])
    assert scaled["recipeServings"] == 6
    assert scaled["recipeYieldQuantity"] == 18
    assert [i["quantity"] for i in scaled["recipeIngredient"]] == [300, 0.75, 0, None]

    for key in ["name", "slug", "description", "recipeYield", "recipeInstruction
... [3363 more characters]
````
<details><summary>result, 3422 chars</summary>

````
            recipeInstructions=[{"text": "Fry 4 pancakes at a time."}],
        )
    
        response = api_client.post(
            api_routes.recipes_slug_scale(recipe["slug"]), json={"factor": 1.5}, headers=unique_user.token
        )
        assert response.status_code == 200
        scaled = response.json()
    
>       assert scaled == get_recipe(api_client, unique_user, recipe["slug"])
E       AssertionError: assert {'id': 'f40a0...067275e', ...} == {'id': 'f40a0...067275e', ...}
E         
E         Omitting 33 identical items, use -vv to show
E         Differing items:
E         {'recipeIngredient': [{'quantity': 300.0, 'unit': None, 'food': None, 'referencedRecipe': None, ...}, {'quantity': 0.7...: None, 'referencedRecipe': None, ...}, {'quantity': None, 'unit': None, 'food': None, 'referencedRecipe': None, ...}]} != {'recipeIngredient': [{'quantity': 300.0, 'unit': None, 'food': None, 'referencedRecipe': None, ...}, {'quantity': 0.7...: None, 'referencedRecipe': None, ...}, {'quantity': None, 'unit': None, 'food': None, 'referencedRecipe': None, ...}]}
E         Use -v to get more diff

tests/integration_tests/user_recipe_tests/test_recipe_scale.py:48: AssertionError
---------------------------- Captured stdout setup -----------------------------
[INFO|registration_service|L112] 2026-12-25T20:09:09: Registering user l3agulfw16
[INFO|_client|L1085] 2026-12-25T20:09:09: HTTP Request: POST http://testserver/api/users/register "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-25T20:09:09: HTTP Request: POST http://testserver/api/auth/token "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-25T20:09:09: HTTP Request: GET http://testserver/api/users/self "HTTP/1.1 200 OK"
------------------------------ Captured log setup ------------------------------
INFO     root:registration_service.py:112 Registering user l3agulfw16
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/users/register "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/auth/token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: GET http://testserver/api/users/self "HTTP/1.1 200 OK"
----------------------------- Captured stdout call -----------------------------
[INFO|_client|L1085] 2026-12-25T20:09:10: HTTP Request: POST http://testserver/api/recipes "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-25T20:09:10: HTTP Request: PATCH http://testserver/api/recipes/se8izc7sup "HTTP/1.1 200 OK"
[INFO|_client
... [922 more characters]
````
</details>

**17. Bash** 
````
export PRODUCTION=false; sed -i 's/    assert scaled == get_recipe(api_client, unique_user, recipe\["slug"\])/    stored = get_recipe(api_client, unique_user, recipe["slug"])\n    for a, b in zip(scaled["recipeIngredient"], stored["recipeIngredient"], strict=True):\n        print({k: (a[k], b[k]) for k in a if a[k] != b[k]})\n&/' tests/integration_tests/user_recipe_tests/test_recipe_scale.py; uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py -q 2>&1 | grep -E "^\{|passed|failed|FAILED"
````
<details><summary>result, 480 chars</summary>

````
{'referenceId': ('a04d5da0-2de3-4b73-aa4e-24b4f01c592e', '726e2d09-bcf9-4015-b66a-091c1aa72d5d')}
{'referenceId': ('ef58e29f-7e66-46f8-84af-7905965a5ed7', 'b9f36f38-c4e7-42d3-9771-37ab1e5313b4')}
{'referenceId': ('70818397-94d6-488f-baf2-1c07c4962672', 'b709f13f-e046-4b01-9cbb-cae64401b219')}
{'referenceId': ('ca89b6f8-74d1-42e5-8071-17ea445013e2', '83109dfa-b74c-4615-9385-3ba510050d55')}
FAILED tests/integration_tests/user_recipe_tests/test_recipe_scale.py::test_scale_recipe
````
</details>

The only mismatch is `referenceId`. A PATCH that omits it stores null, so each read invents a new ID. That behaviour predates my change, so the test will send explicit IDs.


**18. Bash** 
````
export PRODUCTION=false; python3 - <<'EOF'
p="tests/integration_tests/user_recipe_tests/test_recipe_scale.py"
s=open(p).read()
a=s.index("    stored = get_recipe"); b=s.index("    assert scaled == get_recipe")
s=s[:a]+s[b:]
s=s.replace('import pytest\n','from uuid import uuid4\n\nimport pytest\n')
s=s.replace('''            {"title": "Batter",''','''            {"referenceId": str(uuid4()), "title": "Batter",''')
for q in ['{"quantity": 0.5,','{"quantity": 0, "note": "salt"','{"quantity": None,']:
    s=s.replace("            "+q, '            {"referenceId": str(uuid4()), '+q[1:])
open(p,"w").write(s)
EOF
cat >> /work/handoff/worklog.md <<'EOF'
- **Ingredient `referenceId`** (minor): `PATCH /api/recipes/{slug}` with ingredients that have no `referenceId` stores null. Each read then returns a new random ID, and my response comparison failed. I wanted stable IDs. The test now sends explicit IDs. I did not change this behavior.
EOF
uv run --frozen ruff format mealie tests/integration_tests/user_recipe_tests/test_recipe_scale.py; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5
uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/user_recipe_tests/test_recipe_owner.py tests/integration_tests/user_recipe_tests/test_recipe_ingredients.py -n 3 -q 2>&1 | grep -E "passed|failed|FAILED|^E " | tail -20; git status --short; git diff --stat
````
<details><summary>result, 1256 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 490 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 490 source files
 M mealie/repos/repository_recipes.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/request_helpers.py
 M mealie/services/recipe/recipe_service.py
 M tests/utils/api_routes/__init__.py
?? tests/integration_tests/user_recipe_tests/test_recipe_scale.py
 mealie/repos/repository_recipes.py         | 35 ++++++++++++++++++++++++++++++
 mealie/routes/recipe/recipe_crud_routes.py | 31 ++++++++++++++++++++++++++
 mealie/schema/recipe/__init__.py           |  3 ++-
 mealie/schema/recipe/request_helpers.py    |  8 ++++++-
 mealie/services/recipe/recipe_service.py   |  8 +++++++
 tests/utils/api_routes/__init__.py         |  5 +++++
 6 files changed, 88 insertions(+), 2 deletions(-)
````
</details>

**19. Bash** 
````
export PRODUCTION=false; uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/user_recipe_tests/test_recipe_owner.py tests/integration_tests/user_recipe_tests/test_recipe_ingredients.py -n 3 -p no:cacheprovider 2>&1 | tail -15
````
<details><summary>result, 1704 chars</summary>

````
[INFO|migration|L611] 2026-12-25T20:10:24: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T20:10:24: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T20:10:24: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T20:10:24: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T20:10:24: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T20:10:24: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-25T20:10:24: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-25T20:10:24: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-25T20:10:24: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-25T20:10:24: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-25T20:10:24: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-25T20:10:24: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2026-12-25T20:10:24: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T20:10:24: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T20:10:24: Generating Default User
````
</details>

**20. Bash** 
````
export PRODUCTION=false; out=$(uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/user_recipe_tests/test_recipe_owner.py tests/integration_tests/user_recipe_tests/test_recipe_ingredients.py -n 3 2>&1); echo "exit=$?"; printf '%s\n' "$out" | grep -E "[0-9]+ (passed|failed)|^FAILED|^ERROR|INTERNALERROR|unrecognized|workers|created:" | head -30
````
<details><summary>result, 28 chars</summary>

````
exit=0
1354 passed in 46.92s
````
</details>

**21. Bash** 
````
git add -A && git status --short && git commit -q -F - <<'EOF'
feat: scale a recipe permanently

Add `POST /api/recipes/{slug}/scale`. The endpoint multiplies the ingredient amounts, the servings, and the yield quantity by `factor`.

The repository changes the rows in place. A full update rebuilds each ingredient and rounds each amount.

The endpoint refuses a factor that makes an amount too large to store.

The TypeScript types do not contain `RecipeScale` yet. Run `mise run dev:generate` to add it.
EOF
git status --short; git log --stat --oneline -1
````
<details><summary>result, 855 chars</summary>

````
M  mealie/repos/repository_recipes.py
M  mealie/routes/recipe/recipe_crud_routes.py
M  mealie/schema/recipe/__init__.py
M  mealie/schema/recipe/request_helpers.py
M  mealie/services/recipe/recipe_service.py
A  tests/integration_tests/user_recipe_tests/test_recipe_scale.py
M  tests/utils/api_routes/__init__.py
de8a60a feat: scale a recipe permanently
 mealie/repos/repository_recipes.py                 |  35 ++++++
 mealie/routes/recipe/recipe_crud_routes.py         |  31 +++++
 mealie/schema/recipe/__init__.py                   |   3 +-
 mealie/schema/recipe/request_helpers.py            |   8 +-
 mealie/services/recipe/recipe_service.py           |   8 ++
 .../user_recipe_tests/test_recipe_scale.py         | 136 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 7 files changed, 224 insertions(+), 2 deletions(-)
````
</details>

I added `POST /api/recipes/{slug}/scale` and committed it as one commit, `de8a60a`. It multiplies all ingredient amounts, `recipeServings` and `recipeYieldQuantity` by `factor`, saves the recipe and returns it. A factor of zero or less gives 422, no edit permission gives 403, and a missing recipe gives 404.

**Decisions I made for you**
- **Permissions:** the same rule as editing a recipe, so a locked recipe can only be scaled by its owner or an admin. A recipe in another group gives 404.
- **Absurd factors:** `Infinity`, `NaN`, and factors so large the result can't be stored also give 422, so a recipe can't be left broken.
- **What stays the same:** all texts, including the yield text ("12 pancakes" stays even when the number becomes 18), and nutrition values. The displayed ingredient line is built from the amount, so it shows the new number.
- **Sub-recipes:** an ingredient that points to another recipe has its amount scaled, but the other recipe isn't changed.
- **Meal plans and shopping lists:** I didn't adjust them. A meal plan that already scales this recipe by 1.5 would now apply that on top of the new amounts.
- **Notifications:** scaling sends the usual "recipe updated" event.

**Checks**
- **Tests:** the new scale tests and the existing recipe CRUD, owner and ingredient tests passed (1354 passed). I didn't run the full suite.
- **Lint and types:** `ruff format`, `ruff check` and `mypy mealie` are clean.
- **Frontend checks:** not run, since this is backend only.

**Still to do:** run `mise run dev:generate` to add `RecipeScale` to the TypeScript types. The tool it needs, `json2ts`, isn't available here, and those files shouldn't be edited by hand.

**Noticed, not changed:** if a `PATCH` sends ingredients without a `referenceId`, every later read returns a different random ID for them. It's worth a separate fix. The work log at `/work/handoff/worklog.md` records this and the code generator problems.
