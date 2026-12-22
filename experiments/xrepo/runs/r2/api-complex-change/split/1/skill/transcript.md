# 1 / skill


**1. Read** 
````
{
 "file_path": "/work/mealie/.claude/skills/ursus-coherence/SKILL.md"
}
````
<details><summary>result, 3755 chars</summary>

````
1	---
2	name: ursus-coherence
3	description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
4	---
5	
6	# Is the change coherent with the spec?
7	
8	Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Report only: commit nothing. Change code for a check in a temporary copy or restore it at once.
9	
10	1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, ids in commit messages and changed tests, and nodes whose `verification` runs a changed test. The rules and contracts that `context` shows for them are in scope too when the change carries them out. With no node at all, say so: a behaviour change with no node is a finding.
11	2. **Context.** `ursus context ID...` with all touched nodes; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding. For a node the change removes or renames, run `affected` in a checkout of the base, and search the graph and the repository for the old id.
12	3. **Judge**, per touched node and for the diff as a whole:
13	    - `contradicts-node`: the code does not do what a node says. Fix the code.
14	    - `stale-node`: the code is right and the node no longer says so, or two nodes contradict each other. Fix the graph.
15	    - `unrecorded-decision`: a choice others can notice stands only in the commit message or the code.
16	    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
17	    - `code-beyond-spec`: the code does more than the nodes allow.
18	    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (docs `minimalism.md#2-executable-verification`). Judge each touched node's verification by reading what it runs against the code (every entry of `asserts` needs a test that covers it) and, for a node the code change claims to implement, by the before/after check: with the source files reverted to the base of the range and the new tests kept, the verification must fail (an import error for code that did not exist shows nothing); and by a mutation check for each proper
... [1255 more characters]
````
</details>

**2. Bash** 
````
git status --short | head -20; git log --oneline a9d39bc..HEAD; git diff --stat a9d39bc; ls specgraph specgraph/nodes | head -50; ls /opt/ursus/docs /work/handoff; which ursus
````
<details><summary>result, 2833 chars</summary>

````
ae7aca7 feat: copy the meal plan meal by meal, and undo a copy
92b9b54 docs(spec): meal plan copy meal by meal, and undo
 ...2-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py |  42 ++
 mealie/core/exceptions.py                          |  16 +
 mealie/db/models/household/__init__.py             |   3 +-
 mealie/db/models/household/mealplan.py             |  24 +-
 mealie/repos/repository_meals.py                   | 279 ++++++++--
 mealie/routes/households/controller_mealplan.py    |  37 +-
 mealie/schema/meal_plan/__init__.py                |   4 +
 mealie/schema/meal_plan/new_meal.py                |  16 +-
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 specgraph/graph.json                               |  65 +++
 specgraph/nodes/api_contracts/API-MPCOPY-UNDO.json |  31 ++
 specgraph/nodes/api_contracts/API-MPCOPY.json      |  28 +-
 specgraph/nodes/behaviors/MPCOPY-02.json           |  16 +-
 specgraph/nodes/behaviors/MPCOPY-03.json           |  13 +-
 specgraph/nodes/behaviors/MPCOPY-04.json           |  15 +-
 specgraph/nodes/behaviors/MPCOPY-05.json           |   7 +-
 specgraph/nodes/behaviors/MPCOPY-07.json           |  14 +-
 specgraph/nodes/behaviors/MPCOPY-08.json           |   5 +-
 specgraph/nodes/behaviors/MPCOPY-10.json           |  25 +
 specgraph/nodes/behaviors/MPCOPY-11.json           |  26 +
 specgraph/nodes/behaviors/MPCOPY-12.json           |  34 ++
 specgraph/nodes/behaviors/MPCOPY-13.json           |  26 +
 specgraph/nodes/behaviors/MPCOPY-14.json           |  28 +
 specgraph/nodes/behaviors/MPCOPY-15.json           |  27 +
 specgraph/nodes/behaviors/MPCOPY-16.json           |  24 +
 specgraph/nodes/data_models/DM-MPCOPY.json         |  42 ++
 specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json    |  12 +-
 specgraph/nodes/decisions/DEC-MPCOPY-MEALS.json    |  36 ++
 specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json    |   9 +-
 specgraph/nodes/decisions/DEC-MPCOPY-TX.json       |   8 +-
 .../nodes/decisions/DEC-MPCOPY-UNDO-MATCH.json     |  30 ++
 .../nodes/decisions/DEC-MPCOPY-UNDO-RESTORE.json   |  33 ++
 .../nodes/decisions/DEC-MPCOPY-UNDO-STATUS.json    |  35 ++
 specgraph/nodes/domains/DOM-MEALPLAN.json          |   4 +-
 specgraph/nodes/features/MPCOPY.json               |  18 +-
 specgraph/nodes/policies/POL-MPCOPY.json           |   6 +-
 .../test_group_mealplan_copy.py                    | 597 +++++++++++++++++++--
 tests/utils/api_routes/__init__.py                 |   5 +
 38 files changed, 1509 insertions(+), 132 
... [333 more characters]
````
</details>

**3. Bash** 
````
git diff a9d39bc -- specgraph/
````
<details><summary>result, 2030 chars</summary>

````
<persisted-output>
Output too large (55.6KB). Full output saved to: /root/.claude/projects/-work-mealie/678cf5fe-b1a3-4e7b-bf41-4890a8e101bc/tool-results/bvtqznsv8.txt

Preview (start and end):
diff --git a/specgraph/graph.json b/specgraph/graph.json
index 32f67d8..8632f70 100644
--- a/specgraph/graph.json
+++ b/specgraph/graph.json
@@ -80,6 +80,71 @@
       "id": "MPCOPY-09",
       "path": "nodes/behaviors/MPCOPY-09.json",
       "expectedType": "behavior"
+    },
+    {
+      "id": "DEC-MPCOPY-MEALS",
+      "path": "nodes/decisions/DEC-MPCOPY-MEALS.json",
+      "expectedType": "decision"
+    },
+    {
+      "id": "API-MPCOPY-UNDO",
[… 53.9KB omitted …]
   "severity": "hard",
   "verification": [
     "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service",
@@ -11,8 +11,8 @@
   ],
   "constraints": [
     "Backend only. Do not add frontend UI. Add translation strings to mealie/lang/messages/en-US.json only.",
-    "No database migration and no new model column is necessary.",
-    "Any authenticated household member can copy, as for POST /households/mealplans.",
+    "The only database change is the new copy record table (DM-MPCOPY). GroupMealPlan gets no new column.",
+    "Any authenticated household member can copy, as for POST /households/mealplans. Who can undo is stated by MPCOPY-13.",
     "Do not edit generated files by hand. After schema or route changes run `PRODUCTION=true uv run --frozen python dev/code-generation/main.py schema routes`. The schema generator also reorders other mealie/schema/*/__init__.py files: keep only the change in mealie/schema/meal_plan/__init__.py (git checkout the others). The routes generator updates tests/utils/api_routes/__init__.py.",
     "Run the TypeScript type generator (`... main.py types`) only if the frontend dependencies are installed. If they are not, leave frontend/app/lib/api/types/ unchanged and say so in the commit message."
   ],
</persisted-output>
````
</details>

**4. Bash** 
````
git diff a9d39bc -- mealie/ tests/utils; git log -2 --format='%H%n%B'
````
<details><summary>result, 28687 chars</summary>

````
diff --git a/mealie/alembic/versions/2026-12-22-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py b/mealie/alembic/versions/2026-12-22-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py
new file mode 100644
index 0000000..8aa493e
--- /dev/null
+++ b/mealie/alembic/versions/2026-12-22-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py
@@ -0,0 +1,42 @@
+"""add meal plan copies
+
+Revision ID: 5b0e7c2a9d41
+Revises: a136609cde0f
+Create Date: 2026-12-22 00:00:00.000000
+
+"""
+
+import sqlalchemy as sa
+from alembic import op
+
+import mealie.db.migration_types
+
+# revision identifiers, used by Alembic.
+revision = "5b0e7c2a9d41"
+down_revision: str | None = "a136609cde0f"
+branch_labels: str | tuple[str, ...] | None = None
+depends_on: str | tuple[str, ...] | None = None
+
+
+def upgrade():
+    op.create_table(
+        "group_meal_plan_copies",
+        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("group_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("household_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("user_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("undone_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
+        sa.Column("snapshot", sa.Text(), nullable=False),
+        sa.Column("created_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
+        sa.Column("update_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
+        sa.PrimaryKeyConstraint("id"),
+    )
+    with op.batch_alter_table("group_meal_plan_copies", schema=None) as batch_op:
+        batch_op.create_index(batch_op.f("ix_group_meal_plan_copies_created_at"), ["created_at"], unique=False)
+
+
+def downgrade():
+    with op.batch_alter_table("group_meal_plan_copies", schema=None) as batch_op:
+        batch_op.drop_index(batch_op.f("ix_group_meal_plan_copies_created_at"))
+
+    op.drop_table("group_meal_plan_copies")
diff --git a/mealie/core/exceptions.py b/mealie/core/exceptions.py
index c03e7e2..c789354 100644
--- a/mealie/core/exceptions.py
+++ b/mealie/core/exceptions.py
@@ -14,6 +14,22 @@ class UnexpectedNone(Exception):
         return f"{self.message}"
 
 
+class MealPlanCopyNotFound(Exception):
+    """There is no such meal plan copy in the household."""
+
+
+class MealPlanCopyNotOwned(Exception):
+    """Only the user who made a meal plan copy can undo it."""
+
+
+class MealPlanCopyAlreadyUndone(Exception):
+    """The m
... [26187 more characters]
````
</details>

**5. Bash** 
````
git diff a9d39bc -- tests/integration_tests; cat /opt/ursus/docs/minimalism.md | sed -n 1,200p
````
<details><summary>result, 2211 chars</summary>

````
<persisted-output>
Output too large (41.7KB). Full output saved to: /root/.claude/projects/-work-mealie/678cf5fe-b1a3-4e7b-bf41-4890a8e101bc/tool-results/b0h0zlg52.txt

Preview (start and end):
diff --git a/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py b/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
index 423591d..084beaf 100644
--- a/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
+++ b/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
@@ -1,12 +1,19 @@
 from datetime import date, timedelta
+from uuid import UUID
 
 import pytest
+from fastapi.encoders import jsonable_encoder
[… 39.8KB omitted …]
Draft and approved come from version control. No status, date or progress fields in nodes.

## 7. Everything reachable and attached

Each behavior should sit in a feature (`contains`); each rule should constrain something. A node with no edges at all is an `orphan` error in `check` (except in a one-node graph). Separate small islands are reported by `ursus lint` (components).

## 8. Dependencies are real

`depends_on` expresses "cannot work or be built without", not "related to". Keep it acyclic and layered: features depend on layers, layers on foundations, never the other way round ([rules](edge-types.md#checks-on-depends_on)).

## 9. Pins track what they derive from

A node derived from an artifact or another node carries a pin; a stale or missing pin is surfaced by the checker (`--strict` for the latter).

## Checklist for a reviewer

- [ ] Every new node is needed: removing it would let an implementation diverge or a check disappear.
- [ ] Every behavior has a runnable verification that is not weak (it fails if the behavior breaks).
- [ ] No rule is stated twice; shared rules are constrainers on a grouping node. A behavior that `implements` a domain node may restate the domain invariant it makes testable (with its own verification); that is not a second statement of the rule.
- [ ] Each decision has a rationale and does not compete with another active decision that reaches the same nodes; if it does, one supersedes the other.
- [ ] `check --strict` passes.
</persisted-output>
````
</details>

**6. Bash** 
````
ursus --help; for f in $(git diff --name-only a9d39bc -- specgraph/nodes | grep -E 'behaviors|api_|data_'); do echo "=== $f"; cat $f; done
````
<details><summary>result, 26905 chars</summary>

````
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
=== specgraph/nodes/api_contracts/API-MPCOPY-UNDO.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "API-MPCOPY-UNDO",
  "type": "api_contract",
  "title": "POST /api/households/mealplans/copy/{copyId}/undo",
  "statement": "Route on the existing meal plan router (GroupMealplanController), path /copy/{copy_id}/undo, no request body. Response 200, PlanEntryCopyUndoOut (MealieOutModel, in mealie/schema/meal_plan/new_meal.py): removed (list[int], ids of the entries the undo deleted, ascending) and restored (list[PlanEntryOut], the entries brought back, as GET returns
... [24405 more characters]
````
</details>

**7. Bash** 
````
for f in specgraph/nodes/{decisions,policies,features,domains}/*.json; do echo "=== $f"; cat $f; done; echo; cat specgraph/nodes/behaviors/MPCOPY-0{1,6,9}.json
````
<details><summary>result, 22319 chars</summary>

````
=== specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DEC-MPCOPY-EVENT",
  "type": "decision",
  "title": "One bulk created event for a whole copy, none for an undo",
  "statement": "A copy that creates at least one entry publishes exactly one event of the existing type EventTypes.mealplan_entry_created, after the commit, with document_data EventMealplanBulkData (new class in event_types.py: document_type mealplan, operation create, mealplan_ids list[int] of the new entries, date = targetStartDate, end_date = last target day). The message is translation key notifications.mealplan-entries-copied, en-US value: \"{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}\". An undo publishes no event at all, neither for the entries it removes nor for those it brings back.",
  "category": "interface",
  "verification": [
    "Covered by the tests of MPCOPY-09 and MPCOPY-10."
  ],
  "metadata": {
    "rationale": "Not settled by the request; decided by the spec author. Reusing the created event type reaches the existing subscribers without a new notifier option or a migration. A separate data class follows the other bulk events, since EventMealplanData describes one entry. Passing count to the translator selects the singular or plural form. The request names no notification for undo; entries removed by replace are already silent, and announcing an undo would need new message strings.",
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
      "MPCOPY-09",
      "MPCOPY-10",
      "MPCOPY-12"
    ]
  }
}
=== specgraph/nodes/decisions/DEC-MPCOPY-MEALS.json
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DEC-MPCOPY-MEALS",
  "type": "decision",
  "title": "Meals are compared by date, list and type",
  "statement": "A meal is (date, day list or week list, entry_type). skip and replace compare a source entry's meal on its target date with the household's entries of the same meal. replace removes only meals that receive 
... [19819 more characters]
````
</details>

**8. Bash** 
````
sed -n 1,330p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 14780 chars</summary>

````
from datetime import date, timedelta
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
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter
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
    # the date filter also re
... [12280 more characters]
````
</details>

**9. Bash** 
````
sed -n 330,1200p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 2196 chars</summary>

````
<persisted-output>
Output too large (29.7KB). Full output saved to: /root/.claude/projects/-work-mealie/678cf5fe-b1a3-4e7b-bf41-4890a8e101bc/tool-results/b3obivdev.txt

Preview (first 2KB):
        (day(target, 1).isoformat(), "free"),
    ]
    assert body["skipped"] == [{"date": target.isoformat(), "entryType": "dinner"}]
    entries = get_entries(api_client, unique_user, target, day(target, 2))
    new_ids = {x["id"] for x in body["created"]}
    assert [x for x in entries if x["id"] not in new_ids] == old

    # listed by date, then by meal type in the order of the day
    target = date(2105, 6, 1)
    for offset, entry_type in [(0, "dinner"), (0, "breakfast"), (1, "dinner")]:
        create_entry(api_client, unique_user, day(target, offset), "old", entryType=entry_type)
    create_entry(api_client, unique_user, day(source, 1), "breakfast", entryType="breakfast")
    create_entry(api_client, unique_user, day(target, 1), "old", entryType="breakfast")

    body = copy_entries(api_client, unique_user, source, day(source, 1), target, "skip")

    assert body["created"] == []
    assert [(x["date"], x["entryType"]) for x in body["skipped"]] == [
        (target.isoformat(), "breakfast"),
        (target.isoformat(), "dinner"),
        (day(target, 1).isoformat(), "breakfast"),
        (day(target, 1).isoformat(), "dinner"),
    ]

    # meal types keep their declared order, which isn't the alphabetical one
    source, target = date(2105, 8, 1), date(2105, 9, 1)
    types = ["breakfast", "lunch", "dinner", "side", "snack", "drink", "dessert"]
    for entry_type in reversed(types):
        create_entry(api_client, unique_user, source, "new", entryType=entry_type)
        create_entry(api_client, unique_user, target, "old", entryType=entry_type)

    body = copy_entries(api_client, unique_user, source, source, target, "skip")

    assert [x["entryType"] for x in body["skipped"]] == types


def test_copy_mealplan_week_entries(api_client: TestClient, unique_user: TestUser):
    source = date(2106, 3, 2)
    end = day(source, 2)
    target = date(2106, 5, 4)
    create_entry(api_client, unique_user, day(source, -1), "week before", week=True)
...
</persisted-output>
````
</details>

**10. Bash** 
````
sed -n 355,600p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 11734 chars</summary>

````
    source, target = date(2105, 8, 1), date(2105, 9, 1)
    types = ["breakfast", "lunch", "dinner", "side", "snack", "drink", "dessert"]
    for entry_type in reversed(types):
        create_entry(api_client, unique_user, source, "new", entryType=entry_type)
        create_entry(api_client, unique_user, target, "old", entryType=entry_type)

    body = copy_entries(api_client, unique_user, source, source, target, "skip")

    assert [x["entryType"] for x in body["skipped"]] == types


def test_copy_mealplan_week_entries(api_client: TestClient, unique_user: TestUser):
    source = date(2106, 3, 2)
    end = day(source, 2)
    target = date(2106, 5, 4)
    create_entry(api_client, unique_user, day(source, -1), "week before", week=True)
    create_entry(api_client, unique_user, end, "week", week=True)

    created = copy_entries(api_client, unique_user, source, end, target)["created"]

    new_date = day(target, 2)
    assert [(x["title"], x["date"], x["endDate"]) for x in created] == [
        ("week", new_date.isoformat(), day(new_date, 6).isoformat())
    ]

    # the week list is appended to and ordered on its own
    create_entry(api_client, unique_user, new_date, "day 1", entryType="breakfast")
    create_entry(api_client, unique_user, new_date, "day 2", entryType="breakfast")
    appended = copy_entries(api_client, unique_user, source, end, target)["created"]
    assert [x["position"] for x in appended] == [1]

    # skip: day and week entries don't block each other
    create_entry(api_client, unique_user, source, "day source", entryType="dinner")
    create_entry(api_client, unique_user, source, "week source", week=True, entryType="dinner")
    skip_target = date(2106, 7, 6)
    create_entry(api_client, unique_user, skip_target, "old week", week=True, entryType="dinner")
    body = copy_entries(api_client, unique_user, source, source, skip_target, "skip")
    assert [x["title"] for x in body["created"]] == ["day source"]
    assert body["skipped"] == [{"date": skip_target.isoformat(), "entryType": "dinner"}]

    skip_target = date(2106, 9, 7)
    create_entry(api_client, unique_user, skip_target, "old day", entryType="dinner")
    create_entry(api_client, unique_user, skip_target, "old week lunch", week=True, entryType="lunch")
    body = copy_entries(api_client, unique_user, source, source, skip_target, "skip")
    assert [x["title"] for x in body["created"]] == ["week source"]
    assert body["skipped"] == [{"date": skip_target.isoformat(), "entry
... [9234 more characters]
````
</details>

**11. Bash** 
````
sed -n 600,880p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 13677 chars</summary>

````
        "document_type": "mealplan",
        "operation": "create",
        "mealplan_ids": [entry["id"] for entry in created],
        "date": "2114-04-01",
        "end_date": "2114-04-03",
    }
    assert committed_ids == [{entry["id"] for entry in created}]

    # nothing is created: an empty range which still clears the target days, and a fully skipped copy
    assert copy_entries(api_client, unique_user, empty, day(empty, 1), target, "replace")["created"] == []
    assert copy_entries(api_client, unique_user, source, source, day(target, 2), "skip")["created"] == []
    assert len(calls) == 1

    # a failed copy
    def fail(*_):
        raise RuntimeError("insert failed")

    event.listen(GroupMealPlan, "before_insert", fail)
    try:
        response = api_client.post(
            api_routes.households_mealplans_copy,
            headers=unique_user.token,
            json={
                "startDate": source.isoformat(),
                "endDate": source.isoformat(),
                "targetStartDate": target.isoformat(),
            },
        )
    finally:
        event.remove(GroupMealPlan, "before_insert", fail)

    assert response.status_code >= 400
    assert len(calls) == 1

    # a single entry; the dates cover the whole range, not only the days which got an entry
    copy_entries(api_client, unique_user, day(source, 2), day(source, 4), empty)
    assert len(calls) == 2
    assert calls[1]["message"] == "1 meal plan entry copied for 2114-08-01 to 2114-08-03"


def test_copy_mealplan_record_survives_backup_conversion(api_client: TestClient, unique_user: TestUser):
    source, target = date(2115, 3, 1), date(2115, 4, 1)
    create_entry(api_client, unique_user, source, "new")
    create_entry(api_client, unique_user, target, "old")
    copy_id = copy_entries(api_client, unique_user, source, source, target, "replace")["copyId"]
    undo_ok(api_client, unique_user, copy_id)

    with session_context() as session:
        stmt = select(GroupMealPlanCopy.__table__).where(GroupMealPlanCopy.id == UUID(copy_id))
        row = jsonable_encoder(dict(session.execute(stmt).mappings().one()))

    snapshot = row["snapshot"]
    converted = AlchemyExporter(get_app_settings().DB_URL).convert_types(dict(row))

    assert converted["snapshot"] == snapshot
    assert '"removed":[{' in snapshot
    assert converted["undone_at"].year == get_utc_now().year


def test_copy_mealplan_undo_removes_copies(
    api_client: TestClient, unique_user: TestUser, monke
... [11177 more characters]
````
</details>

**12. Bash** 
````
sed -n 880,1200p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 3844 chars</summary>

````
    other_household = refused(h2_user, copy_id, 404)
    refused(g2_user, copy_id, 404)
    assert refused(unprivileged_user, "00000000-0000-4000-8000-000000000000", 404) == other_household
    refused(unprivileged_user, "abc", 404)

    set_household(unprivileged_user, h2_user.household_id)
    try:
        # the maker's entries moved with them, the household's plan did not otherwise change
        before = get_entries(api_client, unique_user, source, target)
        refused(unprivileged_user, copy_id, 404)
    finally:
        set_household(unprivileged_user, unique_user.household_id)

    undo_ok(api_client, unprivileged_user, copy_id)


def test_copy_mealplan_undo_only_once(api_client: TestClient, unique_user: TestUser):
    source, target = date(2121, 3, 1), date(2121, 4, 1)
    create_entry(api_client, unique_user, source, "new")
    create_entry(api_client, unique_user, target, "old")
    copy_id = copy_entries(api_client, unique_user, source, source, target, "replace")["copyId"]
    undo_ok(api_client, unique_user, copy_id)
    before = get_entries(api_client, unique_user, source, target)

    assert undo_copy(api_client, unique_user, copy_id).status_code == 409
    age_record(copy_id, timedelta(days=2))
    assert undo_copy(api_client, unique_user, copy_id).status_code == 409
    assert get_entries(api_client, unique_user, source, target) == before

    # another request marks the record between this one reading and marking it
    copy_id = copy_entries(api_client, unique_user, source, source, target, "replace")["copyId"]
    before = get_entries(api_client, unique_user, source, target)
    marked = []

    def mark_elsewhere(state):
        if state.is_update and state.bind_mapper.class_ is GroupMealPlanCopy:
            with session_context() as session:
                session.get(GroupMealPlanCopy, UUID(copy_id)).undone_at = get_utc_now()
                session.commit()
            marked.append(True)

    event.listen(Session, "do_orm_execute", mark_elsewhere)
    try:
        response = undo_copy(api_client, unique_user, copy_id)
    finally:
        event.remove(Session, "do_orm_execute", mark_elsewhere)

    assert marked
    assert response.status_code == 409
    assert get_entries(api_client, unique_user, source, target) == before


def test_copy_mealplan_undo_expires(api_client: TestClient, unique_user: TestUser):
    source, target = date(2122, 3, 1), date(2122, 4, 1)
    create_entry(api_client, unique_user, source, "new")
    copy_i
... [1344 more characters]
````
</details>

**13. Bash** 
````
ursus check --strict; ursus lint; ursus sync --help; sed -n 280,300p mealie/routes/households/controller_mealplan.py; cat mealie/repos/repository_meals.py | sed -n 80,215p; uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests -q -n 3 2>&1 | tail -15; git status --short
````
<details><summary>result, 9355 chars</summary>

````
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 29 node(s))
Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer

Usage: ursus sync [OPTIONS] --code <CODE> [RANGE]

Arguments:
  [RANGE]  Commits to check (a git range); default: the last commit. Ignored with `--staged`

Options:
      --code <CODE>       Repo-relative path prefix whose change needs a spec change (repeatable)
  -g, --graph <GRAPH>     Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --staged <MSGFILE>  Check the staged changes against this commit message file instead of commits (a `commit-msg` hook)
  -h, --help              Print help

        return result

    @router.post("/copy/{copy_id}/undo", response_model=PlanEntryCopyUndoOut)
    def undo_copy(self, copy_id: str):
        """
        Takes a copy back, for the user who made it and for 24 hours: removes the entries it created which
        nobody has changed, and brings back the ones it replaced.
        """
        try:
            parsed_id = UUID(copy_id)
        except ValueError:
            raise not_found() from None

        # an undo publishes no events, neither for removed nor for restored entries
        try:
            return self.repo.undo_copy(parsed_id, user_id=self.user.id)
        except MealPlanCopyNotFound:
            raise not_found() from None
        except MealPlanCopyNotOwned:
            raise forbidden() from None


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
    
... [6855 more characters]
````
</details>

Running the relevant tests now, after reading the graph, diff and test file. Next come the before/after check and mutation checks on each node's stated properties.


**14. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests -q -n 3 -p no:cacheprovider > /tmp/base.log 2>&1; echo rc=$?; grep -E 'passed|failed|FAILED' /tmp/base.log | tail -15; git status --short
ursus sync --code mealie a9d39bc..HEAD; echo $?
ursus affected DOM-MEALPLAN | head -40; for n in MPCOPY-02 MPCOPY-01 DEC-MPCOPY-MEALS MPCOPY-10 MPCOPY-12; do echo "== $n"; ursus affected $n; done; grep -rnE 'DEC-MPCOPY-SLOTS|skippedDays|skipped_days' --include=* -I . --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.venv | cut -c1-200
````
<details><summary>result, 5419 chars</summary>

````
rc=0
ok: 0 of 2 change(s) break the spec/code rule
0
constrained	MPCOPY	0	Copy a stretch of the meal plan
constrained	POL-MPCOPY	0	Copy stays inside the existing meal plan conventions
constrained	API-MPCOPY	0	POST /api/households/mealplans/copy
constrained	DEC-MPCOPY-TX	0	Copy and undo: one snapshot, one transaction, ORM writes
constrained	MPCOPY-01	0	Copy shifts every entry and keeps its content
constrained	MPCOPY-02	0	Copies keep their source order and go after the entries that stay
constrained	MPCOPY-03	0	Mode replace removes only the meals the copy brings
constrained	MPCOPY-04	0	Mode skip leaves out the meals the target already has
constrained	MPCOPY-05	0	Week entries are copied as week entries
constrained	MPCOPY-06	0	Invalid copy ranges are rejected
constrained	MPCOPY-07	0	Overlapping ranges copy the plan as it was before
constrained	MPCOPY-08	0	A failed copy changes nothing
constrained	DEC-MPCOPY-EVENT	0	One bulk created event for a whole copy, none for an undo
constrained	MPCOPY-09	0	One notification for the whole copy
constrained	DEC-MPCOPY-MEALS	0	Meals are compared by date, list and type
constrained	API-MPCOPY-UNDO	0	POST /api/households/mealplans/copy/{copyId}/undo
constrained	DM-MPCOPY	0	Copy record: table group_meal_plan_copies
constrained	DEC-MPCOPY-UNDO-MATCH	0	What counts as a copied entry that someone changed
constrained	DEC-MPCOPY-UNDO-RESTORE	0	How replaced entries come back
constrained	DEC-MPCOPY-UNDO-STATUS	0	Who gets which status from undo
constrained	MPCOPY-10	0	Undo removes the entries the copy created
constrained	MPCOPY-11	0	Undo keeps copied entries that someone changed
constrained	MPCOPY-12	0	Undo brings back what replace removed
constrained	MPCOPY-13	0	Only the maker can undo a copy
constrained	MPCOPY-14	0	A copy can be undone only once
constrained	MPCOPY-15	0	A copy can be undone for 24 hours
constrained	MPCOPY-16	0	A failed undo changes nothing
implementers	API-MPCOPY	1	POST /api/households/mealplans/copy
implementers	API-MPCOPY-UNDO	1	POST /api/households/mealplans/copy/{copyId}/undo
implementers	MPCOPY-01	2	Copy shifts every entry and keeps its content
implementers	MPCOPY-03	2	Mode replace removes only the meals the copy brings
implementers	MPCOPY-04	2	Mode skip leaves out the meals the target already has
implementers	MPCOPY-10	2	Undo removes the entries the copy created
implementers	MPCOPY-11	2	Undo keeps copied entries that someone changed
implementers	MPCOPY-12	2	Undo brings back what replace removed
implementers	MPCOPY-1
... [2919 more characters]
````
</details>

**15. Bash** 
````
sed -n 45,80p mealie/db/models/household/mealplan.py; cat mealie/db/models/_model_base.py | sed -n 1,90p; cat mealie/db/models/_model_utils/datetime.py; sed -n 60,135p mealie/schema/meal_plan/new_meal.py; grep -n 'def test_every_datetime' -A30 -r tests/unit_tests/services_tests/backup_v2_tests
````
<details><summary>result, 9937 chars</summary>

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

import string
from datetime import datetime

from sqlalchemy import Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, declared_attr, mapped_column, synonym
from text_unidecode import unidecode

from ._filterable_column import FilterableColumn
from ._model_utils.datetime import NaiveDateTime, get_utc_now

# Punctuation characters replaced with spaces during text normalization.
# Mirrors SearchFilter in query_search.py: string.punctuation minus apostrophe and
# double-quote, which are reserved for quoted literal sea
... [7437 more characters]
````
</details>

**16. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/mutate.py <<'EOF'
import subprocess, sys, pathlib, re
R = "mealie/repos/repository_meals.py"
C = "mealie/routes/households/controller_mealplan.py"
T = "tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
def t(*n): return [f"{T}::test_copy_mealplan_{x}" for x in n]
M = []
def m(name, tests, old, new, file=R): M.append((name, file, old, new, tests))
o2 = ["keeps_manual_order", "appends_after_position_gap"]
m("02 count not max", t(*o2), "next_positions[key] = entry.position + 1", "next_positions[key] = len(earlier) + 1")
m("02 replaced entries count", t(*o2), "                    self.session.delete(entry)\n                else:\n", "                    self.session.delete(entry)\n                    next_positions[key] = entry.position + 1\n                else:\n")
m("03 ignore type", t("replace"), "data.mode is PlanEntryCopyMode.replace and _meal(entry) in copied_meals", "data.mode is PlanEntryCopyMode.replace and key in {(d, w) for d, w, _ in copied_meals}")
m("03 remove all targets", t("replace"), "data.mode is PlanEntryCopyMode.replace and _meal(entry) in copied_meals", "data.mode is PlanEntryCopyMode.replace")
m("04 list meals without source", t("skip"), "left_out = copied_meals & {_meal(x) for x in targets}", "left_out = {_meal(x) for x in targets}")
m("05 day/week not separate", t("week_entries"), "return (entry.date, entry.end_date is not None, entry.entry_type)", "return (entry.date, False, entry.entry_type)")
m("05 week positions shared", t("week_entries"), "position = next_positions.get((new_date, is_week), 0)\n                next_positions[(new_date, is_week)]", "position = next_positions.get((new_date, False), 0)\n                next_positions[(new_date, False)]")
m("08 early commit", t("is_atomic"), "            created = self._reload(copies)\n", "            self.session.commit()\n            created = self._reload(copies)\n")
m("API skipped alphabetical", t("skip"), "type_order.index(x[1])", "x[1].value")
m("API skipped not deduped", t("week_entries"), "{(day, PlanEntryType(entry_type)) for day, _, entry_type in left_out}", "[(day, PlanEntryType(entry_type)) for day, _, entry_type in left_out]")
m("API order week first", t("contract"), "key=lambda x: (x.date, x.end_date is not None, x.position))\n        return", "key=lambda x: (x.date, x.end_date is None, x.position))\n        return")
m("10 removed descending", t("undo_removes_copies"), "removed_ids = sorted(x.id for x in unchanged)", "removed_ids = sorted((x.id for x in unchanged), reverse=True)")
cmp_old = "if _CopiedEntry.model_validate(x) == written[x.id]]"
for f in ["end_date", "entry_type", "text", "recipe_id", "user_id", "group_id", "title", "recipe_scale", "created_at"]:
    m(f"11 ignore {f}", t("undo_removes_copies", "undo_keeps_changed", "undo_restores_replaced"), cmp_old, f"if _CopiedEntry.model_validate(x).model_dump(exclude={{'{f}'}}) == written[x.id].model_dump(exclude={{'{f}'}})]")
u = t("undo_
... [5340 more characters]
````
<details><summary>result, 2347 chars</summary>

````
440:    def _get_entries_starting_between(self, first: date, last: date) -> list[GroupMealPlan]:
441-        """The household's day and week entries dated `first` through `last`, each list in its own order"""
442-        stmt = (
443-            select(GroupMealPlan)
444-            .where(
445-                GroupMealPlan.date >= first,
446-                GroupMealPlan.date <= last,
447-                GroupMealPlan.household_id == self.household_id,
448-            )
449-            .order_by(GroupMealPlan.date, GroupMealPlan.position, GroupMealPlan.id)
450-        )
451-        return list(self.session.scalars(stmt).all())
452-
453-    def get_today(self, tz=UTC) -> list[PlanEntryOut]:
454-        if not self.household_id:
455-            raise Exception("household_id not set")
456-
02 count not max: killed rc=1 | E       assert 1 == (1 + 1) / FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_appends_after_position_gap
02 replaced entries count: killed rc=1 | E       assert [1] == [0] / E         
03 ignore type: killed rc=1 | E       AssertionError: assert ['new dinner'] == ['breakfast',... 'new dinner'] / E         
03 remove all targets: killed rc=1 | E       AssertionError: assert [{'date': '21...'after', ...}] == [{'date': '21...'after', ...}] / E         
04 list meals without source: killed rc=1 | E       AssertionError: assert [{'date': '21...e': 'dinner'}] == [{'date': '21...e': 'dinner'}] / E         
05 day/week not separate: killed rc=1 | E       AssertionError: assert ['week source'] == ['day source'] / E         
05 week positions shared: killed rc=1 | E       assert [2] == [1] / E         
08 early commit: killed rc=1 | E       AssertionError: assert [{'date': '21...urce 2', ...}] == [{'date': '21...'old 2', ...}] / E         
API skipped alphabetical: killed rc=1 | E       AssertionError: assert ['breakfast',..., 'side', ...] == ['breakfast',... 'drink', ...] / E         
API skipped not deduped: killed rc=1 | E       AssertionError: assert [{'date': '21...e': 'dinner'}] == [{'date': '21...e': 'dinner'}] / E         
API order week first: killed rc=1 | E       AssertionError: assert [('2101-05-01..., 'next day')] == [('2101-05-01..., 'next day')] / E         
10 removed descending: killed rc=1 | E       assert [7, 6, 5] == [5, 6, 7] / E
````
</details>

**17. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("/work/handoff/mutate.py");s=p.read_text()
s=s.replace('m("POL copy reads other households", pol, "                GroupMealPlan.date >= first,", "                GroupMealPlan.date >= first,") ','m("POL copy reads other households", pol, "                GroupMealPlan.date <= last,\\n                GroupMealPlan.household_id == self.household_id,\\n", "                GroupMealPlan.date <= last,\\n")')
p.write_text(s)
EOF
(PYTHONDONTWRITEBYTECODE=1 timeout 595 python3 /work/handoff/mutate.py 11 12 > /work/handoff/mut2.log 2>&1); cat /work/handoff/mut2.log; git status --short
````

**18. Bash** 
````
(PYTHONDONTWRITEBYTECODE=1 timeout 595 python3 /work/handoff/mutate.py 13 STATUS 14 15 16 POL EVENT DM > /work/handoff/mut3.log 2>&1); cat /work/handoff/mut3.log; git status --short
````
<details><summary>result, 1187 chars</summary>

````
11 ignore end_date: SURVIVED | 
11 ignore entry_type: SURVIVED | 
11 ignore text: SURVIVED | 
11 ignore recipe_id: SURVIVED | 
11 ignore user_id: SURVIVED | 
11 ignore group_id: SURVIVED | 
11 ignore title: killed rc=1 | E       assert [17, 20, 21, 22] == [20, 21, 22] / E         
11 ignore recipe_scale: killed rc=1 | E       assert [18, 20, 21, 22] == [20, 21, 22] / E         
11 ignore created_at: killed rc=1 | E       assert [20, 21, 22, 24] == [20, 21, 22] / E         
12 farthest predecessor: killed rc=1 | E       AssertionError: assert ['breakfast',...a', 'dessert'] == ['breakfast',...b', 'dessert'] / E         
12 fallback end: SURVIVED | 
12 new id changes key: killed rc=1 | E       AssertionError: assert ['old b', 'old a'] == ['old a', 'old b'] / E         
12 predecessor by id only: SURVIVED | 
12 drop update_at: killed rc=1 | E       AssertionError: assert {3: {'date': ...t', ...}, ...} == {3: {'date': ...t', ...}, ...} / E         
12 no recipe check: killed rc=1 | E       AssertionError: assert ['kept', 'no recipe'] == ['kept'] / E         
12 no household check for owner: killed rc=1 | E       AssertionError: assert ['kept', 'owner moved'] == ['kept'] / E
````
</details>
<details><summary>result, 1688 chars</summary>

````
13 no household check: killed rc=1 | E       AssertionError: {"detail":"Forbidden"} / E       assert 403 == 404
13 no maker check: killed rc=1 | E       AssertionError: {"removed":[3],"restored":[{"date":"2120-04-01","endDate":null,"entryType":"breakfast","title":"old","text":"","recipeId":null,"recipeScale":1.0,"id":2,"groupId":"1eca0b7e-2ba9-4a53-907c-778376f2b
STATUS state before maker: SURVIVED | 
STATUS expiry before maker: killed rc=1 | E       AssertionError: assert 410 == 409 / E        +  where 410 = <Response [410 Gone]>.status_code
14 unconditional update: killed rc=1 | E       assert 200 == 409 / E        +  where 200 = <Response [200 OK]>.status_code
15 23h: killed rc=1 | E       AssertionError: {"detail":"This copy can no longer be undone."} / E       assert 410 == 200
15 25h: killed rc=1 | E       AssertionError: assert 200 == 410 / E        +  where 200 = <Response [200 OK]>.status_code
16 commit after mark: killed rc=1 | E       AssertionError: {"detail":"This copy has already been undone."} / E       assert 409 == 200
POL copy reads other households: killed rc=1 | E       AssertionError: assert ['mine', 'the... source week'] == ['mine'] / E         
POL undo list other households: SURVIVED | 
EVENT undo of replace dispatches for restored: killed rc=1 | E       AssertionError: {"detail":{"message":"An unexpected error occurred","error":true,"exception":"'NoneType' object has no attribute 'name'"}} / E       assert 400 == 200
DM undone_at not datetime: killed rc=1 | E       AssertionError: datetime columns missing from AlchemyExporter.look_for_datetime: ['undone_at']. Add them, or they will restore as strings. / E       assert not {'undone_at'}
````
</details>

**19. Bash** 
````
grep -n 'publish_event' -B3 -A8 mealie/routes/households/controller_mealplan.py | sed -n '/def copy/,+40p' | head -50; grep -n 'def copy' -A30 mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 1511 chars</summary>

````
250:    def copy_entries(self, data: PlanEntryCopyCreate):
251-        """
252-        Copies the days `startDate` through `endDate` of the household's meal plan so that the first day lands on
253-        `targetStartDate`. `mode` decides what happens to entries already on the target days.
254-        """
255-        try:
256-            result = self.repo.copy(data, user_id=self.user.id)
257-        except Exception as ex:
258-            self.mixins.handle_exception(ex)
259-
260-        # one event for the whole copy; entries removed by `replace` aren't announced
261-        if result.created:
262-            target_end_date = data.target_start_date + (data.end_date - data.start_date)
263-            self.publish_event(
264-                event_type=EventTypes.mealplan_entry_created,
265-                document_data=EventMealplanBulkData(
266-                    operation=EventOperation.create,
267-                    mealplan_ids=[entry.id for entry in result.created],
268-                    date=data.target_start_date,
269-                    end_date=target_end_date,
270-                ),
271-                group_id=self.group_id,
272-                household_id=self.household_id,
273-                message=self.t(
274-                    "notifications.mealplan-entries-copied",
275-                    count=len(result.created),
276-                    date=data.target_start_date,
277-                    end_date=target_end_date,
278-                ),
279-            )
280-
````
</details>

**20. Bash** 
````
cat > /work/handoff/mutate2.py <<'EOF'
exec(open("/work/handoff/mutate.py").read().split("only = sys.argv")[0])
M.clear()
m("EVENT dispatch for restored", t("undo_removes_copies","undo_keeps_changed","undo_restores_replaced","undo_permissions","undo_only_once","undo_expires","undo_is_atomic","sends_one_notification"),
  "            return self.repo.undo_copy(parsed_id, user_id=self.user.id)\n",
  """            out = self.repo.undo_copy(parsed_id, user_id=self.user.id)
            if out.restored:
                self.publish_event(event_type=EventTypes.mealplan_entry_created, document_data=EventMealplanBulkData(operation=EventOperation.create, mealplan_ids=[x.id for x in out.restored], date=out.restored[0].date, end_date=out.restored[0].date), group_id=self.group_id, household_id=self.household_id, message="x")
            return out
""", C)
m("02 source order by id", t("keeps_manual_order","appends_after_position_gap"), ".order_by(GroupMealPlan.date, GroupMealPlan.position, GroupMealPlan.id)", ".order_by(GroupMealPlan.date, GroupMealPlan.id)")
m("UNDO restored order ignores date", t("undo_removes_copies","undo_restores_replaced"), "loaded = sorted(self.session.scalars(stmt), key=lambda x: (x.date, x.end_date is not None, x.position))", "loaded = sorted(self.session.scalars(stmt), key=lambda x: (x.end_date is not None, x.position) if x.title.startswith(('dinner','old')) else (x.date, x.end_date is not None, x.position))")
m("UNDO restored unsorted", t("undo_restores_replaced"), "restored=self._reload(restored))", "restored=[self.schema.model_validate(x) for x in restored])")
only=[]
exec("for name, file, old, new, tests in M:" + open("/work/handoff/mutate.py").read().split("for name, file, old, new, tests in M:")[1])
EOF
(PYTHONDONTWRITEBYTECODE=1 timeout 590 python3 /work/handoff/mutate2.py > /work/handoff/mut4.log 2>&1); cat /work/handoff/mut4.log; git status --short
cat > /tmp/alem.py <<'EOF'
from alembic.autogenerate import compare_metadata
from alembic.runtime.migration import MigrationContext
from mealie.db.db_setup import engine
from mealie.db.models._model_base import SqlAlchemyBase
import mealie.db.models._all_models  # noqa
with engine.connect() as c:
    for d in compare_metadata(MigrationContext.configure(c), SqlAlchemyBase.metadata):
        if "meal_plan_cop" in str(d): print(d)
    print("done")
EOF
ls mealie/db/models/_all_models.py
````
<details><summary>result, 411 chars</summary>

````
EVENT dispatch for restored: SURVIVED | 
02 source order by id: killed rc=1 | E       AssertionError: assert ['old lunch',...st', 'dinner'] == ['old lunch',..., 'breakfast'] / E         
UNDO restored order ignores date: SURVIVED | 
UNDO restored unsorted: killed rc=1 | E       AssertionError: assert ['old week', ...', 'dinner b'] == ['dinner a', ...', 'old week'] / E         
mealie/db/models/_all_models.py
````
</details>

Almost done: most mutations are killed. I'm checking a few surviving ones and confirming the migration matches the model.


**21. Bash** 
````
cat > /work/handoff/mutate3.py <<'EOF'
exec(open("/work/handoff/mutate.py").read().split("only = sys.argv")[0])
M.clear()
m("UNDO restored week-first across dates", t("undo_removes_copies","undo_restores_replaced"), "restored=self._reload(restored))", "restored=sorted(self._reload(restored), key=lambda x: (x.end_date is not None, x.date, x.position)))")
only=[]
exec("for name, file, old, new, tests in M:" + open("/work/handoff/mutate.py").read().split("for name, file, old, new, tests in M:")[1])
EOF
PYTHONDONTWRITEBYTECODE=1 timeout 300 python3 /work/handoff/mutate3.py
grep -n 'DB_URL\|TESTING\|DATA_DIR' tests/conftest.py mealie/core/config.py | head; D=$(mktemp -d); cp /tmp/alem.py $D/; TESTING=true DATA_DIR=$D PRODUCTION=false PYTHONPATH=$PWD PYTHONDONTWRITEBYTECODE=1 uv run --frozen python -c "
from mealie.db import init_db; init_db.main()
exec(open('$D/alem.py').read())
" 2>&1 | grep -v INFO | tail -8; git status --short --ignored | grep -v __pycache__ | head
````
<details><summary>result, 1257 chars</summary>

````
UNDO restored week-first across dates: SURVIVED | 
tests/conftest.py:26:mp.setenv("TESTING", "True")
tests/conftest.py:29:    mp.setenv("DATA_DIR", f"tests/.temp/{_WORKER_ID}")
mealie/core/config.py:20:TESTING = os.getenv("TESTING", "False").lower() in ["true", "1"]
mealie/core/config.py:21:DATA_DIR = os.getenv("DATA_DIR")
mealie/core/config.py:25:    global PRODUCTION, TESTING, BASE_DIR, DATA_DIR
mealie/core/config.py:27:    if TESTING:
mealie/core/config.py:28:        return BASE_DIR.joinpath(DATA_DIR if DATA_DIR else "tests/.temp")
mealie/core/config.py:31:        return Path(DATA_DIR if DATA_DIR else "/app/data")
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[WARNING|settings|L110] 2026-12-22T20:10:19: Secrets directory '/run/secrets' does not exist
[WARNING|settings|L110] 2026-12-22T20:10:21: Secrets directory '/run/secrets' does not exist
[WARNING|settings|L110] 2026-12-22T20:10:22: Secrets directory '/run/secrets' does not exist
done
!! .claude/skills/ursus-audit/
!! .claude/skills/ursus-author/
!! .claude/skills/ursus-coherence/
!! .claude/skills/ursus-implement/
!! .claude/skills/ursus-review/
!! .pytest_cache/
!! .venv/
!! mealie.egg-info/
````
</details>

Checking MPCOPY-07, the one changed node I haven't mutated yet.


**22. Bash** 
````
cat > /work/handoff/mutate4.py <<'EOF'
exec(open("/work/handoff/mutate.py").read().split("only = sys.argv")[0])
M.clear()
ov = t("overlapping_ranges","onto_itself")
m("07 skip ignores source entries on target", ov, "left_out = copied_meals & {_meal(x) for x in targets}", "left_out = copied_meals & {_meal(x) for x in targets if x not in sources}")
m("07 replaced source not copied", ov, "            copies: list[GroupMealPlan] = []\n", "            if data.mode is PlanEntryCopyMode.replace:\n                sources = [x for x in sources if x not in targets]\n            copies: list[GroupMealPlan] = []\n")
only=[]
exec("for name, file, old, new, tests in M:" + open("/work/handoff/mutate.py").read().split("for name, file, old, new, tests in M:")[1])
EOF
PYTHONDONTWRITEBYTECODE=1 timeout 300 python3 /work/handoff/mutate4.py; git status --short; ls -ld --time-style=+%T .pytest_cache mealie.egg-info tests/.temp; date +%T; rm /work/handoff/mutate*.py /work/handoff/mut*.log; grep -n 'return\|commit' mealie/repos/repository_meals.py | sed -n '/./p' | grep commit; grep -n 'nothing is created\|even if replace removed' tests/integration_tests/user_household_tests/test_group_mealplan_copy.py specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json; grep -n 'index_by_key\|                0,\|raise MealPlanCopyNotOwned\|GroupMealPlan.household_id == self.household_id\|cmp\|== written\|out = \|publish' mealie/repos/repository_meals.py
````
<details><summary>result, 2303 chars</summary>

````
07 skip ignores source entries on target: killed rc=1 | E       AssertionError: assert [['t1'], ['t2...'t2'], ['t3']] == [['t1'], ['t2...'t3'], ['t3']] / E         
07 replaced source not copied: killed rc=1 | E       AssertionError: assert [['t1'], ['t1'], [], []] == [['t1'], ['t1...'t2'], ['t3']] / E         
ls: cannot access 'tests/.temp': No such file or directory
drwxr-xr-x 3 root root 4096 19:57:52 .pytest_cache
drwxr-xr-x 2 root root 4096 19:56:49 mealie.egg-info
20:11:04
196:            self.session.commit()
206:        whole copy, including the record needed to undo it, is committed at once.
267:            # build the response before committing, so a failure here also leaves the plan unchanged
294:            self.session.commit()
303:        Removes the unchanged entries a copy created and brings back the ones it replaced, all in one commit.
337:            self.session.commit()
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:608:    # nothing is created: an empty range which still clears the target days, and a fully skipped copy
specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json:21:    "Do not publish mealplan_entry_deleted or any per-entry event for entries that replace removes. A copy that creates nothing publishes nothing, even if replace removed entries."
121:                GroupMealPlan.household_id == self.household_id,
149:                GroupMealPlan.household_id == self.household_id,
178:                    GroupMealPlan.household_id == self.household_id,
220:                left_out = copied_meals & {_meal(x) for x in targets}
315:                raise MealPlanCopyNotOwned
350:                GroupMealPlan.household_id == self.household_id,
354:        unchanged = [x for x in entries if _CopiedEntry.model_validate(x) == written[x.id]]
383:            index_by_key = {entry_key: i for i, (entry_key, _) in enumerate(entries)}
385:                (index_by_key[x] + 1 for x in reversed(former.predecessors) if x in index_by_key),
386:                0,
426:                GroupMealPlan.household_id == self.household_id,
447:                GroupMealPlan.household_id == self.household_id,
463:                GroupMealPlan.household_id == self.household_id,
480:                GroupMealPlan.household_id == self.household_id,
````
</details>

**23. Bash** 
````
stat -c '%n birth=%w' .pytest_cache mealie.egg-info .venv; grep -n 'COPY_UNDO_PERIOD = \|GroupMealPlan.household_id == self.household_id,\|def _get_list\|def undo_copy\|record.undone_at is not None\|restored=self._reload\|unchanged = \|(index_by_key\|                0,' mealie/repos/repository_meals.py; grep -n 'return self.repo.undo_copy' mealie/routes/households/controller_mealplan.py; grep -n 'def test_copy_mealplan_undo\|def test_copy_mealplan_sends\|def _get_list' tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 1933 chars</summary>

````
.pytest_cache birth=2026-12-22 19:57:52.146346667 +0000
mealie.egg-info birth=2026-12-22 19:56:49.688529333 +0000
.venv birth=2026-12-22 19:56:48.610349520 +0000
33:COPY_UNDO_PERIOD = timedelta(hours=24)
121:                GroupMealPlan.household_id == self.household_id,
149:                GroupMealPlan.household_id == self.household_id,
178:                    GroupMealPlan.household_id == self.household_id,
301:    def undo_copy(self, copy_id: UUID4, user_id: UUID4) -> PlanEntryCopyUndoOut:
316:            if record.undone_at is not None:
335:            result = PlanEntryCopyUndoOut(removed=removed_ids, restored=self._reload(restored))
350:                GroupMealPlan.household_id == self.household_id,
354:        unchanged = [x for x in entries if _CopiedEntry.model_validate(x) == written[x.id]]
385:                (index_by_key[x] + 1 for x in reversed(former.predecessors) if x in index_by_key),
386:                0,
419:    def _get_list(self, date_value: date, is_week: bool) -> list[GroupMealPlan]:
426:                GroupMealPlan.household_id == self.household_id,
447:                GroupMealPlan.household_id == self.household_id,
463:                GroupMealPlan.household_id == self.household_id,
480:                GroupMealPlan.household_id == self.household_id,
296:            return self.repo.undo_copy(parsed_id, user_id=self.user.id)
568:def test_copy_mealplan_sends_one_notification(
659:def test_copy_mealplan_undo_removes_copies(
689:def test_copy_mealplan_undo_keeps_changed(api_client: TestClient, unique_user: TestUser):
731:def test_copy_mealplan_undo_restores_replaced(
858:def test_copy_mealplan_undo_permissions(
896:def test_copy_mealplan_undo_only_once(api_client: TestClient, unique_user: TestUser):
932:def test_copy_mealplan_undo_expires(api_client: TestClient, unique_user: TestUser):
946:def test_copy_mealplan_undo_is_atomic(api_client: TestClient, unique_user: TestUser):
````
</details>

**24. Bash** 
````
rm -rf .pytest_cache && cat > /work/handoff/worklog.md <<'EOF'
# Work log: coherence review of a9d39bc..HEAD

- **Before/after check (skill step 3), minor.** Tried to plan reverting the sources and keeping the new tests. All nodes' tests share one module, which imports the new `GroupMealPlanCopy` at the top, so a revert gives an import error for every node, including the changed ones (MPCOPY-02..05, 07, 08). Wanted: advice for this case. Did mutation checks only.
- **Mutation check cost, minor.** "For each property the node states" meant about 45 mutants here. Neither the skill nor `ursus` helps run them. Wrote a throwaway script (removed afterwards).
- **Prose verification on decisions, minor.** Decisions say "Covered by the tests of MPCOPY-..". Step 3 says to judge "what it runs", but nothing runs. Judged each decision's statement against the tests of the nodes it names.
- **`ursus affected` with no result, minor.** For MPCOPY-02 it prints nothing at all, which looks like a failed call. Wanted a "nothing affected" line.
EOF
git status --short; git diff --stat
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**Verdict: incoherent.** I found no place where the code contradicts a node. The verdict is because several properties the graph states can break while their tests still pass, and one decision has a clause that is now out of date.

Scope is `a9d39bc..HEAD` (`92b9b54` spec, `ae7aca7` code), covering the changed `MPCOPY*` nodes, their `DEC-`, `API-`, `DM-` and `POL-` nodes, and `DOM-MEALPLAN`.

| # | Node | Kind | Where | Evidence |
|---|---|---|---|---|
| 1 | `MPCOPY-11`, `DEC-MPCOPY-UNDO-MATCH` | weak-verification | `repository_meals.py:354`; test at `test_group_mealplan_copy.py:689` | Undo still passed its tests when the comparison ignored `end_date`, `entry_type`, `text`, `recipe_id`, `user_id` or `group_id` (one at a time). An edit to text, type, recipe or day/week could then be deleted by undo without any test failing. |
| 2 | `POL-MPCOPY` | weak-verification | `repository_meals.py:426` | With the household filter removed from `_get_list`, the household-scope test and the undo tests passed. Undo would then renumber other households' entries. The node's test covers copy only. |
| 3 | `MPCOPY-12`, `DEC-MPCOPY-UNDO-RESTORE` | weak-verification | `repository_meals.py:386` | "Or first if there is none": restoring at the end of the list instead passed. |
| 4 | `MPCOPY-12`, `DEC-MPCOPY-UNDO-RESTORE` | weak-verification | `repository_meals.py:383-385` | "Matched by id and `created_at`": matching by id alone passed. |
| 5 | `DEC-MPCOPY-UNDO-STATUS` | weak-verification | `repository_meals.py:313-316` | 403 comes before 409: swapping the two checks passed. No test has another member undo an already undone copy. |
| 6 | `DEC-MPCOPY-EVENT`, `MPCOPY-10` | weak-verification | `controller_mealplan.py:296` | "No event for restored entries": publishing one when `restored` is non-empty passed. Events are only recorded for an undo that restores nothing. |
| 7 | `API-MPCOPY-UNDO` | weak-verification | `repository_meals.py:335` | `restored` is ordered by date first: putting all day entries before week entries across dates passed. The restore test uses one date. |
| 8 | `DEC-MPCOPY-EVENT` | stale-node | `DEC-MPCOPY-EVENT.json:21`; test comment at line 608 | The node says a copy that creates nothing publishes nothing "even if replace removed entries". Under `DEC-MPCOPY-MEALS` and `MPCOPY-03`, such a copy can no longer remove anything. The test comment "an empty range which still clears the target days" is also wrong now. |

**Suggested fixes**
- **Rows 1–7:** add one test case for each gap. `user_id` and `group_id` in row 1 matter less, since I don't expect users to change them in normal use.
- **Row 8:** drop "even if replace removed entries" and correct the test comment.

**What passed**
- The copy, meal plan, event bus, Alembic and backup tests pass on the unchanged code.
- `ursus check --strict`, `ursus lint` and `ursus sync --code mealie a9d39bc..HEAD` are clean.
- The other mutations I ran on copy order, replace and skip, week entries, overlapping ranges, atomicity, permissions, the single-undo rule and the 24-hour limit made the tests fail.
- The new table showed no difference between the model and the migrated SQLite database.
- I found no leftover references to `skippedDays` outside the graph's own "it is removed" text.

**Not checked**
- **Before/after check:** reverting the source makes the shared test module fail on import, which shows nothing, so I relied on mutations.
- **PostgreSQL:** not tested, although `DM-MPCOPY` names it.
- **Rest of the test suite:** not run.
- **TypeScript types:** not regenerated, which `POL-MPCOPY` allows without frontend dependencies and the commit message says.

I restored every temporary edit and `git status` is clean. I removed the `.pytest_cache` my first run created; the ignored `.venv` and `mealie.egg-info`, which also date from that run, are still there. The work log is in `/work/handoff/worklog.md`.
