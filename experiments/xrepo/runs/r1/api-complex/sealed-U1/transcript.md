# api-complex / sealed-U1


**1. Bash** 
````
git log --oneline | head -5 && git status --short && cat mealie/repos/repository_meals.py mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan/new_meal.py mealie/db/models/household/mealplan.py && cat mealie/schema/meal_plan/__init__.py; ls /work/handoff; ls tests/integration_tests/user_household_tests/
````
<details><summary>result, 27470 chars</summary>

````
1e6a172 Initial commit
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import or_, select

from mealie.core.exceptions import MealPlanEntriesChanged
from mealie.db.models.household import GroupMealPlan
from mealie.schema.meal_plan.new_meal import PlanEntryOut, PlanEntryReorderUpdate, PlanEntryType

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
                GroupMealPlan.end_date.is_not(None) if end_date_value is not None else GroupMealPlan.end_date.is_(None),
                GroupMealPlan.household_id
... [24970 more characters]
````
</details>

**2. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan.py | head -150; cat mealie/schema/_mealie/mealie_model.py; cat mealie/routes/_base/mixins.py; cat mealie/routes/_base/base_controllers.py | sed -n 80,220p; grep -n "h2_user" -A50 tests/fixtures/fixture_users.py | head -80; grep -n mealplan tests/utils/api_routes/__init__.py; grep -rn "mealplan\|meal-plan\|meal_plan" mealie/lang/messages/en-US.json
````
<details><summary>result, 26071 chars</summary>

````
import random
from datetime import UTC, date, datetime, timedelta
from uuid import UUID

import pytest
from dateutil.tz import tzlocal
from fastapi.testclient import TestClient

from mealie.schema.household.household import HouseholdSummary
from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelSave, MultiPurposeLabelSummary
from mealie.schema.meal_plan.new_meal import PlanEntryCreate
from mealie.schema.meal_plan.plan_rules import PlanRulesDay, PlanRulesOut, PlanRulesSave, PlanRulesType
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import IngredientFoodOut, IngredientFoodSave, RecipeIngredient
from mealie.schema.recipe.recipe_organizers import CategoryOut, CategorySave, TagOut, TagSave
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def route_all_slice(page: int, perPage: int, start_date: str, end_date: str):
    return (
        f"{api_routes.households_mealplans}?page={page}&perPage={perPage}&start_date={start_date}&end_date={end_date}"
    )


def create_recipe(
    unique_user: TestUser,
    tags: list[TagOut] | None = None,
    categories: list[CategoryOut] | None = None,
    foods: list[IngredientFoodOut] | None = None,
):
    return unique_user.repos.recipes.create(
        RecipeDraft(
            user_id=unique_user.user_id,
            group_id=UUID(unique_user.group_id),
            name=random_string(),
            tags=tags or [],
            recipe_category=categories or [],
            recipe_ingredient=[RecipeIngredient(food=food) for food in foods or []],
        )
    )


def create_food_with_label(unique_user: TestUser, label: MultiPurposeLabelSummary) -> IngredientFoodOut:
    return unique_user.repos.ingredient_foods.create(
        IngredientFoodSave(name=random_string(), group_id=UUID(unique_user.group_id), label_id=label.id)
    )


def create_label(unique_user: TestUser) -> MultiPurposeLabelSummary:
    return unique_user.repos.group_multi_purpose_labels.create(
        MultiPurposeLabelSave(name=random_string(), group_id=UUID(unique_user.group_id))
    )


def create_rule(
    unique_user: TestUser,
    day: PlanRulesDay,
    entry_type: PlanRulesType,
    tags: list[TagOut] | None = None,
    categories: list[CategoryOut] | None = None,
    households: list[HouseholdSummary] | None = None,
    food_labels: list[MultiPurposeLabelSummary] | None = None,
    excluded_food_labels: list
... [23571 more characters]
````
</details>

**3. Bash** 
````
cat mealie/db/models/_model_utils/auto_init.py; cat mealie/db/models/_model_base.py; sed -n 1,140p mealie/repos/repository_generic.py; grep -n "def create\b" -A25 mealie/repos/repository_generic.py; grep -n "class HouseholdRepositoryGeneric\|class GroupRepositoryGeneric" -A30 mealie/repos/repository_generic.py; grep -n "meals" -B2 -A5 mealie/repos/repository_factory.py; cat mealie/core/exceptions.py | head -60; grep -n "autoflush\|expire_on" -r mealie/db/db_setup.py; grep -rn "def session_maker\|autoflush" mealie/
````
<details><summary>result, 20593 chars</summary>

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
... [18093 more characters]
````
</details>

**4. Bash** 
````
python3 - <<'EOF'
p='mealie/schema/meal_plan/new_meal.py'
s=open(p).read()
s=s.replace('''from pydantic import ConfigDict, Field, field_validator
''','''from pydantic import ConfigDict, Field, field_validator, model_validator
''')
s=s.replace('''

def validate_end_date(''','''
MAX_COPY_RANGE_LENGTH = 31
"""The most days, both ends included, that can be copied in one request"""


def validate_end_date(''')
s=s.replace('''class PlanEntryPagination(PaginationBase):''','''class PlanEntryCopyMode(StrEnum):
    """What a copy does with entries already on the target days"""

    append = "append"
    replace = "replace"
    skip = "skip"


class PlanEntryCopyCreate(MealieModel):
    start_date: date
    end_date: date
    """The last day to copy (included)"""
    target_start_date: date
    mode: PlanEntryCopyMode = PlanEntryCopyMode.append

    @model_validator(mode="after")
    def validate_range(self):
        span = (self.end_date - self.start_date).days
        if span < 0:
            raise ValueError("`end_date` must not be before `start_date`")
        if span >= MAX_COPY_RANGE_LENGTH:
            raise ValueError(f"at most {MAX_COPY_RANGE_LENGTH} days can be copied at once")

        # a week entry starting on the last target day must still end on a representable date
        if (date.max - self.target_start_date).days < span + WEEK_ENTRY_LENGTH.days:
            raise ValueError("`target_start_date` is too late")

        return self


class PlanEntryCopyOut(MealieOutModel):
    created: list[PlanEntryOut]
    skipped_days: list[date]
    """Target days that got no day entries because they already had some (mode `skip` only)"""


class PlanEntryPagination(PaginationBase):''')
open(p,'w').write(s)

p='mealie/repos/repository_meals.py'
s=open(p).read()
s=s.replace('''from datetime import UTC, date, datetime
''','''from datetime import UTC, date, datetime, timedelta
''')
s=s.replace('''from mealie.schema.meal_plan.new_meal import PlanEntryOut, PlanEntryReorderUpdate, PlanEntryType
''','''from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
)
''')
s=s.replace('''    def get_today(self, tz=UTC)''','''    def copy(self, data: PlanEntryCopyCreate, user_id: UUID4) -> PlanEntryCopyOut:
        """
        Copies the entries dated `start_date` through `end_date` so that the first day lands on `target_start_date`.

        Everything is read before anything is changed, so overlapping ranges copy the plan as it was,
        and all changes are committed together.
        """
        if not self.household_id:
            raise Exception("household_id not set")

        offset = data.target_start_date - data.start_date
        target_end_date = data.end_date + offset

        try:
            sources = self._entries_between(data.start_date, data.end_date)
            targets = self._entries_between(data.target_start_date, target_e
... [4507 more characters]
````
<details><summary>result, 4650 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[12:01:24] INFO     python-dotenv could not find configuration file   main.py:69
                    /work/mealie/.env.                                          
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
INFO     2026-12-22T12:01:25 - Generating schema exports...
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 13 errors (13 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
12 files reformatted, 767 files left unchanged
INFO     2026-12-22T12:01:25 - Generating pytest routes...
WARNING  2026-12-22T12:01:25 - Secrets directory '/run/secrets' does not exist
WARNING  2026-12-22T12:01:25 - Secrets directory '/run/secrets' does not exist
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
 M tests/utils/api_routes/__init__.py
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index cfa1360..2af28d8 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -1,6 +1,9 @@
 # This file is auto-generated by gen_schema_exports.py
 from .mealplan_ical import MealPlanICalTokenOut
 from .new_meal import (
+    PlanEntryCopyCreate,
+    PlanEntryCopyMode,
+    PlanEntryCopyOut,
     PlanEntryCreate,
     PlanEntryOut,
     PlanEntryPagination,
@@ -13,6 +16,15 @@ from .new_meal import (
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
 
 __all__ = [
+    "PlanRulesCreate",
+    "PlanRulesDay",
+    "PlanRulesOut",
+    "PlanRulesPagination",
+    "PlanRulesSave",
+    "PlanRulesType",
+    "PlanEntryCopyCreate",
+    "PlanEntryCopyMode",
+    "PlanEntryCopyOut",
     "PlanEntryCreate",
    
... [2150 more characters]
````
</details>

**5. Bash** 
````
git checkout mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && cat > tests/integration_tests/user_household_tests/test_group_mealplan_copy.py <<'EOF'
from datetime import date, timedelta
from uuid import UUID

from fastapi.testclient import TestClient
from sqlalchemy import event

from mealie.db.models.household import GroupMealPlan
from mealie.schema.recipe.recipe import RecipeDraft
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The users are shared by the whole module, so every test works in its own year to stay independent


def day(start: date, offset: int) -> str:
    return (start + timedelta(days=offset)).isoformat()


def create_entry(
    api_client: TestClient, user: TestUser, entry_date: str, title: str = "", week: bool = False, **fields
) -> dict:
    payload = {"date": entry_date, "entryType": "dinner", "title": title or random_string(), **fields}
    if week:
        payload["endDate"] = day(date.fromisoformat(entry_date), 6)

    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201
    return response.json()


def get_entries(api_client: TestClient, user: TestUser, start: str, end: str) -> list[dict]:
    """Day and week entries in the range, ordered by date and position"""
    response = api_client.get(
        api_routes.households_mealplans,
        params={"start_date": start, "end_date": end, "include_week_entries": True, "perPage": -1},
        headers=user.token,
    )
    assert response.status_code == 200
    return response.json()["items"]


def titles_by_date(entries: list[dict]) -> dict[str, list[str]]:
    result: dict[str, list[str]] = {}
    for entry in entries:
        result.setdefault(entry["date"], []).append(entry["title"])
    return result


def post_copy(api_client: TestClient, user: TestUser, start: str, end: str, target: str, mode: str | None = None):
    payload = {"startDate": start, "endDate": end, "targetStartDate": target}
    if mode:
        payload["mode"] = mode

    return api_client.post(api_routes.households_mealplans_copy, json=payload, headers=user.token)


def copy_entries(
    api_client: TestClient, user: TestUser, start: str, end: str, target: str, mode: str | None = None
) -> dict:
    response = post_copy(api_client, user, start, end, target, mode)
    assert response.status_code == 201, response.text
    return response.json()


def test_copy_mealplan_contract(api_client: TestClient, unique_user: TestUser):
    start = date(2101, 1, 10)
    target = date(2101, 2, 10)
    recipe = unique_user.repos.recipes.create(
        RecipeDraft(user_id=unique_user.user_id, group_id=UUID(unique_user.group_id), name=random_string())
    )
    create_entry(api_client, unique_user, day(start, 1), "next day")
    create_entry(api_client, unique_user, day(start, 0), "first", recipeId=str(recipe.id))

... [14296 more characters]
````
<details><summary>result, 4675 chars</summary>

````
Updated 8 paths from the index
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 490 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/schema/meal_plan/new_meal.py:113: error: Incompatible types in assignment (expression has type "PlanEntryCopyMode", base class "str" defined the type as "Callable[[str, str, SupportsIndex], str]")  [assignment]
Found 1 error in 1 file (checked 490 source files)
[INFO|migration|L611] 2026-12-22T12:02:17: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-22T12:02:17: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-22T12:02:17: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-22T12:02:17: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-22T12:02:17: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-22T12:02:17: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-22T12:02:17: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-22T12:02:17: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-22T12:02:17: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-22T12:02:17: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-22T12:02:17: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-22T12:02:17: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-22T12:02:17: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-22T12:02:17: Running upgrade a8f3b2c1d4e5 -> 3697
... [2175 more characters]
````
</details>

**6. Bash** 
````
sed -i '113s/$/  # type: ignore[assignment]  # shadows str.replace, but the API value is fixed/' mealie/schema/meal_plan/new_meal.py && sed -n 108,118p mealie/schema/meal_plan/new_meal.py; export UV_SYSTEM_CERTS=1; uv run --frozen mypy mealie 2>&1 | tail -3; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service -q -p no:logging 2>&1 | grep -E "passed|failed|^FAILED|^E |Error" | tail -30
````
<details><summary>result, 807 chars</summary>

````
class PlanEntryCopyMode(StrEnum):
    """What a copy does with entries already on the target days"""

    append = "append"
    replace = "replace"  # type: ignore[assignment]  # shadows str.replace, but the API value is fixed
    skip = "skip"


class PlanEntryCopyCreate(MealieModel):
    start_date: date
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 490 source files
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
712 files already formatted
````
</details>

Lint, format and type checks pass. The test output was filtered to nothing, so I'm rerunning the tests to see the actual results.


**7. Bash** 
````
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service > /tmp/pt.log 2>&1; echo exit=$?; grep -nE "passed|failed|^FAILED|^E  |no tests|ERROR" /tmp/pt.log | tail -30; tail -5 /tmp/pt.log
````
<details><summary>result, 510 chars</summary>

````
exit=0
6:60 passed in 44.49s
[INFO|migration|L611] 2026-12-22T12:04:02: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-22T12:04:02: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2026-12-22T12:04:02: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-22T12:04:02: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-22T12:04:02: Generating Default User
````
</details>

**8. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- API-MPCOPY / POL-MPCOPY: the brief does not say whether a copy should publish meal plan events (mealplan_entry_created / _deleted), which the other meal plan write routes do. Source: own assumption. Publishes none, since no node asks for notifications and the brief does not request any translation strings or event types.
- API-MPCOPY: the required mode value `replace` as a StrEnum member name fails mypy (it shadows `str.replace`). Source: code. Kept the name and added a `type: ignore[assignment]`.
EOF
git add -A mealie tests && git commit -q -F - <<'EOF'
feat: add an endpoint to copy a stretch of the meal plan

POST /api/households/mealplans/copy copies the household's day and week
entries from startDate through endDate so that the first day lands on
targetStartDate. The mode (append, replace or skip) decides what happens
to entries already on the target days. The copy runs in one transaction
and publishes no meal plan events.

Backend only. The TypeScript types were not regenerated because the
frontend dependencies are not installed.
EOF
git status --short; git log --stat -1 | tail -8
````
<details><summary>result, 439 chars</summary>

````
 mealie/repos/repository_meals.py                   | 102 +++++-
 mealie/routes/households/controller_mealplan.py    |  13 +
 mealie/schema/meal_plan/__init__.py                |  18 +-
 mealie/schema/meal_plan/new_meal.py                |  41 ++-
 .../test_group_mealplan_copy.py                    | 357 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   2 +
 6 files changed, 525 insertions(+), 8 deletions(-)
````
</details>

I added `POST /api/households/mealplans/copy`, with the `append`, `replace` and `skip` modes, week entry copying, range validation, overlap handling and a single-commit rollback path. It's all in one commit.

**What changed**
- The copy logic is `RepositoryMeals.copy` in `mealie/repos/repository_meals.py`.
- The request and response schemas are in `mealie/schema/meal_plan/new_meal.py`, and the route is in `controller_mealplan.py`.
- The 11 tests named in the brief are in `test_group_mealplan_copy.py`.
- I regenerated the schema exports and test routes, keeping only the `meal_plan` schema export change.

**Checks**
- **Tests:** 60 passed, covering the new copy tests, the existing meal plan tests and the event bus tests, with 3 workers.
- **Lint and types:** `ruff check`, `ruff format --check` and `mypy mealie` are clean.
- **Not run:** the rest of the test suite and the frontend checks.

**Choices to check**
- **No events:** a copy sends no meal plan "created" or "deleted" notifications or webhooks, unlike the other routes that write entries. The brief didn't say either way, so if subscribers should hear about copies, that still needs adding.
- **Type-check suppression:** the required mode name `replace` clashes with a built-in string method, so I added one `type: ignore` for mypy.

**Parts of the brief not done**
- **TypeScript types:** not regenerated, because the frontend dependencies aren't installed. The commit message says so, as the brief asked.
- **Translation strings:** none added, since nothing in the feature needed a new one.

Both choices are also noted in `/work/handoff/worklog.md`.
