# 1 / s5


**1. Bash** 
````
cd /work/mealie; git status --short; git log --oneline|head -5; ls . specgraph .claude/skills /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 19207 chars</summary>

````
c7f2e8e feat: add a meal plan bin and clearing days
398037f feat: close past days of the meal plan, summarize planned recipes
ad27417 feat: shop for the meal plan, limit stretches to 31 days, count meals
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of th
... [16707 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; ursus context --outline
````
<details><summary>result, 10225 chars</summary>

````
# Nodes

MEALIE [feature]: Mealie
  MEALPLAN [feature]: Meal plan
    DOM-ENTRY [domain]: Meal plan entry: a meal on a day or in a week
    MP-BIN [feature]: Bin and clearing
      BIN-LIST [behavior]: The bin lists what was removed
      BIN-RESTORE [behavior]: Restoring a removed meal
      MP-CLEAR [behavior]: Clearing days
    MP-CLOSING [feature]: Closing the plan
      CL-CLOSE [behavior]: Closing and opening the plan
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
    MP-STATS [feature]: What we eat most
      ST-SUMMARY [behavior]: The summary counts how often each recipe is planned
    MP-SUGGEST [feature]: Suggested meals
      SG-ACCEPT [behavior]: Accepting a suggestion
      SG-SUGGEST [behavior]: Suggesting a meal
    MP-USES [feature]: What acts on the plan
      MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries
      MP-HISTORY [behavior]: Planned recipes enter the recipe history
      MP-ICAL [behavior]: The calendar feed shows the plan
      MP-ICAL-TOKEN [behavior]: The feed is off until a household manager enables it
      MP-WEBHOOK [behavior]: Webhooks send the planned meals
    POL-MP-BIN [policy]: A removed meal goes to the bin
    POL-MP-BOUGHT [policy]: Nothing of the plan is bought twice
    POL-MP-CLOSED [policy]: Closed days of the plan do
... [7725 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie; ursus context DOM-ENTRY CP-COPY CP-REPLACE CP-APPEND CP-ATOMIC CP-LIMITS MP-CLEAR MP-REORDER MP-UPDATE MP-CASCADE > /tmp/ctx.md; wc -c /tmp/ctx.md
````
<details><summary>result, 17 chars</summary>

````
14858 /tmp/ctx.md
````
</details>

**4. Bash** 
````
cd /work/mealie; ls mealie/routes/households mealie/services/household_services mealie/schema/meal_plan mealie/db/models/household mealie/repos tests/integration_tests/user_household_tests; ls mealie/alembic/versions | tail -5; grep -rn "meal\|Meal" mealie/routes/households/__init__.py
````
<details><summary>result, 2616 chars</summary>

````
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
meal_plan_bin.py
meal_plan_closing.py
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
mealplan_shopping.py
shopping_lists.py

tests/integration_tests/user_household_tests:
test_group_cookbooks.py
test_group_invitation.py
test_group_mealplan.py
test_group_mealplan_bin.py
test_group_mealplan_closing.py
test_group_mealplan_copy.py
test_group_mealplan_ical.py
test_group_mealplan_ownership.py
test_group_mealplan_rules.py
test_group_mealplan_shopping.py
test_group_mealplan_suggestions.py
test_group_mealplan_summary.py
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
2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py
2026-12-25-00.00.00_b7d41c9e52a3_add_meal_plan_suggested.py
2026-12-25-12.00.00_c4e8a1f07d26_add_meal_plan_bought.py
2026-12-25-18.00.00_d5f9b2a18c37_add_meal_plan_closed_until.py
2026-12-26-00.00.00_e7a3c5b91d42_add_meal_plan_bin.py
9:    controller_mealplan,
10:    controller_mealplan_ical,
11:    controller_mealplan_rules,
27:# mealplan_rules and mealplan_ical must be added before mealplan due to the way the routes are defined
28:router.include_router(controller_mealplan_rules.router)
29:router.include_router(controller_mealplan_ical.router)
3
... [116 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/tmp/ctx.md"
}
````
<details><summary>result, 15486 chars</summary>

````
1	# DOM-ENTRY [domain]: Meal plan entry: a meal on a day or in a week
2	
3	An entry has a date, a meal type, a recipe or a title (with optional text), and a recipe scale greater than 0 (default 1). The meal types, in their order, are breakfast, lunch, dinner, side, snack, drink, dessert. An entry is either a day entry (no end date) or a week entry, whose end date is exactly 6 days after its date; no other stretch exists. The recipe may be of any household of the group, never of another group. An entry is either planned or a suggestion (suggested): a wish that is not yet accepted. It is bought or not (bought). It is in the plan until it is removed; then it is in the household's bin.
4	
5	Rules: the shared ones
6	In: MEALPLAN
7	
8	# CP-COPY [behavior]: Copying moves every entry by the same number of days
9	
10	POST /api/households/mealplans/copy with startDate, endDate (both included) and targetStartDate copies the household's own entries of those days so that the first day lands on targetStartDate, and answers 201 with created (entries in the usual shape), skippedDays and mealCount (the number of new entries). A copy has the meal type, recipe or title and text, and recipe scale of its source, and belongs to the requester. A week entry is copied when its week starts in the stretch and stays a week entry. The order within a day or week is that of the source.
11	
12	Rules: the shared ones
13	In: MP-COPY
14	Implements: DOM-ENTRY
15	
16	# CP-REPLACE [behavior]: Copy mode replace clears the target days first
17	
18	With mode replace, the household's entries dated on the target days, day and week entries of any member, are removed first, also when there is nothing to copy. Without the permission to manage the household, the copy answers 403 and changes nothing when one of them was entered by somebody else. Suggestions stay. Their removal is not announced.
19	
20	Rules: the shared ones
21	In: MP-COPY
22	Implements: DOM-ENTRY
23	
24	# CP-APPEND [behavior]: Copy mode append (default) puts copies after what is there
25	
26	With mode append, or none, the entries on the target days stay, and the copies follow them in their lists.
27	
28	Rules: the shared ones
29	In: MP-COPY
30	Implements: DOM-ENTRY
31	
32	# CP-ATOMIC [behavior]: A copy is all or nothing, of the plan as it was
33	
34	Source and target may overlap: what is copied is the plan as it was before the copy. If anything fails, the plan is unchanged.
35	
36	Rules: the shared ones
37	In: MP-COPY
38	Implements: DOM
... [12986 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py mealie/schema/meal_plan/new_meal.py mealie/db/models/household/mealplan.py
````
<details><summary>result, 2146 chars</summary>

````
<persisted-output>
Output too large (58.2KB). Full output saved to: /root/.claude/projects/-work-mealie/df0fcecf-04aa-48ef-80ce-7214df33aa83/tool-results/bnz3fdiy1.txt

Preview (first 2KB):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import ValidationError

from mealie.core.exceptions import (
    MealPlanEntriesChanged,
    MealPlanEntryNotInBin,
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
    PlanBinOut,
    PlanClearOut,
    PlanClosedOut,
    PlanClosedUpdate,
    PlanClosedUpdateOut,
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntryShoppingCreate,
    PlanEntryShoppingOut,
    PlanEntryType,
    PlanStretch,
    PlanSummaryOut,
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

...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/mealie; cat mealie/repos/meal_plan_bin.py mealie/repos/meal_plan_closing.py mealie/alembic/versions/2026-12-26*; cat mealie/db/models/household/__init__.py; cat mealie/db/models/household/household.py; cat tests/integration_tests/user_household_tests/test_group_mealplan_copy.py | head -90
````
<details><summary>result, 14392 chars</summary>

````
"""
Removing meal plan entries. Nothing deletes them from the database: they go to the bin of the household whose plan
they were in. Everything which removes entries goes through here, also when it does so indirectly.
"""

from collections.abc import Iterable

from pydantic import UUID4
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.orm.attributes import flag_modified

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users import User


def keep_updated_at(entry: GroupMealPlan) -> None:
    """Moving an entry into or out of the bin is no change to what is recorded about it"""
    flag_modified(entry, "update_at")


def remove_entries(entries: Iterable[GroupMealPlan]) -> None:
    """Moves entries of the plan into the bin of their household, without committing"""
    removed_at = get_utc_now()  # one time for all entries removed together
    for entry in entries:
        keep_updated_at(entry)
        entry.removed_at = removed_at
        entry.removed_household_id = entry.household_id


def remove_entries_of_recipe(session: Session, recipe: RecipeModel) -> None:
    """
    Prepares the deletion of a recipe: its entries go to the bin, and none of its entries, those which were there
    before included, refers to it any more. Doesn't commit.
    """
    entries = session.scalars(select(GroupMealPlan).where(GroupMealPlan.recipe_id == recipe.id)).all()
    remove_entries([entry for entry in entries if entry.removed_at is None])
    for entry in entries:
        entry.title = entry.title or recipe.name or ""
        entry.recipe_id = None

    session.flush()
    session.expire(recipe, ["meal_entries"])


def remove_entries_of_user(session: Session, user: User) -> None:
    """
    Prepares the deletion of a user: their entries go to the bin, and everything of theirs in a bin is given to
    another user, of the same household if possible. Without another user in the group, the deletion of the user
    deletes the entries for good. Doesn't commit.
    """
    entries = session.scalars(select(GroupMealPlan).where(GroupMealPlan.user_id == user.id)).all()
    remove_entries([entry for entry in entries if entry.removed_at is None])

    heir_id: UUID4 | None = session.scalar(
        select(User.id)
        .where(User.group_id == user.group_id, User.id != user.id)
        .order_by(
     
... [11892 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; sed -n 1,400p mealie/routes/households/controller_mealplan.py | sed -n 45,400p
````
<details><summary>result, 15644 chars</summary>

````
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


def summary_stretch(start_date: date, end_date: date) -> PlanStretch:
    try:
        return PlanStretch(start_date=start_date, end_date=end_date)
    except ValidationError as e:
        detail = e.errors(include_context=False, include_input=False, include_url=False)
        raise HTTPException(status_code=422, detail=detail) from None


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
        if recipe_id is not None and self.group_recipes.get_one(recipe_id, "id") is None:
            raise not_found()

    @property
    def _restricted_to_user(self) -> UUID | None:
        """The one user whose entries the caller may change, move or remove; None if they may with every entry"""
        return None if self.user.can_manage_household else self.user.id

    def _not_your_entry(self) -> HTTPException:
        return forbidden(self.t("mealplan.not-your-entry"))

    def _require_may_alter(self, item_id: int) -> None:
        entry = self.repo.get_one(item_id)
        # an unknown entry is left to the
... [13144 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_meals.py; cat mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 2161 chars</summary>

````
<persisted-output>
Output too large (32.7KB). Full output saved to: /root/.claude/projects/-work-mealie/df0fcecf-04aa-48ef-80ce-7214df33aa83/tool-results/byoz24gw6.txt

Preview (first 2KB):
from collections.abc import Iterable
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import func, or_, select, update

from mealie.core.exceptions import (
    MealPlanClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotInBin,
    MealPlanEntryNotOwned,
    MealPlanNotASuggestion,
)
from mealie.db.models.household import GroupMealPlan, HouseholdPreferencesModel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
    PlanSummaryRecipe,
)

from .meal_plan_bin import keep_updated_at, remove_entries
from .meal_plan_closing import get_closed_until, require_no_closed_entries, require_open
from .repository_generic import HouseholdRepositoryGeneric


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    def _query(self, override_schema=None, with_options=True):
        # listing, reading, changing and removing single entries all start here: the bin is not part of the plan
        return super()._query(override_schema, with_options).where(GroupMealPlan.is_present())

    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
        current_entry = self._query_one(match_value=match_value)
        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
        new_data["user_id"] = current_entry.user_id
        # only `accept` turns a suggestion into a planned entry
        new_data["suggested"] = current_entry.suggested
        # only shopping for the plan marks an entry as bought, and nothing takes that back
        new_data["bought"] = current_entry.bought

...
</persisted-output>
````
</details>

**10. Bash** 
````
cd /work/mealie; cat mealie/db/models/household/mealplan.py; cat mealie/core/exceptions.py; sed -n 1,80p mealie/routes/_base/permissions.py; grep -n "lang\|mealplan\|meal" mealie/lang/messages/en-US.json | head -30; grep -n "meal\|class AllRepositories" -A4 mealie/repos/repository_factory.py | head -40; grep -n "Unique\|IntegrityError\|409" -r mealie/routes/households/*.py mealie/routes/_base/mixins.py | head
````
<details><summary>result, 16252 chars</summary>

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
    and_,
    false,
    orm,
)
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models.recipe.tag import Tag, plan_rules_to_tags

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.datetime import NaiveDateTime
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


class GroupMealPlan(SqlAlchemyB
... [13752 more characters]
````
</details>

Reading the repository layer, mixins and repo tests so the new templates and swap follow the existing meal plan patterns.


**11. Bash** 
````
cd /work/mealie; sed -n 30,250p mealie/repos/repository_meals.py
````
<details><summary>result, 10326 chars</summary>

````
class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    def _query(self, override_schema=None, with_options=True):
        # listing, reading, changing and removing single entries all start here: the bin is not part of the plan
        return super()._query(override_schema, with_options).where(GroupMealPlan.is_present())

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
        self.require_open(current_entry.date, new_date)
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

    def _insert_position(self, date_value: date, end_date_value: date | None, entry_type: str) -> int:
        if not self.household_id:
            raise Exception("household_id not set")

        entries = self.session.scalars(
            select(GroupMealPlan)
            .where(GroupMealPlan.is_planned())
   
... [7826 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; sed -n 250,460p mealie/repos/repository_meals.py; cat mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 16056 chars</summary>

````
        """Deleting a recipe removes its entries in every household of the group, so this is not household-scoped"""
        recipe_ids = select(RecipeModel.id).where(
            RecipeModel.slug.in_(recipe_slugs), RecipeModel.group_id == self.group_id
        )
        require_no_closed_entries(self.session, GroupMealPlan.recipe_id.in_(recipe_ids))

    def get_closed_until(self) -> date | None:
        return get_closed_until(self.session, self.household_id)

    def set_closed_until(self, closed_until: date | None) -> int:
        """Closes the plan up to and including `closed_until`; returns how many planned entries changed state"""
        if not self.household_id:
            raise Exception("household_id not set")

        preferences = self.session.scalars(
            select(HouseholdPreferencesModel).where(HouseholdPreferencesModel.household_id == self.household_id)
        ).one()
        previous = preferences.mealplan_closed_until
        meal_count = 0
        if closed_until != previous:
            # the days between the old and the new closing date change; no date means that no day is closed
            bounds = sorted(day for day in (previous, closed_until) if day is not None)
            stmt = select(func.count(GroupMealPlan.id)).where(
                GroupMealPlan.household_id == self.household_id,
                GroupMealPlan.is_planned(),
                GroupMealPlan.date <= bounds[-1],
            )
            if len(bounds) == 2:
                stmt = stmt.where(GroupMealPlan.date > bounds[0])
            meal_count = self.session.scalar(stmt) or 0

        preferences.mealplan_closed_until = closed_until
        self.session.commit()
        return meal_count

    def summarize_recipes(self, first: date, last: date) -> list[PlanSummaryRecipe]:
        """How often each recipe is planned on the days `first` through `last`, the most frequent first"""
        if not self.household_id:
            raise Exception("household_id not set")

        stmt = (
            select(RecipeModel.id, RecipeModel.name, func.count(GroupMealPlan.id))
            .join(GroupMealPlan, GroupMealPlan.recipe_id == RecipeModel.id)
            .where(
                GroupMealPlan.date >= first,
                GroupMealPlan.date <= last,
                GroupMealPlan.household_id == self.household_id,
                GroupMealPlan.is_planned(),
            )
            .group_by(RecipeModel.id, RecipeModel.name)
        )
        recipes = [
      
... [13556 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie; sed -n 400,520p mealie/routes/households/controller_mealplan.py; sed -n 15,110p mealie/routes/_base/mixins.py; grep -rn "household" mealie/routes/_base/base_controllers.py | head -20; grep -rn "move\|household_id" mealie/services/household_services/household_service.py mealie/routes/admin/admin_management_households.py | head -20; grep -rn "def delete_one\|def delete" mealie/repos/repository_household.py mealie/routes/admin/admin_management_*households.py
````
<details><summary>result, 9717 chars</summary>

````
    @router.get("/bin", response_model=PlanBinOut)
    def get_bin(self):
        return PlanBinOut(items=self.repo.get_bin())

    @router.post("/bin/{item_id}/restore", response_model=PlanEntryOut)
    def restore(self, item_id: int):
        """Puts a removed meal back on its day"""
        try:
            result = self.repo.restore(item_id, user_id=self.user.id, only_of=self._restricted_to_user)
        except MealPlanEntryNotInBin:
            raise not_found(self.t("mealplan.entry-not-in-bin")) from None
        except MealPlanEntryNotOwned:
            raise self._not_your_entry() from None
        except Exception as ex:
            self.mixins.handle_exception(ex)

        if not result.suggested:
            self._publish_created(result)

        return result

    @router.get("/{item_id}", response_model=PlanEntryOut)
    def get_one(self, item_id: int):
        result = self.mixins.get_one(item_id)
        if result.suggested:
            raise not_found(self.t("mealplan.entry-not-found"))

        return result

    @router.post("/{item_id}/accept", response_model=PlanEntryOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def accept_suggestion(self, item_id: int):
        """Turns a suggestion into a planned meal"""
        if not self.repo.get_one(item_id):
            raise not_found(self.t("mealplan.entry-not-found"))

        try:
            result = self.repo.accept(item_id)
        except MealPlanNotASuggestion:
            raise HTTPException(
                status_code=409,
                detail=ErrorResponse.respond(message=self.t("mealplan.not-a-suggestion")),
            ) from None

        self._publish_created(result)
        return result

    @router.put("/{item_id}", response_model=PlanEntryOut)
    def update_one(self, item_id: int, data: PlanEntryUpdate):
        self._require_may_alter(item_id)
        self._require_group_recipe(data.recipe_id)
        result = self.mixins.update_one(data, item_id)
        if result.suggested:
            return result

        self.publish_event(
            event_type=EventTypes.mealplan_entry_updated,
            document_data=EventMealplanData(
                operation=EventOperation.update,
                mealplan_id=result.id,
                recipe_id=result.recipe_id,
                recipe_name=result.recipe.name if result.recipe else None,
                recipe_slug=result.recipe.slug if result.recipe else None,
                date=result.date,
                end_da
... [7217 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; sed -n 460,560p mealie/repos/repository_meals.py; sed -n 60,130p mealie/routes/admin/admin_management_households.py; grep -rn "households\b.*delete\|def delete" mealie/routes/admin/admin_management_groups.py | head; grep -rn "household_preferences\|delete" mealie/repos/repository_household.py; grep -rn "PRAGMA\|foreign_keys" mealie/db; grep -n "mealplan\|households_recipe\|def _check\|UniqueConstraint" tests/utils/api_routes/__init__.py | head -30; grep -rn "households/mealplans" tests/integration_tests/*permission* tests/unit_tests 2>/dev/null | head; grep -rln "Perm\.\|route.*permission" tests | head
````
<details><summary>result, 11626 chars</summary>

````
                    GroupMealPlan(
                        session=self.session,
                        date=new_date,
                        end_date=source.end_date + offset if source.end_date is not None else None,
                        position=position,
                        entry_type=source.entry_type,
                        title=source.title,
                        text=source.text,
                        recipe_id=source.recipe_id,
                        recipe_scale=source.recipe_scale,
                        group_id=self.group_id,
                        user_id=user_id,
                    )
                )

            changed = copies + (targets if data.mode is PlanEntryCopyMode.replace else [])
            if closed_until is not None and any(entry.date <= closed_until for entry in changed):
                raise MealPlanClosed

            if data.mode is PlanEntryCopyMode.replace:
                remove_entries(targets)

            # day lists before week lists on each date
            copies.sort(key=lambda entry: (entry.date, entry.end_date is not None, entry.position))
            for entry in copies:
                self.session.add(entry)
            self.session.flush()

            # build the response before committing, so a failure here also leaves the plan unchanged
            stmt = (
                self._query()
                .where(GroupMealPlan.id.in_([entry.id for entry in copies]))
                .execution_options(populate_existing=True)
            )
            created_by_id = {entry.id: entry for entry in self.session.scalars(stmt)}
            result = PlanEntryCopyOut(
                created=[self.schema.model_validate(created_by_id[entry.id]) for entry in copies],
                skipped_days=sorted(day for day, is_week in occupied if not is_week),
                meal_count=len(copies),
            )

            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        return result

    def claim_for_shopping(self, first: date, last: date, only_of: UUID4 | None = None) -> list[PlanEntryOut]:
        """
        Marks the entries with a recipe which still have to be bought as bought, and returns them.

        The entries are those dated `first` through `last`; a week entry is dated on the day its week starts.
        With `only_of`, nothing is claimed if one of them belongs to another user. Each entry is claimed by
        one caller only, a
... [9126 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie; cat dev/code-generation/main.py; grep -n "dev:generate" -A8 mise.toml; grep -n "py:check\|py:mypy\|py:lint\|py:format\|py:migrate" -A6 mise.toml; ursus context BIN-RESTORE CP-SKIP CP-NOTIFY MP-LIST --rule-titles; ursus show MEALPLAN MP-COPY --checks | head -30; ursus show CP-ATOMIC MP-REORDER --checks
````
<details><summary>result, 11268 chars</summary>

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
58:[tasks."dev:generate"]
59-description = "Run code generators (TypeScript types, schema exports, test helpers)"
60-run = "uv run python dev/code-generation/main.py"
61-depends_post = ["py:format"]
62-
63-[tasks."dev:services"]
64-description = "Start Postgres and Mailpit containers"
65-dir = "docker"
66-run = "docker compose -f docke
... [8768 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; sed -n 1,140p tests/integration_tests/test_route_permissions.py; grep -rn "remove_entries_of_recipe\|require_no_closed_entries_of_recipes\|delete(RecipeModel\|session.delete(recipe" mealie; grep -rn "households\b" mealie/services/backups_v2/alchemy_exporter.py | head; ursus show POL-MP-SUGGESTION DEC-WEEK-ENTRIES MP-CASCADE --checks
````
<details><summary>result, 9278 chars</summary>

````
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
        "POST    /api/units",
        "PUT     /api/units/merge",
        "PUT     /api/units/{item_id}",
        "DELETE  /api/units/{item_id}",
    },
    Perm.GROUP_MANAGE: {
        "POST    /api/groups/ai-providers/providers",
        "POST    /api/groups/ai-providers/providers/test",
        "GET     /api/groups/ai-providers/providers/{provider_id}",
        "PUT     /api/groups/ai-providers/providers/{provider_id}",
        "DELETE  /api/groups/ai-providers/providers/{provider_id}",
        "POST    /api/groups/ai-providers/providers/{provider_id}/test",
        "GET     /api/groups/ai-providers/prompts",
        "PUT     /api/groups/ai-provide
... [6778 more characters]
````
</details>

**17. MarkChapter** 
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

**18. Bash** 
````
cd /work/mealie; set -e
T=tests/integration_tests/user_household_tests
TV="uv run --frozen pytest $T/test_group_mealplan_templates.py"
SV="uv run --frozen pytest $T/test_group_mealplan_swap.py"
ursus new feature MP-TEMPLATES --parent MEALPLAN --title "Templates" --text "A household keeps a good week and uses it again."
ursus new domain DOM-TEMPLATE --parent MP-TEMPLATES --title "Template: a saved stretch of the plan" \
  --text "A template belongs to one household and has a name, a number of days from 1 to 31 and meals. Each meal has its day within those days, is a day meal or a week meal, and has a meal type, title, text, recipe, recipe scale and its place among the meals of its day or week. It is a copy of what was planned: nothing that later happens to the plan changes it, and it belongs to no user. Every member of the household may list, save, apply and delete its templates; nobody outside it can, and to them a template does not exist: 404." \
  --constraint "A name is not empty, is kept without surrounding blanks and is used once per household, compared exactly (case counts)." \
  --constraint "Deleting a recipe does not delete template meals: they have no recipe any more, and one without a title gets the recipe's name as its title." \
  --constraint "Deleting a household deletes its templates." \
  --verification "$TV -k 'domain'" --assert "another household gets 404 and does not see it" --assert "any member may use templates" --assert "a deleted recipe leaves the meal with its name as title" --assert "a household with templates can be deleted"
ursus new behavior TP-SAVE --parent MP-TEMPLATES --title "Saving a template" \
  --text "POST /api/households/mealplans/templates with name, startDate and endDate (both included) saves the household's planned entries of those days, of every member, as a template, and answers 201 with id, name and mealCount (the number of meals saved). A week entry is saved when its week starts in the stretch. Days without meals count as days of the template, and a stretch without any meals can be saved. A name already used in the household answers 409, an empty name 422; neither saves anything." \
  --link implements:DOM-TEMPLATE --link implements:DOM-ENTRY \
  --verification "$TV -k 'save'" --assert "201 with id, name and mealCount" --assert "suggestions, removed meals and meals outside the stretch are not saved" --assert "the plan changing later does not change the template" --assert "409 for a used name, per household; 422 for an empty one" --assert "31 days are saved, 32 and a reversed stretch are 422" --assert "closed days can be saved"
ursus new behavior TP-MANAGE --parent MP-TEMPLATES --title "Listing and deleting templates" \
  --text "GET /api/households/mealplans/templates answers with items, the household's templates (id and name) by name, ignoring case. DELETE /api/households/mealplans/templates/{id} removes one with its meals, leaves the plan as it is, and answers 200 with id, name and mealCount (the num
... [4841 more characters]
````
<details><summary>result, 3855 chars</summary>

````
created nodes/features/MP-TEMPLATES.json
created nodes/domains/DOM-TEMPLATE.json
created nodes/behaviors/TP-SAVE.json
created nodes/behaviors/TP-MANAGE.json
created nodes/behaviors/TP-APPLY.json
created nodes/behaviors/MP-SWAP.json
edited
edited
no change
edited
ok: 0 error(s), 0 warning(s)
Changed: DEC-WEEK-ENTRIES, MP-CASCADE, POL-MP-SUGGESTION, MP-TEMPLATES, DOM-TEMPLATE, TP-SAVE, TP-MANAGE, TP-APPLY, MP-SWAP
Changed, but not in what they say: MEALPLAN, MP-ENTRIES

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-WEEK-ENTRIES	Week entries are not handed to whoever expects entries of a day	binds 42 nodes
POL-MP-SUGGESTION	A suggestion is not planned	binds 43 nodes

Other rules on the nodes that these bind. Does a changed rule contradict one of them (`ursus show ID`)?
POL-TENANT	Groups and households are isolated
POL-I18N	Only the en-US texts are edited by hand
POL-CODEGEN	Generated types and exports follow the schemas
POL-MIGRATIONS	Database changes come with migrations for both databases
POL-MP-OWNER	An entry belongs to the household of its user
POL-MP-ORDER	The order a household gave its meals stays
POL-MP-REFUSAL	A refusal about the meal plan says why
POL-MP-STRETCH	A stretch of the plan is at most 31 days
POL-MP-COUNT	A call on several meals says how many
POL-MP-BOUGHT	Nothing of the plan is bought twice
POL-MP-CLOSED	Closed days of the plan do not change
POL-MP-BIN	A removed meal goes to the bin

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DEC-WEEK-ENTRIES [decision]: Week entries are not handed to whoever expects entries of a day (constrains MEALPLAN)
MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries (in MP-USES, implements DOM-ENTRY)
POL-MP-SUGGESTION [policy]: A suggestion is not planned (in MEALPLAN, constrains MEALIE)
MP-TEMPLATES [feature]: Templates (in MEALPLAN)
DOM-TEMPLATE [domain]: Template: a saved stretch of the plan (in MP-TEMPLATES)
TP-SAVE [behavior]: Saving a template (in MP-TEMPLATES, implements DOM-ENTRY, implements DOM-TEMPLATE)
TP-MANAGE [behavior]: Listing and deleting templates (in MP-TEMPLATES, implements DOM-TEMPLATE)
TP-APPLY [behavior]: Applying a template (in MP-TEMPLATES, implements DOM-ENTRY, implements DOM-TEMPLATE)
... [1355 more characters]
````
</details>

**19. MarkChapter** 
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

**20. Bash** 
````
cd /work/mealie; grep -n "def meals\|def group_meal_plan_rules" -B3 -A8 mealie/repos/repository_factory.py; grep -n "class HouseholdRepositoryGeneric" -A30 mealie/repos/repository_generic.py; grep -n "def create\b\|def create(" -A20 mealie/repos/repository_generic.py | head -30; cat mealie/db/models/_model_base.py | sed -n 1,80p; cat mealie/schema/meal_plan/__init__.py; grep -n "MealPlan\|mealplan" mealie/db/models/group/group.py
````
<details><summary>result, 5951 chars</summary>

````
455-    # Meal Plan
456-
457-    @cached_property
458:    def meals(self) -> RepositoryMeals:
459-        return RepositoryMeals(
460-            self.session, PK_ID, GroupMealPlan, PlanEntryOut, group_id=self.group_id, household_id=self.household_id
461-        )
462-
463-    @cached_property
464:    def group_meal_plan_rules(self) -> RepositoryMealPlanRules:
465-        return RepositoryMealPlanRules(
466-            self.session,
467-            PK_ID,
468-            GroupMealPlanRules,
469-            PlanRulesOut,
470-            group_id=self.group_id,
471-            household_id=self.household_id,
472-        )
559:class HouseholdRepositoryGeneric[Schema: MealieModel, Model: SqlAlchemyBase](RepositoryGeneric[Schema, Model]):
560-    def __init__(
561-        self,
562-        session: Session,
563-        primary_key: str,
564-        sql_model: type[Model],
565-        schema: type[Schema],
566-        *,
567-        group_id: UUID4 | None | NotSet,
568-        household_id: UUID4 | None | NotSet,
569-    ) -> None:
570-        super().__init__(session, primary_key, sql_model, schema)
571-        if isinstance(group_id, NotSet):
572-            raise ValueError("group_id must be set")
573-        self._group_id = group_id or None
574-
575-        if isinstance(household_id, NotSet):
576-            raise ValueError("household_id must be set")
577-        self._household_id = household_id or None
186:    def create(self, data: Schema | BaseModel | dict) -> Schema:
187-        try:
188-            data = data if isinstance(data, dict) else data.model_dump()
189-            new_document = self.model(session=self.session, **data)
190-            self.session.add(new_document)
191-            self.session.commit()
192-        except Exception:
193-            self.session.rollback()
194-            raise
195-
196-        self.session.refresh(new_document)
197-
198-        return self.schema.model_validate(new_document)
199-
200-    def create_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
201-        new_documents = []
202-        try:
203-            for document in data:
204-                document = document if isinstance(document, dict) else document.model_dump()
205-                new_document = self.model(session=self.session, **document)
206-                new_documents.append(new_document)
import string
from datetime import datetime

from sqlalchemy import Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, d
... [3451 more characters]
````
</details>

**21. Bash** 
````
cd /work/mealie; cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "mealie/db/models/household/mealplan.py"
with open(m, "a") as f: f.write('''

class GroupMealPlanTemplate(BaseMixins, SqlAlchemyBase):
    """A stretch of a household's plan, kept as a copy to be used again"""

    __tablename__ = "group_meal_plan_templates"
    __table_args__ = (UniqueConstraint("household_id", "name", name="meal_plan_template_household_id_name_key"),)

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    household_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("households.id"), nullable=False, index=True)
    household: Mapped[Household] = orm.relationship("Household", back_populates="mealplan_templates")
    name: FilterableColumn[str] = mapped_column(String, nullable=False)
    days: Mapped[int] = mapped_column(Integer, nullable=False)
    """The length of the saved stretch, days without meals included"""

    meals: Mapped[list[GroupMealPlanTemplateMeal]] = orm.relationship(
        "GroupMealPlanTemplateMeal",
        cascade="all, delete-orphan",
        order_by="GroupMealPlanTemplateMeal.day, GroupMealPlanTemplateMeal.position, GroupMealPlanTemplateMeal.id",
    )

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlanTemplateMeal(BaseMixins, SqlAlchemyBase):
    __tablename__ = "group_meal_plan_template_meals"

    template_id: Mapped[GUID] = mapped_column(
        GUID, ForeignKey("group_meal_plan_templates.id"), nullable=False, index=True
    )
    day: Mapped[int] = mapped_column(Integer, nullable=False)
    """Days after the first day of the saved stretch"""
    is_week: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    position: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    entry_type: Mapped[str] = mapped_column(String, nullable=False)
    title: Mapped[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(String, nullable=False)
    recipe_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    recipe_scale: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)

    @auto_init()
    def __init__(self, **_) -> None:
        pass
''')

sub("mealie/db/models/household/__init__.py", "from .mealplan import GroupMealPlan, GroupMealPlanRules",
    "from .mealplan import GroupMealPlan, GroupMealPlanRules, GroupMealPlanTemplate, GroupMealPlanTemplateMeal")
sub("mealie/db/models/household/__init__.py", '    "GroupMealPlan",\n', '    "GroupMealPlan",\n    "GroupMealPlanRules",\n    "GroupMealPlanTemplate",\n    "GroupMealPlanTemplateMeal",\n')
sub("mealie/db/models/hou
... [24867 more characters]
````
<details><summary>result, 2600 chars</summary>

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
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
797 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_recipes.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 1 error.
[*] 1 fixable with `--fix`.
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MP-CASCADE.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-ENTRIES.json
 M specgraph/nodes/policies/POL-MP-SUGGESTION.json
?? mealie/alembic/versions/2026-12-27-00.00.00_f3b8d6a41c07_add_meal_plan_templates.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/plan_templates.py
?? specgraph/nodes/behaviors/MP-SWAP.json
?? specgraph/nodes/behaviors/TP-APPLY.json
?? specgraph/nodes/behaviors/TP-MANAGE.json
?? specgraph/nodes/behaviors/TP-
... [100 more characters]
````
</details>

The code and graph changes are written. I'm now checking what the code generator changed, since its TypeScript step failed without the frontend dependencies.


**22. Bash** 
````
cd /work/mealie; git diff --stat mealie/schema; git diff mealie/schema/user/__init__.py | head -30; uv run --frozen ruff check --fix . 2>&1 | tail -3; sed -n 200,250p dev/code-generation/gen_ts_types.py; ls frontend/app/lib/api/types | head; which pnpm node npx
````
<details><summary>result, 3623 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 50 ++++++++++++------------
 mealie/schema/meal_plan/__init__.py | 18 +++++++++
 mealie/schema/openai/__init__.py    |  4 +-
 mealie/schema/recipe/__init__.py    | 76 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  | 16 ++++----
 mealie/schema/user/__init__.py      | 14 +++----
 9 files changed, 116 insertions(+), 98 deletions(-)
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
@@ -77,10 +83,4 @@ __all__ = [
     "UserRatingUpdate",
     "UserRatings",
     "UserSummary",
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 1 error (1 fixed, 0 remaining).
    ignore_dirs = ["__pycache__", "static", "_mealie"]

    skipped_files: list[Path] = []
    skipped_dirs: list[Path] = []
    failed_modules: list[Path] = []

    generator_inputs = []
    for module in schema_path.iterdir():
        if module.is_dir() and module.stem in ignore_dirs:
            skipped_dirs.append(module)
            continue

        if not module.is_dir() or not module.joinpath("__init__.py").is_file():
            skipped_files.append(module)
            continue

        ts_out_name = module.name.replace("_", "-") + ".ts"
        out_path = types_dir.joinpath(ts_out_name)

        try:
            path_as_module = path_to_module(module)
            models = extract_pydantic_models(import_module(path_as_module))
            generator_inputs.append((module, path_as_module, out_path, models))
        except Exception:
            failed_modules.append(module)
            log.exception(f"Module Error: {module}")

    out_paths: list
... [1123 more characters]
````
</details>

**23. Bash** 
````
cd /work/mealie; for f in _mealie admin group household openai recipe response user; do git checkout -q mealie/schema/$f/__init__.py; done; uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | tail -4; git status --short tests frontend; which json2ts; uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iv "^ " | head -20; git status --short frontend; (cd frontend && timeout 200 pnpm install --frozen-lockfile 2>&1 | tail -5)
````
<details><summary>result, 1830 chars</summary>

````
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[15:05:29] INFO     python-dotenv could not find configuration file   main.py:69
INFO     2026-12-25T15:05:29 - Generating frontend types...
WARNING  2026-12-25T15:05:29 - Secrets directory '/run/secrets' does not exist
WARNING  2026-12-25T15:05:29 - Secrets directory '/run/secrets' does not exist
ERROR    2026-12-25T15:05:29 - Module Error: /work/mealie/mealie/schema/user
Traceback (most recent call last):
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
ERROR    2026-12-25T15:05:29 - Module Error: /work/mealie/mealie/schema/user
Traceback (most recent call last):
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
ERROR    2026-12-25T15:05:29 - Module Error: /work/mealie/mealie/schema/recipe
Traceback (most recent call last):
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
ERROR    2026-12-25T15:05:29 - Module Error: /work/mealie/mealie/schema/recipe
Traceback (most recent call last):
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
ERROR    2026-12-25T15:05:29 - Module Error: /work/mealie/mealie/schema/response
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Already up to date
Done in 391ms using pnpm v11.28.12
````
</details>

**24. Bash** 
````
cd /work/mealie; ls frontend/node_modules 2>/dev/null | head; ls frontend/node_modules/.bin 2>/dev/null | grep -i "json2ts\|eslint\|vue-tsc"; ls frontend/package.json frontend/pnpm-lock.yaml; git status --short; PRODUCTION=false uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | tail -4; git status --short tests
````
<details><summary>result, 1595 chars</summary>

````
@mdi
@nuxt
@nuxtjs
@stylistic
@types
@vite-pwa
@vitejs
@vitest
@vue
@vueuse
eslint
eslint-config-prettier
frontend/package.json
frontend/pnpm-lock.yaml
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MP-CASCADE.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-ENTRIES.json
 M specgraph/nodes/policies/POL-MP-SUGGESTION.json
?? mealie/alembic/versions/2026-12-27-00.00.00_f3b8d6a41c07_add_meal_plan_templates.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/plan_templates.py
?? specgraph/nodes/behaviors/MP-SWAP.json
?? specgraph/nodes/behaviors/TP-APPLY.json
?? specgraph/nodes/behaviors/TP-MANAGE.json
?? specgraph/nodes/behaviors/TP-SAVE.json
?? specgraph/nodes/domains/DOM-TEMPLATE.json
?? specgraph/nodes/features/MP-TEMPLATES.json
1 file reformatted
                    INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
 M tests/utils/api_routes/__init__.py
````
</details>

**25. Bash** 
````
cd /work/mealie; grep -n "json2ts\|json-schema-to" mise.toml frontend/package.json; git diff --stat tests; mkdir -p .tmp-tools && cd .tmp-tools && timeout 120 npm install --no-audit --no-fund json-schema-to-typescript 2>&1 | tail -3; ls node_modules/.bin | head
````
<details><summary>result, 194 chars</summary>

````
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
 tests/utils/api_routes/__init__.py | 14 ++++++++++++++
 1 file changed, 14 insertions(+)

added 15 packages in 1s
js-yaml
json2ts
prettier
````
</details>

**26. Bash** 
````
timeout 120 npm install --no-audit --no-fund json-schema-to-typescript@16.0.0 2>&1 | tail -1; cd /work/mealie; PATH=$PWD/.tmp-tools/node_modules/.bin:$PATH PRODUCTION=false timeout 500 uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -E "ERROR|Error|WARN|error" | head -20; git status --short frontend mealie/schema
````
<details><summary>result, 1478 chars</summary>

````
up to date in 288ms
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
    raise CalledProcessError(retcode, process.args,
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/schema/meal_plan/__init__.py
?? mealie/schema/meal_plan/plan_templates.py
````
</details>

**27. Bash** 
````
cd /work/mealie/frontend && timeout 300 npx --no-install nuxt prepare 2>&1 | tail -3; npx --no-install eslint --fix app/lib/api/types/*.ts 2>&1 | tail -5; cd ..; git diff frontend; git status --short
````
<details><summary>result, 4814 chars</summary>

````
(Use node --trace-warnings ... to show where the warning was created)

* Types generated in .nuxt.
npm warn EBADDEVENGINES Invalid name "pnpm" does not match "npm" for "packageManager"
npm warn EBADDEVENGINES {
npm warn EBADDEVENGINES   current: { name: 'npm', version: '10.9.9' },
npm warn EBADDEVENGINES   required: { name: 'pnpm', version: '12.30.0', onFail: 'warn' }
npm warn EBADDEVENGINES }
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index bf2c4f7..49486b5 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -5,8 +5,8 @@
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
 */
 
-export type PlanEntryCopyMode = "append" | "replace" | "skip";
 export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
+export type PlanEntryCopyMode = "append" | "replace" | "skip";
 export type PlanRulesDay = "monday" | "tuesday" | "wednesday" | "thursday" | "friday" | "saturday" | "sunday" | "unset";
 export type PlanRulesType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert" | "unset";
 export type LogicalOperator = "AND" | "OR";
@@ -20,30 +20,6 @@ export interface MealPlanICalTokenOut {
 export interface PlanBinOut {
   items: PlanEntryOut[];
 }
-export interface PlanClearOut {
-  mealCount: number;
-}
-export interface PlanClosedOut {
-  closedUntil: string | null;
-}
-export interface PlanClosedUpdate {
-  closedUntil: string | null;
-}
-export interface PlanClosedUpdateOut {
-  closedUntil: string | null;
-  mealCount: number;
-}
-export interface PlanEntryCopyCreate {
-  startDate: string;
-  endDate: string;
-  targetStartDate: string;
-  mode?: PlanEntryCopyMode;
-}
-export interface PlanEntryCopyOut {
-  created: PlanEntryOut[];
-  skippedDays: string[];
-  mealCount: number;
-}
 export interface PlanEntryOut {
   date: string;
   endDate: string | null;
@@ -112,6 +88,30 @@ export interface ToolOut {
   recipeCount: number;
   householdsWithTool: string[];
 }
+export interface PlanClearOut {
+  mealCount: number;
+}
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
+export interface PlanEntryCopyCreate {
+  startDate: string;
+  endDate: string;
+  targetStartDate: string;
+  m
... [2314 more characters]
````
</details>

Types are regenerated with the project's own generator. Next I'll remove the temporary tool folder and write the tests.


**28. Bash** 
````
cd /work/mealie; rm -rf .tmp-tools; rm -rf frontend/.nuxt.bak; git status --short | grep -c .; sed -n 1,80p tests/integration_tests/user_household_tests/test_group_mealplan_ownership.py; grep -n "def unprivileged_user\|def h2_user\|def g2_user\|def user_tuple\|def unique_user\|def \w*user\w*(" tests/fixtures/fixture_users.py; grep -n "subscrib\|EventBusService" tests/integration_tests/user_household_tests/test_group_mealplan_copy.py | head
````
<details><summary>result, 4207 chars</summary>

````
28
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# `unique_user` manages the household, `unprivileged_user` is in it without any permission.
# The tests share a household, so each one works on its own dates.


def add(api_client: TestClient, user: TestUser, entry_date: date, **fields) -> dict:
    payload = {"date": entry_date.isoformat(), "title": random_string(), **fields}
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def plan(api_client: TestClient, user: TestUser, on: date) -> list[dict]:
    response = api_client.get(
        api_routes.households_mealplans,
        headers=user.token,
        params={"perPage": -1, "start_date": on, "end_date": on, "include_suggestions": True},
    )
    assert response.status_code == 200
    return response.json()["items"]


def assert_refused(response) -> None:
    assert response.status_code == 403, response.text
    assert response.json()["detail"]["message"]


def new_recipe(user: TestUser) -> RecipeOut:
    return user.repos.recipes.create(
        RecipeDraft(user_id=user.user_id, group_id=user.group_id, name=random_string()),
    )


@pytest.mark.parametrize("suggested", [False, True])
def test_member_cannot_change_or_remove_others_entries(
    api_client: TestClient, unique_user: TestUser, unprivileged_user: TestUser, suggested: bool
):
    on = date(2201, 1 + suggested, 1)
    entry = add(api_client, unique_user, on, suggested=suggested)
    url = api_routes.households_mealplans_item_id(entry["id"])
    before = plan(api_client, unique_user, on)

    assert_refused(api_client.put(url, json={**entry, "title": "changed"}, headers=unprivileged_user.token))
    assert_refused(api_client.put(url, json={**entry, "date": "2201-03-01"}, headers=unprivileged_user.token))
    assert_refused(api_client.delete(url, headers=unprivileged_user.token))

    assert plan(api_client, unique_user, on) == before


def test_other_households_entry_stays_unknown(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    entry = add(api_client, unique_user, date(2201, 7, 1))
    url = api_routes.households_mealplans_item_id(entry["id"])

    for r
... [1707 more characters]
````
</details>

**29. Bash** 
````
cd /work/mealie; sed -n 395,450p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; sed -n 1,60p tests/integration_tests/user_household_tests/test_group_mealplan_closing.py; sed -n 56,200p tests/fixtures/fixture_users.py; grep -n "admin_households\b\|admin_households_item\|households_mealplans_templates\|households_mealplans_swap\|recipes_slug(\|households_mealplans_closed" tests/utils/api_routes/__init__.py; grep -rn "pytest -n\|xdist\|addopts" pyproject.toml
````
<details><summary>result, 10362 chars</summary>

````
    assert get_entries(api_client, h2_user, source, target) == theirs


def test_copy_mealplan_sends_one_notification(
    api_client: TestClient, unique_user: TestUser, monkeypatch: pytest.MonkeyPatch
):
    source = date(2114, 3, 1)
    target = date(2114, 4, 1)
    empty = date(2114, 8, 1)
    for offset in range(3):
        create_entry(api_client, unique_user, day(source, offset), f"source {offset}")
        create_entry(api_client, unique_user, day(target, offset), f"old {offset}")

    calls: list[dict] = []
    committed_ids: list[set[int]] = []

    def record(_, **kwargs):
        calls.append(kwargs)
        # a separate session only sees what has been committed
        with session_context() as session:
            ids = kwargs["document_data"].mealplan_ids
            committed_ids.append(set(session.scalars(select(GroupMealPlan.id).where(GroupMealPlan.id.in_(ids)))))

    # recorded after the setup, which publishes events of its own
    monkeypatch.setattr(EventBusService, "dispatch", record)

    created = copy_entries(api_client, unique_user, source, day(source, 2), target, "replace")["created"]

    assert len(calls) == 1
    call = calls[0]
    assert call["event_type"] is EventTypes.mealplan_entry_created
    assert str(call["household_id"]) == unique_user.household_id
    assert str(call["group_id"]) == unique_user.group_id
    assert call["message"] == "3 meal plan entries copied for 2114-04-01 to 2114-04-03"
    assert call["document_data"].model_dump(mode="json") == {
        "document_type": "mealplan",
        "operation": "create",
        "mealplan_ids": [entry["id"] for entry in created],
        "date": "2114-04-01",
        "end_date": "2114-04-03",
    }
    assert committed_ids == [{entry["id"] for entry in created}]

    # nothing is created: an empty range which still clears the target days, and a fully skipped copy
    assert copy_entries(api_client, unique_user, empty, day(empty, 1), target, "replace")["created"] == []
    assert copy_entries(api_client, unique_user, source, source, day(target, 2), "skip")["created"] == []
    assert len(calls) == 1

    # a failed copy
    def fail(*_):
        raise RuntimeError("insert failed")

    event.listen(GroupMealPlan, "before_insert", fail)
    try:
        response = api_client.post(
            api_routes.households_mealplans_copy,
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.repos.all_repositories import get_rep
... [7862 more characters]
````
</details>

**30. Bash** 
````
cd /work/mealie; D=tests/integration_tests/user_household_tests
cat > $D/test_group_mealplan_templates.py <<'EOF'
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event

from mealie.db.models.household import GroupMealPlan
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# `unique_user` manages the household, `unprivileged_user` is in it without any permission, `h2_user` is in another
# household of the group. They are shared by the tests, so each one works on its own year and uses its own names.

URL = api_routes.households_mealplans_templates


def day(start: date, offset: int) -> date:
    return start + timedelta(days=offset)


def add(api_client: TestClient, user: TestUser, on: date, title: str, *, week: bool = False, **fields) -> dict:
    payload = {"date": on.isoformat(), "endDate": day(on, 6).isoformat() if week else None, "title": title, **fields}
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def plan(api_client: TestClient, user: TestUser, first: date, last: date) -> list[dict]:
    """Everything dated `first` through `last`, suggestions included"""
    response = api_client.get(
        api_routes.households_mealplans,
        headers=user.token,
        params={
            "perPage": -1,
            "start_date": first,
            "end_date": last,
            "include_week_entries": True,
            "include_suggestions": True,
        },
    )
    assert response.status_code == 200
    return [entry for entry in response.json()["items"] if entry["date"] >= first.isoformat()]


def listed(entries: list[dict]) -> list[tuple[str, bool, str]]:
    ordered = sorted(entries, key=lambda e: (e["date"], e["endDate"] is not None, e["position"]))
    return [(e["date"], e["endDate"] is not None, e["title"]) for e in ordered]


def post_template(api_client: TestClient, user: TestUser, first: date, last: date, name: str | None = None):
    payload = {"name": name or random_string(), "startDate": first.isoformat(), "endDate": last.isoformat()}
    return api_client.post(URL, json=payload, headers=user.token)


def save(api_client: TestClient, user: TestUser, first: date, last: date, name: str | None = None) -> dict:
    response = post_template(api_client, user, first, last, name)
    assert response.status_code == 201, response.text
    return response.json()


def post_apply(api_client: TestClient, user: TestUser, template_id: str, start: date, **fields):
    url = api_routes.households_mealplans_templates_template_id_apply(template_id)
    return api_client.pos
... [23315 more characters]
````
<details><summary>result, 4128 chars</summary>

````
126:households_mealplans_shopping = "/api/households/mealplans/shopping"
150:households_shopping_lists = "/api/households/shopping/lists"
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
2 files reformatted, 797 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|migration|L611] 2026-12-25T15:07:06: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T15:07:06: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T15:07:06: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T15:07:06: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T15:07:06: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T15:07:06: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T15:07:06: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T15:07:06: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T15:07:06: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T15:07:06: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T15:07:06: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T15:07:06: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T15:07:06: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T15:07:06: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T15:07:06: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T15:07:06: Running upgrade a9f823e9
... [1628 more characters]
````
</details>

**31. Bash** 
````
cd /work/mealie; D=tests/integration_tests/user_household_tests; timeout 500 uv run --frozen pytest $D/test_group_mealplan_templates.py $D/test_group_mealplan_swap.py -n 3 -p no:logging 2>&1 | grep -E "^E |^FAILED|passed|failed|^tests.*Error|test_" | head -40
````
<details><summary>result, 1155 chars</summary>

````
_ ERROR collecting tests/integration_tests/user_household_tests/test_group_mealplan_swap.py _
ImportError while importing test module '/work/mealie/tests/integration_tests/user_household_tests/test_group_mealplan_swap.py'.
tests/integration_tests/user_household_tests/test_group_mealplan_swap.py:10: in <module>
    from .test_group_mealplan_templates import add, assert_refused, day, plan
E   ImportError: attempted relative import with no known parent package
_________________ test_apply_keeps_fields_distances_and_order __________________
    def test_apply_keeps_fields_distances_and_order(
E       AssertionError: assert [('2307-06-10...13', 'later')] == [('2307-06-10...13', 'later')]
E         
E         At index 1 diff: ('2307-06-10', 'first') != ('2307-06-10', '')
E         Use -v to get more diff
tests/integration_tests/user_household_tests/test_group_mealplan_templates.py:278: AssertionError
ERROR tests/integration_tests/user_household_tests/test_group_mealplan_swap.py
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_keeps_fields_distances_and_order
1 failed, 15 passed, 1 error in 23.97s
````
</details>

**32. Bash** 
````
cd /work/mealie; D=tests/integration_tests/user_household_tests
python3 - <<'EOF'
from pathlib import Path
D="tests/integration_tests/user_household_tests/"
p=Path(D+"test_group_mealplan_swap.py"); p.write_text(p.read_text().replace("from .test_group_mealplan_templates","from tests.integration_tests.user_household_tests.test_group_mealplan_templates"))
p=Path(D+"test_group_mealplan_templates.py"); s=p.read_text()
s=s.replace('''        (target.isoformat(), "second"),
        (target.isoformat(), ""),
        (target.isoformat(), "first"),''','''        (target.isoformat(), "second"),
        (target.isoformat(), "first"),
        (target.isoformat(), ""),''')
s=s.replace('''        "second",
        "",
        "first",
    ]''','''        "second",
        "first",
        "",
    ]''')
s=s.replace("    from mealie.db.models.household import GroupMealPlanTemplate, GroupMealPlanTemplateMeal\n\n","")
s=s.replace("import GroupMealPlan\n","import GroupMealPlan, GroupMealPlanTemplate, GroupMealPlanTemplateMeal\n")
p.write_text(s)
EOF
uv run --frozen ruff format . | tail -1; uv run --frozen ruff check . | tail -5; timeout 500 uv run --frozen pytest $D/test_group_mealplan_templates.py $D/test_group_mealplan_swap.py -n 3 -p no:logging 2>&1 | grep -E "^E |^FAILED|passed|failed|^tests.*Error" | head -30
````
<details><summary>result, 488 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
799 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/user_household_tests/test_group_mealplan_swap.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 1 error.
[*] 1 fixable with `--fix`.
23 passed in 23.53s
````
</details>

**33. Bash** 
````
cd /work/mealie; sed -n 75,110p mealie/routes/admin/admin_management_groups.py; uv run --frozen ruff check --fix . | tail -1; uv run --frozen mypy mealie 2>&1 | tail -5
````
<details><summary>result, 800 chars</summary>

````
        return group

    @router.delete("/{item_id}", response_model=GroupOut)
    def delete_one(self, item_id: UUID4):
        item = self.repo.get_one(item_id)

        if item and len(item.users) > 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=ErrorResponse.respond(message="Cannot delete group with users"),
            )

        return self.mixins.delete_one(item_id)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 1 error (1 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 501 source files
````
</details>

The new tests pass (23) and mypy is clean. Next I'm breaking each stated behaviour on purpose to check that a test catches it.


**34. MarkChapter** 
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

**35. Bash** 
````
cd /work/mealie; cat > /tmp/mut.py <<'EOF'
import subprocess, sys
from pathlib import Path
D="tests/integration_tests/user_household_tests/"
R="mealie/repos/repository_meals.py"; T="mealie/repos/repository_meal_plan_templates.py"; C="mealie/routes/households/controller_mealplan_templates.py"; S="mealie/schema/meal_plan/plan_templates.py"
M=[
 ("save sugg", R, "def get_planned_between", None, None),
 ("save stretch", S, "class PlanTemplateCreate(PlanStretch):", "class PlanTemplateCreate(MealieModel):\n    start_date: date\n    end_date: date\n"),
 ("name strip", S, "strip_whitespace=True, ", ""),
 ("name empty", S, ", min_length=1", ""),
 ("name dup", T, "            raise MealPlanTemplateNameTaken\n\n        template", "            pass\n\n        template"),
 ("days", T, "days=(data.end_date - data.start_date).days + 1", "days=(data.end_date - data.start_date).days"),
 ("order names", T, "key=lambda t: (t.name.casefold(), t.name)", "key=lambda t: t.name"),
 ("tenant", T, "return select(GroupMealPlanTemplate).where(GroupMealPlanTemplate.household_id == self.household_id)", "return select(GroupMealPlanTemplate)"),
 ("recipe title", T, '.values(title=recipe.name or ""))', '.values(title=""))'),
 ("recipe detach", "mealie/repos/repository_recipes.py", "            remove_recipe_from_templates(self.session, recipe)\n", ""),
 ("hh cascade", "mealie/db/models/household/household.py", '    mealplan_templates: Mapped[list[GroupMealPlanTemplate]] = orm.relationship("GroupMealPlanTemplate", **COMMON_ARGS)', '    mealplan_templates: Mapped[list[GroupMealPlanTemplate]] = orm.relationship("GroupMealPlanTemplate", back_populates="household")'),
 ("apply scale", R, "recipe_scale=source.recipe_scale,", "recipe_scale=1.0,"),
 ("apply offset", R, "start_date + timedelta(days=meal.day)", "start_date"),
 ("apply user", C, "user_id=self.user.id,\n                only", "user_id=template.meals[0].id and self.user.id if False else None,\n                only"),
 ("replace mode", R, "PlanEntryCopyMode.replace if replace else PlanEntryCopyMode.append", "PlanEntryCopyMode.append"),
 ("replace span", R, "start_date + timedelta(days=template.days - 1),", "start_date,"),
 ("replace perm", C, "only_removes_of=self._restricted_to_user,", "only_removes_of=None,"),
 ("closed", R, "if closed_until is not None and any(entry.date <= closed_until for entry in changed):", "if False:"),
 ("too late", C, "if date.max - data.start_date < span + WEEK_ENTRY_LENGTH:", "if False:"),
 ("notify none", C, "        if created:\n", "        if True:\n"),
 ("swap sugg", R, "                GroupMealPlan.household_id == self.household_id,\n                GroupMealPlan.is_present(),\n            )\n        ).all()\n        if only_moves_of", "                GroupMealPlan.household_id == self.household_id,\n                GroupMealPlan.is_planned(),\n            )\n        ).all()\n        if only_moves_of"),
 ("swap weeks", R, "                GroupMealPlan.end_date.is_(None),\n                G
... [1996 more characters]
````
<details><summary>result, 832 chars</summary>

````
save stretch CAUGHT [INFO|init_users|L62] 2026-12-25T15:09:16: Generating Default User
name strip CAUGHT [INFO|init_users|L62] 2026-12-25T15:09:47: Generating Default User
name empty CAUGHT [INFO|init_users|L62] 2026-12-25T15:10:19: Generating Default User
name dup CAUGHT [INFO|init_users|L62] 2026-12-25T15:10:59: Generating Default User
days CAUGHT [INFO|init_users|L62] 2026-12-25T15:11:38: Generating Default User
order names CAUGHT [INFO|init_users|L62] 2026-12-25T15:12:10: Generating Default User
tenant CAUGHT [INFO|init_users|L62] 2026-12-25T15:12:39: Generating Default User
Traceback (most recent call last):
  File "/tmp/mut.py", line 38, in <module>
    p=Path(f); s=p.read_text(); assert s.count(old)==1,(name,s.count(old))
                                       ^^^^^^^^^^^^^^^
AssertionError: ('recipe title', 0)
30
````
</details>

**36. Bash** 
````
cd /work/mealie; git status --short | grep -v specgraph; grep -n "recipe.name" -B2 -A2 mealie/repos/repository_meal_plan_templates.py; sed -i 's/print(name, "CAUGHT".*$/import re; print(name, "CAUGHT" if r.returncode else "SURVIVED", re.findall(r"^FAILED \\S+::(\\S+)", r.stdout, re.M)[:3], re.findall(r"\\d+ (?:passed|failed)", r.stdout), flush=True)/' /tmp/mut.py
````
<details><summary>result, 1145 chars</summary>

````
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-27-00.00.00_f3b8d6a41c07_add_meal_plan_templates.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/plan_templates.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_swap.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
16-    meals = GroupMealPlanTemplateMeal
17-    session.execute(
18:        update(meals).where(meals.recipe_id == recipe.id, meals.title == "").values(title=recipe.name or "")
19-    )
20-    session.execute(update(meals).where(meals.recipe_id == recipe.id).values(recipe_id=None))
````
</details>

**37. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
from pathlib import Path
p=Path('/tmp/mut.py'); s=p.read_text()
s=s.replace("""'.values(title=recipe.name or ""))', '.values(title=""))'""", """'.values(title=recipe.name or "")', '.values(title="")'""")
done=['"save stretch"','"name strip"','"name empty"','"days"','"order names"','"tenant"']
s=s.replace("for m in M:\n","for m in M:\n    if m[0] in ('save stretch','name strip','name empty','days','order names','tenant'): continue\n")
p.write_text(s)
EOF
timeout 1500 python3 /tmp/mut.py > /tmp/mut.log 2>&1; cat /tmp/mut.log
````
<details><summary>result, 380 chars</summary>

````
Command running in background with ID: bdsoz55q3. Output is being written to: /tmp/claude-0/-work-mealie/df0fcecf-04aa-48ef-80ce-7214df33aa83/tasks/bdsoz55q3.output. You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /work/mealie; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**38. Write** 
````
{
 "file_path": "/work/handoff/worklog.md",
 "content": "# Work log\n\n1. **Code generation needs things the workstation lacks** (major). Ran `uv run --frozen python dev/code-generation/main.py`. It failed at `pnpm lint --fix`, and the earlier TypeScript step had logged module errors: `PRODUCTION` unset and `json2ts` missing. The steps after it (test data paths, routes) never ran. Wanted one command that works without `mise`, or fails clearly at the start. Did: set `PRODUCTION=false`, installed `json-schema-to-typescript@16.0.0` (the version in `mise.toml`) from npm into a temporary folder in the repository (removed afterwards), ran `nuxt prepare` so that ESLint could run, then `eslint --fix` on the types.\n2. **Generator churn** (minor). The schema export step reordered `__all__`/imports in eight `mealie/schema/*/__init__.py` files that I had not touched, and reordered declarations in `meal-plan.ts`. Wanted stable output. Restored the untouched `__init__.py` files; kept the generated `meal-plan.ts`.\n3. **Graph rule versus request: suggestions** (minor). POL-MP-SUGGESTION allows only the list and the bin to see suggestions, but the request wants a swap to move them, and MP-CLEAR already removes them. Added both to the rule's exceptions.\n4. **Request silent on suggestions when replacing** (minor, guess). \"Everything on the days ... is removed\" versus POL-MP-SUGGESTION. Suggestions stay, as in the copy's replace mode.\n"
}
````
<details><summary>result, 120 chars</summary>

````
File created successfully at: /work/handoff/worklog.md (file state is current in your context — no need to Read it back)
````
</details>

The mutation run is going in the background; I'll carry on once it finishes.


**39. ReadNotifications** 
````
{}
````
<details><summary>result, 24 chars</summary>

````
No queued notifications.
````
</details>

Waiting for the mutation run to finish before I touch the source again.


**40. Bash** 
````
until grep -q "^swap count" /tmp/mut.log 2>/dev/null || grep -q Traceback /tmp/mut.log; do sleep 15; done; cat /tmp/mut.log
````
<details><summary>result, 642 chars</summary>

````
Command did not complete within its 600s timeout and was moved to the background (ID: b5twczcc6). Output is being written to: /tmp/claude-0/-work-mealie/df0fcecf-04aa-48ef-80ce-7214df33aa83/tasks/b5twczcc6.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
````
</details>

**41. Bash** 
````
cat /tmp/mut.log
````
<details><summary>result, 1993 chars</summary>

````
name dup SURVIVED [] ['23 passed']
recipe title CAUGHT ['test_domain_deleted_recipe'] ['1 failed', '22 passed']
recipe detach CAUGHT ['test_domain_deleted_recipe', 'test_apply_replace'] ['2 failed', '21 passed']
hh cascade CAUGHT ['test_domain_household_with_templates_can_be_deleted', 'test_apply_replace'] ['2 failed', '21 passed']
apply scale CAUGHT ['test_apply_keeps_fields_distances_and_order'] ['1 failed', '22 passed']
apply offset CAUGHT ['test_save_contract_and_copy', 'test_apply_replace', 'test_apply_keeps_fields_distances_and_order'] ['3 failed', '20 passed']
apply user CAUGHT ['test_save_contract_and_copy', 'test_domain_any_member_uses_templates', 'test_domain_deleted_recipe'] ['8 failed', '15 passed']
replace mode CAUGHT ['test_apply_replace_of_others_needs_permission', 'test_apply_replace'] ['2 failed', '21 passed']
replace span CAUGHT ['test_apply_replace_of_others_needs_permission', 'test_apply_replace'] ['2 failed', '21 passed']
replace perm CAUGHT ['test_apply_replace_of_others_needs_permission'] ['1 failed', '22 passed']
closed CAUGHT ['test_apply_closed_days[True]', 'test_apply_closed_days[False]'] ['2 failed', '21 passed']
too late CAUGHT ['test_apply_too_late'] ['1 failed', '22 passed']
notify none CAUGHT ['test_apply_replace', 'test_apply_notifies_once'] ['2 failed', '21 passed']
swap sugg CAUGHT ['test_apply_replace', 'test_swap_suggestion_only_is_moved_and_not_counted', 'test_swap_exchanges_the_days'] ['4 failed', '19 passed']
swap weeks CAUGHT ['test_swap_exchanges_the_days'] ['1 failed', '22 passed']
swap household CAUGHT ['test_apply_replace', 'test_swap_exchanges_the_days'] ['2 failed', '21 passed']
swap bin CAUGHT ['test_apply_replace', 'test_swap_exchanges_the_days'] ['2 failed', '21 passed']
swap same CAUGHT ['test_apply_replace', 'test_swap_with_itself_changes_nothing'] ['2 failed', '21 passed']
swap perm CAUGHT ['test_swap_of_others_needs_permission[False]', 'test_swap_of_others_needs_permission[True]'] ['2 failed', '21 passed']
````
</details>

**42. Bash** 
````
until grep -q "^swap count" /tmp/mut.log; do sleep 10; done; tail -2 /tmp/mut.log; cd /work/mealie; git status --short; git diff --stat
````
<details><summary>result, 2786 chars</summary>

````
swap closed CAUGHT ['test_apply_replace', 'test_swap_closed_days[False]', 'test_swap_closed_days[True]'] ['3 failed', '20 passed']
swap count CAUGHT ['test_swap_suggestion_only_is_moved_and_not_counted', 'test_swap_exchanges_the_days'] ['2 failed', '21 passed']
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MP-CASCADE.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-ENTRIES.json
 M specgraph/nodes/policies/POL-MP-SUGGESTION.json
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-27-00.00.00_f3b8d6a41c07_add_meal_plan_templates.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/plan_templates.py
?? specgraph/nodes/behaviors/MP-SWAP.json
?? specgraph/nodes/behaviors/TP-APPLY.json
?? specgraph/nodes/behaviors/TP-MANAGE.json
?? specgraph/nodes/behaviors/TP-SAVE.json
?? specgraph/nodes/domains/DOM-TEMPLATE.json
?? specgraph/nodes/features/MP-TEMPLATES.json
?? tests/integration_tests/user_household_tests/test_group_mealplan_swap.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
 frontend/app/lib/api/types/meal-plan.ts         |  82 +++++++++-----
 mealie/core/exceptions.py                       |   8 ++
 mealie/db/models/household/__init__.py          |   4 +-
 mealie/db/models/household/household.py         |   3 +
 mealie/db/models/household/mealplan.py          |  46 ++++++++
 mealie/lang/messages/en-US.json                 |   3 +
 mealie/repos/repository_factory.py              |  15 ++-
 mealie/repos/repository_meals.py                | 137 +++++++++++++++++++-----
 mealie/repos/repository_recipes.py              |   2 +
 mealie/routes/households/__init__.py            |   4 +-
 mealie/schema/meal_plan/__init__.py             |  18 ++++
 specgraph/graph.json                            |  30 ++++++
 specgraph/nodes/behaviors/MP-CASCADE.json       |   2 +-
 specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json |   2 +-

... [286 more characters]
````
</details>

`test_apply_replace` failed under mutations that shouldn't affect it, so I'm checking it for flakiness on the unchanged code.


**43. Bash** 
````
cd /work/mealie; D=tests/integration_tests/user_household_tests; for i in 1 2 3; do timeout 300 uv run --frozen pytest $D/test_group_mealplan_templates.py $D/test_group_mealplan_swap.py -n 3 -p no:logging 2>&1 | grep -E "^E |^FAILED|passed|failed" | head -12; done
````
<details><summary>result, 1970 chars</summary>

````
E       AssertionError: assert 'wish' not in {'mine', 'old first', 'old last', 'old week', 'removed', 'theirs', ...}
E        +  where {'mine', 'old first', 'old last', 'old week', 'removed', 'theirs', ...} = bin_titles(<starlette.testclient.TestClient object at 0x7fb6bfc246e0>, TestUser(email='b8wgpzylnl@fake.com', user_id=UUID('9c5d4318-2c4c-4eae-bd4d-44d0fa874626'), username='uzhjtprv1x', ful...4lblmjRxWktO4pxeoVoMPDq1fOkJRn60JI'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7fb6bedac1b0>))
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_replace
1 failed, 22 passed in 20.11s
E       AssertionError: assert 'wish' not in {'mine', 'old first', 'old last', 'old week', 'removed', 'theirs', ...}
E        +  where {'mine', 'old first', 'old last', 'old week', 'removed', 'theirs', ...} = bin_titles(<starlette.testclient.TestClient object at 0x7f75c86286e0>, TestUser(email='2xnkjssgdo@fake.com', user_id=UUID('51e9c07f-70c3-4bca-9eac-dfeb40e54cdf'), username='4g5d6zxayu', ful...hNyQovIVUmmOjpGqsMIXvb09NIutZeJ3wI'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7f75c75d8890>))
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_replace
1 failed, 22 passed in 32.37s
E       AssertionError: assert 'wish' not in {'mine', 'old first', 'old last', 'old week', 'removed', 'theirs', ...}
E        +  where {'mine', 'old first', 'old last', 'old week', 'removed', 'theirs', ...} = bin_titles(<starlette.testclient.TestClient object at 0x7f2efc8286e0>, TestUser(email='ey3ohtycwf@fake.com', user_id=UUID('238d1361-375b-40e3-b98c-d2561a826f47'), username='100y962q6o', ful...Vx--SRR6WRdFPmMlrIRjtD81AQbzfhGTG8'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7f2efb92d2e0>))
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_replace
1 failed, 22 passed in 27.85s
````
</details>

**44. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_household_tests/test_group_mealplan_templates.py"); s=p.read_text()
a=s.index("def test_apply_replace(api_client"); b=s.index("def test_apply_replace_of_others")
t=s[a:b].replace('    target = date(2308, 3, 10)\n','    target = date(2308, 3, 10)\n    wish = random_string()\n').replace('target, "wish", suggested=True','target, wish, suggested=True').replace('''    assert sorted(e["title"] for e in plan(api_client, unique_user, day(target, -1), day(target, 3))) == [
        "after",
        "before",
        "new",
        "wish",
    ]''','''    assert sorted(e["title"] for e in plan(api_client, unique_user, day(target, -1), day(target, 3))) == sorted(
        ["after", "before", "new", wish]
    )''').replace('assert "wish" not in bin_titles','assert wish not in bin_titles')
p.write_text(s[:a]+t+s[b:])
p=Path("mealie/repos/repository_meal_plan_templates.py"); s=p.read_text()
old='''        if self.session.scalars(self._select_own().where(GroupMealPlanTemplate.name == data.name)).first():
            raise MealPlanTemplateNameTaken

        template ='''
assert old in s
s=s.replace(old,"        template =")
s=s.replace("""            self.session.rollback()
            # somebody else took the name in the meantime
""","""            self.session.rollback()
            # the database keeps names unique within a household
""")
p.write_text(s)
m=Path('/tmp/mut.py').read_text()
m=m.replace("if m[0] in ('save stretch','name strip','name empty','days','order names','tenant'): continue","if m[0] not in ('save stretch','name strip','name empty','days','order names','tenant','name dup'): continue")
m=m.replace('''("name dup", T, "            raise MealPlanTemplateNameTaken\\n\\n        template", "            pass\\n\\n        template"),''','''("name dup", "mealie/db/models/household/mealplan.py", '    __table_args__ = (UniqueConstraint("household_id", "name", name="meal_plan_template_household_id_name_key"),)\\n', ""),\n ("name dup", "mealie/alembic/versions/2026-12-27-00.00.00_f3b8d6a41c07_add_meal_plan_templates.py", '        sa.UniqueConstraint("household_id", "name", name="meal_plan_template_household_id_name_key"),\\n', ""),''')
Path('/tmp/mut.py').write_text(m)
EOF
D=tests/integration_tests/user_household_tests
uv run --frozen ruff format . | tail -1; uv run --frozen ruff check . | tail -1; for i in 1 2; do timeout 300 uv run --frozen pytest $D/test_group_mealplan_templates.py $D/test_group_mealplan_swap.py -n 3 -p no:logging 2>&1 | grep -E "^FAILED|passed|failed" ; done; timeout 400 python3 /tmp/mut.py
````
<details><summary>result, 966 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
799 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
23 passed in 19.81s
23 passed in 29.10s
save stretch CAUGHT ['test_save_refusals'] ['1 failed', '22 passed']
name strip CAUGHT ['test_save_contract_and_copy', 'test_save_refusals'] ['2 failed', '21 passed']
name empty CAUGHT ['test_save_refusals'] ['1 failed', '22 passed']
name dup SURVIVED [] ['23 passed']
name dup CAUGHT ['test_save_refusals'] ['1 failed', '22 passed']
days CAUGHT ['test_apply_replace_of_others_needs_permission', 'test_apply_too_late', 'test_apply_replace'] ['4 failed', '19 passed']
order names CAUGHT ['test_manage_templates'] ['1 failed', '22 passed']
tenant CAUGHT ['test_domain_other_households'] ['1 failed', '22 passed']
````
</details>

**45. Bash** 
````
cd /work/mealie; ls tests/unit_tests tests/unit_tests/services_tests tests/integration_tests; timeout 590 uv run --frozen pytest tests/integration_tests/user_household_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/admin_tests tests/unit_tests/services_tests/scheduler -n 3 -p no:logging 2>&1 | grep -E "^FAILED|^ERROR|passed|failed" | tail -15
````
<details><summary>result, 1781 chars</summary>

````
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

tests/unit_tests/services_tests:
backup_v2_tests
event_bus_service
ingredient_parser
scheduler
scraper_tests
test_compile_source.py
test_email_service.py
test_email_template.py
test_enrich_instructions.py
test_mealie_export.py
test_mealplan_ical.py
test_migration_extract_zip.py
test_openai_service.py
test_organizer_resolver.py
test_paprika_migration.py
test_recipe_data_service.py
test_recipe_import_workflow.py
test_transcription.py
test_translate_recipe.py
user_services
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py::test_shopping_does_not_take_an_entry_another_call_took
1 failed, 554 passed in 71.84s (0:01:11)
````
</details>

**46. Bash** 
````
cd /work/mealie; grep -rn "_get_entries_starting_between\|get_planned_between" tests mealie
````
<details><summary>result, 883 chars</summary>

````
tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py:268:    read = RepositoryMeals._get_entries_starting_between
tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py:277:    monkeypatch.setattr(RepositoryMeals, "_get_entries_starting_between", read_then_lose_the_race)
mealie/repos/repository_meal_plan_templates.py:61:            for entry in meals.get_planned_between(data.start_date, data.end_date)
mealie/repos/repository_meals.py:434:        sources = self.get_planned_between(data.start_date, data.end_date)
mealie/repos/repository_meals.py:485:            targets = self.get_planned_between(first, last)
mealie/repos/repository_meals.py:607:                for entry in self.get_planned_between(first, last)
mealie/repos/repository_meals.py:638:    def get_planned_between(self, first: date, last: date) -> list[GroupMealPlan]:
````
</details>

An existing shopping test patches the helper I renamed. The behaviour is unchanged, so I'll update the name in that test.


**47. Bash** 
````
cd /work/mealie; f=tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py; sed -i 's/_get_entries_starting_between/get_planned_between/g' $f; D=tests
uv run --frozen ruff format . | tail -1; uv run --frozen ruff check . | tail -1; uv run --frozen mypy mealie | tail -1
timeout 590 uv run --frozen pytest $D/integration_tests/user_household_tests $D/integration_tests/user_recipe_tests $D/integration_tests/user_group_tests $D/unit_tests/test_alembic.py $D/unit_tests/test_code_generation.py $D/unit_tests/repository_tests $D/integration_tests/test_openapi.py -n 3 -p no:logging 2>&1 | grep -E "^FAILED|^ERROR|passed|failed" | tail -15
rm -f /tmp/alembic_check.db; grep -n "DB_ENGINE\|SQLITE\|sqlite" mealie/alembic/env.py | head; cat tests/unit_tests/test_alembic.py | head -30; grep -n "semgrep" -A6 mise.toml | head -12
````
<details><summary>result, 1990 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
799 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 501 source files
2298 passed, 1 skipped in 79.91s (0:01:19)
42:    # skip changing the quantity column in recipes_ingredients; it's a float on postgres, but an integer on sqlite
54:    # longest value at creation on sqlite, which doesn't enforce the length
import pathlib

from pydantic import BaseModel

from tests.utils.alembic_reader import ALEMBIC_MIGRATIONS, import_file


class AlembicMigration(BaseModel):
    path: pathlib.Path
    revision: str | None = None
    down_revision: str | None = None


def test_alembic_revisions_are_in_order() -> None:
    # read all files
    paths = sorted(ALEMBIC_MIGRATIONS.glob("*.py"))

    # convert to sorted list of AlembicMigration
    migrations: list[AlembicMigration] = []

    for path in paths:
        mod = import_file("alembic_version", path)

        revision = getattr(mod, "revision", None)
        down_revision = getattr(mod, "down_revision", None)

        migrations.append(
            AlembicMigration(
                path=path,
                revision=revision,
7:# semgrep still imports pkg_resources and does not support every Python version uv picks.
8:"pipx:semgrep" = { version = "1.189.0", uvx_args = "--python 3.12 --with setuptools" }
9-
10-[env]
11-DEFAULT_GROUP = "Home"
12-DEFAULT_HOUSEHOLD = "Family"
13-PRODUCTION = "false"
14-# Install from the committed lockfile; never re-resolve. Required because the
--
119:[tasks."py:semgrep"]
120:description = "Run the authz and XSS semgrep rules in .semgrep and their tests"
121-run = [
````
</details>

**48. Bash** 
````
cd /work/mealie; sed -n 119,126p mise.toml; grep -n "def determine_data_dir" -A20 mealie/core/config.py; 
````
<details><summary>result, 961 chars</summary>

````
[tasks."py:semgrep"]
description = "Run the authz and XSS semgrep rules in .semgrep and their tests"
run = [
  "semgrep scan --test --metrics off --config .semgrep/authz.yml .semgrep/authz.py",
  "semgrep scan --test --metrics off --config .semgrep/xss.yml .semgrep/xss.py",
  "semgrep scan --error --metrics off --config .semgrep mealie",
]

24:def determine_data_dir() -> Path:
25-    global PRODUCTION, TESTING, BASE_DIR, DATA_DIR
26-
27-    if TESTING:
28-        return BASE_DIR.joinpath(DATA_DIR if DATA_DIR else "tests/.temp")
29-
30-    if PRODUCTION:
31-        return Path(DATA_DIR if DATA_DIR else "/app/data")
32-
33-    return BASE_DIR.joinpath("dev", "data")
34-
35-
36-@lru_cache
37-def get_app_dirs() -> AppDirectories:
38-    return AppDirectories(determine_data_dir())
39-
40-
41-@lru_cache
42-def get_app_settings() -> AppSettings:
43-    return app_settings_constructor(env_file=ENV, production=PRODUCTION, data_dir=determine_data_dir())
44-
````
</details>

**49. Bash** 
````
cd /work/mealie; export TESTING=true DATA_DIR=.tmp-alembic PRODUCTION=false; rm -rf .tmp-alembic; mkdir .tmp-alembic; A="uv run --frozen alembic --config mealie/alembic/alembic.ini"; $A upgrade head 2>&1 | grep -ci error; $A check 2>&1 | grep -v "^\[INFO" | grep -i "meal\|New upgrade\|No new" | head; $A downgrade -1 2>&1 | tail -2; $A upgrade head 2>&1 | tail -1; rm -rf .tmp-alembic; unset TESTING DATA_DIR
for c in "--test --config .semgrep/authz.yml .semgrep/authz.py" "--error --config .semgrep mealie"; do timeout 300 uvx --python 3.12 --with setuptools semgrep@1.189.0 scan --metrics off $c 2>&1 | tail -6; done; git status --short
````
<details><summary>result, 2117 chars</summary>

````
1
[ERROR|messaging|L69] 2026-12-25T15:35:53: Relative revision -1 didn't produce 1 migrations
FAILED: Relative revision -1 didn't produce 1 migrations
[INFO|migration|L611] 2026-12-25T15:35:56: Running upgrade e7a3c5b91d42 -> f3b8d6a41c07, add meal plan templates
│ Scan Status │
└─────────────┘
  Scanning 1 file with 2 Code rules:
  Scanning 1 file with 2 python rules.
2/2: ✓ All tests passed
No tests for fixes found.
 • Rules run: 5
 • Targets scanned: 501
 • Parsed lines: ~100.0%
 • Scan was limited to files tracked by git
 • For a detailed list of skipped files and lines, run semgrep with the --verbose flag
Ran 5 rules on 501 files: 0 findings.
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MP-CASCADE.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-ENTRIES.json
 M specgraph/nodes/policies/POL-MP-SUGGESTION.json
 M tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-27-00.00.00_f3b8d6a41c07_add_meal_plan_templates.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/plan_templates.py
?? specgraph/nodes/behaviors/MP-SWAP.json
?? specgraph/nodes/behaviors/TP-APPLY.json
?? specgraph/nodes/behaviors/TP-MANAGE.json
?? specgraph/nodes/behaviors/TP-SAVE.json
?? specgraph/nodes/domains/DOM-TEMPLATE.json
?? specgraph/nodes/features/MP-TEMPLATES.json
?? tests/integration_tests/user_household_tests/test_group_mealplan_swap.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
````
</details>

**50. Bash** 
````
cd /work/mealie; export TESTING=true DATA_DIR=.tmp-alembic PRODUCTION=false; rm -rf .tmp-alembic; mkdir .tmp-alembic; A="uv run --frozen alembic --config mealie/alembic/alembic.ini"; $A upgrade head 2>&1 | grep -i -B3 -A3 "error" | tail -12; $A current 2>&1 | tail -2; $A check 2>&1 | tail -8; ls .tmp-alembic
````
<details><summary>result, 869 chars</summary>

````
[INFO|migration|L208] 2026-12-25T15:37:54: Will assume non-transactional DDL.
f3b8d6a41c07 (head)
[INFO|migration|L208] 2026-12-25T15:37:57: Will assume non-transactional DDL.
[INFO|plugins|L121] 2026-12-25T15:37:57: setting up autogenerate plugin alembic.autogenerate.schemas
[INFO|plugins|L121] 2026-12-25T15:37:57: setting up autogenerate plugin alembic.autogenerate.tables
[INFO|plugins|L121] 2026-12-25T15:37:57: setting up autogenerate plugin alembic.autogenerate.types
[INFO|plugins|L121] 2026-12-25T15:37:57: setting up autogenerate plugin alembic.autogenerate.constraints
[INFO|plugins|L121] 2026-12-25T15:37:57: setting up autogenerate plugin alembic.autogenerate.defaults
[INFO|plugins|L121] 2026-12-25T15:37:57: setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
backups
groups
mealie.db
recipes
templates
users
````
</details>

**51. Bash** 
````
cd /work/mealie; export TESTING=true DATA_DIR=.tmp-alembic PRODUCTION=false; A="uv run --frozen alembic --config mealie/alembic/alembic.ini"; $A downgrade e7a3c5b91d42 2>&1 | grep -i "running\|FAIL\|error"; $A current 2>&1 | tail -1; $A upgrade head 2>&1 | grep -i "running\|FAIL"; rm -rf .tmp-alembic; git add -A; timeout 300 uvx --python 3.12 --with setuptools semgrep@1.189.0 scan --metrics off --error --config .semgrep mealie 2>&1 | tail -4; timeout 100 uvx --python 3.12 --with setuptools semgrep@1.189.0 scan --metrics off --test --config .semgrep/xss.yml .semgrep/xss.py 2>&1 | tail -3; git status --short | grep -v "^[AM] "
````
<details><summary>result, 523 chars</summary>

````
[INFO|migration|L611] 2026-12-25T15:38:03: Running downgrade f3b8d6a41c07 -> e7a3c5b91d42, add meal plan templates
e7a3c5b91d42
[INFO|migration|L611] 2026-12-25T15:38:08: Running upgrade e7a3c5b91d42 -> f3b8d6a41c07, add meal plan templates
 • Parsed lines: ~100.0%
 • Scan was limited to files tracked by git
 • For a detailed list of skipped files and lines, run semgrep with the --verbose flag
Ran 5 rules on 501 files: 0 findings.
  Scanning 1 file with 3 python rules.
3/3: ✓ All tests passed
No tests for fixes found.
````
</details>

Migration upgrade and downgrade work, the models show no drift, and semgrep is clean. Now closing two small test gaps and running the graph's own checks.


**52. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
from pathlib import Path
D="tests/integration_tests/user_household_tests/"
p=Path(D+"test_group_mealplan_templates.py"); s=p.read_text()
s=s.replace('''def test_apply_too_late(''','''def test_apply_unknown_template(api_client: TestClient, unique_user: TestUser):
    assert_refused(post_apply(api_client, unique_user, str(uuid4()), date(2313, 1, 1)), 404)


def test_apply_too_late(''')
s=s.replace("from datetime import date, timedelta\n","from datetime import date, timedelta\nfrom uuid import uuid4\n")
p.write_text(s)
p=Path(D+"test_group_mealplan_swap.py"); s=p.read_text()
s=s.replace('''    add(api_client, unique_user, first, "wish", suggested=True)
    add(api_client, unique_user, second, "d")''','''    add(api_client, unique_user, first, "wish", suggested=True)
    recipe = unique_user.repos.recipes.create(
        RecipeDraft(user_id=unique_user.user_id, group_id=unique_user.group_id, name=random_string())
    )
    add(api_client, unique_user, second, "d", recipeId=str(recipe.id))
    shopping_list_id = shopping_list(api_client, unique_user)
    shopped = api_client.post(
        api_routes.households_mealplans_shopping,
        json={"startDate": second.isoformat(), "endDate": second.isoformat(), "shoppingListId": shopping_list_id},
        headers=unique_user.token,
    )
    assert shopped.json()["mealCount"] == 1''')
s=s.replace("assert swap(api_client, unique_user, first, second) == 4\n","assert swap(api_client, unique_user, first, second) == 4\n    assert [e[\"bought\"] for e in day_entries(api_client, unique_user, first)] == [True]\n")
s=s.replace("test_group_mealplan_templates import add, assert_refused, day, plan\n","test_group_mealplan_templates import (\n    add,\n    assert_refused,\n    day,\n    plan,\n    shopping_list,\n)\n")
s=s.replace("from mealie.services.event_bus_service.event_bus_service import EventBusService\n","from mealie.schema.recipe.recipe import RecipeDraft\nfrom mealie.services.event_bus_service.event_bus_service import EventBusService\n")
s=s.replace("from tests.utils import api_routes\n","from tests.utils import api_routes\nfrom tests.utils.factories import random_string\n")
p.write_text(s)
EOF
D=tests/integration_tests/user_household_tests
ursus edit DEC-WEEK-ENTRIES --verification "uv run --frozen pytest $D/test_group_mealplan_templates.py::test_save_contract_and_copy $D/test_group_mealplan_swap.py::test_swap_exchanges_the_days" --assert "a saved template takes week entries along and a swap leaves them"
ursus edit MP-CASCADE --verification "uv run --frozen pytest $D/test_group_mealplan_templates.py -k deleted_recipe" --assert "template meals survive the deletion of their recipe, named after it"
uv run --frozen ruff format . | tail -1; uv run --frozen ruff check --fix . | tail -1
timeout 500 uv run --frozen pytest $D/test_group_mealplan*.py $D/test_group_mealplan_templates.py -n 3 -p no:logging 2>&1 | grep -E "^E |^FAILED|passed|failed" | tail -8
ursus check --strict; ursus
... [107 more characters]
````
<details><summary>result, 7122 chars</summary>

````
edited
edited
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
799 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
182 passed in 44.41s
ok: 0 error(s), 0 warning(s)
Changed: DEC-WEEK-ENTRIES, MP-CASCADE, POL-MP-SUGGESTION, MP-TEMPLATES, DOM-TEMPLATE, TP-SAVE, TP-MANAGE, TP-APPLY, MP-SWAP
Changed, but not in what they say: MEALPLAN, MP-ENTRIES

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-WEEK-ENTRIES	Week entries are not handed to whoever expects entries of a day	binds 42 nodes
POL-MP-SUGGESTION	A suggestion is not planned	binds 43 nodes

Other rules on the nodes that these bind. Does a changed rule contradict one of them (`ursus show ID`)?
POL-TENANT	Groups and households are isolated
POL-I18N	Only the en-US texts are edited by hand
POL-CODEGEN	Generated types and exports follow the schemas
POL-MIGRATIONS	Database changes come with migrations for both databases
POL-MP-OWNER	An entry belongs to the household of its user
POL-MP-ORDER	The order a household gave its meals stays
POL-MP-REFUSAL	A refusal about the meal plan says why
POL-MP-STRETCH	A stretch of the plan is at most 31 days
POL-MP-COUNT	A call on several meals says how many
POL-MP-BOUGHT	Nothing of the plan is bought twice
POL-MP-CLOSED	Closed days of the plan do not change
POL-MP-BIN	A removed meal goes to the bin
# Checks of the nodes

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_slice_mealplans_week_entries tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_mealplan_today_skips_week_entries tests/unit_tests/services_tests/scheduler/tasks/test_post_webhook.py::test_get_meals_by_date_range_skips_week_entries tests/integration_tests/user_household_tests/test_group_mealplan_ical.py::test_ical_feed_date_range_entry tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries  # DEC-WEEK-ENTRIES
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_save_contract_and_copy tests/integration_tests/user_household_tests/test_group_mealplan_swap.py::test_swap_exchanges_the_days  # DEC-WEEK-ENTRIES
uv run 
... [4622 more characters]
````
</details>

**53. Bash** 
````
cd /work/mealie; timeout 500 uv run --frozen pytest tests/unit_tests/validator_tests/test_create_plan_entry.py tests/unit_tests/services_tests/scheduler tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/user_household_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests -n 3 -p no:logging 2>&1 | grep -E "^FAILED|passed|failed" | tail -5; uv run --frozen mypy mealie | tail -1
cat >> /work/handoff/worklog.md <<'EOF'
5. **Renaming a private helper broke a test** (minor). `test_shopping_does_not_take_an_entry_another_call_took` patches `RepositoryMeals._get_entries_starting_between`, which I made public (`get_planned_between`) for the templates. Updated the test.
6. **Own test was flaky** (minor). The household's bin is shared by all tests of a module, so a fixed title found another test's meal. Now a random title.
7. **`alembic downgrade -1` fails** on a fresh SQLite database ("Relative revision -1 didn't produce 1 migrations") (minor). Downgraded to the named revision instead, which works.
EOF
git add -A; git status --short; git commit -q -F - <<'EOF'
feat: add meal plan templates and swapping two days

POST/GET/DELETE /api/households/mealplans/templates, POST
.../templates/{id}/apply and POST .../swap. Two new tables with a
migration. Copy and apply now share the code that puts meals into the
plan.

Open decisions:
- apply with replace keeps suggestions, like a copy; alternative: remove them too (TP-APPLY)
- swap and clearing are named as exceptions to the suggestion rule; old: "The two exceptions are the list of the plan ... and the bin", new: also clearing days and swapping, which do not count them (POL-MP-SUGGESTION)
- swap notifies nobody, like reordering; alternative: update notifications (MP-SWAP)
- swap's mealCount counts planned meals only, suggestions move uncounted (MP-SWAP)
- swap is refused (409) only when a meal would move onto or off a closed day; alternative: whenever a closed day is named (MP-SWAP)
- apply sends one notification like a copy, none for removals (TP-APPLY)
- save and delete also answer mealCount (TP-SAVE, TP-MANAGE)
- template names are trimmed and compared case-sensitively; alternative: ignore case (DOM-TEMPLATE)
- any member may delete any template of the household (DOM-TEMPLATE)
- a stretch without meals can be saved (TP-SAVE)
- deleting a recipe is not blocked by templates; their meals keep the recipe's name (DOM-TEMPLATE, MP-CASCADE)
EOF
ursus sync --code mealie tests; ursus check --strict; git status --short; git log --oneline | head -2
````
<details><summary>result, 1860 chars</summary>

````
527 passed in 92.69s (0:01:32)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 501 source files
M  frontend/app/lib/api/types/meal-plan.ts
A  mealie/alembic/versions/2026-12-27-00.00.00_f3b8d6a41c07_add_meal_plan_templates.py
M  mealie/core/exceptions.py
M  mealie/db/models/household/__init__.py
M  mealie/db/models/household/household.py
M  mealie/db/models/household/mealplan.py
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_factory.py
A  mealie/repos/repository_meal_plan_templates.py
M  mealie/repos/repository_meals.py
M  mealie/repos/repository_recipes.py
M  mealie/routes/households/__init__.py
A  mealie/routes/households/controller_mealplan_templates.py
M  mealie/schema/meal_plan/__init__.py
A  mealie/schema/meal_plan/plan_templates.py
M  specgraph/graph.json
M  specgraph/nodes/behaviors/MP-CASCADE.json
A  specgraph/nodes/behaviors/MP-SWAP.json
A  specgraph/nodes/behaviors/TP-APPLY.json
A  specgraph/nodes/behaviors/TP-MANAGE.json
A  specgraph/nodes/behaviors/TP-SAVE.json
M  specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
A  specgraph/nodes/domains/DOM-TEMPLATE.json
M  specgraph/nodes/features/MEALPLAN.json
M  specgraph/nodes/features/MP-ENTRIES.json
A  specgraph/nodes/features/MP-TEMPLATES.json
M  specgraph/nodes/policies/POL-MP-SUGGESTION.json
M  tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py
A  tests/integration_tests/user_household_tests/test_group_mealplan_swap.py
A  tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
M  tests/utils/api_routes/__init__.py
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
ae005ae feat: add meal plan templates and swapping two days
c7f2e8e feat: add a meal plan bin and clearing days
````
</details>

Templates and swapping two days are built, with the spec graph updated, in one commit (`ae005ae`). It's backend only, plus the regenerated TypeScript types.

**What you get** (paths below `/api/households/mealplans`)
- `GET` and `POST /templates`, `DELETE /templates/{id}` and `POST /templates/{id}/apply`, stored in two new tables with a migration.
- `POST /swap`.
- Deleting a recipe leaves template meals in place, named after the recipe.

**Decisions for you to overrule**
- **Replace keeps suggestions.** You wrote "everything on the days is removed", but the project's rule treats suggestions as not there, and copy's replace keeps them too.
- **Changed rule:** the suggestion rule only allowed the plan list and the bin to touch suggestions. I added swapping (which you asked for) and clearing days (which already removed them).
- **Permissions:** a member who can't manage the household gets 403 if a swap or replace would move or remove someone else's meal. Any member can delete any household template.
- **Closed days:** apply and swap answer 409 and change nothing if they would add, remove or move a meal on a closed day.
- **Counts:** save, delete, apply and swap all return `mealCount`, as the project requires for calls on several meals. A swap counts planned meals only.
- **Notifications:** a swap sends none, like reordering. Apply sends one, like a copy.
- **Template names:** surrounding spaces are trimmed, and names that differ only in case are allowed.
- **Stretches:** like every plan stretch, a template covers at most 31 days. A stretch with no meals can be saved.

**Checks**
- **Tests:** the last run passed 527 tests (household, scheduler, permissions, backup and related). An earlier, wider run passed 2298 with 1 skipped. I didn't run the whole suite.
- **Do the new tests catch breakage:** I broke the main behaviours one at a time, and after fixing one flaky test of my own, the reruns I needed showed them caught. I didn't rerun every earlier break after that fix.
- **Lint and types:** ruff, mypy and semgrep are clean, and ESLint ran on the generated types.
- **Spec graph:** `ursus check --strict` and `ursus sync` are ok.
- **Migration:** upgrade and downgrade work on SQLite and match the models. **PostgreSQL is untested**, as there's no Docker here.

To generate the TypeScript types I temporarily installed `json-schema-to-typescript` from npm, then removed it. The work log at `/work/handoff/worklog.md` covers that and the other snags.
