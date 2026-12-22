# 1 / author


**1. Bash** 
````
cd /work/mealie; cat .claude/skills/ursus-author/SKILL.md .claude/skills/ursus-review/SKILL.md; ls /opt/ursus/docs specgraph specgraph/*; git log --oneline | head -5; git status --short; mkdir -p /work/handoff
````
<details><summary>result, 7821 chars</summary>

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
... [5321 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/specgraph; cat graph.json; for f in nodes/*/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 24042 chars</summary>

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
=== nodes/api_contracts/API-MPCOPY.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-MPCOPY",
  "type": "api_contract",
  "title": "POST /api/households/mealplans/copy",
  "statement": "Route on the existing meal plan router (GroupMealplanController). Request body PlanEntryCopyCreate (MealieModel): startDate (date, required), endDate (date, required; both days included), targetStartDate (date, required), mode (PlanEntryCopyMode: append | replace | skip; default append)
... [21542 more characters]
````
</details>

**3. Bash** 
````
cd /opt/ursus/docs; cat concepts.md node-types.md edge-types.md
````
<details><summary>result, 16540 chars</summary>

````
# Concepts

## The pieces

| Term | Meaning |
|---|---|
| **Spec graph** | A directory with a `graph.json` index and one JSON file per node. |
| **Node** | One atomic specification unit with an `id`, a `type` and a `title`. |
| **Edge** | A typed, directed link from one node to another, stored in the source node under `links`. |
| **Grouping node** | A `feature` or `layer`. Carries a `description`, no normative content. |
| **Contract-shaped node** | A node with a `statement` and a list of `verification` checks (decision, domain, policy, foundation and the extension types). |
| **Behavior** | A node with an `expectation` (one trigger, one behavior, one outcome) and a list of `verification` checks: what to run and what it must prove. |
| **Constraint** | A requirement that applies to a node: either an own `constraints[]` string, or the content of a node that `constrains` it, possibly through ancestors or layers. |
| **Pin** | A `{id, sha256}` record in a node's `pins`, fixing the version of a source it was `derived_from`. |

## File layout

```text
specgraph/
  graph.json              # index, required
  graph.index.json        # optional, derived flat edge list
  manifest.lock.json      # optional lockfile of one manifestation
  nodes/
    features/AUTH.json
    behaviors/AUTH-01.json
    decisions/DEC-AUTH-01.json
    ...
```

- `graph.json` is canonical for where each node lives. Each entry is `{id, path}` with optional `sha256` and `expectedType`. Paths are relative POSIX paths ending in `.json` with no leading slash and no `..`.
- The directory names under `nodes/` are convention. The checker follows the paths in `graph.json`, so subdirectories (for example one per feature) are fine.
- One file per node; the node's own `id` must equal the id in `graph.json` (`id_mismatch` otherwise).
- Optional top-level `graph.json` fields: `root` (must name an existing node, else `root_missing`), `nodeSearchPaths`, `defaults`. The checker does not otherwise use them.

## Identifiers

An id matches `^[A-Z][A-Z0-9-]{0,79}$`: upper case, digits and hyphens, starting with a letter, at most 80 characters. `feature` and `layer` ids are limited to 20 characters (`^[A-Z][A-Z0-9-]{0,19}$`).

Common conventions (not enforced): `AUTH` for a feature, `AUTH-01` for a behavior in it, `DEC-AUTH-01` decision, `DOM-USER-01` domain, `POL-PERF-01` policy, `FND-...` foundation.

## Structure: three relations

- **Containment** (`contains`) builds the hierarchy: features contain behavior
... [14040 more characters]
````
</details>

**4. Bash** 
````
cd /opt/ursus/docs; cat minimalism.md workflow.md cli.md validation.md; ursus new --help
````
<details><summary>result, 1997 chars</summary>

````
<persisted-output>
Output too large (33.7KB). Full output saved to: /root/.claude/projects/-work-mealie/f706ed8c-a345-47d8-980b-3a297717fcea/tool-results/b3661i73j.txt

Preview (start and end):
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
[… 32KB omitted …]
## The other documents

- `graph.index.json`: `{specgraphVersion, generatedFrom: {graphPath, graphSha256?}, edges: [{from, type, to}]}`. Derived and optional; the node files stay the truth.
- `manifest.lock.json`: requires `specgraphVersion`, `graph: {path, sha256}` and `manifestedAt` (UTC timestamp `YYYY-MM-DDThh:mm:ss[.fff]Z`, checked by pattern only); optional `equivalenceContractId`, `toolchain`, `artifacts[]`, `checks[]` (`status` is `pass`, `fail` or `skipped`).
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>                Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>                
      --description <DESCRIPTION>    
      --expectation <EXPECTATION>    
      --statement <STATEMENT>        
      --category <CATEGORY>          
      --severity <SEVERITY>          
      --verification <VERIFICATION>  What to run to verify the node (repeatable)
      --assert <PROPERTY>            A property the verification must prove (repeatable; needs exactly one --verification)
      --rationale <RATIONALE>        
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
</persisted-output>
Shell cwd was reset to /work/mealie
````
</details>

**5. Bash** 
````
cd /work/mealie; grep -rniE "meal.?plan.*copy|copy.*meal.?plan|skippedDays|skipped_days|MealPlanCopy|PlanEntryCopy" mealie tests frontend/app docs --include=*.py --include=*.ts --include=*.vue --include=*.json --include=*.md -l | head -40
````
<details><summary>result, 349 chars</summary>

````
mealie/routes/households/controller_mealplan.py
mealie/schema/meal_plan/new_meal.py
mealie/schema/meal_plan/__init__.py
mealie/repos/repository_meals.py
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
tests/utils/api_routes/__init__.py
frontend/app/composables/use-mealplan-scale.ts
docs/docs/news/surveys/2024-october/q9.md
````
</details>

**6. Bash** 
````
cd /opt/ursus/docs; sed -n 1,140p minimalism.md; cat workflow.md
````
<details><summary>result, 14511 chars</summary>

````
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance; [`ursus lint`](cli.md#lint) reports some of them (redundant edges, near-duplicates, stale pins, components).

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects, with whatever the project's test runner offers (for example `pytest --collect-only`, `vitest list -t T`, `cargo test -- --list FILTER`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it has `asserts` that no test it runs covers;
- it exercises something nearby (a build, a different case) instead of the stated outcome;
- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail), then restore the code. If it fails only because the code did not exist yet (an import or compile error), this says nothing, and only the next check does;
- it does not pin a property the node states (whole words, an ordering, a bound, c
... [12011 more characters]
````
</details>

**7. Bash** 
````
cd /opt/ursus/docs; cat cli.md constraints.md
````
<details><summary>result, 17335 chars</summary>

````
# CLI reference

`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.

```text
ursus [-g PATH] <command> [args]
```

- `-g`, `--graph PATH` (global): A directory holding `graph.json`, or a repo root holding `specgraph/`. Without it, `ursus` looks in the current directory and its parents, up to the root of the git repository.

## Install and run

```bash
cargo install --path crates/ursus-cli     # installs the `ursus` binary
cargo run -q -p ursus-cli -- check --strict -g specgraph
just ursus show NAV-03 -g specgraph         # the same, through the justfile
```

## Exit codes

| code | meaning |
|---|---|
| `0` | ok |
| `1` | findings (`check`, `lint --strict`, `fmt --check`) |
| `2` | unreadable graph, bad usage, unknown id, or a refused write |

Errors are printed on stderr as `error: ...`. When the reader of the output goes away (`ursus ... | head`), the exit code is `141`, as for any program ended by a closed pipe.

!!! tip "Use `check` in scripts"
    `ursus check --strict` is the gate: it exits `1` on any error and `2` when the graph cannot be read at all, so `&&` chains and CI steps can branch on the code.

## Commands

### `init`

```text
ursus init ID --title T --description D [-g DIR]
```

Starts a graph in `DIR/specgraph` (default: the current directory) with `ID` as its first feature, since a graph needs at least one node. Refuses when there is a graph already.

### `check`

```text
ursus check [--strict] [-g PATH]
```

Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.

- `--strict`: Turns `pin_missing` (a `derived_from` link without a pin) from a warning into an error.

Error codes: `duplicate_id`, `invalid_ref`, `missing_path`, `root_missing`, `missing_file`, `parse_error`, `not_object`, `id_mismatch`, `expected_type_mismatch`, `sha256_mismatch`, `links_not_object`, `links_not_array`, `invalid_target`, `self_link`, `missing_target`, `layer_depends_feature`, `foundation_depends_invalid`, `depends_on_cycle`, `contains_cycle`, `implements_invalid`, `verified_by_invalid`, `orphan`, `pin_missing`, `pin_mismatch`, `schema`. See [Validation and error codes](validation.md) for what each one means.

!!! example
    ```text
    $ ursus check --strict -g sp
... [14835 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py mealie/routes/households/controller_mealplan.py mealie/db/models/household/mealplan.py
````
<details><summary>result, 2223 chars</summary>

````
<persisted-output>
Output too large (32.5KB). Full output saved to: /root/.claude/projects/-work-mealie/f706ed8c-a345-47d8-980b-3a297717fcea/tool-results/b6zqn78d8.txt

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


[… 30.6KB omitted …]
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

**9. Bash** 
````
cd /work/mealie; cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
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

**10. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_meals.py
````
<details><summary>result, 11414 chars</summary>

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
... [8914 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; cat mealie/schema/meal_plan/new_meal.py mealie/routes/households/controller_mealplan.py mealie/core/exceptions.py; cat mealie/db/models/_model_base.py
````
<details><summary>result, 22281 chars</summary>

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
... [19781 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_generic.py; cat mealie/db/models/household/mealplan.py | head -20; ls mealie/alembic/versions | tail -4; cat mealie/db/models/_model_utils/guid.py | head -60; ls mealie/db/models/_model_utils/; cat mealie/db/models/household/__init__.py
````
<details><summary>result, 25587 chars</summary>

````
from __future__ import annotations

import random
from collections.abc import Iterable
from datetime import UTC, datetime
from math import ceil
from typing import Any

from fastapi import HTTPException
from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, Select, case, delete, func, inspect, nulls_first, nulls_last, select
from sqlalchemy.orm.session import Session

from mealie.core.root_logger import get_logger
from mealie.db.models._model_base import SqlAlchemyBase
from mealie.schema._mealie import MealieModel
from mealie.schema.response.pagination import (
    OrderByNullPosition,
    OrderDirection,
    PaginationBase,
    PaginationQuery,
    RequestQuery,
)
from mealie.schema.response.query_search import SearchFilter
from mealie.services.query_filter.builder import NonFilterableValueError, QueryFilterBuilder

from ._utils import NotSet


class RepositoryGeneric[Schema: MealieModel, Model: SqlAlchemyBase]:
    """A Generic BaseAccess Model method to perform common operations on the database

    Args:
        Schema: Represents the Pydantic Model
        Model: Represents the SqlAlchemyModel Model

    Subclasses that coerce their own input (to set slugs, owners and so on) narrow the
    accepted input of create, update and patch to their own schema. Those overrides
    carry `# type: ignore[override]` on purpose.
    """

    session: Session

    _group_id: UUID4 | None = None
    _household_id: UUID4 | None = None

    def __init__(
        self,
        session: Session,
        primary_key: str,
        sql_model: type[Model],
        schema: type[Schema],
    ) -> None:
        self.session = session
        self.primary_key = primary_key
        self.model = sql_model
        self.schema = schema

        self.logger = get_logger()

    @property
    def group_id(self) -> UUID4 | None:
        return self._group_id

    @property
    def household_id(self) -> UUID4 | None:
        return self._household_id

    @property
    def column_aliases(self) -> dict[str, ColumnElement]:
        return {}

    def _random_seed(self) -> str:
        return str(datetime.now(tz=UTC))

    def _log_exception(self, e: Exception) -> None:
        self.logger.error(f"Error processing query for Repo model={self.model.__name__} schema={self.schema.__name__}")
        self.logger.error(e)

    def _query(self, override_schema: type[MealieModel] | None = None, with_options=True):
        q = select(self.model)
        if with_options:
        
... [23087 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie; cat mealie/services/backups_v2/alchemy_exporter.py; cat mealie/db/fixes/fix_migration_data.py | head -40; ls mealie/db/models mealie/db/models/household; cat mealie/db/models/household/__init__.py mealie/db/models/__init__.py | grep -n import
````
<details><summary>result, 14961 chars</summary>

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
... [12461 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; grep -rn "meal_entries\|mealplans.*relationship\|GroupMealPlan\b" mealie --include=*.py | grep -v "repository_meals\|schema/meal_plan" ; grep -rn "ical\|UID\|uid" mealie/routes/households/*.py | head; grep -rn "DateTime\|NaiveDateTime" mealie/db/models/_model_utils/datetime.py; grep -rln "alembic" tests | head; grep -rn "foreign\|alembic" tests/unit_tests/*.py tests/unit_tests/*/test_*db* 2>/dev/null | head; grep -n "def handle_exception" -A30 mealie/routes/_base/mixins.py; cat mealie/routes/_base/permissions.py
````
<details><summary>result, 8192 chars</summary>

````
mealie/db/models/recipe/recipe.py:35:    from ..group import Group, GroupMealPlan
mealie/db/models/recipe/recipe.py:78:    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
mealie/db/models/recipe/recipe.py:79:        "GroupMealPlan", back_populates="recipe", cascade="all, delete-orphan"
mealie/db/models/group/group.py:14:from ..household.mealplan import GroupMealPlan
mealie/db/models/group/group.py:77:    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship(
mealie/db/models/group/group.py:78:        GroupMealPlan, order_by="GroupMealPlan.date", **common_args
mealie/db/models/household/mealplan.py:55:class GroupMealPlan(SqlAlchemyBase, BaseMixins):
mealie/db/models/household/mealplan.py:74:    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", back_populates="meal_entries", uselist=False)
mealie/db/models/household/__init__.py:6:from .mealplan import GroupMealPlan, GroupMealPlanRules
mealie/db/models/household/__init__.py:24:    "GroupMealPlan",
mealie/db/models/users/users.py:21:    from ..household.mealplan import GroupMealPlan
mealie/db/models/users/users.py:105:    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship("GroupMealPlan", order_by="GroupMealPlan.date", **sp_args)
mealie/repos/repository_factory.py:18:from mealie.db.models.household.mealplan import GroupMealPlan, GroupMealPlanRules
mealie/repos/repository_factory.py:460:            self.session, PK_ID, GroupMealPlan, PlanEntryOut, group_id=self.group_id, household_id=self.household_id
mealie/routes/households/__init__.py:10:    controller_mealplan_ical,
mealie/routes/households/__init__.py:27:# mealplan_rules and mealplan_ical must be added before mealplan due to the way the routes are defined
mealie/routes/households/__init__.py:29:router.include_router(controller_mealplan_ical.router)
mealie/routes/households/__init__.py:30:router.include_router(controller_mealplan_ical.public_router)
mealie/routes/households/controller_cookbooks.py:3:from uuid import UUID
mealie/routes/households/controller_cookbooks.py:6:from pydantic import UUID4
mealie/routes/households/controller_cookbooks.py:63:        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
mealie/routes/households/controller_cookbooks.py:84:        updated_by_group_and_household: defaultdict[UUID4, defaultdict[UUID4, list[CookBookOut]]] = defaultdict(
mealie/routes/households/controller_cookbooks.py:109:    def get_one(self, item_id: UUID4 | str):
mealie/routes/househol
... [5692 more characters]
````
</details>

I'm reading the meal plan code and its backup and deletion behaviour, so I can settle the undo edge cases before editing the graph.


**15. Bash** 
````
cd /work/mealie; grep -n "def test_every_datetime" -B5 -A40 tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py; cat tests/unit_tests/test_alembic.py; cat mealie/routes/households/controller_mealplan_ical.py | head -5; grep -rn "uid\|UID" mealie/services/*ical* mealie/services/scheduler/tasks/post_webhooks.py mealie/routes/households/controller_mealplan_ical.py | head; grep -rn "group_meal_plans\|meal_entries\|mealplans" mealie/repos mealie/services --include=*.py | grep -iv "repository_meals" | head -20; grep -n "sp_args\|common_args" -A6 mealie/db/models/users/users.py | head -30
````
<details><summary>result, 4309 chars</summary>

````
16-    assert json.dumps(data, indent=4)  # Make sure data is json-serializable
17-
18-    exporter.engine.dispose()
19-
20-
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
34-    unregistered = datetime_columns - AlchemyExporter.look_for_datetime
35-    assert not unregistered, (
36-        f"datetime columns missing from AlchemyExporter.look_for_datetime: {sorted(unregistered)}. "
37-        "Add them, or they will restore as strings."
38-    )
import pathlib

from pydantic import BaseModel

from tests.utils.alembic_reader import ALEMBIC_MIGRATIONS, import_file


class AlembicMigration(BaseModel):
    path: pathlib.Path
    revision: str | None = None
    down_revision: str | None = None


def test_alembic_revisions_are_in_order() -> None:
    # read all files
    paths = sorted(ALEMBIC_MIGRATIONS.glob("*.py"))

    # convert to sorted list of AlembicMigration
    migrations: list[AlembicMigration] = []

    for path in paths:
        mod = import_file("alembic_version", path)

        revision = getattr(mod, "revision", None)
        down_revision = getattr(mod, "down_revision", None)

        migrations.append(
            AlembicMigration(
                path=path,
                revision=revision,
                down_revision=down_revision,
            )
        )

    # step through each migration and check
    #   - revision is in order
    #   - down_revision is in order
    #   - down_revision is the previous revision
    last = None
    for migration in migrations:
        if last is not None:
            assert last.revision == migration.down_revision, (
                f"{last.revision} != {migration.down_revision} for {migration.path}"
            )

        last = migration
        last = migration
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response
from sqlalchemy.orm import Session

grep: mealie/services/*ical*: No such file or directory
mealie/services/scheduler/tasks/post_webhooks.py:3:from 
... [1809 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; cat mealie/db/models/_model_utils/datetime.py mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py; cat mealie/db/models/_model_utils/auto_init.py | sed -n 90,230p; grep -n "class EventMealplanBulkData" -B3 -A12 mealie/services/event_bus_service/event_types.py; grep -n "mealplan" mealie/lang/messages/en-US.json
````
<details><summary>result, 10856 chars</summary>

````
from datetime import UTC, datetime

from sqlalchemy.types import DateTime, TypeDecorator


def get_utc_now():
    """
    Returns the current time in UTC.
    """
    return datetime.now(UTC)


def get_utc_today():
    """
    Returns the current date in UTC.
    """
    return datetime.now(UTC).date()


class NaiveDateTime(TypeDecorator):
    """
    Mealie uses naive date times since the app handles timezones explicitly.
    All timezones are generated, stored, and retrieved as UTC.

    This class strips the timezone from a datetime object when storing it so the database (i.e. postgres)
    doesn't do any timezone conversion when storing the datetime, then re-inserts UTC when retrieving it.
    """

    impl = DateTime
    cache_ok = True

    def process_bind_param(self, value: datetime | None, dialect):
        if value is None:
            return value

        try:
            if value.tzinfo is not None:
                value = value.astimezone(UTC)
            return value.replace(tzinfo=None)
        except Exception:
            return value

    def process_result_value(self, value: datetime | None, dialect):
        try:
            if value is not None:
                value = value.replace(tzinfo=UTC)
        except Exception:
            pass

        return value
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
                         WHEN 'side' THEN 3 WHEN 'snack' THEN 4 WH
... [8356 more characters]
````
</details>

The design is settled. One finding shapes it: the backup restore mangles JSON columns (`convert_types`), so the undo record has to be stored as text. Writing the graph now.


**17. Bash** 
````
mkdir -p /tmp/spec && cat > /tmp/spec/write.py <<'EOF'
import json, subprocess
G="/work/mealie/specgraph"
T="tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
def py(name): return f"uv run --frozen pytest '{T}::{name}'"
def check(name, *a): return [{"command": py(name), "asserts": list(a)}]
DIRS={"behavior":"behaviors","decision":"decisions","data_model":"data_models","api_contract":"api_contracts","policy":"policies","domain":"domains","feature":"features"}
def path(t,i): return f"{G}/nodes/{DIRS[t]}/{i}.json"
def load(t,i): return json.load(open(path(t,i)))
def save(n):
    json.dump(n, open(path(n["type"],n["id"]),"w"), indent=2, ensure_ascii=False); open(path(n["type"],n["id"]),"a").write("\n")
def new(type, id, title, **f):
    args=["ursus","new",type,id,"--title",title,"--parent","MPCOPY"]
    if type=="behavior": args+=["--expectation",f["expectation"],"--verification","x"]
    else: args+=["--statement",f["statement"],"--verification","x"]
    if type=="decision": args+=["--category",f["category"],"--rationale",f["metadata"]["rationale"]]
    subprocess.run(args,check=True,cwd="/work/mealie")
    n=load(type,id); n.update(f); save(n)
def edit(t,i,**f):
    n=load(t,i); n.update(f); save(n)
def dec(id,title,cat,statement,rationale,rejected,constrains,verification,constraints=None):
    f=dict(statement=statement,category=cat,verification=[verification],
      metadata={"rationale":rationale,"rejected_alternatives":[{"title":a,"reason":b} for a,b in rejected]},
      links={"constrains":constrains})
    if constraints: f["constraints"]=constraints
    new("decision",id,title,**f)
BY="Not settled by the request; decided by the spec author. "

# ---------- existing nodes: meal by meal ----------
edit("feature","MPCOPY", description="A household copies the days startDate..endDate of its own meal plan so that the first day lands on targetStartDate, deciding meal by meal what happens to entries already there, and the person who made a copy can take it back for 24 hours. Backend only: POST /api/households/mealplans/copy and POST /api/households/mealplans/copy/{copyId}/undo. No frontend UI.")

n=load("api_contract","API-MPCOPY")
n["statement"]="Route on the existing meal plan router (GroupMealplanController). Request body PlanEntryCopyCreate (MealieModel): startDate (date, required), endDate (date, required; both days included), targetStartDate (date, required), mode (PlanEntryCopyMode: append | replace | skip; default append). Response 201, PlanEntryCopyOut (MealieOutModel): copyId (UUID, names this copy for undo; present on every successful copy, also one that creates nothing), created (list[PlanEntryOut], the new entries, the same shape as GET returns, including recipe) and skipped (list[PlanEntrySkipped], a new MealieOutModel with date (date) and entryType (PlanEntryType): the meals that mode skip left out). The old field skippedDays is removed, not kept alongside."
n["verification"]=[{"command":py("test_copy_mealplan_
... [25287 more characters]
````
<details><summary>result, 334 chars</summary>

````
linked
linked
linked
linked
linked
0 file(s) changed
0 pin(s) set
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 29 node(s))
constrained	MPCOPY	0	Copy a stretch of the meal plan
constrained	POL-MPCOPY	0	Copy stays inside the existing meal plan conventions
constrained	API-MPCOPY	0	POST /api/households/mealplans/copy
````
</details>

**18. Bash** 
````
cd /work/mealie; mkdir -p /work/handoff; python3 -I - <<'EOF'
import json
nodes=["MPCOPY"]+[f"MPCOPY-{i:02d}" for i in range(1,17)]
json.dump({"units":[{"id":"U1","title":"Meal plan copy: meal by meal, and undo","nodes":nodes}]},open("/work/handoff/units.json","w"),indent=2)
EOF
ursus context $(python3 -I -c "import json;print(' '.join(json.load(open('/work/handoff/units.json'))['units'][0]['nodes']))") > /tmp/spec/ctx.md; wc -c /tmp/spec/ctx.md; grep -n "SLOTS\|skippedDays\|not included\|Named\|Members\|not part" -A3 /tmp/spec/ctx.md | head -50; grep -n "^#" /tmp/spec/ctx.md; git status --short
````
<details><summary>result, 4891 chars</summary>

````
42033 /tmp/spec/ctx.md
423:  "statement": "Route on the existing meal plan router (GroupMealplanController). Request body PlanEntryCopyCreate (MealieModel): startDate (date, required), endDate (date, required; both days included), targetStartDate (date, required), mode (PlanEntryCopyMode: append | replace | skip; default append). Response 201, PlanEntryCopyOut (MealieOutModel): copyId (UUID, names this copy for undo; present on every successful copy, also one that creates nothing), created (list[PlanEntryOut], the new entries, the same shape as GET returns, including recipe) and skipped (list[PlanEntrySkipped], a new MealieOutModel with date (date) and entryType (PlanEntryType): the meals that mode skip left out). The old field skippedDays is removed, not kept alongside.",
424-  "verification": [
425-    {
426-      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_contract'",
--
428:        "omitting `mode` gives status 201 and exactly the response keys `copyId` (a UUID), `created` and `skipped` (empty list); there is no `skippedDays`",
429-        "each created item equals the item GET /households/mealplans/{id} returns",
430-        "`created` is in the documented order for a day with two entries, the next day and a week entry starting on the first day",
431-        "a copy of an empty range returns 201 with `created` and `skipped` empty and a `copyId` different from the earlier one",
1:# MPCOPY [feature]: Copy a stretch of the meal plan
10:# MPCOPY-01 [behavior]: Copy shifts every entry and keeps its content
33:# MPCOPY-02 [behavior]: Copies keep their source order and go after the entries that stay
55:# MPCOPY-03 [behavior]: Mode replace removes only the meals the copy brings
77:# MPCOPY-04 [behavior]: Mode skip leaves out the meals the target already has
103:# MPCOPY-05 [behavior]: Week entries are copied as week entries
124:# MPCOPY-06 [behavior]: Invalid copy ranges are rejected
145:# MPCOPY-07 [behavior]: Overlapping ranges copy the plan as it was before
168:# MPCOPY-08 [behavior]: A failed copy changes nothing
187:# MPCOPY-09 [behavior]: One notification for the whole copy
206:# MPCOPY-10 [behavior]: Undo removes the entries the copy created
227:# MPCOPY-11 [behavior]: Undo keeps copied entries that someone changed
249:# MPCOPY-12 [behavior]: Undo brings back what replace removed
277:# MPCOPY-13 [behavior]: Only the maker can undo a copy
299:# MPCOPY-14 [behavior]: A c
... [2391 more characters]
````
</details>

Reading the generated brief once the way the developer will see it.


**19. Read** 
````
{
 "file_path": "/tmp/spec/ctx.md",
 "limit": 130
}
````
<details><summary>result, 10253 chars</summary>

````
1	# MPCOPY [feature]: Copy a stretch of the meal plan
2	
3	{
4	  "description": "A household copies the days startDate..endDate of its own meal plan so that the first day lands on targetStartDate, deciding meal by meal what happens to entries already there, and the person who made a copy can take it back for 24 hours. Backend only: POST /api/households/mealplans/copy and POST /api/households/mealplans/copy/{copyId}/undo. No frontend UI."
5	}
6	
7	Rules: DOM-MEALPLAN [direct], POL-MPCOPY [direct], DEC-MPCOPY-TX [direct]
8	Contains: API-MPCOPY (POST /api/households/mealplans/copy), API-MPCOPY-UNDO (POST /api/households/mealplans/copy/{copyId}/undo), DEC-MPCOPY-EVENT (One bulk created event for a whole copy, none for an undo), DEC-MPCOPY-MEALS (Meals are compared by date, list and type), DEC-MPCOPY-TX (Copy and undo: one snapshot, one transaction, ORM writes), DEC-MPCOPY-UNDO-MATCH (What counts as a copied entry that someone changed), DEC-MPCOPY-UNDO-RESTORE (How replaced entries come back), DEC-MPCOPY-UNDO-STATUS (Who gets which status from undo), DM-MPCOPY (Copy record: table group_meal_plan_copies), DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership), MPCOPY-01 (Copy shifts every entry and keeps its content), MPCOPY-02 (Copies keep their source order and go after the entries that stay), MPCOPY-03 (Mode replace removes only the meals the copy brings), MPCOPY-04 (Mode skip leaves out the meals the target already has), MPCOPY-05 (Week entries are copied as week entries), MPCOPY-06 (Invalid copy ranges are rejected), MPCOPY-07 (Overlapping ranges copy the plan as it was before), MPCOPY-08 (A failed copy changes nothing), MPCOPY-09 (One notification for the whole copy), MPCOPY-10 (Undo removes the entries the copy created), MPCOPY-11 (Undo keeps copied entries that someone changed), MPCOPY-12 (Undo brings back what replace removed), MPCOPY-13 (Only the maker can undo a copy), MPCOPY-14 (A copy can be undone only once), MPCOPY-15 (A copy can be undone for 24 hours), MPCOPY-16 (A failed undo changes nothing), POL-MPCOPY (Copy stays inside the existing meal plan conventions)
9	
10	# MPCOPY-01 [behavior]: Copy shifts every entry and keeps its content
11	
12	{
13	  "expectation": "A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale
... [7753 more characters]
````
</details>

**20. Read** 
````
{
 "file_path": "/tmp/spec/ctx.md",
 "offset": 168,
 "limit": 40
}
````
<details><summary>result, 2380 chars</summary>

````
168	# MPCOPY-08 [behavior]: A failed copy changes nothing
169	
170	{
171	  "expectation": "If any write fails during a copy, the request answers with an error status and the household's plan is exactly as before: no copy exists, no entry that replace removes is gone, and no copy record was stored.",
172	  "verification": [
173	    {
174	      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_atomic'",
175	      "asserts": [
176	        "with a SQLAlchemy `before_insert` listener on GroupMealPlan raising on the second insert, a replace of two entries onto target meals of the same type answers >= 400 and GET (include_week_entries=true) returns the same entries with the same ids and positions; the number of GroupMealPlanCopy rows is unchanged",
177	        "the same holds when the listener is on GroupMealPlanCopy and raises on the record insert"
178	      ]
179	    }
180	  ]
181	}
182	
183	Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DM-MPCOPY [direct]
184	Depends on: MPCOPY-01
185	Within: MPCOPY
186	
187	# MPCOPY-09 [behavior]: One notification for the whole copy
188	
189	{
190	  "expectation": "A successful copy that creates entries sends one new-meal-plan-entry notification for the whole copy. A copy that creates nothing, or that fails, sends none.",
191	  "verification": [
192	    {
193	      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_sends_one_notification'",
194	      "asserts": [
195	        "monkeypatches EventBusService.dispatch to record calls, copies three entries with mode replace onto occupied days and asserts exactly one call, with event_type mealplan_entry_created, mealplan_ids equal to the created ids, the household id of the caller and the plural English message",
196	        "then copies an empty range (mode replace onto occupied days) and repeats a fully skipped copy, and asserts no further calls. A single-entry copy gives the singular message."
197	      ]
198	    }
199	  ]
200	}
201	
202	Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DEC-MPCOPY-EVENT [direct]
203	Depends on: MPCOPY-01
204	Within: MPCOPY
205	
206	# MPCOPY-10 [behavior]: Undo removes the entries the copy created
207	
````
</details>

**21. Read** 
````
{
 "file_path": "/tmp/spec/ctx.md",
 "offset": 366
}
````
<details><summary>result, 21027 chars</summary>

````
366	# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on
367	
368	## DOM-MEALPLAN [domain]: Existing meal plan entries: day lists, week lists, positions, ownership
369	
370	{
371	  "statement": "A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).",
372	  "verification": [
373	    "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py"
374	  ],
375	  "constraints": [
376	    "position values in a list can have gaps (delete does not renumber). Do not assume 0..n-1.",
377	    "A user can set any order by hand (PUT /households/mealplans/reorder), for example dinner before breakfast. Only position carries that order.",
378	    "RepositoryMeals.create places an entry by entry_type and commits. RepositoryGeneric create, create_many and delete_many also commit, and create_many does not compute positions.",
379	    "The session uses autoflush=False: a query does not see objects that are added but not flushed.",
380	    "Code: mealie/db/models/household/mealplan.py, mealie/repos/repository_meals.py, mealie/schema/meal_plan/new_meal.py, mealie/routes/households/controller_mealplan.py.",
381	    "id is an integer that SQLite can hand out again after the newest row was deleted. id together with created_at identifies one entry over time.",
382	    "Deleting a recipe or a user deletes their meal plan entries (ORM cascade). A user who moves to another household takes their entries along."
383	  ]
384	}
385	
386	## POL-MPCOPY [policy]: Copy stays inside the existing meal plan conventions
387	
388	{
389	  "statement": "The copy and undo feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. Copy and undo read, add, change and remove entries of the caller's household only, including in a group with several households.",
390	  "severity": "hard",
391	  "verification": [
392	    "uv run --frozen pytest tests/integra
... [18527 more characters]
````
</details>

**22. Bash** 
````
cd /work/mealie; git add specgraph && git commit -q -F - <<'EOF'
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
EOF
git status --short; git show --stat HEAD | tail -3; ursus check --strict
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Superseding DEC-MPCOPY-SLOTS: `supersedes` prunes only layer-propagated rules, so the old decision would still have reached MPCOPY-03..05 through its direct `constrains` links and contradicted its successor in the brief. The author skill says only to add `supersedes`. Wanted: direct constraints pruned too, or a `check` warning. Did: unlinked its `constrains` and removed it from the feature's `contains`.
- (minor) `ursus new` takes one `--verification` and cannot set `constraints`, `rejected_alternatives` or links. Did: created each new node with a placeholder, then rewrote its JSON from a script.
EOF
cat /work/handoff/units.json
````
<details><summary>result, 692 chars</summary>

````
 specgraph/nodes/features/MPCOPY.json               | 18 +++++-
 specgraph/nodes/policies/POL-MPCOPY.json           |  6 +-
 27 files changed, 543 insertions(+), 47 deletions(-)
ok: 0 error(s), 0 warning(s)
{
  "units": [
    {
      "id": "U1",
      "title": "Meal plan copy: meal by meal, and undo",
      "nodes": [
        "MPCOPY",
        "MPCOPY-01",
        "MPCOPY-02",
        "MPCOPY-03",
        "MPCOPY-04",
        "MPCOPY-05",
        "MPCOPY-06",
        "MPCOPY-07",
        "MPCOPY-08",
        "MPCOPY-09",
        "MPCOPY-10",
        "MPCOPY-11",
        "MPCOPY-12",
        "MPCOPY-13",
        "MPCOPY-14",
        "MPCOPY-15",
        "MPCOPY-16"
      ]
    }
  ]
}
````
</details>

The spec graph now describes meal-by-meal copying and undo. It's committed, only `specgraph/` changed, and `ursus check --strict` passes. No code or tests were written, so the new and changed checks name tests the developer still has to add or update.

**Added**
- **Undo behaviors** (MPCOPY-10 to 16): removing the copied entries, keeping changed ones, restoring replaced ones, who may undo, only once, the 24-hour limit, and all or nothing.
- **Contract and storage:** the undo route (`API-MPCOPY-UNDO`) and a new table that records each copy (`DM-MPCOPY`). Undo needs a database migration, so the old "no migration" rule is gone.
- **Four decisions:** comparing by meal, what counts as "changed", how entries are restored, and which status wins.

**Changed**
- `skip`, `replace`, whole-week entries, overlapping ranges, entry order and failed copies now follow the request.
- The copy response returns `copyId` and `skipped`; `skippedDays` is gone.

**Removed**
- The old rule about which entries each mode looks at (`DEC-MPCOPY-SLOTS`) is superseded. It stays in the graph but no longer reaches the developer.

**Decisions I took for you** (please overrule any you dislike)
- **Order in `replace`:** new entries go after whatever stays, so a replaced breakfast can end up below a dinner.
- **"Changed":** moving an entry to another day or editing it counts. Reordering it within the same day does not, so undo still removes it.
- **Not restored:** a replaced entry stays gone if its recipe or owner has since been deleted, or its owner has left the household. The undo still succeeds.
- **Overlapping undos:** undoing a later copy can bring back entries from an earlier copy you had already undone.
- **Status order:** 404, then 403, 409, 410. Someone who has moved household gets 404, even for their own copy.
- **Notifications:** undo sends none.
- **Undo response:** it lists the removed ids and the restored entries.
- **Records:** copy records are never deleted, so the table only grows.

**Work split:** `units.json` has a single unit, because both changes touch the same copy code and response.

**What I couldn't express well:** `supersedes` doesn't stop a replaced decision from reaching nodes it links to directly, so I had to remove those links by hand. That is in the work log at `/work/handoff/worklog.md`, along with a smaller note about `ursus new`.
