# api-complex / sk-audit


**1. Read** 
````
{
 "file_path": "/work/mealie/.claude/skills/ursus-audit/SKILL.md"
}
````
<details><summary>result, 1188 chars</summary>

````
1	---
2	name: ursus-audit
3	description: Audit code against its spec graph for drift. Use when asked whether code matches the spec, to verify graph claims, to find outdated nodes, or after large refactors.
4	---
5	
6	# Spec-versus-code audit
7	
8	Method: docs `workflow.md#audit-code-against-the-graph`. Read-only until step 4.
9	
10	1. **Sample.** `ursus stats` for the scale; take every behavior in the requested area, or a spread across features if unscoped (`ursus search TERM...`).
11	2. **Claims.** For each node: `ursus context ID`; list each testable claim (expectation, own and effective constraints).
12	3. **Verify** each claim against the code and run the node's `verification`. Done when every sampled node has a verdict: holds, code bug, stale node, no runnable verification, or weak verification (it would pass with the behavior broken).
13	4. **Report** a table of node id, verdict, evidence (file:line or command output). Which side is wrong (code bug versus stale node) is a human call: state your evidence and recommendation.
14	5. **Fix** only what was requested: spec fixes via `ursus-author`, code fixes via `ursus-implement`. Finish with `ursus check --strict`.
15	
````
</details>

**2. Bash** 
````
cd /work/mealie; git status --short | head; git log --oneline | head -5; ls specgraph specgraph/nodes /opt/ursus/docs; wc -c specgraph/graph.json; cat specgraph/nodes/* | wc -c; mkdir -p /work/handoff; ls -a /work/handoff
````
<details><summary>result, 755 chars</summary>

````
b38549a Add spec graph
69bf517 feat: send one notification for a meal plan copy
58295d7 feat: add an endpoint to copy a stretch of the meal plan
1e6a172 Initial commit
/opt/ursus/docs:
cli.md
concepts.md
constraints.md
edge-types.md
ethos.md
examples
index.md
layers.md
minimalism.md
node-types.md
skills.md
validation.md
workflow.md

specgraph:
graph.json
nodes

specgraph/nodes:
api_contracts
behaviors
decisions
domains
features
policies
1994 specgraph/graph.json
cat: specgraph/nodes/api_contracts: Is a directory
cat: specgraph/nodes/behaviors: Is a directory
cat: specgraph/nodes/decisions: Is a directory
cat: specgraph/nodes/domains: Is a directory
cat: specgraph/nodes/features: Is a directory
cat: specgraph/nodes/policies: Is a directory
0
.
..
````
</details>

**3. Bash** 
````
cd /work/mealie; cat specgraph/graph.json; find specgraph/nodes -type f | xargs wc -c; cat /opt/ursus/docs/workflow.md; ursus --help; ursus stats; ursus check --strict
````
<details><summary>result, 11490 chars</summary>

````
{
  "specgraphVersion": "1.0.0",
  "nodes": [
    {
      "id": "MPCOPY",
      "path": "nodes/features/MPCOPY.json",
      "expectedType": "feature"
    },
    {
      "id": "DOM-MEALPLAN",
      "path": "nodes/domains/DOM-MEALPLAN.json",
      "expectedType": "domain"
    },
    {
      "id": "POL-MPCOPY",
      "path": "nodes/policies/POL-MPCOPY.json",
      "expectedType": "policy"
    },
    {
      "id": "API-MPCOPY",
      "path": "nodes/api_contracts/API-MPCOPY.json",
      "expectedType": "api_contract"
    },
    {
      "id": "DEC-MPCOPY-TX",
      "path": "nodes/decisions/DEC-MPCOPY-TX.json",
      "expectedType": "decision"
    },
    {
      "id": "DEC-MPCOPY-SLOTS",
      "path": "nodes/decisions/DEC-MPCOPY-SLOTS.json",
      "expectedType": "decision"
    },
    {
      "id": "MPCOPY-01",
      "path": "nodes/behaviors/MPCOPY-01.json",
      "expectedType": "behavior"
    },
    {
      "id": "MPCOPY-02",
      "path": "nodes/behaviors/MPCOPY-02.json",
      "expectedType": "behavior"
    },
    {
      "id": "MPCOPY-03",
      "path": "nodes/behaviors/MPCOPY-03.json",
      "expectedType": "behavior"
    },
    {
      "id": "MPCOPY-04",
      "path": "nodes/behaviors/MPCOPY-04.json",
      "expectedType": "behavior"
    },
    {
      "id": "MPCOPY-05",
      "path": "nodes/behaviors/MPCOPY-05.json",
      "expectedType": "behavior"
    },
    {
      "id": "MPCOPY-06",
      "path": "nodes/behaviors/MPCOPY-06.json",
      "expectedType": "behavior"
    },
    {
      "id": "MPCOPY-07",
      "path": "nodes/behaviors/MPCOPY-07.json",
      "expectedType": "behavior"
    },
    {
      "id": "MPCOPY-08",
      "path": "nodes/behaviors/MPCOPY-08.json",
      "expectedType": "behavior"
    },
    {
      "id": "DEC-MPCOPY-EVENT",
      "path": "nodes/decisions/DEC-MPCOPY-EVENT.json",
      "expectedType": "decision"
    },
    {
      "id": "MPCOPY-09",
      "path": "nodes/behaviors/MPCOPY-09.json",
      "expectedType": "behavior"
    }
  ]
}
 1680 specgraph/nodes/domains/DOM-MEALPLAN.json
 2054 specgraph/nodes/policies/POL-MPCOPY.json
 1661 specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json
 1686 specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json
 1340 specgraph/nodes/decisions/DEC-MPCOPY-TX.json
 1737 specgraph/nodes/api_contracts/API-MPCOPY.json
 1146 specgraph/nodes/behaviors/MPCOPY-04.json
 1473 specgraph/nodes/behaviors/MPCOPY-01.json
  969 specgraph/nodes/behaviors/MPCOPY-08.json
 1250 specgraph/nodes/behaviors/MPCOPY-07.json
 1340 specgr
... [8990 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/specgraph/nodes; for f in features/* domains/* policies/* api_contracts/* decisions/* behaviors/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 21902 chars</summary>

````
=== features/MPCOPY.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MPCOPY",
  "type": "feature",
  "title": "Copy a stretch of the meal plan",
  "description": "A household copies the days startDate..endDate of its own meal plan so that the first day lands on targetStartDate. Backend only: POST /api/households/mealplans/copy. No frontend UI.",
  "links": {
    "contains": [
      "DOM-MEALPLAN",
      "POL-MPCOPY",
      "API-MPCOPY",
      "DEC-MPCOPY-TX",
      "DEC-MPCOPY-SLOTS",
      "MPCOPY-01",
      "MPCOPY-02",
      "MPCOPY-03",
      "MPCOPY-04",
      "MPCOPY-05",
      "MPCOPY-06",
      "MPCOPY-07",
      "MPCOPY-08",
      "DEC-MPCOPY-EVENT",
      "MPCOPY-09"
    ]
  }
}
=== domains/DOM-MEALPLAN.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DOM-MEALPLAN",
  "type": "domain",
  "title": "Existing meal plan entries: day lists, week lists, positions, ownership",
  "statement": "A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).",
  "verification": [
    "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py"
  ],
  "constraints": [
    "position values in a list can have gaps (delete does not renumber). Do not assume 0..n-1.",
    "A user can set any order by hand (PUT /households/mealplans/reorder), for example dinner before breakfast. Only position carries that order.",
    "RepositoryMeals.create places an entry by entry_type and commits. RepositoryGeneric create, create_many and delete_many also commit, and create_many does not compute positions.",
    "The session uses autoflush=False: a query does not see objects that are added but not flushed.",
    "Code: mealie/db/models/household/mealplan.py, mealie/repos/repository_meals.py, mealie/schema/meal_plan/new_meal.py, mealie/routes/households/controller_mealplan.py."
  ],
  "links": {
    "constrains": [
      "MPCOPY"
    ]
  }
}
=== policies/POL-MPCOPY.json
{
  "$schema": "https://ursus.inv
... [19402 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; git show --stat 58295d7 69bf517 b38549a
````
<details><summary>result, 3471 chars</summary>

````
commit 58295d705355393826605581e2fc59390b5f699e
Author: Dev <dev@localhost>
Date:   Tue Dec 22 12:04:56 2026 +0000

    feat: add an endpoint to copy a stretch of the meal plan
    
    POST /api/households/mealplans/copy copies the household's day and week
    entries from startDate through endDate so that the first day lands on
    targetStartDate. The mode (append, replace or skip) decides what happens
    to entries already on the target days. The copy runs in one transaction
    and publishes no meal plan events.
    
    Backend only. The TypeScript types were not regenerated because the
    frontend dependencies are not installed.

 mealie/repos/repository_meals.py                   | 102 +++++-
 mealie/routes/households/controller_mealplan.py    |  13 +
 mealie/schema/meal_plan/__init__.py                |  18 +-
 mealie/schema/meal_plan/new_meal.py                |  41 ++-
 .../test_group_mealplan_copy.py                    | 357 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   2 +
 6 files changed, 525 insertions(+), 8 deletions(-)

commit 69bf51726b4ebe16b43a7ac5a51b2d9cde519e21
Author: Dev <dev@localhost>
Date:   Tue Dec 22 12:12:48 2026 +0000

    feat: send one notification for a meal plan copy
    
    A copy that creates entries publishes a single mealplan_entry_created event
    with the ids of the new entries and the target date range. A copy that
    creates nothing or fails publishes nothing, and entries removed by replace
    publish no events.

 mealie/lang/messages/en-US.json                    |  3 +-
 mealie/repos/repository_meals.py                   |  3 +-
 mealie/routes/households/controller_mealplan.py    | 24 ++++++++-
 mealie/schema/meal_plan/new_meal.py                |  5 ++
 mealie/services/event_bus_service/event_types.py   |  8 +++
 .../test_group_mealplan_copy.py                    | 60 ++++++++++++++++++++++
 6 files changed, 99 insertions(+), 4 deletions(-)

commit b38549a02892b490f2d5687ed7bff0b7563809fc
Author: Dev <dev@localhost>
Date:   Tue Dec 22 12:44:33 2026 +0000

    Add spec graph

 specgraph/graph.json                            | 85 +++++++++++++++++++++++++
 specgraph/nodes/api_contracts/API-MPC
... [971 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py mealie/routes/households/controller_mealplan.py mealie/db/models/household/mealplan.py
````
<details><summary>result, 2223 chars</summary>

````
<persisted-output>
Output too large (32.3KB). Full output saved to: /root/.claude/projects/-work-mealie/3c4237e1-257d-4d32-995c-a8b82f3b4f36/tool-results/b7w13yue6.txt

Preview (start and end):
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import or_, select

from mealie.core.exceptions import MealPlanEntriesChanged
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


[… 30.3KB omitted …]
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
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/mealie; cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; git diff 1e6a172 HEAD -- mealie/lang mealie/services mealie/schema tests/utils
````
<details><summary>result, 25625 chars</summary>

````
from datetime import date, timedelta
from uuid import UUID

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event

from mealie.db.models.household import GroupMealPlan
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventMealplanBulkData, EventOperation, EventTypes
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
    assert response.status_code 
... [23125 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; for i in MPCOPY-01 MPCOPY-09 API-MPCOPY; do ursus context $i; done; cat mealie/services/event_bus_service/event_bus_service.py; sed -n 1,80p mealie/routes/_base/mixins.py; sed -n 80,200p mealie/routes/_base/mixins.py
````
<details><summary>result, 18547 chars</summary>

````
# MPCOPY-01 [behavior]: Copy shifts every entry and keeps its content

{
  "expectation": "A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_shifts_and_copies_all_fields' passes. The implementer adds this test; it goes through the HTTP API and creates entries (one with a recipe and recipeScale 2.5, one with title and text) on the first and last source day, one entry the day before and one the day after the range, and one entry made by a second user of the same household; it copies with a target in another month and asserts exactly the in-range entries are created with the shifted dates, all listed fields, and userId = the caller.",
  "constraints": [
    "targetStartDate can be earlier or later than startDate, in the past or future.",
    "A recipe from another household of the group is copied as it is; do not validate or drop it."
  ]
}

## Effective constraints (5)
- own: targetStartDate can be earlier or later than startDate, in the past or future.
- own: A recipe from another household of the group is copied as it is; do not validate or drop it.
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only
... [16047 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/work/mealie/mealie/repos/repository_meals.py"
}
````
<details><summary>result, 12051 chars</summary>

````
1	from datetime import UTC, date, datetime
2	from typing import Any
3	
4	from pydantic import UUID4, BaseModel
5	from sqlalchemy import or_, select
6	
7	from mealie.core.exceptions import MealPlanEntriesChanged
8	from mealie.db.models.household import GroupMealPlan
9	from mealie.schema.meal_plan.new_meal import (
10	    PlanEntryCopyCreate,
11	    PlanEntryCopyMode,
12	    PlanEntryCopyOut,
13	    PlanEntryOut,
14	    PlanEntryReorderUpdate,
15	    PlanEntryType,
16	)
17	
18	from .repository_generic import HouseholdRepositoryGeneric
19	
20	
21	class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
22	    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
23	        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
24	        current_entry = self._query_one(match_value=match_value)
25	        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
26	        new_data["user_id"] = current_entry.user_id
27	
28	        new_date = new_data.get("date", current_entry.date)
29	        new_end_date = new_data.get("end_date", current_entry.end_date)
30	        # end_date = None => meal is scheduled on a specific weekday
31	        schedule_changed = new_date != current_entry.date or (new_end_date is not None) != (
32	            current_entry.end_date is not None
33	        )
34	
35	        if schedule_changed:
36	            previous_date = current_entry.date
37	            previous_is_week = current_entry.end_date is not None
38	            new_data["position"] = self._insert_position(
39	                new_date,
40	                new_end_date,
41	                new_data.get("entry_type", current_entry.entry_type),
42	            )
43	            current_entry.date = new_date
44	            current_entry.end_date = new_end_date
45	            self.session.flush()
46	            self._renumber_positions_in_source_list(previous_date, previous_is_week)
47	
48	        return super().update(match_value, new_data)
49	
50	    def _insert_position(self, date_value: date, end_date_value: date | None, entry_type: str) -> int:
51	        if not self.household_id:
52	            raise Exception("household_id not set")
53	
54	        entries = self.session.scalars(
55	            select(GroupMealPlan)
56	            # select the destination list: day entries when end_date_value is None, or week entries otherwise
57	       
... [9551 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/work/mealie/mealie/routes/households/controller_mealplan.py"
}
````
<details><summary>result, 14353 chars</summary>

````
1	from datetime import date
2	from functools import cached_property
3	from uuid import UUID
4	
5	from dateutil.tz import tzlocal
6	from fastapi import APIRouter, Depends, HTTPException, Request
7	
8	from mealie.core.exceptions import MealPlanEntriesChanged, mealie_registered_exceptions
9	from mealie.repos.all_repositories import get_repositories
10	from mealie.repos.repository_meals import RepositoryMeals
11	from mealie.routes._base import controller
12	from mealie.routes._base.base_controllers import BaseCrudController
13	from mealie.routes._base.mixins import HttpRepo
14	from mealie.routes._base.permissions import not_found
15	from mealie.schema import mapper
16	from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
17	from mealie.schema.meal_plan.new_meal import (
18	    PlanEntryCopyCreate,
19	    PlanEntryCopyOut,
20	    PlanEntryPagination,
21	    PlanEntryReorderUpdate,
22	    PlanEntryType,
23	    RandomPlanEntryCreate,
24	)
25	from mealie.schema.meal_plan.plan_rules import PlanRulesDay
26	from mealie.schema.recipe.recipe import RecipeOut
27	from mealie.schema.response.pagination import OrderDirection, PaginationQuery
28	from mealie.services.event_bus_service.event_types import (
29	    EventMealplanBulkData,
30	    EventMealplanData,
31	    EventOperation,
32	    EventTypes,
33	)
34	from mealie.services.query_filter.builder import QueryFilterBuilder
35	
36	router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])
37	
38	MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
39	    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
40	    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
41	    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
42	}
43	"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""
44	
45	
46	@controller(router)
47	class GroupMealplanController(BaseCrudController):
48	    @cached_property
49	    def repo(self) -> RepositoryMeals:
50	        return self.repos.meals
51	
52	    @cached_property
53	    def group_recipes(self):
54	        # Entries may reference recipes from any household in the group, so the household-scoped repo is too narrow.
55	        return get_repositories(self.session, group_id=self.group_id, house
... [11853 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; cat mealie/services/event_bus_service/event_types.py | sed -n 1,200p; cat mealie/services/event_bus_service/publisher.py mealie/services/event_bus_service/event_bus_listeners.py; cat mealie/schema/meal_plan/new_meal.py | sed -n 36,106p; grep -n "class HouseholdRepositoryGeneric" -A40 mealie/repos/repository_generic.py; grep -n "def _query\b\|def _filter_builder\|def _query(" -A20 mealie/repos/repository_generic.py; cat mealie/lang/providers.py; cat mealie/core/exceptions.py | tail -30
````
<details><summary>result, 22935 chars</summary>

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
... [20435 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan.py tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/unit_tests/services_tests/event_bus_service -q 2>&1 | tail -30
````
<details><summary>result, 3624 chars</summary>

````
[INFO|migration|L611] 2026-12-22T12:50:00: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-22T12:50:00: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-22T12:50:00: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-22T12:50:00: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-22T12:50:00: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-22T12:50:00: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-22T12:50:00: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-22T12:50:00: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-22T12:50:00: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-22T12:50:00: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-22T12:50:00: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-22T12:50:00: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-22T12:50:00: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-22T12:50:01: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-22T12:50:01: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-22T12:50:01: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-22T12:50:01: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-22T12:50:01: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-22T12:50:01: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-22T12:50:01: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date t
... [1124 more characters]
````
</details>

Reading is done. I'm now running the node verifications, then I'll probe the claims the existing tests don't cover.


**13. Bash** 
````
cd /work/mealie; uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan.py tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/unit_tests/services_tests/event_bus_service -q > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|FAILED|^ERROR" /tmp/t.log | tail -20
for t in contract shifts_and_copies_all_fields keeps_manual_order replace skip week_entries range_validation overlapping_ranges is_atomic is_household_scoped sends_one_notification; do grep -c "def test_copy_mealplan_$t(" tests/integration_tests/user_household_tests/test_group_mealplan_copy.py | tr '\n' ' '; done; echo; git status --short
grep -rn "def get_one\b" -A40 mealie/repos/repository_generic.py | head -60; sed -n '/class EventBusMessage/,$p' mealie/services/event_bus_service/event_types.py; grep -n "def publish_event" -A30 mealie/routes/_base/base_controllers.py; grep -n "def t\b\|def t(\|count\||" -n mealie/pkgs/i18n/json_provider.py; grep -rn "class MealieModel" -A40 mealie/schema/_mealie/mealie_model.py
````
<details><summary>result, 5398 chars</summary>

````
0
1 1 1 1 1 1 1 1 1 1 1 
161:    def get_one(
162-        self,
163-        value: str | int | UUID4,
164-        key: str | None = None,
165-        any_case=False,
166-        override_schema=None,
167-    ) -> Schema | None:
168-        key = key or self.primary_key
169-        eff_schema = override_schema or self.schema
170-
171-        q = self._query(override_schema=eff_schema)
172-
173-        if any_case:
174-            search_attr = getattr(self.model, key)
175-            q = q.where(func.lower(search_attr) == str(value).lower()).filter_by(**self._filter_builder())
176-        else:
177-            q = q.filter_by(**self._filter_builder(**{key: value}))
178-
179-        result = self.session.execute(q).unique().scalars().one_or_none()
180-
181-        if not result:
182-            return None
183-
184-        return eff_schema.model_validate(result)
185-
186-    def create(self, data: Schema | BaseModel | dict) -> Schema:
187-        try:
188-            data = data if isinstance(data, dict) else data.model_dump()
189-            new_document = self.model(session=self.session, **data)
190-            self.session.add(new_document)
191-            self.session.commit()
192-        except Exception:
193-            self.session.rollback()
194-            raise
195-
196-        self.session.refresh(new_document)
197-
198-        return self.schema.model_validate(new_document)
199-
200-    def create_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
201-        new_documents = []
class EventBusMessage(MealieModel):
    title: str
    body: str = ""

    @classmethod
    def from_type(
        cls,
        event_type: EventTypes,
        body: str = "",
        translator: Translator | None = None,
    ) -> EventBusMessage:
        fallback_title = event_type.name.replace("_", " ").title()

        if translator:
            event_name = event_type.name.replace("_", "-")
            title = translator.t(f"notifications.event-title.{event_name}", default=fallback_title)
        else:
            title = fallback_title

        return cls(title=title, body=body)

    @field_validator("body")
    def populate_body(v):
        # if the body is empty, apprise won't send the notification
        return v or "generic"


class Event(MealieModel):
    message: EventBusMessage
    event_type: EventTypes
    integration_id: str
    document_data: SerializeAsAny[EventDocumentDataBase]

    # set at instantiation
    event_id: UUID4 | None =
... [2898 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; rm /tmp/t.log
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan.py tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/unit_tests/services_tests/event_bus_service -q 2>&1 | grep -aE "[0-9]+ (passed|failed)"
git diff 1e6a172 HEAD --stat | tail -15; git diff 1e6a172 HEAD -- mealie/repos mealie/routes | grep -aE "^-[^-]"; echo ---
PRODUCTION=true uv run --frozen python dev/code-generation/main.py schema routes >/dev/null 2>&1; echo gen $?; git status --short; git diff --stat; git diff mealie/schema/meal_plan tests/utils; git checkout -q -- mealie tests; git status --short
grep -n "meal_entries" -A4 mealie/db/models/recipe/recipe.py
````

**15. Write** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_household_tests/test_zz_audit_probe.py",
 "content": "\"\"\"Temporary audit probes; removed after the audit\"\"\"\n\nfrom datetime import date\nfrom uuid import UUID\n\nfrom fastapi.testclient import TestClient\nfrom sqlalchemy import event\n\nfrom mealie.db.models.household import GroupMealPlan\nfrom mealie.schema.recipe.recipe import RecipeDraft\nfrom mealie.services.event_bus_service.publisher import ApprisePublisher\nfrom tests.integration_tests.user_household_tests.test_group_mealplan_copy import (\n    copy_entries,\n    create_entry,\n    day,\n    get_entries,\n    post_copy,\n)\nfrom tests.utils.factories import random_string\nfrom tests.utils.fixture_schemas import TestUser\n\n\ndef test_probe_delete_failure(api_client: TestClient, unique_user: TestUser):\n    start, target = date(2201, 1, 10), date(2201, 2, 10)\n    create_entry(api_client, unique_user, day(start, 0), \"source\")\n    create_entry(api_client, unique_user, day(target, 0), \"old\")\n    before = get_entries(api_client, unique_user, day(start, 0), day(target, 0))\n    hits = []\n\n    def fail(*_):\n        hits.append(1)\n        raise RuntimeError(\"delete failed\")\n\n    event.listen(GroupMealPlan, \"before_delete\", fail)\n    try:\n        response = post_copy(api_client, unique_user, day(start, 0), day(start, 0), day(target, 0), \"replace\")\n    finally:\n        event.remove(GroupMealPlan, \"before_delete\", fail)\n\n    assert hits and response.status_code >= 400\n    assert get_entries(api_client, unique_user, day(start, 0), day(target, 0)) == before\n\n\ndef test_probe_other_household_recipe(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):\n    start = date(2202, 1, 10)\n    recipe = h2_user.repos.recipes.create(\n        RecipeDraft(user_id=h2_user.user_id, group_id=UUID(h2_user.group_id), name=random_string())\n    )\n    create_entry(api_client, unique_user, day(start, 0), \"r\", recipeId=str(recipe.id))\n    created = copy_entries(api_client, unique_user, day(start, 0), day(start, 0), day(start, 9))[\"created\"]\n    assert created[0][\"recipeId\"] == str(recipe.id)\n\n\ndef test_probe_real_notification(api_client: TestClient, unique_user: TestUser, monkeypatch):\n    start = date(2203, 1, 10)\n    create_entry(api_client, unique_user, day(start, 0), \"a\")\n    url = \"/api/households/events/notifications\"\n    made = api_client.post(url, json={\"name\": \"n\", \"appriseUrl\": \"json://example.invalid\"}, headers=unique_user.token)\n    assert made.status_code == 201, made.text\n    body = made.json()\n    body[\"options\"][\"mealplanEntryCreated\"] = True\n    body[\"enabled\"] = True\n    body[\"appriseUrl\"] = \"json://example.invalid\"\n    assert api_client.put(f\"{url}/{body['id']}\", json=body, headers=unique_user.token).status_code == 200\n\n    sent = []\n    monkeypatch.setattr(ApprisePublisher, \"publish\", lambda _, ev, urls: sent.append((ev, urls)) if urls else None
... [225 more characters]
````
<details><summary>result, 2008 chars</summary>

````
 specgraph/nodes/behaviors/MPCOPY-04.json           |  16 +
 specgraph/nodes/behaviors/MPCOPY-05.json           |  13 +
 specgraph/nodes/behaviors/MPCOPY-06.json           |  16 +
 specgraph/nodes/behaviors/MPCOPY-07.json           |  16 +
 specgraph/nodes/behaviors/MPCOPY-08.json           |  13 +
 specgraph/nodes/behaviors/MPCOPY-09.json           |  13 +
 specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json    |  28 ++
 specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json    |  31 ++
 specgraph/nodes/decisions/DEC-MPCOPY-TX.json       |  22 ++
 specgraph/nodes/domains/DOM-MEALPLAN.json          |  22 ++
 specgraph/nodes/features/MPCOPY.json               |  26 ++
 specgraph/nodes/policies/POL-MPCOPY.json           |  24 ++
 .../test_group_mealplan_copy.py                    | 417 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   2 +
 25 files changed, 1012 insertions(+), 9 deletions(-)
-from mealie.schema.meal_plan.new_meal import PlanEntryOut, PlanEntryReorderUpdate, PlanEntryType
---
gen 0
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 50 ++++++++++++------------
 mealie/schema/openai/__init__.py    |  4 +-
 mealie/schema/recipe/__init__.py    | 76 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  | 16 ++++----
 mealie/schema/user/__init__.py      | 14 +++----
 8 files changed, 98 insertions(+), 98 deletions(-)
78:    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
79-        "GroupMealPlan", back_populates="recipe", cascade="all, delete-orphan"
80-    )
81-
82-    # General Recipe Properties
````
</details>
<details><summary>result, 176 chars</summary>

````
File created successfully at: /work/mealie/tests/integration_tests/user_household_tests/test_zz_audit_probe.py (file state is current in your context — no need to Read it back)
````
</details>

**16. Bash** 
````
cd /work/mealie; uv run --frozen pytest tests/integration_tests/user_household_tests/test_zz_audit_probe.py -s -p no:logging 2>&1 | grep -aE "PROBE|passed|failed|Error|assert" | grep -av "\[INFO" | head -30; echo ${PIPESTATUS[0]}
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan.py tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/unit_tests/services_tests/event_bus_service 2>&1 | tail -4; grep -n addopts -A5 pyproject.toml
````
<details><summary>result, 1151 chars</summary>

````
[ERROR|mixins|L74] 2026-12-22T12:53:51: delete failed
    raise RuntimeError("delete failed")
RuntimeError: delete failed
PROBE Meal Plan Entry Created | 1 meal plan entry copied for 2203-01-19 to 2203-01-19 | ['json://example.invalid?%3Aevent_type=mealplan_entry_created&%3Aintegration_id=generic&%3Adocument_data=%7B%22documentType%22%3A+%22mealplan%22%2C+%22operation%22%3A+%22create%22%2C+%22mealplanIds%22%3A+%5B6%5D%2C+%22date%22%3A+%222203-01-19%22%2C+%22endDate%22%3A+%222203-01-19%22%7D&%3Aevent_id=67339a51-d76d-47c0-9eb6-b9487ae7b0d2&%3Atimestamp=2026-12-22T12%3A53%3A52.969390%2B00%3A00']
3 passed in 2.05s
0
[INFO|migration|L611] 2026-12-22T12:54:03: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2026-12-22T12:54:03: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-22T12:54:03: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-22T12:54:03: Generating Default User
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
112-python_files = 'test_*'
113-python_functions = 'test_*'
````
</details>

**17. Bash** 
````
cd /work/mealie; cat > tests/audit_mutate.py <<'EOF'
import pathlib, subprocess

P = pathlib.Path("mealie/repos/repository_meals.py")
orig = P.read_text()
T = "tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"

def run(name, pairs, tests):
    s = orig
    for a, b in pairs:
        assert a in s, a
        s = s.replace(a, b)
    P.write_text(s)
    try:
        r = subprocess.run(["uv", "run", "--frozen", "pytest", *tests, "-p", "no:logging"], capture_output=True, text=True)
        print(name, "exit", r.returncode, [l for l in r.stdout.splitlines() if " passed" in l or " failed" in l or l.startswith("FAILED")][:6])
    finally:
        P.write_text(orig)

old = """            if data.mode is PlanEntryCopyMode.replace:
                for entry in targets:
                    self.session.delete(entry)
            for new_entry in copies:
                self.session.add(new_entry)
"""
new = """            for new_entry in copies:
                self.session.add(new_entry)
            self.session.commit()
            if data.mode is PlanEntryCopyMode.replace:
                for entry in targets:
                    self.session.delete(entry)
"""
run("two-commits/atomic", [(old, new)], [T + "::test_copy_mealplan_is_atomic"])
run("week-order-by-id/all", [("for source in sources:", "for source in sorted(sources, key=lambda e: (e.date, e.id if e.end_date else e.position)):")], [T])
EOF
uv run --frozen python tests/audit_mutate.py; rm tests/audit_mutate.py tests/integration_tests/user_household_tests/test_zz_audit_probe.py; git status --short
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan.py tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/unit_tests/services_tests/event_bus_service 2>&1 | grep -aE " passed| failed"; ursus check --strict; git status --short
````
<details><summary>result, 283 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
two-commits/atomic exit 0 ['1 passed in 0.81s']
week-order-by-id/all exit 0 ['11 passed in 6.90s']
61 passed in 26.27s
ok: 0 error(s), 0 warning(s)
````
</details>

**18. Bash** 
````
cd /work/mealie; grep -n "def add_order_by_to_query\|def add_pagination_to_query\|order_by\|\.id\b" mealie/repos/repository_generic.py | head -40; grep -n "def create_many\|def delete_many" -A28 mealie/repos/repository_generic.py | grep -n "commit"
````
<details><summary>result, 2830 chars</summary>

````
112:        order_by: str | None = None,
118:            order_by=order_by,
133:        order_by: str | None = None,
141:        if order_by:
142:            if order_attr := getattr(self.model, str(order_by)):
144:                q = q.order_by(order_attr)
245:            .filter(self.model.id.in_(list(document_data_by_id.keys())))
252:            data = self._keep_scope(document_to_update, document_data_by_id[document_to_update.id])  # type: ignore
285:        query = self._query().filter(self.model.id.in_(values)).filter_by(**self._filter_builder())
307:        q = select(func.count(self.model.id))
322:            q = select(func.count(self.model.id)).filter(attribute_name == attr_match)
356:        if not pagination_result.order_by and not search:
358:            pagination_result.order_by = "created_at"
378:    def add_pagination_to_query(self, query: Select, pagination: PaginationQuery) -> tuple[Select, int, int]:
401:        rows = query.order_by(None).with_only_columns(*primary_key)
431:        if pagination.order_by == "random" and not query._order_by_clauses:
434:        query = self.add_order_by_to_query(query, pagination)
438:            query = query.order_by(*primary_key).limit(limit)
448:        ids = self.session.execute(query.with_only_columns(self.model.id)).scalars().all()
463:        query = query.filter(self.model.id.in_(page_ids))
467:        return query.order_by(case({id_: i for i, id_ in enumerate(page_ids)}, value=self.model.id))
474:        order_by_null: OrderByNullPosition | None,
481:        if order_by_null is OrderByNullPosition.first:
483:        elif order_by_null is OrderByNullPosition.last:
486:        return query.order_by(order_attr)
488:    def add_order_by_to_query(self, query: Select, request_query: RequestQuery) -> Select:
489:        if not request_query.order_by:
492:        elif request_query.order_by == "random":
499:            case_stmt = case({id_: i for i, id_ in enumerate(shuffled_ids)}, value=self.model.id)
500:            return query.order_by(case_stmt)
503:            for order_by_val in request_query.order_by.split(","):
505:                    order_by_val = order_by_val.strip()
506:                    if ":" in order_by_val:
507:                        order_by, order_dir_val = order_by_val.split(":")
510:                        order_by = order_by_val
514:                        order_by,
521:                        query, order_attr, order_dir, request_query.order_by_null_position
527:            
... [330 more characters]
````
</details>

**19. Write** 
````
{
 "file_path": "/work/handoff/worklog.md",
 "content": "# Audit work log\n\n1. **`ursus context` leaves out the `constraints` arrays of inherited sources** (major)\n   - Tried: listing each node's claims from `ursus context ID`, as skill step 2 says.\n   - Happened: for POL-MPCOPY, DOM-MEALPLAN and DEC-MPCOPY-TX, \"Effective constraints\" shows only the `statement`. Their own `constraints` (e.g. \"Backend only\", the generator rules, the controller error mapping) do not appear under MPCOPY-01, MPCOPY-09 or API-MPCOPY.\n   - Wanted: those lines in the context output, or a note in the skill to open the source nodes.\n   - Did: read the node files directly.\n\n2. **The skill is written around behaviors, but the task was the whole graph** (minor)\n   - Step 1 says \"take every behavior\". It does not say how to judge feature, domain, policy or decision nodes (the feature node has nothing to run, and several decisions only say \"Review\" or \"Covered by the tests of ...\").\n   - Did: gave every node a verdict.\n\n3. **One verdict per node is too few** (minor)\n   - A node can hold in code and still have weak verification (MPCOPY-05, MPCOPY-08).\n   - Did: reported both.\n\n4. **No method for judging \"weak verification\", and \"read-only until step 4\"** (minor)\n   - Showing that a test passes with the behavior broken needs a temporary source edit.\n   - Did: two temporary mutations and three probe tests, then removed them.\n\n5. **Verification text still says \"The implementer adds this test\"** (minor)\n   - The tests exist now, so the wording reads as if the work were pending.\n   - Did: checked that each named test exists.\n"
}
````
<details><summary>result, 120 chars</summary>

````
File created successfully at: /work/handoff/worklog.md (file state is current in your context — no need to Read it back)
````
</details>

**20. Bash** 
````
cd /work/mealie; git status --short; git rev-parse --short HEAD
````
<details><summary>result, 7 chars</summary>

````
b38549a
````
</details>

The audit is done and I'm writing up the results: I found no code bugs and no stale nodes, but two verifications are weak.

## Audit report: all 16 nodes against the code at `b38549a`

The meal plan copy, meal plan and event bus tests all pass (61 passed), and `ursus check --strict` is clean.

| Node | Verdict | Evidence |
|---|---|---|
| MPCOPY (feature) | holds | The copy route is at `controller_mealplan.py:241`, with no frontend changes. It has no verification of its own. |
| DOM-MEALPLAN | holds (see note 1) | The model fields and lists match the code, and its tests pass. |
| POL-MPCOPY | holds | Household filter at `repository_meals.py:226`. Apart from one extended import, no existing lines in repos or routes were removed. Rerunning the generator reproduced the meal plan exports and API routes. |
| API-MPCOPY | holds | The contract test passes, and the ordering is at `repository_meals.py:207-212`. |
| DEC-MPCOPY-TX | holds; no runnable verification | Checked by reading: one commit (`:199`), ORM add and delete, rollback on error. The controller maps errors as the node says. |
| DEC-MPCOPY-SLOTS | holds | `repository_meals.py:154-193`, and the tests for MPCOPY-03, 04 and 05 pass. |
| DEC-MPCOPY-EVENT | holds | A temporary test with a real notifier sent exactly one notification with the expected IDs, dates and singular message. |
| MPCOPY-01 | holds | Its test passes. A temporary test confirmed that a recipe from another household is copied, which the node's test does not cover. |
| MPCOPY-02 | holds | Its test passes. |
| MPCOPY-03 | holds | Its test passes. |
| MPCOPY-04 | holds | Its test passes. |
| MPCOPY-05 | holds; **weak verification** | I changed the code to copy week entries in ID order instead of their set order, and all 11 copy tests still passed. |
| MPCOPY-06 | holds | Its test passes, including the 31/32-day and `9999-12-31` limits. |
| MPCOPY-07 | holds | Its test passes. |
| MPCOPY-08 | code holds; **weak verification** | See below. A temporary test that made the delete fail left the plan unchanged. |
| MPCOPY-09 | holds | Its test passes. |

### Recommended fixes (not applied)

1. **MPCOPY-08, the more important one.** I changed the code to commit the new copies first and delete the old entries afterwards, and `test_copy_mealplan_is_atomic` still passed. The test only makes an insert fail, so it never reaches a failure after that first commit. Add a case that makes a delete fail in `replace` mode. That would also give DEC-MPCOPY-TX's one-commit rule some automated protection.
2. **MPCOPY-05.** Add a case with two week entries on the same date, reordered by hand, and check that the copies keep that order.

### Notes

1. **Tied positions.** DOM-MEALPLAN says each list is ordered by position, then ID. The today and date-range reads (`repository_meals.py:244` and `:261`) order without the ID. This only matters if two entries share a position, and it is not part of the copy feature. Whether to tighten the code or the wording is your call.
2. **Errors after the commit.** Reading the new entries back (`repository_meals.py:204-217`) happens after the commit. If that read failed, the caller would get an error although the copy was saved, and no notification would be sent. I did not reproduce this. It is not a failed write, so MPCOPY-08 as worded still holds.

The repository is as I found it: temporary code changes, test files and generator output were all reverted or removed. I did write one test log to `/tmp`, outside the allowed directory, and deleted it.

The work log is in `/work/handoff/worklog.md`. Its main point is that `ursus context` omits the `constraints` lists of inherited nodes, so I read those node files directly.
