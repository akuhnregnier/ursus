# api-complex / open-U1


**1. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs specgraph; git log --oneline | head -5; git status --short; mkdir -p /work/handoff; cat /work/handoff/worklog.md 2>/dev/null
````
<details><summary>result (error), 2925 chars</summary>

````
Exit code 1
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID` prints the body, effective constraints (own, direct, layer), ancestors and transitive dependencies. Read all of it; every constraint is binding.
3. **Implement** only what the node and its constraints say. A need the graph does not cover (an edge case, a dependency versus own code, an error behaviour) is a decision for a person: stop and ask, or propose a node via `ursus-author`. Re-read reuse and dependency policies before writing your own code.
4. **Verify.** Run the node's `verification` and the `verification` of each constraint's source (`ursus show SOURCE`). Done when all pass **and each one would fail if the behavior were broken**: a string grep, a test filter that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`), or a check that passes without your change is weak (docs `minimalism.md`); strengthen it and say so. Before committing, run the before/after check on every verification you wrote or extended: put the source files back to the base revision (keep the new tests), run it, see it fail, restore. A node you edit whose existing `verification` is weak (a grep on literals, a filter selecting someone else's test) gets a real one in the same change; never extend a weak verification.
5. **Record.** Every choice you made that the graph does not settle goes into the commit message body under `Open decisions:` (one line each: choice, alternative, node or constraint it touches), or `Open decisions: none`; if a person was asked, record their answer in a node instead. The outcome lives in code and git; the graph holds no status. If the work changed what the spec says, edit the nodes (skill `ursus-author`) and commit them together with the code, never in a later commit; run `ursus pin` if pinned sources changed. A change that alters no behaviour gets the trailer `Spec: none (<reason>)` instead. If the project runs `ursus sync`, it checks this. Run `ursus affected ID` for every node you changed, review each listed node and act on it in the same
... [425 more characters]
````
</details>

**2. Bash** 
````
cat mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py mealie/routes/households/controller_mealplan.py mealie/db/models/household/mealplan.py mealie/schema/meal_plan/__init__.py
````
<details><summary>result, 26994 chars</summary>

````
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
                GroupMealPlan.household_id == self.household_id,

... [24494 more characters]
````
</details>

**3. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan.py | head -150; cat mealie/routes/_base/mixins.py; grep -n "def handle_exception\|mealplan\|meal-plan\|meal_plan" -i mealie/lang/messages/en-US.json | head; grep -rn "def h2_user\|def unique_user\b" tests/fixtures
````
<details><summary>result, 11523 chars</summary>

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
... [9023 more characters]
````
</details>

**4. Bash** 
````
cat tests/fixtures/fixture_users.py; sed -n 150,600p tests/integration_tests/user_household_tests/test_group_mealplan.py | grep -n "def \|include_week\|end_date\|endDate\|reorder" | head -80; cat mealie/schema/_mealie/mealie_model.py | head -80; grep -rn "household_id" mealie/repos/repository_generic.py | head -20; cat mealie/core/exceptions.py
````
<details><summary>result, 23795 chars</summary>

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

... [21295 more characters]
````
</details>

**5. Bash** 
````
cat mealie/db/models/_model_base.py; cat mealie/db/models/_model_utils/auto_init.py; grep -rn "publish_event\b" mealie/routes/households/*.py | head; grep -n "mealplan" -i mealie/services/event_bus_service/event_types.py; cat specgraph/graph.json | head -80; ls specgraph/nodes
````
<details><summary>result, 14589 chars</summary>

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
... [12089 more characters]
````
</details>

**6. Bash** 
````
cat specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json specgraph/nodes/behaviors/MPCOPY-09.json; ursus check --strict; ursus show MPCOPY; sed -n 560,620p mealie/repos/repository_generic.py; sed -n 60,130p mealie/repos/repository_generic.py; grep -n "def meals" -A5 mealie/repos/repository_factory.py; sed -n 118,240p mealie/repos/repository_generic.py; grep -n "recipe\b\|meal_entries" mealie/db/models/recipe/recipe.py | head
````
<details><summary>result, 12869 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DEC-MPCOPY-EVENT",
  "type": "decision",
  "title": "One bulk created event for a whole copy",
  "statement": "A copy that creates at least one entry publishes exactly one event of the existing type EventTypes.mealplan_entry_created, after the commit, with document_data EventMealplanBulkData (new class in event_types.py: document_type mealplan, operation create, mealplan_ids list[int] of the new entries, date = targetStartDate, end_date = last target day). The message is translation key notifications.mealplan-entries-copied, en-US value: \"{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}\".",
  "category": "interface",
  "verification": [
    "Covered by the test of MPCOPY-09."
  ],
  "metadata": {
    "rationale": "Not settled by the request; decided by the spec author. Reusing the created event type reaches the existing subscribers without a new notifier option or a migration. A separate data class follows the other bulk events, since EventMealplanData describes one entry. Passing count to the translator selects the singular or plural form.",
    "rejected_alternatives": [
      {
        "title": "New event type for copies",
        "reason": "It needs a new notifier option and a migration, and existing subscribers would get nothing."
      }
    ]
  },
  "constraints": [
    "Do not publish mealplan_entry_deleted or any per-entry event for entries that replace removes. A copy that creates nothing publishes nothing, even if replace removed entries."
  ],
  "links": {
    "constrains": [
      "MPCOPY-09"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MPCOPY-09",
  "type": "behavior",
  "title": "One notification for the whole copy",
  "expectation": "A successful copy that creates entries sends one new-meal-plan-entry notification for the whole copy. A copy that creates nothing, or that fails, sends none.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_sends_one_notification' passes. The implementer adds this test; it goes through the HTTP API and monkeypatches EventBusService.dispatch to record calls, copies three entries with mode replace onto occupied days and asserts exactly one call, with event_type mealplan_entry_created, mealplan_ids equal to the created ids, the household id of th
... [10369 more characters]
````
</details>

**7. Bash** 
````
python3 - <<'EOF'
import re
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, (p, old)
    open(p, "w").write(s.replace(old, new))

p = "mealie/schema/meal_plan/new_meal.py"
sub(p, "from pydantic import ConfigDict, Field, field_validator\n", "from pydantic import ConfigDict, Field, field_validator, model_validator\n")
sub(p, '''class PlanEntryCreate(MealieModel):''', '''MAX_COPY_RANGE_DAYS = 31
"""The most days, both ends included, a single meal plan copy can cover"""


class PlanEntryCopyMode(StrEnum):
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
        length = self.end_date - self.start_date
        if length < timedelta(0):
            raise ValueError("`end_date` must not be before `start_date`")
        if length >= timedelta(days=MAX_COPY_RANGE_DAYS):
            raise ValueError(f"at most {MAX_COPY_RANGE_DAYS} days can be copied at once")
        # a week entry on the last target day ends `WEEK_ENTRY_LENGTH` after it
        if date.max - self.target_start_date < length + WEEK_ENTRY_LENGTH:
            raise ValueError("`target_start_date` is too late for the copied range")

        return self


class PlanEntryCreate(MealieModel):''')
sub(p, '''class PlanEntryPagination(PaginationBase):''', '''class PlanEntryCopyOut(MealieOutModel):
    created: list[PlanEntryOut]
    skipped_days: list[date]


class PlanEntryPagination(PaginationBase):''')

p = "mealie/repos/repository_meals.py"
sub(p, '''from mealie.schema.meal_plan.new_meal import PlanEntryOut, PlanEntryReorderUpdate, PlanEntryType
''', '''from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
)
''')
sub(p, '''    def get_today(self, tz=UTC)''', '''    def copy(self, data: PlanEntryCopyCreate, user_id: UUID4) -> PlanEntryCopyOut:
        """
        Copies the entries dated `start_date` through `end_date` so that the first day lands on `target_start_date`.

        Everything is read before anything is changed, so overlapping ranges copy the plan as it was, and the
        whole copy is committed at once.
        """
        if not self.household_id:
            raise Exception("household_id not set")

        offset = data.target_start_date - data.start_date
        try:
            sources = self._get_entries_starting_between(data.start_date, data.end_date)
            targets = self._get_entries_starting_between(data.target_start_date, data.end_date + offset)

            # a list is identified by its date and whether it holds week entries
            next_positions: dict[tuple[
... [4376 more characters]
````
<details><summary>result, 1589 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[12:01:32] INFO     python-dotenv could not find configuration file   main.py:69
                    /work/mealie/.env.                                          
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
INFO     2026-12-22T12:01:32 - Generating schema exports...
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 13 errors (13 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
12 files reformatted, 767 files left unchanged
INFO     2026-12-22T12:01:32 - Generating pytest routes...
WARNING  2026-12-22T12:01:33 - Secrets directory '/run/secrets' does not exist
WARNING  2026-12-22T12:01:33 - Secrets directory '/run/secrets' does not exist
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
````
</details>

**8. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py; git diff mealie/schema/meal_plan/__init__.py tests/utils/api_routes; sed -n 150,200p tests/integration_tests/user_household_tests/test_group_mealplan.py; sed -n 365,480p tests/integration_tests/user_household_tests/test_group_mealplan.py; cat tests/utils/fixture_schemas.py
````
<details><summary>result, 10294 chars</summary>

````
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
     "PlanEntryOut",
     "PlanEntryPagination",
@@ -21,11 +33,5 @@ __all__ = [
     "PlanEntryType",
     "PlanEntryUpdate",
     "RandomPlanEntryCreate",
-    "PlanRulesCreate",
-    "PlanRulesDay",
-    "PlanRulesOut",
-    "PlanRulesPagination",
-    "PlanRulesSave",
-    "PlanRulesType",
     "MealPlanICalTokenOut",
 ]
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 1d25985..30f6e98 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -107,6 +107,8 @@ households_invitations_email = "/api/households/invitations/email"
 """`/api/households/invitations/email`"""
 households_mealplans = "/api/households/mealplans"
 """`/api/households/mealplans`"""
+households_mealplans_copy = "/api/households/mealplans/copy"
+"""`/api/households/mealplans/copy`"""
 households_mealplans_ical = "/api/households/mealplans/ical"
 """`/api/households/mealplans/ical`"""
 households_mealplans_random = "/api/households/mealplans/random"
    # the default is what's stored, not just what the create response reports
    response = api_client.get(api_routes.households_mealplans_item_id(plan["id"]), headers=unique_user.token)
    assert response.status_code == 200
    assert response.json()["recipeScale"] == 1

    stored = unique_user.repos.meals.get_one(plan["id"])
    assert stored is not None
    assert stored.recipe_scale == 1


def test_create_mealplan_with_recipe_scale(api_client: TestClient, unique_user: TestUser):
    plan = create_mealplan_with_recipe(api_client, unique_user, recipeScale=2.5)
    assert p
... [7794 more characters]
````
</details>

I've written the copy endpoint and regenerated the schema exports and route helpers. Next are the tests, one for each behavior the spec names.


**9. Bash** 
````
cat > tests/integration_tests/user_household_tests/test_group_mealplan_copy.py <<'EOF'
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event

from mealie.db.models.household import GroupMealPlan
from mealie.schema.recipe.recipe import RecipeDraft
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
        if entry["date"] == entry_date.isoformat() and (entry["endDate"] is not None) == week
    ]


def test_copy_mealplan_contract(api_client: TestClient, unique_user: TestUser):
    start = date(2101, 3, 1)
    target = date(2101, 5, 1)
    create_entry(api_client, unique_user, start, "first", entryType="breakfast")
    create_entry(api_client, unique_user, start, "second", entryType="dinner")
    create_entry(api_client, unique_user, day(start, 1), "next day")
    create_entry(api_client, unique_user, start, "week", week=True)

    body = copy_entries(api_client, unique_user, start, day(start, 1), target)

    assert set(body) == {"created", "skippedDays"}
    ass
... [14391 more characters]
````
<details><summary>result, 7552 chars</summary>

````
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade b04a08da2108 -> 38514b39a824, add auth_method to user table
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade 38514b39a824 -> b3dbb554ba53, postgres fuzzy search
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade b3dbb554ba53 -> 04ac51cbe9a4, added group slug
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade 04ac51cbe9a4 -> 1825b5225403, added recipe note to shopping list recipe ref
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade 1825b5225403 -> bcfdad6b7355, remove tool name and slug unique contraints
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade bcfdad6b7355 -> 0341b154f79a, added normalized unit and food names
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade 0341b154f79a -> dded3119c1fe, added unique constraints
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade dded3119c1fe -> ba1e4a6cfe99, added plural names and alias tables for foods and units
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade ba1e4a6cfe99 -> 2298bb460ffd, added user to shopping list
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade 2298bb460ffd -> 09aba125b57a, add OIDC auth method
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade 09aba125b57a -> d7c6efd2de42, migrate favorites and ratings to user_ratings
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade d7c6efd2de42 -> 7788478a0338, add group recipe actions
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade 7788478a0338 -> 32d69327997b, Add staple flag to foods
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade 32d69327997b -> feecc8ffb956, add households
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade feecc8ffb956 -> be568e39ffdf, added household recipe lock setting and household management user permission
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade be568e39ffdf -> 1fe4bd37ccc8, add households filter to meal plans
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade 1fe4bd37ccc8 -> 602927e1013e, 'add the rest of the schema.org nutrition properties'
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade 602927e1013e -> 86054b40fd06, added query_filter_string to cookbook and mealplan
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade 86054b40fd06 -> 3897397b4631, 'Add summary to recipe instructions'
[INFO|migration|L611] 2026-12-22T12:02:25: Running upgrade 3897397b4631 -> b1020f328e98, add recipe yield quantity
[I
... [5052 more characters]
````
</details>

**10. Bash** 
````
T=tests/integration_tests/user_household_tests
uv run --frozen pytest -q -n 3 -p no:logging $T/test_group_mealplan_copy.py $T/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed|^E " /tmp/t.log | grep -v "^\[" | tail -40
````
<details><summary>result, 259 chars</summary>

````
1
E               AssertionError: assert 'dinner' == 'side'
E                 
E                 - side
E                 + dinner
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_shifts_and_copies_all_fields
````
</details>

The one failure is in my test, not the copy. Create places entries by meal type, so dinner sits before side in the source list, and the copy rightly keeps that order.


**11. Bash** 
````
sed -i 's/zip(\[with_recipe, with_text, by_other\], created, strict=True)/zip([with_recipe, by_other, with_text], created, strict=True)/; s/    assert len(created) == 3\n/&/' tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
T=tests/integration_tests/user_household_tests
uv run --frozen pytest -q -n 3 -p no:logging $T/test_group_mealplan_copy.py $T/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed|^E " /tmp/t.log | grep -v "^\[" | tail -20
echo ---BASE
git stash push -q mealie/ && uv run --frozen pytest -q -n 3 -p no:logging $T/test_group_mealplan_copy.py > /tmp/b.log 2>&1; echo $?; git stash pop -q; grep -cE "^FAILED" /tmp/b.log; grep -E "passed|failed" /tmp/b.log | tail -3; git status --short
uv run --frozen ruff format --check mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5
````
<details><summary>result, 1068 chars</summary>

````
0
---BASE
1
21
                raise RuntimeError("insert failed")
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M tests/utils/api_routes/__init__.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
712 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/schema/meal_plan/new_meal.py:67: error: Incompatible types in assignment (expression has type "PlanEntryCopyMode", base class "str" defined the type as "Callable[[str, str, SupportsIndex], str]")  [assignment]
Found 1 error in 1 file (checked 490 source files)
````
</details>

**12. Bash** 
````
sed -i 's/^    replace = "replace"$/    replace = "replace"  # type: ignore[assignment]  # shadows `str.replace`, which is never needed here/' mealie/schema/meal_plan/new_meal.py
uv run --frozen mypy mealie 2>&1 | tail -2; uv run --frozen ruff check mealie tests 2>&1 | tail -3; uv run --frozen ruff format --check mealie tests 2>&1 | tail -2
F=mealie/repos/repository_meals.py; cp $F /tmp/repo.bak; T=tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
sed -i 's/                    self.session.delete(entry)$/                    self.session.delete(entry)\n                self.session.commit()/' $F
uv run --frozen pytest -q -p no:logging $T -k atomic > /tmp/m.log 2>&1; echo "commit-mutation exit $?"; cp /tmp/repo.bak $F
python3 - <<'EOF'
p="mealie/repos/repository_meals.py"; s=open(p).read()
old="""                GroupMealPlan.date <= last,
                GroupMealPlan.household_id == self.household_id,
"""
assert old in s; open(p,"w").write(s.replace(old,"                GroupMealPlan.date <= last,\n                GroupMealPlan.group_id == self.group_id,\n"))
EOF
uv run --frozen pytest -q -p no:logging $T -k household_scoped > /tmp/m.log 2>&1; echo "scope-mutation exit $?"; cp /tmp/repo.bak $F
git diff --stat; ursus check --strict; sed -n '/Writing Style/,+40p' CONTRIBUTING.md
````
<details><summary>result, 4143 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 490 source files
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
712 files already formatted
commit-mutation exit 1
scope-mutation exit 1
 mealie/repos/repository_meals.py                | 103 +++++++++++++++++++++++-
 mealie/routes/households/controller_mealplan.py |  13 +++
 mealie/schema/meal_plan/__init__.py             |  18 +++--
 mealie/schema/meal_plan/new_meal.py             |  40 ++++++++-
 tests/utils/api_routes/__init__.py              |   2 +
 5 files changed, 168 insertions(+), 8 deletions(-)
ok: 0 error(s), 0 warning(s)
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

- Write what a perso
... [1643 more characters]
````
</details>

**13. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
# U1 worklog

- API-MPCOPY / DEC-MPCOPY-SLOTS: the mode value `replace` gives a StrEnum member that shadows `str.replace`, and mypy rejects it. Source: repository mypy check. Action: kept the specified name and added `# type: ignore[assignment]`. Minor.
- MPCOPY: the feature also contains MPCOPY-09 and DEC-MPCOPY-EVENT (notification). The U1 title and brief do not include them. Source: graph (`ursus show MPCOPY`). Action: did not implement them; assumed a later unit does. A copy publishes no event now. Minor.
EOF
git add -A mealie tests && git commit -q -F - <<'EOF'
feat: add an endpoint to copy a stretch of the meal plan

`POST /api/households/mealplans/copy` copies the days `startDate` to
`endDate` of the household's meal plan to `targetStartDate`. The `mode`
field sets what happens to entries on the target days: `append`,
`replace` or `skip`. `RepositoryMeals.copy` commits one time.

The copy does not publish a notification (MPCOPY-09 is not part of this
change).

The frontend dependencies are not installed, so the TypeScript types in
`frontend/app/lib/api/types/` do not change.

Open decisions:
- The response is built after a flush and before the commit, so a response error also rolls back. Alternative: build it after the commit (DEC-MPCOPY-TX, MPCOPY-08).
- Range validation errors are English text without translation keys, as for `end_date` validation. Alternative: add translation keys (MPCOPY-06).
EOF
T=tests/integration_tests/user_household_tests
uv run --frozen pytest -q -n 3 -p no:logging $T/test_group_mealplan_copy.py $T/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service > /tmp/t.log 2>&1; echo $?; tail -3 /tmp/t.log | cut -c1-200; grep -E "[0-9]+ passed" /tmp/t.log; grep -oE "^\.+.*" /tmp/t.log | head; git status --short; git log --oneline | head -1
uv run --frozen pytest -n 3 -p no:logging $T/test_group_mealplan_copy.py $T/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service -o addopts="" --junitxml=/tmp/j.xml >/dev/null 2>&1; echo $?; grep -oE '<testsuite [^>]*>' /tmp/j.xml
````
<details><summary>result, 525 chars</summary>

````
0
[INFO|init_db|L134] 2026-12-22T12:06:23: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-22T12:06:23: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-22T12:06:23: Generating Default User
.......................................................................  [100%]
ccf3166 feat: add an endpoint to copy a stretch of the meal plan
0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="71" time="30.752" timestamp="2026-12-22T12:07:03.686882+00:00" hostname="vm">
````
</details>

I built `POST /api/households/mealplans/copy` and committed it as `ccf3166`. It covers MPCOPY-01 to MPCOPY-08: date shifting, order, the `append`, `replace` and `skip` modes, week entries, range validation, overlapping ranges and all-or-nothing behavior. There is no frontend UI or database migration.

**What changed**
- **Request and response:** the new schemas are in `new_meal.py`.
- **Copy logic:** `RepositoryMeals.copy` reads everything first, then writes and commits once.
- **Route:** added to the existing meal plan controller.
- **Generated files:** I regenerated the meal plan schema exports and the test route list.
- **Tests:** there are 21 new test cases in `test_group_mealplan_copy.py`, including every test the spec names.

**Checks**
- **Tests:** the new copy tests, the existing meal plan tests and the event bus tests give 71 passed, 0 failed.
- **Before and after:** with the source changes removed, all 21 new tests fail.
- **Deliberate breakage:** adding an early commit made the atomicity test fail. Removing the household filter made the household-scoping test fail.
- **Lint and types:** `ruff check`, `ruff format --check` and `mypy mealie` pass.
- **Spec graph:** `ursus check --strict` reports 0 errors and 0 warnings.

**Not done**
- **Notification (MPCOPY-09 and DEC-MPCOPY-EVENT):** the feature includes these, but this unit's brief doesn't, so I assumed a later unit does them. A copy currently sends no notification, and no translation strings were needed.
- **TypeScript types:** I didn't regenerate them because the frontend dependencies aren't installed, as the spec instructs. The commit message says so.

**Choices the spec didn't settle** (recorded in the commit message)
- The response is built before the commit, so an error while building it also leaves the plan unchanged.
- Range validation errors are untranslated English, like the existing `end_date` validation.

I changed no spec nodes. One mypy conflict, from the mode name `replace` shadowing `str.replace`, needed a `type: ignore`. It's noted with the MPCOPY-09 gap in `/work/handoff/worklog.md`.
