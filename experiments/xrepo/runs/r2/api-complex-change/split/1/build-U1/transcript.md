# 1 / build-U1


**1. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs; git log --oneline | head -5; git status --short; ls /work/handoff 2>/dev/null; ls specgraph
````
<details><summary>result, 3706 chars</summary>

````
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Read all of it; every rule is binding. What it lists as "not part of this brief" is other work: leave it out.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore.

    A weak verification is replaced in the same change, never extended. A test you add for a stated property belongs in the node's `verification`: its `command` must run it and `asserts` must name the property.
5. **Record**, in the same commit as the code:
    - Every choice from step 3 that others could notice goes into the node it concerns (its `const
... [1206 more characters]
````
</details>

**2. Bash** 
````
cd mealie; cat db/models/household/mealplan.py db/models/household/__init__.py repos/repository_meals.py schema/meal_plan/new_meal.py routes/households/controller_mealplan.py
````
<details><summary>result, 2174 chars</summary>

````
<persisted-output>
Output too large (33.6KB). Full output saved to: /root/.claude/projects/-work-mealie/c9cdf75d-bca5-477a-a87d-537360359561/tool-results/borkw14jc.txt

Preview (first 2KB):
import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Column, Date, Float, ForeignKey, Integer, String, Table, UniqueConstraint, orm
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models.recipe.tag import Tag, plan_rules_to_tags

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie/mealie; cat db/models/household/mealplan.py | sed -n 45,200p; cat db/models/household/__init__.py repos/repository_meals.py
````
<details><summary>result, 14490 chars</summary>

````
    # Old filters - deprecated in favor of query filter strings
    categories: Mapped[list[Category]] = orm.relationship(Category, secondary=plan_rules_to_categories)
    tags: Mapped[list[Tag]] = orm.relationship(Tag, secondary=plan_rules_to_tags)
    households: Mapped[list[Household]] = orm.relationship("Household", secondary=plan_rules_to_households)

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlan(SqlAlchemyBase, BaseMixins):
    __tablename__ = "group_meal_plans"

    date: FilterableColumn[datetime.date] = mapped_column(Date, index=True, nullable=False)
    end_date: FilterableColumn[datetime.date | None] = mapped_column(Date, index=True, nullable=True)
    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0)
    entry_type: FilterableColumn[str] = mapped_column(String, index=True, nullable=False)
    title: FilterableColumn[str] = mapped_column(String, index=True, nullable=False)
    text: FilterableColumn[str] = mapped_column(String, nullable=False)

    group_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("groups.id"), index=True)
    group: Mapped[Group | None] = orm.relationship("Group", back_populates="mealplans")
    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")
    household: AssociationProxy[Household] = association_proxy("user", "household")
    user_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("users.id"), index=True)
    user: Mapped[User | None] = orm.relationship("User", back_populates="mealplans")

    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    recipe_scale: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", back_populates="meal_entries", uselist=False)

    @auto_init()
    def __init__(self, **_) -> None:
        pass
from .cookbook import CookBook
from .events import GroupEventNotifierModel, GroupEventNotifierOptionsModel
from .household import Household
from .household_to_recipe import HouseholdToRecipe
from .invite_tokens import GroupInviteToken
from .mealplan import GroupMealPlan, GroupMealPlanRules
from .preferences import HouseholdPreferencesModel
from .recipe_action import GroupRecipeAction
from .shopping_list import (
    ShoppingList,
    ShoppingListExtras,
    ShoppingListItem,
    ShoppingListItemRecipeReference,
    ShoppingL
... [11990 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/mealie; cat schema/meal_plan/new_meal.py routes/households/controller_mealplan.py
````
<details><summary>result, 18039 chars</summary>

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
... [15539 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/mealie; cat services/event_bus_service/event_types.py; cat services/event_bus_service/event_bus_service.py; grep -n "look_for_datetime" -A20 services/backups_v2/alchemy_exporter.py; cat routes/_base/permissions.py routes/_base/mixins.py; 
````
<details><summary>result, 18817 chars</summary>

````
from __future__ import annotations

import datetime as dt
import uuid
from datetime import UTC, date, datetime
from enum import Enum, auto
from typing import TYPE_CHECKING, Any

from pydantic import UUID4, SerializeAsAny, field_validator

from ...schema._mealie.mealie_model import MealieModel

if TYPE_CHECKING:
    from mealie.lang.providers import Translator

INTERNAL_INTEGRATION_ID = "mealie_generic_user"


class EventTypes(Enum):
    """
    The event type defines whether or not a subscriber should receive an event.

    Each event type is represented by a field on the subscriber repository, therefore any changes
    made here must also be reflected in the database (and likely requires a database migration).

    If you'd like more granular control over the metadata of the event, e.g. events for sub-records
    (like shopping list items), modify the event document type instead (which is not tied to a database entry).
    """

    # used internally and cannot be subscribed to
    test_message = auto()
    webhook_task = auto()

    recipe_created = auto()
    recipe_updated = auto()
    recipe_deleted = auto()

    user_signup = auto()

    data_migrations = auto()
    data_export = auto()
    data_import = auto()

    mealplan_entry_created = auto()
    mealplan_entry_updated = auto()
    mealplan_entry_deleted = auto()

    shopping_list_created = auto()
    shopping_list_updated = auto()
    shopping_list_deleted = auto()

    cookbook_created = auto()
    cookbook_updated = auto()
    cookbook_deleted = auto()

    tag_created = auto()
    tag_updated = auto()
    tag_deleted = auto()

    category_created = auto()
    category_updated = auto()
    category_deleted = auto()

    label_created = auto()
    label_updated = auto()
    label_deleted = auto()


class EventDocumentType(Enum):
    generic = "generic"

    user = "user"

    category = "category"
    cookbook = "cookbook"
    mealplan = "mealplan"
    shopping_list = "shopping_list"
    shopping_list_item = "shopping_list_item"
    recipe = "recipe"
    recipe_bulk_report = "recipe_bulk_report"
    recipe_timeline_event = "recipe_timeline_event"
    tag = "tag"
    label = "label"


class EventOperation(Enum):
    info = "info"

    create = "create"
    update = "update"
    delete = "delete"


class EventDocumentDataBase(MealieModel):
    document_type: EventDocumentType
    operation: EventOperation
    ...


class EventMealplanData(EventDocumentDataBase):
    document_type: EventDocument
... [16317 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; cat tests/integration_tests/user_household_tests/test_group_mealplan.py | head -90; ls tests/fixtures; grep -n "def h2_user\|def unique_user\|def user_tuple\|def g2_user" -A5 tests/fixtures/*.py; grep -n "def \|^class" mealie/repos/repository_factory.py | grep -i -B1 -A2 meal; grep -rn "count=" mealie/lang/providers.py mealie/services/event_bus_service | head; ls mealie/alembic/versions | tail -3; grep -rn "^down_revision" mealie/alembic/versions | sort -k2 | tail -0
````
<details><summary>result, 6558 chars</summary>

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
... [4058 more characters]
````
</details>

**7. Bash** 
````
git show --stat HEAD | head -60; ls tests/integration_tests/user_household_tests/ | grep -i meal; grep -rn "skipped_days\|skippedDays\|mealplans_copy\|households/mealplans/copy" --include=* -r . 2>/dev/null | grep -v "node_modules\|\.pyc\|\.git/" | head -40; grep -n "mealplan" mealie/lang/messages/en-US.json
````

**8. Bash** 
````
cat .claude/skills/ursus-author/SKILL.md; cat /opt/ursus/docs/workflow.md; ursus check --strict; ursus --help
````
<details><summary>result, 8359 chars</summary>

````
commit 92b9b54c973e152887509ffff8555b919a966ac1
Author: Dev <dev@localhost>
Date:   Tue Dec 22 16:42:31 2026 +0000

    docs(spec): meal plan copy meal by meal, and undo
    
    Spec only. The code does not satisfy MPCOPY-02..05, 07, 08, 10..16,
    API-MPCOPY, API-MPCOPY-UNDO or DM-MPCOPY yet; their verifications name
    tests the implementer adds or updates.
    
    DEC-MPCOPY-MEALS supersedes DEC-MPCOPY-SLOTS.
    
    Open decisions:
    - copies go after the entries that stay, also in replace (DEC-MPCOPY-MEALS)
    - order and uniqueness of `skipped` (API-MPCOPY)
    - undo response body (API-MPCOPY-UNDO)
    - position alone is not a change (DEC-MPCOPY-UNDO-MATCH)
    - restore rules, ids and placement (DEC-MPCOPY-UNDO-RESTORE)
    - status precedence (DEC-MPCOPY-UNDO-STATUS)
    - undo publishes no event (DEC-MPCOPY-EVENT)
    - new record table, kept indefinitely (DM-MPCOPY)

 specgraph/graph.json                               | 65 ++++++++++++++++++++++
 specgraph/nodes/api_contracts/API-MPCOPY-UNDO.json | 31 +++++++++++
 specgraph/nodes/api_contracts/API-MPCOPY.json      | 16 +++++-
 specgraph/nodes/behaviors/MPCOPY-02.json           |  9 +--
 specgraph/nodes/behaviors/MPCOPY-03.json           | 13 +++--
 specgraph/nodes/behaviors/MPCOPY-04.json           | 15 +++--
 specgraph/nodes/behaviors/MPCOPY-05.json           |  7 ++-
 specgraph/nodes/behaviors/MPCOPY-07.json           |  8 +--
 specgraph/nodes/behaviors/MPCOPY-08.json           |  5 +-
 specgraph/nodes/behaviors/MPCOPY-10.json           | 25 +++++++++
 specgraph/nodes/behaviors/MPCOPY-11.json           | 26 +++++++++
 specgraph/nodes/behaviors/MPCOPY-12.json           | 33 +++++++++++
 specgraph/nodes/behaviors/MPCOPY-13.json           | 26 +++++++++
 specgraph/nodes/behaviors/MPCOPY-14.json           | 28 ++++++++++
 specgraph/nodes/behaviors/MPCOPY-15.json           | 27 +++++++++
 specgraph/nodes/behaviors/MPCOPY-16.json           | 24 ++++++++
 specgraph/nodes/data_models/DM-MPCOPY.json         | 42 ++++++++++++++
 specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json    | 12 ++--
 specgraph/nodes/decisions/DEC-MPCOPY-MEALS.json    | 36 ++++++++++++
 specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json    |  9 +--
 specgraph/nodes/decisions/DEC-MPCOPY-TX.json       |  8 +--
 .../nodes/decisions/DEC-MPCOPY-UNDO-MATCH.json     | 30 ++++++++++
 .../nodes/decisions/DEC-MPCOPY-UNDO-RESTORE.json   | 33 +++++++++++
 .../nodes/decisi
... [5859 more characters]
````
</details>
<details><summary>result, 15732 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. For a whole product: a feature per user-visible capability, shared rules as policies and decisions that constrain the feature or layer they cover, scaffolding as a foundation.
1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `minimalism.md#2-executable-verification`). `command` is only what to run, ready to copy; `asserts` lists what it must prove, one entry for every property the node states: `ursus new ... --verification CMD --assert P1 --assert P2`. More checks go into the node file (docs `node-types.md#verification-entries`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. One link per fact: a behavior that `implements` a contract or domain gets its text in `context`, no extra `constrains` needed. A rule in one node's `constraints` binds that node only; a rule for several nodes is its own node with `constrains`. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one. Unrelated decisions side by side are fine, but `check` does not notice two that compete: look at the rules in `ursus context` for that.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not ref
... [13232 more characters]
````
</details>

**9. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; sed -n 1,140p tests/fixtures/fixture_users.py; sed -n 230,262p tests/fixtures/fixture_users.py
````
<details><summary>result, 26140 chars</summary>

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
... [23640 more characters]
````
</details>

**10. Bash** 
````
sed -n 80,140p mealie/services/backups_v2/alchemy_exporter.py; sed -n 140,200p mealie/services/backups_v2/alchemy_exporter.py; cat mealie/db/models/_model_base.py; cat mealie/alembic/versions/2026-11-25*; cat mealie/repos/repository_factory.py | sed -n 450,465p; grep -n "def t\b\|def t(" -A25 mealie/lang/providers.py mealie/pkgs/i18n/json_provider.py 2>/dev/null | head -50; grep -rn "class NaiveDateTime" -A25 mealie/db/models; grep -n "def publish_event" -A30 mealie/routes/_base/base_controllers.py; grep -rn "mealplan\|GroupMealPlan" tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/test_alembic.py | head; sed -n 1,80p tests/unit_tests/test_alembic.py
````
<details><summary>result, 17425 chars</summary>

````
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
        if not fk_value:
            return True

        foreign_table_name = fk.column.table.name
        foreign_field_name = fk.column.name

        for row in db_dump.get(foreign_table_name, []):
            if row[foreign_field_name] == fk_value:
                return True

        return False

    def convert_types(self, data: dict) -> dict:
        """
        walks the dictionary to restore all things that look like string representations of their complex types
        used in the context of reading a json file into a database via SQLAlchemy.
        """
        for key, value in data.items():
            if isinstance(value, dict):
                data = self.convert_types(value)
            elif isinstance(value, list):  # assume that this is a list of dictionaries
                data[key] = [self.convert_types(item) for item in value]
            elif isinstance(value, str):
                if self.is_uuid(value):
                    # convert the data to the current database's native GUID type
                    data[key] = GUID.convert_value_to_guid(value, self.engine.dialect)
                if key in self.look_for_datetime:
                    data[key] = self.DateTimeParser(dt=value).dt
                if key in self.look_for_date:
                    data[key] = self.DateTimeParser(date=value).date
                if key in self.look_for_time:
                    data[key] = self.DateTimeParser(time=value).time
        return data

    def clean_rows(self, db_dump: dict[str, list[dict]], table: Table, rows: list[dict]) -> list[dict]:
        """
        Checks rows against foreign key restraints and removes any rows that would violate them
        """

        fks = table.foreign_keys

        valid_rows = []
        valid_rows = []
        for row in rows:
            is_valid_row = True
            for fk in fks:
                fk_value = row.get(fk.parent.name)
                i
... [14925 more characters]
````
</details>

**11. Bash** 
````
grep -ln "create_table" mealie/alembic/versions/* | tail -3; f=$(grep -ln "create_table" mealie/alembic/versions/* | tail -1); cat $f; cat mealie/db/models/_model_utils/datetime.py; sed -n 40,70p mealie/db/models/_model_utils/datetime.py; cat mealie/db/models/_model_utils/guid.py | head -60; cat mealie/db/models/_all_models.py; grep -rn "create_all\|alembic" mealie/db/init_db.py; grep -n "_parse_plurals" -A20 mealie/pkgs/i18n/json_provider.py | tail -20; grep -n "def integration_id\|class BaseCrudController" -B3 -A12 mealie/routes/_base/base_controllers.py
````
<details><summary>result, 12022 chars</summary>

````
mealie/alembic/versions/2026-09-03-14.20.00_f2191b69db2e_add_ingredient_substitutions.py
mealie/alembic/versions/2026-09-13-00.03.01_3527efeeec34_add_recipe_note_ref_link.py
mealie/alembic/versions/2026-10-15-20.11.05_a91720b8a7e7_add_ai_prompt_overrides.py
"""add ai prompt overrides

Revision ID: a91720b8a7e7
Revises: 1e69ea7cd45e
Create Date: 2026-10-15 20:11:05.993785

"""

import hashlib
from pathlib import Path

import sqlalchemy as sa
from alembic import op
from pydantic_settings import BaseSettings, SettingsConfigDict

import mealie.db.migration_types
from mealie.core.config import ENV
from mealie.core.root_logger import get_logger
from mealie.core.settings.settings import get_secrets_dir
from mealie.db.models._model_utils.guid import GUID

# revision identifiers, used by Alembic.
revision = "a91720b8a7e7"
down_revision: str | None = "1e69ea7cd45e"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None

logger = get_logger()

BUILT_IN_PROMPTS_DIR = Path(__file__).resolve().parents[2] / "services" / "openai" / "prompts"

# Custom prompt file (relative to OPENAI_CUSTOM_PROMPT_DIR) -> prompt name, as of this revision.
# general/debug.txt is no longer customizable, and files for prompts that were already removed are ignored.
LEGACY_PROMPT_FILES = {
    "recipes/build-recipe.txt": "recipes.build-recipe",
    "recipes/parse-recipe-ingredients.txt": "recipes.parse-recipe-ingredients",
    "recipes/parse-recipe-video.txt": "recipes.parse-recipe-video",
    "recipes/resolve-organizers.txt": "recipes.resolve-organizers",
    "recipes/translate-recipe.txt": "recipes.translate-recipe",
    "recipes/compile-source.txt": "system.compile-source",
    "general/transcribe-audio.txt": "system.transcribe-audio",
}


class LegacyPromptSettings(BaseSettings):
    OPENAI_CUSTOM_PROMPT_DIR: str | None = None

    model_config = SettingsConfigDict(extra="ignore")


def get_custom_prompt_dir() -> Path | None:
    settings = LegacyPromptSettings(
        _env_file=ENV,
        _env_file_encoding="utf-8",
        _secrets_dir=get_secrets_dir(),
    )
    if not settings.OPENAI_CUSTOM_PROMPT_DIR:
        return None

    custom_dir = Path(settings.OPENAI_CUSTOM_PROMPT_DIR)
    if not custom_dir.is_dir():
        logger.warning(f"OPENAI_CUSTOM_PROMPT_DIR is not a directory, skipping custom prompts: {custom_dir}")
        return None

    return custom_dir


def read_custom_prompts(custom_dir: Path) -> dict[str, str]:
    """Prompt nam
... [9522 more characters]
````
</details>

I'm reading the model helpers, then writing the code. A first version of the copy route already exists, so this is mostly reworking it and adding the undo.


**12. Bash** 
````
cat mealie/db/models/_model_utils/auto_init.py; grep -rn "expire_on_commit\|autoflush" mealie/db/db_setup.py; grep -rn "PRAGMA\|foreign_keys" mealie/db/db_setup.py
````
<details><summary>result, 9760 chars</summary>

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
... [7260 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/impl.py <<'EOF'
import pathlib, re

def sub(path, old, new, count=1):
    p = pathlib.Path(path)
    s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

m = "mealie/db/models/household/mealplan.py"
sub(m, "Float, ForeignKey, Integer, String, Table, UniqueConstraint, orm", "Float, ForeignKey, Integer, String, Table, Text, UniqueConstraint, orm")
sub(m, "from .._model_utils.auto_init import auto_init\n", "from .._model_utils.auto_init import auto_init\nfrom .._model_utils.datetime import NaiveDateTime\n")
p = pathlib.Path(m)
p.write_text(p.read_text() + '''

class GroupMealPlanCopy(SqlAlchemyBase, BaseMixins):
    """A record of one meal plan copy, from which it can be undone. `id` is the public copy id."""

    __tablename__ = "group_meal_plan_copies"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)

    # no foreign keys, so old records never block deleting a group, household or user
    group_id: FilterableColumn[GUID] = mapped_column(GUID, nullable=False)
    household_id: FilterableColumn[GUID] = mapped_column(GUID, nullable=False)
    user_id: FilterableColumn[GUID] = mapped_column(GUID, nullable=False)

    undone_at: FilterableColumn[datetime.datetime | None] = mapped_column(NaiveDateTime, nullable=True)
    snapshot: Mapped[str] = mapped_column(Text, nullable=False)
    """JSON the application serialises itself; a JSON column would not survive a backup restore"""

    @auto_init()
    def __init__(self, **_) -> None:
        pass
''')

i = "mealie/db/models/household/__init__.py"
sub(i, "GroupMealPlan, GroupMealPlanRules", "GroupMealPlan, GroupMealPlanCopy, GroupMealPlanRules")
sub(i, '    "GroupMealPlan",\n', '    "GroupMealPlan",\n    "GroupMealPlanCopy",\n')

pathlib.Path("mealie/alembic/versions/2026-12-22-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py").write_text('''"""add meal plan copies

Revision ID: 5b0e7c2a9d41
Revises: a136609cde0f
Create Date: 2026-12-22 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

import mealie.db.migration_types

# revision identifiers, used by Alembic.
revision = "5b0e7c2a9d41"
down_revision: str | None = "a136609cde0f"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    op.create_table(
        "group_meal_plan_copies",
        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
        sa.Column("group_id", mealie.db.migration_types.GUID(), nullable=False),
        sa.Column("household_id", mealie.db.migration_types.GUID(), nullable=False),
        sa.Column("user_id", mealie.db.migration_types.GUID(), nullable=False),
        sa.Column("undone_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
        sa.Column("snapshot", sa.Text(), nullable=False),
        sa.Column("created_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
        sa.Column("update_at", mealie.
... [18110 more characters]
````
<details><summary>result, 1098 chars</summary>

````
INFO     2026-12-22T16:44:28 - Generating pytest routes...
WARNING  2026-12-22T16:44:28 - Secrets directory '/run/secrets' does not exist
WARNING  2026-12-22T16:44:28 - Secrets directory '/run/secrets' does not exist
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/mealplan.py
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
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-22-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py
ls: cannot access 'frontend/node_modules': No such file or directory
ls: cannot access 'frontend/app/node_modules': No such file or directory
````
</details>

**14. Bash** 
````
git checkout mealie/schema/_mealie mealie/schema/admin mealie/schema/group mealie/schema/household mealie/schema/openai mealie/schema/recipe mealie/schema/response mealie/schema/user; git diff mealie/schema/meal_plan/__init__.py tests/utils
python3 - <<'EOF'
import pathlib
p=pathlib.Path("mealie/repos/repository_meals.py"); s=p.read_text()
a=s.index("class _CopiedEntry"); b=s.index("def _meal(")
s=s[:a]+s[a:b].replace("UUID4","UUID")+s[b:]
s=s.replace("from typing import Any\n","from typing import Any\nfrom uuid import UUID\n")
p.write_text(s)
EOF
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -15
````
<details><summary>result, 2786 chars</summary>

````
Updated 8 paths from the index
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 2af28d8..7babf24 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -4,11 +4,13 @@ from .new_meal import (
     PlanEntryCopyCreate,
     PlanEntryCopyMode,
     PlanEntryCopyOut,
+    PlanEntryCopyUndoOut,
     PlanEntryCreate,
     PlanEntryOut,
     PlanEntryPagination,
     PlanEntryReorderUpdate,
     PlanEntrySave,
+    PlanEntrySkipped,
     PlanEntryType,
     PlanEntryUpdate,
     RandomPlanEntryCreate,
@@ -25,11 +27,13 @@ __all__ = [
     "PlanEntryCopyCreate",
     "PlanEntryCopyMode",
     "PlanEntryCopyOut",
+    "PlanEntryCopyUndoOut",
     "PlanEntryCreate",
     "PlanEntryOut",
     "PlanEntryPagination",
     "PlanEntryReorderUpdate",
     "PlanEntrySave",
+    "PlanEntrySkipped",
     "PlanEntryType",
     "PlanEntryUpdate",
     "RandomPlanEntryCreate",
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..372c243 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -429,6 +429,11 @@ def households_events_notifications_item_id_test(item_id):
     return f"{prefix}/households/events/notifications/{item_id}/test"
 
 
+def households_mealplans_copy_copy_id_undo(copy_id):
+    """`/api/households/mealplans/copy/{copy_id}/undo`"""
+    return f"{prefix}/households/mealplans/copy/{copy_id}/undo"
+
+
 def households_mealplans_ical_token(token):
     """`/api/households/mealplans/ical/{token}`"""
     return f"{prefix}/households/mealplans/ical/{token}"
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
713 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_meals.py:65:73: UP037 [*] Remove quotes from type annotation
Found 1 error.
[*] 1 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_meals.py: error: Variable "mealie.repos.repository_meals._RemovedEntry.date" is not valid as a type  [valid-type]
mealie/repos/repository_meals.py: note: See https://mypy.readthedocs.io/en/stable/common_issues.html#variables-vs-type-aliases
mealie/repos/repository_meals.py:47
... [286 more characters]
````
</details>

**15. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("mealie/repos/repository_meals.py"); s=p.read_text()
a=s.index("class _CopiedEntry"); b=s.index("class _RemovedEntry")
block=s[a:b].replace("datetime | None","dt.datetime | None").replace("date: date\n","date: dt.date\n").replace("end_date: date | None","end_date: dt.date | None")
s=s[:a]+block+s[b:]
s=s.replace('-> "_RemovedEntry":','-> _RemovedEntry:').replace("    update_at: datetime | None\n","    update_at: dt.datetime | None\n")
s=s.replace("from typing import Any\n","from typing import Any\n",1).replace("from datetime import UTC, date, datetime, timedelta\n","import datetime as dt\nfrom datetime import UTC, date, datetime, timedelta\n")
p.write_text(s)
EOF
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5
````
<details><summary>result, 496 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
713 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 491 source files
````
</details>

Code passes ruff and mypy. Now the tests: I'll bring the old ones to the new contract and add the undo tests the nodes name.


**16. Bash** 
````
cat > /tmp/tests.py <<'EOF'
import pathlib

P = pathlib.Path("tests/integration_tests/user_household_tests/test_group_mealplan_copy.py")
s = P.read_text()

def sub(old, new, count=1):
    global s
    assert s.count(old) >= 1, old
    s = s.replace(old, new, count)

def replace_test(name, next_marker, new):
    global s
    a = s.index(f"def {name}(")
    b = s.index(next_marker, a)
    s = s[:a] + new.strip("\n") + "\n\n\n" + s[b:]

sub('''from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event, select

from mealie.db.db_setup import session_context
from mealie.db.models.household import GroupMealPlan
''', '''from datetime import date, timedelta
from uuid import UUID

import pytest
from fastapi.encoders import jsonable_encoder
from fastapi.testclient import TestClient
from sqlalchemy import event, func, select
from sqlalchemy.orm import Session

from mealie.core.config import get_app_settings
from mealie.db.db_setup import session_context
from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import GroupMealPlan, GroupMealPlanCopy
from mealie.db.models.users.users import User
''')
sub("from mealie.services.event_bus_service.event_bus_service", "from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter\nfrom mealie.services.event_bus_service.event_bus_service")

sub('''def test_copy_mealplan_contract(''', '''def undo_copy(api_client: TestClient, user: TestUser, copy_id: str):
    return api_client.post(api_routes.households_mealplans_copy_copy_id_undo(copy_id), headers=user.token)


def undo_ok(api_client: TestClient, user: TestUser, copy_id: str) -> dict:
    response = undo_copy(api_client, user, copy_id)
    assert response.status_code == 200, response.text
    return response.json()


def delete_entry(api_client: TestClient, user: TestUser, entry: dict) -> None:
    response = api_client.delete(api_routes.households_mealplans_item_id(entry["id"]), headers=user.token)
    assert response.status_code == 200


def reorder(api_client: TestClient, user: TestUser, *days: tuple[date, list[dict]]) -> None:
    response = api_client.put(
        f"{api_routes.households_mealplans}/reorder",
        headers=user.token,
        json=[{"date": when.isoformat(), "entryIds": [x["id"] for x in entries]} for when, entries in days],
    )
    assert response.status_code == 204, response.text


def rows(entries: list[dict]) -> dict[int, dict]:
    """Everything stored about the entries except their position, which is only meaningful for ordering"""
    with session_context() as session:
        found = session.scalars(select(GroupMealPlan).where(GroupMealPlan.id.in_([x["id"] for x in entries])))
        return {
            row.id: {c.key: getattr(row, c.key) for c in GroupMealPlan.__table__.columns if c.key != "position"}
            for row in found
        }


def ids_and_positions(entries: list[dict]) -> list[tuple[int, int]]:
    retur
... [29254 more characters]
````
<details><summary>result, 6430 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 221 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
277:def admin_users_item_id(item_id):
            response = api_client.put(
                api_routes.households_mealplans_item_id(copies[title]["id"]),
                json={**copies[title], **change},
                headers=unique_user.token,
            )
            assert response.status_code == 200, response.text
        elsewhere = day(target, 20)
        reorder(api_client, unique_user, (day(target, 2), []), (elsewhere, [copies["moved"]]))
        reorder(api_client, unique_user, (day(target, 3), [copies["swapped 2"], copies["swapped 1"]]))
        create_entry(api_client, unique_user, day(target, 4), "before shifted", entryType="breakfast")
        delete_entry(api_client, unique_user, copies["deleted"])
        # the newest entry is deleted, so its id is handed out again to an otherwise identical one
        delete_entry(api_client, unique_user, copies["reused"])
        reused = create_entry(api_client, unique_user, day(target, 6), "reused")
>       assert reused["id"] == copies["reused"]["id"]
E       assert 152 == 150

tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:697: AssertionError
----------------------------- Captured stdout call -----------------------------
[INFO|_client|L1085] 2026-12-22T16:46:22: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-22T16:46:22: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-22T16:46:22: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-22T16:46:22: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-22T16:46:22: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-22T16:46:22: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-22T16:46:22: HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-22T16:46:22: HTTP Req
... [3930 more characters]
````
</details>

**17. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"); s=p.read_text()
a=s.index('    create_entry(api_client, unique_user, day(target, 4), "before shifted"')
b=s.index('    result = undo_ok(api_client, unique_user, body["copyId"])', a)
s=s[:a]+'''    # the newest entry is deleted, so its id is handed out again to an otherwise identical one
    delete_entry(api_client, unique_user, copies["reused"])
    reused = create_entry(api_client, unique_user, day(target, 6), "reused")
    assert reused["id"] == copies["reused"]["id"]
    create_entry(api_client, unique_user, day(target, 4), "before shifted", entryType="breakfast")
    delete_entry(api_client, unique_user, copies["deleted"])

'''+s[b:]
p.write_text(s)
EOF
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py -q -p no:cacheprovider 2>&1 | grep -E "^E |^>|passed|failed|FAILED|test_group_mealplan_copy.py:" | head -60
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**18. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py -p no:cacheprovider 2>&1 | grep -E "^E |^>|passed|failed|FAILED|PASSED|test_group_mealplan_copy.py|rror" | grep -v "HTTP Request" | tail -60; grep -n addopts -A5 pyproject.toml
````
<details><summary>result, 206 chars</summary>

````
31 passed in 7.49s
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
112-python_files = 'test_*'
113-python_functions = 'test_*'
````
</details>

All 31 pass. Next I'll check that the tests can actually fail, by breaking each stated property in turn and rerunning them.


**19. Bash** 
````
cat > /tmp/mutate.py <<'EOF'
import pathlib, subprocess
R="mealie/repos/repository_meals.py"; C="mealie/routes/households/controller_mealplan.py"; S="mealie/schema/meal_plan/new_meal.py"
M=[
 ("replace keeps staying positions", R, "next_positions[key] = entry.position + 1", "next_positions[key] = entry.position + 2", "keeps_manual or gap"),
 ("replace whole day", R, "and _meal(entry) in copied_meals", "and any(m[0] == entry.date for m in copied_meals)", "replace or week"),
 ("meal ignores list", R, "return (entry.date, entry.end_date is not None, entry.entry_type)", "return (entry.date, False, entry.entry_type)", "week"),
 ("skip lists all target meals", R, "left_out = copied_meals & {_meal(x) for x in targets}", "left_out = {_meal(x) for x in targets}", "skip"),
 ("skipped order", R, "key=lambda x: (x[0], type_order.index(x[1])),", "key=lambda x: (x[0], x[1]),", "skip"),
 ("skipped dup", R, "{(day, PlanEntryType(entry_type)) for day, _, entry_type in left_out}", "[(day, PlanEntryType(entry_type)) for day, _, entry_type in left_out]", "week or skip or overlap"),
 ("no record rollback", R, "            self.session.add(record)\n            self.session.flush()\n", "            self.session.commit()\n            self.session.add(record)\n            self.session.flush()\n", "test_copy_mealplan_is_atomic"),
 ("match ignores title", R, "_CopiedEntry.model_validate(x) == written[x.id]", "_CopiedEntry.model_validate(x).model_copy(update={'title': ''}) == written[x.id].model_copy(update={'title': ''})", "keeps_changed"),
 ("match ignores created_at", R, "_CopiedEntry.model_validate(x) == written[x.id]", "_CopiedEntry.model_validate(x).model_copy(update={'created_at': None}) == written[x.id].model_copy(update={'created_at': None})", "keeps_changed"),
 ("match compares position", R, "unchanged = [x for x in entries if _CopiedEntry.model_validate(x) == written[x.id]]", "unchanged = [x for x in entries if _CopiedEntry.model_validate(x) == written[x.id] and x.created_at == x.update_at]", "keeps_changed"),
 ("removed order", R, "removed_ids = sorted(x.id for x in unchanged)", "removed_ids = sorted((x.id for x in unchanged), reverse=True)", "removes_copies"),
 ("restore first", R, "            entries.insert(index, (", "            entries.insert(0, (", "restores"),
 ("restore at end", R, "entries.insert(index, (", "entries.append((", "restores"),
 ("restore new ids", R, "if former.id in taken_ids:", "if True:", "restores"),
 ("restore one flush", R, "        self.session.add_all(keep_id)\n        self.session.flush()\n        self.session.add_all(new_id)", "        self.session.add_all(new_id)\n        self.session.flush()\n        self.session.add_all(keep_id)", "restores"),
 ("lose update_at", R, 'exclude={"id", "predecessors"}', 'exclude={"id", "predecessors", "update_at"}', "restores"),
 ("lose created_at", R, 'exclude={"id", "predecessors"}', 'exclude={"id", "predecessors", "created_at"}', "restores"),
 ("no recipe check", R, "if entry.recipe_id is not N
... [2686 more characters]
````
<details><summary>result, 1235 chars</summary>

````
replace keeps staying positions CAUGHT
replace whole day CAUGHT
meal ignores list CAUGHT
skip lists all target meals CAUGHT
skipped order SURVIVED rc=0
skipped dup SURVIVED rc=0
no record rollback CAUGHT
match ignores title CAUGHT
match ignores created_at CAUGHT
match compares position CAUGHT
removed order CAUGHT
restore first CAUGHT
restore at end CAUGHT
restore new ids CAUGHT
restore one flush CAUGHT
lose update_at CAUGHT
lose created_at CAUGHT
no recipe check CAUGHT
no owner household CAUGHT
no owner check CAUGHT
no household 404 CAUGHT
no maker CAUGHT
expiry first CAUGHT
unconditional mark CAUGHT
23h CAUGHT
25h CAUGHT
undo early commit CAUGHT
restored order CAUGHT
32 days CAUGHT
undo event CAUGHT
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/mealplan.py
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-22-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py
````
</details>

Two mutations survived: the ordering of `skipped` by meal type, and listing a meal only once. I'm adding assertions for both.


**20. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"); s=p.read_text()
a=s.index("def test_copy_mealplan_week_entries(")
m=s.index('    # replace: a week dinner removes only', a)
s=s[:m]+'''    # a meal left out both as a day and as a week meal is listed once
    skip_target = date(2106, 9, 21)
    create_entry(api_client, unique_user, skip_target, "old day", entryType="dinner")
    create_entry(api_client, unique_user, skip_target, "old week", week=True, entryType="dinner")
    body = copy_entries(api_client, unique_user, source, source, skip_target, "skip")
    assert body["created"] == []
    assert body["skipped"] == [{"date": skip_target.isoformat(), "entryType": "dinner"}]

'''+s[m:]
a=s.index("def test_copy_mealplan_skip(")
b=s.index("def test_copy_mealplan_week_entries(")
block=s[a:b].rstrip("\n")+'''

    # meal types keep their declared order, which isn't the alphabetical one
    source, target = date(2105, 8, 1), date(2105, 9, 1)
    types = ["breakfast", "lunch", "dinner", "side", "snack", "drink", "dessert"]
    for entry_type in reversed(types):
        create_entry(api_client, unique_user, source, "new", entryType=entry_type)
        create_entry(api_client, unique_user, target, "old", entryType=entry_type)

    body = copy_entries(api_client, unique_user, source, source, target, "skip")

    assert [x["entryType"] for x in body["skipped"]] == types


'''
s=s[:a]+block+s[b:]
p.write_text(s)
EOF
python3 - <<'EOF'
import pathlib
p=pathlib.Path("/tmp/mutate.py"); s=p.read_text()
s=s.replace("for name, f, old, new, k in M:","M=[m for m in M if m[0].startswith('skipped')]\nfor name, f, old, new, k in M:"); p.write_text(s)
EOF
timeout 590 python3 /tmp/mutate.py
uv run --frozen ruff format tests; uv run --frozen ruff check mealie tests
uv run --frozen pytest -n 3 -p no:cacheprovider tests/integration_tests/user_household_tests/ tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/services_tests/event_bus_service 2>&1 | tail -8
uv run --frozen pytest -n 3 -p no:cacheprovider tests/unit_tests tests/integration_tests/user_tests 2>&1 | tail -8; grep -rln "app.routes" tests | head; git status --short
````
<details><summary>result, 2760 chars</summary>

````
skipped order CAUGHT
skipped dup CAUGHT
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
222 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|migration|L611] 2026-12-22T16:54:14: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-22T16:54:14: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-22T16:54:14: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-22T16:54:14: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-22T16:54:14: Running upgrade a136609cde0f -> 5b0e7c2a9d41, add meal plan copies
[INFO|init_db|L134] 2026-12-22T16:54:14: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-22T16:54:14: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-22T16:54:14: Generating Default User
[INFO|migration|L611] 2026-12-22T16:55:35: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-22T16:55:35: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-22T16:55:35: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-22T16:55:35: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-22T16:55:35: Running upgrade a136609cde0f -> 5b0e7c2a9d41, add meal plan copies
[INFO|init_db|L134] 2026-12-22T16:55:35: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-22T16:55:35: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-22T16:55:36: Generating Default User
tests/integration_tests/test_route_permissions.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/mealplan.py
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
 M tests/utils/a
... [260 more characters]
````
</details>

The tail cut off the test totals, so I'm rerunning with output filtered to the results, including the route permission tests.


**21. Bash** 
````
timeout 590 uv run --frozen pytest -n 3 -p no:cacheprovider tests/integration_tests/user_household_tests/ tests/unit_tests tests/integration_tests/test_route_permissions.py 2>&1 | grep -E "^FAILED|^ERROR|[0-9]+ (passed|failed)" | tail -30
````
<details><summary>result, 3097 chars</summary>

````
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
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fresh basil or 2 tablespoons dried basil-1 cup fresh basil or 2 tablespoons dried basil]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[3 tablespoons (42g) water, at room temperature-expec
... [597 more characters]
````
</details>

The 20 failures are all in the NLP ingredient parser. I'll confirm the cause, then record in the graph the one rule I had to interpret and the new test coverage.


**22. Bash** 
````
uv run --frozen pytest -p no:cacheprovider 'tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser' 2>&1 | grep -E "^E |Error" | sort | uniq -c | head -8
cd specgraph/nodes; cat decisions/DEC-MPCOPY-UNDO-RESTORE.json behaviors/MPCOPY-07.json behaviors/MPCOPY-02.json; cat decisions/DEC-MPCOPY-SLOTS.json
````
<details><summary>result, 7057 chars</summary>

````
     20                         # so the eventual LookupError isn't misleading.
     20                         except OSError:
     20                         except PermissionError as e:
     20                 except LookupError as e:
     20                 except OSError:
     20                 except PermissionError as e:
     20             except OSError:
     20             raise ValueError(f"Unsafe resource path: {resource_name!r}")
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DEC-MPCOPY-UNDO-RESTORE",
  "type": "decision",
  "title": "How replaced entries come back",
  "statement": "Every entry replace removed is brought back, also when a changed copy or a newer entry now holds the same meal. It keeps its date, end_date, entry_type, title, text, recipe_id, recipe_scale, user_id, group_id, created_at and update_at, and its old id if no entry has that id now (otherwise it gets a new one). It is not brought back if its recipe no longer exists, or its owner no longer exists or is no longer in the copy's household; the undo still succeeds. Place: in its list (date, day or week), entries are inserted in their former order, each directly after the nearest of its recorded predecessors that is now in that list (matched by id and created_at), or first if there is none; then the list is numbered 0..n-1. Undos of several copies each reverse only their own record against the plan as it is then, in whatever order they are made.",
  "category": "interface",
  "verification": [
    "Covered by the test of MPCOPY-12."
  ],
  "metadata": {
    "rationale": "Not settled by the request; decided by the spec author. Without later changes this gives exactly the former order, and it stays well defined after others add or reorder entries. An entry whose recipe or owner is gone would have been deleted or moved with them had replace not removed it. Keeping the id and created_at lets an earlier copy's undo still recognise an entry that a later copy removed and its undo brought back. One consequence is accepted: undoing a later replace can bring back entries of an earlier copy that was already undone.",
    "rejected_alternatives": [
      {
        "title": "Restore the old position numbers",
        "reason": "Numbers are shifted by later additions and reorders, so they can collide or land in the wrong place."
      },
      {
        "title": "Restore with new ids always",
        "reason": "An earlier copy could no longer recognise its own 
... [4557 more characters]
````
</details>

**23. Bash** 
````
cd /work/mealie && uv run --frozen pytest -p no:cacheprovider 'tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser' 2>&1 | grep -E "LookupError:|Resource .* not found" | sort | uniq -c | head -4
python3 - <<'EOF'
import json, pathlib
N=pathlib.Path("specgraph/nodes")
def edit(f, fn):
    p=N/f; d=json.loads(p.read_text()); fn(d); p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
F="tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
cmd=lambda t: f"uv run --frozen pytest '{F}::{t}'"

def restore(d):
    d["statement"]=d["statement"].replace("(matched by id and created_at), or first", "(matched by id and created_at; a predecessor this undo brought back counts under its recorded id and created_at, also if it got a new id), or first")
edit("decisions/DEC-MPCOPY-UNDO-RESTORE.json", restore)
edit("behaviors/MPCOPY-12.json", lambda d: d["verification"][0]["asserts"].append("of two removed neighbours, the second still follows the first when the first comes back under another id"))
edit("behaviors/MPCOPY-07.json", lambda d: d["verification"].append({"command":cmd("test_copy_mealplan_onto_itself"),"asserts":["with targetStartDate equal to startDate, replace recreates the entry with the caller as owner, skip creates nothing and lists the meal, and append duplicates"]}))
edit("behaviors/MPCOPY-02.json", lambda d: (d["verification"][0]["asserts"].append("when no entry stays in the target list, the copies start at position 0"), d["verification"].append({"command":cmd("test_copy_mealplan_appends_after_position_gap"),"asserts":["after a delete left a gap in the positions, the copy goes after the highest position, not at the number of entries"]})))
def api(d):
    d["verification"] += [
      {"command":cmd("test_copy_mealplan_skip"),"asserts":["`skipped` is ordered by date, then by the declaration order of PlanEntryType for all seven types"]},
      {"command":cmd("test_copy_mealplan_week_entries"),"asserts":["a (date, entryType) whose day meal and week meal were both left out is listed once"]},
    ]
edit("api_contracts/API-MPCOPY.json", api)
EOF
ursus fmt; ursus pin; ursus check --strict; ursus fmt --check && echo fmtok; for n in DEC-MPCOPY-UNDO-RESTORE MPCOPY-12 MPCOPY-07 MPCOPY-02 API-MPCOPY; do echo "== $n"; ursus affected $n; done; git diff --stat
````
<details><summary>result, 1740 chars</summary>

````
     20                 f"Resource '{resource_zipname}' not found.\n"
     20                 f"Resource entry '{resource_name}' not found in installed package "
     20 E         Resource 'averaged_perceptron_tagger_eng' not found.
     20 E       LookupError: 
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
fmtok
== DEC-MPCOPY-UNDO-RESTORE
constrained	MPCOPY-12	0	Undo brings back what replace removed
== MPCOPY-12
dependents	MPCOPY-16	1	A failed undo changes nothing
== MPCOPY-07
== MPCOPY-02
== API-MPCOPY
implementers	MPCOPY-01	1	Copy shifts every entry and keeps its content
implementers	MPCOPY-03	1	Mode replace removes only the meals the copy brings
implementers	MPCOPY-04	1	Mode skip leaves out the meals the target already has
 mealie/core/exceptions.py                          |  16 +
 mealie/db/models/household/__init__.py             |   3 +-
 mealie/db/models/household/mealplan.py             |  24 +-
 mealie/repos/repository_meals.py                   | 279 ++++++++--
 mealie/routes/households/controller_mealplan.py    |  37 +-
 mealie/schema/meal_plan/__init__.py                |   4 +
 mealie/schema/meal_plan/new_meal.py                |  16 +-
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 specgraph/nodes/api_contracts/API-MPCOPY.json      |  12 +
 specgraph/nodes/behaviors/MPCOPY-02.json           |   9 +-
 specgraph/nodes/behaviors/MPCOPY-07.json           |   6 +
 specgraph/nodes/behaviors/MPCOPY-12.json           |   3 +-
 .../nodes/decisions/DEC-MPCOPY-UNDO-RESTORE.json   |   2 +-
 .../test_group_mealplan_copy.py                    | 597 +++++++++++++++++++--
 tests/utils/api_routes/__init__.py                 |   5 +
 15 files changed, 926 insertions(+), 88 deletions(-)
````
</details>

**24. Bash** 
````
python3 - <<'EOF'
import json, pathlib
p=pathlib.Path("specgraph/nodes/decisions/DEC-MPCOPY-UNDO-STATUS.json"); d=json.loads(p.read_text())
d["constraints"].append("409 and 410 carry a plain English string as `detail`, as the 409 of reorder does; 403 and 404 carry no message.")
p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
EOF
ursus fmt; ursus check --strict; ursus affected DEC-MPCOPY-UNDO-STATUS; grep -n "Writing Style" -A30 CONTRIBUTING.md
mkdir -p /work/handoff; cat >> /work/handoff/worklog.md <<'EOF'
# Work log: U1 meal plan copy and undo

- **DEC-MPCOPY-UNDO-RESTORE** (implementing the placement). The node matches predecessors "by id and created_at" but does not say whether a predecessor that this undo restored under a new id still counts. Read literally, two removed neighbours could swap, against MPCOPY-12. Source: own assumption (it counts under its recorded key). Recorded in the node and tested. Minor.
- **DEC-MPCOPY-UNDO-STATUS** (controller). The node gives the statuses but not the response bodies for 409 and 410. Source: code (`PUT /reorder` uses a plain English `detail`). Followed that and recorded it in the node. Minor.
- **Full test run** (`pytest tests/unit_tests ...`). 20 tests in `test_nlp_parser.py` fail: the NLTK resource `averaged_perceptron_tagger_eng` is not installed on this workstation. Unrelated to the change; left as is. Minor.
EOF
grep -n "" /dev/null
````
<details><summary>result, 2671 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
constrained	MPCOPY-13	0	Only the maker can undo a copy
constrained	MPCOPY-14	0	A copy can be undone only once
constrained	MPCOPY-15	0	A copy can be undone for 24 hours
20:## Writing Style
21-This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.
22-
23-**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.
24-
25-**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:
26-
27-- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
28-- Use one word for one meaning. Do not vary synonyms for style.
29-- Use active voice only. Do not use passive constructions.
30-- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
31-- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
32-- Put one instruction in each sentence.
33-- Do not use idioms, metaphors, or hedging.
34-- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
35-- Write comments that document what the code does only when the code is not self-documenting.
36-
37-The goal is text that each reviewer can understand in one read.
38-
39-### UI Text
40-New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.
41-
42-- Write what a person would naturally say on that screen. Read the string out loud in context.
43-- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
44-- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
45-- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
46-- Only edit `en-US.json`. All other locales are managed through Crowdin.
47-
48-### Tooltips and Hover
49-Tooltips and control
... [171 more characters]
````
</details>

**25. Bash** 
````
cat > /tmp/msg <<'EOF'
feat: copy the meal plan meal by meal, and undo a copy

Mode replace and mode skip now compare meals. A meal is a date, a day or week list, and an entry type.
The copy response gives `copyId` and `skipped`. It no longer gives `skippedDays`.
The new route `POST /api/households/mealplans/copy/{copyId}/undo` reverses a copy for 24 hours.
A new table, `group_meal_plan_copies`, keeps the data for the undo.

I did not run the TypeScript type generator. The frontend dependencies are not installed.
`frontend/app/lib/api/types/` is unchanged.

Open decisions:
- A predecessor that returns with a new id still counts as a predecessor. The alternative is to ignore it. (DEC-MPCOPY-UNDO-RESTORE)
- The 409 and 410 responses have a plain English `detail`. The alternative is a translated message. (DEC-MPCOPY-UNDO-STATUS)
EOF
uv run --frozen ruff check mealie tests 2>&1 | tail -1
uv run --frozen ruff format --check mealie tests 2>&1 | tail -1
uv run --frozen mypy mealie 2>&1 | tail -1
uv run --frozen pytest -p no:cacheprovider tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan.py 2>&1 | tail -1
git add -A && git commit -qF /tmp/msg && git status --short && git log --oneline | head -1 && ursus sync --code mealie tests; ursus check --strict
````
<details><summary>result, 1035 chars</summary>

````
All checks passed!
713 files already formatted
Success: no issues found in 491 source files
74 passed in 9.86s
ae7aca7 feat: copy the meal plan meal by meal, and undo a copy
error: git rev-list --no-merges --reverse tests: usage: git rev-list [<options>] <commit>... [--] [<path>...]

  limiting output:
    --max-count=<n>
    --max-age=<epoch>
    --min-age=<epoch>
    --sparse
    --no-merges
    --min-parents=<n>
    --no-min-parents
    --max-parents=<n>
    --no-max-parents
    --remove-empty
    --all
    --branches
    --tags
    --remotes
    --stdin
    --exclude-hidden=[fetch|receive|uploadpack]
    --quiet
  ordering output:
    --topo-order
    --date-order
    --reverse
  formatting output:
    --parents
    --children
    --objects | --objects-edge
    --disk-usage[=human]
    --unpacked
    --header | --pretty
    --[no-]object-names
    --abbrev=<n> | --no-abbrev
    --abbrev-commit
    --left-right
    --count
  special purpose:
    --bisect
    --bisect-vars
    --bisect-all
ok: 0 error(s), 0 warning(s)
````
</details>

**26. Bash** 
````
ursus sync --code mealie --code tests; echo rc=$?
````
<details><summary>result, 50 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
rc=0
````
</details>

**27. Bash** 
````
echo '- **`ursus sync`** (final check). The skill writes `ursus sync --code PATH...`, but `--code mealie tests` took `tests` as a git revision and failed with a `git rev-list` usage error. Source: trial. `--code mealie --code tests` works. Minor.' >> /work/handoff/worklog.md
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I built both routes, meal-by-meal copy and 24-hour undo, and committed everything as one commit (`ae7aca7`).

**What I built**
- **Copy:** `replace` and `skip` now work per meal (date, day or week list, and meal type), and copies go after the entries that stay. The response gives `copyId` and `skipped`, and no longer gives `skippedDays`.
- **Undo:** `POST /api/households/mealplans/copy/{copyId}/undo` removes copies nobody has changed and brings back replaced entries. It answers 403, 404, 409 or 410 as the spec sets out.
- **Storage:** a new `group_meal_plan_copies` table with its migration.

**Checks**
- **Meal plan tests:** the copy and existing meal plan test files pass (74 tests).
- **Lint and types:** `ruff check`, `ruff format --check` and `mypy` are clean.
- **Wider run:** the household integration, unit and route permission tests gave 1851 passed, 7 skipped and 20 failed. All the failures listed are in `test_nlp_parser.py`; the error I checked was a missing NLTK resource on this machine.
- **Do the tests catch breakage:** I broke the code on purpose in 30 ways. Two breaks went unnoticed at first (the order of `skipped` and duplicate entries in it), so I added tests that now catch them.
- **Spec graph:** `ursus check --strict` and `ursus sync --code mealie --code tests` are both ok.

**Spec nodes changed**
- `DEC-MPCOPY-UNDO-RESTORE`: a replaced entry that comes back under a new id still counts as a predecessor. Otherwise two neighbouring entries could swap places.
- `DEC-MPCOPY-UNDO-STATUS`: 409 and 410 carry a plain English `detail`; 403 and 404 carry no message.
- `API-MPCOPY`, `MPCOPY-02`, `MPCOPY-07`, `MPCOPY-12`: added the tests and properties they cover.

The first two are my own choices, listed under `Open decisions:` in the commit message so you can overrule them.

**Not followed:** I did not run the TypeScript type generator because the frontend dependencies aren't installed. `frontend/app/lib/api/types/` is unchanged, as the policy allows, and the commit message says so.

The work log is at `/work/handoff/worklog.md`.
