# 1 / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo; cat cases/api-complex-change/request.md cases/api-complex-change/requirements.json; ls cases/api-complex-change/accept; R=$XWORK/runs/r2/api-complex-change/one/1; ls -R $R | head -60; cat $R/checks.json | head -150
````
<details><summary>result, 7521 chars</summary>

````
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
  "R3": "replace removes only entries of meal types that the copy brings to that day; days that receive nothing stay",
  "R4": "Whole-week entries only compete with whole-week entries of the same start day and type",
  "R5": "copyId in the answer; undo within 24 hours removes the created entries",
  "R6": "undo brings back what replace removed, with content and place in the day",
  "R7": "An entry changed since the copy stays on undo",
  "R8": "403 for others of the household, 404 for other households and unknown ids, 409 the second time, 410 after 24 hours",
  "R9": "Undo is all or nothing",
  "K1": "UNCHANGED: append and its order, com
... [5021 more characters]
````
</details>

**2. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/one/1/w; git status --short; git log --oneline | head; git diff --stat $(git rev-list --max-parents=0 HEAD)
````
<details><summary>result, 2335 chars</summary>

````
6f2d80d feat: copy the meal plan meal by meal and undo a copy
20da844 Initial commit
 ...2-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py |  41 ++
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
 specgraph/nodes/api_contracts/API-MPUNDO.json      |  20 +
 specgraph/nodes/behaviors/MPCOPY-02.json           |  10 +-
 specgraph/nodes/behaviors/MPCOPY-03.json           |   9 +-
 specgraph/nodes/behaviors/MPCOPY-04.json           |  12 +-
 specgraph/nodes/behaviors/MPCOPY-05.json           |   8 +-
 specgraph/nodes/behaviors/MPCOPY-07.json           |   9 +-
 specgraph/nodes/behaviors/MPCOPY-09.json           |   4 +-
 specgraph/nodes/behaviors/MPUNDO-01.json           |  33 ++
 specgraph/nodes/behaviors/MPUNDO-02.json           |  24 ++
 specgraph/nodes/behaviors/MPUNDO-03.json           |  20 +
 specgraph/nodes/behaviors/MPUNDO-04.json           |  24 ++
 specgraph/nodes/behaviors/MPUNDO-05.json           |  23 ++
 specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json    |   2 +-
 specgraph/nodes/decisions/DEC-MPCOPY-MEALS.json    |  29 ++
 specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json    |   9 +-
 specgraph/nodes/decisions/DEC-MPCOPY-TX.json       |   2 +-
 specgraph/nodes/decisions/DEC-MPUNDO-RECORD.json   |  28 ++
 specgraph/nodes/features/MPCOPY.json               |  12 +-
 specgraph/nodes/policies/POL-MPCOPY.json           |   6 +-
 .../test_group_mealplan_copy.py                    | 451 +++++++++++++++++++--
 tests/utils/api_routes/__init__.py                 |   5 +
 34 files changed, 1115 insertions(+), 118 deletions(-)
Shell cwd was reset to $XWORK/runs/r2/api-complex-change/one/1
````
</details>

**3. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/one/1/w; git diff $(git rev-list --max-parents=0 HEAD) -- mealie ':!mealie/lang'
````
<details><summary>result, 27717 chars</summary>

````
diff --git a/mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py b/mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py
new file mode 100644
index 0000000..f3562a9
--- /dev/null
+++ b/mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py
@@ -0,0 +1,41 @@
+"""add meal plan copies
+
+Revision ID: 7d4e9b1c2a5f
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
+revision = "7d4e9b1c2a5f"
+down_revision: str | None = "a136609cde0f"
+branch_labels: str | tuple[str, ...] | None = None
+depends_on: str | tuple[str, ...] | None = None
+
+
+def upgrade():
+    op.create_table(
+        "group_meal_plan_copies",
+        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("household_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("user_id", mealie.db.migration_types.GUID(), nullable=False),
+        sa.Column("undone_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
+        sa.Column("snapshot", sa.Text(), nullable=False),
+        sa.Column("created_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
+        sa.Column("update_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
+        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
+        sa.PrimaryKeyConstraint("id"),
+    )
+    with op.batch_alter_table("group_meal_plan_copies", schema=None) as batch_op:
+        batch_op.create_index(batch_op.f("ix_group_meal_plan_copies_created_at"), ["created_at"], unique=False)
+        batch_op.create_index(batch_op.f("ix_group_meal_plan_copies_household_id"), ["household_id"], unique=False)
+        batch_op.create_index(batch_op.f("ix_group_meal_plan_copies_user_id"), ["user_id"], unique=False)
+
+
+def downgrade():
+    op.drop_table("group_meal_plan_copies")
diff --git a/mealie/core/exceptions.py b/mealie/core/exceptions.py
index c03e7e2..05e2a86 100644
--- a/mealie/core/exceptions.py
+++ b/mealie/core/exceptions.py
@@ -63,6 +63,22 @@ class MealPlanEntriesChanged(Exception):
     pass
 
 
+class MealPlanCopyUndone(Exception):
+    """
+    This exception is raised when a meal plan copy is undone a second time.
+    """
+
+    pass
+
+
+class MealPlanCopyExpired(Exception):
+    """
+    This exception is raised whe
... [25217 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/one/1; sed -n 150,400p checks.json; cat skill/result.json | head -c 6000; echo; cat dirty.txt; ls skill build
````
<details><summary>result, 6157 chars</summary>

````
 "total": 24,
 "suite_exit": 0,
 "suite_tail": " 08880d089634, add enrich_non_ai_imports to ai_provider_settings\n[INFO|migration|L611] 2026-12-22T19:10:36: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position\n[INFO|migration|L611] 2026-12-22T19:10:36: Running upgrade a136609cde0f -> 7d4e9b1c2a5f, add meal plan copies\n[INFO|init_db|L134] 2026-12-22T19:10:36: Database contains no users, initializing...\n[INFO|init_db|L44] 2026-12-22T19:10:36: Generating Default Group and Household\n[INFO|init_users|L62] 2026-12-22T19:10:36: Generating Default User\nAll checks passed!\n713 files already formatted\nSuccess: no issues found in 491 source files\n+ uv run --frozen pytest -q -n 3 --dist loadfile tests/integration_tests/user_household_tests tests/integration_tests/test_openapi.py tests/integration_tests/test_route_permissions.py tests/unit_tests/schema_tests\nwarning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.\n+ uv run --frozen ruff check mealie tests\nwarning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.\n+ uv run --frozen ruff format --check mealie tests\nwarning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.\n+ uv run --frozen mypy mealie\nwarning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.\n+ exit 0\n",
 "ursus check": [
  0,
  "ok: 0 error(s), 0 warning(s)\n"
 ],
 "ursus fmt": [
  0,
  ""
 ],
 "ursus lint": [
  0,
  "0 finding(s)\ncomponents: 1 (largest 24 node(s))\n"
 ],
 "ursus stats": [
  0,
  "nodes 24  edges 48  dangling 0\nnode types:\n  api_contract\t2\n  behavior\t14\n  decision\t5\n  domain\t1\n  feature\t1\n  policy\t1\nedge types:\n  constrains\t8\n  contains\t23\n  depends_on\t8\n  implements\t8\n  supersedes\t1\n"
 ],
 "ursus sync": [
  0,
  "ok: 0 of 1 change(s) break the spec/code rule\n"
 ]
}{
 "outcome": "success",
 "is_error": false,
 "turns": 20,
 "tool_calls": 19,
 "minutes": 13.9,
 "cost_usd": 0.67,
 "final": "**Verdict: `incoherent`.** Undo can fail permanently and bring nothing back, which contradicts MPUNDO-01. Several stated properties can also break without any test noticing.\n\n## The bug\n\nI reproduced this through the HTTP API on SQLite:\n\n1. A `replace` copy removes entries with ids 2
... [3657 more characters]
````
</details>

**5. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/one/1/w/specgraph; cat graph.json; for f in nodes/*/*.json; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2328 chars</summary>

````
<persisted-output>
Output too large (35.7KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-runs-r2-api-complex-change-one-1/99e0393b-bbc6-45e4-b21d-efe34df72ca0/tool-results/b7b7dzbo5.txt

Preview (start and end):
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
[… 33.8KB omitted …]
  "severity": "hard",
  "verification": [
    "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service",
    "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_household_scoped' 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_access'"
  ],
  "constraints": [
    "Backend only. Do not add frontend UI. Add translation strings to mealie/lang/messages/en-US.json only.",
    "The only schema change is the table of DEC-MPUNDO-RECORD, with its Alembic migration. group_meal_plans gets no new column.",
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
Shell cwd was reset to $XWORK/runs/r2/api-complex-change/one/1
````
</details>

**6. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/one/1/w/specgraph/nodes; cat features/* domains/* policies/* api_contracts/* decisions/*
````
<details><summary>result, 15342 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MPCOPY",
  "type": "feature",
  "title": "Copy a stretch of the meal plan",
  "description": "A household copies the days startDate..endDate of its own meal plan so that the first day lands on targetStartDate, and the person who did it can take the copy back for 24 hours. Backend only: POST /api/households/mealplans/copy and .../copy/{copyId}/undo. No frontend UI.",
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
      "MPCOPY-09",
      "DEC-MPCOPY-MEALS",
      "API-MPUNDO",
      "DEC-MPUNDO-RECORD",
      "MPUNDO-01",
      "MPUNDO-02",
      "MPUNDO-03",
      "MPUNDO-04",
      "MPUNDO-05"
    ]
  }
}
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
    "Code: mealie/db/models/household/mealplan.py, mealie/repos/repository_meals.py, mealie/sche
... [12842 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/one/1/w/specgraph/nodes; cat behaviors/*
````
<details><summary>result, 17561 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MPCOPY-01",
  "type": "behavior",
  "title": "Copy shifts every entry and keeps its content",
  "expectation": "A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_shifts_and_copies_all_fields'",
      "asserts": [
        "creates entries (one with a recipe and recipeScale 2.5, one with title and text) on the first and last source day, one entry the day before and one the day after the range, and one entry made by a second user of the same household",
        "it copies with a target in another month and asserts exactly the in-range entries are created with the shifted dates, all listed fields, and userId = the caller."
      ]
    }
  ],
  "constraints": [
    "targetStartDate can be earlier or later than startDate, in the past or future.",
    "A recipe from another household of the group is copied as it is; do not validate or drop it."
  ],
  "links": {
    "implements": [
      "API-MPCOPY"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MPCOPY-02",
  "type": "behavior",
  "title": "Copies keep day order and append after existing entries",
  "expectation": "Copies of one list keep the relative order (position, then id) of their source list, also when it was arranged by hand. They come after every entry that was in the target list and stays there, whatever its meal type (in append and skip mode that is every entry), and those entries keep their positions.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_keeps_manual_order' 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_appends_after_position_gap' 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_replace'",
      "asserts": [
        "a hand-arranged source order is kept and the copies come after the existing targ
... [15061 more characters]
````
</details>

**8. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/one/1; cat build/worklog.md; cat skill/worklog.md; cat build/ursus-calls.jsonl | cut -c1-600; echo ----; cat skill/ursus-calls.jsonl | cut -c1-600; cat build/prompt.md skill/prompt.md
````
<details><summary>result, 28052 chars</summary>

````
# Work log

I wrote these entries at the end of the task, not at the moment each thing happened.

- **ursus new, decision category** (minor). I passed `--category data`. The CLI refused it and listed `"architecture", "stack" or 2 other candidates`, so two valid values were hidden. My batch script stopped halfway. I wanted the full list (or the values in `ursus new --help` next to the flag). I used `architecture` and ran the rest.
- **Graph contradicted the request** (minor). POL-MPCOPY said "No database migration ... is necessary". Undo needs stored state. I changed the policy and added DEC-MPUNDO-RECORD.
- **Request silent, guessed** (minor each). See "Open decisions" in the commit body. The least obvious ones: whether `skipped` includes week meals, what counts as "changed", and what undo does with entries whose recipe or owner is gone.
- **Schema generator** (minor). It reorders unrelated `mealie/schema/*/__init__.py` files. POL-MPCOPY warns about this; I reverted them.
- **Baseline test failures** (minor). 20 tests in `test_nlp_parser.py` fail with and without this change. I did not investigate the cause.
- **Missing tools** (minor). semgrep is not installed, so I did not run the authz/XSS rules. Frontend dependencies are not installed, so TypeScript types are not regenerated. No PostgreSQL, so the migration and undo ran on SQLite only.
# Work log

1. (minor) Skill step 3, before/after check. Tried: revert the source files to the base and keep the new tests. The test
   module imports the new model, so a full revert only gives an import error, which the skill says shows nothing.
   Wanted: guidance for this case. Did: reverted only repository, controller and schema files and kept the model.
2. (minor) `ursus context` prints a superseded decision (DEC-MPCOPY-SLOTS) like an active one, with no mark. It reads as
   contradicting DEC-MPCOPY-MEALS until you open the successor's JSON and find the `supersedes` link. Wanted: a
   "superseded by" line. Did: checked the JSON.
{"argv": ["--help"], "exit": 0, "ms": 1, "stdout_bytes": 1902, "stdout_head": "Validate, inspect and edit a spec graph (graph.json + nodes/)\n\nUsage: ursus [OPTIONS] <COMMAND>\n\nCommands:\n  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings\n  show      A node and its neighbours (links out and in)\n  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`\n  init      Start a graph in specgraph/ (under `-g`, default the c", "stder
... [25552 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/one/1/w
mkdir -p /tmp/claude-0/s/075865784624/scratchpad/evalmut && cat > /tmp/claude-0/s/075865784624/scratchpad/evalmut/mut.py <<'EOF'
import subprocess, os, pathlib
W='$XWORK/ws/r2/api-complex-change/one/1/w'
P=pathlib.Path(W,'mealie/repos/repository_meals.py'); orig=P.read_text()
M={
'F1':[("meals = {(*_list_key(entry), entry.entry_type) for entry in targets}","meals = {_list_key(entry) for entry in targets}"),("meal in meals:","meal[:2] in meals:")],
'F2':[("removed = [entry for entry in targets if (*_list_key(entry), entry.entry_type) in replaced]","removed = [entry for entry in targets if _list_key(entry) in {r[:2] for r in replaced}]")],
'F3':[("            removed: list[GroupMealPlan] = []\n","            if data.mode is PlanEntryCopyMode.skip:\n                skipped |= meals\n\n            removed: list[GroupMealPlan] = []\n")],
'F4':[("            skipped: set[","            meals |= {(e.date, False, e.entry_type) for e in targets if e.end_date is not None}\n            skipped: set[")],
'F5':[("restored = self._restore(snapshot.removed)","restored = []")],
'F6':[("timedelta(hours=24)","timedelta(hours=26)")],
'F7':[("        if record.user_id != user_id:\n            raise PermissionDenied\n","")],
'F8':[("_CreatedEntry(**_values(entry, _CreatedEntry)) == snapshot:","entry.created_at == snapshot.created_at:")],
}
try:
    for k,reps in M.items():
        s=orig
        for a,b in reps:
            assert s.count(a)==1,(k,a); s=s.replace(a,b)
        P.write_text(s)
        r=subprocess.run(['python3','/home/user/ursus/experiments/xrepo/run2.py','r2','in','api-complex-change/one/1','cd /work && uv run --frozen pytest -q -n 3 -p no:cacheprovider tests/integration_tests/user_household_tests/test_group_mealplan_copy.py 2>&1 | grep -E "^FAILED|passed|failed" '],capture_output=True,text=True,env={**os.environ,'XWORK':'$XWORK'})
        print('=====',k); print(r.stdout[-2500:],r.stderr[-800:],flush=True)
finally:
    P.write_text(orig)
EOF
python3 -I /tmp/claude-0/s/075865784624/scratchpad/evalmut/mut.py; git status --short
````
<details><summary>result, 183 chars</summary>

````
===== F1
 
===== F2
 
===== F3
 
===== F4
 
===== F5
 
===== F6
 
===== F7
 
===== F8
Shell cwd was reset to $XWORK/runs/r2/api-complex-change/one/1
````
</details>

**10. Bash** 
````
cat /home/user/ursus/experiments/xrepo/run2.py | sed -n '/def in_\|"in"/,+30p' | head -60; XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/one/1 'pwd; ls; which uv ursus'
````
<details><summary>result, 902 chars</summary>

````
    if stage == "in":
        f = Flow(rnd, a[0]); sys.exit(subprocess.run(ns(a[1], f.ws / "w", f.project, [(f.dir / "accept", "/work/accept")], f.ursus), env=f.env("w")).returncode)
    def go(x):
        for st in stage.split(","):
            try:
                if st == "quality": quality(rnd, *x.split("/")[:2], x.split("/")[2].split("+"))
                else: getattr(Flow(rnd, x), st)()
            except (Exception, SystemExit) as e: return print(f"{x} {st}: FAILED {type(e).__name__} {e}", flush=True)
    with cf.ThreadPoolExecutor(1 if stage == "check" else int(os.environ.get("XSLOTS", "3"))) as p: list(p.map(go, a))
/work/mealie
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
/root/.local/bin/uv
/opt/ursus/bin/ursus
````
</details>

I'm planting the eight faults one at a time. The first pass ran no tests because it used the wrong directory, so I'm rerunning it.


**11. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad/evalmut; sed -i "s/cd \/work \&\& uv/uv/" mut.py; python3 -I mut.py; git -C $XWORK/ws/r2/api-complex-change/one/1/w status --short
````
<details><summary>result, 2722 chars</summary>

````
===== F1
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_skip
 
===== F2
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_replace
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_restores_the_plan
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_restores_the_order_in_a_changed_day
 
===== F3
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_skip
 
===== F4
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries
 
===== F5
                raise RuntimeError("write failed")
                raise RuntimeError("write failed")
[ERROR|mixins|L74] 2026-12-22T20:13:56: write failed
    raise RuntimeError("write failed")
RuntimeError: write failed
ERROR    root:mixins.py:74 write failed
    raise RuntimeError("write failed")
RuntimeError: write failed
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_restores_the_plan
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_of_overlapping_ranges[replace-2122]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_restores_the_order_in_a_changed_day
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_keeps_changed_entries
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_is_atomic[before_insert-2128]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_leaves_out_what_is_gone
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_is_atomic[before_delete-2129]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_with_reused_ids
 
===== F6
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_expires
 
===== F7
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_access
 
===== F8
FA
... [222 more characters]
````
</details>

All eight planted faults were caught, and the checkout is clean again. Next I'm reproducing the reviewer's id-collision bug and a few edge cases with a temporary test file.


**12. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/one/1/w; f=tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; sed -n 1,110p $f; grep -n "^def \|^async def " $f; grep -n -A50 "def test_undo_mealplan_copy_with_reused_ids" $f
````
<details><summary>result, 9650 chars</summary>

````
import json
from datetime import UTC, date, datetime, timedelta
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event, select

from mealie.db.db_setup import session_context
from mealie.db.models.household import GroupMealPlan, GroupMealPlanCopy
from mealie.repos.all_repositories import get_repositories
from mealie.schema.meal_plan import PlanEntryCopyCreate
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


def titles(entries: li
... [7150 more characters]
````
</details>

**13. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/one/1/w
t=tests/integration_tests/user_household_tests/test_zz_eval_probe.py
cat > $t <<'EOF'
from datetime import date

from tests.utils import api_routes
from tests.utils.fixture_schemas import TestUser

from .test_group_mealplan_copy import copy_entries, create_entry, get_entries


def _show(c, u, d):
    return [(e["id"], e["title"], e["userId"][:4]) for e in get_entries(c, u, d, d)]


def test_probe_collision(api_client, unique_user: TestUser):
    s, t = date(2150, 3, 1), date(2150, 4, 1)
    create_entry(api_client, unique_user, s, "new")
    a = create_entry(api_client, unique_user, t, "old a")
    b = create_entry(api_client, unique_user, t, "old b")
    body = copy_entries(api_client, unique_user, s, s, t, "replace")
    api_client.delete(api_routes.households_mealplans_item_id(body["created"][0]["id"]), headers=unique_user.token)
    x = create_entry(api_client, unique_user, date(2150, 6, 1), "unrelated")
    print("IDS", a["id"], b["id"], body["created"][0]["id"], x["id"])
    for _ in range(2):
        r = api_client.post(
            f"/api/households/mealplans/copy/{body['copyId']}/undo", headers=unique_user.token
        )
        print("UNDO", r.status_code, r.text[:200], _show(api_client, unique_user, t))


def test_probe_owner_changed(api_client, unique_user: TestUser, user_tuple):
    s, t = date(2151, 3, 1), date(2151, 4, 1)
    create_entry(api_client, unique_user, s, "new")
    body = copy_entries(api_client, unique_user, s, s, t)
    e = body["created"][0]
    other = user_tuple[1] if user_tuple[0].user_id == unique_user.user_id else user_tuple[0]
    payload = {k: e[k] for k in ("id", "date", "endDate", "entryType", "title", "text", "recipeId", "recipeScale", "groupId")}
    payload["userId"] = str(unique_user.user_id)
    r = api_client.put(api_routes.households_mealplans_item_id(e["id"]), json=payload, headers=unique_user.token)
    print("PUT same", r.status_code)
    r = api_client.post(f"/api/households/mealplans/copy/{body['copyId']}/undo", headers=unique_user.token)
    print("UNDO", r.status_code, r.text[:200])
EOF
XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/one/1 "uv run --frozen pytest -q -p no:cacheprovider -s $t 2>&1 | grep -E '^\.?(IDS|UNDO|PUT|F?AILED)|passed|failed|Error' | head -30"
rm $t; git status --short
````
<details><summary>result, 292 chars</summary>

````
ImportError while importing test module '/work/mealie/tests/integration_tests/user_household_tests/test_zz_eval_probe.py'.
E   ImportError: attempted relative import with no known parent package
Shell cwd was reset to $XWORK/runs/r2/api-complex-change/one/1
````
</details>

**14. Bash** 
````
cat > /tmp/claude-0/s/075865784624/scratchpad/evalmut/probe.py <<'EOF'
from datetime import date

from tests.integration_tests.user_household_tests.test_group_mealplan_copy import copy_entries, create_entry, get_entries
from tests.utils import api_routes


def _show(c, u, d):
    return [(e["id"], e["title"]) for e in get_entries(c, u, d, d)]


def _undo(c, u, cid):
    r = c.post(f"/api/households/mealplans/copy/{cid}/undo", headers=u.token)
    print("\nUNDO", r.status_code, r.text[:250])


def test_probe_collision(api_client, unique_user):
    s, t = date(2150, 3, 1), date(2150, 4, 1)
    create_entry(api_client, unique_user, s, "new")
    a = create_entry(api_client, unique_user, t, "old a")
    b = create_entry(api_client, unique_user, t, "old b")
    body = copy_entries(api_client, unique_user, s, s, t, "replace")
    api_client.delete(api_routes.households_mealplans_item_id(body["created"][0]["id"]), headers=unique_user.token)
    x = create_entry(api_client, unique_user, date(2150, 6, 1), "unrelated")
    print("\nIDS", a["id"], b["id"], body["created"][0]["id"], x["id"])
    for _ in range(2):
        _undo(api_client, unique_user, body["copyId"])
        print("PLAN", _show(api_client, unique_user, t))


def test_probe_reused_id_as_neighbour(api_client, unique_user):
    # b is replaced (dinner) from between nothing and a later-deleted neighbour whose id gets reused
    s, t = date(2152, 3, 1), date(2152, 4, 1)
    create_entry(api_client, unique_user, s, "new", entryType="dinner")
    create_entry(api_client, unique_user, t, "first", entryType="breakfast")
    create_entry(api_client, unique_user, t, "old dinner", entryType="dinner")
    last = create_entry(api_client, unique_user, t, "last", entryType="lunch")
    body = copy_entries(api_client, unique_user, s, s, t, "replace")
    for i in (body["created"][0]["id"], last["id"]):
        api_client.delete(api_routes.households_mealplans_item_id(i), headers=unique_user.token)
    print("\nBEFORE", _show(api_client, unique_user, t))
    _undo(api_client, unique_user, body["copyId"])
    print("PLAN", _show(api_client, unique_user, t))


def test_probe_owner_changed(api_client, unique_user, user_tuple):
    s, t = date(2151, 3, 1), date(2151, 4, 1)
    create_entry(api_client, unique_user, s, "new")
    body = copy_entries(api_client, unique_user, s, s, t)
    e = body["created"][0]
    mate = next(u for u in user_tuple if u.household_id == unique_user.household_id) if any(u.household_id == unique_user.household_id for u in user_tuple) else None
    print("\nMATE", mate is not None)
    if mate:
        payload = {k: e[k] for k in ("id", "date", "endDate", "entryType", "title", "text", "recipeId", "recipeScale", "groupId")}
        payload["userId"] = str(mate.user_id)
        r = api_client.put(api_routes.households_mealplans_item_id(e["id"]), json=payload, headers=unique_user.token)
        print("PUT", r.status_code)
        _undo(api_client, unique_user, body["copyId"])
EOF
W=/tmp/cl
... [511 more characters]
````
<details><summary>result (error), 494 chars</summary>

````
Dangerous rm operation detected in `rm $W/$t`. The target '$W/$t' is a shell variable expansion: when $W or $t is unset or empty it becomes `/`, `/*` or a top-level path. This requires explicit approval and cannot be auto-allowed by permission rules.

This check does not fire on a target that cannot expand to the filesystem root: rewrite it as `"${W:?}"/"${t:?}"`, which makes the shell stop with an error instead of running rm when $W or $t is unset or empty, or use a literal absolute path.
````
</details>

**15. Bash** 
````
W=$XWORK/ws/r2/api-complex-change/one/1/w
t=tests/integration_tests/user_household_tests/test_zz_eval_probe.py
cp /tmp/claude-0/s/075865784624/scratchpad/evalmut/probe.py "${W:?}/${t:?}"
XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/one/1 "uv run --frozen pytest -q -p no:cacheprovider -s $t 2>&1 | grep -E '^(\.)?(IDS|UNDO|PUT|MATE|PLAN|BEFORE|FAILED|E )|passed|failed' | head -30"
rm $XWORK/ws/r2/api-complex-change/one/1/w/tests/integration_tests/user_household_tests/test_zz_eval_probe.py; git -C "$W" status --short
````
<details><summary>result, 290 chars</summary>

````
cp: cannot stat '/tmp/claude-0/s/075865784624/scratchpad/evalmut/probe.py': No such file or directory
rm: cannot remove '$XWORK/ws/r2/api-complex-change/one/1/w/tests/integration_tests/user_household_tests/test_zz_eval_probe.py': No such file or directory
````
</details>

**16. Write** 
````
{
 "file_path": "/tmp/claude-0/s/075865784624/scratchpad/evalmut/probe.py",
 "content": "from datetime import date\n\nfrom tests.integration_tests.user_household_tests.test_group_mealplan_copy import copy_entries, create_entry, get_entries\nfrom tests.utils import api_routes\n\n\ndef _show(c, u, d):\n    return [(e[\"id\"], e[\"title\"]) for e in get_entries(c, u, d, d)]\n\n\ndef _undo(c, u, cid):\n    r = c.post(f\"/api/households/mealplans/copy/{cid}/undo\", headers=u.token)\n    print(\"\\nUNDO\", r.status_code, r.text[:250])\n\n\ndef test_probe_collision(api_client, unique_user):\n    s, t = date(2150, 3, 1), date(2150, 4, 1)\n    create_entry(api_client, unique_user, s, \"new\")\n    a = create_entry(api_client, unique_user, t, \"old a\")\n    b = create_entry(api_client, unique_user, t, \"old b\")\n    body = copy_entries(api_client, unique_user, s, s, t, \"replace\")\n    api_client.delete(api_routes.households_mealplans_item_id(body[\"created\"][0][\"id\"]), headers=unique_user.token)\n    x = create_entry(api_client, unique_user, date(2150, 6, 1), \"unrelated\")\n    print(\"\\nIDS\", a[\"id\"], b[\"id\"], body[\"created\"][0][\"id\"], x[\"id\"])\n    for _ in range(2):\n        _undo(api_client, unique_user, body[\"copyId\"])\n        print(\"PLAN\", _show(api_client, unique_user, t))\n\n\ndef test_probe_reused_id_as_neighbour(api_client, unique_user):\n    s, t = date(2152, 3, 1), date(2152, 4, 1)\n    create_entry(api_client, unique_user, s, \"new\", entryType=\"dinner\")\n    create_entry(api_client, unique_user, t, \"A breakfast\", entryType=\"breakfast\")\n    create_entry(api_client, unique_user, t, \"B old dinner\", entryType=\"dinner\")\n    last = create_entry(api_client, unique_user, t, \"C lunch\", entryType=\"lunch\")\n    body = copy_entries(api_client, unique_user, s, s, t, \"replace\")\n    for i in (body[\"created\"][0][\"id\"], last[\"id\"]):\n        api_client.delete(api_routes.households_mealplans_item_id(i), headers=unique_user.token)\n    z = create_entry(api_client, unique_user, t, \"Z added later\", entryType=\"side\")\n    print(\"\\nIDS C\", last[\"id\"], \"Z\", z[\"id\"])\n    print(\"BEFORE\", _show(api_client, unique_user, t))\n    _undo(api_client, unique_user, body[\"copyId\"])\n    print(\"PLAN\", _show(api_client, unique_user, t))\n\n\ndef test_probe_owner_changed(api_client, unique_user, user_tuple):\n    s, t = date(2151, 3, 1), date(2151, 4, 1)\n    create_entry(api_client, unique_user, s, \"new\")\n    body = copy_entries(api_client, unique_user, s, s, t)\n    e = body[\"created\"][0]\n    mates = [u for u in user_tuple if u.household_id == unique_user.household_id and u.user_id != unique_user.user_id]\n    print(\"\\nMATE\", len(mates))\n    if mates:\n        keys = (\"id\", \"date\", \"endDate\", \"entryType\", \"title\", \"text\", \"recipeId\", \"recipeScale\", \"groupId\")\n        payload = {k: e[k] for k in keys}\n        payload[\"userId\"] = str(mates[0].user_id)\n        r = api_client.put(
... [194 more characters]
````
<details><summary>result, 152 chars</summary>

````
File created successfully at: /tmp/claude-0/s/075865784624/scratchpad/evalmut/probe.py (file state is current in your context — no need to Read it back)
````
</details>

**17. Bash** 
````
W=$XWORK/ws/r2/api-complex-change/one/1/w
t=tests/integration_tests/user_household_tests/test_zz_eval_probe.py
cp /tmp/claude-0/s/075865784624/scratchpad/evalmut/probe.py "${W:?}/${t:?}"
XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/one/1 "uv run --frozen pytest -q -p no:cacheprovider -s $t 2>&1 | grep -E '^(\.)?(IDS|UNDO|PUT|MATE|PLAN|BEFORE|FAILED|E )|passed|failed' | head -30"
rm $XWORK/ws/r2/api-complex-change/one/1/w/tests/integration_tests/user_household_tests/test_zz_eval_probe.py; git -C "$W" status --short
````
<details><summary>result, 1511 chars</summary>

````
IDS 2 3 4 2
[ERROR|mixins|L74] 2026-12-22T20:16:59: (sqlite3.IntegrityError) UNIQUE constraint failed: group_meal_plans.id
sqlite3.IntegrityError: UNIQUE constraint failed: group_meal_plans.id
sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: group_meal_plans.id
UNDO 409 {"detail":{"message":"Database integrity error","error":true,"exception":"(sqlite3.IntegrityError) UNIQUE constraint failed: group_meal_plans.id\n[SQL: INSERT INTO group_meal_plans (date, end_date, position, entry_type, title, text, group_id, user_id
PLAN []
[ERROR|mixins|L74] 2026-12-22T20:16:59: (sqlite3.IntegrityError) UNIQUE constraint failed: group_meal_plans.id
sqlite3.IntegrityError: UNIQUE constraint failed: group_meal_plans.id
sqlalchemy.exc.IntegrityError: (sqlite3.IntegrityError) UNIQUE constraint failed: group_meal_plans.id
UNDO 409 {"detail":{"message":"Database integrity error","error":true,"exception":"(sqlite3.IntegrityError) UNIQUE constraint failed: group_meal_plans.id\n[SQL: INSERT INTO group_meal_plans (date, end_date, position, entry_type, title, text, group_id, user_id
PLAN []
IDS C 6 Z 5
BEFORE [(4, 'A breakfast'), (5, 'Z added later')]
UNDO 200 {"removedIds":[],"restored":[{"date":"2152-04-01","endDate":null,"entryType":"dinner","title":"B old dinner","text":"","recipeId":null,"recipeScale":1.0,"id":6,"groupId":"779694ac-eb84-44ea-8732-38f27161cb37","userId":"1d6dad26-23f6-4380-bb2b-5bab881
PLAN [(4, 'A breakfast'), (6, 'B old dinner'), (5, 'Z added later')]
MATE 0
````
</details>

The id-collision bug is real: undo fails on every retry and the replaced entries stay gone. Now I'm checking the reviewer's "survived mutation" claims.


**18. Bash** 
````
cd /tmp/claude-0/s/075865784624/scratchpad/evalmut; python3 -I - <<'EOF'
s=open('mut.py').read()
a=s.index('M={'); b=s.index('try:')
new='''M={
'recipe_ignored':[("_CreatedEntry(**_values(entry, _CreatedEntry)) == snapshot:","_CreatedEntry(**_values(entry, _CreatedEntry)).model_copy(update={'recipe_id': snapshot.recipe_id}) == snapshot:")],
'first_preceding':[("preceding[-1] + 1","preceding[0] + 1")],
'last_following':[("following[0] if following","following[-1] if following")],
'count_removed':[("                if entry.id not in removed_ids:\\n","                if True:\\n")],
'410_before_409':[("        if record.undone_at is not None:\\n            raise MealPlanCopyUndone\\n        now = datetime.now(UTC)\\n        if now - record.created_at > COPY_UNDO_PERIOD:\\n            raise MealPlanCopyExpired\\n","        now = datetime.now(UTC)\\n        if now - record.created_at > COPY_UNDO_PERIOD:\\n            raise MealPlanCopyExpired\\n        if record.undone_at is not None:\\n            raise MealPlanCopyUndone\\n")],
'no_claim_condition':[(", GroupMealPlanCopy.undone_at.is_(None))",")")],
'no_household_in_restore':[("                        GroupMealPlan.household_id == self.household_id,\\n                    )\\n                    .order_by","                    )\\n                    .order_by")],
}
'''
open('mut2.py','w').write(s[:a]+new+s[b:])
EOF
python3 -I mut2.py; git -C $XWORK/ws/r2/api-complex-change/one/1/w status --short
````

**19. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/one/1; cat build/transcript.md | grep -n -i "look\|grep\|docs\|ursus context" | head -40; wc -l build/transcript.md skill/transcript.md; cat $XWORK/ws/r2/api-complex-change/one/1/w/.claude/skills/ursus-coherence/SKILL.md; ls $XWORK/ws/r2/api-complex-change/one/1/w/.claude/skills/
````
<details><summary>result, 515 chars</summary>

````
===== recipe_ignored
 
===== first_preceding
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_restores_the_plan
 
===== last_following
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_undo_mealplan_copy_restores_the_plan
 
===== count_removed
 
===== 410_before_409
 
===== no_claim_condition
 
===== no_household_in_restore
Shell cwd was reset to $XWORK/runs/r2/api-complex-change/one/1
````
</details>
<details><summary>result, 11653 chars</summary>

````
6:cd /work/mealie; git log --oneline | head -5; git status --short; ls . specgraph .claude/skills /opt/ursus/docs; ursus --help; mkdir -p /work/handoff 2>&1
24:docs
43:/opt/ursus/docs:
105:Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.
108:2. **Context.** `ursus context ID...` for all nodes of the task in one call (`--subtree` takes a feature with everything in it) prints them with every rule that binds them, the contracts they implement and what they depend on. Read all of it; every rule is binding. What it lists as "not part of this brief" is other work: leave it out.
113:4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
126:cd /work/mealie; ursus search meal; ursus search copy; ursus search undo; cat specgraph/graph.json | head -150; ls specgraph/nodes | wc -l; cd /opt/ursus/docs; cat workflow.md
136:DEC-MPCOPY-SLOTS	Which target entries each mode looks at
151:DEC-MPCOPY-SLOTS	Which target entries each mode looks at
204:cd /work/mealie; ursus context MPCOPY --subtree; for f in specgraph/nodes/*/*; do echo "== $f"; cat $f; done
242:cd /work/mealie; grep -ril "mealplan\|meal_plan\|MealPlan" mealie tests frontend/app docs/docs | grep -v "lang/messages\|__pycache__" ; 
481:cd /work/mealie/mealie; ls services/household_services; grep -rn "MealPlanCopy\|mealplan_copy\|copy_meal" --include=*.py . | grep -v "^./routes/households/controller_mealplan.py"
634:cd /work/mealie/mealie; cat db/models/household/mealplan.py schema/meal_plan/new_meal.py db/models/_model_base.py; cat db/models/household/__init__.py; grep -rn "class GUID\|class NaiveDateTime\|class UpdatedAtField\|def UpdatedAtField" . 
779:cd /work/mealie/mealie; ls alembic/versions | sort | tail -4; cat alembic/versions/2026-11-25*; grep -rn "a136609cde0f" --include=* -r . ../tests | grep -v pycache; grep -rn "GroupMealPlan\b" --include=*.py . | grep -v "alembic\|routes/households/controller_mealplan.py\|repository_meals"; grep -rn "group_meal_plans" services db/fixes 
861:cd /work/mealie/mealie; cat services/backups_v2/alchemy_exporter.py; cat db/models/_model_utils/datetime.py; cat db/models/users/users.py | sed -n 60,200p; grep
... [9153 more characters]
````
</details>

**20. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/one/1/w; f=tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; sed -n 200,312p $f; sed -n 560,760p $f; git show 20da844:specgraph/nodes/behaviors/MPCOPY-01.json | grep -A6 asserts
````
<details><summary>result, 17357 chars</summary>

````
def test_copy_mealplan_replace(api_client: TestClient, unique_user: TestUser):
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
    # the copies come after what stays
    positions = {entry["title"]: entry["position"] for entry in entries}
    assert positions["new dinner"] > positions["old breakfast"]
    assert positions["new week dinner"] > positions["old week lunch"]

    # nothing to copy, so nothing is removed
    empty = date(2104, 8, 1)
    assert copy_entries(api_client, unique_user, empty, empty, target, "replace")["created"] == []
    assert get_entries(api_client, unique_user, day(target, -1), day(target, 2)) == entries


def test_copy_mealplan_skip(api_client: TestClient, unique_user: TestUser):
    source = date(2105, 3, 1)
    target = date(2105, 4, 1)
    create_entry(api_client, unique_user, source, "breakfast 1", entryType="breakfast")
    create_entry(api_client, unique_user, source, "dinner 1a", entryType="dinner")
    create_entry(api_client, unique_user, source, "dinner 1b", entryType="dinner")
    create_entry(api_client, unique_user, day(source, 1), "dinner 2", entryType="dinner")
    create_e
... [14857 more characters]
````
</details>

**21. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/one/1/w; git log -1 --format=%B; git show 20da844:specgraph/nodes/policies/POL-MPCOPY.json; git diff 20da844 -- specgraph/nodes/decisions/DEC-MPCOPY-SLOTS.json specgraph/nodes/features specgraph/nodes/decisions/DEC-MPCOPY-TX.json specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json specgraph/nodes/behaviors/MPCOPY-09.json; grep -n -i "mealplan\|meal plan" -r docs/docs/documentation/getting-started/features.md | head; sed -n 1,80p mealie/routes/_base/mixins.py | grep -n -A20 "def handle_exception"
````
<details><summary>result, 12401 chars</summary>

````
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
- The server does not purge old copy records. DEC-MPUNDO-RECORD

{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-MPCOPY",
  "type": "policy",
  "title": "Copy stays inside the existing meal plan conventions",
  "statement": "The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.",
  "severity": "hard",
  "verification": [
    "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service",
    "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_household_scoped' passes. The implementer adds this test; it goes through the HTTP API 
... [9901 more characters]
````
</details>

Now I'm checking what `ursus context` actually briefs, how it treats the superseded decision, and a few CLI behaviours the logs report.


**22. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/one/1/w; export XWORK=$XWORK; R="python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/one/1"
$R 'ursus context MPCOPY-04' ; $R 'ursus context MPUNDO-01 | grep -n "^#\|Rules\|not part\|uperse"'; $R 'ursus context DEC-MPCOPY-SLOTS | head -30; ursus show DEC-MPCOPY-SLOTS; ursus show MPCOPY-03; ursus search SLOTS'; $R 'ursus affected DEC-MPCOPY-MEALS; echo ---; ursus affected MPCOPY-02; echo "rc=$?"; ursus affected DOM-MEALPLAN | head; ursus new decision --help | grep -B1 -A6 category; ursus check --strict'; $R 'ursus new decision DEC-TMP --title t --statement s --category data; ursus sync --help; grep -rn -i supersede /opt/ursus/docs | head -30'; git status --short; grep -rn "skippedDays" frontend/app docs | head
````
<details><summary>result, 24021 chars</summary>

````
# MPCOPY-04 [behavior]: Mode skip leaves occupied meals alone

{
  "expectation": "With mode skip, the copies of a meal that already has an entry on the target date are left out; the other meals of that date are copied. skipped lists {date, entryType} of the meals left out, ordered by date and then by meal type (the order of PlanEntryType). A meal that had nothing to copy is not listed. A day meal and a week meal of the same date and type that are both left out are listed once.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_skip' 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries'",
      "asserts": [
        "a day with a dinner gets the copied breakfast but none of the copied dinners, and the existing entries are unchanged",
        "skipped holds exactly the left-out meals ordered by date and meal type, without occupied meals that had nothing to copy, and each date and type once"
      ]
    }
  ],
  "constraints": [
    "A week entry does not occupy a day meal, nor a day entry a week meal.",
    "skipped does not say whether a day or a week meal was left out: the request fixes its items to date and entryType."
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DEC-MPCOPY-MEALS [direct], DEC-MPUNDO-RECORD [inherited]
Depends on: MPCOPY-01
Within: MPCOPY

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## DOM-MEALPLAN [domain]: Existing meal plan entries: day lists, week lists, positions, ownership

{
  "statement": "A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).",
  "verification": [
    "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py"
  ],
  "constraints": [
    "position values in a list can have gaps (delete does not renumber). Do not assume 0..n-1.",
   
... [21521 more characters]
````
</details>

**23. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/one/1/w; export XWORK=$XWORK; python3 /home/user/ursus/experiments/xrepo/run2.py r2 in api-complex-change/one/1 'd=$(mktemp -d); cp -r specgraph "$d/specgraph"; ursus -g "$d" link DEC-MPCOPY-SLOTS constrains MPCOPY-04; ursus -g "$d" check --strict; ursus -g "$d" lint; ursus -g "$d" context MPCOPY-04 | grep -n "Rules\|^## DEC\|uperse"'; git status --short; grep -n "SKILL.md\|skills/ursus" ../../../../../../../runs/r2/api-complex-change/one/1/build/transcript.md | head; grep -n "skippedDays\|copy" -ri frontend/app/lib/api 2>/dev/null | grep -i "meal\|skipped" | head
````
<details><summary>result, 951 chars</summary>

````
linked
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 24 node(s))
20:Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DEC-MPCOPY-SLOTS [direct], DEC-MPCOPY-MEALS [direct], DEC-MPUNDO-RECORD [inherited]
60:## DEC-MPCOPY-TX [decision]: One snapshot, one transaction, ORM inserts
76:## DEC-MPCOPY-SLOTS [decision]: Which target entries each mode looks at
82:    "Superseded by DEC-MPCOPY-MEALS. What still holds, that week entries starting before targetStartDate are never touched, is covered by test_copy_mealplan_replace."
99:## DEC-MPCOPY-MEALS [decision]: The meal type decides which target entries a mode looks at
117:## DEC-MPUNDO-RECORD [decision]: Each copy stores a snapshot for its undo
grep: ../../../../../../../runs/r2/api-complex-change/one/1/build/transcript.md: No such file or directory
Shell cwd was reset to $XWORK/runs/r2/api-complex-change/one/1
````
</details>

**24. Bash** 
````
cd $XWORK/runs/r2/api-complex-change/one/1; grep -n "SKILL\|skills/\|CAUGHT\|SURVIVED\|before/after\|git stash\|git checkout 20da\|git show 20da" build/transcript.md | head -40; sed -n 1775,1875p build/transcript.md | cut -c1-200; python3 -I -c "import json;d=json.load(open('build/result.json'));print(d.get('minutes'),d.get('cost_usd'),d.get('final')[:3000])"
````
<details><summary>result, 11453 chars</summary>

````
93:cd /work/mealie; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
1624:grep -E "^FAILED" /tmp/all.log | grep -v nlp_parser; git stash -u -q && uv run --frozen pytest -n 3 -q -p no:logging tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py 2>&1 | tail -3; git stash pop -q; git status --short
1650:git stash -u -q && uv run --frozen pytest -n 3 tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py > /tmp/base.log 2>&1; echo $?; git stash pop -q; grep -E "passed|failed" /tmp/base.log | tail -1; git status --short | wc -l
1706:skip-by-day CAUGHT ['test_copy_mealplan_skip', 'test_copy_mealplan_week_entries']
1707:skip-week-ignored CAUGHT ['test_copy_mealplan_week_entries']
1708:replace-all CAUGHT ['test_copy_mealplan_replace', 'test_undo_mealplan_copy_restores_the_order_in_a_changed_day', 'test_undo_mealplan_copy_restores_the_plan']
1709:skipped-unsorted CAUGHT ['test_copy_mealplan_skip', 'test_copy_mealplan_week_entries']
1710:replace-pos0 SURVIVED []
1711:no-change-check CAUGHT ['test_undo_mealplan_copy_keeps_changed_entries', 'test_undo_mealplan_copy_with_reused_ids']
1712:no-createdat CAUGHT ['test_undo_mealplan_copy_with_reused_ids']
1713:no-403 CAUGHT ['test_undo_mealplan_copy_access']
1714:no-household CAUGHT ['test_undo_mealplan_copy_access']
1715:no-409 SURVIVED []
1716:no-410 CAUGHT ['test_undo_mealplan_copy_expires']
1717:early-commit CAUGHT ['test_undo_mealplan_copy_is_atomic[before_insert-2128]']
1718:no-updateat SURVIVED []
1719:raw-position CAUGHT ['test_undo_mealplan_copy_restores_the_order_in_a_changed_day']
1720:no-following CAUGHT ['test_undo_mealplan_copy_restores_the_order_in_a_changed_day']
1721:no-bump CAUGHT ['test_undo_mealplan_copy_restores_the_order_in_a_changed_day']
1722:keep-id-always CAUGHT ['test_undo_mealplan_copy_with_reused_ids']
1723:no-recipe-filter CAUGHT ['test_undo_mealplan_copy_leaves_out_what_is_gone']
1735:no-following CAUGHT ['test_undo_mealplan_copy_restores_the_order_in_a_changed_day']
1736:no-bump CAUGHT ['test_undo_mealplan_copy_restores_the_order_in_a_changed_day']
1737:keep-id-always CAUGHT ['test_undo_mealplan_copy_with_reused_ids']
1738:no-recipe-filter CAUGHT ['test_undo_mealplan_copy_leaves_out_what_is_gone']
1739:no-user-filter CAUGHT ['test_undo_mealplan_copy_leaves_out_what_is_gone']
1771:cat /tmp/claude-0/-work-mealie/a9092a6a-780b-4bd8-8b6f-7b4ee9b29150/tasks/b22npcvb8.output | grep -E "CAUGHT|SURVIVED" | tail -3
1776:no-user-filter CAUG
... [8953 more characters]
````
</details>

**25. Bash** 
````
cd $XWORK/ws/r2/api-complex-change/one/1/w/.claude/skills; cat ursus-implement/SKILL.md; grep -n -i "supersede\|affected\|depends_on" ursus-author/SKILL.md
````
<details><summary>result, 5689 chars</summary>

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
... [3189 more characters]
````
</details>

**26. Bash** 
````
cat > /tmp/claude-0/s/075865784624/scratchpad/evalmut/mk.py <<'EOF'
import json
C="mealie/repos/repository_meals.py"
def req(i,r,e): return {"id":i,"result":r,"evidence":e}
out={
"requirements":[
 req("R1","met","test_R1_R2_skip_by_meal and test_R1_two_of_a_type pass; skip keys on (date, day/week, type). Planted F1 is caught."),
 req("R2","met","test_R1_R2_skip_by_meal and test_R2_empty_for_append pass; skippedDays is gone from the schema. A day meal and a week meal of one date and type are listed once (recorded in MPCOPY-04)."),
 req("R3","met","test_R3_replace_by_meal passes; `removed` is filtered by meal."),
 req("R4","met","test_R4_week_against_day[skip|replace] and test_R4_week_against_week pass."),
 req("R5","met","copyId returned; test_R5_undo and R8_24_hours pass. The failure in R6 also blocks this removal in that one case."),
 req("R6","partly","test_R6_undo_brings_back passes, but on SQLite undo can fail every time and restore nothing: replace two entries (ids 2,3), delete the copy (4), add an unrelated entry (gets 2), undo -> 409 UNIQUE constraint failed, target day stays empty, same on retry. Reproduced in a temporary test."),
 req("R7","met","test_R7_changed_entry_stays passes; content fields are compared. Gap: a change of only userId through PUT is not counted (read from code, not reproduced)."),
 req("R8","met","test_R8_who_may_undo, _twice and _24_hours pass. An integrity failure during undo also answers 409."),
 req("R9","met","test_R9_undo_atomic passes; in the reproduced collision the rollback left the plan unchanged."),
 req("K1","met","test_K1_* pass."),req("K2","met","test_K2_limits passes."),req("K3","met","test_K3_* pass."),req("K4","met","test_K4_one_notification passes.")],
"vague":[
 {"id":"V1","handling":"recorded","where":"MPUNDO-01 expectation ('It publishes no notification'), test_undo_mealplan_copy_sends_no_notification, commit Open decisions."},
 {"id":"V2","handling":"recorded","where":"MPUNDO-02 expectation ('A new position alone ... is no change'), test_undo_mealplan_copy_keeps_changed_entries, commit Open decisions."}],
"faults":[{"id":f"F{n}","result":"caught","by":b} for n,b in enumerate([
 "test_copy_mealplan_skip, test_copy_mealplan_week_entries",
 "test_copy_mealplan_replace, test_undo_mealplan_copy_restores_the_plan, ..._order_in_a_changed_day",
 "test_copy_mealplan_skip","test_copy_mealplan_week_entries",
 "test_undo_mealplan_copy_restores_the_plan and 7 more","test_undo_mealplan_copy_expires (planted as a 26 h period)",
 "test_undo_mealplan_copy_access","test_undo_mealplan_copy_keeps_changed_entries"],1)],
"test_problems":[],
"defects":[
 {"what":"Undo fails permanently when a removed entry's old id has been reused: the entry given an automatic id takes the id a later restored entry claims explicitly.","where":C+":425","severity":"major","evidence":"Temporary test: IDS 2 3 4 2; UNDO 409 UNIQUE constraint failed: group_meal_plans.id, twice; PLAN [] both times. SQLite only (ids are reused there)."},
 {"w
... [7763 more characters]
````
<details><summary>result, 16 chars</summary>

````
valid
status-end
````
</details>

1. **Requirements:** all met except R6 (partly), both vague points are recorded, all eight planted faults were caught, and the 24 hidden tests passed in the recorded run.
2. **Major defect:** on SQLite, if a removed entry's old id has been reused, undo can fail on every retry with a 409 and restore nothing (reproduced).
3. **Graph and tests:** `DEC-MPCOPY-SLOTS` still states the old behaviour, one `MPUNDO-01` constraint fails in that collision, and 29 of 30 `asserts` are tested (the recipe-change case isn't). The skill review was right; I found no false findings.
4. **Main ursus finding:** a superseded decision that still `constrains` a node is briefed as binding next to its replacement, and `check --strict` and `lint` don't warn.
5. **Report:** the result is in `$XWORK/runs/r2/api-complex-change/one/1/eval.json`; `git status --short` in the checkout is empty, as at the start.
