# 2 / s5


**1. Bash** 
````
git status && git log --oneline | head -5 && ls /work /work/handoff; grep -ril mealplan mealie tests --include=*.py | grep -v __pycache__; cat CONTRIBUTING.md | sed -n '/Writing Style/,+40p'
````
<details><summary>result, 6993 chars</summary>

````
On branch main
nothing to commit, working tree clean
5ae41ea feat: add a meal plan bin and a call to clear days
8ea47bd feat: close the meal plan and count the planned recipes
bd4b82c feat: add the meal plan to a shopping list in one call
caf113e feat: meal suggestions in the meal plan
054847e Initial commit
/work:
handoff
mealie

/work/handoff:
mealie/routes/recipe/recipe_crud_routes.py
mealie/routes/recipe/bulk_actions.py
mealie/routes/households/controller_mealplan_ical.py
mealie/routes/households/__init__.py
mealie/routes/households/controller_mealplan_rules.py
mealie/routes/households/controller_mealplan.py
mealie/routes/spa/manifest.py
mealie/routes/handlers.py
mealie/routes/_base/mixins.py
mealie/schema/household/webhook.py
mealie/schema/household/group_events.py
mealie/schema/meal_plan/new_meal.py
mealie/schema/meal_plan/mealplan_ical.py
mealie/schema/meal_plan/__init__.py
mealie/db/models/recipe/recipe.py
mealie/db/models/group/group.py
mealie/db/models/household/preferences.py
mealie/db/models/household/mealplan.py
mealie/db/models/household/__init__.py
mealie/db/models/household/events.py
mealie/db/models/users/users.py
mealie/repos/repository_users.py
mealie/repos/repository_recipes.py
mealie/repos/repository_factory.py
mealie/repos/repository_meals.py
mealie/repos/meal_plan_closing.py
mealie/repos/meal_plan_bin.py
mealie/repos/repository_meal_plan_rules.py
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py
mealie/alembic/versions/2026-10-15-00.00.00_1e69ea7cd45e_add_mealplan_ical_token_to_household_.py
mealie/alembic/versions/2023-01-21-16.54.44_165d943c64ee_add_related_user_to_mealplan.py
mealie/alembic/versions/2026-12-25-13.00.00_d5e8f1a2b3c4_add_mealplan_closed_until.py
mealie/alembic/versions/2026-03-26-20.48.28_cdc93edaf73d_add_mealplan_updated_and_deleted_to_.py
mealie/alembic/versions/2024-10-08-21.17.31_86054b40fd06_added_query_filter_string_to_cookbook_.py
mealie/app.py
mealie/services/household_services/mealplan_service.py
mealie/services/household_services/mealplan_ical_service.py
mealie/services/recipe/recipe_service.py
mealie/services/backups_v2/alchemy_exporter.py
mealie/services/scheduler/tasks/post_webhooks.py
mealie/services/scheduler/tasks/create_timeline_events.py
mealie/services/scheduler/tasks/__init__.py
mealie/services/event_bus_service/event_bus_listeners.py
mealie/services/event_bus_service/event_types.py
mealie/core/exceptions.py
tests/data/__init__.py
tests/integration_tests/user_household_te
... [4493 more characters]
````
</details>

**2. Bash** 
````
git show --stat HEAD HEAD~1 HEAD~2 HEAD~3 | cat; cat mealie/routes/households/controller_mealplan.py mealie/routes/households/__init__.py mealie/db/models/household/mealplan.py mealie/schema/meal_plan/new_meal.py mealie/repos/repository_meals.py
````
<details><summary>result, 2138 chars</summary>

````
<persisted-output>
Output too large (60.8KB). Full output saved to: /root/.claude/projects/-work-mealie/8fe944cc-22c9-46da-9419-5b0301645075/tool-results/b1aca5t2s.txt

Preview (first 2KB):
commit 5ae41ea11b82dfc3a8c8c2900cc71dab632842e6
Author: Dev <dev@localhost>
Date:   Fri Dec 25 12:47:52 2026 +0000

    feat: add a meal plan bin and a call to clear days
    
    A removed meal now goes to the bin of the household. No other part of the API
    shows it.
    
    - `GET /api/households/mealplans/bin` returns the removed entries.
    - `POST /api/households/mealplans/bin/{id}/restore` puts an entry back.
    - `POST /api/households/mealplans/clear` removes all entries in a period of at
      most 31 days, suggestions included.
    
    A deletion, a clear call, a copy with `replace`, a recipe deletion, and a user
    deletion all use the bin. A recipe deletion removes the recipe from the entry and
    keeps the recipe name as the title. A user deletion gives the entries to another
    user of the household.
    
    The clear and restore calls obey the closed days and the household manage
    permission.

 .../documentation/getting-started/api-usage.md     |  21 +-
 frontend/app/lib/api/types/meal-plan.ts            |  44 +--
 ....00_e6f9a2b3c4d5_add_deleted_at_to_meal_plan.py |  33 +++
 mealie/db/models/household/mealplan.py             |   6 +-
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/meal_plan_bin.py                      |  28 ++
 mealie/repos/meal_plan_closing.py                  |   6 +-
 mealie/repos/repository_meals.py                   | 135 +++++++--
 mealie/repos/repository_recipes.py                 |  13 +-
 mealie/repos/repository_users.py                   |  27 +-
 mealie/routes/households/controller_mealplan.py    |  58 ++++
 mealie/schema/meal_plan/__init__.py                |   6 +
 mealie/schema/meal_plan/new_meal.py                |  19 ++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 mealie/services/recipe/recipe_service.py           |   1 +
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat mealie/repos/meal_plan_bin.py mealie/repos/meal_plan_closing.py mealie/services/household_services/mealplan_service.py; cat mealie/db/models/household/__init__.py; ls mealie/alembic/versions | sort | tail -4
````
<details><summary>result, 6052 chars</summary>

````
"""
A removed meal stays in the database with `deleted_at` set, which puts it in the household's bin.
Everything but the bin must leave these rows out.
"""

from sqlalchemy import ColumnElement, func, update
from sqlalchemy.orm import Session

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import GroupMealPlan


def move_to_bin(session: Session, *criteria: ColumnElement[bool], **values) -> None:
    """
    Moves the meals matching `criteria` to the bin, and sets `values` on them. A meal that is already there
    keeps its place in the bin. The caller commits.
    """
    stmt = (
        update(GroupMealPlan)
        .where(*criteria)
        .values(
            deleted_at=func.coalesce(GroupMealPlan.deleted_at, get_utc_now()),
            # removal isn't an edit, so a restored meal keeps its `updated_at`
            update_at=GroupMealPlan.update_at,
            **values,
        )
    )
    session.execute(stmt)
"""
A household can close its meal plan up to a day. No meal on a closed day can change.
A week entry belongs to the day its week starts, so `date` alone decides.
"""

from datetime import date

from pydantic import UUID4
from sqlalchemy import ColumnElement, select
from sqlalchemy.orm import Session

from mealie.core.exceptions import MealPlanClosed
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.household.preferences import HouseholdPreferencesModel
from mealie.db.models.users.users import User


def get_closed_until(session: Session, household_id: UUID4) -> date | None:
    stmt = select(HouseholdPreferencesModel.mealplan_closed_until).where(
        HouseholdPreferencesModel.household_id == household_id
    )
    return session.scalar(stmt)


def require_open_days(session: Session, household_id: UUID4, *days: date) -> None:
    """Raises `MealPlanClosed` if any of the days is closed for the household"""
    closed_until = get_closed_until(session, household_id)
    if closed_until is not None and any(day <= closed_until for day in days):
        raise MealPlanClosed


def require_no_closed_meals(session: Session, *criteria: ColumnElement[bool]) -> None:
    """Raises `MealPlanClosed` if any meal matching `criteria`, in any household, is on a closed day"""
    stmt = (
        select(GroupMealPlan.id)
        .join(User, GroupMealPlan.user_id == User.id)
        .join(HouseholdPreferencesModel, HouseholdPreferencesModel.household_id == User.household_id)
        .wher
... [3552 more characters]
````
</details>

**4. Bash** 
````
cat mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 25000 chars</summary>

````
from datetime import date, timedelta
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanEntriesOfOthers, mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, forbidden, has_permission, not_found, require
from mealie.routes.households.controller_shopping_lists import publish_list_item_events
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    MAX_PLAN_RANGE_DAYS,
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
    PlanEntryType,
    PlanShoppingCreate,
    PlanShoppingOut,
    PlanSummaryOut,
    RandomPlanEntryCreate,
)
from mealie.schema.meal_plan.plan_rules import PlanRulesDay
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.schema.response.responses import ErrorResponse
from mealie.services.event_bus_service.event_types import (
    EventMealplanBulkData,
    EventMealplanData,
    EventOperation,
    EventTypes,
)
from mealie.services.household_services.mealplan_service import MealPlanService
from mealie.services.query_filter.builder import QueryFilterBuilder

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
}
"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""


@controller(router)
class GroupMealplanControl
... [22500 more characters]
````
</details>

**5. Bash** 
````
cat mealie/db/models/household/mealplan.py mealie/repos/repository_meals.py; cat mealie/routes/households/__init__.py
````
<details><summary>result, 29293 chars</summary>

````
import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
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
    and_,
    orm,
)
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models.recipe.tag import Tag, plan_rules_to_tags

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.datetime import NaiveDateTime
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


class GroupMealPlan(SqlAlchemyBase, BaseMi
... [26793 more characters]
````
</details>

**6. Bash** 
````
cat mealie/repos/repository_users.py; cat mealie/repos/repository_recipes.py | grep -n -B8 -A25 "move_to_bin\|def delete\|GroupMealPlan"; grep -n -B3 -A10 "meal" mealie/services/recipe/recipe_service.py mealie/services/backups_v2/alchemy_exporter.py; grep -rn "meal\|GroupMealPlan" mealie/repos/repository_factory.py mealie/services/group_services mealie/services/household_services/household_service.py mealie/routes/admin mealie/core/exceptions.py mealie/routes/handlers.py
````
<details><summary>result, 2164 chars</summary>

````
<persisted-output>
Output too large (41.7KB). Full output saved to: /root/.claude/projects/-work-mealie/8fe944cc-22c9-46da-9419-5b0301645075/tool-results/b08l3tizb.txt

Preview (first 2KB):
import random
import shutil

from pydantic import UUID4
from sqlalchemy import select, update

from mealie.assets import users as users_assets
from mealie.core.config import get_app_settings
from mealie.db.models.group import Group
from mealie.db.models.household import GroupMealPlan, Household
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.schema.user.user import PrivateUser, UserRatingOut

from ..db.models.users import User
from .meal_plan_bin import move_to_bin
from .meal_plan_closing import require_no_closed_meals, require_open_days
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
...
</persisted-output>
````
</details>

**7. Bash** 
````
cat mealie/alembic/versions/2026-12-25-14*; cat tests/integration_tests/user_household_tests/test_group_mealplan_bin.py | head -150; cat mealie/routes/_base/mixins.py | head -120; cat mealie/routes/_base/base_controllers.py; git show HEAD -- docs mealie/lang frontend | head -150
````
<details><summary>result, 24409 chars</summary>

````
"""'Add deleted_at to meal plan entries'

Revision ID: e6f9a2b3c4d5
Revises: d5e8f1a2b3c4
Create Date: 2026-12-25 14:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

from mealie.db.models._model_utils.datetime import NaiveDateTime

# revision identifiers, used by Alembic.
revision = "e6f9a2b3c4d5"
down_revision: str | None = "d5e8f1a2b3c4"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.add_column(sa.Column("deleted_at", NaiveDateTime(), nullable=True))
        batch_op.create_index(batch_op.f("ix_group_meal_plans_deleted_at"), ["deleted_at"], unique=False)


def downgrade():
    # without the column, the entries in the bin would come back into the plan
    op.execute(sa.text("DELETE FROM group_meal_plans WHERE deleted_at IS NOT NULL"))

    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.drop_index(batch_op.f("ix_group_meal_plans_deleted_at"))
        batch_op.drop_column("deleted_at")
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.lang.providers import get_locale_provider
from mealie.services.event_bus_service.event_bus_service import EventBusService
from tests import utils
from tests.integration_tests.user_household_tests.test_group_mealplan_closing import (
    add_meal,
    assert_closed,
    close,
    create_household,
    create_member,
    create_recipe,
    plan,
)
from tests.utils import api_routes
from tests.utils.fixture_schemas import TestUser

# The bin and the closed days affect a whole household, so each test gets its own one

DAY = date(2300, 5, 10)


@pytest.fixture
def user(unique_user_fn_scoped: TestUser) -> TestUser:
    return unique_user_fn_scoped


def bin_items(api_client: TestClient, user: TestUser) -> list[dict]:
    response = api_client.get(api_routes.households_mealplans_bin, headers=user.token)
    assert response.status_code == 200, response.text
    return response.json()["items"]


def bin_ids(api_client: TestClient, user: TestUser) -> list[int]:
    return [entry["id"] for entry in bin_items(api_client, user)]


def plan_ids(api_client: TestClient, user: TestUser) -> list[int]:
    return [entry["id"] for entry in plan(api_client, user)]


def remove(api_client: TestClient, user: TestUser, entry_id: int):
    return api_client.delete(api_routes.h
... [21909 more characters]
````
</details>

**8. Bash** 
````
cat mealie/repos/repository_users.py | sed -n 45,200p; grep -n -B5 -A30 "move_to_bin\|GroupMealPlan\|def delete" mealie/repos/repository_recipes.py | head -120
````
<details><summary>result, 11778 chars</summary>

````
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

        self._require_move_keeps_closed_days(self._query_one(match_value=match_value), new_data)
        return super().update(match_value, new_data)

    def _require_move_keeps_closed_days(self, user: User, new_data: dict | PrivateUser) -> None:
        """A user's meals go with them to another household, which mustn't change a closed day of either one"""
        data = new_data if isinstance(new_data, dict) else new_data.model_dump()
        stmt = (
            select(Household.id)
            .join(Group, Household.group_id == Group.id)
            .where(Household.name == data.get("household"), Group.name == data.get("group"))
        )
        new_household_id = self.session.execute(stmt).scalar_one_or_none()
        if new_household_id is None or new_household_id == user.household_id:
            return

        require_no_closed_meals(self.session, GroupMealPlan.user_id == user.id)
        days = select(GroupMealPlan.date).where(GroupMealPlan.user_id == user.id, GroupMealPlan.deleted_at.is_(None))
        require_open_days(self.session, new_household_id, *self.session.scalars(days))

    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
        if settings.IS_DEMO:
            user_to_delete = self.get_one(value, match_key)
            if user_to_delete and user_to_delete.is_default_user:
                # do not update the default user in demo mode
                return user_to_delete

        user = self._query_one(value, match_key)
        # deleting a user also removes their meals from the plan
        require_no_closed_meals(self.session, GroupMealPlan.user_id == user.id)
        self._reassign_recipes(user)
        self._bin_meals(user)
        entry = super().delete(value, match_key)
        # Delete the user's directory
        shutil.rmtree(PrivateUser.get_directory(value))
        return entry

    def _bin_meals(self, user: User) -> None:
        """
        Moves the user's 
... [9278 more characters]
````
</details>

**9. Bash** 
````
cat mealie/core/exceptions.py; cat mealie/routes/handlers.py; grep -n "meal\|def \|class " mealie/services/backups_v2/alchemy_exporter.py | head -40; grep -n "meal\|shopping" mealie/repos/repository_factory.py; grep -rn "Household\b.*delete\|households.delete" mealie --include=*.py; cat mealie/db/models/household/household.py mealie/db/models/group/group.py; cat mealie/db/models/_model_base.py
````
<details><summary>result, 21363 chars</summary>

````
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


class RecipeInOthersMealPlan(PermissionDenied):
    """
    This exception is raised when deleting a recipe would remove meals that other people planned.
    """

    pass


class MealPlanEntriesOfOthers(PermissionDenied):
    """
    This exception is raised when an operation would change meal plan entries that other people entered.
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


class MealPlanClosed(Exception):
    """
    This exception is raised when an operation would change a meal on a closed day.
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
        Permi
... [18863 more characters]
````
</details>

**10. Bash** 
````
sed -n 1,120p tests/integration_tests/user_household_tests/test_group_mealplan_closing.py; cat tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py | head -40; sed -n 1,80p tests/integration_tests/test_route_permissions.py; ls dev/code-generation; grep -n "py:check\|dev:generate\|py:mypy\|py:lint\|py:format" -A8 mise.toml; grep -rn "schedule\|meal" mealie/schema/meal_plan/__init__.py | head
````
<details><summary>result, 12438 chars</summary>

````
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.lang.providers import get_locale_provider
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# Closing affects a whole household, so each test gets its own one

CLOSED_DAY = date(2300, 3, 10)
"""The last closed day"""
EARLIER_DAY = CLOSED_DAY - timedelta(days=1)
OPEN_DAY = CLOSED_DAY + timedelta(days=1)
LATER_DAY = CLOSED_DAY + timedelta(days=2)


@pytest.fixture
def user(unique_user_fn_scoped: TestUser) -> TestUser:
    return unique_user_fn_scoped


def add_meal(api_client: TestClient, user: TestUser, day: date, *, week: bool = False, **data) -> dict:
    payload = {
        "date": day.isoformat(),
        "endDate": (day + timedelta(days=6)).isoformat() if week else None,
        "entryType": "dinner",
        "title": random_string(),
        **data,
    }
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def create_recipe(api_client: TestClient, user: TestUser, name: str | None = None) -> dict:
    response = api_client.post(api_routes.recipes, json={"name": name or random_string()}, headers=user.token)
    assert response.status_code == 201
    return api_client.get(api_routes.recipes_slug(response.json()), headers=user.token).json()


def set_closed(api_client: TestClient, user: TestUser, day: date | None):
    payload = {"closedUntil": day.isoformat() if day else None}
    return api_client.put(api_routes.households_mealplans_closed, json=payload, headers=user.token)


def close(api_client: TestClient, user: TestUser, day: date | None = CLOSED_DAY) -> None:
    assert set_closed(api_client, user, day).status_code == 200


def plan(api_client: TestClient, user: TestUser) -> list[dict]:
    """Everything in the household's plan, suggestions included"""
    params = {"perPage": -1, "include_week_entries": True, "include_suggestions": True}
    response = api_client.get(api_routes.households_mealplans, params=params, headers=user.token)
    assert response.status_code == 200
    return response.json()["items"]


def assert_closed(response) -> None:
    assert response.status_code == 409, response.text
    assert response.json()["detail"]["message"] == get_locale_provider().t("mealplan.closed")


def create_member(
... [9938 more characters]
````
</details>

**11. Bash** 
````
cat mealie/repos/repository_recipes.py | sed -n 140,175p; grep -rn "RecipeInOthersMealPlan\|meal_entries" mealie --include=*.py; sed -n 195,262p mealie/services/backups_v2/alchemy_exporter.py; grep -n '"mealplan"' -A25 mealie/lang/messages/en-US.json; grep -rn "EventMealplanBulkData" -A10 mealie/services/event_bus_service/event_types.py; grep -rn "mealplan_ids" mealie; sed -n 440,470p mealie/repos/repository_factory.py; cat mealie/schema/meal_plan/__init__.py; cat dev/code-generation/gen_ts_types.py | sed -n 60,200p; which node npx json2ts
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
                # Existing names must not consume retries reserved for failed writes.
                # Slugs are unique across the group, including other households.
                while True:
                    name_suffix += 1
                    suffix = f"-{name_suffix}"
                    base_slug = create_recipe_slug(original_name, max_length=250 - len(suffix)).rstrip("-")
                    document.name = f"{original_name} ({name_suffix})"
                    document.slug = f"{base_slug}{suffix}"
                    exists = self.session.scalar(
                        sa.select(
                            sa.exists().where(
                                self.model.group_id == document.group_id,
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
            # its meals go to the bin without it. An entry needs a recipe or a title, so it takes the name
mealie/routes/recipe/recipe_crud_routes.py:150:        elif thrownType == exceptions.RecipeInOthersMealPlan:
mealie/routes/recipe/bulk_actions.py:10:from mealie.core.exceptions import NoEntryFound, PermissionDenied, RecipeInOthersMealPlan
mealie/routes/recipe/bulk_actions.py:75:        except RecipeInOthersMealPlan as e:
mealie/db/models/recipe/recipe.py:78:    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
mealie/db/models/household/mealplan.py:94:    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", back_populates="meal_entries", uselist=False)
mealie/repos/repository_recipes.py:182:            self.session.expire(recipe, ["meal_entries"])
mealie/services/recipe/recipe_service.py:860:            raise exceptions.RecipeInOthersMealPlan()
mealie/core/e
... [7539 more characters]
````
</details>

I've read the meal plan code and its conventions (bin, closed days, permissions). Now I'm checking the backup, event and translation details before writing the code.


**12. Bash** 
````
sed -n 236,262p mealie/services/backups_v2/alchemy_exporter.py; grep -n -A14 '"mealplan": {' mealie/lang/messages/en-US.json; grep -n -A12 "class EventMealplanBulkData" mealie/services/event_bus_service/event_types.py; sed -n 455,475p mealie/repos/repository_factory.py; cat mealie/schema/meal_plan/__init__.py; sed -n 200,290p dev/code-generation/gen_ts_types.py; cat mealie/routes/households/controller_mealplan_rules.py
````
<details><summary>result, 9304 chars</summary>

````
                        ("ingredient_food_extras_id_seq", "ingredient_food_extras"),
                        ("invite_tokens_id_seq", "invite_tokens"),
                        ("long_live_tokens_id_seq", "long_live_tokens"),
                        ("notes_id_seq", "notes"),
                        ("password_reset_tokens_id_seq", "password_reset_tokens"),
                        ("recipe_assets_id_seq", "recipe_assets"),
                        ("recipe_ingredient_ref_link_id_seq", "recipe_ingredient_ref_link"),
                        ("recipe_nutrition_id_seq", "recipe_nutrition"),
                        ("recipe_settings_id_seq", "recipe_settings"),
                        ("recipes_ingredients_id_seq", "recipes_ingredients"),
                        ("server_tasks_id_seq", "server_tasks"),
                        ("shopping_list_extras_id_seq", "shopping_list_extras"),
                        ("shopping_list_item_extras_id_seq", "shopping_list_item_extras"),
                    ]

                    sql = "\n".join(
                        [f"SELECT SETVAL('{seq}', (SELECT MAX(id) FROM {table}));" for seq, table in sequences]
                    )
                    connection.execute(text(dedent(sql)))

        # Dispose this exporter's engine to release connections back to the database.
        # This prevents connection pool exhaustion when init_db.main() needs connections.
        self.engine.dispose()

        # Re-init database to finish migrations
        init_db.main()

68:    "mealplan": {
69-        "no-recipes-match-your-rules": "No recipes match your rules",
70-        "entry-not-found": "This meal is no longer in the meal plan",
71-        "recipe-not-found": "This recipe no longer exists",
72-        "not-a-suggestion": "This meal is already planned",
73-        "only-own-entries": "You can only change meals that you added yourself",
74-        "copy-would-replace-others": "This would replace meals that other people added. Copy without replacing them instead.",
75-        "closed": "The meal plan is closed for this day",
76-        "recipe-in-meals-of-others": "Other people have this recipe in the meal plan, so only someone who manages the household can delete it",
77-        "entry-type": {
78-            "breakfast": "breakfast",
79-            "lunch": "lunch",
80-            "dinner": "dinner",
81-            "side": "side",
82-            "snack": "snack",
110:class EventMealplanBulkData(EventDocumentDataBase):
111-    document_t
... [6804 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    open(path, "w").write(s.replace(old, new, count))

p = "mealie/db/models/household/mealplan.py"
sub(p, "class GroupMealPlan(SqlAlchemyBase, BaseMixins):", '''class MealPlanTemplate(SqlAlchemyBase, BaseMixins):
    """A saved stretch of a household's meal plan"""

    __tablename__ = "meal_plan_templates"
    __table_args__ = (UniqueConstraint("household_id", "name", name="meal_plan_template_name_household_id_key"),)

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    household_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("households.id"), nullable=False, index=True)
    household: Mapped[Household] = orm.relationship("Household", back_populates="meal_plan_templates")
    name: FilterableColumn[str] = mapped_column(String, nullable=False)
    day_count: Mapped[int] = mapped_column(Integer, nullable=False)
    """The length of the saved stretch, days without meals included"""
    entries: Mapped[list[MealPlanTemplateEntry]] = orm.relationship(
        "MealPlanTemplateEntry", cascade="all, delete-orphan"
    )


class MealPlanTemplateEntry(SqlAlchemyBase, BaseMixins):
    __tablename__ = "meal_plan_template_entries"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    template_id: FilterableColumn[GUID] = mapped_column(
        GUID, ForeignKey("meal_plan_templates.id"), nullable=False, index=True
    )
    day_offset: Mapped[int] = mapped_column(Integer, nullable=False)
    """Days after the first day of the saved stretch"""
    is_week: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    position: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    entry_type: Mapped[str] = mapped_column(String, nullable=False)
    title: Mapped[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(String, nullable=False)
    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    recipe_scale: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)


class GroupMealPlan(SqlAlchemyBase, BaseMixins):''')

p = "mealie/db/models/household/__init__.py"
sub(p, "from .mealplan import GroupMealPlan, GroupMealPlanRules", "from .mealplan import GroupMealPlan, GroupMealPlanRules, MealPlanTemplate, MealPlanTemplateEntry")
sub(p, '    "HouseholdToRecipe",\n', '    "HouseholdToRecipe",\n    "MealPlanTemplate",\n    "MealPlanTemplateEntry",\n')

p = "mealie/db/models/household/household.py"
sub(p, "        HouseholdPreferencesModel,\n    )", "        HouseholdPreferencesModel,\n        MealPlanTemplate,\n    )")
sub(p, '    cookbooks: Mapped[list[CookBook]] = orm.relationship("CookBook", **COMMON_A
... [25431 more characters]
````
<details><summary>result, 4036 chars</summary>

````
    from mealie.core.dependencies.dependencies import (
    ...<4 lines>...
    )
  File "/work/mealie/mealie/core/dependencies/__init__.py", line 1, in <module>
    from .dependencies import *
  File "/work/mealie/mealie/core/dependencies/dependencies.py", line 17, in <module>
    from mealie.core.security.tokens import ALGORITHM
  File "/work/mealie/mealie/core/security/__init__.py", line 1, in <module>
    from .security import *
  File "/work/mealie/mealie/core/security/security.py", line 10, in <module>
    from mealie.core.security.providers.auth_provider import AuthProvider
  File "/work/mealie/mealie/core/security/providers/auth_provider.py", line 7, in <module>
    from mealie.repos.all_repositories import get_repositories
  File "/work/mealie/mealie/repos/__init__.py", line 1, in <module>
    from .repository_factory import AllRepositories
  File "/work/mealie/mealie/repos/repository_factory.py", line 75, in <module>
    from mealie.schema.user import GroupOut, LongLiveTokenInDB, PrivateUser
  File "/work/mealie/mealie/schema/user/__init__.py", line 12, in <module>
    from .user import (
    ...<24 lines>...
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
On branch main
Changes not staged for commit:
  (use "git add <file>..." to upd
... [1536 more characters]
````
</details>

**14. Bash** 
````
grep -n -A12 '^\[env' mise.toml; PRODUCTION=false uv run --frozen python dev/code-generation/main.py 2>&1 | grep -iv debug | tail -30; uv run --frozen ruff format . | tail -3; git status --short
````
<details><summary>result, 4155 chars</summary>

````
10:[env]
11-DEFAULT_GROUP = "Home"
12-DEFAULT_HOUSEHOLD = "Family"
13-PRODUCTION = "false"
14-# Install from the committed lockfile; never re-resolve. Required because the
15-# rolling `exclude-newer` cooling window (pyproject [tool.uv]) would otherwise
16-# make every `uv run`/`uv sync` re-resolve and fail on in-window pins.
17-UV_FROZEN = "1"
18-API_PORT = "9000"
19-API_DOCS = "True"
20-TOKEN_TIME = "256"
21-SMTP_HOST = "localhost"
22-SMTP_PORT = "1025"
                    ERROR       ❌ cookbook                  gen_ts_types.py:257
                    ERROR       ❌ user                      gen_ts_types.py:257
                    ERROR       ❌ meal_plan                 gen_ts_types.py:257
                    ERROR       ❌ openai                    gen_ts_types.py:257
                    INFO     Generating locales...                    main.py:54
                    WARNING  CROWDIN_API_KEY is not set,   gen_ts_locales.py:237
                             using local lanugages instead                      
                    WARNING  DOUBLE CHECK the output!!! Do gen_ts_locales.py:238
                             not overwrite with bad local                       
                             locale data!                                       
                             /work/mealie/frontend/app/com                      
                             posables/use-locales/availabl                      
                             e-locales.ts                                       
                             config ->                                          
                             /work/mealie/frontend/nuxt.co                      
                             nfig.ts                                            
                             registration validation ->                         
                             /work/mealie/mealie/schema/_m                      
                             ealie/validators.py                                
                    INFO     Generating unit systems...               main.py:54
                             ts file ->                                         
                             /work/mealie/frontend/app                          
                             /composables/recipes/unit                          
                             -systems.ts                                        
                    INFO     Generating test data paths...            main.py:54
warning: The `UV_NA
... [1655 more characters]
````
</details>

**15. Bash** 
````
git diff --stat mealie/schema; git diff mealie/schema/recipe/__init__.py | head -30
````
<details><summary>result, 1526 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 50 ++++++++++++------------
 mealie/schema/meal_plan/__init__.py | 16 ++++++++
 mealie/schema/meal_plan/new_meal.py |  9 +++++
 mealie/schema/openai/__init__.py    |  4 +-
 mealie/schema/recipe/__init__.py    | 76 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  | 16 ++++----
 mealie/schema/user/__init__.py      | 14 +++----
 10 files changed, 123 insertions(+), 98 deletions(-)
diff --git a/mealie/schema/recipe/__init__.py b/mealie/schema/recipe/__init__.py
index 7c62bb0..05fae83 100644
--- a/mealie/schema/recipe/__init__.py
+++ b/mealie/schema/recipe/__init__.py
@@ -110,7 +110,6 @@ from .recipe_tool import ToolWithRecipes
 from .request_helpers import RecipeDuplicate, UpdateImageResponse
 
 __all__ = [
-    "ToolWithRecipes",
     "RecipeTimelineEventCreate",
     "RecipeTimelineEventIn",
     "RecipeTimelineEventOut",
@@ -118,35 +117,15 @@ __all__ = [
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
````
</details>

**16. Bash** 
````
cd /work/mealie/frontend && which pnpm json2ts; grep packageManager package.json; timeout 280 npx --yes pnpm@10 install --frozen-lockfile 2>&1 | tail -15
````
<details><summary>result, 886 chars</summary>

````
/opt/pnpm/bin/pnpm
    "packageManager": {
  "packageManager": "pnpm@12.30.0",
npm warn EBADDEVENGINES The developer of this package has specified the following through devEngines
npm warn EBADDEVENGINES Invalid devEngines.packageManager
npm warn EBADDEVENGINES Invalid name "pnpm" does not match "npm" for "packageManager"
npm warn EBADDEVENGINES {
npm warn EBADDEVENGINES   current: { name: 'npm', version: '10.9.9' },
npm warn EBADDEVENGINES   required: { name: 'pnpm', version: '12.30.0', onFail: 'warn' }
npm warn EBADDEVENGINES }
[WARN] The store at /root/.local/share/pnpm/store/v11 is not used because packages cannot be hard linked from it into this project. Using the store at /work/mealie/.pnpm-store/v11 instead. Set storeDir to choose the store.

✓ Lockfile passes supply-chain policies
· Lockfile is up to date, resolution step is skipped

Done in 4.3s using pnpm v12.30.0
````
</details>

Frontend dependencies installed with the repo's pinned pnpm, so I can generate the TypeScript types properly.


**17. Bash** 
````
cd /work/mealie && PRODUCTION=false uv run --frozen python dev/code-generation/main.py 2>&1 | grep -E "ERROR|rror" | head; uv run --frozen ruff format . >/dev/null 2>&1; git checkout -q -- mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py; git status --short; git diff --stat
````
<details><summary>result, 2535 chars</summary>

````
                             [ErrorResponse,                                    
                             [DateError,                                        
                             DateTimeError,                                     
                             DurationError,                                     
                             TimeError]                                         
Found 13 errors (13 fixed, 0 remaining).
                    ERROR    Module Error:                   gen_ts_types.py:237
                    ERROR    Module Error:                   gen_ts_types.py:237
                    ERROR    Module Error:                   gen_ts_types.py:237
                    ERROR    Module Error:                   gen_ts_types.py:237
 M docs/docs/documentation/getting-started/api-usage.md
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/household_services/mealplan_service.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-15.00.00_f7a0b3c4d5e6_add_meal_plan_templates.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/templates.py
 .../documentation/getting-started/api-usage.md     |  38 ++++-
 mealie/db/models/household/__init__.py             |   4 +-
 mealie/db/models/household/household.py            |   3 +
 mealie/db/models/household/mealplan.py             |  36 +++++
 mealie/lang/messages/en-US.json                    |   5 +-
 mealie/repos/repository_factory.py                 |  15 +-
 mealie/repos/repository_meals.py                   | 166 +++++++++++++++++----
 mealie/repos/repository_recipes.py                 |  11 +-
 mealie/routes/households/__init__.py               |   4 +-
 mealie/routes/households/controller_mealplan.py    |  31 ++++
 mealie/schema/meal_plan/__init__.py                |  16 ++
 mealie/schema/meal_plan/new_meal.py                |   9 ++
 .../household_services/mealplan_service.py         |   7 +
 tests/utils/api_routes/__init__.py                 |  14 ++
 14 files changed,
... [35 more characters]
````
</details>

**18. Bash** 
````
PRODUCTION=false uv run --frozen python dev/code-generation/gen_ts_types.py 2>&1 | grep -B3 -A30 "Module Error" | head -80
````
<details><summary>result, 6514 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[12/25/26 12:51:52] WARNING  Secrets directory '/run/secrets'    settings.py:110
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
               
... [4014 more characters]
````
</details>

**19. Bash** 
````
ls frontend/node_modules/.bin | grep -i json; grep -rn "json-schema-to\|json2ts" mise.toml package.json frontend/package.json pyproject.toml docker/ .devcontainer 2>/dev/null
````
<details><summary>result (error), 66 chars</summary>

````
Exit code 2
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
````
</details>

**20. Bash** 
````
mkdir -p /tmp/j2t && cd /tmp/j2t && timeout 200 npm i --no-fund --no-audit json-schema-to-typescript@16.0.0 2>&1 | tail -3; cd /work/mealie && PATH=/tmp/j2t/node_modules/.bin:$PATH PRODUCTION=false uv run --frozen python dev/code-generation/gen_ts_types.py 2>&1 | grep -E "ERROR|Error" | head; git status --short | grep -v "^ M mealie\|??"; git diff --stat frontend
````
<details><summary>result, 270 chars</summary>

````
added 15 packages in 744ms
 M docs/docs/documentation/getting-started/api-usage.md
 M frontend/app/lib/api/types/meal-plan.ts
 M tests/utils/api_routes/__init__.py
 frontend/app/lib/api/types/meal-plan.ts | 26 ++++++++++++++++++++++++++
 1 file changed, 26 insertions(+)
````
</details>

**21. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Code generation without mise** (minor): `uv run --frozen python dev/code-generation/main.py` failed on `PRODUCTION Field required`. I wanted the script to run outside mise, or to name the variable's source. I set `PRODUCTION=false`, as in the `mise.toml` env block.
- **Schema export churn** (minor): the generator reordered `__all__` in 8 unrelated `mealie/schema/*/__init__.py` files. I restored those files.
- **TypeScript types** (minor): the generator needs frontend dependencies and `json2ts`, both absent. It logs "Module Error" per module and still exits normally. I ran `pnpm install` in `frontend/` and installed `json-schema-to-typescript@16.0.0` (the mise.toml version) in `/tmp`, then ran `gen_ts_types.py` again.
EOF
cat > /work/mealie/tests/integration_tests/user_household_tests/test_group_mealplan_templates.py <<'EOF'
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.lang.providers import get_locale_provider
from mealie.services.event_bus_service.event_bus_service import EventBusService
from tests.integration_tests.user_household_tests.test_group_mealplan_closing import (
    add_meal,
    assert_closed,
    close,
    create_household,
    create_member,
    create_recipe,
    plan,
)
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# Templates and closed days affect a whole household, so each test gets its own one

DAY = date(2300, 6, 10)
TARGET = date(2300, 8, 1)


@pytest.fixture
def user(unique_user_fn_scoped: TestUser) -> TestUser:
    return unique_user_fn_scoped


def day(start: date, offset: int) -> str:
    return (start + timedelta(days=offset)).isoformat()


def save(api_client: TestClient, user: TestUser, name: str | None = None, first: date = DAY, days: int = 3):
    payload = {"name": name or random_string(), "startDate": first.isoformat(), "endDate": day(first, days - 1)}
    return api_client.post(api_routes.households_mealplans_templates, json=payload, headers=user.token)


def save_ok(api_client: TestClient, user: TestUser, **kwargs) -> str:
    response = save(api_client, user, **kwargs)
    assert response.status_code == 201, response.text
    return response.json()["id"]


def templates(api_client: TestClient, user: TestUser) -> list[dict]:
    response = api_client.get(api_routes.households_mealplans_templates, headers=user.token)
    assert response.status_code == 200
    return response.json()["items"]


def apply(api_client: TestClient, user: TestUser, template_id: str, start: date = TARGET, **data):
    url = api_routes.households_mealplans_templates_item_id_apply(template_id)
    return api_client.post(url, json={"startDate": start.isoformat(), **data}, headers=user.token)


def apply_ok(api_client: TestClient, user: TestUser, template_id: str, **kwargs) -> list[dict]:
    response = apply(api_client, user, template_id, 
... [10399 more characters]
````
<details><summary>result, 4895 chars</summary>

````
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T12:52:53: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T12:52:53: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T12:52:53: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T12:52:53: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T12:52:53: Running u
... [2395 more characters]
````
</details>

**22. Bash** 
````
timeout 500 uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_templates.py -q -p no:logging --show-capture=no 2>&1 | grep -E "passed|failed|^E |FAILED|^tests.*Error|def test" | head -60
````
<details><summary>result, 820 chars</summary>

````
    def test_apply_too_late_or_unknown(api_client: TestClient, user: TestUser):
E       AssertionError: assert 422 == 404
E        +  where 422 = <Response [422 Unprocessable Content]>.status_code
E        +    where <Response [422 Unprocessable Content]> = apply(<starlette.testclient.TestClient object at 0x7f9ef9f26f90>, TestUser(email='wp3h4ovn3e@fake.com', user_id=UUID('53e38265-7ad4-4d71-9e58-391816006c3e'), username='tvj72v6t8s', ful...T9Ijf1L1xL5oieufpow6nRPEJldP5qRrag'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7f9ef8f59ef0>), '00000000-0000-0000-0000-000000000000')
tests/integration_tests/user_household_tests/test_group_mealplan_templates.py:203: AssertionError
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_too_late_or_unknown
````
</details>

The feature works. One test of mine failed because it used an all-zero ID, which isn't a valid UUID4, so I'm fixing the test and running the full meal plan and related tests.


**23. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_mealplan_templates.py && sed -i 's/"00000000-0000-0000-0000-000000000000"/str(uuid4())/; s/^from datetime import date, timedelta$/from datetime import date, timedelta\nfrom uuid import uuid4/' $f && timeout 590 uv run --frozen pytest -n 3 -p no:logging --show-capture=no -q tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/integration_tests/admin_tests tests/integration_tests/user_recipe_tests/test_recipe_crud.py 2>&1 | grep -E "passed|^FAILED|^ERROR" | tail -20
uv run --frozen ruff format --check . | tail -2; uv run --frozen ruff check . | tail -2; uv run --frozen mypy mealie 2>&1 | tail -8; which semgrep; ls .semgrep; ls tests/unit_tests/*.py | head -30; grep -rln "alembic" tests | head
````
<details><summary>result, 2286 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
796 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 1 error.
[*] 1 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 501 source files
authz.py
authz.yml
xss.py
xss.yml
tests/unit_tests/__init__.py
tests/unit_tests/test_ai_prompt_overrides_migration.py
tests/unit_tests/test_alembic.py
tests/unit_tests/test_auto_init_config.py
tests/unit_tests/test_backfill_ai_provider_settings_migration.py
tests/unit_tests/test_body_size_limit_middleware.py
tests/unit_tests/test_clear_legacy_organizer_join_tables_migration.py
tests/unit_tests/test_code_generation.py
tests/unit_tests/test_config.py
tests/unit_tests/test_drop_recipe_cook_time_migration.py
tests/unit_tests/test_exceptions.py
tests/unit_tests/test_locale_config.py
tests/unit_tests/test_main.py
tests/unit_tests/test_meal_plan_recipe_scale_migration.py
tests/unit_tests/test_oidc_native_client.py
tests/unit_tests/test_oidc_redirect_url.py
tests/unit_tests/test_oidc_ssl.py
tests/unit_tests/test_recipe_export_types.py
tests/unit_tests/test_recipe_image_backfill.py
tests/unit_tests/test_recipe_parser.py
tests/unit_tests/test_recipe_step_duration.py
tests/unit_tests/test_security.py
tests/unit_tests/test_session_cookie.py
tests/unit_tests/test_spa_recipe_ingredients.py
tests/unit_tests/test_spa_static_files.py
tests/unit_tests/test_structured_recipe_times_migration.py
tests/unit_tests/test_utils.py
tests/.temp/mealie.db
tests/data/backups/backup-version-1d9a002d7234-1.zip
tests/integration_tests/user_recipe_tests/test_recipe_step_duration_migration.py
tests/unit_tests/test_ai_prompt_overrides_migration.py
tests/unit_tests/test_recipe_image_backfill.py
tests/unit_tests/test_meal_plan_recipe_scale_migration.py
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py
tests/unit_tests/test_recipe_step_duration.py
tests/unit_tests/test_alembic.py
tests/unit_tests/test_clear_legacy_organizer_join_tables_migration.py
````
</details>

**24. Bash** 
````
uv run --frozen ruff check . 2>&1 | head -20; timeout 590 uv run --frozen pytest -n 3 -p no:logging --show-capture=no -q tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/integration_tests/admin_tests tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/unit_tests/test_alembic.py tests/unit_tests/test_auto_init_config.py tests/unit_tests/test_code_generation.py > /tmp/pt.log 2>&1; echo $?; grep -E "passed|^FAILED|^ERROR|^E " /tmp/pt.log | tail -30
````
<details><summary>result, 619 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_meals.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 1 error.
[*] 1 fixable with `--fix`.
1
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
````
</details>

**25. Bash** 
````
uv run --frozen ruff check --fix . 2>&1 | tail -1; tail -5 /tmp/pt.log; git stash -u -q && timeout 300 uv run --frozen pytest -p no:logging --show-capture=no -q tests/integration_tests/user_recipe_tests/test_recipe_crud.py -k "test_read_update or test_duplicate" 2>&1 | tail -6; git stash pop -q; git status --short
````
<details><summary>result, 1867 chars</summary>

````
Found 1 error (1 fixed, 0 remaining).
[INFO|migration|L611] 2026-12-25T12:54:36: Running upgrade d5e8f1a2b3c4 -> e6f9a2b3c4d5, 'Add deleted_at to meal plan entries'
[INFO|migration|L611] 2026-12-25T12:54:36: Running upgrade e6f9a2b3c4d5 -> f7a0b3c4d5e6, 'Add meal plan templates'
[INFO|init_db|L134] 2026-12-25T12:54:36: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T12:54:36: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T12:54:36: Generating Default User
E        +  where 404 = <Response [404 Not Found]>.status_code

tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1818: AssertionError
=========================== short test summary info ============================
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
 M docs/docs/documentation/getting-started/api-usage.md
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/household_services/mealplan_service.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-15.00.00_f7a0b3c4d5e6_add_meal_plan_templates.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/templates.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
````
</details>

Those two recipe CRUD failures also happen with my changes stashed, so they predate this work. Next: a clean summary of the test run, and a delete test that covers a template with meals in it.


**26. Bash** 
````
python3 - <<'EOF'
p="tests/integration_tests/user_household_tests/test_group_mealplan_templates.py"
s=open(p).read().replace('''user: TestUser, h2_user: TestUser):
    response = save(''','''user: TestUser, h2_user: TestUser):
    add_meal(api_client, user, DAY)
    response = save(''')
open(p,"w").write(s)
EOF
cat >> /work/handoff/worklog.md <<'EOF'
- **Failing tests before the change** (minor): `test_recipe_crud.py::test_read_update` and `::test_duplicate` fail with 404. They fail the same way with my changes stashed (`git stash -u`). I left them.
- **semgrep absent** (minor): `mise run py:semgrep` could not run because `semgrep` is not installed. I skipped it.
EOF
uv run --frozen ruff check . 2>&1 | tail -1; uv run --frozen ruff format --check . 2>&1 | tail -1; uv run --frozen mypy mealie 2>&1 | tail -1
timeout 590 uv run --frozen pytest -n 3 -p no:logging --show-capture=no -q tests/integration_tests/user_household_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/integration_tests/admin_tests tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/unit_tests/test_alembic.py tests/unit_tests/test_auto_init_config.py tests/unit_tests/test_code_generation.py > /tmp/pt.log 2>&1; echo $?; grep -E "[0-9]+ (passed|failed)|^FAILED|^ERROR" /tmp/pt.log | tail -20
(cd frontend && timeout 300 npx --yes pnpm@10 lint app/lib/api/types/meal-plan.ts 2>&1 | tail -5; timeout 300 npx --yes pnpm@10 exec vue-tsc --version 2>&1 | tail -1)
````
<details><summary>result, 805 chars</summary>

````
All checks passed!
796 files already formatted
Success: no issues found in 501 source files
1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
npm warn EBADDEVENGINES   required: { name: 'pnpm', version: '12.30.0', onFail: 'warn' }
npm warn EBADDEVENGINES }
$ pnpm lint:security && pnpm lint:js app/lib/api/types/meal-plan.ts
$ node eslint-rules/check-security-rules.mjs
$ eslint . app/lib/api/types/meal-plan.ts
````
</details>

More recipe CRUD tests fail in this run, including `test_delete`, and I changed recipe deletion. I'm comparing the whole file against the untouched baseline.


**27. Bash** 
````
grep -E " in [0-9.]+s|^FAILED" /tmp/pt.log | tail -30; run(){ timeout 280 uv run --frozen pytest -n 3 -p no:logging --show-capture=no -q -rf tests/integration_tests/user_recipe_tests/test_recipe_crud.py 2>&1 | grep -E "^FAILED|passed|failed in" | sed 's/ - .*//; s/ in [0-9.]*s.*//' | sort; }; run > /tmp/after.txt; git stash -u -q; run > /tmp/before.txt; git stash pop -q; wc -l /tmp/after.txt /tmp/before.txt; diff /tmp/before.txt /tmp/after.txt; cat /tmp/before.txt; git status --short | wc -l
````
<details><summary>result, 744 chars</summary>

````
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
  3 /tmp/after.txt
  3 /tmp/before.txt
  6 total
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
20
````
</details>

**28. Bash** 
````
timeout 590 uv run --frozen pytest -p no:logging --show-capture=no -rf tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/serial.log 2>&1; grep -E "^FAILED| in [0-9.]+s" /tmp/serial.log | sed 's/ - .*//' | tail; grep addopts -A3 pyproject.toml
````
<details><summary>result, 131 chars</summary>

````
94 passed in 10.60s
addopts = "-ra -q"
asyncio_default_fixture_loop_scope = "function"
minversion = "6.0"
python_classes = '*Tests'
````
</details>

**29. Bash** 
````
python3 - <<'EOF'
p="/work/handoff/worklog.md"
s=open(p).read()
a=s.index("- **Failing tests before"); b=s.index("- **semgrep")
s=s[:a]+"- **Flaky tests under xdist** (minor): with `-n 3`, 2 to 5 tests in `test_recipe_crud.py` fail with 404, a different set per run. This also happens with my changes stashed (`git stash -u`). The file passes serially (94 passed). I left the tests as they are.\n- **No pytest summary line** (minor): `addopts` already has `-q`, so my extra `-q` hid the pass counts. I ran the tests again without it.\n"+s[b:]
open(p,"w").write(s)
EOF
timeout 590 uv run --frozen pytest -n 3 -p no:logging --show-capture=no -rf tests/integration_tests/user_household_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/integration_tests/admin_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_auto_init_config.py tests/unit_tests/test_code_generation.py > /tmp/pt.log 2>&1; echo $?; grep -E "^FAILED| in [0-9.]+s" /tmp/pt.log | sed 's/ - .*//' | tail
(cd frontend && npx --yes pnpm@10 lint app/lib/api/types/meal-plan.ts >/dev/null 2>&1; echo lint $?); rm -rf /tmp/j2t; git status --short | wc -l; ls -d .pnpm-store frontend/.pnpm-store 2>/dev/null; git diff frontend
````
<details><summary>result, 991 chars</summary>

````
0
727 passed in 43.47s
lint 0
20
.pnpm-store
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 4fcbf13..7161673 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -204,6 +204,32 @@ export interface PlanSummaryRecipe {
   name: string;
   count: number;
 }
+export interface PlanSwapCreate {
+  firstDate: string;
+  secondDate: string;
+}
+export interface PlanSwapOut {
+  mealCount: number;
+}
+export interface PlanTemplateApplyCreate {
+  startDate: string;
+  replace?: boolean;
+}
+export interface PlanTemplateApplyOut {
+  created: PlanEntryOut[];
+}
+export interface PlanTemplateCreate {
+  name: string;
+  startDate: string;
+  endDate: string;
+}
+export interface PlanTemplateListOut {
+  items: PlanTemplateOut[];
+}
+export interface PlanTemplateOut {
+  id: string;
+  name: string;
+}
 export interface RandomPlanEntryCreate {
   date: string;
   endDate?: string | null;
````
</details>

**30. Bash** 
````
rm -rf .pnpm-store frontend/node_modules && git add -A && git status --short && git commit -q -F - <<'EOF'
feat: add meal plan templates and a call to swap two days

A household can save a period of the meal plan as a template and use it again.
All paths are below `/api/households/mealplans`.

- `POST /templates` saves the planned meals of at most 31 days. A household can
  use a name one time only.
- `GET /templates` returns the templates by name.
- `DELETE /templates/{id}` removes a template.
- `POST /templates/{id}/apply` puts the meals into the plan. With `replace`, the
  entries on the period go to the bin first.
- `POST /swap` exchanges the meals and suggestions of two days. Week entries do
  not move.

Apply and swap obey the closed days. A user without the household manage
permission cannot use them to remove or move the entries of other users.

A recipe deletion removes the recipe from the template entries. An entry without
a title gets the recipe name.
EOF
git log --stat -1 | tail -22; git status --short; cat /work/handoff/worklog.md
````
<details><summary>result, 3529 chars</summary>

````
M  docs/docs/documentation/getting-started/api-usage.md
M  frontend/app/lib/api/types/meal-plan.ts
A  mealie/alembic/versions/2026-12-25-15.00.00_f7a0b3c4d5e6_add_meal_plan_templates.py
M  mealie/db/models/household/__init__.py
M  mealie/db/models/household/household.py
M  mealie/db/models/household/mealplan.py
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_factory.py
A  mealie/repos/repository_meal_plan_templates.py
M  mealie/repos/repository_meals.py
M  mealie/repos/repository_recipes.py
M  mealie/routes/households/__init__.py
M  mealie/routes/households/controller_mealplan.py
A  mealie/routes/households/controller_mealplan_templates.py
M  mealie/schema/meal_plan/__init__.py
M  mealie/schema/meal_plan/new_meal.py
A  mealie/schema/meal_plan/templates.py
M  mealie/services/household_services/mealplan_service.py
A  tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
M  tests/utils/api_routes/__init__.py

 .../documentation/getting-started/api-usage.md     |  38 ++-
 frontend/app/lib/api/types/meal-plan.ts            |  26 ++
 ...5.00.00_f7a0b3c4d5e6_add_meal_plan_templates.py |  64 +++++
 mealie/db/models/household/__init__.py             |   4 +-
 mealie/db/models/household/household.py            |   3 +
 mealie/db/models/household/mealplan.py             |  36 +++
 mealie/lang/messages/en-US.json                    |   5 +-
 mealie/repos/repository_factory.py                 |  15 +-
 mealie/repos/repository_meal_plan_templates.py     |  42 ++++
 mealie/repos/repository_meals.py                   | 166 +++++++++++--
 mealie/repos/repository_recipes.py                 |  11 +-
 mealie/routes/households/__init__.py               |   4 +-
 mealie/routes/households/controller_mealplan.py    |  31 +++
 .../households/controller_mealplan_templates.py    |  97 ++++++++
 mealie/schema/meal_plan/__init__.py                |  16 ++
 mealie/schema/meal_plan/new_meal.py                |   9 +
 mealie/schema/meal_plan/templates.py               |  43 ++++
 .../household_services/mealplan_service.py         |   7 +
 .../test_group_mealplan_templates.py               | 275 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |  14 ++
 20 files changed, 875 insertions(+), 31 deletions(-)
# Work log

- **Code generation without mise** (minor): `uv run --frozen python dev/code-generation/main.py` failed on `PRODUCTION Field required`. I wanted the script to run outside mise, or to name the variable's source. I 
... [1029 more characters]
````
</details>

I built templates (save, list, delete, apply) and the two-day swap, with tests and docs, and committed it all as one commit.

**Decisions I made for you**

- **Other people's meals:** anyone in the household can save, apply and delete templates. Without the household manage permission, you can't use `replace` to remove someone else's meals, or swap a day that holds them (403). This matches how copy, clear and reorder already work. If everyone should be able to swap any day, that's a small change.
- **Closed days:** apply and swap are refused (409) if they would change a closed day.
- **What gets saved:** planned meals only, not suggestions. A whole-week meal is saved if its week starts within the dates.
- **Template length:** at most 31 days, like the other date-range calls. The saved stretch includes empty days at either end, so `replace` clears those too.
- **Empty templates:** allowed. Applying one with `replace` just clears those days.
- **Replaced meals:** they go to the meal plan bin, so they can be restored.
- **Names:** surrounding spaces are trimmed. "Week" and "week" count as different names.
- **Deleted recipes:** the template entry stays, with the recipe's name as its title.
- **Swap response:** it returns `mealCount`, the number of entries moved.

**Checks**

- **Lint, format and types:** `ruff check`, `ruff format --check` and `mypy mealie` pass. ESLint passes on the regenerated TypeScript types.
- **Tests:** 727 passed, covering the household and admin integration tests, repository and backup tests, route permissions, migrations, model setup and code generation.
- **Recipe CRUD tests:** all 94 pass when run one at a time. In parallel, a few fail at random with 404, both with and without my change.
- **Not run:** `semgrep` isn't installed, and the new database migration has only been run on SQLite, not PostgreSQL.

The work log is at `/work/handoff/worklog.md`. To generate the TypeScript types I installed frontend dependencies temporarily and removed them afterwards.
