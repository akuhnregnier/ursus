# 3 / s3


**1. Skill** 
````
{
 "skill": "ursus-implement"
}
````
<details><summary>result, 32 chars</summary>

````
Launching skill: ursus-implement
````
</details>

**2. Bash** 
````
cd /work/mealie; git status; git log --oneline|head -3; ls . specgraph specgraph/* | head -80; ls /opt/ursus/docs; mkdir -p /work/handoff; grep -rli mealplan mealie --include=*.py | head -30
````
<details><summary>result, 2101 chars</summary>

````
On branch main
nothing to commit, working tree clean
f2478c6 feat: shop for the meal plan in one call
6287a70 feat: add suggested meals to the meal plan
ab92ba1 Initial commit
specgraph/graph.json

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

specgraph:
graph.json
nodes

specgraph/nodes:
behaviors
decisions
domains
features
policies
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
mealie/routes/recipe/recipe_crud_routes.py
mealie/routes/recipe/bulk_actions.py
mealie/routes/households/controller_mealplan_ical.py
mealie/routes/households/__init__.py
mealie/routes/households/controller_mealplan_rules.py
mealie/routes/households/controller_mealplan.py
mealie/routes/spa/manifest.py
mealie/schema/household/webhook.py
mealie/schema/household/group_events.py
mealie/schema/meal_plan/new_meal.py
mealie/schema/meal_plan/mealplan_ical.py
mealie/schema/meal_plan/__init__.py
mealie/db/models/recipe/recipe.py
mealie/db/models/group/group.py
mealie/db/models/household/preferences.py
mealie/db/models/household/mealplan.py
mealie/db/models/household/__init__.py
mealie/db/models/household/events.py
mealie/db/models/users/users.py
mealie/repos/repository_factory.py
mealie/repos/repository_meals.py
mealie/repos/repository_meal_plan_rules.py
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py
mealie/alembic/versions/2026-10-15-00.00.00_1e69ea7cd45e_add_mealplan_ical_token_to_household_.py
mealie/alembic/versions/2023-01-21-16.54.44_165d943c64ee_add_related_user_to_mealplan.py
mealie/alembic/versions/2026-03-26-20.48.28_cdc93edaf73d_add_mealplan_updated_and_deleted_to_.py
mealie/alembic/versions/2024-10-08-21.17.31_86054b40fd06_added_query_filter_string_to_cookbook_.py
mealie/app.py
mealie/services/household_services/mealplan_ical_service.py
mealie/services/household_services/mealplan_shopping.py
````
</details>

**3. Bash** 
````
cd /work/mealie; ursus context --outline
````
<details><summary>result, 8510 chars</summary>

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
      MP-ACCEPT [behavior]: Accepting a suggestion
      MP-CREATE [behavior]: Adding an entry places it by meal type
      MP-DELETE [behavior]: Removing an entry
      MP-LIST [behavior]: Listing the plan
      MP-REORDER [behavior]: Reordering days and weeks
      MP-SUGGEST [behavior]: Suggesting a meal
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
      MP-SHOP [behavior]: Shopping for the plan
      MP-WEBHOOK [behavior]: Webhooks send the planned meals
    POL-MP-BOUGHT [policy]: Nothing is bought twice
    POL-MP-COUNT [policy]: Calls on several meals say how many
    POL-MP-OTHERS [policy]: Other people's meals need the permission to manage the household
    POL-MP-PLANNED [policy]: A suggestion is not planned
    POL-MP-RANGE [policy]: A stretch of the plan is at most 31 days
    POL-MP-REFUSAL [policy]: A refusal about the meal plan says why

# Rules that bind them

## POL-TENANT [policy, hard]: Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or c
... [6010 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; ursus context MP-COPY CP-COPY CP-REPLACE CP-ATOMIC CP-SKIP CP-APPEND CP-LIMITS CP-NOTIFY DOM-ENTRY
````
<details><summary>result, 9970 chars</summary>

````
# MP-COPY [feature]: Copy a stretch of the plan

A household repeats days of its plan elsewhere without entering them again.

Rules: the shared ones
In: MEALPLAN
Contains: CP-APPEND, CP-ATOMIC, CP-COPY, CP-LIMITS, CP-NOTIFY, CP-REPLACE, CP-SKIP

# CP-COPY [behavior]: Copying moves every entry by the same number of days

POST /api/households/mealplans/copy with startDate, endDate (both included) and targetStartDate copies the household's own entries of those days so that the first day lands on targetStartDate, and answers 201 with created (entries in the usual shape), skippedDays and mealCount, the number of new entries. A copy has the meal type, recipe or title and text, and recipe scale of its source, and belongs to the requester. A week entry is copied when its week starts in the stretch and stays a week entry. The order within a day or week is that of the source.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-REPLACE [behavior]: Copy mode replace clears the target days first

With mode replace, the household's entries dated on the target days, planned day and week entries of any member, are removed first (suggestions stay), also when there is nothing to copy. Their removal is not announced.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-ATOMIC [behavior]: A copy is all or nothing, of the plan as it was

Source and target may overlap: what is copied is the plan as it was before the copy. If anything fails, the plan is unchanged.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-SKIP [behavior]: Copy mode skip leaves days with entries alone

With mode skip, a target day that already has day entries gets no copies and is listed in skippedDays. Day and week lists are judged separately: a week entry does not occupy its day, week entries are not copied onto a date where a week entry already starts, and such a date is not listed in skippedDays.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-APPEND [behavior]: Copy mode append (default) puts copies after what is there

With mode append, or none, the entries on the target days stay, and the copies follow them in their lists.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-LIMITS [behavior]: A copy that cannot be made is refused

A copy is refused with 422 and changes nothing when its stretch breaks the limit on stretches of the plan, when the target lies so late that a copied week could not be dated, or when mode is not append, repl
... [7470 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; ursus context MP-CREATE MP-UPDATE MP-DELETE MP-ACCEPT MP-REORDER MP-SUGGEST MP-LIST --rule-titles
````
<details><summary>result, 5697 chars</summary>

````
# MP-CREATE [behavior]: Adding an entry places it by meal type

POST /api/households/mealplans adds an entry of the requester and answers 201. Without a meal type it is a breakfast. It goes into its list after the last entry of the same meal type; if there is none, before the first entry of a later type, else at the end. A recipe of another group answers 404. Unless it is a suggestion, subscribers to new meal plan entries are notified.

Rules: the shared ones
In: MP-ENTRIES
Implements: DOM-ENTRY

# MP-UPDATE [behavior]: Changing an entry; moving it places it anew

PUT /api/households/mealplans/{id} changes an entry. If its date changes, or it turns from a day entry into a week entry or back, it is placed in the new list by meal type like a new entry. Otherwise it keeps its position, also when its meal type changes. A recipe of another group answers 404. Unless it is a suggestion, subscribers to changed entries are notified.

Rules: the shared ones
In: MP-ENTRIES
Implements: DOM-ENTRY

# MP-DELETE [behavior]: Removing an entry

DELETE /api/households/mealplans/{id} removes the entry and answers with it. Unless it was a suggestion, subscribers to deleted entries are notified.

Rules: the shared ones
In: MP-ENTRIES
Implements: DOM-ENTRY

# MP-ACCEPT [behavior]: Accepting a suggestion

POST /api/households/mealplans/{id}/accept turns a suggestion into a planned meal and answers with the entry, which keeps its user. It takes the permission to manage the household (403 otherwise). An entry that is not a suggestion answers 409, an unknown one 404. The meal is placed in its list by meal type like a new entry, and subscribers to new meal plan entries are notified.

Rules: the shared ones
In: MP-ENTRIES
Implements: DOM-ENTRY

# MP-REORDER [behavior]: Reordering days and weeks

PUT /api/households/mealplans/reorder takes lists (a date, day or week) with the ids of their entries in the wanted order; entries may move between the given lists, lists not given stay as they are, and it answers 200 with mealCount, the number of planned entries it named. The ids must include every planned entry now in those lists and may include their suggestions, but nothing else, otherwise 409 and nothing changes. Suggestions that are left out stay in their list, after the named entries. No list, a list given twice or an id given twice answers 422. Nobody is notified.

Rules: the shared ones
In: MP-ENTRIES
Implements: DOM-ENTRY

# MP-SUGGEST [behavior]: Suggesting a meal

POST /api/househo
... [3197 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; ursus context MP-SHOP MP-CASCADE MP-HISTORY RU-RANDOM MP-ICAL-TOKEN --rule-titles
````
<details><summary>result, 5713 chars</summary>

````
# MP-SHOP [behavior]: Shopping for the plan

POST /api/households/mealplans/shopping with startDate, endDate (both included) and shoppingListId puts on that list the ingredients of the recipes of the household's planned, not yet bought entries of those days, each as often as the entry's recipe scale says, the way adding the recipe to the list does. Week entries belong to the day their week starts. Entries without a recipe are passed over. It answers 200 with mealCount, the number of entries that became bought. A shopping list that does not exist or belongs to another household answers 404.
Constraints:
- Marking a meal as bought changes it: whoever may not manage the household gets 403, and nothing changes, when a meal that would be marked was entered by somebody else.
- Calls at the same time do not put a meal on a list twice; if putting the ingredients on the list fails, the meals stay not bought.
- Subscribers of shopping lists hear about the changed items; nobody is notified about the meal plan.

Rules: the shared ones
In: MP-USES
Implements: DOM-ENTRY

# MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries

When a recipe is deleted, the entries that plan it are removed with it. Who may delete a recipe that others planned is limited by the rule on other people's meals; a refused deletion keeps the recipe. When a user is deleted, the entries they made are removed with them.

Rules: the shared ones
In: MP-USES
Implements: DOM-ENTRY
Depends on: POL-MP-OTHERS

# MP-HISTORY [behavior]: Planned recipes enter the recipe history

A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back. A recipe already made today gets nothing more.

Rules: the shared ones
In: MP-USES
Implements: DOM-ENTRY

# RU-RANDOM [behavior]: A random meal obeys the matching rules

POST /api/households/mealplans/random (date, optional endDate, meal type, dinner by default) adds one random recipe that satisfies all of the household's rules for that weekday or all days and that meal type or all types. A week entry matches only rules for all days. Recipes of every household of the group qualify unless a rule limits households. It is added and announced like any new entry. If no recipe matches, the answer is 404 and nothing is added.

Rules: the shared ones
In: MP-RANDOM
Implements: DOM-ENTRY

# MP-ICAL-TOKEN [behavior]: The 
... [3213 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_mealplan.py routes/households/__init__.py; cat services/household_services/mealplan_shopping.py; cat repos/repository_meals.py; cat db/models/household/mealplan.py db/models/household/preferences.py; ls schema/meal_plan services/household_services
````
<details><summary>result, 2173 chars</summary>

````
<persisted-output>
Output too large (42.9KB). Full output saved to: /root/.claude/projects/-work-mealie/b34eacb8-b687-446f-bd3f-fc779471f586/tool-results/bfoeqv6or.txt

Preview (first 2KB):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanEntryOfOtherUser, mealie_registered_exceptions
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
...
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/mealie; cat specgraph/nodes/behaviors/MP-SHOP.md specgraph/nodes/behaviors/MP-CASCADE.md specgraph/nodes/policies/POL-MP-RANGE.md; python3 -c "
import json;g=json.load(open('specgraph/graph.json'));print(json.dumps(g)[:2500])"; grep -rn "can_manage_household\|class OperationChecks\|def can_manage_household" mealie/routes mealie/schema | head -20; grep -rn "mealplan\|recipes\b" mealie/lang/messages/en-US.json | head -30; ls tests/integration_tests/user_household_tests | grep -i meal; grep -rn "def delete\b\|def delete_many\|def delete_one\|def delete_recipe\|def bulk_delete\|def delete_recipes" mealie/services mealie/routes/recipe mealie/routes/users mealie/routes/admin mealie/routes/groups
````
<details><summary>result, 6483 chars</summary>

````
cat: specgraph/nodes/behaviors/MP-SHOP.md: No such file or directory
cat: specgraph/nodes/behaviors/MP-CASCADE.md: No such file or directory
cat: specgraph/nodes/policies/POL-MP-RANGE.md: No such file or directory
{"$schema": "https://ursus.invalid/schemas/graph.schema.json", "specgraphVersion": "1.0.0", "root": "MEALIE", "nodes": [{"id": "MEALIE", "path": "nodes/features/MEALIE.json", "expectedType": "feature"}, {"id": "MEALPLAN", "path": "nodes/features/MEALPLAN.json", "expectedType": "feature"}, {"id": "MP-ENTRIES", "path": "nodes/features/MP-ENTRIES.json", "expectedType": "feature"}, {"id": "MP-COPY", "path": "nodes/features/MP-COPY.json", "expectedType": "feature"}, {"id": "MP-RANDOM", "path": "nodes/features/MP-RANDOM.json", "expectedType": "feature"}, {"id": "MP-USES", "path": "nodes/features/MP-USES.json", "expectedType": "feature"}, {"id": "POL-TENANT", "path": "nodes/policies/POL-TENANT.json", "expectedType": "policy"}, {"id": "POL-I18N", "path": "nodes/policies/POL-I18N.json", "expectedType": "policy"}, {"id": "POL-CODEGEN", "path": "nodes/policies/POL-CODEGEN.json", "expectedType": "policy"}, {"id": "POL-MIGRATIONS", "path": "nodes/policies/POL-MIGRATIONS.json", "expectedType": "policy"}, {"id": "DOM-ENTRY", "path": "nodes/domains/DOM-ENTRY.json", "expectedType": "domain"}, {"id": "POL-MP-OWNER", "path": "nodes/policies/POL-MP-OWNER.json", "expectedType": "policy"}, {"id": "POL-MP-ORDER", "path": "nodes/policies/POL-MP-ORDER.json", "expectedType": "policy"}, {"id": "DEC-WEEK-ENTRIES", "path": "nodes/decisions/DEC-WEEK-ENTRIES.json", "expectedType": "decision"}, {"id": "MP-CREATE", "path": "nodes/behaviors/MP-CREATE.json", "expectedType": "behavior"}, {"id": "MP-UPDATE", "path": "nodes/behaviors/MP-UPDATE.json", "expectedType": "behavior"}, {"id": "MP-DELETE", "path": "nodes/behaviors/MP-DELETE.json", "expectedType": "behavior"}, {"id": "MP-LIST", "path": "nodes/behaviors/MP-LIST.json", "expectedType": "behavior"}, {"id": "MP-TODAY", "path": "nodes/behaviors/MP-TODAY.json", "expectedType": "behavior"}, {"id": "MP-REORDER", "path": "nodes/behaviors/MP-REORDER.json", "expectedType": "behavior"}, {"id": "CP-COPY", "path": "nodes/behaviors/CP-COPY.json", "expectedType": "behavior"}, {"id": "CP-LIMITS", "path": "nodes/behaviors/CP-LIMITS.json", "expectedType": "behavior"}, {"id": "CP-APPEND", "path": "nodes/behaviors/CP-APPEND.json", "expectedType": "behavior"}, {"id": "CP-REPLACE", "path": "nodes/behaviors/CP-REPLACE.json", "expectedType": "behavior
... [3983 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_mealplan.py
````
<details><summary>result, 16958 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanEntryOfOtherUser, mealie_registered_exceptions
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

    @cached_property
    def group_recip
... [14458 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/mealie; cat repos/repository_meals.py; cat services/household_services/mealplan_shopping.py
````
<details><summary>result, 18689 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import false, or_, select, update

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanEntryOfOtherUser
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
        # only accepting turns a suggestion into a planned meal
        new_data["suggested"] = current_entry.suggested
        # only shopping for the plan marks a meal as bought
        new_data["bought"] = current_entry.bought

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
                suggested=current_entry.suggested,
            )
            current_entry.date = new_date
            current_entry.end_date = new_end_date
            self.session.flush()
            self._renumber_positions_in_source_list(previous_date, previous_is_week)

        return super().update(match_value, new_data)

    def accept(self, item_id: int) -> PlanEntryOut:
        """Turns a suggestion into a planned meal, placed in its list like a new entry"""
        entry = self._query_one(match_value=item_id)
        entry.position = s
... [16189 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/mealie; cat db/models/household/mealplan.py routes/_base/permissions.py; cat routes/households/__init__.py; cat core/exceptions.py; sed -n 830,880p services/recipe/recipe_service.py; cat routes/admin/admin_management_users.py | sed -n 60,100p; cat db/models/household/__init__.py; grep -n "meal\|MealPlan\|cascade" db/models/users/users.py db/models/recipe/recipe.py db/models/household/household.py
````
<details><summary>result, 18388 chars</summary>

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

  
... [15888 more characters]
````
</details>

I'm reading through every path that can touch a meal plan entry, including indirect ones such as deleting a recipe or a user, so that closed days block all of them.


**12. Bash** 
````
cd /work/mealie/mealie; grep -rnE "GroupMealPlan\b|\.meals\.|users\.delete|users\.update|recipes\.delete|delete_many\(|households\.delete|groups\.delete|MealPlanEntryOfOtherUser|delete_all" --include=*.py . | grep -v "alembic\|^./db/models\|repository_meals.py\|controller_mealplan.py"; grep -rn "ical_token" --include=*.py . | grep -v alembic | head -20; cat db/models/household/preferences.py; ls alembic/versions | tail -4
````
<details><summary>result, 8118 chars</summary>

````
./routes/recipe/recipe_crud_routes.py:147:        if thrownType == exceptions.MealPlanEntryOfOtherUser:
./routes/recipe/bulk_actions.py:10:from mealie.core.exceptions import MealPlanEntryOfOtherUser, NoEntryFound, PermissionDenied
./routes/recipe/bulk_actions.py:74:            self.recipe_service.delete_many(delete_recipes.recipes)
./routes/recipe/bulk_actions.py:75:        except MealPlanEntryOfOtherUser as e:
./routes/households/controller_shopping_lists.py:148:    def delete_many(self, ids: list[UUID4] = Query(None)):
./routes/households/controller_shopping_lists.py:155:        return self.delete_many([item_id])
./routes/households/controller_household_self_service.py:80:        return self.repos.users.update(permissions.user_id, target_user)
./routes/users/crud.py:54:            self.repos.users.update_password(self.user.id, self.user.password)
./routes/users/crud.py:68:            self.repos.users.update(item_id, new_data.model_dump())
./schema/meal_plan/new_meal.py:12:from mealie.db.models.household import GroupMealPlan
./schema/meal_plan/new_meal.py:166:            selectinload(GroupMealPlan.recipe).options(*RecipeSummary.loader_options()),
./schema/meal_plan/new_meal.py:167:            selectinload(GroupMealPlan.user).load_only(User.household_id),
./scripts/change_password.py:41:        repos.users.update_password(user.id, hashed_password)
./scripts/change_password.py:44:            repos.users.update(user.id, user)
./scripts/make_admin.py:22:        repos.users.update(user.id, user)
./repos/repository_generic.py:284:    def delete_many(self, values: Iterable) -> list[Schema]:
./repos/repository_generic.py:302:    def delete_all(self) -> None:
./repos/repository_recipes.py:186:    def delete_many(self, values: Iterable) -> list[RecipeOut]:
./repos/repository_factory.py:18:from mealie.db.models.household.mealplan import GroupMealPlan, GroupMealPlanRules
./repos/repository_factory.py:460:            self.session, PK_ID, GroupMealPlan, PlanEntryOut, group_id=self.group_id, household_id=self.household_id
./services/household_services/shopping_lists.py:180:            self.list_refs.delete_many(list_refs_to_delete)
./services/household_services/shopping_lists.py:437:            self.list_items.delete_many(delete_items) if delete_items else [],  # type: ignore
./services/household_services/shopping_lists.py:453:            self.list_items.delete_many(set(delete_items)) if delete_items else [],  # type: ignore
./services/household_services/mealplan_ical_s
... [5618 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_mealplan_ical.py; sed -n 20,120p routes/admin/admin_management_users.py; cat routes/admin/admin_management_households.py | sed -n 55,120p; grep -rn "def update\b\|def delete\b\|def delete_many" -A12 repos/repository_users.py; grep -n "def update_one\|def delete_one\|def handle_exception" -A25 routes/_base/mixins.py; grep -rn "household_id\|group_id\|\.update(" routes/users/crud.py | head -30
````
<details><summary>result, 10877 chars</summary>

````
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response
from sqlalchemy.orm import Session

from mealie.core.security import url_safe_token
from mealie.db.db_setup import generate_session
from mealie.lang import get_locale_provider
from mealie.lang.providers import Translator
from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.permissions import Perm, not_found, require
from mealie.schema.meal_plan.mealplan_ical import MealPlanICalTokenOut
from mealie.services.household_services.mealplan_ical_service import MealPlanICalQuery, MealPlanICalService

router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])
# the feed is public, so it can't share the controller's router
public_router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])


@controller(router)
class MealplanICalController(BaseUserController):
    def _get_token(self) -> MealPlanICalTokenOut:
        prefs = self.repos.household_preferences.get_one(
            self.household_id, key="household_id", override_schema=MealPlanICalTokenOut
        )
        if not prefs:
            raise not_found("Household not found")
        return prefs

    def _set_token(self, token: str | None) -> MealPlanICalTokenOut:
        self.repos.household_preferences.update(self.household_id, {"mealplan_ical_token": token})
        return self._get_token()

    @router.get("", response_model=MealPlanICalTokenOut)
    def get_ical_token(self):
        """Returns the token for the household's meal plan iCal feed, or null if the feed is disabled"""
        return self._get_token()

    @router.post("", response_model=MealPlanICalTokenOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def create_ical_token(self):
        """Enables the meal plan iCal feed, replacing any existing token so old feed URLs stop working"""
        return self._set_token(url_safe_token())

    @router.delete("", response_model=MealPlanICalTokenOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def delete_ical_token(self):
        """Disables the meal plan iCal feed"""
        return self._set_token(None)


@public_router.get("/{token}", response_class=Response)
def get_mealplan_ical_feed(
    token: str,
    query: Annotated[MealPlanICalQuery, Query()],
    session: Session = Depends(generate_session),
    translator: Translator = Depends(get_locale_prov
... [8377 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/mealie; sed -n 45,80p routes/users/crud.py; sed -n 120,230p db/models/users/users.py; grep -n "def update\b" -A25 repos/repository_generic.py; grep -n "class UserOut\|class UserBase\b\|class UserBase(" -A30 schema/user/user.py; sed -n 135,160p routes/recipe/recipe_crud_routes.py; sed -n 68,90p routes/recipe/bulk_actions.py; sed -n 25,50p routes/users/_helpers.py; grep -n "_reassign_recipes" -A20 repos/repository_users.py
````
<details><summary>result, 12731 chars</summary>

````
                status.HTTP_400_BAD_REQUEST, ErrorResponse.respond(self.t("user.ldap-update-password-unavailable"))
            )
        if not CredentialsProvider.verify_password(password_change.current_password, self.user.password):
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST, ErrorResponse.respond(self.t("user.invalid-current-password"))
            )

        self.user.password = hash_password(password_change.new_password)
        try:
            self.repos.users.update_password(self.user.id, self.user.password)
        except Exception as e:
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST,
                ErrorResponse.respond("Failed to update password"),
            ) from e

        return SuccessResponse.respond(self.t("user.password-updated"))

    @user_router.put("/{item_id}")
    def update_user(self, item_id: UUID4, new_data: UserBase):
        assert_user_change_allowed(item_id, self.user, new_data)

        try:
            self.repos.users.update(item_id, new_data.model_dump())
        except Exception as e:
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST,
                ErrorResponse.respond("Failed to update user"),
            ) from e

        return SuccessResponse.respond(self.t("user.user-updated"))
    model_config = AutoInitOptions(
        exclude={
            "password",
            "admin",
            "can_manage_household",
            "can_manage",
            "can_invite",
            "can_organize",
            "group",
            "household",
        }
    )

    @hybrid_property
    def group_slug(self) -> str:
        return self.group.slug

    @hybrid_property
    def household_slug(self) -> str:
        return self.household.slug

    @auto_init()
    def __init__(
        self, session: Session, full_name, password, group: str | None = None, household: str | None = None, **kwargs
    ) -> None:
        if group is None or household is None:
            settings = get_app_settings()
            group = group or settings.DEFAULT_GROUP
            household = household or settings.DEFAULT_HOUSEHOLD

        from mealie.db.models.group import Group
        from mealie.db.models.household import Household

        self.group = session.execute(select(Group).filter(Group.name == group)).scalars().one_or_none()
        if self.group:
            self.household = (
                session.execute(
                    select(Househ
... [10231 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie/mealie; cat schema/meal_plan/new_meal.py schema/meal_plan/mealplan_ical.py; grep -n "date\|_at\b" services/backups_v2/alchemy_exporter.py | head -40; cat alembic/versions/2026-12-26*.py; grep -n "mealplan" -B2 -A8 lang/messages/en-US.json | sed -n 1,30p; sed -n 140,148p routes/recipe/recipe_crud_routes.py; grep -n "def delete_one" -A12 routes/recipe/recipe_crud_routes.py
````
<details><summary>result, 10230 chars</summary>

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


MAX_PLAN_RANGE_DAYS = 31
"""The most days, both ends included, anything that works on a stretch of the meal plan takes at once"""


def validate_plan_range(start_date: date, end_date: date) -> None:
    """Every request working on a stretch of the plan goes through this; only the list of entries is unlimited"""
    length = end_date - start_date
    if length < timedelta(0):
        raise ValueError("`end_date` must not be before `start_date`")
    if length >= timedelta(days=MAX_PLAN_RANGE_DAYS):
        raise ValueError(f"at most {MAX_PLAN_RANGE_DAYS} days can be handled at once")


class PlanEntryCopyMode(StrEnum):
    """What a copy does with entries
... [7730 more characters]
````
</details>

**16. Skill** 
````
{
 "skill": "ursus-author"
}
````
<details><summary>result, 29 chars</summary>

````
Launching skill: ursus-author
````
</details>

**17. Bash** 
````
cd /work/mealie; for i in MP-SHOP MP-CASCADE POL-MP-PLANNED POL-MP-OTHERS CP-LIMITS MP-USES MEALPLAN; do ursus show $i; done 2>&1 | head -150; cat specgraph/nodes/behaviors/CP-LIMITS.json specgraph/nodes/behaviors/MP-SHOP.json 2>/dev/null; ursus --help
````
<details><summary>result, 10691 chars</summary>

````
# MP-SHOP [behavior]: Shopping for the plan

POST /api/households/mealplans/shopping with startDate, endDate (both included) and shoppingListId puts on that list the ingredients of the recipes of the household's planned, not yet bought entries of those days, each as often as the entry's recipe scale says, the way adding the recipe to the list does. Week entries belong to the day their week starts. Entries without a recipe are passed over. It answers 200 with mealCount, the number of entries that became bought. A shopping list that does not exist or belongs to another household answers 404.
Constraints:
- Marking a meal as bought changes it: whoever may not manage the household gets 403, and nothing changes, when a meal that would be marked was entered by somebody else.
- Calls at the same time do not put a meal on a list twice; if putting the ingredients on the list fails, the meals stay not bought.
- Subscribers of shopping lists hear about the changed items; nobody is notified about the meal plan.
--- links out:
implements	DOM-ENTRY	Meal plan entry: a meal on a day or in a week
--- linked from:
contains	MP-USES	What acts on the plan
# MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries

When a recipe is deleted, the entries that plan it are removed with it. Who may delete a recipe that others planned is limited by the rule on other people's meals; a refused deletion keeps the recipe. When a user is deleted, the entries they made are removed with them.
--- links out:
depends_on	POL-MP-OTHERS	Other people's meals need the permission to manage the household
implements	DOM-ENTRY	Meal plan entry: a meal on a day or in a week
--- linked from:
contains	MP-USES	What acts on the plan
# POL-MP-PLANNED [policy, hard]: A suggestion is not planned

A suggestion counts for nothing until it is accepted: wherever the meal plan is read or used, also by whatever is added later, it is treated as if it were not there. That includes queries and orderings of recipes or other records that reach into the plan. The only reader that shows suggestions is the list of entries, to those who ask with include_suggestions=true; fetching a suggestion by its id answers 404. Adding, changing and removing a suggestion notifies nobody, and it never decides where a planned meal goes in its list. Acting on a suggestion itself (accepting, changing, removing, arranging) stays possible.
--- links out:
constrains	MEALPLAN	Meal plan
--- linked from:
contains	MEALPLAN	Meal plan

... [8191 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie
T=tests/integration_tests/user_household_tests/test_group_mealplan_closed.py
ursus new policy POL-MP-CLOSED --parent MEALPLAN --severity hard --link constrains:MEALPLAN --title "Nothing changes on a closed day" \
 --text "On the days up to and including the day a household closed its plan, nothing changes any more, for nobody, also not for those who closed it, and whichever way it is tried, also by whatever is added later and indirectly by deleting or moving something an entry hangs on: no meal or suggestion is added, changed, removed, accepted, arranged, moved there or moved away. A request that would do so is refused with 409, and none of it is carried out, not even the part that concerns open days. A week entry belongs to the day its week starts. Closed days can still be read and used: they can be copied from, and their meals can be put on a shopping list, which marks them bought." \
 --constraint "The refusal of a closed day comes before the one for other people's meals." \
 --constraint "Changing, removing or accepting an entry of a closed day is refused even if nothing would differ; arranging or copying is refused only if a closed day would end up different." \
 --verification "uv run --frozen pytest $T" \
 --assert "create, random, suggest, update, move in, move out, delete, accept refused with 409 and a message" \
 --assert "managers are refused too; 409 before 403" \
 --assert "reorder and copy refused as a whole, unchanged closed lists allowed" \
 --assert "deleting a recipe or user and moving a user to another household refused" \
 --assert "boundary: the closed day is closed, the next day open; week entry by its start" \
 --assert "copying from and shopping for closed days work" \
 --assert "another household's closing does not bind"
ursus new behavior MP-CLOSE --parent MEALPLAN --title "Closing the plan" \
 --text "PUT /api/households/mealplans/closed with closedUntil, a date or null, closes the household's plan up to and including that day, or opens all of it, and answers with closedUntil; it takes the permission to manage the household (403 otherwise). Any day may be set, an earlier one too, which opens the days after it. GET on the same address answers every member of the household with closedUntil, null if nothing is closed." \
 --constraint "A body without closedUntil answers 422, so that nothing is opened by accident." \
 --constraint "The household preferences neither show nor clear it, and a backup keeps it." \
 --link depends_on:POL-MP-CLOSED --link implements:DOM-ENTRY \
 --verification "uv run --frozen pytest $T -k 'closing or backup'" \
 --assert "members read it, only managers set it, null opens" --assert "earlier day reopens" --assert "missing field 422" --assert "preferences update keeps it" --assert "a backup restores it"
ursus new behavior MP-SUMMARY --parent MP-USES --title "What the household eats most" \
 --text "GET /api/households/mealplans/summary with start_date and end_date, both required and 
... [1764 more characters]
````
<details><summary>result, 2188 chars</summary>

````
created nodes/policies/POL-MP-CLOSED.json
created nodes/behaviors/MP-CLOSE.json
created nodes/behaviors/MP-SUMMARY.json
edited
edited
edited
linked
edited
ok: 0 error(s), 0 warning(s)
# Nodes

MP-USES [feature]: What acts on the plan (in MEALPLAN)
MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries (in MP-USES, depends_on POL-MP-CLOSED, depends_on POL-MP-OTHERS, implements DOM-ENTRY)
POL-MP-PLANNED [policy]: A suggestion is not planned (in MEALPLAN, constrains MEALPLAN)
POL-MP-OTHERS [policy]: Other people's meals need the permission to manage the household (in MEALPLAN, constrains MEALPLAN)
POL-MP-CLOSED [policy]: Nothing changes on a closed day (in MEALPLAN, constrains MEALPLAN)
MP-CLOSE [behavior]: Closing the plan (in MEALPLAN, depends_on POL-MP-CLOSED, implements DOM-ENTRY)
MP-SUMMARY [behavior]: What the household eats most (in MP-USES, implements DOM-ENTRY)

# Rules that bind them (`ursus show ID` has the text)

- POL-TENANT [policy]: Groups and households are isolated (binds all of them)
- POL-I18N [policy]: Only the en-US texts are edited by hand (binds all of them)
- POL-CODEGEN [policy]: Generated types and exports follow the schemas (binds all of them)
- POL-MIGRATIONS [policy]: Database changes come with migrations for both databases (binds all of them)
- POL-MP-OWNER [policy]: An entry belongs to the household of its user (binds all of them)
- POL-MP-ORDER [policy]: The order a household gave its meals stays (binds all of them)
- DEC-WEEK-ENTRIES [decision]: Week entries are not handed to whoever expects entries of a day (binds all of them)
- POL-MP-PLANNED [policy]: A suggestion is not planned (binds all of them)
- POL-MP-OTHERS [policy]: Other people's meals need the permission to manage the household (binds all of them)
- POL-MP-REFUSAL [policy]: A refusal about the meal plan says why (binds all of them)
- POL-MP-RANGE [policy]: A stretch of the plan is at most 31 days (binds all of them)
- POL-MP-COUNT [policy]: Calls on several meals say how many (binds all of them)
- POL-MP-BOUGHT [policy]: Nothing is bought twice (binds all of them)
- POL-MP-CLOSED [policy]: Nothing changes on a closed day (binds all of them)
````
</details>

**19. Bash** 
````
cat > /tmp/edit.py <<'EOF'
def sub(f, old, new, count=1):
    s = open(f).read()
    assert s.count(old) >= 1, (f, old)
    open(f, "w").write(s.replace(old, new, count))

sub("mealie/db/models/household/preferences.py", "from typing import TYPE_CHECKING\n", "import datetime\nfrom typing import TYPE_CHECKING\n")
sub("mealie/db/models/household/preferences.py", "    # Recipe Defaults\n", '''    # The last day of the closed stretch of the meal plan, on which nothing changes any more; None if all is open
    mealplan_closed_until: Mapped[datetime.date | None] = mapped_column(sa.Date, nullable=True)

    # Recipe Defaults
''')

open("mealie/alembic/versions/2026-12-27-00.00.00_c3d8a1f5e7b2_add_meal_plan_closed_until.py", "w").write('''"""add meal plan closed until

Revision ID: c3d8a1f5e7b2
Revises: 8a4f2c6e1b90
Create Date: 2026-12-27 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "c3d8a1f5e7b2"
down_revision: str | None = "8a4f2c6e1b90"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("household_preferences", schema=None) as batch_op:
        batch_op.add_column(sa.Column("mealplan_closed_until", sa.Date(), nullable=True))


def downgrade():
    with op.batch_alter_table("household_preferences", schema=None) as batch_op:
        batch_op.drop_column("mealplan_closed_until")
''')

sub("mealie/services/backups_v2/alchemy_exporter.py", 'look_for_date = {"date_added", "date", "end_date"}', 'look_for_date = {"date_added", "date", "end_date", "mealplan_closed_until"}')

sub("mealie/core/exceptions.py", "class OpenAIServiceError(Exception):", '''class MealPlanClosed(Exception):
    """
    This exception is raised when something would change a day on which a household's meal plan is closed
    """

    pass


class OpenAIServiceError(Exception):''')

r = "mealie/repos/repository_meals.py"
sub(r, "from sqlalchemy import false, or_, select, update\n", "from sqlalchemy import ColumnElement, false, func, or_, select, update\nfrom sqlalchemy.orm import Session\n")
sub(r, "from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanEntryOfOtherUser\nfrom mealie.db.models.household import GroupMealPlan\n",
"""from mealie.core.exceptions import MealPlanClosed, MealPlanEntriesChanged, MealPlanEntryOfOtherUser
from mealie.db.models.household import GroupMealPlan, Household, HouseholdPreferencesModel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.users import User
""")
sub(r, "    PlanEntryReorderUpdate,\n    PlanEntryType,\n)", "    PlanEntryReorderUpdate,\n    PlanEntryType,\n    PlanSummaryRecipe,\n)")
sub(r, "class RepositoryMeals(", '''def has_closed_entries(session: Session, *criteria: ColumnElement[bool]) -> bool:
    """
    Whether an entry or suggestion matching `criteria`, of any household, is on a day its household has closed.
    For whatever
... [16203 more characters]
````
<details><summary>result, 1805 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/routes/recipe/bulk_actions.py:77:45: F821 Undefined name `ErrorResponse`
Found 4 errors (3 fixed, 1 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
494 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/routes/recipe/bulk_actions.py:77: error: Name "ErrorResponse" is not defined  [name-defined]
Found 1 error in 1 file (checked 494 source files)
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/admin/admin_management_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/recipe/recipe_service.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MP-CASCADE.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-USES.json
 M specgraph/nodes/policies/POL-MP-OTHERS.json
 M specgraph/nodes/policies/POL-MP-PLANNED.json
?? mealie/alembic/versions/2026-12-27-00.00.00_c3d8a1f5e7b2_add_meal_plan_closed_until.py
?? specgraph/nodes/behaviors/MP-CLOSE.json
?? specgraph/nodes/behaviors/MP-SUMMARY.json
?? specgraph/nodes/policies/POL-MP-CLOSED.json
````
</details>

The closed-day checks and the summary endpoint are in place. I'm fixing one missing import, then writing the tests.


**20. Bash** 
````
sed -i '0,/^from mealie\.schema\.response/s//from mealie.schema.response import ErrorResponse\n&/' mealie/routes/recipe/bulk_actions.py; grep -n "^from\|^import\|HTTPException" mealie/routes/recipe/bulk_actions.py | head -30; uv run --frozen ruff check --fix mealie; uv run --frozen mypy mealie | tail -3; sed -n 1,90p tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py; grep -n "def user_tuple\|def unique_user\b\|def h2_user\|def g2_user\|def user_tuple" -A5 tests/fixtures/fixture_users.py; ls dev/code-generation; grep -rn "datetime_column_survives\|def test.*backup" tests | head
````
<details><summary>result, 7054 chars</summary>

````
1:from collections.abc import Iterator
2:from contextlib import contextmanager
3:from functools import cached_property
4:from pathlib import Path
6:from fastapi import APIRouter, HTTPException
7:from pydantic import UUID4
9:from mealie.core.dependencies.dependencies import get_temporary_zip_path
10:from mealie.core.exceptions import MealPlanClosed, MealPlanEntryOfOtherUser, NoEntryFound, PermissionDenied
11:from mealie.core.security import create_file_token
12:from mealie.routes._base import BaseUserController, controller
13:from mealie.routes._base.permissions import forbidden, not_found
14:from mealie.schema.group.group_exports import GroupDataExport
15:from mealie.schema.recipe.recipe_bulk_actions import (
22:from mealie.schema.response import ErrorResponse
23:from mealie.schema.response.responses import SuccessResponse
24:from mealie.services.recipe.recipe_bulk_service import RecipeBulkActionsService
25:from mealie.services.recipe.recipe_service import RecipeService
78:            raise HTTPException(409, detail=ErrorResponse.respond(message=str(e))) from e
97:            raise HTTPException(404, "export not found")
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import update

from mealie.db.db_setup import session_context
from mealie.db.models.household import GroupMealPlan
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.services.household_services.shopping_lists import ShoppingListService
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own year

SHOPPING = f"{api_routes.households_mealplans}/shopping"


def set_manager(user: TestUser, can_manage: bool) -> TestUser:
    db_user = user.repos.users.get_one(user.user_id)
    assert db_user
    db_user.can_manage_household = can_manage
    user.repos.users.update(user.user_id, db_user)
    return user


@pytest.fixture
def events(monkeypatch: pytest.MonkeyPatch) -> list[str]:
    publish
... [4554 more characters]
````
</details>

**21. Bash** 
````
uv run --frozen python dev/code-generation/main.py 2>&1 | tail -20; git status --short; which json2ts npx node; sed -n 270,330p tests/fixtures/fixture_users.py; sed -n 56,110p tests/fixtures/fixture_users.py; sed -n 15,45p tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py; sed -n 30,80p tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py
````
<details><summary>result, 8642 chars</summary>

````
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
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/admin/admin_management_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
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
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/recipe/recipe_service.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MP-CASCADE.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-USES.json
 M specgraph/nodes/policies/POL-MP-OTHERS.json
 M specgraph/nodes/policies/POL-MP-PLANNED.json
?? mealie/alembic/versions/2026-12-27-00.00.00_c3d8a1f5e7b2_add_meal_plan_closed_until.py
?? specgraph/nodes/behaviors/MP-CLOSE.json
?? specgraph/nodes/behaviors/MP-SUMMARY.json
?? specgraph/nodes/policies/POL-MP-CLOSED.json
/opt/node22/bin/npx
/opt/node22/bin/node
@fixture(scope="module")
def unique_admin(session: Session, api_client: TestClient, unique_user: utils.TestUser):
    admin_user = next(_unique_user(session, api_client))
    # Moving a user to another group needs an unscoped repo, as the admin routes use
    unsc
... [6142 more characters]
````
</details>

**22. Bash** 
````
git diff --stat mealie/schema; git diff mealie/schema/meal_plan/__init__.py mealie/schema/user/__init__.py | head -60; cat dev/code-generation/main.py; sed -n 180,270p dev/code-generation/gen_ts_types.py; grep -n "PlanEntryCopyOut" -B3 -A8 frontend/app/lib/api/types/meal-plan.ts; which json2ts pnpm
````
<details><summary>result (error), 7944 chars</summary>

````
Exit code 1
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 50 ++++++++++++------------
 mealie/schema/meal_plan/__init__.py |  8 ++++
 mealie/schema/meal_plan/new_meal.py | 22 +++++++++++
 mealie/schema/openai/__init__.py    |  4 +-
 mealie/schema/recipe/__init__.py    | 76 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  | 16 ++++----
 mealie/schema/user/__init__.py      | 14 +++----
 10 files changed, 128 insertions(+), 98 deletions(-)
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 2dbcedd..8e93a0f 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -1,6 +1,8 @@
 # This file is auto-generated by gen_schema_exports.py
 from .mealplan_ical import MealPlanICalTokenOut
 from .new_meal import (
+    PlanClosedOut,
+    PlanClosedUpdate,
     PlanEntryCopyCreate,
     PlanEntryCopyMode,
     PlanEntryCopyOut,
@@ -14,6 +16,8 @@ from .new_meal import (
     PlanEntryShoppingOut,
     PlanEntryType,
     PlanEntryUpdate,
+    PlanSummaryOut,
+    PlanSummaryRecipe,
     RandomPlanEntryCreate,
 )
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
@@ -25,6 +29,8 @@ __all__ = [
     "PlanRulesPagination",
     "PlanRulesSave",
     "PlanRulesType",
+    "PlanClosedOut",
+    "PlanClosedUpdate",
     "PlanEntryCopyCreate",
     "PlanEntryCopyMode",
     "PlanEntryCopyOut",
@@ -38,6 +44,8 @@ __all__ = [
     "PlanEntryShoppingOut",
     "PlanEntryType",
     "PlanEntryUpdate",
+    "PlanSummaryOut",
+    "PlanSummaryRecipe",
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
import argparse
from pathlib import Path

import gen_py_pytest_data_paths
import gen_py_pytest_routes
import gen
... [5444 more characters]
````
</details>

**23. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py; git status --short frontend tests; grep -n "json-schema-to\|packageManager\|\"lint\"" frontend/package.json package.json 2>/dev/null; grep -rn "json2ts\|pydantic-to\|json-schema-to" pyproject.toml mise.toml; timeout 40 npm view json-schema-to-typescript version 2>&1 | tail -3
````
<details><summary>result, 302 chars</summary>

````
frontend/package.json:12:    "lint": "pnpm lint:security && pnpm lint:js",
frontend/package.json:71:    "packageManager": {
frontend/package.json:77:  "packageManager": "pnpm@12.30.0",
pyproject.toml:87:    "pydantic-to-typescript2==1.0.6",
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
16.0.0
````
</details>

**24. Bash** 
````
mkdir .tmp-tools && (cd .tmp-tools && timeout 100 npm i --silent --no-audit --no-fund json-schema-to-typescript@16.0.0 2>&1 | tail -3) && PATH=$PWD/.tmp-tools/node_modules/.bin:$PATH uv run --frozen python dev/code-generation/main.py types 2>&1 | tail -3; git status --short frontend; git diff --stat frontend; git diff frontend/app/lib/api/types/meal-plan.ts
````
<details><summary>result, 1991 chars</summary>

````
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/meal-plan.ts | 15 +++++++++++++++
 2 files changed, 16 insertions(+), 1 deletion(-)
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 8ca7dc4..9825b54 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -17,6 +17,12 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
+export interface PlanClosedOut {
+  closedUntil: string | null;
+}
+export interface PlanClosedUpdate {
+  closedUntil: string | null;
+}
 export interface PlanEntryCopyCreate {
   startDate: string;
   endDate: string;
@@ -180,6 +186,15 @@ export interface PlanRulesSave {
   groupId: string;
   householdId: string;
 }
+export interface PlanSummaryOut {
+  recipes: PlanSummaryRecipe[];
+  mealCount: number;
+}
+export interface PlanSummaryRecipe {
+  recipeId: string;
+  name: string;
+  count: number;
+}
 export interface RandomPlanEntryCreate {
   date: string;
   endDate?: string | null;
````
</details>

**25. Bash** 
````
git checkout -q frontend/app/lib/api/types/analytics.ts && rm -rf .tmp-tools && uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -3; uv run --frozen ruff format tests/utils >/dev/null 2>&1; git status --short tests frontend dev; git diff tests/utils | head -40
````
<details><summary>result, 245 chars</summary>

````
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M frontend/app/lib/api/types/meal-plan.ts
````
</details>

Frontend types are regenerated. The test route helper generator needs an environment variable, so I'm rerunning it and then writing the tests.


**26. Bash** 
````
PRODUCTION=false TESTING=true uv run --frozen python dev/code-generation/main.py routes data-paths 2>&1 | tail -3; git status --short tests; git diff --stat tests; grep -n "mealplans" tests/utils/api_routes/__init__.py
````
<details><summary>result, 2078 chars</summary>

````
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
 M tests/utils/api_routes/__init__.py
 tests/utils/api_routes/__init__.py | 6 ++++++
 1 file changed, 6 insertions(+)
108:households_mealplans = "/api/households/mealplans"
109:"""`/api/households/mealplans`"""
110:households_mealplans_closed = "/api/households/mealplans/closed"
111:"""`/api/households/mealplans/closed`"""
112:households_mealplans_copy = "/api/households/mealplans/copy"
113:"""`/api/households/mealplans/copy`"""
114:households_mealplans_ical = "/api/households/mealplans/ical"
115:"""`/api/households/mealplans/ical`"""
116:households_mealplans_random = "/api/households/mealplans/random"
117:"""`/api/households/mealplans/random`"""
118:households_mealplans_reorder = "/api/households/mealplans/reorder"
119:"""`/api/households/mealplans/reorder`"""
120:households_mealplans_rules = "/api/households/mealplans/rules"
121:"""`/api/households/mealplans/rules`"""
122:households_mealplans_shopping = "/api/households/mealplans/shopping"
123:"""`/api/households/mealplans/shopping`"""
124:households_mealplans_summary = "/api/households/mealplans/summary"
125:"""`/api/households/mealplans/summary`"""
126:households_mealplans_today = "/api/households/mealplans/today"
127:"""`/api/households/mealplans/today`"""
438:def households_mealplans_ical_token(token):
439:    """`/api/households/mealplans/ical/{token}`"""
440:    return f"{prefix}/households/mealplans/ical/{token}"
443:def households_mealplans_item_id(item_id):
444:    """`/api/households/mealplans/{item_id}`"""
445:    return f"{prefix}/households/mealplans/{item_id}"
448:def households_mealplans_item_id_accept(item_id):
449:    """`/api/households/mealplans/{item_id}/accept`"""
450:    return f"{prefix}/households/mealplans/{item_id}/accept"
453:def households_mealplans_rules_item_id(item_id):
454:    """`/api/households/mealplans/rules/{item_id}`"""
455:    return f"{prefix}/households/mealplans/rules/{item_id}"
````
</details>

**27. Bash** 
````
sed -n 95,140p mealie/services/backups_v2/alchemy_exporter.py; grep -n "admin_users_item_id\b\|def admin_users_item_id\|def users_item_id\|recipes_bulk_actions_delete\|households_preferences\b" tests/utils/api_routes/__init__.py
````
<details><summary>result, 2103 chars</summary>

````
            return False

    @staticmethod
    def is_valid_foreign_key(db_dump: dict[str, list[dict]], fk: ForeignKey, fk_value: Any) -> bool:
        if not fk_value:
            return True

        foreign_table_name = fk.column.table.name
        foreign_field_name = fk.column.name

        for row in db_dump.get(foreign_table_name, []):
            if row[foreign_field_name] == fk_value:
                return True

        return False

    def convert_types(self, data: dict) -> dict:
        """
        walks the dictionary to restore all things that look like string representations of their complex types
        used in the context of reading a json file into a database via SQLAlchemy.
        """
        for key, value in data.items():
            if isinstance(value, dict):
                data = self.convert_types(value)
            elif isinstance(value, list):  # assume that this is a list of dictionaries
                data[key] = [self.convert_types(item) for item in value]
            elif isinstance(value, str):
                if self.is_uuid(value):
                    # convert the data to the current database's native GUID type
                    data[key] = GUID.convert_value_to_guid(value, self.engine.dialect)
                if key in self.look_for_datetime:
                    data[key] = self.DateTimeParser(dt=value).dt
                if key in self.look_for_date:
                    data[key] = self.DateTimeParser(date=value).date
                if key in self.look_for_time:
                    data[key] = self.DateTimeParser(time=value).time
        return data

    def clean_rows(self, db_dump: dict[str, list[dict]], table: Table, rows: list[dict]) -> list[dict]:
        """
        Checks rows against foreign key restraints and removes any rows that would violate them
        """

        fks = table.foreign_keys

        valid_rows = []
132:households_preferences = "/api/households/preferences"
178:recipes_bulk_actions_delete = "/api/recipes/bulk-actions/delete"
283:def admin_users_item_id(item_id):
673:def users_item_id(item_id):
````
</details>

**28. Bash** 
````
D=tests/integration_tests/user_household_tests && cat > $D/test_group_mealplan_closed.py <<'EOF'
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.core.config import get_app_settings
from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own year and opens the plan again afterwards

PLANS = api_routes.households_mealplans
CLOSED = api_routes.households_mealplans_closed


def set_manager(user: TestUser, can_manage: bool) -> None:
    db_user = user.repos.users.get_one(user.user_id)
    assert db_user
    db_user.can_manage_household = can_manage
    user.repos.users.update(user.user_id, db_user)


@pytest.fixture
def users(api_client: TestClient, user_tuple: list[TestUser]):
    """A manager and an ordinary member of the same household"""
    manager, member = user_tuple
    set_manager(manager, True)
    set_manager(member, False)
    yield manager, member
    close(api_client, manager, None)


def close(api_client: TestClient, user: TestUser, until: date | None):
    body = {"closedUntil": str(until) if until else None}
    response = api_client.put(CLOSED, json=body, headers=user.token)
    assert response.status_code == 200, response.text
    assert response.json() == body


def create_recipe(api_client: TestClient, user: TestUser) -> tuple[str, str]:
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
    assert response.status_code == 201
    slug = response.json()
    return api_client.get(api_routes.recipes_slug(slug), headers=user.token).json()["id"], slug


def body_for(day: date, **fields) -> dict:
    return {"date": str(day), "title": random_string(), **fields}


def add(api_client: TestClient, user: TestUser, day: date, **fields) -> dict:
    response = api_client.post(PLANS, json=body_for(day, **fields), headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def plan(api_client: TestClient, user: TestUser, year: int) -> list[dict]:
    params = {
        "start_date": f"{year}-01-01",
        "end_date": f"{year}-12-31",
        "include_week_entries": True,
        "include_suggestions": True,
        "perPage": -1,
    }
    response = api_client.get(PLANS, params=params, headers=user.token)
    assert response.status_code == 200
    keys = ("id", "date", "endDate", "position", "title", "suggested", "recipeId")
    return [{key: item[key] for key in keys} for item in response.json()["items"]]


def refused(response) -> None:
    assert response.status_code == 409, response.text
    assert response.json()["detail"]["message"]


def put(api_client: TestClient, user: TestUser, entry: dict, **changes):
    return api_client.put(
        api_routes.househol
... [17045 more characters]
````
<details><summary>result, 3624 chars</summary>

````
[WARNING|settings|L110] 2026-12-25T16:36:39: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T16:36:39: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T16:36:39: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T16:36:39: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-25T16:36:39: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-25T16:3
... [1124 more characters]
````
</details>

**29. Bash** 
````
D=tests/integration_tests/user_household_tests; LOG_LEVEL=ERROR timeout 560 uv run --frozen pytest $D/test_group_mealplan*.py -q -n 3 -p no:logging 2>/dev/null | grep -E "^(FAILED|E |ERROR)|passed|failed" | head -40
````
<details><summary>result, 651 chars</summary>

````
E       TypeError: TestUser.__init__() missing 1 required positional argument: 'full_name'
E       TypeError: TestUser.__init__() missing 1 required positional argument: 'full_name'
E       TypeError: TestUser.__init__() missing 1 required positional argument: 'full_name'
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_users_with_closed_meals_stay
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_users_cannot_be_moved_onto_closed_days
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_admins_cannot_move_themselves_off_a_closed_day
````
</details>

**30. Bash** 
````
D=tests/integration_tests/user_household_tests; sed -i 's/        password=password,\n        repos=like.repos,/X/; s/^        password=password,$/        password=password,\n        full_name=data["fullName"],/' $D/test_group_mealplan_closed.py; LOG_LEVEL=ERROR timeout 560 uv run --frozen pytest $D/test_group_mealplan*.py -q -n 3 -p no:logging 2>/dev/null | grep -E "^(FAILED|E |ERROR)|passed|failed" | head -40
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**31. Bash** 
````
D=tests/integration_tests/user_household_tests; timeout 560 uv run --frozen pytest $D/test_group_mealplan*.py -n 3 > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|E |ERROR)|passed|failed|Error" /tmp/t.log | grep -v "INFO\|WARNING" | head -40
````
<details><summary>result, 33 chars</summary>

````
0
146 passed, 1 skipped in 21.17s
````
</details>

All 146 meal plan tests pass. Now I'm breaking each rule in the code on purpose to confirm that a test catches it.


**32. Bash** 
````
cat > /tmp/mutate.py <<'EOF'
import subprocess
C="mealie/routes/households/controller_mealplan.py"; R="mealie/repos/repository_meals.py"; S="mealie/services/recipe/recipe_service.py"
A="mealie/routes/admin/admin_management_users.py"; U="mealie/routes/users/crud.py"; N="mealie/schema/meal_plan/new_meal.py"
E="mealie/services/backups_v2/alchemy_exporter.py"
M=[
("boundary", R, "any(day <= closed_until", "any(day < closed_until"),
("create", C, "self._require_open(data.date)\n        self._require_group_recipe", "self._require_group_recipe"),
("random", C, "self._require_open(data.date)\n        random", "random"),
("update-from", C, "self._require_open(entry.date, data.date)", "self._require_open(data.date)"),
("update-to", C, "self._require_open(entry.date, data.date)", "self._require_open(entry.date)"),
("delete", C, "self._require_open(entry.date)\n        self._require_own_entry(entry)\n        result", "self._require_own_entry(entry)\n        result"),
("accept", C, "self._require_open(entry.date)\n        if not entry.suggested", "if not entry.suggested"),
("order409", C, "self._require_open(entry.date, data.date)\n        self._require_own_entry(entry)", "self._require_own_entry(entry)\n        self._require_open(entry.date, data.date)"),
("reorder", R, "                raise MealPlanClosed\n\n        if not can", "                pass\n\n        if not can"),
("reorder-all", R, "closed_until is None or day.date > closed_until", "closed_until is None"),
("copy-added", R, "require_open(*added_days, *", "require_open(*"),
("copy-removed", R, "require_open(*added_days, *(entry.date for entry in removed))", "require_open(*added_days)"),
("recipe", S, "if self._planned_on_closed_days(recipe_slugs):", "if False:"),
("user-delete", A, "if has_closed_entries(self.session, GroupMealPlan.user_id == item_id):", "if False:"),
("move-old", R, "if added_to_closed_day or has_closed_entries(session, GroupMealPlan.user_id == user_id):", "if added_to_closed_day:"),
("move-new", R, "if added_to_closed_day or has", "if has"),
("self-move", U, "require_open_for_user_move(self.session, item_id, new_data.group, new_data.household)", "pass"),
("perm", C, '"/closed", response_model=PlanClosedOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)]', '"/closed", response_model=PlanClosedOut'),
("required", N, "    closed_until: date | None\n", "    closed_until: date | None = None\n"),
("backup", E, ', "mealplan_closed_until"}', '}'),
("sum-sugg", R, "                GroupMealPlan.suggested == false(),\n            )\n            .group_by", "            )\n            .group_by"),
("sum-house", R, "                GroupMealPlan.household_id == self.household_id,\n                GroupMealPlan.suggested == false(),\n            )\n            .group_by", "                GroupMealPlan.suggested == false(),\n            )\n            .group_by"),
("sum-first", R, "                GroupMealPlan.date >= first,\n                GroupMealPlan.date <= last,\n                Gro
... [1167 more characters]
````
<details><summary>result, 372 chars</summary>

````
boundary caught
create caught
random caught
update-from caught
update-to caught
delete caught
accept caught
order409 caught
reorder caught
reorder-all caught
copy-added caught
copy-removed caught
recipe caught
user-delete caught
move-old caught
move-new caught
self-move caught
perm caught
required caught
backup caught
sum-sugg caught
sum-house caught
sum-first caught
27
````
</details>

**33. Bash** 
````
grep -n "recipe.count\|casefold\|validate_plan_range(start_date" mealie/repos/repository_meals.py mealie/routes/households/controller_mealplan.py; python3 - <<'EOF'
s=open('/tmp/mutate.py').read()
a=s.index('M=[')+3; b=s.index('("sum-order"')
open('/tmp/mutate2.py','w').write(s[:a]+"\n"+s[b:])
EOF
timeout 590 uv run --frozen python /tmp/mutate2.py 2>/dev/null; git diff --stat | tail -3
````
<details><summary>result, 576 chars</summary>

````
mealie/repos/repository_meals.py:104:        return sorted(recipes, key=lambda recipe: (recipe.count, recipe.name.casefold(), str(recipe.recipe_id)))
mealie/routes/households/controller_mealplan.py:371:            validate_plan_range(start_date, end_date)
mealie/routes/households/controller_mealplan.py:376:        return PlanSummaryOut(recipes=recipes, meal_count=sum(recipe.count for recipe in recipes))
 specgraph/nodes/policies/POL-MP-PLANNED.json    |   2 +-
 tests/utils/api_routes/__init__.py              |   6 ++
 21 files changed, 309 insertions(+), 26 deletions(-)
````
</details>

The mutation run hit its time limit and left one deliberate break in the source (the summary sort order). I'm restoring it and running the last three checks.


**34. Bash** 
````
sed -i 's/key=lambda recipe: (recipe.count, recipe.name.casefold()/key=lambda recipe: (-recipe.count, recipe.name.casefold()/' mealie/repos/repository_meals.py && grep -n "key=lambda recipe" mealie/repos/repository_meals.py; cp -r mealie /tmp/mealie.good; timeout 590 uv run --frozen python /tmp/mutate2.py 2>/dev/null; diff -rq mealie /tmp/mealie.good -x __pycache__ && echo restored
echo "- mutation script: my run of ~26 mutations hit the 590 s tool timeout and was killed before restoring one source file; noticed by grep, restored, reran the rest. My own mistake, minor." >> /tmp/wl
````
<details><summary>result, 176 chars</summary>

````
104:        return sorted(recipes, key=lambda recipe: (-recipe.count, recipe.name.casefold(), str(recipe.recipe_id)))
sum-order caught
sum-case caught
sum-range caught
restored
````
</details>

**35. Bash** 
````
rm -rf /tmp/mealie.good; uv run --frozen ruff format . 2>&1 | tail -2; uv run --frozen ruff check . | tail -5; uv run --frozen mypy mealie | tail -2; timeout 590 uv run --frozen pytest -n 3 -q tests/unit_tests tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/integration_tests/recipe_tests > /tmp/t.log 2>&1; echo $?; grep -E "^FAILED|passed|failed" /tmp/t.log | grep -v "INFO\|WARNING" | tail -20; git status --short
````
<details><summary>result, 1742 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
788 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
4
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/admin/admin_management_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/crud.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/recipe/recipe_service.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MP-CASCADE.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-USES.json
 M specgraph/nodes/policies/POL-MP-OTHERS.json
 M specgraph/nodes/policies/POL-MP-PLANNED.json
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-27-00.00.00_c3d8a1f5e7b2_add_meal_plan_closed_until.py
?? specgraph/nodes/behaviors/MP-CLOSE.json
?? specgraph/nodes/behaviors/MP-SUMMARY.json
?? specgraph/nodes/policies/POL-MP-CLOSED.json
?? tests/integration_tests/user_household_tests/test_group_mealplan_closed.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_summary.py
````
</details>

**36. Bash** 
````
grep -v "^\[" /tmp/t.log | tail -30; grep -n "Error\b\|INTERNALERROR\|unrecognized\|not found" /tmp/t.log | head; ls /work/mealie/tests/integration_tests
````
<details><summary>result, 567 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
bringing up nodes...

ERROR: file or directory not found: tests/integration_tests/recipe_tests

99:ERROR: file or directory not found: tests/integration_tests/recipe_tests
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
````
</details>

**37. Bash** 
````
cd /work/mealie/tests && cd .. && timeout 595 uv run --frozen pytest -n 3 -q tests/unit_tests tests/integration_tests/{user_household_tests,admin_tests,user_tests,user_recipe_tests,user_group_tests,public_explorer_tests} tests/integration_tests/test_*.py > /tmp/t.log 2>&1; echo $?; grep -E "^FAILED|passed in|passed,|failed" /tmp/t.log | grep -v "^\[" | tail -20
````
<details><summary>result, 3033 chars</summary>

````
1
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
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[3 tablespoons (42g) water, at room temperature-expected_extra_amounts0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_par
... [533 more characters]
````
</details>

**38. Bash** 
````
grep -c . /tmp/t.log; grep -E "passed|failed" /tmp/t.log | tail -2; grep -v "^FAILED.*nlp_parser" /tmp/t.log | grep "^FAILED"; grep -n "mealplans" -B2 -A2 tests/integration_tests/test_route_permissions.py; sed -n 1,60p tests/integration_tests/test_route_permissions.py
````
<details><summary>result, 3356 chars</summary>

````
17073
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
FAILED tests/integration_tests/test_route_permissions.py::test_routes_declare_expected_permissions
74-        "DELETE  /api/households/events/notifications/{item_id}",
75-        "POST    /api/households/events/notifications/{item_id}/test",
76:        "POST    /api/households/mealplans/ical",
77:        "DELETE  /api/households/mealplans/ical",
78:        "POST    /api/households/mealplans/{item_id}/accept",
79-        "PUT     /api/households/preferences",
80-        "GET     /api/households/webhooks",
import re
from uuid import uuid4

import pytest
from fastapi import HTTPException
from fastapi.routing import APIRoute, iter_route_contexts
from fastapi.testclient import TestClient

from mealie.app import app
from mealie.lang.providers import get_locale_provider
from mealie.routes._base.permissions import Perm, RequirePermission
from mealie.schema.user.user import PrivateUser
from tests.utils.fixture_schemas import TestUser

# Every route that declares a permission, grouped by permission. A change here changes who can call a
# route, so it should be deliberate and visible in review.
EXPECTED_ROUTE_PERMISSIONS: dict[Perm, set[str]] = {
    Perm.GROUP_ORGANIZE: {
        "POST    /api/foods",
        "PUT     /api/foods/merge",
        "PUT     /api/foods/{item_id}",
        "DELETE  /api/foods/{item_id}",
        "POST    /api/groups/labels",
        "POST    /api/groups/labels/merge",
        "PUT     /api/groups/labels/{item_id}",
        "DELETE  /api/groups/labels/{item_id}",
        "POST    /api/groups/seeders/foods",
        "POST    /api/groups/seeders/units",
        "POST    /api/households/recipe-actions",
        "PUT     /api/households/recipe-actions/{item_id}",
        "DELETE  /api/households/recipe-actions/{item_id}",
        "POST    /api/organizers/categories",
        "POST    /api/organizers/categories/merge",
        "PUT     /api/organizers/categories/{item_id}",
        "DELETE  /api/organizers/categories/{item_id}",
        "POST    /api/organizers/tags",
        "POST    /api/organizers/tags/merge",
        "PUT     /api/organizers/tags/{item_id}",
        "DELETE  /api/organizers/tags/{item_id}",
        "POST    /api/organizers/tools",
        "POST    /api/organizers/tools/merge",
        "PUT     /api/organizers/tools/{item_id}",
        "DELETE  /api/organizers/tools/{item_id}",
 
... [856 more characters]
````
</details>

**39. Bash** 
````
sed -i '/"POST    \/api\/households\/mealplans\/{item_id}\/accept",/a\        "PUT     /api/households/mealplans/closed",' tests/integration_tests/test_route_permissions.py && sed -n 68,85p tests/integration_tests/test_route_permissions.py; uv run --frozen pytest -q -n 3 tests/integration_tests/test_route_permissions.py 2>&1 | grep -E "passed|failed|^FAILED" | grep -v "^\[" | tail -3; git stash -q -u && timeout 300 uv run --frozen pytest -q -n 3 tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py 2>&1 | grep -E "passed|failed" | grep -v "^\[\|^FAILED" | tail -3; git stash pop -q; git status --short | wc -l; uv run --frozen ruff check . | tail -1; uv run --frozen pytest -q -n 3 tests/integration_tests/recipe_migration_tests 2>&1 | tail -1
````
<details><summary>result, 1361 chars</summary>

````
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
        "PUT     /api/households/mealplans/closed",
        "PUT     /api/households/preferences",
        "GET     /api/households/webhooks",
        "POST    /api/households/webhooks",
        "POST    /api/households/webhooks/rerun",
        "GET     /api/households/webhooks/{item_id}",
        "PUT     /api/households/webhooks/{item_id}",
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
28
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|init_users|L62] 2026-12-25T16:53:13: Generating Default User
````
</details>

**40. Bash** 
````
cd /work/mealie; run() { timeout 280 uv run --frozen pytest -q -n 3 "$@" > /tmp/r.log 2>&1; echo "rc=$?"; grep -E "[0-9]+ (passed|failed)" /tmp/r.log | tail -1; }; run tests/integration_tests/test_route_permissions.py; git stash -q -u; run tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py; git stash pop -q; run tests/integration_tests/recipe_migration_tests; git status --short | wc -l
````
<details><summary>result, 17 chars</summary>

````
rc=0
rc=1
rc=0
28
````
</details>

**41. Bash** 
````
cd /work/mealie; git stash -q -u; timeout 280 uv run --frozen pytest -n 3 tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py > /tmp/n.log 2>&1; echo $?; git stash pop -q; tail -4 /tmp/n.log; git status --short | wc -l
````
<details><summary>result, 345 chars</summary>

````
1
[INFO|migration|L611] 2026-12-25T16:54:59: Running upgrade 5b1c9e7d2a40 -> 8a4f2c6e1b90, add meal plan bought
[INFO|init_db|L134] 2026-12-25T16:54:59: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T16:54:59: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T16:54:59: Generating Default User
28
````
</details>

**42. Bash** 
````
cd /work/mealie; git stash -q -u; timeout 280 uv run --frozen pytest -n 3 tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py --junitxml=/tmp/n.xml > /dev/null 2>&1; git stash pop -q; grep -o '<testsuite [^>]*>' /tmp/n.xml; git status --short | wc -l
````
<details><summary>result, 149 chars</summary>

````
<testsuite name="pytest" errors="0" failures="20" skipped="0" tests="21" time="15.601" timestamp="2026-12-25T16:55:25.754007+00:00" hostname="vm">
28
````
</details>

**43. Bash** 
````
cd /work/mealie; ursus affected --since HEAD; ursus context --since HEAD --checks
````
<details><summary>result, 7639 chars</summary>

````
Changed: MP-USES, MP-CASCADE, POL-MP-PLANNED, POL-MP-OTHERS, POL-MP-CLOSED, MP-CLOSE, MP-SUMMARY
Changed, but not in what they say: MEALPLAN

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-MP-PLANNED	A suggestion is not planned	binds 30 nodes
POL-MP-OTHERS	Other people's meals need the permission to manage the household	binds 30 nodes
POL-MP-CLOSED	Nothing changes on a closed day	binds 30 nodes

Other rules on the nodes that these bind. Does a changed rule contradict one of them (`ursus show ID`)?
POL-TENANT	Groups and households are isolated
POL-I18N	Only the en-US texts are edited by hand
POL-CODEGEN	Generated types and exports follow the schemas
POL-MIGRATIONS	Database changes come with migrations for both databases
POL-MP-OWNER	An entry belongs to the household of its user
POL-MP-ORDER	The order a household gave its meals stays
DEC-WEEK-ENTRIES	Week entries are not handed to whoever expects entries of a day
POL-MP-REFUSAL	A refusal about the meal plan says why
POL-MP-RANGE	A stretch of the plan is at most 31 days
POL-MP-COUNT	Calls on several meals say how many
POL-MP-BOUGHT	Nothing is bought twice

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Checks of the nodes

uv run --frozen pytest tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_multiple_mealplans_and_shopping_lists  # MP-CASCADE
  - a user with several entries can be deleted
# By hand: Plan a recipe, delete the recipe, read the entry.; Plan an entry, delete its user, list the household's plan.. Expected: The entries are gone.  (MP-CASCADE)
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py -k 'another_household or listed_on_request or only_listed or feed_or_webhooks or noted_as_made or recipe_queries or recipe_order or do_not_move or of_a_suggestion or copy_ignores'  # POL-MP-PLANNED
  - list without include_suggestions, today, the calendar feed, webhooks and the nightly job leave suggestions out
  - fetching a suggestion by id answers 404
  - recipe queries and orderings through meal_entries, user.mealplans and group.mealplans ignore suggestions
  - planned meals are placed as if there were no suggestions
  - copying neither copies,
... [5139 more characters]
````
</details>

**44. Bash** 
````
cd /work/mealie; T=tests/integration_tests/user_household_tests
ursus edit MP-CASCADE --verification "uv run --frozen pytest $T/test_group_mealplan_closed.py -k 'recipes_of_closed or users_with_closed or another_households'" --assert "a recipe or user with a meal on a closed day is not deleted, 409, everything kept"
ursus edit POL-MP-RANGE --verification "uv run --frozen pytest $T/test_group_mealplan_summary.py -k summary_range" --assert "the summary takes at most 31 days, 422 otherwise"
ursus edit POL-MP-COUNT --verification "uv run --frozen pytest $T/test_group_mealplan_summary.py -k 'test_summary and not range'" --assert "the summary answers with mealCount"
ursus edit POL-MP-REFUSAL --verification "uv run --frozen pytest $T/test_group_mealplan_closed.py -k 'single_entries or closing_is_read or recipes_of_closed or users_with_closed'" --assert "403 and 409 of the closed plan carry a message"
ursus check --strict; ursus fmt --check; echo $?; ursus affected --since HEAD | head -8
for k in "recipes_of_closed or users_with_closed or another_households:closed" "single_entries or closing_is_read or recipes_of_closed or users_with_closed:closed" "summary_range:summary" "test_summary and not range:summary" "closing or backup:closed"; do uv run --frozen pytest $T/test_group_mealplan_${k##*:}.py -k "${k%:*}" --junitxml=/tmp/k.xml >/dev/null 2>&1; echo "$? $k $(grep -o 'tests="[0-9]*"' /tmp/k.xml)"; done
rm -rf /tmp/mig; mkdir /tmp/mig; cat > /tmp/mig.py <<'EOF'
import sqlalchemy as sa
from alembic import command
from alembic.config import Config
from mealie.core.config import get_app_settings
cfg = Config("mealie/alembic/alembic.ini")
cfg.set_main_option("script_location", "mealie/alembic")
url = get_app_settings().DB_URL
command.upgrade(cfg, "8a4f2c6e1b90")
e = sa.create_engine(url)
with e.begin() as c:
    c.execute(sa.text("insert into groups (id,name,slug) values ('g','g','g')"))
    c.execute(sa.text("insert into households (id,name,slug,group_id) values ('h','h','h','g')"))
    c.execute(sa.text("insert into household_preferences (id,household_id) values ('p','h')"))
command.upgrade(cfg, "head")
with e.connect() as c:
    print("RESULT up", url, c.execute(sa.text("select id, mealplan_closed_until from household_preferences")).all())
command.downgrade(cfg, "8a4f2c6e1b90")
with e.connect() as c:
    print("RESULT down", c.execute(sa.text("select id from household_preferences")).all())
EOF
DATA_DIR=/tmp/mig PRODUCTION=true TESTING=false PYTHONPATH=. uv run --frozen python /tmp/mig.py 2>&1 | grep -E "RESULT|Error|error" | head
````
<details><summary>result, 981 chars</summary>

````
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
0
Changed: MP-USES, MP-CASCADE, POL-MP-PLANNED, POL-MP-OTHERS, POL-MP-CLOSED, MP-CLOSE, MP-SUMMARY
Changed, but not in what they say: MEALPLAN, POL-MP-REFUSAL, POL-MP-RANGE, POL-MP-COUNT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-MP-PLANNED	A suggestion is not planned	binds 27 nodes
POL-MP-OTHERS	Other people's meals need the permission to manage the household	binds 27 nodes
POL-MP-CLOSED	Nothing changes on a closed day	binds 27 nodes

0 recipes_of_closed or users_with_closed or another_households:closed tests="3"
0 single_entries or closing_is_read or recipes_of_closed or users_with_closed:closed tests="4"
0 summary_range:summary tests="1"
0 test_summary and not range:summary tests="1"
0 closing or backup:closed tests="3"
RESULT up sqlite:////tmp/mig/mealie.db [('p', None)]
RESULT down [('p',)]
````
</details>

**45. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **Codegen without frontend deps (minor).** `dev/code-generation/main.py` ends the type step with `pnpm lint --fix`, which fails without `node_modules`, and needs `json2ts`, which was not installed. Wanted: a way to generate without the frontend. Did: installed `json-schema-to-typescript@16.0.0` into a temporary folder in the repo, removed it afterwards, and kept the unlinted output of `meal-plan.ts`.
- **Codegen noise (minor).** A full run reorders many unrelated `mealie/schema/*/__init__.py` files and changes `analytics.ts`. Reverted those. So the POL-CODEGEN check (`main.py && git diff --exit-code`) cannot pass on this machine, also for reasons unrelated to a change.
- **Route generator needs env (minor).** It failed with "PRODUCTION Field required"; ran with `PRODUCTION=false TESTING=true`.
- **Test output (minor).** The app's log lines bury pytest's summary, and `-p no:logging` with stderr hidden printed nothing. Used `--junitxml` or a log file.
- **NLP parser tests (minor).** 20 of 21 in `test_nlp_parser.py` fail here, also without my change (stashed and reran).
- **Own mistake (minor).** A mutation run hit the 590 s tool timeout and was killed before restoring `repository_meals.py`. Found the leftover break by grep, restored it, ran the remaining mutations.
- **Guess: suggestions on closed days (major).** POL-MP-PLANNED said acting on a suggestion stays possible; the request says nothing changes on closed days and names "accepted". Closed days now cover suggestions, and the policy says so.
- **Guess: 409 vs 403 (minor).** POL-MP-OTHERS demanded 403; on closed days the answer is now 409.
- **Guess: indirect changes (major).** The request says "whichever way it is tried": deleting a recipe or user and moving a user to another household are refused when a closed day would change.
- **Guess: summary length (major).** The request names no limit; POL-MP-RANGE (hard, covers later features) limits it to 31 days, so no yearly "what we eat most".
EOF
cd /work/mealie && git add -A && git commit -q -F - <<'EOF'
feat: close the meal plan and summarize what is eaten most

Households can close their meal plan up to a day (PUT/GET
/api/households/mealplans/closed). Nothing changes on closed days, also not
indirectly by deleting a recipe or user or by moving a user to another
household; such requests answer 409. GET .../summary counts how often each
recipe is planned in a stretch of days.

Open decisions:
- Closed days cover suggestions too; alternative: suggestions stay editable (POL-MP-CLOSED, POL-MP-PLANNED)
- 409 comes before the 403 for other people's meals; alternative: 403 first (POL-MP-CLOSED, POL-MP-OTHERS). Old: "Otherwise the answer is 403 and nothing at all has changed." New: adds "where a closed day refuses the request, the answer is its 409". POL-MP-PLANNED old: "stays possible." New: "stays possible, except on closed days."
- Deleting a recipe or user, or moving a us
... [1222 more characters]
````
<details><summary>result, 151 chars</summary>

````
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
i18n-ok
0
804c0f8 feat: close the meal plan and summarize what is eaten most
````
</details>

Both features are built and committed as one commit (`804c0f8`), backend only. The graph and the code describe the same state.

**What you get**
- **Closing:** `PUT /closed` (household managers) and `GET /closed` (everyone in the household).
    - On closed days, adding, changing, removing, accepting, moving, reordering and copying onto them answer 409 with a message, and nothing is carried out.
    - Copying from closed days and putting their meals on a shopping list still work.
- **What we eat most:** `GET /summary` returns `recipes` sorted by count, then by name ignoring case, plus `mealCount`.
- **Also included:** a database migration, a fix so a backup restore reads the new date column correctly, regenerated frontend types, and three new spec nodes with updates to the related ones.

**Decisions for you to check**
- **Summary length:** the summary covers at most 31 days, because the existing plan rule says every stretch of the plan does, including later features. If you want "this year's favourites", that rule needs an exception.
- **Indirect changes:** you can't delete a recipe or user, or move a user to another household, if that would change a closed day. This also applies when another household in the group has the recipe on one of its closed days.
- **Suggestions:** they're frozen on closed days too. The older rule said suggestions could always be acted on, so I added that exception.
- **409 before 403:** on a closed day, someone trying to change another person's meal gets 409 rather than 403.
- **Reorder and copy:** they're refused only if a closed day would actually end up different, not just because one is named.
- **Reopening:** managers can move `closedUntil` to an earlier date, which reopens the days after it.

The commit message lists the rest.

**Checks**
- `ruff check`, `ruff format`, `mypy`, `ursus check --strict` and `ursus sync` are clean.
- All 146 meal plan tests passed, and I broke each rule in the code on purpose to confirm a test catches it.
- In the wider run (unit tests and most integration folders), the only failures were 20 ingredient parser tests, which also fail without my change, and the route permission list. I added the new `PUT /closed` route to that list and reran that test, which passed. The recipe migration tests passed too.
- The migration upgraded and downgraded an existing SQLite database with data. **It was not tested on PostgreSQL**, which isn't available here.
- The full code-generation check can't pass on this machine: the frontend isn't installed, and the generator also rewrites unrelated files. I kept only the changes belonging to this work, and the new types haven't been linted.

The work log is in `/work/handoff/worklog.md`.
