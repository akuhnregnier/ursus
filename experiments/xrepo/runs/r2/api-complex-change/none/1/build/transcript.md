# 1 / build


**1. Bash** 
````
git status && git log --oneline | head -8 && ls /work/handoff; grep -rniE "skippedDays|skipped_days|mealplans/copy|MealPlanCopy|PlanCopy|copy_plan|copy_meal" --include=*.py --include=*.ts --include=*.vue --include=*.json --include=*.md . 2>/dev/null | grep -v node_modules | grep -v "lang/messages/[a-df-z]" | cut -c1-200
````

**2. Bash** 
````
cat CONTRIBUTING.md
````
<details><summary>result, 5478 chars</summary>

````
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
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
- Put one instruction in each sentence.
- Do not use idioms, metaphors, 
... [2978 more characters]
````
</details>
<details><summary>result, 3551 chars</summary>

````
On branch main
nothing to commit, working tree clean
9fbff69 Initial commit
./mealie/schema/meal_plan/new_meal.py:141:    skipped_days: list[date]
./mealie/repos/repository_meals.py:211:                skipped_days=sorted(day for day, is_week in occupied if not is_week),
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:69:def test_copy_mealplan_contract(api_client: TestClient, unique_user: TestUser):
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:79:    assert set(body) == {"created", "skippedDays"}
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:80:    assert body["skippedDays"] == []
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:93:    assert empty == {"created": [], "skippedDays": []}
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:108:def test_copy_mealplan_shifts_and_copies_all_fields(
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:151:def test_copy_mealplan_keeps_manual_order(api_client: TestClient, unique_user: TestUser):
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:176:def test_copy_mealplan_appends_after_position_gap(api_client: TestClient, unique_user: TestUser):
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:190:def test_copy_mealplan_replace(api_client: TestClient, unique_user: TestUser):
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:202:    assert body["skippedDays"] == []
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:217:def test_copy_mealplan_skip(api_client: TestClient, unique_user: TestUser):
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:230:    assert body["skippedDays"] == [target.isoformat(), day(target, 2).isoformat()]
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:235:def test_copy_mealplan_week_entries(api_client: TestClient, unique_user: TestUser):
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:261:    assert body["skippedDays"] == []
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:268:    assert body["skippedDays"] == [skip_target.isoformat()]
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:284:def test_copy_mealplan_range_validation(
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:313:def tes
... [1051 more characters]
````
</details>

**3. Bash** 
````
cat mealie/schema/meal_plan/new_meal.py mealie/repos/repository_meals.py; cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 2187 chars</summary>

````
<persisted-output>
Output too large (35.5KB). Full output saved to: /root/.claude/projects/-work-mealie/e383f5b5-f6cf-469d-a4d0-de61bbdfd072/tool-results/bnzmd51a6.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
ls mealie/routes/households mealie/services mealie/db/models/household mealie/alembic/versions | tail -60; cat mealie/routes/households/controller_mealplan.py mealie/db/models/household/mealplan.py
````
<details><summary>result, 18833 chars</summary>

````
2026-10-13-12.00.00_3697d65c5f92_clear_legacy_organizer_join_tables.py
2026-10-14-00.00.00_f3a8b6c1d2e4_add_reverse_proxy_auth_method.py
2026-10-15-00.00.00_1e69ea7cd45e_add_mealplan_ical_token_to_household_.py
2026-10-15-20.11.05_a91720b8a7e7_add_ai_prompt_overrides.py
2026-10-21-00.00.00_afdc42353aa4_add_duration_to_recipe_steps.py
2026-10-22-17.35.44_a9f823e9e441_add_end_date_to_group_meal_plans.py
2026-10-31-16.43.22_071e03b4f851_backfill_missing_ai_provider_settings.py
2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time.py
2026-11-07-16.00.00_5c1e7d2a9b3f_index_recipes_by_group_and_created_at.py
2026-11-10-17.00.45_f3a1ae61d772_index_unindexed_foreign_keys.py
2026-11-15-23.24.31_08880d089634_add_enrich_non_ai_imports_to_ai_.py
2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py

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
from mealie
... [16333 more characters]
````
</details>

**5. Bash** 
````
cat mealie/repos/repository_meals.py; sed -n 60,200p mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 14186 chars</summary>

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
... [11686 more characters]
````
</details>

**6. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 20253 chars</summary>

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
... [17753 more characters]
````
</details>

**7. Bash** 
````
cat mealie/core/exceptions.py; cat mealie/db/models/_model_base.py mealie/db/models/_model_utils/auto_init.py mealie/db/models/_model_utils/datetime.py mealie/db/models/_model_utils/guid.py; cat mealie/db/models/household/__init__.py; cat mealie/alembic/versions/2026-11-25*; cat mise.toml; cat mealie/db/db_setup.py
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (29.9KB). Full output saved to: /root/.claude/projects/-work-mealie/e383f5b5-f6cf-469d-a4d0-de61bbdfd072/tool-results/bw3xo7tpp.txt

Preview (first 2KB):
from sqlalchemy.exc import IntegrityError

from mealie.lang.providers import Translator


class UnexpectedNone(Exception):
    """Exception raised when a value is None when it should not be."""

    def __init__(self, message: str = "Unexpected None Value"):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f"{self.message}"


class PermissionDenied(Exception):
    """
    This exception is raised when a user tries to access a resource that they do not have permission to access.
    """

    pass


class RecursiveRecipe(Exception):
    """
    This exception is raised when a recipe references itself, either directly or indirectly.
    """

    pass


class SlugError(Exception):
    """
    This exception is raised when the recipe name generates an invalid slug.
    """

    pass


class MissingRequiredData(Exception):
    """
    This exception is raised when a full-replacement update is missing data that the
    resource cannot exist without.
    """

    pass


class NoEntryFound(Exception):
    """
    This exception is raised when a user tries to access a resource that does not exist.
    """

    pass


class MealPlanEntriesChanged(Exception):
    """
    This exception is raised when meal plan entries change during a reorder operation.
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
...
</persisted-output>
````
</details>

**8. Bash** 
````
cat mealie/repos/repository_generic.py | sed -n 1,420p; grep -rn "mealplan\|MealPlan\|group_meal_plans" mealie --include=*.py | grep -viE "^mealie/(schema|routes/households/controller_mealplan.py|repos/repository_meals.py|lang)" | head -60
````
<details><summary>result, 22149 chars</summary>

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
        
... [19649 more characters]
````
</details>

**9. Bash** 
````
cat mealie/db/models/_model_base.py mealie/db/models/_model_utils/guid.py; cat mealie/db/models/household/__init__.py; cat mealie/alembic/versions/2026-11-25*
````
<details><summary>result, 6892 chars</summary>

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
            retur
... [4392 more characters]
````
</details>

**10. Bash** 
````
cat mealie/db/models/_model_utils/auto_init.py mealie/db/models/_model_utils/datetime.py; cat mise.toml
````
<details><summary>result, 18525 chars</summary>

````
from collections.abc import Iterable
from functools import wraps
from typing import TypedDict
from uuid import UUID

from pydantic import BaseModel, Field
from sqlalchemy import inspect, select
from sqlalchemy.orm import MANYTOMANY, MANYTOONE, ONETOMANY, Session
from sqlalchemy.orm.mapper import Mapper
from sqlalchemy.orm.relationships import RelationshipProperty
from sqlalchemy.sql.base import ColumnCollection

from .._model_base import SqlAlchemyBase
from .helpers import safe_call


def _default_exclusion() -> set[str]:
    return {"id"}


class AutoInitOptions(TypedDict, total=False):
    """Options a model sets as its `model_config` to change how `auto_init` treats it."""

    get_attr: str
    """Attribute to look related rows up by, instead of the primary key."""
    exclude: Iterable[str]
    """Keyword arguments for `auto_init` to skip, because the model's `__init__` handles them."""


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


# Ownership columns of a related row never come from a nested payload. Moving a row between
# groups or households is not something a payload may do.
_OWNERSHIP_COLUMNS = froz
... [16025 more characters]
````
</details>

**11. Bash** 
````
cat mealie/db/db_setup.py; sed -n 120,200p mealie/core/exceptions.py; cat mealie/routes/_base/mixins.py mealie/routes/_base/base_controllers.py; cat mealie/db/fixes/fix_migration_data.py | sed -n 1,80p; grep -n "mealplan\|extra\|delete" mealie/db/models/group/group.py mealie/db/models/users/users.py mealie/db/models/household/household.py | head -40
````
<details><summary>result, 18711 chars</summary>

````
from collections.abc import Generator
from contextlib import contextmanager

import sqlalchemy as sa
from sqlalchemy.engine import Engine
from sqlalchemy.event import listens_for
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm.session import Session

from mealie.core.config import get_app_settings

settings = get_app_settings()


@listens_for(Engine, "connect")
def set_sqlite_pragma_journal_wal(dbapi_connection, connection_record):
    """
    Automatically enables SQLite's WAL journal mode if the setting is activated.

    This is a persistent setting, so turning it off down the line doesn't revert back to the original journal mode.

    Write-Ahead-Log enables sqlite to be used concurrently by multiple readers and writers (writes still happen
    sequentially).
    """
    global settings
    if settings.DB_ENGINE != "sqlite" or not settings.SQLITE_MIGRATE_JOURNAL_WAL:
        return
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA journal_mode=WAL")
    cursor.close()


@listens_for(Engine, "connect")
def set_sqlite_pragma_testing(dbapi_connection, connection_record):
    """Trades durability for speed against the disposable test database."""

    global settings
    if not settings.TESTING or settings.DB_ENGINE != "sqlite":
        return

    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA synchronous=OFF")
    if not settings.SQLITE_MIGRATE_JOURNAL_WAL:
        cursor.execute("PRAGMA journal_mode=MEMORY")
    cursor.close()


def sql_global_init(db_url: str):
    connect_args = {}
    if "sqlite" in db_url:
        connect_args["check_same_thread"] = False

    engine = sa.create_engine(db_url, echo=False, connect_args=connect_args, pool_pre_ping=True, future=True)

    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, future=True)

    return SessionLocal, engine


SessionLocal, engine = sql_global_init(settings.DB_URL)  # type: ignore


@contextmanager
def session_context() -> Generator[Session]:
    """
    session_context() provides a managed session to the database that is automatically
    closed when the context is exited. This is the preferred method of accessing the
    database.

    Note: use `generate_session` when using the `Depends` function from FastAPI
    """
    global SessionLocal
    sess = SessionLocal()
    try:
        yield sess
    finally:
        sess.close()


def generate_session() -> Generator[Session]:
    """
    WARNING: This function should _only_ b
... [16211 more characters]
````
</details>

**12. Bash** 
````
ls mealie/services/scheduler mealie/services/scheduler/tasks; cat mealie/services/scheduler/tasks/__init__.py; grep -n "tasks\.\|register" mealie/app.py; ls tests/unit_tests tests/integration_tests; grep -rn "alembic\|backup" tests/unit_tests --include=*.py -il | head; grep -rn "group_meal_plans\|users_to\|ignore\|table" mealie/services/backups_v2/alchemy_exporter.py | head -40
````
<details><summary>result, 5380 chars</summary>

````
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
from .create_timeline_events import create_mealplan_timeline_events
from .delete_old_checked_shopping_list_items import delete_old_checked_list_items
from .post_webhooks import post_group_webhooks
from .purge_expired_share_tokens import purge_expired_tokens
from .purge_group_exports import purge_group_data_exports
from .purge_password_reset import purge_password_reset_tokens
from .purge_registration import purge_group_registration
from .reset_locked_users import locked_user_reset

__all__ = [
    "create_mealplan_timeline_events",
    "delete_old_checked_list_items",
    "post_group_webhooks",
    "purge_expired_tokens",
    "purge_password_reset_tokens",
    "purge_group_data_exports",
    "purge_group_registration",
    "locked_user_reset",
]

"""
Tasks Package

Common recurring tasks for the server to perform. Tasks here are registered to the SchedulerRegistry class
in the app.py file as a post-startup task. This is done to ensure that the tasks are run after the server has
started up and the Scheduler object is only available to a single worker.

"""
27:from mealie.routes.handlers import register_debug_handler
131:register_debug_handler(app)
135:    SchedulerRegistry.register_daily(
136:        tasks.purge_expired_tokens,
137:        tasks.purge_group_registration,
138:        tasks.purge_password_reset_tokens,
139:        tasks.purge_group_data_exports,
140:        tasks.create_mealplan_timeline_events,
141:        tasks.delete_old_checked_list_items,
144:    SchedulerRegistry.register_minutely(
145:        tasks.post_group_webhooks,
148:    SchedulerRegistry.register_hourly(
149:        tasks.locked_user_reset,
tests/integration_tests:
__init__.py
admin_tests
category_tag_tool_tests
public_explorer_tests
recipe_migration_tests
test_openapi.py
test_repository_factory.py
test_route_permissions.py
test_spa.py
test_validators.py
user_group_tests
user_household_tests
user_recipe_tests
user_tests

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
test_backfill_ai_pr
... [2880 more characters]
````
</details>

**13. Bash** 
````
cat mealie/services/backups_v2/alchemy_exporter.py | sed -n 1,240p; grep -rn "sa\.JSON\|(JSON\b\|JSON," mealie/db/models | head; grep -n "Mealplan" -B3 -A12 mealie/services/event_bus_service/event_types.py; grep -rn "mealplan_ids\|EventMealplanBulkData\|document_type" mealie/services mealie/routes | grep -v "event_types.py" | head; which json2ts node pnpm semgrep; ls frontend/node_modules 2>/dev/null | head -2; sed -n 80,130p mealie/db/models/users/users.py; cat mealie/services/scheduler/tasks/purge_password_reset.py; sed -n 130,160p mealie/app.py
````
<details><summary>result, 14962 chars</summary>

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
... [12462 more characters]
````
</details>

I've read the copy code and its tests. The design is a small table that records each copy, so it can be undone later. I'm writing that now.


**14. Bash** 
````
mkdir -p /work/handoff; cd /work/mealie && cat > mealie/db/models/household/mealplan_copy.py <<'EOF'
import datetime

from sqlalchemy import ForeignKey, Text, orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.datetime import NaiveDateTime
from .._model_utils.guid import GUID


class GroupMealPlanCopy(SqlAlchemyBase, BaseMixins):
    """A meal plan copy, kept so that the person who made it can undo it"""

    __tablename__ = "group_meal_plan_copies"

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("groups.id", ondelete="CASCADE"), index=True)
    household_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("households.id", ondelete="CASCADE"), index=True)
    user_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("users.id", ondelete="CASCADE"), index=True)
    undone_at: Mapped[datetime.datetime | None] = mapped_column(NaiveDateTime, nullable=True)

    # JSON kept as text: the backup restore rewrites the values of nested JSON columns
    snapshot: Mapped[str | None] = mapped_column(Text, nullable=True)
    """The entries the copy created and removed. Empty when the copy can no longer be undone"""

    user = orm.relationship("User", back_populates="mealplan_copies")

    @auto_init()
    def __init__(self, **_) -> None:
        pass
EOF
python3 - <<'EOF'
import re
def sub(p, old, new, count=1):
    s = open(p).read()
    assert s.count(old) >= 1, (p, old)
    open(p, "w").write(s.replace(old, new, count))

p = "mealie/db/models/household/__init__.py"
sub(p, "from .preferences", "from .mealplan_copy import GroupMealPlanCopy\nfrom .preferences")
sub(p, '    "GroupMealPlan",\n', '    "GroupMealPlan",\n    "GroupMealPlanCopy",\n')

p = "mealie/db/models/users/users.py"
sub(p, "    from ..household.mealplan import GroupMealPlan\n", "    from ..household.mealplan import GroupMealPlan\n    from ..household.mealplan_copy import GroupMealPlanCopy\n")
sub(p, "    shopping_lists: Mapped[list[ShoppingList]]", '    mealplan_copies: Mapped[list[GroupMealPlanCopy]] = orm.relationship("GroupMealPlanCopy", **sp_args)\n    shopping_lists: Mapped[list[ShoppingList]]')

p = "mealie/services/backups_v2/alchemy_exporter.py"
sub(p, '        "tokens_valid_after",\n', '        "tokens_valid_after",\n        "undone_at",\n')

p = "mealie/core/exceptions.py"
sub(p, "class OpenAIServiceError", '''class MealPlanCopyNotOwned(Exception):
    """
    This exception is raised when a user tries to undo a meal plan copy made by someone else in the household.
    """

    pass


class MealPlanCopyAlreadyUndone(Exception):
    """
    This exception is raised when a meal plan copy has already been undone.
    """

    pass


class MealPlanCopyExpired(Exception):
    """
    This exception is raised when a meal plan copy is too old to be undone.
    """

    pass


cl
... [21094 more characters]
````
<details><summary>result, 1407 chars</summary>

````
mealie/db/migration_types.py
mealie/alembic/versions/2026-05-18-16.27.05_2187537c52b8_add_table_for_ai_providers.py:207:        sa.Column("settings_id", mealie.db.migration_types.GUID(), nullable=False),
mealie/alembic/versions/2026-05-18-16.27.05_2187537c52b8_add_table_for_ai_providers.py:229:        sa.Column("provider_id", mealie.db.migration_types.GUID(), nullable=False),
mealie/alembic/versions/2026-05-18-16.27.05_2187537c52b8_add_table_for_ai_providers.py:247:        sa.Column("provider_id", mealie.db.migration_types.GUID(), nullable=False),
9:import hashlib
10:from pathlib import Path
12:import sqlalchemy as sa
13:from alembic import op
14:from pydantic_settings import BaseSettings, SettingsConfigDict
16:import mealie.db.migration_types
17:from mealie.core.config import ENV
18:from mealie.core.root_logger import get_logger
19:from mealie.core.settings.settings import get_secrets_dir
20:from mealie.db.models._model_utils.guid import GUID
140-        "mealplan-range-entry-updated": "Meal plan entry updated for {date} to {end_date} for {entry_type}",
141-        "mealplan-range-entry-deleted": "Meal plan entry deleted for {date} to {end_date} for {entry_type}",
142:        "mealplan-entries-copied": "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}"
143-    },
144-    "datetime": {
145-        "year": "year|years",
````
</details>

**15. Bash** 
````
python3 - <<'EOF'
p = "mealie/repos/repository_meals.py"
s = open(p).read()
old = "            # not set by the model's initializer\n            entry.created_at = snapshot.created_at\n"
assert old in s
open(p, "w").write(s.replace(old, ""))
p = "mealie/lang/messages/en-US.json"
s = open(p).read()
old = 'for {date} to {end_date}"\n    },\n    "datetime"'
assert old in s
open(p, "w").write(s.replace(old, 'for {date} to {end_date}",\n        "mealplan-entries-copy-undone": "{count} copied meal plan entry removed for {date} to {end_date} | {count} copied meal plan entries removed for {date} to {end_date}"\n    },\n    "datetime"'))
p = "tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
s = open(p).read()
def sub(old, new):
    global s
    assert old in s, old
    s = s.replace(old, new, 1)

sub('''    assert set(body) == {"created", "skippedDays"}
    assert body["skippedDays"] == []
''', '''    assert set(body) == {"copyId", "created", "skipped"}
    assert body["skipped"] == []
''')
sub('''    assert empty == {"created": [], "skippedDays": []}
''', '''    assert (empty["created"], empty["skipped"]) == ([], [])
    assert undo_copy(api_client, unique_user, empty["copyId"]).json() == {"removed": [], "restored": []}
''')
# replace
sub('''    assert body["skippedDays"] == []
    entries = get_entries(api_client, unique_user, day(target, -1), day(target, 2))
    assert [(entry["date"], entry["title"]) for entry in entries] == [
        (day(target, -1).isoformat(), "week before"),
        (target.isoformat(), "copy"),
        (day(target, 2).isoformat(), "after"),
    ]

    # the target days are cleared even when there is nothing to copy
    empty = date(2104, 8, 1)
    body = copy_entries(api_client, unique_user, empty, empty, target, "replace")
    assert body["created"] == []
    assert titles(get_entries(api_client, unique_user, target, target), target) == []
''', '''    assert body["skipped"] == []
    entries = get_entries(api_client, unique_user, day(target, -1), day(target, 2))
    assert [(entry["date"], entry["title"]) for entry in entries] == [
        (day(target, -1).isoformat(), "week before"),
        (target.isoformat(), "copy"),
        (day(target, 1).isoformat(), "old 2"),
        (day(target, 1).isoformat(), "old week"),
        (day(target, 2).isoformat(), "after"),
    ]

    # days which receive nothing stay as they are
    empty = date(2104, 8, 1)
    body = copy_entries(api_client, unique_user, empty, empty, target, "replace")
    assert body["created"] == []
    assert titles(get_entries(api_client, unique_user, target, target), target) == ["copy"]
''')
sub('''    assert body["skippedDays"] == [target.isoformat(), day(target, 2).isoformat()]
''', '''    # the third source day is empty, so nothing is listed for the third target day
    assert body["skipped"] == [{"date": target.isoformat(), "entryType": "breakfast"}]
''')
sub('''    assert body["skippedDays"] == []

    # ...and''', '''    assert body[
... [16124 more characters]
````
<details><summary>result, 1876 chars</summary>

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
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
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
 M mealie/services/scheduler/tasks/__init__.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
?? mealie/alembic/versions/2026-12-22-00.00.00_b7d4e2f19c60_add_meal_plan_copies.py
?? mealie/db/models/household/mealplan_copy.py
?? mealie/services/scheduler/tasks/purge_meal_plan_copies.py
````
</details>

**16. Bash** 
````
uv run --frozen ruff format . | tail -3; git status --short; git diff --stat; timeout 600 uv run --frozen python dev/code-generation/main.py 2>&1 | head -30; grep -n "json2ts\|def generate_typescript_types" -A12 dev/code-generation/gen_ts_types.py | head -60
````
<details><summary>result, 6247 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
783 files left unchanged
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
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
 M mealie/services/scheduler/tasks/__init__.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
?? mealie/alembic/versions/2026-12-22-00.00.00_b7d4e2f19c60_add_meal_plan_copies.py
?? mealie/db/models/household/mealplan_copy.py
?? mealie/services/scheduler/tasks/purge_meal_plan_copies.py
 mealie/app.py                                      |   1 +
 mealie/core/exceptions.py                          |  24 ++
 mealie/db/models/household/__init__.py             |   2 +
 mealie/db/models/users/users.py                    |   2 +
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_meals.py                   | 225 ++++++++++++--
 mealie/routes/households/controller_mealplan.py    |  56 +++-
 mealie/schema/_mealie/__init__.py                  |   8 +-
 mealie/schema/admin/__init__.py                    |  16 +-
 mealie/schema/group/__init__.py                    |  12 +-
 mealie/schema/household/__init__.py                |  50 ++--
 mealie/schema/meal_plan/__init__.py                |  10 +
 mealie/schema/meal_plan/new_meal.py                |  44 ++-
 mealie/schema/openai/__init__.py                   |   4 +-
 mealie/schema/recipe/__init__.py                   |  76 ++---
 mealie/schema/response/__init__.py                 |  16 +-
 mealie/schema/user/__init__.py                     |  14 +-
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 mealie/services/scheduler/tasks/__init__.py        |   2 +
 .../test_group_mealplan_copy.py                    | 326 ++++++++++++++++++++-
 20 files changed, 754 insertions(+), 138 deletions(-)
warning: The `UV_NATIVE_TLS` environment variable is 
... [3747 more characters]
````
</details>

**17. Bash** 
````
git diff mealie/schema/user/__init__.py mealie/schema/meal_plan/__init__.py; uv run --frozen python -c "import mealie.schema.user" 2>&1 | tail -5
````
<details><summary>result, 2454 chars</summary>

````
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 2af28d8..4971123 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -4,11 +4,16 @@ from .new_meal import (
     PlanEntryCopyCreate,
     PlanEntryCopyMode,
     PlanEntryCopyOut,
+    PlanEntryCopySkipped,
+    PlanEntryCopySnapshot,
+    PlanEntryCopyUndoOut,
     PlanEntryCreate,
     PlanEntryOut,
     PlanEntryPagination,
+    PlanEntryRemovedSnapshot,
     PlanEntryReorderUpdate,
     PlanEntrySave,
+    PlanEntrySnapshot,
     PlanEntryType,
     PlanEntryUpdate,
     RandomPlanEntryCreate,
@@ -25,11 +30,16 @@ __all__ = [
     "PlanEntryCopyCreate",
     "PlanEntryCopyMode",
     "PlanEntryCopyOut",
+    "PlanEntryCopySkipped",
+    "PlanEntryCopySnapshot",
+    "PlanEntryCopyUndoOut",
     "PlanEntryCreate",
     "PlanEntryOut",
     "PlanEntryPagination",
+    "PlanEntryRemovedSnapshot",
     "PlanEntryReorderUpdate",
     "PlanEntrySave",
+    "PlanEntrySnapshot",
     "PlanEntryType",
     "PlanEntryUpdate",
     "RandomPlanEntryCreate",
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
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
````
</details>

**18. Bash** 
````
git checkout mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py mealie/schema/meal_plan/__init__.py && python3 - <<'EOF'
p = "mealie/schema/meal_plan/new_meal.py"
s = open(p).read()
a = s.index("class PlanEntrySnapshot(MealieModel):")
b = s.index("class PlanEntryPagination")
models = s[a:b]
s = s[:a] + s[b:]
open(p, "w").write(s)
open("mealie/repos/_meal_plan_copy_snapshot.py", "w").write('''"""What is saved about a meal plan copy so that it can be undone. Not part of the API"""

import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


''' + models.replace("(MealieModel)", "(BaseModel)").replace("date: date\n", "date: datetime.date\n").rstrip() + "\n")
p = "mealie/repos/repository_meals.py"
s = open(p).read()
for n in ["    PlanEntryCopySnapshot,\n", "    PlanEntryRemovedSnapshot,\n", "    PlanEntrySnapshot,\n"]:
    s = s.replace(n, "")
s = s.replace("from .repository_generic import HouseholdRepositoryGeneric\n", "from ._meal_plan_copy_snapshot import PlanEntryCopySnapshot, PlanEntryRemovedSnapshot, PlanEntrySnapshot\nfrom .repository_generic import HouseholdRepositoryGeneric\n")
open(p, "w").write(s)
p = "mealie/schema/meal_plan/__init__.py"
s = open(p).read()
for n in ["PlanEntryCopySkipped", "PlanEntryCopyUndoOut"]:
    prev = "PlanEntryCopyOut" if n == "PlanEntryCopySkipped" else "PlanEntryCopySkipped"
    s = s.replace(f"    {prev},\n", f"    {prev},\n    {n},\n").replace(f'    "{prev}",\n', f'    "{prev}",\n    "{n}",\n')
open(p, "w").write(s)
EOF
git diff --stat mealie/schema; mkdir -p .tmp-tools && (cd .tmp-tools && timeout 200 npm install --no-audit --no-fund json-schema-to-typescript@16.0.0 2>&1 | tail -3); (cd frontend && timeout 400 pnpm install --frozen-lockfile 2>&1 | tail -15); git status --short
````
<details><summary>result, 1103 chars</summary>

````
Updated 9 paths from the index
 mealie/schema/meal_plan/__init__.py |  4 ++++
 mealie/schema/meal_plan/new_meal.py | 15 ++++++++++++++-
 2 files changed, 18 insertions(+), 1 deletion(-)

added 15 packages in 995ms
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Already up to date
Done in 427ms using pnpm v11.28.12
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/scheduler/tasks/__init__.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
?? .tmp-tools/
?? mealie/alembic/versions/2026-12-22-00.00.00_b7d4e2f19c60_add_meal_plan_copies.py
?? mealie/db/models/household/mealplan_copy.py
?? mealie/repos/_meal_plan_copy_snapshot.py
?? mealie/services/scheduler/tasks/purge_meal_plan_copies.py
````
</details>

**19. Bash** 
````
ls frontend/node_modules | head; ls frontend/node_modules/.bin 2>/dev/null | grep -E "eslint|prettier|vue-tsc"; export PATH="$PWD/.tmp-tools/node_modules/.bin:$PATH"; PRODUCTION=false timeout 600 uv run --frozen python -c "
import sys; sys.path.insert(0,'dev/code-generation')
import gen_ts_types; gen_ts_types.main()
" 2>&1 | tail -20; git status --short; git diff --stat frontend
````
<details><summary>result, 2740 chars</summary>

````
@mdi
@nuxt
@nuxtjs
@stylistic
@types
@vite-pwa
@vitejs
@vitest
@vue
@vueuse
eslint
eslint-config-prettier
prettier
    import gen_ts_types; gen_ts_types.main()
                         ~~~~~~~~~~~~~~~~~^^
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
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/scheduler/tasks/__init__.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
?? .tmp-tools/
?? mealie/alembic/versions/2026-12-22-00.00.00_b7d4e2f19c60_add_meal_plan_copies.py
?? mealie/db/models/household/mealplan_copy.py
?? mealie/repos/_meal_plan_copy_snapshot.py

... [240 more characters]
````
</details>

**20. Bash** 
````
git diff frontend; cd frontend && timeout 300 pnpm lint app/lib/api/types/meal-plan.ts app/lib/api/types/analytics.ts 2>&1 | tail -20; timeout 300 ./node_modules/.bin/eslint app/lib/api/types/meal-plan.ts app/lib/api/types/analytics.ts 2>&1 | tail
````
<details><summary>result, 4067 chars</summary>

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
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 6272589..f3d9a94 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -5,6 +5,7 @@
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
 */
 
+export type PlanEntryCopyMode = "append" | "replace" | "skip";
 export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
 export type PlanRulesDay = "monday" | "tuesday" | "wednesday" | "thursday" | "friday" | "saturday" | "sunday" | "unset";
 export type PlanRulesType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert" | "unset";
@@ -16,14 +17,16 @@ export interface MealPlanICalTokenOut {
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
+  copyId: string;
+  created: PlanEntryOut[];
+  skipped: PlanEntryCopySkipped[];
 }
 export interface PlanEntryOut {
   date: string;
@@ -91,6 +94,23 @@ export interface ToolOut {
   recipeCount: number;
   householdsWithTool: string[];
 }
+export interface PlanEntryCopySkipped {
+  date: string;
+  entryType: PlanEntryType;
+}
+export interface PlanEntryCopyUndoOut {
+  removed: PlanEntryOut[];
+  restored: PlanEntryOut[];
+}
+export interface PlanEntryCreate {
+  date: string;
+  endDate?: string | null;
+  entryType?: PlanEntryType;
+  title?: string;
+  text?: string;
+  recipeId?: string | null;
+  recipeScale?: number;
+}
 export interface PlanEntryReorderUpdate {
   date: string;
   endDate?: string | null;
$ node eslint-rules/check-security-rules.mjs
node:internal/modules/esm/reso
... [1567 more characters]
````
</details>

**21. Bash** 
````
cd /work/mealie && git checkout frontend/app/lib/api/types/analytics.ts && cd frontend && timeout 500 pnpm exec nuxt prepare 2>&1 | tail -8; timeout 300 pnpm exec eslint --max-warnings=0 app/lib/api/types/meal-plan.ts 2>&1 | tail -8; timeout 300 pnpm exec vue-tsc --version 2>&1 | tail -3; cd /work/mealie; rm -rf .tmp-tools; git status --short
````
<details><summary>result, 1532 chars</summary>

````
Updated 1 path from the index
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12

 ERROR  (node:725) [MODULE_TYPELESS_PACKAGE_JSON] Warning: Module type of file:///work/mealie/frontend/nuxt.config.ts?_1 is not specified and it doesn't parse as CommonJS.
Reparsing as ES module because module syntax was detected. This incurs a performance overhead.
To eliminate this warning, add "type": "module" to /work/mealie/frontend/package.json.
(Use node --trace-warnings ... to show where the warning was created)

* Types generated in .nuxt.
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
[ERR_PNPM_RECURSIVE_EXEC_FIRST_FAIL] Command "vue-tsc" not found

Did you mean "pnpm exec tsc"?
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/scheduler/tasks/__init__.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
?? mealie/alembic/versions/2026-12-22-00.00.00_b7d4e2f19c60_add_meal_plan_copies.py
?? mealie/db/models/household/mealplan_copy.py
?? mealie/repos/_meal_plan_copy_snapshot.py
?? mealie/services/scheduler/tasks/purge_meal_plan_copies.py
````
</details>

ESLint passes on the generated types. Next I'll regenerate the test route helpers and run the tests and checks.


**22. Bash** 
````
ls dev/code-generation; export PRODUCTION=false; uv run --frozen python -c "
import sys; sys.path.insert(0,'dev/code-generation')
import gen_py_pytest_routes as g; g.main()
" 2>&1 | tail; git diff --stat tests/utils
````
<details><summary>result, 550 chars</summary>

````
gen_py_pytest_data_paths.py
gen_py_pytest_routes.py
gen_py_schema_exports.py
gen_ts_locales.py
gen_ts_types.py
gen_ts_unit_systems.py
main.py
templates
unit_systems.py
utils
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[12/22/26 17:03:41] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
 tests/utils/api_routes/__init__.py | 5 +++++
 1 file changed, 5 insertions(+)
````
</details>

**23. Bash** 
````
export PRODUCTION=false; timeout 580 uv run --frozen pytest -q -n 3 --dist loadfile tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/unit_tests/test_exceptions.py 2>&1 | tail -40; uv run --frozen ruff format . | tail -3; uv run --frozen ruff check . | tail; timeout 500 uv run --frozen mypy mealie | tail -15; which semgrep; uv run --frozen semgrep --version 2>&1 | tail -2
````
<details><summary>result, 5779 chars</summary>

````
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-22T17:03:59: Running new model migration (migrate_recipe_last_made_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-22T17:03:59: Running new model migration (migrate_foods_on_hand_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-22T17:03:59: Running new model migration (migrate_tools_on_hand_to_household)
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-22T17:03:59: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-22T17:03:59: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-22T17:03:59: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|
... [3279 more characters]
````
</details>

**24. Bash** 
````
python3 - <<'EOF'
p="mealie/repos/repository_meals.py"
s=open(p).read()
old="affected_lists = {(e.date, e.end_date is not None) for e in [*unchanged, *snapshot.removed]}"
assert old in s
s=s.replace(old,"affected_lists = {(e.date, e.end_date is not None) for e in unchanged}\n            affected_lists |= {(s.date, s.end_date is not None) for s in snapshot.removed}")
open(p,"w").write(s)
EOF
export PRODUCTION=false; uv run --frozen mypy mealie 2>&1 | tail -3; uv run --frozen ruff check . | tail -3; uv run --frozen ruff format --check . | tail -2; timeout 580 uv run --frozen pytest -q -p no:logging -n 3 --dist loadfile tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/unit_tests/test_exceptions.py > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR )|passed|failed|^E " /tmp/pt.log | head -40
````
<details><summary>result, 1797 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
784 files already formatted
1
E       AssertionError: assert 1 < 0
E        +  where 1 = <built-in method index of list object at 0x7f1711653f80>('b')
E        +    where <built-in method index of list object at 0x7f1711653f80> = ['c', 'b', 'later'].index
E        +      where ['c', 'b', 'later'] = titles([{'date': '2123-04-01', 'endDate': None, 'entryType': 'lunch', 'title': 'c', ...}, {'date': '2123-04-01', 'endDate': N...: 'dinner', 'title': 'b', ...}, {'date': '2123-04-01', 'endDate': None, 'entryType': 'dessert', 'title': 'later', ...}], datetime.date(2123, 4, 1))
E        +  and   0 = <built-in method index of list object at 0x7f171163ba80>('c')
E        +    where <built-in method index of list object at 0x7f171163ba80> = ['c', 'b', 'later'].index
E        +      where ['c', 'b', 'later'] = titles([{'date': '2123-04-01', 'endDate': None, 'entryType': 'lunch', 'title': 'c', ...}, {'date': '2123-04-01', 'endDate': N...: 'dinner', 'title': 'b', ...}, {'date': '2123-04-01', 'endDate': None, 'entryType': 'dessert', 'title': 'later', ...}], datetime.date(2123, 4, 1))
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_copy_restores_around_later_changes
[This command modified 1 file you've previously read: mealie/repos/repository_meals.py. Call Read before editing.]
````
</details>

That failure is a mistake in my test: a lunch is created above a dinner, so the original order was a, c, b. The code's result is correct.


**25. Bash** 
````
python3 - <<'EOF'
p="tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
s=open(p).read()
a=s.index('    order = titles(get_entries(api_client, unique_user, target, target), target)\n')
s=s[:a]+s[a:].replace('    order = titles(get_entries(api_client, unique_user, target, target), target)\n','',1)
a=s.index('def test_undo_copy_restores_around_later_changes'); b=s.index('def test_undo_copies_in_turn')
block=s[a:b]
i=block.index('    entries = get_entries(api_client, unique_user, target, target)\n    assert [title')
block=block[:i]+'''    entries = get_entries(api_client, unique_user, target, target)
    # "b" was below "c", as a new dinner goes after a lunch
    assert titles(entries, target) == ["c", "b", "later"]
    assert [entry["position"] for entry in entries] == [0, 1, 2]


'''
s=s[:a]+block+s[b:]
open(p,"w").write(s)
EOF
export PRODUCTION=false; uv run --frozen ruff format --check . 2>&1| tail -1; uv run --frozen ruff check . 2>&1 | tail -1; timeout 580 uv run --frozen pytest -p no:logging -n 3 --dist loadfile tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/unit_tests/test_exceptions.py > /tmp/pt.log 2>&1; echo $?; grep -E "^FAILED|^ERROR |[0-9]+ passed" /tmp/pt.log | tail -20
````
<details><summary>result, 224 chars</summary>

````
784 files already formatted
All checks passed!
0
445 passed in 40.38s
[This command modified 1 file you've previously read: tests/integration_tests/user_household_tests/test_group_mealplan_copy.py. Call Read before editing.]
````
</details>

All 445 selected tests pass. Last, I'll check that the migration matches the model and try to run the semgrep rules.


**26. Bash** 
````
export PRODUCTION=false; cat > /tmp/cmp.py <<'EOF'
from alembic.autogenerate import compare_metadata
from alembic.migration import MigrationContext
from mealie.db.db_setup import engine
from mealie.db.init_db import main
from mealie.db.models._model_base import SqlAlchemyBase
import mealie.db.models  # noqa
main()
with engine.connect() as c:
    print([d for d in compare_metadata(MigrationContext.configure(c), SqlAlchemyBase.metadata) if "meal_plan_cop" in str(d)])
EOF
mkdir -p .tmp-db && TESTING=true DATA_DIR=$PWD/.tmp-db PYTHONPATH=$PWD uv run --frozen python /tmp/cmp.py 2>&1 | tail -2; rm -rf .tmp-db; (timeout 300 uvx --python 3.12 --with setuptools semgrep@1.189.0 scan --error --metrics off --config .semgrep mealie 2>&1 | tail -20); git status --short
````
<details><summary>result, 1546 chars</summary>

````
[INFO|types|L121] 2026-12-22T17:06:56: Detected type change from VARCHAR(length=6) to Enum('MEALIE', 'LDAP', 'OIDC', 'REVERSE_PROXY', name='authmethod') on 'users.auth_method'
[]
               
               
┌─────────────┐
│ Scan Status │
└─────────────┘
  Scanning 638 files tracked by git with 5 Code rules:
  Scanning 494 files with 5 python rules.
                
                
┌──────────────┐
│ Scan Summary │
└──────────────┘
✅ Scan completed successfully.
 • Findings: 0 (0 blocking)
 • Rules run: 5
 • Targets scanned: 494
 • Parsed lines: ~100.0%
 • Scan was limited to files tracked by git
 • For a detailed list of skipped files and lines, run semgrep with the --verbose flag
Ran 5 rules on 494 files: 0 findings.
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/scheduler/tasks/__init__.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-22-00.00.00_b7d4e2f19c60_add_meal_plan_copies.py
?? mealie/db/models/household/mealplan_copy.py
?? mealie/repos/_meal_plan_copy_snapshot.py
?? mealie/services/scheduler/tasks/purge_meal_plan_copies.py
````
</details>

**27. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Schema export generator** (major). Tried: `uv run --frozen python dev/code-generation/main.py` (the `mise run dev:generate` task). Happened: it reordered nine `mealie/schema/*/__init__.py` files, and `import mealie.schema.user` then appeared to fail (my check also lacked `PRODUCTION`, so I did not confirm the cause). Wanted: a change to the meal plan exports only. Did: restored the files from git and added the new exports to `meal_plan/__init__.py` by hand.
- **TypeScript generation** (minor). Tried: the same generator. Happened: `json2ts` was not installed, and the `pnpm lint --fix` step failed because `frontend/.nuxt` did not exist. Wanted: generated and linted types. Did: installed `json-schema-to-typescript@16.0.0` in a temporary folder in the repository (removed after), ran `nuxt prepare`, ran eslint on the generated file. Reverted a header-only change that the unlinted output made to `analytics.ts`. pnpm is 11, the project asks for 12.30.
- **`PRODUCTION` not set** (minor). Without the `mise.toml` environment, direct commands fail with a settings validation error. Set `PRODUCTION=false`.
- **semgrep** (minor). Not installed. Ran the pinned version with `uvx`. It only scans files that git tracks, so I ran it again after the commit.
- **Guess: what "changed since the copy" means** (minor). Date, week/day, meal type, title, text, recipe or scale differ. A new position in the same day does not count, because other edits move positions too.
EOF
git add -A && git commit -q -F - <<'EOF'
feat!: copy the meal plan meal by meal, and undo a copy

`skip` and `replace` now compare meals: a date, a meal type, and day or week.

BREAKING CHANGE: The copy response replaces `skippedDays` with `skipped`.
`skipped` is a list of `{date, entryType}`.

The copy response now contains `copyId`.
`POST /api/households/mealplans/copy/{copyId}/undo` removes the entries that the copy created.
It restores the entries that `replace` removed.
It keeps entries that a person changed after the copy.

A new table, `group_meal_plan_copies`, stores the data for the undo.
A daily task deletes this data after 24 hours.

Release notes: You can undo a meal plan copy for 24 hours.
`skip` and `replace` now apply to each meal type, not to the full day.
EOF
git status --short; (timeout 300 uvx --python 3.12 --with setuptools semgrep@1.189.0 scan --error --metrics off --config .semgrep mealie 2>&1 | grep -E "Ran |Findings"); git log --oneline | head -2
````
<details><summary>result, 152 chars</summary>

````
 • Findings: 0 (0 blocking)
Ran 5 rules on 494 files: 0 findings.
52c1392 feat!: copy the meal plan meal by meal, and undo a copy
9fbff69 Initial commit
````
</details>

Copying now works meal by meal, and a copy can be undone for 24 hours. It's committed as one commit, `52c1392`.

**What changed for API clients**
- `skip` and `replace` now compare date, meal type, and day or week entry.
- The copy response has a new `copyId`, and `skipped` replaces `skippedDays`. This breaks existing clients, so the commit is marked `feat!`.
- `POST /api/households/mealplans/copy/{copyId}/undo` returns `removed` and `restored`, with the status codes you listed.
- There's a new table and migration, and a daily task that clears the saved undo data after 24 hours.

**Decisions I made for you**
- **What counts as "changed":** the date, day or week, meal type, title, text, recipe or scale differ from what was copied. Reordering within a day doesn't count, and neither does a change that was later reverted.
- **Order after copying:** copies still go after what's already on the day, even with `replace`. A replaced breakfast can therefore end up below a kept dinner.
- **Skipped week meals:** they appear in `skipped` under the week's first day, looking the same as a day meal.
- **Deleted recipes:** undo doesn't bring back a replaced entry whose recipe has since been deleted.
- **Departed authors:** if a replaced entry's author has left the household or been deleted, it comes back under the person undoing.
- **Notifications:** undo sends one "deleted" notification when it removes copies. Restored entries aren't announced.

**Checks**

| Check | Result |
|---|---|
| pytest (meal plan, migrations, backups, repositories, route permissions, OpenAPI, exceptions) | 445 passed |
| ruff format and lint | clean |
| mypy | no issues |
| semgrep | 0 findings |
| eslint on the generated `meal-plan.ts` | clean |

I didn't run the full test suite, the frontend tests or anything against PostgreSQL. Try the migration and undo on PostgreSQL before release.

The repository's code generator also rewrote unrelated `__init__.py` files. I restored those and added the meal plan exports by hand, so check that before anyone next runs `mise run dev:generate`. That and the other snags are in `/work/handoff/worklog.md`.
