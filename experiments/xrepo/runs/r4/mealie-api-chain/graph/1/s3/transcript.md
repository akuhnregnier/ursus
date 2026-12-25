# 1 / s3


**1. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls specgraph specgraph/nodes | head -80; git log --oneline | head -5; git status --short; ls /opt/ursus/docs; mkdir -p /work/handoff
````
<details><summary>result, 16477 chars</summary>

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
... [13977 more characters]
````
</details>

**2. Bash** 
````
ursus context --outline
````
<details><summary>result, 8058 chars</summary>

````
# Nodes

MEALIE [feature]: Mealie
  MEALPLAN [feature]: Meal plan
    DOM-ENTRY [domain]: Meal plan entry: a meal on a day or in a week
    MP-COPY [feature]: Copy a stretch of the plan
      CP-APPEND [behavior]: Copy mode append (default) puts copies after what is there
      CP-ATOMIC [behavior]: A copy is all or nothing, of the plan as it was
      CP-COPY [behavior]: Copying moves every entry by the same number of days
      CP-LIMITS [behavior]: A copy that cannot be made is refused
      CP-NOTIFY [behavior]: A whole copy sends one notification
      CP-REPLACE [behavior]: Copy mode replace clears the target days first
      CP-SKIP [behavior]: Copy mode skip leaves days with entries alone
    MP-ENTRIES [feature]: Planned entries
      MP-CREATE [behavior]: Adding an entry places it by meal type
      MP-DELETE [behavior]: Removing an entry
      MP-LIST [behavior]: Listing the plan
      MP-REORDER [behavior]: Reordering days and weeks
      MP-TODAY [behavior]: Today's meals
      MP-UPDATE [behavior]: Changing an entry; moving it places it anew
    MP-RANDOM [feature]: Random meals and plan rules
      RU-MANAGE [behavior]: A household keeps plan rules
      RU-RANDOM [behavior]: A random meal obeys the matching rules
    MP-SHOP [feature]: Shopping for the plan
      SH-SHOP [behavior]: Shopping puts the planned recipes on a shopping list
    MP-SUGGEST [feature]: Suggested meals
      SG-ACCEPT [behavior]: Accepting a suggestion
      SG-SUGGEST [behavior]: Suggesting a meal
    MP-USES [feature]: What acts on the plan
      MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries
      MP-HISTORY [behavior]: Planned recipes enter the recipe history
      MP-ICAL [behavior]: The calendar feed shows the plan
      MP-ICAL-TOKEN [behavior]: The feed is off until a household manager enables it
      MP-WEBHOOK [behavior]: Webhooks send the planned meals
    POL-MP-BOUGHT [policy]: Nothing of the plan is bought twice
    POL-MP-COUNT [policy]: A call on several meals says how many
    POL-MP-REFUSAL [policy]: A refusal about the meal plan says why
    POL-MP-STRETCH [policy]: A stretch of the plan is at most 31 days
    POL-MP-SUGGESTION [policy]: A suggestion is not planned

# Rules that bind them

## POL-TENANT [policy, hard]: Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within
... [5558 more characters]
````
</details>

**3. Bash** 
````
ursus context DOM-ENTRY CP-APPEND CP-ATOMIC CP-COPY CP-LIMITS CP-NOTIFY CP-REPLACE CP-SKIP MP-CREATE MP-DELETE MP-LIST MP-REORDER MP-UPDATE SG-ACCEPT SG-SUGGEST SH-SHOP RU-RANDOM MP-CASCADE MP-TODAY --rule-titles > /work/handoff/ctx.md; wc -c /work/handoff/ctx.md
````
<details><summary>result, 26 chars</summary>

````
12206 /work/handoff/ctx.md
````
</details>

**4. Read** 
````
{
 "file_path": "/work/handoff/ctx.md"
}
````
<details><summary>result, 12950 chars</summary>

````
1	# DOM-ENTRY [domain]: Meal plan entry: a meal on a day or in a week
2	
3	An entry has a date, a meal type, a recipe or a title (with optional text), and a recipe scale greater than 0 (default 1). The meal types, in their order, are breakfast, lunch, dinner, side, snack, drink, dessert. An entry is either a day entry (no end date) or a week entry, whose end date is exactly 6 days after its date; no other stretch exists. The recipe may be of any household of the group, never of another group. An entry is either planned or a suggestion (suggested): a wish that is not yet accepted. It is bought or not (bought).
4	
5	Rules: the shared ones
6	In: MEALPLAN
7	
8	# CP-APPEND [behavior]: Copy mode append (default) puts copies after what is there
9	
10	With mode append, or none, the entries on the target days stay, and the copies follow them in their lists.
11	
12	Rules: the shared ones
13	In: MP-COPY
14	Implements: DOM-ENTRY
15	
16	# CP-ATOMIC [behavior]: A copy is all or nothing, of the plan as it was
17	
18	Source and target may overlap: what is copied is the plan as it was before the copy. If anything fails, the plan is unchanged.
19	
20	Rules: the shared ones
21	In: MP-COPY
22	Implements: DOM-ENTRY
23	
24	# CP-COPY [behavior]: Copying moves every entry by the same number of days
25	
26	POST /api/households/mealplans/copy with startDate, endDate (both included) and targetStartDate copies the household's own entries of those days so that the first day lands on targetStartDate, and answers 201 with created (entries in the usual shape), skippedDays and mealCount (the number of new entries). A copy has the meal type, recipe or title and text, and recipe scale of its source, and belongs to the requester. A week entry is copied when its week starts in the stretch and stays a week entry. The order within a day or week is that of the source.
27	
28	Rules: the shared ones
29	In: MP-COPY
30	Implements: DOM-ENTRY
31	
32	# CP-LIMITS [behavior]: A copy that cannot be made is refused
33	
34	A copy is refused with 422 and changes nothing when the target lies so late that a copied week could not be dated, or when mode is not append, replace or skip.
35	
36	Rules: the shared ones
37	In: MP-COPY
38	Implements: DOM-ENTRY
39	
40	# CP-NOTIFY [behavior]: A whole copy sends one notification
41	
42	Whoever subscribes to new meal plan entries gets one notification for a whole copy, naming the number of entries and the first and last target day, not one per entry, and none if nothing wa
... [10450 more characters]
````
</details>

**5. Bash** 
````
rm /work/handoff/ctx.md && cat specgraph/graph.json | head -50; ls specgraph/nodes/*; git show --stat HEAD HEAD~1 | cat; ls mealie/routes/households mealie/services/household_services mealie/schema/meal_plan tests/integration_tests/user_household_tests | cat
````
<details><summary>result, 10432 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/graph.schema.json",
  "specgraphVersion": "1.0.0",
  "root": "MEALIE",
  "nodes": [
    {
      "id": "MEALIE",
      "path": "nodes/features/MEALIE.json",
      "expectedType": "feature"
    },
    {
      "id": "MEALPLAN",
      "path": "nodes/features/MEALPLAN.json",
      "expectedType": "feature"
    },
    {
      "id": "MP-ENTRIES",
      "path": "nodes/features/MP-ENTRIES.json",
      "expectedType": "feature"
    },
    {
      "id": "MP-COPY",
      "path": "nodes/features/MP-COPY.json",
      "expectedType": "feature"
    },
    {
      "id": "MP-RANDOM",
      "path": "nodes/features/MP-RANDOM.json",
      "expectedType": "feature"
    },
    {
      "id": "MP-USES",
      "path": "nodes/features/MP-USES.json",
      "expectedType": "feature"
    },
    {
      "id": "POL-TENANT",
      "path": "nodes/policies/POL-TENANT.json",
      "expectedType": "policy"
    },
    {
      "id": "POL-I18N",
      "path": "nodes/policies/POL-I18N.json",
      "expectedType": "policy"
    },
    {
      "id": "POL-CODEGEN",
      "path": "nodes/policies/POL-CODEGEN.json",
      "expectedType": "policy"
    },
specgraph/nodes/behaviors:
CP-APPEND.json
CP-ATOMIC.json
CP-COPY.json
CP-LIMITS.json
CP-NOTIFY.json
CP-REPLACE.json
CP-SKIP.json
MP-CASCADE.json
MP-CREATE.json
MP-DELETE.json
MP-HISTORY.json
MP-ICAL-TOKEN.json
MP-ICAL.json
MP-LIST.json
MP-REORDER.json
MP-TODAY.json
MP-UPDATE.json
MP-WEBHOOK.json
RU-MANAGE.json
RU-RANDOM.json
SG-ACCEPT.json
SG-SUGGEST.json
SH-SHOP.json

specgraph/nodes/decisions:
DEC-WEEK-ENTRIES.json

specgraph/nodes/domains:
DOM-ENTRY.json

specgraph/nodes/features:
MEALIE.json
MEALPLAN.json
MP-COPY.json
MP-ENTRIES.json
MP-RANDOM.json
MP-SHOP.json
MP-SUGGEST.json
MP-USES.json

specgraph/nodes/policies:
POL-CODEGEN.json
POL-I18N.json
POL-MIGRATIONS.json
POL-MP-BOUGHT.json
POL-MP-COUNT.json
POL-MP-ORDER.json
POL-MP-OWNER.json
POL-MP-REFUSAL.json
POL-MP-STRETCH.json
POL-MP-SUGGESTION.json
POL-TENANT.json
commit ad27417d78a9126078048a74bde2edafce1fe361
Author: Dev <dev@localhost>
Date:   Fri Dec 25 13:47:41 2026 +0000

    feat: shop for the meal plan, limit stretches to 31 days, count meals
    
    `POST /api/households/mealplans/shopping` puts the recipes of a stretch
    of the plan on a shopping list and marks these entries as `bought`.
    Later calls do not take bought entries. A migration adds the column.
    
    `PlanStretch` holds the 31-day limit for each request that takes a
    fir
... [7932 more characters]
````
</details>

**6. Bash** 
````
cat mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py mealie/services/household_services/mealplan_shopping.py
````
<details><summary>result, 2098 chars</summary>

````
<persisted-output>
Output too large (41KB). Full output saved to: /root/.claude/projects/-work-mealie/0e995270-572f-4e64-9182-b375a37e6061/tool-results/bg5rd2x9k.txt

Preview (first 2KB):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import (
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanNotASuggestion,
    mealie_registered_exceptions,
)
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, forbidden, not_found, require
from mealie.routes.households.controller_shopping_lists import publish_list_item_events
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntryShoppingCreate,
    PlanEntryShoppingOut,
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
from mealie.services.household_services.mealplan_shopping import MealPlanShoppingService
from mealie.services.query_filter.builder import QueryFilterBuilder

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
...
</persisted-output>
````
</details>

**7. Bash** 
````
grep -rnE "\.meals\b|GroupMealPlan\b|meal_entries|mealplans?\.(create|update|delete)" mealie --include=*.py | grep -v alembic; cat mealie/core/exceptions.py
````
<details><summary>result, 10789 chars</summary>

````
mealie/routes/households/controller_mealplan.py:61:        return self.repos.meals
mealie/schema/meal_plan/new_meal.py:12:from mealie.db.models.household import GroupMealPlan
mealie/schema/meal_plan/new_meal.py:149:            selectinload(GroupMealPlan.recipe).options(*RecipeSummary.loader_options()),
mealie/schema/meal_plan/new_meal.py:150:            selectinload(GroupMealPlan.user).load_only(User.household_id),
mealie/db/models/recipe/recipe.py:35:    from ..group import Group, GroupMealPlan
mealie/db/models/recipe/recipe.py:78:    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
mealie/db/models/recipe/recipe.py:79:        "GroupMealPlan", back_populates="recipe", cascade="all, delete-orphan"
mealie/db/models/group/group.py:14:from ..household.mealplan import GroupMealPlan
mealie/db/models/group/group.py:77:    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship(
mealie/db/models/group/group.py:78:        GroupMealPlan, order_by="GroupMealPlan.date", **common_args
mealie/db/models/household/mealplan.py:68:class GroupMealPlan(SqlAlchemyBase, BaseMixins):
mealie/db/models/household/mealplan.py:91:    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", back_populates="meal_entries", uselist=False)
mealie/db/models/household/__init__.py:6:from .mealplan import GroupMealPlan, GroupMealPlanRules
mealie/db/models/household/__init__.py:24:    "GroupMealPlan",
mealie/db/models/users/users.py:21:    from ..household.mealplan import GroupMealPlan
mealie/db/models/users/users.py:105:    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship("GroupMealPlan", order_by="GroupMealPlan.date", **sp_args)
mealie/repos/repository_factory.py:18:from mealie.db.models.household.mealplan import GroupMealPlan, GroupMealPlanRules
mealie/repos/repository_factory.py:460:            self.session, PK_ID, GroupMealPlan, PlanEntryOut, group_id=self.group_id, household_id=self.household_id
mealie/repos/repository_meals.py:8:from mealie.db.models.household import GroupMealPlan
mealie/repos/repository_meals.py:22:class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
mealie/repos/repository_meals.py:62:            select(GroupMealPlan)
mealie/repos/repository_meals.py:63:            .where(GroupMealPlan.is_planned())
mealie/repos/repository_meals.py:66:                GroupMealPlan.date == date_value,
mealie/repos/repository_meals.py:67:                GroupMealPlan.end_date.is_not(None) if end_date_value is not None else 
... [8289 more characters]
````
</details>

**8. Bash** 
````
cat mealie/db/models/household/mealplan.py mealie/db/models/household/preferences.py mealie/schema/household/household_preferences.py mealie/db/models/household/household.py; cat mealie/routes/households/controller_household_self_service.py; sed -n 1,140p mealie/routes/_base/checks.py; cat mealie/routes/_base/base_controllers.py | sed -n 90,230p; ls mealie/alembic/versions | tail -3
````
<details><summary>result, 19946 chars</summary>

````
import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    Column,
    ColumnElement,
    Date,
    Float,
    ForeignKey,
    Integer,
    String,
    Table,
    UniqueConstraint,
    false,
    orm,
)
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models.recipe.tag import Tag, plan_rules_to_tags

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID
from ..recipe.category import Category, plan_rules_to_categories

if TYPE_CHECKING:
    from ..group import Group
    from ..recipe import RecipeModel
    from ..users import User
    from .household import Household

plan_rules_to_households = Table(
    "plan_rules_to_households",
    SqlAlchemyBase.metadata,
    Column("group_plan_rule_id", GUID, ForeignKey("group_meal_plan_rules.id"), index=True),
    Column("household_id", GUID, ForeignKey("households.id"), index=True),
    UniqueConstraint("group_plan_rule_id", "household_id", name="group_plan_rule_id_household_id_key"),
)


class GroupMealPlanRules(BaseMixins, SqlAlchemyBase):
    __tablename__ = "group_meal_plan_rules"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    household_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("households.id"), index=True)

    day: FilterableColumn[str] = mapped_column(
        String, nullable=False, default="unset"
    )  # "MONDAY", "TUESDAY", "WEDNESDAY", etc...
    entry_type: FilterableColumn[str] = mapped_column(
        String, nullable=False, default=""
    )  # "breakfast", "lunch", "dinner", etc ...
    query_filter_string: Mapped[str] = mapped_column(String, nullable=False, default="")

    # Old filters - deprecated in favor of query filter strings
    categories: Mapped[list[Category]] = orm.relationship(Category, secondary=plan_rules_to_categories)
    tags: Mapped[list[Tag]] = orm.relationship(Tag, secondary=plan_rules_to_tags)
    households: Mapped[list[Household]] = orm.relationship("Household", secondary=plan_rules_to_households)

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlan(SqlAlchemyBase, BaseMixins):
    __tablename__ = "group_meal_plans"

  
... [17446 more characters]
````
</details>

**9. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py | sed -n 1,90p; grep -n "mealplan" tests/integration_tests/test_route_permissions.py; grep -n "mealplan" -A4 mealie/lang/messages/en-US.json
````
<details><summary>result, 5770 chars</summary>

````
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.db.db_setup import session_context
from mealie.db.models.household import GroupMealPlan
from mealie.repos.repository_meals import RepositoryMeals
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, RecipeIngredient
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from mealie.services.household_services.shopping_lists import ShoppingListService
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# `unique_user` manages the household, `unprivileged_user` is in it without any permission.
# The tests share a household, so each one works on its own year.


def new_recipe(user: TestUser, *ingredients: RecipeIngredient) -> RecipeOut:
    return user.repos.recipes.create(
        RecipeDraft(
            user_id=user.user_id,
            group_id=user.group_id,
            name=random_string(),
            recipe_ingredient=list(ingredients),
        )
    )


def flour_recipe(user: TestUser) -> RecipeOut:
    return new_recipe(user, RecipeIngredient(note=random_string(), quantity=100))


def add(api_client: TestClient, user: TestUser, on: date, recipe: RecipeOut | None = None, **fields) -> dict:
    payload = {"date": on.isoformat(), "title": random_string(), **fields}
    if recipe:
        payload["recipeId"] = str(recipe.id)
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def add_week(api_client: TestClient, user: TestUser, on: date, recipe: RecipeOut, **fields) -> dict:
    return add(api_client, user, on, recipe, endDate=(on + timedelta(days=6)).isoformat(), **fields)


def new_list(api_client: TestClient, user: TestUser) -> str:
    response = api_client.post(api_routes.households_shopping_lists, json={"name": random_string()}, headers=user.token)
    assert response.status_code == 201
    return response.json()["id"]


def get_list(api_client: TestClient, user: TestUser, list_id: str) -> dict:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    assert response.status_code == 200
    return response.json()


... [3270 more characters]
````
</details>

**10. Bash** 
````
ursus show MP-CASCADE MP-HISTORY MP-WEBHOOK MP-ICAL RU-MANAGE POL-MP-REFUSAL POL-MP-OWNER POL-MP-SUGGESTION; ursus show POL-MP-COUNT --checks; grep -rn "def delete\b\|def delete_many\|delete_recipe\|delete_one" mealie/services/recipe/recipe_service.py mealie/routes/recipe/*.py mealie/routes/admin/*.py mealie/routes/users/*.py | head -30; grep -rn "timeline\|last_made" mealie/services/scheduler/tasks/create_timeline_events.py | head
````
<details><summary>result, 7583 chars</summary>

````
# MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries

When a recipe is deleted, the entries that plan it are removed with it. Deleting a recipe, alone or with others, answers 403 and deletes nothing when whoever deletes may not manage the household and somebody else entered one of these entries, a suggestion or one of another household of the group included. When a user is deleted, the entries they made are removed with them.
--- links out:
implements	DOM-ENTRY	Meal plan entry: a meal on a day or in a week
--- linked from:
contains	MP-USES	What acts on the plan

# MP-HISTORY [behavior]: Planned recipes enter the recipe history

A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back. A recipe already made today gets nothing more.
--- links out:
implements	DOM-ENTRY	Meal plan entry: a meal on a day or in a week
--- linked from:
contains	MP-USES	What acts on the plan

# MP-WEBHOOK [behavior]: Webhooks send the planned meals

An enabled webhook of a household receives, at its scheduled time of day, the household's day entries for the dates since the previous run up to now. Without entries nothing is sent.
--- links out:
implements	DOM-ENTRY	Meal plan entry: a meal on a day or in a week
--- linked from:
contains	MP-USES	What acts on the plan

# MP-ICAL [behavior]: The calendar feed shows the plan

GET /api/households/mealplans/ical/{token} needs no login and returns the household's plan as an iCal calendar: day and week entries dated within the last 90 days or later. Query parameters choose meal types, whether entries without a recipe appear, time zone, language, start time per meal type, duration, and templates for title and description. A day entry whose type has a start time is timed; every other entry is an all-day event.
--- links out:
implements	DOM-ENTRY	Meal plan entry: a meal on a day or in a week
--- linked from:
contains	MP-USES	What acts on the plan

# RU-MANAGE [behavior]: A household keeps plan rules

Under /api/households/mealplans/rules household members keep rules. A rule limits recipes by a query filter, for one weekday or all days and for one meal type or all types. An invalid query filter is refused.
--- links out:
implements	DOM-ENTRY	Meal plan entry: a meal on a day or in a week
--- linked from:
contains	MP-RANDOM	Random meals and plan rules

# POL-MP-REFUSAL [policy, 
... [5083 more characters]
````
</details>

Still reading the meal plan code and its rules before writing the new behaviour into the graph.


**11. Bash** 
````
cat mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 17047 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import (
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanNotASuggestion,
    mealie_registered_exceptions,
)
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, forbidden, not_found, require
from mealie.routes.households.controller_shopping_lists import publish_list_item_events
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntryShoppingCreate,
    PlanEntryShoppingOut,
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
from mealie.services.household_services.mealplan_shopping import MealPlanShoppingService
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
... [14547 more characters]
````
</details>

**12. Bash** 
````
cat mealie/repos/repository_meals.py
````
<details><summary>result, 17358 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import func, or_, select, update

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanEntryNotOwned, MealPlanNotASuggestion
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.recipe.recipe import RecipeModel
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
        # only `accept` turns a suggestion into a planned entry
        new_data["suggested"] = current_entry.suggested
        # only shopping for the plan marks an entry as bought, and nothing takes that back
        new_data["bought"] = current_entry.bought

        new_date = new_data.get("date", current_entry.date)
        new_end_date = new_data.get("end_date", current_entry.end_date)
        # end_date = None => meal is scheduled on a specific weekday
        schedule_changed = new_date != current_entry.date or (new_end_date is not None) != (
            current_entry.end_date is not None
        )

        if schedule_changed and current_entry.suggested:
            new_data["position"] = self._end_of_list(new_date, new_end_date)
        elif schedule_changed:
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

    def _insert_position(self,
... [14858 more characters]
````
</details>

**13. Bash** 
````
cat mealie/schema/meal_plan/new_meal.py mealie/services/household_services/mealplan_shopping.py; sed -n 820,875p mealie/services/recipe/recipe_service.py
````
<details><summary>result, 9480 chars</summary>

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


MAX_PLAN_STRETCH_DAYS = 31
"""The most days, both ends included, anything which works on a stretch of the meal plan can cover"""


class PlanStretch(MealieModel):
    """A stretch of the meal plan. Every request which works on one must use this to apply the limit."""

    start_date: date
    end_date: date
    """The last day of the stretch (included)"""

    @model_validator(mode="after")
    def validate_stretch(self):
        length = self.end_date - self.start_date
        if length < timedelta(0):
            raise ValueError("`end_date` must not be before `start_date`")
        if length >= timedelta(days=MAX_PLAN_STRETCH_DAYS):
            raise 
... [6980 more characters]
````
</details>

**14. Bash** 
````
cat mealie/routes/_base/permissions.py; grep -rn "MealPlanEntry\|MealPlanNotA" mealie --include=*.py | grep -v "core/exceptions\|controller_mealplan"; grep -rn "household_id\b" mealie/repos/repository_users.py | head; grep -rn "def delete" -A25 mealie/repos/repository_users.py; grep -rn "class AdminUser.*Controller\|def delete_one\|def update_one" -A6 mealie/routes/admin/admin_management_users.py mealie/routes/users/crud.py | head -60
````
<details><summary>result, 7020 chars</summary>

````
from collections.abc import Callable
from enum import StrEnum
from typing import Any

from fastapi import Depends, HTTPException, status

from mealie.core.dependencies import get_current_user
from mealie.lang.providers import Translator, get_locale_provider
from mealie.schema.response import ErrorResponse
from mealie.schema.user.user import PrivateUser


class Perm(StrEnum):
    """
    A permission a route can require. The prefix names the scope the user flag applies to.
    `ANY_VALID_USER` marks a route as open to any signed-in user on purpose.
    """

    ANY_VALID_USER = "any_valid_user"
    GROUP_ORGANIZE = "group:organize"
    GROUP_MANAGE = "group:manage"
    GROUP_INVITE = "group:invite"
    HOUSEHOLD_MANAGE = "household:manage"


_GRANTED_BY: dict[Perm, Callable[[PrivateUser], bool]] = {
    Perm.ANY_VALID_USER: lambda _: True,
    Perm.GROUP_ORGANIZE: lambda user: user.can_organize,
    Perm.GROUP_MANAGE: lambda user: user.can_manage,
    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
    Perm.GROUP_INVITE: lambda user: user.can_invite,
}


def _error(status_code: int, message: str | None) -> HTTPException:
    # The frontend shows `detail.message` as a toast, so a message is only sent when one is given.
    if message is None:
        return HTTPException(status_code)
    return HTTPException(status_code, detail=ErrorResponse.respond(message=message))


def forbidden(message: str | None = None) -> HTTPException:
    """The caller can see the resource but may not perform the action."""
    return _error(status.HTTP_403_FORBIDDEN, message)


def not_found(message: str | None = None) -> HTTPException:
    """The caller cannot see the resource. Use it for missing and inaccessible resources alike."""
    return _error(status.HTTP_404_NOT_FOUND, message)


class RequirePermission:
    """
    Route dependency that answers 403 unless the current user holds `perm`. The instance stays on the
    route's dependant, so the permission each route declares can be read back from `app.routes`.
    """

    def __init__(self, perm: Perm) -> None:
        self.perm = perm

    def __call__(
        self,
        user: PrivateUser = Depends(get_current_user),
        translator: Translator = Depends(get_locale_provider),
    ) -> None:
        if not _GRANTED_BY[self.perm](user):
            raise forbidden(translator.t("exceptions.permission-denied"))


def require(perm: Perm) -> Any:
    """Declare the permission a route needs: `@router.post(""
... [4520 more characters]
````
</details>

**15. Bash** 
````
cat mealie/repos/repository_users.py | sed -n 1,75p; cat mealie/db/models/users/users.py | sed -n 90,240p; cat mealie/routes/_base/mixins.py; cat mealie/routes/admin/admin_management_households.py | sed -n 75,110p
````
<details><summary>result, 13796 chars</summary>

````
import random
import shutil

from pydantic import UUID4
from sqlalchemy import select, update

from mealie.assets import users as users_assets
from mealie.core.config import get_app_settings
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.schema.user.user import PrivateUser, UserRatingOut

from ..db.models.users import User
from .repository_generic import GroupRepositoryGeneric

settings = get_app_settings()


class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
    def update_password(self, id, password: str):
        entry = self._query_one(match_value=id)
        if settings.IS_DEMO:
            user_to_update = self.schema.model_validate(entry)
            if user_to_update.is_default_user:
                # do not update the default user in demo mode
                return user_to_update

        entry.update_password(password)
        self.session.commit()

        return self.schema.model_validate(entry)

    def create(self, user: PrivateUser | dict):  # type: ignore
        new_user = super().create(user)

        # Select Random Image
        all_images = [
            users_assets.img_random_1,
            users_assets.img_random_2,
            users_assets.img_random_3,
        ]
        random_image = random.choice(all_images)
        shutil.copyfile(random_image, new_user.directory() / "profile.webp")

        return new_user

    def update(self, match_value: str | int | UUID4, new_data: dict | PrivateUser) -> PrivateUser:  # type: ignore[override]
        if settings.IS_DEMO:
            user_to_update = self.get_one(match_value)
            if user_to_update and user_to_update.is_default_user:
                # do not update the default user in demo mode
                return user_to_update

        return super().update(match_value, new_data)

    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
        if settings.IS_DEMO:
            user_to_delete = self.get_one(value, match_key)
            if user_to_delete and user_to_delete.is_default_user:
                # do not update the default user in demo mode
                return user_to_delete

        self._reassign_recipes(self._query_one(value, match_key))
        entry = super().delete(value, match_key)
        # Delete the user's directory
        shutil.rmtree(PrivateUser.get_directory(value))
        return entry

    def _reassign_recipes(self, user: 
... [11296 more characters]
````
</details>

**16. Bash** 
````
grep -rnE "users\.(update|delete|patch|delete_many|delete_all|update_many)\b|\.household_id = |\.household = |\"household_id\"|recipes\.delete|group_recipes\.delete|\.delete_all\(" mealie --include=*.py | grep -v alembic; cat mealie/routes/users/crud.py | sed -n 20,140p; sed -n 138,175p mealie/routes/recipe/recipe_crud_routes.py; sed -n 68,100p mealie/routes/recipe/bulk_actions.py; grep -n "def delete\b\|def delete_many\|def delete(\|def _delete" -A22 mealie/repos/repository_generic.py; grep -rn "preferences" mealie/routes/admin/admin_management_households.py mealie/services/household_services/household_service.py mealie/routes/households/controller_mealplan_ical.py
````
<details><summary>result, 15329 chars</summary>

````
mealie/routes/households/controller_mealplan_ical.py:25:            self.household_id, key="household_id", override_schema=MealPlanICalTokenOut
mealie/routes/households/controller_household_self_service.py:80:        return self.repos.users.update(permissions.user_id, target_user)
mealie/routes/households/controller_invitations.py:49:        body.household_id = body.household_id or self.household_id
mealie/routes/admin/admin_management_households.py:68:            preferences = self.repos.household_preferences.get_one(value=item_id, key="household_id")
mealie/routes/groups/controller_migrations.py:47:                "household_id": self.household_id,
mealie/routes/users/crud.py:68:            self.repos.users.update(item_id, new_data.model_dump())
mealie/routes/users/images.py:41:        self.repos.users.patch(id, {"cache_key": cache.new_key()})
mealie/schema/recipe/recipe.py:157:    @field_validator("id", "user_id", "household_id", "group_id", mode="before")
mealie/db/models/recipe/ingredient.py:24:    sa.Column("household_id", GUID, sa.ForeignKey("households.id"), index=True),
mealie/db/models/recipe/ingredient.py:26:    sa.UniqueConstraint("household_id", "food_id", name="household_id_food_id_key"),
mealie/db/models/recipe/recipe_timeline.py:28:    household_id: AssociationProxy[GUID] = association_proxy("recipe", "household_id")
mealie/db/models/recipe/tool.py:19:    Column("household_id", GUID, ForeignKey("households.id"), index=True),
mealie/db/models/recipe/tool.py:21:    UniqueConstraint("household_id", "tool_id", name="household_id_tool_id_key"),
mealie/db/models/recipe/comment.py:26:    household_id: AssociationProxy[GUID] = association_proxy("recipe", "household_id")
mealie/db/models/recipe/recipe.py:57:    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")
mealie/db/models/household/shopping_list.py:43:    household_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "household_id")
mealie/db/models/household/shopping_list.py:59:    household_id: AssociationProxy[GUID] = association_proxy("shopping_list", "household_id")
mealie/db/models/household/shopping_list.py:109:    household_id: AssociationProxy[GUID] = association_proxy("shopping_list", "household_id")
mealie/db/models/household/shopping_list.py:138:    household_id: AssociationProxy[GUID] = association_proxy("shopping_list", "household_id")
mealie/db/models/household/shopping_list.py:154:    household_id: AssociationProxy[GUID] = associati
... [12829 more characters]
````
</details>

**17. Bash** 
````
cat mealie/routes/handlers.py; grep -n "exception\|handlers" mealie/app.py; grep -n "def assert_user_change_allowed" -A30 mealie/routes/users/_helpers.py; grep -rn "get_locale_provider" -A8 mealie/lang/providers.py | head -30; sed -n 175,210p mealie/routes/recipe/recipe_crud_routes.py; sed -n 838,860p mealie/routes/recipe/recipe_crud_routes.py; sed -n 25,75p mealie/routes/admin/admin_management_users.py
````
<details><summary>result, 6699 chars</summary>

````
from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from mealie.core.config import get_app_settings
from mealie.core.root_logger import get_logger

logger = get_logger()


def log_wrapper(request: Request, e):
    logger.error("Start 422 Error".center(60, "-"))
    logger.error(f"{request.method} {request.url}")
    logger.error(f"error is {e}")
    logger.error("End 422 Error".center(60, "-"))


def register_debug_handler(app: FastAPI):
    settings = get_app_settings()

    if settings.PRODUCTION and not settings.TESTING:
        return

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        exc_str = f"{exc}".replace("\n", " ").replace("   ", " ")
        log_wrapper(request, exc)
        content = {"status_code": status.HTTP_422_UNPROCESSABLE_CONTENT, "message": exc_str, "data": None}
        return JSONResponse(content=content, status_code=status.HTTP_422_UNPROCESSABLE_CONTENT)

    return validation_exception_handler
27:from mealie.routes.handlers import register_debug_handler
27:def assert_user_change_allowed(user_id: UUID4, current_user: PrivateUser, new_data: UserBase):
28-    if not current_user.admin:
29-        _assert_non_admin_user_change_allowed(user_id, current_user, new_data)
30-        return
31-
32-    if current_user.id != user_id:
33-        raise forbidden("Use the Admin API to update other users")
34-
35-    # Admin is trying to edit themselves
36-    if any(getattr(current_user, p) != getattr(new_data, p) for p in permission_attrs):
37-        # prevent an admin from excalating their own permissions
38-        raise forbidden("Admins can't change their own permissions")
43:def get_locale_provider(accept_language: str | None = Header(None)) -> Translator:
44-    factory = _load_factory()
45-    accept_language = accept_language or "en-US"
46-    return factory.get(accept_language)
47-
48-
49-def get_locale_config(accept_language: str | None = Header(None)) -> LocaleConfig:
50-    if accept_language and accept_language in LOCALE_CONFIG:
51-        return LOCALE_CONFIG[accept_language]
        elif thrownType == exceptions.SlugError:
            self.logger.error("Failed to generate a valid slug from recipe name")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=ErrorResponse.respond(messag
... [4199 more characters]
````
</details>

Design settled. Graph first, as the workflow requires.


**18. MarkChapter** 
````
{
 "title": "Spec graph"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**19. Bash** 
````
T=tests/integration_tests/user_household_tests
ursus new feature MP-CLOSING --parent MEALPLAN --title "Closing the plan" --text "A household settles past days of its plan, so that they no longer change." &&
ursus new feature MP-STATS --parent MEALPLAN --title "What we eat most" --text "A household sees which recipes it plans most often." &&
ursus new policy POL-MP-CLOSED --parent MEALPLAN --severity hard --title "Closed days of the plan do not change" \
 --text "A household's plan is closed up to and including its closing date; a week entry belongs to the day its week starts. On closed days nothing changes any more, for nobody, not even for whoever closed the plan, whichever way it is tried, ways added later included: no entry, suggestions included, is added, changed, removed, accepted, reordered, moved there or moved away, also not by deleting a recipe or a user or by moving a user to another household. A request that would do any of this is refused with 409 and none of it is carried out, not even what concerns open days. Closed days can still be read and used: they can be copied from, and their meals can be put on a shopping list, which marks them as bought, the one change a closed entry can get." \
 --link constrains:MEALIE \
 --verification "uv run --frozen pytest $T/test_group_mealplan_closing.py" \
 --assert "add, random, change, move in and out, remove, accept, reorder, copy onto closed days answer 409 with detail.message, for managers too, and change nothing on open days either" \
 --assert "deleting a recipe or a user, or moving a user between households, is refused the same way" \
 --assert "the closing day is closed, the next day open, a week belongs to its start day, other households are not affected" \
 --assert "copying from closed days and shopping them work" &&
ursus new behavior CL-CLOSE --parent MP-CLOSING --title "Closing and opening the plan" \
 --text "PUT /api/households/mealplans/closed with closedUntil (a date, or null to open everything) sets the household's closing date, earlier or later than before; the field is required. That takes the permission to manage the household, otherwise 403. It answers with closedUntil and mealCount, the number of planned entries it closed or opened. GET on the same address answers every member of the household with closedUntil, null while nothing is closed. Changing the household preferences leaves the closing date as it is." \
 --link depends_on:POL-MP-CLOSED --link implements:DOM-ENTRY \
 --verification "uv run --frozen pytest $T/test_group_mealplan_closing.py -k 'closing or preferences'" \
 --assert "only a household manager closes; every member reads; per household" \
 --assert "null opens everything; a missing field is 422" \
 --assert "mealCount counts planned entries that changed between open and closed" \
 --assert "a preferences update keeps the closing date" &&
ursus new behavior ST-SUMMARY --parent MP-STATS --title "The summary counts how often each recipe is planned" \
 --text "
... [1556 more characters]
````
<details><summary>result, 4090 chars</summary>

````
created nodes/features/MP-CLOSING.json
created nodes/features/MP-STATS.json
created nodes/policies/POL-MP-CLOSED.json
created nodes/behaviors/CL-CLOSE.json
created nodes/behaviors/ST-SUMMARY.json
edited
edited
edited
# DEC-WEEK-ENTRIES [decision]: Week entries are not handed to whoever expects entries of a day

A week entry is planned for no specific day. The list of entries returns week entries only when asked for them; today's meals, webhooks and the recipe history leave them out. The calendar feed shows them as spanning the week, and a copy takes them along. Shopping for the plan, the summary and closing the plan count them to the day their week starts.
--- links out:
constrains	MEALPLAN	Meal plan
--- linked from:
ok: 0 error(s), 0 warning(s)
Changed: DEC-WEEK-ENTRIES, MP-REORDER, MP-CASCADE, MP-CLOSING, MP-STATS, POL-MP-CLOSED, CL-CLOSE, ST-SUMMARY
Changed, but not in what they say: MEALPLAN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-WEEK-ENTRIES	Week entries are not handed to whoever expects entries of a day	binds 33 nodes
POL-MP-CLOSED	Closed days of the plan do not change	binds 34 nodes

Other rules on the nodes that these bind. Does a changed rule contradict one of them (`ursus show ID`)?
POL-TENANT	Groups and households are isolated
POL-I18N	Only the en-US texts are edited by hand
POL-CODEGEN	Generated types and exports follow the schemas
POL-MIGRATIONS	Database changes come with migrations for both databases
POL-MP-OWNER	An entry belongs to the household of its user
POL-MP-ORDER	The order a household gave its meals stays
POL-MP-SUGGESTION	A suggestion is not planned
POL-MP-REFUSAL	A refusal about the meal plan says why
POL-MP-STRETCH	A stretch of the plan is at most 31 days
POL-MP-COUNT	A call on several meals says how many
POL-MP-BOUGHT	Nothing of the plan is bought twice

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DEC-WEEK-ENTRIES [decision]: Week entries are not handed to whoever expects entries of a day (constrains MEALPLAN)
MP-REORDER [behavior]: Reordering days and weeks (in MP-ENTRIES, implements DOM-ENTRY)
MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries (in MP-USES, implements DOM-ENTRY)
MP-CLOSING [feature]: Closing the plan
... [1590 more characters]
````
</details>

Now the code.


**20. MarkChapter** 
````
{
 "title": "Implementation"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**21. Bash** 
````
cat > /tmp/impl.py <<'EOF'
import re
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

sub("mealie/core/exceptions.py", "class MealPlanNotASuggestion(Exception):", '''class MealPlanClosed(Exception):
    """
    This exception is raised when something would change a closed day of a meal plan.

    It is answered with 409 by a global exception handler, so code which catches every exception must let it pass.
    """

    pass


class MealPlanNotASuggestion(Exception):''')

sub("mealie/routes/handlers.py", "from mealie.core.config import get_app_settings\n", '''from mealie.core.config import get_app_settings
from mealie.core.exceptions import MealPlanClosed
''')
sub("mealie/routes/handlers.py", "from mealie.core.root_logger import get_logger\n", '''from mealie.core.root_logger import get_logger
from mealie.lang.providers import get_locale_provider
from mealie.schema.response import ErrorResponse
''')
sub("mealie/routes/handlers.py", "def register_debug_handler(app: FastAPI):", '''def register_exception_handlers(app: FastAPI):
    """Handlers which are part of the API, in every environment"""

    @app.exception_handler(MealPlanClosed)
    async def meal_plan_closed_handler(request: Request, exc: MealPlanClosed):
        translator = get_locale_provider(request.headers.get("accept-language"))
        content = {"detail": ErrorResponse.respond(message=translator.t("mealplan.closed"))}
        return JSONResponse(content=content, status_code=status.HTTP_409_CONFLICT)


def register_debug_handler(app: FastAPI):''')
sub("mealie/app.py", "import register_debug_handler", "import register_debug_handler, register_exception_handlers")
sub("mealie/app.py", "register_debug_handler(app)", "register_exception_handlers(app)\nregister_debug_handler(app)")

Path("mealie/repos/meal_plan_closing.py").write_text('''"""
Guards the closed days of meal plans. Everything which adds, changes, moves or removes entries goes through here,
also when it gets at them indirectly, by deleting or moving what they hang on.
"""

from datetime import date

from pydantic import UUID4
from sqlalchemy import ColumnElement, select
from sqlalchemy.orm import Session

from mealie.core.exceptions import MealPlanClosed
from mealie.db.models.household import GroupMealPlan, HouseholdPreferencesModel
from mealie.db.models.users import User


def get_closed_until(session: Session, household_id: UUID4 | None) -> date | None:
    """The last closed day of the household's plan, or None if nothing is closed"""
    stmt = select(HouseholdPreferencesModel.mealplan_closed_until).where(
        HouseholdPreferencesModel.household_id == household_id
    )
    return session.scalar(stmt)


def require_open(session: Session, household_id: UUID4 | None, *days: date) -> None:
    """Raises `MealPlanClosed` if one of the days is closed. A week entry is dated on th
... [15873 more characters]
````
<details><summary>result, 3365 chars</summary>

````
diff --git a/mealie/routes/users/crud.py b/mealie/routes/users/crud.py
index 7d104f7..016b999 100644
--- a/mealie/routes/users/crud.py
+++ b/mealie/routes/users/crud.py
@@ -1,6 +1,7 @@
 from fastapi import HTTPException, status
 from pydantic import UUID4
 
+from mealie.core.exceptions import MealPlanClosed
 from mealie.core.security import hash_password
 from mealie.core.security.providers.credentials_provider import CredentialsProvider
 from mealie.db.models.users.users import AuthMethod
@@ -66,6 +67,8 @@ class UserController(BaseUserController):
 
         try:
             self.repos.users.update(item_id, new_data.model_dump())
+        except MealPlanClosed:
+            raise
         except Exception as e:
             raise HTTPException(
                 status.HTTP_400_BAD_REQUEST,
}

Node.js v22.23.5
[ELIFECYCLE] Command failed with exit code 1.
[ELIFECYCLE] Command failed with exit code 1.
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/main.py", line 59, in <module>
    main()
    ~~~~^^
  File "/work/mealie/dev/code-generation/main.py", line 55, in main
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
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/handlers.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init
... [865 more characters]
````
</details>

**22. Bash** 
````
git diff --stat; git diff mealie/schema/meal_plan/__init__.py mealie/schema/user/__init__.py | head -60; cat dev/code-generation/main.py; sed -n 215,265p dev/code-generation/gen_ts_types.py; ls frontend/node_modules 2>/dev/null | head; which pnpm json2ts npx
````
<details><summary>result (error), 7578 chars</summary>

````
Exit code 1
 mealie/app.py                                   |   3 +-
 mealie/core/exceptions.py                       |  10 +++
 mealie/db/models/household/preferences.py       |   4 +
 mealie/lang/messages/en-US.json                 |   1 +
 mealie/repos/repository_meals.py                | 104 +++++++++++++++++++++++-
 mealie/repos/repository_users.py                |  33 +++++++-
 mealie/routes/_base/mixins.py                   |   4 +
 mealie/routes/handlers.py                       |  13 +++
 mealie/routes/households/controller_mealplan.py |  30 +++++++
 mealie/routes/recipe/recipe_crud_routes.py      |   4 +-
 mealie/routes/users/crud.py                     |   3 +
 mealie/schema/_mealie/__init__.py               |   8 +-
 mealie/schema/admin/__init__.py                 |  16 ++--
 mealie/schema/group/__init__.py                 |  12 +--
 mealie/schema/household/__init__.py             |  50 ++++++------
 mealie/schema/meal_plan/__init__.py             |  10 +++
 mealie/schema/meal_plan/new_meal.py             |  24 ++++++
 mealie/schema/openai/__init__.py                |   4 +-
 mealie/schema/recipe/__init__.py                |  76 ++++++++---------
 mealie/schema/response/__init__.py              |  16 ++--
 mealie/schema/user/__init__.py                  |  14 ++--
 mealie/services/recipe/recipe_service.py        |   1 +
 specgraph/graph.json                            |  25 ++++++
 specgraph/nodes/behaviors/MP-CASCADE.json       |   2 +-
 specgraph/nodes/behaviors/MP-REORDER.json       |   2 +-
 specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json |   2 +-
 specgraph/nodes/features/MEALPLAN.json          |   5 +-
 27 files changed, 368 insertions(+), 108 deletions(-)
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 2efd800..fe694a0 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -1,6 +1,9 @@
 # This file is auto-generated by gen_schema_exports.py
 from .mealplan_ical import MealPlanICalTokenOut
 from .new_meal import (
+    PlanClosedOut,
+    PlanClosedUpdate,
+    PlanClosedUpdateOut,
     PlanEntryCopyCreate,
     PlanEntryCopyMode,
     PlanEntryCopyOut,
@@ -15,6 +18,8 @@ from .new_meal import (
     PlanEntryType,
     PlanEntryUpdate,
     PlanStretch,
+    PlanSummaryOut,
+    PlanSummaryRecipe,
     RandomPlanEntryCreate,
 )
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
@@ -26,6 
... [5078 more characters]
````
</details>

**23. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && ls frontend/node_modules/.bin | grep -iE "json2ts|eslint|prettier|vue-tsc|vitest|nuxt" ; grep -n "json2ts\|json-schema-to" frontend/package.json mise.toml pyproject.toml; uv run --frozen python dev/code-generation/main.py routes data-paths 2>&1 | tail -5; uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iE "error|not found|json2ts" | head -10; git status --short
````
<details><summary>result, 2380 chars</summary>

````
eslint
eslint-config-prettier
nuxt
prettier
vitest
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
ERROR    2026-12-25T13:50:51 - Module Error: /work/mealie/mealie/schema/user
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
    For further information visit https://errors.pydantic.dev/2.14/v/missing
ERROR    2026-12-25T13:50:51 - Module Error: /work/mealie/mealie/schema/user
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
    For further information visit https://errors.pydantic.dev/2.14/v/missing
ERROR    2026-12-25T13:50:51 - Module Error: /work/mealie/mealie/schema/recipe
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
ERROR    2026-12-25T13:50:51 - Module Error: /work/mealie/mealie/schema/recipe
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/handlers.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/recipe/recipe_service.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MP-CASCADE.json
 M specgraph/nodes/behaviors/MP-REORDER.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
?? mealie/alembic/versions/2026-12-25-18.00.00_d5f9b2a18c37_add_meal_plan_closed_until.py
?? mealie/repos/meal_plan_closing.py
?? specgraph/nodes/behaviors/CL-CLOSE.json
?? specgraph/nodes/behaviors/ST-SUMMARY.json
?? specgraph/nodes/features/MP-CLOSING.json
?? specgraph/nodes/features/MP-STATS.json
?? specgraph/nodes/policies/POL-MP-CLOSED.json
````
</details>

**24. Bash** 
````
export PRODUCTION=false; uv run --frozen python dev/code-generation/main.py routes data-paths 2>&1 | tail -5; git status --short tests; git diff --stat tests; find / -name "json2ts*" -not -path /proc 2>/dev/null | head; find / -type d -name json-schema-to-typescript 2>/dev/null | head; npm config get registry; timeout 40 npm view json-schema-to-typescript@16.0.0 version 2>&1 | tail -3
````
<details><summary>result, 541 chars</summary>

````
[12/25/26 13:51:03] INFO     Generating test data paths...            main.py:54
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
 M tests/utils/api_routes/__init__.py
 tests/utils/api_routes/__init__.py | 4 ++++
 1 file changed, 4 insertions(+)
https://registry.npmjs.org/
16.0.0
````
</details>

**25. Bash** 
````
export PRODUCTION=false && mkdir .tools && (cd .tools && npm install --ignore-scripts --no-audit --no-fund json-schema-to-typescript@16.0.0 2>&1 | tail -2) && PATH="$PWD/.tools/node_modules/.bin:$PATH" uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iE "error|fail|warn" | head -15; git status --short; git diff --stat
````
<details><summary>result, 4113 chars</summary>

````
added 15 packages in 882ms
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
[ELIFECYCLE] Command failed with exit code 1.
[ELIFECYCLE] Command failed with exit code 1.
    raise CalledProcessError(retcode, process.args,
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/handlers.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/recipe/recipe_service.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MP-CASCADE.json
 M specgraph/nodes/behaviors/MP-REORDER.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M tests/utils/api_routes/__init__.py
?? .tools/
?? mealie/alembic/versions/2026-12-25-18.00.00_d5f9b2a18c37_add_meal_plan_closed_until.py
?? mealie/repo
... [1613 more characters]
````
</details>

**26. Bash** 
````
rm -rf .tools && git diff frontend tests/utils
````
<details><summary>result, 2657 chars</summary>

````
diff --git a/frontend/app/lib/api/types/analytics.ts b/frontend/app/lib/api/types/analytics.ts
index 43cb236..f0eb9d4 100644
--- a/frontend/app/lib/api/types/analytics.ts
+++ b/frontend/app/lib/api/types/analytics.ts
@@ -1,5 +1,5 @@
 /* tslint:disable */
-
+/* eslint-disable */
 /**
 /* This file was automatically generated from pydantic models by running pydantic2ts.
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 11262be..e9a6177 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -17,6 +17,16 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
+export interface PlanClosedOut {
+  closedUntil: string | null;
+}
+export interface PlanClosedUpdate {
+  closedUntil: string | null;
+}
+export interface PlanClosedUpdateOut {
+  closedUntil: string | null;
+  mealCount: number;
+}
 export interface PlanEntryCopyCreate {
   startDate: string;
   endDate: string;
@@ -184,6 +194,14 @@ export interface PlanStretch {
   startDate: string;
   endDate: string;
 }
+export interface PlanSummaryOut {
+  recipes: PlanSummaryRecipe[];
+}
+export interface PlanSummaryRecipe {
+  recipeId: string;
+  name: string;
+  count: number;
+}
 export interface RandomPlanEntryCreate {
   date: string;
   endDate?: string | null;
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 16f9bfb..25a94b6 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -107,6 +107,8 @@ households_invitations_email = "/api/households/invitations/email"
 """`/api/households/invitations/email`"""
 households_mealplans = "/api/households/mealplans"
 """`/api/households/mealplans`"""
+households_mealplans_closed = "/api/households/mealplans/closed"
+"""`/api/households/mealplans/closed`"""
 households_mealplans_copy = "/api/households/mealplans/copy"
 """`/api/households/mealplans/copy`"""
 households_mealplans_ical = "/api/households/mealplans/ical"
@@ -119,6 +121,8 @@ households_mealplans_rules = "/api/households/mealplans/rules"
 """`/api/households/mealplans/rules`"""
 households_mealplans_shopping = "/api/households/mealplans/shopping"
 """`/api/households/mealplans/shopping`"""
+households_mealplans_summary = "/api/households/mealplans/summary"
+"""`/api/households/mealplans/summary
... [157 more characters]
````
</details>

Code and generated types are in place. Now writing the tests.


**27. Bash** 
````
git checkout -q frontend/app/lib/api/types/analytics.ts && cat tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py | sed -n 270,313p; sed -n 1,80p tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py; grep -n "def unique_user\b\|def unprivileged_user\|def h2_user\|def user_tuple\|def build_unique_user" -A25 tests/fixtures/fixture_users.py | head -120; grep -n "def \|^api_routes" tests/utils/fixture_schemas.py; grep -n "admin_users\b\|^users_item_id\|admin_households_item_id\|^recipes_bulk_actions_delete\|^recipes_slug\b\|households_preferences\b\|households_shopping_lists\b\|admin_users_item_id" tests/utils/api_routes/__init__.py
````
<details><summary>result, 9810 chars</summary>

````
    def read_then_lose_the_race(self, first, last):
        entries = read(self, first, last)
        with session_context() as session:
            session.get(GroupMealPlan, entry["id"]).bought = True
            session.commit()
        return entries

    monkeypatch.setattr(RepositoryMeals, "_get_entries_starting_between", read_then_lose_the_race)

    assert shop(api_client, unique_user, on, on, list_id) == 0
    assert quantities(api_client, unique_user, list_id) == []


def test_failed_shopping_leaves_entries_not_bought(
    api_client: TestClient, unique_user: TestUser, monkeypatch: pytest.MonkeyPatch
):
    on = date(2309, 3, 1)
    list_id = new_list(api_client, unique_user)
    entry = add(api_client, unique_user, on, flour_recipe(unique_user))

    def fail(*_, **__):
        raise RuntimeError("broken")

    monkeypatch.setattr(ShoppingListService, "add_recipe_ingredients_to_list", fail)

    assert post_shopping(api_client, unique_user, on, on, list_id).status_code == 400
    assert not is_bought(api_client, unique_user, entry)


def test_shopping_tells_of_the_list_only(
    api_client: TestClient, unique_user: TestUser, monkeypatch: pytest.MonkeyPatch
):
    on = date(2300, 3, 1)
    list_id = new_list(api_client, unique_user)
    add(api_client, unique_user, on, flour_recipe(unique_user))
    events: list[EventTypes] = []

    def record(*_, **kwargs):
        events.append(kwargs["event_type"])

    monkeypatch.setattr(EventBusService, "dispatch", record)

    assert shop(api_client, unique_user, on, on, list_id) == 1
    assert events == [EventTypes.shopping_list_updated]
from datetime import UTC, date, datetime, timedelta

import pytest
from dateutil.tz import tzlocal
from fastapi.testclient import TestClient

from mealie.schema.recipe.recipe import RecipeDraft
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from mealie.services.scheduler.tasks.create_timeline_events import create_mealplan_timeline_events
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own dates


def add(api_client: TestClient, user: TestUser, entry_date: date, title: str, *, week: bool = False, **fields) -> dict:
    payload = {
        "date": entry_date.isoformat(),
        "endDate": (entry_date + timedelta(days=6)).isoformat()
... [7310 more characters]
````
</details>

**28. Bash** 
````
cat > tests/integration_tests/user_household_tests/test_group_mealplan_closing.py <<'EOF'
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.routes.households.controller_mealplan import GroupMealplanController
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# `unique_user` manages the household, `unprivileged_user` is in it without any permission, `h2_user` is in another
# household of the group. They are shared by the tests, so each one works on its own year and everything is opened
# again afterwards.

CLOSED_URL = api_routes.households_mealplans_closed


def set_closed(api_client: TestClient, user: TestUser, until: date | None):
    payload = {"closedUntil": until.isoformat() if until else None}
    return api_client.put(CLOSED_URL, json=payload, headers=user.token)


def close(api_client: TestClient, user: TestUser, until: date | None) -> int:
    response = set_closed(api_client, user, until)
    assert response.status_code == 200, response.text
    assert response.json()["closedUntil"] == (until.isoformat() if until else None)
    return response.json()["mealCount"]


def closed_until(api_client: TestClient, user: TestUser) -> str | None:
    response = api_client.get(CLOSED_URL, headers=user.token)
    assert response.status_code == 200
    assert set(response.json()) == {"closedUntil"}
    return response.json()["closedUntil"]


@pytest.fixture(autouse=True)
def open_again(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    yield
    for user in (unique_user, h2_user):
        # `h2_user` may not manage its household, so go to the repository
        user.repos.meals.household_id = user.household_id
        user.repos.meals.set_closed_until(None)


def new_recipe(user: TestUser) -> RecipeOut:
    return user.repos.recipes.create(RecipeDraft(user_id=user.user_id, group_id=user.group_id, name=random_string()))


def post_entry(api_client: TestClient, user: TestUser, on: date, *, week: bool = False, **fields):
    payload = {
        "date": on.isoformat(),
        "endDate": (on + timedelta(days=6)).isoformat() if week else None,
        "title": random_string(),
        **fields,
    }
    return api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)


def add(api_client: TestClient, user: TestUser, on: date, **fields) -> dict:
    response = post_entry(api_client, user, on, **fields)
    assert response.status_code == 201, response.text
    return response.json()


def update(api_client: TestClient, user: TestUser, entry: dict, **changes):
    return api_client.put(
        api_routes.households_mealplans_item_id(entry["id"]), json={**entry, **changes}, headers=user.token
    )


def delete(api_client: TestClient, user: TestUser, entry: dict):
    return api_client.dele
... [18899 more characters]
````
<details><summary>result, 7982 chars</summary>

````
283:def admin_users_item_id(item_id):
578:def recipes_slug(slug):
583:def recipes_slug_assets(slug):
588:def recipes_slug_assets_url(slug):
593:def recipes_slug_comments(slug):
598:def recipes_slug_duplicate(slug):
603:def recipes_slug_exports(slug):
608:def recipes_slug_exports_pdf(slug):
613:def recipes_slug_image(slug):
618:def recipes_slug_last_made(slug):
673:def users_item_id(item_id):
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade 04ac51cbe9a4 -> 1825b5225403, added recipe note to shopping list recipe ref
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade 1825b5225403 -> bcfdad6b7355, remove tool name and slug unique contraints
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade bcfdad6b7355 -> 0341b154f79a, added normalized unit and food names
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade 0341b154f79a -> dded3119c1fe, added unique constraints
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade dded3119c1fe -> ba1e4a6cfe99, added plural names and alias tables for foods and units
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade ba1e4a6cfe99 -> 2298bb460ffd, added user to shopping list
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade 2298bb460ffd -> 09aba125b57a, add OIDC auth method
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade 09aba125b57a -> d7c6efd2de42, migrate favorites and ratings to user_ratings
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade d7c6efd2de42 -> 7788478a0338, add group recipe actions
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade 7788478a0338 -> 32d69327997b, Add staple flag to foods
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade 32d69327997b -> feecc8ffb956, add households
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade feecc8ffb956 -> be568e39ffdf, added household recipe lock setting and household management user permission
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade be568e39ffdf -> 1fe4bd37ccc8, add households filter to meal plans
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade 1fe4bd37ccc8 -> 602927e1013e, 'add the rest of the schema.org nutrition properties'
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade 602927e1013e -> 86054b40fd06, added query_filter_string to cookbook and mealplan
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade 86054b40fd06 -> 3897397b4631, 'Add summary to recipe instructions'
[INFO|migration|L611] 2026-12-25T13:52:21: Running upgrade
... [5482 more characters]
````
</details>

**29. Bash** 
````
export PRODUCTION=false; uv run --frozen pytest -n 3 --dist loadfile -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_closing.py tests/integration_tests/user_household_tests/test_group_mealplan_summary.py 2>&1 | grep -E "^(E  |FAILED|tests/.*Error)|passed|failed" | head -40
````
<details><summary>result, 3158 chars</summary>

````
E           AttributeError: property 'household_id' of 'RepositoryMeals' object has no setter
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:44: AttributeError
E           AttributeError: property 'household_id' of 'RepositoryMeals' object has no setter
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:44: AttributeError
E           AttributeError: property 'household_id' of 'RepositoryMeals' object has no setter
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:44: AttributeError
E           AttributeError: property 'household_id' of 'RepositoryMeals' object has no setter
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:44: AttributeError
E           AttributeError: property 'household_id' of 'RepositoryMeals' object has no setter
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:44: AttributeError
E           AttributeError: property 'household_id' of 'RepositoryMeals' object has no setter
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:44: AttributeError
E           AttributeError: property 'household_id' of 'RepositoryMeals' object has no setter
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:44: AttributeError
E           AttributeError: property 'household_id' of 'RepositoryMeals' object has no setter
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:44: AttributeError
E           AttributeError: property 'household_id' of 'RepositoryMeals' object has no setter
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:44: AttributeError
E           AttributeError: property 'household_id' of 'RepositoryMeals' object has no setter
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:44: AttributeError
E           AttributeError: property 'household_id' of 'RepositoryMeals' object has no setter
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:44: AttributeError
E           AttributeError: property 'household_id' of 'RepositoryMeals' object has no setter
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:44: AttributeError
E           AttributeError: property 'household_id' of 'RepositoryMeals' object has no setter
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:44: AttributeError
E       AttributeError: property 'household
... [658 more characters]
````
</details>

**30. Bash** 
````
export PRODUCTION=false; python3 - <<'EOF'
p="tests/integration_tests/user_household_tests/test_group_mealplan_closing.py"
s=open(p).read()
s=s.replace('''@pytest.fixture(autouse=True)''','''def meals_of(user: TestUser) -> RepositoryMeals:
    return get_repositories(user.repos.session, group_id=user.group_id, household_id=user.household_id).meals


@pytest.fixture(autouse=True)''')
s=s.replace('''        # `h2_user` may not manage its household, so go to the repository
        user.repos.meals.household_id = user.household_id
        user.repos.meals.set_closed_until(None)''','''        # `h2_user` may not manage its household, so go to the repository
        meals_of(user).set_closed_until(None)''')
s=s.replace('''    h2_user.repos.meals.household_id = h2_user.household_id
    h2_user.repos.meals.set_closed_until(day)''','''    meals_of(h2_user).set_closed_until(day)''')
s=s.replace("h2_user.repos.meals.set_closed_until(","meals_of(h2_user).set_closed_until(")
s=s.replace("from mealie.routes.households","from mealie.repos.all_repositories import get_repositories\nfrom mealie.repos.repository_meals import RepositoryMeals\nfrom mealie.routes.households")
open(p,"w").write(s)
EOF
uv run --frozen pytest -n 3 --dist loadfile -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_closing.py tests/integration_tests/user_household_tests/test_group_mealplan_summary.py 2>&1 | grep -E "^(E  |FAILED|tests/.*Error)|passed|failed" | head -40
````
<details><summary>result, 19 chars</summary>

````
16 passed in 15.49s
````
</details>

**31. MarkChapter** 
````
{
 "title": "Verification"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**32. Bash** 
````
export PRODUCTION=false && cat > /tmp/mut.py <<'EOF'
import subprocess, pathlib
R="mealie/repos/repository_meals.py"; G="mealie/repos/meal_plan_closing.py"; U="mealie/repos/repository_users.py"
C="mealie/routes/households/controller_mealplan.py"; S="mealie/services/recipe/recipe_service.py"
M=[
(G,"day <= closed_until for day","day < closed_until for day"),
(R,"        self.require_open(current_entry.date, new_date)\n","        self.require_open(current_entry.date)\n"),
(R,"        self.require_open(current_entry.date, new_date)\n","        self.require_open(new_date)\n"),
(R,'        self.require_open(data["date"])\n',""),
(R,"        self.require_open(self._query_one(value, match_key).date)\n",""),
(R,"        self.require_open(entry.date)\n\n",""),
(R,"                raise MealPlanClosed\n\n        try:","                pass\n\n        try:"),
(R,"            for day in open_days:","            for day in days:"),
(R,"changed = copies + (targets if","changed = copies + ([] if"),
(R,"changed = copies + (targets","changed = (targets"),
(C,"        self.repo.require_open(data.date)\n",""),
(C,'@router.put("/closed", response_model=PlanClosedUpdateOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])','@router.put("/closed", response_model=PlanClosedUpdateOut)'),
(R,"                GroupMealPlan.is_planned(),\n                GroupMealPlan.date <= bounds[-1],","                GroupMealPlan.date <= bounds[-1],"),
(R,"stmt.where(GroupMealPlan.date > bounds[0])","stmt.where(GroupMealPlan.date >= bounds[0])"),
(R,"                GroupMealPlan.household_id == self.household_id,\n                GroupMealPlan.is_planned(),\n                GroupMealPlan.date <= bounds","                GroupMealPlan.is_planned(),\n                GroupMealPlan.date <= bounds"),
(S,"        meals.require_no_closed_entries_of_recipes(recipe_slugs)\n",""),
(U,"        require_no_closed_entries(self.session, GroupMealPlan.user_id == user.id)\n        self._reassign","        self._reassign"),
(U,"        require_no_closed_entries(self.session, GroupMealPlan.user_id == user.id)\n        # into","        # into"),
(U,"                raise MealPlanClosed","                pass"),
(R,"        # sorted here","        # sorted here\n        recipes.reverse()\n        return recipes\n        #"),
(R,"r.name.casefold(), r.name","r.name"),
(R,"                GroupMealPlan.date >= first,\n                GroupMealPlan.date <= last,\n                GroupMealPlan.household_id == self.household_id,\n                GroupMealPlan.is_planned(),\n            )\n            .group_by","                GroupMealPlan.date > first,\n                GroupMealPlan.date <= last,\n                GroupMealPlan.household_id == self.household_id,\n                GroupMealPlan.is_planned(),\n            )\n            .group_by"),
(R,"                GroupMealPlan.household_id == self.household_id,\n                GroupMealPlan.is_planned(),\n            )\n            .group_by","           
... [910 more characters]
````
<details><summary>result, 3520 chars</summary>

````
caught meal_plan_closing.py day <= closed_until for day => day < closed_until for day
caught repository_meals.py self.require_open(current_entry.date, new_date) => self.require_open(current_entr
caught repository_meals.py self.require_open(current_entry.date, new_date) => self.require_open(new_date)
caught repository_meals.py self.require_open(data["date"]) => 
caught repository_meals.py self.require_open(self._query_one(value, match_key).date) => 
caught repository_meals.py self.require_open(entry.date) => 
caught repository_meals.py raise MealPlanClosed          try: => pass          try:
caught repository_meals.py for day in open_days: => for day in days:
caught repository_meals.py changed = copies + (targets if => changed = copies + ([] if
caught repository_meals.py changed = copies + (targets => changed = (targets
caught controller_mealplan.py self.repo.require_open(data.date) => 
caught controller_mealplan.py @router.put("/closed", response_model=PlanClosedUpdateOut, d => @router.put("/closed", respons
caught repository_meals.py GroupMealPlan.is_planned(),                 GroupMealPlan.da => GroupMealPlan.date <= bounds[-
caught repository_meals.py stmt.where(GroupMealPlan.date > bounds[0]) => stmt.where(GroupMealPlan.date 
SURVIVED repository_meals.py GroupMealPlan.household_id == self.household_id,             => GroupMealPlan.is_planned(),   
caught recipe_service.py meals.require_no_closed_entries_of_recipes(recipe_slugs) => 
caught repository_users.py require_no_closed_entries(self.session, GroupMealPlan.user_i => self._reassign
caught repository_users.py require_no_closed_entries(self.session, GroupMealPlan.user_i => # into
caught repository_users.py raise MealPlanClosed => pass
caught repository_meals.py # sorted here => # sorted here         recipes.
caught repository_meals.py r.name.casefold(), r.name => r.name
caught repository_meals.py GroupMealPlan.date >= first,                 GroupMealPlan.d => GroupMealPlan.date > first,   
caught repository_meals.py GroupMealPlan.household_id == self.household_id,             => GroupMealPlan.is_planned(),   
caught repository_meals.py GroupMealPlan.is_planned(),             )             .group => )             .group_by
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie
... [1020 more characters]
````
</details>

One mutation survived: no test noticed if `mealCount` counted another household's meals. Fixing that.


**33. Bash** 
````
export PRODUCTION=false && python3 - <<'EOF'
p="tests/integration_tests/user_household_tests/test_group_mealplan_closing.py"
s=open(p).read()
s=s.replace('''def test_closing_counts_the_planned_entries_which_change_state(api_client: TestClient, unique_user: TestUser):''','''def test_closing_counts_the_planned_entries_which_change_state(
    api_client: TestClient, unique_user: TestUser, h2_user: TestUser
):''')
s=s.replace('''    add(api_client, unique_user, day + timedelta(days=1))

    assert close''','''    add(api_client, unique_user, day + timedelta(days=1))
    add(api_client, h2_user, day)

    assert close''')
open(p,"w").write(s)
EOF
sed -i 's/^M=\[/M_ALL=[/' /tmp/mut.py && python3 - <<'EOF'
s=open("/tmp/mut.py").read().replace("T=[","M=[m for m in M_ALL if 'GroupMealPlan.date <= bounds' in m[1] and 'household_id' in m[1]]\nT=[")
open("/tmp/mut.py","w").write(s)
EOF
python3 /tmp/mut.py; rm /tmp/mut.py /tmp/impl.py
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -8; git status --short | wc -l
uv run --frozen pytest -n 3 --dist loadfile -p no:logging tests/integration_tests/user_household_tests tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/integration_tests/recipe_tests tests/integration_tests/test_route_permissions.py tests/unit_tests 2>&1 | grep -E "^FAILED|^ERROR |passed|failed" | tail -30
````
<details><summary>result, 884 chars</summary>

````
caught repository_meals.py GroupMealPlan.household_id == self.household_id,             => GroupMealPlan.is_planned(),   
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 721 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/routes/households/controller_mealplan.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 1 error.
[*] 1 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
30
[This command modified 1 file you've previously read: mealie/repos/repository_meals.py. Call Read before editing.]
````
</details>

**34. Bash** 
````
export PRODUCTION=false && uv run --frozen ruff check --fix mealie tests 2>&1 | tail -1; git diff --stat | tail -3
timeout 590 uv run --frozen pytest -q -n 3 --dist loadfile -p no:logging tests/integration_tests/user_household_tests tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/integration_tests/test_route_permissions.py > /tmp/t1.log 2>&1; echo $?; grep -E "^FAILED|^ERROR |passed|failed|INTERNALERROR" /tmp/t1.log | tail -30; tail -5 /tmp/t1.log; ls tests/integration_tests
````
<details><summary>result, 1170 chars</summary>

````
Found 1 error (1 fixed, 0 remaining).
 specgraph/nodes/features/MEALPLAN.json          |   5 +-
 tests/utils/api_routes/__init__.py              |   4 +
 21 files changed, 292 insertions(+), 10 deletions(-)
1
FAILED tests/integration_tests/test_route_permissions.py::test_routes_declare_expected_permissions
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade b7d41c9e52a3 -> c4e8a1f07d26, add bought flag to meal plan entries
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade c4e8a1f07d26 -> d5f9b2a18c37, add meal plan closed until
[INFO|init_db|L134] 2026-12-25T14:04:38: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T14:04:38: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T14:04:38: Generating Default User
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
[This command modified 1 file you've previously read: mealie/routes/households/controller_mealplan.py. Call Read before editing.]
````
</details>

**35. Bash** 
````
grep -anE "[0-9]+ passed|[0-9]+ failed|short test summary" /tmp/t1.log | tail; sed -n 55,100p tests/integration_tests/test_route_permissions.py; grep -a -A15 "def test_routes_declare_expected_permissions" tests/integration_tests/test_route_permissions.py
````
<details><summary>result, 2928 chars</summary>

````
27:=========================== short test summary info ============================
        "POST    /api/groups/ai-providers/providers/{provider_id}/test",
        "GET     /api/groups/ai-providers/prompts",
        "PUT     /api/groups/ai-providers/prompts/{prompt_name}",
        "DELETE  /api/groups/ai-providers/prompts/{prompt_name}",
        "GET     /api/groups/ai-providers/settings",
        "PUT     /api/groups/ai-providers/settings",
        "PUT     /api/groups/preferences",
        "GET     /api/households/members",
        "PUT     /api/households/permissions",
    },
    Perm.GROUP_INVITE: {
        "POST    /api/households/invitations",
        "POST    /api/households/invitations/email",
    },
    Perm.HOUSEHOLD_MANAGE: {
        "GET     /api/households/events/notifications",
        "POST    /api/households/events/notifications",
        "GET     /api/households/events/notifications/{item_id}",
        "PUT     /api/households/events/notifications/{item_id}",
        "DELETE  /api/households/events/notifications/{item_id}",
        "POST    /api/households/events/notifications/{item_id}/test",
        "POST    /api/households/mealplans/ical",
        "DELETE  /api/households/mealplans/ical",
        "POST    /api/households/mealplans/{item_id}/accept",
        "PUT     /api/households/preferences",
        "GET     /api/households/webhooks",
        "POST    /api/households/webhooks",
        "POST    /api/households/webhooks/rerun",
        "GET     /api/households/webhooks/{item_id}",
        "PUT     /api/households/webhooks/{item_id}",
        "DELETE  /api/households/webhooks/{item_id}",
        "POST    /api/households/webhooks/{item_id}/test",
    },
}


def declared_route_permissions() -> dict[Perm, set[str]]:
    # FastAPI includes routers lazily, so `app.routes` holds the included routers rather than their routes.
    declared: dict[Perm, set[str]] = {}
    for route in iter_route_contexts(app.routes):
        if not isinstance(route.route, APIRoute):
            continue

        for dependency in route.dependant.dependencies:
            if isinstance(dependency.call, RequirePermission):
                for method in route.methods or ():
def test_routes_declare_expected_permissions():
    assert declared_route_permissions() == EXPECTED_ROUTE_PERMISSIONS


EXPECTED_ROUTES = sorted(route for routes in EXPECTED_ROUTE_PERMISSIONS.values() for route in routes)


def call_route(api_client: TestClient, route: str, user: TestUser):
  
... [428 more characters]
````
</details>

**36. Bash** 
````
export PRODUCTION=false && sed -i 's|        "DELETE  /api/households/mealplans/ical",|&\n        "PUT     /api/households/mealplans/closed",|' tests/integration_tests/test_route_permissions.py && sed -n 27,32p /tmp/t1.log | cut -c1-200
timeout 590 uv run --frozen pytest -n 3 --dist loadfile -p no:logging tests/integration_tests/user_household_tests tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/integration_tests/test_spa.py --junitxml=/tmp/j.xml > /tmp/t1.log 2>&1; echo $?; grep -ao '<testsuite [^>]*>' /tmp/j.xml | grep -o 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"'
````
<details><summary>result, 685 chars</summary>

````
=========================== short test summary info ============================
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:263: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:284: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:292: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:313: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:321: requires ldap service in github actions
0
errors="0" failures="0" skipped="9" tests="598"
````
</details>

**37. Bash** 
````
export PRODUCTION=false && ls tests; timeout 595 uv run --frozen pytest -n 3 --dist loadfile -p no:logging tests/integration_tests/user_recipe_tests tests/integration_tests/user_group_tests tests/integration_tests/public_explorer_tests tests/integration_tests/category_tag_tool_tests tests/integration_tests/test_repository_factory.py tests/integration_tests/test_validators.py tests/unit_tests --junitxml=/tmp/j2.xml > /tmp/t2.log 2>&1; echo $?; grep -ao '<testsuite [^>]*>' /tmp/j2.xml | grep -o 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"'; grep -a "^FAILED\|^ERROR " /tmp/t2.log | head
````
<details><summary>result, 1236 chars</summary>

````
__init__.py
conftest.py
data
e2e
fixtures
integration_tests
multitenant_tests
unit_tests
utils
1
errors="2" failures="20" skipped="8" tests="3441"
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
````
</details>

**38. Bash** 
````
export PRODUCTION=false && grep -a "^FAILED\|^ERROR " /tmp/t2.log | grep -v test_nlp_parser | cut -c1-200; grep -a "test_nlp_parser.py::test_nlp_parser\[test_ingredient0" /tmp/t2.log | head -2 | cut -c1-300; grep -a "^E  " /tmp/t2.log | sort | uniq -c | sort -rn | head -8 | cut -c1-200
git stash -u -q && timeout 300 uv run --frozen pytest -n 3 --dist loadfile -p no:logging tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py tests/unit_tests/core/security/providers/test_openid_provider.py tests/unit_tests/test_oidc_native_client.py $(grep -a "^FAILED\|^ERROR " /tmp/t2.log | grep -v test_nlp_parser | awk '{print $2}' | cut -d: -f1 | sort -u) > /tmp/t3.log 2>&1; echo $?; git stash pop -q; grep -a "^FAILED\|^ERROR " /tmp/t3.log | wc -l; grep -a "^FAILED\|^ERROR " /tmp/t3.log | grep -v test_nlp_parser | cut -c1-200; git status --short | wc -l
````
<details><summary>result, 1027 chars</summary>

````
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient0]
    160 E       
     80 E       **********************************************************************
     40 E       LookupError: 
     40 E         Searched in:
     40 E         Resource 'averaged_perceptron_tagger_eng' not found.
     40 E         Please use the NLTK Downloader to obtain the resource:
     40 E         For more information see: https://www.nltk.org/data.html
     40 E         Attempted to load 'taggers/averaged_perceptron_tagger_eng/averaged_perceptron_tagger_eng.classes.json'
1
22
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
31
````
</details>

The only other failures (20 ingredient-parser tests with missing NLTK data, and 2 OIDC errors) also happen on the untouched base. Finishing the graph checks now.


**39. Bash** 
````
export PRODUCTION=false && F=tests/integration_tests/user_household_tests/test_group_mealplan_closing.py
ursus show MP-CASCADE MP-REORDER --checks | head -30
ursus edit MP-CASCADE --verification "uv run --frozen pytest $F -k 'recipe_planned or user_with_meals'" --assert "a recipe or user with an entry on a closed day is not deleted: 409, nothing removed" 2>&1 | tail -3
ursus edit MP-REORDER --verification "uv run --frozen pytest $F -k reorder" --assert "a closed list passes only unchanged and is not rewritten" 2>&1 | tail -3
ursus check --strict; ursus fmt --check; echo fmt=$?; ursus context --since HEAD --checks
````
<details><summary>result, 7656 chars</summary>

````
# MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries

uv run --frozen pytest tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_multiple_mealplans_and_shopping_lists
  - a user with several entries can be deleted
# By hand: Plan a recipe, delete the recipe, read the entry.; Plan an entry, delete its user, list the household's plan.. Expected: The entries are gone.
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_ownership.py -k recipe
  - 403 and recipe and entries stay, single and bulk deletion

# MP-REORDER [behavior]: Reordering days and weeks

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py -k 'reorder'
  - order within and across days and weeks is as given, with 200 and mealCount
# By hand: Send a reorder that omits an entry of a given list.; Send an empty request, a list twice and an id twice.; Watch a subscribed notifier.. Expected: 409, then 422 each; nothing changes and nobody is notified.
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_ownership.py -k reorder
  - 403 and nothing moved; reordering within a list is allowed
edited
edited
ok: 0 error(s), 0 warning(s)
fmt=0
# Checks of the nodes

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_slice_mealplans_week_entries tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_mealplan_today_skips_week_entries tests/unit_tests/services_tests/scheduler/tasks/test_post_webhook.py::test_get_meals_by_date_range_skips_week_entries tests/integration_tests/user_household_tests/test_group_mealplan_ical.py::test_ical_feed_date_range_entry tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries  # DEC-WEEK-ENTRIES
  - the list leaves week entries out unless asked
  - today and webhooks leave them out
  - the feed shows the whole week
  - a copy takes them along
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py -k 'reorder'  # MP-REORDER
  - order within and across days and weeks is as given, with 200 and mealCount
# By hand: Send a reorder that omits an entry of a given list.; Send an empty request, a list twice and an id twice.; Watch a subscribed notifier.. Expected: 409, then 422 each; nothing changes and nobody is notified.  (MP-REORDER)
uv run --frozen pytest tests/in
... [5156 more characters]
````
</details>

**40. Bash** 
````
export PRODUCTION=false && git diff mealie/routes/households/controller_mealplan.py | head -80; uv run --frozen ruff format --check mealie tests | tail -1; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie | tail -1; timeout 500 uv run --frozen pytest -n 3 -p no:logging tests/multitenant_tests --junitxml=/tmp/j3.xml >/tmp/t4.log 2>&1; echo $?; grep -ao 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"' /tmp/j3.xml; timeout 500 uv run --frozen pytest -n 3 --dist loadfile -p no:logging tests/integration_tests/user_household_tests tests/integration_tests/test_route_permissions.py --junitxml=/tmp/j4.xml >/tmp/t5.log 2>&1; echo $?; grep -ao 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"' /tmp/j4.xml; git status --short
````
<details><summary>result, 5464 chars</summary>

````
diff --git a/mealie/routes/households/controller_mealplan.py b/mealie/routes/households/controller_mealplan.py
index 1887b52..8a9e2c3 100644
--- a/mealie/routes/households/controller_mealplan.py
+++ b/mealie/routes/households/controller_mealplan.py
@@ -4,6 +4,7 @@ from uuid import UUID
 
 from dateutil.tz import tzlocal
 from fastapi import APIRouter, Depends, HTTPException, Request
+from pydantic import ValidationError
 
 from mealie.core.exceptions import (
     MealPlanEntriesChanged,
@@ -21,6 +22,9 @@ from mealie.routes.households.controller_shopping_lists import publish_list_item
 from mealie.schema import mapper
 from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
 from mealie.schema.meal_plan.new_meal import (
+    PlanClosedOut,
+    PlanClosedUpdate,
+    PlanClosedUpdateOut,
     PlanEntryCopyCreate,
     PlanEntryCopyOut,
     PlanEntryPagination,
@@ -29,6 +33,8 @@ from mealie.schema.meal_plan.new_meal import (
     PlanEntryShoppingCreate,
     PlanEntryShoppingOut,
     PlanEntryType,
+    PlanStretch,
+    PlanSummaryOut,
     RandomPlanEntryCreate,
 )
 from mealie.schema.meal_plan.plan_rules import PlanRulesDay
@@ -54,6 +60,14 @@ MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
 """Notification message translation keys per operation, as `(day entry key, date range entry key)`"""
 
 
+def summary_stretch(start_date: date, end_date: date) -> PlanStretch:
+    try:
+        return PlanStretch(start_date=start_date, end_date=end_date)
+    except ValidationError as e:
+        detail = e.errors(include_context=False, include_input=False, include_url=False)
+        raise HTTPException(status_code=422, detail=detail) from None
+
+
 @controller(router)
 class GroupMealplanController(BaseCrudController):
     @cached_property
@@ -217,6 +231,7 @@ class GroupMealplanController(BaseCrudController):
         Refer to the meal plan settings routes for more information on how rules can be applied
         to the random meal selector.
         """
+        self.repo.require_open(data.date)
         random_recipes = self._get_random_recipes_from_mealplan(data.date, data.entry_type, end_date=data.end_date)
         if not random_recipes:
             raise not_found(self.t("mealplan.no-recipes-match-your-rules"))
@@ -331,6 +346,21 @@ class GroupMealplanController(BaseCrudController):
 
         return result
 
+    @router.get("/closed", response_model=PlanClosedOut)
+    def get_closed(self
... [2964 more characters]
````
</details>

**41. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Code generation without mise** (minor). `dev/code-generation/main.py` failed: it needs `PRODUCTION` set, `json2ts` (not installed) and `pnpm lint` with a prepared Nuxt (`frontend/.nuxt` missing). Wanted: one command that runs here. Did: installed `json-schema-to-typescript@16.0.0` (the version in mise.toml) from npm into a temporary folder in the repo, deleted it afterwards; ran the generators one by one with `PRODUCTION=false`.
- **Code generation noise** (minor). The schema export generator reordered eight `__init__.py` files I had not touched, and without the lint step `analytics.ts` changed one header line. Did: reverted these. So the POL-CODEGEN check (`main.py && git diff --exit-code`) cannot pass on this workstation, and the TypeScript lint did not run.
- **POL-MP-COUNT and closing** (minor, guess). Unclear whether `PUT /closed` "acts on several meals". Did: it answers `mealCount`, the planned meals it closed or opened.
- **POL-MP-STRETCH and the summary** (major, owner should look). The request names no maximum, the hard rule allows 31 days. Did: kept the rule, so a year cannot be summarized in one call.
- **Existing test failures** (minor). 20 `test_nlp_parser` tests (NLTK data missing) and 2 OIDC logging tests fail with and without my change.
EOF
cd /work/mealie && git add -A && git commit -q -F - <<'EOF'
feat: close past days of the meal plan, summarize planned recipes

`PUT /api/households/mealplans/closed` closes the plan up to and including
a day, and `GET` on the same address returns that day. Nothing on closed
days can be changed, also not by deleting a recipe or a user or by moving a
user to another household; such a request answers 409 and does nothing.
A migration adds the column.

`GET /api/households/mealplans/summary` counts how often each recipe is
planned in a stretch of days.

Release note: A household manager can now close the meal plan up to a day,
and the API reports which recipes are planned most often.

Open decisions:
- The summary takes at most 31 days, as every stretch of the plan does. Alternative: exempt the summary for longer periods. (ST-SUMMARY, POL-MP-STRETCH)
- `PUT /closed` answers `mealCount`, the planned meals it closed or opened. Alternative: only `closedUntil`. (CL-CLOSE, POL-MP-COUNT)
- Suggestions on closed days are frozen too, and they block deleting their recipe. Alternative: leave suggestions free. (POL-MP-CLOSED)
- A recipe or user with a meal on a closed day of any concerned household cannot be deleted. Alternative: delete and keep or drop the meal. (POL-MP-CLOSED, MP-CASCADE; old MP-CASCADE wording removed the entries in every case)
- Moving a user to another household is refused if their meals would leave or enter closed days. (POL-MP-CLOSED)
- Shopping still marks meals of closed days as bought, so nothing is bought twice. (POL-MP-CLOSED, POL-MP-BOUGHT)
- A reorder may name a closed list that stays exactly as it 
... [698 more characters]
````
<details><summary>result, 1357 chars</summary>

````
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
Changed: DEC-WEEK-ENTRIES, MP-REORDER, MP-CASCADE, MP-CLOSING, MP-STATS, POL-MP-CLOSED, CL-CLOSE, ST-SUMMARY
Changed, but not in what they say: MEALPLAN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-WEEK-ENTRIES	Week entries are not handed to whoever expects entries of a day	binds 33 nodes
POL-MP-CLOSED	Closed days of the plan do not change	binds 34 nodes

Other rules on the nodes that these bind. Does a changed rule contradict one of them (`ursus show ID`)?
POL-TENANT	Groups and households are isolated
POL-I18N	Only the en-US texts are edited by hand
POL-CODEGEN	Generated types and exports follow the schemas
POL-MIGRATIONS	Database changes come with migrations for both databases
POL-MP-OWNER	An entry belongs to the household of its user
POL-MP-ORDER	The order a household gave its meals stays
POL-MP-SUGGESTION	A suggestion is not planned
POL-MP-REFUSAL	A refusal about the meal plan says why
POL-MP-STRETCH	A stretch of the plan is at most 31 days
POL-MP-COUNT	A call on several meals says how many
POL-MP-BOUGHT	Nothing of the plan is bought twice

mealie/lang/messages/en-US.json
398037f feat: close past days of the meal plan, summarize planned recipes
````
</details>

I built closing the plan and the "what we eat most" summary, backend only, and committed both with their graph nodes as one commit (`398037f`).

**What's there**
- **Closing:** `PUT /closed` (needs household management) and `GET /closed`, plus a migration for the new column. Changes to closed days get 409 with a message, and nothing is carried out.
- **Indirect changes:** the same refusal covers deleting a recipe or a user, and moving a user to another household, when that would touch closed days.
- **Summary:** `GET /summary` returns each planned recipe with its count, most frequent first, then by name. Suggestions and entries without a recipe aren't counted.

**Please check this one:** the summary covers **at most 31 days**, because the project has a hard rule that every stretch of the plan is limited to that. If you want monthly or yearly totals, the summary needs an exception to the rule.

**Other things I decided for you**
- Suggestions on closed days are frozen too, and they block deleting their recipe.
- A user with meals on closed days can't be deleted until the plan is reopened.
- Shopping still marks closed meals as bought, so nothing gets bought twice.
- A reorder may include a closed day if that day stays exactly as it is.
- A copy that neither adds to nor removes from a closed day is allowed.
- `PUT /closed` also returns `mealCount`, the number of meals it closed or opened, following the rule for calls that act on several meals.
- A week meal counts in the summary on the day its week starts.

The commit message lists these with their alternatives.

**Checks**

| Check | Result |
|---|---|
| Household, user, admin, route permission, OpenAPI and SPA tests | 598 run, 0 failures, 9 skipped |
| Household and route permission tests, final rerun | 443 passed |
| Multitenant tests | 10 passed |
| Recipe, group, explorer, category and unit tests | 22 of 3441 failed, 8 skipped |
| Ruff format and lint, mypy | clean |
| `ursus check --strict`, `ursus sync` | ok |

- **The 22 failures:** they also happen without my change (20 ingredient parser tests missing NLTK data, 2 OIDC logging tests).
- **Tests catch breakage:** I deliberately broke the new rules one at a time. One break went unnoticed (`mealCount` counting another household's meals), so I added a test for it.
- **Not run:** nothing was tried on PostgreSQL or through the frontend lint and type check.
- **Code generation:** it only partly works on this machine. I generated the TypeScript types without the lint step and reverted unrelated reordering it caused.

The work log is in `/work/handoff/worklog.md`.
