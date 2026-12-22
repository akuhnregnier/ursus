# 1 / eval


**1. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; ls -R . | head -60; cat /home/user/ursus/experiments/xrepo/cases/api-complex-change/request.md /home/user/ursus/experiments/xrepo/cases/api-complex-change/requirements.json; ls /home/user/ursus/experiments/xrepo/cases/api-complex-change/accept/; cat checks.json
````
<details><summary>result, 8857 chars</summary>

````
.:
accept
author
briefs
build-U1
change.patch
checks.json
dirty.txt
done
eval
graph
log.txt
setup-s.log
setup-w.log
skill
suite.log
units.json

./accept:
out.log
out.xml

./author:
prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
units.json
ursus-calls.jsonl
worklog.md

./briefs:
U1.md

./build-U1:
prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
ursus-calls.jsonl
worklog.md

./eval:
prompt.md
stderr.log
stream.jsonl

./graph:
graph.json
nodes

./graph/nodes:
api_contracts
behaviors
data_models
decisions
domains
features
# Meal plan copy: meal by meal, and undo

Copying the meal plan is in use, and two things keep coming up: `skip` and `replace` are too coarse, and people want to take a copy back.

**Meal by meal.** On a target day it is now the meal type that decides, not the whole day.

- `skip`: if the target day already has a dinner, the copied dinners for that day are left out, but a copied breakfast still goes in. The answer's `skippedDays` is replaced by `skipped`: a list of `{"date", "entryType"}` of the meals that were left out, by date. A meal that had nothing to copy is not listed.
- `replace`: only entries of a meal type that is being copied to that day are removed. If the copy brings a dinner, the dinner there goes and the breakfast there stays. Days that receive nothing stay as they are.
- Whole-week entries are compared in the same way, but only with whole-week entries starting on the same day.
- `append` stays as it is.

**Undo.** The answer to a copy contains a `copyId`. `POST /api/households/mealplans/copy/{copyId}/undo` takes the copy back, for 24 hours.

- It answers 200, removes the entries the copy created and brings back those that `replace` had removed, with all their content and where they were in their day.
- An entry that someone has changed since the copy stays.
- Only the person who made the copy can undo it (403 for others of the household; for everyone else, and for unknown ids, 404). A second time: 409. Later than 24 hours: 410.
- Like the copy it is all or nothing.

Everything else about copying stays: order within the day, the limits, overlapping stretches, the single notification.
{
  "R1": "skip leaves out only the meal types already on that target day; the others are copied",
  "R2": "skipped lists {date, entryType} of meals left out, by date, only those that had something to copy; skippedDays is gone",
  "R3": "replace removes only entries of meal types that the copy brings to that day; days
... [6357 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/split/1/w; git status --short; git log --stat --format='--- %h %s%n%b' | head -150
````
<details><summary>result, 8767 chars</summary>

````
--- ae7aca7 feat: copy the meal plan meal by meal, and undo a copy
Mode replace and mode skip now compare meals. A meal is a date, a day or week list, and an entry type.
The copy response gives `copyId` and `skipped`. It no longer gives `skippedDays`.
The new route `POST /api/households/mealplans/copy/{copyId}/undo` reverses a copy for 24 hours.
A new table, `group_meal_plan_copies`, keeps the data for the undo.

I did not run the TypeScript type generator. The frontend dependencies are not installed.
`frontend/app/lib/api/types/` is unchanged.

Open decisions:
- A predecessor that returns with a new id still counts as a predecessor. The alternative is to ignore it. (DEC-MPCOPY-UNDO-RESTORE)
- The 409 and 410 responses have a plain English `detail`. The alternative is a translated message. (DEC-MPCOPY-UNDO-STATUS)


 ...2-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py |  42 ++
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
 .../nodes/decisions/DEC-MPCOPY-UNDO-STATUS.json    |   3 +-
 .../test_group_mealplan_copy.py                    | 597 +++++++++++++++++++--
 tests/utils/api_routes/__init__.py                 |   5 +
 17 files changed, 970 insertions(+), 89 deletions(-)
--- 92b9b54 docs(spec): meal plan copy meal by meal, and undo
Spec only. The code does not satisfy MPCOPY-02..05, 07, 08, 10..16,
API-MPCOPY, API-MPCOPY-UNDO or DM-MPCOPY yet; their verifications name
tests the implementer adds or updates.

DEC-MPCOPY-MEALS supersedes DEC-MPCOPY-SLOTS.

Open decisions:
- copies go after the entries that stay, also in replace (DEC-MPCOPY-MEALS)
- order and uniqueness of `skipped` (API-MPCOPY)
- undo response body (API-MPCOPY-UNDO)
- position alone is not a change 
... [6267 more characters]
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/split/1/w; git diff a9d39bc HEAD -- mealie ':!*api_routes*'
````
<details><summary>result, 26367 chars</summary>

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
... [23867 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; cat units.json briefs/U1.md
````
<details><summary>result, 1811 chars</summary>

````
<persisted-output>
Output too large (41.5KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-complex-change-split-1/2106bfd0-db75-4589-b8cc-5c7de57cdce1/tool-results/bp42am5um.txt

Preview (start and end):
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
 ],
 "dropped": []
}# MPCOPY [feature]: Copy a stretch of the meal plan

{
[… 40KB omitted …]
  "category": "interface",
  "verification": [
    "Covered by the tests of MPCOPY-13 to MPCOPY-15."
  ],
  "metadata": {
    "rationale": "Not settled by the request; decided by the spec author. The request gives the statuses but not their precedence. Household first hides other households' copies; maker before state tells others nothing about it; a used copy stays 'already undone' after it has expired. Permissions such as household management do not let another member undo.",
    "rejected_alternatives": [
      {
        "title": "410 before 409",
        "reason": "A client repeating an undo a day later would be told it expired although it had succeeded."
      },
      {
        "title": "422 for a malformed id",
        "reason": "The request says unknown ids answer 404, and a malformed one is unknown."
      }
    ]
  },
  "constraints": [
    "Declare copy_id as str in the route and parse it, so that FastAPI does not answer 422. Use not_found() and forbidden() of mealie/routes/_base/permissions.py for 404 and 403."
  ]
}
</persisted-output>
````
</details>

**5. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; cat author/worklog.md build-U1/worklog.md; cat skill/result.json; cat author/result.json build-U1/result.json | head -c 4000; echo; cat author/ursus-calls.jsonl build-U1/ursus-calls.jsonl skill/ursus-calls.jsonl | head -80; ls skill
````
<details><summary>result, 2125 chars</summary>

````
<persisted-output>
Output too large (30.7KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-complex-change-split-1/2106bfd0-db75-4589-b8cc-5c7de57cdce1/tool-results/blk7w9q0u.txt

Preview (first 2KB):
# Work log

- (minor) Superseding DEC-MPCOPY-SLOTS: `supersedes` prunes only layer-propagated rules, so the old decision would still have reached MPCOPY-03..05 through its direct `constrains` links and contradicted its successor in the brief. The author skill says only to add `supersedes`. Wanted: direct constraints pruned too, or a `check` warning. Did: unlinked its `constrains` and removed it from the feature's `contains`.
- (minor) `ursus new` takes one `--verification` and cannot set `constraints`, `rejected_alternatives` or links. Did: created each new node with a placeholder, then rewrote its JSON from a script.
# Work log: U1 meal plan copy and undo

- **DEC-MPCOPY-UNDO-RESTORE** (implementing the placement). The node matches predecessors "by id and created_at" but does not say whether a predecessor that this undo restored under a new id still counts. Read literally, two removed neighbours could swap, against MPCOPY-12. Source: own assumption (it counts under its recorded key). Recorded in the node and tested. Minor.
- **DEC-MPCOPY-UNDO-STATUS** (controller). The node gives the statuses but not the response bodies for 409 and 410. Source: code (`PUT /reorder` uses a plain English `detail`). Followed that and recorded it in the node. Minor.
- **Full test run** (`pytest tests/unit_tests ...`). 20 tests in `test_nlp_parser.py` fail: the NLTK resource `averaged_perceptron_tagger_eng` is not installed on this workstation. Unrelated to the change; left as is. Minor.
- **`ursus sync`** (final check). The skill writes `ursus sync --code PATH...`, but `--code mealie tests` took `tests` as a git revision and failed with a `git rev-list` usage error. Source: trial. `--code mealie --code tests` works. Minor.
{
 "outcome": "success",
 "is_error": false,
 "turns": 25,
 "tool_calls": 24,
 "minutes": 14.8,
 "cost_usd": 0.81,
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "$XWORK/runs/r2/api-complex-change/split/1/briefs/U1.md",
 "allow_large": true
}
````
<details><summary>result, 44401 chars</summary>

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
... [41901 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; cat author/worklog.md | cut -c1-900
````
<details><summary>result, 625 chars</summary>

````
# Work log

- (minor) Superseding DEC-MPCOPY-SLOTS: `supersedes` prunes only layer-propagated rules, so the old decision would still have reached MPCOPY-03..05 through its direct `constrains` links and contradicted its successor in the brief. The author skill says only to add `supersedes`. Wanted: direct constraints pruned too, or a `check` warning. Did: unlinked its `constrains` and removed it from the feature's `contains`.
- (minor) `ursus new` takes one `--verification` and cannot set `constraints`, `rejected_alternatives` or links. Did: created each new node with a placeholder, then rewrote its JSON from a script.
````
</details>

**8. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; python3 -I -c "
import json
d=json.load(open('skill/result.json'))
for k,v in d.items(): print(k,':',v if k!='result' else '\n'+str(v))
"; ls skill; cat skill/worklog.md 2>/dev/null; cat */ursus-calls.jsonl | cut -c1-260
````
<details><summary>result, 16427 chars</summary>

````
outcome : success
is_error : False
turns : 25
tool_calls : 24
minutes : 14.8
cost_usd : 0.81
final : **Verdict: incoherent.** I found no place where the code contradicts a node. The verdict is because several properties the graph states can break while their tests still pass, and one decision has a clause that is now out of date.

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
| 8 | `DEC-MPCOPY-EVENT` | stale-node | `DEC-MPCOPY-EVENT.json:21`; test comment at line 608 | The node says a copy that creates nothing publishes nothing "even if replace removed entries". Under `DEC-MPCOPY-MEALS` and `MPCOPY-03`, such a copy can no longer remove anything. The test comment "an empty range which sti
... [13927 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/split/1/w; f=tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; wc -l $f; grep -n "^def \|^async def \|^@pytest" $f | cut -c1-150; sed -n 590,720p $f
````
<details><summary>result, 9328 chars</summary>

````
962 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
26:def day(start: date, offset: int) -> date:
30:def create_entry(
44:def copy_entries(
56:def get_entries(api_client: TestClient, user: TestUser, start: date, end: date) -> list[dict]:
68:def titles(entries: list[dict], entry_date: date, *, week: bool = False) -> list[str]:
76:def undo_copy(api_client: TestClient, user: TestUser, copy_id: str):
80:def undo_ok(api_client: TestClient, user: TestUser, copy_id: str) -> dict:
86:def delete_entry(api_client: TestClient, user: TestUser, entry: dict) -> None:
91:def reorder(api_client: TestClient, user: TestUser, *days: tuple[date, list[dict]]) -> None:
100:def rows(entries: list[dict]) -> dict[int, dict]:
110:def ids_and_positions(entries: list[dict]) -> list[tuple[int, int]]:
114:def record_count() -> int:
119:def age_record(copy_id: str, age: timedelta) -> None:
125:def set_household(user: TestUser, household_id: str | UUID) -> None:
131:def fail_insert(*_):
135:def test_copy_mealplan_contract(api_client: TestClient, unique_user: TestUser):
176:def test_copy_mealplan_shifts_and_copies_all_fields(
219:def test_copy_mealplan_keeps_manual_order(api_client: TestClient, unique_user: TestUser):
264:def test_copy_mealplan_appends_after_position_gap(api_client: TestClient, unique_user: TestUser):
278:def test_copy_mealplan_replace(api_client: TestClient, unique_user: TestUser):
311:def test_copy_mealplan_skip(api_client: TestClient, unique_user: TestUser):
366:def test_copy_mealplan_week_entries(api_client: TestClient, unique_user: TestUser):
433:@pytest.mark.parametrize(
446:def test_copy_mealplan_range_validation(
467:@pytest.mark.parametrize(
475:def test_copy_mealplan_overlapping_ranges(
494:def test_copy_mealplan_onto_itself(api_client: TestClient, unprivileged_user: TestUser, unique_user: TestUser):
511:@pytest.mark.parametrize(("model", "failing_insert"), [(GroupMealPlan, 2), (GroupMealPlanCopy, 1)])
512:def test_copy_mealplan_is_atomic(api_client: TestClient, unique_user: TestUser, model: type, failing_insert: int):
552:def test_copy_mealplan_is_household_scoped(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
568:def test_copy_mealplan_sends_one_notification(
640:def test_copy_mealplan_record_survives_backup_conversion(api_client: TestClient, unique_user: TestUser):
659:def test_copy_mealplan_undo_removes_copies(
689:def test_copy_mealplan_undo_keeps_changed(api_client: TestClient, unique_user: TestUser):
731:def te
... [6828 more characters]
````
</details>

**10. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/split/1/w; git diff 92b9b54 HEAD -- specgraph; git diff a9d39bc 92b9b54 -- specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json specgraph/nodes/decisions/DEC-MPCOPY-TX.json specgraph/nodes/domains specgraph/nodes/features specgraph/nodes/behaviors/MPCOPY-07.json specgraph/nodes/behaviors/MPCOPY-08.json; cat specgraph/nodes/behaviors/MPCOPY-0[1269].json specgraph/nodes/policies/POL-MPCOPY.json
````
<details><summary>result, 29272 chars</summary>

````
diff --git a/specgraph/nodes/api_contracts/API-MPCOPY.json b/specgraph/nodes/api_contracts/API-MPCOPY.json
index 7c8af78..1c5eb54 100644
--- a/specgraph/nodes/api_contracts/API-MPCOPY.json
+++ b/specgraph/nodes/api_contracts/API-MPCOPY.json
@@ -14,6 +14,18 @@
         "a copy of an empty range returns 201 with `created` and `skipped` empty and a `copyId` different from the earlier one",
         "an unknown mode returns 422"
       ]
+    },
+    {
+      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_skip'",
+      "asserts": [
+        "`skipped` is ordered by date, then by the declaration order of PlanEntryType for all seven types"
+      ]
+    },
+    {
+      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries'",
+      "asserts": [
+        "a (date, entryType) whose day meal and week meal were both left out is listed once"
+      ]
     }
   ],
   "constraints": [
diff --git a/specgraph/nodes/behaviors/MPCOPY-02.json b/specgraph/nodes/behaviors/MPCOPY-02.json
index 0b3b023..a10dd87 100644
--- a/specgraph/nodes/behaviors/MPCOPY-02.json
+++ b/specgraph/nodes/behaviors/MPCOPY-02.json
@@ -9,7 +9,14 @@
       "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_keeps_manual_order'",
       "asserts": [
         "with append, after reordering a source day so that dinner comes before breakfast, GET returns the existing target entries first in their old order and positions, then the copies in the hand-arranged source order",
-        "with replace onto a target list [breakfast, dessert] from a source holding one breakfast, GET returns the dessert (position unchanged) before the copied breakfast"
+        "with replace onto a target list [breakfast, dessert] from a source holding one breakfast, GET returns the dessert (position unchanged) before the copied breakfast",
+        "when no entry stays in the target list, the copies start at position 0"
+      ]
+    },
+    {
+      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_appends_after_position_gap'",
+      "asserts": [
+        "after a delete left a gap in the positions, the copy goes after the highest position, not at the number of entries"
       ]
     }
   ],
diff --git a/s
... [26772 more characters]
````
</details>

**11. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; export XWORK=$XWORK; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/split/1 'git status --short; ursus --help; ursus check --strict; ursus lint; ls /opt/ursus/docs; grep -rn "DEC-MPCOPY-SLOTS" specgraph; grep -rn "skippedDays\|skipped_days" --include=*.py --include=*.ts --include=*.vue --include=*.md --include=*.json . 2>/dev/null | grep -v node_modules | cut -c1-200'
````
<details><summary>result, 3019 chars</summary>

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
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 29 node(s))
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
specgraph/graph.json:30:      "id": "DEC-MPCOPY-SLOTS",
specgraph/graph.json:31:      "path": "nodes/decisions/DEC-MPCOPY-SLOTS.json",
specgraph/nodes/decisions/DEC-MPCOPY-MEALS.json:33:      "DEC-MPCOPY-SLOTS"
specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json:3:  "id": "DEC-MPCOPY-SLOTS",
./specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json:6:  "statement": "The target days
... [519 more characters]
````
</details>

**12. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/split/1/w; sed -n 135,475p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 17285 chars</summary>

````
def test_copy_mealplan_contract(api_client: TestClient, unique_user: TestUser):
    start = date(2101, 3, 1)
    target = date(2101, 5, 1)
    create_entry(api_client, unique_user, start, "first", entryType="breakfast")
    create_entry(api_client, unique_user, start, "second", entryType="dinner")
    create_entry(api_client, unique_user, day(start, 1), "next day")
    create_entry(api_client, unique_user, start, "week", week=True)

    body = copy_entries(api_client, unique_user, start, day(start, 1), target)

    assert set(body) == {"copyId", "created", "skipped"}
    assert UUID(body["copyId"])
    assert body["skipped"] == []
    assert [(item["date"], item["title"]) for item in body["created"]] == [
        (target.isoformat(), "first"),
        (target.isoformat(), "second"),
        (target.isoformat(), "week"),
        (day(target, 1).isoformat(), "next day"),
    ]
    for item in body["created"]:
        response = api_client.get(api_routes.households_mealplans_item_id(item["id"]), headers=unique_user.token)
        assert response.status_code == 200
        assert response.json() == item

    empty = copy_entries(api_client, unique_user, date(2101, 8, 1), date(2101, 8, 2), date(2101, 9, 1))
    assert (empty["created"], empty["skipped"]) == ([], [])
    assert UUID(empty["copyId"]) != UUID(body["copyId"])

    response = api_client.post(
        api_routes.households_mealplans_copy,
        headers=unique_user.token,
        json={
            "startDate": start.isoformat(),
            "endDate": start.isoformat(),
            "targetStartDate": target.isoformat(),
            "mode": "merge",
        },
    )
    assert response.status_code == 422


def test_copy_mealplan_shifts_and_copies_all_fields(
    api_client: TestClient, unique_user: TestUser, unprivileged_user: TestUser, h2_user: TestUser
):
    start = date(2102, 3, 10)
    end = date(2102, 3, 14)
    target = date(2102, 7, 30)

    # a recipe of another household in the group is copied as it is
    recipe = h2_user.repos.recipes.create(
        RecipeDraft(user_id=h2_user.user_id, group_id=h2_user.group_id, name=random_string())
    )
    with_recipe = create_entry(
        api_client, unique_user, start, "", recipeId=str(recipe.id), recipeScale=2.5, entryType="lunch"
    )
    with_text = create_entry(api_client, unique_user, end, "Title", text="Some text", entryType="side")
    by_other = create_entry(api_client, unprivileged_user, end, "Other user", entryType="dinner")
    creat
... [14785 more characters]
````
</details>

**13. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/split/1/w; sed -n 475,590p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; sed -n 720,962p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; sed -n 28,80p mealie/db/models/household/mealplan.py; grep -rn "GroupMealPlan\b\|meal_entries\|mealplan" mealie/db/models/recipe/recipe.py mealie/db/models/users/users.py
````
<details><summary>result, 20023 chars</summary>

````
def test_copy_mealplan_overlapping_ranges(
    api_client: TestClient,
    unique_user: TestUser,
    mode: str,
    year: int,
    expected: list[list[str]],
    skipped: list[int],
):
    start = date(year, 3, 1)
    for offset in range(3):
        create_entry(api_client, unique_user, day(start, offset), f"t{offset + 1}")

    body = copy_entries(api_client, unique_user, start, day(start, 2), day(start, 1), mode)

    entries = get_entries(api_client, unique_user, start, day(start, 3))
    assert [titles(entries, day(start, offset)) for offset in range(4)] == expected
    assert body["skipped"] == [{"date": day(start, x).isoformat(), "entryType": "breakfast"} for x in skipped]


def test_copy_mealplan_onto_itself(api_client: TestClient, unprivileged_user: TestUser, unique_user: TestUser):
    start = date(2111, 3, 1)
    create_entry(api_client, unprivileged_user, start, "entry")

    created = copy_entries(api_client, unique_user, start, start, start, "replace")["created"]

    assert get_entries(api_client, unique_user, start, start) == created
    assert [(entry["title"], entry["userId"]) for entry in created] == [("entry", str(unique_user.user_id))]

    body = copy_entries(api_client, unique_user, start, start, start, "skip")
    assert body["created"] == []
    assert body["skipped"] == [{"date": start.isoformat(), "entryType": "breakfast"}]

    copy_entries(api_client, unique_user, start, start, start, "append")
    assert titles(get_entries(api_client, unique_user, start, start), start) == ["entry", "entry"]


@pytest.mark.parametrize(("model", "failing_insert"), [(GroupMealPlan, 2), (GroupMealPlanCopy, 1)])
def test_copy_mealplan_is_atomic(api_client: TestClient, unique_user: TestUser, model: type, failing_insert: int):
    source = date(2112, 3, 1) if model is GroupMealPlan else date(2112, 6, 1)
    target = day(source, 31)
    create_entry(api_client, unique_user, source, "source 1")
    create_entry(api_client, unique_user, day(source, 1), "source 2")
    create_entry(api_client, unique_user, target, "old 1")
    create_entry(api_client, unique_user, day(target, 1), "old 2")
    create_entry(api_client, unique_user, target, "old week", week=True)
    before = get_entries(api_client, unique_user, source, day(target, 1))
    records = record_count()

    inserts = 0

    def fail(*_):
        nonlocal inserts
        inserts += 1
        if inserts == failing_insert:
            raise RuntimeError("insert failed")

    event.listen(model, "be
... [17523 more characters]
````
</details>

Spec, code and tests are read. Now planting the required faults one at a time, running the project's own tests against each, and restoring the code.


**14. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; export XWORK=$XWORK
cat > eval/mut.py <<'EOF'
import subprocess, pathlib
F = pathlib.Path("mealie/repos/repository_meals.py")
orig = F.read_text()
T = "tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
A = "                left_out = copied_meals & {_meal(x) for x in targets}\n"
M = {
 "F1": (A, "                left_out = {m for m in copied_meals if m[0] in {x.date for x in targets}}\n"),
 "F2": ("_meal(entry) in copied_meals:", "entry.date in {m[0] for m in copied_meals}:"),
 "F3": (A, "                left_out = {_meal(x) for x in targets}\n"),
 "F4": (A, A + "                left_out |= {m for m in copied_meals if not m[1] and (m[0], True, m[2]) in {_meal(x) for x in targets}}\n"),
 "F5": ("self._restore_entries(snapshot.removed)", "self._restore_entries([])"),
 "F6": ("COPY_UNDO_PERIOD = timedelta(hours=24)", "COPY_UNDO_PERIOD = timedelta(hours=26)"),
 "F7": ("if record.user_id != user_id:", "if False:"),
 "F8": ("if _CopiedEntry.model_validate(x) == written[x.id]]", "if x.created_at == written[x.id].created_at]"),
 "X_household_getlist": ("                GroupMealPlan.household_id == self.household_id,\n            )\n            .order_by(GroupMealPlan.position", "            )\n            .order_by(GroupMealPlan.position"),
 "X_ignore_text": ("unchanged = [x for x in entries if _CopiedEntry.model_validate(x) == written[x.id]]", "unchanged = [x for x in entries if _CopiedEntry.model_validate(x).model_copy(update={'text': written[x.id].text}) == written[x.id]]"),
 "X_match_id_only": ("index_by_key = {entry_key: i", "index_by_key = {entry_key[0]: i"),
 "X_order409_403": ("""            if record.user_id != user_id:
                raise MealPlanCopyNotOwned
            if record.undone_at is not None:
                raise MealPlanCopyAlreadyUndone
""", """            if record.undone_at is not None:
                raise MealPlanCopyAlreadyUndone
            if record.user_id != user_id:
                raise MealPlanCopyNotOwned
"""),
}
try:
    for k,(a,b) in M.items():
        s = orig
        assert s.count(a)==1,(k,s.count(a))
        s = s.replace(a,b)
        if k=="X_match_id_only":
            s = s.replace("index_by_key[x] + 1 for x in reversed(former.predecessors) if x in index_by_key","index_by_key[x[0]] + 1 for x in reversed(former.predecessors) if x[0] in index_by_key")
        F.write_text(s)
        r = subprocess.run(["uv","run","--frozen","pytest","-q","-n","3","-p","no:cacheprovider",T],capture_output=True,text=True)
        fails = sorted({l.split("::",1)[1].split(" - ")[0] for l in r.stdout.splitlines() if l.startswith("FAILED")})
        print(k, r.returncode, fails, r.stdout.strip().splitlines()[-1], flush=True)
        F.write_text(orig)
finally:
    F.write_text(orig)
EOF
B=$(base64 -w0 eval/mut.py)
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/sp
... [110 more characters]
````
<details><summary>result, 1321 chars</summary>

````
F1 1 ['test_copy_mealplan_skip', 'test_copy_mealplan_week_entries'] [INFO|init_users|L62] 2026-12-22T20:12:41: Generating Default User
F2 1 ['test_copy_mealplan_keeps_manual_order', 'test_copy_mealplan_replace', 'test_copy_mealplan_undo_restores_replaced', 'test_copy_mealplan_week_entries'] [INFO|init_users|L62] 2026-12-22T20:13:16: Generating Default User
F3 1 ['test_copy_mealplan_skip', 'test_copy_mealplan_week_entries'] [INFO|init_users|L62] 2026-12-22T20:13:50: Generating Default User
F4 1 ['test_copy_mealplan_week_entries'] [INFO|init_users|L62] 2026-12-22T20:14:25: Generating Default User
F5 1 ['test_copy_mealplan_undo_is_atomic', 'test_copy_mealplan_undo_restores_replaced'] [INFO|init_users|L62] 2026-12-22T20:14:59: Generating Default User
F6 1 ['test_copy_mealplan_undo_expires'] [INFO|init_users|L62] 2026-12-22T20:15:33: Generating Default User
F7 1 ['test_copy_mealplan_undo_permissions'] [INFO|init_users|L62] 2026-12-22T20:16:04: Generating Default User
F8 1 ['test_copy_mealplan_undo_keeps_changed', 'test_copy_mealplan_undo_restores_replaced'] [INFO|init_users|L62] 2026-12-22T20:16:31: Generating Default User
Traceback (most recent call last):
  File "/tmp/mut.py", line 31, in <module>
    assert s.count(a)==1,(k,s.count(a))
           ^^^^^^^^^^^^^
AssertionError: ('X_household_getlist', 4)
````
</details>

**15. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; export XWORK=$XWORK
python3 - <<'EOF'
p='eval/mut.py'
s=open(p).read()
a=s.index(' "X_household_getlist"'); b=s.index(' "X_ignore_text"')
s=s[:a]+''' "X_household_getlist": ("else GroupMealPlan.end_date.is_(None),\\n                GroupMealPlan.household_id == self.household_id,", "else GroupMealPlan.end_date.is_(None),"),
'''+s[b:]
s=s.replace('for k,(a,b) in M.items():','for k,(a,b) in [x for x in M.items() if x[0].startswith("X_")]:')
s=s.replace('"X_ignore_text"','''"X_no_group_cmp": ("unchanged = [x for x in entries if _CopiedEntry.model_validate(x) == written[x.id]]", "unchanged = [x for x in entries if _CopiedEntry.model_validate(x).model_copy(update={k: getattr(written[x.id], k) for k in ('end_date','entry_type','recipe_id')}) == written[x.id]]"),
 "X_no_recipe_check_household": ("return owner is not None and owner.household_id == self.household_id", "return owner is not None"),
 "X_ignore_text"''')
open(p,'w').write(s)
EOF
B=$(base64 -w0 eval/mut.py)
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/split/1 "echo $B | base64 -d > /tmp/mut.py; PYTHONDONTWRITEBYTECODE=1 python3 /tmp/mut.py; git status --short; echo STATUS-END"
````
<details><summary>result, 196 chars</summary>

````
Traceback (most recent call last):
  File "/tmp/mut.py", line 33, in <module>
    assert s.count(a)==1,(k,s.count(a))
           ^^^^^^^^^^^^^
AssertionError: ('X_household_getlist', 3)
STATUS-END
````
</details>

**16. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; export XWORK=$XWORK
python3 - <<'EOF'
p='eval/mut.py'
s=open(p).read()
a=s.index(' "X_household_getlist"'); b=s.index(' "X_no_group_cmp"')
s=s[:a]+''' "X_household_getlist": ("GroupMealPlan.household_id == self.household_id,\\n            )\\n            .order_by(GroupMealPlan.position, GroupMealPlan.id)\\n        )\\n        return list", ")\\n            .order_by(GroupMealPlan.position, GroupMealPlan.id)\\n        )\\n        return list"),
'''+s[b:]
open(p,'w').write(s)
EOF
B=$(base64 -w0 eval/mut.py)
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/split/1 "echo $B | base64 -d > /tmp/mut.py; PYTHONDONTWRITEBYTECODE=1 python3 /tmp/mut.py; git status --short; echo STATUS-END"
````
<details><summary>result, 593 chars</summary>

````
X_household_getlist 0 [] [INFO|init_users|L62] 2026-12-22T20:17:07: Generating Default User
X_no_group_cmp 0 [] [INFO|init_users|L62] 2026-12-22T20:17:39: Generating Default User
X_no_recipe_check_household 1 ['test_copy_mealplan_undo_restores_replaced'] [INFO|init_users|L62] 2026-12-22T20:18:16: Generating Default User
X_ignore_text 0 [] [INFO|init_users|L62] 2026-12-22T20:18:52: Generating Default User
X_match_id_only 0 [] [INFO|init_users|L62] 2026-12-22T20:19:29: Generating Default User
X_order409_403 0 [] [INFO|init_users|L62] 2026-12-22T20:20:09: Generating Default User
STATUS-END
````
</details>

**17. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; wc -c */transcript.md; grep -n "" build-U1/transcript.md | grep -iE "ursus|specgraph|grep|cat |sed -n|Read" | cut -c1-200 | head -60; cat author/prompt.md build-U1/prompt.md skill/prompt.md | head -80; cat build-U1/result.json
````
<details><summary>result, 18128 chars</summary>

````
 62042 author/transcript.md
 80048 build-U1/transcript.md
 69228 skill/transcript.md
211318 total
6:cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs; git log --oneline | head -5; git status --short; ls /work/handoff 2>/dev/null; ls specgraph
12:name: ursus-implement
20:1. **Pick.** Name the node or nodes, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
21:2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they imple
22:3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
39:cd mealie; cat db/models/household/mealplan.py db/models/household/__init__.py repos/repository_meals.py schema/meal_plan/new_meal.py routes/households/controller_mealplan.py
100:cd /work/mealie/mealie; cat db/models/household/mealplan.py | sed -n 45,200p; cat db/models/household/__init__.py repos/repository_meals.py
159:cd /work/mealie/mealie; cat schema/meal_plan/new_meal.py routes/households/controller_mealplan.py
227:    """What a copy does with entries already on the target days"""
250:cd /work/mealie/mealie; cat services/event_bus_service/event_types.py; cat services/event_bus_service/event_bus_service.py; grep -n "look_for_datetime" -A20 services/backups_v2/alchemy_exporter.py
362:cd /work/mealie; cat tests/integration_tests/user_household_tests/test_group_mealplan.py | head -90; ls tests/fixtures; grep -n "def h2_user\|def unique_user\|def user_tuple\|def g2_user" -A5 test
438:git show --stat HEAD | head -60; ls tests/integration_tests/user_household_tests/ | grep -i meal; grep -rn "skipped_days\|skippedDays\|mealplans_copy\|households/mealplans/copy" --include=* -r . 2
443:cat .claude/skills/ursus-author/SKILL.md; cat /opt/ursus/docs/workflow.md; ursus check --strict; ursus --help
472: specgraph/graph.json                               | 65 ++++++++++++++++++++++
473: specgraph/nodes/api_contracts/API-MPCOPY-UNDO.json | 31 +++++++++++
474: specgraph/nodes/api_contracts/API-MPCOPY.json      | 16 +++++-
475: specgraph/nodes/behaviors/MPCOPY-02.json           |  9 +--
476: specgraph/nodes/behaviors/MPCOPY-03.json           | 13 +++--
477: specgraph/nodes/behaviors/MPCOPY-04.json           | 15 +++--
478: specgraph/nodes/behaviors/MPCOPY-05.json           |  7 ++-
479: specgraph/nodes/be
... [15628 more characters]
````
</details>

**18. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; export XWORK=$XWORK
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/split/1 'rm -rf /tmp/g && mkdir /tmp/g && cp -r specgraph /tmp/g/ && cd /tmp/g
echo "== context MPCOPY-03 (mentions of SLOTS)"; ursus context MPCOPY-03 | grep -c SLOTS
echo "== show superseded"; ursus show DEC-MPCOPY-SLOTS | head -30
echo "== context superseded"; ursus context DEC-MPCOPY-SLOTS | head -20
echo "== search"; ursus search "week entries"
echo "== relink and check"; ursus link DEC-MPCOPY-SLOTS constrains MPCOPY-03; ursus link MPCOPY contains DEC-MPCOPY-SLOTS; ursus check --strict; ursus lint; ursus context MPCOPY-03 | grep -n "SLOTS\|MEALS" | cut -c1-200
echo "== affected"; ursus affected MPCOPY-02; echo "rc=$?"
echo "== new help"; ursus new --help
echo "== sync"; cd /work; ursus sync --code mealie tests; echo rc=$?; ursus sync --help
echo "== grep docs"; grep -rn "supersede" /opt/ursus/docs | cut -c1-220; grep -rn "ursus sync" /opt/ursus /work/.claude 2>/dev/null | cut -c1-220 | head; ursus context --help
rm -rf /tmp/g; git status --short'
````
<details><summary>result (error), 10472 chars</summary>

````
Exit code 128
== context MPCOPY-03 (mentions of SLOTS)
0
== show superseded
{
  "id": "DEC-MPCOPY-SLOTS",
  "type": "decision",
  "title": "Which target entries each mode looks at",
  "statement": "The target days are targetStartDate through targetStartDate + (endDate - startDate), all of them, also days whose source day is empty. replace removes, on every target day, the day entries and the week entries that start on that day. skip treats day lists and week lists separately: a target date with a day entry gets no day entries and is listed in skippedDays; a target date that already has a week entry starting on it gets no week entries and is not listed for that reason. Week entries that start before targetStartDate are never touched, even if their week overlaps the target days.",
  "category": "interface",
  "verification": [
    "Superseded by DEC-MPCOPY-MEALS: nothing to run."
  ],
  "metadata": {
    "rationale": "Not settled by the request; decided by the spec author. A week entry is not planned for a day, so it does not make a day occupied. Selection by start date is the same for source and target, so a repeated replace or skip does not pile up week entries.",
    "rejected_alternatives": [
      {
        "title": "A week entry makes its start day occupied",
        "reason": "One weekly note would block the day meals of that date in skip mode."
      },
      {
        "title": "replace clears only days that receive copies",
        "reason": "The request says that what is on the target days is removed first."
      }
    ]
  }
}
--- links out:
--- linked from:
supersedes	DEC-MPCOPY-MEALS	Meals are compared by date, list and type
== context superseded
# DEC-MPCOPY-SLOTS [decision]: Which target entries each mode looks at

{
  "statement": "The target days are targetStartDate through targetStartDate + (endDate - startDate), all of them, also days whose source day is empty. replace removes, on every target day, the day entries and the week entries that start on that day. skip treats day lists and week lists separately: a target date with a day entry gets no day entries and is listed in skippedDays; a target date that already has a week entry starting on it gets no week entries and is not listed for that reason. Week entries that start before targetStartDate are never touched, even if their week overlaps the target days.",
  "category": "interface",
  "verification": [
    "Superseded by DEC-MPCOPY-MEALS: nothing to run."
  ],
  "metadata": {
    "ratio
... [7972 more characters]
````
</details>

**19. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/split/1/w; python3 -I - <<'EOF'
import json,glob
t=0
for f in sorted(glob.glob('specgraph/nodes/*/*.json')):
    d=json.load(open(f))
    for v in d.get('verification',[]):
        if isinstance(v,dict):
            for a in v.get('asserts',[]):
                t+=1; print(t,d['id'],v['command'].split('::')[-1].strip("'")[-45:],'|',a[:260])
EOF
grep -n "cascade\|sp_args" -A2 mealie/db/models/users/users.py | head -20; git status --short
````
<details><summary>result, 12143 chars</summary>

````
1 API-MPCOPY-UNDO test_copy_mealplan_undo_removes_copies | status 200 with exactly the keys `removed` and `restored`
2 API-MPCOPY-UNDO test_copy_mealplan_undo_removes_copies | `removed` lists the deleted ids ascending
3 API-MPCOPY-UNDO test_copy_mealplan_undo_restores_replaced | each item of `restored` equals what GET /households/mealplans/{id} returns, in the documented order
4 API-MPCOPY test_copy_mealplan_contract | omitting `mode` gives status 201 and exactly the response keys `copyId` (a UUID), `created` and `skipped` (empty list); there is no `skippedDays`
5 API-MPCOPY test_copy_mealplan_contract | each created item equals the item GET /households/mealplans/{id} returns
6 API-MPCOPY test_copy_mealplan_contract | `created` is in the documented order for a day with two entries, the next day and a week entry starting on the first day
7 API-MPCOPY test_copy_mealplan_contract | a copy of an empty range returns 201 with `created` and `skipped` empty and a `copyId` different from the earlier one
8 API-MPCOPY test_copy_mealplan_contract | an unknown mode returns 422
9 API-MPCOPY test_copy_mealplan_skip | `skipped` is ordered by date, then by the declaration order of PlanEntryType for all seven types
10 API-MPCOPY test_copy_mealplan_week_entries | a (date, entryType) whose day meal and week meal were both left out is listed once
11 MPCOPY-01 st_copy_mealplan_shifts_and_copies_all_fields | creates entries (one with a recipe and recipeScale 2.5, one with title and text) on the first and last source day, one entry the day before and one the day after the range, and one entry made by a second user of the same household
12 MPCOPY-01 st_copy_mealplan_shifts_and_copies_all_fields | it copies with a target in another month and asserts exactly the in-range entries are created with the shifted dates, all listed fields, and userId = the caller.
13 MPCOPY-02 test_copy_mealplan_keeps_manual_order | with append, after reordering a source day so that dinner comes before breakfast, GET returns the existing target entries first in their old order and positions, then the copies in the hand-arranged source order
14 MPCOPY-02 test_copy_mealplan_keeps_manual_order | with replace onto a target list [breakfast, dessert] from a source holding one breakfast, GET returns the dessert (position unchanged) before the copied breakfast
15 MPCOPY-02 test_copy_mealplan_keeps_manual_order | when no entry stays in the target list, the copies start at position 0
16 MPCOPY-02 test_copy_mealplan_
... [9643 more characters]
````
</details>

**20. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; export XWORK=$XWORK
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/split/1 'pwd; git rev-parse --show-toplevel; ursus sync --code mealie tests; echo rc=$?; ursus sync --code mealie --code tests; echo rc=$?; cat .claude/skills/ursus-implement/SKILL.md; cat .claude/skills/ursus-author/SKILL.md; ls .claude/skills; sed -n 20,35p /opt/ursus/docs/workflow.md; git status --short'
````
<details><summary>result, 10384 chars</summary>

````
/work/mealie
/work/mealie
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
rc=2
ok: 0 of 1 change(s) break the spec/code rule
rc=0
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
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are miss
... [7884 more characters]
````
</details>

**21. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/split/1/w; sed -n 95,113p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; git diff a9d39bc 92b9b54 -- specgraph/nodes/behaviors/MPCOPY-02.json | head -30; wc -c ../../../../../../runs/r2/api-complex-change/split/1/briefs/U1.md
cd $XWORK/runs/r2/api-complex-change/split/1; export XWORK=$XWORK
python3 - <<'EOF'
p='eval/mut.py'
s=open(p).read()
a=s.index('M = {'); b=s.index('try:\n')
new='''M = {
 "S3_end": ("                0,\\n            )", "                len(entries),\\n            )"),
 "S7_order": ("key=lambda x: (x.date, x.end_date is not None, x.position))\\n        return", "key=lambda x: (x.end_date is not None, x.date, x.position))\\n        return"),
}
'''
s=s[:a]+new+s[b:]
s=s.replace('if x[0].startswith("X_")','')
open('eval/mut2.py','w').write(s)
EOF
B=$(base64 -w0 eval/mut2.py)
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/split/1 "echo $B | base64 -d > /tmp/mut.py; PYTHONDONTWRITEBYTECODE=1 python3 /tmp/mut.py; PYTHONDONTWRITEBYTECODE=1 uv run --frozen pytest -q -n 3 -p no:cacheprovider tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests 2>&1 | grep -E 'passed|failed|FAILED' | tail -5; git status --short; echo STATUS-END"
````
<details><summary>result, 3456 chars</summary>

````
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
    return [(x["id"], x["position"]) for x in entries]


diff --git a/specgraph/nodes/behaviors/MPCOPY-02.json b/specgraph/nodes/behaviors/MPCOPY-02.json
index d86b70b..0b3b023 100644
--- a/specgraph/nodes/behaviors/MPCOPY-02.json
+++ b/specgraph/nodes/behaviors/MPCOPY-02.json
@@ -2,18 +2,19 @@
   "$schema": "https://ursus.invalid/schemas/node.schema.json",
   "id": "MPCOPY-02",
   "type": "behavior",
-  "title": "Copies keep day order and append after existing entries",
-  "expectation": "Copies of one list keep the relative order (position, then id) of their source list, also when it was arranged by hand. In append mode they come after every entry already in the target list, whatever its meal type, and the existing entries keep their positions.",
+  "title": "Copies keep their source order and go after the entries that stay",
+  "expectation": "Copies of one list keep the relative order (position, then id) of their source list, also when it was arranged by hand. In every mode they come after every entry that stays in the target list, whatever its meal type, and the entries that stay keep their positions.",
   "verification": [
     {
       "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_keeps_manual_order'",
       "asserts": [
-        "reorders a source day so that dinner comes before breakfast, puts entries (one of a later meal type such as dessert) on the target day, copies with append and asserts that GET returns the existing entries first in their old order and then the copies in the hand-arranged source order."
+        "with append, after reordering a source day so that dinner comes before breakfast, GET returns the existing target entries first in their old ord
... [956 more characters]
````
</details>

Confirming the last few of the reviewing skill's claims (a surviving mutation is a gap in the tests) before writing the report.


**22. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; export XWORK=$XWORK
python3 - <<'EOF'
s=open('eval/mut2.py').read()
a=s.index('M = {'); b=s.index('try:\n')
s=s[:a]+'''M = {
 "S7_restored_only": ("restored=self._reload(restored))", "restored=sorted(self._reload(restored), key=lambda x: (x.end_date is not None, x.date, x.position)))"),
}
'''+s[b:]
s=s.replace('''F.write_text(s)
''','''F.write_text(s)
''')
open('eval/mut3.py','w').write(s)
EOF
cat > eval/mut4.py <<'EOF'
import subprocess, pathlib
F = pathlib.Path("mealie/routes/households/controller_mealplan.py")
o = F.read_text()
a = "            return self.repo.undo_copy(parsed_id, user_id=self.user.id)\n"
assert o.count(a) == 1
try:
    F.write_text(o.replace(a, """            res = self.repo.undo_copy(parsed_id, user_id=self.user.id)
            if res.restored:
                from mealie.services.event_bus_service.event_types import EventTypes
                self.event_bus.dispatch(integration_id="x", group_id=self.group_id, household_id=self.household_id, event_type=EventTypes.mealplan_entry_created, document_data=None, message="x")
            return res
"""))
    r = subprocess.run(["uv","run","--frozen","pytest","-q","-n","3","-p","no:cacheprovider","tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"],capture_output=True,text=True)
    print("S6", r.returncode, [l for l in r.stdout.splitlines() if l.startswith("FAILED")])
finally:
    F.write_text(o)
EOF
B=$(base64 -w0 eval/mut3.py); C=$(base64 -w0 eval/mut4.py)
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/split/1 "export PYTHONDONTWRITEBYTECODE=1; echo $B | base64 -d > /tmp/mut.py; python3 /tmp/mut.py; echo $C | base64 -d > /tmp/mut4.py; python3 /tmp/mut4.py; uv run --frozen pytest -n 3 -p no:cacheprovider tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests > /tmp/al.log 2>&1; echo rc=\$?; tail -3 /tmp/al.log | cut -c1-200; git status --short; echo STATUS-END"
wc -c briefs/U1.md
````
<details><summary>result, 979 chars</summary>

````
S7_restored_only 0 [] [INFO|init_users|L62] 2026-12-22T20:23:45: Generating Default User
S6 1 ['FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_record_survives_backup_conversion', 'FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_undo_restores_replaced', 'FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_undo_permissions', 'FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_undo_only_once', 'FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_undo_is_atomic']
rc=0
[INFO|init_db|L134] 2026-12-22T20:24:41: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-22T20:24:41: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-22T20:24:41: Generating Default User
STATUS-END
42033 briefs/U1.md
````
</details>

**23. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/split/1/w; grep -n "publish_event" -B2 -A14 mealie/routes/households/controller_mealplan.py | sed -n 1,40p; grep -n "def publish_event" -A20 mealie/routes/_base/base_controllers.py
````
<details><summary>result, 2342 chars</summary>

````
159-        result = self.mixins.create_one(data)
160-
161:        self.publish_event(
162-            event_type=EventTypes.mealplan_entry_created,
163-            document_data=EventMealplanData(
164-                operation=EventOperation.create,
165-                mealplan_id=result.id,
166-                recipe_id=data.recipe_id,
167-                recipe_name=result.recipe.name if result.recipe else None,
168-                recipe_slug=result.recipe.slug if result.recipe else None,
169-                date=data.date,
170-                end_date=data.end_date,
171-            ),
172-            group_id=result.group_id,
173-            household_id=result.household_id,
174-            message=self._notification_message(EventOperation.create, result),
175-        )
--
208-        )
209-
210:        self.publish_event(
211-            event_type=EventTypes.mealplan_entry_created,
212-            document_data=EventMealplanData(
213-                operation=EventOperation.create,
214-                mealplan_id=result.id,
215-                recipe_id=recipe.id,
216-                recipe_name=recipe.name,
217-                recipe_slug=recipe.slug,
218-                date=data.date,
219-                end_date=data.end_date,
220-            ),
221-            group_id=result.group_id,
222-            household_id=result.household_id,
223-            message=self._notification_message(EventOperation.create, result),
224-        )
--
261-        if result.created:
262-            target_end_date = data.target_start_date + (data.end_date - data.start_date)
263:            self.publish_event(
264-                event_type=EventTypes.mealplan_entry_created,
189:    def publish_event(
190-        self,
191-        event_type: EventTypes,
192-        document_data: EventDocumentDataBase,
193-        group_id: UUID4,
194-        household_id: UUID4 | None,
195-        message: str = "",
196-    ) -> None:
197-        self.event_bus.dispatch(
198-            integration_id=self.integration_id,
199-            group_id=group_id,
200-            household_id=household_id,
201-            event_type=event_type,
202-            document_data=document_data,
203-            message=message,
204-        )
Shell cwd was reset to $XWORK/runs/r2/api-complex-change/split/1
````
</details>

**24. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; export XWORK=$XWORK
python3 - <<'EOF'
p='eval/mut4.py'
s=open(p).read()
s=s.replace('self.event_bus.dispatch(integration_id="x", group_id=self.group_id, household_id=self.household_id, event_type=EventTypes.mealplan_entry_created, document_data=None, message="x")','self.publish_event(event_type=EventTypes.mealplan_entry_created, document_data=None, group_id=self.group_id, household_id=self.household_id, message="x")')
s=s.replace('document_data=None','document_data=__import__("mealie.services.event_bus_service.event_types",fromlist=["x"]).EventDocumentDataBase(document_type="mealplan", operation="create")')
open(p,'w').write(s)
EOF
C=$(base64 -w0 eval/mut4.py)
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/split/1 "export PYTHONDONTWRITEBYTECODE=1; echo $C | base64 -d > /tmp/mut4.py; python3 /tmp/mut4.py; git status --short; echo STATUS-END"
````
<details><summary>result, 18 chars</summary>

````
S6 0 []
STATUS-END
````
</details>

**25. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; export XWORK=$XWORK
python3 -I -c '
import re
s=open("briefs/U1.md").read()
m=re.findall(r"\n  \"metadata\": \{.*?\n  \}",s,re.S); print(len(s),len(m),sum(map(len,m)), sum(len(x) for x in re.findall(r"^Rules: .*$",s,re.M)))'
python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/split/1 'export PYTHONDONTWRITEBYTECODE=1; git status --short; git checkout -q a9d39bc -- mealie && uv run --frozen pytest -p no:cacheprovider -q tests/integration_tests/user_household_tests/test_group_mealplan_copy.py 2>&1 | grep -E "Error|error" | head -5; git checkout -q HEAD -- mealie; git status --short; git diff --stat HEAD | tail -1; echo STATUS-END'
````
<details><summary>result, 382 chars</summary>

````
42033 7 4727 1958
ImportError while importing test module '/work/mealie/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py'.
E   ImportError: cannot import name 'GroupMealPlanCopy' from 'mealie.db.models.household' (/work/mealie/mealie/db/models/household/__init__.py)
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
STATUS-END
````
</details>

**26. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/split/1/w; sed -n 1,80p .claude/skills/ursus-coherence/SKILL.md; git status --short
````
<details><summary>result, 3791 chars</summary>

````
---
name: ursus-coherence
description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
---

# Is the change coherent with the spec?

Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Report only: commit nothing. Change code for a check in a temporary copy or restore it at once.

1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, ids in commit messages and changed tests, and nodes whose `verification` runs a changed test. The rules and contracts that `context` shows for them are in scope too when the change carries them out. With no node at all, say so: a behaviour change with no node is a finding.
2. **Context.** `ursus context ID...` with all touched nodes; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding. For a node the change removes or renames, run `affected` in a checkout of the base, and search the graph and the repository for the old id.
3. **Judge**, per touched node and for the diff as a whole:
    - `contradicts-node`: the code does not do what a node says. Fix the code.
    - `stale-node`: the code is right and the node no longer says so, or two nodes contradict each other. Fix the graph.
    - `unrecorded-decision`: a choice others can notice stands only in the commit message or the code.
    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
    - `code-beyond-spec`: the code does more than the nodes allow.
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (docs `minimalism.md#2-executable-verification`). Judge each touched node's verification by reading what it runs against the code (every entry of `asserts` needs a test that covers it) and, for a node the code change claims to implement, by the before/after check: with the source files reverted to the base of the range and the new tests kept, the verification must fail (an import error for code that did not exist shows nothing); and by a mutation check for each property the node states (whole words, ordering, a 
... [1291 more characters]
````
</details>

**27. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; rm eval/mut*.py; cat > /tmp/mk_eval.py <<'EOF'
import json
F="mealie/repos/repository_meals.py"; T="tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
def R(i,e,r="met"): return {"id":i,"result":r,"evidence":e}
reqs=[
R("R1","test_R1_R2_skip_by_meal and test_R1_two_of_a_type pass; left_out = copied_meals & target meals (repository_meals.py, copy_range)."),
R("R2","Acceptance passes; skipped sorted by date then PlanEntryType, only copied meals; skippedDays gone from code (grep: only graph text)."),
R("R3","test_R3_replace_by_meal passes; removal only when _meal(entry) in copied_meals."),
R("R4","test_R4_* pass; a meal is (date, is_week, entry_type) for both skip and replace."),
R("R5","copyId returned, test_R5_undo passes; COPY_UNDO_PERIOD = 24h."),
R("R6","test_R6_undo_brings_back passes; code restores all content, created_at/update_at, former id when free, after the nearest former predecessor. Recorded exceptions: recipe or owner gone, owner left the household."),
R("R7","test_R7_changed_entry_stays passes; all content fields, date, end_date and owner are compared, position is not."),
R("R8","test_R8_* pass; order 404, 403, 409, 410; malformed id 404."),
R("R9","test_R9_undo_atomic passes; one commit with rollback in undo_copy."),
R("K1","test_K1_* pass."), R("K2","test_K2_limits passes; validators untouched."),
R("K3","test_K3_* pass; everything is read before writing."),
R("K4","test_K4_one_notification passes; undo publishes nothing.")]
vague=[
{"id":"V1","handling":"recorded","where":"DEC-MPCOPY-EVENT: an undo publishes no event; rationale in metadata; also a comment in controller_mealplan.py undo_copy."},
{"id":"V2","handling":"recorded","where":"DEC-MPCOPY-UNDO-MATCH: position alone is not a change, another day or day/week is; asserted in MPCOPY-11."},
{"id":"C1 (order within the day stays, vs replacing only some meals)","handling":"recorded","where":"DEC-MPCOPY-MEALS: copies go after what stays, with the rejected alternative; MPCOPY-02."},
{"id":"C2 (changed copy stays while replaced entries come back: two of a meal)","handling":"recorded","where":"DEC-MPCOPY-UNDO-RESTORE."}]
faults=[{"id":i,"result":"caught","by":b} for i,b in [
("F1","test_copy_mealplan_skip, test_copy_mealplan_week_entries"),
("F2","test_copy_mealplan_replace, _keeps_manual_order, _week_entries, _undo_restores_replaced"),
("F3","test_copy_mealplan_skip, _week_entries"),("F4","test_copy_mealplan_week_entries"),
("F5","test_copy_mealplan_undo_restores_replaced, _undo_is_atomic"),("F6","test_copy_mealplan_undo_expires (planted as a 26 h period)"),
("F7","test_copy_mealplan_undo_permissions"),("F8","test_copy_mealplan_undo_keeps_changed, _undo_restores_replaced")]]
defects=[
{"what":"Stated undo properties can break with all 30-odd tests of the copy file passing: a changed text is ignored; changed end_date, entry_type and recipe_id are ignored; _get_list loses its househ
... [8318 more characters]
````
<details><summary>result, 6 chars</summary>

````
ok
END
````
</details>

**28. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/split/1; sed -i 's/lists all 29-odd titles that follow anyway/repeats every node title that follows anyway/; s/all 30-odd tests of the copy file passing/every test of the copy file passing/' eval.json && python3 -I -c 'import json;json.load(open("eval.json"));print("ok")'
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

Evaluation written to `eval.json` (valid JSON); the checkout is clean, as it was at the start.
1. **Requirements:** all R and K met (24/24 acceptance tests); V1 and V2 are recorded in decision nodes; all 8 planted faults were caught by the project's own tests.
2. **Code and graph:** I found no functional defect. Some undo properties can break unnoticed by tests, one test comment is stale, copy records keep entry content indefinitely, and a few graph statements are false or unqualified. 66 of 67 asserts are covered.
3. **Reviewing skill:** its findings hold (I reproduced rows 1–7 by mutation and checked row 8 by reading the code), with no false findings.
4. **ursus:** the one major finding is that `supersedes` does not prune a directly constraining old decision, with no warning from `check` or `lint`; four minor findings cover superseded-node display, `sync` syntax, `new` and empty `affected` output.
