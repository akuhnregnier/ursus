# 0-1 / copy


**1. Bash** 
````
cat spec/README.md && ls spec && git status && git log --oneline|head -5 && git grep -n -i -E "skippedDays|skipped_days|mealplans/copy|PlanCopy|copy.*mode|mealplan.*copy|copy_meal|copyPlan" -- ':!frontend/app/lang' ':!*.lock'
````
<details><summary>result, 2162 chars</summary>

````
<persisted-output>
Output too large (551.5KB). Full output saved to: /root/.claude/projects/-work-mealie/4593c95b-3a4c-41ac-9bdd-60f599066356/tool-results/bb6fjp2om.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**2. Bash** 
````
cat spec/README.md; ls -R spec; cat spec/open.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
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
- Follow the links that lead t
... [7539 more characters]
````
</details>

**3. Bash** 
````
git status; git branch -a; git log --oneline|head -5; git grep -n -i -E "skippedDays|skipped_days|mealplans/copy|mealplan.?copy|PlanEntryCopy|copy_entries|PlanCopy" -- ':!frontend/app/lang' ':!*.lock' ':!mealie/lang' | cut -c1-220
````
<details><summary>result, 7583 chars</summary>

````
On branch copy-change
nothing to commit, working tree clean
* copy-change
  main
  zip-change
73f2e78 feat!: remove recipe creation from an export zip
9506cda Start
mealie/repos/repository_meals.py:10:    PlanEntryCopyCreate,
mealie/repos/repository_meals.py:11:    PlanEntryCopyMode,
mealie/repos/repository_meals.py:12:    PlanEntryCopyOut,
mealie/repos/repository_meals.py:140:    def copy(self, data: PlanEntryCopyCreate, user_id: UUID4) -> PlanEntryCopyOut:
mealie/repos/repository_meals.py:158:            if data.mode is not PlanEntryCopyMode.replace:
mealie/repos/repository_meals.py:163:                    if data.mode is PlanEntryCopyMode.skip:
mealie/repos/repository_meals.py:192:            if data.mode is PlanEntryCopyMode.replace:
mealie/repos/repository_meals.py:209:            result = PlanEntryCopyOut(
mealie/repos/repository_meals.py:211:                skipped_days=sorted(day for day, is_week in occupied if not is_week),
mealie/routes/households/controller_mealplan.py:18:    PlanEntryCopyCreate,
mealie/routes/households/controller_mealplan.py:19:    PlanEntryCopyOut,
mealie/routes/households/controller_mealplan.py:241:    @router.post("/copy", response_model=PlanEntryCopyOut, status_code=201)
mealie/routes/households/controller_mealplan.py:242:    def copy_entries(self, data: PlanEntryCopyCreate):
mealie/schema/meal_plan/__init__.py:4:    PlanEntryCopyCreate,
mealie/schema/meal_plan/__init__.py:5:    PlanEntryCopyMode,
mealie/schema/meal_plan/__init__.py:6:    PlanEntryCopyOut,
mealie/schema/meal_plan/__init__.py:25:    "PlanEntryCopyCreate",
mealie/schema/meal_plan/__init__.py:26:    "PlanEntryCopyMode",
mealie/schema/meal_plan/__init__.py:27:    "PlanEntryCopyOut",
mealie/schema/meal_plan/new_meal.py:63:class PlanEntryCopyMode(StrEnum):
mealie/schema/meal_plan/new_meal.py:71:class PlanEntryCopyCreate(MealieModel):
mealie/schema/meal_plan/new_meal.py:76:    mode: PlanEntryCopyMode = PlanEntryCopyMode.append
mealie/schema/meal_plan/new_meal.py:139:class PlanEntryCopyOut(MealieOutModel):
mealie/schema/meal_plan/new_meal.py:141:    skipped_days: list[date]
spec/product/cooking/meal-plan/entries-and-copies.md:111:POST /api/households/mealplans/copy with startDate, endDate (both included) and targetStartDate copies the household's own entries of those days so that the first 
spec/product/cooking/meal-plan/entries-and-copies.md:139:With mode skip, a target day that already has day entries gets no copies and is listed in skippedDays.
spec/product/coo
... [5083 more characters]
````
</details>

**4. Bash** 
````
sed -n 20,200p spec/README.md
````
<details><summary>result, 8778 chars</summary>

````
A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change can go against a need that stands elsewhere.
- Follow the links that lead to something your change touches.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- The last line of every rule and constraint says how it is verified, see below.
- **Appendix:** every file may end with `## Appendix`, for what would interrupt the reading further up: long tables, complete lists, formats, calculations, examples. Each part has a `###` heading, and the entry that needs it says the main thing itself and links to it. A part binds like the entry that links to it, and says nothing that belongs to no entry.
- **Links:** link to another entry instead of repeating it, above all from a general rule to its exception and back: `[except for guests](../guests.md#guests-only-read)`. A sentence has to make sense without following its links.
- **Glossary:** if the product uses words in a sense of its own, `glossary.md` beside this file explains them, the only one in the repository: under `## Terms` a `###` heading for each word, and in one or two sentences what it means, but no rules. Link a word to it where a file first uses it, and use no second word for the same thing.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- 
... [6278 more characters]
````
</details>

**5. Bash** 
````
cat spec/product/cooking/meal-plan/entries-and-copies.md
````
<details><summary>result, 10758 chars</summary>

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
... [8258 more characters]
````
</details>

**6. Bash** 
````
cat mealie/repos/repository_meals.py; sed -n 55,160p mealie/schema/meal_plan/new_meal.py; sed -n 225,270p mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 16457 chars</summary>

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
... [13957 more characters]
````
</details>

**7. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; git grep -n -i -E "PlanEntryCopy|skippedDays|mealplans/copy|copy" -- frontend/app/lib frontend/app/components/Domain/Household 'frontend/app/pages/household' docs/docs | grep -i -E "meal|plan|skipped" | cut -c1-200
````
<details><summary>result, 21466 chars</summary>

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
... [18966 more characters]
````
</details>

**8. Bash** 
````
grep -rn -i -E "copy|copie|replace mode|mode skip|skipped|#copy-mode|#replace-keeps" spec --include=*.md | grep -v "entries-and-copies.md" | cut -c1-220; echo ---; sed -n '/Writing Style/,+45p' CONTRIBUTING.md; git log -1 --stat; git log -1 --format=%B; grep -n "class MealieModel" -A20 mealie/schema/_mealie/mealie_model.py
````
<details><summary>result, 18326 chars</summary>

````
spec/technical/web-app.md:9:Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.
spec/product/accounts/administration/backups-and-maintenance.md:67:With SQLite a copy of the database file is put in the data directory first.
spec/product/accounts/administration/backups-and-maintenance.md:159:#### The safety copy before an SQLite restore
spec/product/accounts/administration/backups-and-maintenance.md:161:The copy is named mealie_{year.month.day}.bak.db in the data directory, so a second restore on the same UTC day overwrites it.
spec/product/accounts/administration/backups-and-maintenance.md:162:It is made even if the restore then fails, and PostgreSQL gets no such copy.
spec/product/accounts/administration/backups-and-maintenance.md:335:The bug report button opens a read-only text with the system information and yes or no for each configuration check, with buttons to copy it and to open
spec/product/accounts/administration/managing-users-and-households.md:318:In the invite dialog an administrator picks a group and then one of its households, and a single-use registration link is made and can be copied.
spec/product/accounts/administration/managing-users-and-households.md:350:#### Password reset link to copy
spec/product/accounts/administration/managing-users-and-households.md:352:A button on the edit page makes a reset token and shows it as a full link to the password reset page, which can be copied or closed.
spec/product/accounts/users/sign-in-and-sessions.md:286:While the installation reports a first login, the login page shows the default email and password with copy buttons and fills both into the form.
spec/product/accounts/users/registration.md:193:The dialog shows a registration link good for one use, with a copy button.
spec/product/accounts/users/accounts-and-profiles.md:184:The new secret is shown with a copy button and a warning that it cannot be viewed again, until Close is pressed.
spec/product/accounts/users/accounts-and-profiles.md:241:The edit page can generate a password reset link, shown with a copy button and, when the account has an email, a button that mails a reset link to that address.
spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:239:The dialog edits a copy of the cookbook, so closing it without saving leaves the list as it was.
spec/product/cooking/recipes/general.md:41:A copy claimed to have been cooked for year
... [15826 more characters]
````
</details>

**9. Bash** 
````
cat spec/product/cooking/meal-plan/general.md; sed -n 118,160p spec/product/cooking/meal-plan/feed-webhooks-and-history.md; grep -n -i -E "remov|delet|announce|notif|all or nothing|older|ignored|app" spec/product/general.md spec/product/cooking/general.md | cut -c1-200; grep -h "^#" spec/technical/*.md; grep -n -i -E "meal|older|unknown field|ignore" spec/technical/*.md | cut -c1-200
````
<details><summary>result, 16804 chars</summary>

````
# Rules for the whole meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

## Goals

As a household we want to plan what we cook on which day or week, so that everybody knows what is coming and we can shop for it.

## Rules

### Another household's plan items do not exist

Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.

Verified by: integration test

### Changes replace the whole item

Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value.
An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.

Verified by: integration test

### Malformed plan data is refused before anything changes

A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing.
This holds for adding and changing entries, random picks and reordering.

Verified by: integration test

### Plan dates are calendar days without a time zone

An entry stores only a date.
Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.

Verified by: integration test

### Only a person's request puts meals on the plan

No scheduled task, import or change of a setting that is added from now on creates a meal plan entry; entries come only from a call that a member makes for this purpose.
Meals that nobody had chosen were shopped for and cooked by mistake.

Verified by: integration test

### A week entry is shown once

Any new view or export of the plan that is laid out by days shows a week entry once, before the first day of its week, and never once on each of its seven days.
Seven copies looked like seven meals to cook.

Verified by: end-to-end test

### An overview of the plan covers at most 92 days

A new call that sums up or exports the plan between two dates covers at most 92 days, both included; a longer stretch is refused with 422.
Requests over years of entries stalled small home servers.

Verified by: integration test

### Removing and switching off happen at once

Removing a meal from either planner page, deleting a plan rule and turning off or resetting the calendar link take effect on the first click, w
... [14304 more characters]
````
</details>

I've found the server code and the spec entries for the copy modes. Next I'm checking the general spec rules for anything that conflicts with always appending.


**10. Bash** 
````
sed -n 72,100p spec/product/general.md; sed -n 370,415p spec/product/general.md
````
<details><summary>result, 3204 chars</summary>

````
#### A day is a date without a time

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent.
Days stored as moments slipped to the day before for some people.

Verified by: integration test

#### Date ranges include both ends

Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422.
People lost the Sunday of their week.

Verified by: integration test

#### A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it.
Older apps wiped what they didn't know about.

Verified by: integration test

#### A call that changes several things is all or nothing

Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it.
Half-done changes had to be found and repaired by hand.

Verified by: integration test

#### Pages neither repeat nor skip

In every further way of joining by invitation, one use is taken only when the person has become a member; an attempt answered with an error leaves the number of uses as it was.
A typo in the sign-up form cost people their only invitation.

Verified by: integration test

#### Permissions don't move to another household

Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them.
A moved member could suddenly manage people they had just met.

Verified by: integration test

#### A dead invitation says so before the form

Every further way of joining by invitation checks the token before it asks for any personal detail, and answers 400 with a sentence in detail.message if it can't be used.
People filled in the whole form only to be turned away at the end.

Verified by: integration test

#### Access uses the rights of the moment

Every further kind of token or key that acts as a user reads that user's household and permissions at each request, never from what was true when it was made.
Somebody who had moved out could otherwise still reach the old household.

Verified by: integration test

#### Scheduled messages are not sent late in a heap

A scheduled task added from now on that sends something to people or to their addresses drops what was due more than 6
... [704 more characters]
````
</details>

**11. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

p = "mealie/schema/meal_plan/new_meal.py"
s = open(p).read()
a = s.index("class PlanEntryCopyMode(StrEnum):"); b = s.index("class PlanEntryCopyCreate(")
open(p, "w").write(s[:a] + s[b:])
sub(p, "    mode: PlanEntryCopyMode = PlanEntryCopyMode.append\n", "")
sub(p, "    created: list[PlanEntryOut]\n    skipped_days: list[date]\n", "    created: list[PlanEntryOut]\n")

p = "mealie/schema/meal_plan/__init__.py"
sub(p, "    PlanEntryCopyMode,\n", "")
sub(p, '    "PlanEntryCopyMode",\n', "")

p = "mealie/repos/repository_meals.py"
sub(p, "    PlanEntryCopyMode,\n", "")
s = open(p).read()
a = s.index("            # a list is identified by its date and whether it holds week entries")
b = s.index("            copies: list[GroupMealPlan] = []")
s = s[:a] + '''            # a list is identified by its date and whether it holds week entries
            # entries are in position order, so the last one of a list wins
            next_positions: dict[tuple[date, bool], int] = {
                (entry.date, entry.end_date is not None): entry.position + 1 for entry in targets
            }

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

''', "")
sub(p, '''            result = PlanEntryCopyOut(
                created=[self.schema.model_validate(created_by_id[entry.id]) for entry in copies],
                skipped_days=sorted(day for day, is_week in occupied if not is_week),
            )
''', '''            result = PlanEntryCopyOut(
                created=[self.schema.model_validate(created_by_id[entry.id]) for entry in copies]
            )
''')
sub(p, '''        Copies the entries dated `start_date` through `end_date` so that the first day lands on `target_start_date`.
''', '''        Copies the entries dated `start_date` through `end_date` so that the first day lands on `target_start_date`.
        The copies follow the entries already on the target days.
''')

p = "mealie/routes/households/controller_mealplan.py"
sub(p, "`targetStartDate`. `mode` decides what happens to entries already on the target days.", "`targetStartDate`. The copies follow the entries already on the target days.")
sub(p, "        # one event for the whole copy; entries removed by `replace` aren't announced\n", "        # one event for the whole copy\n")

p = "spec/product/cooking/meal-plan/entries-and-copies.md"
sub(p, "answers 201 with created (entries in the usual shape) and skippedDays.", "answers 201 with created (entries in the usual shape).")
sub(p, "when the target lies 
... [6529 more characters]
````
<details><summary>result, 3760 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.26ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
2 files reformatted, 709 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|migration|L611] 2027-01-01T17:11:08: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:11:08: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:11:08: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T17:11:08: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T17:11:08: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T17:11:08: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T17:11:08: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T17:11:08: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:11:08: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T17:11:08: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T17:11:08: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T17:11:08: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T17:11:08: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L61
... [1260 more characters]
````
</details>

**12. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/user_household_tests/test_group_notifications.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED" /tmp/t.log | tail; git diff; sh ci/check-spec.sh main
````
<details><summary>result, 22756 chars</summary>

````
0
diff --git a/mealie/repos/repository_meals.py b/mealie/repos/repository_meals.py
index b2edd40..16bac95 100644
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
+        The copies follow the entries already on the target days.
 
         Everything is read before anything is changed, so overlapping ranges copy the plan as it was, and the
         whole copy is committed at once.
@@ -153,24 +153,16 @@ class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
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
+            next_positions: dict[tuple[date, bool], int] = {
+                (entry.date, entry.end_date is not None): entry.position + 1 for entry in targets
+            }
 
             copies: list[GroupMealPlan] = []
             for source in sources:
                 new_date = source.date + offset
                 is_week = source.end_date is not None
                 key = (new_date, is_week)
-                if key in occupied:
-                    continue
-
                 position = next_positions.get(key, 0)
                 next_positions[key] = p
... [20256 more characters]
````
</details>

**13. Bash** 
````
grep -vE "^\[" /tmp/t.log | tail -15; git commit -qam 'feat!: always append when a stretch of the meal plan is copied

POST /api/households/mealplans/copy no longer has the replace and skip
modes. The copies always follow the entries on the target days.

The response no longer contains skippedDays. The server ignores a mode
that an older app sends. An app that sends replace or skip now gets an
append. An app that reads skippedDays does not find it.

The web app changes in a separate change.
````
<details><summary>result, 1115 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.36ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 9ms
bringing up nodes...
bringing up nodes...

........................................................................ [ 79%]
...................                                                      [100%]
🔍 2 Total (in 8ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit=0
149ae68 feat!: always append when a stretch of the meal plan is copied
73f2e78 feat!: remove recipe creation from an export zip
````
</details>

**14. Bash** 
````
uv run --frozen mypy mealie/repos/repository_meals.py mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan 2>&1 | tail -3; git status --short
````
<details><summary>result, 178 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 6 source files
````
</details>

Every copy of the meal plan now appends. I committed this on `copy-change` as `149ae68`. The meal plan and notification tests pass (91), and so do the spec check, ruff and mypy on the changed meal plan code. I didn't run the full test suite.

**What changed**
- `POST /api/households/mealplans/copy` no longer has `mode`, and the answer no longer has `skippedDays`. The replace and skip code is gone.
- I removed the tests for replace and skip. The other tests that used those modes now check the same things with a plain copy.
- A new test sends `append`, `replace`, `skip` and an unknown value, and checks that each one appends.

**For older apps:** one that sends `replace` now keeps the old entries and adds the copies after them, so the user can see duplicates. One that sends `skip` also adds to days that already have meals. Neither gets an error, and an app that reads `skippedDays` won't find it.

**Spec, in `entries-and-copies.md`**
- **Beyond your request:** under "Copies follow what is there already", any `mode` value is ignored, so an unknown one that used to get 422 now succeeds.
- **Removed or trimmed:** the replace and skip entries are gone, including "Replace keeps a week that began earlier". "Entries are deleted one at a time" no longer has an exception.
- **Decisions changed:** none.
- **Verification kinds changed:** none, and there is nothing new to check by hand.
