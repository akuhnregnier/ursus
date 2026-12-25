# 1 / s5


**1. Bash** 
````
cat docs/product.md && git log --oneline | head -5 && git status --short && ls docs /work/handoff; ls mealie/routes/households mealie/schema/meal_plan mealie/services mealie/repos mealie/db/models/household mealie/alembic/versions | head -150
````
<details><summary>result, 26871 chars</summary>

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
- the `suggested` flag (default `false`), which makes it a [suggestion](#suggestions)
- the `bought` flag, which [shopping](#shopping-for-the-plan) sets

A day entry has no end date. A week entry has an end date exactly 6 days after its date. No other length exists.

The recipe can belong to any household of the group, but never to another group. A request that adds or changes an entry with a recipe of another group gets a 404.

### Ownership and access

An entry belongs to the user who made it, and through that user to a household. The plan of a household is the entries of its users. A change to an entry never changes its user. Every member of the household can read, add and suggest entries of the plan. Nobody outside the household can, apart from reads through the calendar feed.

A member with the permission to manage the household can change, move, remove and restore every entry. Other members can do this only with their own entries, in whichever way they do it: a chan
... [24371 more characters]
````
</details>

**2. Bash** 
````
grep -rniE "meal.?plan" mealie --include=*.py -l | grep -v alembic/versions; cat CONTRIBUTING.md | head -150
````
<details><summary>result, 7124 chars</summary>

````
mealie/routes/recipe/recipe_crud_routes.py
mealie/routes/households/controller_mealplan_ical.py
mealie/routes/households/__init__.py
mealie/routes/households/controller_mealplan_rules.py
mealie/routes/households/controller_mealplan.py
mealie/routes/spa/manifest.py
mealie/routes/handlers.py
mealie/routes/_base/mixins.py
mealie/routes/users/crud.py
mealie/schema/household/webhook.py
mealie/schema/household/group_events.py
mealie/schema/meal_plan/plan_rules.py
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
mealie/repos/meal_plan_closing.py
mealie/repos/meal_plan_bin.py
mealie/repos/repository_meal_plan_rules.py
mealie/app.py
mealie/services/household_services/mealplan_shopping_service.py
mealie/services/household_services/mealplan_ical_service.py
mealie/services/backups_v2/alchemy_exporter.py
mealie/services/scheduler/tasks/post_webhooks.py
mealie/services/scheduler/tasks/create_timeline_events.py
mealie/services/scheduler/tasks/__init__.py
mealie/services/event_bus_service/event_bus_listeners.py
mealie/services/event_bus_service/event_types.py
mealie/core/exceptions.py
# Contributing to Mealie

[Please Join the Discord](https://discord.gg/QuStdQGSGK). We are building a community of developers working on the project.

## We Develop with GitHub
We use GitHub to host code, to track issues and feature requests, as well as accept pull requests.

## We Use [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow), So All Code Changes Happen Through Pull Requests
Pull requests are the best way to propose changes to the codebase (we use [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow)). We actively welcome your pull requests:

1. Fork the repo and create your branch from `mealie-next`.
2. Checkout the Discord, the PRs page, or the Projects page to get an idea of what's already being worked on.
3. If you're interested on working on major changes please get in touch 
... [4624 more characters]
````
</details>

**3. Bash** 
````
cat mealie/routes/households/controller_mealplan.py mealie/routes/households/__init__.py mealie/repos/repository_meals.py mealie/repos/meal_plan_bin.py mealie/repos/meal_plan_closing.py
````
<details><summary>result, 2182 chars</summary>

````
<persisted-output>
Output too large (45.9KB). Full output saved to: /root/.claude/projects/-work-mealie/5b23f2b8-d96f-4693-a3bf-bcd84f356883/tool-results/bz5yg4fuq.txt

Preview (start and end):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import (
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanEntryNotSuggested,
    mealie_registered_exceptions,
)
from mealie.repos.all_repositories import get_repositories
from mealie.repos.meal_plan_closing import get_closed_until
[… 44KB omitted …]
            update_at=GroupMealPlan.update_at,
        )
    )
    session.expire(user, ["mealplans"])
"""Checks that nothing changes on the closed days of a meal plan"""

from datetime import date

from pydantic import UUID4
from sqlalchemy import ColumnElement, select
from sqlalchemy.orm import Session

from mealie.core.exceptions import MealPlanDayClosed
from mealie.db.models.household import GroupMealPlan, HouseholdPreferencesModel
from mealie.db.models.users.users import User


def get_closed_until(session: Session, household_id: UUID4) -> date | None:
    stmt = select(HouseholdPreferencesModel.mealplan_closed_until).where(
        HouseholdPreferencesModel.household_id == household_id
    )
    return session.scalar(stmt)


def require_no_closed_meals(session: Session, criteria: ColumnElement[bool]) -> None:
    """
    For changes from outside the meal plan that take planned meals with them: raises if one of the planned
    meals that match `criteria` is on a closed day of its household. Suggestions don't count.
    """
    stmt = (
        select(GroupMealPlan.id)
        .join(User, GroupMealPlan.user_id == User.id)
        .join(HouseholdPreferencesModel, HouseholdPreferencesModel.household_id == User.household_id)
        .where(
            criteria, GroupMealPlan.is_planned(), GroupMealPlan.date <= HouseholdPreferencesModel.mealplan_closed_until
        )
        .limit(1)
    )
    if session.scalar(stmt) is not None:
        raise MealPlanDayClosed
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/schema/meal_plan/new_meal.py mealie/db/models/household/mealplan.py mealie/db/models/household/__init__.py; cat mealie/alembic/versions/2026-12-25-21*; grep -n "mealplan\|MealPlan\|Meal\b\|group_meal\|closed" mealie/db/models/household/household.py mealie/db/models/users/users.py mealie/db/models/recipe/recipe.py mealie/repos/repository_factory.py mealie/repos/repository_users.py mealie/repos/repository_recipes.py mealie/repos/repository_household.py
````
<details><summary>result, 16612 chars</summary>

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


MAX_PLAN_RANGE_DAYS = 31
"""The most days, both ends included, a request that works on a stretch of the plan can cover"""


def validate_plan_range(start_date: date, end_date: date) -> None:
    length = end_date - start_date
    if length < timedelta(0):
        raise ValueError("`end_date` must not be before `start_date`")
    if length >= timedelta(days=MAX_PLAN_RANGE_DAYS):
        raise ValueError(f"a request covers at most {MAX_PLAN_RANGE_DAYS} days")


class PlanEntryCopyMode(StrEnum):
    """What a copy does with entries already on the target days"""

    append = "append"
    replace = "replace"  # type: ignore[assignment]  # shadows `str.replac
... [14112 more characters]
````
</details>

**5. Bash** 
````
cat mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 18911 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import (
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanEntryNotSuggested,
    mealie_registered_exceptions,
)
from mealie.repos.all_repositories import get_repositories
from mealie.repos.meal_plan_closing import get_closed_until
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, forbidden, has_permission, not_found, require
from mealie.routes.households.controller_shopping_lists import publish_list_item_events
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    PlanBinOut,
    PlanClearCreate,
    PlanClearOut,
    PlanClosedOut,
    PlanClosedUpdate,
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntryShoppingCreate,
    PlanEntryShoppingOut,
    PlanEntryType,
    PlanSummaryOut,
    RandomPlanEntryCreate,
    validate_plan_range,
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
from mealie.services.household_services.mealplan_shopping_service import MealPlanShoppingService
from mealie.services.household_services.shopping_lists import ShoppingListService
from mealie.services.query_filter.builder import QueryFilterBuilder

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "noti
... [16411 more characters]
````
</details>

**6. Bash** 
````
cat mealie/repos/repository_meals.py mealie/repos/meal_plan_bin.py
````
<details><summary>result, 25555 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import func, or_, select, update

from mealie.core.exceptions import (
    MealPlanDayClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanEntryNotSuggested,
)
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
    PlanSummaryOut,
    PlanSummaryRecipe,
)
from mealie.schema.response.pagination import PaginationBase, PaginationQuery

from .meal_plan_bin import set_removed
from .meal_plan_closing import get_closed_until
from .repository_generic import HouseholdRepositoryGeneric


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    def _query(self, override_schema=None, with_options=True):
        # everything the generic repository reads or changes leaves the bin out
        return super()._query(override_schema, with_options).where(GroupMealPlan.removed_at.is_(None))

    def page_entries(
        self, pagination: PaginationQuery, *, include_suggestions: bool = False
    ) -> PaginationBase[PlanEntryOut]:
        extra_filter = None if include_suggestions else GroupMealPlan.is_planned()
        return self.page_all(pagination, extra_filter=extra_filter)

    def require_open(self, *dates: date) -> None:
        """Raises if one of the days is closed. A week entry belongs to the day its week starts"""
        if not self.household_id:
            raise Exception("household_id not set")

        closed_until = get_closed_until(self.session, self.household_id)
        if closed_until is not None and any(day <= closed_until for day in dates):
            raise MealPlanDayClosed

    def accept(self, item_id: int) -> PlanEntryOut:
        """Makes a suggestion a planned meal, which goes into its list by meal type like a new entry"""
        entry = self._query_one(match_value=item_id)
        if not entry.suggested:
            raise MealPlanEntryNotSuggested
        self.require_open(entry.date)

        try:
            entry.position = self._insert_position(entry.date, entry.end_date, entry.entry_type, exclude_id=entry.id)
            entry.suggested = False
            self.session.commit()
        except Exception:
            self.session.rollback()
 
... [23055 more characters]
````
</details>

**7. Bash** 
````
cat mealie/repos/repository_recipes.py | sed -n 170,240p; cat mealie/repos/repository_users.py; cat mealie/core/exceptions.py; cat mealie/routes/households/__init__.py; grep -n "mealplan\|MealPlan\|meal_plan" mealie/routes/handlers.py mealie/routes/_base/mixins.py mealie/services/backups_v2/alchemy_exporter.py mealie/repos/repository_factory.py mealie/services/event_bus_service/event_types.py
````
<details><summary>result, 16771 chars</summary>

````
            self.session.rollback()
            raise

        # remove the recipe
        try:
            bin_meals_of_recipe(self.session, recipe)
            self.session.delete(recipe)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        return recipe_as_model

    def delete(self, value, match_key: str | None = None) -> RecipeOut:
        match_key = match_key or self.primary_key
        recipe_in_db = self._query_one(value, match_key)
        require_no_closed_meals(self.session, GroupMealPlan.recipe_id == recipe_in_db.id)
        return self._delete_recipe(recipe_in_db)

    def delete_many(self, values: Iterable) -> list[RecipeOut]:
        query = self._query().filter(self.model.slug.in_(values)).filter_by(**self._filter_builder())
        recipes_in_db = self.session.execute(query).unique().scalars().all()
        results: list[RecipeOut] = []

        # before the first delete, so one recipe on a closed day keeps them all
        require_no_closed_meals(self.session, GroupMealPlan.recipe_id.in_([recipe.id for recipe in recipes_in_db]))

        # we create a delete statement for each row
        # we don't delete the whole query in one statement because postgres doesn't cascade correctly
        for recipe_in_db in recipes_in_db:
            results.append(self._delete_recipe(recipe_in_db))

        try:
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            raise e

        return results

    def update_image(self, slug: str, _: str | None = None) -> str:
        entry: RecipeModel = self._query_one(match_value=slug)
        entry.image = cache.new_key()
        self.session.commit()

        return entry.image

    def delete_image(self, slug: str, _: str | None = None):
        entry: RecipeModel = self._query_one(match_value=slug)
        entry.image = None
        self.session.commit()

    def count_uncategorized(self, count=True, override_schema=None):
        return self._count_attribute(
            attribute_name=RecipeModel.recipe_category,
            attr_match=None,
            count=count,
            override_schema=override_schema,
        )

    def count_untagged(self, count=True, override_schema=None):
        return self._count_attribute(
            attribute_name=RecipeModel.tags,
            attr_match=None,
            count=count,
            override_schema=override_schema,
        )

    de
... [14271 more characters]
````
</details>

**8. Bash** 
````
ls tests tests/integration_tests/user_household_tests tests/fixtures; ls tests/integration_tests/user_household_tests | grep -i meal; grep -rn "mealplan\|group_meal" tests/unit_tests tests/integration_tests/*migrat* tests/integration_tests/admin_tests 2>/dev/null | head -20; cat mealie/db/models/household/household.py; grep -rn "def delete.*household\|households.delete\|class RepositoryHousehold" -A3 mealie/repos/repository_household.py mealie/routes/admin/admin_management_households.py mealie/routes/admin/admin_management_groups.py
````
<details><summary>result, 8616 chars</summary>

````
tests:
__init__.py
conftest.py
data
e2e
fixtures
integration_tests
multitenant_tests
unit_tests
utils

tests/fixtures:
__init__.py
fixture_admin.py
fixture_database.py
fixture_multitenant.py
fixture_recipe.py
fixture_shopping_lists.py
fixture_users.py

tests/integration_tests/user_household_tests:
test_group_cookbooks.py
test_group_invitation.py
test_group_mealplan.py
test_group_mealplan_bin.py
test_group_mealplan_closing.py
test_group_mealplan_copy.py
test_group_mealplan_ical.py
test_group_mealplan_rules.py
test_group_mealplan_shopping.py
test_group_mealplan_suggestions.py
test_group_mealplan_summary.py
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
test_group_mealplan.py
test_group_mealplan_bin.py
test_group_mealplan_closing.py
test_group_mealplan_copy.py
test_group_mealplan_ical.py
test_group_mealplan_rules.py
test_group_mealplan_shopping.py
test_group_mealplan_suggestions.py
test_group_mealplan_summary.py
tests/unit_tests/test_meal_plan_recipe_scale_migration.py:14:    return {column["name"] for column in sa.inspect(connection).get_columns("group_meal_plans")}
tests/unit_tests/test_meal_plan_recipe_scale_migration.py:24:                sa.text("CREATE TABLE group_meal_plans (id INTEGER PRIMARY KEY, title VARCHAR NOT NULL)")
tests/unit_tests/test_meal_plan_recipe_scale_migration.py:27:                sa.text("INSERT INTO group_meal_plans (id, title) VALUES (1, 'planned before the upgrade')")
tests/unit_tests/test_meal_plan_recipe_scale_migration.py:37:                sa.text("INSERT INTO group_meal_plans (id, title) VALUES (2, 'planned after the upgrade')")
tests/unit_tests/test_meal_plan_recipe_scale_migration.py:40:                connection.execute(sa.text("SELECT recipe_scale FROM group_meal_plans ORDER BY id")).scalars().all()
tests/unit_tests/test_meal_plan_recipe_scale_migration.py:48:            assert connection.execute(sa.text("SELECT COUNT(*) FROM group_meal_plans")).scalar_one() == 2
tests/unit_tests/services_tests/test_mealplan_ical.py:8:from mealie.services.household_services.mealplan_ical_service import (
tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py:16:from mealie.db.models.household.mealplan import GroupMealPlanRules
tests/unit_tests/services_te
... [6116 more characters]
````
</details>

**9. Bash** 
````
cat mealie/routes/_base/mixins.py; cat mealie/routes/handlers.py; sed -n 1,140p tests/integration_tests/user_household_tests/test_group_mealplan_bin.py; grep -rn "households.delete\|def delete" mealie/routes/admin/admin_management_households.py mealie/routes/admin/admin_management_groups.py mealie/routes/groups/*.py mealie/services/group_services mealie/services/household_services/household_service.py 2>/dev/null; cat mealie/routes/_base/permissions.py
````
<details><summary>result, 15663 chars</summary>

````
import sqlite3
from collections.abc import Callable
from logging import Logger

import sqlalchemy.exc
from fastapi import HTTPException, status
from pydantic import UUID4, BaseModel

from mealie.core.config import get_app_settings
from mealie.core.exceptions import MealPlanDayClosed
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

        # has its own handler, the same for every route
        if isinstance(ex, MealPlanDayClosed):
            raise ex

        # Respond
        msg = self.get_exception_message(ex)

        if isinstance(ex, sqlalchemy.exc.
... [13163 more characters]
````
</details>

**10. Bash** 
````
cat mealie/schema/meal_plan/__init__.py; grep -n "mealplan" -B2 -A40 mealie/lang/messages/en-US.json | head -60; sed -n 140,215p mealie/services/backups_v2/alchemy_exporter.py; sed -n 225,260p mealie/services/backups_v2/alchemy_exporter.py; cat mealie/repos/repository_generic.py | sed -n 1,120p; grep -n "def create\b\|def create(\|def delete\|def _delete\|def page_all" -A25 mealie/repos/repository_generic.py | head -90; cat mealie/db/models/_model_base.py; ls dev/code-generation; grep -n "py:migrate\|dev:generate" -A12 mise.toml
````
<details><summary>result, 20285 chars</summary>

````
# This file is auto-generated by gen_schema_exports.py
from .mealplan_ical import MealPlanICalTokenOut
from .new_meal import (
    PlanBinOut,
    PlanClearCreate,
    PlanClearOut,
    PlanClosedOut,
    PlanClosedUpdate,
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryCreate,
    PlanEntryOut,
    PlanEntryPagination,
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntrySave,
    PlanEntryShoppingCreate,
    PlanEntryShoppingOut,
    PlanEntryType,
    PlanEntryUpdate,
    PlanSummaryOut,
    PlanSummaryRecipe,
    RandomPlanEntryCreate,
)
from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType

__all__ = [
    "PlanRulesCreate",
    "PlanRulesDay",
    "PlanRulesOut",
    "PlanRulesPagination",
    "PlanRulesSave",
    "PlanRulesType",
    "PlanBinOut",
    "PlanClearCreate",
    "PlanClearOut",
    "PlanClosedOut",
    "PlanClosedUpdate",
    "PlanEntryCopyCreate",
    "PlanEntryCopyMode",
    "PlanEntryCopyOut",
    "PlanEntryCreate",
    "PlanEntryOut",
    "PlanEntryPagination",
    "PlanEntryReorderOut",
    "PlanEntryReorderUpdate",
    "PlanEntrySave",
    "PlanEntryShoppingCreate",
    "PlanEntryShoppingOut",
    "PlanEntryType",
    "PlanEntryUpdate",
    "PlanSummaryOut",
    "PlanSummaryRecipe",
    "RandomPlanEntryCreate",
    "MealPlanICalTokenOut",
]
66-        }
67-    },
68:    "mealplan": {
69-        "day-closed": "This would change a closed day of a meal plan, and closed days can't be changed",
70-        "no-recipes-match-your-rules": "No recipes match your rules",
71-        "entry-not-found": "This meal is no longer in the meal plan",
72-        "entry-not-in-bin": "This meal is not in the bin",
73-        "not-your-entry": "Only someone who manages the household can change, move or remove other people's meals",
74-        "not-a-suggestion": "This meal is not a suggestion, so there is nothing to accept",
75-        "entries-changed": "The meal plan has changed. Refresh and try again",
76-        "shopping-list-not-found": "This shopping list no longer exists",
77-        "entry-type": {
78-            "breakfast": "breakfast",
79-            "lunch": "lunch",
80-            "dinner": "dinner",
81-            "side": "side",
82-            "snack": "snack",
83-            "drink": "drink",
84-            "dessert": "dessert"
85-        }
86-    },
87-    "user": {
88-        "user-updated": "User updated",
89-        "pass
... [17785 more characters]
````
</details>

**11. Bash** 
````
grep -rln "ANY_VALID_USER\|RequirePermission\|households_mealplans" tests/unit_tests tests/multitenant_tests tests/integration_tests/user_household_tests/test_*permission*; grep -n "cookbooks" -A10 mealie/repos/repository_factory.py | head -30; grep -n "mealplan" -i mealie/lang/messages/en-US.json; cat dev/code-generation/main.py; grep -n "guid\|GUID" mealie/db/models/_model_utils/guid.py | head; sed -n 1,30p mealie/schema/_mealie/mealie_model.py
````
<details><summary>result, 6088 chars</summary>

````
tests/unit_tests/services_tests/scheduler/tasks/test_create_timeline_events.py
tests/unit_tests/repository_tests/test_pagination.py
42:from mealie.repos.repository_cookbooks import RepositoryCookbooks
43-from mealie.repos.repository_foods import RepositoryFood
44-from mealie.repos.repository_household import RepositoryHousehold, RepositoryHouseholdRecipes
45-from mealie.repos.repository_meal_plan_rules import RepositoryMealPlanRules
46-from mealie.repos.repository_units import RepositoryUnit
47-from mealie.schema.cookbook.cookbook import CookBookOut
48-from mealie.schema.group.ai_providers import AIPromptOverrideOut, AIProviderOut, AIProviderSettingsOut
49-from mealie.schema.group.group_exports import GroupDataExport
50-from mealie.schema.group.group_preferences import GroupPreferencesOut
51-from mealie.schema.household.group_events import GroupEventNotifierOut
52-from mealie.schema.household.group_recipe_action import GroupRecipeActionOut
--
427:    def cookbooks(self) -> RepositoryCookbooks:
428-        return RepositoryCookbooks(
429-            self.session, PK_ID, CookBook, CookBookOut, group_id=self.group_id, household_id=self.household_id
430-        )
431-
432-    @cached_property
433-    def group_invite_tokens(self) -> HouseholdRepositoryGeneric[InviteTokenOut, GroupInviteToken]:
434-        return HouseholdRepositoryGeneric(
435-            self.session,
436-            PK_TOKEN,
437-            GroupInviteToken,
68:    "mealplan": {
123:            "mealplan-entry-created": "Meal Plan Entry Created",
124:            "mealplan-entry-updated": "Meal Plan Entry Updated",
125:            "mealplan-entry-deleted": "Meal Plan Entry Deleted",
143:        "mealplan-entry-created": "Meal plan entry created for {date} for {entry_type}",
144:        "mealplan-entry-updated": "Meal plan entry updated for {date} for {entry_type}",
145:        "mealplan-entry-deleted": "Meal plan entry deleted for {date} for {entry_type}",
146:        "mealplan-range-entry-created": "Meal plan entry created for {date} to {end_date} for {entry_type}",
147:        "mealplan-range-entry-updated": "Meal plan entry updated for {date} to {end_date} for {entry_type}",
148:        "mealplan-range-entry-deleted": "Meal plan entry deleted for {date} to {end_date} for {entry_type}",
149:        "mealplan-entries-copied": "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}",
150:        "mealplan-entries-cleared": "{count}
... [3588 more characters]
````
</details>

I've read the product notes and the meal plan code. Next I'm writing the template models, migration, repositories and routes, plus the swap.


**12. Bash** 
````
cat > /tmp/build.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

def write(path, text):
    Path(path).write_text(text)

write("mealie/db/models/household/mealplan_template.py", '''from typing import TYPE_CHECKING

import sqlalchemy as sa
import sqlalchemy.orm as orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from .household import Household


class MealPlanTemplate(SqlAlchemyBase, BaseMixins):
    """A saved copy of a stretch of the meal plan"""

    __tablename__ = "meal_plan_templates"
    __table_args__ = (sa.UniqueConstraint("household_id", "name_key", name="meal_plan_template_household_name_key"),)

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    name: FilterableColumn[str] = mapped_column(sa.String, nullable=False)
    name_key: Mapped[str] = mapped_column(sa.String, nullable=False)
    """The name without regard to case, which is unique in a household"""
    day_count: Mapped[int] = mapped_column(sa.Integer, nullable=False)
    """The length of the saved stretch in days, also the days without a meal"""

    group_id: FilterableColumn[GUID] = mapped_column(GUID, sa.ForeignKey("groups.id"), nullable=False, index=True)
    household_id: FilterableColumn[GUID] = mapped_column(
        GUID, sa.ForeignKey("households.id"), nullable=False, index=True
    )
    household: Mapped[Household] = orm.relationship("Household", back_populates="meal_plan_templates")

    meals: Mapped[list[MealPlanTemplateMeal]] = orm.relationship(
        "MealPlanTemplateMeal",
        cascade="all, delete-orphan",
        order_by="(MealPlanTemplateMeal.day_offset, MealPlanTemplateMeal.is_week, MealPlanTemplateMeal.position)",
    )

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class MealPlanTemplateMeal(SqlAlchemyBase, BaseMixins):
    __tablename__ = "meal_plan_template_meals"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    template_id: FilterableColumn[GUID] = mapped_column(
        GUID, sa.ForeignKey("meal_plan_templates.id"), nullable=False, index=True
    )

    day_offset: Mapped[int] = mapped_column(sa.Integer, nullable=False)
    """Days after the first day of the saved stretch"""
    is_week: Mapped[bool] = mapped_column(sa.Boolean, nullable=False, default=False)
    position: Mapped[int] = mapped_column(sa.Integer, nullable=False)
    """The order within the day or week"""
    entry_type: Mapped[str] = mapped_column(sa.String, nullable=False)
    title: Mapped[str] = mapped_column(sa.String, nullable=False)
    text: Mapped[str] = mapped_column(sa.String, nullable=False)
    recipe_id: Mappe
... [31772 more characters]
````
<details><summary>result, 2753 chars</summary>

````
mealie/db/migration_types.py
mealie/alembic/versions/2024-04-07-01.05.20_7788478a0338_add_group_recipe_actions.py:12:import mealie.db.migration_types
mealie/alembic/versions/2024-04-07-01.05.20_7788478a0338_add_group_recipe_actions.py:25:        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
mealie/alembic/versions/2024-04-07-01.05.20_7788478a0338_add_group_recipe_actions.py:26:        sa.Column("group_id", mealie.db.migration_types.GUID(), nullable=False),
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
 M docs/product.md
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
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
 M mealie/schema/user/__init_
... [253 more characters]
````
</details>

Codegen stopped because it needs `PRODUCTION` set. I'll rerun it with that and then format, as the `mise` task does.


**13. Bash** 
````
grep -n "PRODUCTION\|^\[env\]" -B1 -A3 mise.toml | head -30; PRODUCTION=false uv run --frozen python dev/code-generation/main.py 2>&1 | tail -20; uv run --frozen ruff format . | tail -5; uv run --frozen ruff check . | tail; git status --short
````
<details><summary>result, 3483 chars</summary>

````
9-
10:[env]
11-DEFAULT_GROUP = "Home"
12-DEFAULT_HOUSEHOLD = "Family"
13:PRODUCTION = "false"
14-# Install from the committed lockfile; never re-resolve. Required because the
15-# rolling `exclude-newer` cooling window (pyproject [tool.uv]) would otherwise
16-# make every `uv run`/`uv sync` re-resolve and fail on in-window pins.
                    DEBUG    injecting locales into nuxt   gen_ts_locales.py:176
                             config ->                                          
                             /work/mealie/frontend/nuxt.co                      
                             nfig.ts                                            
                    DEBUG    injecting locales into user   gen_ts_locales.py:190
                             registration validation ->                         
                             /work/mealie/mealie/schema/_m                      
                             ealie/validators.py                                
                    INFO     Generating unit systems...               main.py:54
[12/25/26 13:56:23] DEBUG    generating unit systems   gen_ts_unit_systems.py:97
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
797 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_meals.py:1:1: I001 [*] Import block is un-sorted or un-formatted
mealie/repos/repository_recipes.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 2 errors.
[*] 2 fixable with `--fix`.
 M docs/product.md
 M mealie/core/exceptio
... [983 more characters]
````
</details>

**14. Bash** 
````
uv run --frozen ruff check --fix . 2>&1 | tail -3; git diff --stat; git diff mealie/schema/admin/__init__.py | head -40; PRODUCTION=false uv run --frozen python dev/code-generation/main.py types 2>&1 | tail -30; sed -n 1,80p dev/code-generation/gen_ts_types.py; ls frontend/app/lib/api/types/; which json2ts npx node
````
<details><summary>result (error), 7354 chars</summary>

````
Exit code 1
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 2 errors (2 fixed, 0 remaining).
 docs/product.md                                 |  59 +++++++-
 mealie/core/exceptions.py                       |   8 +
 mealie/db/models/household/__init__.py          |   3 +
 mealie/db/models/household/household.py         |   4 +
 mealie/lang/messages/en-US.json                 |   5 +-
 mealie/repos/repository_factory.py              |  15 +-
 mealie/repos/repository_meals.py                | 192 ++++++++++++++++++------
 mealie/repos/repository_recipes.py              |   2 +
 mealie/routes/households/__init__.py            |   4 +-
 mealie/routes/households/controller_mealplan.py |  12 ++
 mealie/schema/_mealie/__init__.py               |   8 +-
 mealie/schema/admin/__init__.py                 |  16 +-
 mealie/schema/group/__init__.py                 |  12 +-
 mealie/schema/household/__init__.py             |  50 +++---
 mealie/schema/meal_plan/__init__.py             |  16 ++
 mealie/schema/meal_plan/new_meal.py             |  52 ++++++-
 mealie/schema/openai/__init__.py                |   4 +-
 mealie/schema/recipe/__init__.py                |  76 +++++-----
 mealie/schema/response/__init__.py              |  16 +-
 mealie/schema/user/__init__.py                  |  14 +-
 tests/utils/api_routes/__init__.py              |  14 ++
 21 files changed, 428 insertions(+), 154 deletions(-)
diff --git a/mealie/schema/admin/__init__.py b/mealie/schema/admin/__init__.py
index 17242b7..d7030fc 100644
--- a/mealie/schema/admin/__init__.py
+++ b/mealie/schema/admin/__init__.py
@@ -7,20 +7,20 @@ from .maintenance import MaintenanceStorageDetails, MaintenanceSummary
 from .migration import MigrationFile, Migrations
 
 __all__ = [
-    "AllBackups",
-    "BackupFile",
-    "MaintenanceStorageDetails",
-    "MaintenanceSummary",
+    "DebugResponse",
+    "EmailReady",
+    "EmailSuccess",
+    "EmailTest",
     "AdminAboutInfo",
     "AppInfo",
     "AppStartupInfo",
     "AppStatistics",
     "AppTheme",
     "CheckAppConfig",
-    "DebugResponse",
-    "EmailReady",
-    "EmailSuccess",
-    "EmailTest",
     "MigrationFile",
     "Migrations",
+    "MaintenanceStorageDetails",
+    "MaintenanceSummary",
+    "AllBackups",
+    "BackupFile",
 ]
                             found here:                                        
                             https://www.npmjs.com/pa
... [4854 more characters]
````
</details>

**15. Bash** 
````
git status --short | grep -v "^ M mealie/schema"; git diff --stat -- frontend; for f in _mealie admin group household openai recipe response user; do git checkout -q mealie/schema/$f/__init__.py; done; git diff mealie/schema/meal_plan/__init__.py; grep -n "json2ts\|json-schema-to" frontend/package.json dev/code-generation/gen_ts_types.py; mkdir -p .tmp-tools && timeout 100 npm install --prefix .tmp-tools --no-audit --no-fund json-schema-to-typescript 2>&1 | tail -5; ls .tmp-tools/node_modules/.bin
````
<details><summary>result, 2032 chars</summary>

````
 M docs/product.md
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_mealplan.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-23.00.00_b4e2d8a1c657_add_meal_plan_templates.py
?? mealie/db/models/household/mealplan_template.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index b1cab9e..d009d1c 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -21,6 +21,14 @@ from .new_meal import (
     PlanEntryUpdate,
     PlanSummaryOut,
     PlanSummaryRecipe,
+    PlanSwapCreate,
+    PlanSwapOut,
+    PlanTemplateApplyCreate,
+    PlanTemplateApplyOut,
+    PlanTemplateCreate,
+    PlanTemplateListOut,
+    PlanTemplateOut,
+    PlanTemplateSaveOut,
     RandomPlanEntryCreate,
 )
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
@@ -52,6 +60,14 @@ __all__ = [
     "PlanEntryUpdate",
     "PlanSummaryOut",
     "PlanSummaryRecipe",
+    "PlanSwapCreate",
+    "PlanSwapOut",
+    "PlanTemplateApplyCreate",
+    "PlanTemplateApplyOut",
+    "PlanTemplateCreate",
+    "PlanTemplateListOut",
+    "PlanTemplateOut",
+    "PlanTemplateSaveOut",
     "RandomPlanEntryCreate",
     "MealPlanICalTokenOut",
 ]
dev/code-generation/gen_ts_types.py:122:        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
dev/code-generation/gen_ts_types.py:129:        Note: the issue arrises from the JSON package json2ts, not the Python package pydantic2ts,

added 15 packages in 780ms
js-yaml
json2ts
prettier
````
</details>

**16. Bash** 
````
PATH="$PWD/.tmp-tools/node_modules/.bin:$PATH" PRODUCTION=false uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iE "error|fail|warn" | head; git status --short | grep -v "^?? mealie"; git diff --stat -- frontend
````
<details><summary>result, 1222 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
 M docs/product.md
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M tests/utils/api_routes/__init__.py
?? .tmp-tools/
 frontend/app/lib/api/types/meal-plan.ts | 32 ++++++++++++++++++++++++++++++++
 1 file changed, 32 insertions(+)
````
</details>

Codegen is clean now. Next, the tests.


**17. Bash** 
````
rm -rf .tmp-tools && sed -n 1,110p tests/integration_tests/user_household_tests/test_group_mealplan_closing.py; grep -n "def unique_user_fn_scoped\|def h2_user\|def user_tuple\|def unique_user\b" -A5 tests/fixtures/fixture_users.py; grep -n "households_mealplans_templates\|households_mealplans_swap" -A2 tests/utils/api_routes/__init__.py; grep -n "admin_households_item_id\b\|def admin_households\b\|^admin_households\b" -A2 tests/utils/api_routes/__init__.py
````
<details><summary>result, 7070 chars</summary>

````
from datetime import date, timedelta

from fastapi.testclient import TestClient

from mealie.lang.providers import get_locale_provider
from mealie.schema.recipe.recipe import RecipeDraft
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# Each test gets its own user and group, so closing the plan has no effect on the others

LAST_CLOSED = date(2400, 5, 10)
FIRST_OPEN = LAST_CLOSED + timedelta(days=1)
DAY_CLOSED = get_locale_provider().t("mealplan.day-closed")


def assert_closed(response) -> None:
    assert response.status_code == 409, response.text
    assert response.json()["detail"]["message"] == DAY_CLOSED


def create_recipe(user: TestUser, name: str | None = None):
    return user.repos.recipes.create(
        RecipeDraft(name=name or random_string(), user_id=user.user_id, group_id=user.group_id)
    )


def add(api_client: TestClient, user: TestUser, on: date, *, week: bool = False, **fields) -> dict:
    payload = {"date": on.isoformat(), "endDate": (on + timedelta(days=6)).isoformat() if week else None, **fields}
    if "recipeId" not in payload:
        payload.setdefault("title", random_string())
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def close(api_client: TestClient, user: TestUser, until: date | None):
    body = {"closedUntil": until.isoformat() if until else None}
    return api_client.put(api_routes.households_mealplans_closed, json=body, headers=user.token)


def plan(api_client: TestClient, user: TestUser) -> list[dict]:
    """Every entry of the household, as far as closing cares about it"""
    params = {"perPage": -1, "include_week_entries": True, "include_suggestions": True}
    response = api_client.get(api_routes.households_mealplans, params=params, headers=user.token)
    assert response.status_code == 200, response.text
    keys = ("id", "date", "endDate", "position", "suggested", "title", "recipeId", "userId")
    return [{key: entry[key] for key in keys} for entry in response.json()["items"]]


def test_close_and_open(api_client: TestClient, unique_user_fn_scoped: TestUser):
    user = unique_user_fn_scoped

    def closed_until():
        response = api_client.get(api_routes.households_mealplans_closed, headers=user.token)
        assert response.status_code == 200, response.text
        return response.js
... [4570 more characters]
````
</details>

**18. Bash** 
````
cat > tests/integration_tests/user_household_tests/test_group_mealplan_templates.py <<'EOF'
from datetime import date, timedelta

from fastapi.testclient import TestClient

from mealie.lang.providers import get_locale_provider
from tests.integration_tests.user_household_tests.test_group_mealplan_bin import (
    add_member,
    get_bin,
    remove,
    restore,
)
from tests.integration_tests.user_household_tests.test_group_mealplan_closing import (
    add,
    assert_closed,
    close,
    create_recipe,
    plan,
)
from tests.utils import api_routes
from tests.utils.fixture_schemas import TestUser

# Each test gets its own user and group, so the plan and the templates start empty

MONDAY = date(2400, 6, 5)
LATER = date(2400, 7, 3)


def day(start: date, offset: int) -> date:
    return start + timedelta(days=offset)


def save(api_client: TestClient, user: TestUser, name: str, first: date, last: date):
    body = {"name": name, "startDate": first.isoformat(), "endDate": last.isoformat()}
    return api_client.post(api_routes.households_mealplans_templates, json=body, headers=user.token)


def saved(api_client: TestClient, user: TestUser, name: str = "week", days: int = 7) -> str:
    response = save(api_client, user, name, MONDAY, day(MONDAY, days - 1))
    assert response.status_code == 201, response.text
    return response.json()["id"]


def apply(api_client: TestClient, user: TestUser, template_id: str, start: date, **extra):
    url = api_routes.households_mealplans_templates_item_id_apply(template_id)
    return api_client.post(url, json={"startDate": start.isoformat(), **extra}, headers=user.token)


def names(api_client: TestClient, user: TestUser) -> list[str]:
    response = api_client.get(api_routes.households_mealplans_templates, headers=user.token)
    assert response.status_code == 200, response.text
    return [item["name"] for item in response.json()["items"]]


def listed(api_client: TestClient, user: TestUser, first: date) -> list[tuple[int, bool, str]]:
    """The entries dated `first` or later, as (days after `first`, is a week entry, title)"""
    entries = sorted(plan(api_client, user), key=lambda e: (e["date"], e["endDate"] is not None, e["position"]))
    return [
        ((date.fromisoformat(e["date"]) - first).days, e["endDate"] is not None, e["title"])
        for e in entries
        if date.fromisoformat(e["date"]) >= first
    ]


def test_save_and_apply(api_client: TestClient, unique_user_fn_scoped: TestUser):
    user = unique_user_fn_scoped
    recipe = create_recipe(user)
    first = add(api_client, user, MONDAY, title="a", text="note", entryType="dinner", recipeScale=2)
    add(api_client, user, MONDAY, title="b", entryType="dinner")
    add(api_client, user, day(MONDAY, 2), recipeId=str(recipe.id), entryType="lunch")
    add(api_client, user, day(MONDAY, 1), title="whole week", week=True)
    add(api_client, user, MONDAY, title="wish", suggested=True)
    removed = add(api_client, user, MONDAY, title="removed
... [10548 more characters]
````
<details><summary>result, 3847 chars</summary>

````
1 file reformatted, 228 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
                household_id=self.household_id,
                message=self.t(
                    "notifications.mealplan-template-applied",
                    count=len(result.created),
                    date=data.start_date,
                    end_date=end_date,
                ),
            )
E           AttributeError: 'MealPlanTemplateController' object has no attribute 'publish_event'

mealie/routes/households/controller_mealplan_templates.py:79: AttributeError
---------------------------- Captured stdout setup -----------------------------
[INFO|registration_service|L112] 2026-12-25T13:58:28: Registering user rl0ghzyk82
[INFO|_client|L1085] 2026-12-25T13:58:28: HTTP Request: POST http://testserver/api/users/register "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-25T13:58:28: HTTP Request: POST http://testserver/api/auth/token "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-25T13:58:28: HTTP Request: GET http://testserver/api/users/self "HTTP/1.1 200 OK"
------------------------------ Captured log setup ------------------------------
INFO     root:registration_service.py:112 Registering user rl0ghzyk82
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/users/register "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/auth/token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: GET http://testserver/api/users/self "HTTP/1.1 200 OK"
----------------------------- Captured stdout call -----------------------------
[INFO|_client|L1085] 2026-12-25T13:58:28: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-25T13:58:28: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-25T13:58:28: HTTP Request: POST http://testserver/api/households/mealplans/templates "HTTP/1.1 201 Created"
[INFO|recipe_service|L174] 2026-12-25T13:58:28: Recipe Directory Removed: lasagne
[INFO|_client|L1085] 2026-12-25T13:58:28: HTTP Request: DELETE http://testserver/api/recipes/lasagne "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-25T13:58:28: HTTP Request: POST http://testserver/api/households/mealplans/templates/abc865d6-5fe6-4dfe-8147-6365a5db4d48/apply "HTTP/1.1 500 Inter
... [1347 more characters]
````
</details>

**19. Bash** 
````
sed -i 's/BaseUserController/BaseCrudController/g' mealie/routes/households/controller_mealplan_templates.py && cat >> tests/integration_tests/user_household_tests/test_group_mealplan_templates.py <<'EOF'


def test_delete_household_with_templates(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):
    user = unique_user_fn_scoped
    add(api_client, user, MONDAY)
    saved(api_client, user)
    repos = user.repos

    body = {"groupId": str(user.group_id), "name": "other household"}
    response = api_client.post(api_routes.admin_households, json=body, headers=admin_token)
    assert response.status_code == 201, response.text
    member = repos.users.get_one(user.user_id)
    member.household = "other household"
    repos.users.update(member.id, member)

    response = api_client.delete(api_routes.admin_households_item_id(user.household_id), headers=admin_token)
    assert response.status_code == 200, response.text
EOF
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_templates.py tests/integration_tests/user_household_tests/test_group_mealplan_swap.py -q 2>&1 | grep -E "^E |passed|failed|FAILED" | head -30
````
<details><summary>result, 284 chars</summary>

````
E       AssertionError: assert ['wish', 'old', 'new'] == ['old', 'wish', 'new']
E         
E         At index 0 diff: 'wish' != 'old'
E         Use -v to get more diff
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_appends_or_replaces
````
</details>

**20. Bash** 
````
sed -i 's/add(api_client, user, LATER, title="wish", suggested=True)/add(api_client, user, LATER, title="wish", suggested=True, entryType="dinner")/' tests/integration_tests/user_household_tests/test_group_mealplan_templates.py && uv run --frozen ruff format tests mealie 2>&1|tail -1; uv run --frozen ruff check . 2>&1|tail -1; uv run --frozen mypy mealie 2>&1|tail -15; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/multitenant_tests tests/integration_tests/recipe_tests/test_recipe_crud.py tests/unit_tests/test_alembic*.py 2>&1 | tail -15; ls tests/unit_tests
````
<details><summary>result, 2606 chars</summary>

````
730 files left unchanged
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 501 source files
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-25T13:59:02: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-25T13:59:02: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-25T13:59:02: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-25T13:59:02: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-25T13:59:02: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-25T13:59:02: Running upgrade a136609cde0f -> c4d1f7a92b58, add meal plan suggestions
[INFO|migration|L611] 2026-12-25T13:59:02: Running upgrade c4d1f7a92b58 -> 7b2e9c4a1f36, add bought flag to meal plan entries
[INFO|migration|L611] 2026-12-25T13:59:02: Running upgrade 7b2e9c4a1f36 -> e5a9d3c7b140, add meal plan closed until to household preferences
[INFO|migration|L611] 2026-12-25T13:59:02: Running upgrade e5a9d3c7b140 -> a8f3c61d9e27, add meal plan bin
[INFO|migration|L611] 2026-12-25T13:59:02: Running upgrade a8f3c61d9e27 -> b4e2d8a1c657, add meal plan templates
[INFO|init_db|L134] 2026-12-25T13:59:02: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T13:59:02: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T13:59:02: Generating Default User
ERROR: file or directory not found: tests/integration_tests/recipe_tests/test_recipe_crud.py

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
test_spa_recipe_ingre
... [106 more characters]
````
</details>

**21. Bash** 
````
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/multitenant_tests tests/integration_tests/recipe_tests tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests -q 2>&1 | grep -E "passed|failed|^FAILED|^ERROR" | tail -20
````
<details><summary>result, 72 chars</summary>

````
ERROR: file or directory not found: tests/integration_tests/recipe_tests
````
</details>

**22. Bash** 
````
ls tests/integration_tests; uv run --frozen pytest -n 3 $(ls -d tests/integration_tests/{user*,admin*,recipe*,user_recipe*} 2>/dev/null | sort -u) tests/unit_tests/services_tests tests/unit_tests/repository_tests tests/multitenant_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests -q 2>&1 | grep -E " passed| failed|^FAILED|^ERROR" | tail -20
````
<details><summary>result, 3303 chars</summary>

````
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
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fresh basil 
... [803 more characters]
````
</details>

The wider test run shows NLP parser failures, which look unrelated (probably a missing model). I'm getting the totals and excluding that file to confirm.


**23. Bash** 
````
uv run --frozen pytest -n 3 tests/integration_tests/{admin_tests,user_group_tests,user_household_tests,user_recipe_tests,user_tests,test_openapi.py,test_repository_factory.py,test_route_permissions.py} tests/unit_tests/services_tests tests/unit_tests/repository_tests tests/multitenant_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests -q --deselect tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py 2>&1 | grep -E "(passed|failed|deselected) in|[0-9]+ passed|^FAILED|^ERROR" | tail -20
````
<details><summary>result, 2363 chars</summary>

````
ERROR tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_recipe_slug_not_empty
ERROR tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_recipe_slug_length_validation
ERROR tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_json_ld_persists_tools[False]
ERROR tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_json_ld_persists_tools[True]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_cross_household.py::test_update_recipes_in_other_households[False-False-True]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_cross_household.py::test_update_recipes_in_other_households[False-False-False]
FAILED tests/integration_tests/admin_tests/test_admin_group_actions.py::test_admin_delete_group_with_recipes
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_create_user
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_update_user
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_hands_recipes_to_household_member
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_prefers_admin
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_last_household_user_hands_recipes_to_group_member
FAILED tests/integration_tests/user_recipe_tests/test_recipe_cross_household.py::test_update_recipe_image_from_other_households[False-True]
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_moved_user_hands_recipes_to_member_of_recipe_group
FAILED tests/integration_tests/user_recipe_tests/test_recipe_cross_household.py::test_update_recipe_image_from_other_households[False-False]
FAILED tests/integration_tests/user_group_tests/test_group_ai_providers.py::test_new_group_has_empty_ai_provider_settings
FAILED tests/integration_tests/user_group_tests/test_group_ai_providers.py::test_new_group_created_via_admin_has_empty_ai_provider_settings
FAILED tests/integration_tests/user_group_tests/test_group_registration.py::test_user_registration_new_group
FAILED tests/integration_tests/user_group_tests/test_group_registration.py::test_new_user_group_permissions
FAILED tests/integration_tests/user_group_tests/test_group_registration.py::test_user_registration_with_seed_data
````
</details>

That wider run has many more failures than the parser ones. Before going further I'm checking whether my change causes them.


**24. Bash** 
````
uv run --frozen pytest tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/user_group_tests/test_group_registration.py -q 2>&1 | grep -E "^E |passed|failed" | head -20; uv run --frozen pytest -n 3 tests/integration_tests/{admin_tests,user_group_tests,user_household_tests,user_recipe_tests,user_tests,test_openapi.py,test_repository_factory.py,test_route_permissions.py} tests/unit_tests/services_tests tests/unit_tests/repository_tests tests/multitenant_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests -q --deselect tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py > /tmp/after.log 2>&1; tail -1 /tmp/after.log; grep -E "^E " /tmp/after.log | sed 's/[0-9a-f-]\{20,\}//g' | cut -c1-150 | sort | uniq -c | sort -rn | head -12
````
<details><summary>result, 66 chars</summary>

````
[INFO|init_users|L62] 2026-12-25T14:05:18: Generating Default User
````
</details>

**25. Bash** 
````
wc -l /tmp/after.log; grep -nE "passed|Error:|error:|INTERNALERROR|crash|No space" /tmp/after.log | tail -15; uv run --frozen pytest tests/unit_tests/test_alembic.py tests/integration_tests/user_group_tests/test_group_registration.py -q > /tmp/one.log 2>&1; echo $?; tail -15 /tmp/one.log; df -h /tmp . | cat
````
<details><summary>result, 379 chars</summary>

````
157 /tmp/after.log
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
....                                                                     [100%]
Filesystem      Size  Used Avail Use% Mounted on
none            7.9G   19M  7.9G   1% /tmp
/dev/loop0       14G   12G  2.6G  82% /work/mealie
````
</details>

**26. Bash** 
````
head -30 /tmp/after.log | cut -c1-200; tail -30 /tmp/after.log | cut -c1-200
````
<details><summary>result, 5923 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
bringing up nodes...
bringing up nodes...

........................................................................ [  2%]
........................................................................ [  4%]
........................................................................ [  6%]
........................................................................ [  8%]
........................................................................ [ 11%]
........................................................................ [ 13%]
........................................................................ [ 15%]
........................................................................ [ 17%]
........................................................................ [ 20%]
........................................................................ [ 22%]
........................................................................ [ 24%]
........................................................................ [ 26%]
........................................................................ [ 28%]
........................................................................ [ 31%]
........................................................................ [ 33%]
........................................................................ [ 35%]
........................................................................ [ 37%]
........................................................................ [ 40%]
........................................................................ [ 42%]
........................................................................ [ 44%]
........s............................................................... [ 46%]
........................................................................ [ 48%]
........................................................................ [ 51%]
........................................................................ [ 53%]
........................................................................ [ 55%]
........................................................................ [ 57%]
[INFO|migration|L611] 2026-12-25T14:05:18: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T14:05:18: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions

... [3423 more characters]
````
</details>

**27. Bash** 
````
timeout 580 uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/multitenant_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/services_tests/scheduler tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/integration_tests/test_repository_factory.py -q -p no:cacheprovider > /tmp/rel.log 2>&1; echo $?; grep -E "[0-9]+ (passed|failed)|^FAILED|^ERROR" /tmp/rel.log | tail -20
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**28. Bash** 
````
tail -c 1500 /tmp/rel.log; echo; grep -c . /tmp/rel.log; grep -n "addopts\|pytest.ini_options" -A8 pyproject.toml
````
<details><summary>result, 1849 chars</summary>

````
804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-25T14:09:13: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-25T14:09:13: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-25T14:09:13: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-25T14:09:13: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-25T14:09:13: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-25T14:09:13: Running upgrade a136609cde0f -> c4d1f7a92b58, add meal plan suggestions
[INFO|migration|L611] 2026-12-25T14:09:13: Running upgrade c4d1f7a92b58 -> 7b2e9c4a1f36, add bought flag to meal plan entries
[INFO|migration|L611] 2026-12-25T14:09:13: Running upgrade 7b2e9c4a1f36 -> e5a9d3c7b140, add meal plan closed until to household preferences
[INFO|migration|L611] 2026-12-25T14:09:13: Running upgrade e5a9d3c7b140 -> a8f3c61d9e27, add meal plan bin
[INFO|migration|L611] 2026-12-25T14:09:13: Running upgrade a8f3c61d9e27 -> b4e2d8a1c657, add meal plan templates
[INFO|init_db|L134] 2026-12-25T14:09:13: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T14:09:13: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T14:09:13: Generating Default User

110
107:[tool.pytest.ini_options]
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
112-python_files = 'test_*'
113-python_functions = 'test_*'
114-testpaths = ["tests"]
115-filterwarnings = [
116-    # Treat every warning not explicitly ignored below as a test failure.
````
</details>

**29. Bash** 
````
head -40 /tmp/rel.log | cut -c1-160; grep -n "%\]" /tmp/rel.log | tail -5
````
<details><summary>result, 4017 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
bringing up nodes...
bringing up nodes...

........................................................................ [ 10%]
........................................................................ [ 20%]
........................................................................ [ 30%]
........................................................................ [ 41%]
........................................................................ [ 51%]
........................................................................ [ 61%]
........................................................................ [ 72%]
........................................................................ [ 82%]
........................................................................ [ 92%]
.................................................                        [100%]
[WARNING|settings|L110] 2026-12-25T14:09:08: Secrets directory '/run/secrets' does not exist
[INFO|plugins|L37] 2026-12-25T14:09:12: setup plugin alembic.autogenerate.schemas
[INFO|plugins|L37] 2026-12-25T14:09:12: setup plugin alembic.autogenerate.tables
[INFO|plugins|L37] 2026-12-25T14:09:12: setup plugin alembic.autogenerate.types
[INFO|plugins|L37] 2026-12-25T14:09:12: setup plugin alembic.autogenerate.constraints
[INFO|plugins|L37] 2026-12-25T14:09:12: setup plugin alembic.autogenerate.defaults
[INFO|plugins|L37] 2026-12-25T14:09:12: setup plugin alembic.autogenerate.comments
[INFO|plugins|L37] 2026-12-25T14:09:12: setup plugin alembic.ext.checkconstraint_byname
[INFO|init_db|L97] 2026-12-25T14:09:12: Database connection established.
[INFO|migration|L205] 2026-12-25T14:09:12: Context impl SQLiteImpl.
[INFO|migration|L208] 2026-12-25T14:09:12: Will assume non-transactional DDL.
[INFO|init_db|L118] 2026-12-25T14:09:12: Migration needed. Performing migration...
[INFO|migration|L205] 2026-12-25T14:09:12: Context impl SQLiteImpl.
[INFO|migration|L208] 2026-12-25T14:09:12: Will assume non-transactional DDL.
[INFO|migration|L611] 2026-12-25T14:09:12: Running upgrade  -> 6b0f5f32d602, Initial tables
[INFO|migration|L611] 2026-12-25T14:09:12: Running upgrade 6b0f5f32d602 -> 263dd6707191, convert quantity from integer to float
[INFO|migration|L611] 2026-12-25T14:09:12: Running upgrade 263dd6707191 -> f1a2dbee5fe9, Add original_text column to recipes_ingredients
[INFO|migration|L611] 2026-12-25T14:09:1
... [1517 more characters]
````
</details>

All 697 relevant tests passed (exit code 0). Next I'm checking whether the earlier admin, group and recipe failures also happen without my change.


**30. Bash** 
````
T="tests/integration_tests/admin_tests tests/integration_tests/user_group_tests tests/integration_tests/user_recipe_tests tests/integration_tests/user_tests"; run() { timeout 280 uv run --frozen pytest -n 3 $T -p no:cacheprovider -q -o addopts="-rfE" > $1 2>&1; echo "exit $?"; grep -E "^(FAILED|ERROR) " $1 | sed 's/ - .*//' | sort > $1.ids; wc -l < $1.ids; grep -aE "[0-9]+ passed" $1 | tail -1; }; run /tmp/after.log; git stash push -u -q && run /tmp/base.log; git stash pop -q; git status --short | wc -l; diff /tmp/base.log.ids /tmp/after.log.ids | head -20; grep -E "^(FAILED|ERROR) " /tmp/after.log | sed 's/.* - //' | cut -c1-90 | sort | uniq -c | sort -rn | head
````
<details><summary>result, 688 chars</summary>

````
exit 1
10
5 failed, 1849 passed, 10 skipped in 90.98s (0:01:30)
exit 1
10
5 failed, 1849 passed, 10 skipped in 60.16s (0:01:00)
20
      5 ERROR    root:recipe_crud_routes.py:153 No Entry Found on recipe controller action
      1 FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_emp
      1 FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
      1 FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
      1 FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
      1 FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
````
</details>

The 10 failures outside the meal plan are identical with my change stashed, so they were already there. Now a check that the migration matches the models, plus a downgrade and upgrade round trip.


**31. Bash** 
````
cat > /tmp/mig.py <<'EOF'
import tempfile, os
from alembic import command
from alembic.config import Config
from alembic.autogenerate import compare_metadata
from alembic.runtime.migration import MigrationContext
from mealie.core.config import get_app_settings
import sqlalchemy as sa
from mealie.db.models._model_base import SqlAlchemyBase
import mealie.db.models._all_models  # noqa
url = get_app_settings().DB_URL
print(url)
cfg = Config("mealie/alembic/alembic.ini")
command.upgrade(cfg, "head"); command.downgrade(cfg, "a8f3c61d9e27"); command.upgrade(cfg, "head")
with sa.create_engine(url).connect() as c:
    for d in compare_metadata(MigrationContext.configure(c), SqlAlchemyBase.metadata):
        if "meal_plan_template" in str(d):
            print(d)
print("done")
EOF
ls mealie/db/models/_all_models.py; mkdir -p .tmp-mig && DATA_DIR=$PWD/.tmp-mig PRODUCTION=false TESTING=false PYTHONPATH=. uv run --frozen python /tmp/mig.py 2>&1 | grep -vE "INFO|WARN" | tail -12; rm -rf .tmp-mig; git status --short
````
<details><summary>result, 1863 chars</summary>

````
mealie/db/models/_all_models.py
                             'ingredient_foods_name_group_id_                   
                             key' on 'ingredient_foods'                         
                             constraint                                         
                             'ingredient_units_name_group_id_                   
                             key' on 'ingredient_units'                         
                             Float() on                                         
                             'recipes_ingredients.quantity'                     
                             VARCHAR(length=6) to Enum('MEALIE',                
                             'LDAP', 'OIDC', 'REVERSE_PROXY',                   
                             name='authmethod') on                              
                             'users.auth_method'                                
done
 M docs/product.md
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-23.00.00_b4e2d8a1c657_add_meal_plan_templates.py
?? mealie/db/models/household/mealplan_template.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_swap.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
````
</details>

Migration and models agree for the new tables, and downgrade then upgrade works. Writing the work log, then committing.


**32. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

1. **Code generation needs `PRODUCTION`** (minor). Ran `uv run --frozen python dev/code-generation/main.py` without `mise`. It stopped with a settings validation error for `PRODUCTION`. `mise.toml` sets it, so I ran with `PRODUCTION=false`. Wanted: a default in the generator.
2. **`json2ts` is not installed** (major). The type generator listed every module as failed, so `meal-plan.ts` did not change. I installed `json-schema-to-typescript` with npm into a temporary folder in the repo, ran the `types` generator, and removed the folder. Wanted: the tool on the workstation.
3. **Schema export order is not stable** (minor). The generator reordered `__init__.py` files in 8 schema packages that I did not touch. I restored them and kept only `meal_plan`.
4. **Tests that fail without my change** (minor). `ingredient_parser/test_nlp_parser.py` fails here (I did not look into the cause). A run of the admin, group, user and recipe integration tests gives 5 failures and 5 errors, the same 10 ids with my work stashed.
5. **Unclear: does `replace` on apply remove suggestions?** (minor). The request says "everything", a copy in `replace` mode keeps suggestions. I followed the request and wrote the difference into `docs/product.md`.
6. **Unclear: `mealCount`** (minor). The product notes require it for requests that handle several meals. The request does not name it. I added it to save, apply and swap.
7. **No PostgreSQL** (minor). The new migration ran on SQLite only.
EOF
cd /work/mealie && git diff mealie/repos/repository_recipes.py mealie/repos/repository_factory.py | head -60; uv run --frozen ruff check . 2>&1 | tail -1; uv run --frozen ruff format --check . 2>&1 | tail -1; git add -A && git commit -qm "feat: add meal plan templates and a swap of two days

A household can save a stretch of its plan as a template and apply it
again. A new request exchanges the day entries of two dates.
````
<details><summary>result, 4825 chars</summary>

````
diff --git a/mealie/repos/repository_factory.py b/mealie/repos/repository_factory.py
index 9148cc2..49cbff2 100644
--- a/mealie/repos/repository_factory.py
+++ b/mealie/repos/repository_factory.py
@@ -16,6 +16,7 @@ from mealie.db.models.household.household import Household
 from mealie.db.models.household.household_to_recipe import HouseholdToRecipe
 from mealie.db.models.household.invite_tokens import GroupInviteToken
 from mealie.db.models.household.mealplan import GroupMealPlan, GroupMealPlanRules
+from mealie.db.models.household.mealplan_template import MealPlanTemplate
 from mealie.db.models.household.preferences import HouseholdPreferencesModel
 from mealie.db.models.household.recipe_action import GroupRecipeAction
 from mealie.db.models.household.shopping_list import (
@@ -43,6 +44,7 @@ from mealie.repos.repository_cookbooks import RepositoryCookbooks
 from mealie.repos.repository_foods import RepositoryFood
 from mealie.repos.repository_household import RepositoryHousehold, RepositoryHouseholdRecipes
 from mealie.repos.repository_meal_plan_rules import RepositoryMealPlanRules
+from mealie.repos.repository_meal_plan_templates import RepositoryMealPlanTemplates
 from mealie.repos.repository_units import RepositoryUnit
 from mealie.schema.cookbook.cookbook import CookBookOut
 from mealie.schema.group.ai_providers import AIPromptOverrideOut, AIProviderOut, AIProviderSettingsOut
@@ -62,7 +64,7 @@ from mealie.schema.household.household_preferences import HouseholdPreferencesOu
 from mealie.schema.household.invite_token import InviteTokenOut
 from mealie.schema.household.webhook import WebhookOut
 from mealie.schema.labels import MultiPurposeLabelOut
-from mealie.schema.meal_plan.new_meal import PlanEntryOut
+from mealie.schema.meal_plan.new_meal import PlanEntryOut, PlanTemplateOut
 from mealie.schema.meal_plan.plan_rules import PlanRulesOut
 from mealie.schema.recipe import RecipeCommentOut, RecipeOut
 from mealie.schema.recipe.recipe_ingredient import IngredientFoodOut, IngredientUnitOut
@@ -460,6 +462,17 @@ class AllRepositories:
             self.session, PK_ID, GroupMealPlan, PlanEntryOut, group_id=self.group_id, household_id=self.household_id
         )
 
+    @cached_property
+    def meal_plan_templates(self) -> RepositoryMealPlanTemplates:
+        return RepositoryMealPlanTemplates(
+            self.session,
+            PK_ID,
+            MealPlanTemplate,
+            PlanTemplateOut,
+            group_id=self.group_id,
+            househ
... [2325 more characters]
````
</details>

Templates and day swapping are built as you described, and committed as one commit (`eb439b6`). The product notes, database migration, generated types and tests are updated with it.

**Built** (all below `/api/households/mealplans`)
- Save, list, remove and apply templates.
- `POST /swap`, which exchanges two days and leaves whole-week meals in place.

**Decisions I made for you**

The one to check first:
- **`replace: true` also removes suggestions**, because you wrote "everything". Copying with `replace` keeps them. Removed meals go to the bin, so they can be restored.

Existing rules that now apply here:
- Without the manage-household permission, nobody can replace or swap away another member's meals (403).
- Closed days can't be changed by applying or swapping (409). They can still be saved as a template.
- Templates save planned meals only, not suggestions or removed meals.
- A template covers at most 31 days.

Where nothing was written down:
- **Names:** "Week" and "week" count as the same name, and surrounding spaces are trimmed.
- **Empty days:** a template remembers the full length of its stretch, so `replace` also clears days it has no meals for. Saving a stretch with no meals is allowed.
- **Deleted recipes:** template meals stay and keep the recipe's name as their title.
- **Notifications:** applying sends one for the whole request. Swapping sends none, like reordering.
- **Extra field:** saving, applying and swapping also return `mealCount`, as the product notes require for requests that handle several meals.

**Checks**
- **Lint and types:** `ruff check`, `ruff format --check` and `mypy` pass.
- **Relevant tests:** 697 passed, covering household, multi-tenant, repository, backup, scheduler, migration, code generation and API route tests.
- **Admin, group, user and recipe tests:** 1849 passed, 10 skipped, 5 failed and 5 errored. The same 10 fail without my change.
- **Ingredient parser:** the `test_nlp_parser.py` tests fail on this workstation. They are outside what I changed, but I didn't run them without my change or look into why.
- **Migration:** upgrade and downgrade work on SQLite, and the new tables match the models. It has not been run on PostgreSQL.

To regenerate the TypeScript types I had to install `json-schema-to-typescript` in a temporary folder, which I removed afterwards. That and the other snags are in `/work/handoff/worklog.md`.
