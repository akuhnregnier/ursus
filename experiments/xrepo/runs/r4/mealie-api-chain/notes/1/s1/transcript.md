# 1 / s1


**1. Bash** 
````
cat docs/product.md && git status && git log --oneline | head -5 && ls docs /work/handoff && cat CONTRIBUTING.md | head -150
````
<details><summary>result, 15119 chars</summary>

````
# Product notes

Mealie is a self-hosted recipe manager, meal planner and shopping list application. These notes specify only the meal plan so far.

With the meal plan, a household plans what it eats on a day or in a week. The rest of the product acts on that plan.

## Rules for the whole product

These rules are mandatory.

### Groups and households

Mealie splits its data into groups, and each group into households. Groups are completely isolated from each other. The households of a group share recipes and organizers. Meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes anything outside the scope of the requester. The one exception is the [calendar feed](#calendar-feed).

### Generated code

After a change of the API schemas, run the code generation to regenerate the TypeScript types, the schema exports and the test route helpers. Never edit them by hand.

### Translations

Add new or changed texts to the `en-US` locale files only. Crowdin manages all other locales. Never modify them. Tests do not hardcode non-English translations.

### Database migrations

Mealie runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.

## Meal plan entries

An entry is a meal on a day or in a week. It has:

- a date
- a meal type: in order, breakfast, lunch, dinner, side, snack, drink or dessert
- a recipe, or a title with optional text
- a recipe scale greater than 0 (default 1)

A day entry has no end date. A week entry has an end date exactly 6 days after its date. No other length exists.

The recipe can belong to any household of the group, but never to another group. A request that adds or changes an entry with a recipe of another group gets a 404.

### Ownership and access

An entry belongs to the user who made it, and through that user to a household. The plan of a household is the entries of its users. A change to an entry never changes its user. Every member of the household can read, add, change and remove entries of the plan. Nobody outside the household can, apart from reads through the calendar feed.

### Order

A list is either the day entries of a household on a date, or its week entries that start on a date. Each entry has a position within its list. People can arrange a list by hand.

This rule is mandatory: the order that a household gave its meals stays. Only a reorder changes the order of the other entries. An add, move, copy o
... [12619 more characters]
````
</details>

**2. Bash** 
````
grep -rniE "mealplan|meal_plan|GroupMealPlan|\.meals\b" mealie --include=*.py -l | grep -v alembic/versions
````
<details><summary>result, 1284 chars</summary>

````
mealie/routes/households/controller_mealplan_ical.py
mealie/routes/households/__init__.py
mealie/routes/households/controller_mealplan_rules.py
mealie/routes/households/controller_mealplan.py
mealie/routes/spa/manifest.py
mealie/schema/household/webhook.py
mealie/schema/household/group_events.py
mealie/schema/meal_plan/new_meal.py
mealie/schema/meal_plan/mealplan_ical.py
mealie/schema/meal_plan/__init__.py
mealie/db/models/recipe/category.py
mealie/db/models/recipe/tag.py
mealie/db/models/recipe/recipe.py
mealie/db/models/group/group.py
mealie/db/models/household/preferences.py
mealie/db/models/household/mealplan.py
mealie/db/models/household/__init__.py
mealie/db/models/household/events.py
mealie/db/models/users/users.py
mealie/db/fixes/fix_migration_data.py
mealie/repos/repository_factory.py
mealie/repos/repository_meals.py
mealie/repos/repository_meal_plan_rules.py
mealie/app.py
mealie/services/household_services/mealplan_ical_service.py
mealie/services/backups_v2/alchemy_exporter.py
mealie/services/scheduler/tasks/post_webhooks.py
mealie/services/scheduler/tasks/create_timeline_events.py
mealie/services/scheduler/tasks/__init__.py
mealie/services/event_bus_service/event_bus_listeners.py
mealie/services/event_bus_service/event_types.py
mealie/core/exceptions.py
````
</details>

**3. Bash** 
````
cat mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py mealie/db/models/household/mealplan.py mealie/services/household_services/mealplan_ical_service.py mealie/routes/households/controller_mealplan_ical.py
````
<details><summary>result, 2224 chars</summary>

````
<persisted-output>
Output too large (46.9KB). Full output saved to: /root/.claude/projects/-work-mealie/1bcb7df4-356e-42d8-b297-eb3a20d7eb78/tool-results/b23zpzbip.txt

Preview (start and end):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
[… 45KB omitted …]
        """Returns the token for the household's meal plan iCal feed, or null if the feed is disabled"""
        return self._get_token()

    @router.post("", response_model=MealPlanICalTokenOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def create_ical_token(self):
        """Enables the meal plan iCal feed, replacing any existing token so old feed URLs stop working"""
        return self._set_token(url_safe_token())

    @router.delete("", response_model=MealPlanICalTokenOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def delete_ical_token(self):
        """Disables the meal plan iCal feed"""
        return self._set_token(None)


@public_router.get("/{token}", response_class=Response)
def get_mealplan_ical_feed(
    token: str,
    query: Annotated[MealPlanICalQuery, Query()],
    session: Session = Depends(generate_session),
    translator: Translator = Depends(get_locale_provider),
) -> Response:
    """
    Public iCal feed of the household's meal plan. No authentication is required;
    access is controlled by the secret token in the URL.
    """
    if query.lang:
        translator = get_locale_provider(query.lang)
    feed = MealPlanICalService(session, translator).get_feed(token, query)
    if feed is None:
        raise not_found("Calendar not found")

    return Response(
        content=feed,
        media_type="text/calendar",
        headers={"Content-Disposition": 'inline; filename="mealplan.ics"', "Cache-Control": "no-cache"},
    )
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/services/scheduler/tasks/post_webhooks.py mealie/services/scheduler/tasks/create_timeline_events.py mealie/routes/_base/mixins.py mealie/routes/_base/base_controllers.py mealie/routes/_base/checks.py; cat mealie/core/exceptions.py mealie/schema/response/responses.py; grep -rn "meal" mealie/services/event_bus_service/event_bus_listeners.py mealie/repos/repository_factory.py mealie/app.py mealie/routes/spa/manifest.py mealie/schema/household/webhook.py mealie/db/models/users/users.py mealie/db/models/recipe/recipe.py
````
<details><summary>result, 2119 chars</summary>

````
<persisted-output>
Output too large (34.4KB). Full output saved to: /root/.claude/projects/-work-mealie/1bcb7df4-356e-42d8-b297-eb3a20d7eb78/tool-results/btxh9lhwo.txt

Preview (start and end):
from datetime import UTC, datetime

from pydantic import UUID4

from mealie.db.db_setup import session_context
from mealie.repos.all_repositories import get_repositories
from mealie.schema.household.webhook import WebhookOut
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.event_bus_service.event_bus_listeners import WebhookEventListener
from mealie.services.event_bus_service.event_bus_service import EventBusService
[… 32.5KB omitted …]
mealie/db/models/users/users.py:11:from mealie.db.models._model_utils.auto_init import AutoInitOptions, auto_init
mealie/db/models/users/users.py:12:from mealie.db.models._model_utils.datetime import NaiveDateTime
mealie/db/models/users/users.py:13:from mealie.db.models._model_utils.guid import GUID
mealie/db/models/users/users.py:21:    from ..household.mealplan import GroupMealPlan
mealie/db/models/users/users.py:105:    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship("GroupMealPlan", order_by="GroupMealPlan.date", **sp_args)
mealie/db/models/users/users.py:150:        from mealie.db.models.group import Group
mealie/db/models/users/users.py:151:        from mealie.db.models.household import Household
mealie/db/models/users/users.py:188:        from mealie.db.models.group import Group
mealie/db/models/users/users.py:189:        from mealie.db.models.household import Household
mealie/db/models/recipe/recipe.py:13:from mealie.db.models._model_utils.auto_init import AutoInitOptions, auto_init
mealie/db/models/recipe/recipe.py:14:from mealie.db.models._model_utils.datetime import NaiveDateTime, get_utc_today
mealie/db/models/recipe/recipe.py:15:from mealie.db.models._model_utils.guid import GUID
mealie/db/models/recipe/recipe.py:16:from mealie.db.models.recipe.ingredient import RecipeIngredientModel
mealie/db/models/recipe/recipe.py:78:    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
</persisted-output>
````
</details>

**5. Bash** 
````
grep -rn "can_manage_household\|can_manage\b" mealie --include=*.py | grep -v alembic; grep -rn "\.meals\b\|GroupMealPlan\b\|group_meal_plans" mealie --include=*.py | grep -v alembic/versions; ls tests/integration_tests/user_household_tests/ | grep -i meal; ls tests/unit_tests/services_tests/scheduler/*; ls mealie/alembic/versions | tail -3; uv run --frozen alembic -c mealie/alembic.ini heads 2>&1 | tail -3; cat mise.toml | sed -n '/py:migrate/,+15p;/dev:generate/,+10p'
````
<details><summary>result, 10152 chars</summary>

````
mealie/routes/households/controller_household_self_service.py:76:        target_user.can_manage = permissions.can_manage
mealie/routes/households/controller_household_self_service.py:77:        target_user.can_manage_household = permissions.can_manage_household
mealie/routes/_base/permissions.py:29:    Perm.GROUP_MANAGE: lambda user: user.can_manage,
mealie/routes/_base/permissions.py:30:    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
mealie/routes/users/_helpers.py:6:permission_attrs = ["can_invite", "can_manage", "can_manage_household", "can_organize", "admin"]
mealie/schema/household/household_permissions.py:8:    can_manage_household: bool = False
mealie/schema/household/household_permissions.py:9:    can_manage: bool = False
mealie/schema/user/user.py:131:    can_manage: bool = False
mealie/schema/user/user.py:132:    can_manage_household: bool = False
mealie/db/models/users/users.py:85:    can_manage_household: Mapped[bool | None] = mapped_column(Boolean, default=False)
mealie/db/models/users/users.py:86:    can_manage: Mapped[bool | None] = mapped_column(Boolean, default=False)
mealie/db/models/users/users.py:124:            "can_manage_household",
mealie/db/models/users/users.py:125:            "can_manage",
mealie/db/models/users/users.py:220:        self, admin, can_manage_household=False, can_manage=False, can_invite=False, can_organize=False, **_
mealie/db/models/users/users.py:226:            can_manage_household (bool):
mealie/db/models/users/users.py:227:            can_manage (bool):
mealie/db/models/users/users.py:233:            self.can_manage_household = True
mealie/db/models/users/users.py:234:            self.can_manage = True
mealie/db/models/users/users.py:239:            self.can_manage_household = can_manage_household
mealie/db/models/users/users.py:240:            self.can_manage = can_manage
mealie/repos/repository_users.py:82:                    User.can_manage_household.desc().nulls_last(),
mealie/services/user_services/registration_service.py:41:            can_manage=new_group,
mealie/services/user_services/registration_service.py:42:            can_manage_household=new_group,
mealie/routes/households/controller_mealplan.py:50:        return self.repos.meals
mealie/schema/meal_plan/new_meal.py:12:from mealie.db.models.household import GroupMealPlan
mealie/schema/meal_plan/new_meal.py:134:            selectinload(GroupMealPlan.recipe).options(*RecipeSummary.loader_options()),
mealie/schema/meal_plan/new_mea
... [7652 more characters]
````
</details>

**6. Bash** 
````
cat mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py
````
<details><summary>result, 24819 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import not_found
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderUpdate,
    PlanEntryType,
    RandomPlanEntryCreate,
)
from mealie.schema.meal_plan.plan_rules import PlanRulesDay
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services.event_bus_service.event_types import (
    EventMealplanBulkData,
    EventMealplanData,
    EventOperation,
    EventTypes,
)
from mealie.services.query_filter.builder import QueryFilterBuilder

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
}
"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""


@controller(router)
class GroupMealplanController(BaseCrudController):
    @cached_property
    def repo(self) -> RepositoryMeals:
        return self.repos.meals

    @cached_property
    def group_recipes(self):
        # Entries may reference recipes from any household in the group, so the household-scoped repo is too narrow.
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes

    def _require_group_recipe(self, recipe_id: UUID | None) -> None:
        if recipe_id is not None and self.group_recipes.get_one(
... [22319 more characters]
````
</details>

**7. Bash** 
````
cat mealie/schema/meal_plan/new_meal.py mealie/db/models/household/mealplan.py mealie/services/household_services/mealplan_ical_service.py
````
<details><summary>result, 20128 chars</summary>

````
import datetime
from datetime import date, timedelta
from enum import StrEnum
from typing import Annotated
from uuid import UUID

from pydantic import ConfigDict, Field, field_validator, model_validator
from pydantic_core.core_schema import ValidationInfo
from sqlalchemy.orm import selectinload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.household import GroupMealPlan
from mealie.db.models.users.users import User
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
from mealie.schema.recipe.recipe import RecipeSummary
from mealie.schema.response.pagination import PaginationBase


class PlanEntryType(StrEnum):
    breakfast = "breakfast"
    lunch = "lunch"
    dinner = "dinner"
    side = "side"
    snack = "snack"
    drink = "drink"
    dessert = "dessert"


WEEK_ENTRY_LENGTH = timedelta(days=6)
"""How far `end_date` is from `date` on an entry planned for a week instead of a specific day"""


def validate_end_date(value: date | None, info: ValidationInfo) -> date | None:
    """Only single-day entries (no `end_date`) and week entries are supported"""
    start = info.data.get("date")
    if value is not None and start is not None and value != start + WEEK_ENTRY_LENGTH:
        raise ValueError(f"`end_date` must be empty or {WEEK_ENTRY_LENGTH.days} days after `date`")

    return value


class RandomPlanEntryCreate(MealieModel):
    date: date
    end_date: datetime.date | None = None
    entry_type: PlanEntryType = PlanEntryType.dinner

    _validate_end_date = field_validator("end_date")(validate_end_date)


class PlanEntryReorderUpdate(MealieModel):
    date: date
    end_date: datetime.date | None = None
    entry_ids: list[int]

    _validate_end_date = field_validator("end_date")(validate_end_date)


MAX_COPY_RANGE_DAYS = 31
"""The most days, both ends included, a single meal plan copy can cover"""


class PlanEntryCopyMode(StrEnum):
    """What a copy does with entries already on the target days"""

    append = "append"
    replace = "replace"  # type: ignore[assignment]  # shadows `str.replace`, which is never needed here
    skip = "skip"


class PlanEntryCopyCreate(MealieModel):
    start_date: date
    end_date: date
    """The last day to copy (included)"""
    target_start_date: date
    mode: PlanEntryCopyMode = PlanEntryCopyMode.append

    @model_validator(mode="after")
    def validate_range(self):
        length = self.end_date - self.st
... [17628 more characters]
````
</details>

**8. Bash** 
````
cat mealie/services/scheduler/tasks/post_webhooks.py; sed -n 120,230p mealie/services/event_bus_service/event_bus_listeners.py; cat mealie/services/scheduler/tasks/create_timeline_events.py
````
<details><summary>result, 12372 chars</summary>

````
from datetime import UTC, datetime

from pydantic import UUID4

from mealie.db.db_setup import session_context
from mealie.repos.all_repositories import get_repositories
from mealie.schema.household.webhook import WebhookOut
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.event_bus_service.event_bus_listeners import WebhookEventListener
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import (
    INTERNAL_INTEGRATION_ID,
    Event,
    EventBusMessage,
    EventDocumentType,
    EventOperation,
    EventTypes,
    EventWebhookData,
)

last_ran = datetime.now(UTC)


def post_group_webhooks(
    start_dt: datetime | None = None, group_id: UUID4 | None = None, household_id: UUID4 | None = None
) -> None:
    """Post webhook events to specified group, or all groups"""

    global last_ran

    # if not specified, start the query at the last time the service ran
    start_dt = start_dt or last_ran

    # end the query at the current time
    last_ran = end_dt = datetime.now(UTC)

    if group_id is None:
        # publish the webhook event to each group's event bus

        with session_context() as session:
            repos = get_repositories(session)
            groups_data = repos.groups.page_all(PaginationQuery(page=1, per_page=-1))
            group_ids = [group.id for group in groups_data.items]

    else:
        group_ids = [group_id]

    """
    At this time only mealplan webhooks are supported. To add support for more types,
    add a dispatch event for that type here (e.g. EventDocumentType.recipe_bulk_report) and
    handle the webhook data in the webhook event bus listener
    """

    event_type = EventTypes.webhook_task
    event_document_data = EventWebhookData(
        document_type=EventDocumentType.mealplan,
        operation=EventOperation.info,
        webhook_start_dt=start_dt,
        webhook_end_dt=end_dt,
    )

    for group_id in group_ids:
        if household_id is None:
            with session_context() as session:
                household_repos = get_repositories(session, group_id=group_id)
                households_data = household_repos.households.page_all(PaginationQuery(page=1, per_page=-1))
                household_ids = [household.id for household in households_data.items]
        else:
            household_ids = [household_id]

        for household_id in household_ids:
            event_bus = EventBu
... [9872 more characters]
````
</details>

**9. Bash** 
````
cat mealie/routes/_base/mixins.py mealie/routes/_base/permissions.py mealie/routes/_base/checks.py mealie/core/exceptions.py; sed -n 1,80p mealie/schema/response/responses.py; sed -n 100,200p mealie/routes/_base/base_controllers.py
````
<details><summary>result, 14420 chars</summary>

````
import sqlite3
from collections.abc import Callable
from logging import Logger

import sqlalchemy.exc
from fastapi import HTTPException, status
from pydantic import UUID4, BaseModel

from mealie.core.config import get_app_settings
from mealie.repos.repository_generic import RepositoryGeneric
from mealie.routes._base.permissions import not_found
from mealie.schema.response import ErrorResponse


def is_postgres() -> bool:
    return get_app_settings().DB_ENGINE == "postgres"


def is_unique_violation(ex: sqlalchemy.exc.IntegrityError) -> bool:

    try:
        import psycopg2  # noqa: I001

        if is_postgres() and isinstance(ex.orig, psycopg2.Error):
            return getattr(ex.orig, "pgcode", None) == "23505"

    except ImportError:
        pass

    if isinstance(ex.orig, sqlite3.Error):
        return getattr(ex.orig, "sqlite_errorcode", None) == sqlite3.SQLITE_CONSTRAINT_UNIQUE

    return False


class HttpRepo[C: BaseModel, R: BaseModel, U: BaseModel]:
    """
    The HttpRepo[C, R, U] class is a mixin class that provides a common set of methods for CRUD operations.
    This class is intended to be used in a composition pattern where a class has a mixin property. For example:

    ```
    class MyClass:
        def __init__(self, repo, logger):
            self.mixins = HttpRepo(repo, logger)
    ```

    """

    repo: RepositoryGeneric
    exception_msgs: Callable[[type[Exception]], str] | None
    default_message: str = "An unexpected error occurred."

    def __init__(
        self,
        repo: RepositoryGeneric,
        logger: Logger,
        exception_msgs: Callable[[type[Exception]], str] | None = None,
        default_message: str | None = None,
    ) -> None:
        self.repo = repo
        self.logger = logger
        self.exception_msgs = exception_msgs

        if default_message:
            self.default_message = default_message

    def get_exception_message(self, ext: Exception) -> str:
        if self.exception_msgs:
            return self.exception_msgs(type(ext))
        return self.default_message

    def handle_exception(self, ex: Exception) -> None:
        # Cleanup
        self.logger.exception(ex)
        self.repo.session.rollback()

        # Respond
        msg = self.get_exception_message(ex)

        if isinstance(ex, sqlalchemy.exc.NoResultFound):
            raise HTTPException(
                status.HTTP_404_NOT_FOUND,
                detail=ErrorResponse.respond(message=msg, exception=str(ex)),
       
... [11920 more characters]
````
</details>

**10. Bash** 
````
cat mealie/repos/repository_generic.py; cat mealie/routes/households/controller_mealplan_rules.py; grep -n "mealplan\|not.found\|unauthorized\|permission\|forbidden" -i mealie/lang/messages/en-US.json
````
<details><summary>result, 25067 chars</summary>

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
        
... [22567 more characters]
````
</details>

**11. Bash** 
````
cat mealie/alembic/versions/2026-11-25*; ls mealie/alembic; cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py | sed -n 1,90p; sed -n 1,60p tests/integration_tests/user_household_tests/test_group_mealplan.py
````
<details><summary>result, 8242 chars</summary>

````
"""add meal plan position

Revision ID: a136609cde0f
Revises: 08880d089634
Create Date: 2026-11-25 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op


# revision identifiers, used by Alembic.
revision = "a136609cde0f"
down_revision: str | None = "08880d089634"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.add_column(sa.Column("position", sa.Integer(), nullable=True))

    connection = op.get_bind()
    rows = connection.execute(
        sa.text(
            """
            SELECT group_meal_plans.id, users.household_id, group_meal_plans.date,
                   group_meal_plans.end_date
            FROM group_meal_plans
            LEFT JOIN users ON users.id = group_meal_plans.user_id
            ORDER BY users.household_id, group_meal_plans.date,
                     group_meal_plans.end_date,
                     CASE group_meal_plans.entry_type
                         WHEN 'breakfast' THEN 0 WHEN 'lunch' THEN 1 WHEN 'dinner' THEN 2
                         WHEN 'side' THEN 3 WHEN 'snack' THEN 4 WHEN 'drink' THEN 5
                         WHEN 'dessert' THEN 6 ELSE 7
                     END,
                     group_meal_plans.created_at DESC, group_meal_plans.id
            """
        )
    ).mappings()

    positions_by_day = {}
    updates = []
    for row in rows:
        # use end_date to distinguish day and week lists that share the same start date
        position_bucket = (row["household_id"], row["date"], row["end_date"] is not None)
        position = positions_by_day.get(position_bucket, 0)
        updates.append({"id": row["id"], "position": position})
        positions_by_day[position_bucket] = position + 1

    if updates:
        connection.execute(
            sa.text("UPDATE group_meal_plans SET position = :position WHERE id = :id"),
            updates,
        )

    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.alter_column("position", existing_type=sa.Integer(), nullable=False)


def downgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.drop_column("position")
README
alembic.ini
env.py
script.py.mako
versions
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event, select

from mealie.db.d
... [5742 more characters]
````
</details>

**12. Bash** 
````
ls tests/fixtures; cat tests/fixtures/fixture_users.py | head -150; grep -rn "can_manage_household" tests | head; cat mealie/routes/households/__init__.py; grep -rn "mealplan\|meal_plan\|meals" mealie/routes --include=*.py -il; sed -n 60,100p mealie/lang/messages/en-US.json
````
<details><summary>result, 9176 chars</summary>

````
__init__.py
fixture_admin.py
fixture_database.py
fixture_multitenant.py
fixture_recipe.py
fixture_shopping_lists.py
fixture_users.py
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
        "user
... [6676 more characters]
````
</details>

**13. Bash** 
````
grep -rn "class UserBase\|class PrivateUser\|def controller" -A5 mealie/schema/user/user.py | head -60; grep -rn "exception_handler\|RequestValidationError" mealie/app.py mealie/routes/handlers.py; grep -rn "def get_current_user" -A40 mealie/core/dependencies/dependencies.py | head -60; grep -n "PlanEntry" -B2 -A14 frontend/app/lib/api/types/meal-plan.ts | head -80
````
<details><summary>result, 4944 chars</summary>

````
114:class UserBase(MealieModel):
115-    id: UUID4 | None = None
116-    username: str | None = None
117-    full_name: str | None = None
118-    email: Annotated[str, StringConstraints(to_lower=True, strip_whitespace=True)]
119-    auth_method: AuthMethod = AuthMethod.MEALIE
--
209:class PrivateUser(UserOut):
210-    password: str
211-    login_attemps: int = 0
212-    locked_at: datetime | None = None
213-    tokens_valid_after: datetime | None = None
214-    external_avatar_hash: str | None = None
mealie/routes/handlers.py:2:from fastapi.exceptions import RequestValidationError
mealie/routes/handlers.py:24:    @app.exception_handler(RequestValidationError)
mealie/routes/handlers.py:25:    async def validation_exception_handler(request: Request, exc: RequestValidationError):
mealie/routes/handlers.py:31:    return validation_exception_handler
102:def get_current_user(
103-    token: str = Depends(get_auth_token),
104-    session=Depends(generate_session),
105-) -> PrivateUser:
106-    try:
107-        payload = jwt.decode(token, settings.SECRET, algorithms=[ALGORITHM])
108-        user_id: str | None = payload.get("sub")
109-        long_token: str | None = payload.get("long_token")
110-
111-        if long_token is not None:
112-            return validate_long_live_token(session, token, payload.get("id"))
113-
114-        if user_id is None:
115-            raise credentials_exception
116-
117-        token_data = TokenData(user_id=user_id)
118-    except PyJWTError as e:
119-        raise credentials_exception from e
120-
121-    repos = get_repositories(session, group_id=None, household_id=None)
122-
123-    user = repos.users.get_one(token_data.user_id, "id", any_case=False)
124-
125-    # If we don't commit here, lazy-loads from user relationships will leave some table lock in postgres
126-    # which can cause quite a bit of pain further down the line
127-    session.commit()
128-    if user is None:
129-        raise credentials_exception
130-
131-    # A password change invalidates everything issued before it. Tokens minted before `iat` existed
132-    # carry no issue time, and since they necessarily predate any password change, they fail closed.
133-    if user.tokens_valid_after is not None:
134-        issued_at = payload.get("iat")
135-        if issued_at is None or issued_at < user.tokens_valid_after.timestamp():
136-            raise credentials_exception
137-
138-    return user
139-
140-
141-async def get_integration_id(token: str = De
... [2444 more characters]
````
</details>

**14. Bash** 
````
grep -rn "a136609cde0f" --include=*.py . | grep -v "alembic/versions"; grep -rn "meal_entries\|meals\b" mealie --include=*.py | grep -v "alembic/versions\|repos\.meals\|self\.meals"; grep -n "def combine_filters" -A20 mealie/services/query_filter/builder.py; grep -n "relationship\|filterable\|FilterableColumn" mealie/services/query_filter/builder.py | head -20; grep -rn "entries changed\|MealPlanEntriesChanged" tests frontend/app --include=*.py --include=*.ts --include=*.vue; grep -n "mealplan" -i tests/integration_tests/test_route_permissions.py; grep -rn "api_routes\|def main\|frontend" dev/code-generation/main.py | head
````
<details><summary>result, 3242 chars</summary>

````
mealie/routes/households/controller_mealplan.py:10:from mealie.repos.repository_meals import RepositoryMeals
mealie/routes/households/controller_mealplan.py:172:    def get_todays_meals(self):
mealie/db/models/recipe/recipe.py:78:    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
mealie/db/models/household/mealplan.py:74:    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", back_populates="meal_entries", uselist=False)
mealie/repos/repository_factory.py:80:from .repository_meals import RepositoryMeals
mealie/repos/repository_factory.py:458:    def meals(self) -> RepositoryMeals:
233:    def combine_filters(cls, *filter_strings: str | None) -> str:
234-        """
235-        Combine filter strings into one filter string joined by `AND`, ignoring empty ones.
236-
237-        Validates each sub-filter individually, throwing an HTTPException if any are invalid.
238-        """
239-
240-        parts: list[str] = []
241-        for filter_string in filter_strings:
242-            if not filter_string:
243-                continue
244-
245-            try:
246-                cls(filter_string)
247-            except ValueError as e:
248-                raise HTTPException(status_code=400, detail=str(e)) from e
249-
250-            parts.append(f"({filter_string})")
251-
252-        return " AND ".join(parts)
253-
27:    """Raised when trying to filter by an unfilterable field"""
68:        self, attribute_name: str, relationship: RelationalKeyword | RelationalOperator, value: str | list[str]
71:        self.relationship = relationship
80:        # validate relationship/value pairs
81:        if relationship in [
87:                f"invalid query string: {relationship.value} must be given a list of values"
91:        if relationship is RelationalKeyword.IS or relationship is RelationalKeyword.IS_NOT:
94:                    f'invalid query string: "{relationship.value}" can only be used with "NULL", not "{value}"'
105:        return f"[{self.attribute_name} {self.relationship.value} {self.value}]"
124:            if self.relationship is RelationalKeyword.LIKE or self.relationship is RelationalKeyword.NOT_LIKE:
127:                        f'invalid query string: "{self.relationship.value}" can only be used with string columns'
158:            relational_operator=self.relationship,
280:        collect_relationships: RelationshipChain | None = None,
283:        Take an attribute string and traverse a database model and its relatio
... [742 more characters]
````
</details>

I've read the meal plan code and the notes. Now checking whether recipe queries can read plan entries indirectly, then I'll implement.


**15. Bash** 
````
sed -n 278,360p mealie/services/query_filter/builder.py; sed -n 70,100p mealie/db/models/recipe/recipe.py; grep -rn "class FilterableColumn" -B3 -A15 mealie/db/models/_model_base.py; grep -n "mealplans\|GroupMealPlan" mealie/db/models/group/group.py mealie/db/models/users/users.py
````
<details><summary>result, 6385 chars</summary>

````
        model: type[Model],
        *,
        collect_relationships: RelationshipChain | None = None,
    ) -> tuple[type[SqlAlchemyBase], InstrumentedAttribute]:
        """
        Take an attribute string and traverse a database model and its relationships to get the desired
        model and model attribute. Optionally collect the relationships traversed on the way, which can then
        be applied with `_wrap_in_relationships` when filtering or `_aggregate_over_relationships` when ordering.

        If the attribute string is invalid, raises a `ValueError`.

        For instance, the attribute string "user.name" on `RecipeModel`
        will return the `User` model's `name` attribute.

        Works with shallow attributes (e.g. "slug" from `RecipeModel`)
        and arbitrarily deep ones (e.g. "recipe.group.preferences" on `RecipeTimelineEvent`).
        """
        mapper: Mapper
        model_attr: InstrumentedAttribute | None = None

        attribute_chain = decamelize(attr_string).split(".")
        if not attribute_chain:
            raise ValueError("invalid query string: attribute name cannot be empty")

        current_model: type[SqlAlchemyBase] = model
        for i, attribute_link in enumerate(attribute_chain):
            try:
                model_attr = getattr(current_model, attribute_link)

                # proxied attributes can't be joined to the query directly, so we need to inspect the proxy
                # and get the actual model and its attribute
                if isinstance(model_attr, AssociationProxyInstance):
                    proxied_attribute_link = model_attr.target_collection
                    next_attribute_link = model_attr.value_attr
                    model_attr = getattr(current_model, proxied_attribute_link)

                    mapper = sa.inspect(current_model)
                    relationship = mapper.relationships[proxied_attribute_link]
                    if collect_relationships is not None:
                        collect_relationships.append((model_attr, relationship.uselist))
                    current_model = relationship.mapper.class_
                    model_attr = getattr(current_model, next_attribute_link)

                # at the end of the chain there are no more relationships to inspect
                if i == len(attribute_chain) - 1:
                    break

                mapper = sa.inspect(current_model)
                relationship = mapper.relationships[attribute_link]
  
... [3885 more characters]
````
</details>

**16. Bash** 
````
grep -rniE "meal_?entries|mealplans\.(date|entry)" frontend/app docs/docs tests mealie/services --include=*.* 2>/dev/null | grep -v "node_modules" | head -20
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

Recipe query filters can follow `mealEntries.*` into the plan, so suggestions would count there too. Looking at how the builder joins relationships.


**17. Bash** 
````
sed -n 160,232p mealie/services/query_filter/builder.py; sed -n 357,520p mealie/services/query_filter/builder.py; grep -n "relationship\|any(\|has(" mealie/services/query_filter/builder.py | sed -n 20,60p
````
<details><summary>result, 13293 chars</summary>

````
        )


RelationshipChain = list[tuple[InstrumentedAttribute, bool]]


class QueryFilterBuilder:
    l_group_sep: str = "("
    r_group_sep: str = ")"
    group_seps: set[str] = {l_group_sep, r_group_sep}

    l_list_sep: str = "["
    r_list_sep: str = "]"
    list_item_sep: str = ","

    @staticmethod
    def _split_list_values(list_value_string: str) -> list[str]:
        """Split list items on commas outside of quoted strings."""
        values: list[str] = []
        current_value: list[str] = []
        in_quotes = False

        for character in list_value_string:
            if character == '"':
                in_quotes = not in_quotes

            if character == QueryFilterBuilder.list_item_sep and not in_quotes:
                values.append("".join(current_value).strip())
                current_value = []
            else:
                current_value.append(character)

        values.append("".join(current_value).strip())
        return values

    def __init__(self, filter_string: str) -> None:
        # parse filter string
        components = QueryFilterBuilder._break_filter_string_into_components(filter_string)
        base_components = QueryFilterBuilder._break_components_into_base_components(components)
        QueryFilterBuilder._validate_parenthesis(base_components)

        # parse base components into a filter group
        self.filter_components = QueryFilterBuilder._parse_base_components_into_filter_components(base_components)

    def __repr__(self) -> str:
        joined = " ".join(
            [
                str(component.value if isinstance(component, LogicalOperator) else component)
                for component in self.filter_components
            ],
        )

        return f"<<{joined}>>"

    @staticmethod
    def _validate_parenthesis(base_components: list[str | list[str]]) -> None:
        """Validate that every group is opened before it's closed, and that all groups are closed."""

        VALUE_ERROR = ValueError("invalid query string: parenthesis are unbalanced")

        depth = 0
        for base_component in base_components:
            if base_component == QueryFilterBuilder.l_group_sep:
                depth += 1
            elif base_component == QueryFilterBuilder.r_group_sep:
                depth -= 1
                if depth < 0:
                    raise VALUE_ERROR

        if depth:
            raise VALUE_ERROR

    @classmethod
            join_conditions.append(relationship.primaryjoin)
  
... [10793 more characters]
````
</details>

Plan settled. Implementing now.


**18. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

M = "mealie/db/models/household/mealplan.py"
sub(M, "from sqlalchemy import Column, Date, Float, ForeignKey, Integer, String, Table, UniqueConstraint, orm\n",
"""from sqlalchemy import (
    Boolean,
    Column,
    ColumnElement,
    Date,
    Float,
    ForeignKey,
    Integer,
    String,
    Table,
    UniqueConstraint,
    orm,
)
""")
sub(M, """    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0)
""", """    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0)
    suggested: FilterableColumn[bool] = mapped_column(Boolean, nullable=False, default=False)
""")
sub(M, """    @auto_init()
    def __init__(self, **_) -> None:
        pass
""", """    @auto_init()
    def __init__(self, **_) -> None:
        pass

    @classmethod
    def is_planned(cls) -> ColumnElement[bool]:
        \"\"\"A suggestion is not planned. All reads of the meal plan use this, except a list that asks for suggestions\"\"\"
        return cls.suggested.is_(False)

    @classmethod
    def related_row_criteria(cls) -> ColumnElement[bool]:
        \"\"\"The rows that a query filter sees when it gets to this model through a relationship\"\"\"
        return cls.is_planned()
""", 2) if False else None
s = Path(M).read_text()
i = s.index("class GroupMealPlan(SqlAlchemyBase")
Path(M).write_text(s[:i] + s[i:] + """
    @classmethod
    def is_planned(cls) -> ColumnElement[bool]:
        \"\"\"Filter for the entries that are not suggestions\"\"\"
        return cls.suggested.is_(False)

    @classmethod
    def related_row_criteria(cls) -> ColumnElement[bool]:
        \"\"\"The rows that a query filter sees when it gets to this model through a relationship\"\"\"
        return cls.is_planned()
""")

B = "mealie/services/query_filter/builder.py"
sub(B, """            join_conditions.append(relationship.primaryjoin)
            if relationship.secondary is not None:
                join_conditions.append(relationship.secondaryjoin)
""", """            join_conditions.append(relationship.primaryjoin)
            if relationship.secondary is not None:
                join_conditions.append(relationship.secondaryjoin)
            join_conditions.extend(QueryFilterBuilder._related_row_criteria(relationship_attr))
""")
sub(B, """        for relationship_attr, uselist in reversed(relationships):
            element = relationship_attr.any(element) if uselist""", """        for relationship_attr, uselist in reversed(relationships):
            element = sa.and_(*QueryFilterBuilder._related_row_criteria(relationship_attr), element)
            element = relationship_attr.any(element) if uselist""")
sub(B, """    @staticmethod
    def _wrap_in_relationships(""", """    @staticmethod
    def _related_row_c
... [20124 more characters]
````
<details><summary>result, 1511 chars</summary>

````
1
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
 M docs/product.md
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/household_services/mealplan_ical_service.py
 M mealie/services/query_filter/builder.py
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d1f7a92b58_add_meal_plan_suggestions.py
````
</details>

**19. Bash** 
````
uv run --frozen ruff format mealie tests dev 2>&1 | tail -2; git status --short; sed -n 150,260p dev/code-generation/gen_ts_types.py; which pnpm npx node json2ts; sed -n 1,60p dev/code-generation/main.py
````
<details><summary>result, 7211 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
728 files left unchanged
 M docs/product.md
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/household_services/mealplan_ical_service.py
 M mealie/services/query_filter/builder.py
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d1f7a92b58_add_meal_plan_suggestions.py
                    continue

                if type_name := extract_type_name(line):
                    if not contains_number(type_name):
                        continue

                    replacement_map[type_name] = remove_numbers(type_name)
                    if ";" not in line:
                        wait_for_semicolon = True
                    lines_to_skip.add(i)

                elif type_name := extract_interface_name(line):
                    if not contains_number(type_name):
                        continue

                    replacement_map[type_name] = remove_numbers(type_name)
                    if "}" not in line:
                        wait_for_close_bracket = True
                    lines_to_skip.add(i)

                elif skip_comments and is_comment_line(line):
                    lines_to_skip.add(i)

                # we've passed the opening comments and empty line at the header
                elif not skip_comments and not line.strip():
                    skip_comments = True

        # Second pass: rewrite or remove lines as needed.
        # We have to do two passes here because definitions don't always appear in the same order as their usage.
        lines = []
        with open(file) as f:
            for i, line in enumerate(f.readlines()):
                if i in lines_to_skip:
                    continue

                if type_name := extract_property_type_name(line):
                    if type_name in replacement_map:
                        line = line.replace(type_name, replacement_m
... [4711 more characters]
````
</details>

**20. Bash** 
````
git diff --stat mealie/schema; git diff mealie/schema/group/__init__.py | head -30; grep -n "json2ts\|Module Error\|command not\|rror" /tmp/gen.log | head; grep -n "json2ts\|def generate_typescript_defs" -B2 -A3 dev/code-generation/gen_ts_types.py | head -40; grep -n "json-schema-to\|\"lint\"" frontend/package.json
````
<details><summary>result, 2878 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 50 ++++++++++++------------
 mealie/schema/meal_plan/new_meal.py |  2 +
 mealie/schema/openai/__init__.py    |  4 +-
 mealie/schema/recipe/__init__.py    | 76 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  | 16 ++++----
 mealie/schema/user/__init__.py      | 14 +++----
 9 files changed, 100 insertions(+), 98 deletions(-)
diff --git a/mealie/schema/group/__init__.py b/mealie/schema/group/__init__.py
index 5c5ff7b..563d093 100644
--- a/mealie/schema/group/__init__.py
+++ b/mealie/schema/group/__init__.py
@@ -22,14 +22,12 @@ from .group_seeder import SeederConfig
 from .group_statistics import GroupStorage
 
 __all__ = [
-    "GroupPreferencesCreate",
-    "GroupPreferencesOut",
-    "GroupPreferencesUpdate",
     "GroupDataExport",
+    "GroupAdminUpdate",
+    "SeederConfig",
     "DataMigrationCreate",
     "SupportedMigrations",
-    "SeederConfig",
-    "GroupAdminUpdate",
+    "GroupStorage",
     "AIPromptMode",
     "AIPromptOut",
     "AIPromptOverrideCreate",
@@ -43,5 +41,7 @@ __all__ = [
     "AIProviderSummary",
     "AIProviderTestResult",
     "AIProviderUpdate",
-    "GroupStorage",
+    "GroupPreferencesCreate",
+    "GroupPreferencesOut",
+    "GroupPreferencesUpdate",
8:Found 13 errors (13 fixed, 0 remaining).
14:ERROR    2026-12-25T13:03:11 - Module Error: /work/mealie/mealie/schema/user
47:pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
50:    For further information visit https://errors.pydantic.dev/2.14/v/missing
51:ERROR    2026-12-25T13:03:11 - Module Error: /work/mealie/mealie/schema/user
84:pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
87:    For further information visit https://errors.pydantic.dev/2.14/v/missing
88:ERROR    2026-12-25T13:03:11 - Module Error: /work/mealie/mealie/schema/recipe
97:Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
98:ERROR    2026-12-25T13:03:11 - Module Error: /work/mealie/mealie/schema/recipe
120-    def clean_output_file(file: Path) -> None:
121-        """
122:        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
123-        Our Python code (hopefully) doesn't have any duplicate enum names, o
... [378 more characters]
````
</details>

The codegen stopped because `json2ts` and the frontend packages are missing. I'll revert the reorder-only noise and try to install the tools inside the repo.


**21. Bash** 
````
git checkout -q mealie/schema/*/__init__.py && mkdir -p .tmp-tools && (timeout 200 npm install --no-audit --no-fund --prefix .tmp-tools --cache .tmp-tools/cache json-schema-to-typescript 2>&1 | tail -3); ls .tmp-tools/node_modules/.bin | grep json2ts; (cd frontend && timeout 300 pnpm install --frozen-lockfile 2>&1 | tail -5); git status --short
````
<details><summary>result, 782 chars</summary>

````
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
json2ts
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Already up to date
Done in 348ms using pnpm v11.28.12
 M docs/product.md
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/household_services/mealplan_ical_service.py
 M mealie/services/query_filter/builder.py
?? .tmp-tools/
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d1f7a92b58_add_meal_plan_suggestions.py
````
</details>

**22. Bash** 
````
ls frontend/node_modules 2>&1 | head -3; ls frontend/node_modules/.bin 2>/dev/null | grep -c .; PATH=$PWD/.tmp-tools/node_modules/.bin:$PATH uv run --frozen python dev/code-generation/main.py > /tmp/gen.log 2>&1; echo $?; grep -n "ERROR\|Error" /tmp/gen.log | head; git status --short
````
<details><summary>result, 2136 chars</summary>

````
@mdi
@nuxt
@nuxtjs
13
1
14:ERROR    2026-12-25T13:03:34 - Module Error: /work/mealie/mealie/schema/user
47:pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
51:ERROR    2026-12-25T13:03:34 - Module Error: /work/mealie/mealie/schema/user
84:pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
140:Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
177:    raise CalledProcessError(retcode, process.args,
179:subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M docs/product.md
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/household_services/mealplan_ical_service.py
 M mealie/services/query_filter/builder.py
?? .tmp-tools/
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d1f7a92b58_add_meal_plan_suggestions.py
````
</details>

**23. Bash** 
````
sed -n 14,50p /tmp/gen.log | tail -15; git diff frontend/; (cd frontend && timeout 250 pnpm exec nuxt prepare 2>&1 | tail -4); git status --short frontend
````
<details><summary>result, 4087 chars</summary>

````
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
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
diff --git a/frontend/app/lib/api/types/analytics.ts b/frontend/app/lib/api/types/analytics.ts
index 43cb236..f0eb9d4 100644
--- a/frontend/app/lib/api/types/analytics.ts
+++ b/frontend/app/lib/api/types/analytics.ts
@@ -1,5 +1,5 @@
 /* tslint:disable */
-
+/* eslint-disable */
 /**
 /* This file was automatically generated from pydantic models by running pydantic2ts.
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 6272589..23dcdf6 100644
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
-  recipeS
... [1587 more characters]
````
</details>

**24. Bash** 
````
PRODUCTION=false PATH=$PWD/.tmp-tools/node_modules/.bin:$PATH uv run --frozen python dev/code-generation/main.py > /tmp/gen.log 2>&1; echo $?; grep -n "ERROR\|Error" /tmp/gen.log | head; git status --short
````
<details><summary>result, 1296 chars</summary>

````
0
182:                             [ErrorResponse,                                    
192:                             [DateError,                                        
193:                             DateTimeError,                                     
194:                             DurationError,                                     
195:                             TimeError]                                         
 M docs/product.md
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/household_services/mealplan_ical_service.py
 M mealie/services/query_filter/builder.py
 M tests/utils/api_routes/__init__.py
?? .tmp-tools/
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d1f7a92b58_add_meal_plan_suggestions.py
````
</details>

Codegen now runs cleanly. Reverting the reorder-only `__init__.py` noise, then checking frontend type usage and writing tests.


**25. Bash** 
````
git checkout -q mealie/schema/*/__init__.py && rm -rf .tmp-tools && git diff tests/utils/api_routes; grep -rn "PlanEntryOut\b\|PlanEntry\b.*= {\|as PlanEntry" frontend/app --include=*.test.ts --include=*.spec.ts | head; grep -rln "PlanEntryOut" frontend/app | head; grep -n "vue-tsc\|typecheck\|\"test" frontend/package.json
````
<details><summary>result, 2154 chars</summary>

````
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..b910da2 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -439,6 +439,11 @@ def households_mealplans_item_id(item_id):
     return f"{prefix}/households/mealplans/{item_id}"
 
 
+def households_mealplans_item_id_accept(item_id):
+    """`/api/households/mealplans/{item_id}/accept`"""
+    return f"{prefix}/households/mealplans/{item_id}/accept"
+
+
 def households_mealplans_rules_item_id(item_id):
     """`/api/households/mealplans/rules/{item_id}`"""
     return f"{prefix}/households/mealplans/rules/{item_id}"
frontend/app/composables/__tests__/use-mealplan-scale.test.ts:4:import type { PlanEntryOut } from "~/lib/api/types/meal-plan";
frontend/app/composables/__tests__/use-mealplan-scale.test.ts:7:function createMeal(overrides: Partial<PlanEntryOut> = {}): PlanEntryOut {
frontend/app/composables/__tests__/use-group-mealplan.test.ts:3:import type { PlanEntryOut } from "~/lib/api/types/meal-plan";
frontend/app/composables/__tests__/use-group-mealplan.test.ts:10:function createMeal(id: number, overrides: Partial<PlanEntryOut> = {}): PlanEntryOut {
frontend/app/components/Domain/Mealplan/MealPlanScaleControl.test.ts:6:import type { PlanEntryOut } from "~/lib/api/types/meal-plan";
frontend/app/components/Domain/Mealplan/MealPlanScaleControl.test.ts:21:const meal: PlanEntryOut = makePlanEntry({
frontend/app/composables/__tests__/use-mealplan-scale.test.ts
frontend/app/composables/__tests__/use-group-mealplan.test.ts
frontend/app/composables/use-mealplan-scale.ts
frontend/app/composables/use-group-mealplan.ts
frontend/app/lib/api/user/group-mealplan.ts
frontend/app/lib/api/types/meal-plan.ts
frontend/app/tests/factories.ts
frontend/app/pages/household/mealplan/planner/edit.vue
frontend/app/pages/household/mealplan/planner/view.vue
frontend/app/components/Domain/Household/GroupMealPlanEntryDialog.vue
14:    "test": "vitest",
15:    "test:ci": "vitest --watch=false",
16:    "test:coverage": "vitest run --coverage",
17:    "test:ui": "pnpm run vitest --api.host=0.0.0.0 --ui --coverage",
````
</details>

**26. Bash** 
````
sed -n 225,300p tests/integration_tests/user_household_tests/test_group_mealplan_ical.py; sed -n 1,80p tests/unit_tests/services_tests/scheduler/tasks/test_create_timeline_events.py; grep -n "def test\|get_meals_by\|WebhookEventListener" tests/unit_tests/services_tests/scheduler/tasks/test_post_webhook.py; grep -n "EventBusService\|monkeypatch" tests/integration_tests/user_household_tests/test_group_mealplan_copy.py | head
````
<details><summary>result, 7176 chars</summary>

````
        json=HouseholdPreferencesUpdate(first_day_of_week=1).model_dump(by_alias=True),
        headers=user.token,
    )
    assert response.status_code == 200
    assert get_feed(api_client, token).status_code == 200


def test_ical_token_requires_manage_household(api_client: TestClient, user_tuple: list[TestUser]):
    manager, member = user_tuple
    for test_user, can_manage in [(manager, True), (member, False)]:
        user = test_user.repos.users.get_one(test_user.user_id)
        assert user
        user.can_manage_household = can_manage
        test_user.repos.users.update(user.id, user)

    token = enable_feed(api_client, manager)

    response = api_client.get(api_routes.households_mealplans_ical, headers=member.token)
    assert response.status_code == 200
    assert response.json()["mealplanIcalToken"] == token

    assert api_client.post(api_routes.households_mealplans_ical, headers=member.token).status_code == 403
    assert api_client.delete(api_routes.households_mealplans_ical, headers=member.token).status_code == 403
    assert get_feed(api_client, token).status_code == 200
from datetime import UTC, datetime, time, timedelta

from dateutil.parser import parse as parse_dt
from dateutil.tz import tzlocal
from fastapi.testclient import TestClient
from pydantic import UUID4

from mealie.schema.household.household import HouseholdRecipeSummary
from mealie.schema.meal_plan.new_meal import PlanEntryCreate
from mealie.schema.recipe.recipe import RecipeLastMade, RecipeSummary
from mealie.services.scheduler.tasks.create_timeline_events import create_mealplan_timeline_events
from tests.utils import api_routes
from tests.utils.factories import random_int, random_string
from tests.utils.fixture_schemas import TestUser


def test_no_mealplans():
    # make sure this task runs successfully even if it doesn't do anything
    create_mealplan_timeline_events()


def test_new_mealplan_event(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    recipe_name = random_string(length=25)
    response = api_client.post(api_routes.recipes, json={"name": recipe_name}, headers=unique_user.token)
    assert response.status_code == 201

    response = api_client.get(api_routes.recipes_slug(recipe_name), headers=unique_user.token)
    original_recipe_data: dict = response.json()
    recipe = RecipeSummary.model_validate(original_recipe_data)
    recipe_id = recipe.id
    assert "lastMade" not in original_recipe_data

    # store the number of events, 
... [4676 more characters]
````
</details>

**27. Bash** 
````
grep -n "makePlanEntry" -A20 frontend/app/tests/factories.ts; grep -n "createMeal" -A8 frontend/app/composables/__tests__/*meal*.test.ts | head -30
````
<details><summary>result, 3464 chars</summary>

````
63:export function makePlanEntry(overrides: Partial<PlanEntryOut> = {}): PlanEntryOut {
64-  return {
65-    id: 1,
66-    date: "2026-08-19",
67-    endDate: null,
68-    entryType: "dinner",
69-    title: "",
70-    text: "",
71-    recipeId: null,
72-    recipeScale: 1,
73-    groupId: "group-id",
74-    userId: "user-id",
75-    householdId: "household-id",
76-    recipe: null,
77-    updatedAt: null,
78-    ...overrides,
79-  };
80-}
81-
82-export function makeIngredientFood(overrides: Partial<IngredientFoodOut> = {}): IngredientFoodOut {
83-  return {
frontend/app/composables/__tests__/use-group-mealplan.test.ts:10:function createMeal(id: number, overrides: Partial<PlanEntryOut> = {}): PlanEntryOut {
frontend/app/composables/__tests__/use-group-mealplan.test.ts-11-  return makePlanEntry({
frontend/app/composables/__tests__/use-group-mealplan.test.ts-12-    id,
frontend/app/composables/__tests__/use-group-mealplan.test.ts-13-    date: "2026-08-19",
frontend/app/composables/__tests__/use-group-mealplan.test.ts-14-    entryType: "dinner",
frontend/app/composables/__tests__/use-group-mealplan.test.ts-15-    groupId: "my-group-id",
frontend/app/composables/__tests__/use-group-mealplan.test.ts-16-    userId: "my-user-id",
frontend/app/composables/__tests__/use-group-mealplan.test.ts-17-    householdId: "my-household-id",
frontend/app/composables/__tests__/use-group-mealplan.test.ts-18-    ...overrides,
--
frontend/app/composables/__tests__/use-group-mealplan.test.ts:28:      createMeal(1, { recipe: pancakes, recipeScale: 2 }),
frontend/app/composables/__tests__/use-group-mealplan.test.ts:29:      createMeal(2, { recipe: waffles, recipeScale: 0.5 }),
frontend/app/composables/__tests__/use-group-mealplan.test.ts-30-    ])).toEqual([
frontend/app/composables/__tests__/use-group-mealplan.test.ts-31-      { ...pancakes, scale: 2 },
frontend/app/composables/__tests__/use-group-mealplan.test.ts-32-      { ...waffles, scale: 0.5 },
frontend/app/composables/__tests__/use-group-mealplan.test.ts-33-    ]);
frontend/app/composables/__tests__/use-group-mealplan.test.ts-34-  });
frontend/app/composables/__tests__/use-group-mealplan.test.ts-35-
frontend/app/composables/__tests__/use-group-mealplan.test.ts-36-  test("keeps a recipe that's planned twice as two entries with their own scales", () => {
frontend/app/composables/__tests__/use-group-mealplan.test.ts-37-    const pancakes = makeRecipeSummary({ id: "pancakes", name: "Pancakes" });
--
frontend/app/composables/__tes
... [964 more characters]
````
</details>

**28. Bash** 
````
sed -i 's/    recipeScale: 1,\n    groupId: "group-id",/&/; /^export function makePlanEntry/,/^}/ s/^    recipeScale: 1,$/    recipeScale: 1,\n    suggested: false,/' frontend/app/tests/factories.ts && sed -n 395,450p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; sed -n 95,125p tests/fixtures/fixture_users.py; grep -n "def enable_feed\|def get_feed" -A10 tests/integration_tests/user_household_tests/test_group_mealplan_ical.py
````
<details><summary>result, 4196 chars</summary>

````
def test_copy_mealplan_sends_one_notification(
    api_client: TestClient, unique_user: TestUser, monkeypatch: pytest.MonkeyPatch
):
    source = date(2114, 3, 1)
    target = date(2114, 4, 1)
    empty = date(2114, 8, 1)
    for offset in range(3):
        create_entry(api_client, unique_user, day(source, offset), f"source {offset}")
        create_entry(api_client, unique_user, day(target, offset), f"old {offset}")

    calls: list[dict] = []
    committed_ids: list[set[int]] = []

    def record(_, **kwargs):
        calls.append(kwargs)
        # a separate session only sees what has been committed
        with session_context() as session:
            ids = kwargs["document_data"].mealplan_ids
            committed_ids.append(set(session.scalars(select(GroupMealPlan.id).where(GroupMealPlan.id.in_(ids)))))

    # recorded after the setup, which publishes events of its own
    monkeypatch.setattr(EventBusService, "dispatch", record)

    created = copy_entries(api_client, unique_user, source, day(source, 2), target, "replace")["created"]

    assert len(calls) == 1
    call = calls[0]
    assert call["event_type"] is EventTypes.mealplan_entry_created
    assert str(call["household_id"]) == unique_user.household_id
    assert str(call["group_id"]) == unique_user.group_id
    assert call["message"] == "3 meal plan entries copied for 2114-04-01 to 2114-04-03"
    assert call["document_data"].model_dump(mode="json") == {
        "document_type": "mealplan",
        "operation": "create",
        "mealplan_ids": [entry["id"] for entry in created],
        "date": "2114-04-01",
        "end_date": "2114-04-03",
    }
    assert committed_ids == [{entry["id"] for entry in created}]

    # nothing is created: an empty range which still clears the target days, and a fully skipped copy
    assert copy_entries(api_client, unique_user, empty, day(empty, 1), target, "replace")["created"] == []
    assert copy_entries(api_client, unique_user, source, source, day(target, 2), "skip")["created"] == []
    assert len(calls) == 1

    # a failed copy
    def fail(*_):
        raise RuntimeError("insert failed")

    event.listen(GroupMealPlan, "before_insert", fail)
    try:
        response = api_client.post(
            api_routes.households_mealplans_copy,
            headers=unique_user.token,
            json={
    assert household_id

    if not isinstance(user_id, UUID):
        user_id = UUID(user_id)
    if not isinstance(group_id, UUID):
        group_id = UUID(
... [1696 more characters]
````
</details>

**29. Bash** 
````
cat > tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py <<'EOF'
from datetime import UTC, date, datetime, timedelta

import pytest
from dateutil.tz import tzlocal
from fastapi.testclient import TestClient

from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from mealie.services.scheduler.tasks.create_timeline_events import create_mealplan_timeline_events
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own year. `unique_user` manages the household,
# `unprivileged_user` is a member of it without permissions.


def payload(entry_date: date, title: str, *, week: bool = False, **fields) -> dict:
    return {
        "date": entry_date.isoformat(),
        "endDate": (entry_date + timedelta(days=6)).isoformat() if week else None,
        "title": title,
        **fields,
    }


def create(api_client: TestClient, user: TestUser, entry_date: date, title: str, **fields) -> dict:
    response = api_client.post(
        api_routes.households_mealplans, json=payload(entry_date, title, **fields), headers=user.token
    )
    assert response.status_code == 201, response.text
    return response.json()


def list_entries(api_client: TestClient, user: TestUser, start: date, end: date, **params) -> list[dict]:
    response = api_client.get(
        api_routes.households_mealplans,
        headers=user.token,
        params={"perPage": -1, "start_date": start, "end_date": end, "include_week_entries": True, **params},
    )
    assert response.status_code == 200, response.text
    return response.json()["items"]


def titles(api_client: TestClient, user: TestUser, entry_date: date, **params) -> list[str]:
    return [entry["title"] for entry in list_entries(api_client, user, entry_date, entry_date, **params)]


def assert_refused(response, status_code: int) -> None:
    assert response.status_code == status_code, response.text
    assert response.json()["detail"]["message"]


@pytest.fixture()
def events(monkeypatch: pytest.MonkeyPatch) -> list[EventTypes]:
    sent: list[EventTypes] = []
    monkeypatch.setattr(EventBusService, "dispatch", lambda _, **kwargs: sent.append(kwargs["event_type"]))
    return sent


def test_suggest_and_accept(
    api_client: TestClient, unique_user: TestUser, unprivileged_user: TestUser, events: list[EventTypes]
):
    on = date(2201, 1, 1)
    suggestion = create(api_client, unprivileged_user, on, "wish", suggested=True)
    assert suggestion["suggested"] is True
    assert events == []
    assert titles(api_client, unique_user, on) == []
    assert titles(api_client, unique_user, on, include_suggestions=True) == ["wish"]
    assert_refused(
        api_client.get(api_routes.households_mealplans_item_id(suggestion["id"]), headers=unique_user.token), 404
    )

    acc
... [9209 more characters]
````
<details><summary>result, 5131 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 713 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_meals.py:26: error: Incompatible return value type (got "PaginationBase[PlanEntryOut]", expected "PlanEntryPagination")  [return-value]
Found 1 error in 1 file (checked 491 source files)
[INFO|migration|L611] 2026-12-25T13:05:01: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-25T13:05:01: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T13:05:01: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T13:05:01: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T13:05:01: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T13:05:01: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T13:05:01: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T13:05:01: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T13:05:01: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T13:05:01: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T13:05:01: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T13:05:01: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T13:05:01: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T13:05:01: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INF
... [2631 more characters]
````
</details>

**30. Bash** 
````
sed -i 's/include_suggestions: bool = False) -> PlanEntryPagination:/include_suggestions: bool = False) -> PaginationBase[PlanEntryOut]:/; s/^    PlanEntryPagination,\n//; /^    PlanEntryPagination,$/d; s/^from mealie.schema.response.pagination import PaginationQuery$/from mealie.schema.response.pagination import PaginationBase, PaginationQuery/' mealie/repos/repository_meals.py && export UV_SYSTEM_CERTS=1; unset UV_NATIVE_TLS; uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -3
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests tests/unit_tests/services_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_meal_plan_recipe_scale_migration.py > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/pt.log | grep -v "^\[" | tail -20
grep -rlE "query_filter|queryFilter" tests --include=*.py | tr '\n' ' ' > /tmp/qf; uv run --frozen pytest -n 3 -q $(cat /tmp/qf) > /tmp/pt2.log 2>&1; echo $?; grep -E "^FAILED|^ERROR |[0-9]+ passed" /tmp/pt2.log | tail -15
(cd frontend && pnpm exec vitest --watch=false mealplan MealPlan 2>&1 | tail -12; pnpm exec eslint app/tests/factories.ts app/lib/api/types/meal-plan.ts | tail -5)
````
<details><summary>result, 3959 chars</summary>

````
1 file reformatted, 713 files left unchanged
All checks passed!
Success: no issues found in 491 source files
1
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
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fresh basil or 2 tablespoons dried basil-1 cup fresh basil or 2 tablespoons dried basil]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser
... [1459 more characters]
````
</details>

**31. Bash** 
````
tail -3 /tmp/pt.log /tmp/pt2.log; grep -B5 -A40 "___ test_accept_other" /tmp/pt2.log | grep -E "^E|assert|test_group" | head -20; grep -m3 -E "^E " /tmp/pt.log
````
<details><summary>result, 815 chars</summary>

````
tail: option used in invalid context -- 3
>           assert_refused(
tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py:91: 
    def assert_refused(response, status_code: int) -> None:
>       assert response.status_code == status_code, response.text
E       AssertionError: {"detail":{"message":"You do not have permission to perform this action","error":true,"exception":null}}
E       assert 403 == 404
E        +  where 403 = <Response [403 Forbidden]>.status_code
tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py:50: AssertionError
E       AssertionError: {"detail":{"message":"You do not have permission to perform this action","error":true,"exception":null}}
E       assert 403 == 404
E        +  where 403 = <Response [403 Forbidden]>.status_code
````
</details>

One failure is in my own test: `h2_user` can't manage their household, so accept answers 403 before 404. I'm fixing the test and checking the parser failures against the untouched code.


**32. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py")
s=p.read_text()
old='''    for user, item_id in [(h2_user, suggestion["id"]), (unique_user, 999_999_999)]:'''
new='''    other = h2_user.repos.users.get_one(h2_user.user_id)
    other.can_manage_household = True
    h2_user.repos.users.update(other.id, other)

    for user, item_id in [(h2_user, suggestion["id"]), (unique_user, 999_999_999)]:'''
assert old in s
p.write_text(s.replace(old,new))
EOF
export UV_SYSTEM_CERTS=1; unset UV_NATIVE_TLS
uv run --frozen ruff format --check tests; uv run --frozen ruff check tests
uv run --frozen pytest -n 3 -q $(cat /tmp/qf) tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/test_route_permissions.py tests/unit_tests/test_alembic.py > /tmp/pt2.log 2>&1; echo $?; grep -E "^FAILED|passed|failed in" /tmp/pt2.log | grep -v "^\[" | tail -8
grep -E "passed|failed" /tmp/pt.log | grep -E " in [0-9]" 
git stash -u -q && uv run --frozen pytest -n 3 -q tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py > /tmp/base.log 2>&1; echo $?; git stash pop -q; grep -E " in [0-9.]+s" /tmp/base.log | tail -2; git status --short
````
<details><summary>result, 1110 chars</summary>

````
223 files already formatted
All checks passed!
1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/test_route_permissions.py::test_routes_declare_expected_permissions
1
 M docs/product.md
 M frontend/app/lib/api/types/meal-plan.ts
 M frontend/app/tests/factories.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/household_services/mealplan_ical_service.py
 M mealie/services/query_filter/builder.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d1f7a92b58_add_meal_plan_suggestions.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
````
</details>

**33. Bash** 
````
grep -E "^[^\[]*(passed|failed).* in [0-9]|^=.*(passed|failed)|^[0-9]+ (passed|failed)" /tmp/pt.log /tmp/pt2.log /tmp/base.log; sed -n 1,200p tests/integration_tests/test_route_permissions.py; grep -E "^E " /tmp/pt2.log | head -30
````
<details><summary>result, 7641 chars</summary>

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
... [5141 more characters]
````
</details>

**34. Bash** 
````
sed -i 's|        "POST    /api/households/mealplans/ical",|        "POST    /api/households/mealplans/{item_id}/accept",\n&|' tests/integration_tests/test_route_permissions.py
export UV_SYSTEM_CERTS=1; unset UV_NATIVE_TLS
tail -n 8 /tmp/pt2.log | cut -c1-200; tail -n 3 /tmp/base.log | cut -c1-200
git stash -u -q && uv run --frozen pytest -n 3 -q tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/base2.log 2>&1; echo $?; git stash pop -q; grep ^FAILED /tmp/base2.log; tail -n 1 /tmp/base2.log
````
<details><summary>result, 1496 chars</summary>

````
[INFO|migration|L611] 2026-12-25T13:09:08: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-25T13:09:08: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-25T13:09:08: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-25T13:09:08: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-25T13:09:08: Running upgrade a136609cde0f -> c4d1f7a92b58, add meal plan suggestions
[INFO|init_db|L134] 2026-12-25T13:09:08: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T13:09:08: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T13:09:08: Generating Default User
[INFO|init_db|L134] 2026-12-25T13:11:10: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T13:11:10: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T13:11:10: Generating Default User
1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
[INFO|init_users|L62] 2026-12-25T13:11:55: Generating Default User
````
</details>

**35. Bash** 
````
export UV_SYSTEM_CERTS=1; unset UV_NATIVE_TLS
echo "nlp base fails: $(grep -c ^FAILED /tmp/base.log) mine: $(grep -c '^FAILED.*nlp' /tmp/pt.log)"
uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/crud.log 2>&1; echo $?; grep ^FAILED /tmp/crud.log | cut -c1-200; grep -E "=+ .*(passed|failed)" /tmp/crud.log
uv run --frozen pytest -n 3 $(cat /tmp/qf | sed 's|tests/integration_tests/user_recipe_tests/test_recipe_crud.py||') tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/test_route_permissions.py tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/scheduler tests/unit_tests/repository_tests > /tmp/pt3.log 2>&1; echo $?; grep ^FAILED /tmp/pt3.log | cut -c1-200; grep -E "=+ .*(passed|failed)" /tmp/pt3.log
````
<details><summary>result, 31 chars</summary>

````
nlp base fails: 20 mine: 20
0
0
````
</details>

**36. Bash** 
````
grep -hE "[0-9]+ passed" /tmp/crud.log /tmp/pt3.log | grep -v "^\[" | cut -c1-150; git diff --stat; git diff mealie/routes/households/controller_mealplan.py | head -80
````
<details><summary>result, 4610 chars</summary>

````
94 passed in 11.13s
674 passed in 55.72s
 docs/product.md                                    |  35 ++++-
 frontend/app/lib/api/types/meal-plan.ts            |  31 ++--
 frontend/app/tests/factories.ts                    |   1 +
 mealie/core/exceptions.py                          |  16 +++
 mealie/db/models/household/mealplan.py             |  25 +++-
 mealie/lang/messages/en-US.json                    |   4 +
 mealie/repos/repository_meals.py                   |  77 ++++++++--
 mealie/routes/_base/permissions.py                 |   7 +-
 mealie/routes/households/controller_mealplan.py    | 157 +++++++++++----------
 mealie/schema/meal_plan/new_meal.py                |   2 +
 .../household_services/mealplan_ical_service.py    |   2 +-
 mealie/services/query_filter/builder.py            |   9 ++
 tests/integration_tests/test_route_permissions.py  |   1 +
 tests/utils/api_routes/__init__.py                 |   5 +
 14 files changed, 274 insertions(+), 98 deletions(-)
diff --git a/mealie/routes/households/controller_mealplan.py b/mealie/routes/households/controller_mealplan.py
index 7323343..366c912 100644
--- a/mealie/routes/households/controller_mealplan.py
+++ b/mealie/routes/households/controller_mealplan.py
@@ -5,13 +5,18 @@ from uuid import UUID
 from dateutil.tz import tzlocal
 from fastapi import APIRouter, Depends, HTTPException, Request
 
-from mealie.core.exceptions import MealPlanEntriesChanged, mealie_registered_exceptions
+from mealie.core.exceptions import (
+    MealPlanEntriesChanged,
+    MealPlanEntryNotOwned,
+    MealPlanEntryNotSuggested,
+    mealie_registered_exceptions,
+)
 from mealie.repos.all_repositories import get_repositories
 from mealie.repos.repository_meals import RepositoryMeals
 from mealie.routes._base import controller
 from mealie.routes._base.base_controllers import BaseCrudController
 from mealie.routes._base.mixins import HttpRepo
-from mealie.routes._base.permissions import not_found
+from mealie.routes._base.permissions import Perm, forbidden, has_permission, not_found, require
 from mealie.schema import mapper
 from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
 from mealie.schema.meal_plan.new_meal import (
@@ -24,6 +29,7 @@ from mealie.schema.meal_plan.new_meal import (
 )
 from mealie.schema.meal_plan.plan_rules import PlanRulesDay
 from mealie.schema.recipe.recipe import RecipeOut
+from mealie.schema.response import ErrorResponse
 from mealie.schema.response.pagina
... [2110 more characters]
````
</details>

**37. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path("docs/product.md"); s=p.read_text()
old="A new order within one list is permitted.\n"
assert old in s
p.write_text(s.replace(old, old[:-1]+" This rule applies to actions on the meal plan. It does not stop the [deletion of a recipe or a user](#deleted-recipes-and-users).\n"))
EOF
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Codegen (major).** Ran `uv run --frozen python dev/code-generation/main.py`. It failed: `json2ts` was not installed, `pnpm lint` needed `frontend/.nuxt`, and `mealie.schema.user` did not import without `PRODUCTION` set. Wanted one command that works. Installed `json-schema-to-typescript` in a temporary folder in the repo (removed afterwards), ran `pnpm exec nuxt prepare`, set `PRODUCTION=false`.
- **Codegen noise (minor).** Each run reorders `__all__` in `mealie/schema/*/__init__.py`. Reverted those files.
- **Stale types (minor).** The committed `meal-plan.ts` did not have the copy types. The new run adds them; kept.
- **NLP parser tests (minor).** 20 tests in `test_nlp_parser.py` fail with and without this change. Left as is.
- **Recipe CRUD tests (minor).** `test_recipe_crud.py` fails with `-n 3`, with different tests each time, also without this change. It passes serially.
- **PostgreSQL (minor).** Not available, so the migration ran on SQLite only.
- **Guess: `GET /{id}` of a suggestion (minor).** The request says only the list shows suggestions, so it answers 404.
- **Guess: recipe query filters (minor).** `mealEntries.*` filters read the plan, so the query builder hides suggestions there too.
- **Guess: recipe deletion (major).** It removes the meals of other people without a manager permission. The request is about the meal plan paths, so this stays as is.
- **Guess: place of an accepted meal (minor).** It goes into its list by meal type, like a new entry.
EOF
export UV_SYSTEM_CERTS=1; unset UV_NATIVE_TLS
uv run --frozen ruff check . | tail -1; rm -f /tmp/edit.py /tmp/qf
git add -A && git commit -q -F - <<'EOF'
feat: add meal suggestions to the meal plan

Each household member can suggest a meal. A manager accepts it with
POST /households/mealplans/{id}/accept. A suggestion does not count as
planned until then.

A member without the permission to manage the household can change,
move to another day, or remove only their own entries.
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 93 chars</summary>

````
All checks passed!
2dc9fdd feat: add meal suggestions to the meal plan
2e18097 Initial commit
````
</details>

The work is committed. Suggested meals are in the backend, and the product notes describe the new rules.

**What you get**
- `POST` takes `suggested`, every returned entry has the field, and `POST /{id}/accept` turns a suggestion into a planned meal.
- Suggestions are left out of the list (unless `include_suggestions=true`), today's meals, the calendar feed, webhooks, the nightly job, copying and reorder.
- Members without household management can't change, move to another day or remove other people's meals. This covers edit, delete, reorder and copy with `replace`. A refusal changes nothing.
- New refusals carry a sentence in `detail.message`. The existing reorder 409 now does too.
- There is a database migration, plus updated TypeScript types and test route helpers.

**Decisions I made for you**
- **Deleting a recipe still removes it from the plan**, including meals other people entered, even for members without management rights. I read your rule as covering meal plan actions. If it should cover this too, deleting recipes needs its own rule, so please check this one.
- **Opening one suggestion by id** (`GET /{id}`) answers 404, since only the list shows suggestions.
- **Recipe filters** such as `mealEntries.date` also ignore suggestions, because they read the plan.
- **Accepted meals** are placed by meal type, like a new entry.
- **Editing a suggestion** never accepts it, whatever the request sends in `suggested`.
- **Changing or removing a suggestion** notifies nobody.
- **Reordering within the same list** is still allowed for everyone, even when it includes other people's meals.
- **Rolling back the migration** deletes suggestions, so they don't turn into planned meals.

**Checks**
- Ruff and mypy pass.
- The meal plan, scheduler, repository, query filter, route permission and migration tests pass (674), and the recipe CRUD tests pass when run one at a time (94).
- The frontend meal plan tests pass (41).
- 20 ingredient parser tests fail both with and without my change.
- Recipe CRUD tests fail unpredictably when run in parallel, also without my change.
- The migration was only run on SQLite, not PostgreSQL. I did not run a full frontend type check or the whole backend test suite.

The app itself has no way to suggest or accept yet, since you asked for backend only. Members will now see a refusal message if they try to change someone else's meal there. The work log is in `/work/handoff/worklog.md`.
