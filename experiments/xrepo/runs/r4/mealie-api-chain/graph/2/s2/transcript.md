# 2 / s2


**1. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls specgraph specgraph/nodes /opt/ursus/docs; git status; git log --oneline|head -3
````
<details><summary>result, 16469 chars</summary>

````
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it (run it by itself: together with other files the output gets too long to be shown whole); `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and buil
... [13969 more characters]
````
</details>

**2. Bash** 
````
ursus context --outline
````
<details><summary>result, 6511 chars</summary>

````
# Nodes

MEALIE [feature]: Mealie
  MEALPLAN [feature]: Meal plan
    DOM-ENTRY [domain]: Meal plan entry: a meal on a day or in a week
    MP-COPY [feature]: Copy a stretch of the plan
      CP-APPEND [behavior]: Copy mode append (default) puts copies after what is there
      CP-ATOMIC [behavior]: A copy is all or nothing, of the plan as it was
      CP-COPY [behavior]: Copying moves every entry by the same number of days
      CP-LIMITS [behavior]: A copy covers at most 31 days
      CP-NOTIFY [behavior]: A whole copy sends one notification
      CP-REPLACE [behavior]: Copy mode replace clears the target days first
      CP-SKIP [behavior]: Copy mode skip leaves days with entries alone
    MP-ENTRIES [feature]: Planned entries
      MP-ACCEPT [behavior]: A household manager accepts a suggestion
      MP-CREATE [behavior]: Adding an entry places it by meal type
      MP-DELETE [behavior]: Removing an entry
      MP-LIST [behavior]: Listing the plan
      MP-REORDER [behavior]: Reordering days and weeks
      MP-SUGGEST [behavior]: Every member can suggest a meal
      MP-TODAY [behavior]: Today's meals
      MP-UPDATE [behavior]: Changing an entry; moving it places it anew
    MP-RANDOM [feature]: Random meals and plan rules
      RU-MANAGE [behavior]: A household keeps plan rules
      RU-RANDOM [behavior]: A random meal obeys the matching rules
    MP-USES [feature]: What acts on the plan
      MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries
      MP-HISTORY [behavior]: Planned recipes enter the recipe history
      MP-ICAL [behavior]: The calendar feed shows the plan
      MP-ICAL-TOKEN [behavior]: The feed is off until a household manager enables it
      MP-WEBHOOK [behavior]: Webhooks send the planned meals

# Rules that bind them

## POL-TENANT [policy, hard]: Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

Binds: all of them

## POL-I18N [policy, hard]: Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only. All other locales are managed through Crowdin and are never modified. Tests do not hardcode non-English tran
... [4011 more characters]
````
</details>

**3. Bash** 
````
ursus context MP-COPY CP-LIMITS CP-COPY CP-APPEND CP-REPLACE CP-SKIP CP-NOTIFY CP-ATOMIC DOM-ENTRY
````
<details><summary>result, 8486 chars</summary>

````
# MP-COPY [feature]: Copy a stretch of the plan

A household repeats days of its plan elsewhere without entering them again.

Rules: the shared ones
In: MEALPLAN
Contains: CP-APPEND, CP-ATOMIC, CP-COPY, CP-LIMITS, CP-NOTIFY, CP-REPLACE, CP-SKIP

# CP-LIMITS [behavior]: A copy covers at most 31 days

A copy is refused with 422 and changes nothing when endDate is before startDate, when the stretch is longer than 31 days, when the target lies so late that a copied week could not be dated, or when mode is not append, replace or skip.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-COPY [behavior]: Copying moves every entry by the same number of days

POST /api/households/mealplans/copy with startDate, endDate (both included) and targetStartDate copies the household's own entries of those days so that the first day lands on targetStartDate, and answers 201 with created (entries in the usual shape) and skippedDays. A copy has the meal type, recipe or title and text, and recipe scale of its source, and belongs to the requester. A week entry is copied when its week starts in the stretch and stays a week entry. The order within a day or week is that of the source.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-APPEND [behavior]: Copy mode append (default) puts copies after what is there

With mode append, or none, the entries on the target days stay, and the copies follow them in their lists.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-REPLACE [behavior]: Copy mode replace clears the target days first

With mode replace, the household's planned entries dated on the target days, day and week entries of any member, are removed first (without the permission to manage the household, a copy that would remove another member's is refused), also when there is nothing to copy. Their removal is not announced.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-SKIP [behavior]: Copy mode skip leaves days with entries alone

With mode skip, a target day that already has day entries gets no copies and is listed in skippedDays. Day and week lists are judged separately: a week entry does not occupy its day, week entries are not copied onto a date where a week entry already starts, and such a date is not listed in skippedDays.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-NOTIFY [behavior]: A whole copy sends one notification

Whoever subscribes to new meal plan entries gets one notification for a w
... [5986 more characters]
````
</details>

**4. Bash** 
````
ursus show MP-CREATE MP-UPDATE MP-LIST MP-ACCEPT MP-SUGGEST RU-RANDOM MP-REORDER MP-WEBHOOK MP-ICAL MP-HISTORY MP-TODAY MP-DELETE
````
<details><summary>result, 6507 chars</summary>

````
# MP-CREATE [behavior]: Adding an entry places it by meal type

POST /api/households/mealplans adds an entry of the requester and answers 201. Without a meal type it is a breakfast. It goes into its list after the last entry of the same meal type; if there is none, before the first entry of a later type, else at the end. A recipe of another group answers 404. Unless it is a suggestion, subscribers to new meal plan entries are notified.
--- links out:
implements	DOM-ENTRY	Meal plan entry: a meal on a day or in a week
--- linked from:
contains	MP-ENTRIES	Planned entries
depends_on	MP-SUGGEST	Every member can suggest a meal

# MP-UPDATE [behavior]: Changing an entry; moving it places it anew

PUT /api/households/mealplans/{id} changes an entry. Whether it is a suggestion stays as it was, whatever the request says; only accepting changes that. If its date changes, or it turns from a day entry into a week entry or back, it is placed in the new list by meal type like a new entry. Otherwise it keeps its position, also when its meal type changes. A recipe of another group answers 404. Subscribers to changed entries are notified of a change to a planned one.
--- links out:
implements	DOM-ENTRY	Meal plan entry: a meal on a day or in a week
--- linked from:
contains	MP-ENTRIES	Planned entries

# MP-LIST [behavior]: Listing the plan

GET /api/households/mealplans pages through the household's planned entries, and with include_suggestions=true also its suggestions, by date and position ascending unless another order is asked for. start_date and end_date limit the dates, both included. With include_week_entries, a week entry that started before start_date but ends on or after it is included.
--- links out:
implements	DOM-ENTRY	Meal plan entry: a meal on a day or in a week
--- linked from:
contains	MP-ENTRIES	Planned entries

# MP-ACCEPT [behavior]: A household manager accepts a suggestion

POST /api/households/mealplans/{id}/accept, which takes the permission to manage the household, turns a suggestion into a planned meal and answers 200 with the entry. It stays the entry of whoever suggested it, and is placed in its list by meal type like a new entry. Subscribers to new meal plan entries are notified. An unknown id answers 404, an entry that is not a suggestion 409; without the permission the answer is 403.
--- links out:
depends_on	MP-SUGGEST	Every member can suggest a meal
implements	DOM-ENTRY	Meal plan entry: a meal on a day or in a week
--- linked from:
contains	MP
... [4007 more characters]
````
</details>

**5. Bash** 
````
cd mealie && ls routes/households services/household_services services schema/meal_plan repos db/models/household alembic/versions | head -150; cat routes/households/controller_mealplan.py schema/meal_plan/new_meal.py db/models/household/mealplan.py repos/repository_meals.py; grep -rn "meal" services --include=*.py -il
````
<details><summary>result, 2205 chars</summary>

````
<persisted-output>
Output too large (46.1KB). Full output saved to: /root/.claude/projects/-work-mealie/cb088ee1-d2b4-41de-b68a-01c9f599dce5/tool-results/b0o11hgc5.txt

Preview (first 2KB):
alembic/versions:
2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py
2022-03-23-17.43.34_263dd6707191_convert_quantity_from_integer_to_float.py
2022-03-27-19.30.28_f1a2dbee5fe9_add_original_text_column_to_recipes_.py
2022-03-31-19.19.55_59eb59135381_add_tags_to_cookbooks.py
2022-04-03-10.48.51_09dfc897ad62_add_require_all_for_cookbook_filters.py
2022-06-01-11.12.06_ab0bae02578f_add_use_abbreviation_column_to_.py
2022-06-15-21.05.34_f30cf048c228_add_new_webhook_fields.py
2022-08-12-19.05.59_188374910655_add_login_attemps_and_locked_at_field_.py
2022-08-13-17.07.07_089bfa50d0ed_add_is_ocr_recipe_column_to_recipes.py
2022-08-29-13.57.40_44e8d670719d_add_extras_to_shopping_lists_list_items_.py
2022-09-27-14.53.14_2ea7a807915c_add_recipe_timeline_events_table.py
2022-11-03-13.10.24_1923519381ad_renamed_timeline_event_message_and_.py
2022-11-22-03.42.45_167eb69066ad_add_recipe_scale_to_shopping_list_item_.py
2023-01-21-16.54.44_165d943c64ee_add_related_user_to_mealplan.py
2023-02-07-20.57.21_ff5f73b01a7a_add_missing_foreign_key_and_order_.py
2023-02-10-21.18.32_16160bf731a0_add_more_indices_necessary_for_search.py
2023-02-14-20.45.41_5ab195a474eb_add_normalized_search_properties.py
2023-02-21-22.03.19_b04a08da2108_added_shopping_list_label_settings.py
2023-02-22-21.45.52_38514b39a824_add_auth_method_to_user_table.py
2023-04-13-06.47.04_b3dbb554ba53_postgres_fuzzy_search.py
2023-08-06-21.00.34_04ac51cbe9a4_added_group_slug.py
2023-08-14-19.30.49_1825b5225403_added_recipe_note_to_shopping_list_.py
2023-08-15-16.25.07_bcfdad6b7355_remove_tool_name_and_slug_unique_.py
2023-09-01-14.55.42_0341b154f79a_added_normalized_unit_and_food_names.py
2023-10-04-14.29.26_dded3119c1fe_added_unique_constraints.py
2023-10-19-19.22.55_ba1e4a6cfe99_added_plural_names_and_alias_tables_for_.py
2024-02-23-16.15.07_2298bb460ffd_added_user_to_shopping_list.py
2024-03-10-05.08.32_09aba125b57a_add_oidc_auth_method.py
2024-03-18-02.28.15_d7c6efd2de42_migrate_favorites_and_ratings_to_user_.py
...
</persisted-output>
````
</details>

**6. Bash** 
````
cat routes/households/controller_mealplan.py schema/meal_plan/new_meal.py db/models/household/mealplan.py repos/repository_meals.py
````
<details><summary>result, 2143 chars</summary>

````
<persisted-output>
Output too large (37KB). Full output saved to: /root/.claude/projects/-work-mealie/cb088ee1-d2b4-41de-b68a-01c9f599dce5/tool-results/bgys3vp1v.txt

Preview (first 2KB):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanOthersEntries, mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, forbidden, not_found, require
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
from mealie.schema.response import ErrorResponse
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
...
</persisted-output>
````
</details>

**7. Bash** 
````
grep -rniE "mealplan|meal_plan|GroupMealPlan|\.meals\b|PlanEntry|ReadPlanEntry" --include=*.py . | grep -vE "^./(alembic/versions|schema/.*__init__|lang)" | grep -vE "^./(routes/households/controller_mealplan.py|schema/meal_plan/new_meal.py|db/models/household/mealplan.py|repos/repository_meals.py)"; ls services/household_services
````
<details><summary>result, 14755 chars</summary>

````
./routes/recipe/recipe_crud_routes.py:147:        if thrownType == exceptions.MealPlanOthersEntries:
./routes/recipe/bulk_actions.py:10:from mealie.core.exceptions import MealPlanOthersEntries, NoEntryFound, PermissionDenied
./routes/recipe/bulk_actions.py:75:        except MealPlanOthersEntries as e:
./routes/households/controller_mealplan_ical.py:13:from mealie.schema.meal_plan.mealplan_ical import MealPlanICalTokenOut
./routes/households/controller_mealplan_ical.py:14:from mealie.services.household_services.mealplan_ical_service import MealPlanICalQuery, MealPlanICalService
./routes/households/controller_mealplan_ical.py:16:router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])
./routes/households/controller_mealplan_ical.py:18:public_router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])
./routes/households/controller_mealplan_ical.py:22:class MealplanICalController(BaseUserController):
./routes/households/controller_mealplan_ical.py:23:    def _get_token(self) -> MealPlanICalTokenOut:
./routes/households/controller_mealplan_ical.py:25:            self.household_id, key="household_id", override_schema=MealPlanICalTokenOut
./routes/households/controller_mealplan_ical.py:31:    def _set_token(self, token: str | None) -> MealPlanICalTokenOut:
./routes/households/controller_mealplan_ical.py:32:        self.repos.household_preferences.update(self.household_id, {"mealplan_ical_token": token})
./routes/households/controller_mealplan_ical.py:35:    @router.get("", response_model=MealPlanICalTokenOut)
./routes/households/controller_mealplan_ical.py:40:    @router.post("", response_model=MealPlanICalTokenOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
./routes/households/controller_mealplan_ical.py:45:    @router.delete("", response_model=MealPlanICalTokenOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
./routes/households/controller_mealplan_ical.py:52:def get_mealplan_ical_feed(
./routes/households/controller_mealplan_ical.py:54:    query: Annotated[MealPlanICalQuery, Query()],
./routes/households/controller_mealplan_ical.py:64:    feed = MealPlanICalService(session, translator).get_feed(token, query)
./routes/households/controller_mealplan_ical.py:71:        headers={"Content-Disposition": 'inline; filename="mealplan.ics"', "Cache-Control": "no-cache"},
./routes/households/__init__.py:9:    controller_mealplan,
./routes/households/__init__.py:10:    controller_mealplan_ical,
./routes/h
... [12255 more characters]
````
</details>

I'm reading the meal plan and shopping list code before writing the spec nodes.


**8. Bash** 
````
cat routes/households/controller_mealplan.py
````
<details><summary>result, 14079 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanOthersEntries, mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, forbidden, not_found, require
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
from mealie.schema.response import ErrorResponse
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

    def _require_group_recipe(self,
... [11579 more characters]
````
</details>

**9. Bash** 
````
cat schema/meal_plan/new_meal.py db/models/household/mealplan.py repos/repository_meals.py
````
<details><summary>result, 23764 chars</summary>

````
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
        length = self.end_date - self.st
... [21264 more characters]
````
</details>

**10. Bash** 
````
cat services/household_services/shopping_lists.py | sed -n 1,80p; sed -n 280,620p services/household_services/shopping_lists.py; cat routes/households/controller_shopping_lists.py | sed -n 1,80p; grep -n "recipe\|class ShoppingListController\|def publish\|publish_list_item" -i routes/households/controller_shopping_lists.py | sed -n 1,80p
````
<details><summary>result, 22346 chars</summary>

````
from collections.abc import Iterable
from typing import cast

from pydantic import UUID4
from sqlalchemy import select

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models.recipe.ingredient import RecipeIngredientModel
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import not_found
from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParamsBulk,
    ShoppingListCreate,
    ShoppingListItemBase,
    ShoppingListItemCreate,
    ShoppingListItemOut,
    ShoppingListItemRecipeRefCreate,
    ShoppingListItemRecipeRefOut,
    ShoppingListItemRecipeRefUpdate,
    ShoppingListItemsCollectionOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListMultiPurposeLabelCreate,
    ShoppingListOut,
    ShoppingListSave,
)
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodOut,
    IngredientUnitCreate,
    IngredientUnitOut,
    RecipeIngredient,
)
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services.parser_services._base import DataMatcher
from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit


class ShoppingListService:
    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80

    def __init__(self, repos: AllRepositories):
        self.repos = repos
        self.shopping_lists = repos.group_shopping_lists
        self.list_items = repos.group_shopping_list_item
        self.list_item_refs = repos.group_shopping_list_item_references
        self.list_refs = repos.group_shopping_list_recipe_refs
        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)

    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
        """The item's unit, looked up by id when only the id is set."""
        if item.unit:
            return item.unit
        return self.data_matcher.units_by_id.get(item.unit_id) if item.unit_id else None

    def can_merge(self, item1: ShoppingListItemBase, item2: ShoppingListItemBase) -> bool:
        """Check to see if this item can be merged with another item"""

        if any(
            [
                item1.checked,
                item2.checked,
                item1.food_id != item2.food_id,
            ]
        ):
            return False

        # check if units 
... [19846 more characters]
````
</details>

**11. Bash** 
````
sed -n 80,280p services/household_services/shopping_lists.py; sed -n 620,720p services/household_services/shopping_lists.py; sed -n 160,200p routes/households/controller_shopping_lists.py; sed -n 260,295p routes/households/controller_shopping_lists.py
````
<details><summary>result, 16791 chars</summary>

````
        # if foods match, we can merge, otherwise compare the notes
        return bool(item1.food_id) or item1.note == item2.note

    @staticmethod
    def _convert_recipe_quantities(
        item: ShoppingListItemCreate | ShoppingListItemUpdateBulk | ShoppingListItemOut,
        from_unit: IngredientUnitOut | IngredientUnitCreate,
        to_unit: IngredientUnitOut | IngredientUnitCreate,
    ) -> None:
        """Express the item's recipe quantities in `to_unit`, so they use the same unit as the merged item"""
        if from_unit is to_unit:
            return

        # both units have standard data, since the item quantities are already merged
        factor, _ = UnitConverter().convert(
            cast(float, from_unit.standard_quantity),
            cast(str, from_unit.standard_unit),
            cast(str, to_unit.standard_unit),
        )
        for ref in item.recipe_references:
            ref.recipe_quantity *= factor / cast(float, to_unit.standard_quantity)

    def merge_items(
        self,
        from_item: ShoppingListItemCreate | ShoppingListItemUpdateBulk,
        to_item: ShoppingListItemCreate | ShoppingListItemUpdateBulk | ShoppingListItemOut,
    ) -> ShoppingListItemUpdate:
        """
        Takes an item and merges it into an already-existing item, then returns a copy

        Attributes of the `to_item` take priority over the `from_item`, except extras with overlapping keys
        """

        to_item_unit = self._unit_of(to_item)
        from_item_unit = self._unit_of(from_item)
        if to_item_unit and to_item_unit.standard_unit and from_item_unit and from_item_unit.standard_unit:
            merged_qty, merged_unit = merge_quantity_and_unit(
                from_item.quantity or 0, from_item_unit, to_item.quantity or 0, to_item_unit
            )
            self._convert_recipe_quantities(from_item, from_item_unit, merged_unit)
            self._convert_recipe_quantities(to_item, to_item_unit, merged_unit)
            to_item.quantity = merged_qty
            to_item.unit_id = merged_unit.id
            to_item.unit = merged_unit

        else:
            # No conversion needed, just sum the quantities
            to_item.quantity += from_item.quantity

        if to_item.note != from_item.note:
            to_item.note = " | ".join([note for note in [to_item.note, from_item.note] if note])

        if from_item.note and to_item.note != from_item.note:
            notes: set[str] = set(to_item.note.split(" | ")) if 
... [14291 more characters]
````
</details>

**12. Bash** 
````
cat repos/repository_generic.py | sed -n '/def update(/,/def update_many/p;/def create(/,/def create_many/p;/def create_many/,/def update(/p;/def update_many/,/def patch/p'; grep -n "class ShoppingList\b\|class ShoppingListItem\b" -r db/models/household/shopping_list.py; grep -rn "session.commit" services/household_services/shopping_lists.py repos/repository_shopping_list.py 2>/dev/null | head; sed -n 1,80p routes/_base/permissions.py; sed -n '/class SqlAlchemyBase/,$p' db/models/_model_base.py; grep -rn "class AutoInit\|def auto_init\|exclude" db/models/_model_utils/auto_init.py | head
````
<details><summary>result, 7782 chars</summary>

````
    def create(self, data: Schema | BaseModel | dict) -> Schema:
        try:
            data = data if isinstance(data, dict) else data.model_dump()
            new_document = self.model(session=self.session, **data)
            self.session.add(new_document)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        self.session.refresh(new_document)

        return self.schema.model_validate(new_document)

    def create_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
    def create_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
        new_documents = []
        try:
            for document in data:
                document = document if isinstance(document, dict) else document.model_dump()
                new_document = self.model(session=self.session, **document)
                new_documents.append(new_document)

            self.session.add_all(new_documents)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        for created_document in new_documents:
            self.session.refresh(created_document)

        return [self.schema.model_validate(x) for x in new_documents]

    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> Schema:
    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> Schema:
        """Update a database entry.
        Args:
            session (Session): Database Session
            match_value (str): Match "key"
            new_data (str): Match "value"

        Returns:
            dict: Returns a dictionary representation of the database entry
        """
        new_data = new_data if isinstance(new_data, dict) else new_data.model_dump()

        entry = self._query_one(match_value=match_value)
        entry.update(session=self.session, **self._keep_scope(entry, new_data))

        self.session.commit()
        return self.schema.model_validate(entry)

    def update_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
    def update_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
        document_data_by_id: dict[str, dict] = {}
        for document in data:
            document_data = document if isinstance(document, dict) else document.model_dump()
            document_data_by_id[document_data["id"]] = document_data

        documents_to_update_q
... [5282 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie && ls tests tests/integration_tests tests/integration_tests/user_household_tests tests/unit_tests tests/utils; ls tests/integration_tests/user_household_tests/*meal*; cat mise.toml | sed -n '/generate/,+8p'; ls dev/code-generation; ls mealie/alembic/versions | tail -4; cat CONTRIBUTING.md | sed -n '/Writing Style/,+30p'
````
<details><summary>result, 6515 chars</summary>

````
tests:
__init__.py
conftest.py
data
e2e
fixtures
integration_tests
multitenant_tests
unit_tests
utils

tests/integration_tests:
__init__.py
admin_tests
category_tag_tool_tests
public_explorer_tests
recipe_migration_tests
test_openapi.py
test_repository_factory.py
test_route_permissions.py
test_spa.py
test_validators.py
user_group_tests
user_household_tests
user_recipe_tests
user_tests

tests/integration_tests/user_household_tests:
test_group_cookbooks.py
test_group_invitation.py
test_group_mealplan.py
test_group_mealplan_copy.py
test_group_mealplan_ical.py
test_group_mealplan_permissions.py
test_group_mealplan_rules.py
test_group_mealplan_suggestions.py
test_group_notifications.py
test_group_recipe_actions.py
test_group_shopping_list_items.py
test_group_shopping_lists.py
test_group_webhooks.py
test_household_perferences.py
test_household_permissions.py
test_household_self_service.py
test_organize_permissions.py
test_shopping_list_labels.py
test_tenant_fields_on_update.py

tests/unit_tests:
__init__.py
core
ingredient_parser
pkgs
repository_tests
schema_tests
services_tests
test_ai_prompt_overrides_migration.py
test_alembic.py
test_auto_init_config.py
test_backfill_ai_provider_settings_migration.py
test_body_size_limit_middleware.py
test_clear_legacy_organizer_join_tables_migration.py
test_code_generation.py
test_config.py
test_drop_recipe_cook_time_migration.py
test_exceptions.py
test_locale_config.py
test_main.py
test_meal_plan_recipe_scale_migration.py
test_oidc_native_client.py
test_oidc_redirect_url.py
test_oidc_ssl.py
test_recipe_export_types.py
test_recipe_image_backfill.py
test_recipe_parser.py
test_recipe_step_duration.py
test_security.py
test_session_cookie.py
test_spa_recipe_ingredients.py
test_spa_static_files.py
test_structured_recipe_times_migration.py
test_utils.py
validator_tests

tests/utils:
__init__.py
alembic_reader.py
api_routes
assertion_helpers.py
factories.py
fixture_schemas.py
helpers.py
jsonify.py
recipe_data.py
routes
seed_data.py
user_login.py
tests/integration_tests/user_household_tests/test_group_mealplan.py
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
tests/integration_tests/user_household_tests/test_group_mealplan_ical.py
tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py
tests/integration_tests/user_household_tests/test_group_mealplan_rules.py
tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
[tasks."dev:generate"]
description = "Run code 
... [4015 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/mealie && grep -rnE "start_date|end_date|start_dt|end_dt|startDate|start_time" routes services repos schema --include=*.py | grep -vE "new_meal.py|repository_meals.py|controller_mealplan.py"; cat services/scheduler/tasks/post_webhooks.py; sed -n 140,200p services/event_bus_service/event_bus_listeners.py; cat routes/households/controller_webhooks.py; sed -n 120,200p services/household_services/mealplan_ical_service.py
````
<details><summary>result, 15709 chars</summary>

````
routes/households/controller_webhooks.py:48:        start_time = datetime.min.time()
routes/households/controller_webhooks.py:49:        start_dt = datetime.combine(datetime.now(UTC).date(), start_time)
routes/households/controller_webhooks.py:50:        post_group_webhooks(start_dt=start_dt, group_id=self.group.id, household_id=self.household.id)
services/household_services/mealplan_ical_service.py:253:        start_time = None if entry.end_date else query.time_for(entry.entry_type)
services/household_services/mealplan_ical_service.py:254:        if start_time:
services/household_services/mealplan_ical_service.py:255:            start = datetime.combine(entry.date, start_time, tzinfo=tz)
services/household_services/mealplan_ical_service.py:260:            last_day = entry.end_date or entry.date
services/backups_v2/alchemy_exporter.py:73:    look_for_date = {"date_added", "date", "end_date"}
services/scheduler/tasks/post_webhooks.py:25:    start_dt: datetime | None = None, group_id: UUID4 | None = None, household_id: UUID4 | None = None
services/scheduler/tasks/post_webhooks.py:32:    start_dt = start_dt or last_ran
services/scheduler/tasks/post_webhooks.py:35:    last_ran = end_dt = datetime.now(UTC)
services/scheduler/tasks/post_webhooks.py:58:        webhook_start_dt=start_dt,
services/scheduler/tasks/post_webhooks.py:59:        webhook_end_dt=end_dt,
services/scheduler/tasks/post_webhooks.py:89:        webhook_start_dt=dt,
services/scheduler/tasks/post_webhooks.py:90:        webhook_end_dt=dt,
services/event_bus_service/event_bus_listeners.py:147:            event.document_data.webhook_start_dt, event.document_data.webhook_end_dt
services/event_bus_service/event_bus_listeners.py:160:                        event.document_data.webhook_start_dt, event.document_data.webhook_end_dt
services/event_bus_service/event_bus_listeners.py:172:    def get_scheduled_webhooks(self, start_dt: datetime, end_dt: datetime) -> list[WebhookOut]:
services/event_bus_service/event_bus_listeners.py:174:        start_time = start_dt.astimezone(UTC).time()
services/event_bus_service/event_bus_listeners.py:175:        end_time = end_dt.astimezone(UTC).time()
services/event_bus_service/event_bus_listeners.py:180:        if start_time <= end_time:
services/event_bus_service/event_bus_listeners.py:182:                GroupWebhooksModel.scheduled_time > start_time,
services/event_bus_service/event_bus_listeners.py:188:                GroupWebhooksModel.scheduled_time > start_time,
se
... [13209 more characters]
````
</details>

**15. Bash** 
````
sed -n 1,200p db/models/_model_utils/auto_init.py; grep -n "class MealieModel" -A20 schema/_mealie/mealie_model.py; grep -n '"mealplan"' -A20 lang/messages/en-US.json; cat alembic/versions/2026-12-25-00.00.00_7b2f9c4d1e8a_add_meal_plan_suggested.py; grep -rn "7b2f9c4d1e8a" --include=*.py . ../tests; grep -n "class ShoppingListAddRecipeParams" -B2 -A8 schema/household/group_shopping_list.py; grep -rn "households_shopping\|bulk_create_items" routes services | grep -v "def " | head
````
<details><summary>result, 10590 chars</summary>

````
from collections.abc import Iterable
from functools import wraps
from typing import TypedDict
from uuid import UUID

from pydantic import BaseModel, Field
from sqlalchemy import inspect, select
from sqlalchemy.orm import MANYTOMANY, MANYTOONE, ONETOMANY, Session
from sqlalchemy.orm.mapper import Mapper
from sqlalchemy.orm.relationships import RelationshipProperty
from sqlalchemy.sql.base import ColumnCollection

from .._model_base import SqlAlchemyBase
from .helpers import safe_call


def _default_exclusion() -> set[str]:
    return {"id"}


class AutoInitOptions(TypedDict, total=False):
    """Options a model sets as its `model_config` to change how `auto_init` treats it."""

    get_attr: str
    """Attribute to look related rows up by, instead of the primary key."""
    exclude: Iterable[str]
    """Keyword arguments for `auto_init` to skip, because the model's `__init__` handles them."""


class AutoInitConfig(BaseModel):
    """
    Config class for `auto_init` decorator.
    """

    get_attr: str | None = None
    exclude: set = Field(default_factory=_default_exclusion)
    # auto_create: bool = False


def _get_config(relation_cls: type[SqlAlchemyBase], *, protect_primary_key: bool = True) -> AutoInitConfig:
    """
    Returns the config for the given class.

    `protect_primary_key` merges the default `{"id"}` exclusion into the model's own `exclude`.
    """
    cfg = AutoInitConfig()
    options: AutoInitOptions | None = getattr(relation_cls, "model_config", None)
    if not options:
        return cfg

    if "get_attr" in options:
        cfg.get_attr = options["get_attr"]

    if "exclude" in options:
        exclude = set(options["exclude"])
        cfg.exclude = cfg.exclude | exclude if protect_primary_key else exclude

    return cfg


def get_lookup_attr(relation_cls: type[SqlAlchemyBase]) -> str:
    """Returns the primary key attribute of the related class as a string.

    Args:
        relation_cls (DeclarativeMeta): The SQLAlchemy class to get the primary_key from

    Returns:
        Any: [description]
    """

    cfg = _get_config(relation_cls)

    try:
        get_attr = cfg.get_attr
        if get_attr is None:
            get_attr = relation_cls.__table__.primary_key.columns.keys()[0]
    except Exception:
        get_attr = "id"
    return get_attr


# Ownership columns of a related row never come from a nested payload. Moving a row between
# groups or households is not something a payload may do.
_OWNERSHIP_COLUMNS = froz
... [8090 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie && ursus show CP-LIMITS CP-COPY MP-REORDER DEC-WEEK-ENTRIES --checks; grep -rn "MAX_COPY_RANGE_DAYS\|mealplans/reorder\|reorder" tests frontend/app/lib/api --include=*.py --include=*.ts | grep -i "reorder\|MAX_" | head -30; grep -n "def \|^@" tests/integration_tests/user_household_tests/test_group_mealplan_copy.py | head -40; ursus new --help; ursus edit --help
````
<details><summary>result, 11960 chars</summary>

````
# CP-LIMITS [behavior]: A copy covers at most 31 days

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py -k 'range_validation or contract'
  - 31 days pass and 32 are refused
  - end before start refused
  - target near the last date refused
  - unknown mode refused

# CP-COPY [behavior]: Copying moves every entry by the same number of days

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py -k 'contract or shifts_and_copies or week_entries or manual_order or household_scoped'
  - 201 with created and skippedDays
  - all fields copied, owner is the requester
  - week entries go by their start
  - source order kept
  - only the own household

# MP-REORDER [behavior]: Reordering days and weeks

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py -k 'reorder'
  - order within and across days and weeks is as given, with 204
# By hand: Send a reorder that omits an entry of a given list.; Send an empty request, a list twice and an id twice.; Watch a subscribed notifier.. Expected: 409, then 422 each; nothing changes and nobody is notified.
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py::test_reorder_covers_planned_entries_only
  - suggestions are not among the ids

# DEC-WEEK-ENTRIES [decision]: Week entries are not handed to whoever expects entries of a day

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_slice_mealplans_week_entries tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_mealplan_today_skips_week_entries tests/unit_tests/services_tests/scheduler/tasks/test_post_webhook.py::test_get_meals_by_date_range_skips_week_entries tests/integration_tests/user_household_tests/test_group_mealplan_ical.py::test_ical_feed_date_range_entry tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries
  - the list leaves week entries out unless asked
  - today and webhooks leave them out
  - the feed shows the whole week
  - a copy takes them along
tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py:233:    response = api_client.put(api_routes.households_mealplans_reorder, json=body, headers=member.token)
tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py:306:def test_reorder_covers_planned_entries_only(a
... [9460 more characters]
````
</details>

**17. Bash** 
````
T=tests/integration_tests/user_household_tests && P="uv run --frozen pytest" && S=$T/test_group_mealplan_shopping.py
ursus new policy POL-MP-BOUGHT --title "Only shopping for the plan makes a meal bought" --severity hard --parent MEALPLAN --link constrains:MEALPLAN \
  --text "Every entry says whether it is bought (default false): its ingredients went on a shopping list by shopping for the plan. Only that sets it. Clients cannot: what they send for it is ignored. No other change of an entry undoes it, also not another recipe or another day. A meal that is newly put into the plan is not bought, however it gets there; a copy of a bought meal is not bought." \
  --verification "$P $S -k bought" --assert "a new entry is not bought" --assert "clients cannot set or clear it when adding or changing" --assert "changing, moving and reordering keep it" --assert "a copy of a bought meal is not bought"
ursus new policy POL-MP-STRETCH --title "Work on a stretch of the plan takes at most 31 days" --severity hard --parent MEALPLAN --link constrains:MEALPLAN \
  --text "Whatever works on a stretch of the plan, now or added later, takes at most 31 days at once, both ends included: longer ones have brought small servers to their knees. A longer stretch, or an end before the start, is refused with 422 and changes nothing. The one exception is the list of entries (GET /api/households/mealplans), which has no limit." \
  --constraint "The calendar feed takes no stretch from its caller: its window is the one the feed itself states." \
  --verification "$P $S $T/test_group_mealplan_copy.py -k range_validation" --assert "copy and shopping take 31 days and refuse 32" --assert "end before start refused" --assert "nothing changes on refusal" \
  --verification "$P $T/test_group_mealplan.py -k list_has_no_stretch_limit" --assert "the list returns more than 31 days"
ursus new policy POL-MP-COUNT --title "A call that handles several meals says how many" --severity hard --parent MEALPLAN --link constrains:MEALPLAN \
  --text "Every call below /api/households/mealplans that handles several meals at once, now or added later, answers with mealCount, the number of meals it has dealt with, next to whatever else it returns. The list of entries and today's meals only show meals." \
  --verification "$P $T -k meal_count" --assert "copy, shopping and reorder answer with mealCount"
ursus new behavior MP-SHOP --title "Shopping for the plan puts the planned ingredients on a list" --parent MP-USES --link implements:DOM-ENTRY \
  --text "POST /api/households/mealplans/shopping with startDate, endDate (both included) and shoppingListId puts the ingredients of the household's meals with a recipe that are planned for these days, and not bought yet, on that shopping list, each as often as the entry's recipe scale says, and answers 200 with mealCount, the number of these meals. They are bought from then on, for every list. A week entry belongs to the day its week starts. Entries without a recipe
... [2739 more characters]
````
<details><summary>result, 3845 chars</summary>

````
created nodes/policies/POL-MP-BOUGHT.json
created nodes/policies/POL-MP-STRETCH.json
created nodes/policies/POL-MP-COUNT.json
created nodes/behaviors/MP-SHOP.json
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DEC-WEEK-ENTRIES, MP-REORDER, CP-COPY, CP-LIMITS, POL-MP-BOUGHT, POL-MP-STRETCH, POL-MP-COUNT, MP-SHOP
Changed, but not in what they say: MEALPLAN, MP-USES

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-WEEK-ENTRIES	Week entries are not handed to whoever expects entries of a day	binds 23 nodes
POL-MP-BOUGHT	Only shopping for the plan makes a meal bought	binds 23 nodes
POL-MP-STRETCH	Work on a stretch of the plan takes at most 31 days	binds 23 nodes
POL-MP-COUNT	A call that handles several meals says how many	binds 23 nodes

Other rules on the nodes that these bind. Does a changed rule contradict one of them (`ursus show ID`)?
POL-TENANT	Groups and households are isolated
POL-I18N	Only the en-US texts are edited by hand
POL-CODEGEN	Generated types and exports follow the schemas
POL-MIGRATIONS	Database changes come with migrations for both databases
POL-MP-OWNER	An entry belongs to the household of its user
POL-MP-ORDER	The order a household gave its meals stays
POL-MP-SUGGESTED	A suggestion is not planned
POL-MP-OTHERS	Without the permission to manage the household, only one's own entries are touched
POL-MP-REFUSAL	A refusal of the meal plan says why

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DEC-WEEK-ENTRIES [decision]: Week entries are not handed to whoever expects entries of a day (constrains MEALPLAN)
MP-REORDER [behavior]: Reordering days and weeks (in MP-ENTRIES, implements DOM-ENTRY)
CP-COPY [behavior]: Copying moves every entry by the same number of days (in MP-COPY, implements DOM-ENTRY)
CP-LIMITS [behavior]: A copy covers at most 31 days (in MP-COPY, implements DOM-ENTRY)
POL-MP-BOUGHT [policy]: Only shopping for the plan makes a meal bought (in MEALPLAN, constrains MEALPLAN)
POL-MP-STRETCH [policy]: Work on a stretch of the plan takes at most 31 days (in MEALPLAN, constrains MEALPLAN)
POL-MP-COUNT [policy]: A call that handles several meals says how many (in MEALPLAN, constrains MEALPLAN)
MP-SHOP [behavior]: Shopping for the plan puts t
... [1345 more characters]
````
</details>

Graph is written. Now the code.


**18. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

S = "mealie/schema/meal_plan/new_meal.py"
sub(S, '''MAX_COPY_RANGE_DAYS = 31
"""The most days, both ends included, a single meal plan copy can cover"""
''', '''MAX_PLAN_STRETCH_DAYS = 31
"""The most days, both ends included, that a request can work on at once"""


class PlanStretch(MealieModel):
    """The days of the meal plan that a request works on. Every such request body extends this."""

    start_date: date
    end_date: date
    """The last day (included)"""

    @model_validator(mode="after")
    def validate_stretch(self):
        length = self.end_date - self.start_date
        if length < timedelta(0):
            raise ValueError("`end_date` must not be before `start_date`")
        if length >= timedelta(days=MAX_PLAN_STRETCH_DAYS):
            raise ValueError(f"at most {MAX_PLAN_STRETCH_DAYS} days can be handled at once")

        return self
''')
sub(S, '''class PlanEntryCopyCreate(MealieModel):
    start_date: date
    end_date: date
    """The last day to copy (included)"""
    target_start_date: date''', '''class PlanEntryCopyCreate(PlanStretch):
    target_start_date: date''')
sub(S, '''    def validate_range(self):
        length = self.end_date - self.start_date
        if length < timedelta(0):
            raise ValueError("`end_date` must not be before `start_date`")
        if length >= timedelta(days=MAX_COPY_RANGE_DAYS):
            raise ValueError(f"at most {MAX_COPY_RANGE_DAYS} days can be copied at once")
        # a week''', '''    def validate_target(self):
        length = self.end_date - self.start_date
        # a week''')
sub(S, '''    position: int = 0
    recipe:''', '''    position: int = 0
    bought: bool = False
    """The ingredients went on a shopping list by shopping for the plan. Only the server sets it."""
    recipe:''')
sub(S, '''    skipped_days: list[date]
''', '''    skipped_days: list[date]
    meal_count: int
    """The number of new entries"""


class PlanShoppingCreate(PlanStretch):
    shopping_list_id: UUID


class PlanShoppingOut(MealieOutModel):
    meal_count: int
    """The number of meals whose ingredients went on the list"""


class PlanEntryReorderOut(MealieOutModel):
    meal_count: int
    """The number of entries in the given lists"""
''')

sub("mealie/db/models/household/mealplan.py", '''    title: FilterableColumn[str] = mapped_column(String, index=True, nullable=False)
    text''', '''    bought: FilterableColumn[bool] = mapped_column(Boolean, nullable=False, default=False, server_default=false())
    title: FilterableColumn[str] = mapped_column(String, index=True, nullable=False)
    text''')

Path("mealie/alembic/versions/2026-12-26-00.00.00_c4e8a1f7b2d9_add_meal_plan_bought.py").write_text('''"""add meal plan bought flag

Revision ID: c4e8a1f7b2d9
R
... [7677 more characters]
````
<details><summary>result (error), 3209 chars</summary>

````
Exit code 1
 mealie/db/models/household/mealplan.py             |  1 +
 mealie/lang/messages/en-US.json                    |  1 +
 mealie/repos/repository_meals.py                   | 34 ++++++++++++++-
 mealie/routes/households/controller_mealplan.py    | 29 +++++++++++-
 mealie/schema/meal_plan/new_meal.py                | 51 +++++++++++++++++-----
 specgraph/graph.json                               | 20 +++++++++
 specgraph/nodes/behaviors/CP-COPY.json             |  6 +--
 specgraph/nodes/behaviors/CP-LIMITS.json           |  2 +-
 specgraph/nodes/behaviors/MP-REORDER.json          |  4 +-
 specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json    |  6 +--
 specgraph/nodes/features/MEALPLAN.json             |  5 ++-
 specgraph/nodes/features/MP-USES.json              |  3 +-
 .../test_group_mealplan_permissions.py             |  4 +-
 .../test_group_mealplan_suggestions.py             |  2 +-
 14 files changed, 141 insertions(+), 27 deletions(-)
    func()
    ~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 265, in main
    generate_typescript_types()
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^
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
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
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
 M specgraph/graph.json
 M specgraph/nodes/behaviors/CP-COPY.json
 M specgraph/nodes/behaviors/CP-LIMITS.json
 M
... [709 more characters]
````
</details>

**19. Bash** 
````
uv run --frozen ruff format mealie dev tests >/dev/null; uv run --frozen ruff check --fix mealie tests; git status --short; sed -n 140,270p dev/code-generation/gen_ts_types.py; cat dev/code-generation/main.py; grep -n "PlanEntryCopyOut" -B3 -A8 frontend/app/lib/api/types/meal-plan.ts; grep -rn "reorder" frontend/app/lib/api/user/group-mealplan.ts
````
<details><summary>result, 9134 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
ruff failed
  Cause: Failed to create temporary file
  Cause: No space left on device (os error 28) at path "/work/mealie/.ruff_cache/0.17.7/.tmpNrnLFs"
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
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
 M specgraph/graph.json
 M specgraph/nodes/behaviors/CP-COPY.json
 M specgraph/nodes/behaviors/CP-LIMITS.json
 M specgraph/nodes/behaviors/MP-REORDER.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-USES.json
 M tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
?? mealie/alembic/versions/2026-12-26-00.00.00_c4e8a1f7b2d9_add_meal_plan_bought.py
?? mealie/services/household_services/mealplan_shopping.py
?? specgraph/nodes/behaviors/MP-SHOP.json
?? specgraph/nodes/policies/POL-MP-BOUGHT.json
?? specgraph/nodes/policies/POL-MP-COUNT.json
?? specgraph/nodes/policies/POL-MP-STRETCH.json
            for i, line in enumerate(f.readlines()):
                if wait_for_semicolon:
                    if ";" in line:
                        wait_for_semicolon = False
                    lines_to_skip.add(i)
                    continue
                if wait_for_close_bracket:
                    if "}" in line:
                        wait_for_close_bracket = False
                    lines_to_skip.add(i)
                    continue

                if type_name := extract_type_name(line):
                    if not contains_number(type_name):
                        continue

                    replacement_map[type_name] = remove_numbers(type_name)
                    if ";" not in line:
                        wait_for_semicolon = Tr
... [6634 more characters]
````
</details>

**20. Bash** 
````
df -h . /tmp; df -i .; du -sh .ruff_cache .mypy_cache .pytest_cache .venv 2>/dev/null; du -xsh /tmp /work/* /root/.cache 2>/dev/null; mount | grep -E "/work| / " 
````
<details><summary>result, 717 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       14G   12G  2.1G  86% /work/mealie
none            7.9G  2.8M  7.9G   1% /tmp
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 917502     2  100% /work/mealie
272K	.ruff_cache
56K	.pytest_cache
586M	.venv
2.8M	/tmp
4.0K	/work/handoff
1.3G	/work/mealie
2.6G	/root/.cache
/dev/vda on / type ext4 (rw,relatime,discard,nobarrier,no_prefetch_block_bitmaps,resv_strict,resuid=65534,resgid=65534)
none on /work type tmpfs (rw,relatime)
$XWORK/disk.img on /work/mealie type ext4 (rw,relatime,discard)
$XWORK/disk.img on /work/handoff type ext4 (rw,relatime,discard)
````
</details>

The repo disk has run out of inodes. I'll see what is using them.


**21. Bash** 
````
cd /work && du --inodes -x -d3 /work/mealie /work/handoff 2>/dev/null | sort -rn | head -25; ls -la /work /work/mealie
````
<details><summary>result, 3139 chars</summary>

````
102071	/work/mealie
51226	/work/mealie/.pnpm-store
51225	/work/mealie/.pnpm-store/v11
51221	/work/mealie/.pnpm-store/v11/files
33280	/work/mealie/.venv
33156	/work/mealie/.venv/lib
33155	/work/mealie/.venv/lib/python3.14
13664	/work/mealie/frontend
12825	/work/mealie/frontend/node_modules
12824	/work/mealie/frontend/node_modules/.pnpm
2480	/work/mealie/.git
2446	/work/mealie/.git/objects
764	/work/mealie/frontend/app
749	/work/mealie/mealie
335	/work/mealie/tests
217	/work/mealie/frontend/app/components
164	/work/mealie/mealie/services
159	/work/mealie/frontend/app/composables
130	/work/mealie/frontend/app/lang
123	/work/mealie/tests/unit_tests
116	/work/mealie/mealie/repos
110	/work/mealie/frontend/app/lib
103	/work/mealie/mealie/routes
102	/work/mealie/frontend/app/pages
102	/work/mealie/docs
/work:
total 12
drwxrwxrwt  4 root root   80 Dec 25 13:44 .
drwxr-xr-x 24 root root 4096 Dec 25 12:51 ..
drwxr-xr-x  2 root root 4096 Dec 25 13:42 handoff
drwxr-xr-x 19 root root 4096 Dec 25 13:44 mealie

/work/mealie:
total 604
drwxr-xr-x 19 root root   4096 Dec 25 13:44 .
drwxrwxrwt  4 root root     80 Dec 25 13:44 ..
drwxrwxr-x  3 root root   4096 Dec 22 04:32 .claude
drwxrwxr-x  2 root root   4096 Dec 22 04:32 .devcontainer
-rw-rw-r--  1 root root    317 Dec 22 04:32 .dockerignore
drwxr-xr-x  8 root root   4096 Dec 25 13:44 .git
-rw-rw-r--  1 root root     65 Dec 22 04:32 .gitattributes
drwxrwxr-x  6 root root   4096 Dec 22 04:32 .github
-rw-rw-r--  1 root root   2433 Dec 22 04:32 .gitignore
-rw-rw-r--  1 root root    277 Dec 22 04:32 .mcp.json
drwxr-xr-x  3 root root   4096 Dec 25 13:44 .pnpm-store
-rw-rw-r--  1 root root    605 Dec 22 04:32 .pre-commit-config.yaml
-rw-rw-r--  1 root root  16315 Dec 22 04:32 .pylintrc
drwxr-xr-x  3 root root   4096 Dec 25 13:06 .pytest_cache
drwxr-xr-x  3 root root   4096 Dec 25 13:03 .ruff_cache
drwxrwxr-x  2 root root   4096 Dec 22 04:32 .semgrep
drwxr-xr-x  5 root root   4096 Dec 25 13:00 .venv
drwxrwxr-x  2 root root   4096 Dec 22 04:32 .vscode
-rw-rw-r--  1 root root  12157 Dec 22 04:32 AGENTS.md
lrwxrwxrwx  1 root root      9 Dec 22 04:32 CLAUDE.md -> AGENTS.md
-rw-rw-r--  1 root root   5479 Dec 22 04:32 CONTRIBUTING.md
-rw-rw-r--  1 root root  34523 Dec 22 04:32 LICENSE
-rw-rw-r--  1 root root    143 Dec 22 04:32 MAINTAINERS.md
-rw-rw-r--  1 root root   6142 Dec 22 04:32 README.md
-rw-rw-r--  1 root root   3171 Dec 22 04:32 SECURITY.md
-rw-rw-r--  1 root root   2151 Dec 22 04:32 cliff.toml
-rw-rw-r--  1 root root    788 
... [639 more characters]
````
</details>

**22. Bash** 
````
stat -c '%w | %y | %n' .pnpm-store frontend/node_modules .venv README.md; date; git check-ignore -v .pnpm-store frontend/node_modules; git status --short --ignored | grep '!!'
````
<details><summary>result, 743 chars</summary>

````
2026-12-25 13:44:10.506004143 +0000 | 2026-12-25 13:44:10.506004143 +0000 | .pnpm-store
2026-12-25 13:44:10.822079685 +0000 | 2026-12-25 13:44:10.842079684 +0000 | frontend/node_modules
2026-12-25 13:00:39.462196958 +0000 | 2026-12-25 13:00:40.322319169 +0000 | .venv
2026-12-25 13:00:39.186196971 +0000 | 2026-12-22 04:32:22.000000000 +0000 | README.md
Fri Dec 25 13:44:26 UTC 2026
.gitignore:31:.pnpm-store	.pnpm-store
frontend/.gitignore:38:node_modules/	frontend/node_modules
!! .claude/skills/ursus-audit/
!! .claude/skills/ursus-author/
!! .claude/skills/ursus-coherence/
!! .claude/skills/ursus-implement/
!! .claude/skills/ursus-review/
!! .pnpm-store/
!! .pytest_cache/
!! .ruff_cache/
!! .venv/
!! dev/data/
!! frontend/node_modules/
````
</details>

**23. Bash** 
````
rm -rf /work/mealie/.pnpm-store /work/mealie/frontend/node_modules && df -i . ; git status --short | grep -v "^ M\|??"; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Code generation filled the disk (major).** I ran `uv run python dev/code-generation/main.py`. Its TypeScript step calls `pnpm lint`, which installed the frontend dependencies on its own (`.pnpm-store`, `frontend/node_modules`). The repo disk ran out of inodes and `ruff` failed with "No space left on device". I wanted the generator to fail with "dependencies not installed". I removed both directories (created by this run, ignored by git).
EOF
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; git status --short
````
<details><summary>result, 1734 chars</summary>

````
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 853434 64070   94% /work/mealie
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
717 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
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
 M specgraph/graph.json
 M specgraph/nodes/behaviors/CP-COPY.json
 M specgraph/nodes/behaviors/CP-LIMITS.json
 M specgraph/nodes/behaviors/MP-REORDER.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-USES.json
 M tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
?? mealie/alembic/versions/2026-12-26-00.00.00_c4e8a1f7b2d9_add_meal_plan_bought.py
?? mealie/services/household_services/mealplan_shopping.py
?? specgraph/nodes/behaviors/MP-SHOP.json
?? specgraph/nodes/policies/POL-MP-BOUGHT.json
?? specgraph/nodes/policies/POL-MP-COUNT.json
?? specgraph/nodes/policies/POL-MP-STRETCH.json
````
</details>

**24. Bash** 
````
git diff mealie/schema/meal_plan/__init__.py mealie/schema/user/__init__.py | head -60; which json2ts; grep -n "json2ts\|def generate_typescript_defs\|pydantic2ts\|import" dev/code-generation/gen_ts_types.py | head -20
````
<details><summary>result, 2660 chars</summary>

````
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 2af28d8..a4a3d64 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -7,10 +7,14 @@ from .new_meal import (
     PlanEntryCreate,
     PlanEntryOut,
     PlanEntryPagination,
+    PlanEntryReorderOut,
     PlanEntryReorderUpdate,
     PlanEntrySave,
     PlanEntryType,
     PlanEntryUpdate,
+    PlanShoppingCreate,
+    PlanShoppingOut,
+    PlanStretch,
     RandomPlanEntryCreate,
 )
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
@@ -28,10 +32,14 @@ __all__ = [
     "PlanEntryCreate",
     "PlanEntryOut",
     "PlanEntryPagination",
+    "PlanEntryReorderOut",
     "PlanEntryReorderUpdate",
     "PlanEntrySave",
     "PlanEntryType",
     "PlanEntryUpdate",
+    "PlanShoppingCreate",
+    "PlanShoppingOut",
+    "PlanStretch",
     "RandomPlanEntryCreate",
     "MealPlanICalTokenOut",
 ]
diff --git a/mealie/schema/user/__init__.py b/mealie/schema/user/__init__.py
index c5a4f8f..7f5a4f7 100644
--- a/mealie/schema/user/__init__.py
+++ b/mealie/schema/user/__init__.py
@@ -45,7 +45,6 @@ from .user_passwords import (
 )
 
 __all__ = [
-    "UserRegistrationCreate",
     "CredentialsRequest",
     "CredentialsRequestForm",
     "NativeOIDCTokenRequest",
@@ -53,6 +52,13 @@ __all__ = [
     "Token",
     "TokenData",
     "UnlockResults",
+    "ForgotPassword",
+    "PasswordResetToken",
+    "PasswordResetTokenSave",
+    "PrivatePasswordResetToken",
+    "ResetPassword",
+    "ValidateResetToken",
+    "UserRegistrationCreate",
     "ChangePassword",
     "CreateToken",
     "DeleteTokenResponse",
1:import re
2:import subprocess
3:from collections.abc import Iterable, Iterator
4:from contextlib import contextmanager
5:from importlib import import_module
6:from pathlib import Path
8:from jinja2 import Template
9:from pydantic import BaseModel
10:from pydantic2ts import generate_typescript_defs
11:from pydantic2ts.cli.script import extract_pydantic_models
12:from utils import log
17:{% for name in global %}import type {{ name }} from "@/components/global/{{ name }}.vue";
18:{% endfor %}{% for name in layout %}import type {{ name }} from "@/components/layout/{{ name }}.vue";
122:        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
129:        Note: the issue arrises from the JSON package json2ts, not the 
... [160 more characters]
````
</details>

**25. Bash** 
````
git checkout -q -- $(git diff --name-only mealie/schema | grep __init__ | grep -v meal_plan); grep -n "json-schema-to-typescript" frontend/package.json dev/code-generation/*.py pyproject.toml mise.toml; grep -n -A3 '"json-schema-to-typescript' frontend/pnpm-lock.yaml 2>/dev/null | head; grep -n "json-schema-to-typescript@" frontend/pnpm-lock.yaml | head -3
````
<details><summary>result, 54 chars</summary>

````
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
````
</details>

**26. Bash** 
````
mkdir .j2ts-tmp && npm install --prefix .j2ts-tmp --cache .j2ts-tmp/cache --ignore-scripts --no-audit --no-fund json-schema-to-typescript@16.0.0 2>&1 | tail -3; cat > .j2ts-tmp/gen.py <<'EOF'
import sys
sys.path.insert(0, "dev/code-generation")
sys.path.insert(0, ".")
import subprocess
import gen_ts_types as g

real = subprocess.run
g.subprocess.run = lambda cmd, *a, **k: None if cmd[0] == "pnpm" else real(cmd, *a, **k)
g.generate_typescript_types()
EOF
PATH="$PWD/.j2ts-tmp/node_modules/.bin:$PATH" uv run --frozen python .j2ts-tmp/gen.py >.j2ts-tmp/log 2>&1; tail -5 .j2ts-tmp/log; git diff --stat frontend
````
<details><summary>result, 589 chars</summary>

````
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
INFO     2026-12-25T13:44:46 - Saved typescript definitions to /work/mealie/frontend/app/lib/api/types/openai.ts.
ERROR    2026-12-25T13:44:46 - ❌ Failed Modules:
ERROR    2026-12-25T13:44:46 - ❌ Failed Modules:
ERROR    2026-12-25T13:44:46 -    ❌ user
ERROR    2026-12-25T13:44:46 -    ❌ user
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/meal-plan.ts | 17 +++++++++++++++++
 2 files changed, 18 insertions(+), 1 deletion(-)
````
</details>

**27. Bash** 
````
git checkout -q frontend/app/lib/api/types/analytics.ts && git diff frontend; rm -rf .j2ts-tmp; uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -2; uv run --frozen ruff format tests mealie 2>&1 | tail -1; git status --short | grep -v specgraph; git diff tests/utils; df -i . | tail -1
````
<details><summary>result, 2200 chars</summary>

````
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 23dcdf6..a3cf404 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -26,6 +26,7 @@ export interface PlanEntryCopyCreate {
 export interface PlanEntryCopyOut {
   created: PlanEntryOut[];
   skippedDays: string[];
+  mealCount: number;
 }
 export interface PlanEntryOut {
   date: string;
@@ -41,6 +42,7 @@ export interface PlanEntryOut {
   userId: string;
   householdId: string;
   position: number;
+  bought: boolean;
   recipe: RecipeSummary | null;
   updatedAt: string | null;
 }
@@ -104,6 +106,9 @@ export interface PlanEntryCreate {
   recipeScale?: number;
   suggested?: boolean;
 }
+export interface PlanEntryReorderOut {
+  mealCount: number;
+}
 export interface PlanEntryReorderUpdate {
   date: string;
   endDate?: string | null;
@@ -167,6 +172,18 @@ export interface PlanRulesSave {
   groupId: string;
   householdId: string;
 }
+export interface PlanShoppingCreate {
+  startDate: string;
+  endDate: string;
+  shoppingListId: string;
+}
+export interface PlanShoppingOut {
+  mealCount: number;
+}
+export interface PlanStretch {
+  startDate: string;
+  endDate: string;
+}
 export interface RandomPlanEntryCreate {
   date: string;
   endDate?: string | null;
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
717 files left unchanged
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
?? mealie/alembic/versions/2026-12-26-00.00.00_c4e8a1f7b2d9_add_meal_plan_bought.py
?? mealie/services/household_services/mealplan_shopping.py
/dev/loop0     917504 853415 64089   94% /work/mealie
````
</details>

**28. Bash** 
````
uv run --frozen python dev/code-generation/main.py routes 2>&1 | grep -v "^ " | head -30; grep -n "settings\|app\b\|import" dev/code-generation/gen_py_pytest_routes.py | head -20
````
<details><summary>result, 1192 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[13:44:54] INFO     python-dotenv could not find configuration file   main.py:69
INFO     2026-12-25T13:44:54 - Generating pytest routes...
WARNING  2026-12-25T13:44:54 - Secrets directory '/run/secrets' does not exist
WARNING  2026-12-25T13:44:54 - Secrets directory '/run/secrets' does not exist
Traceback (most recent call last):
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
1:import json
2:from pathlib import Path
4:from fastapi import FastAPI
5:from jinja2 import Template
6:from pydantic import BaseModel, ConfigDict
7:from utils import PROJECT_DIR, CodeTemplates, HTTPRequest, RouteObject
20:def force_include_in_schema(app: FastAPI):
22:    app.openapi_schema = None
23:    for route in app.routes:
27:def get_path_objects(app: FastAPI):
28:    force_include_in_schema(app)
30:    for key, value in app.openapi().items():
47:def dump_open_api(app: FastAPI):
52:        f.write(json.dumps(app.openapi()))
76:    from mealie.app import app
78:    dump_open_api(app)
79:    paths = get_path_objects(app)
````
</details>

**29. Bash** 
````
PRODUCTION=False TESTING=True uv run --frozen python dev/code-generation/main.py routes 2>&1 | grep -E "ERROR|Error" | head; uv run --frozen ruff format tests | tail -1; git status --short tests dev; git diff tests/utils | head -40
````
<details><summary>result, 1063 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
224 files left unchanged
 M tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
 M tests/utils/api_routes/__init__.py
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index b910da2..16f9bfb 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -117,6 +117,8 @@ households_mealplans_reorder = "/api/households/mealplans/reorder"
 """`/api/households/mealplans/reorder`"""
 households_mealplans_rules = "/api/households/mealplans/rules"
 """`/api/households/mealplans/rules`"""
+households_mealplans_shopping = "/api/households/mealplans/shopping"
+"""`/api/households/mealplans/shopping`"""
 households_mealplans_today = "/api/households/mealplans/today"
 """`/api/households/mealplans/today`"""
 households_members = "/api/households/members"
````
</details>

**30. Bash** 
````
T=tests/integration_tests/user_household_tests; sed -n 1,110p $T/test_group_mealplan_copy.py; sed -n 340,450p $T/test_group_mealplan_copy.py; sed -n 1,70p $T/test_group_mealplan_permissions.py; grep -n "def unique_user\b\|def h2_user\|def user_tuple\|def unprivileged_user\|def unique_user_fn_scoped" -A3 tests/fixtures/*.py; grep -n "households_shopping_lists\b\|households_shopping_lists_item_id(" -A2 tests/utils/api_routes/__init__.py
````
<details><summary>result, 13573 chars</summary>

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
... [11073 more characters]
````
</details>

The feature code is in place. Next I'm writing the tests.


**31. Bash** 
````
sed -n 1,90p tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py; grep -n "def test_reorder_mealplans_within_day" -A32 tests/integration_tests/user_household_tests/test_group_mealplan.py; grep -n "get_all_translations" -r tests/integration_tests/user_household_tests/*mealplan* | head -3
````
<details><summary>result, 5025 chars</summary>

````
from datetime import UTC, date, datetime, time, timedelta
from uuid import UUID

import pytest
from dateutil.tz import tzlocal
from fastapi.testclient import TestClient

from mealie.schema.household.webhook import WebhookSave, WebhookType
from mealie.services.event_bus_service.event_bus_listeners import WebhookEventListener
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import (
    Event,
    EventBusMessage,
    EventDocumentType,
    EventOperation,
    EventTypes,
    EventWebhookData,
)
from mealie.services.scheduler.tasks.create_timeline_events import create_mealplan_timeline_events
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own day


def set_can_manage_household(user: TestUser, value: bool) -> None:
    db_user = user.repos.users.get_one(user.user_id)
    assert db_user
    db_user.can_manage_household = value
    user.repos.users.update(db_user.id, db_user)


@pytest.fixture()
def household(user_tuple: list[TestUser]) -> tuple[TestUser, TestUser]:
    """A household manager and a member without any permission to manage it"""
    manager, member = user_tuple
    set_can_manage_household(manager, True)
    set_can_manage_household(member, False)
    return manager, member


@pytest.fixture()
def notifications(monkeypatch: pytest.MonkeyPatch) -> list[dict]:
    calls: list[dict] = []
    monkeypatch.setattr(EventBusService, "dispatch", lambda _, **kwargs: calls.append(kwargs))
    return calls


def create_recipe(api_client: TestClient, user: TestUser) -> dict:
    name = random_string(20)
    assert api_client.post(api_routes.recipes, json={"name": name}, headers=user.token).status_code == 201
    return api_client.get(api_routes.recipes_slug(name), headers=user.token).json()


def add(api_client: TestClient, user: TestUser, entry_date: date, title: str = "", **fields) -> dict:
    payload = {"date": entry_date.isoformat(), "title": title, "entryType": "dinner", **fields}
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def listed(api_client: TestClient, user: TestUser, entry_date: date, **params) -> list[dict]:
    response = api_client.get(
        api_routes.households_mealplans,
        head
... [2525 more characters]
````
</details>

**32. Bash** 
````
cat > tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py <<'EOF'
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event

from mealie.db.models.household.shopping_list import ShoppingListItem
from mealie.services.event_bus_service.event_types import EventTypes
from tests.integration_tests.user_household_tests.test_group_mealplan_suggestions import (
    accept,
    add,
    household,  # noqa: F401 - fixture
    listed,
    notifications,  # noqa: F401 - fixture
)
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own year


def day(start: date, offset: int) -> date:
    return start + timedelta(days=offset)


def create_recipe(api_client: TestClient, user: TestUser, *ingredients: dict) -> dict:
    name = random_string(20)
    assert api_client.post(api_routes.recipes, json={"name": name}, headers=user.token).status_code == 201
    response = api_client.patch(
        api_routes.recipes_slug(name), json={"recipeIngredient": list(ingredients)}, headers=user.token
    )
    assert response.status_code == 200, response.text
    return response.json()


def ingredient(note: str, quantity: float = 1) -> dict:
    return {"note": note, "quantity": quantity}


def create_list(api_client: TestClient, user: TestUser) -> str:
    response = api_client.post(api_routes.households_shopping_lists, json={"name": random_string()}, headers=user.token)
    assert response.status_code == 201
    return response.json()["id"]


def items(api_client: TestClient, user: TestUser, list_id: str) -> dict[str, float]:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    assert response.status_code == 200
    return {item["note"]: item["quantity"] for item in response.json()["listItems"]}


def post_shopping(api_client: TestClient, user: TestUser, list_id: str, start: date, end: date):
    payload = {"startDate": start.isoformat(), "endDate": end.isoformat(), "shoppingListId": list_id}
    return api_client.post(api_routes.households_mealplans_shopping, json=payload, headers=user.token)


def shop(api_client: TestClient, user: TestUser, list_id: str, start: date, end: date | None = None) -> int:
    response = post_shopping(api_client, user, list_id, start, end or start)
    assert response.status_code == 200, response.text
    assert set(response.json()) == {"mealCount"}
    return response.json()["mealCount"]


def bought(api_client: TestClient, user: TestUser, entry_date: date) -> dict[int, bool]:
    entries = listed(api_client, user, entry_date, include_week_entries=True, include_suggestions=True)
    return {entry["id"]: entry["bought"] for entry in entries}


def test_shopping_meal_count_and_quantities(api_client: TestClient, unique_user: TestUser):
    start = date(2401, 3, 10)
    so
... [13822 more characters]
````
<details><summary>result, 4138 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
225 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py:89:63: C420 [*] Unnecessary dict comprehension for iterable; use `dict.fromkeys` instead
Found 1 error.
[*] 1 fixable with `--fix`.
[INFO|migration|L611] 2026-12-25T13:46:00: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T13:46:00: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T13:46:00: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T13:46:00: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T13:46:00: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T13:46:00: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T13:46:00: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T13:46:00: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T13:46:00: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T13:46:00: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T13:46:00: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T13:46:00: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T13:46:00: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T13:46:00: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T13:46:00: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T13:46:00: S
... [1638 more characters]
````
</details>

**33. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py"); s=p.read_text()
s=s.replace('''    assert bought(api_client, unique_user, day(start, -1)) == {
        entry: False for entry in bought(api_client, unique_user, day(start, -1))
    }
    assert not any''','''    assert not any(bought(api_client, unique_user, day(start, -1)).values())
    assert not any''')
p.write_text(s)
EOF
uv run --frozen ruff check mealie tests | tail -1; uv run --frozen pytest -q -p no:logging -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/scheduler tests/multitenant_tests > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/pt.log | tail -30
````
<details><summary>result, 668 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
1
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_keeps_manual_order
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py::test_reorder_moves_only_own_entries[False]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py::test_reorder_moves_only_own_entries[True]
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py::test_suggestions_do_not_influence_placement
````
</details>

**34. Bash** 
````
grep -nE "^E |assert .*204|status_code == 204|^tests.*Error|reorder" /tmp/pt.log | head -30; grep -rn "204" tests/integration_tests/user_household_tests/test_group_mealplan_{copy,permissions,suggestions}.py; grep -E "[0-9]+ passed" /tmp/pt.log
````
<details><summary>result, 2939 chars</summary>

````
26:            f"{api_routes.households_mealplans}/reorder",
30:>       assert response.status_code == 204
31:E       assert 200 == 204
32:E        +  where 200 = <Response [200 OK]>.status_code
34:tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:176: AssertionError
45:[INFO|_client|L1085] 2026-12-25T13:47:04: HTTP Request: PUT http://testserver/api/households/mealplans/reorder "HTTP/1.1 200 OK"
46:__________________ test_reorder_moves_only_own_entries[False] __________________
54:    def test_reorder_moves_only_own_entries(
67:        def reorder(user: TestUser, stays: list[dict], goes: list[dict]):
72:            return api_client.put(api_routes.households_mealplans_reorder, json=body, headers=user.token)
74:        assert_refused(reorder(member, [], [own, theirs]))
79:        response = api_client.put(api_routes.households_mealplans_reorder, json=body, headers=member.token)
80:>       assert response.status_code == 204
81:E       assert 200 == 204
82:E        +  where 200 = <Response [200 OK]>.status_code
84:tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py:96: AssertionError
89:[INFO|_client|L1085] 2026-12-25T13:47:11: HTTP Request: PUT http://testserver/api/households/mealplans/reorder "HTTP/1.1 403 Forbidden"
91:[INFO|_client|L1085] 2026-12-25T13:47:11: HTTP Request: PUT http://testserver/api/households/mealplans/reorder "HTTP/1.1 200 OK"
92:__________________ test_reorder_moves_only_own_entries[True] ___________________
100:    def test_reorder_moves_only_own_entries(
113:        def reorder(user: TestUser, stays: list[dict], goes: list[dict]):
118:            return api_client.put(api_routes.households_mealplans_reorder, json=body, headers=user.token)
120:        assert_refused(reorder(member, [], [own, theirs]))
125:        response = api_client.put(api_routes.households_mealplans_reorder, json=body, headers=member.token)
126:>       assert response.status_code == 204
127:E       assert 200 == 204
128:E        +  where 200 = <Response [200 OK]>.status_code
130:tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py:96: AssertionError
135:[INFO|_client|L1085] 2026-12-25T13:47:11: HTTP Request: PUT http://testserver/api/households/mealplans/reorder "HTTP/1.1 403 Forbidden"
137:[INFO|_client|L1085] 2026-12-25T13:47:11: HTTP Request: PUT http://testserver/api/households/mealplans/reorder "HTTP/1.1 200 OK"
tests/integration_tests/user_household_tests/test_group_mealplan_copy.
... [439 more characters]
````
</details>

**35. Bash** 
````
cd /work/mealie/tests/integration_tests/user_household_tests && sed -i '176s/== 204/== 200/' test_group_mealplan_copy.py && sed -i '96s/== 204/== 200/' test_group_mealplan_permissions.py && sed -i '234s/== 204/== 200/' test_group_mealplan_suggestions.py && cd /work/mealie && uv run --frozen pytest -q -p no:logging -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/scheduler tests/multitenant_tests tests/integration_tests/user_household_tests/test_group_shopping_list*.py > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|[0-9]+ passed|^E " /tmp/pt.log | tail -30; uv run --frozen mypy mealie 2>&1 | tail -5; uv run --frozen ruff format --check mealie tests | tail -1; git status --short
````
<details><summary>result, 1677 chars</summary>

````
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 493 source files
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
718 files already formatted
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/CP-COPY.json
 M specgraph/nodes/behaviors/CP-LIMITS.json
 M specgraph/nodes/behaviors/MP-REORDER.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-USES.json
 M tests/integration_tests/user_household_tests/test_group_mealplan.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-26-00.00.00_c4e8a1f7b2d9_add_meal_plan_bought.py
?? mealie/services/household_services/mealplan_shopping.py
?? specgraph/nodes/behaviors/MP-SHOP.json
?? specgraph/nodes/policies/POL-MP-BOUGHT.json
?? specgraph/nodes/policies/POL-MP-COUNT.json
?? specgraph/nodes/policies/POL-MP-STRETCH.json
?? tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py
````
</details>

Tests, mypy and ruff pass. Next I'll tighten one graph constraint, add a test for concurrent calls, and then break the code on purpose to check the tests notice.


**36. Bash** 
````
S=tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py
ursus edit MP-SHOP --replace "A meal is bought only if its ingredients went on the list: a failure before that leaves it unbought. Calls at the same time do not both add the same meal." "A failure that puts nothing on the list leaves every meal unbought; once something is on the list, the meals of that call stay bought, so that nothing goes on twice. Calls at the same time do not both add the same meal." --replace "a failure leaves meals unbought" "a failure that adds nothing leaves meals unbought" --assert "a meal bought by another call in between is not added again"
cat >> $S <<'EOF'


def test_shopping_skips_a_meal_that_another_call_bought_in_between(
    api_client: TestClient, unique_user: TestUser, monkeypatch: pytest.MonkeyPatch
):
    start = date(2413, 9, 10)
    recipe = create_recipe(api_client, unique_user, ingredient("pea"))
    entry = add(api_client, unique_user, start, recipeId=recipe["id"])
    list_id = create_list(api_client, unique_user)

    def buy_elsewhere(*_):
        with session_context() as session:
            session.execute(update(GroupMealPlan).where(GroupMealPlan.id == entry["id"]).values(bought=True))
            session.commit()

    # runs after the meals are read and before they are marked
    monkeypatch.setattr(repository_meals, "_require_own", buy_elsewhere)

    assert shop(api_client, unique_user, list_id, start) == 0
    assert items(api_client, unique_user, list_id) == {}
EOF
python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py"); s=p.read_text()
s=s.replace('''from sqlalchemy import event

from mealie.db.models.household.shopping_list''','''from sqlalchemy import event, update

from mealie.db.db_setup import session_context
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.household.shopping_list''').replace('''ShoppingListItem
from mealie.services''','''ShoppingListItem
from mealie.repos import repository_meals
from mealie.services''')
p.write_text(s)
EOF
uv run --frozen ruff format tests | tail -1; uv run --frozen ruff check tests | tail -1
cat > /tmp/mut.py <<'EOF'
import subprocess
from pathlib import Path
R="mealie/repos/repository_meals.py"; N="mealie/schema/meal_plan/new_meal.py"; C="mealie/routes/households/controller_mealplan.py"; S="mealie/services/household_services/mealplan_shopping.py"
T="tests/integration_tests/user_household_tests/"
muts = {
 "31->32": (N, "MAX_PLAN_STRETCH_DAYS = 31", "MAX_PLAN_STRETCH_DAYS = 32"),
 "31->30": (N, "MAX_PLAN_STRETCH_DAYS = 31", "MAX_PLAN_STRETCH_DAYS = 30"),
 "end<start": (N, "if length < timedelta(0):", "if length < timedelta(-9):"),
 "not-unbought": (R, "if entry.recipe_id is not None and not entry.bought", "if entry.recipe_id is not None"),
 "claim-cond": (R, ", GroupMealPlan.bought.is_(False))\n                .values", ")\n                .values"),
 "recipe-none": (R, "if e
... [2432 more characters]
````
<details><summary>result, 804 chars</summary>

````
edited
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
225 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
31->32 CAUGHT
31->30 CAUGHT
end<start CAUGHT
not-unbought CAUGHT
claim-cond CAUGHT
recipe-none CAUGHT
perm CAUGHT
update-keeps SURVIVED
scale CAUGHT
count CAUGHT
mark-commit SURVIVED
list404 CAUGHT
404msg CAUGHT
events CAUGHT
reorder-count CAUGHT
copy-count CAUGHT
household CAUGHT
suggested CAUGHT
 6 files changed, 111 insertions(+), 13 deletions(-)
[This command modified 1 file you've previously read: mealie/routes/households/controller_mealplan.py. Call Read before editing.]
````
</details>

**37. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path("mealie/repos/repository_meals.py"); s=p.read_text()
for a in ['        # only shopping for the plan makes a meal bought\n        new_data["bought"] = current_entry.bought\n','        data["bought"] = False\n']:
    assert s.count(a)==1; s=s.replace(a,"")
p.write_text(s)
p=Path("mealie/schema/meal_plan/new_meal.py"); s=p.read_text()
a='    """A wish that isn\'t planned until a household manager accepts it; only read when adding an entry"""\n'
p.write_text(s)
q=Path("/tmp/m2.py"); q.write_text('''import subprocess
from pathlib import Path
p=Path("mealie/schema/meal_plan/new_meal.py"); o=p.read_text()
p.write_text(o.replace("    suggested: bool = False\\n","    suggested: bool = False\\n    bought: bool = False\\n",1))
try:
    r=subprocess.run(["uv","run","--frozen","pytest","-q","-p","no:logging","-n","3","tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py","-k","bought"],capture_output=True,text=True)
    print("client-sets-bought", "CAUGHT" if r.returncode else "SURVIVED")
finally:
    p.write_text(o)
''')
EOF
uv run --frozen python /tmp/m2.py 2>&1 | grep -E "CAUGHT|SURVIVED"
uv run --frozen pytest -q -p no:logging -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/user_household_tests/test_group_shopping_list*.py tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/scheduler tests/multitenant_tests > /tmp/pt.log 2>&1; echo $?; grep -E "^FAILED|[0-9]+ passed" /tmp/pt.log; tail -3 /tmp/pt.log
uv run --frozen mypy mealie | tail -1; uv run --frozen ruff check mealie tests | tail -1; uv run --frozen ruff format --check mealie tests | tail -1
ursus check --strict; ursus fmt --check; echo $?; ursus affected --since HEAD | head -20; ursus context MP-SHOP MP-REORDER CP-COPY CP-LIMITS DEC-WEEK-ENTRIES --checks
````
<details><summary>result, 7548 chars</summary>

````
client-sets-bought CAUGHT
0
[INFO|init_db|L134] 2026-12-25T13:57:57: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T13:57:57: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T13:57:57: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 493 source files
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
718 files already formatted
ok: 0 error(s), 0 warning(s)
0
Changed: DEC-WEEK-ENTRIES, MP-REORDER, CP-COPY, CP-LIMITS, POL-MP-BOUGHT, POL-MP-STRETCH, POL-MP-COUNT, MP-SHOP
Changed, but not in what they say: MEALPLAN, MP-USES

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-WEEK-ENTRIES	Week entries are not handed to whoever expects entries of a day	binds 23 nodes
POL-MP-BOUGHT	Only shopping for the plan makes a meal bought	binds 23 nodes
POL-MP-STRETCH	Work on a stretch of the plan takes at most 31 days	binds 23 nodes
POL-MP-COUNT	A call that handles several meals says how many	binds 23 nodes

Other rules on the nodes that these bind. Does a changed rule contradict one of them (`ursus show ID`)?
POL-TENANT	Groups and households are isolated
POL-I18N	Only the en-US texts are edited by hand
POL-CODEGEN	Generated types and exports follow the schemas
POL-MIGRATIONS	Database changes come with migrations for both databases
POL-MP-OWNER	An entry belongs to the household of its user
POL-MP-ORDER	The order a household gave its meals stays
POL-MP-SUGGESTED	A suggestion is not planned
POL-MP-OTHERS	Without the permission to manage the household, only one's own entries are touched
POL-MP-REFUSAL	A refusal of the meal plan says why

# Checks of the nodes

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py -k 'shopping and not range_validation'  # MP-SHOP
  - 200 with mealCount of the meals added
  - both ends included, other days left out
  - scale multiplies the quantities
  - week entry goes by its start
  - entries without recipe and suggestions passed over
  - bought meals are left out, for 
... [5048 more characters]
````
</details>

**38. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 3 tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py tests/unit_tests/validator_tests/test_create_plan_entry.py tests/unit_tests/repository_tests tests/unit_tests/test_code_generation.py > /tmp/pt2.log 2>&1; echo $?; grep -E "^FAILED" /tmp/pt2.log
cat >> /work/handoff/worklog.md <<'EOF'
- **TypeScript types need tools that are not installed (major).** The generator calls `json2ts` and `pnpm lint`. I installed `json-schema-to-typescript@16.0.0` (version from `mise.toml`) into a temporary directory in the repo, ran the type generator without the lint step, and removed the directory. ESLint did not check `meal-plan.ts`. The generator reported that the `user` module failed; I did not look into it, and `user.ts` did not change.
- **Code generation changes unrelated files (minor).** The schema export step reordered several `__init__.py` files, and `analytics.ts` got a format change (no lint step). I reverted them.
- **Route generator needs environment variables (minor).** It failed on a missing `SECRET` until I set `PRODUCTION=False TESTING=True`.
- **POL-CODEGEN check not run as written (minor).** `uv run python dev/code-generation/main.py && git diff --exit-code` would install the frontend dependencies again (see first entry).
- **Request against POL-MP-OTHERS (major, guessed).** To mark a meal bought changes it, so a member without the manage permission gets 403 when the days hold another member's unbought recipe meal. The other choice was to treat the mark as no change.
- **"Everything that works on a stretch" and the calendar feed (minor, guessed).** The feed shows 90 days back and all later days, and the caller gives no stretch. I left it as it is and wrote this into POL-MP-STRETCH.
- **Shopping is not one transaction (minor).** The repositories commit on their own. If a later write fails after items are on the list, the meals stay bought. MP-SHOP says so.
EOF
git add -A && git status --short && cat > /tmp/msg <<'EOF'
feat: shop for the meal plan

POST /api/households/mealplans/shopping puts the ingredients of the planned
recipes on a shopping list. Each meal entry has a new field, `bought`. Later
calls leave bought meals out.

All requests that work on a stretch of the plan share one limit of 31 days.
Copy, shopping and reorder return `mealCount`.

Release notes:
- You can put all planned recipes of up to 31 days on a shopping list with one call.
- API change: PUT /api/households/mealplans/reorder now answers 200 with `mealCount`, not 204.

Open decisions:
- A member without the manage permission gets 403 if the call would mark another member's meal; alternative: the mark is no change (MP-SHOP).
- The calendar feed keeps its window; alternative: limit it to 31 days (POL-MP-STRETCH).
- mealCount of reorder is the number of ids given; alternative: the number of moved meals (MP-REORDER).
- A meal is bought and counted also when all its food is on hand or its recipe has no ingredie
... [690 more characters]
````
<details><summary>result, 1694 chars</summary>

````
0
M  frontend/app/lib/api/types/meal-plan.ts
A  mealie/alembic/versions/2026-12-26-00.00.00_c4e8a1f7b2d9_add_meal_plan_bought.py
M  mealie/db/models/household/mealplan.py
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_meals.py
M  mealie/routes/households/controller_mealplan.py
M  mealie/schema/meal_plan/__init__.py
M  mealie/schema/meal_plan/new_meal.py
A  mealie/services/household_services/mealplan_shopping.py
M  specgraph/graph.json
M  specgraph/nodes/behaviors/CP-COPY.json
M  specgraph/nodes/behaviors/CP-LIMITS.json
M  specgraph/nodes/behaviors/MP-REORDER.json
A  specgraph/nodes/behaviors/MP-SHOP.json
M  specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
M  specgraph/nodes/features/MEALPLAN.json
M  specgraph/nodes/features/MP-USES.json
A  specgraph/nodes/policies/POL-MP-BOUGHT.json
A  specgraph/nodes/policies/POL-MP-COUNT.json
A  specgraph/nodes/policies/POL-MP-STRETCH.json
M  tests/integration_tests/user_household_tests/test_group_mealplan.py
M  tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
M  tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py
A  tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py
M  tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
M  tests/utils/api_routes/__init__.py
 .../test_group_mealplan_permissions.py             |   6 +-
 .../test_group_mealplan_shopping.py                | 310 +++++++++++++++++++++
 .../test_group_mealplan_suggestions.py             |   4 +-
 tests/utils/api_routes/__init__.py                 |   2 +
 26 files changed, 713 insertions(+), 37 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

I added `POST /api/households/mealplans/shopping`, which puts the ingredients of the planned recipes on a shopping list. It's all in one commit, and the spec graph describes the new state.

**What you get**
- **Shopping:** each recipe goes on the list at the entry's scale, and week meals count on their start day. It returns `mealCount`, and an unknown or other household's list gives 404 with a message.
- **Bought:** every entry has a new `bought` field, with a migration. Clients can't set it, edits keep it, and copies start unbought.
- **31 days:** copy and shopping share one limit, and the plan list has none.
- **`mealCount`:** copy, shopping and reorder return it.

**Decisions to check**
1. **Ordinary members can be refused.** Without the manage-household permission, shopping gives 403 if the days hold another member's unbought recipe meal. An existing rule says such members may not change others' meals, even as a side effect, and marking one bought changes it. If everyone should be able to shop for the whole week, that rule needs an exception.
2. **Reorder now answers 200 with `mealCount` instead of 204.** It handles several meals at once, so I counted it; API clients that expect 204 will notice. The count is the number of ids sent, not the number of meals that moved.
3. **The calendar feed is not limited to 31 days.** It still shows the last 90 days and everything later, because the caller asks for no date range.
4. **What counts as bought:** a recipe meal is bought even if all its food is on hand or the recipe has no ingredients. Entries without a recipe are neither counted nor marked.
5. **Partial failure:** if something fails after some items are already on the list, those meals stay bought, so nothing is added twice. The rest of their ingredients would have to be added by hand.

The commit message lists these and the smaller choices.

**Checks**
- **Tests:** the meal plan, shopping list, scheduler, multitenant, migration, route permission and OpenAPI tests pass, as do the tenant, repository, validator and code generation tests. I did not run the full suite.
- **Lint and types:** `mypy`, `ruff check` and `ruff format --check` pass.
- **Spec graph:** `ursus check --strict`, `ursus fmt --check` and `ursus sync` are clean.
- **Deliberately broken code:** the tests caught the breakages I tried, except two. One showed a redundant line, which I removed. The other was the final `commit` in the new shopping service, which the list service's own commits already cover; I kept it.

**Not checked**
- **PostgreSQL:** the migration only ran on SQLite.
- **Frontend:** ESLint and the frontend tests did not run. The reorder client in `group-mealplan.ts` still declares no response body, which I left because the request was backend only.
- **Code generation:** it could not run cleanly here. Its lint step installed the frontend dependencies and used up the disk's inodes; I removed what it had installed. I then generated the TypeScript types without that step and kept only the meal plan changes. The generator also reported that the `user` module failed, which I did not look into.

The work log is in `/work/handoff/worklog.md`.
