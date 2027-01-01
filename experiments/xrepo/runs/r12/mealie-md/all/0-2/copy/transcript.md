# 0-2 / copy


**1. Bash** 
````
cat spec/README.md && git log --oneline | head -5 && git status && ls spec && grep -rniE "skippedDays|skipped_days|mealplans?/copy|copy_mealplan|MealPlanCopy|PlanCopy" --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.venv . | cut -c1-200
````
<details><summary>result, 18717 chars</summary>

````
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read every file of this folder in full, also those on other parts of the product. Above all you need:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change
... [16217 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/spec && ls -R . | head -80; wc -c $(find . -name '*.md') 
````
<details><summary>result, 5154 chars</summary>

````
.:
README.md
product
technical

./product:
accounts
cooking
general.md

./product/accounts:
administration
general.md
users

./product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

./product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

./product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

./product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

./product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

./product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

./product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

./product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

./product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

  9904 ./README.md
   731 ./technical/outgoing-requests.md
   200 ./technical/database.md
  1016 ./technical/sign-in.md
   443 ./technical/code.md
   688 ./technical/queries.md
   697 ./technical/stored-data.md
   289 ./technical/translations.md
   944 ./technical/web-app.md
   523 ./technical/ai-imports.md
 18325 ./product/general.md
  2358 ./product/accounts/administration/general.md
  2343 ./product/accounts/administration/scheduled-tasks.md
  5092 ./product/accounts/administration/ai-and-first-time-setup.md
 15233 ./product/accounts/administration/backups-and-maintenance.md
 16316 ./product/accounts/administration/managing-users-and-households.md
 14248 ./product/accounts/users/sign-in-and-sessions.md
  3493 ./product/accounts/users/general.md
  5672 ./product/accounts/users/external-sign-in.md
  5557 ./product/accounts/users/passwords-and-api-tokens.md
  8139 ./product/accounts/users/registration.md
  9698 ./product/accounts/users/accounts-and-profiles.md
  1127 ./product/accounts/general.md
  1720 ./product/cooking/recipes/cookbooks-organizers/general.md
 10279 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
 14293 ./produ
... [2654 more characters]
````
</details>

**3. Bash** 
````
for f in $(find technical product -name '*.md' | sort -r); do printf '\n=== %s ===\n' "$f"; cat "$f"; done > /tmp/spec_all.txt; wc -l -c /tmp/spec_all.txt
````
<details><summary>result, 31 chars</summary>

````
 13598 508299 /tmp/spec_all.txt
````
</details>

**4. Read** 
````
{
 "file_path": "/tmp/spec_all.txt",
 "allow_large": true
}
````
<details><summary>result, 578713 chars</summary>

````
1	
2	=== technical/web-app.md ===
3	# Web app
4	
5	## Decisions
6	
7	### Household preferences are fetched again on entry
8	
9	The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.
10	
11	Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.
12	
13	### The tab opens before share links are made
14	
15	For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.
16	
17	Why: A browser can block a window that is opened after waiting.
18	
19	### Randomize adds the new meal before it removes the old one
20	
21	The new random entry is created first, so a failure does not lose the current entry.
22	
23	### Recipe filtering has one list of fields
24	
25	Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
26	Why: A field added once shows up everywhere.
27	
28	=== technical/translations.md ===
29	# Translations
30	
31	## Constraints
32	
33	### Only the en-US texts are edited by hand
34	
35	A new or changed text is added to the en-US locale files only.
36	All other locales are managed through Crowdin and are never modified.
37	Tests do not hardcode non-English translations.
38	
39	Verified by: integration test
40	
41	=== technical/stored-data.md ===
42	# Stored data
43	
44	## Decisions
45	
46	### A day of cooking counts as its end
47	
48	Dates picked for cooking are stored as 23:59:59 local time of that day.
49	
50	Why: So that the entry comes after the recipe's creation on the same day.
51	
52	### The household of an entry is not stored on it
53	
54	An entry stores its group and its user, and counts for whatever household that user is in now.
55	
56	Why: The plan's household comes from the entry's user.
57	
58	### Generated subjects are stored as text keys
59	
60	Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.
61	
62	Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
63	
64	=== technical/sign-in.md ===
65	# Sign-in and sessions
66	
67	## Decisions
68	
69	### The password is changed before everything else
70	
71	On Submit the wizard first changes the password, signs in again with it, and saves the account details; only then does it apply the other settings.
... [576213 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie && cat mealie/schema/meal_plan/new_meal.py; cat mealie/repos/repository_meals.py; grep -n -B5 -A40 "copy" mealie/routes/households/controller_mealplan.py; cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; grep -n "MealieModel\b" -A20 mealie/schema/_mealie/mealie_model.py | head -50; cat ci/check-spec.sh; grep -n -A25 "Writing Style" CONTRIBUTING.md; git log -2 --format='%B---'; python3 - <<'E'
import json
d=json.load(open('dev/code-generation/openapi.json'))
print('/api/households/mealplans/copy' in d['paths'], [k for k in d['components']['schemas'] if 'Copy' in k])
E
git log -1 --format=%h -- dev/code-generation/openapi.json; git check-ignore -v dev/code-generation/openapi.json
````
<details><summary>result, 2187 chars</summary>

````
<persisted-output>
Output too large (49.2KB). Full output saved to: /root/.claude/projects/-work-mealie/abef1e97-4ae0-40cb-9f86-21eef75f24f7/tool-results/br8h3df4q.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

I've read the whole spec, as its README asks. Now I'm reading the copy code and its tests.


**6. Bash** 
````
sed -n 70,200p mealie/schema/meal_plan/new_meal.py; cat mealie/repos/repository_meals.py; grep -n -B25 -A30 "def copy" mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 16509 chars</summary>

````
class PlanEntryCopyCreate(MealieModel):
    start_date: date
    end_date: date
    """The last day to copy (included)"""
    target_start_date: date
    mode: PlanEntryCopyMode = PlanEntryCopyMode.append

    @model_validator(mode="after")
    def validate_range(self):
        length = self.end_date - self.start_date
        if length < timedelta(0):
            raise ValueError("`end_date` must not be before `start_date`")
        if length >= timedelta(days=MAX_COPY_RANGE_DAYS):
            raise ValueError(f"at most {MAX_COPY_RANGE_DAYS} days can be copied at once")
        # a week entry on the last target day ends `WEEK_ENTRY_LENGTH` after it
        if date.max - self.target_start_date < length + WEEK_ENTRY_LENGTH:
            raise ValueError("`target_start_date` is too late for the copied range")

        return self


class PlanEntryCreate(MealieModel):
    date: date
    end_date: datetime.date | None = None
    entry_type: PlanEntryType = PlanEntryType.breakfast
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
from datetime import UTC, date, datetime
from typing i
... [14009 more characters]
````
</details>

**7. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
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

**8. Bash** 
````
grep -n -B3 -A25 "class MealieModel" mealie/schema/_mealie/mealie_model.py; cat ci/check-spec.sh; grep -n -A25 "Writing Style" CONTRIBUTING.md; git log -1 --format='%B---'; grep -c "mealplans/copy" dev/code-generation/openapi.json; git ls-files dev/code-generation | head; git check-ignore -v dev/code-generation/openapi.json; grep -n "PlanEntry\(Copy\|Create\)" -r frontend/app/lib/api/types
````
<details><summary>result, 11442 chars</summary>

````
71-    tokenized = "tokenized"
72-
73-
74:class MealieModel(BaseModel):
75-    _fuzzy_similarity_threshold: ClassVar[float] = 0.5
76-    _normalize_search: ClassVar[bool] = False
77-    _searchable_properties: ClassVar[list[str]] = []
78-    """
79-    Searchable properties for the search API.
80-    The first property will be used for sorting (order_by)
81-    """
82-    model_config = ConfigDict(alias_generator=camelize, populate_by_name=True)
83-
84-    @model_validator(mode="before")
85-    @classmethod
86-    def fix_hour_only_tz[T: BaseModel](cls, data: T) -> T:
87-        """
88-        Fixes datetimes with timezones that only have the hour portion.
89-
90-        Pydantic assumes timezones are in the format +HH:MM, but postgres returns +HH.
91-        https://github.com/pydantic/pydantic/issues/8609
92-        """
93-        for field in _exact_datetime_fields(cls):
94-            try:
95-                if not isinstance(val := getattr(data, field), str):
96-                    continue
97-            except AttributeError:
98-                continue
99-            if re.search(HOUR_ONLY_TZ_PATTERN, val):
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (30)
set -uf
SPEC=${SPEC:-spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-30}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the comm
... [8942 more characters]
````
</details>

**9. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

p = "mealie/schema/meal_plan/new_meal.py"
s = open(p).read()
a = s.index("class PlanEntryCopyMode(StrEnum):")
b = s.index("class PlanEntryCopyCreate(MealieModel):")
open(p, "w").write(s[:a] + s[b:])
sub(p, "    target_start_date: date\n    mode: PlanEntryCopyMode = PlanEntryCopyMode.append\n", "    target_start_date: date\n")
sub(p, "    created: list[PlanEntryOut]\n    skipped_days: list[date]\n", "    created: list[PlanEntryOut]\n")

p = "mealie/repos/repository_meals.py"
sub(p, "    PlanEntryCopyMode,\n", "")
sub(p, """        Copies the entries dated `start_date` through `end_date` so that the first day lands on `target_start_date`.
""", """        Copies the entries dated `start_date` through `end_date` so that the first day lands on `target_start_date`.
        The copies follow the entries which are already in the target lists.
""")
s = open(p).read()
a = s.index("            # a list is identified by its date")
b = s.index("            copies: list[GroupMealPlan] = []")
s = s[:a] + """            # a list is identified by its date and whether it holds week entries
            # entries are in position order, so the last one of a list wins
            next_positions = {(entry.date, entry.end_date is not None): entry.position + 1 for entry in targets}

""" + s[b:]
open(p, "w").write(s)
sub(p, """                key = (new_date, is_week)
                if key in occupied:
                    continue

""", """                key = (new_date, is_week)
""")
sub(p, """            if data.mode is PlanEntryCopyMode.replace:
                for entry in targets:
                    self.session.delete(entry)

""", "")
sub(p, """            result = PlanEntryCopyOut(
                created=[self.schema.model_validate(created_by_id[entry.id]) for entry in copies],
                skipped_days=sorted(day for day, is_week in occupied if not is_week),
            )
""", """            result = PlanEntryCopyOut(
                created=[self.schema.model_validate(created_by_id[entry.id]) for entry in copies]
            )
""")

p = "mealie/routes/households/controller_mealplan.py"
sub(p, """        `targetStartDate`. `mode` decides what happens to entries already on the target days.
""", """        `targetStartDate`. The copies follow the entries which are already on the target days.
""")
sub(p, "        # one event for the whole copy; entries removed by `replace` aren't announced\n", "        # one event for the whole copy\n")

p = "spec/product/cooking/meal-plan/entries-and-copies.md"
sub(p, "and answers 201 with created (entries in the usual shape) and skippedDays.", "and answers 201 with created (entries in the usual shape).")
sub(p, "when the target lies so late that a copied week could not be dated, or when mode is not append, replace or skip."
... [7228 more characters]
````
<details><summary>result, 1592 chars</summary>

````
4:    PlanEntryCopyCreate,
5:    PlanEntryCopyMode,
6:    PlanEntryCopyOut,
25:    "PlanEntryCopyCreate",
26:    "PlanEntryCopyMode",
27:    "PlanEntryCopyOut",
 mealie/repos/repository_meals.py                   |  23 +---
 mealie/routes/households/controller_mealplan.py    |   4 +-
 mealie/schema/meal_plan/new_meal.py                |  10 --
 .../cooking/meal-plan/entries-and-copies.md        |  34 +----
 .../test_group_mealplan_copy.py                    | 148 ++++++---------------
 5 files changed, 51 insertions(+), 168 deletions(-)
mealie/core/security/__init__.py:1: in <module>
    from .security import *
mealie/core/security/security.py:10: in <module>
    from mealie.core.security.providers.auth_provider import AuthProvider
mealie/core/security/providers/auth_provider.py:7: in <module>
    from mealie.repos.all_repositories import get_repositories
mealie/repos/__init__.py:1: in <module>
    from .repository_factory import AllRepositories
mealie/repos/repository_factory.py:45: in <module>
    from mealie.repos.repository_meal_plan_rules import RepositoryMealPlanRules
mealie/repos/repository_meal_plan_rules.py:4: in <module>
    from mealie.schema.meal_plan.plan_rules import PlanRulesDay, PlanRulesOut, PlanRulesType
mealie/schema/meal_plan/__init__.py:3: in <module>
    from .new_meal import (
E   ImportError: cannot import name 'PlanEntryCopyMode' from 'mealie.schema.meal_plan.new_meal' (/work/mealie/mealie/schema/meal_plan/new_meal.py)
mealie/schema/meal_plan/__init__.py:5:    PlanEntryCopyMode,
mealie/schema/meal_plan/__init__.py:26:    "PlanEntryCopyMode",
````
</details>

That change is from my own edit script. The failure is expected: the generated schema exports still name the removed enum, so I'll regenerate them with the project's generator.


**10. Bash** 
````
cat dev/code-generation/main.py; grep -n "def main\|__main__" -A8 dev/code-generation/gen_py_schema_exports.py; uv run --frozen python dev/code-generation/gen_py_schema_exports.py 2>&1 | tail; git status --short
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_mealplan*.py 2>&1 | tail -15; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; sh ci/check-spec.sh main; grep -rnE "PlanEntryCopyMode|skipped_days|skippedDays" mealie tests spec frontend/app docs 2>/dev/null | grep -v pycache
````
<details><summary>result, 6617 chars</summary>

````
import argparse
from pathlib import Path

import gen_py_pytest_data_paths
import gen_py_pytest_routes
import gen_py_schema_exports
import gen_ts_locales
import gen_ts_types
import gen_ts_unit_systems
from utils import log

CWD = Path(__file__).parent


def main():
    parser = argparse.ArgumentParser(description="Run code generators")
    parser.add_argument(
        "generators",
        nargs="*",
        help="Specific generators to run (schema, types, locales, unit-systems, data-paths, routes, crowdin-approvals). If none specified, all except crowdin-approvals will run.",  # noqa: E501 - long line
    )
    args = parser.parse_args()

    # Define all available generators
    all_generators = {
        "schema": (gen_py_schema_exports.main, "schema exports"),
        "types": (gen_ts_types.main, "frontend types"),
        "locales": (gen_ts_locales.main, "locales"),
        "unit-systems": (gen_ts_unit_systems.main, "unit systems"),
        "data-paths": (gen_py_pytest_data_paths.main, "test data paths"),
        "routes": (gen_py_pytest_routes.main, "pytest routes"),
        "crowdin-approvals": (gen_ts_locales.remove_crowdin_approvals, "Crowdin approval removal"),
    }

    # Changes Crowdin rather than local files, so it only runs when requested
    opt_in_generators = {"crowdin-approvals"}

    # Determine which generators to run
    if args.generators:
        # Validate requested generators
        invalid_generators = [g for g in args.generators if g not in all_generators]
        if invalid_generators:
            log.error(f"Invalid generator(s): {', '.join(invalid_generators)}")
            log.info(f"Available generators: {', '.join(all_generators.keys())}")
            return

        generators_to_run = [(all_generators[g][0], all_generators[g][1]) for g in args.generators]
    else:
        # Run all generators (default behavior)
        generators_to_run = [value for key, value in all_generators.items() if key not in opt_in_generators]

    # Run the selected generators
    for func, name in generators_to_run:
        log.info(f"Generating {name}...")
        func()


if __name__ == "__main__":
    main()
88:def main() -> None:
89-    modules = find_modules(SCHEMA_PATH)
90-
91-    template_paths: list[pathlib.Path] = []
92-    for module in modules:
93-        log.debug(f"Module: {module.directory.name}")
94-        for file in module.files:
95-            log.debug(f"  File: {file.import_path}")
96-            log.debug(f"    Classes: 
... [4117 more characters]
````
</details>

The generator also touched other `__init__.py` files. I'll check what changed there and get the test summary, which the log output hid.


**11. Bash** 
````
git diff --stat -- mealie/schema; git diff -- mealie/schema/user/__init__.py mealie/schema/meal_plan/__init__.py | head -60
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_mealplan*.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED" /tmp/t.log | tail
````
<details><summary>result, 2294 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |  8 +--
 mealie/schema/admin/__init__.py     | 16 +++---
 mealie/schema/group/__init__.py     |  6 +--
 mealie/schema/household/__init__.py | 50 +++++++++----------
 mealie/schema/meal_plan/__init__.py | 14 +++---
 mealie/schema/meal_plan/new_meal.py | 10 ----
 mealie/schema/openai/__init__.py    |  6 +--
 mealie/schema/recipe/__init__.py    | 98 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  |  2 +-
 mealie/schema/user/__init__.py      | 12 ++---
 10 files changed, 105 insertions(+), 117 deletions(-)
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 2af28d8..93eb926 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -2,7 +2,6 @@
 from .mealplan_ical import MealPlanICalTokenOut
 from .new_meal import (
     PlanEntryCopyCreate,
-    PlanEntryCopyMode,
     PlanEntryCopyOut,
     PlanEntryCreate,
     PlanEntryOut,
@@ -16,14 +15,7 @@ from .new_meal import (
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
 
 __all__ = [
-    "PlanRulesCreate",
-    "PlanRulesDay",
-    "PlanRulesOut",
-    "PlanRulesPagination",
-    "PlanRulesSave",
-    "PlanRulesType",
     "PlanEntryCopyCreate",
-    "PlanEntryCopyMode",
     "PlanEntryCopyOut",
     "PlanEntryCreate",
     "PlanEntryOut",
@@ -34,4 +26,10 @@ __all__ = [
     "PlanEntryUpdate",
     "RandomPlanEntryCreate",
     "MealPlanICalTokenOut",
+    "PlanRulesCreate",
+    "PlanRulesDay",
+    "PlanRulesOut",
+    "PlanRulesPagination",
+    "PlanRulesSave",
+    "PlanRulesType",
 ]
diff --git a/mealie/schema/user/__init__.py b/mealie/schema/user/__init__.py
index c5a4f8f..c946419 100644
--- a/mealie/schema/user/__init__.py
+++ b/mealie/schema/user/__init__.py
@@ -53,6 +53,12 @@ __all__ = [
     "Token",
     "TokenData",
     "UnlockResults",
+    "ForgotPassword",
+    "PasswordResetToken",
+    "PasswordResetTokenSave",
+    "PrivatePasswordResetToken",
+    "ResetPassword",
+    "ValidateResetToken",
     "ChangePassword",
     "CreateToken",
     "DeleteTokenResponse",
@@ -77,10 +83,4 @@ __all__ = [
     "UserRatingUpdate",
     "UserRatings",
     "UserSummary",
-    "ForgotPassword",
0
````
</details>

The other files only got a different order from the generator, so I'll revert them and remove just the two lines for the deleted enum.


**12. Bash** 
````
git checkout -q -- mealie/schema/*/__init__.py && sed -i '/PlanEntryCopyMode/d' mealie/schema/meal_plan/__init__.py && git status --short && grep -nE "[0-9]+ (passed|failed)|FAILED|Error" /tmp/t.log | head; tail -c 600 /tmp/t.log; echo; uv run --frozen pytest -p no:logging -n 2 -rf tests/integration_tests/user_household_tests/test_group_mealplan*.py 2>/dev/null | grep -E "collected|items|passed|failed|FAILED|PASSED|\[" | grep -vE "^\[(INFO|WARN)" | tail
````
<details><summary>result, 1077 chars</summary>

````
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M spec/product/cooking/meal-plan/entries-and-copies.md
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
[INFO|migration|L611] 2027-01-01T17:09:14: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:09:14: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:09:14: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:09:14: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:09:14: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:09:14: Generating Default User

........................................................................ [ 86%]
...........                                                              [100%]
83 passed in 34.15s
````
</details>

All 83 meal plan tests pass. Next: a review of the final diff, then lint, commit and the spec check on the committed state.


**13. Bash** 
````
git diff -- spec mealie; uv run --frozen ruff check mealie tests 2>/dev/null; uv run --frozen ruff format --check mealie tests 2>/dev/null; uv run --frozen mypy mealie/repos/repository_meals.py mealie/schema/meal_plan 2>/dev/null | tail -3
````
<details><summary>result, 10417 chars</summary>

````
diff --git a/mealie/repos/repository_meals.py b/mealie/repos/repository_meals.py
index b2edd40..7f7ec05 100644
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
@@ -140,6 +139,7 @@ class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
     def copy(self, data: PlanEntryCopyCreate, user_id: UUID4) -> PlanEntryCopyOut:
         """
         Copies the entries dated `start_date` through `end_date` so that the first day lands on `target_start_date`.
+        The copies follow the entries which are already in the target lists.
 
         Everything is read before anything is changed, so overlapping ranges copy the plan as it was, and the
         whole copy is committed at once.
@@ -153,24 +153,14 @@ class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
             targets = self._get_entries_starting_between(data.target_start_date, data.end_date + offset)
 
             # a list is identified by its date and whether it holds week entries
-            next_positions: dict[tuple[date, bool], int] = {}
-            occupied: set[tuple[date, bool]] = set()
-            if data.mode is not PlanEntryCopyMode.replace:
-                for entry in targets:
-                    key = (entry.date, entry.end_date is not None)
-                    # entries are in position order, so the last one of a list wins
-                    next_positions[key] = entry.position + 1
-                    if data.mode is PlanEntryCopyMode.skip:
-                        occupied.add(key)
+            # entries are in position order, so the last one of a list wins
+            next_positions = {(entry.date, entry.end_date is not None): entry.position + 1 for entry in targets}
 
             copies: list[GroupMealPlan] = []
             for source in sources:
                 new_date = source.date + offset
                 is_week = source.end_date is not None
                 key = (new_date, is_week)
-                if key in occupied:
-                    continue
-
                 position = next_positions.get(key, 0)
                 next_positions[key] = position + 1
                 copies.append(
@@ -189,1
... [7917 more characters]
````
</details>

**14. Bash** 
````
git add -A mealie spec tests && git commit -q -F - <<'EOF'
feat!: always append when you copy a part of the meal plan

BREAKING CHANGE: POST /api/households/mealplans/copy removes the `mode`
field. The server ignores a `mode` that an older app sends. The copies always
follow the entries on the target days. An older app that sends `replace` or
`skip` now gets the result of `append`. The response no longer contains
`skippedDays`.

The web app does not change here.
EOF
git status --short; git log --stat -1 | tail -8; sh ci/check-spec.sh main 2>&1 | tail -12; echo "exit=$?"; sh ci/check-spec.sh main >/dev/null 2>&1; echo $?
````
<details><summary>result, 625 chars</summary>

````
 mealie/repos/repository_meals.py                   |  25 +---
 mealie/routes/households/controller_mealplan.py    |   4 +-
 mealie/schema/meal_plan/__init__.py                |   2 -
 mealie/schema/meal_plan/new_meal.py                |  10 --
 .../cooking/meal-plan/entries-and-copies.md        |  34 +----
 .../test_group_mealplan_copy.py                    | 148 ++++++---------------
 6 files changed, 51 insertions(+), 172 deletions(-)
🔍 2 Total (in 7ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit=0
0
````
</details>

`POST /api/households/mealplans/copy` now always appends. The change is committed on this branch as `feat!: always append when you copy a part of the meal plan`.

- **API:** `mode` is gone and a value that an older app still sends is ignored, including an unknown one that used to get a 422. The answer no longer has `skippedDays`.
- **Web app:** I didn't change it.
- **Checks:** the 83 meal plan tests pass on SQLite, and ruff and `sh ci/check-spec.sh main` are clean. mypy is clean on the repository and meal plan schema files. I didn't run the full test suite or PostgreSQL.
- **Generated exports:** the generator also reordered entries in other `__init__.py` files. I reverted that and only removed the deleted enum from the meal plan one.

An older app that sends `replace` or `skip` now adds the copies next to what is already there. Running the same copy twice also doubles those meals, and they have to be removed one at a time. The commit's `BREAKING CHANGE` note covers the older-app case.

**Spec changes** (all in the meal plan's entries and copies file):
- **Beyond your request:** no new behaviour. "Copies follow what is there already" replaces the three mode entries, "Replace keeps a week that began earlier" is deleted, and the sentences about modes and `skippedDays` elsewhere in that file are gone.
- **Decisions and kinds of verification:** none changed, and there is nothing new to check by hand.
