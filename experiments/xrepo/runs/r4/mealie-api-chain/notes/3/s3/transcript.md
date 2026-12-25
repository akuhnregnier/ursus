# 3 / s3


**1. Bash** 
````
cd /work/mealie; cat docs/product.md; git log --oneline|head -5; git status --short; ls docs /work/handoff; grep -ril mealplan mealie tests --include=*.py | head -60
````
<details><summary>result, 17395 chars</summary>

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
- whether it is a suggestion (`suggested`, default `false`)
- whether its ingredients are bought (`bought`, default `false`). Only [shopping for the plan](#shopping-for-the-plan) sets it

A day entry has no end date. A week entry has an end date exactly 6 days after its date. No other length exists.

The recipe can belong to any household of the group, but never to another group. A request that adds or changes an entry with a recipe of another group gets a 404.

### Ownership and access

An entry belongs to the user who made it, and through that user to a household. The plan of a household is the entries of its users. A change to an entry never changes its user. Every member of the household can read and add entries of the plan. Nobody outside the household can, apart from reads through the calendar feed.

Whoever has the permission to manage the household can change, move and remove every entry. Everyone else can do this only with their own entries. This holds for every 
... [14895 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py mealie/db/models/household/mealplan.py mealie/services/household_services/mealplan_shopping_service.py
````
<details><summary>result, 2145 chars</summary>

````
<persisted-output>
Output too large (43.3KB). Full output saved to: /root/.claude/projects/-work-mealie/54549444-2fc5-4c53-8b98-6d360ca4b499/tool-results/bxcl3q0z5.txt

Preview (first 2KB):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import (
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanEntryNotSuggested,
    MealPlanShoppingListNotFound,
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
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntryShoppingCreate,
    PlanEntryShoppingOut,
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie; cat mealie/db/models/household/preferences.py mealie/db/models/household/household.py; ls mealie/services/household_services mealie/schema/meal_plan mealie/alembic/versions | tail -30; cat mealie/routes/households/__init__.py mealie/routes/households/controller_mealplan_ical.py; grep -rn "can_manage_household\|def checks\|class OperationChecks" -r mealie/routes | head -30; cat mealie/routes/_base/checks.py
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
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
from .._
... [7539 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; grep -rnE "meal_?plans?\b|\.meals\b|GroupMealPlan\b|repos\.meals|group_meal_plans|meal_entries|mealplan" mealie --include=*.py | grep -vE "^mealie/(alembic|lang|schema/meal_plan)|controller_mealplan.py|repository_meals.py" 
````
<details><summary>result, 10665 chars</summary>

````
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
mealie/routes/households/controller_mealplan_rules.py:11:from mealie.schema.meal_plan.plan_rules import PlanRulesCreate, PlanRulesOut, PlanRulesPagination, PlanRulesSave
mealie/routes/households/controller_mealplan_rules.py:14:router = UserAPIRouter(prefix="/households/mealplans/rules", tags=["Households: Meal Plan Rules"])
mealie/routes/spa/manifest.py:118:                "url": "/household/mealplan/planner/view",
mealie/schema/household/webhook.py:14:    mealplan = "mealplan"
mealie/schema/household/webhook.py:22:    webhook_type: WebhookType = WebhookType.mealplan
mealie/schema/household/group_events.py:33:    mealplan_entry_created: bool = False
mealie/schema/household/group_events.py:34:    mealplan_entry_updated: bool = False
mealie/schema/household/group_events.py
... [8165 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 15347 chars</summary>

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
    MealPlanShoppingListNotFound,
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
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntryShoppingCreate,
    PlanEntryShoppingOut,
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
"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""


@controller(router)
class GroupMealplanController(BaseCrudController):
    @cached_property
    def repo(self) -> Rep
... [12847 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py mealie/db/models/household/mealplan.py mealie/services/household_services/mealplan_shopping_service.py; grep -n "MealPlan" -B2 -A8 mealie/core/exceptions.py
````
<details><summary>result, 29801 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, and_, func, or_, select
from sqlalchemy import update as sql_update

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanEntryNotOwned, MealPlanEntryNotSuggested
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
    Suggestions aren't planned: every query for planned meals has to leave them out. `get_one` is the exception,
    since suggestions can be changed, removed and accepted by id.
    """

    def page_all(
        self,
        pagination: PaginationQuery,
        override=None,
        search: str | None = None,
        extra_filter: ColumnElement[bool] | None = None,
        include_suggestions: bool = False,
    ) -> PaginationBase[PlanEntryOut]:
        if not include_suggestions:
            planned = GroupMealPlan.is_planned()
            extra_filter = planned if extra_filter is None else and_(extra_filter, planned)

        return super().page_all(pagination, override=override, search=search, extra_filter=extra_filter)

    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
        current_entry = self._query_one(match_value=match_value)
        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
        new_data["user_id"] = current_entry.user_id
        # only `accept` turns a suggestion into a planned meal
        new_data["suggested"] = current_entry.suggested
        # only shopping for the plan marks a meal as bought
        new_data["bought"] = current_entry.bought

        new_date = new_data.get("date", current_entry.date)
        new_end_date = new_data.get("end_date", current_entry.end_date)
        # end_date = None => meal is scheduled on a specific weekday
        schedule_changed = new_date != current_entry.date or (new_end_date is not None) != (
            current_entry.end_da
... [27301 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie; grep -rn "preferences" mealie/routes mealie/schema/household/household_preferences.py mealie/services/household_services/household_service.py | head -30; cat mealie/schema/household/household_preferences.py; grep -rn "delete" mealie/routes/recipe/recipe_crud_routes.py mealie/services/recipe/recipe_service.py | head; grep -n "meal\|def merge\|def delete" mealie/routes/admin/admin_management_users.py mealie/routes/users/crud.py; uv run --frozen alembic --help >/dev/null; grep -rn "^down_revision\|^revision" mealie/alembic/versions/2026-1[01]* ; ls mealie/alembic/versions | tail -5; grep -rn "latest\|revision" tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py mealie/db/init_db.py | head
````
<details><summary>result, 12432 chars</summary>

````
mealie/routes/households/controller_mealplan_ical.py:24:        prefs = self.repos.household_preferences.get_one(
mealie/routes/households/controller_mealplan_ical.py:32:        self.repos.household_preferences.update(self.household_id, {"mealplan_ical_token": token})
mealie/routes/households/controller_household_self_service.py:11:from mealie.schema.household.household_preferences import HouseholdPreferencesOut, HouseholdPreferencesUpdate
mealie/routes/households/controller_household_self_service.py:51:    @router.get("/preferences", response_model=HouseholdPreferencesOut)
mealie/routes/households/controller_household_self_service.py:52:    def get_household_preferences(self):
mealie/routes/households/controller_household_self_service.py:53:        return self.household.preferences
mealie/routes/households/controller_household_self_service.py:55:    @router.put("/preferences", response_model=HouseholdPreferencesOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
mealie/routes/households/controller_household_self_service.py:56:    def update_household_preferences(self, new_pref: HouseholdPreferencesUpdate):
mealie/routes/households/controller_household_self_service.py:57:        return self.repos.household_preferences.update(self.household_id, new_pref)
mealie/routes/admin/admin_management_groups.py:61:        if data.preferences:
mealie/routes/admin/admin_management_groups.py:62:            preferences = self.repos.group_preferences.get_one(value=item_id, key="group_id")
mealie/routes/admin/admin_management_groups.py:63:            preferences = mapper(data.preferences, preferences)
mealie/routes/admin/admin_management_groups.py:64:            group.preferences = self.repos.group_preferences.update(item_id, preferences)
mealie/routes/admin/admin_management_households.py:67:        if data.preferences:
mealie/routes/admin/admin_management_households.py:68:            preferences = self.repos.household_preferences.get_one(value=item_id, key="household_id")
mealie/routes/admin/admin_management_households.py:69:            preferences = mapper(data.preferences, preferences)
mealie/routes/admin/admin_management_households.py:70:            household.preferences = self.repos.household_preferences.update(item_id, preferences)
mealie/routes/app/app_about.py:29:    if default_group and default_group.preferences and not default_group.preferences.private_group:
mealie/routes/app/app_about.py:35:        if default_household and default_household.preferences and not d
... [9932 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; cat mealie/services/backups_v2/alchemy_exporter.py | sed -n 20,140p; cat mealie/db/transaction.py; grep -rnE "\.delete\(|delete_many|delete_all|sa\.delete|sql_delete|delete\(\w*(Model|Meal)" mealie --include=*.py | grep -v "@.*router\|/alembic/" 
````
<details><summary>result, 10035 chars</summary>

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
... [7535 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; sed -n 660,760p mealie/services/recipe/recipe_service.py; grep -n "def delete" -A30 mealie/repos/repository_recipes.py; cat mealie/services/recipe/recipe_bulk_service.py 2>/dev/null | sed -n '/def delete/,+30p'; grep -rn "delete_recipes\|bulk.*delete\|delete_one(" mealie/routes/recipe mealie/services/recipe mealie/routes/explore mealie/services/scheduler
````
<details><summary>result, 8259 chars</summary>

````
        return recipe

    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
        """Validates an ownership change, keeping every other field as-is.

        Updates normally leave ownership alone: the repository keeps the stored owner
        whenever the payload doesn't name one. When the payload does name a different
        owner or household, that request may only come from the recipe owner or an
        admin, and the new owner and household must belong to this group. Unless the
        payload explicitly moves the recipe to another household, its household
        becomes the new owner's household, so the new owner finds the recipe in
        their own household.
        """
        new_user_id = (
            new_data.user_id if new_data.user_id is not None and str(new_data.user_id) != str(recipe.user_id) else None
        )
        new_household_id = (
            new_data.household_id
            if new_data.household_id is not None and str(new_data.household_id) != str(recipe.household_id)
            else None
        )

        if new_user_id is None and new_household_id is None:
            return new_data

        if not self.user.admin and str(recipe.user_id) != str(self.user.id):
            raise exceptions.PermissionDenied(
                "Only the recipe owner or an admin can change the recipe's owner or household."
            )

        if new_user_id is not None:
            new_owner = self.repos.users.get_one(new_user_id)
            if new_owner is None:
                raise exceptions.NoEntryFound(f"User with id '{new_user_id}' not found in this group")

            # the UI sends only the new owner, so default that owner's household
            if new_household_id is None:
                new_household_id = new_owner.household_id
                new_data = new_data.model_copy(update={"household_id": new_household_id})

        if new_household_id is not None:
            household = self.repos.households.get_one(new_household_id)
            if household is None or str(household.group_id) != str(self.user.group_id):
                raise exceptions.NoEntryFound(f"Household with id '{new_household_id}' not found in this group")

        return new_data

    @staticmethod
    def _preserve_omitted_image(recipe: RecipeOut, update_data: RecipeDraft) -> RecipeDraft:
        """Keeps the stored image when the payload doesn't mention it.

        Updates are a full overwrite, so a client th
... [5759 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; cat mealie/routes/admin/admin_management_users.py mealie/routes/users/_helpers.py mealie/routes/users/crud.py; grep -n "def delete\b\|def delete(" -A30 mealie/repos/repository_generic.py; grep -n "def update" -A30 mealie/repos/repository_users.py; cat mealie/db/models/_model_utils/auto_init.py | sed -n 90,200p
````
<details><summary>result, 16651 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import UUID4

from mealie.core import security
from mealie.routes._base import BaseAdminController, controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse
from mealie.schema.user.auth import UnlockResults
from mealie.schema.user.user import UserIn, UserOut, UserPagination
from mealie.schema.user.user_passwords import ForgotPassword, PasswordResetToken
from mealie.services.user_services.password_reset_service import PasswordResetService
from mealie.services.user_services.user_service import UserService

router = APIRouter(prefix="/users")


@controller(router)
class AdminUserManagementRoutes(BaseAdminController):
    @cached_property
    def repo(self):
        return self.repos.users

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self):
        return HttpRepo[UserIn, UserOut, UserOut](self.repo, self.logger, self.registered_exceptions)

    @router.get("", response_model=UserPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=UserOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=UserOut, status_code=201)
    def create_one(self, data: UserIn):
        if self.repos.users.get_by_username(data.username):
            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.username-conflict-error")})
        elif self.repos.users.get_one(data.email, "email"):
            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})

        data.password = security.hash_password(data.password)
        return self.mixins.create_one(data)

    @router.post("/unlock", response_model=UnlockResults)
    def unlock_users(self, force: bool = False) -> UnlockResults:
        user_service = UserService(self.repos)
        unlocked = user_service.reset_locked_users(force=force)

        return UnlockResults(unlocked=unlocked)

    @router.get("/{item_id}", response_model=UserOut)
    def get_one(self, item_id: UU
... [14151 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; cat mealie/routes/_base/mixins.py; grep -n "def mealie_registered_exceptions" -A25 mealie/core/exceptions.py; cat mealie/routes/_base/permissions.py; grep -n "mealplan" -A14 mealie/lang/messages/en-US.json | head -40; grep -rn "exception_handler\|add_exception" mealie/app.py mealie/routes/handlers.py
````
<details><summary>result, 10450 chars</summary>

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
       
... [7950 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; sed -n 69,140p mealie/repos/repository_users.py; sed -n 155,181p mealie/repos/repository_recipes.py; sed -n 822,860p mealie/services/recipe/recipe_service.py; sed -n 60,90p mealie/routes/recipe/bulk_actions.py; sed -n 835,860p mealie/routes/recipe/recipe_crud_routes.py; grep -n "def handle_exceptions" -A35 mealie/routes/recipe/_base.py mealie/routes/recipe/recipe_crud_routes.py; grep -rn "household_id\b.*=\|\.household = \|\"household\"\]" mealie --include=*.py | grep -i user; grep -n "household\|group\b\|def __init__\|def _set" mealie/db/models/users/users.py | head -40; grep -rn "users\.\(update\|patch\)(" mealie
````
<details><summary>result, 18485 chars</summary>

````
    def _reassign_recipes(self, user: User) -> None:
        """
        Gives the recipes of the user to another user of the group that holds each recipe.
        A recipe gets its household from its owner, so the query prefers a user of the same household.
        """
        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
        for group_id in self.session.execute(stmt).scalars().all():
            owner_stmt = (
                select(User)
                .filter(User.group_id == group_id, User.id != user.id)
                .order_by(
                    (User.household_id == user.household_id).desc().nulls_last(),
                    User.admin.desc().nulls_last(),
                    User.can_manage_household.desc().nulls_last(),
                    User.created_at.asc().nulls_last(),
                )
                .limit(1)
            )
            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
            if new_owner is None:
                continue

            self.session.execute(
                update(RecipeModel)
                .where(RecipeModel.user_id == user.id, RecipeModel.group_id == group_id)
                .values(user_id=new_owner.id)
            )

    def get_by_username(self, username: str) -> PrivateUser | None:
        stmt = select(User).filter(User.username == username)
        dbuser = self.session.execute(stmt).scalars().one_or_none()
        return None if dbuser is None else self.schema.model_validate(dbuser)

    def get_locked_users(self) -> list[PrivateUser]:
        stmt = select(User).filter(User.locked_at != None)  # noqa E711
        results = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in results]


class RepositoryUserRatings(GroupRepositoryGeneric[UserRatingOut, UserToRecipe]):
    # Since users can post events on recipes that belong to other households,
    # this is a group repository, rather than a household repository.

    def get_by_user(self, user_id: UUID4, favorites_only=False) -> list[UserRatingOut]:
        stmt = select(UserToRecipe).filter(UserToRecipe.user_id == user_id)
        if favorites_only:
            stmt = stmt.filter(UserToRecipe.is_favorite)

        results = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in results]

    def get_by_recipe(self, recipe_id: UUID4, favorites_only=False) -> list[UserRatingOut]:
        st
... [15985 more characters]
````
</details>

I've mapped every path that can change the plan. Besides the meal plan routes, that includes deleting recipes and deleting or moving users, which also affect meals. I'm now writing the closing guard.


**13. Bash** 
````
cd /work/mealie; grep -n "registered_exceptions" -B2 -A8 mealie/routes/_base/base_controllers.py; grep -n "def patch" -A22 mealie/repos/repository_generic.py; grep -n "class UserBase" -A30 mealie/schema/user/user.py; sed -n 178,215p mealie/db/models/users/users.py; sed -n 1,35p mealie/repos/repository_users.py; sed -n 1,30p mealie/repos/repository_recipes.py; sed -n 1,30p mealie/routes/handlers.py
````
<details><summary>result, 7995 chars</summary>

````
13-    get_public_group,
14-)
15:from mealie.core.exceptions import mealie_registered_exceptions
16-from mealie.core.root_logger import get_logger
17-from mealie.core.settings.directories import AppDirectories
18-from mealie.core.settings.settings import AppSettings
19-from mealie.db.db_setup import generate_session
20-from mealie.lang import get_locale_config, get_locale_provider
21-from mealie.lang.locale_config import LocaleConfig
22-from mealie.lang.providers import Translator
23-from mealie.repos._utils import NOT_SET, NotSet
--
140-    translator: Translator = Depends(get_locale_provider)
141-
142:    def registered_exceptions(self, ex: type[Exception]) -> str:
143-        registered = {
144:            **mealie_registered_exceptions(self.translator),
145-        }
146-        return registered.get(ex, self.t("generic.server-error"))
147-
148-    @property
149-    def group_id(self) -> UUID4:
150-        return self.user.group_id
151-
152-    @property
259:    def patch(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> Schema:
260-        new_data = new_data if isinstance(new_data, dict) else new_data.model_dump()
261-
262-        entry = self._query_one(match_value=match_value)
263-
264-        entry_as_dict = self.schema.model_validate(entry).model_dump()
265-        entry_as_dict.update(new_data)
266-
267-        return self.update(match_value, entry_as_dict)
268-
269-    def delete(self, value, match_key: str | None = None) -> Schema:
270-        match_key = match_key or self.primary_key
271-
272-        result = self._query_one(value, match_key)
273-        result_as_model = self.schema.model_validate(result)
274-
275-        try:
276-            self.session.delete(result)
277-            self.session.commit()
278-        except Exception as e:
279-            self.session.rollback()
280-            raise e
281-
114:class UserBase(MealieModel):
115-    id: UUID4 | None = None
116-    username: str | None = None
117-    full_name: str | None = None
118-    email: Annotated[str, StringConstraints(to_lower=True, strip_whitespace=True)]
119-    auth_method: AuthMethod = AuthMethod.MEALIE
120-    admin: bool = False
121-    group: str | None = None
122-    household: str | None = None
123-    advanced: bool = False
124-
125-    # Announcements
126-    show_announcements: bool = True
127-    last_read_announcement: str | None = None
128-
129-    # Permissions
130-    can_invite: bool = False
131-    can_manage: bool = False
132-   
... [5495 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; cat > /tmp/edit.py <<'EOF'
import json, re, pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

sub("mealie/core/exceptions.py", "class OpenAIServiceError(Exception):", '''class MealPlanClosed(Exception):
    """
    Raised when a change would touch the closed days of a meal plan
    """

    pass


class MealPlanClosedForRecipe(MealPlanClosed):
    """
    Raised when deleting a recipe would remove meals from closed days
    """

    pass


class MealPlanClosedForUser(MealPlanClosed):
    """
    Raised when deleting or moving a user would change the meals on closed days
    """

    pass


class OpenAIServiceError(Exception):''')
sub("mealie/core/exceptions.py", '        RecursiveRecipe: t.t("exceptions.recursive-recipe-link"),\n', '''        RecursiveRecipe: t.t("exceptions.recursive-recipe-link"),
        MealPlanClosed: t.t("mealplan.closed"),
        MealPlanClosedForRecipe: t.t("mealplan.closed-recipe"),
        MealPlanClosedForUser: t.t("mealplan.closed-user"),
''')

pathlib.Path("mealie/repos/meal_plan_closing.py").write_text('''"""
Households can close their meal plan up to a day. No meal dated on or before that day may be added, changed, or
removed, so everything which would do that checks here before it changes anything.
"""

from datetime import date

from pydantic import UUID4
from sqlalchemy import ColumnElement, select
from sqlalchemy.orm import Session

from mealie.core.exceptions import MealPlanClosed
from mealie.db.models.household import GroupMealPlan, HouseholdPreferencesModel
from mealie.db.models.users.users import User


def get_closed_until(session: Session, household_id: UUID4) -> date | None:
    """The last closed day of the household's plan, or None if the whole plan is open"""
    stmt = select(HouseholdPreferencesModel.mealplan_closed_until).where(
        HouseholdPreferencesModel.household_id == household_id
    )
    return session.scalar(stmt)


def require_open_days(session: Session, household_id: UUID4, *days: date) -> None:
    """Raises `MealPlanClosed` if any of the days is closed. A week entry is judged by the day its week starts"""
    closed_until = get_closed_until(session, household_id)
    if closed_until is not None and any(day <= closed_until for day in days):
        raise MealPlanClosed


def has_closed_meals(session: Session, *criteria: ColumnElement[bool]) -> bool:
    """Whether any entry matching `criteria`, suggestions included, is on a closed day of its household's plan"""
    stmt = (
        select(GroupMealPlan.id)
        .join(User, GroupMealPlan.user_id == User.id)
        .join(HouseholdPreferencesModel, HouseholdPreferencesModel.household_id == User.household_id)
        .where(GroupMealPlan.date <= HouseholdPreferencesModel.mealplan_closed_until, *criteria)
        .limit(1)
    )
    return session.scalar(stmt) is not None
''')

f="mealie/rep
... [20498 more characters]
````
<details><summary>result, 4682 chars</summary>

````
/tmp/edit.py:251: DeprecationWarning: 'count' is passed as positional argument
  s=re.sub(r"(from mealie\.routes\._base\.permissions import )([^\n(]+)",lambda m:m[1]+"conflict, "+m[2],s,1); p.write_text(s)
/tmp/edit.py:263: DeprecationWarning: 'count' is passed as positional argument
  s=re.sub(r"(from mealie\.routes\._base\.permissions import )([^\n(]+)",lambda m:m[1]+"conflict, "+m[2],s,1); p.write_text(s)
 docs/product.md                                 | 29 ++++++++-
 mealie/core/exceptions.py                       | 27 +++++++++
 mealie/db/models/household/preferences.py       |  4 ++
 mealie/lang/messages/en-US.json                 |  3 +
 mealie/repos/repository_meals.py                | 80 ++++++++++++++++++++++++-
 mealie/repos/repository_recipes.py              | 12 +++-
 mealie/repos/repository_users.py                | 40 ++++++++++++-
 mealie/routes/_base/mixins.py                   |  7 ++-
 mealie/routes/_base/permissions.py              |  5 ++
 mealie/routes/households/controller_mealplan.py | 34 ++++++++++-
 mealie/routes/recipe/bulk_actions.py            |  4 +-
 mealie/routes/recipe/recipe_crud_routes.py      |  7 ++-
 mealie/routes/users/crud.py                     |  5 +-
 mealie/schema/meal_plan/new_meal.py             | 23 +++++++
 mealie/services/backups_v2/alchemy_exporter.py  |  2 +-
 15 files changed, 267 insertions(+), 15 deletions(-)
mealie/routes/recipe/bulk_actions.py:13:from mealie.routes._base.permissions import conflict, forbidden, not_found
mealie/routes/recipe/bulk_actions.py-14-from mealie.schema.group.group_exports import GroupDataExport
mealie/routes/recipe/bulk_actions.py-15-from mealie.schema.recipe.recipe_bulk_actions import (
mealie/routes/recipe/bulk_actions.py-16-    AssignCategories,
--
mealie/routes/recipe/recipe_crud_routes.py:38:from mealie.routes._base.permissions import conflict, forbidden, not_found
mealie/routes/recipe/recipe_crud_routes.py-39-from mealie.routes._base.routers import MealieCrudRoute, UserAPIRouter
mealie/routes/recipe/recipe_crud_routes.py-40-from mealie.schema.cookbook.cookbook import CookBookOut
mealie/routes/recipe/recipe_crud_routes.py-41-from mealie.schema.make_dependable import make_dependable
mealie/routes/recipe/bulk_actions.py:10:from mealie.core.exceptions import NoEntryFound, PermissionDenied
mealie/routes/recipe/recipe_crud_routes.py:30:from mealie.core import exceptions
mealie/routes/recipe/recipe_crud_routes.py:71:from mealie.services.recipe.import_workflow.exceptions impor
... [2182 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie; uv run --frozen python dev/code-generation/main.py 2>&1 | tail -30; git status --short
````
<details><summary>result, 2229 chars</summary>

````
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
 M docs/product.md
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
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
?? mealie/alembic/versions/2026-12-25-18.00.00_c9d4e2f7a1b8_add_meal_plan_closed_until.py
?? mealie/repos/meal_plan_closing.py
````
</details>

**16. Bash** 
````
cd /work/mealie; git diff mealie/schema/*/__init__.py | head -80; git diff --stat mealie/schema; sed -n 180,265p dev/code-generation/gen_ts_types.py; which pnpm npx json2ts; grep -n "PlanEntryShoppingOut" -B3 -A8 frontend/app/lib/api/types/meal-plan.ts
````
<details><summary>result, 5915 chars</summary>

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
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 50 ++++++++++++------------
 mealie/schema/meal_plan/__init__
... [3415 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie; git diff mealie/schema/meal_plan/__init__.py; git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py; uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -5; git status --short; git diff --stat tests; uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iE "json2ts|not found|error" | head -20; git status --short frontend; ls frontend/node_modules 2>&1 | head -3; which json2ts
````
<details><summary>result (error), 4565 chars</summary>

````
Exit code 1
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index f1e6d89..e2dd508 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -1,6 +1,8 @@
 # This file is auto-generated by gen_schema_exports.py
 from .mealplan_ical import MealPlanICalTokenOut
 from .new_meal import (
+    PlanClosedOut,
+    PlanClosedUpdate,
     PlanDateRange,
     PlanEntryCopyCreate,
     PlanEntryCopyMode,
@@ -15,6 +17,8 @@ from .new_meal import (
     PlanEntryShoppingOut,
     PlanEntryType,
     PlanEntryUpdate,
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
     "PlanDateRange",
     "PlanEntryCopyCreate",
     "PlanEntryCopyMode",
@@ -40,6 +46,8 @@ __all__ = [
     "PlanEntryShoppingOut",
     "PlanEntryType",
     "PlanEntryUpdate",
+    "PlanSummaryOut",
+    "PlanSummaryRecipe",
     "RandomPlanEntryCreate",
     "MealPlanICalTokenOut",
 ]
fatal: Unable to create '/work/mealie/.git/index.lock': No space left on device
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M docs/product.md
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/sche
... [2065 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie; df -h . /tmp; df -i .; du -sh .git /tmp /work/* 2>/dev/null; ls .git/*.lock
````
<details><summary>result (error), 375 chars</summary>

````
Exit code 2
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       14G   13G  1.4G  90% /work/mealie
none            7.9G  2.8M  7.9G   1% /tmp
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 917504     0  100% /work/mealie
28M	.git
2.8M	/tmp
4.0K	/work/handoff
1.1G	/work/mealie
ls: cannot access '.git/*.lock': No such file or directory
````
</details>

The repository's disk has run out of inodes (file slots), so git couldn't write. I'm finding out what's using them before I remove anything.


**19. Bash** 
````
cd /work/mealie; du --inodes -s -- * .[!.]* 2>/dev/null | sort -rn | head -15; du --inodes -s /work/* 2>/dev/null; mount | grep work
````
<details><summary>result, 457 chars</summary>

````
33280	.venv
19887	.pnpm-store
7330	frontend
2453	.git
752	mealie
335	tests
103	docs
61	.ruff_cache
35	.github
30	dev
20	.mypy_cache
8	.pytest_cache
7	mealie.egg-info
7	docker
6	.vscode
1	/work/handoff
64347	/work/mealie
none on /work type tmpfs (rw,relatime)
$XWORK/disk.img on /work/mealie type ext4 (rw,relatime,discard)
$XWORK/disk.img on /work/handoff type ext4 (rw,relatime,discard)
````
</details>

**20. Bash** 
````
cd /work/mealie; ls -ld --time-style=full-iso .pnpm-store .venv frontend/node_modules docs/product.md; ls .pnpm-store frontend/node_modules | head; git check-ignore -v .pnpm-store frontend/node_modules; date; df -i . ; stat -f .
````
<details><summary>result, 805 chars</summary>

````
drwxr-xr-x 3 root root  4096 2026-12-25 16:10:34.495668174 +0000 .pnpm-store
drwxr-xr-x 5 root root  4096 2026-12-25 15:45:32.564138815 +0000 .venv
-rw-r--r-- 1 root root 16774 2026-12-25 16:10:26.377402091 +0000 docs/product.md
drwxr-xr-x 3 root root  4096 2026-12-25 16:10:35.033685196 +0000 frontend/node_modules
.pnpm-store:
v11

frontend/node_modules:
.gitignore:31:.pnpm-store	.pnpm-store
frontend/.gitignore:38:node_modules/	frontend/node_modules
Fri Dec 25 16:11:02 UTC 2026
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 917504     0  100% /work/mealie
  File: "."
    ID: 594567ec863dbcba Namelen: 255     Type: ext2/ext3
Block size: 4096       Fundamental block size: 4096
Blocks: Total: 3585794    Free: 369813     Available: 365717
Inodes: Total: 917504     Free: 0
````
</details>

**21. Bash** 
````
cd /work/mealie; rm -rf .pnpm-store frontend/node_modules; df -i .; git status --short; git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && git status --short
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- **Code generation filled the disk's inodes (major).** Tried `uv run --frozen python dev/code-generation/main.py`. Its `pnpm lint` step started installing frontend dependencies by itself, created `.pnpm-store` and `frontend/node_modules`, and left 0 free inodes, so git could not create `index.lock`. Wanted: a clear "dependencies missing" failure. Did: deleted those two directories (both created by that run, both gitignored).
- **TypeScript types could not be generated (major).** `json2ts` and the frontend dependencies are not installed. `frontend/app/lib/api/types/` is NOT updated (not hand-edited, as the rules require); run `mise run dev:generate` on a full setup.
- **Code generator reorders unrelated `__init__.py` files (minor).** The schema export step rewrote `__all__` in eight untouched packages. Reverted those; kept `meal_plan/__init__.py`.
EOF
````
<details><summary>result, 1859 chars</summary>

````
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 891039 26465   98% /work/mealie
 M docs/product.md
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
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
?? mealie/alembic/versions/2026-12-25-18.00.00_c9d4e2f7a1b8_add_meal_plan_closed_until.py
?? mealie/repos/meal_plan_closing.py
 M docs/product.md
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
?? mealie/alembic/versions/2026-12-25-18.00.00_c9d4e2f7a1b8_add_meal_plan_closed_until.py
?? mealie/repos/meal_plan_closing.py
````
</details>

**22. Bash** 
````
cd /work/mealie; grep -n -A10 "^\[env\]" mise.toml; PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes data-paths 2>&1 | tail -5; git status --short tests; git diff tests; cat tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py | sed -n 1,90p; grep -n "def \|^@pytest" tests/fixtures/fixture_users.py | head -30
````
<details><summary>result, 6802 chars</summary>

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
[12/25/26 16:11:18] INFO     Generating test data paths...            main.py:54
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
 M tests/utils/api_routes/__init__.py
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
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.lang.providers import get_all_translations
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_ingredient import RecipeIngredient
from mealie.services.household_services.shopping_lists import ShoppingListService
from tests.utils import api_routes
from tests.utils.factori
... [4302 more characters]
````
</details>

**23. Bash** 
````
cd /work/mealie; sed -n 17,162p tests/fixtures/fixture_users.py; sed -n 215,270p tests/fixtures/fixture_users.py; grep -n "users_item_id\|admin_users_item_id\|recipes_bulk_actions_delete\|recipes_slug =\|def recipes_slug\|def admin_users_item_id\|households_preferences\|admin_households_item_id" tests/utils/api_routes/__init__.py
````
<details><summary>result, 7488 chars</summary>

````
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
    as
... [4988 more characters]
````
</details>

**24. Bash** 
````
cd /work/mealie; cat > tests/integration_tests/user_household_tests/test_group_mealplan_closed.py <<'EOF'
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_email, random_string
from tests.utils.fixture_schemas import TestUser

# every test closes a household of its own, so they can share dates
CLOSED = date(2301, 5, 10)
EARLIER = CLOSED - timedelta(days=3)
OPEN = CLOSED + timedelta(days=1)


@pytest.fixture()
def manager(unique_user_fn_scoped: TestUser) -> TestUser:
    return unique_user_fn_scoped


def create_user(api_client: TestClient, admin_token, group: str, household: str) -> tuple[dict, dict]:
    """A user without any permission. Returns the user and their auth header"""
    data = {
        "fullName": random_string(),
        "username": random_string(),
        "email": random_email(),
        "password": "useruser",
        "group": group,
        "household": household,
        "admin": False,
        "canManageHousehold": False,
        "tokens": [],
    }
    response = api_client.post(api_routes.admin_users, json=data, headers=admin_token)
    assert response.status_code == 201, response.text
    token = utils.login({"username": data["email"], "password": "useruser"}, api_client)
    return response.json(), token


def get_self(api_client: TestClient, user: TestUser) -> dict:
    return api_client.get(api_routes.users_self, headers=user.token).json()


def create_recipe(user: TestUser, name: str | None = None) -> RecipeOut:
    name = name or random_string()
    return user.repos.recipes.create(
        RecipeDraft(user_id=user.user_id, group_id=user.group_id, name=name, slug=random_string())
    )


def payload(entry_date: date, *, week: bool = False, **fields) -> dict:
    fields.setdefault("title", random_string())
    end_date = (entry_date + timedelta(days=6)).isoformat() if week else None
    return {"date": entry_date.isoformat(), "endDate": end_date, **fields}


def add(api_client: TestClient, headers: dict, entry_date: date, **fields) -> dict:
    response = api_client.post(api_routes.households_mealplans, json=payload(entry_date, **fields), headers=headers)
    assert response.status_code == 201, response.text
    return response.json()


def close(api_client: TestClient, headers: dict, until: date | None):
    body = {"closedUntil": until.isoformat() if until else None}
    return api_client.put(api_routes.households_mealplans_closed, json=body, headers=headers)


def get_plan(api_client: TestClient, user: TestUser) -> list[dict]:
    params = {"include_suggestions": True, "include_week_entries": True, "perPage": -1}
    response = api_client.get(api_routes.households_mealplans, params=params, headers=user.token)
    assert response.status_code == 200
    keys = ("id", "date", "endDate", "position", "title", "recip
... [13943 more characters]
````
<details><summary>result, 3569 chars</summary>

````
/dev/loop0     917504 891078 26426   98% /work/mealie
self = <mealie.routes.recipe.bulk_actions.RecipeBulkActionsController object at 0x7f621e7523c0>
delete_recipes = DeleteRecipes(recipes=['9nhroiz332', '3zi3jo5yck'])

    @router.post("/delete")
    def bulk_delete_recipes(self, delete_recipes: DeleteRecipes):
        # TODO: this route should be migrated to the standard recipe controller
        try:
            self.recipe_service.delete_many(delete_recipes.recipes)
        except PermissionDenied as e:
            self.logger.error("Permission Denied on recipe controller action")
            raise forbidden("Permission Denied") from e
>       except MealPlanClosedForRecipe:
               ^^^^^^^^^^^^^^^^^^^^^^^
E       NameError: name 'MealPlanClosedForRecipe' is not defined

mealie/routes/recipe/bulk_actions.py:78: NameError
---------------------------- Captured stdout setup -----------------------------
[INFO|registration_service|L112] 2026-12-25T16:12:08: Registering user ia7v8sox70
[INFO|_client|L1085] 2026-12-25T16:12:08: HTTP Request: POST http://testserver/api/users/register "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-25T16:12:08: HTTP Request: POST http://testserver/api/auth/token "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-25T16:12:08: HTTP Request: GET http://testserver/api/users/self "HTTP/1.1 200 OK"
------------------------------ Captured log setup ------------------------------
INFO     root:registration_service.py:112 Registering user ia7v8sox70
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/users/register "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/auth/token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: GET http://testserver/api/users/self "HTTP/1.1 200 OK"
----------------------------- Captured stdout call -----------------------------
[INFO|_client|L1085] 2026-12-25T16:12:08: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-25T16:12:08: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-25T16:12:08: HTTP Request: PUT http://testserver/api/households/mealplans/closed "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-25T16:12:08: HTTP Request: GET http://testserver/api/households/mealplans?include_suggestions=true&include_week_entries=true&perPage=-1 "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-25T16:12:
... [1069 more characters]
````
</details>

**25. Bash** 
````
cd /work/mealie; sed -i 's/^from mealie.core.exceptions import NoEntryFound, PermissionDenied$/from mealie.core.exceptions import MealPlanClosedForRecipe, NoEntryFound, PermissionDenied/' mealie/routes/recipe/bulk_actions.py
timeout 580 uv run --frozen pytest -q -p no:cacheprovider -n 3 tests/integration_tests/user_household_tests/ tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests/scheduler 2>&1 | tail -15
timeout 580 uv run --frozen pytest -q -p no:cacheprovider -n 3 tests/integration_tests/admin_tests tests/integration_tests/recipe_tests tests/integration_tests/user_tests 2>&1 | tail -10; df -i . | tail -1
````
<details><summary>result, 2696 chars</summary>

````
[INFO|migration|L611] 2026-12-25T16:12:23: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T16:12:23: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T16:12:23: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-25T16:12:23: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-25T16:12:23: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-25T16:12:23: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-25T16:12:23: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-25T16:12:23: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-25T16:12:23: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-25T16:12:23: Running upgrade a136609cde0f -> 7d3f9a1c5e24, add meal plan suggested
[INFO|migration|L611] 2026-12-25T16:12:23: Running upgrade 7d3f9a1c5e24 -> b4e1c7a9d2f6, add meal plan bought
[INFO|migration|L611] 2026-12-25T16:12:23: Running upgrade b4e1c7a9d2f6 -> c9d4e2f7a1b8, add meal plan closed until to household preferences
[INFO|init_db|L134] 2026-12-25T16:12:23: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T16:12:23: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T16:12:23: Generating Default User
[INFO|migration|L611] 2026-12-25T16:13:24: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-25T16:13:24: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-25T16:13:24: Running upgrade a136609cde0f -> 7d3f9a1c5e24, add meal plan suggested
[INFO|migration|L611] 2026-12-25T16:13:24: Running upgrade 7d3f9a1c5e24 -> b4e1c7a9d2f6, add meal plan bought
[INFO|migration|L611] 2026-12-25T16:13:24: Running upgrade b4e1c7a9d2f6 -> c9d4e2f7a1b8, add meal plan closed until to household preferences
[INFO|init_db|L134] 2026-12-25T16:13:24: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T16:13:24: Generating Default Group and Househol
... [196 more characters]
````
</details>

**26. Bash** 
````
cd /work/mealie; ls tests/integration_tests; (timeout 590 uv run --frozen pytest -p no:cacheprovider -n 3 tests/integration_tests/user_household_tests/ tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests/scheduler -q -o log_cli=false > /tmp/a.log 2>&1); grep -E "^FAILED|^ERROR |passed|failed" /tmp/a.log | tail -15
````
<details><summary>result, 358 chars</summary>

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
FAILED tests/integration_tests/test_route_permissions.py::test_routes_declare_expected_permissions
````
</details>

The new meal plan tests pass, and I'm now running the wider test set. One route permission test failed, so I'm checking it.


**27. Bash** 
````
cd /work/mealie; grep -B5 "Error\b\|^E " /tmp/a.log | head -30; tail -5 /tmp/a.log; grep -n "mealplan" tests/integration_tests/test_route_permissions.py
````
<details><summary>result, 1707 chars</summary>

````
___________________ test_routes_declare_expected_permissions ___________________
[gw1] linux -- Python 3.14.6 /work/mealie/.venv/bin/python

    def test_routes_declare_expected_permissions():
>       assert declared_route_permissions() == EXPECTED_ROUTE_PERMISSIONS
E       AssertionError: assert {<Perm.HOUSEH...tions/email'}} == {<Perm.GROUP_...bhooks', ...}}
E         
E         Omitting 3 identical items, use -vv to show
E         Differing items:
E         {<Perm.HOUSEHOLD_MANAGE: 'household:manage'>: {'DELETE  /api/households/events/notifications/{item_id}', 'DELETE  /api...nts/notifications', 'GET     /api/households/events/notifications/{item_id}', 'GET     /api/households/webhooks', ...}} != {<Perm.HOUSEHOLD_MANAGE: 'household:manage'>: {'DELETE  /api/households/events/notifications/{item_id}', 'DELETE  /api...nts/notifications', 'GET     /api/households/events/notifications/{item_id}', 'GET     /api/households/webhooks', ...}}
E         Use -v to get more diff

tests/integration_tests/test_route_permissions.py:107: AssertionError
[INFO|migration|L611] 2026-12-25T16:13:48: Running upgrade 7d3f9a1c5e24 -> b4e1c7a9d2f6, add meal plan bought
[INFO|migration|L611] 2026-12-25T16:13:48: Running upgrade b4e1c7a9d2f6 -> c9d4e2f7a1b8, add meal plan closed until to household preferences
[INFO|init_db|L134] 2026-12-25T16:13:48: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T16:13:48: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T16:13:48: Generating Default User
76:        "POST    /api/households/mealplans/ical",
77:        "DELETE  /api/households/mealplans/ical",
78:        "POST    /api/households/mealplans/{item_id}/accept",
````
</details>

**28. Bash** 
````
cd /work/mealie; sed -i 's|^        "POST    /api/households/mealplans/{item_id}/accept",|&\n        "PUT     /api/households/mealplans/closed",|' tests/integration_tests/test_route_permissions.py
(timeout 590 uv run --frozen pytest -p no:cacheprovider -n 3 tests/integration_tests/user_household_tests/ tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests/scheduler -rf > /tmp/a.log 2>&1; echo exit $?); grep -aE "^FAILED|^ERROR |[0-9]+ passed" /tmp/a.log | tail -15
(timeout 590 uv run --frozen pytest -p no:cacheprovider -n 3 tests/integration_tests/{admin_tests,user_recipe_tests,user_tests,user_group_tests,category_tag_tool_tests} tests/integration_tests/test_openapi.py -rf > /tmp/b.log 2>&1; echo exit $?); grep -aE "^FAILED|^ERROR |[0-9]+ passed" /tmp/b.log | tail -15
````
<details><summary>result, 78 chars</summary>

````
exit 0
654 passed in 56.27s
exit 0
1905 passed, 10 skipped in 62.71s (0:01:02)
````
</details>

**29. Bash** 
````
cd /work/mealie; uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -15; git status --short; df -i . | tail -1; git diff mealie/repos mealie/routes/recipe
````
<details><summary>result, 18787 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 721 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_meals.py:1:1: I001 [*] Import block is un-sorted or un-formatted
mealie/repos/repository_recipes.py:1:1: I001 [*] Import block is un-sorted or un-formatted
mealie/routes/households/controller_mealplan.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 3 errors.
[*] 3 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_meals.py:68: error: Argument 2 to "require_open_days" has incompatible type "UUID | None"; expected "UUID"  [arg-type]
mealie/repos/repository_meals.py:161: error: Argument 2 to "require_open_days" has incompatible type "UUID | None"; expected "UUID"  [arg-type]
mealie/repos/repository_meals.py:176: error: Argument 2 to "require_open_days" has incompatible type "UUID | None"; expected "UUID"  [arg-type]
mealie/repos/repository_meals.py:187: error: Argument 2 to "require_open_days" has incompatible type "UUID | None"; expected "UUID"  [arg-type]
mealie/repos/repository_meals.py:193: error: Argument 2 to "require_open_days" has incompatible type "UUID | None"; expected "UUID"  [arg-type]
Found 5 errors in 1 file (checked 496 source files)
 M docs/product.md
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-18.00.00_c9d4e2f7a1b8_add_meal_plan_closed_until.py
?? mealie/repos/meal_plan_closing.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_closed.py
?? tests/integration_tests/user_household_tests
... [16287 more characters]
````
</details>

**30. Bash** 
````
cd /work/mealie; sed -i 's/household_id: UUID4)/household_id: UUID4 | None)/; s/household_id: UUID4, \*days/household_id: UUID4 | None, *days/' mealie/repos/meal_plan_closing.py; uv run --frozen ruff check --fix mealie tests; uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -3
(timeout 590 uv run --frozen pytest -p no:cacheprovider -n 3 tests/integration_tests/{admin_tests,user_household_tests,user_recipe_tests,user_tests,user_group_tests,category_tag_tool_tests,public_explorer_tests,recipe_migration_tests} tests/integration_tests/test_*.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests/scheduler -rf > /tmp/a.log 2>&1; echo exit $?); grep -aE "^FAILED|^ERROR |[0-9]+ passed" /tmp/a.log | tail -15; git status --short
````
<details><summary>result, 1703 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 3 errors (3 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
722 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 496 source files
exit 0
2775 passed, 10 skipped in 104.73s (0:01:44)
 M docs/product.md
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-18.00.00_c9d4e2f7a1b8_add_meal_plan_closed_until.py
?? mealie/repos/meal_plan_closing.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_closed.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_summary.py
````
</details>

**31. Bash** 
````
cd /work/mealie; cat >> /work/handoff/worklog.md <<'EOF'
- **Code generator needs `PRODUCTION=false` (minor).** `main.py routes` run directly failed on a missing `PRODUCTION` setting, which `mise.toml` normally provides. Reran with it set.
- **Guess: unchanged closed list in a reorder is accepted (minor).** The request does not say. Only a change to a closed list is refused. The same reading applies to a copy that would neither add nor remove anything on a closed day.
- **Guess: deleting recipes and deleting or moving users are refused too (major).** The request says "whichever way it is tried", but these product rules remove or move meals as a side effect. The owner should confirm.
- **Guess: the summary follows the 31-day limit and returns `mealCount` (minor).** Both come from rules in `docs/product.md`; the request mentions neither.
EOF
git add -A && git status --short | wc -l && git commit -qm "feat: close the meal plan and summarize planned recipes

Households can close their plan up to a day. Changes to meals on closed days are refused with 409,
including recipe deletion and user deletion or moves which would change them.

GET /households/mealplans/summary counts the planned recipes of a date range.

The generated TypeScript types are not updated: json2ts and the frontend dependencies were not available.
````
<details><summary>result, 1692 chars</summary>

````
22
    
    GET /households/mealplans/summary counts the planned recipes of a date range.
    
    The generated TypeScript types are not updated: json2ts and the frontend dependencies were not available.

 docs/product.md                                    |  29 +-
 ...0.00_c9d4e2f7a1b8_add_meal_plan_closed_until.py |  26 ++
 mealie/core/exceptions.py                          |  27 ++
 mealie/db/models/household/preferences.py          |   4 +
 mealie/lang/messages/en-US.json                    |   3 +
 mealie/repos/meal_plan_closing.py                  |  41 +++
 mealie/repos/repository_meals.py                   |  80 +++++-
 mealie/repos/repository_recipes.py                 |  12 +-
 mealie/repos/repository_users.py                   |  38 ++-
 mealie/routes/_base/mixins.py                      |   7 +-
 mealie/routes/_base/permissions.py                 |   5 +
 mealie/routes/households/controller_mealplan.py    |  34 ++-
 mealie/routes/recipe/bulk_actions.py               |   6 +-
 mealie/routes/recipe/recipe_crud_routes.py         |   7 +-
 mealie/routes/users/crud.py                        |   5 +-
 mealie/schema/meal_plan/__init__.py                |   8 +
 mealie/schema/meal_plan/new_meal.py                |  23 ++
 mealie/services/backups_v2/alchemy_exporter.py     |   2 +-
 tests/integration_tests/test_route_permissions.py  |   1 +
 .../test_group_mealplan_closed.py                  | 291 +++++++++++++++++++++
 .../test_group_mealplan_summary.py                 |  73 ++++++
 tests/utils/api_routes/__init__.py                 |   4 +
 22 files changed, 710 insertions(+), 16 deletions(-)
````
</details>

Both features are built in the backend and committed as one commit: closing the plan (`GET`/`PUT /closed`) and the recipe count (`GET /summary`). `docs/product.md` describes both. One thing is missing: **the generated TypeScript types are not updated**, so run `mise run dev:generate` on a full setup.

**What you get**
- A change touching a closed day is refused with 409 and a readable message, and nothing in the request is carried out. This covers adding, random meals, editing, moving, removing, accepting, reordering and copying.
- Closed days can still be read, copied from and put on the shopping list.
- The summary lists the planned recipes, most frequent first, then by name ignoring case.
- There is a database migration for the new "closed until" date, and backup restore handles that date.

**Decisions to check**
- **Deleting recipes and users:** this is the one to confirm. Both would remove meals, so they are now refused if a closed meal is affected. The same goes for moving a user to another household if that would take meals off, or put meals onto, a closed day.
    - Recipes are shared within a group, so one household's closed plan can stop another household from deleting a recipe.
    - A bulk delete with one such recipe deletes none of them.
    - Closed days only accumulate, so these recipes and users stay undeletable until a manager reopens the plan.
- **Suggestions:** they count as meals, so they can't be added, changed or accepted on closed days either.
- **Nothing actually changes:** a reorder that lists a closed day exactly as it is goes through.
- **Summary rules:** the existing product rules apply, so it takes at most 31 days (422 otherwise) and also returns `mealCount`. Week meals count if their week starts in the range. Suggestions don't count.

**Checks**
- **Tests:** 2775 passed and 10 skipped. This covers the integration tests plus the backup, repository and scheduler unit tests, not the full suite.
- **Lint and types:** `ruff format`, `ruff check` and `mypy` are clean.
- **Not run:** PostgreSQL and frontend checks.

**Limits**
- A write that arrives at the same instant the plan is being closed could still get through.
- I did not check how the app's screens show the new refusal when deleting a recipe or user.

**Workstation problem:** the code generator started installing frontend dependencies on its own and used up every file slot on the disk, so git couldn't write. I removed the two directories that run had created (`.pnpm-store` and `frontend/node_modules`). This and my other guesses are in `/work/handoff/worklog.md`.
