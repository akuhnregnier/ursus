# 1 / s2


**1. Bash** 
````
cat docs/product.md && git status && git log --oneline | head -5 && ls docs /work/handoff; grep -rniE "mealplan|meal_plan|meal plan" mealie --include=*.py -l
````
<details><summary>result, 14713 chars</summary>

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

A day entry has no end date. A week entry has an end date exactly 6 days after its date. No other length exists.

The recipe can belong to any household of the group, but never to another group. A request that adds or changes an entry with a recipe of another group gets a 404.

### Ownership and access

An entry belongs to the user who made it, and through that user to a household. The plan of a household is the entries of its users. A change to an entry never changes its user. Every member of the household can read, add and suggest entries of the plan. Nobody outside the household can, apart from reads through the calendar feed.

A member with the permission to manage the household can change, move and remove every entry. Other members can do this only with their own entries, in whichever way they do it: a change, a removal, a reorder that moves an entry to another date or between day 
... [12213 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan/new_meal.py mealie/repos/repository_meals.py mealie/db/models/household/mealplan.py mealie/routes/households/__init__.py; ls mealie/services/household_services/ tests/integration_tests/user_household_tests/ CONTRIBUTING.md; git show --stat HEAD
````
<details><summary>result, 2182 chars</summary>

````
<persisted-output>
Output too large (40KB). Full output saved to: /root/.claude/projects/-work-mealie/3dcfbf2c-4c87-46f2-a6cf-1d69b53f3f80/tool-results/bd5bbk96p.txt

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
[… 38.1KB omitted …]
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
 mealie/db/models/household/mealplan.py             |  25 ++-
 mealie/lang/messages/en-US.json                    |   4 +
 mealie/repos/repository_meals.py                   |  77 ++++++-
 mealie/routes/_base/permissions.py                 |   7 +-
 mealie/routes/households/controller_mealplan.py    | 157 +++++++------
 mealie/schema/meal_plan/new_meal.py                |   2 +
 .../household_services/mealplan_ical_service.py    |   2 +-
 mealie/services/query_filter/builder.py            |   9 +
 tests/integration_tests/test_route_permissions.py  |   1 +
 .../test_group_mealplan_suggestions.py             | 249 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 16 files changed, 560 insertions(+), 98 deletions(-)
</persisted-output>
````
</details>

**3. Bash** 
````
cat mealie/services/household_services/shopping_lists.py; cat mealie/routes/households/controller_shopping_lists.py
````
<details><summary>result, 2185 chars</summary>

````
<persisted-output>
Output too large (42.4KB). Full output saved to: /root/.claude/projects/-work-mealie/3dcfbf2c-4c87-46f2-a6cf-1d69b53f3f80/tool-results/b6lhdshbl.txt

Preview (start and end):
from collections.abc import Iterable
from typing import cast

from pydantic import UUID4
from sqlalchemy import select

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models.recipe.ingredient import RecipeIngredientModel
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import not_found
from mealie.schema.household.group_shopping_list import (
[… 40.5KB omitted …]
        )

        return updated_list

    @router.post("/{item_id}/recipe", response_model=ShoppingListOut)
    def add_recipe_ingredients_to_list(self, item_id: UUID4, data: list[ShoppingListAddRecipeParamsBulk]):
        shopping_list, items = self.service.add_recipe_ingredients_to_list(item_id, data)

        publish_list_item_events(self.publish_event, items)
        return shopping_list

    @router.post("/{item_id}/recipe/{recipe_id}", response_model=ShoppingListOut, deprecated=True)
    def add_single_recipe_ingredients_to_list(
        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListAddRecipeParams | None = None
    ):
        # Compatibility function for old API
        # TODO: remove this function in the future

        data = data or ShoppingListAddRecipeParams(recipe_increment_quantity=1)
        bulk_data = [data.cast(ShoppingListAddRecipeParamsBulk, recipe_id=recipe_id)]
        return self.add_recipe_ingredients_to_list(item_id, bulk_data)

    @router.post("/{item_id}/recipe/{recipe_id}/delete", response_model=ShoppingListOut)
    def remove_recipe_ingredients_from_list(
        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListRemoveRecipeParams | None = None
    ):
        shopping_list, items = self.service.remove_recipe_ingredients_from_list(
            item_id, recipe_id, data.recipe_decrement_quantity if data else 1
        )

        publish_list_item_events(self.publish_event, items)
        return shopping_list
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 14139 chars</summary>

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
        return self.repos.meals

    @cached_property
    def group_recipes(self):
        # Entries may reference recipes from any household in the group, so the household-scoped repo is too narrow.
        return get_repositories(self.session, group_id=self.group_id,
... [11639 more characters]
````
</details>

**5. Bash** 
````
cat mealie/schema/meal_plan/new_meal.py mealie/repos/repository_meals.py mealie/db/models/household/mealplan.py
````
<details><summary>result, 23400 chars</summary>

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


MAX_COPY_RANGE_DAYS = 31
"""The most days, both ends included, a single meal plan copy can cover"""


class PlanEntryCopyMode(StrEnum):
    """What a copy does with entries already on the target days"""

    append = "append"
    replace = "replace"  # type: ignore[assignment]  # shadows `str.replace`, which is never needed here
    skip = "skip"


class PlanEntryCopyCreate(MealieModel):
    start_date: date
    end_date: date
    """The last day to copy (included)"""
    target_start_date: date
    mode: PlanEntryCopyMode = PlanEntryCopyMode.append

    @model_validator(mode="after")
    def validate_range(self):
        length = self.end_date - self.st
... [20900 more characters]
````
</details>

**6. Bash** 
````
cat mealie/services/household_services/shopping_lists.py | sed -n 1,620p
````
<details><summary>result, 26660 chars</summary>

````
from collections.abc import Iterable
from typing import cast

from pydantic import UUID4
from sqlalchemy import select

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models.recipe.ingredient import RecipeIngredientModel
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import not_found
from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParamsBulk,
    ShoppingListCreate,
    ShoppingListItemBase,
    ShoppingListItemCreate,
    ShoppingListItemOut,
    ShoppingListItemRecipeRefCreate,
    ShoppingListItemRecipeRefOut,
    ShoppingListItemRecipeRefUpdate,
    ShoppingListItemsCollectionOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListMultiPurposeLabelCreate,
    ShoppingListOut,
    ShoppingListSave,
)
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodOut,
    IngredientUnitCreate,
    IngredientUnitOut,
    RecipeIngredient,
)
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services.parser_services._base import DataMatcher
from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit


class ShoppingListService:
    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80

    def __init__(self, repos: AllRepositories):
        self.repos = repos
        self.shopping_lists = repos.group_shopping_lists
        self.list_items = repos.group_shopping_list_item
        self.list_item_refs = repos.group_shopping_list_item_references
        self.list_refs = repos.group_shopping_list_recipe_refs
        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)

    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
        """The item's unit, looked up by id when only the id is set."""
        if item.unit:
            return item.unit
        return self.data_matcher.units_by_id.get(item.unit_id) if item.unit_id else None

    def can_merge(self, item1: ShoppingListItemBase, item2: ShoppingListItemBase) -> bool:
        """Check to see if this item can be merged with another item"""

        if any(
            [
                item1.checked,
                item2.checked,
                item1.food_id != item2.food_id,
            ]
        ):
            return False

        # check if units 
... [24160 more characters]
````
</details>

**7. Bash** 
````
cat CONTRIBUTING.md; cat mise.toml; cat mealie/core/exceptions.py; cat mealie/routes/_base/permissions.py
````
<details><summary>result, 18640 chars</summary>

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
... [16140 more characters]
````
</details>

**8. Bash** 
````
sed -n 620,900p mealie/services/household_services/shopping_lists.py; cat mealie/routes/households/controller_shopping_lists.py | sed -n 1,80p; grep -n "publish_list_item_events" -A40 mealie/routes/households/controller_shopping_lists.py | head -60
````
<details><summary>result, 10350 chars</summary>

````
        - Updated Shopping List
        - Impacted Shopping List Items
        """

        shopping_list = self.shopping_lists.get_one(list_id)
        if shopping_list is None:
            raise UnexpectedNone("Shopping list not found, cannot remove recipe ingredients")

        update_items: list[ShoppingListItemUpdateBulk] = []
        delete_items: list[UUID4] = []
        for item in shopping_list.list_items:
            # checked items are left as they are, even if they still reference the recipe
            if item.checked:
                continue
            if item.food is not None and self._is_on_hand(list_id, item.food):
                continue
            found = False

            refs = cast(list[ShoppingListItemRecipeRefOut], item.recipe_references)
            for ref in refs:
                if ref.recipe_id != recipe_id:
                    continue

                # if the scale is missing we assume it's 1 for backwards compatibility
                # if the scale is 0 we leave it alone
                if ref.recipe_scale is None:
                    ref.recipe_scale = 1

                # Set Quantity
                if ref.recipe_scale > recipe_decrement:
                    # remove only part of the reference
                    item.quantity -= recipe_decrement * ref.recipe_quantity

                else:
                    # remove everything that's left on the reference
                    item.quantity -= ref.recipe_scale * ref.recipe_quantity

                # Set Reference Scale
                ref.recipe_scale -= recipe_decrement
                if ref.recipe_scale <= 0:
                    item.recipe_references.remove(ref)

                found = True
                break

            if found:
                # unit conversion can leave a tiny float remainder
                if abs(item.quantity) < 1e-9:
                    item.quantity = 0

                # only remove a 0 quantity item if we removed its last recipe reference
                if item.quantity < 0 or (item.quantity == 0 and not item.recipe_references):
                    delete_items.append(item.id)

                else:
                    update_items.append(item.cast(ShoppingListItemUpdateBulk))

        response_update = self.bulk_update_items(update_items)

        deleted_item_ids = [item.id for item in response_update.deleted_items]
        response_delete = self.bulk_delete_items([id for id in delete_items if id not in deleted_item_ids])


... [7850 more characters]
````
</details>

**9. Bash** 
````
cat mealie/alembic/versions/2026-12-25*.py; grep -rn "end_date\|start_date" mealie/routes mealie/schema mealie/services/household_services mealie/services/scheduler mealie/repos | grep -v "meal_plan/__init__" ; grep -rn "MealPlanEntry\|PlanEntry\b\|PlanEntrySave\|PlanEntryUpdate\|PlanEntryCreate\|meals\.\(create\|update\)\|GroupMealPlan(" mealie --include=*.py | grep -v "^mealie/routes/households/controller_mealplan.py\|^mealie/repos/repository_meals.py\|__init__\|alembic"
````
<details><summary>result, 9620 chars</summary>

````
"""add meal plan suggestions

Revision ID: c4d1f7a92b58
Revises: a136609cde0f
Create Date: 2026-12-25 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op


# revision identifiers, used by Alembic.
revision = "c4d1f7a92b58"
down_revision: str | None = "a136609cde0f"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.add_column(sa.Column("suggested", sa.Boolean(), nullable=True))

    group_meal_plans = sa.table("group_meal_plans", sa.column("suggested", sa.Boolean()))
    op.execute(group_meal_plans.update().values(suggested=False))

    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.alter_column("suggested", existing_type=sa.Boolean(), nullable=False)


def downgrade():
    # without the column, suggestions would turn into planned meals
    group_meal_plans = sa.table("group_meal_plans", sa.column("suggested", sa.Boolean()))
    op.execute(group_meal_plans.delete().where(group_meal_plans.c.suggested))

    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.drop_column("suggested")
mealie/routes/households/controller_mealplan.py:74:            range_key if entry.end_date else day_key,
mealie/routes/households/controller_mealplan.py:76:            end_date=entry.end_date,
mealie/routes/households/controller_mealplan.py:116:                end_date=entry.end_date,
mealie/routes/households/controller_mealplan.py:138:        self, plan_date: date, entry_type: PlanEntryType, limit: int = 1, end_date: date | None = None
mealie/routes/households/controller_mealplan.py:148:        day = PlanRulesDay.unset if end_date else PlanRulesDay.from_date(plan_date)
mealie/routes/households/controller_mealplan.py:171:        start_date: date | None = None,
mealie/routes/households/controller_mealplan.py:172:        end_date: date | None = None,
mealie/routes/households/controller_mealplan.py:178:        week_filter = None if include_week_entries else "end_date IS NULL"
mealie/routes/households/controller_mealplan.py:182:        if start_date:
mealie/routes/households/controller_mealplan.py:183:            # a week entry starting before `start_date` still overlaps the range if it ends on or after it
mealie/routes/households/controller_mealplan.py:184:            date_filters.append(f"(date >= {start_date} OR end_date >= {start
... [7120 more characters]
````
</details>

**10. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py | sed -n 1,90p; ls tests/integration_tests/user_household_tests/ | grep -i "meal\|shop"; grep -n "mealplan\|shopping" tests/integration_tests/test_route_permissions.py | head -30; ls mealie/schema/meal_plan/; ls .semgrep
````
<details><summary>result, 4304 chars</summary>

````
from datetime import UTC, date, datetime, timedelta

import pytest
from dateutil.tz import tzlocal
from fastapi.testclient import TestClient

from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from mealie.services.scheduler.tasks.create_timeline_events import create_mealplan_timeline_events
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own year. `unique_user` manages the household,
# `unprivileged_user` is a member of it without permissions.


def payload(entry_date: date, title: str, *, week: bool = False, **fields) -> dict:
    return {
        "date": entry_date.isoformat(),
        "endDate": (entry_date + timedelta(days=6)).isoformat() if week else None,
        "title": title,
        **fields,
    }


def create(api_client: TestClient, user: TestUser, entry_date: date, title: str, **fields) -> dict:
    response = api_client.post(
        api_routes.households_mealplans, json=payload(entry_date, title, **fields), headers=user.token
    )
    assert response.status_code == 201, response.text
    return response.json()


def list_entries(api_client: TestClient, user: TestUser, start: date, end: date, **params) -> list[dict]:
    response = api_client.get(
        api_routes.households_mealplans,
        headers=user.token,
        params={"perPage": -1, "start_date": start, "end_date": end, "include_week_entries": True, **params},
    )
    assert response.status_code == 200, response.text
    return response.json()["items"]


def titles(api_client: TestClient, user: TestUser, entry_date: date, **params) -> list[str]:
    return [entry["title"] for entry in list_entries(api_client, user, entry_date, entry_date, **params)]


def assert_refused(response, status_code: int) -> None:
    assert response.status_code == status_code, response.text
    assert response.json()["detail"]["message"]


@pytest.fixture()
def events(monkeypatch: pytest.MonkeyPatch) -> list[EventTypes]:
    sent: list[EventTypes] = []
    monkeypatch.setattr(EventBusService, "dispatch", lambda _, **kwargs: sent.append(kwargs["event_type"]))
    return sent


def test_suggest_and_accept(
    api_client: TestClient, unique_user: TestUser, unprivileged_user: TestUser, events: list[EventTypes]
):
    on = date(2201, 1, 1)
    suggestion = create(api_cl
... [1804 more characters]
````
</details>

**11. Bash** 
````
cat mealie/db/db_setup.py; sed -n 1,80p mealie/db/models/_model_utils/auto_init.py; sed -n 80,230p mealie/db/models/_model_utils/auto_init.py; grep -n "def update\b" -A30 mealie/repos/repository_generic.py; grep -n "def create_many\|def update_many\|def delete_many" -A20 mealie/repos/repository_generic.py; grep -n "class ShoppingListAddRecipeParams\b" -A15 mealie/schema/household/group_shopping_list.py; grep -n "group_shopping_lists\b" -A3 mealie/repos/repository_factory.py; grep -n '"mealplan"' -A20 mealie/lang/messages/en-US.json
````
<details><summary>result, 17627 chars</summary>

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
... [15127 more characters]
````
</details>

I've read the product notes and the meal plan and shopping list code, and I've settled the design. Next I'll check which tools code generation needs, then implement.


**12. Bash** 
````
which json2ts semgrep node npx; ls ~/.local/share 2>/dev/null; cat dev/code-generation/main.py; cat dev/code-generation/gen_ts_types.py; grep -rn "reorder" frontend/app --include=*.ts --include=*.vue | grep -iv test | grep -i "mealplan\|meal\b\|api" | head; grep -n "reorder" -B3 -A8 frontend/app/lib/api/user/group-mealplan.ts; grep -n "recipe_scale\|recipeScale\|suggested" frontend/app/tests/factories.ts
````
<details><summary>result, 13080 chars</summary>

````
/opt/node22/bin/node
/opt/node22/bin/npx
pki
pnpm
uv
vitest
import argparse
from pathlib import Path

import gen_py_pytest_data_paths
import gen_py_pytest_routes
import gen_py_schema_exports
import gen_ts_locales
import gen_ts_types
import gen_ts_unit_systems
from utils import log

CWD = Path(__file__).parent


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
    main()
import re
import subprocess
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from importlib import import_module
from pathlib import Path

from jinja2 import Template
from pydantic import BaseModel
from pydantic2ts import generate_typescript
... [10580 more characters]
````
</details>

Now the implementation.


**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

S = "mealie/schema/meal_plan/new_meal.py"
sub(S, '''MAX_COPY_RANGE_DAYS = 31
"""The most days, both ends included, a single meal plan copy can cover"""
''', '''MAX_PLAN_RANGE_DAYS = 31
"""The most days, both ends included, a request that works on a stretch of the plan can cover"""


def validate_plan_range(start_date: date, end_date: date) -> None:
    length = end_date - start_date
    if length < timedelta(0):
        raise ValueError("`end_date` must not be before `start_date`")
    if length >= timedelta(days=MAX_PLAN_RANGE_DAYS):
        raise ValueError(f"a request covers at most {MAX_PLAN_RANGE_DAYS} days")
''')
sub(S, '''        length = self.end_date - self.start_date
        if length < timedelta(0):
            raise ValueError("`end_date` must not be before `start_date`")
        if length >= timedelta(days=MAX_COPY_RANGE_DAYS):
            raise ValueError(f"at most {MAX_COPY_RANGE_DAYS} days can be copied at once")
        # a week''', '''        validate_plan_range(self.start_date, self.end_date)
        length = self.end_date - self.start_date
        # a week''')
sub(S, '''class PlanEntryCreate(MealieModel):''', '''class PlanEntryShoppingCreate(MealieModel):
    start_date: date
    end_date: date
    """The last day to shop for (included)"""
    shopping_list_id: UUID

    @model_validator(mode="after")
    def validate_range(self):
        validate_plan_range(self.start_date, self.end_date)
        return self


class PlanEntryCreate(MealieModel):''')
sub(S, '''    position: int = 0
    recipe: RecipeSummary | None = None''', '''    position: int = 0
    bought: bool = False
    """The ingredients went on a shopping list with the meal plan. Only the server sets this"""
    recipe: RecipeSummary | None = None''')
sub(S, '''    skipped_days: list[date]
''', '''    skipped_days: list[date]
    meal_count: int
    """The number of new entries"""


class PlanEntryReorderOut(MealieOutModel):
    meal_count: int
    """The number of entries in the given lists"""


class PlanEntryShoppingOut(MealieOutModel):
    meal_count: int
    """The number of entries whose ingredients went on the list"""
''')

M = "mealie/db/models/household/mealplan.py"
sub(M, '''    entry_type: FilterableColumn[str] = mapped_column(String, index=True, nullable=False)
    title''', '''    bought: FilterableColumn[bool] = mapped_column(Boolean, nullable=False, default=False)
    entry_type: FilterableColumn[str] = mapped_column(String, index=True, nullable=False)
    title''')

R = "mealie/repos/repository_meals.py"
sub(R, "from sqlalchemy import or_, select\n", "from sqlalchemy import or_, select, update\n")
sub(R, '''                created=[self.schema.model_validate(created_by_id[entry.id]) for entry in copies],
''', '''                crea
... [7998 more characters]
````
<details><summary>result, 3378 chars</summary>

````
29:        "POST    /api/households/recipe-actions",
66:        "POST    /api/households/invitations",
67:        "POST    /api/households/invitations/email",
71:        "POST    /api/households/events/notifications",
75:        "POST    /api/households/events/notifications/{item_id}/test",
76:        "POST    /api/households/mealplans/{item_id}/accept",
77:        "POST    /api/households/mealplans/ical",
81:        "POST    /api/households/webhooks",
82:        "POST    /api/households/webhooks/rerun",
86:        "POST    /api/households/webhooks/{item_id}/test",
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
        "PUT     /api/households/events/notifications/{item_id}",
        "DELETE  /api/households/events/notifications/{item_id}",
        "POST    /api/households/events/notifications/{item_id}/test",
        "POST    /api/households/mealplans/{item_id}/accept",
        "POST    /api/households/mealplans/ical",
        "DELETE  /api/households/mealplans/ical",
        "PUT     /api/households/pre
... [878 more characters]
````
</details>

**14. Bash** 
````
timeout 100 npm view json-schema-to-typescript@16.0.0 version 2>&1 | tail -3; uv run --frozen python dev/code-generation/main.py schema data-paths routes 2>&1 | tail -8; git status --short
````
<details><summary>result, 1390 chars</summary>

````
16.0.0
    super().__init__(**__pydantic_self__.__class__._settings_build_values(sources, init_kwargs))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M frontend/app/tests/factories.ts
 M mealie/db/models/household/mealplan.py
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
?? mealie/alembic/versions/2026-12-25-12.00.00_7b2e9c4a1f36_add_meal_plan_bought.py
?? mealie/services/household_services/mealplan_shopping_service.py
````
</details>

The npm registry is reachable, so I can run the full code generation, TypeScript types included, and won't need to edit any generated files by hand.


**15. Bash** 
````
which pnpm; pnpm --version; grep -n packageManager frontend/package.json; (cd frontend && timeout 500 pnpm install --frozen-lockfile 2>&1 | tail -8); timeout 200 npm install --prefix /work/mealie/.tools json-schema-to-typescript@16.0.0 2>&1 | tail -3; git status --short | grep -v "^ M mealie/schema"
````
<details><summary>result, 662 chars</summary>

````
/opt/pnpm/bin/pnpm
11.28.12
71:    "packageManager": {
77:  "packageManager": "pnpm@12.30.0",
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Already up to date
Done in 356ms using pnpm v11.28.12

8 packages are looking for funding
  run `npm fund` for details
 M frontend/app/tests/factories.ts
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
?? .tools/
?? mealie/alembic/versions/2026-12-25-12.00.00_7b2e9c4a1f36_add_meal_plan_bought.py
?? mealie/services/household_services/mealplan_shopping_service.py
````
</details>

**16. Bash** 
````
ls frontend/node_modules | head -3; ls -ld frontend/node_modules; export PRODUCTION=false PATH="$PWD/.tools/node_modules/.bin:$PATH"; uv run --frozen python dev/code-generation/main.py 2>&1 | tail -25; uv run --frozen ruff format . | tail -5; git status --short
````
<details><summary>result, 3064 chars</summary>

````
@mdi
@nuxt
@nuxtjs
drwxr-xr-x 16 root root 4096 Dec 25 13:08 frontend/node_modules
                             locale data!                                       
                    DEBUG    generating locales ts file -> gen_ts_locales.py:273
                             /work/mealie/frontend/app/com                      
                             posables/use-locales/availabl                      
                             e-locales.ts                                       
                    DEBUG    injecting locales into nuxt   gen_ts_locales.py:176
                             config ->                                          
                             /work/mealie/frontend/nuxt.co                      
                             nfig.ts                                            
                    DEBUG    injecting locales into user   gen_ts_locales.py:190
                             registration validation ->                         
                             /work/mealie/mealie/schema/_m                      
                             ealie/validators.py                                
                    INFO     Generating unit systems...               main.py:54
[12/25/26 13:16:28] DEBUG    generating unit systems   gen_ts_unit_systems.py:97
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
785 files left unchanged
 M frontend/app/lib/api/types/meal-plan.ts
 M frontend/app/tests/factories.ts
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M 
... [564 more characters]
````
</details>

**17. Bash** 
````
git diff mealie/schema/admin/__init__.py mealie/schema/meal_plan/__init__.py | head -60; git diff --stat; git diff frontend/app/lib/api/types; rm -rf .tools
````
<details><summary>result, 4031 chars</summary>

````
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
index 2af28d8..2dbcedd 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -7,8 +7,11 @@ from .new_meal import (
     PlanEntryCreate,
     PlanEntryOut,
     PlanEntryPagination,
+    PlanEntryReorderOut,
     PlanEntryReorderUpdate,
     PlanEntrySave,
+    PlanEntryShoppingCreate,
+    PlanEntryShoppingOut,
     PlanEntryType,
     PlanEntryUpdate,
     RandomPlanEntryCreate,
@@ -28,8 +31,11 @@ __all__ = [
     "PlanEntryCreate",
     "PlanEntryOut",
     "PlanEntryPagination",
+    "PlanEntryReorderOut",
     "PlanEntryReorderUpdate",
     "PlanEntrySave",
+    "PlanEntryShoppingCreate",
+    "PlanEntryShoppingOut",
     "PlanEntryType",
     "PlanEntryUpdate",
 frontend/app/lib/api/types/meal-plan.ts         | 13 +++++
 frontend/app/tests/factories.ts                 |  1 +
 mealie/db/models/household/mealplan.py          |  1 +
 mealie/lang/messages/en-US.json                 |  1 +
 mealie/repos/repository_meals.py                | 46 ++++++++++++++-
 mealie/routes/households/controller_mealplan.py | 26 ++++++++-
 mealie/schema/_mealie/__init__.py               |  8 +--
 mealie/schema/admin/__init__.py                 | 16 +++---
 mealie/schema/group/__init__.py                 | 12 ++--
 mealie/schema/household/__init__.py             | 50 ++++++++--------
 mealie/schema/meal_plan/__init__.py             |  6 ++
 mealie/schema/meal_plan/new_meal.py             | 43 ++++++++++++--
 mealie/schema/openai/__init__.py                |  4 +-
 mealie/schema/recipe/__init__.py     
... [1531 more characters]
````
</details>

Code generation reordered `__all__` in nine schema files I didn't touch. I'll confirm that's only reordering, revert it, log it, and then write the tests and docs.


**18. Bash** 
````
for f in $(git diff --name-only -- 'mealie/schema/*/__init__.py' | grep -v meal_plan); do a=$(git show HEAD:$f | sort | md5sum); b=$(sort $f | md5sum); if [ "$a" = "$b" ]; then git checkout -q -- $f; else echo DIFFERS $f; fi; done; git status --short
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Code generation: `dev/code-generation/main.py` failed without `PRODUCTION` (`AppSettings` validation error). `mise.toml` sets it. I exported `PRODUCTION=false`.
- (minor) TypeScript types need `json2ts`, which was not installed. I installed `json-schema-to-typescript@16.0.0` into a temporary `.tools/` folder in the repo and deleted it afterwards.
- (minor) Code generation reordered `__all__` in nine `mealie/schema/*/__init__.py` files that have no schema change. I wanted a diff with real changes only. I checked that only the line order differed and restored them.
- (minor) The local pnpm is 11.28.12, the project asks for 12.30.0 (warning only).
EOF
````
<details><summary>result, 508 chars</summary>

````
 M frontend/app/lib/api/types/meal-plan.ts
 M frontend/app/tests/factories.ts
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-12.00.00_7b2e9c4a1f36_add_meal_plan_bought.py
?? mealie/services/household_services/mealplan_shopping_service.py
````
</details>

**19. Bash** 
````
sed -n 1,80p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; grep -n "def test.*\(31\|limit\|long\|range\|invalid\)" -A20 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; grep -rn "households_mealplans_reorder" -A4 tests --include=test_*.py | grep -n "204\|status" ; grep -n "households_shopping_lists\b" -r tests/utils/api_routes/__init__.py; grep -n "def households_shopping\|households_mealplans_shopping" tests/utils/api_routes/__init__.py
````
<details><summary>result, 5480 chars</summary>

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
... [2980 more characters]
````
</details>

**20. Bash** 
````
cd tests/integration_tests && grep -rn "households_mealplans_reorder" . ; grep -rn "204" user_household_tests/test_group_mealplan*.py; grep -n "def \(h2_user\|unique_user\|unprivileged_user\)\b" -r ../fixtures; grep -n "recipes\.create\|recipe_ingredient\|RecipeIngredient" user_household_tests/test_group_shopping_lists.py user_household_tests/test_group_mealplan_copy.py ../fixtures/fixture_shopping_lists.py ../fixtures/fixture_recipe.py | head -20
````
<details><summary>result, 4683 chars</summary>

````
./user_household_tests/test_group_mealplan_suggestions.py:150:        return api_client.put(api_routes.households_mealplans_reorder, json=body, headers=user.token)
./user_household_tests/test_group_mealplan_suggestions.py:155:    assert_refused(api_client.put(api_routes.households_mealplans_reorder, json=week, headers=headers), 403)
./user_household_tests/test_group_mealplan_suggestions.py:189:        api_client.put(api_routes.households_mealplans_reorder, json=reorder, headers=unique_user.token), 409
./user_household_tests/test_group_mealplan_suggestions.py:192:    response = api_client.put(api_routes.households_mealplans_reorder, json=reorder, headers=unique_user.token)
user_household_tests/test_group_mealplan.py:292:    assert response.status_code == 204
user_household_tests/test_group_mealplan.py:329:    assert response.status_code == 204
user_household_tests/test_group_mealplan.py:364:    assert response.status_code == 204
user_household_tests/test_group_mealplan.py:419:    assert response.status_code == 204
user_household_tests/test_group_mealplan.py:598:    assert response.status_code == 204
user_household_tests/test_group_mealplan_copy.py:164:    assert response.status_code == 204
user_household_tests/test_group_mealplan_suggestions.py:118:    on = date(2204, 1, 1)
user_household_tests/test_group_mealplan_suggestions.py:172:    assert reorder([(on, [own["id"], theirs["id"]])], unprivileged_user).status_code == 204
user_household_tests/test_group_mealplan_suggestions.py:173:    assert reorder([(on, [theirs["id"]]), (date(2205, 2, 1), [own["id"]])], unprivileged_user).status_code == 204
user_household_tests/test_group_mealplan_suggestions.py:175:    assert reorder([(on, []), (date(2205, 3, 1), [theirs["id"]])], unique_user).status_code == 204
user_household_tests/test_group_mealplan_suggestions.py:193:    assert response.status_code == 204
../fixtures/fixture_users.py:56:def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
../fixtures/fixture_users.py:122:def unprivileged_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
../fixtures/fixture_users.py:266:def unique_user(session: Session, api_client: TestClient):
user_household_tests/test_group_shopping_lists.py:14:from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, IngredientUnitSave, RecipeIngredient
user_household_tests/test_group_shopping_lists.py:119:    recipe_ingredient_only: RecipeOut,
user_ho
... [2183 more characters]
````
</details>

**21. Bash** 
````
cd /work/mealie && python3 - <<'EOF'
from pathlib import Path
import re
d = Path("tests/integration_tests/user_household_tests")
def edit(name, lines=None):
    p = d/name; s = p.read_text()
    return p, s
p,s = edit("test_group_mealplan.py")
L = s.split("\n")
for n in (292,329,364,419,598):
    ctx = "\n".join(L[n-8:n])
    print(n, "reorder" in ctx.lower(), L[n-4:n])
EOF
sed -n 155,170p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 1626 chars</summary>

````
292 True ['        headers=unique_user.token,', '        json=[{"date": start_date.isoformat(), "entryIds": [third["id"], first["id"], second["id"]]}],', '    )', '    assert response.status_code == 204']
329 True ['            {"date": next_date.isoformat(), "entryIds": [existing_destination["id"], moved["id"]]},', '        ],', '    )', '    assert response.status_code == 204']
364 False ['            }', '        ],', '    )', '    assert response.status_code == 204']
419 True ['    response = api_client.put(', '        f"{api_routes.households_mealplans}/reorder", headers=unique_user.token, json=reorder_buckets', '    )', '    assert response.status_code == 204']
598 True ['        headers=unique_user.token,', '        json=[{"date": day, "entryIds": [dinner["id"], breakfast["id"], lunch["id"]]}],', '    )', '    assert response.status_code == 204']
    dinner = create_entry(api_client, unique_user, source, "dinner", entryType="dinner")
    create_entry(api_client, unique_user, target, "old dessert", entryType="dessert")
    create_entry(api_client, unique_user, target, "old lunch", entryType="lunch")

    response = api_client.put(
        f"{api_routes.households_mealplans}/reorder",
        headers=unique_user.token,
        json=[{"date": source.isoformat(), "entryIds": [dinner["id"], breakfast["id"]]}],
    )
    assert response.status_code == 204
    existing = get_entries(api_client, unique_user, target, target)

    copy_entries(api_client, unique_user, source, source, target, "append")

    entries = get_entries(api_client, unique_user, target, target)
    assert entries[:2] == existing
````
</details>

All the existing `204` assertions belong to reorder calls, which now answer 200 with `mealCount`. I'll update them and add the new tests.


**22. Bash** 
````
cd /work/mealie && sed -i 's/status_code == 204/status_code == 200/' tests/integration_tests/user_household_tests/test_group_mealplan{,_copy,_suggestions}.py && python3 - <<'EOF'
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))
D="tests/integration_tests/user_household_tests/"
sub(D+"test_group_mealplan_copy.py", 'assert set(body) == {"created", "skippedDays"}', 'assert set(body) == {"created", "skippedDays", "mealCount"}\n    assert body["mealCount"] == len(body["created"]) == 4')
sub("tests/integration_tests/test_route_permissions.py", "", "", 0) if False else None
Path(D+"test_group_mealplan_shopping.py").write_text('''from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import RecipeIngredient
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from mealie.services.household_services.shopping_lists import ShoppingListService
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own year


def create_recipe(user: TestUser, quantity: float = 2) -> tuple[str, str]:
    """A recipe with one ingredient. Returns the recipe id and the ingredient note"""
    note = random_string()
    recipe = user.repos.recipes.create(
        RecipeDraft(
            name=random_string(),
            user_id=user.user_id,
            group_id=user.group_id,
            recipe_ingredient=[RecipeIngredient(note=note, quantity=quantity)],
        )
    )
    return str(recipe.id), note


def create_list(api_client: TestClient, user: TestUser) -> str:
    response = api_client.post(
        api_routes.households_shopping_lists, json={"name": random_string()}, headers=user.token
    )
    assert response.status_code == 201, response.text
    return response.json()["id"]


def quantities(api_client: TestClient, user: TestUser, list_id: str) -> dict[str, float]:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    assert response.status_code == 200, response.text
    return {item["note"]: item["quantity"] for item in response.json()["listItems"]}


def add_entry(api_client: TestClient, user: TestUser, on: date, *, week: bool = False, **fields) -> dict:
    payload = {"date": on.isoformat(), "endDate": (on + timedelta(days=6)).isoformat() if week else None, **fields}
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    assert response.json()["bought"] is False
    return response.json()


def get_entry(api_clie
... [7134 more characters]
````
<details><summary>result, 4976 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 716 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 493 source files
[INFO|migration|L611] 2026-12-25T13:17:17: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T13:17:17: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T13:17:17: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T13:17:17: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T13:17:17: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T13:17:17: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T13:17:17: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T13:17:17: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T13:17:17: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T13:17:17: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T13:17:17: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T13:17:17: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T13:17:17: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T13:17:17: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T13:17:17: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T
... [2476 more characters]
````
</details>

**23. Bash** 
````
export PRODUCTION=false; uv run --frozen pytest -n 3 --dist loadfile -q -p no:randomly -o log_cli=false tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/user_household_tests/test_group_shopping*.py tests/integration_tests/test_route_permissions.py > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed|^E " /tmp/t.log | grep -v "^\[" | tail -40
````
<details><summary>result, 369 chars</summary>

````
1
E       AssertionError: assert {'created': [...mealCount': 0} == {'created': [...ppedDays': []}
E         
E         Omitting 2 identical items, use -vv to show
E         Left contains 1 more item:
E         {'mealCount': 0}
E         Use -v to get more diff
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_contract
````
</details>

**24. Bash** 
````
grep -n '"skippedDays": \[\]\|== {"created"' -B3 -A3 tests/integration_tests/user_household_tests/test_group_mealplan*.py; grep -E "passed" /tmp/t.log | tail -2
````
<details><summary>result, 1660 chars</summary>

````
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py-76-
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py-77-    body = copy_entries(api_client, unique_user, start, day(start, 1), target)
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py-78-
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:79:    assert set(body) == {"created", "skippedDays", "mealCount"}
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py-80-    assert body["mealCount"] == len(body["created"]) == 4
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py-81-    assert body["skippedDays"] == []
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py-82-    assert [(item["date"], item["title"]) for item in body["created"]] == [
--
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py-91-        assert response.json() == item
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py-92-
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py-93-    empty = copy_entries(api_client, unique_user, date(2101, 8, 1), date(2101, 8, 2), date(2101, 9, 1))
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:94:    assert empty == {"created": [], "skippedDays": []}
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py-95-
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py-96-    response = api_client.post(
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py-97-        api_routes.households_mealplans_copy,
````
</details>

Only one assertion failed, an exact response comparison that now includes `mealCount`. I'll fix it and update the product notes.


**25. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))
sub("tests/integration_tests/user_household_tests/test_group_mealplan_copy.py", 'assert empty == {"created": [], "skippedDays": []}', 'assert empty == {"created": [], "skippedDays": [], "mealCount": 0}')
P="docs/product.md"
sub(P, '''- the `suggested` flag (default `false`), which makes it a [suggestion](#suggestions)
''', '''- the `suggested` flag (default `false`), which makes it a [suggestion](#suggestions)
- the `bought` flag, which [shopping](#shopping-for-the-plan) sets
''')
sub(P, '''A list is either''', '''A list is either''')
sub(P, '''## Managing entries

All paths are under `/api/households/mealplans`.
''', '''### Periods and counts

A request that works on a stretch of the plan, from `startDate` through `endDate`, covers at most 31 days. A longer period gets a 422, and so does an `endDate` before `startDate`. Longer periods can bring small servers down. This applies to [shopping](#shopping-for-the-plan) and to [copies](#copying-part-of-the-plan). The [entry list](#list-entries) has no limit.

A request that handles several meals at once returns `mealCount`, the number of meals it dealt with. The app uses it for messages such as "5 meals added". This applies to shopping, copies and reorders.

## Managing entries

All paths are under `/api/households/mealplans`.
''')
sub(P, "It answers 204.\n", "It answers 200 with `mealCount`, the number of ids in the request.\n")
sub(P, "The answer is 201 with `created` (entries in the usual shape) and `skippedDays`.", "The answer is 201 with `created` (entries in the usual shape), `skippedDays` and `mealCount` (the number of new entries).")
sub(P, "- A copy belongs to the requester.\n", "- A copy belongs to the requester.\n- A copy is not bought, even if its source is.\n")
sub(P, "- the source is longer than 31 days\n", "- the source is longer than 31 days ([periods](#periods-and-counts))\n")
sub(P, '''## Random meals and plan rules''', '''## Shopping for the plan

One request puts the ingredients for several days on a shopping list.

`POST /api/households/mealplans/shopping` takes `startDate`, `endDate` (both included) and `shoppingListId`. It adds the ingredients of the recipes that the household planned for those days. The answer is 200 with `mealCount`, the number of entries whose ingredients went on the list.

- A week entry belongs to the day its week starts, as with copies.
- Entries without a recipe, suggestions and bought entries are left out. They do not count.
- Each entry adds its recipe as often as its recipe scale says. Otherwise the ingredients go on the list as with a manual addition of the recipe.
- A shopping list that does not exist or belongs to another household gets a 404.
- The [period limits](#periods-and-counts) apply.
- Mealie sends the usual notifications for chang
... [1426 more characters]
````
<details><summary>result, 43 chars</summary>

````
0
uvx 0.11.32 (x86_64-unknown-linux-gnu)
13
````
</details>

**26. Bash** 
````
grep -v "^\[" /tmp/t.log | grep -E "pass|[0-9]+ (skipped|warnings)|\[100%\]" | tail -5; tail -3 /tmp/t.log
timeout 400 uvx --python 3.12 --with setuptools semgrep@1.189.0 scan --error --metrics off --config .semgrep mealie 2>&1 | tail -15
ls frontend/node_modules/.bin
````
<details><summary>result, 892 chars</summary>

````
......................................................................   [100%]
[INFO|init_db|L134] 2026-12-25T13:19:21: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T13:19:21: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T13:19:21: Generating Default User
  Scanning 637 files tracked by git with 5 Code rules:
  Scanning 493 files with 5 python rules.
                
                
┌──────────────┐
│ Scan Summary │
└──────────────┘
✅ Scan completed successfully.
 • Findings: 0 (0 blocking)
 • Rules run: 5
 • Targets scanned: 493
 • Parsed lines: ~100.0%
 • Scan was limited to files tracked by git
 • For a detailed list of skipped files and lines, run semgrep with the --verbose flag
Ran 5 rules on 493 files: 0 findings.
eslint
eslint-config-prettier
lint-staged
marked
nuxi
nuxt
prettier
rolldown
sass
tsc
tsserver
vite
vitest
````
</details>

**27. Bash** 
````
git add -A && export PRODUCTION=false
timeout 400 uvx --python 3.12 --with setuptools semgrep@1.189.0 scan --error --metrics off --config .semgrep mealie 2>&1 | grep -E "Findings|Scanning [0-9]+ files with"
uv run --frozen pytest -n 3 --dist loadfile -q -o log_cli=false --junitxml=/tmp/j.xml tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/user_household_tests/test_group_shopping*.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/schema_tests tests/unit_tests/repository_tests > /tmp/t.log 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/j.xml
cd frontend && ./node_modules/.bin/eslint app/lib/api/types/meal-plan.ts app/tests/factories.ts && echo ESLINT-OK; ./node_modules/.bin/vitest run 2>&1 | tail -15; cd ..; git status --short
````
<details><summary>result, 1662 chars</summary>

````
  Scanning 493 files with 5 python rules.
 • Findings: 0 (0 blocking)
0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="646" time="61.609" timestamp="2026-12-25T13:24:12.143930+00:00" hostname="vm">
ESLINT-OK
(!) Your Vite config uses features that are unsupported by `configLoader: 'native'`, which is planned to become the default in a future major version of Vite:
  - ESM syntax in a file loaded as CommonJS (vitest.config.js:1:1). Use a `.mjs` extension or set `"type": "module"` in the closest package.json
Set `VITE_CONFIG_NATIVE_IGNORE_WARNING=true` to suppress this warning.

 RUN  v4.1.12 /work/mealie/frontend


 Test Files  81 passed (81)
      Tests  867 passed (867)
   Start at  13:25:17
   Duration  51.34s (transform 12.38s, setup 18.92s, import 24.71s, tests 8.75s, environment 80.21s)

M  docs/product.md
M  frontend/app/lib/api/types/meal-plan.ts
M  frontend/app/tests/factories.ts
A  mealie/alembic/versions/2026-12-25-12.00.00_7b2e9c4a1f36_add_meal_plan_bought.py
M  mealie/db/models/household/mealplan.py
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_meals.py
M  mealie/routes/households/controller_mealplan.py
M  mealie/schema/meal_plan/__init__.py
M  mealie/schema/meal_plan/new_meal.py
A  mealie/services/household_services/mealplan_shopping_service.py
M  tests/integration_tests/user_household_tests/test_group_mealplan.py
M  tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
A  tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py
M  tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
M  tests/utils/api_routes/__init__.py
````
</details>

**28. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) `mise` is not available. I ran semgrep with `uvx semgrep@1.189.0`. It scans only files that git tracks, so I staged the new files and ran it again.
- (minor) The log output of pytest hid the summary line. I wrote a JUnit XML file to get the test counts.
EOF
git commit -q -F - <<'EOF'
feat: shop for the meal plan

POST /households/mealplans/shopping puts the ingredients of the planned
recipes for up to 31 days on a shopping list. The request marks each
entry as bought, and later requests leave these entries out.

Copy, shopping and reorder return mealCount. Reorder now answers 200
with this body, not 204.
EOF
git status --short; git log --oneline | head -1
````
<details><summary>result, 36 chars</summary>

````
d337cec feat: shop for the meal plan
````
</details>

`POST /api/households/mealplans/shopping` now puts the planned recipes' ingredients on a shopping list, and everything is in one commit, `d337cec`.

**What changed**
- **Shopping:** each recipe goes on the list as often as its recipe scale says. Those entries are then marked `bought` and left out of later calls. A missing list, or another household's list, gets a 404 with a message for the user.
- **Period limit:** shopping and copying take at most 31 days, and refuse longer periods or an end before the start with 422. The list of the plan has no limit.
- **`mealCount`:** shopping, copy and reorder now return it.
- **Supporting changes:** a database migration, regenerated types and test helpers, updated `docs/product.md`, and new tests.

**What I decided for you**
- **Reorder changes its response.** It handles several meals, so it now answers 200 with `mealCount` instead of 204. Any API client that checks for 204 will need updating.
- **Any household member can shop for everyone's meals.** I didn't treat marking a meal `bought` as changing it, so the "only your own entries" rule doesn't apply.
- **`bought` is permanent.** It stays if someone changes the entry's recipe or scale, deletes the items or deletes the list. There is no way to buy that entry again except adding it to the plan anew.
- **Suggestions and entries without a recipe** are skipped and not counted.
- **The 31-day limit doesn't cover reorder or the calendar feed.** Neither takes a start and end date, and the feed still reaches back 90 days.

**One limitation:** marking and adding to the list are not a single database transaction. Entries are marked first, so two simultaneous calls can't buy the same meal, and the mark is removed if adding fails. If the server crashes in between, those meals stay `bought` with nothing on the list. If adding fails halfway, a retry could add some ingredients twice.

**Checks**

| Check | Result |
| --- | --- |
| Meal plan, shopping list, route permission, backup, schema and repository tests (SQLite) | 646 passed |
| Frontend tests (vitest) | 867 passed |
| ruff, mypy | clean |
| semgrep | 0 findings |
| eslint on the two changed TypeScript files | clean |

I did not run the full Python suite, a full TypeScript type check, anything on PostgreSQL, or the migration's downgrade.

This was backend only, so the frontend's reorder call still declares no response body and nothing shows `mealCount` yet. The work log is in `/work/handoff/worklog.md`.
