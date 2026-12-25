# 1 / s4


**1. Bash** 
````
git status --short && git log --oneline | head -5 && ls /work/handoff; grep -rniE "meal_?plan|GroupMealPlan" --include=*.py mealie -l; ls tests/integration_tests/user_household_tests tests/unit_tests; cat CONTRIBUTING.md
````
<details><summary>result, 9957 chars</summary>

````
f4fcf2e feat: close the meal plan and summarize planned recipes
02d57e2 feat: put the meal plan on a shopping list
85c8957 feat: add suggested meals to the meal plan
054847e Initial commit
mealie/routes/recipe/recipe_crud_routes.py
mealie/routes/recipe/bulk_actions.py
mealie/routes/households/controller_mealplan_ical.py
mealie/routes/households/__init__.py
mealie/routes/households/controller_mealplan_rules.py
mealie/routes/households/controller_mealplan.py
mealie/routes/spa/manifest.py
mealie/routes/_base/mixins.py
mealie/routes/users/crud.py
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
mealie/repos/repository_users.py
mealie/repos/repository_recipes.py
mealie/repos/repository_factory.py
mealie/repos/repository_meals.py
mealie/repos/repository_meal_plan_rules.py
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py
mealie/alembic/versions/2026-10-15-00.00.00_1e69ea7cd45e_add_mealplan_ical_token_to_household_.py
mealie/alembic/versions/2026-12-25-12.00.00_b81f4c2a6d90_add_meal_plan_bought.py
mealie/alembic/versions/2024-09-18-14.52.55_1fe4bd37ccc8_add_households_filter_to_meal_plans.py
mealie/alembic/versions/2023-01-21-16.54.44_165d943c64ee_add_related_user_to_mealplan.py
mealie/alembic/versions/2023-02-07-20.57.21_ff5f73b01a7a_add_missing_foreign_key_and_order_.py
mealie/alembic/versions/2026-12-25-00.00.00_7d4b2e9c1f86_add_meal_plan_suggested.py
mealie/alembic/versions/2026-10-22-17.35.44_a9f823e9e441_add_end_date_to_group_meal_plans.py
mealie/alembic/versions/2026-03-26-20.48.28_cdc93edaf73d_add_mealplan_updated_and_deleted_to_.py
mealie/alembic/versions/2026-12-25-18.00.00_c3a9e5f17b24_add_mealplan_closed_until.py
mealie/alembic/versions/2024-10-08-21.17.31_86054b40fd06_added_query_filter_string_to_cookbook_.py
mealie/alembic/versions/2026-10-12-00.00.00_a8f3b2c1d4e5_add_recipe_scale_to_meal_plan.py
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py
mealie/alembic/versions/2024-07-12-16.16.29_feecc8ffb956_a
... [7457 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py mealie/db/models/household/mealplan.py mealie/schema/meal_plan/new_meal.py mealie/services/household_services/mealplan_shopping.py mealie/services/household_services/mealplan_ical_service.py
````
<details><summary>result, 2212 chars</summary>

````
<persisted-output>
Output too large (61.2KB). Full output saved to: /root/.claude/projects/-work-mealie/d22b02b0-ffcf-422b-8943-01c92fab511d/tool-results/b95l6c03e.txt

Preview (start and end):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import (
    MealPlanDayClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanSuggestionNotPlanned,
    mealie_registered_exceptions,
)
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
[… 59.2KB omitted …]
            # there's no revision counter, so the modified time doubles as an ever-increasing sequence number
            lines.append(f"SEQUENCE:{int(last_modified.timestamp())}")

        # date range entries (e.g. a week) aren't on a specific day, so they're always all-day events spanning the range
        start_time = None if entry.end_date else query.time_for(entry.entry_type)
        if start_time:
            start = datetime.combine(entry.date, start_time, tzinfo=tz)
            lines.append(f"DTSTART:{_format_utc(start)}")
            lines.append(f"DTEND:{_format_utc(start + timedelta(minutes=query.duration))}")
        else:
            # DTEND is exclusive, so it's the day after the last day
            last_day = entry.end_date or entry.date
            lines.append(f"DTSTART;VALUE=DATE:{_format_date(entry.date)}")
            lines.append(f"DTEND;VALUE=DATE:{_format_date(last_day + timedelta(days=1))}")

        lines.append(f"SUMMARY:{_escape_text(summary)}")
        categories = [fields["type"]]
        if entry.recipe:
            categories.extend(category.name for category in entry.recipe.recipe_category or [])
        lines.append(f"CATEGORIES:{','.join(_escape_text(category) for category in categories)}")
        if description:
            lines.append(f"DESCRIPTION:{_escape_text(description)}")
        if url:
            lines.append(f"URL:{url}")
        lines.append("TRANSP:TRANSPARENT")
        lines.append("END:VEVENT")
        return lines
</persisted-output>
````
</details>

**3. Bash** 
````
git show --stat HEAD HEAD~1 HEAD~2; grep -rnE "GroupMealPlan\b|\.meals\b|meal_entries|mealplan_entries|group_meal_plans|meal_plan" --include=*.py mealie | grep -vE "^mealie/(alembic|schema/meal_plan/__init__|routes/households/controller_mealplan.py|repos/repository_meals.py)"
````
<details><summary>result, 11081 chars</summary>

````
commit f4fcf2efff449def35993240bb3c616011a4b8a1
Author: Dev <dev@localhost>
Date:   Fri Dec 25 12:18:58 2026 +0000

    feat: close the meal plan and summarize planned recipes
    
    Add `GET` and `PUT /api/households/mealplans/closed`. A household manager
    closes the plan up to and including `closedUntil`. A `null` value opens
    all days.
    
    Nobody can change the meals on closed days. The API returns 409 and does
    not apply any part of the request. This includes these indirect changes:
    
    - the deletion of a recipe with a meal on a closed day
    - the deletion of a user with a meal on a closed day
    - a move of a user to another household, if this changes a closed day
    
    Users can still copy closed days and add their meals to a shopping list.
    
    Add `GET /api/households/mealplans/summary`. It returns how often each
    recipe occurs in the plan between `start_date` and `end_date`.

 frontend/app/lib/api/types/meal-plan.ts            |  14 +
 ...00.00_c3a9e5f17b24_add_mealplan_closed_until.py |  26 ++
 mealie/core/exceptions.py                          |   9 +
 mealie/db/models/household/preferences.py          |   4 +
 mealie/lang/messages/en-US.json                    |   1 +
 mealie/repos/repository_meals.py                   | 106 +++++-
 mealie/repos/repository_recipes.py                 |   9 +
 mealie/repos/repository_users.py                   |  37 ++-
 mealie/routes/_base/mixins.py                      |   6 +
 mealie/routes/households/controller_mealplan.py    |  42 ++-
 mealie/routes/recipe/bulk_actions.py               |   6 +-
 mealie/routes/recipe/recipe_crud_routes.py         |   6 +
 mealie/routes/users/crud.py                        |   6 +
 mealie/schema/meal_plan/__init__.py                |   8 +
 mealie/schema/meal_plan/new_meal.py                |  20 ++
 mealie/services/backups_v2/alchemy_exporter.py     |   2 +-
 tests/integration_tests/test_route_permissions.py  |   1 +
 .../test_group_mealplan_closed.py                  | 356 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   4 +
 19 files changed, 654 insertions(+), 9 deletions(-)

commit 02d57e2061d16e48968945f9c399bae7be04a3ef
Author: Dev <dev@localhost>
Date:   Fri Dec 25 12:10:54 2026 +0000

    feat: put the meal plan on a shopping list
    
    Add `POST /api/households/mealplans/shopping`. It adds the ingredients of
    the planned recipes for
... [8581 more characters]
````
</details>

**4. Bash** 
````
cat mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 18250 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import (
    MealPlanDayClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanSuggestionNotPlanned,
    mealie_registered_exceptions,
)
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, forbidden, not_found, require
from mealie.routes.households.controller_shopping_lists import publish_list_item_events
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    MAX_PLAN_RANGE_DAYS,
    PlanClosedOut,
    PlanClosedUpdate,
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
    PlanShoppingCreate,
    PlanShoppingOut,
    PlanSummaryOut,
    RandomPlanEntryCreate,
)
from mealie.schema.meal_plan.plan_rules import PlanRulesDay
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.response import ErrorResponse
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services.event_bus_service.event_types import (
    EventMealplanBulkData,
    EventMealplanData,
    EventOperation,
    EventTypes,
)
from mealie.services.household_services.mealplan_shopping import MealPlanShoppingService
from mealie.services.query_filter.builder import QueryFilterBuilder

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
}
"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""


@controller(router)
class GroupMealplanController(BaseCru
... [15750 more characters]
````
</details>

**5. Bash** 
````
cat mealie/repos/repository_meals.py mealie/db/models/household/mealplan.py
````
<details><summary>result, 25027 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, and_, func, or_, select, update
from sqlalchemy.orm import Session

from mealie.core.exceptions import (
    MealPlanDayClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanSuggestionNotPlanned,
)
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.household.preferences import HouseholdPreferencesModel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.users import User
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
    PlanSummaryRecipe,
)
from mealie.schema.response.pagination import PaginationBase, PaginationQuery

from .repository_generic import HouseholdRepositoryGeneric


def require_no_closed_meals(session: Session, *criteria: ColumnElement[bool]) -> None:
    """
    Raises `MealPlanDayClosed` if a meal which matches `criteria` is on a closed day of its household's plan.

    For changes outside of the meal plan which would take meals with them, in any household.
    """
    stmt = (
        select(GroupMealPlan.id)
        .join(User, User.id == GroupMealPlan.user_id)
        .join(HouseholdPreferencesModel, HouseholdPreferencesModel.household_id == User.household_id)
        .where(GroupMealPlan.date <= HouseholdPreferencesModel.mealplan_closed_until, *criteria)
        .limit(1)
    )
    if session.scalars(stmt).first() is not None:
        raise MealPlanDayClosed


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    """
    Suggestions are not part of the plan, so everything that reads or rearranges the plan leaves them out. Only
    `get_one` and `page_all(include_suggestions=True)` return them.

    Planned entries and suggestions are numbered separately, so suggestions never leave gaps in the plan's order.
    """

    def page_all(
        self,
        pagination: PaginationQuery,
        override=None,
        search: str | None = None,
        extra_filter: ColumnElement[bool] | None = None,
        *,
        include_suggestions: bool = False,
    ) -> PaginationBase[PlanEntryOut]:
        if not include_suggestions:
            planned = GroupMealPlan.suggested.is_(False)
            extra_filter = planned if extra_filter is None else and_(extra_filter, pla
... [22527 more characters]
````
</details>

**6. Bash** 
````
cat mealie/schema/meal_plan/new_meal.py mealie/services/household_services/mealplan_shopping.py
````
<details><summary>result, 7721 chars</summary>

````
import datetime
from datetime import date, timedelta
from enum import StrEnum
from typing import Annotated
from uuid import UUID

from pydantic import UUID4, ConfigDict, Field, field_validator, model_validator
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


MAX_PLAN_RANGE_DAYS = 31
"""The most days a single operation on the meal plan can cover"""


class PlanEntryRange(MealieModel):
    """A stretch of the meal plan"""

    start_date: date
    end_date: date
    """The last day of the range (included)"""

    @model_validator(mode="after")
    def validate_range(self):
        length = self.end_date - self.start_date
        if length < timedelta(0):
            raise ValueError("`end_date` must not be before `start_date`")
        if length >= timedelta(days=MAX_PLAN_RANGE_DAYS):
            raise ValueError(f"a range can cover at most {MAX_PLAN_RANGE_DAYS} days")

        return self


class PlanEntryReorderUpdate(MealieModel):
    date: date
    end_date: datetime.date | None = None
    entry_ids: list[int]

    _validate_end_date = field_validator("end_date")(validate_end_date)


class PlanE
... [5221 more characters]
````
</details>

**7. Bash** 
````
cat mealie/db/models/_model_base.py; grep -n "" mealie/repos/repository_generic.py | sed -n 1,420p
````
<details><summary>result, 19135 chars</summary>

````
import string
from datetime import datetime

from sqlalchemy import ColumnElement, Integer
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
    def relationship_criteria(cls) -> ColumnElement[bool] | None:
        """Limits which rows a query filter or ordering sees when it reaches this model through a relationship"""
        return None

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
1:from __future__ import annotations
2:
3:import random
4:from collections.abc import Iterable
5:from datetime import UTC, datetime
6:from math import ceil
7:from typing import Any
8:
9:from fastapi import HTTPException
10:from pydantic import UUID4, BaseModel
11:from sqlalchemy import ColumnElement, Select, case, delete, func, inspect, nulls_
... [16635 more characters]
````
</details>

**8. Bash** 
````
cat mealie/repos/repository_users.py; sed -n 140,200p mealie/repos/repository_recipes.py; sed -n 130,200p mealie/services/event_bus_service/event_bus_listeners.py; grep -n "" mealie/services/query_filter/builder.py | grep -in -B8 -A20 suggest; sed -n 130,175p mealie/services/household_services/mealplan_ical_service.py
````
<details><summary>result, 15267 chars</summary>

````
import random
import shutil

from pydantic import UUID4
from sqlalchemy import select, update

from mealie.assets import users as users_assets
from mealie.core.config import get_app_settings
from mealie.core.exceptions import MealPlanDayClosed
from mealie.db.models.group import Group
from mealie.db.models.household import GroupMealPlan, Household
from mealie.db.models.household.preferences import HouseholdPreferencesModel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.schema.user.user import PrivateUser, UserRatingOut

from ..db.models.users import User
from .repository_generic import GroupRepositoryGeneric
from .repository_meals import require_no_closed_meals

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

        new_data = new_data if isinstance(new_data, dict) else new_data.model_dump()
        self._require_meals_can_move(self._query_one(match_value=match_value), new_data)
        return super().update(match_value, new_data)

    def _require_meals_can_move(self, user: User, new_data: dict) -> None:
        """
        A user's meals are part of their household's plan. Rai
... [12767 more characters]
````
</details>

**9. Bash** 
````
cat mealie/services/query_filter/builder.py; cat mealie/routes/_base/permissions.py mealie/routes/_base/mixins.py; cat mealie/db/models/_model_utils/auto_init.py | head -80
````
<details><summary>result, 2133 chars</summary>

````
<persisted-output>
Output too large (40.4KB). Full output saved to: /root/.claude/projects/-work-mealie/d22b02b0-ffcf-422b-8943-01c92fab511d/tool-results/bka0yw786.txt

Preview (start and end):
from __future__ import annotations

import re
from collections import deque
from typing import Any, cast
from uuid import UUID

import sqlalchemy as sa
from dateutil import parser as date_parser
from dateutil.parser import ParserError
from fastapi import HTTPException
from humps import decamelize
from sqlalchemy.ext.associationproxy import AssociationProxyInstance
from sqlalchemy.orm import InstrumentedAttribute, Mapper, RelationshipProperty
from sqlalchemy.sql import sqltypes

[… 38.6KB omitted …]
class AutoInitConfig(BaseModel):
    """
    Config class for `auto_init` decorator.
    """

    get_attr: str | None = None
    exclude: set = Field(default_factory=_default_exclusion)
    # auto_create: bool = False


def _get_config(relation_cls: type[SqlAlchemyBase], *, protect_primary_key: bool = True) -> AutoInitConfig:
    """
    Returns the config for the given class.

    `protect_primary_key` merges the default `{"id"}` exclusion into the model's own `exclude`.
    """
    cfg = AutoInitConfig()
    options: AutoInitOptions | None = getattr(relation_cls, "model_config", None)
    if not options:
        return cfg

    if "get_attr" in options:
        cfg.get_attr = options["get_attr"]

    if "exclude" in options:
        exclude = set(options["exclude"])
        cfg.exclude = cfg.exclude | exclude if protect_primary_key else exclude

    return cfg


def get_lookup_attr(relation_cls: type[SqlAlchemyBase]) -> str:
    """Returns the primary key attribute of the related class as a string.

    Args:
        relation_cls (DeclarativeMeta): The SQLAlchemy class to get the primary_key from

    Returns:
        Any: [description]
    """

    cfg = _get_config(relation_cls)

    try:
        get_attr = cfg.get_attr
        if get_attr is None:
            get_attr = relation_cls.__table__.primary_key.columns.keys()[0]
    except Exception:
        get_attr = "id"
    return get_attr
</persisted-output>
````
</details>

**10. Bash** 
````
cat mealie/alembic/versions/2026-12-25-18*.py tests/unit_tests/test_meal_plan_suggested_migration.py tests/integration_tests/test_route_permissions.py; sed -n 1,90p tests/integration_tests/user_household_tests/test_group_mealplan_closed.py; grep -rn "version_num\|head" tests/unit_tests/test_alembic.py mealie/db/init_db.py | head; grep -rn "latest\|revision" mealie/db/fixes mealie/services/backups_v2/*.py | head; ls tests/fixtures; grep -rn "mealplan" tests/integration_tests -il
````
<details><summary>result, 13663 chars</summary>

````
"""add mealplan closed until

Revision ID: c3a9e5f17b24
Revises: b81f4c2a6d90
Create Date: 2026-12-25 18:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "c3a9e5f17b24"
down_revision: str | None = "b81f4c2a6d90"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("household_preferences", schema=None) as batch_op:
        batch_op.add_column(sa.Column("mealplan_closed_until", sa.Date(), nullable=True))


def downgrade():
    with op.batch_alter_table("household_preferences", schema=None) as batch_op:
        batch_op.drop_column("mealplan_closed_until")
import sqlalchemy as sa
from alembic.migration import MigrationContext
from alembic.operations import Operations

from tests.utils.alembic_reader import ALEMBIC_MIGRATIONS, import_file


def _migration():
    path = next(ALEMBIC_MIGRATIONS.glob("*7d4b2e9c1f86*.py"))
    return import_file("add_meal_plan_suggested", path)


def test_suggested_migration_keeps_entries_planned_and_drops_suggestions_on_downgrade() -> None:
    migration = _migration()
    engine = sa.create_engine("sqlite://")

    try:
        with engine.connect() as connection:
            connection.execute(sa.text("CREATE TABLE group_meal_plans (id INTEGER PRIMARY KEY)"))
            connection.execute(sa.text("INSERT INTO group_meal_plans (id) VALUES (1)"))

            with Operations.context(MigrationContext.configure(connection)):
                migration.upgrade()

            connection.execute(sa.text("INSERT INTO group_meal_plans (id, suggested) VALUES (2, 1)"))
            suggested = connection.execute(sa.text("SELECT suggested FROM group_meal_plans ORDER BY id"))
            assert suggested.scalars().all() == [0, 1]

            with Operations.context(MigrationContext.configure(connection)):
                migration.downgrade()

            assert connection.execute(sa.text("SELECT id FROM group_meal_plans")).scalars().all() == [1]
    finally:
        engine.dispose()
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
from tests.utils.fixture
... [11163 more characters]
````
</details>

**11. Bash** 
````
cat mealie/routes/recipe/bulk_actions.py | sed -n 70,120p; grep -rn "mealplan\|meal_plan\|recipes.delete\|require_no_closed" mealie/routes/recipe/recipe_crud_routes.py; grep -rn "merge\|household" mealie/db/fixes/fix_migration_data.py | head; grep -rn "def delete" -A8 mealie/routes/admin/admin_management_households.py mealie/routes/admin/admin_management_groups.py; sed -n 70,120p mealie/db/models/users/users.py; sed -n 120,165p mealie/repos/repository_recipes.py; grep -n "meal\|last_made" mealie/services/scheduler/tasks/create_timeline_events.py; grep -rn "features.md" /dev/null; grep -n -i "suggest\|meal plan" docs/docs/documentation/getting-started/features.md
````
<details><summary>result, 13919 chars</summary>

````
    @router.post("/delete")
    def bulk_delete_recipes(self, delete_recipes: DeleteRecipes):
        # TODO: this route should be migrated to the standard recipe controller
        try:
            self.recipe_service.delete_many(delete_recipes.recipes)
        except PermissionDenied as e:
            self.logger.error("Permission Denied on recipe controller action")
            raise forbidden("Permission Denied") from e
        except MealPlanDayClosed as e:
            raise HTTPException(409, detail=ErrorResponse.respond(message=self.t("mealplan.day-is-closed"))) from e

    @router.post("/export", status_code=202)
    def bulk_export_recipes(self, export_recipes: ExportRecipes):
        with get_temporary_zip_path() as temp_path:
            self.service.export_recipes(temp_path, export_recipes.recipes)

    @router.get("/export/{export_id}/download")
    def get_exported_data_token(self, export_id: UUID4):
        """Returns a token to download a file"""

        export = self.service.get_export(export_id)
        if not export:
            raise HTTPException(404, "export not found")

        path = Path(export.path).resolve()
        return {"fileToken": create_file_token(path)}

    @router.get("/export", response_model=list[GroupDataExport])
    def get_exported_data(self):
        return self.service.get_exports()

    @router.delete("/export/purge", response_model=SuccessResponse)
    def purge_export_data(self):
        """Remove all exports data, including items on disk without database entry"""
        amountDelete = self.service.purge_exports()
        return SuccessResponse.respond(f"{amountDelete} exports deleted")
154:                detail=ErrorResponse.respond(message=self.t("mealplan.day-is-closed")),
10:from mealie.db.models.household.shopping_list import ShoppingList, ShoppingListMultiPurposeLabel
mealie/routes/admin/admin_management_households.py:80:    def delete_one(self, item_id: UUID4):
mealie/routes/admin/admin_management_households.py-81-        item = self.repo.get_one(item_id)
mealie/routes/admin/admin_management_households.py-82-        if item:
mealie/routes/admin/admin_management_households.py-83-            stmt = select(func.count(User.id)).filter_by(group_id=item.group_id, household_id=item_id)
mealie/routes/admin/admin_management_households.py-84-            user_count = self.session.scalar(stmt)
mealie/routes/admin/admin_management_households.py-85-            if user_count:
mealie/routes/admin/admin_management_ho
... [11419 more characters]
````
</details>

**12. Bash** 
````
sed -n 1,140p mealie/services/backups_v2/alchemy_exporter.py; grep -rn "relationship_criteria" mealie; grep -n "class EventMealplan" -A14 mealie/services/event_bus_service/event_types.py; grep -n '"notifications"' -A40 mealie/lang/messages/en-US.json | grep -i meal; grep -n '"mealplan"' -A20 mealie/lang/messages/en-US.json; grep -n "class NaiveDateTime" -B3 -A20 mealie/db/models/_model_utils/datetime.py; grep -rn "meal" mealie/repos/repository_factory.py | head; cat tests/utils/api_routes/__init__.py | grep -n mealplans; grep -n "py:generate\|dev:generate" -A8 mise.toml
````
<details><summary>result, 11825 chars</summary>

````
import datetime
import os
import uuid
from logging import Logger
from os import path
from textwrap import dedent
from typing import Any

from alembic import command
from alembic.config import Config
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
from sqlalchemy import Connection, ForeignKey, ForeignKeyConstraint, MetaData, Table, create_engine, insert, text
from sqlalchemy.engine import base
from sqlalchemy.orm import sessionmaker

from mealie.db import init_db
from mealie.db.fixes.fix_migration_data import fix_migration_data
from mealie.db.init_db import ALEMBIC_DIR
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
    here comes back fr
... [9325 more characters]
````
</details>

The design is settled: removed meals stay in their table with a `removed_at` mark, so their ids are never reused. I'm writing it now.


**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    if count == 1:
        assert s.count(old) == 1, (path, old, s.count(old))
    s = s.replace(old, new) if count == 0 else s.replace(old, new, count)
    open(path, "w").write(s)

open("mealie/alembic/versions/2026-12-25-20.00.00_e5f1a8c3d702_add_meal_plan_removed_at.py","w").write('''"""add meal plan removed at

Revision ID: e5f1a8c3d702
Revises: c3a9e5f17b24
Create Date: 2026-12-25 20:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "e5f1a8c3d702"
down_revision: str | None = "c3a9e5f17b24"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.add_column(sa.Column("removed_at", sa.DateTime(), nullable=True))


def downgrade():
    # removed meals would otherwise come back into the plan
    op.execute("DELETE FROM group_meal_plans WHERE removed_at IS NOT NULL")

    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.drop_column("removed_at")
''')

m="mealie/db/models/household/mealplan.py"
sub(m, '''    group_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("groups.id"), index=True)
    group: Mapped''', '''    removed_at: Mapped[datetime.datetime | None] = mapped_column(NaiveDateTime, nullable=True)
    """When the meal went to the household's bin. A removed meal is only visible in the bin."""

    group_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("groups.id"), index=True)
    group: Mapped''')
sub(m, "        return cls.suggested.is_(False)", "        return and_(cls.suggested.is_(False), cls.removed_at.is_(None))")
sub(m, "    UniqueConstraint,\n    orm,", "    UniqueConstraint,\n    and_,\n    orm,")
sub(m, "from .._model_utils.guid import GUID\n", "from .._model_utils.datetime import NaiveDateTime\nfrom .._model_utils.guid import GUID\n")

sub("mealie/services/backups_v2/alchemy_exporter.py", '        "tokens_valid_after",\n', '        "tokens_valid_after",\n        "removed_at",\n')

sub("mealie/db/models/recipe/recipe.py", '''    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
        "GroupMealPlan", back_populates="recipe", cascade="all, delete-orphan"
    )''', '''    # no delete cascade: the meals of a deleted recipe go to the bin
    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship("GroupMealPlan", back_populates="recipe")''')

r="mealie/repos/repository_meals.py"
sub(r, "from datetime import UTC, date, datetime\n", "from collections.abc import Iterable\nfrom datetime import UTC, date, datetime\n")
sub(r, "from sqlalchemy import ColumnElement, and_, func, or_, select, update\n", "from sqlalchemy import ColumnElement, Select, and_, func, or_, select, update\n")
sub(r, "fro
... [16414 more characters]
````
<details><summary>result, 4085 chars</summary>

````
['        "mealplan-entries-copied": "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}"']
    )
  File "/work/mealie/mealie/schema/user/user.py", line 26, in <module>
    settings = get_app_settings()
  File "/work/mealie/mealie/core/config.py", line 43, in get_app_settings
    return app_settings_constructor(env_file=ENV, production=PRODUCTION, data_dir=determine_data_dir())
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
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
789 files left unchanged
 M docs/docs/documentation/getting-started/features.md
 M mealie/db/models/household/mealplan.py
 M mealie/db/models/recipe/recipe.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
?? mealie/alembic/versions/2026-12-25-20.00.00_e5f1a8c3d702_add_meal_plan_removed_at.py
 .../docs/documentation/getting-started/features.md |   2 +
 m
... [1585 more characters]
````
</details>

**14. Bash** 
````
sed -i 's|"mealplan-entries-cleared": ".*"|"mealplan-entries-cleared": "{count} meal plan entry removed for {date} to {end_date} \| {count} meal plan entries removed for {date} to {end_date}"|' mealie/lang/messages/en-US.json && grep -n cleared mealie/lang/messages/en-US.json
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py
PRODUCTION=false uv run --frozen python dev/code-generation/main.py 2>&1 | tail -20; uv run --frozen ruff format . | tail -3; git status --short; git diff --stat
````
<details><summary>result, 4111 chars</summary>

````
149:        "mealplan-entries-cleared": "{count} meal plan entry removed for {date} to {end_date} | {count} meal plan entries removed for {date} to {end_date}"
                    DEBUG    injecting locales into nuxt   gen_ts_locales.py:176
                             config ->                                          
                             /work/mealie/frontend/nuxt.co                      
                             nfig.ts                                            
                    DEBUG    injecting locales into user   gen_ts_locales.py:190
                             registration validation ->                         
                             /work/mealie/mealie/schema/_m                      
                             ealie/validators.py                                
                    INFO     Generating unit systems...               main.py:54
[12/25/26 12:22:09] DEBUG    generating unit systems   gen_ts_unit_systems.py:97
                             ts file ->                                         
                             /work/mealie/frontend/app                          
                             /composables/recipes/unit                          
                             -systems.ts                                        
                    INFO     Generating test data paths...            main.py:54
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
                    INFO     Generating pytest routes...              main.py:54
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
789 files left unchanged
 M docs/docs/documentation/getting-started/features.md
 M mealie/db/models/household/mealplan.py
 M mealie/db/models/recipe/recipe.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/schema/op
... [1611 more characters]
````
</details>

**15. Bash** 
````
git diff mealie/schema/meal_plan/__init__.py mealie/schema/user/__init__.py; PRODUCTION=false uv run --frozen python dev/code-generation/main.py > /tmp/gen.log 2>&1; grep -niE "typescript|json2ts|not found|error|warn|skip" /tmp/gen.log | head -30; git status --short | head -30; cat dev/code-generation/gen_ts_types.py | sed -n 90,230p; which node npx json2ts
````
<details><summary>result (error), 10686 chars</summary>

````
Exit code 1
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index e78aad1..d1074cb 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -1,6 +1,8 @@
 # This file is auto-generated by gen_schema_exports.py
 from .mealplan_ical import MealPlanICalTokenOut
 from .new_meal import (
+    PlanBinOut,
+    PlanClearOut,
     PlanClosedOut,
     PlanClosedUpdate,
     PlanEntryCopyCreate,
@@ -30,6 +32,8 @@ __all__ = [
     "PlanRulesPagination",
     "PlanRulesSave",
     "PlanRulesType",
+    "PlanBinOut",
+    "PlanClearOut",
     "PlanClosedOut",
     "PlanClosedUpdate",
     "PlanEntryCopyCreate",
diff --git a/mealie/schema/user/__init__.py b/mealie/schema/user/__init__.py
index c5a4f8f..7f5a4f7 100644
--- a/mealie/schema/user/__init__.py
+++ b/mealie/schema/user/__init__.py
@@ -45,7 +45,6 @@ from .user_passwords import (
 )
 
 __all__ = [
-    "UserRegistrationCreate",
     "CredentialsRequest",
     "CredentialsRequestForm",
     "NativeOIDCTokenRequest",
@@ -53,6 +52,13 @@ __all__ = [
     "Token",
     "TokenData",
     "UnlockResults",
+    "ForgotPassword",
+    "PasswordResetToken",
+    "PasswordResetTokenSave",
+    "PrivatePasswordResetToken",
+    "ResetPassword",
+    "ValidateResetToken",
+    "UserRegistrationCreate",
     "ChangePassword",
     "CreateToken",
     "DeleteTokenResponse",
@@ -77,10 +83,4 @@ __all__ = [
     "UserRatingUpdate",
     "UserRatings",
     "UserSummary",
-    "ForgotPassword",
-    "PasswordResetToken",
-    "PasswordResetTokenSave",
-    "PrivatePasswordResetToken",
-    "ResetPassword",
-    "ValidateResetToken",
 ]
1:warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
4:           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
7:                    DEBUG    Skipping types.py as it gen_py_schema_exports.py:75
9:                    DEBUG    Skipping validators.py  gen_py_schema_exports.py:75
182:                             [ErrorResponse,                                    
192:                             [DateError,                                        
193:                             DateTimeError,                                     
194:                             DurationError,                                     
195:                             TimeError]                                         
528:warning: The `UV_NATIV
... [8186 more characters]
````
</details>

**16. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && grep -n "json-schema-to-typescript\|json2ts" frontend/package.json package.json; sed -n 540,570p /tmp/gen.log; grep -n "json2ts" dev/code-generation/gen_ts_types.py; which json2ts; ls frontend/node_modules 2>/dev/null | head -2
````
<details><summary>result, 2783 chars</summary>

````
grep: package.json: No such file or directory
                             does not exist                                     
                    ERROR    Module Error:                   gen_ts_types.py:237
                             /work/mealie/mealie/schema/reci                    
                             pe                                                 
                             Traceback (most recent call                        
                             last):                                             
                               File                                             
                             "/work/mealie/dev/code-generati                    
                             on/gen_ts_types.py", line 232,                     
                             in generate_typescript_types                       
                                 generate_typescript_defs(pa                    
                             th_as_module, str(out_path),                       
                             exclude=("MealieModel"))  #                        
                             type: ignore                                       
                                 ~~~~~~~~~~~~~~~~~~~~~~~~^^^                    
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^                    
                             ^^^^^^^^^^^^^^^^^^^^^^                             
                               File                                             
                             "/work/mealie/.venv/lib/python3                    
                             .14/site-packages/pydantic2ts/c                    
                             li/script.py", line 241, in                        
                             generate_typescript_defs                           
                                 raise Exception(                               
                                 ...<2 lines>...                                
                                 )                                              
                             Exception: json2ts must be                         
                             installed. Instructions can be                     
                             found here:                                        
                             https://www.npmjs.com/package/j                    
                             son-schema-to-typescript                           
                    ERRO
... [283 more characters]
````
</details>

**17. Bash** 
````
ls frontend/node_modules frontend/node_modules/.bin 2>/dev/null | head; grep -rn "json-schema-to-typescript\|json2ts" --include=*.toml --include=*.json --include=*.yml --include=*.yaml --include=Dockerfile . 2>/dev/null | grep -v node_modules | head; timeout 90 npm install --no-save --no-audit --no-fund --prefix /work/mealie/.tmp-j2t json-schema-to-typescript 2>&1 | tail -5
````
<details><summary>result, 397 chars</summary>

````
frontend/node_modules:
@mdi
@nuxt
@nuxtjs
@stylistic
@types
@vite-pwa
@vitejs
@vitest
@vue
./mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
./frontend/pnpm-lock.yaml:4913:  json-schema-to-typescript-lite@15.0.0:
./frontend/pnpm-lock.yaml:11257:      json-schema-to-typescript-lite: 15.0.0
./frontend/pnpm-lock.yaml:12086:  json-schema-to-typescript-lite@15.0.0:

added 15 packages in 721ms
````
</details>

**18. Bash** 
````
rm -rf .tmp-j2t && npm install --no-save --no-audit --no-fund --prefix /work/mealie/.tmp-j2t json-schema-to-typescript@16.0.0 2>&1 | tail -2 && PATH="$PWD/.tmp-j2t/node_modules/.bin:$PATH" PRODUCTION=false uv run --frozen python dev/code-generation/main.py > /tmp/gen.log 2>&1; grep -c "Module Error" /tmp/gen.log; git status --short; git diff --stat -- frontend
````
<details><summary>result, 1076 chars</summary>

````
added 15 packages in 576ms
0
 M docs/docs/documentation/getting-started/features.md
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/db/models/household/mealplan.py
 M mealie/db/models/recipe/recipe.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-20.00.00_e5f1a8c3d702_add_meal_plan_removed_at.py
 frontend/app/lib/api/types/meal-plan.ts | 40 +++++++++++++++++++--------------
 1 file changed, 23 insertions(+), 17 deletions(-)
````
</details>

The TypeScript types are now regenerated with the pinned generator. Next I'm checking that diff, then writing the tests.


**19. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && rm -rf .tmp-j2t && git diff frontend mealie/schema/meal_plan/__init__.py tests/utils; mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Codegen needs `PRODUCTION`** (minor): ran `uv run --frozen python dev/code-generation/main.py`; it failed with a settings validation error because mise is not available to set the environment. Re-ran with `PRODUCTION=false`.
- **`json2ts` not installed** (major): codegen logged "Module Error" for TypeScript types and still carried on. Installed `json-schema-to-typescript@16.0.0` (the version pinned in mise.toml) into a temporary directory in the repo, re-ran codegen, then removed the directory.
- **Codegen reorders unrelated `__init__.py` exports** (minor): 8 schema packages got their `__all__` shuffled. Restored them; kept only `meal_plan`.
- **Guess: recipe and user deletion** (major): "whichever way it was removed" includes meals removed because their recipe or user is deleted. See the summary for how they are kept.
EOF
````
<details><summary>result, 4067 chars</summary>

````
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 55b2e1b..29f70b2 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -5,8 +5,8 @@
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
 */
 
-export type PlanEntryCopyMode = "append" | "replace" | "skip";
 export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
+export type PlanEntryCopyMode = "append" | "replace" | "skip";
 export type PlanRulesDay = "monday" | "tuesday" | "wednesday" | "thursday" | "friday" | "saturday" | "sunday" | "unset";
 export type PlanRulesType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert" | "unset";
 export type LogicalOperator = "AND" | "OR";
@@ -17,22 +17,8 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
-export interface PlanClosedOut {
-  closedUntil: string | null;
-}
-export interface PlanClosedUpdate {
-  closedUntil: string | null;
-}
-export interface PlanEntryCopyCreate {
-  startDate: string;
-  endDate: string;
-  targetStartDate: string;
-  mode?: PlanEntryCopyMode;
-}
-export interface PlanEntryCopyOut {
-  created: PlanEntryOut[];
-  skippedDays: string[];
-  mealCount: number;
+export interface PlanBinOut {
+  items: PlanEntryOut[];
 }
 export interface PlanEntryOut {
   date: string;
@@ -102,6 +88,26 @@ export interface ToolOut {
   recipeCount: number;
   householdsWithTool: string[];
 }
+export interface PlanClearOut {
+  mealCount: number;
+}
+export interface PlanClosedOut {
+  closedUntil: string | null;
+}
+export interface PlanClosedUpdate {
+  closedUntil: string | null;
+}
+export interface PlanEntryCopyCreate {
+  startDate: string;
+  endDate: string;
+  targetStartDate: string;
+  mode?: PlanEntryCopyMode;
+}
+export interface PlanEntryCopyOut {
+  created: PlanEntryOut[];
+  skippedDays: string[];
+  mealCount: number;
+}
 export interface PlanEntryCreate {
   date: string;
   endDate?: string | null;
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index e78aad1..d1074cb 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -1,6 +1,8 @@
 # This file is auto-generated by gen_schema_exports.py
 from .mealplan_ical import MealPlanICalTokenOut
 from .new_meal import (
+    PlanBinOut,
+    PlanClearOut,
     
... [1567 more characters]
````
</details>

**20. Bash** 
````
cat > tests/integration_tests/user_household_tests/test_group_mealplan_bin.py <<'EOF'
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from tests.integration_tests.user_household_tests.test_group_mealplan_closed import (
    close,
    create_entry,
    create_member,
    create_recipe,
    plan,
)
from tests.utils import api_routes
from tests.utils.fixture_schemas import TestUser

DAY = date(2300, 6, 10)
NEXT_DAY = DAY + timedelta(days=1)


@pytest.fixture()
def user(unique_user_fn_scoped: TestUser) -> TestUser:
    return unique_user_fn_scoped


def get_bin(api_client: TestClient, user: TestUser) -> list[dict]:
    response = api_client.get(api_routes.households_mealplans_bin, headers=user.token)
    assert response.status_code == 200, response.text
    return response.json()["items"]


def remove(api_client: TestClient, user: TestUser, entry: dict):
    response = api_client.delete(api_routes.households_mealplans_item_id(entry["id"]), headers=user.token)
    assert response.status_code == 200, response.text


def restore(api_client: TestClient, user: TestUser, entry_id: int):
    return api_client.post(api_routes.households_mealplans_bin_item_id_restore(entry_id), headers=user.token)


def clear(api_client: TestClient, user: TestUser, first: date, last: date):
    payload = {"startDate": first.isoformat(), "endDate": last.isoformat()}
    return api_client.post(api_routes.households_mealplans_clear, json=payload, headers=user.token)


def ids(entries: list[dict]) -> list[int]:
    return [entry["id"] for entry in entries]


def test_removed_entry_goes_to_the_bin_and_comes_back_unchanged(api_client: TestClient, user: TestUser):
    recipe = create_recipe(user)
    entry = create_entry(api_client, user, DAY, recipeId=str(recipe.id), recipeScale=2.5, text="note")
    remove(api_client, user, entry)

    assert get_bin(api_client, user) == [entry]
    assert plan(api_client, user) == []

    response = restore(api_client, user, entry["id"])
    assert response.status_code == 200, response.text
    assert response.json() == entry
    assert get_bin(api_client, user) == []
    assert ids(plan(api_client, user)) == [entry["id"]]


def test_removed_entry_does_not_exist_outside_of_the_bin(api_client: TestClient, user: TestUser):
    today = date.today()
    recipe = create_recipe(user)
    entry = create_entry(api_client, user, today, recipeId=str(recipe.id))
    remove(api_client, user, entry)
    url = api_routes.households_mealplans_item_id(entry["id"])

    assert api_client.get(url, headers=user.token).status_code == 404
    assert api_client.put(url, json=entry, headers=user.token).status_code == 404
    assert api_client.delete(url, headers=user.token).status_code == 404
    assert api_client.get(api_routes.households_mealplans_today, headers=user.token).json() == []
    params = {"start_date": today.isoformat(), "end_date": today.isoformat()}
    summary = api_client.get(api_routes.households_mealpl
... [8928 more characters]
````
<details><summary>result, 4838 chars</summary>

````
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T12:24:05: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T12:24:05: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T12:24:05: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T12:24:05: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, 
... [2338 more characters]
````
</details>

**21. Bash** 
````
PRODUCTION=false uv run --frozen pytest -q -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_meal_plan_removed_migration.py > /tmp/t.log 2>&1; grep -E "passed|failed|^FAILED|^E " /tmp/t.log | head -40
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**22. Bash** 
````
tail -30 /tmp/t.log
````
<details><summary>result, 3642 chars</summary>

````
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T12:24:40: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T12:24:40: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T12:24:40: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-25T12:24:40: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-25T12:24:40: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-25T12:
... [1142 more characters]
````
</details>

**23. Bash** 
````
PRODUCTION=false timeout 580 uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_meal_plan_removed_migration.py > /tmp/t.log 2>&1; echo exit $?; grep -nE "passed|FAIL|Error|collected|workers|Captured|=====" /tmp/t.log | head -30; wc -l /tmp/t.log
````
<details><summary>result, 44 chars</summary>

````
exit 0
7:143 passed in 26.00s
103 /tmp/t.log
````
</details>

The meal plan tests pass (143). Next: lint, mypy and the wider test suite.


**24. Bash** 
````
uv run --frozen ruff check . 2>&1 | tail -3; uv run --frozen ruff format --check . 2>&1 | tail -2; PRODUCTION=false uv run --frozen mypy mealie 2>&1 | tail -5; PRODUCTION=false timeout 590 uv run --frozen pytest -n 3 -p no:logging tests > /tmp/all.log 2>&1; echo exit $?; grep -nE "^FAILED|^ERROR |[0-9]+ passed" /tmp/all.log | head -30
````
<details><summary>result, 4432 chars</summary>

````
tests/integration_tests/user_household_tests/test_group_mealplan_bin.py:65:13: DTZ011 `datetime.date.today()` used
Found 2 errors.
[*] 1 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
791 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
exit 1
17327:ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
17328:ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
17329:FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
17330:FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
17331:FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
17332:FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
17333:FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
17334:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
17335:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
17336:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopped]
17337:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
17338:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1 tablespoon and 2 teaspoons]
17339:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
17340:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tablespoon vegetable oil (30 ml)]
17341:FAILED tests/unit_tests/servi
... [1932 more characters]
````
</details>

**25. Bash** 
````
PRODUCTION=false uv run --frozen ruff check . 2>&1 | grep -B3 -A8 "^[A-Z]*[0-9]* " | head -30; grep -nE "^E " /tmp/all.log | grep -v nlp | head -30; git stash -u -q && PRODUCTION=false timeout 590 uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py tests/unit_tests/core/security/providers/test_openid_provider.py tests/unit_tests/test_oidc_native_client.py > /tmp/base.log 2>&1; git stash pop -q; grep -E "^FAILED|^ERROR |[0-9]+ passed" /tmp/base.log | cut -c1-150; git status --short
````
<details><summary>result, 5457 chars</summary>

````
67:E       fixture 'caplog' not found
76:E       fixture 'caplog' not found
98:E       assert 404 == 200
99:E        +  where 404 = <Response [404 Not Found]>.status_code
118:E       assert 404 == 200
119:E        +  where 404 = <Response [404 Not Found]>.status_code
139:E       assert 404 == 200
140:E        +  where 404 = <Response [404 Not Found]>.status_code
157:E       assert 404 == 200
158:E        +  where 404 = <Response [404 Not Found]>.status_code
174:E       assert 404 == 200
175:E        +  where 404 = <Response [404 Not Found]>.status_code
559:E       LookupError: 
560:E       **********************************************************************
561:E         Resource 'averaged_perceptron_tagger_eng' not found.
562:E         Please use the NLTK Downloader to obtain the resource:
563:E       
564:E         >>> import nltk
565:E         >>> nltk.download('averaged_perceptron_tagger_eng')
566:E       
567:E         For more information see: https://www.nltk.org/data.html
568:E       
569:E         Attempted to load 'taggers/averaged_perceptron_tagger_eng/averaged_perceptron_tagger_eng.classes.json'
570:E       
571:E         Searched in:
572:E           - '/root/nltk_data'
573:E           - '/work/mealie/.venv/nltk_data'
574:E           - '/work/mealie/.venv/share/nltk_data'
575:E           - '/work/mealie/.venv/lib/nltk_data'
576:E           - '/usr/share/nltk_data'
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoo
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup c
FA
... [2957 more characters]
````
</details>

The same 25 failures and 2 errors happen without my change. Now I'll fix the lint findings.


**26. Bash** 
````
uv run --frozen ruff check . --output-format=concise 2>&1 | tail -5
````
<details><summary>result, 383 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_meals.py:1:1: I001 [*] Import block is un-sorted or un-formatted
tests/integration_tests/user_household_tests/test_group_mealplan_bin.py:65:13: DTZ011 `datetime.date.today()` used
Found 2 errors.
[*] 1 fixable with `--fix`.
````
</details>

**27. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_mealplan_bin.py; sed -i 's/^from datetime import date, timedelta/from datetime import date, datetime, timedelta/; s/today = date.today()/today = datetime.now().astimezone().date()/' $f && uv run --frozen ruff check --fix . 2>&1 | tail -2; uv run --frozen ruff format . | tail -2; git diff mealie/repos/repository_meals.py | head -30; PRODUCTION=false uv run --frozen mypy mealie 2>&1 | tail -1; PRODUCTION=false timeout 590 uv run --frozen pytest -n 3 -p no:logging tests > /tmp/all.log 2>&1; grep -E "[0-9]+ passed" /tmp/all.log; grep -E "^FAILED|^ERROR " /tmp/all.log | grep -vcE "nlp_parser|test_recipe_crud|test_openid|test_oidc_native"
cat >> /work/handoff/worklog.md <<'EOF'
- **25 tests fail and 2 error without this change** (minor): full suite run. `test_nlp_parser` lacks an NLTK resource, 5 `test_recipe_crud` tests get 404, 2 tests lack the `caplog` fixture because I ran with `-p no:logging` to cut the log noise. The same files gave the same counts with my change stashed, so I left them.
EOF
````
<details><summary>result, 1709 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 1 error (1 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
791 files left unchanged
diff --git a/mealie/repos/repository_meals.py b/mealie/repos/repository_meals.py
index 206600e..20e9c5f 100644
--- a/mealie/repos/repository_meals.py
+++ b/mealie/repos/repository_meals.py
@@ -1,9 +1,11 @@
+from collections.abc import Iterable
 from datetime import UTC, date, datetime
 from typing import Any
 
 from pydantic import UUID4, BaseModel
-from sqlalchemy import ColumnElement, and_, func, or_, select, update
+from sqlalchemy import ColumnElement, Select, and_, func, or_, select, update
 from sqlalchemy.orm import Session
+from sqlalchemy.orm.attributes import flag_modified
 
 from mealie.core.exceptions import (
     MealPlanDayClosed,
@@ -15,6 +17,7 @@ from mealie.db.models.household import GroupMealPlan
 from mealie.db.models.household.preferences import HouseholdPreferencesModel
 from mealie.db.models.recipe.recipe import RecipeModel
 from mealie.db.models.users.users import User
+from mealie.schema._mealie import MealieModel
 from mealie.schema.meal_plan.new_meal import (
     PlanEntryCopyCreate,
     PlanEntryCopyMode,
@@ -28,6 +31,19 @@ from mealie.schema.response.pagination import PaginationBase, PaginationQuery
 
 from .repository_generic import HouseholdRepositoryGeneric
 
+NOT_REMOVED = GroupMealPlan.removed_at.is_(None)
Success: no issues found in 495 source files
25 failed, 4033 passed, 19 skipped, 2 errors in 132.74s (0:02:12)
0
````
</details>

**28. Bash** 
````
PRODUCTION=false uv run --frozen pytest -q tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential 2>&1 | grep -E "[0-9]+ (passed|failed)"; git add -A && git status --short && git commit -q -F - <<'EOF'
feat: add a meal plan bin and clear days

A removed meal now goes to the bin of the household. Add
`GET /api/households/mealplans/bin` and
`POST /api/households/mealplans/bin/{id}/restore`.

Add `POST /api/households/mealplans/clear`. It moves all entries from
`startDate` to `endDate` to the bin, suggestions included.

All removals use the bin. This includes a copy with `replace`, the deletion of
a recipe, and the deletion of a user:

- A meal of a deleted recipe loses the recipe link. If it has no title, it gets
  the recipe name as the title.
- Another member of the household gets the meals of a deleted user. If there is
  no other member, the meals go with the user.

Users without the permission to manage the household can clear and restore only
their own entries. Closed days apply to clear and restore. The downgrade of the
migration deletes the entries in the bin.
EOF
git log --stat -1 | tail -20; git status --short
````
<details><summary>result, 1892 chars</summary>

````
M  docs/docs/documentation/getting-started/features.md
M  frontend/app/lib/api/types/meal-plan.ts
A  mealie/alembic/versions/2026-12-25-20.00.00_e5f1a8c3d702_add_meal_plan_removed_at.py
M  mealie/db/models/household/mealplan.py
M  mealie/db/models/recipe/recipe.py
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_meals.py
M  mealie/repos/repository_recipes.py
M  mealie/repos/repository_users.py
M  mealie/routes/households/controller_mealplan.py
M  mealie/schema/meal_plan/__init__.py
M  mealie/schema/meal_plan/new_meal.py
M  mealie/services/backups_v2/alchemy_exporter.py
A  tests/integration_tests/user_household_tests/test_group_mealplan_bin.py
A  tests/unit_tests/test_meal_plan_removed_migration.py
M  tests/utils/api_routes/__init__.py

 .../docs/documentation/getting-started/features.md |   2 +
 frontend/app/lib/api/types/meal-plan.ts            |  40 ++--
 ....00.00_e5f1a8c3d702_add_meal_plan_removed_at.py |  29 +++
 mealie/db/models/household/mealplan.py             |   7 +-
 mealie/db/models/recipe/recipe.py                  |   5 +-
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_meals.py                   | 174 ++++++++++++---
 mealie/repos/repository_recipes.py                 |  15 +-
 mealie/repos/repository_users.py                   |  40 +++-
 mealie/routes/households/controller_mealplan.py    |  62 ++++++
 mealie/schema/meal_plan/__init__.py                |   4 +
 mealie/schema/meal_plan/new_meal.py                |   9 +
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../test_group_mealplan_bin.py                     | 238 +++++++++++++++++++++
 .../unit_tests/test_meal_plan_removed_migration.py |  34 +++
 tests/utils/api_routes/__init__.py                 |   9 +
 16 files changed, 615 insertions(+), 57 deletions(-)
````
</details>

**29. Bash** 
````
PRODUCTION=false uv run --frozen pytest tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential > /tmp/c.log 2>&1; echo $?; grep -nE "passed|failed|rror" /tmp/c.log | head
````
<details><summary>result, 21 chars</summary>

````
0
3:2 passed in 0.52s
````
</details>

The bin and day clearing are built and committed as one commit.

**What you get** (all under `/api/households/mealplans`)
- `GET /bin` returns every removed meal in `items`, the last removed first.
- `POST /bin/{id}/restore` puts a meal back with the same id and details, in its old position. An id that isn't in your household's bin gives 404.
- `POST /clear` moves everything from `startDate` to `endDate` to the bin, suggestions and week entries included. It returns 200 with `mealCount`.

**Decisions I made for you**
- **Every kind of removal fills the bin:** single delete, clearing, a copy that replaces days, deleting a recipe and deleting a user.
- **Deleted recipe:** its meals stay restorable but lose the recipe link. A meal with no title takes the recipe's name.
- **Deleted user:** their meals pass to another member of the household, so restored meals show that member. If nobody else is in the household, the meals are deleted with the user.
- **Permissions:** everyone in the household can see the bin. Without the manage-household permission, you can restore and clear only your own meals. If a range holds someone else's meal, the whole clear is refused (403).
- **Closed days:** clearing or restoring a meal on a closed day gives 409 and changes nothing. Meals already in the bin don't block deleting a recipe or user.
- **Range limit:** one clear covers at most 31 days, like the other range actions.
- **Notifications:** a clear sends one "removed" notification, and a restore sends a "created" one. Suggestions send none.
- **Moving a user:** if a user moves to another household, their binned meals move with them, as their planned meals do.

**Checks**
- **Meal plan tests:** they passed, including the new ones for the bin and the migration.
- **Full test suite:** 4033 passed, 19 skipped, 25 failed, 2 errors.
  - The same test files give the same 25 failures and 2 errors without my change. They include a missing language data file and recipe tests getting 404.
  - The 2 errors come from a logging option I passed; those 2 tests pass without it.
- **Lint, format and type checks:** `ruff` and `mypy` are clean.
- **Not run:** nothing was tested on PostgreSQL, and no frontend checks ran because its dependencies aren't installed.

The TypeScript types are regenerated, which also reordered some existing entries in `meal-plan.ts`. Downgrading the database migration permanently deletes whatever is in the bin. The work log is in `/work/handoff/worklog.md`.
