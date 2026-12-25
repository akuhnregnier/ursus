# 1 / s3


**1. Bash** 
````
cd /work/mealie; git log --oneline|head -5; git status; ls /work/handoff; cat CONTRIBUTING.md; ls mealie/routes/households mealie/schema/meal_plan mealie/services mealie/services/household_services; grep -rniE "mealplan|meal_plan|mealplans|GroupMealPlan" mealie --include=*.py -l
````
<details><summary>result, 8935 chars</summary>

````
02d57e2 feat: put the meal plan on a shopping list
85c8957 feat: add suggested meals to the meal plan
054847e Initial commit
On branch main
nothing to commit, working tree clean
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

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or partic
... [6435 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; git show --stat HEAD HEAD~1; cat mealie/routes/households/controller_mealplan.py mealie/routes/households/__init__.py mealie/schema/meal_plan/new_meal.py mealie/db/models/household/mealplan.py mealie/repos/repository_meals.py mealie/services/household_services/mealplan_shopping.py mealie/core/exceptions.py
````
<details><summary>result, 2179 chars</summary>

````
<persisted-output>
Output too large (50.6KB). Full output saved to: /root/.claude/projects/-work-mealie/b4174a0c-29be-451c-b26e-4c3832a26f17/tool-results/b6rzrtzcz.txt

Preview (start and end):
commit 02d57e2061d16e48968945f9c399bae7be04a3ef
Author: Dev <dev@localhost>
Date:   Fri Dec 25 12:10:54 2026 +0000

    feat: put the meal plan on a shopping list
    
    Add `POST /api/households/mealplans/shopping`. It adds the ingredients of
    the planned recipes for a range of days to a shopping list. It marks these
    entries as `bought`, and later calls do not include them.
    
    A range can have 31 days at most. Reorder accepts 31 different dates at most.
    
[… 48.7KB omitted …]
    """
    This exception is raised when meal plan entries change during a reorder operation.
    """

    pass


class MealPlanEntryNotOwned(Exception):
    """
    This exception is raised when a user who may only change their own meal plan entries would change someone else's.
    """

    pass


class MealPlanSuggestionNotPlanned(Exception):
    """
    This exception is raised when a meal plan operation that only handles planned meals is given a suggestion.
    """

    pass


class OpenAIServiceError(Exception):
    """
    This exception is raised when there is an error communicating with OpenAI services.
    """

    pass


class RateLimitError(Exception):
    """
    This exception is raised when an external API returns a rate limit (429) error.
    """

    pass


class VideoDownloadError(Exception):
    """
    This exception is raised when there is an error downloading or processing a video.
    """

    pass


def mealie_registered_exceptions(t: Translator) -> dict:
    """
    This function returns a dictionary of all the globally registered exceptions in the Mealie application.
    """

    return {
        PermissionDenied: t.t("exceptions.permission-denied"),
        NoEntryFound: t.t("exceptions.no-entry-found"),
        IntegrityError: t.t("exceptions.integrity-error"),
        RecursiveRecipe: t.t("exceptions.recursive-recipe-link"),
    }


class UserLockedOut(Exception): ...


class MissingClaimException(Exception): ...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie; cat mealie/db/models/household/preferences.py mealie/db/models/household/household.py mealie/schema/household/household_preferences.py mealie/routes/households/controller_household_self_service.py mealie/routes/_base/mixins.py mealie/routes/_base/base_controllers.py mealie/routes/_base/checks.py; cat mealie/alembic/versions/2026-12-25-12*.py
````
<details><summary>result, 23142 chars</summary>

````
from typing import TYPE_CHECKING

import sqlalchemy as sa
import sqlalchemy.orm as orm
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from .household import Household


class HouseholdPreferencesModel(SqlAlchemyBase, BaseMixins):
    __tablename__ = "household_preferences"
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)

    household_id: FilterableColumn[GUID | None] = mapped_column(
        GUID, sa.ForeignKey("households.id"), nullable=False, index=True
    )
    household: Mapped[Household | None] = orm.relationship("Household", back_populates="preferences")
    group_id: AssociationProxy[GUID] = association_proxy("household", "group_id")

    private_household: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=True)
    show_announcements: FilterableColumn[bool] = mapped_column(sa.Boolean, default=True)

    lock_recipe_edits_from_other_households: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=True)
    first_day_of_week: FilterableColumn[int | None] = mapped_column(sa.Integer, default=0)

    # Secret token for the public meal plan iCal feed; not filterable so it can't be probed via query filters
    mealplan_ical_token: Mapped[str | None] = mapped_column(sa.String, unique=True, index=True, nullable=True)

    # Recipe Defaults
    recipe_public: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=True)
    recipe_show_nutrition: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
    recipe_show_assets: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
    recipe_landscape_view: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
    recipe_disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)

    # Deprecated
    recipe_disable_amount: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=True)

    @auto_init()
    def __init__(self, **_) -> None:
        pass
from typing import TYPE_CHECKING

import sqlalchemy as sa
import sqlalchemy.orm as orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.
... [20642 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; grep -rnE "\.meals\.|group_meal_plan|GroupMealPlan\b|meals\.(create|update|delete|patch)|delete_many|meal_entries|mealplan" mealie --include=*.py | grep -vE "alembic|^mealie/schema/meal_plan/__init__|routes/households/controller_mealplan.py"
````
<details><summary>result, 17246 chars</summary>

````
mealie/routes/recipe/bulk_actions.py:74:            self.recipe_service.delete_many(delete_recipes.recipes)
mealie/routes/households/controller_shopping_lists.py:148:    def delete_many(self, ids: list[UUID4] = Query(None)):
mealie/routes/households/controller_shopping_lists.py:155:        return self.delete_many([item_id])
mealie/routes/households/controller_mealplan_ical.py:13:from mealie.schema.meal_plan.mealplan_ical import MealPlanICalTokenOut
mealie/routes/households/controller_mealplan_ical.py:14:from mealie.services.household_services.mealplan_ical_service import MealPlanICalQuery, MealPlanICalService
mealie/routes/households/controller_mealplan_ical.py:16:router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])
mealie/routes/households/controller_mealplan_ical.py:18:public_router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])
mealie/routes/households/controller_mealplan_ical.py:32:        self.repos.household_preferences.update(self.household_id, {"mealplan_ical_token": token})
mealie/routes/households/controller_mealplan_ical.py:52:def get_mealplan_ical_feed(
mealie/routes/households/controller_mealplan_ical.py:71:        headers={"Content-Disposition": 'inline; filename="mealplan.ics"', "Cache-Control": "no-cache"},
mealie/routes/households/__init__.py:9:    controller_mealplan,
mealie/routes/households/__init__.py:10:    controller_mealplan_ical,
mealie/routes/households/__init__.py:11:    controller_mealplan_rules,
mealie/routes/households/__init__.py:27:# mealplan_rules and mealplan_ical must be added before mealplan due to the way the routes are defined
mealie/routes/households/__init__.py:28:router.include_router(controller_mealplan_rules.router)
mealie/routes/households/__init__.py:29:router.include_router(controller_mealplan_ical.router)
mealie/routes/households/__init__.py:30:router.include_router(controller_mealplan_ical.public_router)
mealie/routes/households/__init__.py:31:router.include_router(controller_mealplan.router)
mealie/routes/households/controller_mealplan_rules.py:14:router = UserAPIRouter(prefix="/households/mealplans/rules", tags=["Households: Meal Plan Rules"])
mealie/routes/households/controller_mealplan_rules.py:21:        return self.repos.group_meal_plan_rules
mealie/routes/spa/manifest.py:118:                "url": "/household/mealplan/planner/view",
mealie/schema/household/webhook.py:14:    mealplan = "mealplan"
mealie/schema/household/webhook.py:22
... [14746 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 16489 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import (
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
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
    PlanShoppingCreate,
    PlanShoppingOut,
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
class GroupMealplanController(BaseCrudController):
    @cached_property
    def repo(self) -> RepositoryMeals:
        re
... [13989 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_meals.py
````
<details><summary>result, 16430 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, and_, or_, select, update

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanEntryNotOwned, MealPlanSuggestionNotPlanned
from mealie.db.models.household import GroupMealPlan
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
)
from mealie.schema.response.pagination import PaginationBase, PaginationQuery

from .repository_generic import HouseholdRepositoryGeneric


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
            extra_filter = planned if extra_filter is None else and_(extra_filter, planned)

        return super().page_all(pagination, override=override, search=search, extra_filter=extra_filter)

    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
        current_entry = self._query_one(match_value=match_value)
        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
        new_data["user_id"] = current_entry.user_id
        new_data["id"] = current_entry.id
        # only `accept` turns a suggestion into a planned meal
        new_data["suggested"] = current_entry.suggested
        # only shopping for the plan sets `bought`
        new_data["bought"] = current_entry.bought

        new_date = new_data.get("date", current_entry.date)
        new_end_date = new_data.get("end_date", current_entry.end_date)
        # end_date = None => meal is scheduled on a specific week
... [13930 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie; cat mealie/schema/meal_plan/new_meal.py mealie/services/household_services/mealplan_shopping.py mealie/db/models/household/mealplan.py; cat mealie/routes/_base/permissions.py; sed -n 1,80p mealie/core/exceptions.py
````
<details><summary>result, 16036 chars</summary>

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
... [13536 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; ls tests/integration_tests/user_household_tests/ tests/unit_tests/repository_tests | grep -i -E "meal|household"; grep -rn "mealplans\b\|def mealplan" tests/utils/api_routes/__init__.py | head -20; ls dev/code-generation; sed -n 1,80p tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py 2>/dev/null
````
<details><summary>result, 4891 chars</summary>

````
tests/integration_tests/user_household_tests/:
test_group_mealplan.py
test_group_mealplan_copy.py
test_group_mealplan_ical.py
test_group_mealplan_rules.py
test_group_mealplan_shopping.py
test_group_mealplan_suggestions.py
test_household_perferences.py
test_household_permissions.py
test_household_self_service.py
108:households_mealplans = "/api/households/mealplans"
109:"""`/api/households/mealplans`"""
110:households_mealplans_copy = "/api/households/mealplans/copy"
111:"""`/api/households/mealplans/copy`"""
112:households_mealplans_ical = "/api/households/mealplans/ical"
113:"""`/api/households/mealplans/ical`"""
114:households_mealplans_random = "/api/households/mealplans/random"
115:"""`/api/households/mealplans/random`"""
116:households_mealplans_reorder = "/api/households/mealplans/reorder"
117:"""`/api/households/mealplans/reorder`"""
118:households_mealplans_rules = "/api/households/mealplans/rules"
119:"""`/api/households/mealplans/rules`"""
120:households_mealplans_shopping = "/api/households/mealplans/shopping"
121:"""`/api/households/mealplans/shopping`"""
122:households_mealplans_today = "/api/households/mealplans/today"
123:"""`/api/households/mealplans/today`"""
435:    """`/api/households/mealplans/ical/{token}`"""
436:    return f"{prefix}/households/mealplans/ical/{token}"
440:    """`/api/households/mealplans/{item_id}`"""
441:    return f"{prefix}/households/mealplans/{item_id}"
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
from datetime import date, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import RecipeIngredient
from mealie.services.household_services.shopping_lists import ShoppingListService
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own year


def day(start: date, offset: int) -> date:
    return start + timedelta(days=offset)


def create_recipe(user: TestUser, quantity: float = 1) -> tuple[str, str]:
    """Returns the recipe's id and the note of its only ingredient"""
    note = random_string()
    recipe = user.repos.recipes.create(
        RecipeDraft(
            user_id=user.user_id,
        
... [2391 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; sed -n 1,140p mealie/services/backups_v2/alchemy_exporter.py; cat mealie/db/models/_model_utils/auto_init.py | sed -n 90,220p; grep -n "def update\b" -A35 mealie/repos/repository_generic.py; grep -n "def delete\b" -A30 mealie/repos/repository_generic.py
````
<details><summary>result, 13520 chars</summary>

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
... [11020 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_mealplan_ical.py; grep -rn "meal_entries\|delete_one\|def delete" mealie/services/recipe/recipe_service.py mealie/repos/repository_recipes.py mealie/repos/repository_users.py mealie/routes/admin mealie/routes/users mealie/repos/repository_household.py; grep -rn "merge\|def delete" mealie/routes/recipe/*.py mealie/routes/groups/*.py | head -30; grep -rn "GroupMealPlan\|group_meal_plans\|recipes\.id" mealie/services mealie/repos mealie/db/fixes | grep -v alembic
````
<details><summary>result, 13100 chars</summary>

````
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response
from sqlalchemy.orm import Session

from mealie.core.security import url_safe_token
from mealie.db.db_setup import generate_session
from mealie.lang import get_locale_provider
from mealie.lang.providers import Translator
from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.permissions import Perm, not_found, require
from mealie.schema.meal_plan.mealplan_ical import MealPlanICalTokenOut
from mealie.services.household_services.mealplan_ical_service import MealPlanICalQuery, MealPlanICalService

router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])
# the feed is public, so it can't share the controller's router
public_router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])


@controller(router)
class MealplanICalController(BaseUserController):
    def _get_token(self) -> MealPlanICalTokenOut:
        prefs = self.repos.household_preferences.get_one(
            self.household_id, key="household_id", override_schema=MealPlanICalTokenOut
        )
        if not prefs:
            raise not_found("Household not found")
        return prefs

    def _set_token(self, token: str | None) -> MealPlanICalTokenOut:
        self.repos.household_preferences.update(self.household_id, {"mealplan_ical_token": token})
        return self._get_token()

    @router.get("", response_model=MealPlanICalTokenOut)
    def get_ical_token(self):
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
    translator: Translator = Depends(get_locale_prov
... [10600 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; sed -n 85,135p mealie/db/models/users/users.py; sed -n 135,200p mealie/db/models/users/users.py; cat mealie/repos/repository_users.py; sed -n 175,215p mealie/repos/repository_recipes.py; sed -n 820,875p mealie/services/recipe/recipe_service.py; cat mealie/routes/admin/admin_management_users.py mealie/routes/admin/admin_management_households.py mealie/routes/admin/admin_management_groups.py; grep -n "" mealie/routes/users/crud.py | sed -n 30,140p
````
<details><summary>result, 25452 chars</summary>

````
    can_manage_household: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_manage: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_invite: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_organize: Mapped[bool | None] = mapped_column(Boolean, default=False)

    sp_args = {
        "back_populates": "user",
        "cascade": "all, delete, delete-orphan",
        "single_parent": True,
    }

    tokens: Mapped[list[LongLiveToken]] = orm.relationship(LongLiveToken, **sp_args)
    comments: Mapped[list[RecipeComment]] = orm.relationship("RecipeComment", **sp_args)
    recipe_timeline_events: Mapped[list[RecipeTimelineEvent]] = orm.relationship("RecipeTimelineEvent", **sp_args)
    password_reset_tokens: Mapped[list[PasswordResetModel]] = orm.relationship("PasswordResetModel", **sp_args)

    owned_recipes_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"))
    owned_recipes: Mapped[RecipeModel | None] = orm.relationship(
        "RecipeModel", single_parent=True, foreign_keys=[owned_recipes_id]
    )
    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship("GroupMealPlan", order_by="GroupMealPlan.date", **sp_args)
    shopping_lists: Mapped[list[ShoppingList]] = orm.relationship("ShoppingList", **sp_args)
    rated_recipes: Mapped[list[RecipeModel]] = orm.relationship(
        "RecipeModel",
        secondary=UserToRecipe.__tablename__,
        back_populates="rated_by",
        overlaps="recipe,favorited_by,favorited_recipes",
    )
    favorite_recipes: Mapped[list[RecipeModel]] = orm.relationship(
        "RecipeModel",
        secondary=UserToRecipe.__tablename__,
        primaryjoin="and_(User.id==UserToRecipe.user_id, UserToRecipe.is_favorite==True)",
        viewonly=True,
        overlaps="recipe,rated_by,rated_recipes",
    )
    model_config = AutoInitOptions(
        exclude={
            "password",
            "admin",
            "can_manage_household",
            "can_manage",
            "can_invite",
            "can_organize",
            "group",
            "household",
        }
    )

    @hybrid_property
    def group_slug(self) -> str:
        return self.group.slug
        return self.group.slug

    @hybrid_property
    def household_slug(self) -> str:
        return self.household.slug

    @auto_init()
    def __init__(
        self, session: Session, full_name, password, group: str | None = None, household: str | None = None, **kwargs
    ) -> No
... [22952 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; sed -n 830,870p mealie/routes/recipe/recipe_crud_routes.py; sed -n 55,100p mealie/routes/recipe/bulk_actions.py; sed -n 60,110p mealie/db/models/recipe/recipe.py; grep -rn "delete_one\|delete_many\|\.delete(\|users\.update\|users\.patch\|household_id = " mealie --include=*.py | grep -iE "recipe|user" | grep -v "alembic"
````
<details><summary>result, 11828 chars</summary>

````
                message=self.t(
                    "notifications.generic-updated-with-url",
                    name=recipe.name,
                    url=urls.recipe_url(self.group.slug, recipe.slug, self.settings.BASE_URL),
                ),
            )

        return recipe

    @router.delete("/{slug}", response_model=RecipeOut)
    def delete_one(self, slug: str):
        """Deletes a recipe by slug"""
        try:
            recipe = self.service.delete_one(slug)
        except Exception as e:
            self.handle_exceptions(e)

        if recipe:
            self.publish_event(
                event_type=EventTypes.recipe_deleted,
                document_data=EventRecipeData(operation=EventOperation.delete, recipe_slug=recipe.slug),
                group_id=recipe.group_id,
                household_id=recipe.household_id,
                message=self.t("notifications.generic-deleted", name=recipe.name),
            )

        return recipe

    # ==================================================================================================================
    # Image and Assets

    @router.post("/{slug}/image", response_model=UpdateImageResponse, tags=["Recipe: Images and Assets"])
    async def scrape_image_url(self, slug: str, url: ScrapeRecipe):
        recipe = self.mixins.get_one(slug)
        self._require_can_update(recipe.slug)
        data_service = RecipeDataService(recipe.id)

        try:
            image_path = await data_service.scrape_image(url.url)
        except NotAnImageError as e:
            raise HTTPException(
        with _missing_recipes_as_404():
            self.service.assign_tags(tag_data.recipes, tag_data.tags)

    @router.post("/settings")
    def bulk_settings_recipes(self, settings_data: AssignSettings):
        self._require_can_update(settings_data.recipes)
        with _missing_recipes_as_404():
            self.service.set_settings(settings_data.recipes, settings_data.settings)

    @router.post("/categorize")
    def bulk_categorize_recipes(self, assign_cats: AssignCategories):
        self._require_can_update(assign_cats.recipes)
        with _missing_recipes_as_404():
            self.service.assign_categories(assign_cats.recipes, assign_cats.categories)

    @router.post("/delete")
    def bulk_delete_recipes(self, delete_recipes: DeleteRecipes):
        # TODO: this route should be migrated to the standard recipe controller
        try:
            self.recipe_service.delete_many(delete_rec
... [9328 more characters]
````
</details>

I'm mapping every path that can change a planned meal. Besides the meal plan routes, deleting a recipe or user, and moving a user to another household, also remove or move meals.


**13. Bash** 
````
cd /work/mealie; sed -n 150,185p mealie/repos/repository_recipes.py; cat mealie/routes/users/_helpers.py; sed -n 150,215p mealie/db/models/users/users.py; sed -n 800,850p mealie/routes/recipe/recipe_crud_routes.py; grep -n "def handle_exceptions" -A50 mealie/routes/recipe/_base.py mealie/routes/recipe/recipe_crud_routes.py | head -70; grep -rn "exception_handler" mealie/app.py mealie/routes/handlers.py; cat mealie/routes/handlers.py
````
<details><summary>result, 13899 chars</summary>

````
                                self.model.slug == document.slug,
                            )
                        )
                    )
                    if not exists:
                        break

        raise RuntimeError(f"Failed to create recipe '{original_name}' after {max_retries} attempts")

    def _delete_recipe(self, recipe: RecipeModel) -> RecipeOut:
        recipe_as_model = self.schema.model_validate(recipe)

        # first remove UserToRecipe entries so we don't run into stale data errors
        try:
            user_to_recipe_delete_query = sa.delete(UserToRecipe).where(UserToRecipe.recipe_id == recipe.id)
            self.session.execute(user_to_recipe_delete_query)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        # remove the recipe
        try:
            self.session.delete(recipe)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        return recipe_as_model

    def delete(self, value, match_key: str | None = None) -> RecipeOut:
        match_key = match_key or self.primary_key
        recipe_in_db = self._query_one(value, match_key)
        return self._delete_recipe(recipe_in_db)

from pydantic import UUID4

from mealie.routes._base.permissions import forbidden
from mealie.schema.user.user import PrivateUser, UserBase

permission_attrs = ["can_invite", "can_manage", "can_manage_household", "can_organize", "admin"]


def _assert_non_admin_user_change_allowed(user_id: UUID4, current_user: PrivateUser, new_data: UserBase):
    if current_user.id != user_id:
        # User is trying to edit another user
        raise forbidden("User cannot edit other users")

    if any(getattr(current_user, p) != getattr(new_data, p) for p in permission_attrs):
        # User is trying to change their own permissions
        raise forbidden("User cannot change their own permissions")

    if current_user.group != new_data.group:
        # prevent a regular user from changing their group
        raise forbidden("User doesn't have permission to change their group")

    if current_user.household != new_data.household:
        # prevent a regular user from changing their household
        raise forbidden("User doesn't have permission to change their household")


def assert_user_change_allowed(user_id: UUID4, current_user: PrivateUser, new_data: UserBase):
    if not current_user.admin:
        _assert
... [11399 more characters]
````
</details>

Design is settled: one closed-date column on household preferences, with the check in the repositories so that every write path goes through it. Writing it now.


**14. Bash** 
````
cd /work/mealie; cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

sub("mealie/core/exceptions.py", "class MealPlanEntryNotOwned(Exception):", '''class MealPlanDayClosed(Exception):
    """
    This exception is raised when an operation would change meals on a closed day of a meal plan.
    """

    pass


class MealPlanEntryNotOwned(Exception):''')
sub("mealie/core/exceptions.py", '        RecursiveRecipe: t.t("exceptions.recursive-recipe-link"),\n', '        RecursiveRecipe: t.t("exceptions.recursive-recipe-link"),\n        MealPlanDayClosed: t.t("mealplan.day-is-closed"),\n')

sub("mealie/db/models/household/preferences.py", "from typing import TYPE_CHECKING\n", "import datetime\nfrom typing import TYPE_CHECKING\n")
sub("mealie/db/models/household/preferences.py", "    # Recipe Defaults\n", '''    mealplan_closed_until: Mapped[datetime.date | None] = mapped_column(sa.Date, nullable=True)
    """Meals dated up to and including this day can't be changed"""

    # Recipe Defaults
''')
sub("mealie/services/backups_v2/alchemy_exporter.py", 'look_for_date = {"date_added", "date", "end_date"}', 'look_for_date = {"date_added", "date", "end_date", "mealplan_closed_until"}')

Path("mealie/alembic/versions/2026-12-25-18.00.00_c3a9e5f17b24_add_mealplan_closed_until.py").write_text('''"""add mealplan closed until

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
''')

r = "mealie/repos/repository_meals.py"
sub(r, "from sqlalchemy import ColumnElement, and_, or_, select, update\n", "from sqlalchemy import ColumnElement, and_, func, or_, select, update\nfrom sqlalchemy.orm import Session\n")
sub(r, "from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanEntryNotOwned, MealPlanSuggestionNotPlanned\nfrom mealie.db.models.household import GroupMealPlan\n", '''from mealie.core.exceptions import (
    MealPlanDayClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanSuggestionNotPlanned,
)
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.household.preferences import HouseholdPreferencesModel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.users import User
''')
sub(r, "    PlanEntr
... [15913 more characters]
````
<details><summary>result, 6959 chars</summary>

````
from collections.abc import Iterator
from contextlib import contextmanager
from functools import cached_property
from pathlib import Path

from fastapi import APIRouter, HTTPException
from pydantic import UUID4

from mealie.core.dependencies.dependencies import get_temporary_zip_path
from mealie.core.exceptions import NoEntryFound, MealPlanDayClosed, PermissionDenied
from mealie.core.security import create_file_token
from mealie.routes._base import BaseUserController, controller
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.group.group_exports import GroupDataExport
from mealie.schema.recipe.recipe_bulk_actions import (
    AssignCategories,
    AssignSettings,
    AssignTags,
    DeleteRecipes,
    ExportRecipes,
)
from mealie.schema.response.responses import ErrorResponse
from mealie.schema.response.responses import SuccessResponse
from mealie.services.recipe.recipe_bulk_service import RecipeBulkActionsService
from mealie.services.recipe.recipe_service import RecipeService

router = APIRouter(prefix="/bulk-actions")


@contextmanager
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 2 errors (2 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
494 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
WARNING  2026-12-25T12:13:11 - Secrets directory '/run/secrets' does not exist
WARNING  2026-12-25T12:13:11 - Secrets directory '/run/secrets' does not exist
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import mealie.app
  File "/work/mealie/mealie/app.py", line 26, in <module>
    from mealie.routes import router, spa, utility_routes
  File "/work/mealie/mealie/routes/__init__.py", line 3, in <module>
    from . import (
    ...<14 lines>...
    )
  File "/work/mealie/mealie/routes/admin/__init__.py", line 1, in <module>
    from mealie.routes._base.routers import AdminAPIRouter
  File "/work/mealie/mealie/routes/_base/__init__.py", line 1, in <module>
    from .base_controllers import *
  File "/work/mealie/mealie/routes/_base/base_controllers.py", line 9, in <module>
    from mealie.core.dependencies.dependencies import (
    ...<4 lines>...
    )
  File "/work/mealie/mealie/core/dependenc
... [4459 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie; sed -i 's/^from mealie.schema.response.responses import ErrorResponse\nfrom mealie.schema.response.responses import SuccessResponse$//' mealie/routes/recipe/bulk_actions.py; python3 - <<'EOF'
from pathlib import Path
p=Path("mealie/routes/recipe/bulk_actions.py"); s=p.read_text()
p.write_text(s.replace("import ErrorResponse\nfrom mealie.schema.response.responses import SuccessResponse","import ErrorResponse, SuccessResponse"))
EOF
export PRODUCTION=false; uv run --frozen python -c "import mealie.app" 2>&1 | tail -3
uv run --frozen python dev/code-generation/main.py schema data-paths routes types 2>&1 | tail -30; git status; git diff --stat; which npx json2ts node
````
<details><summary>result (error), 5625 chars</summary>

````
Exit code 1
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[12/25/26 12:13:17] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
                             found here:                                        
                             https://www.npmjs.com/package/j                    
                             son-schema-to-typescript                           
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ pnpm lint:security && pnpm lint:js --fix
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ node eslint-rules/check-security-rules.mjs
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ eslint . --fix
[12/25/26 12:13:47] DEBUG                                    gen_ts_types.py:246
                             📁 Skipped Directories:                            
                    DEBUG       📁 _mealie                   gen_ts_types.py:248
                    DEBUG       📁 static                    gen_ts_types.py:248
                    DEBUG    📄 Skipped Files:               gen_ts_types.py:250
                    DEBUG       📄 make_dependable.py        gen_ts_types.py:252
                    DEBUG       📄 __init__.py               gen_ts_types.py:252
                    DEBUG       📄 mapper.py                 gen_ts_types.py:252
                    ERROR    ❌ Failed Modules:              gen_ts_types.py:255
                    ERROR       ❌ recipe                    gen_ts_types.py:257
                    ERROR       ❌ response                  gen_ts_types.py:257
                    ERROR       ❌ analytics                 gen_ts_types.py:257
                    ERROR       ❌ admin                     gen_ts_types.py:257
                    ERROR       ❌ group                     gen_ts_types.py:257
                    ERROR       ❌ labels                    gen_ts_types.py:257
                    ERROR       ❌ reports                   gen_ts_types.py:257
                    ERROR       ❌ household                 gen_ts_types.py:257
                    ERROR       ❌ cookbook                  gen_ts_types.py:257
                    ERROR       ❌ user                      gen_ts_types.py:257
                    ERROR       ❌ meal_plan           
... [3125 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py; git diff mealie/schema/meal_plan/__init__.py tests/utils/api_routes/__init__.py; grep -n "json2ts\|pnpm\|def main" -A3 dev/code-generation/gen_ts_types.py | head -60; grep -n json-schema-to-typescript frontend/package.json; timeout 90 npm install --prefix .codegen-tmp --no-audit --no-fund json-schema-to-typescript 2>&1 | tail -3
````
<details><summary>result, 3173 chars</summary>

````
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 009fe2b..e78aad1 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -1,6 +1,8 @@
 # This file is auto-generated by gen_schema_exports.py
 from .mealplan_ical import MealPlanICalTokenOut
 from .new_meal import (
+    PlanClosedOut,
+    PlanClosedUpdate,
     PlanEntryCopyCreate,
     PlanEntryCopyMode,
     PlanEntryCopyOut,
@@ -15,6 +17,8 @@ from .new_meal import (
     PlanEntryUpdate,
     PlanShoppingCreate,
     PlanShoppingOut,
+    PlanSummaryOut,
+    PlanSummaryRecipe,
     RandomPlanEntryCreate,
 )
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
@@ -26,6 +30,8 @@ __all__ = [
     "PlanRulesPagination",
     "PlanRulesSave",
     "PlanRulesType",
+    "PlanClosedOut",
+    "PlanClosedUpdate",
     "PlanEntryCopyCreate",
     "PlanEntryCopyMode",
     "PlanEntryCopyOut",
@@ -40,6 +46,8 @@ __all__ = [
     "PlanEntryUpdate",
     "PlanShoppingCreate",
     "PlanShoppingOut",
+    "PlanSummaryOut",
+    "PlanSummaryRecipe",
     "RandomPlanEntryCreate",
     "MealPlanICalTokenOut",
 ]
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 16f9bfb..25a94b6 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -107,6 +107,8 @@ households_invitations_email = "/api/households/invitations/email"
 """`/api/households/invitations/email`"""
 households_mealplans = "/api/households/mealplans"
 """`/api/households/mealplans`"""
+households_mealplans_closed = "/api/households/mealplans/closed"
+"""`/api/households/mealplans/closed`"""
 households_mealplans_copy = "/api/households/mealplans/copy"
 """`/api/households/mealplans/copy`"""
 households_mealplans_ical = "/api/households/mealplans/ical"
@@ -119,6 +121,8 @@ households_mealplans_rules = "/api/households/mealplans/rules"
 """`/api/households/mealplans/rules`"""
 households_mealplans_shopping = "/api/households/mealplans/shopping"
 """`/api/households/mealplans/shopping`"""
+households_mealplans_summary = "/api/households/mealplans/summary"
+"""`/api/households/mealplans/summary`"""
 households_mealplans_today = "/api/households/mealplans/today"
 """`/api/households/mealplans/today`"""
 households_members = "/api/households/members"
122:        json2ts generates duplicate types off of our enums and appends a number to the end of 
... [673 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie; ls -d frontend/node_modules; export PRODUCTION=false PATH=$PWD/.codegen-tmp/node_modules/.bin:$PATH; uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -vi "debug\|📄\|📁" | tail -20; git status --short
````
<details><summary>result, 3482 chars</summary>

````
frontend/node_modules
                             models...                                          
                    INFO     Converting JSON schema to typescript  script.py:269
                             definitions...                                     
                    INFO     Saved typescript definitions to       script.py:279
                             /work/mealie/frontend/app/lib/api/typ              
                             es/meal-plan.ts.                                   
                    INFO     Finding pydantic models...            script.py:246
                    INFO     Generating JSON schema from pydantic  script.py:253
                             models...                                          
                    INFO     Converting JSON schema to typescript  script.py:269
                             definitions...                                     
[12/25/26 12:14:01] INFO     Saved typescript definitions to       script.py:279
                             /work/mealie/frontend/app/lib/api/typ              
                             es/openai.ts.                                      
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ pnpm lint:security && pnpm lint:js --fix /work/mealie/frontend/app/lib/api/types/recipe.ts /work/mealie/frontend/app/lib/api/types/response.ts /work/mealie/frontend/app/lib/api/types/analytics.ts /work/mealie/frontend/app/lib/api/types/admin.ts /work/mealie/frontend/app/lib/api/types/group.ts /work/mealie/frontend/app/lib/api/types/labels.ts /work/mealie/frontend/app/lib/api/types/reports.ts /work/mealie/frontend/app/lib/api/types/household.ts /work/mealie/frontend/app/lib/api/types/cookbook.ts /work/mealie/frontend/app/lib/api/types/user.ts /work/mealie/frontend/app/lib/api/types/meal-plan.ts /work/mealie/frontend/app/lib/api/types/openai.ts
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ node eslint-rules/check-security-rules.mjs
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ eslint . --fix /work/mealie/frontend/app/lib/api/types/recipe.ts /work/mealie/frontend/app/lib/api/types/response.ts /work/mealie/frontend/app/lib/api/types/analytics.ts /work/mealie/frontend/app/lib/api/types/admin.ts /work/mealie/frontend/app/lib/api/types/group.ts /work/mealie/frontend/app/lib/api/types/labels.ts /work/mealie/frontend/app/lib/api/types/reports.ts /work/me
... [982 more characters]
````
</details>

The TypeScript types now generate. `frontend/node_modules` exists now, so I'll check whether my codegen run created it, then write the tests.


**18. Bash** 
````
cd /work/mealie; rm -rf .codegen-tmp; stat -c '%y %n' frontend/node_modules frontend/package.json; git diff frontend | head -40; cat tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py | sed -n 1,50p; grep -n "def unique_user\b\|def unique_user_fn_scoped\|def h2_user\|def user_tuple\|def admin_user" -B3 -A8 tests/fixtures/fixture_users.py; grep -n "admin_users_item_id\|recipes_bulk_actions_delete\|^users_item_id\|def users_item_id\|admin_users = \|def recipes_slug(" -A1 tests/utils/api_routes/__init__.py
````
<details><summary>result, 5050 chars</summary>

````
2026-12-25 12:10:35.466331865 +0000 frontend/node_modules
2026-12-22 04:32:22.000000000 +0000 frontend/package.json
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 7e0f3fe..55b2e1b 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -17,6 +17,12 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
+export interface PlanClosedOut {
+  closedUntil: string | null;
+}
+export interface PlanClosedUpdate {
+  closedUntil: string | null;
+}
 export interface PlanEntryCopyCreate {
   startDate: string;
   endDate: string;
@@ -184,6 +190,14 @@ export interface PlanShoppingCreate {
 export interface PlanShoppingOut {
   mealCount: number;
 }
+export interface PlanSummaryOut {
+  recipes: PlanSummaryRecipe[];
+}
+export interface PlanSummaryRecipe {
+  recipeId: string;
+  name: string;
+  count: number;
+}
 export interface RandomPlanEntryCreate {
   date: string;
   endDate?: string | null;
import random
from datetime import UTC, date, datetime, timedelta
from uuid import UUID

import pytest
from dateutil.tz import tzlocal
from fastapi.testclient import TestClient

from mealie.lang.providers import get_locale_provider
from mealie.schema.recipe.recipe import RecipeDraft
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
from mealie.services.scheduler.tasks.create_timeline_events import create_mealplan_timeline_events
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def t(key: str) -> str:
    return get_locale_provider().t(key)


def random_day() -> date:
    """A day no other test is likely to use, so lists only hold what the test put there"""
    return date(2100, 1, 1) + timedelta(days=random.randrange(100_000))


def create_entry(api_client: TestClient, user: TestUser, day: date, **kwargs) -> dict:
    data = {"date": day.isoformat(), "entryType": "dinner", "title": random_string(), **kwargs}
    response = api_client.post(api_routes.households_mealp
... [2550 more characters]
````
</details>

**19. Bash** 
````
cd /work/mealie; sed -n 40,100p tests/fixtures/fixture_users.py; sed -n 195,258p tests/fixtures/fixture_users.py; sed -n 278,340p tests/fixtures/fixture_users.py
````
<details><summary>result, 6379 chars</summary>

````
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
        "household": household_name,
        "admin": False,
        "tokens": [],
    }
    response = api_client.post(api_routes.admin_users, json=user_data, headers=admin_token)
    assert response.status_code == 201

    # Log in as this user
    form_data = {"username": user_data["email"], "password": "useruser"}
    token = utils.login(form_data, api_client)

    self_response = api_client.get(api_routes.users_self, headers=token)
    assert self_response.status_code == 200

    data = json.loads(self_response.text)
    user_id = data["id"]
    household_id = data["householdId"]
    group_id = data["groupId"]
    assert user_id
    assert group_id
    assert household_id

    if not isinstance(user_id, UUID):
        user_id = UUID(user_id)
    if not isinstance(group_id, UUID):
        group_id = UUID(group_id)

    if not isinstance(user_id, UUID):
        user_id = UUID(user_id)
    if not isinstance(group_id, UUID):
        group_id = UUID(group_id)
    if not isinstance(household_id, UUID):
        household_id = UUID(household_id)

    try:
        yield utils.TestUser(
            user_id=user_id,
            _group_id=group_id,
            _household_id=household_id,
            token=token,
            email=create_data["email"],  # type: ignore
            username=create_data.get("userna
... [3879 more characters]
````
</details>

**20. Bash** 
````
cd /work/mealie; cat > tests/integration_tests/user_household_tests/test_group_mealplan_closed.py <<'EOF'
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.schema.recipe.recipe import RecipeDraft
from tests.utils import api_routes, login
from tests.utils.factories import random_email, random_string
from tests.utils.fixture_schemas import TestUser

CLOSED = date(2300, 5, 10)
"""The last closed day in these tests"""
OPEN = CLOSED + timedelta(days=1)


def create_recipe(user: TestUser, name: str | None = None):
    return user.repos.recipes.create(
        RecipeDraft(user_id=user.user_id, group_id=user.group_id, name=name or random_string())
    )


def create_entry(api_client: TestClient, user: TestUser, day: date, *, week: bool = False, **fields) -> dict:
    payload = {
        "date": day.isoformat(),
        "endDate": (day + timedelta(days=6)).isoformat() if week else None,
        "title": random_string(),
        **fields,
    }
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def close(api_client: TestClient, user: TestUser, until: date | None):
    payload = {"closedUntil": until.isoformat() if until else None}
    return api_client.put(api_routes.households_mealplans_closed, json=payload, headers=user.token)


def plan(api_client: TestClient, user: TestUser) -> list[dict]:
    """Everything on the household's plan, including week entries and suggestions"""
    params = {"perPage": -1, "include_week_entries": True, "include_suggestions": True}
    response = api_client.get(api_routes.households_mealplans, params=params, headers=user.token)
    assert response.status_code == 200
    fields = ("id", "date", "endDate", "position", "title", "recipeId", "suggested")
    return sorted(({key: e[key] for key in fields} for e in response.json()["items"]), key=lambda e: e["id"])


def create_member(api_client: TestClient, admin_token: dict, user: TestUser, household: str | None = None) -> TestUser:
    """A user without any permissions, by default in the household of `user`"""
    me = api_client.get(api_routes.users_self, headers=user.token).json()
    data = {
        "fullName": random_string(),
        "username": random_string(),
        "email": random_email(),
        "password": "useruser",
        "group": me["group"],
        "household": household or me["household"],
        "admin": False,
        "tokens": [],
    }
    response = api_client.post(api_routes.admin_users, json=data, headers=admin_token)
    assert response.status_code == 201, response.text
    token = login({"username": data["email"], "password": "useruser"}, api_client)
    member = api_client.get(api_routes.users_self, headers=token).json()

    return TestUser(
        _group_id=user._group_id,
        _household_id=member["householdId"],
        user_id=member["id"],
        email=
... [13376 more characters]
````
<details><summary>result, 58 chars</summary>

````
132:households_preferences = "/api/households/preferences"
````
</details>

**21. Bash** 
````
cd /work/mealie; export PRODUCTION=false; uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_closed.py -q -n 3 2>&1 | tail -40
````
<details><summary>result, 4890 chars</summary>

````
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-25T12:15:30: Running new model migration (migrate_tools_on_hand_to_household)
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T12:15:30: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T12:15:30: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T12:15:30: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T12:15:30: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T12:15:30: Runnin
... [2390 more characters]
````
</details>

**22. Bash** 
````
cd /work/mealie; export PRODUCTION=false; uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_closed.py -q -n 3 -p no:logging --disable-warnings > /tmp/t.log 2>&1; grep -E "^E  |passed|failed|^FAILED|^ERROR" /tmp/t.log | head -60
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**23. Bash** 
````
cd /work/mealie; wc -l /tmp/t.log; grep -nE "passed|failed|Error|FAIL|^E " /tmp/t.log | grep -v "INFO|" | head -40; tail -5 /tmp/t.log
````
<details><summary>result, 470 chars</summary>

````
100 /tmp/t.log
[INFO|migration|L611] 2026-12-25T12:15:58: Running upgrade 7d4b2e9c1f86 -> b81f4c2a6d90, add meal plan bought
[INFO|migration|L611] 2026-12-25T12:15:58: Running upgrade b81f4c2a6d90 -> c3a9e5f17b24, add mealplan closed until
[INFO|init_db|L134] 2026-12-25T12:15:58: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T12:15:58: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T12:15:58: Generating Default User
````
</details>

My new tests are written. The test run ends without printing a result, so I'm checking the exit code and running it without parallel workers.


**24. Bash** 
````
cd /work/mealie; export PRODUCTION=false; timeout 500 uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_closed.py -x -rA > /tmp/t.log 2>&1; echo EXIT $?; wc -l /tmp/t.log; grep -nE "^=|^PASSED|^FAILED|^ERROR|^E  |collected|rootdir" /tmp/t.log | head -40; grep -A8 "tool.pytest" pyproject.toml; grep -B3 -A10 "tasks.\"py:test\"\|tasks.'py:test'" mise.toml
````
<details><summary>result, 2964 chars</summary>

````
EXIT 0
1053 /tmp/t.log
3:==================================== PASSES ====================================
48:ERROR    root:handlers.py:12 ----------------------Start 422 Error-----------------------
49:ERROR    root:handlers.py:13 PUT http://testserver/api/households/mealplans/closed
50:ERROR    root:handlers.py:14 error is 1 validation error:
55:ERROR    root:handlers.py:15 -----------------------End 422 Error------------------------
159:ERROR    root:mixins.py:75 
170:ERROR    root:mixins.py:75 
181:ERROR    root:mixins.py:75 
192:ERROR    root:mixins.py:75 
323:ERROR    root:mixins.py:75 
334:ERROR    root:mixins.py:75 
345:ERROR    root:mixins.py:75 
356:ERROR    root:mixins.py:75 
367:ERROR    root:mixins.py:75 
378:ERROR    root:mixins.py:75 
389:ERROR    root:mixins.py:75 
400:ERROR    root:mixins.py:75 
497:ERROR    root:mixins.py:75 
509:ERROR    root:mixins.py:75 
568:ERROR    root:mixins.py:75 
580:ERROR    root:mixins.py:75 
629:ERROR    root:mixins.py:75 
675:ERROR    root:mixins.py:75 
739:ERROR    root:recipe_crud_routes.py:151 Recipe is planned on a closed meal plan day
805:ERROR    root:mixins.py:75 
818:ERROR    root:mixins.py:75 
879:ERROR    root:mixins.py:75 
947:ERROR    root:handlers.py:12 ----------------------Start 422 Error-----------------------
948:ERROR    root:handlers.py:13 GET http://testserver/api/households/mealplans/summary
949:ERROR    root:handlers.py:14 error is 2 validation errors:
955:ERROR    root:handlers.py:15 -----------------------End 422 Error------------------------
979:ERROR    root:handlers.py:12 ----------------------Start 422 Error-----------------------
980:ERROR    root:handlers.py:13 GET http://testserver/api/households/mealplans/summary?start_date=2301-01-01
981:ERROR    root:handlers.py:14 error is 1 validation error:
986:ERROR    root:handlers.py:15 -----------------------End 422 Error------------------------
1010:ERROR    root:handlers.py:12 ----------------------Start 422 Error-----------------------
1011:ERROR    root:handlers.py:13 GET http://testserver/api/households/mealplans/summary?end_date=2301-01-01
1012:ERROR    root:handlers.py:14 error is 1 validation error:
1017:ERROR    root:handlers.py:15 -----------------------End 422 Error------------------------
1034:=========================== short test summary info ============================
[tool.pytest.ini_options]
addopts = "-ra -q"
asyncio_default_fixture_loop_scope = "function"
minversion = "6.0"
python_classes = '*Tests'
python_files = '
... [464 more characters]
````
</details>

**25. Bash** 
````
sed -n 1034,1053p /tmp/t.log
````
<details><summary>result, 2345 chars</summary>

````
=========================== short test summary info ============================
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_closing_and_opening
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_closing_only_affects_the_own_household
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_nothing_is_added_to_closed_days
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_closed_meals_are_not_changed_removed_accepted_or_moved
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_reorder_with_closed_days
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_copy_from_and_to_closed_days[append]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_copy_from_and_to_closed_days[replace]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_copy_from_and_to_closed_days[skip]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_replace_does_not_remove_closed_meals_when_nothing_is_copied
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_closed_meals_go_on_the_shopping_list
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_recipes_with_closed_meals_are_not_deleted
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_users_with_closed_meals_are_not_removed_or_moved
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_users_are_not_moved_onto_closed_days
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_summary
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_summary_needs_a_valid_range[params0]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_summary_needs_a_valid_range[params1]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_summary_needs_a_valid_range[params2]
PASSED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_summary_needs_a_valid_range[params3]
18 passed in 3.80s
````
</details>

All 18 new tests pass. The missing summary line came from `-q` stacked on the `-q` already in `addopts`. Next: the wider test suites, lint, format and mypy.


**26. Bash** 
````
cd /work/mealie; export PRODUCTION=false; T=tests; timeout 590 uv run --frozen pytest $T/integration_tests/user_household_tests $T/integration_tests/user_tests $T/integration_tests/user_recipe_tests $T/integration_tests/admin_tests $T/unit_tests $(ls -d $T/integration_tests/*backup* $T/integration_tests/test_*perm* 2>/dev/null) -n 3 --dist loadfile -rf -p no:randomly > /tmp/t.log 2>&1; echo EXIT $?; grep -E "^FAILED|^ERROR tests| passed| failed" /tmp/t.log | tail -30; uv run --frozen ruff check . | tail -3; uv run --frozen ruff format --check . | tail -3; timeout 500 uv run --frozen mypy mealie 2>&1 | tail -15
````
<details><summary>result, 4063 chars</summary>

````
EXIT 1
FAILED tests/integration_tests/test_route_permissions.py::test_routes_declare_expected_permissions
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
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::
... [1563 more characters]
````
</details>

The route permissions test needs the new routes registered. The NLP parser failures look unrelated, so I'll confirm they also happen without my changes.


**27. Bash** 
````
cd /work/mealie; grep -n "mealplan" -B2 -A2 tests/integration_tests/test_route_permissions.py; grep -m3 -E "^E .*(Error|model|No such)" /tmp/t.log; git stash -u -q && { PRODUCTION=false uv run --frozen pytest tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py 2>&1 | tail -3; git stash pop -q; }; git status --short
````
<details><summary>result, 1676 chars</summary>

````
74-        "DELETE  /api/households/events/notifications/{item_id}",
75-        "POST    /api/households/events/notifications/{item_id}/test",
76:        "POST    /api/households/mealplans/ical",
77:        "DELETE  /api/households/mealplans/ical",
78:        "POST    /api/households/mealplans/{item_id}/accept",
79-        "PUT     /api/households/preferences",
80-        "GET     /api/households/webhooks",
E       AssertionError: assert {<Perm.HOUSEH...tions/email'}} == {<Perm.GROUP_...bhooks', ...}}
E       LookupError: 
E       LookupError: 
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 tbsp apple cider vinegar (30ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 cups water (480ml)]
20 failed, 1 passed in 2.97s
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-18.00.00_c3a9e5f17b24_add_mealplan_closed_until.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_closed.py
````
</details>

**28. Bash** 
````
cd /work/mealie; export PRODUCTION=false; sed -i 's|        "POST    /api/households/mealplans/{item_id}/accept",|        "PUT     /api/households/mealplans/closed",\n&|' tests/integration_tests/test_route_permissions.py; uv run --frozen ruff format tests 2>&1 | tail -1; uv run --frozen ruff check . 2>&1 | tail -1; uv run --frozen ruff format --check . 2>&1 | tail -1; uv run --frozen pytest tests/integration_tests/test_route_permissions.py tests/integration_tests/user_household_tests/test_group_mealplan_closed.py -n 3 --dist loadfile 2>&1 | tail -3
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Codegen, TypeScript types (minor).** `uv run --frozen python dev/code-generation/main.py types` failed for every module because `json2ts` was not installed. I installed `json-schema-to-typescript` with npm into a temporary `.codegen-tmp/` in the repo, ran the generator again, and removed the folder. The pnpm lint step of the generator ran (pnpm warns: 11.28.12 installed, 12.30.0 configured).
- **Codegen, schema exports (minor).** The `schema` generator also reordered imports in 8 `mealie/schema/*/__init__.py` files that I did not change. I reverted them and kept only `meal_plan/__init__.py`.
- **App import needs `PRODUCTION` (minor).** `uv run --frozen python -c "import mealie.app"` failed with `PRODUCTION Field required`. The `mise` environment normally sets it. I set `PRODUCTION=false` for codegen and tests.
- **Test output (minor).** `pytest -q` adds to the `-q` in `addopts`, so the pass/fail count line disappears. I first thought the run had crashed. I ran again without `-q`.
- **NLP parser tests (minor).** 20 tests in `test_nlp_parser.py` fail with `LookupError` on this workstation, also with my changes stashed. I left them.
EOF
git add -A; git commit -q -F - <<'EOF'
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
EOF
git status --short; git log --stat -1 | tail -22
````
<details><summary>result, 1611 chars</summary>

````
1 file reformatted, 225 files left unchanged
All checks passed!
788 files already formatted
[INFO|init_db|L134] 2026-12-25T12:18:43: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T12:18:43: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T12:18:43: Generating Default User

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
````
</details>

**29. Bash** 
````
cd /work/mealie; PRODUCTION=false uv run --frozen pytest tests/integration_tests/test_route_permissions.py tests/integration_tests/user_household_tests/test_group_mealplan_closed.py -rfE > /tmp/t2.log 2>&1; echo EXIT $?; grep -E "passed|failed" /tmp/t2.log | tail -3; git status --short
````
<details><summary>result, 26 chars</summary>

````
EXIT 0
150 passed in 5.41s
````
</details>

Both features are built and committed as one commit: closing the plan (`GET`/`PUT /closed`) and the most-planned recipes (`GET /summary`).

**What you get**
- **Closing:** someone with permission to manage the household closes the plan up to a date, and `null` reopens it. Anyone in the household can read the date.
- **Refusals:** adding, changing, deleting, accepting, moving, reordering or copying that would touch a closed day returns 409, and nothing in the request is applied.
- **Still allowed:** closed days can be copied from and put on the shopping list.
- **Summary:** each planned recipe with its count, most frequent first, then by name.

**Decisions I made for you**
- **Deleting a recipe** that is on a closed day is refused, because it would remove that meal. This also applies if another household in the group closed it. A bulk delete containing one such recipe deletes nothing.
- **Deleting a user** who has meals on closed days is refused. So is moving a user to another household if that would change a closed day in either household.
- **Suggestions** on closed days are frozen too.
- **Reorder and copy:** a reorder may list a closed day if its order stays exactly as it is. A copy in `skip` mode succeeds if it leaves closed days untouched.
- **`PUT /closed`** requires the `closedUntil` field, so an empty request can't reopen the plan by accident.
- **Summary counting:** suggestions don't count, and the recipe scale doesn't change the count. A week meal counts if its week starts in the range. An end date before the start date returns 422, and there is no limit on the range length.

**Checks**
- **Tests:** I ran the household, user, recipe, admin, unit and route permission tests: 3676 passed, 21 failed, 17 skipped.
  - One failure was the route permission list, which lacked the new `PUT /closed`. After adding it, that file and the 18 new tests pass.
  - The other 20 are ingredient parser tests (`LookupError`), which fail the same way without my changes.
- **Lint, format and types:** `ruff check`, `ruff format --check` and `mypy mealie` are clean.
- **Not run:** the rest of the test suite, anything against PostgreSQL, and the frontend tests. The only frontend change is the generated types in `meal-plan.ts`.

One limit: a change sent at the very moment someone closes the plan could still get through, since I added no locking.

The work log is in `/work/handoff/worklog.md`.
