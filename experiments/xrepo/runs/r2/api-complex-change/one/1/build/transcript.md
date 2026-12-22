# 1 / build


**1. Bash** 
````
cd /work/mealie; git log --oneline | head -5; git status --short; ls . specgraph .claude/skills /opt/ursus/docs; ursus --help; mkdir -p /work/handoff 2>&1
````
<details><summary>result, 2438 chars</summary>

````
20da844 Initial commit
.:
AGENTS.md
CLAUDE.md
CONTRIBUTING.md
LICENSE
MAINTAINERS.md
README.md
SECURITY.md
cliff.toml
crowdin.yml
dev
docker
docs
frontend
mealie
mealie.egg-info
mise.toml
pyproject.toml
renovate.json
specgraph
tests
uv.lock

.claude/skills:
frontend-e2e
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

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
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, what implements it, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  remove    Delete a node and its place in groups. Refuses while other nodes link to it
  rename    Give a node another id, in its file, the index and every link and pin
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: redundant depends_on, near-duplicates, stale pins; and unconnected islands
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
  -V, --version        Print version
````
</details>

**2. Bash** 
````
cd /work/mealie; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 8173 chars</summary>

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
... [5673 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie; ursus search meal; ursus search copy; ursus search undo; cat specgraph/graph.json | head -150; ls specgraph/nodes | wc -l; cd /opt/ursus/docs; cat workflow.md
````
<details><summary>result, 12780 chars</summary>

````
MPCOPY	Copy a stretch of the meal plan
DOM-MEALPLAN	Existing meal plan entries: day lists, week lists, positions, ownership
POL-MPCOPY	Copy stays inside the existing meal plan conventions
API-MPCOPY	POST /api/households/mealplans/copy
DEC-MPCOPY-TX	One snapshot, one transaction, ORM inserts
DEC-MPCOPY-SLOTS	Which target entries each mode looks at
MPCOPY-01	Copy shifts every entry and keeps its content
MPCOPY-02	Copies keep day order and append after existing entries
MPCOPY-03	Mode replace clears the target days first
MPCOPY-04	Mode skip leaves occupied target days alone
MPCOPY-05	Week entries are copied as week entries
MPCOPY-06	Invalid copy ranges are rejected
MPCOPY-07	Overlapping ranges copy the plan as it was before
MPCOPY-08	A failed copy changes nothing
DEC-MPCOPY-EVENT	One bulk created event for a whole copy
MPCOPY-09	One notification for the whole copy
MPCOPY	Copy a stretch of the meal plan
POL-MPCOPY	Copy stays inside the existing meal plan conventions
API-MPCOPY	POST /api/households/mealplans/copy
DEC-MPCOPY-TX	One snapshot, one transaction, ORM inserts
DEC-MPCOPY-SLOTS	Which target entries each mode looks at
MPCOPY-01	Copy shifts every entry and keeps its content
MPCOPY-02	Copies keep day order and append after existing entries
MPCOPY-03	Mode replace clears the target days first
MPCOPY-04	Mode skip leaves occupied target days alone
MPCOPY-05	Week entries are copied as week entries
MPCOPY-06	Invalid copy ranges are rejected
MPCOPY-07	Overlapping ranges copy the plan as it was before
MPCOPY-08	A failed copy changes nothing
DEC-MPCOPY-EVENT	One bulk created event for a whole copy
MPCOPY-09	One notification for the whole copy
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
      "path": "nodes/be
... [10280 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; ursus context MPCOPY --subtree; for f in specgraph/nodes/*/*; do echo "== $f"; cat $f; done
````
<details><summary>result, 1964 chars</summary>

````
<persisted-output>
Output too large (42.6KB). Full output saved to: /root/.claude/projects/-work-mealie/a9092a6a-780b-4bd8-8b6f-7b4ee9b29150/tool-results/bzj5k0lqk.txt

Preview (start and end):
# MPCOPY [feature]: Copy a stretch of the meal plan

{
  "description": "A household copies the days startDate..endDate of its own meal plan so that the first day lands on targetStartDate. Backend only: POST /api/households/mealplans/copy. No frontend UI."
}

Rules: DOM-MEALPLAN [direct], POL-MPCOPY [direct], DEC-MPCOPY-TX [direct]
[… 40.9KB omitted …]
    "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_household_scoped' passes. The implementer adds this test; it goes through the HTTP API and gives a second household of the same group (fixture h2_user) entries on source and target days, copies with mode replace as unique_user, then asserts that h2_user's entries are unchanged and that none of them appear in `created`."
  ],
  "constraints": [
    "Backend only. Do not add frontend UI. Add translation strings to mealie/lang/messages/en-US.json only.",
    "No database migration and no new model column is necessary.",
    "Any authenticated household member can copy, as for POST /households/mealplans.",
    "Do not edit generated files by hand. After schema or route changes run `PRODUCTION=true uv run --frozen python dev/code-generation/main.py schema routes`. The schema generator also reorders other mealie/schema/*/__init__.py files: keep only the change in mealie/schema/meal_plan/__init__.py (git checkout the others). The routes generator updates tests/utils/api_routes/__init__.py.",
    "Run the TypeScript type generator (`... main.py types`) only if the frontend dependencies are installed. If they are not, leave frontend/app/lib/api/types/ unchanged and say so in the commit message."
  ],
  "links": {
    "constrains": [
      "MPCOPY"
    ]
  }
}
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/mealie; grep -ril "mealplan\|meal_plan\|MealPlan" mealie tests frontend/app docs/docs | grep -v "lang/messages\|__pycache__" ; 
````
<details><summary>result, 5874 chars</summary>

````
mealie/routes/households/controller_mealplan_ical.py
mealie/routes/households/__init__.py
mealie/routes/households/controller_mealplan_rules.py
mealie/routes/households/controller_mealplan.py
mealie/routes/spa/manifest.py
mealie/schema/household/webhook.py
mealie/schema/household/group_events.py
mealie/schema/meal_plan/new_meal.py
mealie/schema/meal_plan/mealplan_ical.py
mealie/schema/meal_plan/__init__.py
mealie/db/models/recipe/category.py
mealie/db/models/recipe/tag.py
mealie/db/models/recipe/recipe.py
mealie/db/models/group/group.py
mealie/db/models/household/preferences.py
mealie/db/models/household/mealplan.py
mealie/db/models/household/__init__.py
mealie/db/models/household/events.py
mealie/db/models/users/users.py
mealie/db/fixes/fix_migration_data.py
mealie/repos/repository_factory.py
mealie/repos/repository_meals.py
mealie/repos/repository_meal_plan_rules.py
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py
mealie/alembic/versions/2026-10-15-00.00.00_1e69ea7cd45e_add_mealplan_ical_token_to_household_.py
mealie/alembic/versions/2024-09-18-14.52.55_1fe4bd37ccc8_add_households_filter_to_meal_plans.py
mealie/alembic/versions/2023-01-21-16.54.44_165d943c64ee_add_related_user_to_mealplan.py
mealie/alembic/versions/2023-02-07-20.57.21_ff5f73b01a7a_add_missing_foreign_key_and_order_.py
mealie/alembic/versions/2026-10-22-17.35.44_a9f823e9e441_add_end_date_to_group_meal_plans.py
mealie/alembic/versions/2026-03-26-20.48.28_cdc93edaf73d_add_mealplan_updated_and_deleted_to_.py
mealie/alembic/versions/2024-10-08-21.17.31_86054b40fd06_added_query_filter_string_to_cookbook_.py
mealie/alembic/versions/2026-10-12-00.00.00_a8f3b2c1d4e5_add_recipe_scale_to_meal_plan.py
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py
mealie/alembic/versions/2024-07-12-16.16.29_feecc8ffb956_add_households.py
mealie/app.py
mealie/services/household_services/mealplan_ical_service.py
mealie/services/backups_v2/alchemy_exporter.py
mealie/services/scheduler/tasks/post_webhooks.py
mealie/services/scheduler/tasks/create_timeline_events.py
mealie/services/scheduler/tasks/__init__.py
mealie/services/event_bus_service/event_bus_listeners.py
mealie/services/event_bus_service/event_types.py
mealie/core/exceptions.py
tests/data/backups/backup-version-1d9a002d7234-1.zip
tests/data/__init__.py
tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py
tests/integration_tests/user_household_tests/test_group_mealplan_ical.py
... [3374 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; cd specgraph/nodes; for f in $(ls */* | head -8); do echo "== $f"; cat $f; done
````
<details><summary>result, 10501 chars</summary>

````
== api_contracts/API-MPCOPY.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-MPCOPY",
  "type": "api_contract",
  "title": "POST /api/households/mealplans/copy",
  "statement": "Route on the existing meal plan router (GroupMealplanController). Request body PlanEntryCopyCreate (MealieModel): startDate (date, required), endDate (date, required; both days included), targetStartDate (date, required), mode (PlanEntryCopyMode: append | replace | skip; default append). Response 201, PlanEntryCopyOut (MealieOutModel): created (list[PlanEntryOut], the new entries, the same shape as GET returns, including recipe) and skippedDays (list[date]).",
  "verification": [
    "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_contract' passes. The implementer adds this test; it goes through the HTTP API and omits `mode`, asserts status 201, the response keys `created` and `skippedDays` (empty list), that each created item equals the item GET /households/mealplans/{id} returns, and that an unknown mode returns 422. It also copies a day with two entries, the next day and a week entry that starts on the first day, and asserts the documented order of `created`; a copy of an empty range returns 201 with `created` empty."
  ],
  "constraints": [
    "Both schemas live in mealie/schema/meal_plan/new_meal.py. Python names are snake_case (start_date, target_start_date, skipped_days); MealieModel provides the camelCase aliases.",
    "`created` is ordered by date, then day entries before week entries, then position.",
    "A request that copies nothing is not an error: 201 with an empty `created`."
  ],
  "links": {
    "implements": [
      "DOM-MEALPLAN"
    ]
  }
}
== behaviors/MPCOPY-01.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MPCOPY-01",
  "type": "behavior",
  "title": "Copy shifts every entry and keeps its content",
  "expectation": "A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy
... [8001 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie; cd specgraph/nodes; for f in $(ls */* | tail -n +9); do echo "== $f"; cat $f; done
````
<details><summary>result, 11434 chars</summary>

````
== behaviors/MPCOPY-08.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MPCOPY-08",
  "type": "behavior",
  "title": "A failed copy changes nothing",
  "expectation": "If any write fails during a copy, the request answers with an error status and the household's plan is exactly as before: no copy exists and no entry that replace removes is gone.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_atomic'",
      "asserts": [
        "registers a SQLAlchemy `before_insert` listener on GroupMealPlan that raises on the second insert (removed again after the request), copies two entries with mode replace onto occupied target days, and asserts status >= 400 and that GET (include_week_entries=true) returns the same entries with the same ids and positions as before."
      ]
    }
  ],
  "links": {
    "depends_on": [
      "MPCOPY-01"
    ]
  }
}
== behaviors/MPCOPY-09.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MPCOPY-09",
  "type": "behavior",
  "title": "One notification for the whole copy",
  "expectation": "A successful copy that creates entries sends one new-meal-plan-entry notification for the whole copy. A copy that creates nothing, or that fails, sends none.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_sends_one_notification'",
      "asserts": [
        "monkeypatches EventBusService.dispatch to record calls, copies three entries with mode replace onto occupied days and asserts exactly one call, with event_type mealplan_entry_created, mealplan_ids equal to the created ids, the household id of the caller and the plural English message",
        "then copies an empty range (mode replace onto occupied days) and repeats a fully skipped copy, and asserts no further calls. A single-entry copy gives the singular message."
      ]
    }
  ],
  "links": {
    "depends_on": [
      "MPCOPY-01"
    ]
  }
}
== decisions/DEC-MPCOPY-EVENT.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DEC-MPCOPY-EVENT",
  "type": "decision",
  "title": "One bulk created event for a whole copy",
  "statement": "A copy that creates at least one entry publishes exactly one event of the existing type EventTypes.mealplan_entry_created, after the commit, with docume
... [8934 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_mealplan.py repos/repository_meals.py db/models/household/mealplan.py schema/meal_plan/new_meal.py; 
````
<details><summary>result, 2190 chars</summary>

````
<persisted-output>
Output too large (32.5KB). Full output saved to: /root/.claude/projects/-work-mealie/a9092a6a-780b-4bd8-8b6f-7b4ee9b29150/tool-results/bo2x1bl79.txt

Preview (start and end):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
[… 30.6KB omitted …]
    title: str = ""
    text: str = ""
    recipe_id: Annotated[UUID | None, Field(validate_default=True)] = None
    recipe_scale: Annotated[float, Field(gt=0)] = 1.0

    @field_validator("recipe_id")
    @classmethod
    def id_or_title(cls, value, info: ValidationInfo):
        if bool(value) is False and bool(info.data["title"]) is False:
            raise ValueError(f"`recipe_id={value}` or `title={info.data['title']}` must be provided")

        return value

    _validate_end_date = field_validator("end_date")(validate_end_date)


class PlanEntryUpdate(PlanEntryCreate):
    id: int
    group_id: UUID
    user_id: UUID


class PlanEntrySave(PlanEntryCreate):
    group_id: UUID
    user_id: UUID
    model_config = ConfigDict(from_attributes=True)


class PlanEntryOut(PlanEntryUpdate, MealieOutModel):
    household_id: UUID
    position: int = 0
    recipe: RecipeSummary | None = None
    updated_at: datetime.datetime | None = UpdatedAtField(None)
    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [
            selectinload(GroupMealPlan.recipe).options(*RecipeSummary.loader_options()),
            selectinload(GroupMealPlan.user).load_only(User.household_id),
        ]


class PlanEntryCopyOut(MealieOutModel):
    created: list[PlanEntryOut]
    skipped_days: list[date]


class PlanEntryPagination(PaginationBase):
    items: list[PlanEntryOut]
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/mealie/mealie; ls services/household_services; grep -rn "MealPlanCopy\|mealplan_copy\|copy_meal" --include=*.py . | grep -v "^./routes/households/controller_mealplan.py"
````
<details><summary>result, 75 chars</summary>

````
__init__.py
household_service.py
mealplan_ical_service.py
shopping_lists.py
````
</details>

**10. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_mealplan.py
````
<details><summary>result, 13404 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import not_found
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
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes

    def _require_group_recipe(self, recipe_id: UUID | None) -> None:
        if recipe_id is not None and self.group_recipes.get_one(
... [10904 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/mealie; cat repos/repository_meals.py core/exceptions.py
````
<details><summary>result, 13734 chars</summary>

````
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
                GroupMealPlan.end_date.is_not(None) if end_date_value is not None else GroupMealPla
... [11234 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/mealie; cat db/models/household/mealplan.py schema/meal_plan/new_meal.py db/models/_model_base.py; cat db/models/household/__init__.py; grep -rn "class GUID\|class NaiveDateTime\|class UpdatedAtField\|def UpdatedAtField" . 
````
<details><summary>result, 11740 chars</summary>

````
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
    categories: Mapped[list[Category]] = orm.relationship(Category, secondary=plan_rules_to_categories)
    tags: Mapped[list[Tag]] = orm.relationship(Tag, secondary=plan_rules_to_tags)
    households: Mapped[list[Household]] = orm.relationship("Household", secondary=plan_rules_to_households)

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlan(SqlAlchemyBase, BaseMixins):
    __tablename__ = "group_meal_plans"

    date: FilterableColumn[datetime.date] = mapped_column(Date, index=True, nullable=F
... [9240 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/mealie; cat ../tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; 
````
<details><summary>result, 20253 chars</summary>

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
... [17753 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/mealie; ls alembic/versions | sort | tail -4; cat alembic/versions/2026-11-25*; grep -rn "a136609cde0f" --include=* -r . ../tests | grep -v pycache; grep -rn "GroupMealPlan\b" --include=*.py . | grep -v "alembic\|routes/households/controller_mealplan.py\|repository_meals"; grep -rn "group_meal_plans" services db/fixes 
````
<details><summary>result, 4618 chars</summary>

````
2026-11-07-16.00.00_5c1e7d2a9b3f_index_recipes_by_group_and_created_at.py
2026-11-10-17.00.45_f3a1ae61d772_index_unindexed_foreign_keys.py
2026-11-15-23.24.31_08880d089634_add_enrich_non_ai_imports_to_ai_.py
2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py
"""add meal plan position

Revision ID: a136609cde0f
Revises: 08880d089634
Create Date: 2026-11-25 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op


# revision identifiers, used by Alembic.
revision = "a136609cde0f"
down_revision: str | None = "08880d089634"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.add_column(sa.Column("position", sa.Integer(), nullable=True))

    connection = op.get_bind()
    rows = connection.execute(
        sa.text(
            """
            SELECT group_meal_plans.id, users.household_id, group_meal_plans.date,
                   group_meal_plans.end_date
            FROM group_meal_plans
            LEFT JOIN users ON users.id = group_meal_plans.user_id
            ORDER BY users.household_id, group_meal_plans.date,
                     group_meal_plans.end_date,
                     CASE group_meal_plans.entry_type
                         WHEN 'breakfast' THEN 0 WHEN 'lunch' THEN 1 WHEN 'dinner' THEN 2
                         WHEN 'side' THEN 3 WHEN 'snack' THEN 4 WHEN 'drink' THEN 5
                         WHEN 'dessert' THEN 6 ELSE 7
                     END,
                     group_meal_plans.created_at DESC, group_meal_plans.id
            """
        )
    ).mappings()

    positions_by_day = {}
    updates = []
    for row in rows:
        # use end_date to distinguish day and week lists that share the same start date
        position_bucket = (row["household_id"], row["date"], row["end_date"] is not None)
        position = positions_by_day.get(position_bucket, 0)
        updates.append({"id": row["id"], "position": position})
        positions_by_day[position_bucket] = position + 1

    if updates:
        connection.execute(
            sa.text("UPDATE group_meal_plans SET position = :position WHERE id = :id"),
            updates,
        )

    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.alter_column("position", existing_type=sa.Integer(), nullable=False)


def downgrade():
    with op.batch_alter_table("group_meal_plans"
... [2118 more characters]
````
</details>

I've read the graph and the current copy code. Now I'm checking how the database layer handles new tables (backup/restore, user and household deletion), because undo needs stored state.


**15. Bash** 
````
cd /work/mealie/mealie; cat services/backups_v2/alchemy_exporter.py; cat db/models/_model_utils/datetime.py; cat db/models/users/users.py | sed -n 60,200p; grep -n "cascade\|common_args\|mapped_column\|relationship" db/models/household/household.py db/models/group/group.py | head -60; 
````
<details><summary>result, 25397 chars</summary>

````
import datetime
import os
import uuid
from logging import Logger
from os import path
from textwrap import dedent
from typing import Any

from alembic import command
from alembic.config import Config
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
from sqlalchemy import Connection, ForeignKey, ForeignKeyConstraint, MetaData, Table, create_engine, insert, text
from sqlalchemy.engine import base
from sqlalchemy.orm import sessionmaker

from mealie.db import init_db
from mealie.db.fixes.fix_migration_data import fix_migration_data
from mealie.db.init_db import ALEMBIC_DIR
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
    here comes back fr
... [22897 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie/mealie; cat alembic/versions/2026-10-15*; cat ../tests/unit_tests/test_meal_plan_recipe_scale_migration.py | head -60; grep -rn "a136609cde0f\|latest.*revision\|get_current_head\|check_migration\|compare_metadata" ../tests ../dev ../mealie/db | head; grep -rn "def handle_exception" -A30 routes/_base/mixins.py; grep -rn "class EventMealplanBulkData" -A10 services/event_bus_service/event_types.py; grep -rn "HTTP_403\|status_code=403\|status.HTTP_410" routes | head; cat routes/_base/permissions.py
````
<details><summary>result, 14960 chars</summary>

````
"""'add mealplan ical token to household preferences'

Revision ID: 1e69ea7cd45e
Revises: f3a8b6c1d2e4
Create Date: 2026-10-15 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "1e69ea7cd45e"
down_revision: str | None = "f3a8b6c1d2e4"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    with op.batch_alter_table("household_preferences", schema=None) as batch_op:
        batch_op.add_column(sa.Column("mealplan_ical_token", sa.String(), nullable=True))
        batch_op.create_index(
            batch_op.f("ix_household_preferences_mealplan_ical_token"), ["mealplan_ical_token"], unique=True
        )

    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    with op.batch_alter_table("household_preferences", schema=None) as batch_op:
        batch_op.drop_index(batch_op.f("ix_household_preferences_mealplan_ical_token"))
        batch_op.drop_column("mealplan_ical_token")

    # ### end Alembic commands ###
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
    "recipes/resolve-organizers.txt": "recipes.res
... [12460 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie; grep -rn "skippedDays\|skipped_days\|PlanEntryCopy" frontend/app docs/docs tests mealie --include=*.ts --include=*.md --include=*.vue --include=*.py | grep -v "tests/integration_tests/user_household_tests/test_group_mealplan_copy"; grep -rn "test_every_datetime_column" -A30 tests | head -50; sed -n 1,60p tests/integration_tests/test_route_permissions.py; grep -rn "foreign_keys" mealie/db/db_setup.py mealie/db/init_db.py; ls frontend/node_modules 2>/dev/null | head -2; grep -n "py:\|^\[tasks" -A4 mise.toml | head -80; ursus context MPCOPY --subtree | grep -c .; ursus sync --help
````
<details><summary>result, 10186 chars</summary>

````
mealie/routes/households/controller_mealplan.py:18:    PlanEntryCopyCreate,
mealie/routes/households/controller_mealplan.py:19:    PlanEntryCopyOut,
mealie/routes/households/controller_mealplan.py:241:    @router.post("/copy", response_model=PlanEntryCopyOut, status_code=201)
mealie/routes/households/controller_mealplan.py:242:    def copy_entries(self, data: PlanEntryCopyCreate):
mealie/schema/meal_plan/new_meal.py:63:class PlanEntryCopyMode(StrEnum):
mealie/schema/meal_plan/new_meal.py:71:class PlanEntryCopyCreate(MealieModel):
mealie/schema/meal_plan/new_meal.py:76:    mode: PlanEntryCopyMode = PlanEntryCopyMode.append
mealie/schema/meal_plan/new_meal.py:139:class PlanEntryCopyOut(MealieOutModel):
mealie/schema/meal_plan/new_meal.py:141:    skipped_days: list[date]
mealie/schema/meal_plan/__init__.py:4:    PlanEntryCopyCreate,
mealie/schema/meal_plan/__init__.py:5:    PlanEntryCopyMode,
mealie/schema/meal_plan/__init__.py:6:    PlanEntryCopyOut,
mealie/schema/meal_plan/__init__.py:25:    "PlanEntryCopyCreate",
mealie/schema/meal_plan/__init__.py:26:    "PlanEntryCopyMode",
mealie/schema/meal_plan/__init__.py:27:    "PlanEntryCopyOut",
mealie/repos/repository_meals.py:10:    PlanEntryCopyCreate,
mealie/repos/repository_meals.py:11:    PlanEntryCopyMode,
mealie/repos/repository_meals.py:12:    PlanEntryCopyOut,
mealie/repos/repository_meals.py:140:    def copy(self, data: PlanEntryCopyCreate, user_id: UUID4) -> PlanEntryCopyOut:
mealie/repos/repository_meals.py:158:            if data.mode is not PlanEntryCopyMode.replace:
mealie/repos/repository_meals.py:163:                    if data.mode is PlanEntryCopyMode.skip:
mealie/repos/repository_meals.py:192:            if data.mode is PlanEntryCopyMode.replace:
mealie/repos/repository_meals.py:209:            result = PlanEntryCopyOut(
mealie/repos/repository_meals.py:211:                skipped_days=sorted(day for day, is_week in occupied if not is_week),
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py:21:def test_every_datetime_column_survives_a_backup():
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-22-    """Restores rebuild datetimes by column name, so an unregistered one comes back as a string.
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-23-
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-24-    The failure is silent at backup time and only shows up on restore, so this asserts the two stay
tests/un
... [7686 more characters]
````
</details>

Design is settled: undo gets a new table holding a snapshot, written in the same transaction as the copy. Checking `auto_init` and the route-permission tests, then writing the code.


**18. Bash** 
````
cd /work/mealie; cat mealie/db/models/_model_utils/auto_init.py | sed -n 90,220p; grep -n "^def test\|ANY_VALID\|MUTAT\|unguarded" tests/integration_tests/test_route_permissions.py; ls .semgrep; grep -n "mealplan" -B2 -A8 mealie/lang/messages/en-US.json | head -60; grep -n '"exceptions"' -A20 mealie/lang/messages/en-US.json
````
<details><summary>result, 9258 chars</summary>

````
    return group_id is not None and "group_id" in inspect(relation_cls).columns


def _lookup_stmt(relation_cls: type[SqlAlchemyBase], lookup_attr: str, value, group_id):
    """Select the related row by `lookup_attr`, limited to `group_id` when the model is group-scoped.

    Without `group_id` (the parent carries no group) the lookup stays unscoped.
    """
    stmt = select(relation_cls).filter_by(**{lookup_attr: value})
    if _is_group_scoped(relation_cls, group_id):
        stmt = stmt.where(relation_cls.group_id == group_id)
    return stmt


def handle_many_to_many(session, get_attr, relation_cls, all_elements: list[dict], group_id=None):
    """
    Proxy call to `handle_one_to_many_list` for many-to-many relationships. Because functionally, they do the same
    """
    return handle_one_to_many_list(session, get_attr, relation_cls, all_elements, group_id)


def handle_one_to_many_list(
    session: Session,
    get_attr,
    relation_cls: type[SqlAlchemyBase],
    all_elements: list[dict] | list[str],
    group_id=None,
):
    elems_to_create: list[dict] = []
    updated_elems: list[dict] = []

    cfg = _get_config(relation_cls)
    scoped = _is_group_scoped(relation_cls, group_id)

    for elem in all_elements:
        elem_id = elem.get(get_attr, None) if isinstance(elem, dict) else elem
        stmt = _lookup_stmt(relation_cls, get_attr, elem_id, group_id)
        existing_elem = session.execute(stmt).scalars().one_or_none()

        if existing_elem is None and isinstance(elem, dict):
            if scoped:
                # A row outside the caller's group is treated as unknown and created in the caller's group.
                # Its primary key is taken, so the new row gets a fresh one.
                elem = {**elem, "group_id": group_id}
                if get_attr == "id" and session.execute(_lookup_stmt(relation_cls, "id", elem_id, None)).first():
                    elem.pop("id")
            elems_to_create.append(elem)
            continue

        elif existing_elem is None:
            continue

        elif isinstance(elem, dict):
            for key, value in elem.items():
                if key not in cfg.exclude and key not in _OWNERSHIP_COLUMNS:
                    setattr(existing_elem, key, value)

        updated_elems.append(existing_elem)

    new_elems = [safe_call(relation_cls, elem.copy(), session=session) for elem in elems_to_create]
    return new_elems + updated_elems


def auto_init():  # sourcery no-metrics
    "
... [6758 more characters]
````
</details>

**19. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re, pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "mealie/db/models/household/mealplan.py"
sub(m, "from sqlalchemy import Column, Date, Float, ForeignKey, Integer, String, Table, UniqueConstraint, orm",
       "from sqlalchemy import Column, Date, Float, ForeignKey, Integer, String, Table, Text, UniqueConstraint, orm")
sub(m, "from .._model_utils.auto_init import auto_init\n", "from .._model_utils.auto_init import auto_init\nfrom .._model_utils.datetime import NaiveDateTime\n")
pathlib.Path(m).write_text(pathlib.Path(m).read_text() + '''

class GroupMealPlanCopy(SqlAlchemyBase, BaseMixins):
    """What one meal plan copy did, kept so that it can be undone"""

    __tablename__ = "group_meal_plan_copies"

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    # not a foreign key: the row goes with its user, and a household can only be deleted once it has no users
    household_id: Mapped[GUID] = mapped_column(GUID, nullable=False, index=True)
    user_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    user: Mapped[User] = orm.relationship("User", back_populates="mealplan_copies")
    undone_at: Mapped[datetime.datetime | None] = mapped_column(NaiveDateTime, nullable=True)
    snapshot: Mapped[str] = mapped_column(Text, nullable=False)
    """JSON. Kept as text because a backup restore rewrites the values inside nested JSON"""

    @auto_init()
    def __init__(self, **_) -> None:
        pass
''')

sub("mealie/db/models/household/__init__.py", "from .mealplan import GroupMealPlan, GroupMealPlanRules", "from .mealplan import GroupMealPlan, GroupMealPlanCopy, GroupMealPlanRules")
sub("mealie/db/models/household/__init__.py", '    "GroupMealPlan",\n', '    "GroupMealPlan",\n    "GroupMealPlanCopy",\n')

u = "mealie/db/models/users/users.py"
sub(u, "from ..household.mealplan import GroupMealPlan\n", "from ..household.mealplan import GroupMealPlan, GroupMealPlanCopy\n")
sub(u, '    shopping_lists: Mapped[list[ShoppingList]] = orm.relationship("ShoppingList", **sp_args)\n',
'''    mealplan_copies: Mapped[list[GroupMealPlanCopy]] = orm.relationship("GroupMealPlanCopy", **sp_args)
    shopping_lists: Mapped[list[ShoppingList]] = orm.relationship("ShoppingList", **sp_args)
''')

sub("mealie/services/backups_v2/alchemy_exporter.py", '        "tokens_valid_after",\n', '        "tokens_valid_after",\n        "undone_at",\n')

pathlib.Path("mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py").write_text('''"""add meal plan copies

Revision ID: 7d4e9b1c2a5f
Revises: a136609cde0f
Create Date: 2026-12-22 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

import mealie.db.migration_types

# revision identifiers, used by Alembic.
revision = "7d4e
... [18476 more characters]
````
<details><summary>result, 1432 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
WARNING  2026-12-22T16:04:43 - Secrets directory '/run/secrets' does not exist
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/mealplan.py
 M mealie/db/models/users/users.py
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
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py
````
</details>

**20. Bash** 
````
git diff mealie/schema/meal_plan/__init__.py; git checkout mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && python3 - <<'EOF'
import pathlib
p=pathlib.Path("mealie/repos/repository_meals.py"); s=p.read_text()
old='''                entry = GroupMealPlan(session=self.session, **_values(snapshot, _RemovedEntry))
'''
new='''                values = _values(snapshot, _RemovedEntry)
                del values["id"]
                entry = GroupMealPlan(session=self.session, **values)
'''
assert old in s; p.write_text(s.replace(old,new))
EOF
git diff --stat; uv run --frozen ruff format . ; uv run --frozen ruff check . ; uv run --frozen mypy mealie 2>&1 | tail -5
````
<details><summary>result, 2338 chars</summary>

````
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 2af28d8..fcd31a6 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -4,6 +4,8 @@ from .new_meal import (
     PlanEntryCopyCreate,
     PlanEntryCopyMode,
     PlanEntryCopyOut,
+    PlanEntryCopySkipped,
+    PlanEntryCopyUndoOut,
     PlanEntryCreate,
     PlanEntryOut,
     PlanEntryPagination,
@@ -25,6 +27,8 @@ __all__ = [
     "PlanEntryCopyCreate",
     "PlanEntryCopyMode",
     "PlanEntryCopyOut",
+    "PlanEntryCopySkipped",
+    "PlanEntryCopyUndoOut",
     "PlanEntryCreate",
     "PlanEntryOut",
     "PlanEntryPagination",
Updated 8 paths from the index
 mealie/core/exceptions.py                       |  16 ++
 mealie/db/models/household/__init__.py          |   3 +-
 mealie/db/models/household/mealplan.py          |  22 +-
 mealie/db/models/users/users.py                 |   3 +-
 mealie/lang/messages/en-US.json                 |   2 +
 mealie/repos/repository_meals.py                | 292 +++++++++++++++++++++---
 mealie/routes/households/controller_mealplan.py |  36 ++-
 mealie/schema/meal_plan/__init__.py             |   4 +
 mealie/schema/meal_plan/new_meal.py             |  18 +-
 mealie/services/backups_v2/alchemy_exporter.py  |   1 +
 tests/utils/api_routes/__init__.py              |   5 +
 11 files changed, 366 insertions(+), 36 deletions(-)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
781 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
mealie/repos/repository_meals.py: error: Variable "mealie.repos.repository_meals._RemovedEntry.date" is not valid as a type  [valid-type]
mealie/repos/repository_meals.py:39: error: Variable "mealie.repos.repository_meals._EntryContent.date" is not valid as a type  [valid-type]
mealie/repos/repository_meals.py:39: note: See https://mypy.readthedocs.io/en/stable/common_issues.html#variables-vs-type-aliases
mealie/repos/repository_meals.py:420: error: Argument 1 to "_values" has incompatible type "_RemovedEntry"; expected "GroupMealPlan"  [arg-type]
Found 4 errors in 1 file (checked 491 source files)
````
</details>

**21. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("mealie/repos/repository_meals.py"); s=p.read_text()
def sub(o,n):
    global s; assert o in s,o; s=s.replace(o,n,1)
sub("from datetime import UTC, date, datetime, timedelta\n","import datetime as dt\nfrom datetime import UTC, date, datetime, timedelta\n")
sub("    date: date\n    end_date: date | None\n","    date: dt.date\n    end_date: dt.date | None\n")
sub("def _values(entry: GroupMealPlan,","def _values(entry: Any,")
p.write_text(s)
EOF
uv run --frozen ruff format .; uv run --frozen ruff check .; uv run --frozen mypy mealie 2>&1 | tail -5
````
<details><summary>result, 496 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
781 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 491 source files
````
</details>

Static checks pass. Now the tests: I'm updating the copy tests to the meal-level rules and adding undo tests.


**22. Bash** 
````
cat > /tmp/t.py <<'EOF'
import pathlib
p=pathlib.Path("tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"); s=p.read_text()
def sub(o,n,c=1):
    global s; assert s.count(o)==c,(o,s.count(o)); s=s.replace(o,n)

sub('from datetime import date, timedelta\n','from datetime import UTC, date, datetime, timedelta\nfrom uuid import uuid4\n')
sub('''def test_copy_mealplan_contract(''', '''def meals(start: date, *items: tuple[int, str]) -> list[dict]:
    """The `skipped` list for `(day offset, entry type)` pairs"""
    return [{"date": day(start, offset).isoformat(), "entryType": entry_type} for offset, entry_type in items]


def test_copy_mealplan_contract(''')
sub('''    assert set(body) == {"created", "skippedDays"}
    assert body["skippedDays"] == []''', '''    assert set(body) == {"copyId", "created", "skipped"}
    assert body["skipped"] == []''')
sub('''    assert empty == {"created": [], "skippedDays": []}''', '''    assert empty == {"copyId": empty["copyId"], "created": [], "skipped": []}
    assert empty["copyId"] != body["copyId"]''')

# replace and skip
a=s.index('def test_copy_mealplan_replace('); b=s.index('def test_copy_mealplan_week_entries(')
s=s[:a]+'''def test_copy_mealplan_replace(api_client: TestClient, unique_user: TestUser):
    source = date(2104, 3, 1)
    target = date(2104, 4, 10)
    create_entry(api_client, unique_user, source, "new dinner", entryType="dinner")
    create_entry(api_client, unique_user, source, "new week dinner", week=True, entryType="dinner")
    create_entry(api_client, unique_user, target, "old dinner 1", entryType="dinner")
    create_entry(api_client, unique_user, target, "old breakfast", entryType="breakfast")
    create_entry(api_client, unique_user, target, "old dinner 2", entryType="dinner")
    create_entry(api_client, unique_user, target, "old week dinner", week=True, entryType="dinner")
    create_entry(api_client, unique_user, target, "old week lunch", week=True, entryType="lunch")
    create_entry(api_client, unique_user, day(target, 1), "nothing arrives", entryType="dinner")
    create_entry(api_client, unique_user, day(target, -1), "week before", week=True, entryType="dinner")

    body = copy_entries(api_client, unique_user, source, day(source, 1), target, "replace")

    assert body["skipped"] == []
    entries = get_entries(api_client, unique_user, day(target, -1), day(target, 2))
    assert titles(entries, target) == ["old breakfast", "new dinner"]
    assert titles(entries, target, week=True) == ["old week lunch", "new week dinner"]
    assert titles(entries, day(target, 1)) == ["nothing arrives"]
    assert titles(entries, day(target, -1), week=True) == ["week before"]

    # nothing to copy, so nothing is removed
    empty = date(2104, 8, 1)
    assert copy_entries(api_client, unique_user, empty, empty, target, "replace")["created"] == []
    assert get_entries(api_client, unique_user, day(target, -1), day(target, 2)) == entries


def test_copy_mealplan_skip(api_c
... [20285 more characters]
````
<details><summary>result, 8174 chars</summary>

````
110:households_mealplans_copy = "/api/households/mealplans/copy"
111:"""`/api/households/mealplans/copy`"""
432:def households_mealplans_copy_copy_id_undo(copy_id):
433:    """`/api/households/mealplans/copy/{copy_id}/undo`"""
434:    return f"{prefix}/households/mealplans/copy/{copy_id}/undo"
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 780 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade 38514b39a824 -> b3dbb554ba53, postgres fuzzy search
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade b3dbb554ba53 -> 04ac51cbe9a4, added group slug
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade 04ac51cbe9a4 -> 1825b5225403, added recipe note to shopping list recipe ref
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade 1825b5225403 -> bcfdad6b7355, remove tool name and slug unique contraints
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade bcfdad6b7355 -> 0341b154f79a, added normalized unit and food names
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade 0341b154f79a -> dded3119c1fe, added unique constraints
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade dded3119c1fe -> ba1e4a6cfe99, added plural names and alias tables for foods and units
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade ba1e4a6cfe99 -> 2298bb460ffd, added user to shopping list
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade 2298bb460ffd -> 09aba125b57a, add OIDC auth method
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade 09aba125b57a -> d7c6efd2de42, migrate favorites and ratings to user_ratings
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade d7c6efd2de42 -> 7788478a0338, add group recipe actions
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade 7788478a0338 -> 32d69327997b, Add staple flag to foods
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade 32d69327997b -> feecc8ffb956, add households
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade feecc8ffb956 -> be568e39ffdf, added household recipe lock setting and household management user permission
[INFO|migration|L611] 2026-12-22T16:06:07: Running upgrade be568e39ffdf -> 1fe4bd37ccc8, add households filter to meal plans
[INFO|migratio
... [5674 more characters]
````
</details>

**23. Bash** 
````
uv run --frozen pytest -q -n 3 --dist loadfile -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_copy.py 2>&1 | grep -E "^(FAILED|E )|passed|failed|Error" | head -60
````
<details><summary>result, 1761 chars</summary>

````
E       AssertionError: assert ['week lunch ...'week source'] == ['week source...lunch source']
E         
E         At index 0 diff: 'week lunch source' != 'week source'
E         Use -v to get more diff
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:287: AssertionError
E       AssertionError: assert [{'date': '21...d week', ...}] == [{'date': '21...dinner', ...}]
E         
E         At index 1 diff: {'date': '2120-04-01', 'endDate': None, 'entryType': 'dinner', 'title': 'second dinner', 'text': '', 'recipeId': None, 'recipeScale': 1.0, 'id': 110, 'groupId': 'ff36e1f4-5209-497b-8b8e-34bf895700f8', 'userId': '67d8546c-2757-49d7-9a9f-88d11a422d18', 'householdId': 'c22116d1-a53e-49fe-9bd6-fe61f34abf8e', 'position': 2, 'recipe': None, 'updatedAt': '2026-12-22T16:06:50.630159Z'} != {'date': '2120-04-01', 'endDate': '2120-04-07', 'entryType': 'breakfast', 'title': 'old week', 'text': '', 'recipeId': None, 'recipeScale': 1.0, 'id': 112, 'groupId': 'ff36e1f...
E         
E         ...Full output truncated, use '-vv' to show
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:551: AssertionError
            raise ValueError(f"Group {group} does not exist; cannot create user")
            raise ValueError(
E       TypeError: User._set_permissions() missing 1 required positional argument: 'admin'
mealie/db/models/users/users.py:181: TypeError
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_restores_the_plan
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_deleting_a_user_deletes_their_copies
````
</details>

Three test-side mistakes (expected order in two places, a missing field when creating a user). Fixing them.


**24. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"); s=p.read_text()
def sub(o,n,c=1):
    global s; assert s.count(o)==c,(o,s.count(o)); s=s.replace(o,n)
# the week list holds lunch before dinner
sub('["week source", "week lunch source"]','["week lunch source", "week source"]')
sub('''    assert result["restored"] == [
        entry for entry in before if entry["id"] in {dinner["id"], second["id"], week["id"]}
    ]''','''    # day entries before week entries, like `created`
    by_id = {entry["id"]: entry for entry in before}
    assert result["restored"] == [by_id[entry["id"]] for entry in removed]''')
sub('''                "household": owner.household,
''','''                "household": owner.household,
                "admin": False,
''')
p.write_text(s)
EOF
uv run --frozen ruff format . >/dev/null; uv run --frozen ruff check .; uv run --frozen pytest -q -n 3 --dist loadfile -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_copy.py 2>&1 | grep -E "^(FAILED|E )|passed|failed|Error" | head -40
````
<details><summary>result, 2317 chars</summary>

````
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
  File "<stdin>", line 4, in sub
AssertionError: ('    assert result["restored"] == [\n        entry for entry in before if entry["id"] in {dinner["id"], second["id"], week["id"]}\n    ]', 0)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
E       AssertionError: assert ['week lunch ...'week source'] == ['week source...lunch source']
E         
E         At index 0 diff: 'week lunch source' != 'week source'
E         Use -v to get more diff
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:287: AssertionError
E       AssertionError: assert [{'date': '21...d week', ...}] == [{'date': '21...dinner', ...}]
E         
E         At index 1 diff: {'date': '2120-04-01', 'endDate': None, 'entryType': 'dinner', 'title': 'second dinner', 'text': '', 'recipeId': None, 'recipeScale': 1.0, 'id': 110, 'groupId': '30a365b6-8656-42cb-bf4d-0e036a135f8f', 'userId': 'd04dbb74-5ae5-45d2-8030-22fe379cd60f', 'householdId': '3227a6ec-26e0-412b-b589-fbf5b67374c5', 'position': 2, 'recipe': None, 'updatedAt': '2026-12-22T16:07:25.608430Z'} != {'date': '2120-04-01', 'endDate': '2120-04-07', 'entryType': 'breakfast', 'title': 'old week', 'text': '', 'recipeId': None, 'recipeScale': 1.0, 'id': 112, 'groupId': '30a365b...
E         
E         ...Full output truncated, use '-vv' to show
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:551: AssertionError
            raise ValueError(f"Group {group} does not exist; cannot create user")
            raise ValueError(
E       TypeError: User._set_permissions() missing 1 required positional argument: 'admin'
mealie/db/models/users/users.py:181: TypeError
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_restores_the_plan
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_deleting_a_user_deletes_their_copies
````
</details>

**25. Bash** 
````
python3 - <<'EOF'
import pathlib,re
p=pathlib.Path("tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"); s=p.read_text()
s=s.replace('["week source", "week lunch source"]','["week lunch source", "week source"]')
s,n=re.subn(r'    assert result\["restored"\] == \[\s*entry for entry in before if[^\n]*\n(    \]\n)?','''    # day entries before week entries, like `created`
    by_id = {entry["id"]: entry for entry in before}
    assert result["restored"] == [by_id[entry["id"]] for entry in removed]
''',s); assert n==1
a='"household": owner.household,\n'; assert a in s
s=s.replace(a,a+'                "admin": False,\n')
p.write_text(s)
EOF
uv run --frozen ruff format . >/dev/null 2>&1; uv run --frozen ruff check .; uv run --frozen pytest -q -n 3 --dist loadfile -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_copy.py 2>&1 | grep -E "^(FAILED|E )|passed|failed|Error" | head -40
````
<details><summary>result, 154 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
````
</details>

**26. Bash** 
````
uv run --frozen pytest -n 3 --dist loadfile tests/integration_tests/user_household_tests/test_group_mealplan_copy.py > /tmp/copy.log 2>&1; echo $?; grep -E "^FAILED|^E |passed|failed|[0-9]+ error" /tmp/copy.log | grep -v INFO | tail -30; grep -n "addopts" -A5 pyproject.toml
````
<details><summary>result, 209 chars</summary>

````
0
36 passed in 18.50s
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
112-python_files = 'test_*'
113-python_functions = 'test_*'
````
</details>

All 36 copy and undo tests pass. Next: the neighbouring suites, a model-versus-migration comparison, and a real backup and restore with a copy record in it.


**27. Bash** 
````
uv run --frozen pytest -n 3 --dist loadfile tests/integration_tests/user_household_tests tests/unit_tests tests/integration_tests/test_route_permissions.py > /tmp/all.log 2>&1; echo $?; grep -E "^FAILED|passed|failed" /tmp/all.log | grep -v INFO | tail -15
cat > /tmp/mig.py <<'EOF'
import os, sys, tempfile
sys.path.insert(0, os.getcwd())
os.environ["DATA_DIR"] = tempfile.mkdtemp()
os.environ["PRODUCTION"] = "true"
from alembic.autogenerate import compare_metadata
from alembic.migration import MigrationContext
from alembic.config import Config
from alembic import command
from sqlalchemy import create_engine
from mealie.db import init_db
from mealie.db.models._model_base import SqlAlchemyBase
from mealie.core.config import get_app_settings
import mealie.db.models  # noqa
init_db.main()
url = get_app_settings().DB_URL
engine = create_engine(url)
with engine.connect() as c:
    for d in compare_metadata(MigrationContext.configure(c), SqlAlchemyBase.metadata):
        if "meal_plan_cop" in str(d): print("DIFF", d)
cfg = Config(str(init_db.ALEMBIC_DIR / "alembic.ini"))
command.downgrade(cfg, "a136609cde0f"); command.upgrade(cfg, "head")
print("downgrade/upgrade ok")
# backup round trip with a copy record
from datetime import date
from mealie.db.db_setup import session_context
from mealie.repos.all_repositories import get_repositories
from mealie.schema.meal_plan import PlanEntryCopyCreate, PlanEntryCreate, PlanEntrySave
from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter
from sqlalchemy import text
with session_context() as s:
    user = get_repositories(s, group_id=None, household_id=None).users.get_all()[0]
    meals = get_repositories(s, group_id=user.group_id, household_id=user.household_id).meals
    meals.create(PlanEntrySave(date=date(2030,1,1), title="a", group_id=user.group_id, user_id=user.id))
    meals.create(PlanEntrySave(date=date(2030,2,1), title="old", group_id=user.group_id, user_id=user.id))
    copy = meals.copy(PlanEntryCopyCreate(start_date=date(2030,1,1), end_date=date(2030,1,1), target_start_date=date(2030,2,1), mode="replace"), user_id=user.id)
exporter = AlchemyExporter(url)
dump = exporter.dump()
exporter.drop_all()
exporter.restore(dump)
with session_context() as s:
    meals = get_repositories(s, group_id=user.group_id, household_id=user.household_id).meals
    out = meals.undo_copy(copy.copy_id, user_id=user.id)
    print("undo after restore:", out.removed_ids, [e.title for e in out.restored])
EOF
uv run --frozen python /tmp/mig.py 2>&1 | grep -E "DIFF|ok|undo after|Error|Traceback" | grep -v INFO | tail
````
<details><summary>result, 2486 chars</summary>

````
1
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
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[3 tablespoons (42g) water, at room temperature-expected_extra_amounts0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[1 cup plus 2 tablespoons (134g) King Arthur Unbleached Bread Flour-expected_extra_amounts1]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 tbsp apple cider vinegar (30ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 cups water (480ml)]
20 failed, 1856 passed, 7 skipped in 60.21s (0:01:00)
downgrade/upgrade ok
undo after restore: [3] ['old']
````
</details>

**28. Bash** 
````
grep -E "^FAILED" /tmp/all.log | grep -v nlp_parser; git stash -u -q && uv run --frozen pytest -n 3 -q -p no:logging tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py 2>&1 | tail -3; git stash pop -q; git status --short
````
<details><summary>result, 826 chars</summary>

````
[INFO|init_db|L134] 2026-12-22T16:10:10: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-22T16:10:10: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-22T16:10:10: Generating Default User
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/mealplan.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py
````
</details>

**29. Bash** 
````
git stash -u -q && uv run --frozen pytest -n 3 tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py > /tmp/base.log 2>&1; echo $?; git stash pop -q; grep -E "passed|failed" /tmp/base.log | tail -1; git status --short | wc -l
````
<details><summary>result, 34 chars</summary>

````
1
20 failed, 1 passed in 14.00s
13
````
</details>

The only 20 failures are in the NLP parser tests, and they fail the same way without my changes. Now the check the skill asks for: break each stated property in the source and confirm a test fails.


**30. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import pathlib, subprocess
R="mealie/repos/repository_meals.py"
muts = {
 "skip-by-day": (R,"meal = (new_date, source.end_date is not None, source.entry_type)\n","meal = (new_date, source.end_date is not None, source.entry_type)\n                meals = {(d, w, source.entry_type) for d, w, _ in meals}\n"),
 "skip-week-ignored": (R,"meals = {(*_list_key(entry), entry.entry_type) for entry in targets}","meals = {(entry.date, False, entry.entry_type) for entry in targets}"),
 "replace-all": (R,"if (*_list_key(entry), entry.entry_type) in replaced]","]"),
 "skipped-unsorted": (R,"type_order.index(meal[1])","-type_order.index(meal[1])"),
 "replace-pos0": (R,"if entry.id not in removed_ids:","if entry.id not in removed_ids and data.mode is not PlanEntryCopyMode.replace:"),
 "no-change-check": (R,"and _CreatedEntry(**_values(entry, _CreatedEntry)) == snapshot","and True"),
 "no-createdat": (R,"and _CreatedEntry(**_values(entry, _CreatedEntry)) == snapshot","and _CreatedEntry(**_values(entry, _CreatedEntry)).model_copy(update={'created_at': snapshot.created_at}) == snapshot"),
 "no-403": (R,"if record.user_id != user_id:","if False:"),
 "no-household": (R,"GroupMealPlanCopy.id == copy_id, GroupMealPlanCopy.household_id == self.household_id","GroupMealPlanCopy.id == copy_id"),
 "no-409": (R,"if record.undone_at is not None:\n            raise","if False:\n            raise"),
 "no-410": (R,"if now - record.created_at > COPY_UNDO_PERIOD:","if False:"),
 "early-commit": (R,"            removed_ids = self._remove_unchanged(snapshot.created)\n","            removed_ids = self._remove_unchanged(snapshot.created)\n            self.session.commit()\n"),
 "no-updateat": (R,"                entry.update_at = snapshot.update_at\n",""),
 "raw-position": (R,"index = preceding[-1] + 1 if preceding else following[0] if following else 0","index = min(snapshot.position, len(merged))"),
 "no-following": (R,"following[0] if following else 0","0"),
 "no-bump": (R,"position = max(entry.position, position + 1)","position = entry.position"),
 "keep-id-always": (R,"if snapshot.id not in taken_ids:","if True:"),
 "no-recipe-filter": (R,"(snapshot.recipe_id is None or snapshot.recipe_id in recipe_ids)","True"),
 "no-user-filter": (R,"if snapshot.user_id in user_ids and","if"),
 "no-user-cascade": ("mealie/db/models/users/users.py",'    mealplan_copies: Mapped[list[GroupMealPlanCopy]] = orm.relationship("GroupMealPlanCopy", **sp_args)\n',''),
 "no-backup-col": ("mealie/services/backups_v2/alchemy_exporter.py",'        "undone_at",\n',''),
}
for name,(f,a,b) in muts.items():
    p=pathlib.Path(f); o=p.read_text(); assert a in o,name
    if name=="no-user-cascade":
        m=pathlib.Path("mealie/db/models/household/mealplan.py"); mo=m.read_text()
        m.write_text(mo.replace('    user: Mapped[User] = orm.relationship("User", back_populates="mealplan_copies")\n',''))
    p.write_text(o.replace(a,b,1))
    try:
        t = "tests/unit_tests/services_tests/
... [641 more characters]
````
<details><summary>result, 1857 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
skip-by-day CAUGHT ['test_copy_mealplan_skip', 'test_copy_mealplan_week_entries']
skip-week-ignored CAUGHT ['test_copy_mealplan_week_entries']
replace-all CAUGHT ['test_copy_mealplan_replace', 'test_undo_mealplan_copy_restores_the_order_in_a_changed_day', 'test_undo_mealplan_copy_restores_the_plan']
skipped-unsorted CAUGHT ['test_copy_mealplan_skip', 'test_copy_mealplan_week_entries']
replace-pos0 SURVIVED []
no-change-check CAUGHT ['test_undo_mealplan_copy_keeps_changed_entries', 'test_undo_mealplan_copy_with_reused_ids']
no-createdat CAUGHT ['test_undo_mealplan_copy_with_reused_ids']
no-403 CAUGHT ['test_undo_mealplan_copy_access']
no-household CAUGHT ['test_undo_mealplan_copy_access']
no-409 SURVIVED []
no-410 CAUGHT ['test_undo_mealplan_copy_expires']
early-commit CAUGHT ['test_undo_mealplan_copy_is_atomic[before_insert-2128]']
no-updateat SURVIVED []
raw-position CAUGHT ['test_undo_mealplan_copy_restores_the_order_in_a_changed_day']
no-following CAUGHT ['test_undo_mealplan_copy_restores_the_order_in_a_changed_day']
no-bump CAUGHT ['test_undo_mealplan_copy_restores_the_order_in_a_changed_day']
keep-id-always CAUGHT ['test_undo_mealplan_copy_with_reused_ids']
no-recipe-filter CAUGHT ['test_undo_mealplan_copy_leaves_out_what_is_gone']
Command did not complete within its 600s timeout and was moved to the background (ID: b22npcvb8). Output is being written to: /tmp/claude-0/-work-mealie/a9092a6a-780b-4bd8-8b6f-7b4ee9b29150/tasks/b22npcvb8.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**31. Bash** 
````
sleep 45; tail -5 /tmp/claude-0/-work-mealie/a9092a6a-780b-4bd8-8b6f-7b4ee9b29150/tasks/b22npcvb8.output
````
<details><summary>result, 378 chars</summary>

````
no-following CAUGHT ['test_undo_mealplan_copy_restores_the_order_in_a_changed_day']
no-bump CAUGHT ['test_undo_mealplan_copy_restores_the_order_in_a_changed_day']
keep-id-always CAUGHT ['test_undo_mealplan_copy_with_reused_ids']
no-recipe-filter CAUGHT ['test_undo_mealplan_copy_leaves_out_what_is_gone']
no-user-filter CAUGHT ['test_undo_mealplan_copy_leaves_out_what_is_gone']
````
</details>

**32. Bash** 
````
sleep 100; tail -3 /tmp/claude-0/-work-mealie/a9092a6a-780b-4bd8-8b6f-7b4ee9b29150/tasks/b22npcvb8.output; cd /work/mealie; git status --short
````
<details><summary>result, 620 chars</summary>

````
13

[exited with code 0]
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/mealplan.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py
````
</details>

**33. Bash** 
````
cat /tmp/claude-0/-work-mealie/a9092a6a-780b-4bd8-8b6f-7b4ee9b29150/tasks/b22npcvb8.output | grep -E "CAUGHT|SURVIVED" | tail -3
````
<details><summary>result, 212 chars</summary>

````
no-user-filter CAUGHT ['test_undo_mealplan_copy_leaves_out_what_is_gone']
no-user-cascade CAUGHT ['test_deleting_a_user_deletes_their_copies']
no-backup-col CAUGHT ['test_every_datetime_column_survives_a_backup']
````
</details>

**34. Bash** 
````
python3 - <<'EOF'
import pathlib
def sub(path,o,n):
    p=pathlib.Path(path); s=p.read_text(); assert s.count(o)==1,(o,s.count(o)); p.write_text(s.replace(o,n))
R="mealie/repos/repository_meals.py"
sub(R,"                entry.created_at = snapshot.created_at\n                entry.update_at = snapshot.update_at\n","")
sub(R,'                values = _values(snapshot, _RemovedEntry)\n','                # all its stored values, including when it was created and last changed\n                values = _values(snapshot, _RemovedEntry)\n')
T="tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
sub(T,'    assert titles(entries, day(target, -1), week=True) == ["week before"]\n','''    assert titles(entries, day(target, -1), week=True) == ["week before"]
    # the copies come after what stays
    positions = {entry["title"]: entry["position"] for entry in entries}
    assert positions["new dinner"] > positions["old breakfast"]
    assert positions["new week dinner"] > positions["old week lunch"]
''')
EOF
cat > /tmp/mut2.py <<'EOF'
import pathlib, subprocess
R=pathlib.Path("mealie/repos/repository_meals.py")
T="tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
for name, muts in {
 "replace-pos0":[("if entry.id not in removed_ids:","if entry.id not in removed_ids and data.mode is not PlanEntryCopyMode.replace:")],
 "no-409-both":[("if record.undone_at is not None:\n            raise","if False:\n            raise"),(", GroupMealPlanCopy.undone_at.is_(None))",")")],
 "no-updateat":[('                del values["id"]\n','                del values["id"]\n                del values["update_at"]\n')],
 "no-createdat":[('                del values["id"]\n','                del values["id"]\n                del values["created_at"]\n')],
}.items():
    o=R.read_text(); s=o
    for a,b in muts:
        assert a in s,(name,a); s=s.replace(a,b)
    R.write_text(s)
    try:
        r=subprocess.run(["uv","run","--frozen","pytest","-n","3","--dist","loadfile",T],capture_output=True,text=True)
        print(name,"CAUGHT" if r.returncode else "SURVIVED",[l.split("::")[1][:60] for l in r.stdout.splitlines() if l.startswith("FAILED")][:3])
    finally:
        R.write_text(o)
r=subprocess.run(["uv","run","--frozen","pytest","-n","3","--dist","loadfile",T],capture_output=True,text=True)
print("clean", r.returncode, r.stdout.strip().splitlines()[-1])
EOF
uv run --frozen python /tmp/mut2.py 2>&1 | grep -v UV_
````
<details><summary>result, 430 chars</summary>

````
replace-pos0 CAUGHT ['test_copy_mealplan_replace']
no-409-both CAUGHT ['test_undo_mealplan_copy_access']
no-updateat CAUGHT ['test_undo_mealplan_copy_restores_the_plan', 'test_undo_mealplan_copy_of_overlapping_ranges[replace-2122]', 'test_undo_mealplan_copy_is_atomic[before_insert-2128]']
no-createdat CAUGHT ['test_undo_mealplan_copy_restores_the_plan']
clean 0 [INFO|init_users|L62] 2026-12-22T16:25:50: Generating Default User
````
</details>

The tests now catch every stated property. Next is the graph: a new decision replaces the whole-day slot rule, the copy nodes get updated, and new nodes cover undo.


**35. MarkChapter** 
````
{
 "title": "Spec graph update"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**36. Bash** 
````
sed -i 's/# nothing is created: an empty range which still clears the target days, and a fully skipped copy/# nothing is created: an empty range in mode replace, and a fully skipped copy/' tests/integration_tests/user_household_tests/test_group_mealplan_copy.py && cat > /tmp/g.py <<'EOF'
import json, pathlib, subprocess
N=pathlib.Path("specgraph/nodes")
T="uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
def t(*names): return "uv run --frozen pytest " + " ".join(f"'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::{n}'" for n in names)
def edit(rel, **kw):
    p=N/rel; d=json.loads(p.read_text())
    for k,v in kw.items():
        if v is None: d.pop(k,None)
        else: d[k]=v
    p.write_text(json.dumps(d,indent=2)+"\n")
def V(names, *asserts): return [{"command": t(*names), "asserts": list(asserts)}]
def run(*a): subprocess.run(["ursus",*a],check=True)

edit("features/MPCOPY.json", description="A household copies the days startDate..endDate of its own meal plan so that the first day lands on targetStartDate, and the person who did it can take the copy back for 24 hours. Backend only: POST /api/households/mealplans/copy and .../copy/{copyId}/undo. No frontend UI.")
edit("api_contracts/API-MPCOPY.json",
  statement="Route on the existing meal plan router (GroupMealplanController). Request body PlanEntryCopyCreate (MealieModel): startDate (date, required), endDate (date, required; both days included), targetStartDate (date, required), mode (PlanEntryCopyMode: append | replace | skip; default append). Response 201, PlanEntryCopyOut (MealieOutModel): copyId (UUID, names the copy for undo, also when nothing was created), created (list[PlanEntryOut], the new entries, the same shape as GET returns, including recipe) and skipped (list[{date, entryType}], the meals left out by mode skip).",
  verification=V(["test_copy_mealplan_contract"],
    "omitting mode answers 201 with exactly the keys copyId, created and skipped (empty), and each copy gets its own copyId",
    "each created item equals the item GET /households/mealplans/{id} returns, in the documented order",
    "a copy of an empty range returns created empty; an unknown mode returns 422"),
  constraints=["Both directions' schemas live in mealie/schema/meal_plan/new_meal.py. Python names are snake_case (copy_id, target_start_date, entry_type); MealieModel provides the camelCase aliases.",
    "`created` is ordered by date, then day entries before week entries, then position.",
    "A request that copies nothing is not an error: 201 with an empty `created` and a copyId."])

# meal slots supersede the whole-day slots
run("new","decision","DEC-MPCOPY-MEALS","--title","The meal type decides which target entries a mode looks at",
    "--statement","A meal is one entryType in one list: the day entries of a date, or the week entries that start on a date. replace and skip compare each copied entry with the target entries of the sam
... [14857 more characters]
````
<details><summary>result, 6862 chars</summary>

````
error: not a valid decision node:
  /category: "data" is not one of "architecture", "stack" or 2 other candidates
Traceback (most recent call last):
  File "/tmp/g.py", line 88, in <module>
    run("new","decision","DEC-MPUNDO-RECORD","--title","Each copy stores a snapshot for its undo",
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        "--statement","Table group_meal_plan_copies (model GroupMealPlanCopy): id (the copyId), household_id (no foreign key), user_id (foreign key to users; deleted with the user), created_at, undone_at, snapshot (JSON in a Text column: the created entries' content, and every stored value of the removed entries with the ids before and after each in its list). The copy writes it in its own transaction. undone_at is listed in AlchemyExporter.look_for_datetime.",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        "--category","data","--rationale","Removed entries are gone from group_meal_plans, so undo needs their values. A separate table leaves every existing query on entries unchanged. Text, because a backup restore rewrites values inside nested JSON.",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        "--verification",t("test_deleting_a_user_deletes_their_copies")+" tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        "--assert","deleting a user deletes their records","--assert","undone_at survives a backup as a datetime","--parent","MPCOPY")
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/g.py", line 12, in run
    def run(*a): subprocess.run(["ursus",*a],check=True)
         
... [4362 more characters]
````
</details>

The CLI rejected `data` as a decision category. The script stopped partway, so I'm running the rest with `architecture`.


**37. Bash** 
````
python3 - <<'EOF'
s=open('/tmp/g.py').read()
head=s[:s.index('edit("features/MPCOPY.json"')]
rest=s[s.index('run("new","decision","DEC-MPUNDO-RECORD"'):].replace('"--category","data"','"--category","architecture"')
open('/tmp/g2.py','w').write(head+rest)
EOF
python3 /tmp/g2.py >/dev/null && ursus fmt && ursus pin; ursus check --strict; ursus lint; ursus fmt --check; echo $?; for i in DEC-MPUNDO-RECORD API-MPUNDO; do echo "## $i"; ursus affected $i; done; ursus context MPUNDO-01 DEC-MPCOPY-MEALS | head -90
````
<details><summary>result, 9150 chars</summary>

````
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 24 node(s))
0
## DEC-MPUNDO-RECORD
constrained	MPCOPY	0	Copy a stretch of the meal plan
constrained	DOM-MEALPLAN	0	Existing meal plan entries: day lists, week lists, positions, ownership
constrained	POL-MPCOPY	0	Copy stays inside the existing meal plan conventions
constrained	API-MPCOPY	0	POST /api/households/mealplans/copy
constrained	DEC-MPCOPY-TX	0	One snapshot, one transaction, ORM inserts
constrained	DEC-MPCOPY-SLOTS	0	Which target entries each mode looks at
constrained	MPCOPY-01	0	Copy shifts every entry and keeps its content
constrained	MPCOPY-02	0	Copies keep day order and append after existing entries
constrained	MPCOPY-03	0	Mode replace removes the meals the copy brings
constrained	MPCOPY-04	0	Mode skip leaves occupied meals alone
constrained	MPCOPY-05	0	Week entries are copied as week entries
constrained	MPCOPY-06	0	Invalid copy ranges are rejected
constrained	MPCOPY-07	0	Overlapping ranges copy the plan as it was before
constrained	MPCOPY-08	0	A failed copy changes nothing
constrained	DEC-MPCOPY-EVENT	0	One bulk created event for a whole copy
constrained	MPCOPY-09	0	One notification for the whole copy
constrained	DEC-MPCOPY-MEALS	0	The meal type decides which target entries a mode looks at
constrained	API-MPUNDO	0	POST /api/households/mealplans/copy/{copyId}/undo
constrained	MPUNDO-01	0	Undo takes a copy back
constrained	MPUNDO-02	0	An entry changed since the copy stays
constrained	MPUNDO-03	0	Brought back entries return to their place in a changed list
constrained	MPUNDO-04	0	Only its maker undoes a copy, once, within 24 hours
constrained	MPUNDO-05	0	A failed undo changes nothing
## API-MPUNDO
implementers	MPUNDO-01	1	Undo takes a copy back
implementers	MPUNDO-02	1	An entry changed since the copy stays
implementers	MPUNDO-03	1	Brought back entries return to their place in a changed list
implementers	MPUNDO-04	1	Only its maker undoes a copy, once, within 24 hours
implementers	MPUNDO-05	1	A failed undo changes nothing
# MPUNDO-01 [behavior]: Undo takes a copy back

{
  "expectation": "Undo removes the entries the copy created and brings back the entries replace had removed, with all their stored values (content, owner, created and updated time, id) and in their old place in their day or week list. If nothing else changed since the copy, the plan is exactly as before it. It publishes no notification.",
  "verification": [
    {
      "command": "uv run
... [6650 more characters]
````
</details>

The graph passes `check --strict`. Now I'm running every verification command it lists, then the lint and type checks again.


**38. Bash** 
````
cat > /tmp/v.py <<'EOF'
import json,glob,subprocess
cmds=set()
for f in glob.glob("specgraph/nodes/*/*.json"):
    for v in json.load(open(f)).get("verification",[]):
        c=v["command"] if isinstance(v,dict) else v
        if c.startswith("uv run") : cmds.add(c.split(" passes.")[0])
bad=0
for c in sorted(cmds):
    r=subprocess.run(c,shell=True,capture_output=True,text=True)
    if r.returncode: bad+=1; print("FAIL",r.returncode,c)
print(len(cmds),"commands,",bad,"failed")
EOF
uv run --frozen python /tmp/v.py; uv run --frozen ruff format --check .; uv run --frozen ruff check .; uv run --frozen mypy mealie; which semgrep; ls .semgrep; git diff --stat
````
<details><summary>result, 2296 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
22 commands, 0 failed
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
781 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 491 source files
authz.py
authz.yml
xss.py
xss.yml
 mealie/core/exceptions.py                          |  16 +
 mealie/db/models/household/__init__.py             |   3 +-
 mealie/db/models/household/mealplan.py             |  22 +-
 mealie/db/models/users/users.py                    |   3 +-
 mealie/lang/messages/en-US.json                    |   2 +
 mealie/repos/repository_meals.py                   | 292 +++++++++++--
 mealie/routes/households/controller_mealplan.py    |  36 +-
 mealie/schema/meal_plan/__init__.py                |   4 +
 mealie/schema/meal_plan/new_meal.py                |  18 +-
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 specgraph/graph.json                               |  40 ++
 specgraph/nodes/api_contracts/API-MPCOPY.json      |  15 +-
 specgraph/nodes/behaviors/MPCOPY-02.json           |  10 +-
 specgraph/nodes/behaviors/MPCOPY-03.json           |   9 +-
 specgraph/nodes/behaviors/MPCOPY-04.json           |  12 +-
 specgraph/nodes/behaviors/MPCOPY-05.json           |   8 +-
 specgraph/nodes/behaviors/MPCOPY-07.json           |   9 +-
 specgraph/nodes/behaviors/MPCOPY-09.json           |   4 +-
 specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json    |   2 +-
 specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json    |   9 +-
 specgraph/nodes/decisions/DEC-MPCOPY-TX.json       |   2 +-
 specgraph/nodes/features/MPCOPY.json               |  12 +-
 specgraph/nodes/policies/POL-MPCOPY.json           |   6 +-
 .../test_group_mealplan_copy.py                    | 451 +++++++++++++++++++--
 tests/utils/api_routes/__init__.py                 |   5 +
 25 files changed, 873 insertions(+), 118 deletions(-)
````
</details>

**39. Bash** 
````
sed -n "/Writing Style/,/^## [^W]/p" CONTRIBUTING.md | head -40
````
<details><summary>result, 2618 chars</summary>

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
... [118 more characters]
````
</details>

**40. Bash** 
````
cat > /work/handoff/worklog.md <<'EOF'
# Work log

I wrote these entries at the end of the task, not at the moment each thing happened.

- **ursus new, decision category** (minor). I passed `--category data`. The CLI refused it and listed `"architecture", "stack" or 2 other candidates`, so two valid values were hidden. My batch script stopped halfway. I wanted the full list (or the values in `ursus new --help` next to the flag). I used `architecture` and ran the rest.
- **Graph contradicted the request** (minor). POL-MPCOPY said "No database migration ... is necessary". Undo needs stored state. I changed the policy and added DEC-MPUNDO-RECORD.
- **Request silent, guessed** (minor each). See "Open decisions" in the commit body. The least obvious ones: whether `skipped` includes week meals, what counts as "changed", and what undo does with entries whose recipe or owner is gone.
- **Schema generator** (minor). It reorders unrelated `mealie/schema/*/__init__.py` files. POL-MPCOPY warns about this; I reverted them.
- **Baseline test failures** (minor). 20 tests in `test_nlp_parser.py` fail with and without this change. I did not investigate the cause.
- **Missing tools** (minor). semgrep is not installed, so I did not run the authz/XSS rules. Frontend dependencies are not installed, so TypeScript types are not regenerated. No PostgreSQL, so the migration and undo ran on SQLite only.
EOF
git add -A && cat > /tmp/msg <<'EOF'
feat: copy the meal plan meal by meal and undo a copy

The meal type now decides what `skip` and `replace` do on a target day.
The response of a copy has `copyId` and `skipped`. `skipped` replaces `skippedDays`.
`POST /api/households/mealplans/copy/{copyId}/undo` takes a copy back for 24 hours.
A new table, `group_meal_plan_copies`, keeps the data for the undo.

Release note: meal plan copy works per meal type and you can undo it.
This change breaks API clients that read `skippedDays`.

The TypeScript types are not new, because the frontend dependencies are not installed.

Open decisions:
- `skipped` includes week meals and lists each date and type once; alternative: day meals only. MPCOPY-04
- `replace` puts copies after the entries that stay; alternative: in the place of the removed entries. MPCOPY-02
- A new position alone is not a change; alternative: a manual reorder keeps the copy. MPUNDO-02
- Undo compares content, not `updated_at`. MPUNDO-02
- Undo does not restore an entry if its recipe or household member is gone; alternative: refuse the undo. MPUNDO-01
- A restored entry keeps its id if the id is free. MPUNDO-01
- In a changed list, neighbors decide the place of a restored entry. MPUNDO-03
- Undo sends no notification; alternative: one event. MPUNDO-01
- Undo returns `removedIds` and `restored`; alternative: an empty body. API-MPUNDO
- The server checks 404, 403, 409, then 410. Admins cannot undo for others. MPUNDO-04
- A `copyId` that is not a UUID gets 422. API-MPUNDO
- The server does not purge old copy records. DEC-MP
... [184 more characters]
````
<details><summary>result, 130 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
6f2d80d feat: copy the meal plan meal by meal and undo a copy
20da844 Initial commit
````
</details>

I built both features: copying now decides meal by meal, and a copy can be undone for 24 hours. Code, tests and spec graph are in one commit (`6f2d80d`).

**What changed**
- **Meal by meal:** `skip` and `replace` now work per meal type, with whole-week entries compared only with week entries starting the same day. The copy response has `copyId` and `skipped`.
- **Undo:** `POST /api/households/mealplans/copy/{copyId}/undo` works with the permissions and error codes you listed. It returns `removedIds` and `restored`.
- **Database:** undo needs a new table, `group_meal_plan_copies`, with a migration. The graph had said no migration was needed, so I updated that rule.
- **Breaking change:** API clients that read `skippedDays` need to switch to `skipped`.

**Decisions for you to overrule** (also listed in the commit message)
- **Week meals in `skipped`:** they are included. Because an item only has a date and meal type, a day dinner and a week dinner on the same date appear once.
- **Order after `replace`:** copies go after the entries that stay, not into the removed entries' slots.
- **"Changed" entry:** a change to date, week or day, meal type, title, text, recipe or scale counts. Reordering within the day doesn't.
- **Things that no longer exist:** undo leaves out a removed entry if its recipe was deleted or its owner left the household. It still restores the rest.
- **Notifications:** undo sends none.
- **Old records:** copy records are never purged, so an old `copyId` keeps answering 410 or 409. The table will grow over time.

**Checks**

| Check | Result |
|---|---|
| Copy and undo tests | All passed |
| Household integration tests, unit tests, route permissions | 1856 passed, 7 skipped, 20 failed (run before my last small cleanup) |
| Verification commands in the graph | 22 of 22 passed |
| `ruff format`, `ruff check`, `mypy` | Clean |
| `ursus check --strict`, `ursus sync` | Clean |
| Migration downgrade and upgrade, then undo after a backup and restore | Worked |

The 20 failures are all in the NLP ingredient parser tests, which fail the same way without my changes. I also broke the key rules in the code on purpose to confirm the tests catch it, and added or adjusted code and tests where they didn't.

**Not checked**
- PostgreSQL: the migration and undo ran on SQLite only.
- The semgrep security rules, because semgrep isn't installed.
- The frontend: its TypeScript types are not regenerated because its dependencies aren't installed.

The work log is at `/work/handoff/worklog.md`. I wrote its entries at the end rather than as things happened.
