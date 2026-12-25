# 2 / s3


**1. Bash** 
````
cat docs/product.md && git status && git log --oneline | head -5 && ls docs /work/handoff; ls mealie/routes/households mealie/services/household_services mealie/schema/meal_plan mealie/repos mealie/db/models/household; grep -rniE "mealplan|meal_plan|GroupMealPlan" mealie --include=*.py -l | grep -v alembic
````
<details><summary>result, 18000 chars</summary>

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

An entry belongs to the user who made it, and through that user to a household. The plan of a household is the entries of its users. A change to an entry never changes its user. Every member of the household can read and add entries of the plan. Those with permission to manage the household can change and remove every entry. Everyone else changes, moves to another day (or between day and week) and removes only entries that they made, whichever way they do it: change, removal, reorder or a `replace` copy. Otherwise the ans
... [15500 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py mealie/services/household_services/mealplan_shopping_service.py mealie/schema/meal_plan/new_meal.py mealie/db/models/household/mealplan.py
````
<details><summary>result, 2129 chars</summary>

````
<persisted-output>
Output too large (42.6KB). Full output saved to: /root/.claude/projects/-work-mealie/7174fa6e-c16b-4066-bb77-f9daebf4dd69/tool-results/b2jsypgx4.txt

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
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryMealCountOut,
    PlanEntryPagination,
    PlanEntryReorderUpdate,
    PlanEntryShoppingCreate,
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
cat mealie/db/models/household/preferences.py mealie/db/models/household/household.py; cat mealie/schema/household/household_preferences.py; cat mealie/routes/households/controller_household_self_service.py; cat mealie/routes/_base/base_controllers.py mealie/routes/_base/checks.py; cat mealie/core/exceptions.py; cat mealie/routes/households/__init__.py
````
<details><summary>result, 21988 chars</summary>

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
... [19488 more characters]
````
</details>

**4. Bash** 
````
git show --stat HEAD HEAD~1; ls tests/integration_tests/user_household_tests tests/fixtures mealie/alembic/versions | grep -iE "meal|fixture|2026|\.py$" | tail -40; grep -rnE "GroupMealPlan\b|\.meals\b|group_meal_plans|delete_recipe|def merge" mealie --include=*.py | grep -v "alembic\|schema/" 
````
<details><summary>result, 14580 chars</summary>

````
commit d11209dadc9767594269774419504d037080c389
Author: Dev <dev@localhost>
Date:   Fri Dec 25 14:34:30 2026 +0000

    feat: add the meal plan's recipes to a shopping list
    
    `POST /api/households/mealplans/shopping` puts the ingredients of the
    recipes planned from `startDate` to `endDate` on a shopping list. Each
    entry it handles is marked `bought` and left out of later calls. The
    list and the marks are saved in one transaction.
    
    Copy, reorder and shopping return `mealCount`. The 31 day limit for a
    stretch of the plan is now shared by copy and shopping.
    
    Breaking change: reorder answers 200 with `mealCount` instead of 204.
    
    The TypeScript types come from the code generator without the ESLint pass.

 docs/product.md                                    |  43 ++++-
 frontend/app/lib/api/types/meal-plan.ts            |  14 ++
 ...5-12.00.00_e8b2f4c6a901_add_meal_plan_bought.py |  27 +++
 mealie/db/models/household/mealplan.py             |   2 +
 mealie/lang/messages/en-US.json                    |   1 +
 mealie/repos/repository_meals.py                   |  30 +++-
 mealie/routes/households/controller_mealplan.py    |  24 ++-
 mealie/schema/meal_plan/__init__.py                |   6 +
 mealie/schema/meal_plan/new_meal.py                |  51 ++++--
 .../mealplan_shopping_service.py                   |  49 ++++++
 .../user_household_tests/test_group_mealplan.py    |  10 +-
 .../test_group_mealplan_copy.py                    |   7 +-
 .../test_group_mealplan_shopping.py                | 193 +++++++++++++++++++++
 .../test_group_mealplan_suggestions.py             |  12 +-
 .../unit_tests/test_meal_plan_bought_migration.py  |  26 +++
 tests/utils/api_routes/__init__.py                 |   2 +
 16 files changed, 461 insertions(+), 36 deletions(-)

commit 17b9759bd6610f71f1c35eda190eda5074383ce7
Author: Dev <dev@localhost>
Date:   Fri Dec 25 14:26:20 2026 +0000

    feat: add suggested meals to the meal plan
    
    All household members can add a suggestion with `suggested: true`.
    A user with permission to manage the household can accept it with
    `POST /households/mealplans/{id}/accept`.
    
    A suggestion is not part of the plan. Today's meals, the calendar feed,
    webhooks, the recipe history, copy, reorder and query filters ignore it.
    The entry list returns it only with `include_suggestions=true`.
    
    Breaking change: a member
... [12080 more characters]
````
</details>

**5. Bash** 
````
cat mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 15565 chars</summary>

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
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryMealCountOut,
    PlanEntryPagination,
    PlanEntryReorderUpdate,
    PlanEntryShoppingCreate,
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
    def repo(self) -> RepositoryMeals:
  
... [13065 more characters]
````
</details>

**6. Bash** 
````
cat mealie/repos/repository_meals.py
````
<details><summary>result, 15544 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import or_, select, update

from mealie.core.exceptions import (
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanEntryNotSuggested,
    MealPlanSuggestionReordered,
)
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

PLANNED = GroupMealPlan.related_criteria()
"""Keeps suggestions out, see `GroupMealPlan.related_criteria`"""


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
        current_entry = self._query_one(match_value=match_value)
        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
        new_data["user_id"] = current_entry.user_id
        # only accepting turns a suggestion into a planned meal
        new_data["suggested"] = current_entry.suggested
        # only shopping for the plan sets this
        new_data["bought"] = current_entry.bought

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
                suggested=current_entry.suggested,
            )
            current_entry.date = new_date
            current_entry.end_date = new_end_date
            self.session.flush()
            self._renumber_positions_in_source_list(previous_date, previous_is_week)

        return super().update(match_value, new_data)

    def accept(self, entry_id: int) -> PlanEntryOut:
    
... [13044 more characters]
````
</details>

**7. Bash** 
````
cat mealie/services/household_services/mealplan_shopping_service.py mealie/schema/meal_plan/new_meal.py mealie/db/models/household/mealplan.py mealie/routes/_base/permissions.py; cat mealie/routes/_base/mixins.py
````
<details><summary>result, 19549 chars</summary>

````
from sqlalchemy.orm import Session

from mealie.repos.all_repositories import get_repositories
from mealie.schema.household.group_shopping_list import ShoppingListAddRecipeParamsBulk, ShoppingListItemsCollectionOut
from mealie.schema.meal_plan.new_meal import PlanEntryShoppingCreate
from mealie.services._base_service import BaseService
from mealie.services.household_services.shopping_lists import ShoppingListService


class MealPlanShoppingService(BaseService):
    def __init__(self, session: Session, group_id, household_id) -> None:
        self.session = session
        self.group_id = group_id
        self.household_id = household_id
        super().__init__()

    def add_to_list(self, data: PlanEntryShoppingCreate) -> tuple[int, ShoppingListItemsCollectionOut | None]:
        """
        Puts the ingredients of the planned, not yet bought recipes of the range on the shopping list and marks
        those entries as bought. Returns the number of entries and the changed list items, if there are any.

        The caller checks that the shopping list belongs to the household.
        """
        bind = self.session.get_bind()
        # end the caller's transaction, so it can't block the one below
        self.session.commit()

        # The repositories commit after each step. `rollback_only` keeps those commits inside one outer
        # transaction, so a failure can't leave items on the list without the entries being marked (or the reverse).
        with bind.engine.connect() as connection, connection.begin():
            with Session(bind=connection, autoflush=False, join_transaction_mode="rollback_only") as session:
                repos = get_repositories(session, group_id=self.group_id, household_id=self.household_id)
                claimed = repos.meals.claim_unbought(data.start_date, data.end_date)
                if not claimed:
                    return 0, None

                scales: dict = {}
                for recipe_id, scale in claimed:
                    scales[recipe_id] = scales.get(recipe_id, 0) + scale

                _, item_changes = ShoppingListService(repos).add_recipe_ingredients_to_list(
                    data.shopping_list_id,
                    [
                        ShoppingListAddRecipeParamsBulk(recipe_id=recipe_id, recipe_increment_quantity=scale)
                        for recipe_id, scale in scales.items()
                    ],
                )

        return len(claimed), item_changes
import datetime
from 
... [17049 more characters]
````
</details>

**8. Bash** 
````
sed -n 150,200p mealie/repos/repository_recipes.py; grep -n "mealplan" -A4 mealie/lang/messages/en-US.json; cat mealie/alembic/versions/*add_meal_plan_bought.py tests/unit_tests/test_meal_plan_bought_migration.py; grep -n "mealplan" -B2 -A25 tests/integration_tests/test_route_permissions.py | head -60; cat mealie/services/query_filter/builder.py | grep -n -B5 -A20 "suggest"
````
<details><summary>result, 6917 chars</summary>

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

    def delete_many(self, values: Iterable) -> list[RecipeOut]:
        query = self._query().filter(self.model.slug.in_(values)).filter_by(**self._filter_builder())
        recipes_in_db = self.session.execute(query).unique().scalars().all()
        results: list[RecipeOut] = []

        # we create a delete statement for each row
        # we don't delete the whole query in one statement because postgres doesn't cascade correctly
        for recipe_in_db in recipes_in_db:
            results.append(self._delete_recipe(recipe_in_db))

        try:
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            raise e
68:    "mealplan": {
69-        "no-recipes-match-your-rules": "No recipes match your rules",
70-        "entry-not-found": "This meal plan entry could not be found",
71-        "not-your-entry": "You can only change or remove meals that you added yourself",
72-        "not-a-suggestion": "This meal is already planned",
--
121:            "mealplan-entry-created": "Meal Plan Entry Created",
122:            "mealplan-entry-updated": "Meal Plan Entry Updated",
123:            "mealplan-entry-deleted": "Meal Plan Entry Deleted",
124-          
... [4417 more characters]
````
</details>

**9. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py; sed -n 1,80p tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py; grep -rn "def user_tuple\|def unique_user\b\|def h2_user\|def user_tuple" -A3 tests/fixtures/fixture_users.py; cat mealie/repos/repository_factory.py | sed -n 440,480p; grep -n "def \|^class" mealie/repos/repository_generic.py | head -60
````
<details><summary>result, 15987 chars</summary>

````
from datetime import date, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_ingredient import RecipeIngredient
from mealie.services.household_services.shopping_lists import ShoppingListService
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# the tests share a household, so each one works on its own dates


def create_recipe(user: TestUser, *ingredients: str) -> RecipeOut:
    return user.repos.recipes.create(
        RecipeDraft(
            user_id=user.user_id,
            group_id=user.group_id,
            name=random_string(),
            recipe_ingredient=[RecipeIngredient(quantity=1, note=note) for note in ingredients],
        )
    )


def create_list(api_client: TestClient, user: TestUser) -> str:
    response = api_client.post(api_routes.households_shopping_lists, json={"name": random_string()}, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()["id"]


def create_entry(api_client: TestClient, user: TestUser, entry_date: date, *, week: bool = False, **fields) -> dict:
    payload = {
        "date": entry_date.isoformat(),
        "endDate": (entry_date + timedelta(days=6)).isoformat() if week else None,
        **fields,
    }
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def shop(api_client: TestClient, user: TestUser, start: date, end: date, list_id: str):
    payload = {"startDate": start.isoformat(), "endDate": end.isoformat(), "shoppingListId": list_id}
    return api_client.post(api_routes.households_mealplans_shopping, json=payload, headers=user.token)


def meal_count(response) -> int:
    assert response.status_code == 200, response.text
    return response.json()["mealCount"]


def quantities(api_client: TestClient, user: TestUser, list_id: str) -> dict[str, float]:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    assert response.status_code == 200, response.text
    return {item["note"]: item["quantity"] for item in response.json()["listItems"]}


def is_bought(api_client: TestClient, user: TestUser, entry: dict) -> bool:
    response = api_client.get(api_routes.households_
... [13487 more characters]
````
</details>

**10. Bash** 
````
sed -n 1,140p mealie/db/models/users/users.py; grep -n "def delete\|def update\|repos.users\|household" mealie/routes/admin/admin_management_users.py mealie/routes/users/crud.py mealie/repos/repository_users.py mealie/routes/admin/admin_management_households.py; cat mealie/routes/admin/admin_management_users.py
````
<details><summary>result, 13634 chars</summary>

````
import enum
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Enum, ForeignKey, Integer, String, orm, select
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import Mapped, Session, mapped_column

from mealie.core.config import get_app_settings
from mealie.db.models._model_utils.auto_init import AutoInitOptions, auto_init
from mealie.db.models._model_utils.datetime import NaiveDateTime
from mealie.db.models._model_utils.guid import GUID

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .user_to_recipe import UserToRecipe

if TYPE_CHECKING:
    from ..group import Group
    from ..household import Household
    from ..household.mealplan import GroupMealPlan
    from ..household.shopping_list import ShoppingList
    from ..recipe import RecipeComment, RecipeModel, RecipeTimelineEvent
    from .password_reset import PasswordResetModel


class LongLiveToken(SqlAlchemyBase, BaseMixins):
    __tablename__ = "long_live_tokens"
    name: Mapped[str] = mapped_column(String, nullable=False)
    token: Mapped[str] = mapped_column(String, nullable=False, index=True)

    user_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("users.id"), index=True)
    user: Mapped[User | None] = orm.relationship("User")

    group_id: AssociationProxy[GUID] = association_proxy("user", "group_id")
    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")

    def __init__(self, name, token, user_id, **_) -> None:
        self.name = name
        self.token = token
        self.user_id = user_id


class AuthMethod(enum.Enum):
    MEALIE = "Mealie"
    LDAP = "LDAP"
    OIDC = "OIDC"
    REVERSE_PROXY = "ReverseProxy"


class User(SqlAlchemyBase, BaseMixins):
    __tablename__ = "users"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    full_name: FilterableColumn[str | None] = mapped_column(String, index=True)
    username: FilterableColumn[str | None] = mapped_column(String, index=True, unique=True)
    email: Mapped[str | None] = mapped_column(String, unique=True, index=True)
    password: Mapped[str | None] = mapped_column(String)
    auth_method: Mapped[Enum[AuthMethod]] = mapped_column(Enum(AuthMethod), default=AuthMethod.MEALIE)
    admin: Mapped[bool | None] = mapped_column(Boolean, default=False)
    advanced: Mapped[boo
... [11134 more characters]
````
</details>

**11. Bash** 
````
cat mealie/repos/repository_users.py; grep -n "def delete_one\|def delete_many\|def _pre_delete\|def can_delete" -A25 mealie/services/recipe/recipe_service.py; grep -n "delete" -B3 -A20 mealie/routes/recipe/recipe_crud_routes.py | sed -n '/def delete_one/,+25p'; sed -n 55,100p mealie/routes/recipe/bulk_actions.py; grep -rnE "\.recipes\.delete|users\.delete|delete_many\(|users\.(update|patch)|household_id\s*=\s*[a-z_]*\.household|recipes\.delete_all" mealie --include=*.py | grep -v alembic; grep -n "household" mealie/routes/users/crud.py mealie/services/user_services/*.py; grep -rn "class UserBase" -A30 mealie/schema/user/user.py; grep -n "mealplan_ical_token" -rn mealie --include=*.py | grep -v alembic
````
<details><summary>result, 24073 chars</summary>

````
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

        return super().update(match_value, new_data)

    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
        if settings.IS_DEMO:
            user_to_delete = self.get_one(value, match_key)
            if user_to_delete and user_to_delete.is_default_user:
                # do not update the default user in demo mode
                return user_to_delete

        self._reassign_recipes(self._query_one(value, match_key))
        entry = super().delete(value, match_key)
        # Delete the user's directory
        shutil.rmtree(PrivateUser.get_directory(value))
        return entry

    def _reassign_recipes(self, user: 
... [21573 more characters]
````
</details>

**12. Bash** 
````
sed -n 140,240p mealie/db/models/users/users.py; sed -n 60,100p mealie/routes/users/crud.py; grep -n "class UserOut\b" -A20 mealie/schema/user/user.py; sed -n 215,240p mealie/repos/repository_generic.py; sed -n 690,710p mealie/services/recipe/recipe_service.py; sed -n '/def handle_exceptions/,+30p' mealie/routes/recipe/recipe_crud_routes.py mealie/routes/recipe/_base.py 2>/dev/null; sed -n 55,100p mealie/routes/admin/admin_management_households.py
````
<details><summary>result, 10482 chars</summary>

````
    @auto_init()
    def __init__(
        self, session: Session, full_name, password, group: str | None = None, household: str | None = None, **kwargs
    ) -> None:
        if group is None or household is None:
            settings = get_app_settings()
            group = group or settings.DEFAULT_GROUP
            household = household or settings.DEFAULT_HOUSEHOLD

        from mealie.db.models.group import Group
        from mealie.db.models.household import Household

        self.group = session.execute(select(Group).filter(Group.name == group)).scalars().one_or_none()
        if self.group:
            self.household = (
                session.execute(
                    select(Household).filter(Household.name == household, Household.group_id == self.group.id)
                )
                .scalars()
                .one_or_none()
            )
        else:
            self.household = None

        if self.group is None:
            raise ValueError(f"Group {group} does not exist; cannot create user")
        if self.household is None:
            raise ValueError(
                f'Household "{household}" does not exist on group '
                f'"{self.group.name}" ({self.group.id}); cannot create user'
            )

        self.rated_recipes = []

        self.password = password

        if self.username is None:
            self.username = full_name

        self._set_permissions(**kwargs)

    @auto_init()
    def update(self, session: Session, full_name, email, group, household, username, **kwargs):
        self.username = username
        self.full_name = full_name
        self.email = email

        from mealie.db.models.group import Group
        from mealie.db.models.household import Household

        self.group = session.execute(select(Group).filter(Group.name == group)).scalars().one_or_none()
        if self.group:
            self.household = (
                session.execute(
                    select(Household).filter(Household.name == household, Household.group_id == self.group.id)
                )
                .scalars()
                .one_or_none()
            )
        else:
            self.household = None

        if self.username is None:
            self.username = full_name

        self._set_permissions(**kwargs)

    def update_password(self, password):
        self.password = password
        # Changing a password is how people evict someone who got into their account, so every token
        # iss
... [7982 more characters]
````
</details>

**13. Bash** 
````
grep -n "exception\|handler" mealie/app.py; ls mealie/routes/handlers 2>/dev/null && cat mealie/routes/handlers/*.py; grep -n "def assert_user_change_allowed" -A30 mealie/routes/users/_helpers.py; sed -n '/def handle_exceptions/,+60p' mealie/routes/recipe/recipe_crud_routes.py | tail -15; grep -rn "def handle_exceptions" mealie/routes; ls mealie/routes/households; grep -rn "household_id=" mealie/services/recipe/recipe_service.py | head; grep -n "\"exceptions\"" -A6 mealie/lang/messages/en-US.json; head -20 tests/utils/api_routes/__init__.py; ls dev/code-generation
````
<details><summary>result, 3375 chars</summary>

````
27:from mealie.routes.handlers import register_debug_handler
131:register_debug_handler(app)
27:def assert_user_change_allowed(user_id: UUID4, current_user: PrivateUser, new_data: UserBase):
28-    if not current_user.admin:
29-        _assert_non_admin_user_change_allowed(user_id, current_user, new_data)
30-        return
31-
32-    if current_user.id != user_id:
33-        raise forbidden("Use the Admin API to update other users")
34-
35-    # Admin is trying to edit themselves
36-    if any(getattr(current_user, p) != getattr(new_data, p) for p in permission_attrs):
37-        # prevent an admin from excalating their own permissions
38-        raise forbidden("Admins can't change their own permissions")
        try:
            if data.use_openai:
                # the AI scraper builds a recipe directly, so there's no scraped schema to show
                scraper = RecipeScraperOpenAI(data.url, self.translator, self.repos)
                try:
                    result = await scraper.parse()
                except NoRecipeDataError:
                    result = None

                if result and result[0]:
                    return result[0].model_dump(by_alias=True)

                return "AI was unable to extract a recipe from this URL"

            # Debugger should produce the same result as the scraper sees before cleaning
mealie/routes/recipe/recipe_crud_routes.py:144:    def handle_exceptions(self, ex: Exception) -> None:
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
67:        self.group_recipes = get_repositories(repos.session, group_id=repos.group_id, household_id=None).recipes
453:        all_recipes = get_repositories(self.repos.session, group_id=None, household_id=None).recipes
94:    "exceptions": {
95-        "permission-denied": "You do not have permission to perform this action",
96-        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
97-        "no-entry-found": "The requested resource was not found",
98-        "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
99-        "integrity-error": "Database integrity error",
100-        "username-conflict-error": "This username is already t
... [875 more characters]
````
</details>

**14. Bash** 
````
sed -n 30,120p mealie/services/backups_v2/alchemy_exporter.py; cat mealie/routes/handlers/__init__.py; sed -n 115,135p mealie/app.py; sed -n 1,60p mealie/routes/users/crud.py | grep import; sed -n 185,200p mealie/repos/repository_recipes.py
````
<details><summary>result, 5419 chars</summary>

````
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
        self.session_maker = sessionmaker(bind=self.engine)

    @staticmethod
    def is_uuid(value: Any) -> bool:
        try:
            uuid.UUID(value)
            return True
        except ValueError:
            return False

    @staticmethod
    def is_valid_foreign_key(db_dump: dict[str, list[dict]], fk: ForeignKey, fk_value: Any) -> bool:
        if not fk_va
... [2919 more characters]
````
</details>

**15. Bash** 
````
sed -n 86,110p mealie/repos/repository_generic.py; sed -n 255,268p mealie/repos/repository_generic.py; cat mealie/routes/handlers.py; grep -n "def get_locale_provider" -A8 mealie/lang/providers.py; grep -rn "look_for_date\|every_datetime_column" -r tests | head
````
<details><summary>result, 3298 chars</summary>

````
            return q

    def _filter_builder(self, **kwargs) -> dict[str, Any]:
        dct = {}
        if self.group_id:
            dct["group_id"] = self.group_id

        if self.household_id:
            dct["household_id"] = self.household_id

        return {**dct, **kwargs}

    def _keep_scope(self, entry: Model, new_data: dict) -> dict:
        """
        Overwrites the scope fields in `new_data` with the stored values, so an update can't move a row
        out of the group or household this repo is scoped to.
        """
        for field, scope in (("group_id", self.group_id), ("household_id", self.household_id)):
            if scope and field in new_data:
                new_data[field] = getattr(entry, field)

        return new_data

    def get_all(
        self,

        self.session.commit()
        return [self.schema.model_validate(x) for x in updated_documents]

    def patch(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> Schema:
        new_data = new_data if isinstance(new_data, dict) else new_data.model_dump()

        entry = self._query_one(match_value=match_value)

        entry_as_dict = self.schema.model_validate(entry).model_dump()
        entry_as_dict.update(new_data)

        return self.update(match_value, entry_as_dict)

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from mealie.core.config import get_app_settings
from mealie.core.root_logger import get_logger

logger = get_logger()


def log_wrapper(request: Request, e):
    logger.error("Start 422 Error".center(60, "-"))
    logger.error(f"{request.method} {request.url}")
    logger.error(f"error is {e}")
    logger.error("End 422 Error".center(60, "-"))


def register_debug_handler(app: FastAPI):
    settings = get_app_settings()

    if settings.PRODUCTION and not settings.TESTING:
        return

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        exc_str = f"{exc}".replace("\n", " ").replace("   ", " ")
        log_wrapper(request, exc)
        content = {"status_code": status.HTTP_422_UNPROCESSABLE_CONTENT, "message": exc_str, "data": None}
        return JSONResponse(content=content, status_code=status.HTTP_422_UNPROCESSABLE_CONTENT)

    return validation_exception_handler
43:def get_locale_provider(accept_language: str | None = Header(None)) -> T
... [798 more characters]
````
</details>

Implementing now. The closed check goes into the repositories, so every path that changes meals passes through it, including recipe deletion and user deletion or moves.


**16. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

sub("mealie/core/exceptions.py", "class OpenAIServiceError(Exception):", '''class MealPlanDayClosed(Exception):
    """
    This exception is raised when something would change a meal on a day whose plan the household has closed.
    It is answered with a 409 wherever it is raised, showing the text of `translation_key`.
    """

    def __init__(self, translation_key: str = "mealplan.day-closed") -> None:
        self.translation_key = translation_key
        super().__init__(translation_key)


class OpenAIServiceError(Exception):''')

sub("mealie/routes/handlers.py", "from mealie.core.config import get_app_settings\nfrom mealie.core.root_logger import get_logger\n", '''from mealie.core.config import get_app_settings
from mealie.core.exceptions import MealPlanDayClosed
from mealie.core.root_logger import get_logger
from mealie.lang.providers import get_locale_provider
from mealie.schema.response import ErrorResponse
''')
p = pathlib.Path("mealie/routes/handlers.py")
p.write_text(p.read_text() + '''

def register_exception_handlers(app: FastAPI):
    @app.exception_handler(MealPlanDayClosed)
    async def meal_plan_day_closed_handler(request: Request, exc: MealPlanDayClosed):
        translator = get_locale_provider(request.headers.get("accept-language"))
        detail = ErrorResponse.respond(message=translator.t(exc.translation_key))
        return JSONResponse(content={"detail": detail}, status_code=status.HTTP_409_CONFLICT)
''')
sub("mealie/app.py", "import register_debug_handler", "import register_debug_handler, register_exception_handlers")
sub("mealie/app.py", "register_debug_handler(app)\n", "register_debug_handler(app)\nregister_exception_handlers(app)\n")

f = "mealie/routes/_base/mixins.py"
sub(f, "from mealie.core.config import get_app_settings\n", "from mealie.core.config import get_app_settings\nfrom mealie.core.exceptions import MealPlanDayClosed\n")
sub(f, '''    def handle_exception(self, ex: Exception) -> None:
        # Cleanup
''', '''    def handle_exception(self, ex: Exception) -> None:
        # answered by its own exception handler
        if isinstance(ex, MealPlanDayClosed):
            self.repo.session.rollback()
            raise ex

        # Cleanup
''')

f = "mealie/routes/recipe/recipe_crud_routes.py"
sub(f, '''        thrownType = type(ex)

''', '''        thrownType = type(ex)

        # answered by its own exception handler
        if thrownType == exceptions.MealPlanDayClosed:
            raise ex

''')

f = "mealie/routes/users/crud.py"
sub(f, "from mealie.core import security\n" if "from mealie.core import security\n" in open(f).read() else "from mealie.core.security import hash_password\n",
   "from mealie.core.exceptions import MealPlanDayClosed\nfrom mealie.core.security import hash_password\n")
sub(
... [15512 more characters]
````
<details><summary>result, 2932 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
['import re as re', 'from collections.abc import Iterable, Sequence', 'from datetime import UTC, datetime', 'from typing import Self', 'from uuid import UUID', 'import sqlalchemy as sa', 'from fastapi import HTTPException', 'from humps import decamelize', 'from pydantic import UUID4', 'from slugify import slugify', 'from sqlalchemy.exc import IntegrityError', 'from mealie.db.models.household import Household, HouseholdToRecipe', 'from mealie.db.models.recipe.category import Category', 'from mealie.db.models.recipe.ingredient import RecipeIngredientModel, RecipeIngredientSubstitutionModel', 'from mealie.db.models.recipe.recipe import RecipeModel', 'from mealie.db.models.recipe.tag import Tag', 'from mealie.db.models.recipe.tool import Tool', 'from mealie.db.models.users.user_to_recipe import UserToRecipe', 'from mealie.db.models.users.users import User', 'from mealie.pkgs import cache', 'from mealie.schema.cookbook.cookbook import CookBookOut', 'from mealie.schema.recipe import RecipeOut', 'from mealie.schema.recipe.recipe import RecipeDraft, RecipePagination, RecipeSummary, create_recipe_slug', 'from mealie.schema.recipe.recipe_suggestion import RecipeSuggestionQuery', 'from mealie.schema.response.pagination import PaginationQuery', 'from mealie.services.query_filter.builder import QueryFilterBuilder', 'from ..db.models._model_base import SqlAlchemyBase', 'from ._recipe_suggestions import RecipeSuggestionMixin', 'from .repository_generic import HouseholdRepositoryGeneric']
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
from mealie.schema.cookboo
... [432 more characters]
````
</details>

**17. Bash** 
````
uv run --frozen python - <<'EOF'
import pathlib
p=pathlib.Path("mealie/repos/repository_recipes.py"); s=p.read_text()
s=s.replace("from mealie.db.models.household import Household, HouseholdToRecipe\n","from mealie.core.exceptions import MealPlanDayClosed\nfrom mealie.db.models.household import GroupMealPlan, Household, HouseholdToRecipe\n")
s=s.replace("from .repository_generic import HouseholdRepositoryGeneric\n","from .repository_generic import HouseholdRepositoryGeneric\nfrom .repository_meals import has_closed_entries\n")
p.write_text(s)
EOF
cat > tests/integration_tests/user_household_tests/test_group_mealplan_closing.py <<'EOF'
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# `unique_user` can manage the household, `unprivileged_user` is a member who can't.
# Closing covers everything before the closed day too, so every test opens the plan again when it is done.

CLOSED = date(2401, 6, 15)
BEFORE = CLOSED - timedelta(days=1)
OPEN = CLOSED + timedelta(days=1)


def create_recipe(user: TestUser) -> RecipeOut:
    return user.repos.recipes.create(RecipeDraft(user_id=user.user_id, group_id=user.group_id, name=random_string()))


def body(day: date, *, week: bool = False, **fields) -> dict:
    return {
        "date": day.isoformat(),
        "endDate": (day + timedelta(days=6)).isoformat() if week else None,
        "title": random_string(),
        **fields,
    }


def create(api_client: TestClient, user: TestUser, day: date, **fields) -> dict:
    response = api_client.post(api_routes.households_mealplans, json=body(day, **fields), headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def close(api_client: TestClient, user: TestUser, until: date | None):
    return api_client.put(
        api_routes.households_mealplans_closed,
        json={"closedUntil": until.isoformat() if until else None},
        headers=user.token,
    )


def plan(api_client: TestClient, user: TestUser) -> list[dict]:
    response = api_client.get(
        api_routes.households_mealplans,
        params={"perPage": -1, "include_week_entries": True, "include_suggestions": True},
        headers=user.token,
    )
    assert response.status_code == 200, response.text
    return response.json()["items"]


def assert_closed(response) -> None:
    assert response.status_code == 409, response.text
    assert response.json()["detail"]["message"]


@pytest.fixture
def reopen(api_client: TestClient, unique_user: TestUser):
    yield
    assert close(api_client, unique_user, None).status_code == 200


def test_close_and_open(api_client: TestClient, unique_user: TestUser, unprivileged_user: TestUser, reopen):
    assert close(api_client, unprivileged_user, CLOSED).status_code == 403
    re
... [11213 more characters]
````
<details><summary>result, 617 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
15:def main():
59:    main()
58:[tasks."dev:generate"]
59-description = "Run code generators (TypeScript types, schema exports, test helpers)"
60-run = "uv run python dev/code-generation/main.py"
61-depends_post = ["py:format"]
62-
63-[tasks."dev:services"]
64-description = "Start Postgres and Mailpit containers"
65-dir = "docker"
66-run = "docker compose -f docker-compose.dev.yml up"
67-
68-[tasks."dev:clean"]
69-description = "Delete all local dev data (dev/data)"
70-run = [
````
</details>

**18. Bash** 
````
uv run --frozen python dev/code-generation/main.py 2>&1 | tail -20; git status --short; uv run --frozen ruff format mealie tests; git status --short; git diff --stat
````
<details><summary>result, 4854 chars</summary>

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
?? mealie/alembic/versions/2026-12-25-18.00.00_a7c3e5f90b14_add_meal_plan_closed_until.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_closing.py
?? tests/unit_tests/test_meal_plan_closed_migration.py
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
722 files left unchanged
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/handlers.py
 M mealie/routes/hous
... [2354 more characters]
````
</details>

**19. Bash** 
````
grep -n -A4 '"py:format"\]' mise.toml; sed -n 15,58p dev/code-generation/main.py; sed -n 215,265p dev/code-generation/gen_ts_types.py
````
<details><summary>result, 4200 chars</summary>

````
61:depends_post = ["py:format"]
62-
63-[tasks."dev:services"]
64-description = "Start Postgres and Mailpit containers"
65-dir = "docker"
--
107:[tasks."py:format"]
108-description = "Format Python code"
109-run = "uv run ruff format ."
110-
111-[tasks."py:lint"]
--
144:depends_post = ["py:format"]
145-
146-[tasks."py:package"]
147-description = "Build the Python sdist and wheel plus pinned requirements files in dist/"
148-depends = ["py:package:build"]
def main():
    parser = argparse.ArgumentParser(description="Run code generators")
    parser.add_argument(
        "generators",
        nargs="*",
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

    # Changes Crowdin rather than local files, so it only runs when requested
    opt_in_generators = {"crowdin-approvals"}

    # Determine which generators to run
    if args.generators:
        # Validate requested generators
        invalid_generators = [g for g in args.generators if g not in all_generators]
        if invalid_generators:
            log.error(f"Invalid generator(s): {', '.join(invalid_generators)}")
            log.info(f"Available generators: {', '.join(all_generators.keys())}")
            return

        generators_to_run = [(all_generators[g][0], all_generators[g][1]) for g in args.generators]
    else:
        # Run all generators (default behavior)
        generators_to_run = [value for key, value in all_generators.items() if key not in opt_in_generators]

    # Run the selected generators
    for func, name in generators_to_run:
        log.info(f"Generating {name}...")
        func()


if __name__ == "__main__":

        ts_out_name = module.name.replace("_", "-") + ".ts"
        out_path = types_dir.joinpath(ts_out_name)

        try:
            path_a
... [1700 more characters]
````
</details>

**20. Bash** 
````
uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iE "error|json2ts|not found|Module" | head -15; which json2ts pnpm npx; find / -name json2ts -not -path /proc 2>/dev/null | head
````
<details><summary>result, 1275 chars</summary>

````
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
ERROR    2026-12-25T14:37:50 - Module Error: /work/mealie/mealie/schema/user
    models = extract_pydantic_models(import_module(path_as_module))
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/importlib/__init__.py", line 88, in import_module
  File "<frozen importlib._bootstrap_external>", line 759, in exec_module
  File "/work/mealie/mealie/schema/user/__init__.py", line 12, in <module>
  File "/work/mealie/mealie/schema/user/user.py", line 26, in <module>
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
    For further information visit https://errors.pydantic.dev/2.14/v/missing
ERROR    2026-12-25T14:37:50 - Module Error: /work/mealie/mealie/schema/user
    models = extract_pydantic_models(import_module(path_as_module))
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/importlib/__init__.py", line 88, in import_module
  File "<frozen importlib._bootstrap_external>", line 759, in exec_module
  File "/work/mealie/mealie/schema/user/__init__.py", line 12, in <module>
  File "/work/mealie/mealie/schema/user/user.py", line 26, in <module>
/opt/pnpm/bin/pnpm
/opt/node22/bin/npx
````
</details>

**21. Bash** 
````
uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -A4 "validation error for AppSettings" | head -8; grep -n "json2ts" -r dev/code-generation/*.py | head; uv run --frozen python -c "import pydantic2ts,inspect; print(inspect.signature(pydantic2ts.generate_typescript_defs))"; ls frontend/node_modules /usr/lib/node_modules /opt/node22/lib/node_modules 2>&1 | head -30; ls ~/.npm/_npx 2>/dev/null; git diff mealie/schema/user/__init__.py; env | grep -iE "^(PRODUCTION|TESTING|DB_|SECRET)" 
````
<details><summary>result, 2201 chars</summary>

````
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
ERROR    2026-12-25T14:37:57 - Module Error: /work/mealie/mealie/schema/user
--
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
dev/code-generation/gen_ts_types.py:122:        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
dev/code-generation/gen_ts_types.py:129:        Note: the issue arrises from the JSON package json2ts, not the Python package pydantic2ts,
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
(module: str, output: str, exclude: Tuple[str] = (), json2ts_cmd: str = 'json2ts') -> None
ls: cannot access '/usr/lib/node_modules': No such file or directory
/opt/node22/lib/node_modules:
@anthropic-ai
chromedriver
corepack
docx
eslint
http-server
nodemon
npm
playwright
pnpm
prettier
serve
ts-node
typescript
yarn

frontend/node_modules:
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
````
</details>

The code is written. Code generation stopped partway: it needs `PRODUCTION` set and a `json2ts` binary that isn't installed. I'm fixing that so no generated file gets edited by hand.


**22. Bash** 
````
uv run --frozen ruff check --fix mealie/schema 2>&1 | tail -5; git diff --stat mealie/schema; cat dev/code-generation/gen_py_schema_exports.py | head -60; npm install --prefix /work/mealie/.codegen-tools json-schema-to-typescript@15 --no-audit --no-fund 2>&1 | tail -3
````
<details><summary>result, 2546 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
ruff failed
  Cause: Failed to create temporary file
  Cause: No space left on device (os error 28) at path "/work/mealie/.ruff_cache/0.17.7/.tmpz29HRo"
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 50 ++++++++++++------------
 mealie/schema/meal_plan/__init__.py |  8 ++++
 mealie/schema/meal_plan/new_meal.py | 20 ++++++++++
 mealie/schema/openai/__init__.py    |  4 +-
 mealie/schema/recipe/__init__.py    | 76 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  | 16 ++++----
 mealie/schema/user/__init__.py      | 14 +++----
 10 files changed, 126 insertions(+), 98 deletions(-)
import pathlib
import re
import subprocess
from dataclasses import dataclass, field

from utils import PROJECT_DIR, log, render_python_template

template = """# This file is auto-generated by gen_schema_exports.py
{% for file in data.module.files %}{{ file.import_str() }}
{% endfor %}

__all__ = [
    {% for file in data.module.files %}
    {%- for class in file.classes -%}
    "{{ class }}",
    {%- endfor -%}
    {%- endfor %}
]

"""

SCHEMA_PATH = PROJECT_DIR / "mealie" / "schema"

SKIP = {"static", "__pycache__"}


class PyFile:
    import_path: str
    """The import path of the file"""

    classes: list[str]
    """A list of classes in the file"""

    def __init__(self, path: pathlib.Path):
        self.import_path = path.stem
        self.classes = []

        self.classes = PyFile.extract_classes(path)
        self.classes.sort()

    def import_str(self) -> str:
        """Returns a string that can be used to import the file"""
        return f"from .{self.import_path} import {', '.join(self.classes)}"

    @staticmethod
    def extract_classes(file_path: pathlib.Path) -> list[str]:
        name = file_path.stem

        if name == "__init__" or name.startswith("_"):
            return []

        classes = re.findall(r"(?m)^class\s(\w+)", file_path.read_text())
        return classes


@dataclass
class Modules:
    directory: pathlib.Path
    """The directory to search for modules"""

npm error nospc There appears to be insufficient space on your system to finish.
npm error nospc Clear up some disk space and try again.
npm error A complete log of this run can be found in: /root/.
... [46 more characters]
````
</details>

**23. Bash** 
````
df -h . /tmp /root; df -i . | tail -1; du -sh /work/mealie/.[!.]* /work/mealie/* 2>/dev/null | sort -h | tail -12; git status --short --ignored | head -50
````
<details><summary>result, 1868 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       14G   12G  2.0G  86% /work/mealie
none            7.9G  5.3M  7.9G   1% /tmp
/dev/vda        252G   54G   16G  78% /
/dev/loop0     917504 917504     0  100% /work/mealie
152K	/work/mealie/.github
280K	/work/mealie/.ruff_cache
392K	/work/mealie/uv.lock
592K	/work/mealie/dev
4.3M	/work/mealie/docs
8.9M	/work/mealie/mealie
11M	/work/mealie/tests
21M	/work/mealie/.mypy_cache
28M	/work/mealie/.git
31M	/work/mealie/frontend
580M	/work/mealie/.pnpm-store
587M	/work/mealie/.venv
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
?? mealie/alembic/versions/2026-12-25-18.00.00_a7c3e5f90b14_add_meal_plan_closed_until.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_closing.py
?? tests/unit_tests/test_meal_plan_closed_migration.py
!! .mypy_cache/
!! .pnpm-store/
!! .pytest_cache/
!! .ruff_cache/
!! .venv/
!! dev/code-generation/generated/
!! dev/code-generation/openapi.json
!! dev/data/
!! frontend/node_modules/
!! mealie.egg-info/
````
</details>

The filesystem is out of inodes. I'll see what is using them, and check that my failed install left nothing behind.


**24. Bash** 
````
ls -la . .pnpm-store | head -60; for d in .codegen-tools .ruff_cache .mypy_cache .pytest_cache .pnpm-store .venv .git frontend mealie tests dev; do echo "$d $(find $d 2>/dev/null | wc -l)"; done; ls -ld --time-style=full-iso .mypy_cache .ruff_cache .pnpm-store .venv; df -i . 
````
<details><summary>result, 2850 chars</summary>

````
.:
total 608
drwxr-xr-x 20 root root   4096 Dec 25 14:37 .
drwxrwxrwt  4 root root     80 Dec 25 14:37 ..
drwxrwxr-x  3 root root   4096 Dec 22 04:32 .claude
drwxrwxr-x  2 root root   4096 Dec 22 04:32 .devcontainer
-rw-rw-r--  1 root root    317 Dec 22 04:32 .dockerignore
drwxr-xr-x  8 root root   4096 Dec 25 14:34 .git
-rw-rw-r--  1 root root     65 Dec 22 04:32 .gitattributes
drwxrwxr-x  6 root root   4096 Dec 22 04:32 .github
-rw-rw-r--  1 root root   2433 Dec 22 04:32 .gitignore
-rw-rw-r--  1 root root    277 Dec 22 04:32 .mcp.json
drwxr-xr-x  3 root root   4096 Dec 25 14:29 .mypy_cache
drwxr-xr-x  3 root root   4096 Dec 25 14:37 .pnpm-store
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
drwxrwxr-x  4 root root   4096 Dec 25 14:15 docs
drwxrwxr-x  7 root root   4096 Dec 25 14:37 frontend
drwxrwxr-x 14 root root   4096 Dec 22 04:32 mealie
drwxr-xr-x  2 root root   4096 Dec 25 14:15 mealie.egg-info
-rw-rw-r--  1 root root   7713 Dec 22 04:32 mise.toml
-rw-rw-r--  1 root root   5606 Dec 22 04:32 pyproject.toml
-rw-rw-r--  1 root root   5635 Dec 22 04:32 renovate.json
drwxrwxr-x  9 root root   4096 Dec 25 14:34 tests
-rw-rw-r--  1 root root 398948 Dec 22 04:32 uv.lock

.pnpm-store:
total 12
drwxr-xr-x  3 root root 4096 Dec 25 14:37 .
drwxr-xr-x 20 root root 4096 Dec 25 14:37 ..
drwxr-xr-x  4 root root 4096 Dec 25 14:37 v11
.codegen-tools 0
.ruff_cache 61
.mypy_cache 20
.pytest_cache 8
.pnpm-store 51656
.venv 33280
.git 2444
frontend 9577
mealie 750
tests 339
dev 29
drwxr-xr-x 3 root root 4096 2026-12-25 14:29:36.21979
... [350 more characters]
````
</details>

**25. Bash** 
````
stat -c '%w %y %n' .pnpm-store .pnpm-store/v11 frontend/node_modules; ls -A frontend/node_modules | head; find frontend/node_modules | wc -l; find . -xdev | wc -l; find .pnpm-store -not -newermt "2026-12-25 14:36" | wc -l; ps aux | grep -E "pnpm|npm " | grep -v grep | head
````
<details><summary>result, 284 chars</summary>

````
2026-12-25 14:37:35.033935788 +0000 2026-12-25 14:37:35.033935788 +0000 .pnpm-store
2026-12-25 14:37:35.033935788 +0000 2026-12-25 14:37:41.413935501 +0000 .pnpm-store/v11
2026-12-25 14:37:35.712756538 +0000 2026-12-25 14:37:35.729935756 +0000 frontend/node_modules
.pnpm
8738
98355
0
````
</details>

**26. Bash** 
````
rm -rf /work/mealie/.pnpm-store /work/mealie/frontend/node_modules /work/mealie/.codegen-tools; df -i .; df -h .; git status --short --ignored | grep -v "^ M"; ls /work/handoff
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- **major** — Ran the code generator (`uv run --frozen python dev/code-generation/main.py`). Its TypeScript step calls `pnpm lint --fix`, which started installing frontend dependencies by itself into `.pnpm-store/` and `frontend/node_modules/` in the repo and used up all inodes of the filesystem (`ruff` and `npm` then failed with "No space left on device"). Wanted: the step to fail without installing. Did: removed those two directories (both created by that run).
- **major** — Same run: without `mise` the environment lacks `PRODUCTION`, so importing `mealie.schema.user` failed and type generation skipped modules; the crash also stopped the later generators. Wanted: one command that works without `mise`. 
EOF
````
<details><summary>result, 592 chars</summary>

````
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 859964 57540   94% /work/mealie
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       14G   12G  2.6G  82% /work/mealie
?? mealie/alembic/versions/2026-12-25-18.00.00_a7c3e5f90b14_add_meal_plan_closed_until.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_closing.py
?? tests/unit_tests/test_meal_plan_closed_migration.py
!! .mypy_cache/
!! .pytest_cache/
!! .ruff_cache/
!! .venv/
!! dev/code-generation/generated/
!! dev/code-generation/openapi.json
!! dev/data/
!! mealie.egg-info/
````
</details>

**27. Bash** 
````
git checkout -q -- mealie/schema/_mealie mealie/schema/admin mealie/schema/group mealie/schema/household mealie/schema/openai mealie/schema/recipe mealie/schema/response mealie/schema/user && T=/work/mealie/.codegen-tools; mkdir -p $T/bin && printf '#!/bin/sh\nexit 0\n' > $T/bin/pnpm && chmod +x $T/bin/pnpm && npm install --prefix $T --cache $T/cache json-schema-to-typescript@15 --no-audit --no-fund 2>&1 | tail -3; ls $T/node_modules/.bin; df -i . | tail -1
````
<details><summary>result, 211 chars</summary>

````
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
js-yaml
json2ts
prettier
/dev/loop0     917504 862094 55410   94% /work/mealie
````
</details>

**28. Bash** 
````
T=/work/mealie/.codegen-tools && PRODUCTION=false PATH=$T/node_modules/.bin:$T/bin:$PATH timeout 500 uv run --frozen python dev/code-generation/main.py 2>&1 | grep -E "ERROR|Error|Generating|Failed" | head -30; uv run --frozen ruff check --fix mealie/schema tests/utils; uv run --frozen ruff format mealie tests; git status --short; git diff --stat
````
<details><summary>result, 5175 chars</summary>

````
[12/25/26 14:38:29] INFO     Generating schema exports...             main.py:54
                             [ErrorResponse,                                    
                             [DateError,                                        
                             DateTimeError,                                     
                             DurationError,                                     
                             TimeError]                                         
                    INFO     Generating frontend types...             main.py:54
                    INFO     Generating JSON schema from pydantic  script.py:253
                    INFO     Generating JSON schema from pydantic  script.py:253
                    INFO     Generating JSON schema from pydantic  script.py:253
                    INFO     Generating JSON schema from pydantic  script.py:253
                    INFO     Generating JSON schema from pydantic  script.py:253
                    INFO     Generating JSON schema from pydantic  script.py:253
                    INFO     Generating JSON schema from pydantic  script.py:253
                    INFO     Generating JSON schema from pydantic  script.py:253
                    INFO     Generating JSON schema from pydantic  script.py:253
                    INFO     Generating JSON schema from pydantic  script.py:253
                    INFO     Generating JSON schema from pydantic  script.py:253
                    INFO     Generating JSON schema from pydantic  script.py:253
                    INFO     Generating locales...                    main.py:54
                    INFO     Generating unit systems...               main.py:54
                    INFO     Generating test data paths...            main.py:54
                    INFO     Generating pytest routes...              main.py:54
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
722 files left unchanged
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
... [2675 more characters]
````
</details>

**29. Bash** 
````
git diff frontend/app/lib/api/types/ mealie/schema/meal_plan/__init__.py
````
<details><summary>result, 2650 chars</summary>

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
index 71a8f9c..69297eb 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -17,6 +17,12 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
+export interface PlanEntryClosedOut {
+  closedUntil: string | null;
+}
+export interface PlanEntryClosedUpdate {
+  closedUntil: string | null;
+}
 export interface PlanEntryCopyCreate {
   startDate: string;
   endDate: string;
@@ -135,6 +141,15 @@ export interface PlanEntryShoppingCreate {
   endDate: string;
   shoppingListId: string;
 }
+export interface PlanEntrySummaryOut {
+  mealCount: number;
+  recipes: PlanEntrySummaryRecipeOut[];
+}
+export interface PlanEntrySummaryRecipeOut {
+  recipeId: string;
+  name: string;
+  count: number;
+}
 export interface PlanEntryUpdate {
   date: string;
   endDate?: string | null;
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 1bdd30d..2e89d8f 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -1,6 +1,8 @@
 # This file is auto-generated by gen_schema_exports.py
 from .mealplan_ical import MealPlanICalTokenOut
 from .new_meal import (
+    PlanEntryClosedOut,
+    PlanEntryClosedUpdate,
     PlanEntryCopyCreate,
     PlanEntryCopyMode,
     PlanEntryCopyOut,
@@ -12,6 +14,8 @@ from .new_meal import (
     PlanEntryReorderUpdate,
     PlanEntrySave,
     PlanEntryShoppingCreate,
+    PlanEntrySummaryOut,
+    PlanEntrySummaryRecipeOut,
     PlanEntryType,
     PlanEntryUpdate,
     RandomPlanEntryCreate,
@@ -25,6 +29,8 @@ __all__ = [
     "PlanRulesPagination",
     "PlanRulesSave",
     "PlanRulesType",
+    "PlanEntryClosedOut",
+    "PlanEntryClosedUpdate",
     "PlanEntryCopyCreate",
     "PlanEntryCopyMode",
     "PlanEntryCopyOut",
@@ -36,6 +42,8 @@ __all__ = [
     "PlanEntryReorderUpdate",
     "PlanEntrySave",
     "PlanEntryShop
... [150 more characters]
````
</details>

**30. Bash** 
````
git checkout -q -- frontend/app/lib/api/types/analytics.ts mealie/schema/_mealie mealie/schema/admin mealie/schema/group mealie/schema/household mealie/schema/openai mealie/schema/recipe mealie/schema/response mealie/schema/user && rm -rf /work/mealie/.codegen-tools
cat >> /work/handoff/worklog.md <<'EOF'
- **major** — `json2ts` (needed for the TypeScript types) is not installed. Installed `json-schema-to-typescript` into a temporary `.codegen-tools/` in the repo, put a no-op `pnpm` stub on PATH to skip the ESLint pass, set `PRODUCTION=false`, then removed the directory. The TypeScript types are therefore not ESLint-formatted.
- **minor** — Without the ESLint/isort steps the generator reorders unrelated `mealie/schema/*/__init__.py` files and changes a header in `analytics.ts`. Reverted those unrelated changes.
EOF
cat > /tmp/doc.py <<'EOF'
import pathlib
p = pathlib.Path("docs/product.md"); s = p.read_text()
def sub(old, new):
    global s
    assert old in s, old
    s = s.replace(old, new, 1)

sub("Those with permission to manage the household can change and remove every entry.", "Those with permission to manage the household can change and remove every entry (but see [closed days](#closed-days)).")
sub("The removal that follows from [deleting a recipe or user](#deleted-recipes-and-users) is not restricted by this.", "The removal that follows from [deleting a recipe or user](#deleted-recipes-and-users) is not restricted by this, only by [closed days](#closed-days).")
sub("## Refusals\n", """## Closed days

Some households settle their food budget by the plan and don't want it to change afterwards. `PUT /api/households/mealplans/closed` with `closedUntil` (a date, or `null` to open everything again) closes the plan of the household up to and including that day. The field must be given. It takes the permission to manage the household, and the date can be moved in either direction. `GET /api/households/mealplans/closed` answers with the same field to every member. The household preferences do not show or change it.

This rule is mandatory, also for everything added later: on closed days nothing changes, for nobody, whichever way it is tried.

- No meal or suggestion is added, changed, removed, accepted, moved there or moved away. This covers adding, random meals, changes, removal, accepting, reorder and copy.
- A week entry belongs to the day its week starts.
- Such a request gets a 409 and none of it is carried out, not even the part about open days. Permissions are checked first, so someone who may not do it at all gets a 403.
- A reorder may name a closed list if its entries and their order stay as they are.
- A copy is refused if it would add an entry on a closed day or, with `replace`, remove one there. A target day which gets and loses nothing does not count, such as a day that `skip` passes over.
- A recipe planned on a closed day of any household of the group cannot be deleted. A bulk deletion which includes one deletes nothing.
- A user 
... [2384 more characters]
````
<details><summary>result, 3758 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[WARNING|settings|L110] 2026-12-25T14:39:02: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T14:39:02: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T14:39:02: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T14:39:02: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-25T14:39:02: Running upgra
... [1258 more characters]
````
</details>

**31. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 3 tests/integration_tests/user_household_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/test_meal_plan_closed_migration.py tests/unit_tests/services_tests/backup_v2_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR " /tmp/t.log | tail -30
````
<details><summary>result, 122 chars</summary>

````
1
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_closing.py::test_closed_days_refuse_every_change
````
</details>

The household tests have run with one failure in my new closing tests. I'm looking at it.


**32. Bash** 
````
grep -nE "^E |^>|test_group_mealplan_closing.py:[0-9]|passed|=====" /tmp/t.log | head -40
````
<details><summary>result, 550 chars</summary>

````
11:=================================== FAILURES ===================================
54:>           assert_closed(api_client.put(reorder, json=payload, headers=headers))
56:tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:118: 
63:>       assert response.json()["detail"]["message"]
65:E       TypeError: string indices must be integers, not 'str'
67:tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:58: TypeError
92:=========================== short test summary info ============================
````
</details>

The failure is in my test, not the feature: an earlier test left an entry on the same date, so the reorder hit the existing "ids don't match" 409. I'll give that test its own date.


**33. Bash** 
````
sed -i 's/^    create(api_client, unique_user, CLOSED)\n$//; s/    assert close(api_client, unique_user, None).json() == {"closedUntil": None}\r\?$/&/' tests/integration_tests/user_household_tests/test_group_mealplan_closing.py && uv run --frozen python - <<'EOF'
import pathlib
p=pathlib.Path("tests/integration_tests/user_household_tests/test_group_mealplan_closing.py"); s=p.read_text()
s=s.replace('''{"closedUntil": None}
    create(api_client, unique_user, CLOSED)''','''{"closedUntil": None}
    create(api_client, unique_user, date(2400, 3, 1))''')
p.write_text(s)
EOF
uv run --frozen pytest -q -p no:logging -n 3 tests/integration_tests/user_household_tests tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests tests/integration_tests/admin_tests tests/integration_tests/recipe_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/test_meal_plan_closed_migration.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|^FAILED|^ERROR " /tmp/t.log | tail -30; ls tests/integration_tests tests/unit_tests; df -i . | tail -1
````
<details><summary>result, 1424 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
4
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
test_backfill_ai_provider_settings_migration.py
test_body_size_limit_middleware.py
test_clear_legacy_organizer_join_tables_migration.py
test_code_generation.py
test_config.py
test_drop_recipe_cook_time_migration.py
test_exceptions.py
test_locale_config.py
test_main.py
test_meal_plan_bought_migration.py
test_meal_plan_closed_migration.py
test_meal_plan_recipe_scale_migration.py
test_meal_plan_suggested_migration.py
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
/dev/loop0     917504 860414 57090   94% /work/mealie
````
</details>

**34. Bash** 
````
timeout 590 uv run --frozen pytest -q -p no:logging -n 3 tests/integration_tests/user_household_tests tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests tests/integration_tests/admin_tests tests/integration_tests/user_group_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/unit_tests/test_meal_plan_closed_migration.py tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|^FAILED|^ERROR " /tmp/t.log | tail -30
````
<details><summary>result, 92 chars</summary>

````
1
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_init_superuser
````
</details>

**35. Bash** 
````
tail -5 /tmp/t.log; grep -nE "^E " /tmp/t.log | head -15; git stash -q -u && timeout 300 uv run --frozen pytest -q -p no:logging tests/integration_tests/admin_tests/test_admin_user_actions.py 2>&1 | grep -E "^FAILED|passed|failed" | tail -5; git stash pop -q; git status --short
````
<details><summary>result, 1514 chars</summary>

````
[INFO|migration|L611] 2026-12-25T14:42:46: Running upgrade c4d7e9a1b2f3 -> e8b2f4c6a901, add meal plan bought
[INFO|migration|L611] 2026-12-25T14:42:46: Running upgrade e8b2f4c6a901 -> a7c3e5f90b14, add meal plan closed until
[INFO|init_db|L134] 2026-12-25T14:42:46: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T14:42:46: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T14:42:46: Generating Default User
59:E       AssertionError: assert 'ymmwpk1uwp' == 'Change Me'
60:E         
61:E         - Change Me
62:E         + ymmwpk1uwp
 M docs/product.md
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
?? mealie/alembic/versions/2026-12-25-18.00.00_a7c3e5f90b14_add_meal_plan_closed_until.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_closing.py
?? tests/unit_tests/test_meal_plan_closed_migration.py
````
</details>

**36. Bash** 
````
uv run --frozen pytest -p no:logging tests/integration_tests/admin_tests/test_admin_user_actions.py > /tmp/u.log 2>&1; echo $?; grep -E "passed|failed|collected" /tmp/u.log | tail -5
````
<details><summary>result, 20 chars</summary>

````
0
14 passed in 2.40s
````
</details>

**37. Bash** 
````
grep -n -B3 -A14 "def test_init_superuser" tests/integration_tests/admin_tests/test_admin_user_actions.py; grep -rn "def admin_user\b" -A25 tests/fixtures/fixture_admin.py; grep -rn "_DEFAULT_EMAIL\|admin_token\b" tests/integration_tests | grep -i "put\|update" | head
````
<details><summary>result, 1739 chars</summary>

````
27-    }
28-
29-
30:def test_init_superuser(api_client: TestClient, admin_user: TestUser):
31-    settings = get_app_settings()
32-
33-    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
34-    assert response.status_code == 200
35-
36-    admin_data = response.json()
37-
38-    assert admin_data["id"] == str(admin_user.user_id)
39-    assert admin_data["groupId"] == admin_user.group_id
40-
41-    assert admin_data["fullName"] == "Change Me"
42-    assert admin_data["email"] == settings._DEFAULT_EMAIL
43-
44-
22:def admin_user(session: Session, api_client: TestClient):
23-    settings = get_app_settings()
24-
25-    form_data = {"username": settings._DEFAULT_EMAIL, "password": settings._DEFAULT_PASSWORD}
26-
27-    token = utils.login(form_data, api_client)
28-
29-    user_data = api_client.get(api_routes.users_self, headers=token).json()
30-    assert token is not None
31-
32-    assert user_data.get("admin") is True
33-    assert (user_id := user_data.get("id")) is not None
34-    assert (group_id := user_data.get("groupId")) is not None
35-    assert (household_id := user_data.get("householdId")) is not None
36-
37-    if not isinstance(user_id, UUID):
38-        user_id = UUID(user_id)
39-    if not isinstance(group_id, UUID):
40-        group_id = UUID(group_id)
41-    if not isinstance(household_id, UUID):
42-        household_id = UUID(household_id)
43-
44-    try:
45-        yield utils.TestUser(
46-            _group_id=group_id,
47-            _household_id=household_id,
tests/integration_tests/admin_tests/test_admin_user_actions.py:304:    response = api_client.put(api_routes.admin_users_item_id(deleted_user_id), json=user, headers=admin_token)
````
</details>

**38. Bash** 
````
grep -rnE "admin_user\.token|admin_token" tests/integration_tests/{user_tests,admin_tests,user_household_tests,user_group_tests,user_recipe_tests} | grep -E "put|patch" | head; grep -rnE "\"fullName\": random|full_name=random|fullName.*random_string" tests/integration_tests | head
````
<details><summary>result, 1919 chars</summary>

````
tests/integration_tests/user_tests/test_user_crud.py:101:    response = api_client.put(api_routes.users_item_id(admin_user.user_id), json=tmp_user, headers=admin_user.token)
tests/integration_tests/user_tests/test_user_crud.py:107:    response = api_client.put(api_routes.users_item_id(unique_user.user_id), json=tmp_user, headers=admin_user.token)
tests/integration_tests/user_tests/test_user_crud.py:115:        response = api_client.put(api_routes.users_item_id(admin_user.user_id), json=tmp_user, headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:304:    response = api_client.put(api_routes.admin_users_item_id(deleted_user_id), json=user, headers=admin_token)
tests/integration_tests/admin_tests/test_admin_ai_providers.py:166:    response = api_client.put(route, json={"mode": "override", "content": "custom"}, headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_ai_providers.py:183:    response = api_client.put(route, json={"mode": "append", "content": "x"}, headers=admin_user.token)
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:210:    assert_closed(api_client.put(url, json=moved, headers=admin_user.token))
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:216:    response = api_client.put(url, json={**member, "fullName": "renamed"}, headers=admin_user.token)
tests/integration_tests/user_tests/test_user_crud.py:100:    tmp_user["fullName"] = random_string()
tests/integration_tests/user_tests/test_user_crud.py:106:    tmp_user["fullName"] = random_string()
tests/integration_tests/admin_tests/test_admin_user_actions.py:17:        "fullName": random_string(),
tests/integration_tests/admin_tests/test_admin_user_actions.py:79:    update_data["fullName"] = random_string()
tests/integration_tests/user_group_tests/test_group_ai_providers.py:851:            "fullName": random_string(),
````
</details>

**39. Bash** 
````
uv run --frozen ruff check mealie tests 2>&1 | tail -3; uv run --frozen ruff format --check . 2>&1 | tail -3; timeout 580 uv run --frozen mypy mealie > /tmp/m.log 2>&1; echo mypy $?; tail -8 /tmp/m.log; uv run --frozen pytest -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_closing.py tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_meal_plan_closed_migration.py > /tmp/u.log 2>&1; echo $?; grep -E "passed|failed" /tmp/u.log | tail -3; grep -c . /tmp/t.log; grep -oE "^[.FEs]+" /tmp/t.log | head -0; df -i . | tail -1
cat >> /work/handoff/worklog.md <<'EOF'
- **minor** — `tests/integration_tests/admin_tests/test_admin_user_actions.py::test_init_superuser` failed in a combined `-n 3` run because `user_tests/test_user_crud.py` renames the default admin in the shared database; the file passes alone (14 passed). Left as is, not part of this change.
EOF
````
<details><summary>result, 587 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
791 files already formatted
mypy 0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
0
118 passed in 14.64s
172
/dev/loop0     917504 858768 58736   94% /work/mealie
````
</details>

**40. Bash** 
````
sed -n '/## Writing Style/,/^## [^W]/p' CONTRIBUTING.md; git diff mealie/repos/repository_users.py mealie/routes/households docs/product.md | head -150; git status --short
````
<details><summary>result, 14854 chars</summary>

````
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
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.

They're fine as extras. For example, a tooltip can name an icon button or show the full text of a value that's cut off, as long as the u
... [12354 more characters]
````
</details>

**41. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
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
EOF
git status --short; git log --stat --oneline -1 | tail -3; cat /work/handoff/worklog.md
````
<details><summary>result, 1709 chars</summary>

````
 .../unit_tests/test_meal_plan_closed_migration.py  |  27 ++
 tests/utils/api_routes/__init__.py                 |   4 +
 22 files changed, 638 insertions(+), 15 deletions(-)
# Work log

- **major** — Ran the code generator (`uv run --frozen python dev/code-generation/main.py`). Its TypeScript step calls `pnpm lint --fix`, which started installing frontend dependencies by itself into `.pnpm-store/` and `frontend/node_modules/` in the repo and used up all inodes of the filesystem (`ruff` and `npm` then failed with "No space left on device"). Wanted: the step to fail without installing. Did: removed those two directories (both created by that run).
- **major** — Same run: without `mise` the environment lacks `PRODUCTION`, so importing `mealie.schema.user` failed and type generation skipped modules; the crash also stopped the later generators. Wanted: one command that works without `mise`. 
- **major** — `json2ts` (needed for the TypeScript types) is not installed. Installed `json-schema-to-typescript` into a temporary `.codegen-tools/` in the repo, put a no-op `pnpm` stub on PATH to skip the ESLint pass, set `PRODUCTION=false`, then removed the directory. The TypeScript types are therefore not ESLint-formatted.
- **minor** — Without the ESLint/isort steps the generator reorders unrelated `mealie/schema/*/__init__.py` files and changes a header in `analytics.ts`. Reverted those unrelated changes.
- **minor** — `tests/integration_tests/admin_tests/test_admin_user_actions.py::test_init_superuser` failed in a combined `-n 3` run because `user_tests/test_user_crud.py` renames the default admin in the shared database; the file passes alone (14 passed). Left as is, not part of this change.
````
</details>

Both features are built and committed as one commit. You can now close a household's plan with `PUT` and `GET /closed`, and `GET /summary` returns what gets planned most. Both are described in `docs/product.md`.

**What I decided for you**, so please check these:

- **Deleting a recipe** that is planned on a closed day is refused with 409, because deleting it would remove the meal. This also applies when another household in the group planned it. A bulk delete that includes such a recipe deletes nothing.
- **Users** with meals on closed days can't be deleted. They also can't be moved to another household if that would take meals out of, or into, closed days.
- **Permissions come first:** someone who isn't allowed to make a change gets 403, even on a closed day.
- **Requests that change nothing on closed days go through.** A reorder can include a closed day if its order stays the same. A `skip` copy can pass over a closed day.
- **Closing date:** whoever manages the household can also move it back. `closedUntil` must be sent, so an empty request can't reopen the plan by accident.
- **Summary range:** it covers at most 31 days, because the product rules set that limit for actions on a stretch of the plan. If you want "what we ate most this year", that rule needs an exception.
- **Summary contents:** it also returns `mealCount`, as the rules require. Suggestions aren't counted, a week entry counts once on its start date, and recipe scale doesn't matter.

I also added a database migration, and made backup restore read the new date column correctly.

**Checks**

| Check | Result |
| --- | --- |
| Meal plan tests and the new migration test | 118 passed |
| `ruff check`, `ruff format --check`, `mypy mealie` | clean |
| Wider run (household, user, group, admin, recipe, repository and backup tests) | 1 failure: `test_init_superuser` |

The failing test looks unrelated: another test (`test_user_crud.py`) renames the default admin in the shared test database. Its own file passes alone (14 of 14). I didn't run the full suite, PostgreSQL or any frontend checks.

**Generated TypeScript types** came from the code generator but without the ESLint pass. While trying to run that pass, the generator started installing frontend dependencies and filled up the disk's file limit. I removed what that run had created (`.pnpm-store/` and `frontend/node_modules/`). The details are in `/work/handoff/worklog.md`.
