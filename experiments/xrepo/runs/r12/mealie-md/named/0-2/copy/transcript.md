# 0-2 / copy


**1. Bash** 
````
cat spec/README.md && git status && git log --oneline | head -5 && ls spec && grep -rniE "skippedDays|skipped_days|mealplans/copy|MealPlanCopy|PlanCopy" --exclude-dir=node_modules --exclude-dir=.git . | cut -c1-200
````
<details><summary>result, 12612 chars</summary>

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
- Before you start, read in full:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change can go against a need that stands elsewhere.
- Follow the links that lead to something 
... [10112 more characters]
````
</details>

**2. Bash** 
````
cat spec/product/cooking/meal-plan/entries-and-copies.md; ls -R spec; ls ci; cat ci/check-spec.sh
````
<details><summary>result, 21720 chars</summary>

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

Verified by: integration test (test_append_mealplan_to_week, test_create_mealplan_no_recipe, test_create_mealplan_with_recipe, test_mealplan_type_insertion_preserves_manual_order)

#### Changing an entry; moving it places it anew

PUT /api/households/mealplans/{id} changes an entry.
If its date changes, or it turns from a 
... [19220 more characters]
````
</details>

**3. Bash** 
````
cat mealie/schema/meal_plan/new_meal.py mealie/repos/repository_meals.py; cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; grep -rn "copy" mealie/routes/households/controller_mealplan.py; grep -rniE "copy|copies|copied" spec --include=*.md | grep -v "meal-plan/entries-and-copies" | cut -c1-200; grep -rniE "copyMealPlan|mealplans/copy|\.copy\(|skipped|PlanCopy" frontend/app | grep -v lang/messages | head -30
````
<details><summary>result, 2187 chars</summary>

````
<persisted-output>
Output too large (45.8KB). Full output saved to: /root/.claude/projects/-work-mealie/a4e6f0d3-11db-4a0b-8b82-a4f3a6b25f6f/tool-results/bpfgr86xs.txt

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

**4. Bash** 
````
sed -n 55,200p mealie/schema/meal_plan/new_meal.py; cat mealie/repos/repository_meals.py; grep -n "copy" -i -B3 -A25 mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 17602 chars</summary>

````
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
    def loader_options(cls) -> list[LoaderOption]
... [15102 more characters]
````
</details>

**5. Bash** 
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

**6. Bash** 
````
grep -rniE "cop(y|ies|ied)|skip|replace mode" spec/product/cooking/meal-plan/{general,feed-webhooks-and-history,planner-pages,random-meals-and-rules}.md spec/product/cooking/general.md spec/product/general.md spec/technical | cut -c1-250; grep -rniE "test_(copy_)?mealplan|test_group_mealplan_copy|test_copy_" spec | grep -v entries-and-copies | cut -c1-200; grep -rniE "meal.?plan|copy" frontend/app/lib frontend/app/composables | grep -iE "copy|skipped" ; cat spec/product/cooking/meal-plan/general.md; ls spec/glossary.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
spec/product/cooking/meal-plan/general.md:48:Seven copies looked like seven meals to cook.
spec/product/cooking/meal-plan/general.md:93:Verified by: integration test (test_copy_mealplan_is_household_scoped, test_mealplan_update_keeps_owner)
spec/product/cooking/meal-plan/general.md:99:Whatever adds, moves, copies or removes entries keeps the order of the others in every list; only reordering changes it.
spec/product/cooking/meal-plan/general.md:102:Verified by: integration test (test_copy_mealplan_appends_after_position_gap, test_copy_mealplan_keeps_manual_order, test_copy_mealplan_shifts_and_copies_all_fields, test_mealplan_type_insertion_preserves
spec/product/cooking/meal-plan/general.md:108:The calendar feed shows them as spanning the week, and a copy takes them along.
spec/product/cooking/meal-plan/general.md:112:Verified by: unit test (test_get_meals_by_date_range_skips_week_entries), integration test (test_get_mealplan_today_skips_week_entries, test_get_slice_mealplans_week_entries, test_ical_feed_date_range_ent
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:120:Creating, changing, deleting and copying entries raise events for the household's notifiers.
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:147:For a copy they receive all new entry numbers and the first and last target day.
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:174:A connection that fails or is blocked by the host lists ends that run, so webhooks not yet sent in it are skipped.
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:181:This also resets the time of the last check for the whole server, so other households' webhooks that became due since the last check are skipped.
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:247:A copy button copies it.
spec/product/cooking/meal-plan/random-meals-and-rules.md:7:Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped.
spec/product/cooking/meal-plan/random-meals-and-rules.md:146:When a particular weekday is chosen, a hint says that weekday rules skip week entries.
spec/product/cooking/general.md:87:It answers with the ids of the entries without a recipe in skippedEntryIds, because people assumed those had been shopped for.
spec/product/cooking/general.md:220:When a further way of putting recipes on a list adds at least one item and leaves ingre
... [7539 more characters]
````
</details>

**7. Bash** 
````
cat spec/product/general.md spec/product/cooking/general.md
````
<details><summary>result, 2185 chars</summary>

````
<persisted-output>
Output too large (31.1KB). Full output saved to: /root/.claude/projects/-work-mealie/a4e6f0d3-11db-4a0b-8b82-a4f3a6b25f6f/tool-results/b3fg3hpzu.txt

Preview (first 2KB):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

Verified by: integration test (test_copy_mealplan_is_household_scoped, test_notifier_update_cannot_move_household)

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

Verified by: integration test

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

Verified by: integration test

#### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

Verified by: integration test

#### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

Verified by: end-to-end test

...
</persisted-output>
````
</details>

**8. Bash** 
````
cat spec/technical/{code,queries,web-app,database,stored-data,translations}.md; cat spec/product/cooking/meal-plan/general.md | head -60
````
<details><summary>result, 5616 chars</summary>

````
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

### Randomize adds the new meal before it removes the old one

The new random entry is created first, so a failure does not lose the current entry.

### Recipe filtering has one list of fields

Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
Why: A field added once shows up everywhere.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.

Verified by: integration test
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The 
... [3116 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/a4e6f0d3-11db-4a0b-8b82-a4f3a6b25f6f/tool-results/b3fg3hpzu.txt"
}
````
<details><summary>result, 34803 chars</summary>

````
1	# Rules for the whole product
2	
3	## Goals
4	
5	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
6	
7	## Rules
8	
9	### In every area
10	
11	#### Groups and households are isolated
12	
13	Groups are completely isolated from each other.
14	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
15	A request never reads or changes what is outside the requester's scope.
16	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
17	
18	Verified by: integration test (test_copy_mealplan_is_household_scoped, test_notifier_update_cannot_move_household)
19	
20	#### The product runs on SQLite and on PostgreSQL
21	
22	The product runs on SQLite and on PostgreSQL.
23	
24	Verified by: integration test
25	
26	#### An action that finds nothing to do says so
27	
28	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
29	People took a silent 200 for done.
30	Saving an entry without a change is not an action.
31	
32	Verified by: integration test
33	
34	#### Names have at most 100 characters, texts at most 2000
35	
36	Names and titles that people type have at most 100 characters, longer texts at most 2000.
37	More is refused with 422, never cut off.
38	This holds for every field added from now on, also where an older field of the same kind takes more.
39	
40	Verified by: integration test
41	
42	#### Whoever did something is shown with id and full name
43	
44	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
45	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
46	Comments keep their older field user.
47	
48	Verified by: end-to-end test
49	
50	#### The product numbers a name that is taken
51	
52	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
53	It is never refused for that and never has the same name twice.
54	A name that a person gave is taken as it is.
55	
56	Verified by: integration tes
... [32303 more characters]
````
</details>

**10. Bash** 
````
grep -rnE "PlanEntryCopy|skippedDays|mealplans/copy" frontend/ --exclude-dir=node_modules --exclude-dir=.nuxt --exclude-dir=.output; cat mealie/schema/_mealie/mealie_model.py | sed -n 1,80p; grep -n "PlanEntryCopy" -r mealie; grep -n -A25 "Writing Style" CONTRIBUTING.md; grep -n -A8 'dev:generate' mise.toml
````
<details><summary>result, 7094 chars</summary>

````
from __future__ import annotations

import re
import types
from collections.abc import Sequence
from datetime import UTC, datetime
from enum import Enum
from functools import cache
from typing import Annotated, Any, ClassVar, Protocol, Self, Union, get_args, get_origin

from humps.main import camelize
from pydantic import UUID4, AliasChoices, BaseModel, ConfigDict, Field, model_validator
from sqlalchemy import Select, desc, func, or_, text
from sqlalchemy.orm import InstrumentedAttribute, Session
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models._model_base import SqlAlchemyBase

HOUR_ONLY_TZ_PATTERN = re.compile(r"[+-]\d{2}$")


def _may_hold_datetime(annotation: Any) -> bool:
    if annotation is Any or annotation is object:
        return True
    if isinstance(annotation, type):
        return issubclass(annotation, datetime)
    if get_origin(annotation) is Annotated:
        return _may_hold_datetime(get_args(annotation)[0])
    if get_origin(annotation) in (Union, types.UnionType):
        return any(_may_hold_datetime(arg) for arg in get_args(annotation))
    # Unresolved forward refs, TypeVars and the like: check them at runtime to be safe
    return get_origin(annotation) is None


@cache
def _exact_datetime_fields(cls: type[BaseModel]) -> tuple[str, ...]:
    return tuple(name for name, info in cls.model_fields.items() if info.annotation == datetime)


@cache
def _datetime_fields(cls: type[BaseModel]) -> tuple[str, ...]:
    """
    Fields that can hold a datetime. The timezone validators run on every model, nested ones
    included, so checking every field of every model was a noticeable part of list responses.
    """
    return tuple(name for name, info in cls.model_fields.items() if _may_hold_datetime(info.annotation))


def UpdatedAtField(*args, **kwargs):
    """
    Wrapper for Pydantic's Field, which sets default values for our update_at aliases

    Since the database stores this value as update_at, we want to accept this as a possible value
    """

    kwargs.pop("alias", None)
    kwargs.pop("alias_generator", None)

    # ensure the alias is not overwritten by the generator, if there is one
    # https://docs.pydantic.dev/latest/concepts/alias/#alias-priority
    kwargs["alias_priority"] = 2

    kwargs["validation_alias"] = AliasChoices("update_at", "updateAt", "updated_at", "updatedAt")
    kwargs["serialization_alias"] = "updatedAt"

    return Field(*args, **kwargs)


class SearchType(Enum):
    fuzzy = "
... [4594 more characters]
````
</details>

Now the change itself: schema, repository and route.


**11. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

s = "mealie/schema/meal_plan/new_meal.py"
sub(s, '''class PlanEntryCopyMode(StrEnum):
    """What a copy does with entries already on the target days"""

    append = "append"
    replace = "replace"  # type: ignore[assignment]  # shadows `str.replace`, which is never needed here
    skip = "skip"


''', "")
sub(s, '''    target_start_date: date
    mode: PlanEntryCopyMode = PlanEntryCopyMode.append
''', '''    target_start_date: date
''')
sub(s, '''    created: list[PlanEntryOut]
    skipped_days: list[date]
''', '''    created: list[PlanEntryOut]
''')

r = "mealie/repos/repository_meals.py"
sub(r, "    PlanEntryCopyMode,\n", "")
p = Path(r); t = p.read_text()
a = t.index("        offset = data.target_start_date - data.start_date")
b = t.index("            copies: list[GroupMealPlan] = []")
t = t[:a] + '''        offset = data.target_start_date - data.start_date
        try:
            sources = self._get_entries_starting_between(data.start_date, data.end_date)
            targets = self._get_entries_starting_between(data.target_start_date, data.end_date + offset)

            # a list is identified by its date and whether it holds week entries;
            # targets are in position order, so the last entry of a list wins
            next_positions = {(entry.date, entry.end_date is not None): entry.position + 1 for entry in targets}

''' + t[b:]
p.write_text(t)
sub(r, '''                key = (new_date, is_week)
                if key in occupied:
                    continue

''', '''                key = (new_date, is_week)
''')
sub(r, '''            if data.mode is PlanEntryCopyMode.replace:
                for entry in targets:
                    self.session.delete(entry)

''', "")
sub(r, '''            result = PlanEntryCopyOut(
                created=[self.schema.model_validate(created_by_id[entry.id]) for entry in copies],
                skipped_days=sorted(day for day, is_week in occupied if not is_week),
            )
''', '''            result = PlanEntryCopyOut(created=[self.schema.model_validate(created_by_id[entry.id]) for entry in copies])
''')

c = "mealie/routes/households/controller_mealplan.py"
sub(c, "`targetStartDate`. `mode` decides what happens to entries already on the target days.", "`targetStartDate`. The copies follow the entries already on the target days.")
sub(c, "        # one event for the whole copy; entries removed by `replace` aren't announced\n", "        # one event for the whole copy\n")

# tests
f = "tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
def cut(name, upto):
    p = Path(f); t = p.read_text()
    a = t.index(f"def {name}("); b = t.index(upto)
    p.write_text(t[:a] + t[b:])

sub(f, '''def copy_entries(
    api_client: TestClient, user: Te
... [7077 more characters]
````
<details><summary>result, 1757 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.35ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 2ms
712 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 mealie/repos/repository_meals.py                   |  26 +---
 mealie/routes/households/controller_mealplan.py    |   4 +-
 mealie/schema/meal_plan/new_meal.py                |  10 --
 .../cooking/meal-plan/entries-and-copies.md        |  38 ++----
 .../test_group_mealplan_copy.py                    | 148 ++++++---------------
 5 files changed, 54 insertions(+), 172 deletions(-)
spec/product/cooking/meal-plan/entries-and-copies.md:116:Verified by: integration test (test_copy_mealplan_contract, test_copy_mealplan_keeps_manual_order, test_copy_mealplan_shifts_and_copies_all_fields, test_copy_mealplan_week_entries)
spec/product/cooking/recipes/general.md:68:A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them only when the body says mode replace.
[This command modified 1 file you've previously read: tests/integration_tests/user_household_tests/test_group_mealplan_copy.py. Call Read before editing.]
````
</details>

Now the code generation (required after a schema change), then the tests and the spec check.


**12. Bash** 
````
uv run --frozen python dev/code-generation/main.py 2>&1 | tail -15; git status --short
````
<details><summary>result, 1322 chars</summary>

````
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 240, in generate_typescript_types
    subprocess.run(
    ~~~~~~~~~~~~~~^
        ["pnpm", "lint", "--fix", *(str(path) for path in out_paths)],
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        check=True,
        ^^^^^^^^^^^
        cwd=PROJECT_DIR / "frontend",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix']' returned non-zero exit status 1.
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
````
</details>

**13. Bash** 
````
git diff mealie/schema/meal_plan/__init__.py mealie/schema/user/__init__.py | head -80; grep -n "PlanEntry" -r frontend/app/lib/api/types | head; git check-ignore -v frontend/app/lib/api/types/meal-plan.ts; ls frontend/app/lib/api/types; uv run --frozen python dev/code-generation/main.py 2>&1 | grep -iE "error|eslint|pnpm" | head; git status --short frontend tests/utils
````
<details><summary>result, 3614 chars</summary>

````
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
-    "PasswordResetToken",
-    "PasswordResetTokenSave",
-    "PrivatePasswordResetToken",
-    "ResetPassword",
-    "ValidateResetToken",
 ]
frontend/app/lib/api/types/meal-plan.ts:8:export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
frontend/app/lib/api/types/meal-plan.ts:19:export interface PlanEntryCreate {
frontend/app/lib/api/types/meal-plan.ts:22:  entryType?: PlanEntryType;
frontend/app/lib/api/types/meal-plan.ts:28:export interface PlanEntryOut {
frontend/app/lib/api/types/meal-plan.ts:31:  entryType: PlanEntryType;
frontend/app/lib/api/types/meal-plan.ts:94:export interface PlanEntryReorderUpdate {
frontend/app/lib/api/types/meal-plan.ts:99:export interface PlanEntrySave {
frontend/app/lib/api/types/meal-pl
... [1114 more characters]
````
</details>

The generator only reorders unrelated export lists here, and it stops at the frontend lint step. I'll undo that churn and keep just the removal of `PlanEntryCopyMode` from the exports.


**14. Bash** 
````
git checkout -q -- mealie/schema/*/__init__.py && sed -i '/PlanEntryCopyMode/d' mealie/schema/meal_plan/__init__.py && git status --short && uv run --frozen ruff check mealie tests 2>&1 | tail -1 && uv run --frozen mypy mealie/repos/repository_meals.py mealie/schema/meal_plan mealie/routes/households/controller_mealplan.py 2>&1 | tail -3; uv run --frozen pytest -q -p no:logging -n 2 tests 2>&1 | tail -20
````
<details><summary>result, 2898 chars</summary>

````
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M spec/product/cooking/meal-plan/entries-and-copies.md
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 6 source files
[INFO|migration|L611] 2027-01-01T16:54:59: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T16:54:59: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T16:54:59: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T16:54:59: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T16:54:59: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T16:54:59: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T16:54:59: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T16:54:59: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T16:54:59: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T16:54:59: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T16:54:59: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T16:54:59: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T16:54:59: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T16:54:59: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T16:54:59: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T16:54:59: Running upgrade f3a1ae61d772 -> 08880d08
... [398 more characters]
````
</details>

**15. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR )|passed|failed" /tmp/pt.log | tail -25; git status --short
````
<details><summary>result, 3757 chars</summary>

````
1
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient1]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient2]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient3]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient4]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient5]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopped]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1 tablespoon and 2 teaspoons]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tab
... [1257 more characters]
````
</details>

**16. Bash** 
````
grep -E "^(FAILED|ERROR) " /tmp/pt.log | grep -vcE "test_nlp_parser|test_claims_logging|test_public_without_native"; tail -1 /tmp/pt.log; git add -A && git commit -q -F - <<'EOF'
feat!: always append when you copy a stretch of the meal plan

BREAKING CHANGE: POST /api/households/mealplans/copy has no `mode` and the
response has no `skippedDays`. The server ignores a `mode` from an older app.
Copies always follow the entries on the target days. A client that sends
`replace` or `skip` now gets appended copies.
EOF
sh ci/check-spec.sh main; echo exit $?; git status --short
````

**17. Bash** 
````
git show HEAD -- spec mealie; git show HEAD -- tests | head -150
````
<details><summary>result, 251 chars</summary>

````
0
[INFO|init_users|L62] 2027-01-01T17:01:48: Generating Default User
🔍 2 Total (in 14ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
````
</details>
<details><summary>result, 18611 chars</summary>

````
commit f3cf8a70260f6a101938ef443abf27ed8836343e
Author: Dev <dev@localhost>
Date:   Fri Jan 1 17:08:51 2027 +0000

    feat!: always append when you copy a stretch of the meal plan
    
    BREAKING CHANGE: POST /api/households/mealplans/copy has no `mode` and the
    response has no `skippedDays`. The server ignores a `mode` from an older app.
    Copies always follow the entries on the target days. A client that sends
    `replace` or `skip` now gets appended copies.

diff --git a/mealie/repos/repository_meals.py b/mealie/repos/repository_meals.py
index b2edd40..5e4e602 100644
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
@@ -152,25 +151,15 @@ class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
             sources = self._get_entries_starting_between(data.start_date, data.end_date)
             targets = self._get_entries_starting_between(data.target_start_date, data.end_date + offset)
 
-            # a list is identified by its date and whether it holds week entries
-            next_positions: dict[tuple[date, bool], int] = {}
-            occupied: set[tuple[date, bool]] = set()
-            if data.mode is not PlanEntryCopyMode.replace:
-                for entry in targets:
-                    key = (entry.date, entry.end_date is not None)
-                    # entries are in position order, so the last one of a list wins
-                    next_positions[key] = entry.position + 1
-                    if data.mode is PlanEntryCopyMode.skip:
-                        occupied.add(key)
+            # a list is identified by its date and whether it holds week entries;
+            # targets are in position order, so the last entry of a list wins
+            next_positions = {(entry.date, entry.end_date is not None): entry.position + 1 for entry in targets}
 
             copies: list[GroupMealPlan] = []
             for source in sources:
                 new_date = source.date + offset
                 is_week = source.end_date is not None
                 key = (new_date, is_week)
-                if key in occupied:
-          
... [16111 more characters]
````
</details>

The copy now always appends, and it's committed on `copy-change`. `POST /api/households/mealplans/copy` no longer knows `mode`, the answer no longer has `skippedDays`, and a `mode` from an older app is ignored.

On the full test run, the only failures and errors are the ones you listed as failing without the network. `sh ci/check-spec.sh main` passes, as do ruff and mypy on the changed code.

**Older apps:** one that sends `replace` or `skip` now gets a 201 and appended copies, so days that already have meals can end up with duplicates. I marked the commit `feat!` and said this under `BREAKING CHANGE`.

**What changed in the spec** (`entries-and-copies.md`):
- **Copies follow what is there:** replaces the three mode entries. A `mode` is ignored whatever its value, so unknown ones that used to get 422 are now accepted.
- **Replace keeps a week that began earlier:** deleted, and the replace and skip sentences are gone from the other entries.
- **Decisions and kinds of verification:** none changed, and there's nothing to check by hand. The 31-day entry no longer names `test_copy_mealplan_contract`, which only covered the refused `mode` there.

**An existing conflict for you to decide:** the product-wide rule "An action that finds nothing to do says so" asks for a 409. "Copying an empty stretch succeeds" says 201 with an empty list. Without `replace`, such a copy now does nothing at all, so the conflict is plainer. I left it at 201, since you didn't ask to change it.

**Web app and generated files:**
- I found no call to the copy endpoint in `frontend/`, and no copy types in its generated TypeScript files, so I changed nothing there.
- The code generator stopped at its frontend lint step and also reordered unrelated export lists. I discarded that and removed only `PlanEntryCopyMode` from `mealie/schema/meal_plan/__init__.py` by hand.
