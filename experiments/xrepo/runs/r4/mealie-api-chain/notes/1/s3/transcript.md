# 1 / s3


**1. Bash** 
````
cat docs/product.md && git log --oneline | head -5 && git status --short && ls docs /work/handoff; ls mealie/routes/households mealie/services mealie/repos mealie/schema/meal_plan; grep -rn -i "mealplan\|meal_plan\|GroupMealPlan" mealie --include=*.py -l
````
<details><summary>result, 18281 chars</summary>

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

A member with the permission to manage the household can change, move and remove every entry. Other members can do this only with their own entries, in whichever way they do it: a change, a rem
... [15781 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py mealie/schema/meal_plan/__init__.py mealie/db/models/household/mealplan.py mealie/services/household_services/mealplan_shopping_service.py mealie/routes/households/__init__.py; ls mealie/services/household_services; cat mealie/routes/households/controller_mealplan_rules.py
````
<details><summary>result, 2099 chars</summary>

````
<persisted-output>
Output too large (46.6KB). Full output saved to: /root/.claude/projects/-work-mealie/c7315750-2143-4e49-a143-d2ef7fa9ac23/tool-results/bw16jps9p.txt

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
from mealie.repos.repository_meals import RepositoryMeals
[… 44.8KB omitted …]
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
</persisted-output>
````
</details>

**3. Bash** 
````
cat mealie/db/models/household/preferences.py mealie/db/models/household/household.py mealie/routes/households/controller_household_self_service.py mealie/routes/households/controller_mealplan_ical.py mealie/core/exceptions.py; ls tests/integration_tests/user_household_tests tests/fixtures mealie/alembic/versions | tail -80
````
<details><summary>result, 19717 chars</summary>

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
... [17217 more characters]
````
</details>

**4. Bash** 
````
git show --stat HEAD HEAD~1; grep -rn "mealplan\|meal_plan\|MealPlan\|group_meal_plan" mealie/db/models/recipe mealie/db/models/users mealie/db/models/group mealie/repos/repository_recipes.py mealie/services/recipe mealie/services/user_services mealie/services/group_services mealie/routes --include=*.py | grep -v "routes/households/controller_mealplan" ; grep -rn "GroupMealPlan\|\.meals\b\|group_meal_plan" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 14645 chars</summary>

````
commit d337cecea408905e2f8f5650ca35d1098671b1d2
Author: Dev <dev@localhost>
Date:   Fri Dec 25 13:26:14 2026 +0000

    feat: shop for the meal plan
    
    POST /households/mealplans/shopping puts the ingredients of the planned
    recipes for up to 31 days on a shopping list. The request marks each
    entry as bought, and later requests leave these entries out.
    
    Copy, shopping and reorder return mealCount. Reorder now answers 200
    with this body, not 204.

 docs/product.md                                    |  38 +++-
 frontend/app/lib/api/types/meal-plan.ts            |  13 ++
 frontend/app/tests/factories.ts                    |   1 +
 ...5-12.00.00_7b2e9c4a1f36_add_meal_plan_bought.py |  33 ++++
 mealie/db/models/household/mealplan.py             |   1 +
 mealie/lang/messages/en-US.json                    |   1 +
 mealie/repos/repository_meals.py                   |  46 ++++-
 mealie/routes/households/controller_mealplan.py    |  26 ++-
 mealie/schema/meal_plan/__init__.py                |   6 +
 mealie/schema/meal_plan/new_meal.py                |  43 ++++-
 .../mealplan_shopping_service.py                   |  43 +++++
 .../user_household_tests/test_group_mealplan.py    |  10 +-
 .../test_group_mealplan_copy.py                    |   7 +-
 .../test_group_mealplan_shopping.py                | 200 +++++++++++++++++++++
 .../test_group_mealplan_suggestions.py             |   8 +-
 tests/utils/api_routes/__init__.py                 |   2 +
 16 files changed, 455 insertions(+), 23 deletions(-)

commit 2dc9fdd72681ebb6f2aec6e2313763ff21d5461e
Author: Dev <dev@localhost>
Date:   Fri Dec 25 13:14:14 2026 +0000

    feat: add meal suggestions to the meal plan
    
    Each household member can suggest a meal. A manager accepts it with
    POST /households/mealplans/{id}/accept. A suggestion does not count as
    planned until then.
    
    A member without the permission to manage the household can change,
    move to another day, or remove only their own entries.

 docs/product.md                                    |  35 ++-
 frontend/app/lib/api/types/meal-plan.ts            |  31 ++-
 frontend/app/tests/factories.ts                    |   1 +
 ...00.00_c4d1f7a92b58_add_meal_plan_suggestions.py |  37 +++
 mealie/core/exceptions.py                          |  16 ++
 mealie/db/models/household/mealplan.py        
... [12145 more characters]
````
</details>

**5. Bash** 
````
cat mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 15363 chars</summary>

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
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, forbidden, has_permission, not_found, require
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
from mealie.services.household_services.shopping_lists import ShoppingListService
from mealie.services.query_filter.builder import QueryFilterBuilder

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
}
"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""


@controller(router)
class GroupMealplanController(Bas
... [12863 more characters]
````
</details>

**6. Bash** 
````
cat mealie/repos/repository_meals.py
````
<details><summary>result, 15990 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import or_, select, update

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
    def page_entries(
        self, pagination: PaginationQuery, *, include_suggestions: bool = False
    ) -> PaginationBase[PlanEntryOut]:
        extra_filter = None if include_suggestions else GroupMealPlan.is_planned()
        return self.page_all(pagination, extra_filter=extra_filter)

    def accept(self, item_id: int) -> PlanEntryOut:
        """Makes a suggestion a planned meal, which goes into its list by meal type like a new entry"""
        entry = self._query_one(match_value=item_id)
        if not entry.suggested:
            raise MealPlanEntryNotSuggested

        try:
            entry.position = self._insert_position(entry.date, entry.end_date, entry.entry_type, exclude_id=entry.id)
            entry.suggested = False
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        return self.schema.model_validate(entry)

    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
        current_entry = self._query_one(match_value=match_value)
        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
        new_data["user_id"] = current_entry.user_id
        # only `accept` turns a suggestion into a planned meal
        new_data["suggested"] = current_entry.suggested

        new_date = new_data.get("date", current_entry.date)
        new_end_date = new_data.get("end_date", current_entry.end_date)
        # end_date = None => meal is scheduled on a specific weekday
        schedule_changed = new_date != current_entry.date or (new_end_date is not None) != (
            current_entry.end_date is no
... [13490 more characters]
````
</details>

**7. Bash** 
````
cat mealie/schema/meal_plan/new_meal.py mealie/schema/meal_plan/__init__.py mealie/db/models/household/mealplan.py mealie/services/household_services/mealplan_shopping_service.py mealie/routes/households/__init__.py
````
<details><summary>result, 14255 chars</summary>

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
... [11755 more characters]
````
</details>

**8. Bash** 
````
cat mealie/routes/_base/permissions.py; grep -n "mealplan" -B1 -A4 mealie/lang/messages/en-US.json; cat mealie/alembic/versions/2026-12-25-12*.py tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py | head -130; cat tests/integration_tests/test_route_permissions.py | head -80; cat dev/code-generation/main.py; grep -n "dev:generate" -A8 mise.toml
````
<details><summary>result, 16270 chars</summary>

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


def has_permission(user: PrivateUser, perm: Perm) -> bool:
    """For routes where the permission decides what the user can do, not if they can call the route"""
    return _GRANTED_BY[perm](user)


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
        if not 
... [13770 more characters]
````
</details>

**9. Bash** 
````
cat mealie/routes/_base/mixins.py; grep -n "exception" -i mealie/app.py mealie/routes/handlers.py; cat mealie/routes/handlers.py; grep -n "def delete\|def delete_many\|def update\b\|def update(\|def patch\|_delete_recipe\|\.delete(" mealie/repos/repository_generic.py mealie/repos/repository_recipes.py mealie/repos/repository_users.py mealie/services/recipe/recipe_service.py mealie/services/recipe/recipe_bulk_service.py
````
<details><summary>result, 8703 chars</summary>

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
       
... [6203 more characters]
````
</details>

**10. Bash** 
````
grep -rnE "(recipes|users|households|groups|group_recipes|self\.repo|repo|self\.mixins|mixins)\.(delete|delete_many|delete_one|delete_all)\b|session\.delete\(|delete\((RecipeModel|User)\b|household_id *=|\.household *=" mealie --include=*.py | grep -v alembic; cat mealie/db/fixes/fix_migration_data.py | sed -n 1,80p; cat mealie/routes/admin/admin_management_users.py
````
<details><summary>result, 29380 chars</summary>

````
mealie/routes/recipe/_base.py:44:        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes
mealie/routes/recipe/_base.py:48:        return get_repositories(self.session, group_id=self.group_id, household_id=None).cookbooks
mealie/routes/recipe/timeline_events.py:39:        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes
mealie/routes/recipe/timeline_events.py:105:            household_id=recipe.household_id,
mealie/routes/recipe/timeline_events.py:136:                household_id=recipe.household_id,
mealie/routes/recipe/timeline_events.py:149:        event = self.mixins.delete_one(item_id)
mealie/routes/recipe/timeline_events.py:164:                household_id=recipe.household_id,
mealie/routes/recipe/timeline_events.py:194:                    household_id=recipe.household_id,
mealie/routes/recipe/recipe_crud_routes.py:433:            household_id=new_recipe.household_id,
mealie/routes/recipe/recipe_crud_routes.py:535:            household_id=self.household_id,
mealie/routes/recipe/recipe_crud_routes.py:558:                household_id=recipe.household_id,
mealie/routes/recipe/recipe_crud_routes.py:652:            self.session, group_id=self.group_id, household_id=None
mealie/routes/recipe/recipe_crud_routes.py:687:                household_id=new_recipe.household_id,
mealie/routes/recipe/recipe_crud_routes.py:710:                household_id=new_recipe.household_id,
mealie/routes/recipe/recipe_crud_routes.py:732:                household_id=recipe.household_id,
mealie/routes/recipe/recipe_crud_routes.py:762:                        household_id=household_id,
mealie/routes/recipe/recipe_crud_routes.py:780:                household_id=recipe.household_id,
mealie/routes/recipe/recipe_crud_routes.py:810:                        household_id=household_id,
mealie/routes/recipe/recipe_crud_routes.py:829:                household_id=recipe.household_id,
mealie/routes/recipe/recipe_crud_routes.py:852:                household_id=recipe.household_id,
mealie/routes/recipe/shared_routes.py:24:    db = get_repositories(session, group_id=None, household_id=None)
mealie/routes/organizers/controller_tags.py:78:                household_id=None,
mealie/routes/organizers/controller_tags.py:99:                household_id=None,
mealie/routes/organizers/controller_tags.py:117:            tag = self.repo.delete(item_id)
mealie/routes/organizers/controller_tags.py:126:                household_id=N
... [26880 more characters]
````
</details>

**11. Bash** 
````
cat mealie/services/backups_v2/alchemy_exporter.py | sed -n 20,200p; grep -rn "household_preferences.update\|preferences" mealie/routes/admin mealie/services/group_services mealie/services/household_services/household_service.py; grep -n "class UserBase\b" -A40 mealie/schema/user/user.py; sed -n 1,90p mealie/routes/users/crud.py
````
<details><summary>result, 14095 chars</summary>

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
... [11595 more characters]
````
</details>

**12. Bash** 
````
cat mealie/routes/users/_helpers.py mealie/repos/repository_users.py; sed -n 80,215p mealie/db/models/users/users.py; sed -n 150,205p mealie/repos/repository_recipes.py; sed -n 825,850p mealie/services/recipe/recipe_service.py; grep -n "delete" -B3 -A15 mealie/routes/recipe/bulk_actions.py | head -40; grep -n "delete_one\|delete_many\|def handle_exceptions" -B3 -A25 mealie/routes/recipe/recipe_crud_routes.py | sed -n 1,90p; sed -n 70,95p mealie/routes/admin/admin_management_households.py; sed -n 75,95p mealie/routes/admin/admin_management_groups.py
````
<details><summary>result, 21695 chars</summary>

````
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
        _assert_non_admin_user_change_allowed(user_id, current_user, new_data)
        return

    if current_user.id != user_id:
        raise forbidden("Use the Admin API to update other users")

    # Admin is trying to edit themselves
    if any(getattr(current_user, p) != getattr(new_data, p) for p in permission_attrs):
        # prevent an admin from excalating their own permissions
        raise forbidden("Admins can't change their own permissions")
import random
import shutil

from pydantic import UUID4
from sqlalchemy import select, update

from mealie.assets import users as users_assets
from mealie.core.config import get_app_settings
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.schema.user.user import PrivateUser, UserRatingOut

from ..db.models.users import User
from .repository_generic import GroupRepositoryGeneric

settings = get_app_settings()


class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
    def update_password(self, id, password: str):
        entry = self._query_one(match_value=id)
        if settings.IS_DEMO:
            user_to_update = self.schema.model_validate(entry)
            if user_to_update.is_default_user:
                # do not update t
... [19195 more characters]
````
</details>

**13. Bash** 
````
grep -rn "users\.\(update\|patch\)\b\|repos\.users\.update(\|db\.users\.update\|\.users\.update(\|users\.patch(" mealie | grep -v alembic; sed -n 200,300p mealie/repos/repository_generic.py; sed -n 1,80p mealie/routes/_base/base_controllers.py; grep -rn "def auto_init" -A90 mealie/db/models/_model_utils/auto_init.py | head -110
````
<details><summary>result, 12562 chars</summary>

````
mealie/routes/households/controller_household_self_service.py:80:        return self.repos.users.update(permissions.user_id, target_user)
mealie/routes/users/crud.py:68:            self.repos.users.update(item_id, new_data.model_dump())
mealie/routes/users/images.py:41:        self.repos.users.patch(id, {"cache_key": cache.new_key()})
mealie/scripts/change_password.py:44:            repos.users.update(user.id, user)
mealie/scripts/make_admin.py:22:        repos.users.update(user.id, user)
mealie/services/user_services/user_service.py:34:        return self.repos.users.update(user.id, user)
mealie/services/user_services/user_service.py:39:        return self.repos.users.update(user.id, user)
mealie/services/user_services/password_reset_service.py:82:        new_user = self.db.users.update_password(user.id, password_hash)
mealie/core/security/providers/openid_provider.py:147:            repos.users.update(user.id, user)
mealie/core/security/providers/openid_provider.py:293:            repos.users.patch(user_id, {"cache_key": cache.new_key(), "external_avatar_hash": picture_hash})
mealie/core/security/providers/ldap_provider.py:206:                db.users.update(user.id, user)
mealie/core/security/providers/credentials_provider.py:46:            db.users.update(user.id, user)
mealie/core/security/providers/credentials_provider.py:55:        user = db.users.update(user.id, user)
    def create_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
        new_documents = []
        try:
            for document in data:
                document = document if isinstance(document, dict) else document.model_dump()
                new_document = self.model(session=self.session, **document)
                new_documents.append(new_document)

            self.session.add_all(new_documents)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        for created_document in new_documents:
            self.session.refresh(created_document)

        return [self.schema.model_validate(x) for x in new_documents]

    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> Schema:
        """Update a database entry.
        Args:
            session (Session): Database Session
            match_value (str): Match "key"
            new_data (str): Match "value"

        Returns:
            dict: Returns a dictionary representation of the database entry
        """
      
... [10062 more characters]
````
</details>

**14. Bash** 
````
cat > /tmp/impl.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

sub("mealie/db/models/household/preferences.py", "from typing import TYPE_CHECKING\n", "import datetime\nfrom typing import TYPE_CHECKING\n")
sub("mealie/db/models/household/preferences.py", "    # Recipe Defaults\n", """    # The meal plan is closed up to and including this day. Only the meal plan routes read and set it
    mealplan_closed_until: Mapped[datetime.date | None] = mapped_column(sa.Date, nullable=True)

    # Recipe Defaults
""")

Path("mealie/alembic/versions/2026-12-25-18.00.00_e5a9d3c7b140_add_meal_plan_closed_until.py").write_text('''"""add meal plan closed until to household preferences

Revision ID: e5a9d3c7b140
Revises: 7b2e9c4a1f36
Create Date: 2026-12-25 18:00:00.000000

"""

import sqlalchemy as sa
from alembic import op


# revision identifiers, used by Alembic.
revision = "e5a9d3c7b140"
down_revision: str | None = "7b2e9c4a1f36"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("household_preferences", schema=None) as batch_op:
        batch_op.add_column(sa.Column("mealplan_closed_until", sa.Date(), nullable=True))


def downgrade():
    with op.batch_alter_table("household_preferences", schema=None) as batch_op:
        batch_op.drop_column("mealplan_closed_until")
''')

sub("mealie/services/backups_v2/alchemy_exporter.py", 'look_for_date = {"date_added", "date", "end_date"}', 'look_for_date = {"date_added", "date", "end_date", "mealplan_closed_until"}')

sub("mealie/core/exceptions.py", "class OpenAIServiceError", '''class MealPlanDayClosed(Exception):
    """
    This exception is raised when something would change a closed day of a meal plan.
    """

    pass


class OpenAIServiceError''')

Path("mealie/repos/meal_plan_closing.py").write_text('''"""Checks that nothing changes on the closed days of a meal plan"""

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
        select(GroupMealPlan.
... [14092 more characters]
````
<details><summary>result, 2525 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Traceback (most recent call last):
  File "/tmp/impl.py", line 180, in <module>
    sub(r, "from mealie.db.models.household.household_to_recipe", "from mealie.db.models.household.mealplan import GroupMealPlan\nfrom mealie.db.models.household.household_to_recipe")
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/impl.py", line 6, in sub
    assert s.count(old) >= 1, (path, old)
           ^^^^^^^^^^^^^^^^^
AssertionError: ('mealie/repos/repository_recipes.py', 'from mealie.db.models.household.household_to_recipe')
43:def get_locale_provider(accept_language: str | None = Header(None)) -> Translator:
44-    factory = _load_factory()
45-    accept_language = accept_language or "en-US"
46-    return factory.get(accept_language)
47-
48-
49-def get_locale_config(accept_language: str | None = Header(None)) -> LocaleConfig:
50-    if accept_language and accept_language in LOCALE_CONFIG:
51-        return LOCALE_CONFIG[accept_language]
mealie/routes/households/controller_mealplan_ical.py:32:        self.repos.household_preferences.update(self.household_id, {"mealplan_ical_token": token})
mealie/routes/households/controller_household_self_service.py:57:        return self.repos.household_preferences.update(self.household_id, new_pref)
mealie/routes/admin/admin_management_households.py:70:            household.preferences = self.repos.household_preferences.update(item_id, preferences)
21:def test_every_datetime_column_survives_a_backup():
22-    """Restores rebuild datetimes by column name, so an unregistered one comes back as a string.
23-
24-    The failure is silent at backup time and only shows up on restore, so this asserts the two stay
25-    in step rather than waiting for someone to notice a broken restore.
26-    """
27-    datetime_columns = {
28-        column.name
29-        for table in SqlAlchemyBase.metadata.tables.values()
30-        for column in table.columns
31-        if isinstance(column.type, NaiveDateTime)
32-    }
33-
34:    unregistered = datetime_columns - AlchemyExporter.look_for_datetime
35-    assert not unregistered, (
36:        f"datetime columns missing from AlchemyExporter.look_for_datetime: {sorted(unregistered)}. "
37-        "Add them, or they will rest
... [25 more characters]
````
</details>

The script stopped partway on an import line I had guessed. I'll check the real imports and apply the remaining edits.


**15. Bash** 
````
sed -n 1,40p mealie/repos/repository_recipes.py
python3 - <<'EOF'
s=open('/tmp/impl.py').read()
head=s[:s.index('sub("mealie/db/models')]
rest=s[s.index('r = "mealie/repos/repository_recipes.py"'):]
rest=rest.replace('sub(r, "from mealie.db.models.household.household_to_recipe", "from mealie.db.models.household.mealplan import GroupMealPlan\\nfrom mealie.db.models.household.household_to_recipe")\n','')
open('/tmp/impl2.py','w').write(head+rest)
EOF
grep -c "household_to_recipe" /tmp/impl2.py
````
<details><summary>result, 1674 chars</summary>

````
import re as re
from collections.abc import Iterable, Sequence
from datetime import UTC, datetime
from typing import Self
from uuid import UUID

import sqlalchemy as sa
from fastapi import HTTPException
from humps import decamelize
from pydantic import UUID4
from slugify import slugify
from sqlalchemy.exc import IntegrityError

from mealie.db.models.household import Household, HouseholdToRecipe
from mealie.db.models.recipe.category import Category
from mealie.db.models.recipe.ingredient import RecipeIngredientModel, RecipeIngredientSubstitutionModel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.recipe.tag import Tag
from mealie.db.models.recipe.tool import Tool
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.db.models.users.users import User
from mealie.pkgs import cache
from mealie.schema.cookbook.cookbook import CookBookOut
from mealie.schema.recipe import RecipeOut
from mealie.schema.recipe.recipe import RecipeDraft, RecipePagination, RecipeSummary, create_recipe_slug
from mealie.schema.recipe.recipe_suggestion import RecipeSuggestionQuery
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.query_filter.builder import QueryFilterBuilder

from ..db.models._model_base import SqlAlchemyBase
from ._recipe_suggestions import RecipeSuggestionMixin
from .repository_generic import HouseholdRepositoryGeneric


class RepositoryRecipes(RecipeSuggestionMixin, HouseholdRepositoryGeneric[RecipeOut, RecipeModel]):
    user_id: UUID4 | None = None
    _last_made_household_id: UUID4 | None = None

    @property
    def column_aliases(self) -> dict[str, sa.ColumnElement]:
0
````
</details>

**16. Bash** 
````
python3 - <<'EOF'
p='/tmp/impl2.py'
s=open(p).read()
s=s.replace('r = "mealie/repos/repository_recipes.py"\n','''r = "mealie/repos/repository_recipes.py"
sub(r, "from mealie.db.models.household import Household, HouseholdToRecipe\\n", "from mealie.db.models.household import GroupMealPlan, Household, HouseholdToRecipe\\n")
''',1)
open(p,'w').write(s)
EOF
uv run --frozen python /tmp/impl2.py && sed -n 1,30p mealie/app.py && grep -n "register_debug_handler\|handlers" mealie/app.py
````
<details><summary>result, 1389 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
import re
import warnings

# pyrdfa3 is no longer being updated and has docstrings that emit syntax warnings
warnings.filterwarnings(
    "ignore", module=".*pyRdfa", category=SyntaxWarning, message=re.escape("invalid escape sequence '\\-'")
)

# ruff: noqa: E402
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.routing import APIRoute
from starlette.middleware.sessions import SessionMiddleware

from mealie.core.config import get_app_settings
from mealie.core.root_logger import get_logger
from mealie.core.settings import branding
from mealie.core.settings.static import APP_VERSION
from mealie.middleware.body_size_limit import BodySizeLimitMiddleware
from mealie.middleware.locale_context import LocaleContextMiddleware
from mealie.routes import router, spa, utility_routes
from mealie.routes.handlers import register_debug_handler
from mealie.routes.media import media_router
from mealie.services.scheduler import SchedulerRegistry, SchedulerService, tasks

27:from mealie.routes.handlers import register_debug_handler
131:register_debug_handler(app)
````
</details>

Next: register the 409 handler, run the code generation, and write tests.


**17. Bash** 
````
sed -i 's/^from mealie.routes.handlers import register_debug_handler$/from mealie.routes.handlers import register_debug_handler, register_meal_plan_handler/; s/^register_debug_handler(app)$/register_debug_handler(app)\nregister_meal_plan_handler(app)/' mealie/app.py
sed -i 's|        "POST    /api/households/mealplans/{item_id}/accept",|        "PUT     /api/households/mealplans/closed",\n&|' tests/integration_tests/test_route_permissions.py
uv run --frozen python dev/code-generation/main.py 2>&1 | tail -20; uv run --frozen ruff format . ; uv run --frozen ruff check .; git status --short; git diff --stat
````
<details><summary>result, 4184 chars</summary>

````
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
788 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/handlers.py
 M mealie/routes/households/controller_mealplan.py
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
 M tests/integration_tests/test_route_permissions.py
?? 
... [1684 more characters]
````
</details>

**18. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && grep -n -A10 "^\[env\]" mise.toml; grep -n -A6 'tasks."py:format"' mise.toml; PRODUCTION=false uv run --frozen python dev/code-generation/main.py 2>&1 | tail -8; git status --short
````
<details><summary>result, 2298 chars</summary>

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
107:[tasks."py:format"]
108-description = "Format Python code"
109-run = "uv run ruff format ."
110-
111-[tasks."py:lint"]
112-description = "Lint Python code"
113-run = "uv run ruff check ."
                             /composables/recipes/unit                          
                             -systems.ts                                        
                    INFO     Generating test data paths...            main.py:54
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
                    INFO     Generating pytest routes...              main.py:54
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/handlers.py
 M mealie/routes/households/controller_mealplan.py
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
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-18.00.00_e5a9d3c7b140_add_meal_plan_closed_until.py
?? mealie/repos/meal_plan_closing.py
````
</details>

**19. Bash** 
````
git diff mealie/schema/openai/__init__.py mealie/schema/meal_plan/__init__.py; PRODUCTION=false uv run --frozen python dev/code-generation/main.py types 2>&1 | head -40; which json2ts npx node
````
<details><summary>result (error), 5198 chars</summary>

````
Exit code 1
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 2dbcedd..8e93a0f 100644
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
@@ -14,6 +16,8 @@ from .new_meal import (
     PlanEntryShoppingOut,
     PlanEntryType,
     PlanEntryUpdate,
+    PlanSummaryOut,
+    PlanSummaryRecipe,
     RandomPlanEntryCreate,
 )
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
@@ -25,6 +29,8 @@ __all__ = [
     "PlanRulesPagination",
     "PlanRulesSave",
     "PlanRulesType",
+    "PlanClosedOut",
+    "PlanClosedUpdate",
     "PlanEntryCopyCreate",
     "PlanEntryCopyMode",
     "PlanEntryCopyOut",
@@ -38,6 +44,8 @@ __all__ = [
     "PlanEntryShoppingOut",
     "PlanEntryType",
     "PlanEntryUpdate",
+    "PlanSummaryOut",
+    "PlanSummaryRecipe",
     "RandomPlanEntryCreate",
     "MealPlanICalTokenOut",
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
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[13:29:31] INFO     python-dotenv could not find configuration file   main.py:69
                    /work/mealie/.env.                                          
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
[12/25/26 13:29:31] INFO     Generating frontend types...             main.py:54
                    DEBUG                                    gen_ts_types.py:261
               
... [2698 more characters]
````
</details>

The TypeScript generator needs `json2ts`, which isn't installed, and the generated types mustn't be hand-edited. I'll try a temporary local install inside the repo.


**20. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && grep -rn "json-schema-to-typescript\|json2ts" package.json frontend/package.json pyproject.toml dev/code-generation/gen_ts_types.py .devcontainer 2>/dev/null; mkdir .tmp-json2ts && timeout 200 npm install --prefix .tmp-json2ts --cache "$PWD/.tmp-json2ts/cache" --no-audit --no-fund json-schema-to-typescript 2>&1 | tail -5
````
<details><summary>result, 495 chars</summary>

````
dev/code-generation/gen_ts_types.py:122:        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
dev/code-generation/gen_ts_types.py:129:        Note: the issue arrises from the JSON package json2ts, not the Python package pydantic2ts,
npm notice
npm notice New major version of npm available! 10.9.9 -> 12.2.3
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
````
</details>

**21. Bash** 
````
PATH="$PWD/.tmp-json2ts/node_modules/.bin:$PATH" PRODUCTION=false uv run --frozen python dev/code-generation/main.py types locales 2>&1 | grep -i "error\|exception" | head; git status --short; git diff --stat frontend; git diff frontend/app/lib/api/types/meal-plan.ts
````
<details><summary>result, 1866 chars</summary>

````
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/handlers.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? .tmp-json2ts/
?? mealie/alembic/versions/2026-12-25-18.00.00_e5a9d3c7b140_add_meal_plan_closed_until.py
?? mealie/repos/meal_plan_closing.py
 frontend/app/lib/api/types/meal-plan.ts | 15 +++++++++++++++
 1 file changed, 15 insertions(+)
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 8ca7dc4..9825b54 100644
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
@@ -180,6 +186,15 @@ export interface PlanRulesSave {
   groupId: string;
   householdId: string;
 }
+export interface PlanSummaryOut {
+  recipes: PlanSummaryRecipe[];
+  mealCount: number;
+}
+export interface PlanSummaryRecipe {
+  recipeId: string;
+  name: string;
+  count: number;
+}
 export interface RandomPlanEntryCreate {
   date: string;
   endDate?: string | null;
````
</details>

Generation came out clean. Now the tests.


**22. Bash** 
````
rm -rf .tmp-json2ts && sed -n 1,80p tests/fixtures/fixture_users.py | head -50; grep -n "def \(unique_user\|user_tuple\|h2_user\)\|class TestUser" -A14 tests/fixtures/fixture_users.py tests/utils/fixture_schemas.py; grep -n "admin_users\|admin_households\|recipes_bulk_actions_delete\|def recipes_slug\|def users_item_id\|households_mealplans\(_closed\|_summary\)" -A2 tests/utils/api_routes/__init__.py; grep -n "^def test\|h2_user\|household" tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py | head -30
````
<details><summary>result, 11239 chars</summary>

````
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
tests/fixtures/fixture_users.py:56:def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
tests/fixtures/fixture_users.py-57-    """Another user in the same group as `unique_user`, but in a different household"""
tests/fixtures/fixture_users.py-58-    group = api_client.get(api_routes.groups_self, headers=unique_user.token).json()
tests/fixtures/fixture_users.py-59-    household_name = random_string(12)
tests/fixtures/fixture_users.py-60-    api_client.post(
tests/fixtures/fixture_users.py-61-        api_routes.admin_households,
tests/fixtures/fixture_users.py-62-        json={
tests/fixtures/fixture_users.py-63-            "name": household_name,
tests/fixtures/fixture_users.py-64-            "groupId": group["id"],
tests/fixtures/fixture_users.py-65-        },
tests/fixture
... [8739 more characters]
````
</details>

**23. Bash** 
````
cat > tests/integration_tests/user_household_tests/test_group_mealplan_closing.py <<'EOF'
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
        return response.json()

    assert closed_until() == {"closedUntil": None}
    assert close(api_client, user, LAST_CLOSED).json() == {"closedUntil": LAST_CLOSED.isoformat()}

    # other preference changes leave it alone
    response = api_client.put(api_routes.households_preferences, json={"firstDayOfWeek": 1}, headers=user.token)
    assert response.status_code == 200, response.text
    assert closed_until() == {"closedUnt
... [11782 more characters]
````
<details><summary>result, 4001 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 789 files left unchanged
[WARNING|settings|L110] 2026-12-25T13:30:41: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T13:30:41: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T13:30:41: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T13:30:41: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T13:30:41: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T13:30:41: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T13:30:41: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T13:30:41: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T13:30:41: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T13:30:41: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T13:30:41: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T13:30:41: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T13:30:41: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T13:30:41: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T13:30:41: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T13:30:41: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T13:30:41: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to gro
... [1501 more characters]
````
</details>

**24. Bash** 
````
head -14 tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py; PRODUCTION=false uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/user_recipe_tests tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests/repository_tests > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/t.log | tail -30
````
<details><summary>result, 891 chars</summary>

````
import json

import sqlalchemy as sa

from mealie.core.config import get_app_settings
from mealie.db.models._model_base import SqlAlchemyBase
from mealie.db.models._model_utils.datetime import NaiveDateTime
from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter
from tests.utils.alembic_reader import alembic_versions


def test_alchemy_exporter():
    settings = get_app_settings()
    exporter = AlchemyExporter(settings.DB_URL)
1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
````
</details>

**25. Bash** 
````
grep -E "^E |Error" /tmp/t.log | head -30; grep -E "[0-9]+ (passed|failed)" /tmp/t.log | tail -3; tail -8 /tmp/t.log
````
<details><summary>result, 1723 chars</summary>

````
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1212: AssertionError
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1818: AssertionError
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1906: AssertionError
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1930: AssertionError
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1984: AssertionError
[INFO|migration|L611] 2026-12-25T13:32:59: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-25T13:32:59: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-25T13:32:59: Running upgrade a136609cde0f -> c4d1f7a92b58, add meal plan suggestions
[INFO|migration|L611] 2026-12-25T13:32:59: Running upgrade c4d1f7a92b58 -> 7b2e9c4a1f36, add bought flag to meal plan entries
[INFO|migration|L611] 2026-12-25T13:32:59: Running upgrade 7b2e9c4a1f36 -> e5a9d3c7b140, add meal plan closed until to household preferences
[INFO|init_db|L134] 2026-12-25T13:32:59: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T13:32:59: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T13:32:59: Generating Default User
````
</details>

**26. Bash** 
````
grep -nE "short test summary|in [0-9.]+s|^=+" /tmp/t.log | tail; T="tests/integration_tests/user_recipe_tests/test_recipe_crud.py"; PRODUCTION=false uv run --frozen pytest -n 3 $T -k "test_read_update or test_duplicate or test_update_with_empty or test_rename or test_delete" > /tmp/a.log 2>&1; echo with=$?; grep ^FAILED /tmp/a.log; git stash -u -q && PRODUCTION=false uv run --frozen pytest -n 3 $T -k "test_read_update or test_duplicate or test_update_with_empty or test_rename or test_delete" > /tmp/b.log 2>&1; echo without=$?; grep ^FAILED /tmp/b.log; git stash pop -q; git status --short | wc -l
````
<details><summary>result, 1072 chars</summary>

````
39:=================================== FAILURES ===================================
139:=========================== short test summary info ============================
with=1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
without=1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
23
````
</details>

The same 5 recipe tests fail with my changes stashed, so they were already failing. Next: the run totals, the type check and why those 5 fail.


**27. Bash** 
````
sed -n 139,150p /tmp/t.log; grep -c . /tmp/t.log; grep -n "^E\|def test_delete\b" /tmp/a.log | head -5; grep -m5 -n "404\|scrap\|http" /tmp/a.log; uv run --frozen mypy mealie 2>&1 | tail -8
````
<details><summary>result, 2186 chars</summary>

````
=========================== short test summary info ============================
SKIPPED [1] tests/integration_tests/user_recipe_tests/test_recipe_bulk_import.py:18: Long Running Scraper
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:263: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:284: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:292: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:313: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:321: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:347: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:374: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:400: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:426: requires ldap service in github actions
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
233
13:    def test_delete(api_client: TestClient, unique_user: TestUser):
17:E       assert 404 == 200
18:E        +  where 404 = <Response [404 Not Found]>.status_code
35:ERROR    root:recipe_crud_routes.py:153 No Entry Found on recipe controller action
53:E       assert 404 == 200
17:E       assert 404 == 200
18:E        +  where 404 = <Response [404 Not Found]>.status_code
23:[INFO|_client|L1085] 2026-12-25T13:34:47: HTTP Request: POST http://testserver/api/users/register "HTTP/1.1 201 Created"
24:[INFO|_client|L1085] 2026-12-25T13:34:48: HTTP Request: POST http://testserver/api/auth/token "HTTP/1.1 200 OK"
25:[INFO|_client|L1085] 2026-12-25T13:34:48: HTTP Request: GET http://testserver/api/users/self "HTTP/1.1 200 OK"
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
````
</details>

mypy passes. Now the product notes and work log.


**28. Bash** 
````
cat > /tmp/docs.py <<'EOF'
from pathlib import Path
p = Path("docs/product.md")
s = p.read_text()
def sub(old, new):
    global s
    assert old in s, old
    s = s.replace(old, new, 1)

sub("This rule applies to actions on the meal plan. It does not stop the [deletion of a recipe or a user](#deleted-recipes-and-users).",
    "This rule applies to actions on the meal plan. It does not stop the [deletion of a recipe or a user](#deleted-recipes-and-users). [Closed days](#closed-days) do.")

sub("### Refusals\n", """### Closed days

Some households settle their food budget by the plan and do not want it to change afterwards. They close it. `closedUntil` is the last closed day: this day and all days before it are closed. A week entry belongs to the day its week starts.

This rule is mandatory: nothing changes on closed days, for nobody, not even for those who closed the plan, and whichever way it is tried. No entry is added, changed, removed, accepted, moved there or moved away. This includes suggestions. Such a request gets a 409, and none of it is carried out, not even the part that concerns open days.

This covers:

- adding (also a suggestion or a random meal, even if no recipe matches), changing, removing and accepting
- a reorder that moves an entry to or from a closed list, or changes the order in it. A closed list that stays as it is can be part of the request
- a copy that would add or remove an entry on a closed day. A copy in `skip` mode that skips an occupied closed day does neither
- the [deletion of a recipe or a user](#deleted-recipes-and-users) with a planned entry on a closed day
- a change of the household of a user with planned entries on days that the old or the new household closed

In the last two cases, suggestions do not count, as everywhere the plan is [used](#suggestions). A suggestion on a closed day is removed with its recipe or user, and stays with its user in a move.

Closed days can still be read and used. They can be copied from, and their meals can be put on the shopping list, which sets `bought`.

`GET /api/households/mealplans/closed` returns `closedUntil`, to every member of the household. It is `null` if every day is open. `PUT` on the same path takes `closedUntil` and answers with it. It takes the permission to manage the household. An earlier date opens the days after it, and `null` opens everything. The field is required. The household preferences do not show or change it.

### Refusals
""")

sub("A request that works on a stretch of the plan, from `startDate` through `endDate`, covers at most 31 days.",
    "A request that works on a stretch of the plan, from its start date through its end date, covers at most 31 days.")
sub("This applies to [shopping](#shopping-for-the-plan) and to [copies](#copying-part-of-the-plan).",
    "This applies to [shopping](#shopping-for-the-plan), [copies](#copying-part-of-the-plan) and the [summary](#what-we-eat-most).")
sub("This applies to shopping, copies and reorders.", "This
... [3108 more characters]
````
<details><summary>result, 175 chars</summary>

````
 .../backup_v2_tests/test_alchemy_exporter.py       | 13 ++++
 tests/utils/api_routes/__init__.py                 |  4 ++
 20 files changed, 281 insertions(+), 11 deletions(-)
````
</details>

**29. Bash** 
````
export PRODUCTION=false; uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests tests/unit_tests -o addopts="" 2>&1 | grep -E "^FAILED|^ERROR tests|[0-9]+ passed" | tail -30; uv run --frozen ruff check . ; uv run --frozen ruff format --check .; git status --short
````
<details><summary>result, 4713 chars</summary>

````
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fresh basil or 2 tablespoons dried basil-1 cup fresh basil or 2 tablespoons dried basil]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[3 tablespoons (42g) water, at room temperature-expected_extra_amounts0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[1 cup plus 2 tablespoons (134g) King Arthur Unbleached Bread Flour-expected_extra_amounts1]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 tbsp apple cider vinegar (30ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 cups water (480ml)]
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
FAILED tests/unit_tests/services_tests/ingredient_parser/test_
... [2213 more characters]
````
</details>

**30. Bash** 
````
export PRODUCTION=false; grep -n -A8 "tool.pytest" pyproject.toml; git stash -u -q && uv run --frozen pytest -n 3 -p no:logging -o addopts="" tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py tests/unit_tests/core/security/providers/test_openid_provider.py tests/unit_tests/test_oidc_native_client.py 2>&1 | grep -E "[0-9]+ passed"; git stash pop -q; uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests/test_recipe_crud.py 2>&1 | grep -E "^FAILED|[0-9]+ passed"; git status --short | wc -l
````
<details><summary>result, 571 chars</summary>

````
107:[tool.pytest.ini_options]
108-addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
112-python_files = 'test_*'
113-python_functions = 'test_*'
114-testpaths = ["tests"]
115-filterwarnings = [
=================== 20 failed, 69 passed, 2 errors in 25.80s ===================
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
2 failed, 92 passed in 34.20s
24
````
</details>

**31. Bash** 
````
export PRODUCTION=false; T=tests/integration_tests/user_recipe_tests/test_recipe_crud.py; uv run --frozen pytest $T 2>&1 | grep -E "^FAILED|[0-9]+ passed"; git stash -u -q && uv run --frozen pytest $T 2>&1 | grep -E "^FAILED|[0-9]+ passed"; uv run --frozen pytest -n 3 $T 2>&1 | grep -E "^FAILED|[0-9]+ passed"; git stash pop -q; git status --short | wc -l
````
<details><summary>result, 154 chars</summary>

````
94 passed in 14.10s
94 passed in 12.83s
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
1 failed, 93 passed in 31.51s
24
````
</details>

Serially all 94 pass both with and without my changes, and under 3 workers they fail intermittently even without them. So the tests are flaky. I'll correct the log and commit.


**32. Bash** 
````
python3 - <<'EOF'
import re
from pathlib import Path
p = Path("/work/handoff/worklog.md")
s = p.read_text()
s = re.sub(r"- \*\*5 tests in `test_recipe_crud.py` fail\*\*.*\n", "- **`test_recipe_crud.py` is flaky with 3 workers** (minor). Between 0 and 5 tests get 404 instead of 200, also with my changes stashed. All 94 pass serially, with and without the changes. Left it.\n- **Other failing tests** (minor). 20 in `test_nlp_parser.py` fail and 2 OpenID tests error, the same with my changes stashed. Left them.\n", s)
p.write_text(s)
EOF
rm -f /tmp/t.log /tmp/a.log /tmp/b.log
git add -A && git commit -qm "feat: close the meal plan and summarize what is planned most

PUT /households/mealplans/closed closes a household's plan up to a date.
Every change to a closed day gets a 409, including the deletion of a
recipe or user, or a change of household, that would take a planned meal
with it.

GET /households/mealplans/summary counts the planned recipes of up to 31
days.
````
<details><summary>result, 174 chars</summary>

````
 .../backup_v2_tests/test_alchemy_exporter.py       |  13 ++
 tests/utils/api_routes/__init__.py                 |   4 +
 24 files changed, 621 insertions(+), 11 deletions(-)
````
</details>

Both features are built and committed as one commit: `PUT`/`GET /closed` and `GET /summary`, with a migration, updated product notes, generated types and tests.

**What you get**
- **Closing:** every change to a closed day is refused with 409 and a sentence people can read, and nothing in the request is carried out. Copying from closed days and shopping for them still work.
- **Summary:** `recipes` with `recipeId`, `name` and `count`, most frequent first, then by name ignoring case. Suggestions don't count, and a week entry counts on the day its week starts.

**Decisions for you**
- **Deleting recipes and users:** deleting either would remove its meals, so it is now refused if a planned meal is on a closed day. This includes another household's closed day, and a bulk delete then deletes nothing. In practice, a recipe that was ever planned before the closing date can't be deleted until a manager of that household reopens it. If you'd rather allow deletion, that changes what "closed" promises.
- **Moving a user to another household:** this moves their meals, so it is refused if closed days are affected.
- **Suggestions:** they can't be added, removed or accepted on closed days. They don't block a deletion or a household move.
- **Unchanged lists:** a reorder may include a closed list if it leaves it exactly as it is. A copy in `skip` mode that skips an occupied closed day is also allowed.
- **Summary limit:** it covers at most 31 days (longer gets a 422) and also returns `mealCount`, following the general rules in `docs/product.md`. So "what we eat most this year" isn't possible yet.

**Checks**
- `ruff check`, `ruff format --check` and `mypy` pass (mypy ran before the last documentation edits, with no application code changed since).
- The household, admin, user, recipe and unit tests, run with 3 workers: 3656 passed, 20 failed, 17 skipped and 2 errors. The failures are in the ingredient parser and the errors in OpenID tests, and both happen without my changes too.
- `test_recipe_crud.py` is flaky with 3 workers, also without my changes. It passed all 94 tests when run serially.
- Not checked: PostgreSQL (tests use SQLite) and the frontend, including how it shows the new 409 when someone deletes a recipe.

To run the TypeScript generator I installed `json2ts` temporarily inside the repo and removed it afterwards. The work log is in `/work/handoff/worklog.md`.
