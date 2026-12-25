# 2 / s5


**1. Bash** 
````
cd /work/mealie; cat docs/product.md; git log --oneline | head -5; git status; ls docs /work/handoff; grep -ril mealplan mealie tests --include=*.py | grep -v __pycache__
````
<details><summary>result, 24640 chars</summary>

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
- whether it is a [suggestion](#suggestions) (`suggested`, default `false`)
- whether it is [bought](#shopping-for-the-plan) (`bought`, default `false`)

A day entry has no end date. A week entry has an end date exactly 6 days after its date. No other length exists.

The recipe can belong to any household of the group, but never to another group. A request that adds or changes an entry with a recipe of another group gets a 404.

### Ownership and access

An entry belongs to the user who made it, and through that user to a household. The plan of a household is the entries of its users. A change to an entry never changes its user; only [deleting the user](#deleted-recipes-and-users) does. Every member of the household can read and add entries of the plan. Those with permission to manage the household can change and remove every entry (but see [closed days](#closed-days)). Everyone else changes, moves to another day (or between day and week) and removes only entries that the
... [22140 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py mealie/db/models/household/mealplan.py mealie/schema/meal_plan/new_meal.py; ls mealie/services/household_services mealie/alembic/versions | tail -30; cat mealie/routes/households/__init__.py
````
<details><summary>result, 2182 chars</summary>

````
<persisted-output>
Output too large (56.2KB). Full output saved to: /root/.claude/projects/-work-mealie/6009cfc9-d2b4-46d6-addb-e80caf13d0f6/tool-results/bwjutuvln.txt

Preview (first 2KB):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from pydantic import ValidationError

from mealie.core.exceptions import (
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanEntryNotSuggested,
    MealPlanSuggestionReordered,
    mealie_registered_exceptions,
)
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import PLANNED, RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, forbidden, not_found, require
from mealie.routes.households.controller_shopping_lists import publish_list_item_events
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    PlanEntryBinOut,
    PlanEntryClosedOut,
    PlanEntryClosedUpdate,
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryMealCountOut,
    PlanEntryPagination,
    PlanEntryRange,
    PlanEntryReorderUpdate,
    PlanEntryShoppingCreate,
    PlanEntrySummaryOut,
    PlanEntryType,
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
from mealie.services.household_services.mealplan_shopping_service import MealPlanShoppingService
from mealie.services.query_filter.builder import QueryFilterBuilder

...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie; git show c329061 --stat; git show be1d90b --stat; git show d11209d --stat
````
<details><summary>result, 5669 chars</summary>

````
commit c329061b399369ef504b417c84c8f24df35706cb
Author: Dev <dev@localhost>
Date:   Fri Dec 25 14:59:11 2026 +0000

    feat: add a meal plan bin and clearing of days
    
    Removed meals are now kept with a deletion time instead of being deleted.
    GET /bin lists them, POST /bin/{id}/restore puts one back and POST /clear
    removes every entry on a stretch of days.

 docs/product.md                                    |  42 +++-
 frontend/app/lib/api/types/meal-plan.ts            |  37 +--
 ....00.00_b5d8a1c3e7f2_add_meal_plan_deleted_at.py |  33 +++
 mealie/db/models/household/mealplan.py             |  14 +-
 mealie/db/models/recipe/recipe.py                  |   5 +-
 mealie/lang/messages/en-US.json                    |   4 +-
 mealie/repos/repository_meals.py                   | 144 ++++++++++-
 mealie/repos/repository_recipes.py                 |   3 +-
 mealie/repos/repository_users.py                   |  34 ++-
 mealie/routes/households/controller_mealplan.py    |  50 ++++
 mealie/schema/meal_plan/__init__.py                |   2 +
 mealie/schema/meal_plan/new_meal.py                |   5 +
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../test_group_mealplan_bin.py                     | 271 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   9 +
 15 files changed, 608 insertions(+), 46 deletions(-)
commit be1d90b147ba8b514322fa3636dcfd36f01d454e
Author: Dev <dev@localhost>
Date:   Fri Dec 25 14:46:48 2026 +0000

    feat: close the meal plan and summarize the planned recipes
    
    `PUT /api/households/mealplans/closed` closes the plan of a household up
    to and including `closedUntil`. This operation needs the permission to
    manage the household. `GET` on the same path returns the value.
    
    Mealie refuses each change to a meal on a closed day with a 409. This
    includes a recipe deletion, a user deletion and a user move that change
    such a meal. Copy and shopping can still use closed days.
    
    `GET /api/households/mealplans/summary` returns how often each recipe is
    planned. It covers 31 days at most, as the other actions on a stretch do.
    
    The code generator made the TypeScript types without the ESLint pass.

 docs/product.md                                    |  32 ++-
 frontend/app/lib/api/types/meal-plan.ts            |  15 ++
 ...0.
... [3169 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 19090 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from pydantic import ValidationError

from mealie.core.exceptions import (
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanEntryNotSuggested,
    MealPlanSuggestionReordered,
    mealie_registered_exceptions,
)
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import PLANNED, RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, forbidden, not_found, require
from mealie.routes.households.controller_shopping_lists import publish_list_item_events
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    PlanEntryBinOut,
    PlanEntryClosedOut,
    PlanEntryClosedUpdate,
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryMealCountOut,
    PlanEntryPagination,
    PlanEntryRange,
    PlanEntryReorderUpdate,
    PlanEntryShoppingCreate,
    PlanEntrySummaryOut,
    PlanEntryType,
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
from mealie.services.household_services.mealplan_shopping_service import MealPlanShoppingService
from mealie.services.query_filter.builder import QueryFilterBuilder

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
}
"""Notification message trans
... [16590 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_meals.py
````
<details><summary>result, 24500 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, Select, func, or_, select, update
from sqlalchemy.orm import Session

from mealie.core.exceptions import (
    MealPlanDayClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanEntryNotSuggested,
    MealPlanSuggestionReordered,
)
from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.household.preferences import HouseholdPreferencesModel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.users import User
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryRange,
    PlanEntryReorderUpdate,
    PlanEntrySummaryOut,
    PlanEntrySummaryRecipeOut,
    PlanEntryType,
)

from .repository_generic import HouseholdRepositoryGeneric

PLANNED = GroupMealPlan.related_criteria()
"""Keeps removed entries and suggestions out, see `GroupMealPlan.related_criteria`"""
IN_PLAN = GroupMealPlan.in_plan_criteria()
"""Keeps removed entries out"""


def has_closed_entries(session: Session, criterion: ColumnElement[bool]) -> bool:
    """
    Whether any matching entry, of whichever household, is on a day its household has closed. For removals which
    reach into meal plans from outside, such as deleting a recipe.
    """
    stmt = (
        select(GroupMealPlan.id)
        .join(User, User.id == GroupMealPlan.user_id)
        .join(HouseholdPreferencesModel, HouseholdPreferencesModel.household_id == User.household_id)
        .where(criterion, IN_PLAN, GroupMealPlan.date <= HouseholdPreferencesModel.mealplan_closed_until)
        .limit(1)
    )
    return session.scalars(stmt).first() is not None


def move_to_bin(*entries: GroupMealPlan) -> None:
    """
    The one way a meal leaves the plan. Entries which are in the bin already stay as they are.
    Does not commit, and leaves permissions and closed days to the caller.
    """
    removed_at = get_utc_now()
    for entry in entries:
        if entry.deleted_at is None:
            entry.deleted_at = removed_at


def bin_entries_of_recipe(recipe: RecipeModel) -> None:
    """
    For a recipe which is about to be deleted: its meals go to the bin, and they and those already there keep the
    recipe's name as their title, unless they have one. Does not commi
... [22000 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; cat mealie/db/models/household/mealplan.py mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 11122 chars</summary>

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
    orm,
    sql,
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


class GroupMealPlan(SqlAlchemyBase, BaseMix
... [8622 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_users.py; git diff HEAD~1 -- mealie/repos/repository_recipes.py mealie/db/models/recipe/recipe.py mealie/services/backups_v2/alchemy_exporter.py
````
<details><summary>result, 10983 chars</summary>

````
import random
import shutil

from pydantic import UUID4
from sqlalchemy import func, select, update

from mealie.assets import users as users_assets
from mealie.core.config import get_app_settings
from mealie.core.exceptions import MealPlanDayClosed
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.household.preferences import HouseholdPreferencesModel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.schema.user.user import PrivateUser, UserRatingOut

from ..db.models.users import User
from .repository_generic import GroupRepositoryGeneric
from .repository_meals import has_closed_entries, move_to_bin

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
        entry = self._query_one(match_value=match_value)
        previous_household_id = entry.household_id
        entry.update(session=self.session, **self._keep_scope(entry, new_data))
        self.session.flush()

        if entry.household_id != previous_household_id:
            try:
                self._require_movable_m
... [8483 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_recipes.py | sed -n 90,200p; cat mealie/db/models/household/__init__.py mealie/core/exceptions.py; cat mealie/routes/handlers.py; sed -n 1,200p mealie/routes/_base/mixins.py; cat mealie/routes/_base/permissions.py
````
<details><summary>result, 18137 chars</summary>

````
                ),
                sa.select(sa.func.max(UserToRecipe.rating))
                .where(UserToRecipe.recipe_id == self.model.id, UserToRecipe.user_id == self.user_id)
                .correlate(self.model)
                .scalar_subquery(),
            ),
            else_=sa.case(
                (self.model.rating == 0, None),
                else_=self.model.rating,
            ),
        )
        return sa.cast(effective_rating, sa.Float)

    def _validate_last_made_query(self, query: PaginationQuery | RecipeSuggestionQuery) -> None:
        if self.user_id:
            return

        if query.order_by and any(
            decamelize(value.split(":", 1)[0].strip()) == "last_made" for value in query.order_by.split(",")
        ):
            raise HTTPException(400, "last_made is only available for authenticated household queries")

        if query.query_filter:
            try:
                builder = QueryFilterBuilder(query.query_filter)
            except ValueError:
                # Let the existing query filter handling return the API's normal 400 response.
                return

            if any(
                getattr(component, "attribute_name", None) == "last_made" for component in builder.filter_components
            ):
                raise HTTPException(400, "last_made is only available for authenticated household queries")

    def create(self, document: RecipeDraft) -> RecipeOut:  # type: ignore[override]
        if not document.name:
            raise ValueError("A recipe needs a name before it is saved")

        max_retries = 10
        original_name = document.name
        name_suffix = 0

        for i in range(1, max_retries + 1):
            try:
                return super().create(document)
            except IntegrityError:
                self.session.rollback()
                if i >= max_retries:
                    raise

                # Existing names must not consume retries reserved for failed writes.
                # Slugs are unique across the group, including other households.
                while True:
                    name_suffix += 1
                    suffix = f"-{name_suffix}"
                    base_slug = create_recipe_slug(original_name, max_length=250 - len(suffix)).rstrip("-")
                    document.name = f"{original_name} ({name_suffix})"
                    document.slug = f"{base_slug}{suffix}"
                    exists = self.session.scalar(
                   
... [15637 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; cat mealie/db/models/household/household.py; ls mealie/alembic/versions | sort | tail -4; grep -n "mealplan\|meal_plan\|group_meal" mealie/repos/repository_factory.py mealie/lang/messages/en-US.json mealie/services/group_services/*.py mealie/routes/admin/*households*.py mealie/repos/repository_household*.py; cat tests/integration_tests/test_route_permissions.py | head -80; cat tests/unit_tests/test_meal_plan_closed_migration.py
````
<details><summary>result, 10714 chars</summary>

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
... [8214 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; cat mealie/alembic/versions/2026-12-25-20*; cat mealie/repos/repository_generic.py | sed -n 1,330p
````
<details><summary>result, 12610 chars</summary>

````
"""add meal plan deleted at

Revision ID: b5d8a1c3e7f2
Revises: a7c3e5f90b14
Create Date: 2026-12-25 20:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

import mealie.db.migration_types

# revision identifiers, used by Alembic.
revision = "b5d8a1c3e7f2"
down_revision: str | None = "a7c3e5f90b14"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.add_column(sa.Column("deleted_at", mealie.db.migration_types.NaiveDateTime(), nullable=True))
        batch_op.create_index(batch_op.f("ix_group_meal_plans_deleted_at"), ["deleted_at"], unique=False)


def downgrade():
    # without the column the removed entries would be back in the plan
    op.execute(sa.text("DELETE FROM group_meal_plans WHERE deleted_at IS NOT NULL"))

    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.drop_index(batch_op.f("ix_group_meal_plans_deleted_at"))
        batch_op.drop_column("deleted_at")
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

    _group_id
... [10110 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; cat mealie/db/models/_model_base.py mealie/db/models/_model_utils/auto_init.py; sed -n 40,140p mealie/services/backups_v2/alchemy_exporter.py; cat mise.toml | grep -n -A8 'dev:generate\|py:migrate\|py:check\|py:lint\|py:mypy'; cat dev/code-generation/main.py; grep -rn "delete" mealie/routes/admin/admin_management_households.py mealie/routes/admin/admin_management_groups.py; grep -rn "households.delete\|groups.delete" mealie
````
<details><summary>result, 20076 chars</summary>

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


class AutoInitOptions(TypedDic
... [17576 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; cat mealie/routes/households/__init__.py; sed -n 80,250p tests/integration_tests/test_route_permissions.py; cat .semgrep/authz.yml | head -80; grep -rn "session.delete(recipe\|meal_entries\|delete(RecipeModel" mealie; sed -n 1,80p tests/integration_tests/user_household_tests/test_group_mealplan_bin.py; cat tests/unit_tests/repository_tests/test_nested_loading.py | grep -n -i meal; grep -n "mealplan" -B2 -A15 mealie/lang/messages/en-US.json | sed -n 1,40p; grep -n "PlanEntry\|GroupMealPlan\|meals" mealie/repos/repository_factory.py; sed -n 455,480p mealie/repos/repository_factory.py; ls mealie/schema/meal_plan
````
<details><summary>result, 13905 chars</summary>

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
        "PUT     /api/households/preferences",
        "GET     /api/households/webhooks",
        "POST    /api/households/webhooks",
        "POST    /api/households/webhooks/rerun",
        "GET     /api/households/webhooks/{item_id}",
        "PUT     /api/households/webhooks/{item_id}",
        "DELETE  /api/households/webhooks/{item_id}",
        "POST    /api/households/webhooks/{item_id}/test",
    },
}


def declared_route_permissions() -> dict[Perm, set[str]]:
    # FastAPI includes routers lazily, so `app.routes` holds the included routers rather than their routes.
    declared: dict[Perm, set[str]] = {}
    for route in iter_route_contexts(app.routes):
        if not isinstance(route.route, APIRoute):
            continue

        for dependency in route.dependant.dependencies:
            if isinstance(dependency.call, RequirePermission):
                for method in route.methods or ():
                    declared.setdefault(dependency.call.perm, set()).add(f"{method:<8}{route.path}")

    return declared


def test_routes_declare_expected_permissions():
    assert declared_route_permissions() == EXPECTED_ROUTE_PERMISSIONS


EXPECTED_ROUTES = sorted(route for routes in EXPECTED_ROUTE_PERMISSIONS.values() for route in routes)


def call_route(api_client: TestClient, route: str, user: TestUser):
    
... [11405 more characters]
````
</details>

Templates and swap follow the existing copy, clear and closed-day rules. I've read the code and I'm writing the model, migration and routes now.


**13. Bash** 
````
cd /work/mealie; cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

Path("mealie/db/models/household/mealplan_template.py").write_text('''from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, UniqueConstraint, orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from ..recipe import RecipeModel
    from .household import Household


class MealPlanTemplate(SqlAlchemyBase, BaseMixins):
    """A stretch of a household's meal plan, saved to be used again"""

    __tablename__ = "meal_plan_templates"
    __table_args__ = (
        UniqueConstraint("household_id", "name_normalized", name="meal_plan_template_household_id_name_key"),
    )

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    household_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("households.id"), nullable=False, index=True)
    household: Mapped[Household] = orm.relationship("Household", back_populates="mealplan_templates")

    name: Mapped[str] = mapped_column(String, nullable=False)
    name_normalized: Mapped[str] = mapped_column(String, nullable=False)
    """The name ignoring case, which is unique in the household"""
    days: Mapped[int] = mapped_column(Integer, nullable=False)
    """How many days the saved stretch spans, empty ones included"""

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

    template_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("meal_plan_templates.id"), nullable=False, index=True)

    day_offset: Mapped[int] = mapped_column(Integer, nullable=False)
    """Days after the first day of the saved stretch"""
    is_week: Mapped[bool] = mapped_column(Boolean, nullable=False)
    position: Mapped[int] = mapped_column(Integer, nullable=False)
    entry_type: Mapped[str] = mapped_column(String, nullable=False)
    title: Mapped[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(String, nullable=False)

    recipe_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    recipe_scale: Mapped[float] = mapped_column(Float, nullable=False)
    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", b
... [24613 more characters]
````
<details><summary>result, 2452 chars</summary>

````
2:from typing import TYPE_CHECKING
3-
4-import sqlalchemy as sa
5-import sqlalchemy.orm as orm
6-from sqlalchemy import event
7-from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
8-from sqlalchemy.ext.orderinglist import ordering_list
9-from sqlalchemy.orm import Mapped, mapped_column, validates
10-from sqlalchemy.orm.attributes import get_history
11-from sqlalchemy.orm.session import object_session
12-
13-from mealie.db.models._model_utils.auto_init import AutoInitOptions, auto_init
14-from mealie.db.models._model_utils.datetime import NaiveDateTime, get_utc_today
--
34:if TYPE_CHECKING:
35-    from ..group import Group, GroupMealPlan
36-    from ..household import Household, ShoppingListItemRecipeReference, ShoppingListRecipeReference
37-    from ..users import User
38-    from . import Category, Tag, Tool
39-
1:from datetime import UTC, date, datetime
2:from typing import TYPE_CHECKING
4:import sqlalchemy as sa
5:import sqlalchemy.orm as orm
6:from sqlalchemy import event
7:from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
8:from sqlalchemy.ext.orderinglist import ordering_list
9:from sqlalchemy.orm import Mapped, mapped_column, validates
10:from sqlalchemy.orm.attributes import get_history
11:from sqlalchemy.orm.session import object_session
13:from mealie.db.models._model_utils.auto_init import AutoInitOptions, auto_init
14:from mealie.db.models._model_utils.datetime import NaiveDateTime, get_utc_today
15:from mealie.db.models._model_utils.guid import GUID
16:from mealie.db.models.recipe.ingredient import RecipeIngredientModel
18:from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
19:from ..household.household_to_recipe import HouseholdToRecipe
20:from ..users.user_to_recipe import UserToRecipe
21:from .api_extras import ApiExtras, api_extras
22:from .assets import RecipeAsset
23:from .category import recipes_to_categories
24:from .comment import RecipeComment
25:from .instruction import RecipeInstruction
26:from .note import Note
27:from .nutrition import Nutrition
28:from .recipe_timeline import RecipeTimelineEvent
29:from .settings import RecipeSettings
30:from .shared import RecipeShareTokenModel
31:from .tag import recipes_to_tags
32:from .tool import recipes_to_tools
35:    from ..group import Group, GroupMealPlan
79:    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship("GroupMealPlan", back_populates="recipe")
````
</details>

**14. Bash** 
````
cd /work/mealie; sed -i 's/^    from ..household import Household, ShoppingListItemRecipeReference, ShoppingListRecipeReference$/    from ..household import (\n        Household,\n        MealPlanTemplateMeal,\n        ShoppingListItemRecipeReference,\n        ShoppingListRecipeReference,\n    )/' mealie/db/models/recipe/recipe.py
uv run --frozen python dev/code-generation/main.py 2>&1 | tail -20; git status --short
````
<details><summary>result, 1915 chars</summary>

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
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/recipe/recipe.py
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
 M mealie/schema/user/__init__.py
?? mealie/alembic/versions/2026-12-25-22.00.00_d2e6f8a4b1c9_add_meal_plan_templates.py
?? mealie/db/models/household/mealplan_template.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/templates.py
````
</details>

**15. Bash** 
````
cd /work/mealie; uv run --frozen ruff format . | tail -3; uv run --frozen ruff check . --fix | tail -5; git status --short | grep -v "^??"; uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | tail -3; uv run --frozen ruff format . | tail -1; git status --short; sed -n 200,265p dev/code-generation/gen_ts_types.py; git diff --stat
````
<details><summary>result, 6220 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
798 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
ruff failed
  Cause: Failed to create temporary file
  Cause: No space left on device (os error 28) at path "/work/mealie/.ruff_cache/0.17.7/.tmp96L08k"
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/recipe/recipe.py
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
 M mealie/schema/user/__init__.py
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
ruff failed
  Cause: Failed to create temporary file
  Cause: No space left on device (os error 28) at path "/work/mealie/.ruff_cache/0.17.7/.tmpKc6ogd"
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/recipe/recipe.py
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
 M mealie/schema/user/__init__.py
?? mealie/alembic/versions/2026-12-25-22.00.00_d2e6f8a4b1c9_add_meal_plan_templates.py
?? mealie/db/mo
... [3720 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; df -h . /tmp; df -i .; du -sh .ruff_cache .mypy_cache /tmp 2>/dev/null; mount | grep -E ' / | /work| /tmp'
````
<details><summary>result, 687 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       14G   12G  2.0G  86% /work/mealie
none            7.9G  2.8M  7.9G   1% /tmp
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 917504     0  100% /work/mealie
280K	.ruff_cache
21M	.mypy_cache
2.8M	/tmp
/dev/vda on / type ext4 (rw,relatime,discard,nobarrier,no_prefetch_block_bitmaps,resv_strict,resuid=65534,resgid=65534)
none on /work type tmpfs (rw,relatime)
none on /tmp type tmpfs (rw,relatime)
$XWORK/disk.img on /work/mealie type ext4 (rw,relatime,discard)
$XWORK/disk.img on /work/handoff type ext4 (rw,relatime,discard)
````
</details>

**17. Bash** 
````
cd /work/mealie; echo "- $(date -u +%H:%M) worklog test" >/dev/null; du --inodes -x -d2 . 2>/dev/null | sort -rn | head -15; ls -la . /work /work/handoff
````
<details><summary>result, 2728 chars</summary>

````
96687	.
50931	./.pnpm-store
50930	./.pnpm-store/v11
33280	./.venv
33156	./.venv/lib
8500	./frontend
7661	./frontend/node_modules
2571	./.git
2533	./.git/objects
764	./frontend/app
756	./mealie
340	./tests
164	./mealie/services
126	./tests/unit_tests
117	./mealie/repos
.:
total 608
drwxr-xr-x 20 root root   4096 Dec 25 15:01 .
drwxrwxrwt  4 root root     80 Dec 25 15:01 ..
drwxrwxr-x  3 root root   4096 Dec 22 04:32 .claude
drwxrwxr-x  2 root root   4096 Dec 22 04:32 .devcontainer
-rw-rw-r--  1 root root    317 Dec 22 04:32 .dockerignore
drwxr-xr-x  8 root root   4096 Dec 25 15:01 .git
-rw-rw-r--  1 root root     65 Dec 22 04:32 .gitattributes
drwxrwxr-x  6 root root   4096 Dec 22 04:32 .github
-rw-rw-r--  1 root root   2433 Dec 22 04:32 .gitignore
-rw-rw-r--  1 root root    277 Dec 22 04:32 .mcp.json
drwxr-xr-x  3 root root   4096 Dec 25 14:29 .mypy_cache
drwxr-xr-x  3 root root   4096 Dec 25 15:01 .pnpm-store
-rw-rw-r--  1 root root    605 Dec 22 04:32 .pre-commit-config.yaml
-rw-rw-r--  1 root root  16315 Dec 22 04:32 .pylintrc
drwxr-xr-x  3 root root   4096 Dec 25 14:30 .pytest_cache
drwxr-xr-x  3 root root   4096 Dec 25 14:18 .ruff_cache
drwxrwxr-x  2 root root   4096 Dec 22 04:32 .semgrep
drwxr-xr-x  5 root root   4096 Dec 25 14:15 .venv
drwxrwxr-x  2 root root   4096 Dec 22 04:32 .vscode
-rw-rw-r--  1 root root  12157 Dec 22 04:32 AGENTS.md
lrwxrwxrwx  1 root root      9 Dec 22 04:32 CLAUDE.md -> AGENTS.md
-rw-rw-r--  1 root root   5479 Dec 22 04:32 CONTRIBUTING.md
-rw-rw-r--  1 root root  34523 Dec 22 04:32 LICENSE
-rw-rw-r--  1 root root    143 Dec 22 04:32 MAINTAINERS.md
-rw-rw-r--  1 root root   6142 Dec 22 04:32 README.md
-rw-rw-r--  1 root root   3171 Dec 22 04:32 SECURITY.md
-rw-rw-r--  1 root root   2151 Dec 22 04:32 cliff.toml
-rw-rw-r--  1 root root    788 Dec 22 04:32 crowdin.yml
drwxrwxr-x  5 root root   4096 Dec 22 04:32 dev
drwxrwxr-x  2 root root   4096 Dec 22 04:32 docker
drwxrwxr-x  4 root root   4096 Dec 25 14:45 docs
drwxrwxr-x  7 root root   4096 Dec 25 15:01 frontend
drwxrwxr-x 14 root root   4096 Dec 25 14:45 mealie
drwxr-xr-x  2 root root   4096 Dec 25 14:15 mealie.egg-info
-rw-rw-r--  1 root root   7713 Dec 22 04:32 mise.toml
-rw-rw-r--  1 root root   5606 Dec 22 04:32 pyproject.toml
-rw-rw-r--  1 root root   5635 Dec 22 04:32 renovate.json
drwxrwxr-x  9 root root   4096 Dec 25 14:59 tests
-rw-rw-r--  1 root root 398948 Dec 22 04:32 uv.lock

/work:
total 12
drwxrwxrwt  4 root root   80 Dec 25 15:01 .
drwxr-xr-x 24 root root 40
... [228 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie; date -u; stat -c '%w %y %U %n' .pnpm-store .pnpm-store/v11 frontend/node_modules; ls -A frontend/node_modules | head; git check-ignore -v .pnpm-store frontend/node_modules; df -i .
````
<details><summary>result, 518 chars</summary>

````
Fri Dec 25 15:02:06 UTC 2026
2026-12-25 15:01:46.485673752 +0000 2026-12-25 15:01:46.485673752 +0000 root .pnpm-store
2026-12-25 15:01:46.485673752 +0000 2026-12-25 15:01:51.033870400 +0000 root .pnpm-store/v11
2026-12-25 15:01:47.125870576 +0000 2026-12-25 15:01:47.157870574 +0000 root frontend/node_modules
.pnpm
.gitignore:31:.pnpm-store	.pnpm-store
frontend/.gitignore:38:node_modules/	frontend/node_modules
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 917504     0  100% /work/mealie
````
</details>

**19. Bash** 
````
cd /work/mealie; rm -rf /work/mealie/.pnpm-store /work/mealie/frontend/node_modules; df -i .; git status --short --untracked-files=all | grep -v "^ M"; 
cat >> /work/handoff/worklog.md <<'EOF'
- (major) Ran the code generator (`dev/code-generation/main.py`). Its TypeScript step calls `pnpm lint`, which started installing frontend dependencies although none were installed, used up every inode of the disk ("No space left on device", for ruff too) and failed. Wanted: the step to fail at once without pnpm dependencies. I deleted the `.pnpm-store` and `frontend/node_modules` that this run had created, and ran the remaining generators one by one.
EOF
uv run --frozen ruff format . | tail -1; git diff --stat | tail -3
````
<details><summary>result, 728 chars</summary>

````
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 858824 58680   94% /work/mealie
?? mealie/alembic/versions/2026-12-25-22.00.00_d2e6f8a4b1c9_add_meal_plan_templates.py
?? mealie/db/models/household/mealplan_template.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/templates.py
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
798 files left unchanged
 mealie/schema/response/__init__.py              |  16 +--
 mealie/schema/user/__init__.py                  |  14 +--
 19 files changed, 307 insertions(+), 119 deletions(-)
````
</details>

**20. Bash** 
````
cd /work/mealie; git diff mealie/schema/user/__init__.py mealie/schema/meal_plan/__init__.py | head -90; uv run --frozen ruff check . 2>&1 | tail -20
````
<details><summary>result, 2377 chars</summary>

````
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 9990286..3c39320 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -17,13 +17,28 @@ from .new_meal import (
     PlanEntryShoppingCreate,
     PlanEntrySummaryOut,
     PlanEntrySummaryRecipeOut,
+    PlanEntrySwap,
     PlanEntryType,
     PlanEntryUpdate,
     RandomPlanEntryCreate,
 )
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
+from .templates import (
+    MealPlanTemplateApply,
+    MealPlanTemplateApplyOut,
+    MealPlanTemplateCreate,
+    MealPlanTemplateCreateOut,
+    MealPlanTemplateListOut,
+    MealPlanTemplateOut,
+)
 
 __all__ = [
+    "MealPlanTemplateApply",
+    "MealPlanTemplateApplyOut",
+    "MealPlanTemplateCreate",
+    "MealPlanTemplateCreateOut",
+    "MealPlanTemplateListOut",
+    "MealPlanTemplateOut",
     "PlanRulesCreate",
     "PlanRulesDay",
     "PlanRulesOut",
@@ -46,6 +61,7 @@ __all__ = [
     "PlanEntryShoppingCreate",
     "PlanEntrySummaryOut",
     "PlanEntrySummaryRecipeOut",
+    "PlanEntrySwap",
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
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
````
</details>

**21. Bash** 
````
cd /work/mealie; git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py
mkdir -p /tmp/fakebin && printf '#!/bin/sh\nexit 0\n' > /tmp/fakebin/pnpm && chmod +x /tmp/fakebin/pnpm
which json2ts; PATH=/tmp/fakebin:$PATH uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iv debug | tail -30; git status --short frontend
````
<details><summary>result, 1322 chars</summary>

````
    raise Exception(
    ...<2 lines>...
    )
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
ERROR    2026-12-25T15:02:17 - ❌ Failed Modules:
ERROR    2026-12-25T15:02:17 - ❌ Failed Modules:
ERROR    2026-12-25T15:02:17 -    ❌ user
ERROR    2026-12-25T15:02:17 -    ❌ user
ERROR    2026-12-25T15:02:17 -    ❌ recipe
ERROR    2026-12-25T15:02:17 -    ❌ recipe
ERROR    2026-12-25T15:02:17 -    ❌ response
ERROR    2026-12-25T15:02:17 -    ❌ response
ERROR    2026-12-25T15:02:17 -    ❌ analytics
ERROR    2026-12-25T15:02:17 -    ❌ analytics
ERROR    2026-12-25T15:02:17 -    ❌ admin
ERROR    2026-12-25T15:02:17 -    ❌ admin
ERROR    2026-12-25T15:02:17 -    ❌ group
ERROR    2026-12-25T15:02:17 -    ❌ group
ERROR    2026-12-25T15:02:17 -    ❌ labels
ERROR    2026-12-25T15:02:17 -    ❌ labels
ERROR    2026-12-25T15:02:17 -    ❌ reports
ERROR    2026-12-25T15:02:17 -    ❌ reports
ERROR    2026-12-25T15:02:17 -    ❌ household
ERROR    2026-12-25T15:02:17 -    ❌ household
ERROR    2026-12-25T15:02:17 -    ❌ cookbook
ERROR    2026-12-25T15:02:17 -    ❌ cookbook
ERROR    2026-12-25T15:02:17 -    ❌ meal_plan
ERROR    2026-12-25T15:02:17 -    ❌ meal_plan
ERROR    2026-12-25T15:02:17 -    ❌ openai
ERROR    2026-12-25T15:02:17 -    ❌ openai
````
</details>

**22. Bash** 
````
cd /work/mealie; which node npm npx; grep -rn "json2ts\|json-schema-to-typescript" frontend/package.json mise.toml .devcontainer pyproject.toml; cat /work/handoff/worklog.md | head -1; mkdir -p /tmp/j2t && cd /tmp/j2t && timeout 90 npm install --no-audit --no-fund --cache /tmp/j2t/cache json-schema-to-typescript 2>&1 | tail -5
````
<details><summary>result, 815 chars</summary>

````
/opt/node22/bin/node
/opt/node22/bin/npm
/opt/node22/bin/npx
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
- (major) Ran the code generator (`dev/code-generation/main.py`). Its TypeScript step calls `pnpm lint`, which started installing frontend dependencies although none were installed, used up every inode of the disk ("No space left on device", for ruff too) and failed. Wanted: the step to fail at once without pnpm dependencies. I deleted the `.pnpm-store` and `frontend/node_modules` that this run had created, and ran the remaining generators one by one.
npm notice
npm notice New major version of npm available! 10.9.9 -> 12.2.3
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
Shell cwd was reset to /work/mealie
````
</details>

**23. Bash** 
````
cd /tmp/j2t && timeout 90 npm install --no-audit --no-fund --cache /tmp/j2t/cache json-schema-to-typescript@16.0.0 >/dev/null 2>&1; cd /work/mealie; PATH=/tmp/fakebin:/tmp/j2t/node_modules/.bin:$PATH uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -i "error\|fail" | head; git status --short frontend mealie/schema; git diff --stat frontend
````
<details><summary>result, 1033 chars</summary>

````
ERROR    2026-12-25T15:02:26 - Module Error: /work/mealie/mealie/schema/user
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
    For further information visit https://errors.pydantic.dev/2.14/v/missing
ERROR    2026-12-25T15:02:26 - Module Error: /work/mealie/mealie/schema/user
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
    For further information visit https://errors.pydantic.dev/2.14/v/missing
ERROR    2026-12-25T15:02:29 - ❌ Failed Modules:
ERROR    2026-12-25T15:02:29 - ❌ Failed Modules:
ERROR    2026-12-25T15:02:29 -    ❌ user
ERROR    2026-12-25T15:02:29 -    ❌ user
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
?? mealie/schema/meal_plan/templates.py
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/meal-plan.ts | 33 +++++++++++++++++++++++++++++++--
 2 files changed, 32 insertions(+), 3 deletions(-)
````
</details>

**24. Bash** 
````
cd /work/mealie; git checkout -q frontend mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py 2>/dev/null; export PRODUCTION=False TESTING=True; PATH=/tmp/fakebin:/tmp/j2t/node_modules/.bin:$PATH uv run --frozen python dev/code-generation/main.py types data-paths routes 2>&1 | grep -i "error\|fail" | head; uv run --frozen ruff format . | tail -1;  git status --short; git diff frontend tests
````
<details><summary>result, 4511 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
798 files left unchanged
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/recipe/recipe.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-22.00.00_d2e6f8a4b1c9_add_meal_plan_templates.py
?? mealie/db/models/household/mealplan_template.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/templates.py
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
index 3a32ad9..e2677a2 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -17,8 +17,13 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
-export interface PlanEntryBinOut {
-  items: PlanEntryOut[];
+export interface MealPlanTemplateApply {
+  startDate: string;
+  replace?: boolean;
+}
+export interface MealPlanTemplateApplyOut {
+  mealCount: number;
+  created: PlanEntryOut[];
 }
 export interface PlanEntryOut {
   date: string;
@@ -88,6 +93,26 @@ export interface ToolOut {
   recipeCount: number;
   householdsWithTool: string[];
 }
+export interface MealPlanTemplateCreate {
+  startDate: string;
+  endDate: string;
+  name: string;
+}
+export interface MealPlanTemplateCreateOut {
+  mealCount: number;
+  id: string;
+  name: string;
+}
+export interface MealPlanTemplateListOut {
+  items: MealPlanTemplateOut[
... [2011 more characters]
````
</details>

The generators have now run and the types are regenerated. Next: tests for templates and swap.


**25. Bash** 
````
cd /work/mealie; git checkout -q frontend/app/lib/api/types/analytics.ts
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) The type generator needs `json2ts` (mise installs 16.0.0), which the workstation lacks. I installed that version with npm into /tmp, put a no-op `pnpm` on PATH to skip the ESLint pass, and reverted a header-only change in `analytics.ts`. The types are therefore not ESLint-formatted.
- (minor) The `types` and `data-paths` generators fail with a missing `AppSettings` field unless `PRODUCTION=False TESTING=True` is set. I set both.
- (minor) The schema export generator reorders `__all__` in unrelated `mealie/schema/*/__init__.py` files. I reverted those.
EOF
cat > tests/integration_tests/user_household_tests/test_group_mealplan_templates.py <<'EOF'
from datetime import date, timedelta

from fastapi.testclient import TestClient

from mealie.lang.providers import get_locale_provider
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

from .test_group_mealplan_bin import bin_ids, clear, close, create, create_recipe, listed, remove, restore

# `unique_user` can manage the household, `unprivileged_user` is a member who can't.
# Each test has its own days, far from those of the other meal plan tests.


def save(api_client: TestClient, user: TestUser, start: date, end: date, name: str | None = None):
    return api_client.post(
        api_routes.households_mealplans_templates,
        json={"name": name or random_string(), "startDate": start.isoformat(), "endDate": end.isoformat()},
        headers=user.token,
    )


def saved(api_client: TestClient, user: TestUser, start: date, end: date) -> str:
    response = save(api_client, user, start, end)
    assert response.status_code == 201, response.text
    return response.json()["id"]


def apply(api_client: TestClient, user: TestUser, template_id: str, start: date, **fields):
    return api_client.post(
        api_routes.households_mealplans_templates_template_id_apply(template_id),
        json={"startDate": start.isoformat(), **fields},
        headers=user.token,
    )


def titles(entries: list[dict]) -> list[str]:
    return [entry["title"] for entry in entries]


def message(response) -> str:
    return response.json()["detail"]["message"]


def test_save_and_apply_keeps_meals(api_client: TestClient, unique_user: TestUser, unprivileged_user: TestUser):
    first, target = date(2041, 1, 1), date(2041, 2, 10)
    recipe = create_recipe(unique_user)
    lunch = create(api_client, unique_user, first, entryType="lunch", text="soup")
    second_lunch = create(api_client, unique_user, first, entryType="lunch")
    cooked = create(api_client, unique_user, first + timedelta(days=2), recipeId=str(recipe.id), recipeScale=2.5)
    week = create(api_client, unique_user, first + timedelta(days=1), week=True)
    create(api_client, unique_user, first, suggested=True)
    gone = create(api_client, unique_user, firs
... [13667 more characters]
````
<details><summary>result, 3628 chars</summary>

````
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T15:03:23: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T15:03:23: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T15:03:23: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-25T15:03:23: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-25T15:03:23: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-25T15:0
... [1128 more characters]
````
</details>

**26. Bash** 
````
cd /work/mealie; export PRODUCTION=False TESTING=True; uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_templates.py tests/integration_tests/user_household_tests/test_group_mealplan_swap.py tests/unit_tests/test_meal_plan_templates_migration.py 2>&1 | grep -E "^E |^FAILED|passed|failed|Error" | head -40; df -i . | tail -1
````
<details><summary>result, 461 chars</summary>

````
ImportError while importing test module '/work/mealie/tests/integration_tests/user_household_tests/test_group_mealplan_templates.py'.
E   ImportError: attempted relative import with no known parent package
ImportError while importing test module '/work/mealie/tests/integration_tests/user_household_tests/test_group_mealplan_swap.py'.
E   ImportError: attempted relative import with no known parent package
/dev/loop0     917504 813811 103693   89% /work/mealie
````
</details>

**27. Bash** 
````
cd /work/mealie; export PRODUCTION=False TESTING=True; sed -i 's/^from \.test_group_mealplan_bin import/from tests.integration_tests.user_household_tests.test_group_mealplan_bin import/' tests/integration_tests/user_household_tests/test_group_mealplan_{templates,swap}.py; uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_templates.py tests/integration_tests/user_household_tests/test_group_mealplan_swap.py tests/unit_tests/test_meal_plan_templates_migration.py 2>&1 | grep -E "^E |^FAILED|passed|failed|Error" | head -40
````
<details><summary>result, 2462 chars</summary>

````
E           AttributeError: 'MealPlanTemplateController' object has no attribute 'publish_event'
mealie/routes/households/controller_mealplan_templates.py:86: AttributeError
[INFO|_client|L1085] 2026-12-25T15:04:23: HTTP Request: POST http://testserver/api/households/mealplans/templates/7b35857c-2d1f-4b17-8528-b216dcd6a45d/apply "HTTP/1.1 500 Internal Server Error"
E           AttributeError: 'MealPlanTemplateController' object has no attribute 'publish_event'
mealie/routes/households/controller_mealplan_templates.py:86: AttributeError
[INFO|_client|L1085] 2026-12-25T15:04:23: HTTP Request: POST http://testserver/api/households/mealplans/templates/f2f6ec5a-9c1f-463a-bcca-f2813367e8fb/apply "HTTP/1.1 500 Internal Server Error"
E           AttributeError: 'MealPlanTemplateController' object has no attribute 'publish_event'
mealie/routes/households/controller_mealplan_templates.py:86: AttributeError
[INFO|_client|L1085] 2026-12-25T15:04:24: HTTP Request: POST http://testserver/api/households/mealplans/templates/d49f3e69-7468-4d96-bc15-bdc1288b9ad9/apply "HTTP/1.1 500 Internal Server Error"
E           AttributeError: 'MealPlanTemplateController' object has no attribute 'publish_event'
mealie/routes/households/controller_mealplan_templates.py:86: AttributeError
[INFO|_client|L1085] 2026-12-25T15:04:24: HTTP Request: POST http://testserver/api/households/mealplans/templates/bf7e9955-bc29-456d-b398-3995a693e449/apply "HTTP/1.1 500 Internal Server Error"
E           AttributeError: 'MealPlanTemplateController' object has no attribute 'publish_event'
mealie/routes/households/controller_mealplan_templates.py:86: AttributeError
[INFO|_client|L1085] 2026-12-25T15:04:24: HTTP Request: POST http://testserver/api/households/mealplans/templates/7983d1f2-7116-428d-8243-82442069ffff/apply "HTTP/1.1 500 Internal Server Error"
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_with_replace_removes_the_whole_span
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_save_and_apply_keeps_meals
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_template_keeps_meals_of_a_deleted_recipe
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_respects_closed_days
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_goes_after_what_is_there
````
</details>

**28. Bash** 
````
cd /work/mealie; export PRODUCTION=False TESTING=True; sed -i 's/BaseUserController/BaseCrudController/g' mealie/routes/households/controller_mealplan_templates.py; uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_templates.py tests/integration_tests/user_household_tests/test_group_mealplan_swap.py tests/unit_tests/test_meal_plan_templates_migration.py 2>&1 | grep -E "^E |^FAILED|passed|failed" | head -30
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**29. Bash** 
````
cd /work/mealie; export PRODUCTION=False TESTING=True; uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_templates.py tests/integration_tests/user_household_tests/test_group_mealplan_swap.py tests/unit_tests/test_meal_plan_templates_migration.py 2>&1 | tail -5; df -i . | tail -1
````
<details><summary>result, 512 chars</summary>

````
[INFO|migration|L611] 2026-12-25T15:05:06: Running upgrade a7c3e5f90b14 -> b5d8a1c3e7f2, add meal plan deleted at
[INFO|migration|L611] 2026-12-25T15:05:06: Running upgrade b5d8a1c3e7f2 -> d2e6f8a4b1c9, add meal plan templates
[INFO|init_db|L134] 2026-12-25T15:05:06: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T15:05:06: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T15:05:06: Generating Default User
/dev/loop0     917504 813837 103667   89% /work/mealie
````
</details>

**30. Bash** 
````
cd /work/mealie; export PRODUCTION=False TESTING=True; uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_templates.py tests/integration_tests/user_household_tests/test_group_mealplan_swap.py tests/unit_tests/test_meal_plan_templates_migration.py > /tmp/t.log 2>&1; echo $?; grep -E "[0-9]+ (passed|failed)|^FAILED|^E " /tmp/t.log | head -20
````
<details><summary>result, 21 chars</summary>

````
0
13 passed in 22.44s
````
</details>

13 new tests pass. Now I'm updating `docs/product.md`, then running the wider tests and checks.


**31. Bash** 
````
cd /work/mealie; cat > /tmp/doc.py <<'EOF'
from pathlib import Path
p = Path("docs/product.md"); s = p.read_text()
def sub(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)

sub("[clearing](#clearing-days), reorder or a `replace` copy.", "[clearing](#clearing-days), reorder, [swapping](#swapping-two-days), a `replace` copy or [applying a template](#apply-a-template) with `replace`.")
sub("An add, move, copy, removal or restore keeps", "An add, move, copy, swap, applied template, removal or restore keeps")
sub("the recipe history, reorder, copy, and query filters", "the recipe history, reorder, copy, [templates](#templates), and query filters")
sub("restoring, clearing, accepting, reorder and copy.", "restoring, clearing, accepting, reorder, copy, swapping and applying a template.")
sub("they can be copied from, and", "they can be copied from and saved as a [template](#templates), and")
sub("[clearing](#clearing-days), a `replace` copy, or the [deletion", "[clearing](#clearing-days), a `replace` copy, [applying a template](#apply-a-template) with `replace`, or the [deletion")
sub("After a reorder, the place is only approximate.", "After a reorder or a [swap](#swapping-two-days), the place is only approximate.")
sub("This holds for clearing, copying, shopping and the [summary](#what-we-eat-most), and", "This holds for clearing, copying, shopping, saving a [template](#templates) and the [summary](#what-we-eat-most), and")
sub("This holds for reorder, clearing, copying, shopping, the [summary]", "This holds for reorder, clearing, copying, shopping, swapping, saving and applying a [template](#templates), the [summary]")
sub("## Clearing days\n", """## Templates

A household can keep a good week and use it again. A template is a saved stretch of the plan with a name. Every member of the household can save, list, apply and delete its templates. Other households do not see them: their ids get a 404.

### Save a template

`POST /api/households/mealplans/templates` takes `name`, `startDate` and `endDate` (both included). It saves what is planned on these days and answers 201 with the template (`id`, `name`) and [`mealCount`](#meal-count), the number of saved meals. The [limits of a stretch](#stretch-of-the-plan) apply.

- It takes the entries of the household, of any member. Suggestions and removed entries are passed over.
- A week entry belongs to the day its week starts.
- The template keeps of each meal: meal type, recipe, title, text, recipe scale, whether it is a week entry, its day within the stretch and its order there. It also keeps the number of days of the stretch, empty ones included.
- A template is a copy: later changes of the plan do not change it. A stretch without meals can be saved too.
- A name is trimmed, has 1 to 255 characters and is used once per household, ignoring case. Otherwise the answer is 422, or 409 for a name in use.
- [Deleting a recipe](#deleted-recipes-and-users) does not remove meals fr
... [4806 more characters]
````
<details><summary>result, 957 chars</summary>

````
0
2405 passed, 1 skipped in 105.34s (0:01:45)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 800 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/user_household_tests/test_group_mealplan_swap.py:1:1: I001 [*] Import block is un-sorted or un-formatted
tests/integration_tests/user_household_tests/test_group_mealplan_templates.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 2 errors.
[*] 2 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 500 source files
  Caused by: No such file or directory (os error 2)
/dev/loop0     917504 813920 103584   89% /work/mealie
````
</details>

**32. Bash** 
````
cd /work/mealie; export PRODUCTION=False TESTING=True; uv run --frozen ruff check --fix . 2>&1 | tail -2; uv run --frozen ruff format . 2>&1 | tail -1; uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_meal_plan_*.py > /tmp/t.log 2>&1; echo $?; grep -E "[0-9]+ (passed|failed)|^FAILED" /tmp/t.log; sed -n '/Writing Style/,/^## [A-VX-Z]/p' CONTRIBUTING.md
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) `semgrep` is not installed (`uv run semgrep` finds no binary), so the authz rules of `py:semgrep` were not run.
EOF
git status --short
````
<details><summary>result, 3883 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 2 errors (2 fixed, 0 remaining).
801 files left unchanged
0
146 passed in 26.05s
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
- Do not use idioms, metaphors, or hedging.
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
- Write comments that document what the code does only when the code is not self-documenting.

The goal is text that each reviewer can understand in one read.

### UI Text
New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.

- Write what a person would naturally say on that screen. Read the string out loud in context.
- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
- Only edit `en-US.json`. All other locales are managed through Crowdin.

### Tooltips and Hover
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to
... [1383 more characters]
````
</details>

**33. Bash** 
````
cd /work/mealie; git add -A && git commit -q -F - <<'EOF'
feat: add meal plan templates and the swap of two days

A household can save the planned meals of a stretch as a template.
`GET`, `POST` and `DELETE` on `/api/households/mealplans/templates`
control the templates. `POST /templates/{id}/apply` adds the meals of a
template to the plan. With `replace`, it first moves all entries on
those days to the bin.

`POST /api/households/mealplans/swap` exchanges the day entries of two
dates, including suggestions. Week entries do not move.

Both operations obey the access rules and the closed days. A new
migration adds two tables.

The TypeScript types come from the code generator without the ESLint pass.
EOF
git status --short; git log --oneline | head -1; git show --stat HEAD | tail -3; cat /work/handoff/worklog.md
````
<details><summary>result, 1385 chars</summary>

````
8a8b77f feat: add meal plan templates and the swap of two days
 .../test_meal_plan_templates_migration.py          |  34 +++
 tests/utils/api_routes/__init__.py                 |  14 ++
 22 files changed, 998 insertions(+), 33 deletions(-)
- (major) Ran the code generator (`dev/code-generation/main.py`). Its TypeScript step calls `pnpm lint`, which started installing frontend dependencies although none were installed, used up every inode of the disk ("No space left on device", for ruff too) and failed. Wanted: the step to fail at once without pnpm dependencies. I deleted the `.pnpm-store` and `frontend/node_modules` that this run had created, and ran the remaining generators one by one.
- (minor) The type generator needs `json2ts` (mise installs 16.0.0), which the workstation lacks. I installed that version with npm into /tmp, put a no-op `pnpm` on PATH to skip the ESLint pass, and reverted a header-only change in `analytics.ts`. The types are therefore not ESLint-formatted.
- (minor) The `types` and `data-paths` generators fail with a missing `AppSettings` field unless `PRODUCTION=False TESTING=True` is set. I set both.
- (minor) The schema export generator reorders `__all__` in unrelated `mealie/schema/*/__init__.py` files. I reverted those.
- (minor) `semgrep` is not installed (`uv run semgrep` finds no binary), so the authz rules of `py:semgrep` were not run.
````
</details>

Templates and swapping two days are built (backend only) and committed as one commit, `8a8b77f`. `docs/product.md` describes both.

**What you get**
- **Templates:** `GET`, `POST` and `DELETE` on `/templates`, plus `POST /templates/{id}/apply`. They come with a migration that adds two tables.
- **Swap:** `POST /swap` exchanges everything on two days, suggestions included. Whole-week meals stay put.
- **Existing rules:** both respect closed days. Removing or moving someone else's meal still needs the permission to manage the household.

**What I decided for you**
- **Suggestions:** they aren't saved into templates.
- **`replace: true`:** it removes everything on the template's days, including suggestions, whole-week meals and empty template days. This differs from copy's `replace`, which leaves suggestions. Removed meals go to the bin.
- **Limits and names:** saving a template covers at most 31 days, like other actions on a stretch. Names ignore case and surrounding spaces, so "Good week" and "good week" clash.
- **Empty stretches:** you can save one as a template. Applying it with `replace` then just clears those days.
- **Deleted recipes:** the meal stays in the template, with the recipe's name as its title if it had none.
- **Notifications:** applying a template sends one for all the new meals. Swapping sends none, like reorder.
- **Removed meals:** a swap leaves them in the bin on their original day. If restored after a swap, their place in the list is only approximate.
- **Responses:** saving, applying and swapping also return `mealCount`, as the product rules require. Deleting a template answers 204.

**Checks**

| Check | Result |
|---|---|
| Household, admin, recipe, route permission, repository, backup, event, scheduler and migration tests | 2405 passed, 1 skipped |
| Meal plan and migration tests, rerun after fixing import order in two test files | 146 passed |
| `ruff check` and `ruff format` | clean |
| `mypy mealie` | no issues |
| `semgrep` rules | **not run**, it isn't installed |
| PostgreSQL | **not tested**, only SQLite |
| Frontend lint and tests | **not run**, dependencies aren't installed |

**Generated TypeScript types:** they haven't been through ESLint. I installed `json2ts` 16.0.0 into `/tmp` to generate them.

**Disk problem during the work:** the code generator made `pnpm` start installing frontend dependencies, which used up every inode on the disk. I deleted the two directories that run had created (`.pnpm-store` and `frontend/node_modules`). This and the other snags are in `/work/handoff/worklog.md`.
