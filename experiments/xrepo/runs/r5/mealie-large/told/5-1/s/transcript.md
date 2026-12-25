# 5-1 / s


**1. Bash** 
````
git status && git log --oneline | head -5 && ls mealie/routes/households mealie/schema/household mealie/db/models/household mealie/repos tests/integration_tests/user_household_tests mealie/services/household_services; cat CONTRIBUTING.md; cat /work/handoff/worklog.md
````
<details><summary>result (error), 7397 chars</summary>

````
Exit code 1
On branch main
nothing to commit, working tree clean
47d78ed Initial commit
mealie/db/models/household:
__init__.py
cookbook.py
events.py
household.py
household_to_recipe.py
invite_tokens.py
mealplan.py
preferences.py
recipe_action.py
shopping_list.py
webhooks.py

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

mealie/routes/households:
__init__.py
controller_cookbooks.py
controller_group_notifications.py
controller_group_recipe_actions.py
controller_household_self_service.py
controller_invitations.py
controller_mealplan.py
controller_mealplan_ical.py
controller_mealplan_rules.py
controller_shopping_lists.py
controller_webhooks.py

mealie/schema/household:
__init__.py
group_events.py
group_recipe_action.py
group_shopping_list.py
household.py
household_permissions.py
household_preferences.py
household_statistics.py
invite_token.py
webhook.py

mealie/services/household_services:
__init__.py
household_service.py
mealplan_ical_service.py
shopping_lists.py

tests/integration_tests/user_household_tests:
test_group_cookbooks.py
test_group_invitation.py
test_group_mealplan.py
test_group_mealplan_copy.py
test_group_mealplan_ical.py
test_group_mealplan_rules.py
test_group_notifications.py
test_group_recipe_actions.py
test_group_shopping_list_items.py
test_group_shopping_lists.py
test_group_webhooks.py
test_household_perferences.py
test_household_permissions.py
test_household_self_service.py
test_organize_permissions.py
test_shopping_list_labels.py
test_tenant_fields_on_update.py
# Contributing to Mealie

[Please Join the Discord](https://discord.gg/QuStdQGSGK). We are building a community of developers working on the project.

## We Develop with GitHub
We use GitHub to host code, to track issues and feature requests, as well as accept pull requests.

## We Use [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow), So All Code Changes Happen Through Pull Requests
Pull requests are the best way to propose changes to the codebase (we use [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow)). We actively welcome your pull requests:

1. Fork the repo and creat
... [4897 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/households/__init__.py mealie/routes/_base/base_controllers.py mealie/routes/_base/mixins.py; grep -rn "can_manage_household\|can_manage\b" mealie --include=*.py | head -40; grep -rn "createdBy\|created_by" mealie --include=*.py | head -30
````
<details><summary>result, 15891 chars</summary>

````
from fastapi import APIRouter

from . import (
    controller_cookbooks,
    controller_group_notifications,
    controller_group_recipe_actions,
    controller_household_self_service,
    controller_invitations,
    controller_mealplan,
    controller_mealplan_ical,
    controller_mealplan_rules,
    controller_shopping_lists,
    controller_webhooks,
)

router = APIRouter()

router.include_router(controller_cookbooks.router)
router.include_router(controller_group_notifications.router)
router.include_router(controller_group_recipe_actions.router)
router.include_router(controller_household_self_service.router)
router.include_router(controller_invitations.router)
router.include_router(controller_shopping_lists.router)
router.include_router(controller_shopping_lists.item_router)
router.include_router(controller_webhooks.router)

# mealplan_rules and mealplan_ical must be added before mealplan due to the way the routes are defined
router.include_router(controller_mealplan_rules.router)
router.include_router(controller_mealplan_ical.router)
router.include_router(controller_mealplan_ical.public_router)
router.include_router(controller_mealplan.router)
from abc import ABC
from logging import Logger

from fastapi import Depends, HTTPException
from pydantic import UUID4, ConfigDict
from sqlalchemy.orm import Session

from mealie.core.config import get_app_dirs, get_app_settings
from mealie.core.dependencies.dependencies import (
    get_admin_user,
    get_current_user,
    get_integration_id,
    get_public_group,
)
from mealie.core.exceptions import mealie_registered_exceptions
from mealie.core.root_logger import get_logger
from mealie.core.settings.directories import AppDirectories
from mealie.core.settings.settings import AppSettings
from mealie.db.db_setup import generate_session
from mealie.lang import get_locale_config, get_locale_provider
from mealie.lang.locale_config import LocaleConfig
from mealie.lang.providers import Translator
from mealie.repos._utils import NOT_SET, NotSet
from mealie.repos.all_repositories import AllRepositories, get_repositories
from mealie.schema.household.household import HouseholdOut
from mealie.schema.user.user import GroupOut, PrivateUser
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventDocumentDataBase, EventTypes


class _BaseController(ABC):  # noqa: B024
    session: Session = Depends(generate_session)
    translator: Translator 
... [13391 more characters]
````
</details>

**3. Bash** 
````
cat mealie/routes/_base/permissions.py mealie/routes/households/controller_webhooks.py mealie/routes/households/controller_cookbooks.py mealie/schema/household/webhook.py; cat mealie/db/models/household/household.py mealie/db/models/household/events.py mealie/db/models/household/__init__.py mealie/db/models/_model_base.py mealie/db/models/_model_utils/auto_init.py; cat mealie/schema/_mealie/mealie_model.py
````
<details><summary>result, 2158 chars</summary>

````
<persisted-output>
Output too large (40.9KB). Full output saved to: /root/.claude/projects/-work-mealie/2c50046b-faed-4cb8-ad08-727beddcc741/tool-results/b5zw896uu.txt

Preview (first 2KB):
from collections.abc import Callable
from enum import StrEnum
from typing import Any

from fastapi import Depends, HTTPException, status

from mealie.core.dependencies import get_current_user
from mealie.lang.providers import Translator, get_locale_provider
from mealie.schema.response import ErrorResponse
from mealie.schema.user.user import PrivateUser


class Perm(StrEnum):
    """
    A permission a route can require. The prefix names the scope the user flag applies to.
    `ANY_VALID_USER` marks a route as open to any signed-in user on purpose.
    """

    ANY_VALID_USER = "any_valid_user"
    GROUP_ORGANIZE = "group:organize"
    GROUP_MANAGE = "group:manage"
    GROUP_INVITE = "group:invite"
    HOUSEHOLD_MANAGE = "household:manage"


_GRANTED_BY: dict[Perm, Callable[[PrivateUser], bool]] = {
    Perm.ANY_VALID_USER: lambda _: True,
    Perm.GROUP_ORGANIZE: lambda user: user.can_organize,
    Perm.GROUP_MANAGE: lambda user: user.can_manage,
    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
    Perm.GROUP_INVITE: lambda user: user.can_invite,
}


def _error(status_code: int, message: str | None) -> HTTPException:
    # The frontend shows `detail.message` as a toast, so a message is only sent when one is given.
    if message is None:
        return HTTPException(status_code)
    return HTTPException(status_code, detail=ErrorResponse.respond(message=message))


def forbidden(message: str | None = None) -> HTTPException:
    """The caller can see the resource but may not perform the action."""
    return _error(status.HTTP_403_FORBIDDEN, message)


def not_found(message: str | None = None) -> HTTPException:
    """The caller cannot see the resource. Use it for missing and inaccessible resources alike."""
    return _error(status.HTTP_404_NOT_FOUND, message)


class RequirePermission:
    """
    Route dependency that answers 403 unless the current user holds `perm`. The instance stays on the
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/repos/repository_generic.py; grep -n "Household\|class \|def webhooks\|group_recipe\|def household_id\|cached_property" mealie/repos/repository_factory.py | head -80; ls mealie/alembic/versions | tail -5; ls mealie/db/models/_model_utils
````
<details><summary>result, 26223 chars</summary>

````
from __future__ import annotations

import random
from collections.abc import Iterable
from datetime import UTC, datetime
from math import ceil
from typing import Any

from fastapi import HTTPException
from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, Select, case, delete, func, inspect, nulls_first, nulls_last, select
from sqlalchemy.orm.session import Session

from mealie.core.root_logger import get_logger
from mealie.db.models._model_base import SqlAlchemyBase
from mealie.schema._mealie import MealieModel
from mealie.schema.response.pagination import (
    OrderByNullPosition,
    OrderDirection,
    PaginationBase,
    PaginationQuery,
    RequestQuery,
)
from mealie.schema.response.query_search import SearchFilter
from mealie.services.query_filter.builder import NonFilterableValueError, QueryFilterBuilder

from ._utils import NotSet


class RepositoryGeneric[Schema: MealieModel, Model: SqlAlchemyBase]:
    """A Generic BaseAccess Model method to perform common operations on the database

    Args:
        Schema: Represents the Pydantic Model
        Model: Represents the SqlAlchemyModel Model

    Subclasses that coerce their own input (to set slugs, owners and so on) narrow the
    accepted input of create, update and patch to their own schema. Those overrides
    carry `# type: ignore[override]` on purpose.
    """

    session: Session

    _group_id: UUID4 | None = None
    _household_id: UUID4 | None = None

    def __init__(
        self,
        session: Session,
        primary_key: str,
        sql_model: type[Model],
        schema: type[Schema],
    ) -> None:
        self.session = session
        self.primary_key = primary_key
        self.model = sql_model
        self.schema = schema

        self.logger = get_logger()

    @property
    def group_id(self) -> UUID4 | None:
        return self._group_id

    @property
    def household_id(self) -> UUID4 | None:
        return self._household_id

    @property
    def column_aliases(self) -> dict[str, ColumnElement]:
        return {}

    def _random_seed(self) -> str:
        return str(datetime.now(tz=UTC))

    def _log_exception(self, e: Exception) -> None:
        self.logger.error(f"Error processing query for Repo model={self.model.__name__} schema={self.schema.__name__}")
        self.logger.error(e)

    def _query(self, override_schema: type[MealieModel] | None = None, with_options=True):
        q = select(self.model)
        if with_options:
        
... [23723 more characters]
````
</details>

**5. Bash** 
````
grep -rn "max_length\|timedelta(days\|expires_at\|expiresAt\|UserSummary\|full_name\|createdBy\|UserOut\b" mealie/schema mealie/db/models | head -60; cat mealie/schema/recipe/recipe_share_token.py; sed -n 1,60p mealie/schema/recipe/recipe_comments.py; grep -rn "def \(utcnow\|get_utc\)\|datetime.now\|date.today\|NaiveDateTime\|tz_offset\|timezone" mealie --include=*.py | grep -v alembic | head -30
````
<details><summary>result, 9767 chars</summary>

````
mealie/schema/recipe/recipe_comments.py:18:    full_name: str | None = None
mealie/schema/recipe/recipe_share_token.py:14:def defaut_expires_at_time() -> datetime:
mealie/schema/recipe/recipe_share_token.py:15:    return datetime.now(UTC) + timedelta(days=30)
mealie/schema/recipe/recipe_share_token.py:20:    expires_at: datetime = Field(default_factory=defaut_expires_at_time)
mealie/schema/recipe/recipe_share_token.py:24:        return self.expires_at < datetime.now(UTC)
mealie/schema/recipe/recipe.py:41:def create_recipe_slug(name: str, max_length: int = 250) -> str:
mealie/schema/recipe/recipe.py:46:        max_length: Maximum length for the slug (default: 250)
mealie/schema/recipe/recipe.py:57:    if len(generated_slug) > max_length:
mealie/schema/recipe/recipe.py:58:        generated_slug = generated_slug[:max_length]
mealie/schema/group/ai_providers.py:135:    content: str = Field(..., max_length=20000)
mealie/schema/household/household.py:70:class HouseholdUserSummary(MealieOutModel):
mealie/schema/household/household.py:72:    full_name: str
mealie/schema/household/household.py:78:    users: list[HouseholdUserSummary] | None = None
mealie/schema/household/__init__.py:58:    HouseholdUserSummary,
mealie/schema/household/__init__.py:125:    "HouseholdUserSummary",
mealie/schema/user/registration.py:16:    full_name: Annotated[str, StringConstraints(strip_whitespace=True)]
mealie/schema/user/user.py:117:    full_name: str | None = None
mealie/schema/user/user.py:171:    full_name: str
mealie/schema/user/user.py:175:class UserOut(UserBase, MealieOutModel):
mealie/schema/user/user.py:196:class UserSummary(MealieOutModel):
mealie/schema/user/user.py:201:    full_name: str
mealie/schema/user/user.py:206:    items: list[UserOut]
mealie/schema/user/user.py:209:class PrivateUser(UserOut):
mealie/schema/user/user.py:233:        lockout_expires_at = self.locked_at + timedelta(hours=get_app_settings().SECURITY_USER_LOCKOUT_TIME)
mealie/schema/user/user.py:234:        return lockout_expires_at > datetime.now(UTC)
mealie/schema/user/user.py:261:    users: list[UserSummary] | None = None
mealie/schema/user/__init__.py:29:    UserOut,
mealie/schema/user/__init__.py:36:    UserSummary,
mealie/schema/user/__init__.py:72:    "UserOut",
mealie/schema/user/__init__.py:79:    "UserSummary",
mealie/schema/meal_plan/new_meal.py:30:WEEK_ENTRY_LENGTH = timedelta(days=6)
mealie/schema/meal_plan/new_meal.py:83:        if length >= timedelta(days=MAX_COPY_RANGE_DAYS):
mealie/db/
... [7267 more characters]
````
</details>

**6. Bash** 
````
sed -n 1,80p tests/integration_tests/user_household_tests/test_group_webhooks.py; cat tests/fixtures/fixture_users.py | head -150; ls tests/utils tests/fixtures; grep -n "households" tests/utils/api_routes/__init__.py | head; cat dev/code-generation/main.py; grep -n -A8 '"dev:generate\|py:migrate\|py:check\|py:lint\|py:mypy\|py:format' mise.toml
````
<details><summary>result, 12940 chars</summary>

````
from datetime import UTC, datetime

import pytest
from fastapi.testclient import TestClient

from mealie.schema.household.webhook import WebhookOut
from mealie.services.scheduler.tasks.post_webhooks import post_test_webhook
from tests.utils import api_routes, assert_deserialize, jsonify
from tests.utils.fixture_schemas import TestUser


@pytest.fixture()
def webhook_data():
    return {
        "enabled": True,
        "name": "Test-Name",
        "url": "https://my-fake-url.com",
        "time": "00:00",
        "scheduledTime": datetime.now(UTC),
    }


def test_create_webhook(api_client: TestClient, unique_user: TestUser, webhook_data):
    response = api_client.post(
        api_routes.households_webhooks,
        json=jsonify(webhook_data),
        headers=unique_user.token,
    )
    assert response.status_code == 201


def test_read_webhook(api_client: TestClient, unique_user: TestUser, webhook_data):
    response = api_client.post(
        api_routes.households_webhooks,
        json=jsonify(webhook_data),
        headers=unique_user.token,
    )
    item_id = response.json()["id"]

    response = api_client.get(api_routes.households_webhooks_item_id(item_id), headers=unique_user.token)
    webhook = assert_deserialize(response, 200)

    assert webhook["id"] == item_id
    assert webhook["name"] == webhook_data["name"]
    assert webhook["url"] == webhook_data["url"]
    assert webhook["scheduledTime"] == str(webhook_data["scheduledTime"].astimezone(UTC).time())
    assert webhook["enabled"] == webhook_data["enabled"]


def test_update_webhook(api_client: TestClient, webhook_data, unique_user: TestUser):
    response = api_client.post(
        api_routes.households_webhooks,
        json=jsonify(webhook_data),
        headers=unique_user.token,
    )
    item_dict = assert_deserialize(response, 201)
    item_id = item_dict["id"]

    webhook_data["name"] = "My New Name"
    webhook_data["url"] = "https://my-new-fake-url.com"
    webhook_data["enabled"] = False

    response = api_client.put(
        api_routes.households_webhooks_item_id(item_id),
        json=jsonify(webhook_data),
        headers=unique_user.token,
    )
    updated_webhook = assert_deserialize(response, 200)

    assert updated_webhook["name"] == webhook_data["name"]
    assert updated_webhook["url"] == webhook_data["url"]
    assert updated_webhook["enabled"] == webhook_data["enabled"]


def test_delete_webhook(api_client: TestClient, webhook_data, unique_user: TestUser):
   
... [10440 more characters]
````
</details>

**7. Bash** 
````
cat mealie/routes/_base/permissions.py | sed -n 60,250p; cat mealie/routes/households/controller_cookbooks.py
````
<details><summary>result, 7155 chars</summary>

````
    def __call__(
        self,
        user: PrivateUser = Depends(get_current_user),
        translator: Translator = Depends(get_locale_provider),
    ) -> None:
        if not _GRANTED_BY[self.perm](user):
            raise forbidden(translator.t("exceptions.permission-denied"))


def require(perm: Perm) -> Any:
    """Declare the permission a route needs: `@router.post("", dependencies=[require(Perm.GROUP_ORGANIZE)])`."""
    return Depends(RequirePermission(perm))
from collections import defaultdict
from functools import cached_property
from uuid import UUID

from fastapi import APIRouter, Depends
from pydantic import UUID4
from starlette.responses import FileResponse

from mealie.core.exceptions import mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.routes._base import BaseCrudController, controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.pdf import pdf_file_response
from mealie.routes._base.permissions import not_found
from mealie.routes._base.routers import MealieCrudRoute
from mealie.schema import mapper
from mealie.schema.cookbook import CookBookCreate, CookBookOut, CookBookSave, CookBookUpdate
from mealie.schema.cookbook.cookbook import CookBookPagination
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.event_bus_service.event_types import (
    EventCookbookBulkData,
    EventCookbookData,
    EventOperation,
    EventTypes,
)
from mealie.services.recipe.recipe_pdf_service import RecipePdfRenderer, render_cookbook_pdf

router = APIRouter(prefix="/households/cookbooks", tags=["Households: Cookbooks"], route_class=MealieCrudRoute)


@controller(router)
class GroupCookbookController(BaseCrudController):
    @cached_property
    def cookbooks(self):
        return self.repos.cookbooks

    @cached_property
    def group_cookbooks(self):
        return get_repositories(self.session, group_id=self.group_id, household_id=None).cookbooks

    def registered_exceptions(self, ex: type[Exception]) -> str:
        registered = {
            **mealie_registered_exceptions(self.translator),
        }
        return registered.get(ex, self.t("generic.server-error"))

    @cached_property
    def mixins(self):
        return HttpRepo[CookBookCreate, CookBookOut, CookBookUpdate](
            self.cookbooks,
            self.logger,
            self.registered_exceptions,
        )

    @router.get("", response_model=CookBookPagination)
    def
... [4655 more characters]
````
</details>

**8. Bash** 
````
cat mealie/db/models/household/household.py mealie/db/models/household/events.py mealie/db/models/household/__init__.py mealie/db/models/_model_base.py mealie/db/models/_model_utils/datetime.py
````
<details><summary>result, 11967 chars</summary>

````
from typing import TYPE_CHECKING

import sqlalchemy as sa
import sqlalchemy.orm as orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import AutoInitOptions, auto_init
from .._model_utils.guid import GUID
from ..recipe.ingredient import households_to_ingredient_foods
from ..recipe.tool import households_to_tools
from .household_to_recipe import HouseholdToRecipe

if TYPE_CHECKING:
    from ..group import Group
    from ..recipe import IngredientFoodModel, RecipeModel, Tool
    from ..users import User
    from . import (
        CookBook,
        GroupEventNotifierModel,
        GroupInviteToken,
        GroupRecipeAction,
        GroupWebhooksModel,
        HouseholdPreferencesModel,
    )


class Household(SqlAlchemyBase, BaseMixins):
    __tablename__ = "households"
    __table_args__ = (
        sa.UniqueConstraint("group_id", "name", name="household_name_group_id_key"),
        sa.UniqueConstraint("group_id", "slug", name="household_slug_group_id_key"),
    )

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    name: FilterableColumn[str] = mapped_column(sa.String, index=True, nullable=False)
    slug: FilterableColumn[str | None] = mapped_column(sa.String, index=True)

    invite_tokens: Mapped[list[GroupInviteToken]] = orm.relationship(
        "GroupInviteToken", back_populates="household", cascade="all, delete-orphan"
    )
    preferences: Mapped[HouseholdPreferencesModel] = orm.relationship(
        "HouseholdPreferencesModel",
        back_populates="household",
        uselist=False,
        single_parent=True,
        cascade="all, delete-orphan",
    )

    group_id: FilterableColumn[GUID] = mapped_column(GUID, sa.ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="households")
    users: Mapped[list[User]] = orm.relationship("User", back_populates="household")

    COMMON_ARGS = {
        "back_populates": "household",
        "cascade": "all, delete-orphan",
        "single_parent": True,
    }

    recipe_actions: Mapped[list[GroupRecipeAction]] = orm.relationship("GroupRecipeAction", **COMMON_ARGS)
    cookbooks: Mapped[list[CookBook]] = orm.relationship("CookBook", **COMMON_ARGS)

    webhooks: Mapped[list[GroupWebhooksModel]] = orm.relationship("GroupWebhooksModel", **COMMON_ARGS)
    group_event_notifiers: Mapped[list[
... [9467 more characters]
````
</details>

**9. Bash** 
````
cat mealie/schema/_mealie/mealie_model.py; cat mealie/db/models/_model_utils/auto_init.py; sed -n 60,80p mealie/schema/household/household.py; sed -n 190,206p mealie/schema/user/user.py; grep -n "full_name\|class User\b\|class User(" -A0 mealie/db/models/users/users.py | head; sed -n 120,215p mealie/db/models/users/users.py
````
<details><summary>result, 21945 chars</summary>

````
from __future__ import annotations

import re
import types
from collections.abc import Sequence
from datetime import UTC, datetime
from enum import Enum
from functools import cache
from typing import Annotated, Any, ClassVar, Protocol, Self, Union, get_args, get_origin

from humps.main import camelize
from pydantic import UUID4, AliasChoices, BaseModel, ConfigDict, Field, model_validator
from sqlalchemy import Select, desc, func, or_, text
from sqlalchemy.orm import InstrumentedAttribute, Session
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models._model_base import SqlAlchemyBase

HOUR_ONLY_TZ_PATTERN = re.compile(r"[+-]\d{2}$")


def _may_hold_datetime(annotation: Any) -> bool:
    if annotation is Any or annotation is object:
        return True
    if isinstance(annotation, type):
        return issubclass(annotation, datetime)
    if get_origin(annotation) is Annotated:
        return _may_hold_datetime(get_args(annotation)[0])
    if get_origin(annotation) in (Union, types.UnionType):
        return any(_may_hold_datetime(arg) for arg in get_args(annotation))
    # Unresolved forward refs, TypeVars and the like: check them at runtime to be safe
    return get_origin(annotation) is None


@cache
def _exact_datetime_fields(cls: type[BaseModel]) -> tuple[str, ...]:
    return tuple(name for name, info in cls.model_fields.items() if info.annotation == datetime)


@cache
def _datetime_fields(cls: type[BaseModel]) -> tuple[str, ...]:
    """
    Fields that can hold a datetime. The timezone validators run on every model, nested ones
    included, so checking every field of every model was a noticeable part of list responses.
    """
    return tuple(name for name, info in cls.model_fields.items() if _may_hold_datetime(info.annotation))


def UpdatedAtField(*args, **kwargs):
    """
    Wrapper for Pydantic's Field, which sets default values for our update_at aliases

    Since the database stores this value as update_at, we want to accept this as a possible value
    """

    kwargs.pop("alias", None)
    kwargs.pop("alias_generator", None)

    # ensure the alias is not overwritten by the generator, if there is one
    # https://docs.pydantic.dev/latest/concepts/alias/#alias-priority
    kwargs["alias_priority"] = 2

    kwargs["validation_alias"] = AliasChoices("update_at", "updateAt", "updated_at", "updatedAt")
    kwargs["serialization_alias"] = "updatedAt"

    return Field(*args, **kwargs)


class SearchType(Enum):
    fuzzy = "
... [19445 more characters]
````
</details>

**10. Bash** 
````
sed -n 440,580p mealie/repos/repository_factory.py; sed -n 1,90p mealie/repos/repository_factory.py; ls .semgrep; cat .semgrep/authz.yml; ls tests/unit_tests; grep -rln "sqlite\|alembic" tests/unit_tests | head; grep -rn "tenant\|for route\|api_routes\|router.routes" tests/unit_tests/*.py tests/integration_tests/*.py | grep -i "permission\|routes" | head -20
````
<details><summary>result, 12665 chars</summary>

````
            household_id=self.household_id,
        )

    @cached_property
    def group_recipe_actions(self) -> HouseholdRepositoryGeneric[GroupRecipeActionOut, GroupRecipeAction]:
        return HouseholdRepositoryGeneric(
            self.session,
            PK_ID,
            GroupRecipeAction,
            GroupRecipeActionOut,
            group_id=self.group_id,
            household_id=self.household_id,
        )

    # ================================================================
    # Meal Plan

    @cached_property
    def meals(self) -> RepositoryMeals:
        return RepositoryMeals(
            self.session, PK_ID, GroupMealPlan, PlanEntryOut, group_id=self.group_id, household_id=self.household_id
        )

    @cached_property
    def group_meal_plan_rules(self) -> RepositoryMealPlanRules:
        return RepositoryMealPlanRules(
            self.session,
            PK_ID,
            GroupMealPlanRules,
            PlanRulesOut,
            group_id=self.group_id,
            household_id=self.household_id,
        )

    # ================================================================
    # Shopping List

    @cached_property
    def group_shopping_lists(self) -> RepositoryShoppingList:
        return RepositoryShoppingList(
            self.session, PK_ID, ShoppingList, ShoppingListOut, group_id=self.group_id, household_id=self.household_id
        )

    @cached_property
    def group_shopping_list_item(self) -> HouseholdRepositoryGeneric[ShoppingListItemOut, ShoppingListItem]:
        return HouseholdRepositoryGeneric(
            self.session,
            PK_ID,
            ShoppingListItem,
            ShoppingListItemOut,
            group_id=self.group_id,
            household_id=self.household_id,
        )

    @cached_property
    def group_shopping_list_item_references(
        self,
    ) -> HouseholdRepositoryGeneric[ShoppingListItemRecipeRefOut, ShoppingListItemRecipeReference]:
        return HouseholdRepositoryGeneric(
            self.session,
            PK_ID,
            ShoppingListItemRecipeReference,
            ShoppingListItemRecipeRefOut,
            group_id=self.group_id,
            household_id=self.household_id,
        )

    @cached_property
    def group_shopping_list_recipe_refs(
        self,
    ) -> HouseholdRepositoryGeneric[ShoppingListRecipeRefOut, ShoppingListRecipeReference]:
        return HouseholdRepositoryGeneric(
            self.session,
            PK_ID,
            ShoppingListRec
... [10165 more characters]
````
</details>

**11. Bash** 
````
cat tests/integration_tests/test_route_permissions.py; cat .semgrep/authz.py | head -30; grep -rn "household" mealie/services/backups_v2/*.py | head; grep -rn "class .*Household\|delete_household\|def delete" mealie/routes/admin/admin_management_households.py mealie/routes/admin/admin_management_users.py mealie/routes/users/crud.py
````
<details><summary>result, 7907 chars</summary>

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
... [5407 more characters]
````
</details>

**12. Bash** 
````
cat mealie/db/models/household/recipe_action.py; cat mealie/db/models/household/mealplan.py | sed -n 40,100p; cat mealie/alembic/versions/2026-11-25*; grep -rn "user_id" mealie/db/models/household/*.py mealie/db/models/users/users.py; grep -rn "RecipeComment\b.*relationship\|comments.*relationship" -A2 mealie/db/models/users/users.py; sed -n 90,130p mealie/db/models/users/users.py; cat mealie/schema/household/__init__.py | head -20; grep -n "schema" dev/code-generation/gen_ts_types.py | head
````
<details><summary>result, 9243 chars</summary>

````
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from ..group import Group
    from .household import Household


class GroupRecipeAction(SqlAlchemyBase, BaseMixins):
    __tablename__ = "recipe_actions"
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), index=True)
    group: Mapped[Group] = relationship("Group", back_populates="recipe_actions", single_parent=True)
    household_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("households.id"), index=True)
    household: Mapped[Household] = relationship("Household", back_populates="recipe_actions")

    action_type: FilterableColumn[str] = mapped_column(String, index=True)
    title: FilterableColumn[str] = mapped_column(String, index=True)
    url: Mapped[str] = mapped_column(String)

    @auto_init()
    def __init__(self, **_) -> None:
        pass
    entry_type: FilterableColumn[str] = mapped_column(
        String, nullable=False, default=""
    )  # "breakfast", "lunch", "dinner", etc ...
    query_filter_string: Mapped[str] = mapped_column(String, nullable=False, default="")

    # Old filters - deprecated in favor of query filter strings
    categories: Mapped[list[Category]] = orm.relationship(Category, secondary=plan_rules_to_categories)
    tags: Mapped[list[Tag]] = orm.relationship(Tag, secondary=plan_rules_to_tags)
    households: Mapped[list[Household]] = orm.relationship("Household", secondary=plan_rules_to_households)

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlan(SqlAlchemyBase, BaseMixins):
    __tablename__ = "group_meal_plans"

    date: FilterableColumn[datetime.date] = mapped_column(Date, index=True, nullable=False)
    end_date: FilterableColumn[datetime.date | None] = mapped_column(Date, index=True, nullable=True)
    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0)
    entry_type: FilterableColumn[str] = mapped_column(String, index=True, nullable=False)
    title: FilterableColumn[str] = mapped_column(String, index=True, nullable=False)
    text: FilterableColumn[str] = mapped_column(String, nulla
... [6743 more characters]
````
</details>

**13. Bash** 
````
cat mealie/services/backups_v2/alchemy_exporter.py | sed -n 20,200p; cat tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py | head -80; grep -rn "mealplans\b" tests/unit_tests tests/integration_tests/admin_tests | head
````
<details><summary>result, 11008 chars</summary>

````
from mealie.db.models._model_utils.guid import GUID
from mealie.services._base_service import BaseService


class ForeignKeyDisabler:
    def __init__(self, connection: Connection, dialect_name: str, *, logger: Logger | None = None):
        self.connection = connection
        self.is_postgres = dialect_name == "postgresql"
        self.logger = logger

        self._initial_fk_state: str | None = None

    def __enter__(self):
        if self.is_postgres:
            self._initial_fk_state = self.connection.execute(text("SHOW session_replication_role;")).scalar()
            self.connection.execute(text("SET session_replication_role = 'replica';"))
        else:
            self._initial_fk_state = self.connection.execute(text("PRAGMA foreign_keys;")).scalar()
            self.connection.execute(text("PRAGMA foreign_keys = OFF;"))

    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            if self.is_postgres:
                initial_state = self._initial_fk_state or "origin"
                self.connection.execute(text(f"SET session_replication_role = '{initial_state}';"))
            else:
                initial_state = self._initial_fk_state or "ON"
                self.connection.execute(text(f"PRAGMA foreign_keys = {initial_state};"))
        except Exception:
            if self.logger:
                self.logger.exception("Error when re-enabling foreign keys")
            raise


class AlchemyExporter(BaseService):
    connection_str: str
    engine: base.Engine
    meta: MetaData

    look_for_datetime = {
        "created_at",
        "update_at",
        "date_updated",
        "timestamp",
        "expires_at",
        "locked_at",
        "last_made",
        "completed_date",
        "tokens_valid_after",
    }
    """Column names restored back into datetimes. Anything stored as a `NaiveDateTime` and missing
    here comes back from a backup as a string; `test_every_datetime_column_survives_a_backup` guards
    against forgetting to add one."""
    look_for_date = {"date_added", "date", "end_date"}
    look_for_time = {"scheduled_time"}

    class DateTimeParser(BaseModel):
        date: datetime.date | None = None
        dt: datetime.datetime | None = None
        time: datetime.time | None = None

    def __init__(self, connection_str: str) -> None:
        super().__init__()

        self.connection_str = connection_str
        self.engine = create_engine(connection_str)
        self.meta = MetaData()
        self.sess
... [8508 more characters]
````
</details>

**14. Bash** 
````
cat > mealie/db/models/household/notice.py <<'EOF'
import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Date, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from ..users import User
    from .household import Household


class HouseholdNotice(SqlAlchemyBase, BaseMixins):
    __tablename__ = "household_notices"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    household_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("households.id"), nullable=False, index=True)
    household: Mapped[Household] = relationship("Household", back_populates="notices")
    user_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
    created_by: Mapped[User] = relationship("User", back_populates="notices")

    title: FilterableColumn[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(String, nullable=False)
    until: FilterableColumn[datetime.date] = mapped_column(Date, nullable=False, index=True)

    @auto_init()
    def __init__(self, **_) -> None:
        pass
EOF
cat > mealie/schema/household/notice.py <<'EOF'
from datetime import date, timedelta
from typing import Annotated

from pydantic import UUID4, ConfigDict, StringConstraints, field_validator
from sqlalchemy.orm import joinedload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models._model_utils.datetime import get_utc_today
from mealie.db.models.household.notice import HouseholdNotice
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel

from .household import HouseholdUserSummary

NOTICE_DEFAULT_DAYS = 14
NOTICE_MAX_DAYS = 180

NoticeTitle = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]
NoticeText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)]


class NoticeCreate(MealieModel):
    title: NoticeTitle
    text: NoticeText
    until: date | None = None
    """The last day on which the notice is shown"""

    @field_validator("until")
    @classmethod
    def validate_until(cls, value: date | None) -> date | None:
        if value and value > get_utc_today() + timedelta(days=NOTICE_MAX_DAYS):
            raise ValueError(f"until must be at most {NOTICE_MAX_DAYS} days ahead")
        return value


class NoticeUpdate(NoticeCreate): ...


class NoticeSave(MealieModel):
    group_id: UUID4
    household_id: UUID4
    user_id: UUID4
    title: str
    text: str
    until: date


class NoticeOut(MealieOutModel):
    id: UUID4
    title: str
    text: str
    until: date
    cre
... [6402 more characters]
````
<details><summary>result, 315 chars</summary>

````
if TYPE_CHECKING:
    from ..group import Group
    from ..household import Household
    from ..household.mealplan import GroupMealPlan
    from ..household.shopping_list import ShoppingList
    from ..recipe import RecipeComment, RecipeModel, RecipeTimelineEvent
    from .password_reset import PasswordResetModel
````
</details>

**15. Bash** 
````
sed -i 's/^    from ..household.mealplan import GroupMealPlan\n/&/; /^    from ..household.mealplan import GroupMealPlan$/a\    from ..household.notice import HouseholdNotice' mealie/db/models/users/users.py
export DB_ENGINE=sqlite
uv run --frozen alembic --config mealie/alembic/alembic.ini upgrade head 2>&1 | tail -2; uv run --frozen alembic --config mealie/alembic/alembic.ini revision --autogenerate -m "add household notices" 2>&1 | tail -15; git status --short; uv run --frozen python dev/code-generation/main.py schema types data-paths routes 2>&1 | tail -20; git status --short
````
<details><summary>result, 3201 chars</summary>

````
  Field required [type=missing, input_value={'DB_ENGINE': 'sqlite', '...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
  File "/work/mealie/mealie/core/settings/settings.py", line 609, in app_settings_constructor
    app_settings = AppSettings(
        _env_file=env_file,  # type: ignore
    ...<4 lines>...
        **secret_settings,
    )
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic_settings/main.py", line 292, in __init__
    super().__init__(**__pydantic_self__.__class__._settings_build_values(sources, init_kwargs))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'DB_ENGINE': 'sqlite', '...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/users/users.py
 M mealie/repos/repository_factory.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
?? mealie/db/models/household/notice.py
?? mealie/routes/households/controller_notices.py
?? mealie/schema/household/notice.py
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
 
... [701 more characters]
````
</details>

**16. Bash** 
````
export PRODUCTION=False DB_ENGINE=sqlite TESTING=True; uv run --frozen ruff format . | tail -3; uv run --frozen ruff check --fix mealie/schema | tail -3; git diff --stat; sed -n 190,265p dev/code-generation/gen_ts_types.py; which json2ts pnpm node npx; ls frontend/node_modules 2>&1 | head -2
````
<details><summary>result, 3974 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
783 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 mealie/db/models/household/__init__.py         |  2 +
 mealie/db/models/household/household.py        |  3 +
 mealie/db/models/users/users.py                |  2 +
 mealie/repos/repository_factory.py             | 13 +++++
 mealie/routes/_base/permissions.py             |  7 +++
 mealie/routes/households/__init__.py           |  2 +
 mealie/schema/_mealie/__init__.py              |  8 +--
 mealie/schema/admin/__init__.py                | 16 +++---
 mealie/schema/group/__init__.py                | 12 ++--
 mealie/schema/household/__init__.py            | 56 ++++++++++---------
 mealie/schema/openai/__init__.py               |  4 +-
 mealie/schema/recipe/__init__.py               | 76 +++++++++++++-------------
 mealie/schema/response/__init__.py             | 16 +++---
 mealie/schema/user/__init__.py                 | 14 ++---
 mealie/services/backups_v2/alchemy_exporter.py |  2 +-
 15 files changed, 134 insertions(+), 99 deletions(-)

        with open(file, "w") as f:
            f.writelines(lines)

    def path_to_module(path: Path) -> str:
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
        out_path = types_dir.joinpath(ts_out_name)

        try:
            path_as_module = path_to_module(module)
            models = extract_pydantic_models(import_module(path_as_module))
            generator_inputs.append((module, path_as_module, out_path, models))
        except Exception:
            failed_modules.append(module)
            log.exception(f"Module Erro
... [1474 more characters]
````
</details>

**17. Bash** 
````
export PRODUCTION=False DB_ENGINE=sqlite TESTING=True; git diff mealie/schema/household/__init__.py mealie/schema/user/__init__.py; ls frontend/node_modules frontend/node_modules/.bin | head; uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iE "error|fail|json2ts" | head; git status --short frontend
````
<details><summary>result, 4947 chars</summary>

````
diff --git a/mealie/schema/household/__init__.py b/mealie/schema/household/__init__.py
index 7e1ac90..25d62c3 100644
--- a/mealie/schema/household/__init__.py
+++ b/mealie/schema/household/__init__.py
@@ -66,27 +66,22 @@ from .household_preferences import (
 )
 from .household_statistics import HouseholdStatistics
 from .invite_token import EmailInvitation, EmailInvitationResponse, InviteTokenCreate, InviteTokenOut, InviteTokenSave
+from .notice import NoticeCreate, NoticeList, NoticeOut, NoticeSave, NoticeUpdate
 from .webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave, WebhookType
 
 __all__ = [
-    "HouseholdPreferencesCreate",
-    "HouseholdPreferencesOut",
-    "HouseholdPreferencesSave",
-    "HouseholdPreferencesUpdate",
+    "GroupRecipeActionCreate",
+    "GroupRecipeActionOut",
+    "GroupRecipeActionPagination",
+    "GroupRecipeActionPayload",
+    "GroupRecipeActionSave",
+    "GroupRecipeActionType",
+    "SetPermissions",
     "WebhookCreate",
     "WebhookOut",
     "WebhookPagination",
     "WebhookSave",
     "WebhookType",
-    "GroupEventNotifierCreate",
-    "GroupEventNotifierOptions",
-    "GroupEventNotifierOptionsOut",
-    "GroupEventNotifierOut",
-    "GroupEventNotifierPrivate",
-    "GroupEventNotifierSave",
-    "GroupEventNotifierUpdate",
-    "GroupEventPagination",
-    "HouseholdStatistics",
     "ShoppingListAddRecipeParams",
     "ShoppingListAddRecipeParamsBulk",
     "ShoppingListCreate",
@@ -110,6 +105,25 @@ __all__ = [
     "ShoppingListSave",
     "ShoppingListSummary",
     "ShoppingListUpdate",
+    "EmailInvitation",
+    "EmailInvitationResponse",
+    "InviteTokenCreate",
+    "InviteTokenOut",
+    "InviteTokenSave",
+    "HouseholdStatistics",
+    "NoticeCreate",
+    "NoticeList",
+    "NoticeOut",
+    "NoticeSave",
+    "NoticeUpdate",
+    "GroupEventNotifierCreate",
+    "GroupEventNotifierOptions",
+    "GroupEventNotifierOptionsOut",
+    "GroupEventNotifierOut",
+    "GroupEventNotifierPrivate",
+    "GroupEventNotifierSave",
+    "GroupEventNotifierUpdate",
+    "GroupEventPagination",
     "HouseholdAdminUpdate",
     "HouseholdCreate",
     "HouseholdOut",
@@ -123,16 +137,8 @@ __all__ = [
     "HouseholdSummary",
     "HouseholdUpdate",
     "HouseholdUserSummary",
-    "GroupRecipeActionCreate",
-    "GroupRecipeActionOut",
-    "GroupRecipeActionPagination",
-    "GroupRecipeActionPayload",
-    "GroupRecipeActionSave",
-    "GroupRecipeActionType",
-    "EmailInvitation"
... [2447 more characters]
````
</details>

**18. Bash** 
````
git checkout mealie/schema/*/__init__.py && python3 - <<'EOF'
p='mealie/schema/household/__init__.py'
s=open(p).read()
lines=s.split("\n")
i=next(i for i,l in enumerate(lines) if l.startswith("from .webhook import"))
lines.insert(i,"from .notice import NoticeCreate, NoticeList, NoticeOut, NoticeSave, NoticeUpdate")
s="\n".join(lines)
s=s.replace('    "InviteTokenSave",\n','    "InviteTokenSave",\n    "NoticeCreate",\n    "NoticeList",\n    "NoticeOut",\n    "NoticeSave",\n    "NoticeUpdate",\n')
open(p,'w').write(s)
EOF
grep -n "json-schema-to\|json2ts" -r frontend/package.json pyproject.toml dev mise.toml docker/*.Dockerfile .devcontainer 2>/dev/null | head; mkdir -p .tmp-json2ts && npm_config_cache=$PWD/.tmp-json2ts/cache timeout 90 npm install --prefix $PWD/.tmp-json2ts --no-audit --no-fund json-schema-to-typescript 2>&1 | tail -3
````
<details><summary>result, 506 chars</summary>

````
Updated 8 paths from the index
dev/code-generation/gen_ts_types.py:122:        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
dev/code-generation/gen_ts_types.py:129:        Note: the issue arrises from the JSON package json2ts, not the Python package pydantic2ts,
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
````
</details>

**19. Bash** 
````
export PRODUCTION=False DB_ENGINE=sqlite TESTING=True; npm_config_cache=$PWD/.tmp-json2ts/cache npm install --prefix $PWD/.tmp-json2ts --no-audit --no-fund json-schema-to-typescript@16.0.0 2>&1 | tail -2; cp -r mealie/schema /tmp/schema.bak 2>/dev/null; PATH=$PWD/.tmp-json2ts/node_modules/.bin:$PATH uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iE "Exception|error" | head -5; git status --short; git diff --stat frontend; git diff frontend/app/lib/api/types/household.ts | head -150
````
<details><summary>result, 2758 chars</summary>

````
up to date in 133ms
Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
    raise CalledProcessError(retcode, process.args,
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/household.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/users/users.py
 M mealie/repos/repository_factory.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
?? .tmp-json2ts/
?? mealie/db/models/household/notice.py
?? mealie/routes/households/controller_notices.py
?? mealie/schema/household/notice.py
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/household.ts | 28 ++++++++++++++++++++++++++++
 frontend/app/lib/api/types/meal-plan.ts | 27 +++++++++++++++++++--------
 3 files changed, 48 insertions(+), 9 deletions(-)
diff --git a/frontend/app/lib/api/types/household.ts b/frontend/app/lib/api/types/household.ts
index 3b40020..8540106 100644
--- a/frontend/app/lib/api/types/household.ts
+++ b/frontend/app/lib/api/types/household.ts
@@ -280,6 +280,34 @@ export interface InviteTokenSave {
   householdId: string;
   token: string;
 }
+export interface NoticeCreate {
+  title: string;
+  text: string;
+  until?: string | null;
+}
+export interface NoticeList {
+  items: NoticeOut[];
+}
+export interface NoticeOut {
+  id: string;
+  title: string;
+  text: string;
+  until: string;
+  createdBy: HouseholdUserSummary;
+}
+export interface NoticeSave {
+  groupId: string;
+  householdId: string;

... [258 more characters]
````
</details>

The generated `household.ts` diff contains only the notice types. I'll revert the unrelated drift in the other two files, remove the temporary tools, then write the migration and tests.


**20. Bash** 
````
git diff --stat -p frontend/app/lib/api/types/meal-plan.ts | head -30; git checkout frontend/app/lib/api/types/analytics.ts frontend/app/lib/api/types/meal-plan.ts; rm -rf .tmp-json2ts /tmp/schema.bak
export PRODUCTION=False DB_ENGINE=sqlite
uv run --frozen python dev/code-generation/main.py data-paths routes >/dev/null 2>&1; git status --short
uv run --frozen alembic --config mealie/alembic/alembic.ini upgrade head 2>&1 | tail -2; uv run --frozen alembic --config mealie/alembic/alembic.ini revision --autogenerate -m "add household notices" 2>&1 | tail -15; git status --short; ls -t mealie/alembic/versions | head -2; grep -n "DB_URL\|sqlite:\|DATA_DIR" mealie/core/settings/db_providers.py | head; ls dev/data 2>/dev/null
````
<details><summary>result, 3424 chars</summary>

````
 frontend/app/lib/api/types/meal-plan.ts | 27 +++++++++++++++++++--------
 1 file changed, 19 insertions(+), 8 deletions(-)

diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 6272589..f386d89 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -5,6 +5,7 @@
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
 */
 
+export type PlanEntryCopyMode = "append" | "replace" | "skip";
 export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
 export type PlanRulesDay = "monday" | "tuesday" | "wednesday" | "thursday" | "friday" | "saturday" | "sunday" | "unset";
 export type PlanRulesType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert" | "unset";
@@ -16,14 +17,15 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
-export interface PlanEntryCreate {
-  date: string;
-  endDate?: string | null;
-  entryType?: PlanEntryType;
-  title?: string;
-  text?: string;
-  recipeId?: string | null;
-  recipeScale?: number;
+export interface PlanEntryCopyCreate {
+  startDate: string;
+  endDate: string;
Updated 2 paths from the index
 M frontend/app/lib/api/types/household.ts
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/users/users.py
 M mealie/repos/repository_factory.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/utils/api_routes/__init__.py
?? mealie/db/models/household/notice.py
?? mealie/routes/households/controller_notices.py
?? mealie/schema/household/notice.py
    ) from err
sqlalchemy.exc.InvalidRequestError: Mapper 'Mapper[HouseholdNotice(household_notices)]' has no property 'user'.  If this property was indicated from other mappers or configure events, ensure registry.configure() has been called.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[12/25/26 19:59:38] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
                    INFO     Context impl SQLiteImpl.           migration.py:205
                    INFO     Will assume non-tr
... [924 more characters]
````
</details>

**21. Bash** 
````
export PRODUCTION=False DB_ENGINE=sqlite
sed -i 's/    notices: Mapped\[list\[HouseholdNotice\]\] = orm.relationship("HouseholdNotice", \*\*sp_args)/    notices: Mapped[list[HouseholdNotice]] = orm.relationship(\n        "HouseholdNotice", **{**sp_args, "back_populates": "created_by"}\n    )/' mealie/db/models/users/users.py
ls -la dev/data; uv run --frozen alembic --config mealie/alembic/alembic.ini upgrade head 2>&1 | tail -4; uv run --frozen alembic --config mealie/alembic/alembic.ini revision --autogenerate -m "add household notices" 2>&1 | tail -15; git status --short mealie/alembic
````
<details><summary>result, 1232 chars</summary>

````
total 972
drwxrwxr-x 7 root root   4096 Dec 25 19:59 .
drwxrwxr-x 5 root root   4096 Dec 22 04:32 ..
drwxrwxr-x 2 root root   4096 Dec 22 04:32 backups
drwxr-xr-x 2 root root   4096 Dec 25 19:59 groups
-rw-r--r-- 1 root root 962560 Dec 25 19:59 mealie.db
drwxr-xr-x 2 root root   4096 Dec 25 19:59 recipes
drwxr-xr-x 2 root root   4096 Dec 25 19:59 templates
drwxr-xr-x 2 root root   4096 Dec 25 19:59 users
    ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) duplicate column name: slug
[SQL: ALTER TABLE groups ADD COLUMN slug VARCHAR]
(Background on this error at: https://sqlalche.me/e/21/e3q8)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[12/25/26 19:59:47] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
                    INFO     Context impl SQLiteImpl.           migration.py:205
                    INFO     Will assume non-transactional DDL. migration.py:208
[12/25/26 19:59:48] ERROR    Target database is not up to date.  messaging.py:69
FAILED: Target database is not up to date.
````
</details>

**22. Bash** 
````
export PRODUCTION=False DB_ENGINE=sqlite; grep -n "DATA_DIR\|TESTING" mealie/core/config.py; stat -c '%w %y' dev/data/mealie.db
````
<details><summary>result, 387 chars</summary>

````
20:TESTING = os.getenv("TESTING", "False").lower() in ["true", "1"]
21:DATA_DIR = os.getenv("DATA_DIR")
25:    global PRODUCTION, TESTING, BASE_DIR, DATA_DIR
27:    if TESTING:
28:        return BASE_DIR.joinpath(DATA_DIR if DATA_DIR else "tests/.temp")
31:        return Path(DATA_DIR if DATA_DIR else "/app/data")
2026-12-25 19:59:34.221774585 +0000 2026-12-25 19:59:35.772836609 +0000
````
</details>

That dev database was created by my own codegen run a few seconds earlier and was never stamped by Alembic. I'll generate the migration against a fresh throwaway data directory.


**23. Bash** 
````
rm dev/data/mealie.db; export PRODUCTION=False DB_ENGINE=sqlite TESTING=True DATA_DIR=.tmp-mig; mkdir .tmp-mig
uv run --frozen alembic --config mealie/alembic/alembic.ini upgrade head 2>&1 | tail -3; uv run --frozen alembic --config mealie/alembic/alembic.ini revision --autogenerate -m "add household notices" 2>&1 | tail -15; git status --short mealie/alembic; cat $(git status --short mealie/alembic | awk '{print $2}')
````
<details><summary>result, 4624 chars</summary>

````
[INFO|migration|L611] 2026-12-25T19:59:59: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-25T19:59:59: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-25T19:59:59: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L205] 2026-12-25T20:00:01: Context impl SQLiteImpl.
[INFO|migration|L208] 2026-12-25T20:00:01: Will assume non-transactional DDL.
[INFO|plugins|L121] 2026-12-25T20:00:02: setting up autogenerate plugin alembic.autogenerate.schemas
[INFO|plugins|L121] 2026-12-25T20:00:02: setting up autogenerate plugin alembic.autogenerate.tables
[INFO|plugins|L121] 2026-12-25T20:00:02: setting up autogenerate plugin alembic.autogenerate.types
[INFO|plugins|L121] 2026-12-25T20:00:02: setting up autogenerate plugin alembic.autogenerate.constraints
[INFO|plugins|L121] 2026-12-25T20:00:02: setting up autogenerate plugin alembic.autogenerate.defaults
[INFO|plugins|L121] 2026-12-25T20:00:02: setting up autogenerate plugin alembic.autogenerate.comments
[INFO|tables|L125] 2026-12-25T20:00:02: Detected added table 'household_notices'
[INFO|constraints|L261] 2026-12-25T20:00:02: Detected added index 'ix_household_notices_created_at' on '('created_at',)'
[INFO|constraints|L261] 2026-12-25T20:00:02: Detected added index 'ix_household_notices_group_id' on '('group_id',)'
[INFO|constraints|L261] 2026-12-25T20:00:02: Detected added index 'ix_household_notices_household_id' on '('household_id',)'
[INFO|constraints|L261] 2026-12-25T20:00:02: Detected added index 'ix_household_notices_until' on '('until',)'
[INFO|constraints|L261] 2026-12-25T20:00:02: Detected added index 'ix_household_notices_user_id' on '('user_id',)'
Generating /work/mealie/mealie/alembic/versions/2026-12-25-20.00.02_1eae475295f3_add_household_notices.py ...  done
?? mealie/alembic/versions/2026-12-25-20.00.02_1eae475295f3_add_household_notices.py
"""add household notices

Revision ID: 1eae475295f3
Revises: a136609cde0f
Create Date: 2026-12-25 20:00:02.332571

"""
import sqlalchemy as sa
from alembic import op

import mealie.db.migration_types

# revision identifiers, used by Alembic.
revision = '1eae475295f3'
down_revision: str | None = 'a136609cde0f'
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.creat
... [2124 more characters]
````
</details>

The migration is clean. Now the tests.


**24. Bash** 
````
rm -rf .tmp-mig && cat > tests/integration_tests/user_household_tests/test_household_notices.py <<'EOF'
from datetime import UTC, date, datetime, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from tests.utils import api_routes, assert_deserialize
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def today() -> date:
    return datetime.now(UTC).date()


def notice_data(**kwargs) -> dict:
    return {"title": random_string(), "text": random_string()} | kwargs


def post_notice(api_client: TestClient, user: TestUser, **kwargs) -> dict:
    response = api_client.post(api_routes.households_notices, json=notice_data(**kwargs), headers=user.token)
    return assert_deserialize(response, 201)


def get_notices(api_client: TestClient, user: TestUser) -> list[dict]:
    response = api_client.get(api_routes.households_notices, headers=user.token)
    return assert_deserialize(response, 200)["items"]


def get_ids(api_client: TestClient, user: TestUser) -> list[str]:
    return [notice["id"] for notice in get_notices(api_client, user)]


def test_post_notice(api_client: TestClient, unprivileged_user: TestUser):
    data = notice_data()
    response = api_client.post(api_routes.households_notices, json=data, headers=unprivileged_user.token)
    notice = assert_deserialize(response, 201)

    assert notice == {
        "id": notice["id"],
        "title": data["title"],
        "text": data["text"],
        "until": str(today() + timedelta(days=14)),
        "createdBy": {"id": str(unprivileged_user.user_id), "fullName": unprivileged_user.full_name},
    }
    assert notice in get_notices(api_client, unprivileged_user)


@pytest.mark.parametrize("days, status_code", [(0, 201), (180, 201), (181, 422)])
def test_post_notice_until_limit(api_client: TestClient, unique_user: TestUser, days: int, status_code: int):
    data = notice_data(until=str(today() + timedelta(days=days)))
    response = api_client.post(api_routes.households_notices, json=data, headers=unique_user.token)
    assert response.status_code == status_code


@pytest.mark.parametrize(
    "field, value, status_code",
    [
        ("title", "a" * 100, 201),
        ("title", "a" * 101, 422),
        ("title", "  ", 422),
        ("title", None, 422),
        ("text", "a" * 2000, 201),
        ("text", "a" * 2001, 422),
        ("text", "", 422),
        ("text", None, 422),
    ],
)
def test_notice_field_validation(
    api_client: TestClient, unique_user: TestUser, field: str, value: str | None, status_code: int
):
    response = api_client.post(
        api_routes.households_notices, json=notice_data(**{field: value}), headers=unique_user.token
    )
    assert response.status_code == status_code

    notice = post_notice(api_client, unique_user)
    response = api_client.put(
        api_routes.households_notices_item_id(notice["id"]),
        json=notice_data(**{field: value}),
        headers=unique_u
... [5511 more characters]
````
<details><summary>result, 4838 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
2 files reformatted, 783 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
[INFO|migration|L611] 2026-12-25T20:00:31: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-25T20:00:31: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T20:00:31: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T20:00:31: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T20:00:31: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T20:00:31: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T20:00:31: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T20:00:31: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T20:00:31: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T20:00:31: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T20:00:31: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T20:00:31: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T20:00:31: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T20:00:31: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T20:00:31: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12
... [2338 more characters]
````
</details>

The pytest summary got buried under log output, so I'm rerunning with the output captured to a file.


**25. Bash** 
````
export PRODUCTION=False; uv run --frozen pytest -n 3 -p no:cacheprovider tests/integration_tests/user_household_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/test_alembic.py tests/unit_tests/test_auto_init_config.py tests/unit_tests/test_code_generation.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/schema_tests tests/integration_tests/admin_tests > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/pt.log | grep -v "^\[" | tail -30
````
<details><summary>result, 22 chars</summary>

````
0
597 passed in 52.88s
````
</details>

All 597 tests pass. I'll add a guard test so date columns like `until` survive a backup restore, then try semgrep.


**26. Bash** 
````
export PRODUCTION=False; cat >> tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py <<'EOF'


def test_every_date_column_survives_a_backup():
    date_columns = {
        column.name
        for table in SqlAlchemyBase.metadata.tables.values()
        for column in table.columns
        if isinstance(column.type, Date)
    }

    assert date_columns <= AlchemyExporter.look_for_date
EOF
sed -i 's/^import json$/import json\n\nfrom sqlalchemy import Date/' tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py
sed -i '/^from sqlalchemy import Date$/{n;/^$/{n;/^from mealie/!b}}' tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py
head -12 tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py
uv run --frozen pytest -p no:cacheprovider tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/user_household_tests/test_household_notices.py > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed|^E " /tmp/pt.log | tail -15
uv run --frozen ruff check . ; uv run --frozen ruff format --check .; uv run --frozen mypy mealie | tail -1
timeout 100 uvx semgrep --version 2>&1 | tail -3
````
<details><summary>result (error), 916 chars</summary>

````
Exit code 143
import json

from sqlalchemy import Date

from mealie.core.config import get_app_settings
from mealie.db.models._model_base import SqlAlchemyBase
from mealie.db.models._model_utils.datetime import NaiveDateTime
from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter
from tests.utils.alembic_reader import alembic_versions


def test_alchemy_exporter():
0
30 passed in 20.96s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
785 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
Terminated
````
</details>

Semgrep can't run here: it isn't installed, and fetching it timed out. Next I'll write the work log and commit.


**27. Bash** 
````
rm -f /tmp/pt.log && mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log: household notices

- **Codegen, TypeScript types (minor).** Ran `dev/code-generation/main.py`. `json2ts` was not installed and frontend dependencies are absent. I installed `json-schema-to-typescript@16.0.0` in a temporary folder in the repo, ran the step, then deleted the folder. The final `pnpm lint --fix` still failed (no `frontend/.nuxt/eslint.config.mjs`), so the types are not ESLint-checked.
- **Codegen, unrelated changes (minor).** The schema export step reordered `__all__` in 8 `__init__.py` files, and the types step changed `analytics.ts` and `meal-plan.ts` (the latter was out of date before this work). I restored those files. I added the notice exports to `mealie/schema/household/__init__.py` by hand. In `household.ts` I kept the generator output.
- **Alembic (minor).** Settings need `PRODUCTION=False` outside `mise`. My first codegen/migration runs left an unstamped `dev/data/mealie.db`, so `upgrade head` failed with "duplicate column name". I deleted that file (my run created it) and generated the migration against a temporary `DATA_DIR`.
- **Semgrep (minor).** `semgrep` is not installed and `uvx semgrep` did not finish within 100 s. `py:semgrep` did not run.
- **Guess: `createdBy` (minor).** The request lists `id, title, text, until`. The product rule requires `createdBy`, so responses have it too.
- **Guess: `until` (minor).** Past dates are accepted and the notice is not shown. `PUT` without `until` keeps the stored date. "Today" is the UTC date.
EOF
git add -A && git commit -q -m "feat: add a notice board for households

Members of a household can post, read, change, and remove notices at
/api/households/notices.

A notice shows until the date in until. The default is 14 days, and the
maximum is 180 days. Only the author or a household manager can change or
remove a notice.
````
<details><summary>result, 1108 chars</summary>

````
84ca339 feat: add a notice board for households
 frontend/app/lib/api/types/household.ts            |  28 ++++
 ...-20.00.02_1eae475295f3_add_household_notices.py |  68 ++++++++
 mealie/db/models/household/__init__.py             |   2 +
 mealie/db/models/household/household.py            |   3 +
 mealie/db/models/household/notice.py               |  32 ++++
 mealie/db/models/users/users.py                    |   4 +
 mealie/repos/repository_factory.py                 |  13 ++
 mealie/routes/_base/permissions.py                 |   7 +
 mealie/routes/households/__init__.py               |   2 +
 mealie/routes/households/controller_notices.py     |  72 ++++++++
 mealie/schema/household/__init__.py                |   6 +
 mealie/schema/household/notice.py                  |  62 +++++++
 mealie/services/backups_v2/alchemy_exporter.py     |   2 +-
 .../user_household_tests/test_household_notices.py | 183 +++++++++++++++++++++
 .../backup_v2_tests/test_alchemy_exporter.py       |  13 ++
 tests/utils/api_routes/__init__.py                 |   7 +
 16 files changed, 503 insertions(+), 1 deletion(-)
````
</details>

I built the household notice board at `/api/households/notices` (post, read, change, take down) and committed it as one commit (`84ca339`). It includes a database migration and tests.

**Decisions I made for you** (the first two come from your product rules):
- **Author shown:** every notice also has `createdBy` (`id` and `fullName` only), besides the four fields you listed.
- **Who can change or remove:** the author, or someone who can manage the household. Other members get 403, and other households get 404.
- **Dates:** `until` defaults to 14 days after posting, and more than 180 days ahead is refused with 422. "Today" means the UTC date, so near midnight it can differ from a user's local date.
- **Past dates:** they are accepted, but the notice isn't shown. If you'd rather refuse them, that's a small change.
- **Editing without `until`:** the notice keeps its current date.
- **Empty fields:** a blank title or text is refused, and surrounding spaces are trimmed.
- **Deleted users:** their notices are deleted with them.
- **Malformed ids:** an id that isn't a valid UUID gets 422, as on similar endpoints, not 404.

I also added `until` to the backup restore's list of date columns, so it comes back from a backup as a date rather than text.

**Checks:**

| Check | Result |
|---|---|
| Household, admin, route permission, migration order, code generation, schema and backup tests | 597 passed |
| Backup and notice tests, rerun after adding one backup test | 30 passed |
| Ruff lint and format | passed |
| Mypy | passed |
| Semgrep | **not run** (not installed, and fetching it timed out) |
| Frontend lint and tests | **not run** (dependencies not installed) |
| PostgreSQL | **not tested**, only SQLite |

The TypeScript types in `household.ts` are generator output, but the ESLint pass on them failed because the frontend isn't set up. The generator also showed that `meal-plan.ts` was already out of date before this work. I left it alone, so someone should regenerate it separately.

The work log is in `/work/handoff/worklog.md`.
