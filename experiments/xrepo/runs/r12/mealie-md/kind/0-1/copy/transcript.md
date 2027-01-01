# 0-1 / copy


**1. Bash** 
````
cat spec/README.md && ls spec && git status && git log --oneline | head -5
````
<details><summary>result, 9976 chars</summary>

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
... [7476 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "skippedDays|skipped_days|mealplans/copy|PlanCopy|MealPlanCopy|plan_copy|CopyMode",
 "output_mode": "content"
}
````
<details><summary>result, 3020 chars</summary>

````
mealie/repos/repository_meals.py:11:    PlanEntryCopyMode,
mealie/repos/repository_meals.py:158:            if data.mode is not PlanEntryCopyMode.replace:
mealie/repos/repository_meals.py:163:                    if data.mode is PlanEntryCopyMode.skip:
mealie/repos/repository_meals.py:192:            if data.mode is PlanEntryCopyMode.replace:
mealie/repos/repository_meals.py:211:                skipped_days=sorted(day for day, is_week in occupied if not is_week),
mealie/schema/meal_plan/__init__.py:5:    PlanEntryCopyMode,
mealie/schema/meal_plan/__init__.py:26:    "PlanEntryCopyMode",
mealie/schema/meal_plan/new_meal.py:63:class PlanEntryCopyMode(StrEnum):
mealie/schema/meal_plan/new_meal.py:76:    mode: PlanEntryCopyMode = PlanEntryCopyMode.append
mealie/schema/meal_plan/new_meal.py:141:    skipped_days: list[date]
spec/product/cooking/meal-plan/entries-and-copies.md:111:POST /api/households/mealplans/copy with startDate, endDate (both included) and targetStartDate copies the household's own entries of those days so that the first day lands on targetStartDate, and answers 201 with created (entries in the usual shape) and skippedDays.
spec/product/cooking/meal-plan/entries-and-copies.md:139:With mode skip, a target day that already has day entries gets no copies and is listed in skippedDays.
spec/product/cooking/meal-plan/entries-and-copies.md:140:Day and week lists are judged separately: a week entry does not occupy its day, week entries are not copied onto a date where a week entry already starts, and such a date is not listed in skippedDays.
spec/product/cooking/meal-plan/entries-and-copies.md:284:The created entries are listed by date, day entries before week entries, then by position. skippedDays is in date order and is empty in the other modes.
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:79:    assert set(body) == {"created", "skippedDays"}
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:80:    assert body["skippedDays"] == []
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:93:    assert empty == {"created": [], "skippedDays": []}
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:202:    assert body["skippedDays"] == []
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:230:    assert body["skippedDays"] == [target.isoformat(), day(target, 2).isoformat()]
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:2
... [520 more characters]
````
</details>

**3. Bash** 
````
cat spec/product/cooking/meal-plan/entries-and-copies.md; ls -R spec; 
````
<details><summary>result, 12800 chars</summary>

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
... [10300 more characters]
````
</details>

**4. Bash** 
````
cat mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py; cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; grep -rn "copy" mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 2170 chars</summary>

````
<persisted-output>
Output too large (35.7KB). Full output saved to: /root/.claude/projects/-work-mealie/dcf6e1e6-6461-4537-a09f-a875112156cf/tool-results/blaq1xb3x.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**5. Bash** 
````
cat spec/product/general*.md spec/product/cooking/general*.md spec/product/cooking/meal-plan/general*.md spec/technical/general*.md; ls spec/glossary.md ci; cat ci/check-spec.sh; grep -rniE "cop(y|ies|ied)|replace|skip" spec | grep -v entries-and-copies | head -60; grep -rn "mealplans/copy\|skippedDays\|PlanEntryCopy\|copyMealPlan\|\.copy(" frontend/app docs/docs 2>/dev/null | grep -i meal | head -30
````
<details><summary>result, 2147 chars</summary>

````
<persisted-output>
Output too large (52.5KB). Full output saved to: /root/.claude/projects/-work-mealie/dcf6e1e6-6461-4537-a09f-a875112156cf/tool-results/b0su0jnk1.txt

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

Verified by: integration test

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

#### The product numbers a name that is taken

...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/spec/product/general.md"
}
````
<details><summary>result, 19968 chars</summary>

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
18	Verified by: integration test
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
56	Verified by: integration test
57	
58	#### What the product picks for removal, it shows first
59	
60	Where the pro
... [17468 more characters]
````
</details>

**7. Bash** 
````
cat mealie/repos/repository_meals.py | sed -n 60,260p; cat mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 13251 chars</summary>

````
                GroupMealPlan.household_id == self.household_id,
            )
            .order_by(GroupMealPlan.position, GroupMealPlan.id)
        ).all()
        type_order = {plan_type.value: rank for rank, plan_type in enumerate(PlanEntryType)}
        # Preserve manual order: join the last matching type, otherwise precede a later type.
        matching = [i for i, entry in enumerate(entries) if entry.entry_type == entry_type]
        if matching:
            position = matching[-1] + 1
        else:
            new_type_rank = type_order.get(entry_type, len(type_order))
            position = len(entries)
            for i, entry in enumerate(entries):
                existing_type_rank = type_order.get(entry.entry_type, len(type_order))
                if existing_type_rank > new_type_rank:
                    position = i
                    break
        # shift the affected positions to make a gap
        for i, entry in enumerate(entries):
            entry.position = i if i < position else i + 1
        return position

    def _renumber_positions_in_source_list(self, date_value: date, is_week: bool) -> None:
        entries = self.session.scalars(
            select(GroupMealPlan)
            .where(
                GroupMealPlan.date == date_value,
                GroupMealPlan.end_date.is_not(None) if is_week else GroupMealPlan.end_date.is_(None),
                GroupMealPlan.household_id == self.household_id,
            )
            .order_by(GroupMealPlan.position, GroupMealPlan.id)
        ).all()
        for position, entry in enumerate(entries):
            entry.position = position

    def create(self, data: PlanEntryOut | BaseModel | dict[str, Any]) -> PlanEntryOut:
        data = data if isinstance(data, dict) else data.model_dump()
        data["position"] = self._insert_position(
            data["date"], data.get("end_date"), data.get("entry_type", PlanEntryType.breakfast)
        )
        return super().create(data)

    def reorder(self, days: list[PlanEntryReorderUpdate]) -> None:
        if not self.household_id:
            raise Exception("household_id not set")

        requested_ids = [entry_id for day in days for entry_id in day.entry_ids]
        position_buckets = [
            (GroupMealPlan.date == day.date)
            & (GroupMealPlan.end_date.is_not(None) if day.end_date is not None else GroupMealPlan.end_date.is_(None))
            for day in days
        ]

        entries = (
            self.session.exec
... [10751 more characters]
````
</details>

**8. Bash** 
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

**9. Bash** 
````
cat mealie/routes/households/controller_mealplan.py; cat ci/check-spec.sh; ls spec/glossary.md ci
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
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
        if recipe_id is not None and self.group_reci
... [7540 more characters]
````
</details>

**10. Bash** 
````
cat spec/product/cooking/general*.md spec/product/cooking/meal-plan/general.md; 
````
<details><summary>result, 18404 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

## Rules

### Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

Verified by: integration test

### Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

Verified by: end-to-end test

### A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

Verified by: integration test

### Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

Verified by: integration test

### A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

Verified by: integration test

### Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

Verified by: integration test

### Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

Verified by: end-to-end test

### Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

Verified by: end-to-end test

### Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetc
... [15904 more characters]
````
</details>

**11. Bash** 
````
cat spec/technical/code.md spec/technical/database.md
````
<details><summary>result, 642 chars</summary>

````
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.

Verified by: integration test
````
</details>

**12. Bash** 
````
cat spec/technical/queries.md spec/technical/web-app.md spec/technical/stored-data.md
````
<details><summary>result, 2328 chars</summary>

````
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
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
````
</details>

**13. Bash** 
````
grep -rniE "\bcop(y|ies|ied)\b|\breplace|\bskip|mode\b" spec | grep -v entries-and-copies; grep -rniE "mealplans/copy|skippedDays|PlanEntryCopy|copyMealPlan|plan.{0,3}copy" frontend/app docs 2>/dev/null | head -30; grep -h "^##" spec/product/cooking/meal-plan/*.md; grep -rh -A3 "^## Goals" spec/product
````
<details><summary>result, 2140 chars</summary>

````
<persisted-output>
Output too large (40.5KB). Full output saved to: /root/.claude/projects/-work-mealie/dcf6e1e6-6461-4537-a09f-a875112156cf/tool-results/bic238r8l.txt

Preview (first 2KB):
spec/technical/outgoing-requests.md:7:An empty message body is replaced before sending with the word generic.
spec/technical/web-app.md:9:Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.
spec/product/general.md:100:#### Pages neither repeat nor skip
spec/product/general.md:116:When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404.
spec/product/general.md:425:#### A replaced picture gets a new address
spec/product/general.md:427:Wherever the product hands out the address of an image from now on, the address carries a version that changes when the image is replaced.
spec/product/accounts/administration/general.md:16:Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
spec/product/accounts/administration/ai-and-first-time-setup.md:63:Saving a change again replaces the previous one for that prompt.
spec/product/accounts/administration/ai-and-first-time-setup.md:83:An administrator who signs in while the installation still counts as at its first login is taken to the setup wizard, except in demo mode.
spec/product/accounts/administration/ai-and-first-time-setup.md:89:The first step lets the administrator choose the language, go to the backups page to restore an earlier instance, or skip to the home page.
spec/product/accounts/administration/backups-and-maintenance.md:62:#### Restoring replaces the installation with the backup
spec/product/accounts/administration/backups-and-maintenance.md:64:A restore drops all database tables and loads the backup's, then replaces each data folder that the backup has, and the secret, with the backup's.
...
</persisted-output>
````
</details>

**14. Bash** 
````
ls frontend/app/lib/api/types/; grep -n -i "copy\|skipped" frontend/app/lib/api/types/meal-plan.ts; grep -rn "mealplans.*copy\|\.copy(" frontend/app --include=*.ts --include=*.vue | grep -iv clipboard | head; cat mealie/schema/_mealie/mealie_model.py | sed -n 30,90p; grep -rniE "cop(y|ies).*(plan|meal)|(plan|meal).*cop(y|ies)|replace mode|skippedDays" docs mealie --include=*.md --include=*.py --include=*.json 2>/dev/null | grep -v "lang/messages/[a-zA-Z-]*.json" | head -20; cat mise.toml | grep -A6 'dev:generate'
````
<details><summary>result, 6237 chars</summary>

````
activity.ts
admin.ts
analytics.ts
cookbook.ts
events.ts
group.ts
household.ts
labels.ts
meal-plan.ts
non-generated.ts
openai.ts
recipe.ts
reports.ts
response.ts
static.ts
user.ts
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
    fuzzy = "fuzzy"
    tokenized = "tokenized"


class MealieModel(BaseModel):
    _fuzzy_similarity_threshold: ClassVar[float] = 0.5
    _normalize_search: ClassVar[bool] = False
    _searchable_properties: ClassVar[list[str]] = []
    """
    Searchable properties for the search API.
    The first property will be used for sorting (order_by)
    """
    model_config = ConfigDict(alias_generator=camelize, populate_by_name=True)

    @model_validator(mode="before")
    @classmethod
    def fix_hour_only_tz[T: BaseModel](cls, data: T) -> T:
        """
        Fixes datetimes with timezones that only have the hour portion.

        Pydantic assumes timezones are in the format +HH:MM, but postgres returns +HH.
docs/docs/news/surveys/2024-october/q12.md:207:> NA, mealie is great. I appreciate the work done to help quickly build recipes snd ingredients 
... [3737 more characters]
````
</details>

**15. Bash** 
````
cat dev/code-generation/main.py; cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

p = "mealie/schema/meal_plan/new_meal.py"
sub(p, '''class PlanEntryCopyMode(StrEnum):
    """What a copy does with entries already on the target days"""

    append = "append"
    replace = "replace"  # type: ignore[assignment]  # shadows `str.replace`, which is never needed here
    skip = "skip"


''', '')
sub(p, '''    target_start_date: date
    mode: PlanEntryCopyMode = PlanEntryCopyMode.append
''', '''    target_start_date: date
''')
sub(p, '''    created: list[PlanEntryOut]
    skipped_days: list[date]
''', '''    created: list[PlanEntryOut]
''')

p = "mealie/repos/repository_meals.py"
sub(p, '    PlanEntryCopyMode,\n', '')
s = open(p).read()
a = s.index('            targets = self._get_entries')
b = s.index('            copies: list[GroupMealPlan] = []')
s = s[:a] + '''            targets = self._get_entries_starting_between(data.target_start_date, data.end_date + offset)

            # a list is identified by its date and whether it holds week entries
            # entries are in position order, so the last one of a list wins
            next_positions = {(entry.date, entry.end_date is not None): entry.position + 1 for entry in targets}

''' + s[b:]
open(p, "w").write(s)
sub(p, '''                key = (new_date, is_week)
                if key in occupied:
                    continue

''', '''                key = (new_date, is_week)
''')
sub(p, '''            if data.mode is PlanEntryCopyMode.replace:
                for entry in targets:
                    self.session.delete(entry)

''', '')
sub(p, '''            result = PlanEntryCopyOut(
                created=[self.schema.model_validate(created_by_id[entry.id]) for entry in copies],
                skipped_days=sorted(day for day, is_week in occupied if not is_week),
            )
''', '''            result = PlanEntryCopyOut(created=[self.schema.model_validate(created_by_id[entry.id]) for entry in copies])
''')

p = "spec/product/cooking/meal-plan/entries-and-copies.md"
sub(p, "and answers 201 with created (entries in the usual shape) and skippedDays.", "and answers 201 with created (entries in the usual shape).")
sub(p, "when the target lies so late that a copied week could not be dated, or when mode is not append, replace or skip.", "or when the target lies so late that a copied week could not be dated.")
s = open(p).read()
a = s.index("#### Copy mode append (default)")
b = s.index("#### A copy is all or nothing")
s = s[:a] + '''#### Copies follow what is there

The entries on the target days stay, and the copies follow them in their lists.
A mode sent with a copy, as older apps do, is ignored.

Verified by: integration test

''' + s[b:]
a = s.index("#### Replace keeps a week that began earlier")
s = s[:a].rstrip("\n") + "\n"
open(p, "w").wr
... [5316 more characters]
````
<details><summary>result, 2483 chars</summary>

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
 mealie/repos/repository_meals.py                   |  24 +---
 mealie/schema/meal_plan/new_meal.py                |  10 --
 .../cooking/meal-plan/entries-and-copies.md        |  34 +----
 .../test_group_mealplan_copy.py                    | 158 ++++++---------------
 4 files changed, 54 insertions(+), 172 deletions(-)
````
</details>

The server code, spec and tests are edited. Next I'll regenerate the schema exports and run the tests and checks.


**16. Bash** 
````
uv run --frozen python dev/code-generation/main.py schema 2>&1 | tail -5; uv run --frozen ruff format mealie tests 2>&1 | tail -3; git status --short
````

**17. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan.py 2>&1 | tail -8; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie/repos/repository_meals.py mealie/schema/meal_plan 2>&1 | tail -3
````
<details><summary>result, 1116 chars</summary>

````
INFO     2027-01-01T17:01:30 - Generating schema exports...
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 13 errors (13 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
12 files reformatted, 837 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
711 files left unchanged
 M mealie/repos/repository_meals.py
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
<details><summary>result, 1665 chars</summary>

````
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T17:01:42: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T17:01:42: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T17:01:42: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:01:42: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:01:42: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:01:42: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:01:42: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:01:42: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.29ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 5ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 5 source files
````
</details>

The generator also reformatted export files this change doesn't touch, so I'll restore those and check the test summary.


**18. Bash** 
````
git checkout -q -- mealie/schema/_mealie mealie/schema/admin mealie/schema/group mealie/schema/household mealie/schema/openai mealie/schema/recipe mealie/schema/response mealie/schema/user && git diff mealie/schema/meal_plan/__init__.py; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan.py >/tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED" /tmp/t.log | tail -8; sh ci/check-spec.sh main; echo spec=$?; git status --short; git diff mealie/repos spec
````
<details><summary>result, 8475 chars</summary>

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
0
🔍 2 Total (in 7ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
spec=0
 M mealie/repos/repository_meals.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M spec/product/cooking/meal-plan/entries-and-copies.md
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
diff --git a/mealie/repos/repository_meals.py b/mealie/repos/repository_meals.py
index b2edd40..c8476f7 100644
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
@@ -153,24 +152,14 @@ class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
             targets = self._get_entries_starting_between(data.target_start_date, data.end_date + offset)
 
             # a list is identified by its date and whether it holds week entries
-            next_positions: dict[tuple[date, bool], int] = {}
-            occupied: set[tuple[date, bool]] = set()
-            if data.mode is not PlanEntryCopyMode.replace:
-              
... [5975 more characters]
````
</details>

**19. Bash** 
````
tail -c 600 /tmp/t.log; uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan.py 2>&1 | grep -E "[0-9]+ (passed|failed)"
````
<details><summary>result, 619 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:02:45: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:02:45: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:02:45: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:02:45: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:02:45: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:02:45: Generating Default User
65 passed in 34.88s
````
</details>

**20. Bash** 
````
sed -n '/Writing Style/,+30p' CONTRIBUTING.md
````
<details><summary>result, 2362 chars</summary>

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
````
</details>

**21. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
feat!: always append when you copy a part of the meal plan

POST /api/households/mealplans/copy no longer has the modes replace and skip.
The copies always go after the entries on the target days.
The server ignores a mode that an older app sends.
The response no longer has skippedDays.

The web app changes in a separate commit.
EOF
git status --short; git log --oneline | head -2; sh ci/check-spec.sh main >/dev/null 2>&1; echo $?
````
<details><summary>result, 127 chars</summary>

````
ce7e78b feat!: always append when you copy a part of the meal plan
1c55636 feat!: remove creating a recipe from an export zip
0
````
</details>

Every meal plan copy now appends. `POST /api/households/mealplans/copy` no longer knows `mode`, ignores one that an older app sends, and no longer returns `skippedDays`. It's committed on this branch as `feat!: always append when you copy a part of the meal plan`.

The two meal plan test files pass (65 tests), and ruff and the spec check are clean. mypy is clean on the files I ran it on, the repository and the meal plan schemas. I didn't run the full test suite.

**What changed in the spec** (`entries-and-copies.md`)
- "Copy mode append" is now "Copies follow what is there", and says that a sent `mode` is ignored.
- The rules for replace and skip are gone, including "Replace keeps a week that began earlier".
- I removed the mentions of modes and `skippedDays` from the other entries.
- No decisions or kinds of verification changed on the remaining entries, and there is nothing new to check by hand.

**One thing you may want to settle**
"Copying an empty stretch succeeds" still answers 201 with an empty list. The general rule "An action that finds nothing to do says so" asks for 409. This conflict was there before, and you didn't ask me to change it, so I left it.

**For the web app change**
I found no call to the copy endpoint and no copy types under `frontend/app`. I regenerated only the schema exports, which also reordered the list in `mealie/schema/meal_plan/__init__.py`.
