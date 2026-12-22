# api-complex / sk-coherence


**1. Read** 
````
{
 "file_path": "/work/mealie/.claude/skills/ursus-coherence/SKILL.md"
}
````
<details><summary>result, 2923 chars</summary>

````
1	---
2	name: ursus-coherence
3	description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
4	---
5	
6	# Is the change coherent with the spec?
7	
8	Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Read-only; report, do not edit.
9	
10	1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, and any ids named in the changed tests. With none, say so: a behaviour change with no node is a finding.
11	2. **Context.** `ursus context ID` for each touched node; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding.
12	3. **Judge**, per touched node and for the diff as a whole:
13	    - `stale-node`: the code now does something the node contradicts or no longer states.
14	    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
15	    - `code-beyond-spec`: the code does more than the nodes allow.
16	    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (a string grep, a file-exists check, a test filter or name that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`, `playwright test --list -g T`), a renamed test). Judge each touched node's verification by reading what it runs against the code and, for a node the code change claims to implement, by the before/after check (docs `minimalism.md#2-executable-verification`): with the source files reverted to `HEAD^` and the new tests kept, the verification must fail; and by a mutation check for each property the node states (whole words, ordering, a bound, case rules): change the one line of new code that implements that property, run the verification (it must fail), restore; this is the only place verification quality is checked.
17	    - `unreviewed-affected`: a node listed by `ursus affected` that the change leaves stale or never looked at.
18	    - `unrelated-spec-edit`: a graph edit that does not correspond to the code change.
19	4. **Evidence only.** Keep a finding only if you confirmed it: a command you ran and its output, or 
... [423 more characters]
````
</details>

**2. Bash** 
````
git status --short && git log --oneline -5 && git diff --stat 33589fa..HEAD && ls /opt/ursus/docs specgraph /work/handoff; ursus --help
````
<details><summary>result, 2451 chars</summary>

````
92c3928 feat: send one notification for a meal plan copy
ccf3166 feat: add an endpoint to copy a stretch of the meal plan
33589fa docs: add the spec graph for the meal plan copy
4f79535 Initial commit
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_meals.py                   | 103 ++++-
 mealie/routes/households/controller_mealplan.py    |  37 ++
 mealie/schema/meal_plan/__init__.py                |  18 +-
 mealie/schema/meal_plan/new_meal.py                |  40 +-
 mealie/services/event_bus_service/event_types.py   |   7 +
 .../test_group_mealplan_copy.py                    | 465 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   2 +
 8 files changed, 666 insertions(+), 9 deletions(-)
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

/work/handoff:

specgraph:
graph.json
nodes
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  context   What an agent needs to implement a node: effective constraints, contains-ancestors, transitive dependencies
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: orphans, redundant depends_on, near-duplicates, stale pins
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/ [default: .]
  -h, --help           Print help
  -V, --version        Print version
````
</details>

**3. Bash** 
````
cat specgraph/graph.json; for f in specgraph/nodes/*; do echo "=== $f"; cat $f; done; git log 33589fa..HEAD --format='--- %h%n%B'
````
<details><summary>result, 4286 chars</summary>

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
=== specgraph/nodes/api_contracts
cat: specgraph/nodes/api_contracts: Is a directory
=== specgraph/nodes/behaviors
cat: specgraph/nodes/behaviors: Is a directory
=== specgraph/nodes/decisions
cat: specgraph/nodes/decisions: Is a directory
=== specgraph/nodes/domains
cat: specgraph/nodes/domains: Is a directory
=== specgraph/nodes/features
cat: specgraph/nodes/features: Is a directory
=== specgraph/nodes/policies
cat: specgraph/nodes/policies: Is a directory
--- 92c3928
feat: send one notification for 
... [1786 more characters]
````
</details>

**4. Bash** 
````
git diff 33589fa..HEAD -- . ':!tests/integration_tests' 
````
<details><summary>result, 13989 chars</summary>

````
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 546514f..6e278ee 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -138,7 +138,8 @@
         "mealplan-entry-deleted": "Meal plan entry deleted for {date} for {entry_type}",
         "mealplan-range-entry-created": "Meal plan entry created for {date} to {end_date} for {entry_type}",
         "mealplan-range-entry-updated": "Meal plan entry updated for {date} to {end_date} for {entry_type}",
-        "mealplan-range-entry-deleted": "Meal plan entry deleted for {date} to {end_date} for {entry_type}"
+        "mealplan-range-entry-deleted": "Meal plan entry deleted for {date} to {end_date} for {entry_type}",
+        "mealplan-entries-copied": "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}"
     },
     "datetime": {
         "year": "year|years",
diff --git a/mealie/repos/repository_meals.py b/mealie/repos/repository_meals.py
index 5d38f37..b2edd40 100644
--- a/mealie/repos/repository_meals.py
+++ b/mealie/repos/repository_meals.py
@@ -6,7 +6,14 @@ from sqlalchemy import or_, select
 
 from mealie.core.exceptions import MealPlanEntriesChanged
 from mealie.db.models.household import GroupMealPlan
-from mealie.schema.meal_plan.new_meal import PlanEntryOut, PlanEntryReorderUpdate, PlanEntryType
+from mealie.schema.meal_plan.new_meal import (
+    PlanEntryCopyCreate,
+    PlanEntryCopyMode,
+    PlanEntryCopyOut,
+    PlanEntryOut,
+    PlanEntryReorderUpdate,
+    PlanEntryType,
+)
 
 from .repository_generic import HouseholdRepositoryGeneric
 
@@ -130,6 +137,100 @@ class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
             self.session.rollback()
             raise
 
+    def copy(self, data: PlanEntryCopyCreate, user_id: UUID4) -> PlanEntryCopyOut:
+        """
+        Copies the entries dated `start_date` through `end_date` so that the first day lands on `target_start_date`.
+
+        Everything is read before anything is changed, so overlapping ranges copy the plan as it was, and the
+        whole copy is committed at once.
+        """
+        if not self.household_id:
+            raise Exception("household_id not set")
+
+        offset = data.target_start_date - data.start_date
+        try:
+            sources = self._get_entries_starting_between(data.start_date, data.end_date)
+            targets = self._get_entries_startin
... [11489 more characters]
````
</details>

**5. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; cat /opt/ursus/docs/minimalism.md /opt/ursus/docs/validation.md; ursus -g . check --strict; ursus lint
````
<details><summary>result, 2171 chars</summary>

````
<persisted-output>
Output too large (30.9KB). Full output saved to: /root/.claude/projects/-work-mealie/f7a721d4-da50-46c7-905d-b0cdf5198668/tool-results/bf57t6i80.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
}
````
<details><summary>result, 22010 chars</summary>

````
1	from datetime import date, timedelta
2	
3	import pytest
4	from fastapi.testclient import TestClient
5	from sqlalchemy import event, select
6	
7	from mealie.db.db_setup import session_context
8	from mealie.db.models.household import GroupMealPlan
9	from mealie.schema.recipe.recipe import RecipeDraft
10	from mealie.services.event_bus_service.event_bus_service import EventBusService
11	from mealie.services.event_bus_service.event_types import EventTypes
12	from tests.utils import api_routes
13	from tests.utils.factories import random_string
14	from tests.utils.fixture_schemas import TestUser
15	
16	# The tests share a household, so each one works on its own year
17	
18	
19	def day(start: date, offset: int) -> date:
20	    return start + timedelta(days=offset)
21	
22	
23	def create_entry(
24	    api_client: TestClient, user: TestUser, entry_date: date, title: str, *, week: bool = False, **fields
25	) -> dict:
26	    payload = {
27	        "date": entry_date.isoformat(),
28	        "endDate": day(entry_date, 6).isoformat() if week else None,
29	        "title": title,
30	        **fields,
31	    }
32	    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
33	    assert response.status_code == 201
34	    return response.json()
35	
36	
37	def copy_entries(
38	    api_client: TestClient, user: TestUser, start: date, end: date, target: date, mode: str | None = None
39	) -> dict:
40	    payload = {"startDate": start.isoformat(), "endDate": end.isoformat(), "targetStartDate": target.isoformat()}
41	    if mode:
42	        payload["mode"] = mode
43	
44	    response = api_client.post(api_routes.households_mealplans_copy, json=payload, headers=user.token)
45	    assert response.status_code == 201, response.text
46	    return response.json()
47	
48	
49	def get_entries(api_client: TestClient, user: TestUser, start: date, end: date) -> list[dict]:
50	    """Day and week entries dated `start` through `end`, ordered by date and position"""
51	    response = api_client.get(
52	        api_routes.households_mealplans,
53	        headers=user.token,
54	        params={"page": 1, "perPage": -1, "start_date": start, "end_date": end, "include_week_entries": True},
55	    )
56	    assert response.status_code == 200
57	    # the date filter also returns week entries which only overlap the range
58	    return [entry for entry in response.json()["items"] if entry["date"] >= start.isoformat()]
59	
60	
61	def titles(entries: list[dict], entry_
... [19510 more characters]
````
</details>

**7. Bash** 
````
for f in specgraph/nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 22158 chars</summary>

````
=== specgraph/nodes/api_contracts/API-MPCOPY.json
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
=== specgraph/nodes/behaviors/MPCOPY-01.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MPCOPY-01",
  "type": "behavior",
  "title": "Copy shifts every entry and keeps its content",
  "expectation": "A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_meal
... [19658 more characters]
````
</details>

**8. Bash** 
````
cat /opt/ursus/docs/minimalism.md; ursus check --strict; echo rc=$?; ursus lint; ursus sync --help
````
<details><summary>result, 5646 chars</summary>

````
# Minimalism properties

A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see it today.

!!! warning "Status of this page"
    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance from the upstream documentation, and the vet heuristics planned for ursus (redundant edges, near-duplicates, stale pins, components) are not yet specified here; see the [CLI reference](cli.md) for what exists.

## 1. Atomic

One behavior, one decision, one policy per node. A behavior has one trigger, one behavior, one outcome; titles stay short (at most 100 characters for behavior and grouping, 140 otherwise). *Enforced:* lengths and field shape. *Heuristic:* "one thing".

## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects (`cargo test -- --list FILTER`, `playwright test --list -g T`); a filter that selects the test asserting the outcome is not weak for being a filter;
- it exercises something nearby (a build, a different case) instead of the stated outcome;
- it passes both before and after the change that the node describes. Check it: keep the new tests, put the code back as it was before the change (`git stash`/`git checkout BASE -- <changed source files>`), run the verification (it must fail or not compile), then restore the code;
- it does not pin a property the node states (whole words, an ordering, a bound, case rules): changing the one line that implements that property leaves it passing. Check each stated property this way (a mutation check),
... [3146 more characters]
````
</details>

**9. Bash** 
````
ursus sync --code mealie 33589fa..HEAD; echo rc=$?
for n in MPCOPY-09 MPCOPY-02; do ursus context $n | head -30; done; ursus affected DEC-MPCOPY-EVENT
cat mealie/db/models/household/mealplan.py
grep -rn "document_data\|EventMealplanData" mealie/services/event_bus_service mealie/services/scheduler | grep -v "^mealie/services/event_bus_service/event_types.py"
grep -n "def t\b\|def t(" -A30 mealie/pkgs/i18n/json_provider.py
````
<details><summary>result, 14693 chars</summary>

````
FAIL: 2 of 2 change(s) break the spec/code rule
ccf3166c feat: add an endpoint to copy a stretch of the meal plan: code changed without a spec change: edit the graph in the same commit, or add a trailer `Spec: none (<reason>)` or `Spec: ID...`
92c39281 feat: send one notification for a meal plan copy: code changed without a spec change: edit the graph in the same commit, or add a trailer `Spec: none (<reason>)` or `Spec: ID...`
rc=1
# MPCOPY-09 [behavior]: One notification for the whole copy

{
  "expectation": "A successful copy that creates entries sends one new-meal-plan-entry notification for the whole copy. A copy that creates nothing, or that fails, sends none.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_sends_one_notification' passes. The implementer adds this test; it goes through the HTTP API and monkeypatches EventBusService.dispatch to record calls, copies three entries with mode replace onto occupied days and asserts exactly one call, with event_type mealplan_entry_created, mealplan_ids equal to the created ids, the household id of the caller and the plural English message; then copies an empty range (mode replace onto occupied days) and repeats a fully skipped copy, and asserts no further calls. A single-entry copy gives the singular message."
}

## Effective constraints (4)
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A Repo
... [12193 more characters]
````
</details>

**10. Bash** 
````
T=tests/integration_tests/user_household_tests
timeout 580 uv run --frozen pytest $T/test_group_mealplan_copy.py $T/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service -q -n 3 2>&1 | tail -15
uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5
PRODUCTION=true uv run --frozen python dev/code-generation/main.py schema routes >/dev/null 2>&1; echo gen=$?; git status --short; git diff --stat
````
<details><summary>result, 2992 chars</summary>

````
[INFO|migration|L611] 2026-12-22T12:47:40: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-22T12:47:40: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-22T12:47:40: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-22T12:47:40: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-22T12:47:40: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-22T12:47:40: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-22T12:47:40: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-22T12:47:40: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-22T12:47:40: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-22T12:47:40: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-22T12:47:40: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-22T12:47:40: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2026-12-22T12:47:40: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-22T12:47:40: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-22T12:47:40: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
712 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 490 source files
gen=0
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
... [492 more characters]
````
</details>

**11. Bash** 
````
git checkout -q -- mealie/schema && git status --short; T=tests/integration_tests/user_household_tests
timeout 580 uv run --frozen pytest $T/test_group_mealplan_copy.py $T/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service -n 3 -p no:logging -o addopts="" -q > /tmp/t.log 2>&1; echo rc=$?; grep -E "passed|failed|^FAILED" /tmp/t.log | tail -5
sed -n 60,135p mealie/services/event_bus_service/event_bus_listeners.py
````
<details><summary>result, 2956 chars</summary>

````
rc=0
72 passed in 38.09s
                yield self._session
        else:
            yield self._session

    @contextlib.contextmanager
    def ensure_repos(self, group_id: UUID4, household_id: UUID4) -> Generator[AllRepositories]:
        if self._repos is None:
            with self.ensure_session() as session:
                self._repos = AllRepositories(session, group_id=group_id, household_id=household_id)
                yield self._repos
        else:
            yield self._repos


class AppriseEventListener(EventListenerBase):
    def __init__(self, group_id: UUID4, household_id: UUID4) -> None:
        super().__init__(group_id, household_id, ApprisePublisher())

    def get_subscribers(self, event: Event) -> list[str]:
        with self.ensure_repos(self.group_id, self.household_id) as repos:
            notifiers = cast(
                list[GroupEventNotifierPrivate],
                repos.group_event_notifier.multi_query({"enabled": True}, override_schema=GroupEventNotifierPrivate),
            )

            urls = [notifier.apprise_url for notifier in notifiers if getattr(notifier.options, event.event_type.name)]
            urls = AppriseEventListener.update_urls_with_event_data(urls, event)

        return urls

    def publish_to_subscribers(self, event: Event, subscribers: list[str]) -> None:
        self.publisher.publish(event, subscribers)

    @staticmethod
    def update_urls_with_event_data(urls: list[str], event: Event):
        params = {
            "event_type": event.event_type.name,
            "integration_id": event.integration_id,
            "document_data": json.dumps(jsonable_encoder(event.document_data)),
            "event_id": str(event.event_id),
            "timestamp": event.timestamp.isoformat() if event.timestamp else None,
        }

        return [
            # We use query params to add custom key: value pairs to the Apprise payload by prepending the key with ":".
            (
                AppriseEventListener.merge_query_parameters(url, {f":{k}": v for k, v in params.items()})
                # only certain endpoints support the custom key: value pairs, so we only apply them to those endpoints
                if AppriseEventListener.is_custom_url(url)
                else url
            )
            for url in urls
        ]

    @staticmethod
    def merge_query_parameters(url: str, params: dict):
        scheme, netloc, path, query_string, fragment = urlsplit(url)

        # merge query params
... [456 more characters]
````
</details>

Tests, lint and types pass. I'm now breaking the new code on purpose to check whether each node's test catches it.


**12. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/mutate.py <<'EOF'
import subprocess, sys, pathlib
T = "tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
R = "mealie/repos/repository_meals.py"
S = "mealie/schema/meal_plan/new_meal.py"
C = "mealie/routes/households/controller_mealplan.py"
M = [
 ("01 user_id kept from source", R, "user_id=user_id,", "user_id=source.user_id,", "shifts_and_copies"),
 ("01 scale dropped", R, "recipe_scale=source.recipe_scale,", "", "shifts_and_copies"),
 ("01 end exclusive", R, "GroupMealPlan.date <= last,", "GroupMealPlan.date < last,", "shifts_and_copies"),
 ("02 count instead of max+1", R, "next_positions[key] = entry.position + 1\n", "next_positions[key] = next_positions.get(key, 0) + 1\n", "keeps_manual_order"),
 ("02 count, gap test", R, "next_positions[key] = entry.position + 1\n", "next_positions[key] = next_positions.get(key, 0) + 1\n", "appends_after_position_gap"),
 ("02 id tie-break removed", R, "GroupMealPlan.position, GroupMealPlan.id)", "GroupMealPlan.position)", "keeps_manual_order"),
 ("02 id tie-break reversed", R, "GroupMealPlan.position, GroupMealPlan.id)", "GroupMealPlan.position, GroupMealPlan.id.desc())", "keeps_manual_order"),
 ("03 keep week entries", R, "for entry in targets:\n                    self.session.delete(entry)", "for entry in [e for e in targets if e.end_date is None]:\n                    self.session.delete(entry)", "copy_mealplan_replace"),
 ("04 skippedDays unsorted", R, "skipped_days=sorted(day for day, is_week in occupied if not is_week)", "skipped_days=sorted((day for day, is_week in occupied if not is_week), reverse=True)", "copy_mealplan_skip"),
 ("05 week flag ignored", R, "key = (new_date, is_week)", "key = (new_date, False)", "week_entries"),
 ("06 32 days allowed", S, "length >= timedelta(days=MAX_COPY_RANGE_DAYS)", "length > timedelta(days=MAX_COPY_RANGE_DAYS)", "range_validation"),
 ("06 +6 dropped", S, "< length + WEEK_ENTRY_LENGTH:", "< length:", "range_validation"),
 ("07 delete before read", R, "sources = self._get_entries_starting_between(data.start_date, data.end_date)\n", "sources = self._get_entries_starting_between(data.start_date, data.end_date)\n            if data.mode is PlanEntryCopyMode.replace:\n                sources = [s for s in sources if not data.target_start_date <= s.date <= data.end_date + offset]\n", "overlapping"),
 ("08 commit after deletes", R, "self.session.delete(entry)\n", "self.session.delete(entry)\n                self.session.commit()\n", "is_atomic"),
 ("09 event when nothing created", C, "if result.created:", "if True:", "one_notification"),
 ("POL no household filter", R, "GroupMealPlan.household_id == self.household_id,\n            )\n            .order_by(GroupMealPlan.date, GroupMealPlan.position, GroupMealPlan.id)", ")\n            .order_by(GroupMealPlan.date, GroupMealPlan.position, GroupMealPlan.id)", "household_scoped"),
 ("API week-before-day sort removed", R, "(entry.date, entry.end_date is not
... [1031 more characters]
````
<details><summary>result, 1347 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
01 user_id kept from source: caught | 1 failed, 21 deselected in 2.31s
01 scale dropped: caught | 1 failed, 21 deselected in 2.44s
01 end exclusive: caught | 1 failed, 21 deselected in 2.47s
02 count instead of max+1: SURVIVED | 1 passed, 21 deselected in 1.16s
02 count, gap test: caught | 1 failed, 21 deselected in 0.95s
02 id tie-break removed PATTERN 3
02 id tie-break reversed PATTERN 3
03 keep week entries: caught | 1 failed, 21 deselected in 0.91s
04 skippedDays unsorted: caught | 1 failed, 21 deselected in 0.63s
05 week flag ignored: caught | 1 failed, 21 deselected in 0.64s
06 32 days allowed: caught | 1 failed, 7 passed, 14 deselected in 1.29s
06 +6 dropped: caught | 3 failed, 5 passed, 14 deselected in 0.98s
07 delete before read: caught | 1 failed, 2 passed, 19 deselected in 1.09s
08 commit after deletes: caught | 1 failed, 21 deselected in 0.75s
09 event when nothing created: caught | 1 failed, 21 deselected in 0.79s
POL no household filter: caught | 1 failed, 21 deselected in 1.46s
API week-before-day sort removed: caught | 1 failed, 21 deselected in 0.66s
API date sort removed: caught | 1 failed, 21 deselected in 0.73s
API default mode: SURVIVED | 1 passed, 21 deselected in 0.84s
````
</details>

**13. Bash** 
````
python3 -I - <<'EOF'
import pathlib,re
p=pathlib.Path("/work/handoff/mutate.py"); s=p.read_text()
a=s.index("M = ["); b=s.index("\nfor name, f, old")
H='.order_by(GroupMealPlan.date, GroupMealPlan.position, GroupMealPlan.id)\n        )\n        return list(self.session.scalars(stmt).all())\n\n    def get_today'
new=f'''H = {H!r}
M = [
 ("02 id tie-break removed", R, H, H.replace(", GroupMealPlan.id)", ")"), "keeps_manual_order"),
 ("02 id tie-break removed, all copy tests", R, H, H.replace(", GroupMealPlan.id)", ")"), "copy_mealplan"),
 ("02 id tie-break reversed", R, H, H.replace("GroupMealPlan.id)", "GroupMealPlan.id.desc())"), "keeps_manual_order"),
 ("API default mode, all copy tests", S, "mode: PlanEntryCopyMode = PlanEntryCopyMode.append", "mode: PlanEntryCopyMode = PlanEntryCopyMode.skip", "copy_mealplan"),
 ("09 end_date = target start", C, "end_date=target_end_date,\\n                ),", "end_date=data.target_start_date,\\n                ),", "one_notification"),
]'''
p.write_text(s[:a]+new+s[b:])
EOF
timeout 300 uv run --frozen python -I /work/handoff/mutate.py
run(){ uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py -q -n 3 -p no:logging -o addopts="" 2>&1 | tail -${1:-30} | grep -E "passed|failed|FAILED" ; }
SRC="mealie/lang/messages/en-US.json mealie/repos/repository_meals.py mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan/__init__.py mealie/schema/meal_plan/new_meal.py mealie/services/event_bus_service/event_types.py"
echo "--- base 33589fa sources"; git checkout -q 33589fa -- $SRC; run
git checkout -q HEAD -- $SRC
echo "--- ccf3166 sources (no notification)"; git checkout -q ccf3166 -- $SRC; run
git checkout -q HEAD -- $SRC; git status --short
echo "--- missing translation in another locale"
uv run --frozen python -c "
from mealie.lang.providers import get_locale_provider as g
for l in ['de-DE','en-US']: print(l, g(l).t('notifications.mealplan-entries-copied', count=3, date='a', end_date='b'))" 2>&1 | grep -E "^(de|en)|Error"
````
<details><summary>result, 647 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
02 id tie-break removed: SURVIVED | 1 passed, 21 deselected in 0.83s
02 id tie-break removed, all copy tests: SURVIVED | 22 passed in 6.80s
02 id tie-break reversed: SURVIVED | 1 passed, 21 deselected in 0.63s
API default mode, all copy tests: caught | 2 failed, 20 passed in 7.09s
09 end_date = target start PATTERN 2
--- base 33589fa sources
--- ccf3166 sources (no notification)
--- missing translation in another locale
de-DE notifications.mealplan-entries-copied
en-US 3 meal plan entries copied for a to b
````
</details>

**14. Bash** 
````
SRC="mealie/lang/messages/en-US.json mealie/repos/repository_meals.py mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan/__init__.py mealie/schema/meal_plan/new_meal.py mealie/services/event_bus_service/event_types.py"
for c in 33589fa ccf3166; do echo "--- $c"; git checkout -q $c -- $SRC; timeout 250 uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py -q -p no:logging -o addopts="" > /tmp/b.log 2>&1; echo rc=$?; grep -E "passed|failed|^FAILED|^E " /tmp/b.log | grep -E "^FAILED|passed|failed in" ; grep -m3 -iE "error" /tmp/b.log | cut -c1-200; git checkout -q HEAD -- $SRC; done; git status --short
grep -n "end_date=target_end_date" -B3 -A3 mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 3988 chars</summary>

````
--- 33589fa
rc=1
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_contract
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_shifts_and_copies_all_fields
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_keeps_manual_order
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_appends_after_position_gap
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_replace
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_skip
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start0-end0-target0-422]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start1-end1-target1-422]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start2-end2-target2-422]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start3-end3-target3-422]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start4-end4-target4-422]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start5-end5-target5-201]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start6-end6-target6-201]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation[start7-end7-target7-201]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_overlapping_ranges[replace-2108-expected0-skipped0]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_overlapping_ranges[append-2109-expected1-skipped1]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_overlapping_ranges[skip-2110-expected2-skipped2]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test
... [1488 more characters]
````
</details>

**15. Bash** 
````
rm -f /work/handoff/mutate.py /tmp/t.log /tmp/b.log
cat > /work/handoff/worklog.md <<'EOF'
# Work log: ursus-coherence review of 33589fa..92c3928

- minor. Skill step 1 (scope). Tried: collect touched node ids from the graph diff, `Spec:` trailers and ids in changed tests. All three were empty (graph committed before the range, no trailers, tests name no ids). Wanted: a rule for this case, e.g. match node `verification` test names against the changed tests. Did that by hand (ids also appear in commit message prose).
- minor. Skill step 2. `ursus affected` applies to changed nodes only; the range changes none, so the step gave nothing. Wanted: the skill to say what to do for a code-only range.
- minor. Skill step 3. The before/after check says "reverted to `HEAD^`", which is wrong for a multi-commit range reviewed as one change. Reverted to the range base 33589fa, and to ccf3166 for MPCOPY-09.
- minor. Skill step 5. No rule for the verdict when code and nodes agree but there are `weak-verification` findings (coherent, unsure or incoherent?). Chose `coherent`, non-blocking.
EOF
cd /work/mealie && git status --short && git log --oneline -1
````
<details><summary>result, 56 chars</summary>

````
92c3928 feat: send one notification for a meal plan copy
````
</details>

**16. Bash** 
````
grep -n "next_positions\[key\] = entry.position\|order_by(GroupMealPlan.date, GroupMealPlan.position\|mode: PlanEntryCopyMode = " mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 415 chars</summary>

````
mealie/repos/repository_meals.py:162:                    next_positions[key] = entry.position + 1
mealie/repos/repository_meals.py:230:            .order_by(GroupMealPlan.date, GroupMealPlan.position, GroupMealPlan.id)
mealie/repos/repository_meals.py:263:            .order_by(GroupMealPlan.date, GroupMealPlan.position)
mealie/schema/meal_plan/new_meal.py:76:    mode: PlanEntryCopyMode = PlanEntryCopyMode.append
````
</details>

**Verdict: `coherent`.** I found no case where the code in `33589fa..92c3928` contradicts, exceeds or falls short of the graph. Three nodes have verifications that miss a property they state. None of these blocks the change.

| Node | Kind | File:line | Evidence |
|---|---|---|---|
| `MPCOPY-02` | `weak-verification` | `mealie/repos/repository_meals.py:162` | The node says new positions start at the highest existing position + 1. I changed this to count the existing entries instead, and `test_copy_mealplan_keeps_manual_order` still passed. `test_copy_mealplan_appends_after_position_gap` catches it, but no node's verification runs that test. Adding it to this node's verification fixes this. |
| `MPCOPY-02` | `weak-verification` | `mealie/repos/repository_meals.py:230` | The node says order is "position, then id". Removing the `id` tie-break passed all 22 copy tests, and reversing it passed the node's test. To cover it, a test needs two source entries with the same position, and SQLite may still return them in id order without the tie-break. |
| `API-MPCOPY` | `weak-verification` | `mealie/schema/meal_plan/new_meal.py:76` | The node says `mode` defaults to `append`. Changing the default to `skip` passed `test_copy_mealplan_contract`, because it omits `mode` only on empty target days, where both behave the same. Two other copy tests do fail. The contract test should omit `mode` on an occupied day. |

**What was checked**
- **Tests and checks:** the copy tests, the existing meal plan tests and the event bus tests gave 72 passed. Ruff, the format check and mypy are clean, as is `ursus check --strict`.
- **Generated files:** running the schema and route generators changed only other `__init__.py` ordering, which `POL-MPCOPY` says to discard. I reverted it.
- **Before and after:** with the source files at `33589fa`, all 22 copy tests fail. With them at `ccf3166`, only the notification test (`MPCOPY-09`) fails.
- **Deliberate breakage:** apart from the three rows above, each change I made to copied fields, range limits, the three modes, week entries, household scoping, the commit point or the notification condition made a test fail.
- **Graph edits:** the range has none, so there are no unrelated spec edits and `ursus affected` had no changed nodes to follow up.

**Outside the verdict**
- **`ursus sync --code mealie 33589fa..HEAD` fails for both commits.** Neither changes the graph or has a `Spec:` trailer. If you run this as a gate, add `Spec: ...` trailers before merging.
- **Untranslated notifications:** a `de-DE` request currently gets the literal text `notifications.mealplan-entries-copied` as the message. This fits `POL-MPCOPY` (add `en-US` strings only), and the commit message lists it as an open decision.

The repository is as I found it. The work log is in `/work/handoff/worklog.md`.
