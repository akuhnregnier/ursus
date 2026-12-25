# 1 / s2


**1. Bash** 
````
git status --short && git log --oneline | head -5 && ls . specgraph .claude/skills /work/handoff /opt/ursus/docs && cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16688 chars</summary>

````
7286461 feat: add suggested meals to the meal plan
5aef357 Initial commit
.:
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

.claude/skills:
frontend-e2e
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review

/opt/ursus/docs:
cli.md
concepts.md
constraints.md
edge-types.md
ethos.md
examples
index.md
layers.md
minimalism.md
node-types.md
skills.md
validation.md
workflow.md

/work/handoff:

specgraph:
graph.json
nodes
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (
... [14188 more characters]
````
</details>

**2. Bash** 
````
ursus context --outline
````
<details><summary>result, 6160 chars</summary>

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
      MP-CREATE [behavior]: Adding an entry places it by meal type
      MP-DELETE [behavior]: Removing an entry
      MP-LIST [behavior]: Listing the plan
      MP-REORDER [behavior]: Reordering days and weeks
      MP-TODAY [behavior]: Today's meals
      MP-UPDATE [behavior]: Changing an entry; moving it places it anew
    MP-RANDOM [feature]: Random meals and plan rules
      RU-MANAGE [behavior]: A household keeps plan rules
      RU-RANDOM [behavior]: A random meal obeys the matching rules
    MP-SUGGEST [feature]: Suggested meals
      SG-ACCEPT [behavior]: Accepting a suggestion
      SG-SUGGEST [behavior]: Suggesting a meal
    MP-USES [feature]: What acts on the plan
      MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries
      MP-HISTORY [behavior]: Planned recipes enter the recipe history
      MP-ICAL [behavior]: The calendar feed shows the plan
      MP-ICAL-TOKEN [behavior]: The feed is off until a household manager enables it
      MP-WEBHOOK [behavior]: Webhooks send the planned meals
    POL-MP-REFUSAL [policy]: A refusal about the meal plan says why
    POL-MP-SUGGESTION [policy]: A suggestion is not planned

# Rules that bind them

## POL-TENANT [policy, hard]: Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

Binds: all of them

## POL-I18N [policy, hard]: Only the en-US texts are edited by hand

A new or changed text is added to
... [3660 more characters]
````
</details>

**3. Bash** 
````
ursus context CP-LIMITS CP-COPY CP-APPEND CP-ATOMIC CP-NOTIFY CP-SKIP CP-REPLACE MP-CREATE MP-LIST DOM-ENTRY
````
<details><summary>result, 9358 chars</summary>

````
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

# CP-ATOMIC [behavior]: A copy is all or nothing, of the plan as it was

Source and target may overlap: what is copied is the plan as it was before the copy. If anything fails, the plan is unchanged.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-NOTIFY [behavior]: A whole copy sends one notification

Whoever subscribes to new meal plan entries gets one notification for a whole copy, naming the number of entries and the first and last target day, not one per entry, and none if nothing was created or the copy failed.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-SKIP [behavior]: Copy mode skip leaves days with entries alone

With mode skip, a target day that already has day entries gets no copies and is listed in skippedDays. Day and week lists are judged separately: a week entry does not occupy its day, week entries are not copied onto a date where a week entry already starts, and such a date is not listed in skippedDays.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-REPLACE [behavior]: Copy mode replace clears the target days first

With mode replace, the household's entries dated on the target days, day and week entries of any member, are removed first, also when there is n
... [6858 more characters]
````
</details>

**4. Bash** 
````
ursus context MP-UPDATE MP-REORDER SG-ACCEPT SG-SUGGEST RU-RANDOM MP-COPY
````
<details><summary>result, 8560 chars</summary>

````
# MP-UPDATE [behavior]: Changing an entry; moving it places it anew

PUT /api/households/mealplans/{id} changes an entry. If its date changes, or it turns from a day entry into a week entry or back, it is placed in the new list by meal type like a new entry. Otherwise it keeps its position, also when its meal type changes. A recipe of another group answers 404. A suggestion is moved without being placed by meal type. Subscribers to changed entries are notified of a planned entry, not of a suggestion.

Rules: the shared ones
In: MP-ENTRIES
Implements: DOM-ENTRY

# MP-REORDER [behavior]: Reordering days and weeks

PUT /api/households/mealplans/reorder takes lists (a date, day or week) with the ids of their entries in the wanted order; entries may move between the given lists, lists not given stay as they are, and it answers 204. The ids must be exactly the entries now in those lists, otherwise 409 and nothing changes. No list, a list given twice or an id given twice answers 422. Without the permission to manage the household, a reorder that puts somebody else's entry into another list answers 403. Nobody is notified.

Rules: the shared ones
In: MP-ENTRIES
Implements: DOM-ENTRY

# SG-ACCEPT [behavior]: Accepting a suggestion

POST /api/households/mealplans/{id}/accept turns a suggestion into a planned entry and answers with it; that takes the permission to manage the household, otherwise 403. The entry keeps its user and is placed in its list by meal type like a new entry. An entry that is not a suggestion answers 409, an unknown one 404. Subscribers to new meal plan entries are notified.

Rules: the shared ones
In: MP-SUGGEST
Implements: DOM-ENTRY
Depends on: SG-SUGGEST

# SG-SUGGEST [behavior]: Suggesting a meal

POST /api/households/mealplans with suggested true (default false) adds a suggestion, which every member of the household may do. Every entry the API returns has the field suggested. Suggesting notifies nobody. Only accepting turns a suggestion into a planned entry: changing it leaves the field as it is.

Rules: the shared ones
In: MP-SUGGEST
Implements: DOM-ENTRY

# RU-RANDOM [behavior]: A random meal obeys the matching rules

POST /api/households/mealplans/random (date, optional endDate, meal type, dinner by default) adds one random recipe that satisfies all of the household's rules for that weekday or all days and that meal type or all types. A week entry matches only rules for all days. Recipes of every household of the group qualify unless a r
... [6060 more characters]
````
</details>

**5. Bash** 
````
ls mealie/routes/households mealie/schema/meal_plan mealie/services/household_services mealie/db/models/household mealie/repos tests/integration_tests/user_household_tests; cat mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan/new_meal.py mealie/db/models/household/mealplan.py mealie/repos/repository_meals.py
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (40.8KB). Full output saved to: /root/.claude/projects/-work-mealie/3352224c-9491-430c-87f0-42bf84ae5ce3/tool-results/bnftmiy4n.txt

Preview (first 2KB):
mealie/db/models/household:
__init__.py
cookbook.py
events.py
household.py
household_to_recipe.py
invite_tokens.py
mealplan.py
preferences.py
recipe_action.py
shopping_list.py
webhooks.py

mealie/repos:
__init__.py
_recipe_suggestions.py
_utils.py
all_repositories.py
public_visibility.py
repository_ai_provider.py
repository_cookbooks.py
repository_factory.py
repository_foods.py
repository_generic.py
repository_group.py
repository_household.py
repository_meal_plan_rules.py
repository_meals.py
repository_recipes.py
repository_shopping_list.py
repository_units.py
repository_users.py
seed

mealie/routes/households:
__init__.py
controller_cookbooks.py
controller_group_notifications.py
controller_group_recipe_actions.py
controller_household_self_service.py
controller_invitations.py
controller_mealplan.py
controller_mealplan_ical.py
controller_mealplan_rules.py
controller_shopping_lists.py
controller_webhooks.py

mealie/schema/meal_plan:
__init__.py
mealplan_ical.py
new_meal.py
plan_rules.py

mealie/services/household_services:
__init__.py
household_service.py
mealplan_ical_service.py
shopping_lists.py

tests/integration_tests/user_household_tests:
test_group_cookbooks.py
test_group_invitation.py
test_group_mealplan.py
test_group_mealplan_copy.py
test_group_mealplan_ical.py
test_group_mealplan_ownership.py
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
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import (
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
...
</persisted-output>
````
</details>

**6. Bash** 
````
cat mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 20495 chars</summary>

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
        return get_repositories(self.session, group_id=self.group_id, household_id=None)
... [17995 more characters]
````
</details>

**7. Bash** 
````
cat mealie/db/models/household/mealplan.py mealie/repos/repository_meals.py; ls mealie/services mealie/services/meal_plan 2>/dev/null; grep -rn "mealplan\|meal_plan\|GroupMealPlan\|\.meals\b" mealie --include=*.py -il | grep -v alembic/versions
````
<details><summary>result, 21178 chars</summary>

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

  
... [18678 more characters]
````
</details>

**8. Bash** 
````
cat mealie/services/household_services/shopping_lists.py; cat mealie/routes/households/controller_shopping_lists.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (42.4KB). Full output saved to: /root/.claude/projects/-work-mealie/3352224c-9491-430c-87f0-42bf84ae5ce3/tool-results/b3stqb868.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**9. Bash** 
````
sed -n 40,700p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 28696 chars</summary>

````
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

        # check if units match or if they're compatable
        if item1.unit_id != item2.unit_id:
            item1_unit = self._unit_of(item1)
            item2_unit = self._unit_of(item2)
            if not (item1_unit and item1_unit.standard_unit):
                return False
            if not (item2_unit and item2_unit.standard_unit):
                return False

            uc = UnitConverter()
            if not uc.can_convert(item1_unit.standard_unit, item2_unit.standard_unit):
                return False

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
         
... [26196 more characters]
````
</details>

**10. Bash** 
````
cat mealie/routes/households/controller_shopping_lists.py; grep -n "class ShoppingListAddRecipeParams\b" -A20 mealie/schema/household/group_shopping_list.py; grep -n "Bulk(ShoppingListAddRecipeParams)\|class ShoppingListAddRecipeParamsBulk" -A8 mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 13196 chars</summary>

````
from collections.abc import Callable
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParams,
    ShoppingListAddRecipeParamsBulk,
    ShoppingListCreate,
    ShoppingListItemCreate,
    ShoppingListItemOut,
    ShoppingListItemPagination,
    ShoppingListItemsCollectionOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListMultiPurposeLabelUpdate,
    ShoppingListOut,
    ShoppingListPagination,
    ShoppingListRemoveRecipeParams,
    ShoppingListSave,
    ShoppingListSummary,
    ShoppingListUpdate,
)
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import SuccessResponse
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventShoppingListData,
    EventShoppingListItemBulkData,
    EventTypes,
)
from mealie.services.household_services.shopping_lists import ShoppingListService

item_router = APIRouter(prefix="/households/shopping/items", tags=["Households: Shopping List Items"])


def publish_list_item_events(publisher: Callable, items_collection: ShoppingListItemsCollectionOut) -> None:
    items_by_list_id: dict[UUID4, list[ShoppingListItemOut]]
    if items_collection.created_items:
        items_by_list_id = {}
        for item in items_collection.created_items:
            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)

        for shopping_list_id, items in items_by_list_id.items():
            publisher(
                EventTypes.shopping_list_updated,
                document_data=EventShoppingListItemBulkData(
                    operation=EventOperation.create,
                    shopping_list_id=shopping_list_id,
                    shopping_list_item_ids=[item.id for item in items],
                ),
                # since these are all the same shopping list, they share a group_id and household_id
                group_id=items[0].group_id,
                household_id=items[0].household_id,
            )

    if items_collection.updated_items:
        items_by_list_id = {}
        for item in items_collection.updated_items:
            items_by_list_id.setdefault(item.shoppi
... [10696 more characters]
````
</details>

**11. Bash** 
````
cat mealie/repos/repository_generic.py | sed -n 1,330p; grep -rn "class HouseholdRepositoryGeneric" -A25 mealie/repos/repository_generic.py; cat mealie/core/exceptions.py
````
<details><summary>result, 15016 chars</summary>

````
from __future__ import annotations

import random
from collections.abc import Iterable
from datetime import UTC, datetime
from math import ceil
from typing import Any

from fastapi import HTTPException
from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, Select, case, delete, func, inspect, nulls_first, nulls_last, select
from sqlalchemy.orm.session import Session

from mealie.core.root_logger import get_logger
from mealie.db.models._model_base import SqlAlchemyBase
from mealie.schema._mealie import MealieModel
from mealie.schema.response.pagination import (
    OrderByNullPosition,
    OrderDirection,
    PaginationBase,
    PaginationQuery,
    RequestQuery,
)
from mealie.schema.response.query_search import SearchFilter
from mealie.services.query_filter.builder import NonFilterableValueError, QueryFilterBuilder

from ._utils import NotSet


class RepositoryGeneric[Schema: MealieModel, Model: SqlAlchemyBase]:
    """A Generic BaseAccess Model method to perform common operations on the database

    Args:
        Schema: Represents the Pydantic Model
        Model: Represents the SqlAlchemyModel Model

    Subclasses that coerce their own input (to set slugs, owners and so on) narrow the
    accepted input of create, update and patch to their own schema. Those overrides
    carry `# type: ignore[override]` on purpose.
    """

    session: Session

    _group_id: UUID4 | None = None
    _household_id: UUID4 | None = None

    def __init__(
        self,
        session: Session,
        primary_key: str,
        sql_model: type[Model],
        schema: type[Schema],
    ) -> None:
        self.session = session
        self.primary_key = primary_key
        self.model = sql_model
        self.schema = schema

        self.logger = get_logger()

    @property
    def group_id(self) -> UUID4 | None:
        return self._group_id

    @property
    def household_id(self) -> UUID4 | None:
        return self._household_id

    @property
    def column_aliases(self) -> dict[str, ColumnElement]:
        return {}

    def _random_seed(self) -> str:
        return str(datetime.now(tz=UTC))

    def _log_exception(self, e: Exception) -> None:
        self.logger.error(f"Error processing query for Repo model={self.model.__name__} schema={self.schema.__name__}")
        self.logger.error(e)

    def _query(self, override_schema: type[MealieModel] | None = None, with_options=True):
        q = select(self.model)
        if with_options:
        
... [12516 more characters]
````
</details>

**12. Bash** 
````
ursus context MP-RANDOM MP-USES MP-HISTORY MP-ICAL MP-WEBHOOK MP-DELETE --rule-titles 2>&1 | head -60; grep -rn "get_meals_by_date_range\|end_date\|start_date" mealie/routes mealie/schema mealie/services --include=*.py | grep -v "controller_mealplan.py\|new_meal.py" ; grep -n "" mise.toml | grep -A6 "dev:generate\|py:migrate\|py:check\|py:mypy\|py:lint"; ls mealie/alembic/versions | tail -3
````
<details><summary>result, 5104 chars</summary>

````
# MP-RANDOM [feature]: Random meals and plan rules

The product picks a recipe for the plan, limited by the household's rules.

Rules: the shared ones
In: MEALPLAN
Contains: RU-MANAGE, RU-RANDOM

# MP-USES [feature]: What acts on the plan

Calendar feed, webhooks, recipe history, and what happens to entries when what they hang on is deleted.

Rules: the shared ones
In: MEALPLAN
Contains: MP-CASCADE, MP-HISTORY, MP-ICAL, MP-ICAL-TOKEN, MP-WEBHOOK

# MP-HISTORY [behavior]: Planned recipes enter the recipe history

A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back. A recipe already made today gets nothing more.

Rules: the shared ones
In: MP-USES
Implements: DOM-ENTRY

# MP-ICAL [behavior]: The calendar feed shows the plan

GET /api/households/mealplans/ical/{token} needs no login and returns the household's plan as an iCal calendar: day and week entries dated within the last 90 days or later. Query parameters choose meal types, whether entries without a recipe appear, time zone, language, start time per meal type, duration, and templates for title and description. A day entry whose type has a start time is timed; every other entry is an all-day event.

Rules: the shared ones
In: MP-USES
Implements: DOM-ENTRY

# MP-WEBHOOK [behavior]: Webhooks send the planned meals

An enabled webhook of a household receives, at its scheduled time of day, the household's day entries for the dates since the previous run up to now. Without entries nothing is sent.

Rules: the shared ones
In: MP-USES
Implements: DOM-ENTRY

# MP-DELETE [behavior]: Removing an entry

DELETE /api/households/mealplans/{id} removes the entry and answers with it. Subscribers to deleted entries are notified of a planned entry, not of a suggestion.

Rules: the shared ones
In: MP-ENTRIES
Implements: DOM-ENTRY

# Binding: contracts

## DOM-ENTRY [domain]: Meal plan entry: a meal on a day or in a week

An entry has a date, a meal type, a recipe or a title (with optional text), and a recipe scale greater than 0 (default 1). The meal types, in their order, are breakfast, lunch, dinner, side, snack, drink, dessert. An entry is either a day entry (no end date) or a week entry, whose end date is exactly 6 days after its date; no other stretch exists. The recipe may be of any household of the group, never of another group. An entry is either planned or a su
... [2604 more characters]
````
</details>

I've read the graph and the meal plan and shopping list code. Now checking what else works on a stretch of the plan, since the 31-day limit applies to all of those.


**13. Bash** 
````
cat mealie/routes/households/controller_webhooks.py mealie/services/scheduler/tasks/post_webhooks.py; sed -n 120,200p mealie/services/event_bus_service/event_bus_listeners.py; cat mealie/routes/households/controller_mealplan_ical.py; sed -n 225,300p mealie/services/household_services/mealplan_ical_service.py; grep -n "class\|date\|days" mealie/schema/meal_plan/mealplan_ical.py | head -40
````
<details><summary>result, 15780 chars</summary>

````
from datetime import UTC, datetime
from functools import cached_property

from fastapi import APIRouter, BackgroundTasks, Depends
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, require
from mealie.schema import mapper
from mealie.schema.household.webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.scheduler.tasks.post_webhooks import post_group_webhooks, post_test_webhook

router = APIRouter(prefix="/households/webhooks", tags=["Households: Webhooks"])


@controller(router)
class ReadWebhookController(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.webhooks

    @property
    def mixins(self) -> HttpRepo:
        return HttpRepo[WebhookCreate, WebhookSave, WebhookCreate](self.repo, self.logger)

    @router.get("", response_model=WebhookPagination, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=WebhookOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=WebhookOut, status_code=201, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def create_one(self, data: WebhookCreate):
        save = mapper.cast(data, WebhookSave, group_id=self.group_id, household_id=self.household_id)
        return self.mixins.create_one(save)

    @router.post("/rerun", dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def rerun_webhooks(self):
        """Manually re-fires all previously scheduled webhooks for today"""

        start_time = datetime.min.time()
        start_dt = datetime.combine(datetime.now(UTC).date(), start_time)
        post_group_webhooks(start_dt=start_dt, group_id=self.group.id, household_id=self.household.id)

    @router.get("/{item_id}", response_model=WebhookOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)

    @router.post("/{item_id}/test", dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def test_one(self, item_id: UUID4, bg_tasks: BackgroundTasks):
        webhoo
... [13280 more characters]
````
</details>

**14. Bash** 
````
sed -n '/Writing Style/,+40p' CONTRIBUTING.md; cat mealie/db/models/_model_utils/auto_init.py | sed -n 80,230p; grep -n "def not_found" -A12 mealie/routes/_base/permissions.py; grep -n '"mealplan"' -A20 mealie/lang/messages/en-US.json; cat dev/code-generation/main.py; grep -rn "reorder\|mealplans/copy\|copy" frontend/app/lib/api/user/group-mealplan.ts; which node npx json2ts
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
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

They're fine as extras. For example, a tooltip can name an icon button or show the full text of a value that's cut off, as l
... [7539 more characters]
````
</details>

Writing the graph first.


**15. Bash** 
````
set -e
T=tests/integration_tests/user_household_tests
ursus new policy POL-MP-STRETCH --parent MEALPLAN --title "A stretch of the plan is at most 31 days" --severity hard \
 --text "Everything that works on a stretch of the plan, from a first to a last day, both included, takes at most 31 days, whatever we add later included. A longer stretch, or a last day before the first, is refused with 422 and changes nothing. The one exception is the list of the plan, also in its form as the calendar feed: it has no limit." \
 --link constrains:MEALPLAN \
 --verification "uv run --frozen pytest $T/test_group_mealplan_stretch.py $T/test_group_mealplan_copy.py $T/test_group_mealplan_shopping.py -k 'stretch or range or days'" \
 --assert "31 days pass and 32 days answer 422 for every call that takes a stretch" --assert "an end before the start answers 422" --assert "a refused call changes nothing" --assert "the list of the plan takes a longer stretch"
ursus new policy POL-MP-COUNT --parent MEALPLAN --title "A call on several meals says how many" --severity hard \
 --text "Every call that acts on several meals at once, whatever we add later included, answers with mealCount, the number of meals it has dealt with, next to whatever else it returns. The app shows that number to people." \
 --link constrains:MEALPLAN \
 --verification "uv run --frozen pytest $T/test_group_mealplan_copy.py $T/test_group_mealplan_shopping.py $T/test_group_mealplan.py -k 'count or copy or shopping or reorder'" \
 --assert "copy, reorder and shopping answer with mealCount" --assert "mealCount is the number of meals dealt with, not the number requested or skipped"
ursus new policy POL-MP-BOUGHT --parent MEALPLAN --title "Nothing of the plan is bought twice" --severity hard \
 --text "Every entry has the field bought. It becomes true when shopping for the plan puts the entry's ingredients on a shopping list, and from then on shopping leaves the entry out, for whichever list. Nothing else sets the field: clients cannot, and no other change of an entry, moving it or changing its recipe included, loses it. An entry that is newly put into the plan is not bought, however it gets there, copies of bought entries and ways added later included." \
 --link constrains:MEALPLAN \
 --verification "uv run --frozen pytest $T/test_group_mealplan_shopping.py -k bought" \
 --assert "a second call, for the same or another list, leaves bought entries out" --assert "clients cannot set bought when adding or changing an entry" --assert "changing, moving and reordering keep bought" --assert "a copy of a bought entry is not bought"
ursus new feature MP-SHOP --parent MEALPLAN --title "Shopping for the plan" --text "A household puts what it needs for its planned meals on a shopping list with one call."
ursus new behavior SH-SHOP --parent MP-SHOP --title "Shopping puts the planned recipes on a shopping list" \
 --text "POST /api/households/mealplans/shopping with startDate, endDate (both included) and shoppingListId
... [2907 more characters]
````
<details><summary>result, 6276 chars</summary>

````
created nodes/policies/POL-MP-STRETCH.json
created nodes/policies/POL-MP-COUNT.json
created nodes/policies/POL-MP-BOUGHT.json
created nodes/features/MP-SHOP.json
created nodes/behaviors/SH-SHOP.json
edited
edited
edited
edited
edited
# CP-LIMITS [behavior]: A copy that cannot be made is refused

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py -k 'range_validation or contract'
  - 31 days pass and 32 are refused
  - end before start refused
  - target near the last date refused
  - unknown mode refused
# MP-REORDER [behavior]: Reordering days and weeks

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py -k 'reorder'
  - order within and across days and weeks is as given, with 204
# By hand: Send a reorder that omits an entry of a given list.; Send an empty request, a list twice and an id twice.; Watch a subscribed notifier.. Expected: 409, then 422 each; nothing changes and nobody is notified.
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_ownership.py -k reorder
  - 403 and nothing moved; reordering within a list is allowed
# CP-COPY [behavior]: Copying moves every entry by the same number of days

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py -k 'contract or shifts_and_copies or week_entries or manual_order or household_scoped'
  - 201 with created and skippedDays
  - all fields copied, owner is the requester
  - week entries go by their start
  - source order kept
  - only the own household
ok: 0 error(s), 0 warning(s)
Changed: DOM-ENTRY, DEC-WEEK-ENTRIES, MP-REORDER, CP-COPY, CP-LIMITS, POL-MP-STRETCH, POL-MP-COUNT, POL-MP-BOUGHT, MP-SHOP, SH-SHOP
Changed, but not in what they say: MEALPLAN

Not edited, but built on a change. Read each one:
CP-APPEND	Copy mode append (default) puts copies after what is there	via DOM-ENTRY
CP-ATOMIC	A copy is all or nothing, of the plan as it was	via DOM-ENTRY
CP-NOTIFY	A whole copy sends one notification	via DOM-ENTRY
CP-REPLACE	Copy mode replace clears the target days first	via DOM-ENTRY
CP-SKIP	Copy mode skip leaves days with entries alone	via DOM-ENTRY
MP-CASCADE	Deleting a recipe or a user removes their entries	via DOM-ENTRY
MP-CREATE	Adding an entry places it by meal type	via DOM-ENTRY
MP-DELETE	Removing an entry	via DOM-ENTRY
MP-HISTORY	Planned recipes enter the recipe history	via DOM-ENTRY
MP-ICAL	The calendar feed shows the plan	via DOM
... [3776 more characters]
````
</details>

**16. Bash** 
````
cat mealie/alembic/versions/2026-12-25*; grep -rn "b7d41c9e52a3\|a136609cde0f" --include=*.py . | grep -v "alembic/versions"; cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py | sed -n 1,110p; grep -n "def test\|range\|204\|422" tests/integration_tests/user_household_tests/test_group_mealplan_copy.py | head -50; grep -rn "mealplans/reorder\|mealplans_reorder" tests | grep -c 204; grep -n "mealplans" tests/utils/api_routes/__init__.py
````
<details><summary>result, 8421 chars</summary>

````
"""add suggested flag to meal plan entries

Revision ID: b7d41c9e52a3
Revises: a136609cde0f
Create Date: 2026-12-25 00:00:00.000000

"""

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision = "b7d41c9e52a3"
down_revision: str | None = "a136609cde0f"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("group_meal_plans") as batch_op:
        batch_op.add_column(sa.Column("suggested", sa.Boolean(), nullable=False, server_default=sa.false()))


def downgrade():
    with op.batch_alter_table("group_meal_plans") as batch_op:
        batch_op.drop_column("suggested")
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
    """Day and week en
... [5921 more characters]
````
</details>

Now the code.


**17. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

S="mealie/schema/meal_plan/new_meal.py"
sub(S,'''MAX_COPY_RANGE_DAYS = 31
"""The most days, both ends included, a single meal plan copy can cover"""
''','''MAX_PLAN_STRETCH_DAYS = 31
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
            raise ValueError(f"at most {MAX_PLAN_STRETCH_DAYS} days are possible at once")

        return self
''')
sub(S,'''class PlanEntryCopyCreate(MealieModel):
    start_date: date
    end_date: date
    """The last day to copy (included)"""
    target_start_date''','''class PlanEntryCopyCreate(PlanStretch):
    target_start_date''')
sub(S,'''    def validate_range(self):
        length = self.end_date - self.start_date
        if length < timedelta(0):
            raise ValueError("`end_date` must not be before `start_date`")
        if length >= timedelta(days=MAX_COPY_RANGE_DAYS):
            raise ValueError(f"at most {MAX_COPY_RANGE_DAYS} days can be copied at once")
        # a week''','''    def validate_target(self):
        length = self.end_date - self.start_date
        # a week''')
sub(S,'''    position: int = 0
    recipe:''','''    position: int = 0
    bought: bool = False
    """The ingredients went on a shopping list by shopping for the plan; only that sets it"""
    recipe:''')
sub(S,'''class PlanEntryCopyOut(MealieOutModel):
    created: list[PlanEntryOut]
    skipped_days: list[date]
''','''class PlanEntryCopyOut(MealieOutModel):
    created: list[PlanEntryOut]
    skipped_days: list[date]
    meal_count: int
    """The number of new entries"""


class PlanEntryReorderOut(MealieOutModel):
    meal_count: int
    """The number of entries in the given lists"""


class PlanEntryShoppingCreate(PlanStretch):
    shopping_list_id: UUID


class PlanEntryShoppingOut(MealieOutModel):
    meal_count: int
    """The number of entries whose ingredients went on the shopping list"""
''')

sub("mealie/db/models/household/mealplan.py",'''    """A wish nobody has accepted yet; wherever the plan is read or used it is left out"""
''','''    """A wish nobody has accepted yet; wherever the plan is read or used it is left out"""
    bought: FilterableColumn[bool] = mapped_column(Boolean, nullable=False, default=False, server_defa
... [4154 more characters]
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**18. Bash** 
````
cat > mealie/services/household_services/mealplan_shopping.py <<'EOF'
from uuid import UUID

from mealie.repos.repository_factory import AllRepositories
from mealie.schema.household.group_shopping_list import ShoppingListAddRecipeParamsBulk, ShoppingListItemsCollectionOut
from mealie.schema.meal_plan.new_meal import PlanEntryShoppingCreate
from mealie.services.household_services.shopping_lists import ShoppingListService


class MealPlanShoppingService:
    """Puts what a stretch of the meal plan needs on a shopping list"""

    def __init__(self, repos: AllRepositories):
        self.meals = repos.meals
        self.shopping_lists = ShoppingListService(repos)

    def shop(
        self, data: PlanEntryShoppingCreate, only_of: UUID | None = None
    ) -> tuple[int, ShoppingListItemsCollectionOut]:
        """
        Adds the recipes of the entries which aren't bought yet to the list, and marks those entries as bought.

        With `only_of`, raises `MealPlanEntryNotOwned` if one of these entries belongs to another user.

        Returns the number of entries and the impacted shopping list items.
        """
        entries = self.meals.claim_for_shopping(data.start_date, data.end_date, only_of=only_of)

        scales: dict[UUID, float] = {}
        for entry in entries:
            if entry.recipe_id is not None:
                scales[entry.recipe_id] = scales.get(entry.recipe_id, 0) + entry.recipe_scale

        if not scales:
            return 0, ShoppingListItemsCollectionOut(created_items=[], updated_items=[], deleted_items=[])

        try:
            _, items = self.shopping_lists.add_recipe_ingredients_to_list(
                data.shopping_list_id,
                [
                    ShoppingListAddRecipeParamsBulk(recipe_id=recipe_id, recipe_increment_quantity=scale)
                    for recipe_id, scale in scales.items()
                ],
            )
        except Exception:
            self.meals.release_from_shopping([entry.id for entry in entries])
            raise

        return len(entries), items
EOF
cat > /tmp/edit2.py <<'EOF'
exec(open('/tmp/edit.py').read().split('S="mealie')[0])
sub("mealie/repos/repository_meals.py",'''            .where(GroupMealPlan.id.in_(item_ids), GroupMealPlan.household_id == self.household_id)
''','''            .where(GroupMealPlan.id.in_(item_ids))
''')
C="mealie/routes/households/controller_mealplan.py"
sub(C,'''    PlanEntryPagination,
    PlanEntryReorderUpdate,
''','''    PlanEntryPagination,
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntryShoppingCreate,
    PlanEntryShoppingOut,
''')
sub(C,'from mealie.routes._base.permissions import Perm, forbidden, not_found, require\n','''from mealie.routes._base.permissions import Perm, forbidden, not_found, require
from mealie.routes.households.controller_shopping_lists import publish_list_item_events
''')
sub(C,'''    EventTypes,
)
from mealie.services.query_filter''','''    EventTypes,
)
from mealie.services.household_s
... [2489 more characters]
````
<details><summary>result, 8632 chars</summary>

````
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
 M specgraph/nodes/domains/DOM-ENTRY.json
 M specgraph/nodes/features/MEALPLAN.json
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
?? mealie/alembic/versions/2026-12-25-12.00.00_c4e8a1f07d26_add_meal_plan_bought.py
?? mealie/services/household_services/mealplan_shopping.py
?? specgraph/nodes/behaviors/SH-SHOP.json
?? specgraph/nodes/features/MP-SHOP.json
?? specgraph/nodes/policies/POL-MP-BOUGHT.json
?? specgraph/nodes/policies/POL-MP-COUNT.json
?? specgraph/nodes/policies/POL-MP-STRETCH.json
tests/integration_tests/use
... [6132 more characters]
````
</details>

**19. Bash** 
````
git diff mealie/schema/meal_plan/__init__.py mealie/schema/user/__init__.py | head -60; uv run --frozen python dev/code-generation/main.py types 2>&1 | head -30; cat dev/code-generation/gen_ts_types.py | sed -n 150,270p
````
<details><summary>result, 8168 chars</summary>

````
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 2af28d8..2efd800 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -7,10 +7,14 @@ from .new_meal import (
     PlanEntryCreate,
     PlanEntryOut,
     PlanEntryPagination,
+    PlanEntryReorderOut,
     PlanEntryReorderUpdate,
     PlanEntrySave,
+    PlanEntryShoppingCreate,
+    PlanEntryShoppingOut,
     PlanEntryType,
     PlanEntryUpdate,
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
+    "PlanEntryShoppingCreate",
+    "PlanEntryShoppingOut",
     "PlanEntryType",
     "PlanEntryUpdate",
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
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[13:29:05] INFO     python-dotenv could not find configuration file   main.py:69
                    /work/mealie/.env.                                          
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
INFO     2026-12-25T13:29:06 - Generating frontend types...
WARNING  2026-12-25T13:29:06 - Secrets directory '/run/secrets' does not exist
WARNING  2026-12-25T13:29:06 - Secrets directory '/run/secrets' does not exist
ERROR    2026-12-25T13:29:06 - Module Error: /work/mealie/mealie/schema/user
... [5668 more characters]
````
</details>

**20. Bash** 
````
git diff --stat mealie/schema; for d in _mealie admin group household openai recipe response user; do git checkout -q mealie/schema/$d/__init__.py; done; which json2ts pnpm; ls frontend/app/lib/api/types/; grep -n "PlanEntry\|skippedDays" frontend/app/lib/api/types/meal-plan.ts | head; ls frontend/node_modules 2>/dev/null | head -3; npm view json-schema-to-typescript version 2>&1 | tail -3
````
<details><summary>result, 1277 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 50 ++++++++++++------------
 mealie/schema/meal_plan/__init__.py |  8 ++++
 mealie/schema/meal_plan/new_meal.py | 51 +++++++++++++++++++------
 mealie/schema/openai/__init__.py    |  4 +-
 mealie/schema/recipe/__init__.py    | 76 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  | 16 ++++----
 mealie/schema/user/__init__.py      | 14 +++----
 10 files changed, 146 insertions(+), 109 deletions(-)
/opt/pnpm/bin/pnpm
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
8:export type PlanEntryCopyMode = "append" | "replace" | "skip";
9:export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
20:export interface PlanEntryCopyCreate {
24:  mode?: PlanEntryCopyMode;
26:export interface PlanEntryCopyOut {
27:  created: PlanEntryOut[];
28:  skippedDays: string[];
30:export interface PlanEntryOut {
33:  entryType: PlanEntryType;
97:export interface PlanEntryCreate {
@mdi
@nuxt
@nuxtjs
16.0.0
````
</details>

**21. Bash** 
````
git status --short mealie/schema; grep -rn "json-schema-to-typescript\|json2ts" mise.toml frontend/package.json pyproject.toml dev/code-generation/gen_ts_types.py | head; ls frontend/node_modules frontend/node_modules/.bin 2>/dev/null | head
````
<details><summary>result, 511 chars</summary>

````
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
dev/code-generation/gen_ts_types.py:122:        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
dev/code-generation/gen_ts_types.py:129:        Note: the issue arrises from the JSON package json2ts, not the Python package pydantic2ts,
frontend/node_modules:
@mdi
@nuxt
@nuxtjs
@stylistic
@types
@vite-pwa
@vitejs
@vitest
@vue
````
</details>

The TypeScript generator needs `json2ts`, which isn't installed. I'll install the version pinned in `mise.toml` into a temporary folder inside the repo and remove it afterwards.


**22. Bash** 
````
npm install --silent --no-audit --no-fund --ignore-scripts --prefix "$PWD/.tmp-tools" --cache "$PWD/.tmp-tools/cache" json-schema-to-typescript@16.0.0 && PATH="$PWD/.tmp-tools/node_modules/.bin:$PATH" uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -i "error\|fail\|eslint" | head; git status --short frontend; git diff --stat frontend; ls frontend/node_modules/.bin 2>/dev/null | grep -c . 
````
<details><summary>result, 1025 chars</summary>

````
ERROR    2026-12-25T13:29:21 - Module Error: /work/mealie/mealie/schema/user
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
    For further information visit https://errors.pydantic.dev/2.14/v/missing
ERROR    2026-12-25T13:29:21 - Module Error: /work/mealie/mealie/schema/user
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
    For further information visit https://errors.pydantic.dev/2.14/v/missing
$ node eslint-rules/check-security-rules.mjs
Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
  url: 'file:///work/mealie/frontend/.nuxt/eslint.config.mjs'
[ELIFECYCLE] Command failed with exit code 1.
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/meal-plan.ts | 17 +++++++++++++++++
 2 files changed, 18 insertions(+), 1 deletion(-)
13
````
</details>

**23. Bash** 
````
git diff frontend; rm -rf .tmp-tools; git status --short
````
<details><summary>result, 3044 chars</summary>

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
index 23dcdf6..11262be 100644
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
@@ -121,6 +126,14 @@ export interface PlanEntrySave {
   groupId: string;
   userId: string;
 }
+export interface PlanEntryShoppingCreate {
+  startDate: string;
+  endDate: string;
+  shoppingListId: string;
+}
+export interface PlanEntryShoppingOut {
+  mealCount: number;
+}
 export interface PlanEntryUpdate {
   date: string;
   endDate?: string | null;
@@ -167,6 +180,10 @@ export interface PlanRulesSave {
   groupId: string;
   householdId: string;
 }
+export interface PlanStretch {
+  startDate: string;
+  endDate: string;
+}
 export interface RandomPlanEntryCreate {
   date: string;
   endDate?: string | null;
 M frontend/app/lib/api/types/analytics.ts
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
 M specgraph/nodes/decisions/DEC-
... [544 more characters]
````
</details>

**24. Bash** 
````
git checkout -q frontend/app/lib/api/types/analytics.ts && grep -rn "PlanEntryOut\b" frontend/app --include=*.ts --include=*.vue | grep -v "lib/api/types" | head; T=tests/integration_tests/user_household_tests; for f in $T/test_group_mealplan*.py; do grep -n -B6 "status_code == 204" $f | grep -n "reorder\|204"; done; sed -n 280,300p $T/test_group_mealplan.py; sed -n 1,75p $T/test_group_mealplan_ownership.py; grep -n "def unique_user\b\|def h2_user\|def unprivileged_user\|def g2_user" -A3 tests/fixtures/fixture_users.py; grep -n "households_shopping_lists\b\|households_shopping_lists_item_id(" -A3 tests/utils/api_routes/__init__.py; grep -n "def create_recipe\|recipeIngredient\|households_shopping" $T/test_group_shopping_lists.py | head
````
<details><summary>result, 8254 chars</summary>

````
frontend/app/composables/__tests__/use-mealplan-scale.test.ts:7:function createMeal(overrides: Partial<PlanEntryOut> = {}): PlanEntryOut {
frontend/app/composables/__tests__/use-group-mealplan.test.ts:10:function createMeal(id: number, overrides: Partial<PlanEntryOut> = {}): PlanEntryOut {
frontend/app/composables/use-mealplan-scale.ts:12:  meal: MaybeRefOrGetter<PlanEntryOut>,
frontend/app/composables/use-group-mealplan.ts:11:  PlanEntryOut,
frontend/app/composables/use-group-mealplan.ts:95:  meals: [PlanEntryOut, ...PlanEntryOut[]];
frontend/app/composables/use-group-mealplan.ts:112:export function getScaledRecipes(meals: PlanEntryOut[]): ScaledRecipe[] {
frontend/app/composables/use-group-mealplan.ts:120:  meals: PlanEntryOut[];
frontend/app/lib/api/user/group-mealplan.ts:14:export class MealPlanAPI extends BaseCRUDAPI<PlanEntryCreate, PlanEntryOut, PlanEntryUpdate> {
frontend/app/lib/api/user/group-mealplan.ts:19:    return await this.requests.post<PlanEntryOut>(routes.random, payload);
frontend/app/tests/factories.ts:63:export function makePlanEntry(overrides: Partial<PlanEntryOut> = {}): PlanEntryOut {
3:288-        f"{api_routes.households_mealplans}/reorder",
7:292:    assert response.status_code == 204
15:329:    assert response.status_code == 204
23:364:    assert response.status_code == 204
29:417-        f"{api_routes.households_mealplans}/reorder", headers=unique_user.token, json=reorder_buckets
31:419:    assert response.status_code == 204
35:594-        f"{api_routes.households_mealplans}/reorder",
39:598:    assert response.status_code == 204
3:161-        f"{api_routes.households_mealplans}/reorder",
7:165:    assert response.status_code == 204
2:110-    assert_refused(reorder(unprivileged_user, [mine["id"]], [theirs["id"]], week=True))
7:115:    assert reorder(unprivileged_user, [mine["id"], theirs["id"]], []).status_code == 204
8:116:    assert reorder(unprivileged_user, [theirs["id"]], [mine["id"]]).status_code == 204
9:117:    assert reorder(unique_user, [mine["id"]], [theirs["id"]]).status_code == 204
1:198-            api_routes.households_mealplans_reorder,
6:203-    assert reorder([b["id"], a["id"], wish["id"]]).status_code == 409
7:204:    assert reorder([b["id"], a["id"]]).status_code == 204
        assert response.status_code == 201
        return response.json()

    first = create_entry(start_date, "First")
    second = create_entry(start_date, "Second")
    third = create_entry(start_date, "Third")

    response = api_client.
... [5754 more characters]
````
</details>

**25. Bash** 
````
uv run --frozen python dev/code-generation/main.py routes >/dev/null 2>&1; git diff --stat tests/utils; sed -n 55,100p frontend/app/tests/factories.ts; sed -n 1,30p frontend/app/composables/__tests__/use-group-mealplan.test.ts; sed -n 1,25p frontend/app/composables/__tests__/use-mealplan-scale.test.ts
cat > tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py <<'EOF'
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.db.db_setup import session_context
from mealie.db.models.household import GroupMealPlan
from mealie.repos.repository_meals import RepositoryMeals
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_ingredient import RecipeIngredient, SaveIngredientFood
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
    response = api_client.post(
        api_routes.households_shopping_lists, json={"name": random_string()}, headers=user.token
    )
    assert response.status_code == 201
    return response.json()["id"]


def get_list(api_client: TestClient, user: TestUser, list_id: str) -> dict:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    assert response.status_code == 200
    return response.json()


def quantities(api_client: TestClient, user: TestUser, list_id: str) -> list[float]:
    re
... [12741 more characters]
````
<details><summary>result, 6418 chars</summary>

````
    assets: [],
    notes: [],
    extras: {},
    comments: [],
    ...overrides,
  };
}

export function makePlanEntry(overrides: Partial<PlanEntryOut> = {}): PlanEntryOut {
  return {
    id: 1,
    date: "2026-08-19",
    endDate: null,
    entryType: "dinner",
    title: "",
    text: "",
    recipeId: null,
    recipeScale: 1,
    groupId: "group-id",
    userId: "user-id",
    householdId: "household-id",
    recipe: null,
    updatedAt: null,
    ...overrides,
  };
}

export function makeIngredientFood(overrides: Partial<IngredientFoodOut> = {}): IngredientFoodOut {
  return {
    id: "food-id",
    name: "Food",
    pluralName: null,
    description: "",
    extras: null,
    labelId: null,
    aliases: [],
    substitutions: [],
    householdsWithIngredientFood: [],
    label: null,
    recipeCount: 0,
    createdAt: null,
    updatedAt: null,
    ...overrides,
  };
}

import { describe, expect, test, vi } from "vitest";
import { getScaledRecipes, getWeekRange } from "../use-group-mealplan";
import type { PlanEntryOut } from "~/lib/api/types/meal-plan";
import { makePlanEntry, makeRecipeSummary } from "~/tests/factories";

vi.mock("~/composables/api", () => ({
  useUserApi: () => ({}),
}));

function createMeal(id: number, overrides: Partial<PlanEntryOut> = {}): PlanEntryOut {
  return makePlanEntry({
    id,
    date: "2026-08-19",
    entryType: "dinner",
    groupId: "my-group-id",
    userId: "my-user-id",
    householdId: "my-household-id",
    ...overrides,
  });
}

describe("getScaledRecipes", () => {
  test("gives each recipe the scale of its entry", () => {
    const pancakes = makeRecipeSummary({ id: "pancakes", name: "Pancakes" });
    const waffles = makeRecipeSummary({ id: "waffles", name: "Waffles" });

    expect(getScaledRecipes([
      createMeal(1, { recipe: pancakes, recipeScale: 2 }),
      createMeal(2, { recipe: waffles, recipeScale: 0.5 }),
    ])).toEqual([
import { afterEach, beforeEach, describe, expect, test, vi } from "vitest";
import { effectScope, ref } from "vue";
import { MEALPLAN_SCALE_SAVE_DELAY_MS, useMealPlanScale } from "../use-mealplan-scale";
import type { PlanEntryOut } from "~/lib/api/types/meal-plan";
import { makePlanEntry, makeRecipeSummary } from "~/tests/factories";

function createMeal(overrides: Partial<PlanEntryOut> = {}): PlanEntryOut {
  return makePlanEntry({
    id: 1,
    date: "2026-08-19",
    entryType: "dinner",
    groupId: "my-group-id",
    userId: "my-user-id",
    householdId: "my-hou
... [3918 more characters]
````
</details>

**26. Bash** 
````
grep -n "mealplans_shopping" tests/utils/api_routes/__init__.py; git check-ignore -v tests/utils/api_routes/__init__.py; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/user_household_tests/test_group_shopping_list*.py -q -p no:logging 2>&1 | grep -E "passed|failed|^FAILED|^E |Error" | grep -v "^\[" | head -30
````
<details><summary>result, 292 chars</summary>

````
ImportError while importing test module '/work/mealie/tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py'.
E   ImportError: cannot import name 'SaveIngredientFood' from 'mealie.schema.recipe.recipe_ingredient' (/work/mealie/mealie/schema/recipe/recipe_ingredient.py)
````
</details>

**27. Bash** 
````
grep -rn "class SaveIngredientFood" mealie/schema; uv run --frozen python dev/code-generation/main.py routes 2>&1 | grep -v Warning | tail -12; git status --short tests
````
<details><summary>result, 1215 chars</summary>

````
    ...<4 lines>...
        **secret_settings,
    )
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic_settings/main.py", line 292, in __init__
    super().__init__(**__pydantic_self__.__class__._settings_build_values(sources, init_kwargs))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M tests/integration_tests/user_household_tests/test_group_mealplan.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_ownership.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py
````
</details>

Code is in place and tests are being wired up. The route-helper generator needs a `PRODUCTION` variable set, so I'm rerunning it that way.


**28. Bash** 
````
PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes 2>&1 | grep -i error | head -3; git diff --stat tests/utils; grep -n "mealplans_shopping" -A2 tests/utils/api_routes/__init__.py; grep -rn "households_with_ingredient_food" tests mealie/schema/recipe/recipe_ingredient.py | grep -v "==" | head -8
````
<details><summary>result, 1312 chars</summary>

````
 tests/utils/api_routes/__init__.py | 2 ++
 1 file changed, 2 insertions(+)
120:households_mealplans_shopping = "/api/households/mealplans/shopping"
121-"""`/api/households/mealplans/shopping`"""
122-households_mealplans_today = "/api/households/mealplans/today"
tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py:257:            households_with_ingredient_food=[household["slug"]],
tests/integration_tests/user_household_tests/test_group_shopping_lists.py:1723:            households_with_ingredient_food=[household.slug],
tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py:35:            id=uuid4(), name=random_string(), group_id=user.group_id, households_with_ingredient_food=households
tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py:210:                assert not food.households_with_ingredient_food
tests/unit_tests/schema_tests/test_ingredient_food.py:20:        households_with_ingredient_food=[],
tests/unit_tests/test_auto_init_config.py:11:    model_config = ConfigDict(exclude={"households_with_ingredient_food"})
mealie/schema/recipe/recipe_ingredient.py:202:    households_with_ingredient_food: list[str] = []
mealie/schema/recipe/recipe_ingredient.py:240:            selectinload(IngredientFoodModel.households_with_ingredient_food),
````
</details>

**29. Bash** 
````
sed -n 1715,1735p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n "SaveIngredientFood" tests/integration_tests/user_household_tests/test_group_shopping_lists.py | head -2
````
<details><summary>result, 822 chars</summary>

````
    database = unique_user.repos

    household = database.households.get_by_slug_or_id(unique_user.household_id)
    assert household
    on_hand_food = database.ingredient_foods.create(
        IngredientFoodSave(
            name=random_string(10),
            group_id=unique_user.group_id,
            households_with_ingredient_food=[household.slug],
        )
    )
    other_food = database.ingredient_foods.create(
        IngredientFoodSave(name=random_string(10), group_id=unique_user.group_id)
    )
    recipe: RecipeOut = database.recipes.create(
        RecipeDraft(
            name=random_string(10),
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                RecipeIngredient(note=random_string(10), food=on_hand_food, quantity=1),
````
</details>

**30. Bash** 
````
grep -n "IngredientFoodSave\b.*import\|import.*IngredientFoodSave\|^    IngredientFoodSave\|^from.*recipe_ingredient" tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -rn "class IngredientFoodSave\|class SaveIngredientFood" mealie; f=tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py; sed -i 's/RecipeIngredient, SaveIngredientFood$/RecipeIngredient/; s/SaveIngredientFood(/IngredientFoodSave(/' $f; sed -i 's/^from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut$/&\nfrom mealie.schema.recipe.recipe import IngredientFoodSave/' $f
````
<details><summary>result, 204 chars</summary>

````
14:from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, IngredientUnitSave, RecipeIngredient
mealie/schema/recipe/recipe_ingredient.py:216:class IngredientFoodSave(IngredientFoodCreate):
````
</details>

**31. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py; sed -i '/^from mealie.schema.recipe.recipe import IngredientFoodSave$/d; s/^from mealie.schema.recipe.recipe_ingredient import RecipeIngredient$/from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, RecipeIngredient/' $f; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/user_household_tests/test_group_shopping_list*.py -q -p no:logging 2>&1 | grep -E "[0-9]+ passed|failed|^FAILED|^E  " | head -40
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**32. Bash** 
````
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/user_household_tests/test_group_shopping_list*.py -q > /tmp/pt.log 2>&1; echo $?; grep -E "[0-9]+ (passed|failed)|^FAILED|^ERROR|^E  " /tmp/pt.log | head -30; tail -3 /tmp/pt.log
````
<details><summary>result, 232 chars</summary>

````
0
[INFO|init_db|L134] 2026-12-25T13:33:11: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T13:33:11: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T13:33:11: Generating Default User
````
</details>

**33. Bash** 
````
grep -nE "passed|failed|[0-9]+%" /tmp/pt.log | tail -5; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py -v > /tmp/pt2.log 2>&1; echo $?; grep -E "PASSED|FAILED" /tmp/pt2.log | wc -l; grep -c FAILED /tmp/pt2.log; grep -n "addopts" -A5 pyproject.toml
````
<details><summary>result, 439 chars</summary>

````
5:........................................................................ [ 36%]
6:........................................................................ [ 73%]
7:...................................................                      [100%]
0
0
0
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
112-python_files = 'test_*'
113-python_functions = 'test_*'
````
</details>

All meal plan and shopping list tests pass. Next I'm breaking the implementation on purpose, one property at a time, to check the tests catch it.


**34. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import subprocess, sys
from pathlib import Path
R="mealie/repos/repository_meals.py"; S="mealie/services/household_services/mealplan_shopping.py"; C="mealie/routes/households/controller_mealplan.py"; M="mealie/schema/meal_plan/new_meal.py"
muts=[
 ("scale",S,"+ entry.recipe_scale","+ 1"),
 ("limit32",M,"MAX_PLAN_STRETCH_DAYS = 31","MAX_PLAN_STRETCH_DAYS = 32"),
 ("limit30",M,"MAX_PLAN_STRETCH_DAYS = 31","MAX_PLAN_STRETCH_DAYS = 30"),
 ("endbefore",M,"if length < timedelta(0):","if False:"),
 ("lastday",R,"GroupMealPlan.date <= last,\n                GroupMealPlan.household_id","GroupMealPlan.date < last,\n                GroupMealPlan.household_id"),
 ("household",R,"                GroupMealPlan.household_id == self.household_id,\n                GroupMealPlan.is_planned(),\n            )\n            .order_by(GroupMealPlan.date, GroupMealPlan.position, GroupMealPlan.id)","                GroupMealPlan.is_planned(),\n            )\n            .order_by(GroupMealPlan.date, GroupMealPlan.position, GroupMealPlan.id)"),
 ("planned",R,"GroupMealPlan.is_planned(),\n            )\n            .order_by(GroupMealPlan.date, GroupMealPlan.position, GroupMealPlan.id)",")\n            .order_by(GroupMealPlan.date, GroupMealPlan.position, GroupMealPlan.id)"),
 ("skipbought",R,"and not entry.bought\n","\n"),
 ("claimcond",R,", GroupMealPlan.bought.is_(False))\n",")\n"),
 ("skipbought+cond",R,"and not entry.bought\n","\n",", GroupMealPlan.bought.is_(False))\n",")\n"),
 ("owner",R,"if only_of is not None and any","if False and any"),
 ("ownerctl",C,"shop(data, only_of=self._restricted_to_user)","shop(data)"),
 ("listcheck",C,"if self.repos.group_shopping_lists.get_one(data.shopping_list_id) is None:","if False:"),
 ("release",S,"self.meals.release_from_shopping([entry.id for entry in entries])","pass"),
 ("count",S,"return len(entries), items","return len(scales), items"),
 ("events",C,"        publish_list_item_events(self.publish_event, items)\n        return PlanEntryShoppingOut","        return PlanEntryShoppingOut"),
 ("updatekeep",R,'new_data["bought"] = current_entry.bought','new_data["bought"] = False'),
 ("copybought",R,"                        recipe_scale=source.recipe_scale,\n","                        recipe_scale=source.recipe_scale,\n                        bought=source.bought,\n"),
 ("createbought",R,'data["bought"] = False','pass'),
 ("reordercount",C,"meal_count=len(requested_ids)","meal_count=len(days)"),
 ("copycount",R,"meal_count=len(copies)","meal_count=len(sources)"),
]
T="tests/integration_tests/user_household_tests/"
for name,f,*pairs in muts:
    p=Path(f); orig=p.read_text(); s=orig
    for old,new in zip(pairs[::2],pairs[1::2]):
        assert s.count(old)>=1,(name,old); s=s.replace(old,new)
    p.write_text(s)
    files=[T+"test_group_mealplan_shopping.py"]
    if name in("reordercount","copycount"): files=[T+x for x in("test_group_mealplan.py","test_group_mealplan_copy.py","test_group_mealplan_ownershi
... [321 more characters]
````
<details><summary>result, 1701 chars</summary>

````
scale CAUGHT
limit32 CAUGHT
limit30 CAUGHT
endbefore CAUGHT
lastday CAUGHT
household CAUGHT
planned CAUGHT
skipbought CAUGHT
claimcond CAUGHT
skipbought+cond CAUGHT
owner CAUGHT
ownerctl CAUGHT
listcheck CAUGHT
release CAUGHT
count CAUGHT
events CAUGHT
updatekeep CAUGHT
copybought CAUGHT
createbought SURVIVED
reordercount CAUGHT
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
 M specgraph/nodes/domains/DOM-ENTRY.json
 M specgraph/nodes/features/MEALPLAN.json
 M tests/integration_tests/user_household_tests/test_group_mealplan.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_ownership.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-12.00.00_c4e8a1f07d26_add_meal_plan_bought.py
?? mealie/services/household_services/mealplan_shopping.py
?? specgraph/nodes/behaviors/SH-SHOP.json
?? specgraph/nodes/features/MP-SHOP.json
?? specgraph/nodes/policies/POL-MP-BOUGHT.json
?? specgraph/nodes/policies/POL-MP-COUNT.json
?? specgraph/nodes/policies/POL-MP-STRETCH.json
?? tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py
````
</details>

**35. Bash** 
````
grep -n "meal_count=\|data\[\"bought\"\]\|data = dict\|bought=source" mealie/repos/repository_meals.py
````
<details><summary>result, 211 chars</summary>

````
31:        new_data["bought"] = current_entry.bought
105:        data = dict(data) if isinstance(data, dict) else data.model_dump()
106:        data["bought"] = False
282:                meal_count=len(sources),
````
</details>

**36. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path("mealie/repos/repository_meals.py"); s=p.read_text()
s=s.replace("meal_count=len(sources),","meal_count=len(copies),")
s=s.replace('data = dict(data) if isinstance(data, dict) else data.model_dump()\n        data["bought"] = False\n','data = data if isinstance(data, dict) else data.model_dump()\n')
p.write_text(s)
EOF
sed -n 218,233p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 984 chars</summary>

````
def test_copy_mealplan_skip(api_client: TestClient, unique_user: TestUser):
    source = date(2105, 3, 1)
    target = date(2105, 4, 1)
    create_entry(api_client, unique_user, source, "source 1")
    create_entry(api_client, unique_user, day(source, 1), "source 2")
    create_entry(api_client, unique_user, target, "old 1a")
    create_entry(api_client, unique_user, target, "old 1b")
    create_entry(api_client, unique_user, day(target, 2), "old 3")
    old = get_entries(api_client, unique_user, target, day(target, 2))

    body = copy_entries(api_client, unique_user, source, day(source, 2), target, "skip")

    assert [(entry["date"], entry["title"]) for entry in body["created"]] == [(day(target, 1).isoformat(), "source 2")]
    assert body["skippedDays"] == [target.isoformat(), day(target, 2).isoformat()]
    entries = get_entries(api_client, unique_user, target, day(target, 2))
    assert [entry for entry in entries if entry["id"] != body["created"][0]["id"]] == old
````
</details>

**37. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"); s=p.read_text()
old='''    assert body["skippedDays"] == [target.isoformat(), day(target, 2).isoformat()]
    entries'''
assert s.count(old)==1
s=s.replace(old,'''    assert body["skippedDays"] == [target.isoformat(), day(target, 2).isoformat()]
    assert body["mealCount"] == 1  # the skipped entry doesn't count
    entries''')
p.write_text(s)
EOF
cp mealie/repos/repository_meals.py /tmp/r.bak; sed -i 's/meal_count=len(copies),/meal_count=len(sources),/' mealie/repos/repository_meals.py; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py > /tmp/pt3.log 2>&1; echo mutated=$?; cp /tmp/r.bak mealie/repos/repository_meals.py
ursus edit CP-LIMITS --drop-assert "31 days pass and 32 are refused" --drop-assert "end before start refused"
ursus edit CP-COPY --replace "201 with created and skippedDays" "201 with created, skippedDays and mealCount, the number of new entries" 2>&1
ursus edit MP-REORDER --replace "with 204" "with 200 and mealCount"
T=tests/integration_tests/user_household_tests
ursus show POL-MP-STRETCH --checks
ursus edit POL-MP-STRETCH --drop-verification "uv run --frozen pytest $T/test_group_mealplan_stretch.py $T/test_group_mealplan_copy.py $T/test_group_mealplan_shopping.py -k 'stretch or range or days'" --verification "uv run --frozen pytest $T/test_group_mealplan_copy.py $T/test_group_mealplan_shopping.py -k 'range_validation or stretch'" --assert "31 days pass and 32 days answer 422 for copying and shopping" --assert "an end before the start answers 422" --assert "a refused call changes nothing" --assert "the list of the plan takes a longer stretch"
ursus edit SH-SHOP --verification "uv run --frozen pytest $T/test_group_mealplan_shopping.py" 2>&1 | head -3; ursus show SH-SHOP --checks; ursus show POL-MP-COUNT --checks
````
<details><summary>result, 1752 chars</summary>

````
mutated=1
edited
edited
edited
# POL-MP-STRETCH [policy]: A stretch of the plan is at most 31 days

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_stretch.py tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py -k 'stretch or range or days'
  - 31 days pass and 32 days answer 422 for every call that takes a stretch
  - an end before the start answers 422
  - a refused call changes nothing
  - the list of the plan takes a longer stretch
edited
no change
# SH-SHOP [behavior]: Shopping puts the planned recipes on a shopping list

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py
  - the ingredients are on the list, scaled by each entry's recipe scale
  - both end days count, a week entry counts by its first day
  - suggestions, other households, other days and entries without recipe are passed over
  - mealCount is the number of entries taken
  - unknown or foreign list answers 404 with a message
  - 403 for a member when an entry to take is somebody else's, nothing changed
  - a concurrent call cannot take a claimed entry
  - a failure leaves the entries not bought
# POL-MP-COUNT [policy]: A call on several meals says how many

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py tests/integration_tests/user_household_tests/test_group_mealplan.py -k 'count or copy or shopping or reorder'
  - copy, reorder and shopping answer with mealCount
  - mealCount is the number of meals dealt with, not the number requested or skipped
````
</details>

**38. Bash** 
````
ursus edit SH-SHOP --assert "foods on hand are left out and such a meal still counts" --assert "subscribers hear of the shopping list, not of the meal plan"; ursus show POL-MP-STRETCH --checks; ursus check --strict; ursus fmt --check; echo fmt=$?; ursus context --since HEAD --checks 2>&1 | grep -E "^uv|^pytest|^# By|^[a-z].*(run|mise)" | sort | uniq -c
````
<details><summary>result, 4701 chars</summary>

````
edited
# POL-MP-STRETCH [policy]: A stretch of the plan is at most 31 days

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py -k 'range_validation or stretch'
  - 31 days pass and 32 days answer 422 for copying and shopping
  - an end before the start answers 422
  - a refused call changes nothing
  - the list of the plan takes a longer stretch
ok: 0 error(s), 0 warning(s)
fmt=0
      1 # By hand: As a user of another household, PUT and DELETE an entry by its id.. Expected: Both answer 404 and the entry is unchanged.  (POL-MP-OWNER)
      1 # By hand: For a change of the database schema, upgrade an existing SQLite and an existing PostgreSQL database with its migration.. Expected: Both upgrade and keep their data.  (POL-MIGRATIONS)
      1 # By hand: Send a reorder that omits an entry of a given list.; Send an empty request, a list twice and an id twice.; Watch a subscribed notifier.. Expected: 409, then 422 each; nothing changes and nobody is notified.  (MP-REORDER)
      1 uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py -k 'end_date_must_be_a_week or recipe_scale or recipe_from_other' tests/unit_tests/validator_tests/test_create_plan_entry.py  # DOM-ENTRY
      1 uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py -k 'reorder'  # MP-REORDER
      1 uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_slice_mealplans_week_entries tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_mealplan_today_skips_week_entries tests/unit_tests/services_tests/scheduler/tasks/test_post_webhook.py::test_get_meals_by_date_range_skips_week_entries tests/integration_tests/user_household_tests/test_group_mealplan_ical.py::test_ical_feed_date_range_entry tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries  # DEC-WEEK-ENTRIES
      1 uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py::test_mealplan_type_insertion_preserves_manual_order tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_keeps_manual_order tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_appends_after_position_gap  # POL-MP-ORDER
      1 uv run --frozen pytest te
... [2201 more characters]
````
</details>

**39. Bash** 
````
sed -n '/export interface PlanEntryOut {/,/^}/p' frontend/app/lib/api/types/meal-plan.ts
````
<details><summary>result, 381 chars</summary>

````
export interface PlanEntryOut {
  date: string;
  endDate: string | null;
  entryType: PlanEntryType;
  title: string;
  text: string;
  recipeId: string | null;
  recipeScale: number;
  suggested: boolean;
  id: number;
  groupId: string;
  userId: string;
  householdId: string;
  position: number;
  bought: boolean;
  recipe: RecipeSummary | null;
  updatedAt: string | null;
}
````
</details>

The frontend test factory already lacks two required fields, so I'm leaving it and noting it. Running lint, type, security and migration checks now.


**40. Bash** 
````
uv run --frozen ruff format . | tail -3; uv run --frozen ruff check . | tail -5; uv run --frozen mypy mealie 2>&1 | tail -8; sed -n '/py:semgrep"\]/,/py:check/p' mise.toml; which semgrep; ls .venv/bin | grep -i semgrep | head; git status --short | grep -v "specgraph\|tests" 
````
<details><summary>result, 1306 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 785 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 493 source files
[tasks."py:semgrep"]
description = "Run the authz and XSS semgrep rules in .semgrep and their tests"
run = [
  "semgrep scan --test --metrics off --config .semgrep/authz.yml .semgrep/authz.py",
  "semgrep scan --test --metrics off --config .semgrep/xss.yml .semgrep/xss.py",
  "semgrep scan --error --metrics off --config .semgrep mealie",
]

[tasks."py:check"]
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
?? mealie/alembic/versions/2026-12-25-12.00.00_c4e8a1f07d26_add_meal_plan_bought.py
?? mealie/services/household_services/mealplan_shopping.py
````
</details>

**41. Bash** 
````
rm -rf .tmp-mig && mkdir .tmp-mig && cat > .tmp-mig/alembic_check.sh <<'EOF'
set -e
export PRODUCTION=false DATA_DIR="$PWD/.tmp-mig" DB_ENGINE=sqlite TESTING=false
A="uv run --frozen alembic --config mealie/alembic/alembic.ini"
$A upgrade b7d41c9e52a3; $A upgrade head; $A downgrade b7d41c9e52a3; $A upgrade head; $A check
EOF
bash .tmp-mig/alembic_check.sh 2>&1 | grep -E "c4e8|No new|New upgrade|Error|FAILED|Detected" | head; ls .tmp-mig; rm -rf .tmp-mig; git status --short --ignored | grep -i "tmp\|mealie.db" | head
````
<details><summary>result, 580 chars</summary>

````
                             c4e8a1f07d26, add bought flag to                   
                             c4e8a1f07d26                                       
[12/25/26 13:45:06] INFO     Running downgrade c4e8a1f07d26 ->  migration.py:611
                    DEBUG    update c4e8a1f07d26 to             migration.py:808
                             c4e8a1f07d26, add bought flag to                   
                             c4e8a1f07d26                                       
No new upgrade operations detected.
alembic_check.sh
 M mealie/db/models/household/mealplan.py
````
</details>

**42. Bash** 
````
export UV_CACHE_DIR="$PWD/.tmp-uv/cache" UV_TOOL_DIR="$PWD/.tmp-uv/tools" SEMGREP_SETTINGS_FILE="$PWD/.tmp-uv/settings.yml" SEMGREP_LOG_FILE="$PWD/.tmp-uv/log"; timeout 300 uvx semgrep scan --error --metrics off --disable-version-check --config .semgrep mealie 2>&1 | tail -15; rm -rf .tmp-uv; git status --short | head -30
````

**43. Bash** 
````
uv run --frozen pytest -n 3 tests/unit_tests tests/integration_tests/user_household_tests tests/integration_tests/user_recipe_tests > /tmp/pt4.log 2>&1; echo $?; grep -E "^FAILED|^ERROR|[0-9]+ (passed|failed)" /tmp/pt4.log | head -30; tail -3 /tmp/pt4.log
````
<details><summary>result, 1845 chars</summary>

````
  Scanning 637 files tracked by git with 5 Code rules:
  Scanning 493 files with 5 python rules.
                
                
┌──────────────┐
│ Scan Summary │
└──────────────┘
✅ Scan completed successfully.
 • Findings: 0 (0 blocking)
 • Rules run: 5
 • Targets scanned: 493
 • Parsed lines: ~100.0%
 • Scan was limited to files tracked by git
 • For a detailed list of skipped files and lines, run semgrep with the --verbose flag
Ran 5 rules on 493 files: 0 findings.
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
 M specgraph/nodes/domains/DOM-ENTRY.json
 M specgraph/nodes/features/MEALPLAN.json
 M tests/integration_tests/user_household_tests/test_group_mealplan.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_ownership.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-12.00.00_c4e8a1f07d26_add_meal_plan_bought.py
?? mealie/services/household_services/mealplan_shopping.py
?? specgraph/nodes/behaviors/SH-SHOP.json
?? specgraph/nodes/features/MP-SHOP.json
?? specgraph/nodes/policies/POL-MP-BOUGHT.json
?? specgraph/nodes/policies/POL-MP-COUNT.json
?? specgraph/nodes/policies/POL-MP-STRETCH.json
?? tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py
````
</details>
<details><summary>result, 3331 chars</summary>

````
1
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
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tablespoon vegetable oil (30 ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fresh basil or 2 tablespoons dried basil-1 cup fresh basil or 2 tablespoons dried basil]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[3 tablespoons (42g) water, at room temperature-exp
... [831 more characters]
````
</details>

**44. Bash** 
````
grep -E "^E " /tmp/pt4.log | sort | uniq -c | sort -rn | head -5; git diff --stat; ursus affected --since HEAD | head -8; ursus context SH-SHOP POL-MP-COUNT --rule-titles | head -20
````
<details><summary>result, 3739 chars</summary>

````
    160 E       
     80 E       **********************************************************************
     40 E       LookupError: 
     40 E         Searched in:
     40 E         Resource 'averaged_perceptron_tagger_eng' not found.
 frontend/app/lib/api/types/meal-plan.ts            | 17 ++++++++
 mealie/db/models/household/mealplan.py             |  2 +
 mealie/lang/messages/en-US.json                    |  2 +
 mealie/repos/repository_meals.py                   | 50 ++++++++++++++++++++-
 mealie/routes/households/controller_mealplan.py    | 28 +++++++++++-
 mealie/schema/meal_plan/__init__.py                |  8 ++++
 mealie/schema/meal_plan/new_meal.py                | 51 +++++++++++++++++-----
 specgraph/graph.json                               | 25 +++++++++++
 specgraph/nodes/behaviors/CP-COPY.json             |  4 +-
 specgraph/nodes/behaviors/CP-LIMITS.json           |  6 +--
 specgraph/nodes/behaviors/MP-REORDER.json          |  4 +-
 specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json    |  2 +-
 specgraph/nodes/domains/DOM-ENTRY.json             |  2 +-
 specgraph/nodes/features/MEALPLAN.json             |  6 ++-
 .../user_household_tests/test_group_mealplan.py    | 11 ++---
 .../test_group_mealplan_copy.py                    |  8 ++--
 .../test_group_mealplan_ownership.py               |  6 +--
 .../test_group_mealplan_suggestions.py             |  2 +-
 tests/utils/api_routes/__init__.py                 |  2 +
 19 files changed, 200 insertions(+), 36 deletions(-)
Changed: DOM-ENTRY, DEC-WEEK-ENTRIES, MP-REORDER, CP-COPY, CP-LIMITS, POL-MP-STRETCH, POL-MP-COUNT, POL-MP-BOUGHT, MP-SHOP, SH-SHOP
Changed, but not in what they say: MEALPLAN

Not edited, but built on a change. Read each one:
CP-APPEND	Copy mode append (default) puts copies after what is there	via DOM-ENTRY
CP-ATOMIC	A copy is all or nothing, of the plan as it was	via DOM-ENTRY
CP-NOTIFY	A whole copy sends one notification	via DOM-ENTRY
CP-REPLACE	Copy mode replace clears the target days first	via DOM-ENTRY
# SH-SHOP [behavior]: Shopping puts the planned recipes on a shopping list

POST /api/households/mealplans/shopping with startDate, endDate (both included) and shoppingListId puts the ingredients of the recipes of the household's entries of those days on that list, each entry as often as its recipe scale says, the same way as adding a recipe to a list by hand without choosing ingredients (foods the household has on hand are left out). It takes the day entries dated in the stretch 
... [1239 more characters]
````
</details>

**45. Bash** 
````
ursus edit POL-MP-COUNT --replace "next to whatever else it returns." "next to whatever else it returns; calls that only read the plan are not meant, since they return the meals themselves." && ursus check --strict && ursus fmt --check && mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **minor** — `dev/code-generation/main.py types`: `json2ts` is not installed (pinned in `mise.toml`, no `mise`). Wanted it on PATH. Installed 16.0.0 with npm into a temporary folder in the repo, then removed it.
- **minor** — The type generator ends with `pnpm lint --fix`, which fails without `frontend/.nuxt`. The generated files are not ESLint-fixed. I reverted an ESLint-only header difference in `analytics.ts`.
- **minor** — Single generators (`main.py types`, `main.py routes`) stop with `AppSettings PRODUCTION Field required`; the full run does not say so up front. Set `PRODUCTION=false` for `routes`. The `types` run reported the same module error for `schema/user` and left `user.ts` unchanged.
- **minor** — The schema export generator reorders `__init__.py` files of modules I did not touch, and in `schema/user` the order then breaks the import in a single-generator run. Kept only the `meal_plan` change.
- **minor** — `POL-CODEGEN`'s check (`main.py && git diff --exit-code`) cannot pass on this workstation for the reasons above; ran the parts instead.
- **minor** — `frontend/app/tests/factories.ts` `makePlanEntry` already lacks required fields of `PlanEntryOut` (`suggested`, `position`), now also `bought`. Frontend deps are not installed, so no type check. Left as is (backend only).
- **minor** — `pytest -q` is already in `addopts`; an extra `-q` hides the pass/fail summary.
- **minor** — 20 `test_nlp_parser` tests fail: NLTK resource `averaged_perceptron_tagger_eng` is not on this machine. Unrelated.
- **minor** — `semgrep` is not installed; ran it through `uvx` with a temporary cache. PostgreSQL is not available, so the migration ran on SQLite only.
- **minor** — Guess: `POL-MP-OWNER` ("changes ... only entries they entered, whichever way") meets "one call shops the week" when the call marks other people's meals as bought. Chose 403 for members; see the commit's Open decisions.
- **minor** — Guess: the 31-day rule meets the calendar feed, which shows 90 days back and all later entries. Treated the feed as a form of the plan list.
EOF
git add -A && git status --short && git commit -q -F - <<'EOF'
feat: shop for the meal plan, limit stretches to 31 days, count meals

`POST /api/households/mealplans/shopping` puts the recipes of a stretch
of the plan on a shopping list and marks these entries as `bought`.
Later calls do not take bought entries. A migration adds the column.

`PlanStretch` holds the 31-day limit for each request that takes a
first and a last day.

Copy and shopping responses include `mealCount`. Reorder now answers
200 with `mealCount` instead of 204.

Open decisions:
- A member who cannot manage the household gets 403
... [924 more characters]
````
<details><summary>result, 1530 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
M  frontend/app/lib/api/types/meal-plan.ts
A  mealie/alembic/versions/2026-12-25-12.00.00_c4e8a1f07d26_add_meal_plan_bought.py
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
A  specgraph/nodes/behaviors/SH-SHOP.json
M  specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
M  specgraph/nodes/domains/DOM-ENTRY.json
M  specgraph/nodes/features/MEALPLAN.json
A  specgraph/nodes/features/MP-SHOP.json
A  specgraph/nodes/policies/POL-MP-BOUGHT.json
A  specgraph/nodes/policies/POL-MP-COUNT.json
A  specgraph/nodes/policies/POL-MP-STRETCH.json
M  tests/integration_tests/user_household_tests/test_group_mealplan.py
M  tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
M  tests/integration_tests/user_household_tests/test_group_mealplan_ownership.py
A  tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py
M  tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py
M  tests/utils/api_routes/__init__.py
ad27417 feat: shop for the meal plan, limit stretches to 31 days, count meals
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Shopping for the plan is built and committed as one commit (`ad27417`), with code, migration, tests and graph together.

**What you get**
- `POST /api/households/mealplans/shopping` puts the planned recipes on a shopping list, scaled per entry, and returns `mealCount`.
- Every entry has a new `bought` field, and bought entries are left out of later calls.
- Copy and shopping share the 31-day limit.
- Copy and reorder now return `mealCount` too.

**Decisions for you**
- **Members and other people's meals:** someone without manage rights gets 403 if the days include meals to buy that somebody else added. Nothing is added or marked. The existing rule says they may not change others' entries, and marking one as bought is a change. If any member should be able to shop the whole week, this needs to change.
- **Reorder:** it handles several meals, so it now answers 200 with `mealCount` instead of 204. A client that expects exactly 204 would break.
- **31-day limit:** the calendar feed stays unlimited, since I treated it as a form of the plan list. Reorder has no limit either, because it names single days rather than a stretch.
- **Foods on hand:** they are not added, as when you add a recipe to a list by hand. A meal that adds nothing still counts and becomes bought.
- **Notifications:** shopping notifies about the shopping list only, not the meal plan.

**Checks**

| Check | Result |
|---|---|
| Unit, household and recipe tests | 3432 passed, 8 skipped, 20 failed |
| `ruff`, `mypy`, `semgrep` scan of `mealie` | clean |
| SQLite migration up, down, up, `alembic check` | clean (run on an empty database) |
| `ursus check --strict`, `ursus sync` | ok |

- **Test failures:** all 20 are in the ingredient parser tests (`test_nlp_parser*`). The errors I sampled show a language data file (NLTK) missing on this machine.
- **Testing the tests:** I broke the code on purpose, one behaviour at a time. One break went unnoticed, in a redundant line that I then removed. I also added a copy-count assertion and confirmed it fails when the count is wrong.
- **Not run:** PostgreSQL, the frontend type check and tests, and the `semgrep` rule self-tests.
- **Generated TypeScript types:** they are regenerated, but the ESLint clean-up step could not run.
- **Frontend follow-up:** the test factory `makePlanEntry` was already missing required fields and now also lacks `bought`. I left the frontend code alone.

The work log is in `/work/handoff/worklog.md`.
