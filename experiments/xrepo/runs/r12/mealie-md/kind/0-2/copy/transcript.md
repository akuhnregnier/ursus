# 0-2 / copy


**1. Read** 
````
{
 "file_path": "/work/mealie/spec/README.md"
}
````
<details><summary>result, 10053 chars</summary>

````
1	# The spec
2	
3	## Four levels
4	
5	| | Level | Says | Stands in | Decided by |
6	|---|---|---|---|---|
7	| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
8	| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
9	| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
10	| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |
11	
12	Every statement stands on one level. Take the first question that you answer with yes:
13	
14	1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
15	2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
16	3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
17	4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
18	5. None of these: leave it to the code, such as names, files, structure and steps.
19	
20	A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.
21	
22	## How these files work
23	
24	- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
25	- Before you start, read in full:
26	  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
27	  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
28	  - the goals of the other parts of the product too, since a change can go again
... [7553 more characters]
````
</details>

**2. Bash** 
````
git status && git log --oneline -5 && ls spec ci && grep -rniE "mealplans/copy|skippedDays|skipped_days|CopyMode|copy.*meal ?plan|meal ?plan.*cop|PlanEntryCopy|MealPlanCopy" --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.venv . | cut -c1-200
````
<details><summary>result, 9629 chars</summary>

````
On branch copy-change
nothing to commit, working tree clean
6fb19ae feat!: remove creating a recipe from an export zip
e446e49 Start
ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

spec:
README.md
product
technical
grep: ./.ruff_cache/0.17.7/326235482586051416: binary file matches
grep: ./.ruff_cache/0.17.7/18412275593207598554: binary file matches
./spec/product/cooking/meal-plan/entries-and-copies.md:111:POST /api/households/mealplans/copy with startDate, endDate (both included) and targetStartDate copies the household's own entries of those d
./spec/product/cooking/meal-plan/entries-and-copies.md:139:With mode skip, a target day that already has day entries gets no copies and is listed in skippedDays.
./spec/product/cooking/meal-plan/entries-and-copies.md:140:Day and week lists are judged separately: a week entry does not occupy its day, week entries are not copied onto a date where a week entry al
./spec/product/cooking/meal-plan/entries-and-copies.md:153:Whoever subscribes to new meal plan entries gets one notification for a whole copy, naming the number of entries and the first and last targe
./spec/product/cooking/meal-plan/entries-and-copies.md:284:The created entries are listed by date, day entries before week entries, then by position. skippedDays is in date order and is empty in the o
./frontend/app/composables/use-mealplan-scale.ts:6: * Editable copy of a meal plan entry's recipe scale.
./dev/code-generation/openapi.json:1:{"openapi": "3.1.0", "info": {"title": "Mealie", "description": "\nMealie is a web application for managing your recipes, meal plans, and shopping lists. This is t
./tests/integration_tests/admin_tests/test_admin_user_actions.py:164:        response = api_client.post(api_routes.households_mealplans, json=new_plan, headers=unique_user_fn_scoped.token)
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:44:    response = api_client.post(api_routes.households_mealplans_copy, json=payload, headers=user.token)
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:69:def test_copy_mealplan_contract(api_client: TestClient, unique_user: TestUser):
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:79:    assert set(body) == {"created", "skippedDays"}
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:80:    assert body["skippedDays"] == []
./tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:93:    assert em
... [7129 more characters]
````
</details>

**3. Bash** 
````
cat spec/product/cooking/meal-plan/entries-and-copies.md; ls -R spec; cat ci/check-spec.sh
````
<details><summary>result, 19830 chars</summary>

````
# Meal plan entries

## Rules

### Removing an entry leaves the others untouched

Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps.
A list is renumbered from 0 when an entry is moved out of it by a change, or when it is reordered.

Verified by: integration test

### A person named on an entry is of the household

Any new field of an entry that names a person, such as who cooks, takes only the id of a member of the household; any other id answers 404 and nothing is saved.
Somebody who never sees the plan would be counted on to cook.

Verified by: integration test

### A copied entry starts without marks

Whatever is added to an entry that tells what happened to it, such as cooked or confirmed, is not taken over by a copy: the copy starts without it.
Otherwise next week's meals looked already done.

Verified by: integration test

### A moved user takes their entries along

A user moved to another household takes all their entries, past ones included, into that household's plan.

Verified by: integration test

### Week entries are opt-in for API clients

A client of the entry list gets only day entries unless it asks for week entries, even when its own query filter would match them.

Why: Existing API clients expect every entry to be on a specific day.

Verified by: integration test

### Planning checks only the recipe's group

Adding or changing an entry accepts any recipe of the requester's group, including one of a private household; an unknown recipe or one of another group answers 404.

Why: Entries may reference recipes from any household in the group.

Verified by: integration test

### Planned entries

Add, read, change, order and remove the entries of the plan.

Verified by: integration test

#### Adding an entry places it by meal type

POST /api/households/mealplans adds an entry of the requester and answers 201.
Without a meal type it is a breakfast.
It goes into its list after the last entry of the same meal type; if there is none, before the first entry of a later type, else at the end.
A recipe of another group answers 404.
Subscribers to new meal plan entries are notified.

Verified by: integration test

#### Changing an entry; moving it places it anew

PUT /api/households/mealplans/{id} changes an entry.
If its date changes, or it turns from a day entry into a week entry or back, it is placed in the new list by meal type like a new entry.
Otherwise it keeps its position, also when its meal t
... [17330 more characters]
````
</details>

**4. Bash** 
````
cat mealie/repos/repository_meals.py; cat mealie/schema/meal_plan/new_meal.py; sed -n 225,290p mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 18966 chars</summary>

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
... [16466 more characters]
````
</details>

**5. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; grep -n "class MealieModel" -A40 mealie/schema/_mealie/mealie_model.py; grep -rn "PlanEntryCopy\|mealplans/copy\|skippedDays\|mealplans\.copy\|households/mealplans" frontend/app dev/code-generation/*.py docs/docs --include=* -I | cut -c1-200; grep -n "CopyMode\|PlanEntryCopy" -r frontend/app; cat mise.toml | grep -n -A8 "dev:generate"
````
<details><summary>result, 23955 chars</summary>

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
... [21455 more characters]
````
</details>

**6. Bash** 
````
grep -rniE "cop(y|ie)|replace|skip|at once" spec/product/cooking/meal-plan spec/technical spec/product/general.md spec/product/cooking/general.md | grep -v "entries-and-copies.md" | cut -c1-220; grep -rn "#copy\|#a-copy\|entries-and-copies.md#" spec; git ls-files dev/code-generation | head; grep -c PlanEntry frontend/app/lib/api/types/meal-plan.ts; grep -n "Copy" frontend/app/lib/api/types/meal-plan.ts; cat spec/product/cooking/meal-plan/general.md
````
<details><summary>result, 10688 chars</summary>

````
spec/product/cooking/meal-plan/planner-pages.md:78:A date that cannot be read is replaced by the default.
spec/product/cooking/meal-plan/planner-pages.md:158:A change still waiting is saved at once when the control goes away, and a refresh of the plan meanwhile does not overwrite it.
spec/product/cooking/meal-plan/planner-pages.md:176:If no replacement can be added, for example because no recipe matches the rules, the old meal stays.
spec/product/cooking/meal-plan/planner-pages.md:209:The meal type chip on a card opens the list of meal types; picking one saves it at once and the meal keeps its position.
spec/product/cooking/meal-plan/planner-pages.md:222:The replacement has scale 1 and is placed like a new entry, so it may not keep the old position.
spec/product/cooking/meal-plan/random-meals-and-rules.md:7:Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and mea
spec/product/cooking/meal-plan/random-meals-and-rules.md:146:When a particular weekday is chosen, a hint says that weekday rules skip week entries.
spec/product/cooking/meal-plan/random-meals-and-rules.md:160:Delete on a rule card removes the rule at once, with no confirmation.
spec/product/cooking/meal-plan/general.md:17:### Changes replace the whole item
spec/product/cooking/meal-plan/general.md:19:Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value.
spec/product/cooking/meal-plan/general.md:48:Seven copies looked like seven meals to cook.
spec/product/cooking/meal-plan/general.md:59:### Removing and switching off happen at once
spec/product/cooking/meal-plan/general.md:99:Whatever adds, moves, copies or removes entries keeps the order of the others in every list; only reordering changes it.
spec/product/cooking/meal-plan/general.md:108:The calendar feed shows them as spanning the week, and a copy takes them along.
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:18:There is none until someone with the permission to manage the household creates one; creating again replaces it, deleting disables the feed, and an unknown o
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:94:Unknown placeholders and missing values are replaced by nothing, and the blank lines this leaves are collapsed.
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:120:Creating, changing, deleting and copying entries
... [8188 more characters]
````
</details>

**7. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

def cut(path, start, end, new=""):
    p = Path(path)
    s = p.read_text()
    a, b = s.index(start), s.index(end)
    assert a < b
    p.write_text(s[:a] + new + s[b:])

spec = "spec/product/cooking/meal-plan/entries-and-copies.md"
sub(spec, "answers 201 with created (entries in the usual shape) and skippedDays.", "answers 201 with created (entries in the usual shape).")
sub(spec, ", when the target lies so late that a copied week could not be dated, or when mode is not append, replace or skip.", ", or when the target lies so late that a copied week could not be dated.")
cut(spec, "#### Copy mode append (default)", "#### A copy is all or nothing", """#### Copies follow what is already there

A copy removes nothing: the entries on the target days stay, and the copies follow them in their lists.
A mode sent with the call, as older apps do, is ignored whatever its value.

Verified by: integration test

""")
sub(spec, "\nOnly a copy in replace mode removes several at once.", "")
sub(spec, "A copy whose source days have no entries answers 201 with an empty created list.\nIn replace mode it still empties the target days.", "A copy whose source days have no entries answers 201 with an empty created list.")
sub(spec, " skippedDays is in date order and is empty in the other modes.", "")
p = Path(spec)
s = p.read_text()
i = s.index("\n#### Replace keeps a week that began earlier")
p.write_text(s[:i].rstrip("\n") + "\n")

schema = "mealie/schema/meal_plan/new_meal.py"
cut(schema, "class PlanEntryCopyMode(StrEnum):", "class PlanEntryCopyCreate(MealieModel):")
sub(schema, "    target_start_date: date\n    mode: PlanEntryCopyMode = PlanEntryCopyMode.append\n", "    target_start_date: date\n")
sub(schema, "    created: list[PlanEntryOut]\n    skipped_days: list[date]\n", "    created: list[PlanEntryOut]\n")

repo = "mealie/repos/repository_meals.py"
sub(repo, "    PlanEntryCopyMode,\n", "")
cut(repo, "            # a list is identified by its date", "            copies: list[GroupMealPlan] = []", """            # a list is identified by its date and whether it holds week entries
            next_positions: dict[tuple[date, bool], int] = {}
            for entry in targets:
                # entries are in position order, so the last one of a list wins
                next_positions[(entry.date, entry.end_date is not None)] = entry.position + 1

""")
sub(repo, """                is_week = source.end_date is not None
                key = (new_date, is_week)
                if key in occupied:
                    continue

""", """                key = (new_date, source.end_date is not None)
""")
sub(repo, """            if data.mode is PlanEntryCopyMode.replace:
                for entry in targets:
                    self.ses
... [6372 more characters]
````
<details><summary>result, 4683 chars</summary>

````
Found 13 errors (13 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
12 files reformatted, 837 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
507 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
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
 M spec/product/cooking/meal-plan/entries-and-copies.md
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
 mealie/repos/repository_meals.py                   |  23 +---
 mealie/routes/households/controller_mealplan.py    |   4 +-
 mealie/schema/_mealie/__init__.py                  |   8 +-
 mealie/schema/admin/__init__.py                    |  16 +--
 mealie/schema/group/__init__.py                    |   6 +-
 mealie/schema/household/__init__.py                |  50 +++----
 mealie/schema/meal_plan/__init__.py                |  14 +-
 mealie/schema/meal_plan/new_meal.py                |  10 --
 mealie/schema/openai/__init__.py                   |   6 +-
 mealie/schema/recipe/__init__.py                   |  98 +++++++-------
 mealie/schema/response/__init__.py                 |   2 +-
 mealie/schema/user/__init__.py                     |  12 +-
 .../cooking/meal-plan/entries-and-copies.md        |  34 +----
 .../test_group_mealplan_copy.py                    | 149 ++++++---------------
 14 files changed, 158 insertions(+), 274 deletions(-)
[INFO|migration|L611] 2027-01-01T17:01:01: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:01:01: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:01:01: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_
... [2183 more characters]
````
</details>

The export generator also reordered schema files that have nothing to do with this change, so I'll restore those and look at the test summary.


**8. Bash** 
````
git checkout -q -- 'mealie/schema/*/__init__.py' && sed -i '/^    PlanEntryCopyMode,$/d;/^    "PlanEntryCopyMode",$/d' mealie/schema/meal_plan/__init__.py && git status --short && git diff mealie/ && uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_mealplan*.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^E " /tmp/t.log | tail -20; sh ci/check-spec.sh main; git diff spec
````
<details><summary>result, 10853 chars</summary>

````
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M spec/product/cooking/meal-plan/entries-and-copies.md
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
diff --git a/mealie/repos/repository_meals.py b/mealie/repos/repository_meals.py
index b2edd40..f58ba15 100644
--- a/mealie/repos/repository_meals.py
+++ b/mealie/repos/repository_meals.py
@@ -8,7 +8,6 @@ from mealie.core.exceptions import MealPlanEntriesChanged
 from mealie.db.models.household import GroupMealPlan
 from mealie.schema.meal_plan.new_meal import (
     PlanEntryCopyCreate,
-    PlanEntryCopyMode,
     PlanEntryCopyOut,
     PlanEntryOut,
     PlanEntryReorderUpdate,
@@ -154,23 +153,14 @@ class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
 
             # a list is identified by its date and whether it holds week entries
             next_positions: dict[tuple[date, bool], int] = {}
-            occupied: set[tuple[date, bool]] = set()
-            if data.mode is not PlanEntryCopyMode.replace:
-                for entry in targets:
-                    key = (entry.date, entry.end_date is not None)
-                    # entries are in position order, so the last one of a list wins
-                    next_positions[key] = entry.position + 1
-                    if data.mode is PlanEntryCopyMode.skip:
-                        occupied.add(key)
+            for entry in targets:
+                # entries are in position order, so the last one of a list wins
+                next_positions[(entry.date, entry.end_date is not None)] = entry.position + 1
 
             copies: list[GroupMealPlan] = []
             for source in sources:
                 new_date = source.date + offset
-                is_week = source.end_date is not None
-                key = (new_date, is_week)
-                if key in occupied:
-                    continue
-
+                key = (new_date, source.end_date is not None)
                 position = next_positions.get(key, 0)
                 next_positions[key] = position + 1
                 copies.append(
@@ -189,10 +179,6 @@ class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
                     )
                 )
 
-            if data.mode is PlanEntryCopyMode.replace:
-                for entry in targets:
-                    self.session.delete(en
... [8353 more characters]
````
</details>

**9. Bash** 
````
grep -vE "^\[(INFO|WARNING|DEBUG)" /tmp/t.log | tail -8; sed -n '/Writing Style/,+30p' CONTRIBUTING.md
````
<details><summary>result, 2701 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
bringing up nodes...
bringing up nodes...

........................................................................ [ 85%]
............                                                             [100%]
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

### Toolt
... [201 more characters]
````
</details>

**10. Bash** 
````
git add -u && git commit -qm 'feat!: always append when the meal plan is copied

A copy now always puts the entries after the entries on the target days.

BREAKING CHANGE: POST /api/households/mealplans/copy has no "mode" field.
The server ignores a "mode" that an older app sends. An app that sends
"replace" or "skip" gets the "append" result. The response no longer has
"skippedDays".

The web app changes follow in a separate change.
````
<details><summary>result, 299 chars</summary>

````
🔍 3 Total (in 39ms) 🔗 3 Unique ✅ 1 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
214a1f4 feat!: always append when the meal plan is copied
6fb19ae feat!: remove creating a recipe from an export zip
````
</details>

The meal plan copy now always appends, and I committed it on this branch as `feat!: always append when the meal plan is copied`.

- **Request:** `POST /api/households/mealplans/copy` no longer has `mode`. A `mode` that is still sent is ignored.
- **Answer:** it no longer has `skippedDays`.
- **Code:** the replace and skip logic and the `PlanEntryCopyMode` type are gone.
- **Spec:** the replace and skip entries are removed, and the sentences that mentioned them are updated.
- **Tests:** I rewrote the copy tests to match, including one that sends `append`, `replace`, `skip`, an unknown value and `null`. The meal plan tests, ruff and `ci/check-spec.sh main` pass. I did not run the full test suite.

**What the spec now says beyond your wording** (`meal-plan/entries-and-copies.md`):
- **Copies follow what is already there:** a copy removes nothing, and `mode` is ignored whatever its value. An unknown value used to get a 422.
- **Decisions and kinds of verification:** none changed, and there is nothing to check by hand.

**For the follow-up:**
- **Older apps:** one that sends `replace` or `skip` still gets a success, but the old entries stay and the copies are added after them. The commit message records this as a breaking change.
- **Web app:** I found no call to the copy endpoint and no copy types in `frontend/app`, so this branch leaves nothing there broken.
