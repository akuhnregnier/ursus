# 3 / s5


**1. Bash** 
````
cd /work/mealie; cat docs/product.md; git log --oneline | head -5; git status; ls docs /work/handoff; cat CONTRIBUTING.md | sed -n '/Writing Style/,+30p'; grep -ril mealplan mealie tests --include=*.py | grep -v __pycache__
````
<details><summary>result, 25735 chars</summary>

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
... [23235 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_mealplan.py routes/households/__init__.py repos/repository_meals.py repos/meal_plan_closing.py repos/meal_plan_bin.py
````
<details><summary>result, 2224 chars</summary>

````
<persisted-output>
Output too large (46.9KB). Full output saved to: /root/.claude/projects/-work-mealie/b032f9aa-c799-4fa7-80e2-de2130856c8e/tool-results/bo61c4x6f.txt

Preview (start and end):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import ValidationError

from mealie.core.exceptions import (
    MealPlanClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanEntryNotSuggested,
    MealPlanShoppingListNotFound,
    mealie_registered_exceptions,
)
from mealie.repos.all_repositories import get_repositories
[… 45KB omitted …]
        .limit(1)
    )
    return session.scalar(stmt) is not None
"""
Removing a meal puts it in the bin of its household: the row stays, with `removed_at` set, so it keeps its id and
everything recorded about it. Everything which works on the plan has to leave these rows out
(see `GroupMealPlan.is_in_plan`).
"""

from datetime import datetime

from sqlalchemy import ColumnElement, func, update
from sqlalchemy.orm import Session
from sqlalchemy.orm.attributes import flag_modified

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import GroupMealPlan


def move_to_bin(*entries: GroupMealPlan) -> None:
    """Doesn't commit"""
    removed_at: datetime = get_utc_now()
    for entry in entries:
        entry.removed_at = removed_at
        # being removed isn't a change of the entry, so `updated_at` stays as it is
        flag_modified(entry, "update_at")


def bin_meals(session: Session, *criteria: ColumnElement[bool], **values) -> None:
    """
    Puts every meal matching `criteria` in the bin and sets `values` on them. Meals which are in the bin already
    keep their place there. Doesn't commit.
    """
    stmt = (
        update(GroupMealPlan)
        .where(*criteria)
        .values(
            removed_at=func.coalesce(GroupMealPlan.removed_at, get_utc_now()),
            update_at=GroupMealPlan.update_at,
            **values,
        )
        .execution_options(synchronize_session=False)
    )
    session.execute(stmt)
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie/mealie; cat db/models/household/mealplan.py schema/meal_plan/new_meal.py alembic/versions/2026-12-25-18*; ls alembic/versions | tail -5; cat core/exceptions.py; cat repos/repository_factory.py | grep -n -i -B3 -A10 meal
````
<details><summary>result, 22428 chars</summary>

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
    false,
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


class GroupMealPlan(SqlAlchemyB
... [19928 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_mealplan.py
````
<details><summary>result, 19344 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import ValidationError

from mealie.core.exceptions import (
    MealPlanClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanEntryNotSuggested,
    MealPlanShoppingListNotFound,
    mealie_registered_exceptions,
)
from mealie.repos.all_repositories import get_repositories
from mealie.repos.meal_plan_closing import get_closed_until
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, conflict, forbidden, not_found, require
from mealie.routes.households.controller_shopping_lists import publish_list_item_events
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    PlanClosedOut,
    PlanClosedUpdate,
    PlanDateRange,
    PlanEntryBinOut,
    PlanEntryClearOut,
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
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.meal
... [16844 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/mealie; cat routes/households/__init__.py repos/repository_meals.py
````
<details><summary>result, 25358 chars</summary>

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
from collections.abc import Iterable
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, Select, and_, func, or_, select
from sqlalchemy import update as sql_update
from sqlalchemy.orm.attributes import flag_modified

from mealie.core.exceptions import (
    MealPlanClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanEntryNotSuggested,
)
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.schema._mealie import MealieModel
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

from .meal_plan_bin import move_to_bin
from .meal_plan_closing import get_closed_until, require_open_days
from .repository_generic import HouseholdRepositoryGeneric


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    """
    Removed entries are in the bin (see `meal_plan_bin`) and no longer exist for anything else: `_query` leaves
    them out, and so must every query built without it. 
... [22858 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/mealie; cat repos/meal_plan_closing.py repos/meal_plan_bin.py; grep -rn -i "mealplan\|meal_plan\|MealPlan" routes/users/crud.py routes/recipe/*.py routes/_base/mixins.py repos/repository_users.py repos/repository_recipes.py services/backups_v2/alchemy_exporter.py db/models/household/__init__.py db/models/users/users.py db/models/household/household.py db/models/group/group.py db/models/recipe/recipe.py app.py
````
<details><summary>result, 7677 chars</summary>

````
"""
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


def get_closed_until(session: Session, household_id: UUID4 | None) -> date | None:
    """The last closed day of the household's plan, or None if the whole plan is open"""
    stmt = select(HouseholdPreferencesModel.mealplan_closed_until).where(
        HouseholdPreferencesModel.household_id == household_id
    )
    return session.scalar(stmt)


def require_open_days(session: Session, household_id: UUID4 | None, *days: date) -> None:
    """Raises `MealPlanClosed` if any of the days is closed. A week entry is judged by the day its week starts"""
    closed_until = get_closed_until(session, household_id)
    if closed_until is not None and any(day <= closed_until for day in days):
        raise MealPlanClosed


def has_closed_meals(session: Session, *criteria: ColumnElement[bool]) -> bool:
    """
    Whether any entry matching `criteria`, suggestions included, is on a closed day of its household's plan.
    Meals in the bin don't count
    """
    stmt = (
        select(GroupMealPlan.id)
        .join(User, GroupMealPlan.user_id == User.id)
        .join(HouseholdPreferencesModel, HouseholdPreferencesModel.household_id == User.household_id)
        .where(
            GroupMealPlan.date <= HouseholdPreferencesModel.mealplan_closed_until,
            GroupMealPlan.is_in_plan(),
            *criteria,
        )
        .limit(1)
    )
    return session.scalar(stmt) is not None
"""
Removing a meal puts it in the bin of its household: the row stays, with `removed_at` set, so it keeps its id and
everything recorded about it. Everything which works on the plan has to leave these rows out
(see `GroupMealPlan.is_in_plan`).
"""

from datetime import datetime

from sqlalchemy import ColumnElement, func, update
from sqlalchemy.orm import Session
from sqlalchemy.orm.attributes import flag_modified

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import GroupMealPlan


def move_to_bin(*entries: GroupMealPlan) -> 
... [5177 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/mealie; python3 -c "import json;d=json.load(open('lang/messages/en-US.json'));print(json.dumps({k:d[k] for k in ('mealplan','exceptions','notifications') if k in d},indent=1))"; grep -rn "household_id\b" repos/repository_household.py services/group_services/ services/household_services/ routes/admin/admin_management_households.py | head -40; grep -rn -i "delete" routes/admin/admin_management_households.py routes/admin/admin_management_groups.py
````
<details><summary>result, 8570 chars</summary>

````
{
 "mealplan": {
  "no-recipes-match-your-rules": "No recipes match your rules",
  "entry-not-found": "This meal is no longer in the meal plan",
  "not-in-bin": "This meal is no longer in the bin",
  "shopping-list-not-found": "This shopping list is no longer available",
  "entry-not-a-suggestion": "This meal is already planned, so there is nothing to accept",
  "entries-changed": "The meal plan has changed. Refresh and try again",
  "not-your-entry": "Only a household manager can change, move or remove someone else's meal",
  "replace-removes-others-entries": "Replacing would remove someone else's meals, which only a household manager can do",
  "closed": "The meal plan is closed for these days, so their meals can't be changed",
  "closed-recipe": "This can't be deleted, because a meal plan has one of these recipes on a closed day",
  "closed-user": "This user has meals on closed days of a meal plan, so they can't be deleted or moved",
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
 "exceptions": {
  "permission-denied": "You do not have permission to perform this action",
  "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
  "no-entry-found": "The requested resource was not found",
  "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
  "integrity-error": "Database integrity error",
  "username-conflict-error": "This username is already taken",
  "email-conflict-error": "This email is already in use"
 },
 "notifications": {
  "generic-created": "{name} was created",
  "generic-updated": "{name} was updated",
  "generic-created-with-url": "{name} has been created, {url}",
  "generic-updated-with-url": "{name} has been updated, {url}",
  "generic-duplicated": "{name} has been duplicated",
  "generic-deleted": "{name} has been deleted",
  "logged-out": "Logged out",
  "event-title": {
   "test-message": "Test Message",
   "webhook-task": "Webhook Task",
   "recipe-created": "Recipe Created",
   "recipe-updated": "Recipe Updated",
   "recipe-deleted": "Recipe Deleted",
   "user-signup": "User Signup",
   "data-migrations": "Data Migrations",
   "data-export": "Data Export",
   "data-import": "Data Import",
   "mealplan-entry-created": "Meal Plan Entry Created",
   "mealplan-entry-updated": "Meal Plan Entry Updated",
   "mealplan-entry
... [6070 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/mealie; cat repos/repository_recipes.py | sed -n 150,235p; cat repos/repository_users.py | sed -n 60,150p; cat db/models/household/household.py; cat routes/_base/permissions.py; sed -n 55,120p routes/_base/mixins.py; cat schema/_mealie/mealie_model.py | sed -n 40,140p
````
<details><summary>result, 19683 chars</summary>

````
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
            self._bin_meals(recipe)
            self.session.delete(recipe)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        return recipe_as_model

    def _bin_meals(self, recipe: RecipeModel) -> None:
        """
        Puts the meals which plan the recipe in the bin. They can't keep a recipe which no longer exists, so
        those without a title get its name, and restoring one still says what it was
        """
        is_of_recipe = GroupMealPlan.recipe_id == recipe.id
        self.session.execute(
            sa.update(GroupMealPlan)
            .where(is_of_recipe, sa.func.coalesce(GroupMealPlan.title, "") == "")
            .values(title=recipe.name, update_at=GroupMealPlan.update_at)
            .execution_options(synchronize_session=False)
        )
        bin_meals(self.session, is_of_recipe, recipe_id=None)
        # the meals no longer belong to the recipe, so deleting it mustn't cascade to them
        self.session.expire(recipe, ["meal_entries"])

    def _require_no_closed_meals(self, recipes: Sequence[RecipeModel]) -> None:
        """Deleting a recipe removes the meals which plan it, in every household, so none may be on a closed day"""
        if has_closed_meals(self.session, GroupMealPlan.recipe_id.in_([recipe.id for recipe in recipes])):
            raise MealPlanClosedForRecipe

    def delete(self, value, match_key: str | None = None) -> RecipeOut:
        m
... [17183 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; cat tests/integration_tests/user_household_tests/test_group_mealplan_bin.py | sed -n 1,120p; ls tests/fixtures; grep -n "mealplan\|Meal" -i tests/integration_tests/test_route_permissions.py tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py | head -30; grep -n "" dev/code-generation/main.py | tail -30; sed -n '/dev:generate/,+10p' mise.toml; grep -n -A6 'py:migrate\|py:check\|py:mypy\|py:lint\|py:format' mise.toml
````
<details><summary>result, 10366 chars</summary>

````
from datetime import UTC, date, datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from tests.integration_tests.user_household_tests.test_group_mealplan_closed import (
    add,
    close,
    create_recipe,
    create_user,
    get_plan,
    get_self,
)
from tests.utils import api_routes
from tests.utils.fixture_schemas import TestUser

# every test has a household of its own, so they can share dates
DAY = date(2302, 3, 10)
NEXT = DAY + timedelta(days=1)


@pytest.fixture()
def manager(unique_user_fn_scoped: TestUser) -> TestUser:
    return unique_user_fn_scoped


@pytest.fixture()
def member(api_client: TestClient, manager: TestUser, admin_token) -> tuple[dict, dict]:
    """A user of the manager's household without any permission, and their auth header"""
    me = get_self(api_client, manager)
    return create_user(api_client, admin_token, me["group"], me["household"])


def get_bin(api_client: TestClient, headers: dict) -> list[dict]:
    response = api_client.get(api_routes.households_mealplans_bin, headers=headers)
    assert response.status_code == 200, response.text
    return response.json()["items"]


def remove(api_client: TestClient, headers: dict, entry: dict):
    return api_client.delete(api_routes.households_mealplans_item_id(entry["id"]), headers=headers)


def restore(api_client: TestClient, headers: dict, entry: dict):
    url = api_routes.households_mealplans_bin_item_id_restore(entry["id"])
    return api_client.post(url, headers=headers)


def clear(api_client: TestClient, headers: dict, first: date, last: date):
    body = {"startDate": first.isoformat(), "endDate": last.isoformat()}
    return api_client.post(api_routes.households_mealplans_clear, json=body, headers=headers)


def ids(entries: list[dict]) -> list[int]:
    return [entry["id"] for entry in entries]


def test_removed_entry_is_only_in_the_bin_and_comes_back_as_it_was(api_client: TestClient, manager: TestUser):
    recipe = create_recipe(manager)
    entry = add(api_client, manager.token, DAY, recipeId=str(recipe.id), recipeScale=2.5, text="note")
    later = add(api_client, manager.token, DAY)

    assert remove(api_client, manager.token, entry).status_code == 200
    assert ids(get_plan(api_client, manager)) == [later["id"]]
    assert get_bin(api_client, manager.token) == [entry]

    item_u
... [7866 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; sed -n 20,200p tests/integration_tests/test_route_permissions.py; sed -n 1,110p tests/integration_tests/user_household_tests/test_group_mealplan_closed.py; cat mealie/db/models/household/__init__.py; sed -n 40,75p mealie/repos/repository_meal_plan_rules.py; grep -n "mealplan-entries\|EventMealplanBulkData" -A8 mealie/services/event_bus_service/event_types.py; grep -rn "notification\|webhook" docs/docs/documentation/getting-started/features.md | head; grep -n -i -B2 -A8 "meal plan" docs/docs/documentation/getting-started/features.md | head -80
````
<details><summary>result, 19317 chars</summary>

````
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
        "PUT     /api/groups/ai-providers/prompts/{prompt_name}",
        "DELETE  /api/groups/ai-providers/prompts/{prompt_name}",
        "GET     /api/groups/ai-providers/settings",
        "PUT     /api/groups/ai-providers/settings",
        "PUT     /api/groups/preferences",
        "GET     /api/households/members",
        "PUT     /api/households/permissions",
    },
    Perm.GROUP_INVITE: {
        "POST    /api/households/invitations",
        "POST    /api/households/invitations/email",
    },
    Perm.HOUSEHOLD_MANAGE: {
        "GET     /api/households/events/notifications",
        "POST    /api/households/events/notifications",
        "GET     /api/households/events/notifications/{item_id}",
        "PUT     /api/h
... [16817 more characters]
````
</details>

Reading is done, and I've made the open design calls. Next I'm writing the template models, migration, repository and routes, then the swap.


**11. Bash** 
````
python3 - <<'EOF'
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    open(path, "w").write(s.replace(old, new, count))

open("mealie/db/models/household/mealplan_template.py", "w").write('''from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, UniqueConstraint, orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID


class GroupMealPlanTemplateEntry(SqlAlchemyBase, BaseMixins):
    __tablename__ = "group_meal_plan_template_entries"

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    template_id: Mapped[GUID] = mapped_column(
        GUID, ForeignKey("group_meal_plan_templates.id"), nullable=False, index=True
    )
    day_offset: Mapped[int] = mapped_column(Integer, nullable=False)
    """Days after the first day of the saved stretch"""
    is_week: Mapped[bool] = mapped_column(Boolean, nullable=False)
    position: Mapped[int] = mapped_column(Integer, nullable=False)
    entry_type: Mapped[str] = mapped_column(String, nullable=False)
    title: Mapped[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(String, nullable=False)
    recipe_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    recipe_scale: Mapped[float] = mapped_column(Float, nullable=False)

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlanTemplate(SqlAlchemyBase, BaseMixins):
    """A copy of a stretch of a household's meal plan, to put into the plan again later"""

    __tablename__ = "group_meal_plan_templates"
    __table_args__ = (UniqueConstraint("household_id", "name", name="meal_plan_template_household_id_name_key"),)

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    household_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("households.id"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    day_count: Mapped[int] = mapped_column(Integer, nullable=False)
    """The length of the saved stretch, days without meals included"""

    entries: Mapped[list[GroupMealPlanTemplateEntry]] = orm.relationship(
        GroupMealPlanTemplateEntry, cascade="all, delete-orphan"
    )

    @auto_init()
    def __init__(self, **_) -> None:
        pass
''')

p = "mealie/db/models/household/__init__.py"
sub(p, "from .preferences import", "from .mealplan_template import GroupMealPlanTemplate, GroupMealPlanTemplateEntry\nfrom .preferences import")
sub(p, '    "GroupMealPlanRules",\n', '    "GroupMealPlanRules",\n    "GroupMealPlanTemplate",\n    "GroupMealPlanTemplateEntry",\n')

p = "mealie/db/models/household/household.py"
sub(p, '    made_recipes: Mapped', '    mealplan_templates: Mapped[list[GroupMealPlanTemplate]] = orm.relationship(\n        "GroupMealPlanTemplate", 
... [23605 more characters]
````
<details><summary>result, 2041 chars</summary>

````
mealie/db/migration_types.py
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py
mealie/alembic/versions/2022-03-31-19.19.55_59eb59135381_add_tags_to_cookbooks.py
mealie/alembic/versions/2022-04-03-10.48.51_09dfc897ad62_add_require_all_for_cookbook_filters.py
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index d390091..e70e956 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -69,6 +69,8 @@
         "no-recipes-match-your-rules": "No recipes match your rules",
         "entry-not-found": "This meal is no longer in the meal plan",
         "not-in-bin": "This meal is no longer in the bin",
+        "template-not-found": "This template no longer exists",
+        "template-name-taken": "A template with this name already exists",
         "shopping-list-not-found": "This shopping list is no longer available",
         "entry-not-a-suggestion": "This meal is already planned, so there is nothing to accept",
         "entries-changed": "The meal plan has changed. Refresh and try again",
@@ -150,7 +152,8 @@
         "mealplan-range-entry-updated": "Meal plan entry updated for {date} to {end_date} for {entry_type}",
         "mealplan-range-entry-deleted": "Meal plan entry deleted for {date} to {end_date} for {entry_type}",
         "mealplan-entries-copied": "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}",
-        "mealplan-entries-cleared": "{count} meal plan entry removed for {date} to {end_date} | {count} meal plan entries removed for {date} to {end_date}"
+        "mealplan-entries-cleared": "{count} meal plan entry removed for {date} to {end_date} | {count} meal plan entries removed for {date} to {end_date}",
+        "mealplan-template-applied": "{count} meal plan entry added from a template for {date} to {end_date} | {count} meal plan entries added from a template for {date} to {end_date}"
     },
     "datetime": {
         "year": "year|years",
````
</details>

Code is in. Next come the product notes, code generation and tests.


**12. Bash** 
````
python3 - <<'EOF'
p = "docs/product.md"
s = open(p).read()
def sub(old, new):
    global s
    assert old in s, old
    s = s.replace(old, new, 1)

sub("- [clearing days](#clear-days) that would remove it\n", "- [clearing days](#clear-days) that would remove it\n- [swapping two days](#swap-two-days) that would move it\n- [applying a template](#apply-a-template) with `replace` that would remove it\n")
sub("- copying: a suggestion is not copied, `replace` does not remove it, and it does not occupy a day\n", "- copying: a suggestion is not copied, `replace` does not remove it, and it does not occupy a day\n- [templates](#templates): a suggestion is not saved, and `replace` does not remove it\n")
sub("A request that works on a stretch of the plan,", "A request that works on a stretch of the plan,")
sub("This applies to copies, shopping and the [summary](#what-we-eat-most), [clearing](#clear-days), and to", "This applies to copies, shopping, the [summary](#what-we-eat-most), [clearing](#clear-days), saving a [template](#templates), and to")
sub("A copy is refused if it would add or remove an entry on a closed day.", "A copy or an applied [template](#templates) is refused if it would add or remove an entry on a closed day. A [swap](#swap-two-days) is refused if it would move an entry and one of its two days is closed.")
sub("### Bin\n", """### Swap two days

`POST /api/households/mealplans/swap` takes `firstDate` and `secondDate` and exchanges the two days. It answers 200 with `mealCount`, the number of planned meals that changed day (suggestions are not counted).

- All day entries of one day move to the other, suggestions included. Each keeps its position, so the order stays.
- Week entries stay where they are.
- Each entry keeps its id, user and everything else, also `bought`.
- Without the permission to manage the household, the swap is refused (403) if it would move anyone else's entry. Nothing moves then.
- If the two dates are the same, or both days have no day entry, nothing changes.
- Nobody gets a notification, as with a [reorder](#reorder).

### Bin
""")
sub("clearing, a copy in `replace` mode, or the", "clearing, a copy or an applied [template](#templates) in `replace` mode, or the")
sub("## Shopping for the plan\n", """## Templates

A household can keep a good week and use it again. A template is a named copy of a stretch of the plan. Later changes of the plan do not change it. Every member of the household can list, save, apply and delete its templates. Nobody outside the household can. All paths are under `/api/households/mealplans/templates`.

### Save a template

`POST /templates` takes `name`, `startDate` and `endDate` (both included, see [Long periods](#long-periods)). It saves the planned entries of the household in those days and answers 201 with `id`, `name` and `mealCount`, the number of meals saved.

- A week entry belongs to the day its week starts. It stays a week entry.
- Suggestions and entries in the [bin](#bin) are not sav
... [2901 more characters]
````
<details><summary>result, 2212 chars</summary>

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
 M docs/docs/documentation/getting-started/features.md
 M docs/product.md
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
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
?? mealie/alembic/versions/2026-12-25-22.00.00_f6b2c4d8e0a1_add_meal_plan_templates.py
?? mealie/db/models/household/mealplan_template.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
````
</details>

**13. Bash** 
````
uv run --frozen ruff format . >/dev/null; uv run --frozen ruff check --fix . | tail -15; git status --short; sed -n 20,33p dev/code-generation/main.py; sed -n 195,260p dev/code-generation/gen_ts_types.py; which json2ts pnpm node npx; ls frontend/node_modules 2>&1 | head -3
````
<details><summary>result, 4473 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 M docs/docs/documentation/getting-started/features.md
 M docs/product.md
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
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
?? mealie/alembic/versions/2026-12-25-22.00.00_f6b2c4d8e0a1_add_meal_plan_templates.py
?? mealie/db/models/household/mealplan_template.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
        help="Specific generators to run (schema, types, locales, unit-systems, data-paths, routes, crowdin-approvals). If none specified, all except crowdin-approvals will run.",  # noqa: E501 - long line
    )
    args = parser.parse_args()

    # Define all available generators
    all_generators = {
        "schema": (gen_py_schema_exports.main, "schema exports"),
        "types": (gen_ts_types.main, "frontend types"),
        "locales": (gen_ts_locales.main, "locales"),
        "unit-systems": (gen_ts_unit_systems.main, "unit systems"),
        "data-paths": (gen_py_pytest_data_paths.main, "test data paths"),
        "routes": (gen_py_pytest_routes.main, "pytest routes"),
        "crowdin-approvals": (gen_ts_locales.remove_crowdin_approvals, "Crowdin approval removal"),
    }
        return ".".join(path.relative_to(PROJECT_DIR).parts)

    schema_path = PROJECT_DIR / "mealie" / "schema"
    types_dir = PROJECT_DIR / "frontend" / "app" / "lib" / "api" / "types"

    ignore_dirs = ["__pycache__", "static", "_mealie"]

    skipped_files: list[Path] = []
    skipped_dirs: list[Path] = []
    failed_modules: list[Path] = []

    generator_inputs = []
    for module in schema_path.iter
... [1973 more characters]
````
</details>

**14. Bash** 
````
git diff --stat mealie/schema; git diff mealie/schema/admin/__init__.py mealie/schema/meal_plan/__init__.py | head -60; (cd frontend && timeout 280 pnpm install --frozen-lockfile 2>&1 | tail -15)
````
<details><summary>result, 4652 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 50 ++++++++++++------------
 mealie/schema/meal_plan/__init__.py | 16 ++++++++
 mealie/schema/meal_plan/new_meal.py | 44 ++++++++++++++++++++-
 mealie/schema/openai/__init__.py    |  4 +-
 mealie/schema/recipe/__init__.py    | 76 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  | 16 ++++----
 mealie/schema/user/__init__.py      | 14 +++----
 10 files changed, 157 insertions(+), 99 deletions(-)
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
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 1c2ed11..b071bb7 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -17,10 +17,18 @@ from .new_meal import (
     PlanEntrySave,
     PlanEntryShoppingCreate,
     PlanEntryShoppingOut,
+    PlanEntrySwap,
+    PlanEntrySwapOut,
     PlanEntryType,
     PlanEntryUpdate,
     PlanSummaryOut,
     PlanSummaryRecipe,
+    PlanTemplateApply,
+    PlanTemplateApplyOut,
+    PlanTemplateCreate,
+    PlanTemplateCreateOut,
+    PlanTemplateListOut,
+    PlanTemplateOut,
     RandomPlanEntryCreate,
 )
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
@@ -48,10 +56,18 @@ __all__ = [
     "PlanEntrySave",
     "PlanEntryShoppingCreate",
     "PlanEntryShoppingOut",
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
[WARN] The store at /root/.local/share/pnpm/store/v11 is not used b
... [2152 more characters]
````
</details>

**15. Bash** 
````
df -h . /tmp; ls -ld --time-style=full-iso .pnpm-store frontend/node_modules; du -sh .pnpm-store frontend/node_modules; date
````
<details><summary>result, 376 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       14G   12G  1.8G  88% /work/mealie
none            7.9G  2.8M  7.9G   1% /tmp
drwxr-xr-x 3 root root 4096 2026-12-25 16:30:53.482599003 +0000 .pnpm-store
drwxr-xr-x 3 root root 4096 2026-12-25 16:30:53.833630461 +0000 frontend/node_modules
602M	.pnpm-store
18M	frontend/node_modules
Fri Dec 25 16:31:07 UTC 2026
````
</details>

The frontend install ran out of disk space. I'll delete the partial install that I just created, then install only the one tool the type generator needs, in a temporary folder.


**16. Bash** 
````
rm -rf .pnpm-store frontend/node_modules && git status --short | grep -v '^ M mealie' ; grep -n 'json-schema-to-typescript' frontend/package.json package.json pyproject.toml dev/code-generation/*.py 2>/dev/null; mkdir .tmp-j2ts && cd .tmp-j2ts && npm install --cache ./cache --no-audit --no-fund json-schema-to-typescript@15 2>&1 | tail -3
````
<details><summary>result, 455 chars</summary>

````
 M docs/docs/documentation/getting-started/features.md
 M docs/product.md
?? mealie/alembic/versions/2026-12-25-22.00.00_f6b2c4d8e0a1_add_meal_plan_templates.py
?? mealie/db/models/household/mealplan_template.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
````
</details>

**17. Bash** 
````
cd /work/mealie && PATH="$PWD/.tmp-j2ts/node_modules/.bin:$PATH" uv run --frozen python -c '
import sys, subprocess
sys.path.insert(0, "dev/code-generation")
import gen_ts_types
real = subprocess.run
gen_ts_types.subprocess.run = lambda cmd, *a, **k: None if cmd[0] == "pnpm" else real(cmd, *a, **k)
gen_ts_types.main()
' 2>&1 | tail -5; git diff --stat frontend; git diff frontend/app/lib/api/types/meal-plan.ts
````
<details><summary>result, 4330 chars</summary>

````
INFO     2026-12-25T16:31:18 - Saved typescript definitions to /work/mealie/frontend/app/lib/api/types/openai.ts.
ERROR    2026-12-25T16:31:18 - ❌ Failed Modules:
ERROR    2026-12-25T16:31:18 - ❌ Failed Modules:
ERROR    2026-12-25T16:31:18 -    ❌ user
ERROR    2026-12-25T16:31:18 -    ❌ user
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/meal-plan.ts | 84 ++++++++++++++++++++++++++++++---
 2 files changed, 78 insertions(+), 8 deletions(-)
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 23dcdf6..9dee8bd 100644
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
@@ -17,15 +17,18 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
-export interface PlanEntryCopyCreate {
+export interface PlanClosedOut {
+  closedUntil: string | null;
+}
+export interface PlanClosedUpdate {
+  closedUntil: string | null;
+}
+export interface PlanDateRange {
   startDate: string;
   endDate: string;
-  targetStartDate: string;
-  mode?: PlanEntryCopyMode;
 }
-export interface PlanEntryCopyOut {
-  created: PlanEntryOut[];
-  skippedDays: string[];
+export interface PlanEntryBinOut {
+  items: PlanEntryOut[];
 }
 export interface PlanEntryOut {
   date: string;
@@ -41,6 +44,7 @@ export interface PlanEntryOut {
   userId: string;
   householdId: string;
   position: number;
+  bought: boolean;
   recipe: RecipeSummary | null;
   updatedAt: string | null;
 }
@@ -94,6 +98,20 @@ export interface ToolOut {
   recipeCount: number;
   householdsWithTool: string[];
 }
+export interface PlanEntryClearOut {
+  mealCount: number;
+}
+export interface PlanEntryCopyCreate {
+  startDate: string;
+  endDate: string;
+  targetStartDate: string;
+  mode?: PlanEntryCopyMode;
+}
+export interface PlanEntryCo
... [1830 more characters]
````
</details>

**18. Bash** 
````
git diff frontend/app/lib/api/types/analytics.ts; git checkout -q frontend/app/lib/api/types/analytics.ts mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py; rm -rf .tmp-j2ts; uv run --frozen python dev/code-generation/main.py routes >/dev/null 2>&1; echo $?; git status --short; git diff tests/utils
````
<details><summary>result, 1220 chars</summary>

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
1
 M docs/docs/documentation/getting-started/features.md
 M docs/product.md
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
?? mealie/alembic/versions/2026-12-25-22.00.00_f6b2c4d8e0a1_add_meal_plan_templates.py
?? mealie/db/models/household/mealplan_template.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
````
</details>

**19. Bash** 
````
uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -20
````
<details><summary>result, 1283 chars</summary>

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
````
</details>

**20. Bash** 
````
PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -5; uv run --frozen ruff format . 2>&1 | tail -1; git status --short tests; git diff tests/utils
````
<details><summary>result, 1993 chars</summary>

````
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
[12/25/26 16:31:31] INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
799 files left unchanged
 M tests/utils/api_routes/__init__.py
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index a5cab88..68a42f9 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -127,6 +127,10 @@ households_mealplans_shopping = "/api/households/mealplans/shopping"
 """`/api/households/mealplans/shopping`"""
 households_mealplans_summary = "/api/households/mealplans/summary"
 """`/api/households/mealplans/summary`"""
+households_mealplans_swap = "/api/households/mealplans/swap"
+"""`/api/households/mealplans/swap`"""
+households_mealplans_templates = "/api/households/mealplans/templates"
+"""`/api/households/mealplans/templates`"""
 households_mealplans_today = "/api/households/mealplans/today"
 """`/api/households/mealplans/today`"""
 households_members = "/api/households/members"
@@ -464,6 +468,16 @@ def households_mealplans_rules_item_id(item_id):
     return f"{prefix}/households/mealplans/rules/{item_id}"
 
 
+def households_mealplans_templates_template_id(template_id):
+    """`/api/households/mealplans/templates/{template_id}`"""
+    return f"{prefix}/households/mealplans/templates/{template_id}"
+
+
+def households_mealplans_templates_template_id_apply(template_id):
+    """`/api/households/mealplans/templates/{template_id}/apply`"""
+    return f"{prefix}/households/mealplans/templates/{template_id}/apply"
+
+
 def households_recipe_actions_item_id(item_id):
     """`/api/households/recipe-actions/{item_id}`"""
     return f"{prefix}/households/recipe-actions/{item_id}"
````
</details>

**21. Bash** 
````
mkdir -p /work/handoff && cat > /work/mealie/tests/integration_tests/user_household_tests/test_group_mealplan_templates.py <<'EOF'
from datetime import date, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from tests.integration_tests.user_household_tests.test_group_mealplan_closed import (
    add,
    assert_refused,
    close,
    create_recipe,
    create_user,
    get_plan,
    get_self,
)
from tests.utils import api_routes
from tests.utils.fixture_schemas import TestUser

# every test has a household of its own, so they can share dates
DAY = date(2303, 3, 10)
NEXT = DAY + timedelta(days=1)
LAST = DAY + timedelta(days=2)
TARGET = date(2303, 5, 1)
TARGET_NEXT = TARGET + timedelta(days=1)
TARGET_LAST = TARGET + timedelta(days=2)


@pytest.fixture()
def manager(unique_user_fn_scoped: TestUser) -> TestUser:
    return unique_user_fn_scoped


@pytest.fixture()
def member(api_client: TestClient, manager: TestUser, admin_token) -> tuple[dict, dict]:
    """A user of the manager's household without any permission, and their auth header"""
    me = get_self(api_client, manager)
    return create_user(api_client, admin_token, me["group"], me["household"])


def save(api_client: TestClient, headers: dict, name: str = "Good week", first: date = DAY, last: date = LAST):
    body = {"name": name, "startDate": first.isoformat(), "endDate": last.isoformat()}
    return api_client.post(api_routes.households_mealplans_templates, json=body, headers=headers)


def saved(api_client: TestClient, headers: dict, **kwargs) -> dict:
    response = save(api_client, headers, **kwargs)
    assert response.status_code == 201, response.text
    return response.json()


def apply(api_client: TestClient, headers: dict, template: dict, start: date = TARGET, **body):
    url = api_routes.households_mealplans_templates_template_id_apply(template["id"])
    return api_client.post(url, json={"startDate": start.isoformat(), **body}, headers=headers)


def get_templates(api_client: TestClient, headers: dict) -> list[dict]:
    response = api_client.get(api_routes.households_mealplans_templates, headers=headers)
    assert response.status_code == 200, response.text
    return response.json()["items"]


def on(plan: list[dict], day: date) -> list[str]:
    return [entry["title"] for entry in plan if entry["date"] == day.isoformat() and not entry["suggested"]]


def test_template_is_a_copy_of_the_planned_meals(api_client: TestClient, manager: TestUser, member):
    user, headers = member
    recipe = create_recipe(manager)
    first = add(
        api_client, manager.token, DAY, title="first", text="note", entryType="dinner", recipeId=str(recipe.id),
        recipeScale=2.5,
    )
    add(api_client, manager.token, DAY, title="second", entryType="dinner")
    add(api_client, manager.token, LAST,
... [11184 more characters]
````
<details><summary>result, 3716 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 800 files left unchanged
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T16:32:13: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T16:32:13: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T16:32:13: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-25T16:32:13: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-25T16:32:13: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index un
... [1216 more characters]
````
</details>

Templates, swap, notes and tests are written. I'm running the tests now, after correcting one wrong test path.


**22. Bash** 
````
ls tests/integration_tests tests/integration_tests/*recipe* | grep -i bulk; uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/admin_tests $(grep -rlE "recipes_bulk_actions_delete|households_mealplans|recipes_slug" tests/integration_tests/recipe_tests tests/integration_tests/*.py 2>/dev/null | head -20) > /tmp/t.log 2>&1; grep -E "FAILED|passed|failed|^E " /tmp/t.log | tail -30
````
<details><summary>result, 53 chars</summary>

````
test_recipe_bulk_action.py
test_recipe_bulk_import.py
````
</details>

**23. Bash** 
````
tail -30 /tmp/t.log
````
<details><summary>result, 3676 chars</summary>

````
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T16:32:35: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T16:32:35: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T16:32:35: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-25T16:32:35: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-25T16:32:35: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-25T16:3
... [1176 more characters]
````
</details>

**24. Bash** 
````
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/admin_tests tests/integration_tests/recipe_tests/test_recipe_bulk_action.py > /tmp/t.log 2>&1; echo EXIT $?; wc -l /tmp/t.log; grep -nE "^(FAILED|ERROR)|passed|failed|^E |collected|workers|INTERNALERROR" /tmp/t.log | head -30; df -h /work/mealie /tmp
````
<details><summary>result, 268 chars</summary>

````
EXIT 4
103 /tmp/t.log
102:ERROR: file or directory not found: tests/integration_tests/recipe_tests/test_recipe_bulk_action.py
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       14G   12G  2.4G  83% /work/mealie
none            7.9G  5.3M  7.9G   1% /tmp
````
</details>

**25. Bash** 
````
f=$(find tests -name test_recipe_bulk_action.py); echo $f; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/admin_tests $f > /tmp/t.log 2>&1; echo EXIT $?; grep -nE "^(FAILED|ERROR)|passed|failed|^E " /tmp/t.log | tail -30
````
<details><summary>result, 99 chars</summary>

````
tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py
EXIT 0
10:341 passed in 38.87s
````
</details>

All 341 tests pass. Next come mypy, semgrep, a migration/model drift check with a downgrade round trip, and a test for deleting a household that has templates.


**26. Bash** 
````
cat >> tests/integration_tests/user_household_tests/test_group_mealplan_templates.py <<'EOF'


def test_templates_go_with_their_household(api_client: TestClient, admin_token, unique_user: TestUser):
    body = {"name": str(uuid4()), "groupId": str(unique_user.group_id)}
    response = api_client.post(api_routes.admin_households, json=body, headers=admin_token)
    assert response.status_code == 201, response.text
    household = response.json()
    user, headers = create_user(api_client, admin_token, household["group"], household["name"])
    saved(api_client, headers)

    api_client.delete(api_routes.admin_users_item_id(user["id"]), headers=admin_token)
    response = api_client.delete(api_routes.admin_households_item_id(household["id"]), headers=admin_token)

    assert response.status_code == 200, response.text
EOF
uv run --frozen ruff format . | tail -1; uv run --frozen ruff check . | tail -5
uv run --frozen pytest -q -p no:cacheprovider tests/integration_tests/user_household_tests/test_group_mealplan_templates.py > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|E )|passed|failed" /tmp/t.log | tail
uv run --frozen mypy mealie 2>&1 | tail -15
sed -n '/py:semgrep/,+8p' mise.toml
export PRODUCTION=false DATA_DIR=/tmp/mig; rm -rf /tmp/mig; mkdir /tmp/mig
A="uv run --frozen alembic --config mealie/alembic/alembic.ini"
$A upgrade head >/dev/null 2>&1; echo up $?; $A check 2>&1 | grep -iE "template|No new|Detected|FAILED" | head -20; $A downgrade e5a1b3c7d9f0 >/dev/null 2>&1; echo down $?; $A upgrade head >/dev/null 2>&1; echo up $?; git status --short
````
<details><summary>result, 2242 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
801 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 502 source files
[tasks."py:semgrep"]
description = "Run the authz and XSS semgrep rules in .semgrep and their tests"
run = [
  "semgrep scan --test --metrics off --config .semgrep/authz.yml .semgrep/authz.py",
  "semgrep scan --test --metrics off --config .semgrep/xss.yml .semgrep/xss.py",
  "semgrep scan --error --metrics off --config .semgrep mealie",
]

[tasks."py:check"]
depends = ["py:format", "py:lint", "py:semgrep", "py:mypy", "py:test"]

[tasks."py:coverage"]
description = "Run Python tests with coverage and open the HTML report"
run = [
  "uv run pytest",
  "uv run coverage report -m",
  "uv run coveragepy-lcov",
  "uv run coverage html",
up 0
No new upgrade operations detected.
down 0
up 0
 M docs/docs/documentation/getting-started/features.md
 M docs/product.md
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-22.00.00_f6b2c4d8e0a1_add_meal_plan_templates.py
?? mealie/db/models/household/mealplan_template.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_swap.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
[This command modified 1 file you've previously read: ../../tmp/t.log. Call Read before editing.]
````
</details>

**27. Bash** 
````
which semgrep || uv run --frozen which semgrep; uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests tests/integration_tests/user_household_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests > /tmp/t.log 2>&1; echo EXIT $?; grep -E "^(FAILED|ERROR )|[0-9]+ passed" /tmp/t.log | tail -20
````
<details><summary>result, 3129 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
EXIT 1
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
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[3 tablespoons (42g) 
... [629 more characters]
````
</details>

**28. Bash** 
````
grep -E "^FAILED" /tmp/t.log | grep -vc test_nlp_parser; grep -E "^E " /tmp/t.log | sort | uniq -c | sort -rn | head -4
export UV_CACHE_DIR=$PWD/.tmp-uv UV_TOOL_DIR=$PWD/.tmp-uv/tools
for c in "--test --metrics off --config .semgrep/authz.yml .semgrep/authz.py" "--test --metrics off --config .semgrep/xss.yml .semgrep/xss.py" "--error --metrics off --config .semgrep mealie"; do timeout 200 uvx semgrep scan $c 2>&1 | tail -12; echo EXIT ${PIPESTATUS[0]}; done
````
<details><summary>result, 1171 chars</summary>

````
0
    160 E       
     80 E       **********************************************************************
     40 E       LookupError: 
     40 E         Searched in:
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Downloading pygments (1.2MiB)
Downloading pydantic-core (2.2MiB)
Downloading semgrep (71.1MiB)
Downloading cryptography (4.7MiB)
 Downloaded pydantic-core
 Downloaded cryptography
 Downloaded pygments
 Downloaded semgrep
Installed 67 packages in 17ms
2/2: ✓ All tests passed
No tests for fixes found.
EXIT 0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
3/3: ✓ All tests passed
No tests for fixes found.
EXIT 0
                
┌──────────────┐
│ Scan Summary │
└──────────────┘
✅ Scan completed successfully.
 • Findings: 0 (0 blocking)
 • Rules run: 5
 • Targets scanned: 502
 • Parsed lines: ~100.0%
 • Scan was limited to files tracked by git
 • For a detailed list of skipped files and lines, run semgrep with the --verbose flag
Ran 5 rules on 502 files: 0 findings.
EXIT 0
````
</details>

**29. Bash** 
````
rm -rf .tmp-uv && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Code generation, TypeScript types (major).** Tried `uv run python dev/code-generation/main.py`. It failed: `json2ts` and the frontend dependencies are not installed. `pnpm install` then ran out of disk space (ENOSPC). Wanted a workstation with the frontend dependencies. I deleted the partial install, installed only `json-schema-to-typescript@15` in a temporary folder, and ran the types generator without its `pnpm lint --fix` step. ESLint did not run on `meal-plan.ts`, and the tool version can differ from the project's.
- **Stale generated types (minor).** `meal-plan.ts` did not have the types of earlier features (closed days, bin, shopping, summary). The regenerated file adds them too.
- **Types generator, `user` module (minor).** The generator reported `Failed Modules: user`. I did not change that schema, and `user.ts` stays as it was. I did not find the cause.
- **Schema export generator (minor).** It reordered the exports of eight `__init__.py` files that I did not touch, also after `ruff format`. I reverted those files and kept only `meal_plan/__init__.py`.
- **Route generator (minor).** `main.py routes` failed with "PRODUCTION Field required" until I set `PRODUCTION=false`.
- **Semgrep (minor).** Not installed. I ran it with `uvx semgrep`, with the cache in a temporary folder that I removed.
- **NLP parser tests (minor).** 20 tests in `test_nlp_parser.py` fail with `LookupError` (language data is missing on the workstation). The change does not touch the parser.
- **Guess: `replace` and suggestions (major).** The request says "everything on the days" is removed. The product notes say that a `replace` copy leaves suggestions, and that a suggestion counts for nothing. I followed the notes: template `replace` keeps suggestions. The owner should confirm this.
EOF
git add -A && git status --short && uvx_dir=$(mktemp -d -p .) && UV_CACHE_DIR=$PWD/$uvx_dir UV_TOOL_DIR=$PWD/$uvx_dir/tools timeout 200 uvx semgrep scan --error --metrics off --config .semgrep mealie 2>&1 | tail -4; rm -rf "$uvx_dir"
git commit -qm "feat: add meal plan templates and swapping of two days

Households can save a stretch of the plan as a template and apply it
again. POST /households/mealplans/swap exchanges the day entries of two
days. The change also regenerates the meal plan TypeScript types.
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/test_route_permissions.py 2>&1 | grep -E "^FAILED|[0-9]+ passed"
````
<details><summary>result, 1293 chars</summary>

````
M  docs/docs/documentation/getting-started/features.md
M  docs/product.md
M  frontend/app/lib/api/types/meal-plan.ts
A  mealie/alembic/versions/2026-12-25-22.00.00_f6b2c4d8e0a1_add_meal_plan_templates.py
M  mealie/core/exceptions.py
M  mealie/db/models/household/__init__.py
M  mealie/db/models/household/household.py
A  mealie/db/models/household/mealplan_template.py
M  mealie/lang/messages/en-US.json
A  mealie/repos/repository_meal_plan_templates.py
M  mealie/repos/repository_meals.py
M  mealie/repos/repository_recipes.py
M  mealie/routes/households/__init__.py
M  mealie/routes/households/controller_mealplan.py
A  mealie/routes/households/controller_mealplan_templates.py
M  mealie/schema/meal_plan/__init__.py
M  mealie/schema/meal_plan/new_meal.py
A  tests/integration_tests/user_household_tests/test_group_mealplan_swap.py
A  tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
M  tests/utils/api_routes/__init__.py
 • Parsed lines: ~100.0%
 • Scan was limited to files tracked by git
 • For a detailed list of skipped files and lines, run semgrep with the --verbose flag
Ran 5 rules on 502 files: 0 findings.
a617807 feat: add meal plan templates and swapping of two days
eb06036 feat: add a bin for removed meals and clearing of days
284 passed in 27.24s
````
</details>

Templates and day swapping are built in the backend and committed as one commit (`a617807`).

**What you get** (under `/api/households/mealplans`)
- `GET` and `POST /templates`, `DELETE /templates/{id}` and `POST /templates/{id}/apply`.
- `POST /swap`.
- A database migration, updated product notes and feature docs, the new English texts and regenerated types.

**Please confirm this one**
- **`replace` keeps suggestions.** You wrote "everything on the days … is removed". The product notes say a suggestion counts for nothing and a `replace` copy leaves it alone, so I followed the notes. Planned day and whole-week meals on those days are removed, whoever added them. If you meant suggestions too, it's a small change.

**Other decisions I made for you**
- **Permissions and closed days:** your existing rules apply. A member without household management gets 403 if `replace` or a swap would touch someone else's meal. Closed days get 409 and nothing changes.
- **What a template saves:** planned meals only, no suggestions. It covers at most 31 days, like other stretches of the plan.
- **Names:** surrounding spaces are trimmed and empty names are refused. "Week" and "week" count as different names.
- **Removed meals:** meals removed by `replace` go to the bin.
- **Deleted recipes:** templates keep the meal, without the recipe link. An untitled meal takes the recipe's name.
- **Notifications:** applying a template sends one for the whole request. Swapping sends none, like reordering.
- **Meal count:** saving, applying and swapping also return `mealCount`, as the notes require for requests that handle several meals. For swaps it doesn't count suggestions.

**Checks**

| Check | Result |
|---|---|
| Meal plan and route permission tests, after the commit | 284 passed |
| Recipe, household, repository and service tests | 2763 passed, 1 skipped, 20 failed |
| Admin, backup and bulk-action tests (run with the meal plan tests) | passed |
| Ruff, mypy, Semgrep | clean |
| Migration on SQLite (upgrade, downgrade, upgrade, model comparison) | clean |

- **The 20 failures** are all in the ingredient parser tests, which can't find their language data on this machine.
- **Not run:** nothing was tested on PostgreSQL, and there were no frontend checks.
- **TypeScript types:** the frontend install ran out of disk space, so I generated them without the ESLint step. `meal-plan.ts` also picks up types that earlier features had never regenerated. Run `mise run dev:generate` once on a full setup.

The work log is in `/work/handoff/worklog.md`.
