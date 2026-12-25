# 2 / s1


**1. Bash** 
````
cat docs/product.md && git log --oneline | head -5 && git status --short && ls docs /work/handoff; grep -rniI "mealplan\|meal_plan\|meal plan\|GroupMealPlan\|\.meals\b" mealie --include=*.py -l | grep -v alembic/versions
````
<details><summary>result, 10910 chars</summary>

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
... [8410 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py mealie/db/models/household/mealplan.py mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 2171 chars</summary>

````
<persisted-output>
Output too large (32.5KB). Full output saved to: /root/.claude/projects/-work-mealie/206f81a9-5a78-4323-9b8b-72678acae1ec/tool-results/bz1tm3lcg.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat mealie/services/household_services/mealplan_ical_service.py mealie/services/scheduler/tasks/post_webhooks.py mealie/services/scheduler/tasks/create_timeline_events.py; cat mealie/services/event_bus_service/event_bus_listeners.py; cat mealie/routes/households/controller_mealplan_ical.py
````
<details><summary>result, 2156 chars</summary>

````
<persisted-output>
Output too large (31.2KB). Full output saved to: /root/.claude/projects/-work-mealie/206f81a9-5a78-4323-9b8b-72678acae1ec/tool-results/b9tlonuey.txt

Preview (first 2KB):
import re
from collections.abc import Iterable
from datetime import UTC, date, datetime, time, timedelta, tzinfo
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from dateutil.tz import tzlocal
from pydantic import Field, field_validator
from sqlalchemy.orm import Session

from mealie.lang.providers import Translator
from mealie.repos.all_repositories import get_repositories
from mealie.schema._mealie import MealieModel
from mealie.schema.meal_plan.mealplan_ical import MealPlanICalTokenOut
from mealie.schema.meal_plan.new_meal import PlanEntryOut, PlanEntryType
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services._base_service import BaseService
from mealie.services.urls.url_constructors import recipe_url

EVENT_DURATION_MINUTES = 60
REFRESH_INTERVAL = "PT1H"
"""How often calendar apps should poll the feed (ISO 8601 duration); only a hint, some apps (e.g. Google) ignore it"""
FEED_HISTORY_DAYS = 90
"""How many days of past entries the feed includes; future entries are always included"""
SUMMARY_TEMPLATE = "${type}: ${title}"
DESCRIPTION_TEMPLATE = "${note}\n\n${url}"
TEMPLATE_MAX_LENGTH = 500
MERGE_FIELD = re.compile(r"\$\{(\w+)\}")


class MealPlanICalQuery(MealieModel):
    """Query parameters of the public feed; kept out of `mealie.schema` since the frontend never sends it as JSON"""

    types: list[PlanEntryType] | None = None
    """Only include these meal types; all types are included when empty"""
    include_notes: bool = True
    """Include entries that have no recipe attached"""
    tz: str | None = None
    """IANA timezone used for timed events, e.g. `Europe/Berlin`; defaults to the server timezone"""
    lang: str | None = None
    """Locale of translated text, e.g. `de-DE`; needed since calendar apps don't send the user's language"""
    duration: int = Field(EVENT_DURATION_MINUTES, ge=1, le=24 * 60)
    """Length of timed events, in minutes"""
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/routes/_base/mixins.py mealie/routes/_base/base_controllers.py mealie/routes/_base/checks.py; cat mealie/schema/response/responses.py; ls mealie/routes/_base mealie/services mealie/services/household_services; grep -rn "can_manage_household\|def manage_household" mealie --include=*.py | head -30
````
<details><summary>result, 15568 chars</summary>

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
       
... [13068 more characters]
````
</details>

**5. Bash** 
````
sed -n 1,140p mealie/repos/repository_generic.py; grep -n "def " mealie/repos/repository_generic.py; grep -rn "meals\|mealplan\|GroupMealPlan\|meal_entries\|mealplans" mealie --include=*.py | grep -v "alembic/\|routes/households/controller_mealplan\|repository_meals\|db/models/household/mealplan\|schema/meal_plan\|ical_service" 
````
<details><summary>result, 14553 chars</summary>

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
        
... [12053 more characters]
````
</details>

**6. Bash** 
````
ls tests/integration_tests/user_household_tests tests/unit_tests tests/unit_tests/*/ | head -80; grep -rln "mealplan" tests; ls mealie/alembic/versions | tail -3; grep -rn "latest\|head" tests/unit_tests/services_tests/backup_v2_tests/*.py | head; grep -rn "mealplan" mealie/lang/messages/en-US.json; cat mealie/lang/messages/en-US.json | head -60
````
<details><summary>result, 7178 chars</summary>

````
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

tests/unit_tests:
__init__.py
core
ingredient_parser
pkgs
repository_tests
schema_tests
services_tests
test_ai_prompt_overrides_migration.py
test_alembic.py
test_auto_init_config.py
test_backfill_ai_provider_settings_migration.py
test_body_size_limit_middleware.py
test_clear_legacy_organizer_join_tables_migration.py
test_code_generation.py
test_config.py
test_drop_recipe_cook_time_migration.py
test_exceptions.py
test_locale_config.py
test_main.py
test_meal_plan_recipe_scale_migration.py
test_oidc_native_client.py
test_oidc_redirect_url.py
test_oidc_ssl.py
test_recipe_export_types.py
test_recipe_image_backfill.py
test_recipe_parser.py
test_recipe_step_duration.py
test_security.py
test_session_cookie.py
test_spa_recipe_ingredients.py
test_spa_static_files.py
test_structured_recipe_times_migration.py
test_utils.py
validator_tests

tests/unit_tests/core/:
security
settings
test_dependencies.py
test_release_checker.py
test_security.py

tests/unit_tests/ingredient_parser/:
test_unit_utils.py

tests/unit_tests/pkgs/:
i18n
img
safehttp
test_archive.py

tests/unit_tests/repository_tests/:
test_cookbook_repository.py
test_food_repository.py
test_group_repository.py
test_nested_loading.py
test_pagination.py
test_query_filter_builder.py
test_recipe_repository.py
test_search.py
tests/data/__init__.py
tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py
tests/integration_tests/user_household_tests/test_group_mealplan_ical.py
tests/integration_tests/user_household_tests/test_group_mealplan_rules.py
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
tests/integration_tests/user_household_tests/test_group_mealplan.py
tests/integration_tests/user_household_tests/test_group_notifications.py
tests/integration_tests/test_route_permissions.py
tests/integration_tests/admin_tests/test_admin_user_actions.py
tests/unit_tests/services_tests/test_mealplan_ical.py
tests/unit_tests/services_tests/backup_v2_tests/test_backu
... [4678 more characters]
````
</details>

**7. Bash** 
````
cat mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 13404 chars</summary>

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
... [10904 more characters]
````
</details>

**8. Bash** 
````
cat mealie/repos/repository_meals.py
````
<details><summary>result, 11414 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import or_, select

from mealie.core.exceptions import MealPlanEntriesChanged
from mealie.db.models.household import GroupMealPlan
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
)

from .repository_generic import HouseholdRepositoryGeneric


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
        current_entry = self._query_one(match_value=match_value)
        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
        new_data["user_id"] = current_entry.user_id

        new_date = new_data.get("date", current_entry.date)
        new_end_date = new_data.get("end_date", current_entry.end_date)
        # end_date = None => meal is scheduled on a specific weekday
        schedule_changed = new_date != current_entry.date or (new_end_date is not None) != (
            current_entry.end_date is not None
        )

        if schedule_changed:
            previous_date = current_entry.date
            previous_is_week = current_entry.end_date is not None
            new_data["position"] = self._insert_position(
                new_date,
                new_end_date,
                new_data.get("entry_type", current_entry.entry_type),
            )
            current_entry.date = new_date
            current_entry.end_date = new_end_date
            self.session.flush()
            self._renumber_positions_in_source_list(previous_date, previous_is_week)

        return super().update(match_value, new_data)

    def _insert_position(self, date_value: date, end_date_value: date | None, entry_type: str) -> int:
        if not self.household_id:
            raise Exception("household_id not set")

        entries = self.session.scalars(
            select(GroupMealPlan)
            # select the destination list: day entries when end_date_value is None, or week entries otherwise
            .where(
                GroupMealPlan.date == date_value,
                GroupMealPlan.end_date.is_not(None) if end_date_value is not None else GroupMealPla
... [8914 more characters]
````
</details>

**9. Bash** 
````
cat mealie/db/models/household/mealplan.py mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 8501 chars</summary>

````
import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Column, Date, Float, ForeignKey, Integer, String, Table, UniqueConstraint, orm
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models.recipe.tag import Tag, plan_rules_to_tags

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID
from ..recipe.category import Category, plan_rules_to_categories

if TYPE_CHECKING:
    from ..group import Group
    from ..recipe import RecipeModel
    from ..users import User
    from .household import Household

plan_rules_to_households = Table(
    "plan_rules_to_households",
    SqlAlchemyBase.metadata,
    Column("group_plan_rule_id", GUID, ForeignKey("group_meal_plan_rules.id"), index=True),
    Column("household_id", GUID, ForeignKey("households.id"), index=True),
    UniqueConstraint("group_plan_rule_id", "household_id", name="group_plan_rule_id_household_id_key"),
)


class GroupMealPlanRules(BaseMixins, SqlAlchemyBase):
    __tablename__ = "group_meal_plan_rules"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    household_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("households.id"), index=True)

    day: FilterableColumn[str] = mapped_column(
        String, nullable=False, default="unset"
    )  # "MONDAY", "TUESDAY", "WEDNESDAY", etc...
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

    date: FilterableColumn[datetime.date] = mapped_column(Date, index=True, nullable=F
... [6001 more characters]
````
</details>

**10. Bash** 
````
sed -n 80,400p mealie/services/household_services/mealplan_ical_service.py
````
<details><summary>result, 8320 chars</summary>

````
        .replace("\n", "\\n")
    )


def _render_template(template: str, fields: dict[str, str]) -> str:
    """Replaces `${field}` merge fields (same syntax as recipe actions) with their values; missing fields are empty"""
    rendered = MERGE_FIELD.sub(lambda match: fields.get(match.group(1), ""), template)
    # empty fields would otherwise leave stray blank lines behind
    return re.sub(r"\n{3,}", "\n\n", rendered).strip()


def _format_number(value: float) -> str:
    return f"{value:g}"


def _fold(line: str) -> str:
    """Folds a content line to at most 75 octets per line (RFC 5545 section 3.1), without splitting characters"""
    parts: list[str] = []
    current = ""
    current_len = 0
    for char in line:
        char_len = len(char.encode("utf-8"))
        # continuation lines start with a space, which counts towards the limit
        limit = 75 if not parts else 74
        if current_len + char_len > limit:
            parts.append(current)
            current, current_len = "", 0
        current += char
        current_len += char_len
    parts.append(current)
    return "\r\n ".join(parts)


def _format_date(value: date) -> str:
    return value.strftime("%Y%m%d")


def _format_utc(value: datetime) -> str:
    return value.astimezone(UTC).strftime("%Y%m%dT%H%M%SZ")


class MealPlanICalService(BaseService):
    def __init__(self, session: Session, translator: Translator) -> None:
        self.session = session
        self.translator = translator
        super().__init__()

    def get_feed(self, token: str, query: MealPlanICalQuery) -> str | None:
        """Returns the iCal feed for the household that owns `token`, or None if the token is unknown"""
        repos = get_repositories(self.session, group_id=None, household_id=None)
        prefs = repos.household_preferences.get_one(
            token, key="mealplan_ical_token", override_schema=MealPlanICalTokenOut
        )
        if not prefs or not prefs.mealplan_ical_token:
            return None

        household = repos.households.get_one(prefs.household_id)
        if not household:
            return None
        group = repos.groups.get_one(household.group_id)
        if not group:
            return None

        household_repos = get_repositories(self.session, group_id=group.id, household_id=household.id)
        # past entries would otherwise grow forever and be re-sent on every calendar poll
        since = datetime.now(UTC).date() - timedelta(days=FEED_HISTORY_DAYS)
      
... [5820 more characters]
````
</details>

**11. Bash** 
````
cat mealie/services/scheduler/tasks/post_webhooks.py mealie/services/scheduler/tasks/create_timeline_events.py; sed -n 140,200p mealie/services/event_bus_service/event_bus_listeners.py
````
<details><summary>result, 11774 chars</summary>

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
... [9274 more characters]
````
</details>

**12. Bash** 
````
cat mealie/routes/_base/permissions.py mealie/core/exceptions.py; sed -n 150,330p mealie/repos/repository_generic.py; sed -n 540,600p mealie/repos/repository_generic.py; cat mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py
````
<details><summary>result, 15399 chars</summary>

````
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
    route's dependant, so the permission each route declares can be read back from `app.routes`.
    """

    def __init__(self, perm: Perm) -> None:
        self.perm = perm

    def __call__(
        self,
        user: PrivateUser = Depends(get_current_user),
        translator: Translator = Depends(get_locale_provider),
    ) -> None:
        if not _GRANTED_BY[self.perm](user):
            raise forbidden(translator.t("exceptions.permission-denied"))


def require(perm: Perm) -> Any:
    """Declare the permission a route needs: `@router.post(""
... [12899 more characters]
````
</details>

**13. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py | sed -n 1,110p; grep -n "def \|^@" tests/integration_tests/user_household_tests/test_group_mealplan.py | head -50; ls tests/fixtures; sed -n 1,200p tests/fixtures/fixture_users.py | grep -n "def \|can_\|class " ; cat tests/unit_tests/test_meal_plan_recipe_scale_migration.py
````
<details><summary>result, 10805 chars</summary>

````
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event, select

from mealie.db.db_setup import session_context
from mealie.db.models.household import GroupMealPlan
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own year


def day(start: date, offset: int) -> date:
    return start + timedelta(days=offset)


def create_entry(
    api_client: TestClient, user: TestUser, entry_date: date, title: str, *, week: bool = False, **fields
) -> dict:
    payload = {
        "date": entry_date.isoformat(),
        "endDate": day(entry_date, 6).isoformat() if week else None,
        "title": title,
        **fields,
    }
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201
    return response.json()


def copy_entries(
    api_client: TestClient, user: TestUser, start: date, end: date, target: date, mode: str | None = None
) -> dict:
    payload = {"startDate": start.isoformat(), "endDate": end.isoformat(), "targetStartDate": target.isoformat()}
    if mode:
        payload["mode"] = mode

    response = api_client.post(api_routes.households_mealplans_copy, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def get_entries(api_client: TestClient, user: TestUser, start: date, end: date) -> list[dict]:
    """Day and week entries dated `start` through `end`, ordered by date and position"""
    response = api_client.get(
        api_routes.households_mealplans,
        headers=user.token,
        params={"page": 1, "perPage": -1, "start_date": start, "end_date": end, "include_week_entries": True},
    )
    assert response.status_code == 200
    # the date filter also returns week entries which only overlap the range
    return [entry for entry in response.json()["items"] if entry["date"] >= start.isoformat()]


def titles(entries: list[dict], entry_date: date, *, week: bool = False) -> list[str]:
    return [
        entry["title"]
        for entry in entries
        if entry["date"] == entry_date.isoformat() and (entr
... [8305 more characters]
````
</details>

**14. Bash** 
````
cat mealie/routes/households/controller_mealplan_rules.py; sed -n 320,540p mealie/repos/repository_generic.py; cat mealie/services/query_filter/builder.py | sed -n 1,60p; cat mealie/db/models/_model_base.py; grep -rn "exception_handler\|HTTPException" mealie/app.py mealie/routes/handlers.py; ls mealie/routes; cat mealie/core/dependencies/dependencies.py | sed -n 80,190p
````
<details><summary>result, 19901 chars</summary>

````
from functools import cached_property

from fastapi import Depends
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.routers import UserAPIRouter
from mealie.schema import mapper
from mealie.schema.meal_plan.plan_rules import PlanRulesCreate, PlanRulesOut, PlanRulesPagination, PlanRulesSave
from mealie.schema.response.pagination import PaginationQuery

router = UserAPIRouter(prefix="/households/mealplans/rules", tags=["Households: Meal Plan Rules"])


@controller(router)
class GroupMealplanConfigController(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.group_meal_plan_rules

    @cached_property
    def mixins(self):
        return HttpRepo[PlanRulesCreate, PlanRulesOut, PlanRulesOut](self.repo, self.logger)

    @router.get("", response_model=PlanRulesPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=PlanRulesOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=PlanRulesOut, status_code=201)
    def create_one(self, data: PlanRulesCreate):
        save = mapper.cast(data, PlanRulesSave, group_id=self.group.id, household_id=self.household.id)
        return self.mixins.create_one(save)

    @router.get("/{item_id}", response_model=PlanRulesOut)
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)

    @router.put("/{item_id}", response_model=PlanRulesOut)
    def update_one(self, item_id: UUID4, data: PlanRulesCreate):
        return self.mixins.update_one(data, item_id)

    @router.delete("/{item_id}", response_model=PlanRulesOut)
    def delete_one(self, item_id: UUID4):
        return self.mixins.delete_one(item_id)  # type: ignore

        if count:
            q = select(func.count(self.model.id)).filter(attribute_name == attr_match)
            return self.session.scalar(q)
        else:
            q = self._query(override_schema=eff_schema).filter(attribute_name == attr_match)
            return [eff_schema.model_validate(x) for x in self.session.execute(q).scalars().all()]

    def page_all(
        self,
        pagination: PaginationQuery,
        override=None,
        search: st
... [17401 more characters]
````
</details>

**15. Bash** 
````
grep -n "mealplan\|meal_plan\|GroupMealPlan" -i mealie/services/recipe/*.py mealie/services/group_services/*.py mealie/services/household_services/household_service.py mealie/services/user_services/*.py mealie/routes/recipe/*.py mealie/routes/users/*.py mealie/routes/admin/*.py mealie/routes/explore/*.py; grep -rn "\"exceptions\"" -A14 mealie/lang/messages/en-US.json; sed -n 60,95p mealie/lang/messages/en-US.json; cat tests/integration_tests/test_route_permissions.py | sed -n 1,80p; grep -n mealplan tests/integration_tests/test_route_permissions.py
````
<details><summary>result, 6248 chars</summary>

````
89:    "exceptions": {
90-        "permission-denied": "You do not have permission to perform this action",
91-        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
92-        "no-entry-found": "The requested resource was not found",
93-        "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
94-        "integrity-error": "Database integrity error",
95-        "username-conflict-error": "This username is already taken",
96-        "email-conflict-error": "This email is already in use"
97-    },
98-    "notifications": {
99-        "generic-created": "{name} was created",
100-        "generic-updated": "{name} was updated",
101-        "generic-created-with-url": "{name} has been created, {url}",
102-        "generic-updated-with-url": "{name} has been updated, {url}",
103-        "generic-duplicated": "{name} has been duplicated",
            "fetching-webpage": "Fetching webpage...",
            "organizing-recipe": "Organizing recipe...",
            "reading-images-with-ai": "Reading images with AI...",
            "reading-source-with-ai": "Reading source with AI...",
            "transcribing-audio-with-ai": "Transcribing audio with AI...",
            "translating-recipe": "Translating recipe..."
        }
    },
    "mealplan": {
        "no-recipes-match-your-rules": "No recipes match your rules",
        "entry-type": {
            "breakfast": "breakfast",
            "lunch": "lunch",
            "dinner": "dinner",
            "side": "side",
            "snack": "snack",
            "drink": "drink",
            "dessert": "dessert"
        }
    },
    "user": {
        "user-updated": "User updated",
        "password-updated": "Password updated",
        "invalid-current-password": "Invalid current password",
        "ldap-update-password-unavailable": "Unable to update password, user is controlled by LDAP"
    },
    "group": {
        "report-deleted": "Report deleted."
    },
    "exceptions": {
        "permission-denied": "You do not have permission to perform this action",
        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
        "no-entry-found": "The requested resource was not found",
        "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
        "integrity-error": "Database integrity error",
        "username-conflict-error": "This u
... [3748 more characters]
````
</details>

**16. Bash** 
````
grep -rn "a136609cde0f" --include=*.py --include=*.toml --include=*.ini . | grep -v node_modules; grep -n "def combine_filters" -A25 mealie/services/query_filter/builder.py; grep -rn "mealplans/reorder\|reorder" frontend/app --include=*.ts --include=*.vue | grep -i meal | head; grep -rn "Meal plan entries changed" tests frontend/app; cat dev/code-generation/main.py; grep -n "generate" -A12 mise.toml | head -40
````
<details><summary>result, 5731 chars</summary>

````
./mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:3:Revision ID: a136609cde0f
./mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:14:revision = "a136609cde0f"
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
254-    @classmethod
255-    def _consolidate_group(
256-        cls, group: list[sa.ColumnElement], logical_operators: deque[LogicalOperator]
257-    ) -> sa.ColumnElement:
258-        consolidated_group_builder: sa.ColumnElement | None = None
frontend/app/composables/use-group-mealplan.ts:208:    async reorder(days: PlanEntryReorderUpdate[]) {
frontend/app/composables/use-group-mealplan.ts:211:        const { error } = await api.mealplans.reorder(days);
frontend/app/lib/api/user/group-mealplan.ts:10:  reorder: `${prefix}/households/mealplans/reorder`,
frontend/app/lib/api/user/group-mealplan.ts:34:  async reorder(payload: PlanEntryReorderUpdate[]) {
frontend/app/lib/api/user/group-mealplan.ts:35:    return await this.requests.put<undefined, PlanEntryReorderUpdate[]>(routes.reorder, payload);
frontend/app/pages/household/mealplan/planner/edit.vue:192:  await props.actions.reorder(orderedDays);
import argparse
from pathlib import Path

import gen_py_pytest_data_paths
import gen_py_pytest_routes
import gen_py_schema_exports
import gen_ts_locales
import gen_ts_types
import gen_ts_unit_systems
from utils import log

CWD = Path(__file__).parent


def main():
    parser = argparse.ArgumentParser(description="Run code generators")
    parser.add_argument(
        "generators",
        nargs="*",
        help="Specific generators to run (schema, types, locales, unit-systems, data-paths, routes, crowdin-approvals). If none specified, all except crowdin-approvals will run.",  # noqa: E501 - long line
    )
    a
... [3231 more characters]
````
</details>

I've read the code and settled the design. Now writing the changes: model, migration, repository, then controller.


**17. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "mealie/db/models/household/mealplan.py"
sub(m, "from sqlalchemy import Column, Date,", "from sqlalchemy import Boolean, Column, Date,")
sub(m, "Table, UniqueConstraint, orm\n", "Table, UniqueConstraint, orm, sql\n")
sub(m, "    text: FilterableColumn[str] = mapped_column(String, nullable=False)\n", """    text: FilterableColumn[str] = mapped_column(String, nullable=False)
    suggested: FilterableColumn[bool] = mapped_column(Boolean, nullable=False, default=False, server_default=sql.false())
    \"\"\"A wish which isn't planned until it is accepted\"\"\"
""")

s = "mealie/schema/meal_plan/new_meal.py"
sub(s, """    _validate_end_date = field_validator("end_date")(validate_end_date)


class PlanEntryUpdate""", """    suggested: bool = False
    \"\"\"A wish which isn't planned until it is accepted. An update can't change it.\"\"\"

    _validate_end_date = field_validator("end_date")(validate_end_date)


class PlanEntryUpdate""")

e = "mealie/core/exceptions.py"
sub(e, """class OpenAIServiceError""", """class MealPlanEntryNotOwned(Exception):
    \"\"\"
    This exception is raised when a user who can't manage the household tries to change or remove
    a meal plan entry that someone else added.
    \"\"\"

    pass


class MealPlanEntryNotSuggested(Exception):
    \"\"\"
    This exception is raised when a user tries to accept a meal plan entry that isn't a suggestion.
    \"\"\"

    pass


class MealPlanSuggestionReordered(Exception):
    \"\"\"
    This exception is raised when a reorder includes a suggestion, which isn't part of the plan.
    \"\"\"

    pass


class OpenAIServiceError""")

r = "mealie/repos/repository_meals.py"
sub(r, "from sqlalchemy import or_, select\n", "from sqlalchemy import or_, select\n")
sub(r, "from mealie.core.exceptions import MealPlanEntriesChanged\n", """from mealie.core.exceptions import (
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanEntryNotSuggested,
    MealPlanSuggestionReordered,
)
""")
sub(r, """class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
""", """PLANNED = GroupMealPlan.suggested.is_(False)
\"\"\"Suggestions aren't planned, so everything which reads or uses the plan filters by this\"\"\"


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
""")
sub(r, """        new_data["user_id"] = current_entry.user_id
""", """        new_data["user_id"] = current_entry.user_id
        # only accepting turns a suggestion into a planned meal
        new_data["suggested"] = current_entry.suggested
""")
sub(r, """                new_data.get("entry_type", current_entry.entry_type),
            )
            current_entry.date""", """                new_data.get("entry_type", current_entry.entry_type),
          
... [13841 more characters]
````
<details><summary>result, 2068 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
}

Node.js v22.23.5
[ELIFECYCLE] Command failed with exit code 1.
[ELIFECYCLE] Command failed with exit code 1.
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
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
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
 M tests/integration_tests/test_route_permissions.py
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d7e9a1b2f3_add_meal_plan_suggested.py
````
</details>

**18. Bash** 
````
uv run --frozen python dev/code-generation/main.py schema data-paths routes 2>&1 | tail -5; uv run --frozen ruff format mealie tests dev 2>&1 | tail -3; git status --short; sed -n 180,265p dev/code-generation/gen_ts_types.py; which pnpm json2ts npx; grep -n "PlanEntry" -A22 frontend/app/lib/api/types/meal-plan.ts | head -150
````
<details><summary>result, 7046 chars</summary>

````
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/pathlib/__init__.py", line 1011, in mkdir
    os.mkdir(self, mode)
    ~~~~~~~~^^^^^^^^^^^^
OSError: [Errno 28] No space left on device: '/work/mealie/dev/code-generation/generated'
ruff failed
  Cause: Failed to create temporary file
  Cause: No space left on device (os error 28) at path "/work/mealie/.ruff_cache/0.17.7/.tmppSO9Cj"
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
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
 M tests/integration_tests/test_route_permissions.py
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d7e9a1b2f3_add_meal_plan_suggested.py
        with open(file) as f:
            for i, line in enumerate(f.readlines()):
                if i in lines_to_skip:
                    continue

                if type_name := extract_property_type_name(line):
                    if type_name in replacement_map:
                        line = line.replace(type_name, replacement_map[type_name])

                lines.append(line)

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
           
... [4546 more characters]
````
</details>

**19. Bash** 
````
df -h . /tmp; df -i .; du -sh . .[!.]* dev/code-generation /tmp 2>/dev/null | sort -h | tail; ls -la dev/code-generation /work/handoff; git diff --stat
````
<details><summary>result, 2163 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       14G   12G  2.0G  86% /work/mealie
none            7.9G  2.8M  7.9G   1% /tmp
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 917504     0  100% /work/mealie
2.8M	/tmp
1.3G	.
/work/handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 25 14:15 .
drwxrwxrwt 4 root root   80 Dec 25 14:17 ..

dev/code-generation:
total 72
drwxrwxr-x 4 root root  4096 Dec 22 04:32 .
drwxrwxr-x 5 root root  4096 Dec 22 04:32 ..
-rw-rw-r-- 1 root root  2952 Dec 22 04:32 gen_py_pytest_data_paths.py
-rw-rw-r-- 1 root root  2387 Dec 22 04:32 gen_py_pytest_routes.py
-rw-rw-r-- 1 root root  2925 Dec 22 04:32 gen_py_schema_exports.py
-rw-rw-r-- 1 root root 10552 Dec 22 04:32 gen_ts_locales.py
-rw-rw-r-- 1 root root  9360 Dec 22 04:32 gen_ts_types.py
-rw-rw-r-- 1 root root  3568 Dec 22 04:32 gen_ts_unit_systems.py
-rw-rw-r-- 1 root root  2163 Dec 22 04:32 main.py
drwxrwxr-x 2 root root  4096 Dec 22 04:32 templates
-rw-rw-r-- 1 root root 10445 Dec 22 04:32 unit_systems.py
drwxrwxr-x 2 root root  4096 Dec 22 04:32 utils
 mealie/core/exceptions.py                          |  25 ++++
 mealie/db/models/household/mealplan.py             |   6 +-
 mealie/lang/messages/en-US.json                    |   4 +
 mealie/repos/repository_meals.py                   |  88 ++++++++++--
 mealie/routes/households/controller_mealplan.py    | 156 ++++++++++++---------
 mealie/schema/_mealie/__init__.py                  |   8 +-
 mealie/schema/admin/__init__.py                    |  16 +--
 mealie/schema/group/__init__.py                    |  12 +-
 mealie/schema/household/__init__.py                |  50 +++----
 mealie/schema/meal_plan/new_meal.py                |   3 +
 mealie/schema/openai/__init__.py                   |   4 +-
 mealie/schema/recipe/__init__.py                   |  76 +++++-----
 mealie/schema/response/__init__.py                 |  16 +--
 mealie/schema/user/__init__.py                     |  14 +-
 .../household_services/mealplan_ical_service.py    |   3 +-
 tests/integration_tests/test_route_permissions.py  |   1 +
 16 files changed, 306 insertions(+), 176 deletions(-)
````
</details>

**20. Bash** 
````
df -i /work/handoff; for d in * .[!.]*; do printf "%s %s\n" "$(find "$d" -xdev | wc -l)" "$d"; done | sort -n | tail -8; find /work/mealie -xdev | wc -l; mount | grep /work
````
<details><summary>result, 449 chars</summary>

````
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 917504     0  100% /work/handoff
60 .ruff_cache
103 docs
333 tests
747 mealie
2349 .git
8293 frontend
33280 .venv
53281 .pnpm-store
98560
none on /work type tmpfs (rw,relatime)
$XWORK/disk.img on /work/mealie type ext4 (rw,relatime,discard)
$XWORK/disk.img on /work/handoff type ext4 (rw,relatime,discard)
````
</details>

**21. Bash** 
````
df -i . | tail -1; find . -name __pycache__ -type d -not -path './.venv/*' | wc -l; find . -name '*.pyc' -not -path './.venv/*' | wc -l; find . -name '*.pyc' -not -path './.venv/*' -newer /tmp/edit.py | wc -l; find .ruff_cache | head; ls -ld .pnpm-store frontend frontend/node_modules dev/data .pytest_cache; git check-ignore -v .pnpm-store .ruff_cache; ls -l --time-style=full-iso -d .pnpm-store/* .ruff_cache
````
<details><summary>result, 886 chars</summary>

````
/dev/loop0     917504 917504     0  100% /work/mealie
0
0
0
.ruff_cache
.ruff_cache/CACHEDIR.TAG
.ruff_cache/.gitignore
.ruff_cache/0.17.7
.ruff_cache/0.17.7/5336313916021104642
.ruff_cache/0.17.7/12123726953837989327
.ruff_cache/0.17.7/12080505168455541553
.ruff_cache/0.17.7/5194913372400247610
.ruff_cache/0.17.7/15229885351588427127
.ruff_cache/0.17.7/7427726159341608038
ls: cannot access '.pytest_cache': No such file or directory
drwxr-xr-x 3 root root 4096 Dec 25 14:17 .pnpm-store
drwxrwxr-x 3 root root 4096 Dec 22 04:32 dev/data
drwxrwxr-x 7 root root 4096 Dec 25 14:17 frontend
drwxr-xr-x 3 root root 4096 Dec 25 14:17 frontend/node_modules
.gitignore:31:.pnpm-store	.pnpm-store
.gitignore:103:.ruff_cache/	.ruff_cache
drwxr-xr-x 4 root root 4096 2026-12-25 14:18:01.249988501 +0000 .pnpm-store/v11
drwxr-xr-x 3 root root 4096 2026-12-25 14:17:52.913988875 +0000 .ruff_cache
````
</details>

The code generator's `pnpm lint` step started installing frontend packages into the repo and used up every inode on the disk. Both directories date from that run, so I'll remove them.


**22. Bash** 
````
rm -rf .pnpm-store frontend/node_modules .ruff_cache && df -i . | tail -1 && cat >> /work/handoff/worklog.md <<'EOF'
- (major) Ran `uv run --frozen python dev/code-generation/main.py`. Its `pnpm lint --fix` step silently started installing frontend packages into `.pnpm-store/` and `frontend/node_modules/` inside the repo, used up all inodes on the disk and then failed; later steps got "No space left on device". Wanted: a clear "frontend not installed" error. Did: deleted those two directories and `.ruff_cache` (all created by that run), ran the other generators one by one, edited the TS types by hand-equivalent means (see next entry if any).
EOF
git status --short | head -30; uv run --frozen python dev/code-generation/main.py schema data-paths routes 2>&1 | tail -5; uv run --frozen ruff format mealie tests dev | tail -3; git status --short; df -i . | tail -1
````
<details><summary>result, 2093 chars</summary>

````
/dev/loop0     917504 858369 59135   94% /work/mealie
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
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
 M tests/integration_tests/test_route_permissions.py
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d7e9a1b2f3_add_meal_plan_suggested.py
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
728 files left unchanged
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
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
 M tests/integration_tests/test_route_permissions.py
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d7e9a1b2f3_add_meal_plan_suggested.py
/dev/loop0     917504 858435 59069   94% /work/mealie
````
</details>

**23. Bash** 
````
git diff mealie/schema/openai/__init__.py mealie/schema/meal_plan/__init__.py mealie/schema/_mealie/__init__.py; grep -n "PRODUCTION\|TESTING" -B3 -A3 mise.toml | head -30; grep -n 'py:format"' -A6 mise.toml
````
<details><summary>result, 2553 chars</summary>

````
diff --git a/mealie/schema/_mealie/__init__.py b/mealie/schema/_mealie/__init__.py
index 385dffe..387abed 100644
--- a/mealie/schema/_mealie/__init__.py
+++ b/mealie/schema/_mealie/__init__.py
@@ -3,12 +3,12 @@ from .datetime_parse import DateError, DateTimeError, DurationError, TimeError
 from .mealie_model import HasUUID, MealieModel, MealieOutModel, SearchType
 
 __all__ = [
-    "HasUUID",
-    "MealieModel",
-    "MealieOutModel",
-    "SearchType",
     "DateError",
     "DateTimeError",
     "DurationError",
     "TimeError",
+    "HasUUID",
+    "MealieModel",
+    "MealieOutModel",
+    "SearchType",
 ]
diff --git a/mealie/schema/openai/__init__.py b/mealie/schema/openai/__init__.py
index e51f2bb..a878a63 100644
--- a/mealie/schema/openai/__init__.py
+++ b/mealie/schema/openai/__init__.py
@@ -14,8 +14,9 @@ from .recipe import (
 from .recipe_ingredient import OpenAIIngredient, OpenAIIngredients
 
 __all__ = [
-    "OpenAIOrganizers",
     "OpenAICompiledSource",
+    "OpenAIText",
+    "OpenAIOrganizers",
     "OpenAIIngredient",
     "OpenAIIngredients",
     "OpenAIInstructionEnrichment",
@@ -25,5 +26,4 @@ __all__ = [
     "OpenAIRecipeInstruction",
     "OpenAIRecipeNotes",
     "OpenAIRecipeNutrition",
-    "OpenAIText",
 ]
10-[env]
11-DEFAULT_GROUP = "Home"
12-DEFAULT_HOUSEHOLD = "Family"
13:PRODUCTION = "false"
14-# Install from the committed lockfile; never re-resolve. Required because the
15-# rolling `exclude-newer` cooling window (pyproject [tool.uv]) would otherwise
16-# make every `uv run`/`uv sync` re-resolve and fail on in-window pins.
61:depends_post = ["py:format"]
62-
63-[tasks."dev:services"]
64-description = "Start Postgres and Mailpit containers"
65-dir = "docker"
66-run = "docker compose -f docker-compose.dev.yml up"
67-
--
107:[tasks."py:format"]
108-description = "Format Python code"
109-run = "uv run ruff format ."
110-
111-[tasks."py:lint"]
112-description = "Lint Python code"
113-run = "uv run ruff check ."
--
129:depends = ["py:format", "py:lint", "py:semgrep", "py:mypy", "py:test"]
130-
131-[tasks."py:coverage"]
132-description = "Run Python tests with coverage and open the HTML report"
133-run = [
134-  "uv run pytest",
135-  "uv run coverage report -m",
--
144:depends_post = ["py:format"]
145-
146-[tasks."py:package"]
147-description = "Build the Python sdist and wheel plus pinned requirements files in dist/"
148-depends = ["py:package:build"]
149-run = '''
150-version=$(python -c "import tomllib; print(tomllib.load(o
... [53 more characters]
````
</details>

The regenerated schema `__init__` files only reorder unrelated exports, since no schema class was added. I'll revert that noise and rerun the test-helper generators.


**24. Bash** 
````
git checkout -q mealie/schema/_mealie/__init__.py mealie/schema/{admin,group,household,openai,recipe,response,user}/__init__.py && export PRODUCTION=false PYTHONDONTWRITEBYTECODE=1 && uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | tail -5; uv run --frozen ruff format --no-cache mealie tests dev | tail -3; git status --short; git diff --stat tests/utils; ls dev/code-generation; grep -n "accept" -A3 tests/utils/api_routes/__init__.py
````
<details><summary>result, 1548 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
                    INFO     Generating pytest routes...              main.py:54
[12/25/26 14:18:33] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
728 files left unchanged
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/household_services/mealplan_ical_service.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d7e9a1b2f3_add_meal_plan_suggested.py
 tests/utils/api_routes/__init__.py | 5 +++++
 1 file changed, 5 insertions(+)
gen_py_pytest_data_paths.py
gen_py_pytest_routes.py
gen_py_schema_exports.py
gen_ts_locales.py
gen_ts_types.py
gen_ts_unit_systems.py
generated
main.py
openapi.json
templates
unit_systems.py
utils
442:def households_mealplans_item_id_accept(item_id):
443:    """`/api/households/mealplans/{item_id}/accept`"""
444:    return f"{prefix}/households/mealplans/{item_id}/accept"
445-
446-
447-def households_mealplans_rules_item_id(item_id):
````
</details>

TypeScript types still need regenerating. Rather than edit them by hand, I'll install just the `json2ts` converter into a temporary folder and run the real generator without its lint step.


**25. Bash** 
````
export PRODUCTION=false PYTHONDONTWRITEBYTECODE=1 && mkdir .tmp-j2t && npm install --prefix .tmp-j2t --cache .tmp-j2t/cache --no-audit --no-fund json-schema-to-typescript 2>&1 | tail -3 && cat > .tmp-j2t/run.py <<'EOF'
import subprocess, sys
sys.path.insert(0, "dev/code-generation")
import gen_ts_types

real_run = subprocess.run
# the frontend isn't installed, so skip the ESLint pass
gen_ts_types.subprocess.run = lambda cmd, *a, **k: None if cmd[0] == "pnpm" else real_run(cmd, *a, **k)
gen_ts_types.generate_typescript_types()
EOF
PATH="$PWD/.tmp-j2t/node_modules/.bin:$PATH" uv run --frozen python .tmp-j2t/run.py 2>&1 | grep -i "error\|fail" | head; git diff --stat frontend; git diff frontend/app/lib/api/types/meal-plan.ts; df -i . | tail -1
````
<details><summary>result, 2724 chars</summary>

````
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/meal-plan.ts | 31 +++++++++++++++++++++++--------
 2 files changed, 24 insertions(+), 9 deletions(-)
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
-  recipeScale?: number;
+export interface PlanEntryCopyCreate {
+  startDate: string;
+  endDate: string;
+  targetStartDate: string;
+  mode?: PlanEntryCopyMode;
+}
+export interface PlanEntryCopyOut {
+  created: PlanEntryOut[];
+  skippedDays: string[];
 }
 export interface PlanEntryOut {
   date: string;
@@ -33,6 +35,7 @@ export interface PlanEntryOut {
   text: string;
   recipeId: string | null;
   recipeScale: number;
+  suggested: boolean;
   id: number;
   groupId: string;
   userId: string;
@@ -91,6 +94,16 @@ export interface ToolOut {
   recipeCount: number;
   householdsWithTool: string[];
 }
+export interface PlanEntryCreate {
+  date: string;
+  endDate?: string | null;
+  entryType?: PlanEntryType;
+  title?: string;
+  text?: string;
+  recipeId?: string | null;
+  recipeScale?: number;
+  suggested?: boolean;
+}
 export interface PlanEntryReorderUpdate {
   date: string;
   endDate?: string | null;
@@ -104,6 +117,7 @@ export interface PlanEntrySave {
   text?: string;
   recipeId?: string | null;
   recipeScale?: number;
+  suggested?: boolean;
   groupId: string;
   userId: string;
 }
@@ -115,6 +129,7 @@ export interfa
... [224 more characters]
````
</details>

**26. Bash** 
````
git diff frontend/app/lib/api/types/analytics.ts; git checkout -q frontend/app/lib/api/types/analytics.ts; rm -rf .tmp-j2t; grep -rn "PlanEntryCopy" frontend/app --include=*.ts --include=*.vue | head; git status --short; df -i . | tail -1
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Running the generators directly fails on `PRODUCTION` missing (mise sets `PRODUCTION=false`). Set it by hand.
- (major) TS types need `json2ts` and ESLint from the uninstalled frontend. Installed only `json-schema-to-typescript` into a temporary folder in the repo, ran `generate_typescript_types()` with the `pnpm lint` step skipped, then removed the folder. So the types are generator output without the ESLint pass. The committed `meal-plan.ts` was already stale (copy types missing); the output adds them.
- (minor) The schema export generator only reordered `__all__` in unrelated `mealie/schema/*/__init__.py` files; reverted that noise.
EOF
````
<details><summary>result, 1367 chars</summary>

````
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
frontend/app/lib/api/types/meal-plan.ts:8:export type PlanEntryCopyMode = "append" | "replace" | "skip";
frontend/app/lib/api/types/meal-plan.ts:20:export interface PlanEntryCopyCreate {
frontend/app/lib/api/types/meal-plan.ts:24:  mode?: PlanEntryCopyMode;
frontend/app/lib/api/types/meal-plan.ts:26:export interface PlanEntryCopyOut {
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/household_services/mealplan_ical_service.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d7e9a1b2f3_add_meal_plan_suggested.py
/dev/loop0     917504 858564 58940   94% /work/mealie
````
</details>

Now the tests.


**27. Bash** 
````
grep -n "EventBusService" -B12 -A8 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py | head -60; sed -n 17,162p tests/fixtures/fixture_users.py; grep -n "ical" tests/integration_tests/user_household_tests/test_group_mealplan_ical.py | head; sed -n 1,80p tests/unit_tests/services_tests/scheduler/tasks/test_post_webhook.py | tail -30
````
<details><summary>result, 8822 chars</summary>

````
1-from datetime import date, timedelta
2-
3-import pytest
4-from fastapi.testclient import TestClient
5-from sqlalchemy import event, select
6-
7-from mealie.db.db_setup import session_context
8-from mealie.db.models.household import GroupMealPlan
9-from mealie.schema.recipe.recipe import RecipeDraft
10:from mealie.services.event_bus_service.event_bus_service import EventBusService
11-from mealie.services.event_bus_service.event_types import EventTypes
12-from tests.utils import api_routes
13-from tests.utils.factories import random_string
14-from tests.utils.fixture_schemas import TestUser
15-
16-# The tests share a household, so each one works on its own year
17-
18-
--
405-
406-    calls: list[dict] = []
407-    committed_ids: list[set[int]] = []
408-
409-    def record(_, **kwargs):
410-        calls.append(kwargs)
411-        # a separate session only sees what has been committed
412-        with session_context() as session:
413-            ids = kwargs["document_data"].mealplan_ids
414-            committed_ids.append(set(session.scalars(select(GroupMealPlan.id).where(GroupMealPlan.id.in_(ids)))))
415-
416-    # recorded after the setup, which publishes events of its own
417:    monkeypatch.setattr(EventBusService, "dispatch", record)
418-
419-    created = copy_entries(api_client, unique_user, source, day(source, 2), target, "replace")["created"]
420-
421-    assert len(calls) == 1
422-    call = calls[0]
423-    assert call["event_type"] is EventTypes.mealplan_entry_created
424-    assert str(call["household_id"]) == unique_user.household_id
425-    assert str(call["group_id"]) == unique_user.group_id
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
    if not isinstance(house
... [6322 more characters]
````
</details>

**28. Bash** 
````
cat > tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py <<'EOF'
from datetime import UTC, date, datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.repos.all_repositories import get_repositories
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from mealie.services.scheduler.tasks.create_timeline_events import create_mealplan_timeline_events
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# `unique_user` can manage the household, `unprivileged_user` is a member who can't.
# The tests share a household, so each one works on its own dates.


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


def listed(api_client: TestClient, user: TestUser, start: date, end: date | None = None, **params) -> list[dict]:
    response = api_client.get(
        api_routes.households_mealplans,
        headers=user.token,
        params={"perPage": -1, "start_date": start, "end_date": end or start, **params},
    )
    assert response.status_code == 200, response.text
    return response.json()["items"]


def titles(api_client: TestClient, user: TestUser, start: date, end: date | None = None, **params) -> list[str]:
    return [entry["title"] for entry in listed(api_client, user, start, end, **params)]


def accept(api_client: TestClient, user: TestUser, entry_id: int):
    return api_client.post(api_routes.households_mealplans_item_id_accept(entry_id), headers=user.token)


def assert_refused(response, status_code: int) -> None:
    assert response.status_code == status_code, response.text
    assert response.json()["detail"]["message"]


def record_events(monkeypatch: pytest.MonkeyPatch) -> list[EventTypes]:
    events: list[EventTypes] = []
    monkeypatch.setattr(EventBusService, "dispatch", lambda _, **kwargs: events.append(kwargs["event_type"]))
    return events


def test_suggest_and_accept(
    api_client: TestClient, unique_user: TestUser, unprivileged_user: TestUser, monkeypatch: pytest.MonkeyPatch
):
    day = date(2201, 1, 1)
    events = record_events(monkeypatch)

    suggestion = create(api_client, unprivileged_user, day, "wish", suggested=True)
    assert suggestion["suggested"] is True
    assert events == []
    assert titles(api_client, unique_user, day) == []
    asser
... [13281 more characters]
````
<details><summary>result, 5054 chars</summary>

````
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-25T14:19:39: Running new model migration (migrate_recipe_last_made_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-25T14:19:39: Running new model migration (migrate_foods_on_hand_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-25T14:19:39: Running new model migration (migrate_tools_on_hand_to_household)
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T14:19:39: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T14:19:39: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T14:19:39: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|
... [2554 more characters]
````
</details>

**29. Bash** 
````
export PYTHONDONTWRITEBYTECODE=1 PRODUCTION=false; T=tests/integration_tests/user_household_tests
timeout 580 uv run --frozen pytest -p no:cacheprovider -q -n 3 -p no:logging $T/test_group_mealplan*.py tests/unit_tests/test_meal_plan*migration.py tests/unit_tests/test_alembic.py tests/integration_tests/test_route_permissions.py $T/test_group_notifications.py $T/test_tenant_fields_on_update.py tests/unit_tests/services_tests/test_mealplan_ical.py tests/unit_tests/services_tests/scheduler tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/unit_tests/test_exceptions.py > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed|^E " /tmp/pt.log | tail -30
````
<details><summary>result, 167 chars</summary>

````
1
E       KeyError: 'lastMade'
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py::test_today_webhooks_and_history_skip_suggestions
````
</details>

**30. Bash** 
````
grep -n "lastMade\|last_made" tests/unit_tests/services_tests/scheduler/tasks/test_create_timeline_events.py | head -8; grep -n "households/self/recipes" -B2 tests/utils/api_routes/__init__.py
````
<details><summary>result, 635 chars</summary>

````
31:    assert "lastMade" not in original_recipe_data
69:    assert "lastMade" not in new_recipe_data
92:    assert response_json["lastMade"]
93:    assert parse_dt(response_json["lastMade"]).date() == datetime.now(UTC).date()
99:    assert response_json["lastMade"] is None
160:        api_routes.recipes_slug_last_made(recipe.slug),
249:        api_routes.recipes_slug_last_made(recipe.slug),
258:    assert household_recipe.last_made == future_dt
461-
462-def households_self_recipes_recipe_slug(recipe_slug):
463:    """`/api/households/self/recipes/{recipe_slug}`"""
464:    return f"{prefix}/households/self/recipes/{recipe_slug}"
````
</details>

**31. Bash** 
````
uv run --frozen python - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py"); s=p.read_text()
s=s.replace('''    recipe = api_client.get(api_routes.recipes_slug(recipe_name), headers=user.token).json()
    assert recipe["lastMade"] is None
''','''    url = api_routes.households_self_recipes_recipe_slug(recipe["slug"])
    assert api_client.get(url, headers=user.token).json()["lastMade"] is None
''')
p.write_text(s)
EOF
export PYTHONDONTWRITEBYTECODE=1 PRODUCTION=false
uv run --frozen pytest -p no:cacheprovider -q -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed|^E " /tmp/pt.log | tail; uv run --frozen ruff format --no-cache mealie tests; uv run --frozen ruff check --no-cache mealie tests; uv run --frozen mypy --cache-dir=/tmp/mypy mealie 2>&1 | tail -5
````
<details><summary>result, 1244 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
715 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_meals.py:1:1: I001 [*] Import block is un-sorted or un-formatted
tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py:151:13: DTZ011 `datetime.date.today()` used
tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py:176:30: DTZ011 `datetime.date.today()` used
tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py:177:30: DTZ011 `datetime.date.today()` used
tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py:178:30: DTZ011 `datetime.date.today()` used
Found 5 errors.
[*] 1 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 491 source files
````
</details>

**32. Bash** 
````
cat > /tmp/fix.py <<'EOF'
from pathlib import Path
def sub(path, old, new):
    p=Path(path); s=p.read_text(); assert old in s,(path,old); p.write_text(s.replace(old,new))
t="tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py"
p=Path(t); s=p.read_text()
s=s.replace("date.today()","today()")
s=s.replace("    today = today()\n","    day = today()\n").replace("create(api_client, user, today, \"wish\"","create(api_client, user, day, \"wish\"")
s=s.replace("""def payload(""","""def today() -> date:
    return datetime.now(tzlocal()).date()


def payload(""")
s=s.replace("import pytest\n","import pytest\nfrom dateutil.tz import tzlocal\n")
p.write_text(s)

d="docs/product.md"
sub(d,"""- a recipe scale greater than 0 (default 1)

""","""- a recipe scale greater than 0 (default 1)
- whether it is a [suggestion](#suggestions) (`suggested`, default `false`)

""")
sub(d,"""Every member of the household can read, add, change and remove entries of the plan. Nobody outside""","""Every member of the household can read and add entries of the plan. Those with permission to manage the household can change and remove every entry. Everyone else changes, moves to another day (or between day and week) and removes only entries that they made, whichever way they do it: change, removal, reorder or a `replace` copy. Otherwise the answer is 403 and nothing changes. Arranging entries within their list is not a change, so every member can do it. The removal that follows from [deleting a recipe or user](#deleted-recipes-and-users) is not restricted by this. Nobody outside""")
sub(d,"""## Managing entries
""","""### Suggestions

A suggestion is a wish that a member puts into the plan. It is not planned: until someone accepts it, everything that reads or uses the plan treats it as if it were not there. That covers the entry list, today's meals, reading one entry, the calendar feed, webhooks, the recipe history, reorder and copy. The one exception is the entry list with `include_suggestions=true`.

- Every member can suggest.
- Suggestions can be changed and removed like other entries, under the same [access rules](#ownership-and-access). A change keeps them suggestions.
- Adding, changing and removing a suggestion notifies nobody.
- Only accepting makes a suggestion a planned meal. It takes the permission to manage the household.

## Refusals

The app shows people only the text in `detail.message`. A 403, 404 or 409 about the meal plan therefore has a sentence for people there. Some older answers do not have one yet: the 404 for a recipe of another group and the 409 of a reorder whose ids do not match.

## Managing entries
""")
sub(d,"""`POST /api/households/mealplans` adds an entry of the requester and answers 201.""","""`POST /api/households/mealplans` adds an entry of the requester and answers 201. With `suggested`, the entry is a suggestion.""")
sub(d,"""Subscribers to new meal plan entries get a notification.

The entry goes""","""Subscribers t
... [3138 more characters]
````
<details><summary>result, 2591 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 1 error (1 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
715 files left unchanged
0
diff --git a/mealie/repos/repository_meals.py b/mealie/repos/repository_meals.py
index b2edd40..03e6783 100644
--- a/mealie/repos/repository_meals.py
+++ b/mealie/repos/repository_meals.py
@@ -4,7 +4,12 @@ from typing import Any
 from pydantic import UUID4, BaseModel
 from sqlalchemy import or_, select
 
-from mealie.core.exceptions import MealPlanEntriesChanged
+from mealie.core.exceptions import (
+    MealPlanEntriesChanged,
+    MealPlanEntryNotOwned,
+    MealPlanEntryNotSuggested,
+    MealPlanSuggestionReordered,
+)
 from mealie.db.models.household import GroupMealPlan
 from mealie.schema.meal_plan.new_meal import (
     PlanEntryCopyCreate,
@@ -17,6 +22,9 @@ from mealie.schema.meal_plan.new_meal import (
 
 from .repository_generic import HouseholdRepositoryGeneric
 
+PLANNED = GroupMealPlan.suggested.is_(False)
+"""Suggestions aren't planned, so everything which reads or uses the plan filters by this"""
+
 
 class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
     def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
@@ -24,6 +32,8 @@ class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
         current_entry = self._query_one(match_value=match_value)
 M docs/product.md
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/household_services/mealplan_ical_service.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d7e9a1b2f3_add_meal_plan_suggested.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
?? tests/unit_tests/test_meal_plan_suggested_migration.py
/dev/loop0     917504 858454 59050   94% /work/mealie
[This command modified 
... [91 more characters]
````
</details>

Code, docs and tests are in place and the last test run exited cleanly. I'm confirming the pass count, then doing a final review and committing.


**33. Bash** 
````
tail -5 /tmp/pt.log; git diff mealie/routes/households/controller_mealplan.py | grep "^[+-]" | head -60; grep -rn "mealplans.*queryFilter\|meal_entries" mealie --include=*.py | head
````
<details><summary>result, 3371 chars</summary>

````
[INFO|migration|L611] 2026-12-25T14:22:40: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-25T14:22:40: Running upgrade a136609cde0f -> c4d7e9a1b2f3, add meal plan suggested
[INFO|init_db|L134] 2026-12-25T14:22:40: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T14:22:40: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T14:22:41: Generating Default User
--- a/mealie/routes/households/controller_mealplan.py
+++ b/mealie/routes/households/controller_mealplan.py
-from mealie.core.exceptions import MealPlanEntriesChanged, mealie_registered_exceptions
+from mealie.core.exceptions import (
+    MealPlanEntriesChanged,
+    MealPlanEntryNotOwned,
+    MealPlanEntryNotSuggested,
+    MealPlanSuggestionReordered,
+    mealie_registered_exceptions,
+)
-from mealie.repos.repository_meals import RepositoryMeals
+from mealie.repos.repository_meals import PLANNED, RepositoryMeals
-from mealie.routes._base.permissions import not_found
+from mealie.routes._base.permissions import Perm, forbidden, not_found, require
+from mealie.schema.response import ErrorResponse
+    def _get_entry(self, item_id: int) -> PlanEntryOut:
+        entry = self.repo.get_one(item_id)
+        if entry is None:
+            raise not_found(self.t("mealplan.entry-not-found"))
+
+        return entry
+
+    def _not_your_entry(self) -> HTTPException:
+        return forbidden(self.t("mealplan.not-your-entry"))
+
+    def _require_own_entry(self, entry: PlanEntryOut) -> None:
+        """Whoever can't manage the household only changes and removes entries they added"""
+        if not self.user.can_manage_household and entry.user_id != self.user.id:
+            raise self._not_your_entry()
+
+    def _publish_entry_event(self, event_type: EventTypes, operation: EventOperation, entry: PlanEntryOut) -> None:
+        # suggestions aren't planned, so nobody hears about them
+        if entry.suggested:
+            return
+
+        self.publish_event(
+            event_type=event_type,
+            document_data=EventMealplanData(
+                operation=operation,
+                mealplan_id=entry.id,
+                recipe_id=entry.recipe_id,
+                recipe_name=entry.recipe.name if entry.recipe else None,
+                recipe_slug=entry.recipe.slug if entry.recipe else None,
+                date=entry.date,
+                end_date=entry.end_date,
+            ),
+            g
... [871 more characters]
````
</details>

**34. Bash** 
````
grep -nE "passed|failed|100%" /tmp/pt.log | tail -5; grep -n "def get_model_and_model_attr" -A75 mealie/services/query_filter/builder.py; grep -rn "meal_entries\|mealEntries\|mealplans\." tests frontend/app docs/docs 2>/dev/null | head
````
<details><summary>result, 5252 chars</summary>

````
11:......................................................................   [100%]
275:    def get_model_and_model_attr_from_attr_string[Model: SqlAlchemyBase](
276-        cls,
277-        attr_string: str,
278-        model: type[Model],
279-        *,
280-        collect_relationships: RelationshipChain | None = None,
281-    ) -> tuple[type[SqlAlchemyBase], InstrumentedAttribute]:
282-        """
283-        Take an attribute string and traverse a database model and its relationships to get the desired
284-        model and model attribute. Optionally collect the relationships traversed on the way, which can then
285-        be applied with `_wrap_in_relationships` when filtering or `_aggregate_over_relationships` when ordering.
286-
287-        If the attribute string is invalid, raises a `ValueError`.
288-
289-        For instance, the attribute string "user.name" on `RecipeModel`
290-        will return the `User` model's `name` attribute.
291-
292-        Works with shallow attributes (e.g. "slug" from `RecipeModel`)
293-        and arbitrarily deep ones (e.g. "recipe.group.preferences" on `RecipeTimelineEvent`).
294-        """
295-        mapper: Mapper
296-        model_attr: InstrumentedAttribute | None = None
297-
298-        attribute_chain = decamelize(attr_string).split(".")
299-        if not attribute_chain:
300-            raise ValueError("invalid query string: attribute name cannot be empty")
301-
302-        current_model: type[SqlAlchemyBase] = model
303-        for i, attribute_link in enumerate(attribute_chain):
304-            try:
305-                model_attr = getattr(current_model, attribute_link)
306-
307-                # proxied attributes can't be joined to the query directly, so we need to inspect the proxy
308-                # and get the actual model and its attribute
309-                if isinstance(model_attr, AssociationProxyInstance):
310-                    proxied_attribute_link = model_attr.target_collection
311-                    next_attribute_link = model_attr.value_attr
312-                    model_attr = getattr(current_model, proxied_attribute_link)
313-
314-                    mapper = sa.inspect(current_model)
315-                    relationship = mapper.relationships[proxied_attribute_link]
316-                    if collect_relationships is not None:
317-                        collect_relationships.append((model_attr, relationship.uselist))
318-                    current_model = relationship.map
... [2752 more characters]
````
</details>

`queryFilter` can also reach the plan through relationships such as `mealEntries.date` on recipes, which plan rules and cookbooks use. I'm checking whether suggestions leak through that path.


**35. Bash** 
````
sed -n 343,470p mealie/services/query_filter/builder.py; grep -n "_wrap_in_relationships\|_aggregate_over_relationships\|get_model_and_model_attr\|collect_relationships\|\.any(\|\.has(\|relationships" mealie/services/query_filter/builder.py; grep -rn "column_aliases" -A8 mealie/repos/repository_recipes.py | head -30; grep -n "mealplans" -B1 -A2 mealie/db/models/users/users.py
````
<details><summary>result, 9836 chars</summary>

````
    def _aggregate_over_relationships[Model: SqlAlchemyBase](
        element: sa.ColumnElement, relationships: RelationshipChain, model: type[Model], *, descending: bool
    ) -> sa.ColumnElement:
        """
        Reduce a related attribute to a single value per record with a correlated subquery.

        Joining a relationship can return more than one row per record, which breaks LIMIT and OFFSET. That holds
        for "to-one" relationships too, since `uselist=False` is an ORM declaration rather than a unique constraint.
        Aggregating keeps one row per record and picks the value the ordering would have surfaced anyway:
        the lowest when ascending, the highest when descending.
        """
        join_conditions: list[sa.ColumnElement] = []
        for relationship_attr, _ in relationships:
            relationship = cast(RelationshipProperty, relationship_attr.property)
            join_conditions.append(relationship.primaryjoin)
            if relationship.secondary is not None:
                join_conditions.append(relationship.secondaryjoin)

        aggregate = sa.func.max if descending else sa.func.min
        return sa.select(aggregate(element)).where(*join_conditions).correlate(model).scalar_subquery()

    @classmethod
    def get_order_attr[Model: SqlAlchemyBase](
        cls,
        attr_string: str,
        model: type[Model],
        *,
        descending: bool,
        column_aliases: dict[str, sa.ColumnElement] | None = None,
    ) -> sa.ColumnElement:
        """
        Resolve an attribute string into an element a query can be ordered by.
        If you need to order on a custom column expression (e.g. a computed property), you can supply column aliases
        """
        relationships: RelationshipChain = []
        _, order_attr = cls.get_model_and_model_attr_from_attr_string(
            attr_string, model, collect_relationships=relationships
        )

        if column_aliases and (column_alias := column_aliases.get(order_attr.key)) is not None:
            # aliases are already expressed on the base model, so there is nothing left to traverse
            return cls._transform_model_attr(column_alias, column_alias.type)

        order_attr = cls._transform_model_attr(order_attr, order_attr.type)
        if not relationships:
            return order_attr

        return cls._aggregate_over_relationships(order_attr, relationships, model, descending=descending)

    @staticmethod
    def _wrap_in_relationships(elem
... [7336 more characters]
````
</details>

It does leak: `GET /recipes?queryFilter=mealEntries.date ...` (and so plan rules and cookbooks) would match a recipe that is only suggested. I'll close that in the filter builder and test it.


**36. Bash** 
````
cat > /tmp/fix2.py <<'EOF'
from pathlib import Path
def sub(path, old, new):
    p=Path(path); s=p.read_text(); assert s.count(old)==1,(path,old); p.write_text(s.replace(old,new))
m="mealie/db/models/household/mealplan.py"
sub(m, """    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlan(""", """    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlan(""") 
p=Path(m); s=p.read_text()
head, tail = s.split("class GroupMealPlan(SqlAlchemyBase, BaseMixins):")
tail = tail.replace("""    @auto_init()
    def __init__(self, **_) -> None:
        pass
""", """    @auto_init()
    def __init__(self, **_) -> None:
        pass

    @classmethod
    def related_criteria(cls) -> ColumnElement[bool]:
        \"\"\"
        Suggestions aren't planned, so everything which reads or uses the plan filters by this.
        Query filters apply it whenever they reach entries through a relationship.
        \"\"\"
        return cls.suggested.is_(False)
""")
p.write_text(head+"class GroupMealPlan(SqlAlchemyBase, BaseMixins):"+tail)
sub(m, "from sqlalchemy import Boolean, Column, Date,", "from sqlalchemy import Boolean, Column, ColumnElement, Date,")

r="mealie/repos/repository_meals.py"
sub(r, '''PLANNED = GroupMealPlan.suggested.is_(False)
"""Suggestions aren't planned, so everything which reads or uses the plan filters by this"""
''', '''PLANNED = GroupMealPlan.related_criteria()
"""Keeps suggestions out, see `GroupMealPlan.related_criteria`"""
''')

b="mealie/services/query_filter/builder.py"
sub(b, """        for relationship_attr, _ in relationships:
            relationship = cast(RelationshipProperty, relationship_attr.property)
            join_conditions.append(relationship.primaryjoin)
""", """        for relationship_attr, _ in relationships:
            relationship = cast(RelationshipProperty, relationship_attr.property)
            join_conditions.append(relationship.primaryjoin)
            join_conditions.extend(QueryFilterBuilder._related_criteria(relationship_attr))
""")
sub(b, """        for relationship_attr, uselist in reversed(relationships):
            element""", """        for relationship_attr, uselist in reversed(relationships):
            element = sa.and_(element, *QueryFilterBuilder._related_criteria(relationship_attr))
            element""")
sub(b, """    @staticmethod
    def _wrap_in_relationships(""", """    @staticmethod
    def _related_criteria(relationship_attr: InstrumentedAttribute) -> list[sa.ColumnElement]:
        \"\"\"The conditions a model puts on its rows being reached through a relationship\"\"\"
        related_model = cast(RelationshipProperty, relationship_attr.property).mapper.class_
        criteria = getattr(related_model, "related_criteria", None)
        return [criteria()] if criteria else []

    @staticmethod
    def _wrap_in_relationships(""")

t="tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py"
p=Path(t); s=p.
... [2724 more characters]
````
<details><summary>result, 1217 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/db/models/household/mealplan.py:1:1: I001 [*] Import block is un-sorted or un-formatted
mealie/db/models/household/mealplan.py:4:121: E501 Line too long (130 > 120)
Found 2 errors.
[*] 1 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 714 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 491 source files
4
ERROR: file or directory not found: tests/integration_tests/recipe_tests/test_recipe_cross_household.py
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="0" time="20.329" timestamp="2026-12-25T14:24:28.132537+00:00" hostname="vm" />
[This command modified 1 file you've previously read: mealie/repos/repository_meals.py. Call Read before editing.]
````
</details>

**37. Bash** 
````
export PYTHONDONTWRITEBYTECODE=1 PRODUCTION=false; T=tests/integration_tests/user_household_tests
sed -n 1,8p mealie/db/models/household/mealplan.py; uv run --frozen ruff check --no-cache --fix mealie tests; uv run --frozen ruff format --no-cache mealie tests; uv run --frozen ruff check --no-cache mealie tests; sed -n 1,8p mealie/db/models/household/mealplan.py
timeout 580 uv run --frozen pytest -p no:cacheprovider -n 3 -p no:logging $T/test_group_mealplan*.py tests/unit_tests/test_meal_plan*migration.py tests/unit_tests/test_alembic.py tests/integration_tests/test_route_permissions.py $T/test_group_notifications.py $T/test_tenant_fields_on_update.py tests/unit_tests/services_tests/test_mealplan_ical.py tests/unit_tests/services_tests/scheduler tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/unit_tests/test_exceptions.py tests/integration_tests/admin_tests/test_admin_user_actions.py $(ls tests/integration_tests/recipe_tests/*cross_household* tests/integration_tests/recipe_tests/test_recipe_crud.py 2>/dev/null) $T/test_group_cookbooks.py --junitxml=/tmp/j.xml > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)" /tmp/pt.log | tail; grep -o '<testsuite [^>]*>' /tmp/j.xml; git status --short; df -i . | tail -1
````
<details><summary>result, 1650 chars</summary>

````
import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    Column,
    ColumnElement,
    Date,
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
715 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    Column,
    ColumnElement,
    Date,
0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="519" time="64.213" timestamp="2026-12-25T14:25:03.209334+00:00" hostname="vm">
 M docs/product.md
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/household_services/mealplan_ical_service.py
 M mealie/services/query_filter/builder.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-00.00.00_c4d7e9a1b2f3_add_meal_plan_suggested.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
?? tests/unit_tests/test_meal_plan_suggested_migration.py
/dev/loop0     917504 859519 57985   94% /work/mealie
````
</details>

**38. Bash** 
````
grep -n "not_found\|HTTPException\|raise" mealie/routes/households/controller_mealplan_ical.py
````
<details><summary>result, 174 chars</summary>

````
12:from mealie.routes._base.permissions import Perm, not_found, require
28:            raise not_found("Household not found")
66:        raise not_found("Calendar not found")
````
</details>

**39. Bash** 
````
grep -n "Writing Style" -A25 CONTRIBUTING.md; echo "- (minor) pytest's final \"N passed\" line did not appear in captured output (only app logs after [100%]); read counts from --junitxml instead." >> /work/handoff/worklog.md; git log -1 --format='%an <%ae>'; git config user.name; git branch --show-current
````
<details><summary>result, 2184 chars</summary>

````
20:## Writing Style
21-This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.
22-
23-**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.
24-
25-**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:
26-
27-- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
28-- Use one word for one meaning. Do not vary synonyms for style.
29-- Use active voice only. Do not use passive constructions.
30-- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
31-- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
32-- Put one instruction in each sentence.
33-- Do not use idioms, metaphors, or hedging.
34-- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
35-- Write comments that document what the code does only when the code is not self-documenting.
36-
37-The goal is text that each reviewer can understand in one read.
38-
39-### UI Text
40-New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.
41-
42-- Write what a person would naturally say on that screen. Read the string out loud in context.
43-- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
44-- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
45-- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
Dev <dev@localhost>
Dev
main
````
</details>

**40. Bash** 
````
git checkout -q -b feat/suggested-meals && git add -A && git commit -q -F - <<'EOF'
feat: add suggested meals to the meal plan

All household members can add a suggestion with `suggested: true`.
A user with permission to manage the household can accept it with
`POST /households/mealplans/{id}/accept`.

A suggestion is not part of the plan. Today's meals, the calendar feed,
webhooks, the recipe history, copy, reorder and query filters ignore it.
The entry list returns it only with `include_suggestions=true`.

Breaking change: a member without permission to manage the household can
no longer change, move or remove the meals of other members.

The TypeScript types come from the code generator without the ESLint pass.
EOF
git status --short; git log --oneline | head -2; git show --stat HEAD | tail -18
````
<details><summary>result, 1132 chars</summary>

````
17b9759 feat: add suggested meals to the meal plan
e3e671c Initial commit

 docs/product.md                                    |  36 ++-
 frontend/app/lib/api/types/meal-plan.ts            |  31 +-
 ...0.00.00_c4d7e9a1b2f3_add_meal_plan_suggested.py |  27 ++
 mealie/core/exceptions.py                          |  25 ++
 mealie/db/models/household/mealplan.py             |  27 +-
 mealie/lang/messages/en-US.json                    |   4 +
 mealie/repos/repository_meals.py                   |  87 +++++-
 mealie/routes/households/controller_mealplan.py    | 156 +++++-----
 mealie/schema/meal_plan/new_meal.py                |   3 +
 .../household_services/mealplan_ical_service.py    |   3 +-
 mealie/services/query_filter/builder.py            |   9 +
 tests/integration_tests/test_route_permissions.py  |   1 +
 .../test_group_mealplan_suggestions.py             | 327 +++++++++++++++++++++
 .../test_meal_plan_suggested_migration.py          |  26 ++
 tests/utils/api_routes/__init__.py                 |   5 +
 15 files changed, 676 insertions(+), 91 deletions(-)
````
</details>

Suggested meals are built in the backend and committed as one commit (`17b9759`) on a new branch, `feat/suggested-meals`, not on `main`.

**What you get**
- `POST` takes `suggested`, every returned entry has the field, and `POST /{id}/accept` turns a suggestion into a planned meal (409 if it isn't one).
- Suggestions are left out of the list (unless `include_suggestions=true`), today, the calendar feed, webhooks, the nightly job and copying.
- People without the manage permission can only change, move or remove their own meals, including by reorder and by a `replace` copy. A refusal changes nothing.
- `docs/product.md` is updated, and there is a database migration.

**What I decided for you**
- **Recipe filters:** filters and sorting such as `mealEntries.date` (also in cookbooks and plan rules) could see suggestions, so they ignore them now.
- **Reading one suggestion:** `GET /{id}` answers 404, since only the list shows suggestions.
- **Editing suggestions:** an edit can't accept one, and editing or deleting one notifies nobody. Managers reject a suggestion by deleting it.
- **Order:** suggestions don't affect where planned meals go. An accepted meal is placed by meal type, like a new one.
- **Reorder:** anyone can rearrange meals within a day or week. Moving someone else's meal to another day, or between day and week, needs the permission. Suggestions can't be reordered.
- **Older error answers:** two still have no `detail.message`, so the app shows nothing for them: a recipe from another group (404) and an out-of-date reorder (409). You said existing answers can stay.

**Check before release**
- **Deleting a recipe** still removes the meals that use it, including other people's. Blocking that would change recipe deletion, which I treated as outside this request.
- **Current app:** members without the permission will now be refused when they edit or remove other people's meals in today's planner.

**Checks**
- **Tests:** 519 selected tests passed (meal plan, notifications, permissions, migrations, backup, repositories, scheduler and cookbooks). I didn't run the full suite.
- **Lint and types:** `ruff check`, `ruff format` and `mypy` are clean.
- **Not run:** frontend lint, type check and tests, because the frontend isn't installed. I also didn't test against PostgreSQL.
- **TypeScript types:** they come from the real generator, but without its ESLint pass. `meal-plan.ts` also gains the copy types, which were missing before.

The code generator's lint step tried to install the frontend and used up every free file slot (inode) on the disk. I removed what it had installed. That and other snags are in `/work/handoff/worklog.md`.
