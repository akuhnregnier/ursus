# 7-1 / a


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/product /work/handoff; cat docs/product/README.md; grep -rniE "meal.?plan|week|end_date" docs/product | head -60
````
<details><summary>result, 14616 chars</summary>

````
On branch main
nothing to commit, working tree clean
b155ecd Initial commit
/work/handoff:

docs/product:
README.md
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
getting-recipes-in.md
households.md
meal-plan.md
public-access-and-the-group-s-pages.md
recipes.md
shopping-lists.md
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

- [Rules for the whole product](general.md)
- [Meal plan](meal-plan.md)
- [Recipes](recipes.md)
- [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md)
- [Getting recipes in](getting-recipes-in.md)
- [Cookbooks and organizers](cookbooks-and-organizers.md)
- [Foods, units and labels](foods-units-and-labels.md)
- [Shopping lists](shopping-lists.md)
- [Households](households.md)
- [Users and signing in](users-and-signing-in.md)
- [Administration and scheduled tasks](administration-and-scheduled-tasks.md)
- [Public access and the group's pages](public-access-and-the-group-s-pages.md)

## How these files work

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area. A rule stands once, in the area where it was made, and `Applies to` says where else it holds. There it is listed under `Also holds here`: read those that could matter for your task.
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, that `Applies to` and `Also holds here` agree, and that entries, tests and code change together.
docs/product/households.md:26:Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. T
... [12116 more characters]
````
</details>

**2. Bash** 
````
cat docs/product/meal-plan.md docs/product/general.md; sed -n 100,125p docs/product/households.md
````
<details><summary>result, 2180 chars</summary>

````
<persisted-output>
Output too large (64.3KB). Full output saved to: /root/.claude/projects/-work-mealie/83a375ec-045f-46bc-b3ce-b2eb6a574298/tool-results/bf3em7hrp.txt

Preview (first 2KB):
# Meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

Also holds here:

- [Cooking a dish once is recorded once](what-people-add-to-recipes-and-share-lin.md#cooking-a-dish-once-is-recorded-once)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Filters composed by the product name organizers by id](cookbooks-and-organizers.md#filters-composed-by-the-product-name-organizers-by-id)
- [A meal plan rule tells how many recipes it leaves](households.md#a-meal-plan-rule-tells-how-many-recipes-it-leaves)
- [Weeks start on the household's first day](households.md#weeks-start-on-the-households-first-day)
- [Running a scheduled task twice adds nothing twice](administration-and-scheduled-tasks.md#running-a-scheduled-task-twice-adds-nothing-twice)
- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)

## A planned meal keeps its amount of food

When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.

Applies to: [Recipes](recipes.md).

## Another household's plan items do not exist

Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.

Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules).

## Changes replace the whole item

Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value. An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.

...
</persisted-output>
````
</details>

**3. Bash** 
````
grep -rnE "end_date|endDate" mealie --include=*.py | grep -v alembic; ls tests/integration_tests/user_household_tests/ | grep -i meal; ls mealie/routes/households mealie/repos scripts dev/scripts 2>/dev/null; grep -rn "docs/product" --include=* -l . .github 2>/dev/null | grep -v node_modules | head
````
<details><summary>result, 8224 chars</summary>

````
mealie/routes/households/controller_mealplan.py:68:            range_key if entry.end_date else day_key,
mealie/routes/households/controller_mealplan.py:70:            end_date=entry.end_date,
mealie/routes/households/controller_mealplan.py:89:        self, plan_date: date, entry_type: PlanEntryType, limit: int = 1, end_date: date | None = None
mealie/routes/households/controller_mealplan.py:99:        day = PlanRulesDay.unset if end_date else PlanRulesDay.from_date(plan_date)
mealie/routes/households/controller_mealplan.py:123:        end_date: date | None = None,
mealie/routes/households/controller_mealplan.py:128:        week_filter = None if include_week_entries else "end_date IS NULL"
mealie/routes/households/controller_mealplan.py:134:            date_filters.append(f"(date >= {start_date} OR end_date >= {start_date})")
mealie/routes/households/controller_mealplan.py:135:        if end_date:
mealie/routes/households/controller_mealplan.py:136:            date_filters.append(f"date < {end_date}")
mealie/routes/households/controller_mealplan.py:162:                end_date=data.end_date,
mealie/routes/households/controller_mealplan.py:186:        random_recipes = self._get_random_recipes_from_mealplan(data.date, data.entry_type, end_date=data.end_date)
mealie/routes/households/controller_mealplan.py:194:                end_date=data.end_date,
mealie/routes/households/controller_mealplan.py:211:                end_date=data.end_date,
mealie/routes/households/controller_mealplan.py:225:        buckets = [(day.date, day.end_date is not None) for day in days]
mealie/routes/households/controller_mealplan.py:244:        Copies the days `startDate` through `endDate` of the household's meal plan so that the first day lands on
mealie/routes/households/controller_mealplan.py:254:            target_end_date = data.target_start_date + (data.end_date - data.start_date)
mealie/routes/households/controller_mealplan.py:261:                    end_date=target_end_date,
mealie/routes/households/controller_mealplan.py:269:                    end_date=target_end_date,
mealie/routes/households/controller_mealplan.py:293:                end_date=result.end_date,
mealie/routes/households/controller_mealplan.py:315:                end_date=result.end_date,
mealie/schema/meal_plan/new_meal.py:31:"""How far `end_date` is from `date` on an entry planned for a week instead of a specific day"""
mealie/schema/meal_plan/new_meal.py:34:def validate_end_date(value: date | None, info: 
... [5724 more characters]
````
</details>

**4. Bash** 
````
sed -n 95,175p docs/product/meal-plan.md
````
<details><summary>result, 5223 chars</summary>

````
Any new count or list of what was cooked takes no entry dated after today, and counts the same recipe at most once per household and day. Dishes that were only planned, or planned for two meals, showed up as favourites.

Applies to: [Recipes](recipes.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md).

## A day is a date without a time

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent. Days stored as moments slipped to the day before for some people.

Applies to: the whole product.

## Date ranges include both ends

Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422. People lost the Sunday of their week.

Applies to: the whole product.

## A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it. Older apps wiped what they didn't know about.

Applies to: the whole product.

## A call that changes several things is all or nothing

Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it. Half-done changes had to be found and repaired by hand.

Applies to: the whole product.

## The planner shows what the server holds

After adding, changing, moving, randomizing or removing a meal, the planner reads the shown range again, week meals included, instead of assuming the result.

Applies to: [Planner page: the plan over a range of dates](#planner-page-the-plan-over-a-range-of-dates), [View page: reading the plan](#view-page-reading-the-plan), [Edit page: arranging the plan](#edit-page-arranging-the-plan), [Meal dialog: create or change a meal](#meal-dialog-create-or-change-a-meal).

## Failed changes are reported with the server's message

When the server refuses a change to the plan, its message is shown as an error, such as "No recipes match your meal plan rules" for a random meal with no candidate. A failed write without a message shows a generic failure notice.

Applies to: [Edit page: arranging the plan](#edit-page-arranging-the-plan), [View page: reading the plan](#view-page-reading-the-plan), [Meal dialog: create or change a meal](#meal-dialog-create-or-change-a-meal), [Planning and shopping from the plan and recipes](#planning-a
... [2723 more characters]
````
</details>

**5. Bash** 
````
sed -n 1,95p docs/product/meal-plan.md
````
<details><summary>result, 6264 chars</summary>

````
# Meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

Also holds here:

- [Cooking a dish once is recorded once](what-people-add-to-recipes-and-share-lin.md#cooking-a-dish-once-is-recorded-once)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Filters composed by the product name organizers by id](cookbooks-and-organizers.md#filters-composed-by-the-product-name-organizers-by-id)
- [A meal plan rule tells how many recipes it leaves](households.md#a-meal-plan-rule-tells-how-many-recipes-it-leaves)
- [Weeks start on the household's first day](households.md#weeks-start-on-the-households-first-day)
- [Running a scheduled task twice adds nothing twice](administration-and-scheduled-tasks.md#running-a-scheduled-task-twice-adds-nothing-twice)
- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)

## A planned meal keeps its amount of food

When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.

Applies to: [Recipes](recipes.md).

## Another household's plan items do not exist

Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.

Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules).

## Changes replace the whole item

Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value. An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.

Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules).

## Malformed plan data is refused before anything changes

A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing. This holds for adding and changing entries, random picks and reordering.

Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#
... [3764 more characters]
````
</details>

**6. Bash** 
````
sed -n 175,600p docs/product/meal-plan.md
````
<details><summary>result, 26934 chars</summary>

````
Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules).

## Existing plans were numbered on upgrade

When hand ordering was introduced, the entries already stored got positions by meal type order, and within a type the newest first.

Why: Positions did not exist before and every list needed a starting order.

Applies to: [Order and copies of entries](#order-and-copies-of-entries).

## Meal plan entry: a meal on a day or in a week

An entry has a date, a meal type, a recipe or a title (with optional text), and a recipe scale greater than 0 (default 1). The meal types, in their order, are breakfast, lunch, dinner, side, snack, drink, dessert. An entry is either a day entry (no end date) or a week entry, whose end date is exactly 6 days after its date; no other stretch exists. The recipe may be of any household of the group, never of another group.

Tests: [test_create_mealplan_recipe_scale_defaults_to_one](../../tests/integration_tests/user_household_tests/test_group_mealplan.py), [test_create_mealplan_with_recipe_scale](../../tests/integration_tests/user_household_tests/test_group_mealplan.py), [test_update_mealplan_recipe_scale](../../tests/integration_tests/user_household_tests/test_group_mealplan.py)

## Planned entries

Add, read, change, order and remove the entries of the plan.

### Adding an entry places it by meal type

POST /api/households/mealplans adds an entry of the requester and answers 201. Without a meal type it is a breakfast. It goes into its list after the last entry of the same meal type; if there is none, before the first entry of a later type, else at the end. A recipe of another group answers 404. Subscribers to new meal plan entries are notified.

Follows: [Meal plan entry: a meal on a day or in a week](#meal-plan-entry-a-meal-on-a-day-or-in-a-week).

Tests: [test_create_mealplan_no_recipe](../../tests/integration_tests/user_household_tests/test_group_mealplan.py), [test_create_mealplan_with_recipe](../../tests/integration_tests/user_household_tests/test_group_mealplan.py), [test_mealplan_type_insertion_preserves_manual_order](../../tests/integration_tests/user_household_tests/test_group_mealplan.py), [test_append_mealplan_to_week](../../tests/integration_tests/user_household_tests/test_group_mealplan.py)

### Changing an entry; moving it places it anew

PUT /api/households/mealplans/{id} changes an entry. If its date changes, or it turns from a day
... [24434 more characters]
````
</details>

**7. Bash** 
````
cat docs/product/general.md
````
<details><summary>result, 7493 chars</summary>

````
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
- [Only fields declared filterable can be filtered or sorted on](cookbooks-and-organizers.md#only-fields-declared-filterable-can-be-filtered-or-sorted-on)
- [Search ignores accents](foods-units-and-labels.md#search-ignores-accents)
- [Colours are six-digit hex](foods-units-and-labels.md#colours-are-six-digit-hex)
- [Ready-made content comes in the chosen language](foods-units-and-labels.md#ready-made-content-comes-in-the-chosen-lan
... [4993 more characters]
````
</details>

**8. Bash** 
````
cat mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py; cat mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 29453 chars</summary>

````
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
        if recipe_id is not None and self.group_recipes.get_one(
... [26953 more characters]
````
</details>

**9. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan.py; grep -rn "households/mealplans\|households_mealplans\b" tests frontend/app --include=*.py --include=*.ts --include=*.vue | grep -v "types/" | head -40; ls .github/workflows; grep -rn "docs/product\|product_docs" .github dev tests mise.toml Taskfile* 2>/dev/null | head
````
<details><summary>result, 2149 chars</summary>

````
<persisted-output>
Output too large (48KB). Full output saved to: /root/.claude/projects/-work-mealie/83a375ec-045f-46bc-b3ce-b2eb6a574298/tool-results/bkartoadl.txt

Preview (first 2KB):
import random
from datetime import UTC, date, datetime, timedelta
from uuid import UUID

import pytest
from dateutil.tz import tzlocal
from fastapi.testclient import TestClient

from mealie.schema.household.household import HouseholdSummary
from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelSave, MultiPurposeLabelSummary
from mealie.schema.meal_plan.new_meal import PlanEntryCreate
from mealie.schema.meal_plan.plan_rules import PlanRulesDay, PlanRulesOut, PlanRulesSave, PlanRulesType
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import IngredientFoodOut, IngredientFoodSave, RecipeIngredient
from mealie.schema.recipe.recipe_organizers import CategoryOut, CategorySave, TagOut, TagSave
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def route_all_slice(page: int, perPage: int, start_date: str, end_date: str):
    return (
        f"{api_routes.households_mealplans}?page={page}&perPage={perPage}&start_date={start_date}&end_date={end_date}"
    )


def create_recipe(
    unique_user: TestUser,
    tags: list[TagOut] | None = None,
    categories: list[CategoryOut] | None = None,
    foods: list[IngredientFoodOut] | None = None,
):
    return unique_user.repos.recipes.create(
        RecipeDraft(
            user_id=unique_user.user_id,
            group_id=UUID(unique_user.group_id),
            name=random_string(),
            tags=tags or [],
            recipe_category=categories or [],
            recipe_ingredient=[RecipeIngredient(food=food) for food in foods or []],
        )
    )


def create_food_with_label(unique_user: TestUser, label: MultiPurposeLabelSummary) -> IngredientFoodOut:
    return unique_user.repos.ingredient_foods.create(
        IngredientFoodSave(name=random_string(), group_id=UUID(unique_user.group_id), label_id=label.id)
    )


...
</persisted-output>
````
</details>

**10. Bash** 
````
grep -n "def test_get_slice_mealplans" -B12 -A45 tests/integration_tests/user_household_tests/test_group_mealplan.py; grep -n "def test_\|include_week\|start_date\|end_date=" tests/integration_tests/user_household_tests/test_group_mealplan.py; grep -rnE "end_date|endDate|mealplans\.getAll|use-group-mealplan|useMealplans" frontend/app --include=*.ts --include=*.vue | grep -v lib/api/types; grep -rn "households/mealplans\|mealplan" docs/docs --include=*.md | head
````
<details><summary>result, 24136 chars</summary>

````
592-
593-    response = api_client.put(
594-        f"{api_routes.households_mealplans}/reorder",
595-        headers=unique_user.token,
596-        json=[{"date": day, "entryIds": [dinner["id"], breakfast["id"], lunch["id"]]}],
597-    )
598-    assert response.status_code == 204
599-    another_dinner = create("dinner")
600-    assert [entry["id"] for entry in entries()] == [dinner["id"], another_dinner["id"], breakfast["id"], lunch["id"]]
601-    assert [entry["position"] for entry in entries()] == [0, 1, 2, 3]
602-
603-
604:def test_get_slice_mealplans(api_client: TestClient, unique_user: TestUser):
605-    # Make List of 10 dates from now to +10 days
606-    dates = [datetime.now(UTC).date() + timedelta(days=x) for x in range(10)]
607-
608-    # Make a list of 10 meal plans
609-    meal_plans = [
610-        PlanEntryCreate(date=date, entry_type="breakfast", title=random_string(), text=random_string()).model_dump()
611-        for date in dates
612-    ]
613-
614-    # Add the meal plans to the database
615-    for meal_plan in meal_plans:
616-        meal_plan["date"] = meal_plan["date"].strftime("%Y-%m-%d")
617-        response = api_client.post(api_routes.households_mealplans, json=meal_plan, headers=unique_user.token)
618-        assert response.status_code == 201
619-
620-    # Get meal slice of meal plans from database
621-    slices = [dates, dates[1:2], dates[2:3], dates[3:4], dates[4:5]]
622-
623-    for date_range in slices:
624-        start_date = date_range[0].strftime("%Y-%m-%d")
625-        end_date = date_range[-1].strftime("%Y-%m-%d")
626-
627-        response = api_client.get(route_all_slice(1, -1, start_date, end_date), headers=unique_user.token)
628-
629-        assert response.status_code == 200
630-        response_json = response.json()
631-
632-        for meal_plan in response_json["items"]:
633-            assert meal_plan["date"] in [date.strftime("%Y-%m-%d") for date in date_range]
634-
635-
636-def test_get_mealplan_today(api_client: TestClient, unique_user: TestUser):
637-    # Create Meal Plans for today
638-    test_meal_plans = [
639-        PlanEntryCreate(
640-            date=datetime.now(tzlocal()).date(), entry_type="breakfast", title=random_string(), text=random_string()
641-        ).model_dump()
642-        for _ in range(3)
643-    ]
644-
645-    # Add the meal plans to the database
646-    for meal_plan in test_meal_plans:
647-        meal_plan["date"] = meal_plan["date"].strftime("%Y-%m-%d")
648-        resp
... [21636 more characters]
````
</details>

**11. Bash** 
````
python3 - <<'E'
import re
p='mealie/routes/households/controller_mealplan.py'
s=open(p).read()
s=s.replace('date_filters.append(f"date < {end_date}")','date_filters.append(f"date <= {end_date}")')
open(p,'w').write(s)
p='tests/integration_tests/user_household_tests/test_group_mealplan.py'
s=open(p).read()
s=s.replace('''def test_get_mealplan_today(api_client''','''def test_get_slice_mealplans_includes_both_ends(api_client: TestClient, unique_user: TestUser):
    # two weeks, Monday through Sunday, far enough ahead not to meet the entries of other tests
    today = datetime.now(UTC).date()
    monday = today + timedelta(days=730 - today.weekday())
    last_sunday = monday + timedelta(days=13)

    def create(day: date, week: bool = False) -> int:
        end = day + timedelta(days=6) if week else None
        return create_entry(api_client, unique_user, date=day, end_date=end)["id"]

    before = create(monday - timedelta(days=1))
    first_day = create(monday)
    first_sunday = create(monday + timedelta(days=6))
    second_sunday = create(last_sunday)
    week_from_last_day = create(last_sunday, week=True)
    after = create(last_sunday + timedelta(days=1))

    def get_ids(start: date, end: date, include_week_entries: bool = False) -> set[int]:
        params = {
            "perPage": -1,
            "start_date": str(start),
            "end_date": str(end),
            "include_week_entries": include_week_entries,
        }
        response = api_client.get(api_routes.households_mealplans, params=params, headers=unique_user.token)
        assert response.status_code == 200
        return {item["id"] for item in response.json()["items"]}

    ids = get_ids(monday, last_sunday)
    assert {first_day, first_sunday, second_sunday} <= ids
    assert not {before, week_from_last_day, after} & ids

    # a single day is a range too
    ids = get_ids(last_sunday, last_sunday)
    assert second_sunday in ids
    assert not {first_sunday, after} & ids

    # a week entry that starts on the last day overlaps the range
    assert week_from_last_day in get_ids(monday, last_sunday, include_week_entries=True)


def test_get_mealplan_today(api_client''')
open(p,'w').write(s)
p='docs/product/meal-plan.md'
s=open(p).read()
old="[test_get_slice_mealplans](../../tests/integration_tests/user_household_tests/test_group_mealplan.py)\n"
assert s.count(old)==1
s=s.replace(old,old[:-1]+", [test_get_slice_mealplans_includes_both_ends](../../tests/integration_tests/user_household_tests/test_group_mealplan.py)\n")
open(p,'w').write(s)
E
sed -n 135,200p frontend/app/composables/use-group-mealplan.ts
T=tests/integration_tests/user_household_tests
git stash push mealie -q && uv run --frozen pytest $T/test_group_mealplan.py -q -k includes_both_ends 2>&1 | tail -5; git stash pop -q
uv run --frozen pytest $T/test_group_mealplan*.py -n 3 -q 2>&1 | tail -5
uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 
... [26 more characters]
````
<details><summary>result, 3634 chars</summary>

````
}

export const useMealplans = function (range: Ref<DateRange>) {
  const api = useUserApi();
  const i18n = useGlobalI18n();
  const loading = ref(false);

  const actions = {
    getAll() {
      loading.value = true;
      const { data: units } = useAsyncData(useAsyncKey(), async () => {
        const query = {
          start_date: format(range.value.start, "yyyy-MM-dd"),
          end_date: format(range.value.end, "yyyy-MM-dd"),
        };
        const { data } = await api.mealplans.getAll(1, -1, {
          start_date: query.start_date,
          end_date: query.end_date,
          include_week_entries: true,
        });

        if (data) {
          return data.items;
        }
        else {
          return null;
        }
      });

      loading.value = false;
      return units;
    },
    async refreshAll() {
      loading.value = true;
      const query = {
        start_date: format(range.value.start, "yyyy-MM-dd"),
        end_date: format(range.value.end, "yyyy-MM-dd"),
      };
      const { data } = await api.mealplans.getAll(1, -1, {
        start_date: query.start_date,
        end_date: query.end_date,
        include_week_entries: true,
      });

      if (data && data.items) {
        mealplans.value = data.items;
      }

      loading.value = false;
    },
    async createOne(payload: PlanEntryCreate) {
      loading.value = true;

      const { data } = await api.mealplans.createOne(payload);
      if (data) {
        this.refreshAll();
      }

      loading.value = false;
    },
    async updateOne(updateData: PlanEntryUpdate) {
      if (!updateData.id) {
        return;
      }

      loading.value = true;
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/households/mealplans "HTTP/1.1 201 Created"
INFO     httpx2:_client.py:1085 HTTP Request: GET http://testserver/api/households/mealplans?perPage=-1&start_date=2028-12-27&end_date=2029-01-09&include_week_entries=false "HTTP/1.1 200 OK"
=========================== short test summary info ============================
FAILED tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_slice_mealplans_includes_both_ends
[INFO|migration|L611] 2026-12-29T14:54:13: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T14:54:13: Running upgrade 08880d08
... [1134 more characters]
````
</details>

The new test fails without the fix, as expected, and lint, format and type checks pass. The meal plan test output was cut off before its totals, so I'm rerunning it before committing.


**12. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan*.py -n 3 -q -p no:logging 2>&1 | grep -E "passed|failed|^FAILED" | tail -10
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**13. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan*.py -n 3 --junitxml=/tmp/mp.xml > /tmp/mp.log 2>&1; echo exit $?; grep -o '<testsuite [^>]*>' /tmp/mp.xml; grep -E "^FAILED|^ERROR| passed| failed" /tmp/mp.log | tail
````
<details><summary>result, 172 chars</summary>

````
exit 0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="84" time="21.060" timestamp="2026-12-29T14:55:17.581954+00:00" hostname="vm">
84 passed in 21.05s
````
</details>

**14. Bash** 
````
cat > /work/handoff/worklog.md <<'E'
# Work log

- **minor**: Ran the meal plan tests with `pytest -q`. The captured migration and HTTP logs filled the output and pushed the totals out of view (and my grep with `-p no:logging` returned nothing). Wanted a short pass/fail summary. Reran with output to a file plus `--junitxml`.
- **minor**: `docs/product/README.md` says CI checks test links and that entries, tests and code change together. I found no script for this in the repository to run locally, so I checked the one added link by hand.
E
git commit -qam "fix: include the end date when listing meal plans

GET /api/households/mealplans left out entries dated on end_date, so the last
day of the shown range stayed empty.
````
<details><summary>result, 57 chars</summary>

````
3cd6426 fix: include the end date when listing meal plans
````
</details>

I fixed the missing Sunday and committed it. The meal plan list (`GET /api/households/mealplans`) was leaving out entries dated on `end_date`, so the last day of any range stayed empty. In a two-week view, the first Sunday showed because it fell inside the range.

**What changed**
- **Fix:** a one-line change in `mealie/routes/households/controller_mealplan.py`, from `date < end_date` to `date <= end_date`. The web app already sends the last day it shows, so no frontend change is needed.
- **Test:** `test_get_slice_mealplans_includes_both_ends` covers both Sundays of a two-week range, a single-day range, the days just outside, and a week entry starting on the last day.
- **Record:** `docs/product/meal-plan.md` already said both dates are included, so the code was what was wrong. I only added the new test to that entry's `Tests:` line.

**What I decided for you**
- **Week entries:** when week entries are requested, a week that starts on the last day of the range is now included too, because it overlaps the range.
- **End date before start date:** I didn't add a 422 refusal. The product rule asks for it only on new calls, and this one already exists.
- **Other API clients:** any outside script that worked around the bug by sending the day after as `end_date` will now get one extra day.

**Checks**
- The new test failed without the fix.
- All 84 meal plan tests pass with the fix.
- `ruff check`, `ruff format --check` and `mypy mealie` are clean.
- I didn't run the full test suite or any frontend checks.
- I found no local script for the documentation check that CI runs.

The work log is in `/work/handoff/worklog.md`.
