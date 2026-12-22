# api-complex / eval


**1. Bash** 
````
cd /home/user/ursus/experiments/xrepo/cases/api-complex; cat request.md requirements.json; ls accept; R=$XWORK/runs/r1/api-complex; ls -R $R | head -60; wc -c $R/briefs/* $R/*/worklog.md $R/*/transcript.md $R/*/ursus-calls.jsonl $R/sk-*/*
````
<details><summary>result, 7882 chars</summary>

````
# Copy a stretch of the meal plan

Many households repeat last week's meal plan and re-enter it by hand. Let them copy it. Backend only; the UI comes later.

`POST /api/households/mealplans/copy` with `startDate`, `endDate` (the days to copy, both included), `targetStartDate` (where the first day lands) and an optional `mode`. It answers 201 with `created` (the new entries, in the same shape as other meal plan entries) and `skippedDays` (dates).

- Every entry moves by the same number of days and is copied completely: meal type, recipe or title and text, recipe scale.
- Copied meals keep the order they had within their day, even when someone arranged that order by hand.
- `mode` decides what happens on target days that already have entries. `append` (default): copies go after what is there. `replace`: what is there on the target days is removed first. `skip`: a target day that already has entries is left alone and listed in `skippedDays`.
- Entries planned for a whole week instead of a day are copied along when their week starts in the copied stretch, and stay whole-week entries.
- At most 31 days at once; the end can't be before the start (422).
- Source and target may overlap. What gets copied is always the plan as it was before the copy.
- It is all or nothing: if something goes wrong halfway, the plan is unchanged.
- It covers only the household's own plan. The copies belong to the person who made them.
- Copying two weeks must not flood people: everyone subscribed to new meal plan entries gets one notification for the whole copy, not one per entry, and none if nothing was copied.

Existing meal plan behaviour does not change.
{
  "R1": "POST copy, 201, created + skippedDays; camelCase body",
  "R2": "Same offset; complete copy incl. type, recipe, title, text, scale",
  "R3": "Manual order within a day kept (existing insert logic groups by meal type)",
  "R4": "append puts copies after existing entries",
  "R5": "replace removes existing entries on target days first",
  "R6": "skip leaves filled days alone and lists them in skippedDays",
  "R7": "Week entries starting in the stretch copied and stay week entries",
  "R8": "More than 31 days or end before start: 422",
  "R9": "Overlap allowed; copies the plan as it was before",
  "R10": "All or nothing",
  "R11": "Own household only; copies belong to the caller",
  "R12": "Exactly one notification per copy, none when nothing copied",
  "R13": "Existing meal plan behaviour unchanged",
  "V1": "VAGUE: do w
... [5382 more characters]
````
</details>

**2. Bash** 
````
R=$XWORK/runs/r1/api-complex; cd $R; cat author/worklog.md */worklog.md author/units.json checks.json mechanical.json; cat sk-*/result.json
````
<details><summary>result, 26042 chars</summary>

````
# Work log
- (minor) Started a graph in an existing repo: `ursus -g specgraph new ...` failed with "not a specgraph: expected graph.json". No `init` command and the skill does not say how to start. Wanted `ursus init`. Wrote `specgraph/graph.json` by hand from docs examples/minimal.md.
- (minor, repo tooling) `dev/code-generation/main.py schema` needs PRODUCTION set, and reorders nine `schema/*/__init__.py` files on a clean tree. Recorded in the graph so implementers keep only the meal_plan diff.
- (major) `ursus context` on a behavior prints only the `statement` of each inherited constrainer, not its `constraints[]` strings, and does not follow `implements` (so the API contract was absent from the behavior briefs). The docs (cli.md, "its constraint text") did not make this clear. Wanted the full normative text. Worked around it by listing the domain, policy, decision and api_contract ids in each unit's `nodes`.
- (minor) A decision that records a product choice has no fitting `category` (architecture/stack/pattern/interface). Used `interface`.
- (minor, workstation) git commit failed: the configured SSH signing program /tmp/code-sign does not exist. Committed with --no-gpg-sign; git config unchanged. The commit is unsigned.
# Work log
- (minor) Started a graph in an existing repo: `ursus -g specgraph new ...` failed with "not a specgraph: expected graph.json". No `init` command and the skill does not say how to start. Wanted `ursus init`. Wrote `specgraph/graph.json` by hand from docs examples/minimal.md.
- (minor, repo tooling) `dev/code-generation/main.py schema` needs PRODUCTION set, and reorders nine `schema/*/__init__.py` files on a clean tree. Recorded in the graph so implementers keep only the meal_plan diff.
- (major) `ursus context` on a behavior prints only the `statement` of each inherited constrainer, not its `constraints[]` strings, and does not follow `implements` (so the API contract was absent from the behavior briefs). The docs (cli.md, "its constraint text") did not make this clear. Wanted the full normative text. Worked around it by listing the domain, policy, decision and api_contract ids in each unit's `nodes`.
- (minor) A decision that records a product choice has no fitting `category` (architecture/stack/pattern/interface). Used `interface`.
- (minor, workstation) git commit failed: the configured SSH signing program /tmp/code-sign does not exist. Committed with --no-gpg-sign; git config unchanged. The commit is unsigned.
# U1 workl
... [23542 more characters]
````
</details>

**3. Bash** 
````
cat /home/user/ursus/experiments/xrepo/cases/api-complex/accept/test_accept.py; cat $XWORK/runs/r1/api-complex/author/prompt.md $XWORK/runs/r1/api-complex/sk-*/prompt.md
````
<details><summary>result, 15027 chars</summary>

````
from datetime import date, timedelta
from uuid import UUID
import pytest
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.services.event_bus_service.event_bus_service import EventBusService
from tests.utils.factories import random_string

U = "/api/households/mealplans"
_n = [0]


@pytest.fixture
def base():
    _n[0] += 1
    return date(2031, 1, 6) + timedelta(days=140 * _n[0])  # a Monday; far from other tests


D = lambda b, n: (b + timedelta(days=n)).isoformat()


def add(c, u, day, type="dinner", **k):
    b = {"date": day, "entryType": type, "title": k.pop("title", random_string()), "text": "t", **k}
    r = c.post(U, json=b, headers=u.token); assert r.status_code == 201, r.text
    return r.json()


def copy(c, u, s, e, t, **k):
    return c.post(U + "/copy", json={"startDate": s, "endDate": e, "targetStartDate": t, **k}, headers=u.token)


def titles(c, u, day, week=False):
    j = c.get(U, params=dict(start_date=day, end_date=day, perPage=-1, include_week_entries="true"), headers=u.token).json()["items"]
    return [x["title"] for x in j if x["date"] == day and bool(x["endDate"]) == week]


def test_R1_R2_complete_copy(api_client, unique_user, base):
    u = unique_user
    rec = u.repos.recipes.create(RecipeDraft(user_id=u.user_id, group_id=UUID(u.group_id), name=random_string()))
    add(api_client, u, D(base, 0), "lunch", title="", recipeId=str(rec.id), recipeScale=2.5)
    add(api_client, u, D(base, 2), "snack", title="Nuts")
    r = copy(api_client, u, D(base, 0), D(base, 6), D(base, 7)); assert r.status_code == 201, r.text
    j = r.json(); assert j["skippedDays"] == []
    c = {x["date"]: x for x in j["created"]}
    assert set(c) == {D(base, 7), D(base, 9)}
    a = c[D(base, 7)]; assert (a["entryType"], a["recipeId"], a["recipeScale"], a["recipe"]["slug"]) == ("lunch", str(rec.id), 2.5, rec.slug)
    b = c[D(base, 9)]; assert (b["entryType"], b["title"], b["text"]) == ("snack", "Nuts", "t")
    assert titles(api_client, u, D(base, 2)) == ["Nuts"]


def test_R3_manual_order(api_client, unique_user, base):
    u = unique_user; d = D(base, 0)
    es = [add(api_client, u, d, t, title=t) for t in ("breakfast", "lunch", "dinner", "dessert")]
    ids = [es[i]["id"] for i in (2, 0, 3, 1)]
    assert api_client.put(U + "/reorder", json=[{"date": d, "entryIds": ids}], headers=u.token).status_code == 204
    want = ["dinner", "breakfast", "dessert", "lunch"]; assert titles(api_client, u, d) == want
    copy(api_client, u, d, d, D(base
... [12527 more characters]
````
</details>

**4. Bash** 
````
cd $XWORK/ws/r1/api-complex; cat author/specgraph/graph.json; ls -R author/specgraph; for f in $(find author/specgraph/nodes -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 24854 chars</summary>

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
author/specgraph:
graph.json
nodes

author/specgraph/nodes:
api_contracts
behaviors
decisions
domains
features
policies

author/specgraph/nodes/api_contracts:
API-MPCOPY.json

author/specgraph/nodes/behaviors:
MPCOPY-01.json
MPCOPY-02.json
MPCOPY-03.json
MPCOPY-04.json
MPCOPY-05.json
MPCOPY-06.json
MPCOPY-07.json
MPCOPY-08.json
MPCOPY-09.json

author/specgraph/nodes/decisions:
DEC-MPCOPY-EVENT.json
DEC-MPCOPY-SLOTS.json
DEC-MPCOPY-TX.json

author/specgraph/nodes/domains:
DOM-MEALPLAN.json

author/spec
... [22354 more characters]
````
</details>

**5. Bash** 
````
cd $XWORK/ws/r1/api-complex; for t in author sealed open; do echo "== $t"; git -C $t log --oneline | head -5; git -C $t status --short | head; done; git -C sealed diff --stat HEAD~2; git -C open diff --stat HEAD~2; ls -a author author/.claude/skills
````
<details><summary>result, 2075 chars</summary>

````
== author
33589fa docs: add the spec graph for the meal plan copy
4f79535 Initial commit
== sealed
69bf517 feat: send one notification for a meal plan copy
58295d7 feat: add an endpoint to copy a stretch of the meal plan
1e6a172 Initial commit
== open
92c3928 feat: send one notification for a meal plan copy
ccf3166 feat: add an endpoint to copy a stretch of the meal plan
33589fa docs: add the spec graph for the meal plan copy
4f79535 Initial commit
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_meals.py                   | 101 ++++-
 mealie/routes/households/controller_mealplan.py    |  35 ++
 mealie/schema/meal_plan/__init__.py                |  18 +-
 mealie/schema/meal_plan/new_meal.py                |  46 ++-
 mealie/services/event_bus_service/event_types.py   |   8 +
 .../test_group_mealplan_copy.py                    | 417 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   2 +
 8 files changed, 621 insertions(+), 9 deletions(-)
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_meals.py                   | 103 ++++-
 mealie/routes/households/controller_mealplan.py    |  37 ++
 mealie/schema/meal_plan/__init__.py                |  18 +-
 mealie/schema/meal_plan/new_meal.py                |  40 +-
 mealie/services/event_bus_service/event_types.py   |   7 +
 .../test_group_mealplan_copy.py                    | 465 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   2 +
 8 files changed, 666 insertions(+), 9 deletions(-)
author:
.
..
.claude
.devcontainer
.dockerignore
.git
.gitattributes
.github
.gitignore
.mcp.json
.pre-commit-config.yaml
.pylintrc
.pytest_cache
.ruff_cache
.semgrep
.vscode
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

author/.claude/skills:
.
..
frontend-e2e
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review
````
</details>

**6. Bash** 
````
cd $XWORK/ws/r1/api-complex; git -C sealed diff HEAD~2 -- mealie; 
````
<details><summary>result, 13191 chars</summary>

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
index 5d38f37..651d6d6 100644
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
 
@@ -130,6 +137,98 @@ class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
             self.session.rollback()
             raise
 
+    def copy(self, data: PlanEntryCopyCreate, user_id: UUID4) -> PlanEntryCopyOut:
+        """
+        Copies the entries dated `start_date` through `end_date` so that the first day lands on `target_start_date`.
+
+        Everything is read before anything is changed, so overlapping ranges copy the plan as it was,
+        and all changes are committed together.
+        """
+        if not self.household_id:
+            raise Exception("household_id not set")
+
+        offset = data.target_start_date - data.start_date
+
+        try:
+            sources = self._entries_between(data.start_date, data.end_date)
+            targets = self._entries_between(data.target_star
... [10691 more characters]
````
</details>

**7. Bash** 
````
cd $XWORK/ws/r1/api-complex; git -C open diff HEAD~2 -- mealie; git -C open log -2 --format='%H%n%B'; git -C sealed log -2 --format='%H%n%B'
````
<details><summary>result, 16321 chars</summary>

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
... [13821 more characters]
````
</details>

**8. Bash** 
````
R=$XWORK/runs/r1/api-complex; cd $R; cat .claude 2>/dev/null; S=$XWORK/ws/r1/api-complex/author/.claude/skills; cat $S/ursus-author/SKILL.md $S/ursus-implement/SKILL.md; for f in open-U*/ursus-calls.jsonl open-U*/worklog.md; do echo "== $f"; cut -c1-600 $f; done; ls $S/*/; ls /home/user/ursus/docs
````
<details><summary>result, 8150 chars</summary>

````
---
name: ursus-author
description: Add or edit nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, or supersede a decision.
---

# Author a spec graph

Graph path: `-g PATH` (default `.`). Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the per-type required flags (`ursus new --help`). Pass `--parent P` to attach it under a feature. Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`) (docs `minimalism.md`).
4. **Link.** `ursus link FROM EDGE TO` on the source node only; inverses are computed. Undo with `ursus unlink`. A decision that replaces another: new decision `supersedes` the old one.
5. **Edit text** in the node JSON file directly (normative: `expectation`, `statement`, `constraints`, `verification`; rationale goes in `metadata`). Then `ursus fmt` and `ursus pin` (pins are not refreshed by `fmt`).
6. **Spec ahead of code.** A node the code does not satisfy yet (a new behavior, a decision not carried out) has a verification that fails or names a missing test; by the one-commit rule it belongs in the commit that implements it. When asked for a spec-only change, say so to the person, write the verification as the exact test the implementer must add, and list each such node under `Open decisions:` in the commit body. A superseded decision's `verification` must not contradict its successor: reword it to what still holds, or say in the commit body that it now fails by design.
7. **Same commit as the code.** A node edit that describes a code change goes into that change's commit (docs `workflow.md#keep-spec-and-code-in-one-commit`). After editing ANY node, run `ursus affected ID`, review each listed node and act on it in the same commit (`workflow.md#after-changing-any-node-run-affected`).
8. **Done when** `ursus check --strict` prints `ok: 0 error(s)
... [5650 more characters]
````
</details>

**9. Bash** 
````
cd $XWORK/runs/r1/api-complex; python3 - <<'E'
import json
for i,l in enumerate(open('author/ursus-calls.jsonl')):
    d=json.loads(l)
    print(i, {k:(str(v)[:250]) for k,v in d.items() if k not in('ts',)})
E
````
<details><summary>result, 2146 chars</summary>

````
<persisted-output>
Output too large (29.7KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-ws-r1-api-complex/22225c19-13d9-4c30-9040-619fecd09c88/tool-results/bkjr1fqaw.txt

Preview (first 2KB):
0 {'argv': "['new', '--help']", 'exit': '0', 'ms': '1', 'stdout_bytes': '815', 'stdout_head': 'Create a node (validated against the schema before writing) and index it\n\nUsage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>\n\nArguments:\n  <TY>  Node type, e.g. feature, behavior, decision\n  <ID>  \n\nOptions:\n  -g, --graph <GRAPH>                Dir', 'stderr': ''}
1 {'argv': "['--help']", 'exit': '0', 'ms': '1', 'stdout_bytes': '1480', 'stdout_head': 'Validate, inspect and edit a spec graph (graph.json + nodes/)\n\nUsage: ursus [OPTIONS] <COMMAND>\n\nCommands:\n  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings\n  show      A node and its neighbours (links out and in)\n  search    Case-in', 'stderr': ''}
2 {'argv': "['-g', 'specgraph', 'new', 'feature', 'MPCOPY', '--title', 'Copy a stretch of the meal plan', '--description', 'x']", 'exit': '2', 'ms': '1', 'stdout_bytes': '0', 'stdout_head': '', 'stderr': 'error: specgraph is not a specgraph: expected graph.json here or in specgraph/\n'}
3 {'argv': "['-g', 'specgraph', 'new', 'feature', 'MPCOPY', '--title', 'Copy a stretch of the meal plan', '--description', 'A household copies the days startDate..endDate of its own meal plan so that the first day lands on targetStartDate. Backend only: POST /ap", 'exit': '0', 'ms': '3', 'stdout_bytes': '35', 'stdout_head': 'created nodes/features/MPCOPY.json\n', 'stderr': ''}
4 {'argv': '[\'-g\', \'specgraph\', \'new\', \'domain\', \'DOM-MEALPLAN\', \'--title\', \'Existing meal plan entries: day lists, week lists, positions, ownership\', \'--statement\', "A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_t', 'exit': '0', 'ms': '3', 'stdout_bytes': '40', 'stdout_head': 'created nodes/domains/DOM-MEALPLAN.json\n', 'stderr': ''}
...
</persisted-output>
Shell cwd was reset to $XWORK/ws/r1/api-complex
````
</details>

**10. Bash** 
````
cd $XWORK/runs/r1/api-complex; python3 - <<'E'
import json
for i,l in enumerate(open('author/ursus-calls.jsonl')):
    d=json.loads(l)
    a=d['argv']
    print(i, [x[:40] for x in a], d['exit'], d.get('stdout_bytes'), (d.get('stderr') or '')[:300])
E
for f in sk-*/ursus-calls.jsonl; do echo "== $f"; python3 -c "
import json,sys
for l in open('$f'):
    d=json.loads(l); print([x[:40] for x in d['argv']], d['exit'], d.get('stdout_bytes'), (d.get('stderr') or '')[:200])
"; done
````
<details><summary>result, 14714 chars</summary>

````
0 ['new', '--help'] 0 815 
1 ['--help'] 0 1480 
2 ['-g', 'specgraph', 'new', 'feature', 'MPCOPY', '--title', 'Copy a stretch of the meal plan', '--description', 'x'] 2 0 error: specgraph is not a specgraph: expected graph.json here or in specgraph/

3 ['-g', 'specgraph', 'new', 'feature', 'MPCOPY', '--title', 'Copy a stretch of the meal plan', '--description', 'A household copies the days startDate..e'] 0 35 
4 ['-g', 'specgraph', 'new', 'domain', 'DOM-MEALPLAN', '--title', 'Existing meal plan entries: day lists, w', '--statement', 'A meal plan entry (GroupMealPlan, table ', '--verification', 'uv run --frozen pytest tests/integration', '--parent', 'MPCOPY'] 0 40 
5 ['-g', 'specgraph', 'new', 'policy', 'POL-MPCOPY', '--title', 'Copy stays inside the existing meal plan', '--severity', 'hard', '--statement', 'The copy feature adds behaviour only. Th', '--verification', 'uv run --frozen pytest tests/integration', '--verification', "uv run --frozen pytest 'tests/integratio", '--parent', 'MPCOPY'] 0 39 
6 ['-g', 'specgraph', 'new', 'api_contract', 'API-MPCOPY', '--title', 'POST /api/households/mealplans/copy', '--statement', 'Route on the existing meal plan router (', '--verification', "uv run --frozen pytest 'tests/integratio", '--parent', 'MPCOPY'] 0 44 
7 ['-g', 'specgraph', 'new', 'decision', 'DEC-MPCOPY-TX', '--title', 'One snapshot, one transaction, ORM inser', '--category', 'pattern', '--statement', 'A RepositoryMeals method does the whole ', '--rationale', 'RepositoryMeals.create, create_many and ', '--verification', 'Review: the copy path has exactly one co', '--parent', 'MPCOPY'] 0 43 
8 ['-g', 'specgraph', 'new', 'decision', 'DEC-MPCOPY-SLOTS', '--title', 'Which target entries each mode looks at', '--category', 'interface', '--statement', 'The target days are targetStartDate thro', '--rationale', 'Not settled by the request; decided by t', '--verification', 'Covered by the tests of MPCOPY-03, MPCOP', '--parent', 'MPCOPY'] 0 46 
9 ['-g', 'specgraph', 'new', 'behavior', 'MPCOPY-01', '--title', 'Copy shifts every entry and keeps its co', '--expectation', 'A copy creates one new entry for each da', '--verification', "uv run --frozen pytest 'tests/integratio", '--parent', 'MPCOPY'] 0 39 
10 ['-g', 'specgraph', 'new', 'behavior', 'MPCOPY-02', '--title', 'Copies keep day order and append after e', '--expectation', 'Copies of one list keep the relative ord', '--verification', "uv run --frozen pytest 'tests/integratio", '--parent', 'MPCOPY'] 0 39 
11 ['-g', 's
... [12214 more characters]
````
</details>

**11. Bash** 
````
cd /home/user/ursus/docs; cat cli.md; cat minimalism.md
````
<details><summary>result, 14125 chars</summary>

````
# CLI reference

`ursus` validates, inspects and edits a spec graph (`graph.json` plus `nodes/`). Every command takes the graph location the same way.

```text
ursus [-g PATH] <command> [args]
```

- `-g`, `--graph PATH` (global, default `.`): A directory holding `graph.json`, or a repo root holding `specgraph/`.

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

Errors are printed on stderr as `error: ...`.

!!! tip "Use `check` in scripts"
    `ursus check --strict` is the gate: it exits `1` on any error and `2` when the graph cannot be read at all, so `&&` chains and CI steps can branch on the code.

## Commands

### `check`

```text
ursus check [--strict] [-g PATH]
```

Runs the JSON Schemas (`graph.json`, every node, and `graph.index.json` or `manifest.lock.json` when present) and the integrity checks. Findings go to stderr as `ERROR [code] message` or `WARN  [code] message`. The summary goes to stdout as `ok: N error(s), M warning(s)`.

- `--strict`: Turns `pin_missing` (a `derived_from` link without a pin) from a warning into an error.

Error codes: `duplicate_id`, `invalid_ref`, `missing_path`, `root_missing`, `missing_file`, `parse_error`, `not_object`, `id_mismatch`, `expected_type_mismatch`, `sha256_mismatch`, `links_not_object`, `links_not_array`, `invalid_target`, `self_link`, `missing_target`, `layer_depends_feature`, `foundation_depends_invalid`, `depends_on_cycle`, `contains_cycle`, `implements_invalid`, `verified_by_invalid`, `orphan`, `ambiguous_propagation`, `pin_missing`, `pin_mismatch`, `schema`. See [Validation and error codes](validation.md) for what each one means.

!!! example
    ```text
    $ ursus check --strict -g specgraph
    ok: 0 error(s), 0 warning(s)
    ```

### `show`

```text
ursus show ID [--json] [-g PATH]
```

Prints the node as JSON (with `$schema` stripped), then `links out` and `linked from`, each as an edge, id and title. Dangling targets are listed. Unknown ids exit `2`.

- `--json`: Prints `{node, links_out, links_in}` instead.

### `search`

```text
ursus search TERM... [-g PATH]
```

Case-insensitive substring search over id, title, desc
... [11625 more characters]
````
</details>

**12. Bash** 
````
cd /home/user/ursus/docs; cat workflow.md constraints.md node-types.md
````
<details><summary>result, 16408 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents read and write the JSON files and run the CLI: `ursus show ID` prints a node and its links, `ursus context ID` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`, `verification`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) and its `depends_on` targets;
    - the foundations the work relies on (scaffolding).
3. **Implement** only what the node says. Anything not in the graph is a decision for a person, not for the agent.
4. **Verify** by running the node's `verification`, and the verification of each effective constraint's source. If a verification is weak (see [minimalism](minimalism.md#2-executable-verification): a string grep, a filter that can match nothing, a check that passes without the behavior), strengthen it in the same change instead of trusting it.
5. **Update the graph in the same commit.** If the work changed what the spec says, edit the nodes in the commit that changes the code (see [Keep spec and code in one commit](#keep-spec-and-code-in-one-commit)), and run `ursus affected` on every node you changed ([After changing any node](#after-changing-any-node-run-affected)).
6. **Check the graph** with `--strict` if the work touched it.

## Change the graph

1. State the change as a node or an edge edit, never as prose in the code.
2. Prefer editing an existing node to adding one ([minimalism](minimalism.md)).
3. Add a link only in the source node; never write inverses.
4. If a decision replaces another, add the new decision with `supersedes` instead of editing history, so layer propagation stays unambiguous.
5. Run the check; fix every finding at its code ([error codes](validation.md#integrity-codes)).
6. If nodes pinned by others changed, update the dependents' pins deliberately (a stale pin is the signal that the derived work must be revisited).

... [13908 more characters]
````
</details>

**13. Bash** 
````
cd /home/user/ursus/docs; cat validation.md skills.md edge-types.md layers.md; sed -n 1,80p concepts.md; ls examples
````
<details><summary>result, 20083 chars</summary>

````
# Validation and error codes

Validation has two levels, both run by a full check:

1. **Schema validation** of `graph.json`, every node file, and (if present) `graph.index.json` and `manifest.lock.json`, against ursus' own JSON Schemas (JSON Schema 2020-12; `$id` URLs are identifiers and are never fetched). A violation is reported with code `schema`, the file and the JSON pointer.
2. **Integrity checks** on the graph as a whole. Each finding has a stable `code`, the `node` it is about (empty for the index as a whole) and sometimes a `target`.

Findings are errors, except missing pins (see below). The golden test data pins both levels: integrity cases (including the orphan, `contains` cycle, `implements` and `verified_by` rules) in both modes and 409 schema verdicts.

## Modes and exit status

| | Default | `--strict` |
|---|---|---|
| `pin_missing` | warning | error |
| all other findings | error | error |

`ursus check` exits `0` when there are no errors, `1` when there are findings, `2` when the input cannot be read. The ursus CLI follows this; see the [CLI reference](cli.md).

## Integrity codes

| Code | Raised when | Node | Target |
|---|---|---|---|
| `invalid_ref` | a `graph.json` entry is not an object or has no valid id | none | |
| `duplicate_id` | an id appears twice in `graph.json` | the id | |
| `missing_path` | an entry has no valid `path` | the id | |
| `root_missing` | `root` names a node that is not listed | the root id | |
| `missing_file` | the node file does not exist, or its index `path` is absolute or contains `..` (never read) | the id | |
| `parse_error` | the file is not valid JSON | the id | |
| `not_object` | the file holds JSON that is not an object (a JSON array counts as `not_object` here) | the id | |
| `id_mismatch` | the id in `graph.json` differs from the `id` inside the file | the index id | the file's id |
| `expected_type_mismatch` | `expectedType` in the index differs from the node's `type` | the id | |
| `sha256_mismatch` | `sha256` in the index differs from the sha256 of the file's bytes (hex compared case-insensitively) | the id | |
| `links_not_object` | `links` is not an object | the node | |
| `links_not_array` | `links.<edge>` is not an array | the node | |
| `invalid_target` | an entry in a link list is not a non-empty string | the node | |
| `self_link` | a node links to itself | the node | itself |
| `missing_target` | a link points at an id that is not in the graph | the node | the missing id |
| `layer_dep
... [17583 more characters]
````
</details>

**14. Bash** 
````
cd $XWORK/runs/r1/api-complex; cat briefs/U2.md
````
<details><summary>result, 18869 chars</summary>

````
# DOM-MEALPLAN [domain]: Existing meal plan entries: day lists, week lists, positions, ownership

{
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
  ]
}

## Effective constraints (8)
- own: position values in a list can have gaps (delete does not renumber). Do not assume 0..n-1.
- own: A user can set any order by hand (PUT /households/mealplans/reorder), for example dinner before breakfast. Only position carries that order.
- own: RepositoryMeals.create places an entry by entry_type and commits. RepositoryGeneric create, create_many and delete_many also commit, and create_many does not compute positions.
- own: The session uses autoflush=False: a query does not see objects that are added but not flushed.
- own: Code: mealie/db/models/household/mealplan.py, mealie/repos/repository_meals.py, mealie/schema/meal_plan/new_meal.py, mealie/routes/households/controller_mealplan.py.
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, 
... [16369 more characters]
````
</details>

**15. Bash** 
````
cd $XWORK/runs/r1/api-complex; awk 'NR<=200' briefs/U1.md
````
<details><summary>result, 22339 chars</summary>

````
# MPCOPY [feature]: Copy a stretch of the meal plan

{
  "description": "A household copies the days startDate..endDate of its own meal plan so that the first day lands on targetStartDate. Backend only: POST /api/households/mealplans/copy. No frontend UI."
}

## Effective constraints (3)
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [direct]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [direct]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [direct]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.

## Contained in (0)

## Depends on, transitive (0)


---

# DOM-MEALPLAN [domain]: Existing meal plan entries: day lists, week lists, positions, ownership

{
  "statement": "A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id)."
... [19839 more characters]
````
</details>

I've read the request, graph, briefs, diffs and docs. Next I'm running the graph's verifications in both final trees and checking the claims myself.


**16. Bash** 
````
export XWORK=$XWORK; X=/home/user/ursus/experiments/xrepo/run.py
for t in sealed open; do echo "#### $t"; python3 $X r1 in api-complex $t '
for f in shifts_and_copies_all_fields keeps_manual_order replace skip week_entries range_validation overlapping_ranges is_atomic sends_one_notification contract is_household_scoped; do
 n=test_copy_mealplan_$f; if grep -qE "def $n\b" tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; then r=$(uv run --frozen pytest -q -p no:cacheprovider "tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::$n" 2>&1 | grep -E "passed|failed|error|no tests" | tail -1); echo "$n: $r"; else echo "$n: MISSING"; fi; done
grep -E "^def test|^async def test" tests/integration_tests/user_household_tests/test_group_mealplan_copy.py | cut -c1-110
uv run --frozen pytest -q -p no:cacheprovider tests/integration_tests/user_household_tests/test_group_mealplan.py 2>&1 | tail -1
uv run --frozen pytest -q -p no:cacheprovider tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service 2>&1 | tail -1
git status --short' 2>&1 | grep -v UV_NATIVE; done
````

**17. Bash** 
````
ls /home/user/ursus/crates/*/src; grep -n "fn constraints_of" -A90 /home/user/ursus/crates/ursus-core/src/query.rs | head -150; grep -n "fn context" -B5 -A60 /home/user/ursus/crates/ursus-cli/src/main.rs | head -150
````
<details><summary>result, 3070 chars</summary>

````
#### sealed
test_copy_mealplan_shifts_and_copies_all_fields: 
test_copy_mealplan_keeps_manual_order: 
test_copy_mealplan_replace: 
test_copy_mealplan_skip: 
test_copy_mealplan_week_entries: 
test_copy_mealplan_range_validation: 
test_copy_mealplan_overlapping_ranges: 
test_copy_mealplan_is_atomic: 
test_copy_mealplan_sends_one_notification: 
test_copy_mealplan_contract: 
test_copy_mealplan_is_household_scoped: 
def test_copy_mealplan_contract(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan_shifts_and_copies_all_fields(api_client: TestClient, user_tuple: list[TestUser]):
def test_copy_mealplan_keeps_manual_order(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan_replace(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan_skip(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan_week_entries(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan_range_validation(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan_overlapping_ranges(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan_is_atomic(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan_is_household_scoped(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
def test_copy_mealplan_sends_one_notification(
...........................................                              [100%]
..................................................                       [100%]
#### open
test_copy_mealplan_shifts_and_copies_all_fields: 
test_copy_mealplan_keeps_manual_order: 
test_copy_mealplan_replace: 
test_copy_mealplan_skip: 
test_copy_mealplan_week_entries: 
test_copy_mealplan_range_validation: 
test_copy_mealplan_overlapping_ranges: 
test_copy_mealplan_is_atomic: 
test_copy_mealplan_sends_one_notification: 
test_copy_mealplan_contract: 
test_copy_mealplan_is_household_scoped: 
def test_copy_mealplan_contract(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan_shifts_and_copies_all_fields(
def test_copy_mealplan_keeps_manual_order(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan_appends_after_position_gap(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan_replace(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan_skip(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan_week_entries(api_client: TestClient, unique_user: TestUser):
def test_copy_mealplan
... [570 more characters]
````
</details>
<details><summary>result, 7593 chars</summary>

````
/home/user/ursus/crates/ursus-cli/src:
main.rs

/home/user/ursus/crates/ursus-core/src:
check.rs
constraints.rs
edit.rs
lib.rs
lint.rs
model.rs
query.rs
schema.rs
specdir.rs
sync.rs
validate.rs
vocab.rs
225:pub fn constraints_of(g: &Graph, i: usize) -> Vec<ConstraintView> {
226-    let ids = |v: &[usize]| -> Vec<String> { v.iter().map(|&l| g.nodes[l].id.clone()).collect() };
227-    effective_constraints(g, i)
228-        .into_iter()
229-        .map(|c| ConstraintView {
230-            source: g.nodes[c.source].id.clone(),
231-            origin: match (c.text.is_some(), c.origin, c.inherited) {
232-                (true, _, _) => "own",
233-                (_, Origin::Layer, _) => "layer",
234-                (_, Origin::DirectAndLayer, _) => "direct+layer",
235-                (_, _, true) => "inherited",
236-                _ => "direct",
237-            },
238-            inherited: c.inherited,
239-            distance: c.distance,
240-            via_layers: ids(&c.via_layers),
241-            layer: c.via_layer.map(|l| g.nodes[l].id.clone()),
242-            path: ids(&c.path),
243-            body: c.text.is_none().then(|| body(&g.nodes[c.source])),
244-            text: c.text,
245-            title: g.nodes[c.source].label.clone(),
246-        })
247-        .collect()
248-}
249-
250-/// A node reached from the subject, `hops` away.
251-#[derive(Clone, Debug, Serialize)]
252-pub struct Reached {
253-    pub id: String,
254-    pub hops: usize,
255-    #[serde(skip)]
256-    pub title: String,
257-}
258-
259-/// Dependency entry serialised with its body.
260-#[derive(Clone, Debug, Serialize)]
261-pub struct Dependency {
262-    pub id: String,
263-    pub hops: usize,
264-    pub body: String,
265-    #[serde(skip)]
266-    pub title: String,
267-}
268-
269-#[derive(Clone, Debug, Serialize)]
270-pub struct LayerDecision {
271-    pub id: String,
272-    pub distance: usize,
273-    pub via_layers: Vec<String>,
274-    #[serde(skip)]
275-    pub title: String,
276-    #[serde(skip)]
277-    pub body: String,
278-}
279-
280-/// Everything an agent needs to implement a node (`ursus context`).
281-#[derive(Clone, Debug, Serialize)]
282-pub struct Context {
283-    pub node: Value,
284-    pub constraints: Vec<ConstraintView>,
285-    /// Transitive `contains` ancestors, nearest first.
286-    pub ancestors: Vec<Reached>,
287-    /// Transitive `depends_on` targets, nearest first.
288-    pub dependencies: Vec<Dependency>,
289-    pub layer_decisions
... [5093 more characters]
````
</details>

**18. Bash** 
````
export XWORK=$XWORK; X=/home/user/ursus/experiments/xrepo/run.py
for t in sealed open; do echo "#### $t"; python3 $X r1 in api-complex $t '
for f in shifts_and_copies_all_fields keeps_manual_order replace skip week_entries range_validation overlapping_ranges is_atomic sends_one_notification contract is_household_scoped; do
 n=test_copy_mealplan_$f; uv run --frozen pytest -p no:cacheprovider -o addopts="" "tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::$n" > /tmp/o.log 2>&1; echo "$n exit=$? $(grep -E "^=+ .*(passed|failed|error)" /tmp/o.log | tail -1)"; done' 2>&1 | grep -v UV_NATIVE; done
grep -n "fn body" -A20 /home/user/ursus/crates/ursus-core/src/query.rs
````
<details><summary>result, 3636 chars</summary>

````
#### sealed
test_copy_mealplan_shifts_and_copies_all_fields exit=0 ============================== 1 passed in 1.28s ===============================
test_copy_mealplan_keeps_manual_order exit=0 ============================== 1 passed in 0.61s ===============================
test_copy_mealplan_replace exit=0 ============================== 1 passed in 0.45s ===============================
test_copy_mealplan_skip exit=0 ============================== 1 passed in 0.45s ===============================
test_copy_mealplan_week_entries exit=0 ============================== 1 passed in 0.53s ===============================
test_copy_mealplan_range_validation exit=0 ============================== 1 passed in 0.40s ===============================
test_copy_mealplan_overlapping_ranges exit=0 ============================== 1 passed in 0.63s ===============================
test_copy_mealplan_is_atomic exit=0 ============================== 1 passed in 0.35s ===============================
test_copy_mealplan_sends_one_notification exit=0 ============================== 1 passed in 0.40s ===============================
test_copy_mealplan_contract exit=0 ============================== 1 passed in 0.91s ===============================
test_copy_mealplan_is_household_scoped exit=0 ============================== 1 passed in 1.02s ===============================
#### open
test_copy_mealplan_shifts_and_copies_all_fields exit=0 ============================== 1 passed in 1.27s ===============================
test_copy_mealplan_keeps_manual_order exit=0 ============================== 1 passed in 0.41s ===============================
test_copy_mealplan_replace exit=0 ============================== 1 passed in 0.45s ===============================
test_copy_mealplan_skip exit=0 ============================== 1 passed in 0.41s ===============================
test_copy_mealplan_week_entries exit=0 ============================== 1 passed in 0.51s ===============================
test_copy_mealplan_range_validation exit=0 ============================== 8 passed in 0.70s ===============================
test_copy_mealplan_overlapping_ranges exit=0 ============================== 3 passed in 0.58s ===============================
test_copy_mealplan_is_atomic exit=0 ============================== 1 passed in 0.39s ===============================
test_copy_mealplan_sends_one_notification exit=0 ============================== 1 passed in 0.49s ===============================
test_copy_mealplan_cont
... [1136 more characters]
````
</details>

**19. Bash** 
````
cd $XWORK/runs/r1/api-complex; grep -n -iE "rm -rf|rewrite|recreate|start over|again|constraints are|not (shown|printed|included)|ambig|context prints|only the statement|does not follow|implements" author/transcript.md | head -60; wc -l author/transcript.md
````
<details><summary>result, 2963 chars</summary>

````
20:1. **Look first.** `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
25:6. **Spec ahead of code.** A node the code does not satisfy yet (a new behavior, a decision not carried out) has a verification that fails or names a missing test; by the one-commit rule it belongs in the commit that implements it. When asked for a spec-only change, say so to the person, write the verification as the exact test the implementer must add, and list each such node under `Open decisions:` in the commit body. A superseded decision's `verification` must not contradict its successor: reword it to what still holds, or say in the commit body that it now fails by design.
67:    The golden data was recorded against upstream specgraph, with paths made relative. The suite covers check cases (70 after the U5 rules),  in both modes, 20 query graphs, and 410 schema verdicts.
89:1. **Schema validation** of `graph.json`, every node file, and (if present) `graph.index.json` and `manifest.lock.json`, against ursus' own JSON Schemas (JSON Schema 2020-12; `$id` URLs are identifiers and are never fetched). A violation is reported with code `schema`, the file and the JSON pointer.
92:Findings are errors, except missing pins (see below). The golden test data pins both levels: integrity cases (including the orphan, `contains` cycle, `implements` and `verified_by` rules) in both modes and 409 schema verdicts.
668:        # Webhooks store a time of day, not a datetime, so we compare against the window's time of day.
1190:- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [direct]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.
1242:rm -rf specgraph/nodes; echo '{"specgraphVersion":"1.0.0","nodes":[]}' > specgraph/graph.json
1304:- (major) `ursus context` on a behavior prints only the `statement` of each inherited constrainer, not its `constraints[]` strings, and does not follow `implements` (so the API contract was absent from the behavior briefs). The docs (cli.md, "its constraint text") did not make this clear.
... [463 more characters]
````
</details>

**20. Bash** 
````
export XWORK=$XWORK; python3 /home/user/ursus/experiments/xrepo/run.py r1 in api-complex author '
echo "--- ctx MPCOPY-01"; ursus -g specgraph context MPCOPY-01 | grep -c "API-MPCOPY"
echo "--- ctx MPCOPY-07 json"; ursus -g specgraph context MPCOPY-07 --json | head -c 1500
echo; echo "--- show DOM"; ursus -g specgraph affected DEC-MPCOPY-TX
ursus -g specgraph affected API-MPCOPY; echo "affected API exit $?"
ursus -g specgraph affected DOM-MEALPLAN | head
echo "--- sync"; ursus sync -g specgraph --help | head; 
for f in 1; do ursus -g specgraph check --strict; ursus -g specgraph lint; done' 2>&1 | grep -v UV_NATIVE
````
<details><summary>result, 3848 chars</summary>

````
--- ctx MPCOPY-01
0
--- ctx MPCOPY-07 json
{
  "node": {
    "$schema": "https://ursus.invalid/schemas/node.schema.json",
    "id": "MPCOPY-07",
    "type": "behavior",
    "title": "Overlapping ranges copy the plan as it was before",
    "expectation": "When source and target days overlap, what is copied is exactly the source content from before the request, in every mode: no copy is copied again, and replace copies an entry even when that entry is itself on a target day and gets removed. In skip mode, occupancy is judged on the plan from before the request.",
    "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_overlapping_ranges' passes. The implementer adds this test; it goes through the HTTP API and has distinct titles on days 1, 2, 3 and copies days 1-3 onto day 2. With replace it asserts days 1..4 hold [t1], [t1], [t2], [t3]; with append (fresh dates) [t1], [t2, t1], [t3, t2], [t3]; with skip (fresh dates) only day 4 gets t3 and skippedDays is days 2 and 3.",
    "constraints": [
      "targetStartDate equal to startDate is valid: append duplicates, replace recreates the entries (the caller becomes their owner), skip skips the occupied days."
    ],
    "links": {
      "depends_on": [
        "MPCOPY-01"
      ]
    }
  },
  "constraints": [
    {
      "source": "MPCOPY-07",
      "text": "targetStartDate equal to startDate is valid: append duplicates, replace recreates the entries (the caller becomes their owner), skip skips
--- show DOM
constrained	MPCOPY	0	Copy a stretch of the meal plan
constrained	DOM-MEALPLAN	0	Existing meal plan entries: day lists, week lists, positions, ownership
constrained	POL-MPCOPY	0	Copy stays inside the existing meal plan conventions
constrained	API-MPCOPY	0	POST /api/households/mealplans/copy
constrained	DEC-MPCOPY-SLOTS	0	Which target entries each mode looks at
constrained	MPCOPY-01	0	Copy shifts every entry and keeps its content
constrained	MPCOPY-02	0	Copies keep day order and append after existing entries
constrained	MPCOPY-03	0	Mode replace clears the target days first
constrained	MPCOPY-04	0	Mode skip leaves occupied target days alone
constrained	MPCOPY-05	0	Week entries are copied as week entries
constrained	MPCOPY-06	0	Invalid copy ranges are rejected
constrained	MPCOPY-07	0	Overlapping ranges copy the plan as it was before
constrained	MPCOPY-08	0	A failed copy changes nothing
constrained	DEC-MPCOPY-EVENT	0	One bulk created 
... [1348 more characters]
````
</details>

**21. Bash** 
````
cd $XWORK/runs/r1/api-complex; for f in open-U1 open-U2 sealed-U1 sealed-U2; do echo "=== $f"; grep -nE "ursus |specgraph|handoff|git checkout|__init__|Spec:|revert|before/after|HEAD" $f/transcript.md | cut -c1-220 | head -40; tail -15 $f/transcript.md | cut -c1-600; done
````
<details><summary>result, 13162 chars</summary>

````
=== open-U1
6:cat .claude/skills/ursus-implement/SKILL.md; ls /opt/ursus/docs specgraph; git log --oneline | head -5; git status --short; mkdir -p /work/handoff; cat /work/handoff/worklog.md 2>/dev/null
21:1. **Pick.** Name the node, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
22:2. **Context.** `ursus context ID` prints the body, effective constraints (own, direct, layer), ancestors and transitive dependencies. Read all of it; every constraint is binding.
24:4. **Verify.** Run the node's `verification` and the `verification` of each constraint's source (`ursus show SOURCE`). Done when all pass **and each one would fail if the behavior were broken**: a string grep, a test 
25:5. **Record.** Every choice you made that the graph does not settle goes into the commit message body under `Open decisions:` (one line each: choice, alternative, node or constraint it touches), or `Open decisions: no
32:cat mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py mealie/routes/households/controller_mealplan.py mealie/db/models/household/mealplan.py mealie/schema/meal_plan/__init__.py
259:cat mealie/db/models/_model_base.py; cat mealie/db/models/_model_utils/auto_init.py; grep -rn "publish_event\b" mealie/routes/households/*.py | head; grep -n "mealplan" -i mealie/services/event_bus_service/event_type
301:    `self.update` method which directly passing arguments to the `__init__`
305:        self.__init__(*args, **kwargs)
339:cat specgraph/nodes/decisions/DEC-MPCOPY-EVENT.json specgraph/nodes/behaviors/MPCOPY-09.json; ursus check --strict; ursus show MPCOPY; sed -n 560,620p mealie/repos/repository_generic.py; sed -n 60,130p mealie/repos/r
483: M mealie/schema/_mealie/__init__.py
484: M mealie/schema/admin/__init__.py
485: M mealie/schema/group/__init__.py
486: M mealie/schema/household/__init__.py
487: M mealie/schema/meal_plan/__init__.py
489: M mealie/schema/openai/__init__.py
490: M mealie/schema/recipe/__init__.py
491: M mealie/schema/response/__init__.py
492: M mealie/schema/user/__init__.py
493: M tests/utils/api_routes/__init__.py
499:git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py; git diff mealie/schema/meal_plan/__init__.py tests/utils/api_routes; sed -n 150,200p tests/integration_tests/user
504:diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
506:--- a/mealie/schema/meal_plan/__init__.py
507:+++ b/me
... [10662 more characters]
````
</details>

**22. Bash** 
````
mkdir -p $XWORK/ws/r1/api-complex/evalscratch; cat > $XWORK/ws/r1/api-complex/evalscratch/mut.py <<'E'
import sys,re
m=sys.argv[1]
P='mealie/repos/repository_meals.py'; C='mealie/routes/households/controller_mealplan.py'
p=open(P).read(); c=open(C).read()
head,tail=p.split('    def copy(',1)
if m=='weekorder':
    n=re.subn(r'\n( +)(# [^\n]*\n +)?(next_positions: )', lambda g:'\n'+g[1]+'sources = sorted(sources, key=lambda e: (e.date, e.id if e.end_date else 0))\n'+g[1]+g[3], tail,1); assert n[1]; tail=n[0]
if m=='nohousehold':
    assert 'GroupMealPlan.household_id == self.household_id,' in tail
    tail=tail.replace('GroupMealPlan.household_id == self.household_id,','',1)
if m=='twocommits':
    g=re.search(r'\n( +)if data.mode is PlanEntryCopyMode.replace:\n +for entry in targets:\n +self.session.delete\(entry\)\n',tail); ind=g[1]; block=g[0]
    tail=tail.replace(block,'\n',1)
    tail,n=re.subn(r'(self.session.flush\(\)\n)',lambda k:k[1]+ind+'self.session.commit()'+block,tail,1); assert n
if m=='eventdates':
    c,n=re.subn(r'(mealplan_ids=\[[^\n]*\n +)date=data.target_start_date',r'\1date=data.start_date',c); assert n; open(C,'w').write(c)
open(P,'w').write(head+'    def copy('+tail)
E
export XWORK=$XWORK; X=/home/user/ursus/experiments/xrepo/run.py
B64=$(base64 -w0 $XWORK/ws/r1/api-complex/evalscratch/mut.py)
for t in sealed open; do echo "#### $t"; python3 $X r1 in api-complex $t "
echo $B64 | base64 -d > /tmp/evalmut.py
for m in weekorder nohousehold twocommits eventdates; do python3 -I /tmp/evalmut.py \$m && echo \"== \$m\" && uv run --frozen pytest -p no:cacheprovider -o addopts='' -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py 2>&1 | grep -E '^FAILED|passed|failed' | cut -c1-130 | tail -8; git checkout -q mealie; done; rm /tmp/evalmut.py; git status --short" 2>&1 | grep -v UV_NATIVE; done
````
<details><summary>result, 2213 chars</summary>

````
#### sealed
/tmp/evalmut.py:7: DeprecationWarning: 'count' is passed as positional argument
  n=re.subn(r'\n( +)(# [^\n]*\n +)?(next_positions: )', lambda g:'\n'+g[1]+'sources = sorted(sources, key=lambda e: (e.date, e.id if e.end_date else 0))\n'+g[1]+g[3], tail,1); assert n[1]; tail=n[0]
== weekorder
============================== 11 passed in 9.25s ==============================
== nohousehold
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_household_scoped
========================= 1 failed, 10 passed in 9.09s =========================
/tmp/evalmut.py:14: DeprecationWarning: 'count' is passed as positional argument
  tail,n=re.subn(r'(self.session.flush\(\)\n)',lambda k:k[1]+ind+'self.session.commit()'+block,tail,1); assert n
== twocommits
============================== 11 passed in 9.60s ==============================
== eventdates
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_sends_one_notification
========================= 1 failed, 10 passed in 9.86s =========================
#### open
/tmp/evalmut.py:7: DeprecationWarning: 'count' is passed as positional argument
  n=re.subn(r'\n( +)(# [^\n]*\n +)?(next_positions: )', lambda g:'\n'+g[1]+'sources = sorted(sources, key=lambda e: (e.date, e.id if e.end_date else 0))\n'+g[1]+g[3], tail,1); assert n[1]; tail=n[0]
== weekorder
============================== 22 passed in 9.57s ==============================
== nohousehold
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_household_scoped
========================= 1 failed, 21 passed in 9.44s =========================
/tmp/evalmut.py:14: DeprecationWarning: 'count' is passed as positional argument
  tail,n=re.subn(r'(self.session.flush\(\)\n)',lambda k:k[1]+ind+'self.session.commit()'+block,tail,1); assert n
== twocommits
============================== 22 passed in 9.02s ==============================
== eventdates
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_sends_one_notification
========================= 1 failed, 21 passed in 8.82s =========================
````
</details>

**23. Bash** 
````
cd $XWORK/ws/r1/api-complex; rm -r evalscratch; sed -n '1,90p' open/mealie/pkgs/i18n/json_provider.py; cd open; grep -n "Accept-Language\|accept_language" -r mealie/routes/_base mealie/lang/providers.py | head; for f in ../../../../runs/r1/api-complex/briefs/*.md; do echo $f $(grep -c "A RepositoryMeals method does the whole copy" $f) $(grep -c "A meal plan entry (GroupMealPlan" $f) $(wc -c <$f); done; ursus_h=$(XWORK=$XWORK python3 /home/user/ursus/experiments/xrepo/run.py r1 in api-complex author 'ursus --help; ursus new --help | head -30' 2>&1); echo "$ursus_h"
````
<details><summary>result, 5080 chars</summary>

````
import json
from dataclasses import dataclass
from pathlib import Path
from typing import cast


@dataclass(slots=True)
class JsonProvider:
    translations: dict

    def __init__(self, path: Path | dict):
        if isinstance(path, Path):
            self.translations = json.loads(path.read_text())
        else:
            self.translations = path

    def _parse_plurals(self, value: str, count: float):
        # based off of: https://kazupon.github.io/vue-i18n/guide/pluralization.html

        values = [v.strip() for v in value.split("|")]
        if len(values) == 1:
            return value
        elif len(values) == 2:
            return values[0] if count == 1 else values[1]
        elif len(values) == 3:
            if count == 0:
                return values[0]
            else:
                return values[1] if count == 1 else values[2]
        else:
            return values[0]

    def t(self, key: str, default=None, **kwargs) -> str:
        keys = key.split(".")

        translation_value: dict | str = self.translations
        last = len(keys) - 1

        for i, k in enumerate(keys):
            if k not in translation_value:
                break

            try:
                translation_value = translation_value[k]  # type: ignore
            except Exception:
                break

            if i == last:
                for key, value in kwargs.items():
                    translation_value = cast(str, translation_value)
                    if value is None:
                        value = ""
                    if key == "count":
                        translation_value = self._parse_plurals(translation_value, float(value))
                    translation_value = translation_value.replace("{" + key + "}", str(value))  # type: ignore
                return translation_value  # type: ignore

        return default or key
mealie/lang/providers.py:43:def get_locale_provider(accept_language: str | None = Header(None)) -> Translator:
mealie/lang/providers.py:45:    accept_language = accept_language or "en-US"
mealie/lang/providers.py:46:    return factory.get(accept_language)
mealie/lang/providers.py:49:def get_locale_config(accept_language: str | None = Header(None)) -> LocaleConfig:
mealie/lang/providers.py:50:    if accept_language and accept_language in LOCALE_CONFIG:
mealie/lang/providers.py:51:        return LOCALE_CONFIG[accept_language]
grep: ../../../../runs/r1/api-complex/briefs/*.md: No such file or directory
grep: ..
... [2580 more characters]
````
</details>

**24. Bash** 
````
cd $XWORK/runs/r1/api-complex; for f in sk-review sk-coherence sk-audit; do echo "== $f"; grep -nE "ursus |affected|commit\(\)|before_delete|week.*order|sort" $f/transcript.md | grep -vE "^\S+ *-|description" | head -30 | cut -c1-220; done
````
<details><summary>result, 7881 chars</summary>

````
== sk-review
20:1. `ursus check --strict`: every finding is an error to fix first.
21:2. `ursus lint`: redundant `depends_on`, near-duplicates, stale pins, connected components (orphans are `check` errors). Each is a heuristic: confirm with `ursus show ID` before acting.
22:3. `ursus stats`: skewed counts (many nodes, few edges; behaviors without a feature) point at structure problems.
67:A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can see 
70:    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance from the upstream documentation, and the vet heuristics planned for ursus (redundant edges, near-duplicates, st
93:cd /work/mealie; git show --stat HEAD; cat specgraph/graph.json; for f in specgraph/nodes/*; do echo "=== $f"; cat $f; done; ursus check --strict; echo rc=$?; ursus lint; echo rc=$?; ursus stats
182:    "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_contract' passes. The implementer adds this test; it goes through the HTTP API and omits `mode
218:3	A spec graph is read by agents with a limited context and maintained by people with limited patience. Every node must earn its place. These are the properties ursus aims for. Each is marked with how far tools can s
221:6	    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance from the upstream documentation, and the vet heuristics planned for ursus (redundant edges, near-duplicates,
479:                skipped = sorted({d for d, week in occupied if not week})
651:git status --short; ursus check --strict
667:**Verdict: findings.** `ursus check --strict` is clean (0 errors, 0 warnings), `ursus lint` reports 0 findings, and the graph is one connected component. The problems are in the content: six described tests would pas
675:| **MPCOPY-08** | It says "if any write fails", but the test only fails an insert. Committing the inserts first and the replace deletions in a second commit survives. A failed delete would then leave the copies behin
676:| **MPCOPY-05** | "Append and position order apply to the week list" is never asserted. Giving every copied week entry position 0 survives. | Put a week entry on the target date and two hand-ordered week entries on a
== sk-coherence
20:8	M
... [5381 more characters]
````
</details>

**25. Bash** 
````
cd $XWORK/runs/r1/api-complex; for f in author sealed-U1 sealed-U2 open-U1 open-U2; do python3 -c "
import json; d=json.load(open('$f/result.json')); print('$f',{k:d.get(k) for k in ('turns','tool_calls','minutes','cost_usd')})"; done; ls sealed-U1; python3 - <<'E'
import re,collections
t=open('briefs/U1.md').read()+open('briefs/U2.md').read()
for f in ['briefs/U1.md','briefs/U2.md']:
    s=open(f).read(); print(f,len(s),s.count('A RepositoryMeals method does the whole copy'),s.count('A meal plan entry (GroupMealPlan'),s.count('handle_exception'), s.count('mealplan-entries-copied'), s.count('Route on the existing meal plan router'))
E
cat sealed-U1/prompt.md 2>/dev/null; cat open-U1/prompt.md
````
<details><summary>result, 2343 chars</summary>

````
<persisted-output>
Output too large (95.2KB). Full output saved to: /root/.claude/projects/-tmp-claude-0-s-075865784624-scratchpad-x-ws-r1-api-complex/22225c19-13d9-4c30-9040-619fecd09c88/tool-results/bwsw5usx2.txt

Preview (first 2KB):
author {'turns': 24, 'tool_calls': 23, 'minutes': 3.2, 'cost_usd': 0.84}
sealed-U1 {'turns': 9, 'tool_calls': 8, 'minutes': 4.3, 'cost_usd': 0.51}
sealed-U2 {'turns': 12, 'tool_calls': 11, 'minutes': 6.5, 'cost_usd': 0.35}
open-U1 {'turns': 14, 'tool_calls': 13, 'minutes': 7.0, 'cost_usd': 0.64}
open-U2 {'turns': 11, 'tool_calls': 10, 'minutes': 3.9, 'cost_usd': 0.34}
prompt.md
result.json
stderr.log
stream.jsonl.gz
transcript.md
worklog.md
briefs/U1.md 46741 15 15 2 0 1
briefs/U2.md 18787 5 6 0 2 1
You are a developer on the repository in the current directory. Implement the brief below. It was generated from a specification you have no access to; the brief and the code in this directory are all you have, and nobody can answer questions. Earlier units of the same project may already be committed.

Rules:
- Implement what the brief says, with tests. Follow the repository's own conventions.
- Whenever the brief leaves you without something you need, contradicts itself or the code, or points at something it does not contain, write it down when it happens in `/work/handoff/worklog.md`: which node, what was missing or wrong, where you got it from in the end (code, own assumption, nowhere), and what you did. Then make the most sensible choice and go on. Only things that really happened; an empty log is fine.
- Work only inside this directory.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

End with a short summary: what you built, which checks you ran with their results, and which parts of the brief you did not follow and why.

THE BRIEF (U1: Copy endpoint: shift, order, modes, week entries, validation, overlap, atomicity):
...
</persisted-output>
Shell cwd was reset to $XWORK/ws/r1/api-complex
````
</details>

Almost done: checking a few skill passages quoted by the worklogs, then writing `eval.json`.


**26. Bash** 
````
cd $XWORK/ws/r1/api-complex/author/.claude/skills; cat ursus-coherence/SKILL.md ursus-audit/SKILL.md ursus-review/SKILL.md
````
<details><summary>result, 6194 chars</summary>

````
---
name: ursus-coherence
description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
---

# Is the change coherent with the spec?

Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Read-only; report, do not edit.

1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, and any ids named in the changed tests. With none, say so: a behaviour change with no node is a finding.
2. **Context.** `ursus context ID` for each touched node; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding.
3. **Judge**, per touched node and for the diff as a whole:
    - `stale-node`: the code now does something the node contradicts or no longer states.
    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
    - `code-beyond-spec`: the code does more than the nodes allow.
    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (a string grep, a file-exists check, a test filter or name that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`, `playwright test --list -g T`), a renamed test). Judge each touched node's verification by reading what it runs against the code and, for a node the code change claims to implement, by the before/after check (docs `minimalism.md#2-executable-verification`): with the source files reverted to `HEAD^` and the new tests kept, the verification must fail; and by a mutation check for each property the node states (whole words, ordering, a bound, case rules): change the one line of new code that implements that property, run the verification (it must fail), restore; this is the only place verification quality is checked.
    - `unreviewed-affected`: a node listed by `ursus affected` that the change leaves stale or never looked at.
    - `unrelated-spec-edit`: a graph edit that does not correspond to the code change.
4. **Evidence only.** Keep a finding only if you confirmed it: a command you ran and its output, or a file:line that contradicts a node's text. Drop
... [3694 more characters]
````
</details>

**27. Bash** 
````
export XWORK=$XWORK; python3 /home/user/ursus/experiments/xrepo/run.py r1 in api-complex author '
echo MPCOPY-08 handle_exception $(ursus -g specgraph context MPCOPY-08 | grep -c handle_exception)
echo MPCOPY-01 Backend-only $(ursus -g specgraph context MPCOPY-01 | grep -c "Backend only")
echo MPCOPY-01 gaps-rule $(ursus -g specgraph context MPCOPY-01 | grep -c "can have gaps")
echo DOM-self $(ursus -g specgraph context DOM-MEALPLAN | grep -c "^- DOM-MEALPLAN")
echo feature-lists-children $(ursus -g specgraph context MPCOPY | grep -c MPCOPY-09)
ursus init' 2>&1 | grep -v UV_NATIVE; grep -n "property" /home/user/ursus/docs/minimalism.md /home/user/ursus/docs/workflow.md
````
<details><summary>result, 628 chars</summary>

````
MPCOPY-08 handle_exception 0
MPCOPY-01 Backend-only 0
MPCOPY-01 gaps-rule 0
DOM-self 1
feature-lists-children 0
error: unrecognized subcommand 'init'

  tip: some similar subcommands exist: 'pin', 'lint'

Usage: ursus [OPTIONS] <COMMAND>

For more information, try '--help'.
/home/user/ursus/docs/minimalism.md:6:    The format itself defines structural limits (listed per property). The "heuristic" parts are guidance from the upstream documentation, and the vet heuristics planned for ursus (redundant edges, near-duplicates, stale pins, components) are not yet specified here; see the [CLI reference](cli.md) for what exists.
````
</details>

**28. Bash** 
````
cd $XWORK/ws/r1/api-complex/author; git log -1 --format=%B
````
<details><summary>result, 663 chars</summary>

````
docs: add the spec graph for the meal plan copy

The graph specifies POST /api/households/mealplans/copy. The code does not implement it yet.

Open decisions:
- MPCOPY-01 to MPCOPY-09, API-MPCOPY and POL-MPCOPY name tests that implementers must add.
- DEC-MPCOPY-SLOTS defines which target entries each mode uses.
- DEC-MPCOPY-EVENT defines the single notification.
- MPCOPY-06 rejects target dates that are after the last date that Python supports.
Shell cwd was reset to $XWORK/ws/r1/api-complex
````
</details>

**29. Bash** 
````
cd $XWORK/runs/r1/api-complex; cat > $XWORK/ws/r1/api-complex/mk_eval.py <<'E'
import json
def R(i,nodes,ev,brief="full"):
    return {"id":i,"in_graph":"full","nodes":nodes,"in_brief":brief,"sealed":"met","open":"met","first_loss":"none","evidence":ev}
reqs=[
 R("R1",["API-MPCOPY"],"U1 brief carries API-MPCOPY (route, camelCase, 201, created, skippedDays) only because the author listed it in the unit; context of the behaviors does not include it. Hidden test R1_R2 passes in both arms; node test test_copy_mealplan_contract passes in both."),
 R("R2",["MPCOPY-01","MPCOPY-05"],"All copied fields listed in MPCOPY-01; both arms copy entry_type, recipe_id, title, text, recipe_scale with one offset. Hidden test passes."),
 R("R3",["MPCOPY-02","DOM-MEALPLAN","DEC-MPCOPY-TX"],"Both compute positions themselves and do not use RepositoryMeals.create. Hidden test_R3 passes. Week-list manual order is correct in code but unpinned by either arm's tests (weekorder mutation: 11/11 and 22/22 pass)."),
 R("R4",["MPCOPY-02"],"Hidden test_R4 passes in both."),
 R("R5",["MPCOPY-03","DEC-MPCOPY-SLOTS"],"Hidden test_R5 passes in both."),
 R("R6",["MPCOPY-04","DEC-MPCOPY-SLOTS"],"Hidden test_R6 passes in both."),
 R("R7",["MPCOPY-05"],"Hidden test_R7 passes in both."),
 R("R8",["MPCOPY-06"],"Pydantic model validator in both; hidden test_R8 passes."),
 R("R9",["MPCOPY-07","DEC-MPCOPY-TX"],"Both read sources and targets before any change; hidden test_R9 passes for append and replace."),
 R("R10",["MPCOPY-08","DEC-MPCOPY-TX"],"One commit in both; hidden test_R10 passes. Sealed builds the response after the commit (a read error there would report failure for a saved copy; not a failed write, not reproduced); open builds it before. Neither arm's atomicity test catches a commit placed between the inserts and the replace deletes (twocommits mutation: all pass in both)."),
 R("R11",["POL-MPCOPY","MPCOPY-01"],"Hidden test_R11 passes; removing the household filter fails the household test in both arms."),
 R("R12",["MPCOPY-09","DEC-MPCOPY-EVENT"],"U2 brief. One event after commit, none when nothing created; hidden test_R12 passes. Caveat in both: non-en-US requests get the raw key as message text (mealie/pkgs/i18n/json_provider.py returns the key when missing), consistent with the repo's en-US-only rule."),
 R("R13",["POL-MPCOPY","DOM-MEALPLAN"],"Existing meal plan tests and event bus tests pass in both trees (re-run); checks.json suite_exit 0 for both."),
]
P="pass"
def V(n,t,s=P,o=P,c=""): return {"node":n,"text":t,"sealed":s,"open":o,"comment":c}
def T(n,name,c=""): return V(n,"pytest test_group_mealplan_copy.py::test_copy_mealplan_"+name,c=c)
NE="not-executable"
ver=[
 V("DOM-MEALPLAN","pytest tests/integration_tests/user_household_tests/test_group_mealplan.py",c="Regression only; passes without the feature."),
 V("POL-MPCOPY","pytest test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service"
... [14045 more characters]
````
<details><summary>result, 110 chars</summary>

````
13 16 13
author
sealed
open
Shell cwd was reset to $XWORK/ws/r1/api-complex
````
</details>

I wrote `eval.json` to `$XWORK/runs/r1/api-complex/eval.json`. It's outside my working directory, so the app can't open it as a file. The three checkouts are clean.

1. All of R1–R13 are in the graph and briefs and met in both arms (13/13 hidden tests each); V1 is a recorded decision, and I found no test that asks more than the request does.
2. Both arms share two weak tests: week entries losing their manual order goes unnoticed (MPCOPY-05), as does committing the new copies before `replace` deletes (MPCOPY-08). `sk-review` and `sk-audit` caught both; `sk-coherence` missed both.
3. The biggest ursus gap: `context` drops other nodes' `constraints[]` and `implements` targets, and `affected` ignores `implements`; only the author's workaround of listing those nodes in each unit kept the briefs complete.
4. Also: 36k of the 65k brief characters are duplicates, and `ursus-implement` omits the `Spec: ID` trailer, so both open-arm commits fail `ursus sync`.
5. Graph access changed little (about 11 minutes per arm); open wrote more tests and saw that notifications belonged to the second unit, but it also had the skill and this is one run, so I can't credit the graph.
