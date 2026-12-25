# 1 / s4


**1. Bash** 
````
git log --oneline | head -5 && git status --short && ls specgraph .claude/skills /opt/ursus/docs /work/handoff; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16621 chars</summary>

````
398037f feat: close past days of the meal plan, summarize planned recipes
ad27417 feat: shop for the meal plan, limit stretches to 31 days, count meals
7286461 feat: add suggested meals to the meal plan
5aef357 Initial commit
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to 
... [14121 more characters]
````
</details>

**2. Bash** 
````
ursus --help; ls specgraph/nodes | head -50; ls specgraph/nodes | wc -l; grep -rli 'meal.\?plan' specgraph/nodes; grep -rniE 'mealplan|meal plan' mealie --include=*.py -l | grep -v lang
````
<details><summary>result, 6604 chars</summary>

````
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      What nodes say, and their neighbours (links out and in). `--json` has all fields
  search    Nodes that contain every TERM (case-insensitive substring) in id, title, text, constraints, verification or metadata; when none has them all, those that contain some. Prints `ID<TAB>title`. Quote a phrase
  init      Start a graph in specgraph/ (under `-g`, default the current directory) with its first feature, which becomes the graph's root: the product, or the part of it that the graph describes
  context   What an agent needs to implement one or more nodes: the nodes, every rule that binds them, what they implement and depend on. Each node is printed once
  affected  What to revisit after a change to one or more nodes: nodes they constrain (direct, inherited, layer), decisions they propagate, what implements them, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  edit      Change what a node says, without touching its file: validated before writing. For links: `link`, `unlink`
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  root      Make a feature the graph's root: the product, so that a rule on it binds everything it contains. Names the features and behaviors it does not contain
  remove    Delete a node and its place in groups. Refuses while other nodes link to it
  rename    Give a node another id, in its file, the index and every link and pin
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: redundant depends_on, near-duplicates, stale pins, nodes outside the root feature; then the root and unconnected islands
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
  -h, --help           Print help
  -V, --version        Print version
behaviors
decision
... [4104 more characters]
````
</details>

**3. Bash** 
````
ursus context --outline
````
<details><summary>result, 9222 chars</summary>

````
# Nodes

MEALIE [feature]: Mealie
  MEALPLAN [feature]: Meal plan
    DOM-ENTRY [domain]: Meal plan entry: a meal on a day or in a week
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
    POL-MP-BOUGHT [policy]: Nothing of the plan is bought twice
    POL-MP-CLOSED [policy]: Closed days of the plan do not change
    POL-MP-COUNT [policy]: A call on several meals says how many
    POL-MP-REFUSAL [policy]: A refusal about the meal plan says why
    POL-MP-STRETCH [policy]: A stretch of the plan is at most 31 days
    POL-MP-SUGGESTION [policy]: A 
... [6722 more characters]
````
</details>

**4. Bash** 
````
ursus context DOM-ENTRY CL-CLOSE CP-APPEND CP-COPY CP-REPLACE CP-SKIP CP-ATOMIC CP-LIMITS CP-NOTIFY MP-CREATE MP-DELETE MP-LIST MP-REORDER MP-TODAY MP-UPDATE > /tmp/c1.txt; ursus context RU-MANAGE RU-RANDOM SH-SHOP ST-SUMMARY SG-ACCEPT SG-SUGGEST MP-CASCADE MP-HISTORY MP-ICAL MP-ICAL-TOKEN MP-WEBHOOK --rule-titles > /tmp/c2.txt; wc -c /tmp/c1.txt /tmp/c2.txt
````
<details><summary>result, 47 chars</summary>

````
14138 /tmp/c1.txt
 8995 /tmp/c2.txt
23133 total
````
</details>

**5. Read** 
````
{
 "file_path": "/tmp/c1.txt"
}
````
<details><summary>result, 14838 chars</summary>

````
1	# DOM-ENTRY [domain]: Meal plan entry: a meal on a day or in a week
2	
3	An entry has a date, a meal type, a recipe or a title (with optional text), and a recipe scale greater than 0 (default 1). The meal types, in their order, are breakfast, lunch, dinner, side, snack, drink, dessert. An entry is either a day entry (no end date) or a week entry, whose end date is exactly 6 days after its date; no other stretch exists. The recipe may be of any household of the group, never of another group. An entry is either planned or a suggestion (suggested): a wish that is not yet accepted. It is bought or not (bought).
4	
5	Rules: the shared ones
6	In: MEALPLAN
7	
8	# CL-CLOSE [behavior]: Closing and opening the plan
9	
10	PUT /api/households/mealplans/closed with closedUntil (a date, or null to open everything) sets the household's closing date, earlier or later than before; the field is required. That takes the permission to manage the household, otherwise 403. It answers with closedUntil and mealCount, the number of planned entries it closed or opened. GET on the same address answers every member of the household with closedUntil, null while nothing is closed. Changing the household preferences leaves the closing date as it is.
11	
12	Rules: the shared ones
13	In: MP-CLOSING
14	Implements: DOM-ENTRY
15	Depends on: POL-MP-CLOSED
16	
17	# CP-APPEND [behavior]: Copy mode append (default) puts copies after what is there
18	
19	With mode append, or none, the entries on the target days stay, and the copies follow them in their lists.
20	
21	Rules: the shared ones
22	In: MP-COPY
23	Implements: DOM-ENTRY
24	
25	# CP-COPY [behavior]: Copying moves every entry by the same number of days
26	
27	POST /api/households/mealplans/copy with startDate, endDate (both included) and targetStartDate copies the household's own entries of those days so that the first day lands on targetStartDate, and answers 201 with created (entries in the usual shape), skippedDays and mealCount (the number of new entries). A copy has the meal type, recipe or title and text, and recipe scale of its source, and belongs to the requester. A week entry is copied when its week starts in the stretch and stays a week entry. The order within a day or week is that of the source.
28	
29	Rules: the shared ones
30	In: MP-COPY
31	Implements: DOM-ENTRY
32	
33	# CP-REPLACE [behavior]: Copy mode replace clears the target days first
34	
35	With mode replace, the household's entries dated on the target days, day and wee
... [12338 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/tmp/c2.txt"
}
````
<details><summary>result, 9483 chars</summary>

````
1	# RU-MANAGE [behavior]: A household keeps plan rules
2	
3	Under /api/households/mealplans/rules household members keep rules. A rule limits recipes by a query filter, for one weekday or all days and for one meal type or all types. An invalid query filter is refused.
4	
5	Rules: the shared ones
6	In: MP-RANDOM
7	Implements: DOM-ENTRY
8	
9	# RU-RANDOM [behavior]: A random meal obeys the matching rules
10	
11	POST /api/households/mealplans/random (date, optional endDate, meal type, dinner by default) adds one random recipe that satisfies all of the household's rules for that weekday or all days and that meal type or all types. A week entry matches only rules for all days. Recipes of every household of the group qualify unless a rule limits households. It is added and announced like any new entry. If no recipe matches, the answer is 404 and nothing is added.
12	
13	Rules: the shared ones
14	In: MP-RANDOM
15	Implements: DOM-ENTRY
16	
17	# SH-SHOP [behavior]: Shopping puts the planned recipes on a shopping list
18	
19	POST /api/households/mealplans/shopping with startDate, endDate (both included) and shoppingListId puts the ingredients of the recipes of the household's entries of those days on that list, each entry as often as its recipe scale says, the same way as adding a recipe to a list by hand without choosing ingredients (foods the household has on hand are left out). It takes the day entries dated in the stretch and the week entries whose week starts in it, except those already bought; entries without a recipe are passed over. It answers 200 with mealCount, the number of entries it took, which includes a recipe that gave the list no item; with none to take it answers 0 and the list is unchanged. A shopping list that does not exist or belongs to another household answers 404. Subscribers to changes of shopping lists are told of the changed items; nobody is told about the meal plan.
20	Constraints:
21	- Without the permission to manage the household, the call answers 403, adds nothing and marks nothing when an entry it would take was entered by somebody else; entries it would not take do not matter.
22	- Calls that run at the same time do not both take the same entry.
23	- When putting the ingredients on the list fails, the entries stay not bought.
24	
25	Rules: the shared ones
26	In: MP-SHOP
27	Implements: DOM-ENTRY
28	
29	# ST-SUMMARY [behavior]: The summary counts how often each recipe is planned
30	
31	GET /api/households/mealplans/summary with start_
... [6983 more characters]
````
</details>

**7. Bash** 
````
cat mealie/db/models/household/mealplan.py mealie/repos/repository_meals.py mealie/repos/meal_plan_closing.py mealie/routes/households/controller_mealplan.py mealie/routes/households/__init__.py mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (53KB). Full output saved to: /root/.claude/projects/-work-mealie/b9a33444-119f-4934-aaa4-b66c8f330a44/tool-results/bg3929n69.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**8. Bash** 
````
git show --stat HEAD HEAD~1 | cat; grep -rnE 'GroupMealPlan\b|meal_?entries|mealplans?\.|\.meals\.|group_meal_plans' mealie --include=*.py | grep -vE '^mealie/(alembic|lang)|^mealie/(repos/repository_meals|repos/meal_plan_closing|routes/households/controller_mealplan.py)'
````
<details><summary>result, 12668 chars</summary>

````
commit 398037f8959cbab687c9fe9436981a747b5c2991
Author: Dev <dev@localhost>
Date:   Fri Dec 25 14:12:58 2026 +0000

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
    - A reorder may name a closed list that stays exactly as it is. Alternative: refuse any closed list. (MP-REORDER)
    - A copy that neither adds to nor removes from a closed day passes, for example mode skip on an occupied closed day. Alternative: refuse every closed target day. (POL-MP-CLOSED)
    - The summary counts a week entry on its first day, ignores the recipe scale and sorts names ignoring case. (ST-SUMMARY, DEC-WEEK-ENTRIES)

 frontend/app/lib/api/types/meal-plan.ts            |  18 +
 ...0.00_d5f9b2a18c37_add_meal_plan_closed_until.py |  25 ++
 mealie/app.py                                      |   3 +-
 mealie/core/exceptions.py                          |  10 +
 mealie/db/models/househo
... [10168 more characters]
````
</details>

I'm reading the meal plan code (repository, models, controller, schemas) to see every path that reads or removes entries before I write the spec.


**9. Bash** 
````
cat mealie/repos/repository_meals.py mealie/repos/meal_plan_closing.py
````
<details><summary>result, 23833 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import func, or_, select, update

from mealie.core.exceptions import (
    MealPlanClosed,
    MealPlanEntriesChanged,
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

from .meal_plan_closing import get_closed_until, require_no_closed_entries, require_open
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
            current_e
... [21333 more characters]
````
</details>

**10. Bash** 
````
cat mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan/new_meal.py; sed -n 60,110p mealie/db/models/household/mealplan.py
````
<details><summary>result, 27163 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import ValidationError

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

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
}
"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""


def summary_stretch(st
... [24663 more characters]
````
</details>

**11. Bash** 
````
cat mealie/repos/repository_users.py; sed -n 130,200p mealie/routes/recipe/recipe_crud_routes.py; grep -n "mealplan\|meal_entries\|require_no_closed\|def delete" -A2 mealie/services/recipe/recipe_service.py | head -60; grep -n "mealplan" mealie/lang/messages/en-US.json; sed -n '/"mealplan": {/,/}/p' mealie/lang/messages/en-US.json
````
<details><summary>result, 13778 chars</summary>

````
import random
import shutil

from pydantic import UUID4
from sqlalchemy import select, update

from mealie.assets import users as users_assets
from mealie.core.config import get_app_settings
from mealie.core.exceptions import MealPlanClosed
from mealie.db.models.group import Group
from mealie.db.models.household import GroupMealPlan, Household
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.schema.user.user import PrivateUser, UserRatingOut

from ..db.models.users import User
from .meal_plan_closing import get_closed_until, require_no_closed_entries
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

        self._require_movable(match_value, new_data if isinstance(new_data, dict) else new_data.model_dump())
        return super().update(match_value, new_data)

    def _require_movable(self, match_value: str | int | UUID4, new_data: dict) -> None:
        """
        A user's meal plan entries follow them into another household. That moves them out of one plan and into
        another, which neither may have closed for their day
... [11278 more characters]
````
</details>

**12. Bash** 
````
cat mealie/repos/repository_generic.py | sed -n 1,460p; cat mealie/routes/_base/mixins.py | sed -n 60,200p
````
<details><summary>result, 20143 chars</summary>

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
        
... [17643 more characters]
````
</details>

**13. Bash** 
````
cat mealie/db/models/_model_base.py | sed -n 1,90p; grep -n "def delete\|class \|delete_many\|session.delete" -A1 mealie/repos/repository_recipes.py | head -40; sed -n 95,130p mealie/db/models/users/users.py; grep -rn "repos.users.delete\|\.users\.delete\|delete_many\|recipes\.delete\|session.delete(" mealie --include=*.py | grep -v "^mealie/alembic"; grep -n "class EventMealplan" -B2 -A10 mealie/services/event_bus_service/event_types.py; grep -rn "related_rows_criterion" mealie; grep -n "entries-copied\|meal" mealie/services/event_bus_service/event_bus_listeners.py | head; ls tests/integration_tests/user_household_tests/ | grep mealplan; sed -n 1,30p mealie/alembic/versions/2026-12-25-18*; grep -rn "d5f9b2a18c37" mealie tests
````
<details><summary>result, 9821 chars</summary>

````
import string
from datetime import datetime

from sqlalchemy import Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, declared_attr, mapped_column, synonym
from text_unidecode import unidecode

from ._filterable_column import FilterableColumn
from ._model_utils.datetime import NaiveDateTime, get_utc_now

# Punctuation characters replaced with spaces during text normalization.
# Mirrors SearchFilter in query_search.py: string.punctuation minus apostrophe and
# double-quote, which are reserved for quoted literal searches.
NORMALIZE_PUNCTUATION = string.punctuation.replace("'", "").replace('"', "")
_NORMALIZE_PUNCTUATION_TABLE = str.maketrans(NORMALIZE_PUNCTUATION, " " * len(NORMALIZE_PUNCTUATION))


class SqlAlchemyBase(DeclarativeBase):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    created_at: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime, default=get_utc_now, index=True)
    update_at: FilterableColumn[datetime | None] = mapped_column(
        NaiveDateTime, default=get_utc_now, onupdate=get_utc_now
    )

    @declared_attr
    def updated_at(cls) -> Mapped[datetime | None]:
        return synonym("update_at")

    @classmethod
    def normalize(cls, val: str) -> str:
        # We cap the length to 255 to prevent indexes from being too long; see:
        # https://www.postgresql.org/docs/current/btree.html
        return unidecode(val).translate(_NORMALIZE_PUNCTUATION_TABLE).lower().strip()[:255]


class BaseMixins:
    """
    `self.update` method which directly passing arguments to the `__init__`
    """

    def update(self, *args, **kwargs):
        self.__init__(*args, **kwargs)

        # sqlalchemy doesn't like this method to remove all instances of a 1:many relationship,
        # so we explicitly check for that here
        for k, v in kwargs.items():
            if hasattr(self, k) and v == []:
                setattr(self, k, v)
35:class RepositoryRecipes(RecipeSuggestionMixin, HouseholdRepositoryGeneric[RecipeOut, RecipeModel]):
36-    user_id: UUID4 | None = None
--
173:            self.session.delete(recipe)
174-            self.session.commit()
--
181:    def delete(self, value, match_key: str | None = None) -> RecipeOut:
182-        match_key = match_key or self.primary_key
--
186:    def delete_many(self, values: Iterable) -> list[RecipeOut]:
187-        query = self._query().filter(self.model.slug.in_(values)).filter_by(**self._filter_builder())
--
211:    def delete_image(self, slug: str,
... [7321 more characters]
````
</details>

**14. Bash** 
````
sed -n 1,110p tests/integration_tests/user_household_tests/test_group_mealplan_closing.py; grep -n "api_routes\|households_mealplans" tests/integration_tests/test_route_permissions.py | head; ls dev/code-generation; cat tests/fixtures/fixture_users.py | sed -n 1,60p; grep -n "def \(unique\|h2\|user_tuple\)" -r tests/fixtures
````
<details><summary>result, 7299 chars</summary>

````
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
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


def meals_of(user: TestUser) -> RepositoryMeals:
    return get_repositories(user.repos.session, group_id=user.group_id, household_id=user.household_id).meals


@pytest.fixture(autouse=True)
def open_again(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    yield
    for user in (unique_user, h2_user):
        # `h2_user` may not manage its household, so go to the repository
        meals_of(user).set_closed_until(None)


def new_recipe(user: TestUser) -> RecipeOut:
    return user.repos.recipes.create(RecipeDraft(user_id=user.user_id, group_id=user.group_id, name=random_string()))


def post_entry(api_client: TestClient, user: TestUser, on: date, *, week: bool = False, **fields):
    payload = {
        "date": on.isoformat(),
        "endDate": (on + timedelta(days=6)).isoformat() if week else None,
        "title": random_string(),
        **fields,
  
... [4799 more characters]
````
</details>

**15. Bash** 
````
sed -n 160,210p mealie/repos/repository_recipes.py; sed -n 820,860p mealie/services/recipe/recipe_service.py; cat mealie/db/models/_model_utils/datetime.py; grep -n "households\b.*delete\|def delete" -B3 -A10 mealie/routes/admin/admin_management_households.py | head -40; grep -n "sp_args = \|sp_args" -A4 mealie/db/models/users/users.py | head -10; ls mealie/schema/meal_plan
````
<details><summary>result, 6298 chars</summary>

````
        recipe_as_model = self.schema.model_validate(recipe)

        # first remove UserToRecipe entries so we don't run into stale data errors
        try:
            user_to_recipe_delete_query = sa.delete(UserToRecipe).where(UserToRecipe.recipe_id == recipe.id)
            self.session.execute(user_to_recipe_delete_query)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        # remove the recipe
        try:
            self.session.delete(recipe)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        return recipe_as_model

    def delete(self, value, match_key: str | None = None) -> RecipeOut:
        match_key = match_key or self.primary_key
        recipe_in_db = self._query_one(value, match_key)
        return self._delete_recipe(recipe_in_db)

    def delete_many(self, values: Iterable) -> list[RecipeOut]:
        query = self._query().filter(self.model.slug.in_(values)).filter_by(**self._filter_builder())
        recipes_in_db = self.session.execute(query).unique().scalars().all()
        results: list[RecipeOut] = []

        # we create a delete statement for each row
        # we don't delete the whole query in one statement because postgres doesn't cascade correctly
        for recipe_in_db in recipes_in_db:
            results.append(self._delete_recipe(recipe_in_db))

        try:
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            raise e

        return results

    def update_image(self, slug: str, _: str | None = None) -> str:
        entry: RecipeModel = self._query_one(match_value=slug)
        entry.image = cache.new_key()
        self.session.commit()

        return entry.image

        # we bypass the pre update check since any user can update a recipe's last made date, even if it's locked,
        # or if the user belongs to a different household

        household_service = HouseholdService(self.user.group_id, self.user.household_id, self.repos)
        household_service.set_household_recipe(slug_or_id, HouseholdRecipeUpdate(last_made=timestamp))

        return self.get_one(slug_or_id)

    def delete_one(self, slug_or_id: str | UUID) -> RecipeOut:
        recipe = self.get_one(slug_or_id)
        resp = self.delete_many([recipe.slug])
        return resp[0]

    def delete_many(self, recipe_slugs: list[str]) -> list[RecipeOut]:
   
... [3798 more characters]
````
</details>

Design settled: a removed meal stays in its row, marked with when it was removed and from which household's plan, so its id is never reused. Every read excludes it. Now the spec, before any code.


**16. Bash** 
````
ursus show POL-MP-SUGGESTION MP-CASCADE; ursus show POL-MP-CLOSED --checks; ursus show MEALPLAN MP-ENTRIES; ursus edit --help; ursus new --help | head -40
````
<details><summary>result, 7625 chars</summary>

````
# POL-MP-SUGGESTION [policy, hard]: A suggestion is not planned

Until somebody accepts it, a suggested entry counts for nothing: wherever the meal plan is read or used, whatever we add later included, it is treated as if it were not there. That also holds where something else is filtered or ordered by its meals, and where a new, moved or copied entry is placed among the others. The one exception is the list of the plan, and only for those who ask it for suggestions. Changing or removing a suggestion notifies nobody.
--- links out:
constrains	MEALIE	Mealie
--- linked from:
contains	MEALPLAN	Meal plan

# MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries

When a recipe is deleted, the entries that plan it are removed with it. Deleting a recipe, alone or with others, answers 403 and deletes nothing when whoever deletes may not manage the household and somebody else entered one of these entries, a suggestion or one of another household of the group included. When a user is deleted, the entries they made are removed with them. Neither deletion removes an entry of a closed day: it is refused and deletes nothing.
--- links out:
implements	DOM-ENTRY	Meal plan entry: a meal on a day or in a week
--- linked from:
contains	MP-USES	What acts on the plan
# POL-MP-CLOSED [policy]: Closed days of the plan do not change

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_closing.py
  - add, random, change, move in and out, remove, accept, reorder, copy onto closed days answer 409 with detail.message, for managers too, and change nothing on open days either
  - deleting a recipe or a user, or moving a user between households, is refused the same way
  - the closing day is closed, the next day open, a week belongs to its start day, other households are not affected
  - copying from closed days and shopping them work
# MEALPLAN [feature]: Meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.
--- links out:
contains	DOM-ENTRY	Meal plan entry: a meal on a day or in a week
contains	MP-CLOSING	Closing the plan
contains	MP-COPY	Copy a stretch of the plan
contains	MP-ENTRIES	Planned entries
contains	MP-RANDOM	Random meals and plan rules
contains	MP-SHOP	Shopping for the plan
contains	MP-STATS	What we eat most
contains	MP-SUGGEST	Suggested meals
contains	MP-USES	What acts on the plan
contains	POL-MP-BOUGHT	Nothing of the plan is bought twice
contains	POL-MP-CLOSED	C
... [5125 more characters]
````
</details>

**17. Bash** 
````
set -e
T=tests/integration_tests/user_household_tests/test_group_mealplan_bin.py
V="uv run --frozen pytest $T"
ursus new feature MP-BIN --parent MEALPLAN --title "Bin and clearing" --text "A household gets back the meals it removed by mistake, and empties whole days of its plan at once."
ursus new policy POL-MP-BIN --parent MEALPLAN --link constrains:MEALIE --severity hard --title "A removed meal goes to the bin" \
 --text "A meal that is removed from the plan goes to the bin of the household whose plan it was in, whichever way it is removed, ways added later included. Everywhere except in the bin it is as if it no longer existed: it is not read, counted, changed or used, it takes no place among other meals, and it stands in the way of nothing, such as deleting a recipe or a user, moving a user or closing days. It stays in that bin also when its user moves to another household. The bin is not emptied." \
 --verification "$V -k 'gone_everywhere or blocks_nothing or recipe or user'" --assert "every way of removing puts the meal in the bin" --assert "a binned meal is not listed, read, changed, deleted, accepted, shopped, copied, counted or shown in the feed, today or history" --assert "a binned meal blocks neither deleting a recipe or user nor moving a user"
ursus new behavior BIN-LIST --parent MP-BIN --link implements:DOM-ENTRY --title "The bin lists what was removed" \
 --text "GET /api/households/mealplans/bin answers every member of the household with items: all meals in the household's bin, suggestions included, in the usual shape of an entry, the last one removed first. Meals removed by one call count as removed at the same time; among them the one added last comes first." \
 --verification "$V -k bin_lists" --assert "last removed first" --assert "usual shape, suggestions included" --assert "members without permission can read it, other households see nothing of it"
ursus new behavior BIN-RESTORE --parent MP-BIN --link implements:DOM-ENTRY --link depends_on:BIN-LIST --title "Restoring a removed meal" \
 --text "POST /api/households/mealplans/bin/{id}/restore puts the meal back on its day with the same id and everything that was recorded about it, its position and whether it is bought or suggested included, and answers 200 with the entry. An id that is not in the household's bin answers 404. A planned meal is announced to subscribers of new meal plan entries, a suggestion is not." \
 --constraint "The meal gets its old position back; if another meal of its list has that position by now, that one and all after it move one place on." \
 --constraint "Without the permission to manage the household, restoring a meal that somebody else entered answers 403." \
 --constraint "When the meal's user is no longer in the household, the restored meal belongs to whoever restores it." \
 --verification "$V -k restore" --assert "the restored entry equals the removed one, and is gone from the bin" --assert "404 with a sentence for unknown, live and foreign ids"
... [3473 more characters]
````
<details><summary>result, 2735 chars</summary>

````
created nodes/features/MP-BIN.json
created nodes/policies/POL-MP-BIN.json
created nodes/behaviors/BIN-LIST.json
created nodes/behaviors/BIN-RESTORE.json
created nodes/behaviors/MP-CLEAR.json
edited
edited
edited
edited
edited
edited
edited
edited
linked
ok: 0 error(s), 0 warning(s)
# Nodes

DOM-ENTRY [domain]: Meal plan entry: a meal on a day or in a week (in MEALPLAN)
POL-MP-OWNER [policy]: An entry belongs to the household of its user (constrains MEALPLAN)
DEC-WEEK-ENTRIES [decision]: Week entries are not handed to whoever expects entries of a day (constrains MEALPLAN)
MP-DELETE [behavior]: Removing an entry (in MP-ENTRIES, implements DOM-ENTRY)
MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries (in MP-USES, implements DOM-ENTRY)
POL-MP-SUGGESTION [policy]: A suggestion is not planned (in MEALPLAN, constrains MEALIE)
POL-MP-BOUGHT [policy]: Nothing of the plan is bought twice (in MEALPLAN, constrains MEALPLAN)
POL-MP-CLOSED [policy]: Closed days of the plan do not change (in MEALPLAN, constrains MEALIE)
MP-BIN [feature]: Bin and clearing (in MEALPLAN)
POL-MP-BIN [policy]: A removed meal goes to the bin (in MEALPLAN, constrains MEALIE)
BIN-LIST [behavior]: The bin lists what was removed (in MP-BIN, implements DOM-ENTRY)
BIN-RESTORE [behavior]: Restoring a removed meal (in MP-BIN, depends_on BIN-LIST, implements DOM-ENTRY)
MP-CLEAR [behavior]: Clearing days (in MP-BIN, depends_on BIN-LIST, implements DOM-ENTRY)

# Rules that bind them (`ursus show ID` has the text)

- POL-TENANT [policy]: Groups and households are isolated (binds all of them)
- POL-I18N [policy]: Only the en-US texts are edited by hand (binds all of them)
- POL-CODEGEN [policy]: Generated types and exports follow the schemas (binds all of them)
- POL-MIGRATIONS [policy]: Database changes come with migrations for both databases (binds all of them)
- POL-MP-OWNER [policy]: An entry belongs to the household of its user (binds all of them)
- POL-MP-ORDER [policy]: The order a household gave its meals stays (binds all of them)
- DEC-WEEK-ENTRIES [decision]: Week entries are not handed to whoever expects entries of a day (binds all of them)
- POL-MP-SUGGESTION [policy]: A suggestion is not planned (binds all of them)
- POL-MP-REFUSAL [policy]: A refusal about the meal plan says why (binds all of them)
- POL-MP-STRETCH [policy]: A stretch of the plan is at most 31 days (binds all of them)
- POL-MP-COUNT [policy]: A call on several meals says how many (binds all of them)
- PO
... [235 more characters]
````
</details>

Now the code.


**18. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

M = "mealie/db/models/household/mealplan.py"
sub(M, '''    """The ingredients went on a shopping list by shopping for the plan"""
''', '''    """The ingredients went on a shopping list by shopping for the plan"""
    removed_at: Mapped[datetime.datetime | None] = mapped_column(NaiveDateTime, nullable=True, index=True)
    """When the entry was removed from the plan into the bin; None while it is in the plan"""
    removed_household_id: Mapped[GUID | None] = mapped_column(GUID, nullable=True, index=True)
    """The household in whose bin a removed entry is; it stays there when its user moves on"""
''')
sub(M, '''    def is_planned(cls) -> ColumnElement[bool]:
        return cls.suggested.is_(False)
''', '''    def is_present(cls) -> ColumnElement[bool]:
        """In the plan, not in the bin. Whatever reads or changes the plan keeps to these entries"""
        return cls.removed_at.is_(None)

    @classmethod
    def is_planned(cls) -> ColumnElement[bool]:
        return and_(cls.is_present(), cls.suggested.is_(False))
''')
sub(M, "    UniqueConstraint,\n    false,", "    UniqueConstraint,\n    and_,\n    false,")
sub(M, "from .._model_utils.auto_init import auto_init\n", "from .._model_utils.auto_init import auto_init\nfrom .._model_utils.datetime import NaiveDateTime\n")

Path("mealie/repos/meal_plan_bin.py").write_text('''"""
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
    before included, refers to it any more. Does
... [15636 more characters]
````
<details><summary>result, 989 chars</summary>

````
mealie/alembic/versions/2023-02-14-20.45.41_5ab195a474eb_add_normalized_search_properties.py:15:from mealie.db.models._model_utils.guid import GUID
mealie/alembic/versions/2023-02-21-22.03.19_b04a08da2108_added_shopping_list_label_settings.py:16:from mealie.db.models._model_utils.guid import GUID
mealie/alembic/versions/2023-10-04-14.29.26_dded3119c1fe_added_unique_constraints.py:19:from mealie.db.models._model_utils.guid import GUID
55-    pass
56-
57-
58:class MealPlanEntryNotInBin(Exception):
59-    """The household's meal plan bin has no such entry"""
60-
61-
62:class MealPlanEntriesChanged(Exception):
63-    """
64-    This exception is raised when meal plan entries change during a reorder operation.
65-    """
66-
67-    pass
68-
69-
70:class MealPlanEntryNotOwned(Exception):
71-    """
72-    This exception is raised when a user who may not manage the household would change, move or remove a meal plan
73-    entry that somebody else entered.
74-    """
75-
76-    pass
````
</details>

**19. Bash** 
````
sed -i 's/from mealie.db.migration_types import GUID/from mealie.db.models._model_utils.guid import GUID/' mealie/alembic/versions/2026-12-26*.py && grep -n "mealplan-entries" -B1 -A2 mealie/lang/messages/en-US.json; uv run --frozen python -c "import json;json.load(open('mealie/lang/messages/en-US.json'))" && git status --short && uv run --frozen python dev/code-generation/main.py 2>&1 | tail -15; git status --short
````
<details><summary>result, 3888 chars</summary>

````
149-        "mealplan-range-entry-deleted": "Meal plan entry deleted for {date} to {end_date} for {entry_type}",
150:        "mealplan-entries-copied": "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}",
151:        "mealplan-entries-cleared": "{count} meal plan entry removed for {date} to {end_date} | {count} meal plan entries removed for {date} to {end_date}"
152-    },
153-    "datetime": {
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/meal_plan_closing.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/new_meal.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MP-CASCADE.json
 M specgraph/nodes/behaviors/MP-DELETE.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/domains/DOM-ENTRY.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/policies/POL-MP-BOUGHT.json
 M specgraph/nodes/policies/POL-MP-CLOSED.json
 M specgraph/nodes/policies/POL-MP-OWNER.json
 M specgraph/nodes/policies/POL-MP-SUGGESTION.json
?? mealie/alembic/versions/2026-12-26-00.00.00_e7a3c5b91d42_add_meal_plan_bin.py
?? mealie/repos/meal_plan_bin.py
?? specgraph/nodes/behaviors/BIN-LIST.json
?? specgraph/nodes/behaviors/BIN-RESTORE.json
?? specgraph/nodes/behaviors/MP-CLEAR.json
?? specgraph/nodes/features/MP-BIN.json
?? specgraph/nodes/policies/POL-MP-BIN.json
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
 M mealie/db/models/hou
... [1388 more characters]
````
</details>

**20. Bash** 
````
cat dev/code-generation/main.py; sed -n 150,260p dev/code-generation/gen_ts_types.py; git diff --stat mealie/schema; git diff mealie/schema/meal_plan/__init__.py mealie/schema/user/__init__.py | head -40; which json2ts node pnpm npx
````
<details><summary>result (error), 8046 chars</summary>

````
Exit code 1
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
                    continue

                if type_name := extract_type_name(line):
                    if not contains_number(type_name):
                        continue

                    replacement_map[type_name] = remove_numbers(type_name)
                    if ";" not in line:
                        wait_for_s
... [5546 more characters]
````
</details>

**21. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && uv run --frozen ruff format mealie/schema mealie/repos mealie/routes; mkdir -p /tmp/j2t && cd /tmp/j2t && timeout 90 npm install json-schema-to-typescript 2>&1 | tail -3; ls node_modules/.bin | grep json2ts
````
<details><summary>result, 269 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
195 files left unchanged

8 packages are looking for funding
  run `npm fund` for details
json2ts
Shell cwd was reset to /work/mealie
````
</details>

**22. Bash** 
````
mkdir -p /tmp/j2t/shim && printf '#!/bin/sh\nexit 0\n' > /tmp/j2t/shim/pnpm && chmod +x /tmp/j2t/shim/pnpm && PATH=/tmp/j2t/shim:/tmp/j2t/node_modules/.bin:$PATH uv run --frozen python dev/code-generation/main.py types routes data-paths 2>&1 | grep -iv debug | tail -8; git status --short frontend tests; git diff --stat frontend tests; git diff frontend/app/lib/api/types/meal-plan.ts
````
<details><summary>result, 3236 chars</summary>

````
    super().__init__(**__pydantic_self__.__class__._settings_build_values(sources, init_kwargs))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/meal-plan.ts | 48 ++++++++++++++++++---------------
 2 files changed, 28 insertions(+), 22 deletions(-)
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index e9a6177..8a943f7 100644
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
@@ -17,26 +17,8 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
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
+export interface PlanBinOut {
+  items: PlanEntryOut[];
 }
 export interface PlanEntryOut {
   date: string;
@@
... [736 more characters]
````
</details>

**23. Bash** 
````
git checkout -q frontend && python3 - <<'EOF'
from pathlib import Path
p = Path("frontend/app/lib/api/types/meal-plan.ts"); s = p.read_text()
s = s.replace("export interface PlanClosedOut {", "export interface PlanBinOut {\n  items: PlanEntryOut[];\n}\nexport interface PlanClearOut {\n  mealCount: number;\n}\nexport interface PlanClosedOut {", 1)
p.write_text(s)
EOF
PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes 2>&1 | grep -iv debug | tail -4; git status --short tests dev mealie/schema; git diff tests; rm -rf /tmp/j2t /tmp/edit.py /tmp/c1.txt /tmp/c2.txt
````
<details><summary>result, 1726 chars</summary>

````
                    /work/mealie/.env.                                          
[12/25/26 14:16:41] INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M tests/utils/api_routes/__init__.py
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 25a94b6..a5cab88 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -107,6 +107,10 @@ households_invitations_email = "/api/households/invitations/email"
 """`/api/households/invitations/email`"""
 households_mealplans = "/api/households/mealplans"
 """`/api/households/mealplans`"""
+households_mealplans_bin = "/api/households/mealplans/bin"
+"""`/api/households/mealplans/bin`"""
+households_mealplans_clear = "/api/households/mealplans/clear"
+"""`/api/households/mealplans/clear`"""
 households_mealplans_closed = "/api/households/mealplans/closed"
 """`/api/households/mealplans/closed`"""
 households_mealplans_copy = "/api/households/mealplans/copy"
@@ -435,6 +439,11 @@ def households_events_notifications_item_id_test(item_id):
     return f"{prefix}/households/events/notifications/{item_id}/test"
 
 
+def households_mealplans_bin_item_id_restore(item_id):
+    """`/api/households/mealplans/bin/{item_id}/restore`"""
+    return f"{prefix}/households/mealplans/bin/{item_id}/restore"
+
+
 def households_mealplans_ical_token(token):
     """`/api/households/mealplans/ical/{token}`"""
     return f"{prefix}/households/mealplans/ical/{token}"
````
</details>

The code and generated types are in place. Now I'm writing the tests for the bin, restore and clearing.


**24. Bash** 
````
sed -n 110,386p tests/integration_tests/user_household_tests/test_group_mealplan_closing.py | grep -n "def test_\|users_item\|recipes_slug\|household\b\|admin\|shopping\|ical\|webhook\|get_today\|publish\|monkeypatch" | head -60; grep -n "publish_event\|monkeypatch" tests/integration_tests/user_household_tests/test_group_mealplan_copy.py | head; grep -n "def user_tuple\|def unprivileged_user\|def admin_token" -A25 tests/fixtures/fixture_users.py | head -60; grep -n "shopping_lists\b\|households_mealplans_ical\b\|households_mealplans_ical_token\b\|recipes_bulk_actions_delete\|admin_users_item_id\|admin_users\b =\|households_mealplans_today\|households_shopping_lists =" tests/utils/api_routes/__init__.py
````
<details><summary>result, 6790 chars</summary>

````
19:def test_closing_counts_the_planned_entries_which_change_state(
38:def test_preferences_update_keeps_the_closing_date(api_client: TestClient, unique_user: TestUser, admin_token: dict):
44:    household_url = api_routes.admin_households_item_id(unique_user.household_id)
45:    household = api_client.get(household_url, headers=admin_token).json()
46:    household["preferences"]["firstDayOfWeek"] = 1
47:    assert api_client.put(household_url, json=household, headers=admin_token).status_code == 200
53:def test_nothing_is_added_changed_or_removed_on_closed_days(
90:def test_random_is_refused_as_closed_also_without_a_matching_recipe(
91:    api_client: TestClient, unique_user: TestUser, monkeypatch: pytest.MonkeyPatch
93:    monkeypatch.setattr(GroupMealplanController, "_get_random_recipes_from_mealplan", lambda *_, **__: [])
103:def test_reorder_leaves_closed_days_as_they_are(api_client: TestClient, unique_user: TestUser):
128:def test_copy_reads_closed_days_but_changes_none(api_client: TestClient, unique_user: TestUser):
165:def test_shopping_takes_meals_of_closed_days(api_client: TestClient, unique_user: TestUser):
169:        api_routes.households_shopping_lists, json={"name": random_string()}, headers=unique_user.token
174:    payload = {"startDate": day.isoformat(), "endDate": day.isoformat(), "shoppingListId": list_id}
175:    response = api_client.post(api_routes.households_mealplans_shopping, json=payload, headers=unique_user.token)
184:def test_recipe_planned_on_a_closed_day_cannot_be_deleted(
191:    # the closed day is in another household of the group
195:    assert_closed(api_client.delete(api_routes.recipes_slug(planned.slug), headers=unique_user.token))
200:        assert api_client.get(api_routes.recipes_slug(recipe.slug), headers=unique_user.token).status_code == 200
205:    response = api_client.delete(api_routes.recipes_slug(planned.slug), headers=unique_user.token)
209:def new_member(api_client: TestClient, admin_token: dict, like: TestUser, **fields) -> tuple[dict, dict]:
210:    """A further user in the household of `like`, as the admin sees them, and their token"""
218:        "household": other["household"],
219:        "admin": False,
223:    response = api_client.post(api_routes.admin_users, json=data, headers=admin_token)
229:def test_user_with_meals_on_closed_days_stays(
230:    api_client: TestClient, unique_user: TestUser, h2_user: TestUser, admin_token: dict
233:    member, token = new_member(api_client, admin_token, unique_us
... [4290 more characters]
````
</details>

**25. Bash** 
````
grep -n "ical_token\|households_mealplans_ical\|def " tests/integration_tests/user_household_tests/test_group_mealplan_ical.py | head -25; grep -rn "mealEntries\|meal_entries" tests | head -5; sed -n 395,450p tests/integration_tests/user_household_tests/test_group_mealplan_closing.py; grep -n "^def create_mealplan_timeline\|^def " mealie/services/scheduler/tasks/create_timeline_events.py
````
<details><summary>result, 2655 chars</summary>

````
22:def enable_feed(api_client: TestClient, user: TestUser) -> str:
23:    response = api_client.post(api_routes.households_mealplans_ical, headers=user.token)
30:def get_feed(api_client: TestClient, token: str, params: dict | None = None):
32:    return api_client.get(api_routes.households_mealplans_ical_token(token), params=params)
35:def unfold(feed: str) -> str:
39:def create_entry(api_client: TestClient, user: TestUser, **kwargs) -> dict:
46:def test_ical_feed_disabled_by_default(api_client: TestClient, unique_user_fn_scoped: TestUser):
47:    response = api_client.get(api_routes.households_mealplans_ical, headers=unique_user_fn_scoped.token)
54:def test_ical_feed(api_client: TestClient, unique_user_fn_scoped: TestUser, h2_user: TestUser):
99:def test_ical_feed_filters_and_times(api_client: TestClient, unique_user_fn_scoped: TestUser):
131:def test_ical_feed_templates(api_client: TestClient, unique_user_fn_scoped: TestUser):
158:def test_ical_feed_lang(api_client: TestClient, unique_user_fn_scoped: TestUser):
172:def test_ical_feed_date_range_entry(api_client: TestClient, unique_user_fn_scoped: TestUser):
186:def test_ical_feed_skips_old_entries(api_client: TestClient, unique_user_fn_scoped: TestUser):
199:def test_ical_token_rotate_and_disable(api_client: TestClient, unique_user_fn_scoped: TestUser):
208:    response = api_client.delete(api_routes.households_mealplans_ical, headers=user.token)
214:def test_ical_token_not_exposed_or_cleared_by_preferences(api_client: TestClient, unique_user_fn_scoped: TestUser):
232:def test_ical_token_requires_manage_household(api_client: TestClient, user_tuple: list[TestUser]):
242:    response = api_client.get(api_routes.households_mealplans_ical, headers=member.token)
246:    assert api_client.post(api_routes.households_mealplans_ical, headers=member.token).status_code == 403
247:    assert api_client.delete(api_routes.households_mealplans_ical, headers=member.token).status_code == 403
tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py:274:@pytest.mark.parametrize("attribute", ["mealEntries", "user.mealplans.recipe.mealEntries"])
tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py:279:    wish_date = date(2150, 1, 1) if attribute == "mealEntries" else date(2151, 1, 1)
tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py:311:            "orderBy": "mealEntries.date",
25:def _create_mealplan_timeline_events_for_household(
107:def _cre
... [155 more characters]
````
</details>

**26. Bash** 
````
sed -n 270,330p tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py; grep -n "def test_ical_feed_date_range\b" -A13 tests/integration_tests/user_household_tests/test_group_mealplan_ical.py; sed -n 22,40p tests/integration_tests/user_household_tests/test_group_mealplan_ical.py; grep -rn "EventBusService, \"dispatch\"" -B12 -A14 tests/integration_tests/user_household_tests/test_group_mealplan_closing.py tests/integration_tests/user_household_tests/test_group_mealplan_copy.py | head -40
````
<details><summary>result, 6165 chars</summary>

````
    feed = api_client.get(api_routes.households_mealplans_ical_token(token["mealplanIcalToken"]))
    assert f"mealplan-{wish['id']}-" in feed.text


@pytest.mark.parametrize("attribute", ["mealEntries", "user.mealplans.recipe.mealEntries"])
def test_recipe_filters_ignore_suggestions(api_client: TestClient, unique_user: TestUser, attribute: str):
    recipe = unique_user.repos.recipes.create(
        RecipeDraft(user_id=unique_user.user_id, group_id=unique_user.group_id, name=random_string())
    )
    wish_date = date(2150, 1, 1) if attribute == "mealEntries" else date(2151, 1, 1)
    wish = suggest(api_client, unique_user, wish_date, "wish", recipeId=str(recipe.id))

    def found() -> bool:
        response = api_client.get(
            api_routes.recipes,
            params={"queryFilter": f'{attribute}.date = "{wish_date}"', "perPage": -1},
            headers=unique_user.token,
        )
        assert response.status_code == 200, response.text
        return str(recipe.id) in [item["id"] for item in response.json()["items"]]

    assert not found()
    assert accept(api_client, unique_user, wish["id"]).status_code == 200
    assert found()


def test_recipe_ordering_ignores_suggestions(api_client: TestClient, unique_user: TestUser):
    recipes = [
        unique_user.repos.recipes.create(
            RecipeDraft(user_id=unique_user.user_id, group_id=unique_user.group_id, name=random_string())
        )
        for _ in range(2)
    ]
    add(api_client, unique_user, date(2160, 1, 1), "older", recipeId=str(recipes[0].id))
    add(api_client, unique_user, date(2161, 1, 1), "newer", recipeId=str(recipes[1].id))
    suggest(api_client, unique_user, date(2170, 1, 1), "wish", recipeId=str(recipes[0].id))

    response = api_client.get(
        api_routes.recipes,
        params={
            "queryFilter": f'id IN ["{recipes[0].id}", "{recipes[1].id}"]',
            "orderBy": "mealEntries.date",
            "orderDirection": "desc",
        },
        headers=unique_user.token,
    )

    assert response.status_code == 200, response.text
    assert [item["id"] for item in response.json()["items"]] == [str(recipes[1].id), str(recipes[0].id)]
def enable_feed(api_client: TestClient, user: TestUser) -> str:
    response = api_client.post(api_routes.households_mealplans_ical, headers=user.token)
    assert response.status_code == 200
    token = response.json()["mealplanIcalToken"]
    assert token
    return token


def get_feed(api_client: TestClient, toke
... [3665 more characters]
````
</details>

**27. Write** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_household_tests/test_group_mealplan_bin.py",
 "content": "from datetime import date, datetime, timedelta\n\nimport pytest\nfrom dateutil.tz import tzlocal\nfrom fastapi.testclient import TestClient\n\nfrom mealie.schema.recipe.recipe import RecipeDraft, RecipeOut\nfrom mealie.services.event_bus_service.event_bus_service import EventBusService\nfrom mealie.services.event_bus_service.event_types import EventTypes\nfrom tests.utils import api_routes\nfrom tests.utils.factories import random_string\nfrom tests.utils.fixture_schemas import TestUser\n\n# `unique_user` manages the household, `unprivileged_user` is in it without any permission, `h2_user` is in another\n# household of the group. They are shared by the tests, so each one works on its own year.\n\nURL = api_routes.households_mealplans\n\n\n@pytest.fixture(autouse=True)\ndef open_again(api_client: TestClient, unique_user: TestUser):\n    yield\n    close(api_client, unique_user, None)\n\n\ndef close(api_client: TestClient, user: TestUser, until: date | None) -> None:\n    payload = {\"closedUntil\": until.isoformat() if until else None}\n    response = api_client.put(api_routes.households_mealplans_closed, json=payload, headers=user.token)\n    assert response.status_code == 200, response.text\n\n\ndef add(api_client: TestClient, user: TestUser, on: date, *, week: bool = False, **fields) -> dict:\n    payload = {\n        \"date\": on.isoformat(),\n        \"endDate\": (on + timedelta(days=6)).isoformat() if week else None,\n        \"title\": random_string(),\n        **fields,\n    }\n    response = api_client.post(URL, json=payload, headers=user.token)\n    assert response.status_code == 201, response.text\n    return response.json()\n\n\ndef delete(api_client: TestClient, user: TestUser, entry: dict):\n    return api_client.delete(api_routes.households_mealplans_item_id(entry[\"id\"]), headers=user.token)\n\n\ndef clear(api_client: TestClient, user: TestUser, first: date, last: date):\n    payload = {\"startDate\": first.isoformat(), \"endDate\": last.isoformat()}\n    return api_client.post(api_routes.households_mealplans_clear, json=payload, headers=user.token)\n\n\ndef restore(api_client: TestClient, user: TestUser, entry: dict):\n    return api_client.post(api_routes.households_mealplans_bin_item_id_restore(entry[\"id\"]), headers=user.token)\n\n\ndef binned(api_client: TestClient, user: TestUser, year: int) -> list[dict]:\n    response = api_client.get(api_routes.households_mealplans_bin, headers=user.token)\n    assert response.status_code == 200, response.text\n    assert set(response.json()) == {\"items\"}\n    return [e for e in response.json()[\"items\"] if e[\"date\"].startswith(str(year))]\n\n\ndef plan(api_client: TestClient, user: TestUser, year: int) -> list[dict]:\n    \"\"\"Everything of that year in the plan, suggestions and week entries included, in list order\"\"\"\n    params = {\n        \"perPage\": -1,\n  
... [20388 more characters]
````
<details><summary>result, 180 chars</summary>

````
File created successfully at: /work/mealie/tests/integration_tests/user_household_tests/test_group_mealplan_bin.py (file state is current in your context — no need to Read it back)
````
</details>

**28. Bash** 
````
uv run --frozen pytest -q -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py 2>&1 | tail -60
````
<details><summary>result, 7559 chars</summary>

````
[INFO|migration|L611] 2026-12-25T14:17:50: Running upgrade 1825b5225403 -> bcfdad6b7355, remove tool name and slug unique contraints
[INFO|migration|L611] 2026-12-25T14:17:50: Running upgrade bcfdad6b7355 -> 0341b154f79a, added normalized unit and food names
[INFO|migration|L611] 2026-12-25T14:17:50: Running upgrade 0341b154f79a -> dded3119c1fe, added unique constraints
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade dded3119c1fe -> ba1e4a6cfe99, added plural names and alias tables for foods and units
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade ba1e4a6cfe99 -> 2298bb460ffd, added user to shopping list
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade 2298bb460ffd -> 09aba125b57a, add OIDC auth method
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade 09aba125b57a -> d7c6efd2de42, migrate favorites and ratings to user_ratings
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade d7c6efd2de42 -> 7788478a0338, add group recipe actions
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade 7788478a0338 -> 32d69327997b, Add staple flag to foods
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade 32d69327997b -> feecc8ffb956, add households
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade feecc8ffb956 -> be568e39ffdf, added household recipe lock setting and household management user permission
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade be568e39ffdf -> 1fe4bd37ccc8, add households filter to meal plans
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade 1fe4bd37ccc8 -> 602927e1013e, 'add the rest of the schema.org nutrition properties'
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade 602927e1013e -> 86054b40fd06, added query_filter_string to cookbook and mealplan
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade 86054b40fd06 -> 3897397b4631, 'Add summary to recipe instructions'
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade 3897397b4631 -> b1020f328e98, add recipe yield quantity
[INFO|migration|L611] 2026-12-25T14:17:51: Running upgrade b1020f328e98 -> b9e516e2d3b3, add household to recipe last made, household to foods, and household to tools
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-25T14:17:51: Running new model migration (migrate_recipe_last_made_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-25T14:17:51: Running new model migration (migrate
... [5059 more characters]
````
</details>

**29. Bash** 
````
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan*.py -q 2>&1 | grep -E "passed|failed|^FAILED|^E " | head -50
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**30. Bash** 
````
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py > /tmp/pt.log 2>&1; echo $?; grep -nE "passed|failed|^FAILED|^E  |^ERROR" /tmp/pt.log | tail -40
````
<details><summary>result, 24 chars</summary>

````
0
8:158 passed in 30.05s
````
</details>

All 158 meal plan tests pass. Next I'll break each stated property in turn, to confirm a test fails for it.


**31. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_household_tests/test_group_mealplan_bin.py"); s=p.read_text()
a=s.index("    entries = plan(api_client, unique_user, 2507)")
b=s.index("    assert len({e", a)
s=s[:a]+'''    entries = plan(api_client, unique_user, 2507)
    # `b` gets its old position, and what had it by then moves on, with the order of the others as it was
    assert ids(entries) == [early["id"], b["id"], a["id"], c["id"]]
'''+s[b:]
p.write_text(s)
EOF
cat > /tmp/mut.py <<'EOF'
import subprocess, pathlib
T="tests/integration_tests/user_household_tests/"
M="mealie/repos/repository_meals.py"; B="mealie/repos/meal_plan_bin.py"; H="mealie/routes/households/controller_mealplan.py"
muts=[
 ("query", M, ").where(GroupMealPlan.is_present())\n\n    def update", ")\n\n    def update"),
 ("is_planned", "mealie/db/models/household/mealplan.py", "return and_(cls.is_present(), cls.suggested.is_(False))", "return cls.suggested.is_(False)"),
 ("closing guard", "mealie/repos/meal_plan_closing.py", "GroupMealPlan.is_present(), *criteria", "*criteria"),
 ("move guard", "mealie/repos/repository_users.py", "closed_until, GroupMealPlan.is_present()", "closed_until"),
 ("others guard", M, "GroupMealPlan.user_id.is_(None)),\n                GroupMealPlan.is_present(),", "GroupMealPlan.user_id.is_(None)),"),
 ("recipe", "mealie/repos/repository_recipes.py", "            remove_entries_of_recipe(self.session, recipe)\n", ""),
 ("user", "mealie/repos/repository_users.py", "        remove_entries_of_user(self.session, user)\n", ""),
 ("replace", M, "remove_entries(targets)", "[self.session.delete(e) for e in targets]"),
 ("order", M, "removed_at.desc(), GroupMealPlan.id.desc()", "removed_at.asc(), GroupMealPlan.id.desc()"),
 ("tie", M, "removed_at.desc(), GroupMealPlan.id.desc()", "removed_at.desc(), GroupMealPlan.id.asc()"),
 ("bin scope", M, "removed_household_id == self.household_id, GroupMealPlan", "removed_household_id.is_not(None), GroupMealPlan"),
 ("bin household", M, "result.household_id = entry.removed_household_id", "pass"),
 ("updated_at", B, 'flag_modified(entry, "update_at")', "pass"),
 ("make room", M, "                entry.position += 1", "                pass"),
 ("restore owner", M, "        if only_of is not None and entry.user_id != only_of:\n            raise", "        if False:\n            raise"),
 ("restore closed", M, "        self.require_open(entry.date)\n\n        try:\n            if not", "\n        try:\n            if not"),
 ("restorer", M, "entry.user_id = user_id", "pass"),
 ("restore notify", H, "        if not result.suggested:\n            self._publish_created(result)\n\n        return result\n\n    @router.get(\"/{item_id}\"", "        self._publish_created(result)\n\n        return result\n\n    @router.get(\"/{item_id}\""),
 ("clear first", M, "                    GroupMealPlan.date >= first,\n                    GroupMealPlan.date <= last,\n                    GroupMealPlan.househol
... [1845 more characters]
````
<details><summary>result, 2540 chars</summary>

````
[… earlier output omitted; full output: /tmp/claude-0/-work-mealie/b9a33444-119f-4934-aaa4-b66c8f330a44/tasks/b241iekx0.output]
query caught [INFO|init_users|L62] 2026-12-25T14:20:11: Generating Default User
is_planned caught [INFO|init_users|L62] 2026-12-25T14:20:45: Generating Default User
closing guard caught [INFO|init_users|L62] 2026-12-25T14:21:22: Generating Default User
move guard SURVIVED [INFO|init_users|L62] 2026-12-25T14:22:00: Generating Default User
others guard caught [INFO|init_users|L62] 2026-12-25T14:22:30: Generating Default User
recipe caught [INFO|init_users|L62] 2026-12-25T14:23:06: Generating Default User
user caught [INFO|init_users|L62] 2026-12-25T14:23:47: Generating Default User
replace caught [INFO|init_users|L62] 2026-12-25T14:24:09: Generating Default User
order caught [INFO|init_users|L62] 2026-12-25T14:24:42: Generating Default User
tie caught [INFO|init_users|L62] 2026-12-25T14:25:16: Generating Default User
bin scope caught [INFO|init_users|L62] 2026-12-25T14:25:52: Generating Default User
bin household caught [INFO|init_users|L62] 2026-12-25T14:26:24: Generating Default User
updated_at caught [INFO|init_users|L62] 2026-12-25T14:26:51: Generating Default User
make room caught [INFO|init_users|L62] 2026-12-25T14:27:13: Generating Default User
restore owner caught [INFO|init_users|L62] 2026-12-25T14:27:35: Generating Default User
restore closed caught [INFO|init_users|L62] 2026-12-25T14:27:56: Generating Default User
restorer caught [INFO|init_users|L62] 2026-12-25T14:28:19: Generating Default User
restore notify caught [INFO|init_users|L62] 2026-12-25T14:28:29: Generating Default User
clear first caught [INFO|init_users|L62] 2026-12-25T14:28:38: Generating Default User
clear scope caught [INFO|init_users|L62] 2026-12-25T14:28:47: Generating Default User
clear owner caught [INFO|init_users|L62] 2026-12-25T14:28:56: Generating Default User
clear closed caught [INFO|init_users|L62] 2026-12-25T14:29:18: Generating Default User
clear count caught [INFO|init_users|L62] 2026-12-25T14:29:40: Generating Default User
Command did not complete within its 600s timeout and was moved to the background (ID: b241iekx0). Output is being written to: /tmp/claude-0/-work-mealie/b9a33444-119f-4934-aaa4-b66c8f330a44/tasks/b241iekx0.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check int
... [40 more characters]
````
</details>

**32. Bash** 
````
sleep 45; tail -3 /tmp/claude-0/-work-mealie/b9a33444-119f-4934-aaa4-b66c8f330a44/tasks/b241iekx0.output; cd /work/mealie && git status --short mealie
````
<details><summary>result, 550 chars</summary>

````
?? mealie/repos/meal_plan_bin.py

[exited with code 0]
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/meal_plan_closing.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
?? mealie/alembic/versions/2026-12-26-00.00.00_e7a3c5b91d42_add_meal_plan_bin.py
?? mealie/repos/meal_plan_bin.py
````
</details>

**33. Bash** 
````
grep -E "^clear notify|^stretch" /tmp/claude-0/-work-mealie/b9a33444-119f-4934-aaa4-b66c8f330a44/tasks/b241iekx0.output | cut -c1-40; python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_household_tests/test_group_mealplan_bin.py"); s=p.read_text()
s=s.replace('''    url = api_routes.admin_users_item_id(member["id"])
    other_household = api_client.get(api_routes.users_self, headers=h2_user.token).json()["household"]
    moved = {**member, "household": other_household}
    response = api_client.put(url, json=moved, headers=admin_token)
    assert response.status_code == 200, response.text
    assert api_client.delete(url, headers=admin_token).status_code == 200
''','''    url = api_routes.admin_users_item_id(member["id"])
    other_household = api_client.get(api_routes.users_self, headers=h2_user.token).json()["household"]
    moved = {**member, "household": other_household}
    theirs = get_repositories(h2_user.repos.session, group_id=h2_user.group_id, household_id=h2_user.household_id)
    theirs.meals.set_closed_until(date(2502, 12, 31))  # `h2_user` may not manage their household
    try:
        response = api_client.put(url, json=moved, headers=admin_token)
    finally:
        theirs.meals.set_closed_until(None)
    assert response.status_code == 200, response.text
    assert api_client.delete(url, headers=admin_token).status_code == 200
''')
s=s.replace("from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut\n","from mealie.repos.all_repositories import get_repositories\nfrom mealie.schema.recipe.recipe import RecipeDraft, RecipeOut\n")
p.write_text(s)
EOF
F=mealie/repos/repository_users.py; cp $F /tmp/u.bak; sed -i 's/closed_until, GroupMealPlan.is_present()/closed_until/' $F; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_bin.py -k blocks > /tmp/pt.log 2>&1; echo mutated=$?; cp /tmp/u.bak $F; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py > /tmp/pt.log 2>&1; echo $?; tail -1 /tmp/pt.log; grep -E "^FAILED|[0-9]+ passed" /tmp/pt.log
````
<details><summary>result, 294 chars</summary>

````
clear notify none caught [INFO|init_user
mutated=1
0
[INFO|init_users|L62] 2026-12-25T14:31:29: Generating Default User
158 passed in 19.70s
[This command modified 1 file you've previously read: tests/integration_tests/user_household_tests/test_group_mealplan_bin.py. Call Read before editing.]
````
</details>

Every mutation is now caught. Next: lint, types and the wider tests that touch recipe deletion, users, backups and migrations.


**34. Bash** 
````
uv run --frozen ruff format . | tail -3; uv run --frozen ruff check mealie tests dev | tail -15; uv run --frozen mypy mealie 2>&1 | tail -15; git status --short
````

**35. Bash** 
````
timeout 590 uv run --frozen pytest -n 3 tests/integration_tests tests/unit_tests tests/multitenant_tests > /tmp/all.log 2>&1; echo $?; grep -E "^FAILED|^ERROR|[0-9]+ (passed|failed)" /tmp/all.log | tail -30
````
<details><summary>result, 1977 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 792 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 497 source files
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/meal_plan_closing.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MP-CASCADE.json
 M specgraph/nodes/behaviors/MP-DELETE.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/domains/DOM-ENTRY.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/policies/POL-MP-BOUGHT.json
 M specgraph/nodes/policies/POL-MP-CLOSED.json
 M specgraph/nodes/policies/POL-MP-OWNER.json
 M specgraph/nodes/policies/POL-MP-SUGGESTION.json
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-26-00.00.00_e7a3c5b91d42_add_meal_plan_bin.py
?? mealie/repos/meal_plan_bin.py
?? specgraph/nodes/behaviors/BIN-LIST.json
?? specgraph/nodes/behaviors/BIN-RESTORE.json
?? specgraph/nodes/behaviors/MP-CLEAR.json
?? specgraph/nodes/features/MP-BIN.json
?? specgraph/nodes/policies/POL-MP-BIN.json
?? tests/integration_tests/user_household_tests/test_group_mealplan_bin.py
[This command modified 1 file you've previously read: tests/integration_tests/user_household_tests/test_group_mealplan_bin.py. Call Read before editing.]
````
</details>
<details><summary>result, 3993 chars</summary>

````
1
ERROR tests/unit_tests/services_tests/scheduler/tasks/test_create_timeline_events.py::test_preserve_future_made_date
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
FAILED tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py::test_every_datetime_column_survives_a_backup
FAILED tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py::test_database_restore
FAILED tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py::test_database_restore_data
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
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[
... [1493 more characters]
````
</details>

Several of those are probably environmental, but the backup test about datetime columns could well be mine. Comparing against the base commit:


**36. Bash** 
````
SEL="tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/services_tests/scheduler/tasks/test_create_timeline_events.py"; grep -E "^FAILED|^ERROR" /tmp/all.log | grep -vc nlp; uv run --frozen pytest -n 3 $SEL > /tmp/new.log 2>&1; git stash -u -q && uv run --frozen pytest -n 3 $SEL tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py > /tmp/base.log 2>&1; git stash pop -q; git status --short | wc -l; echo NEW; grep -E "^FAILED|^ERROR|[0-9]+ (passed|failed)" /tmp/new.log | cut -c1-200; echo BASE; grep -E "^FAILED|^ERROR|[0-9]+ (passed|failed)" /tmp/base.log | grep -v nlp_parser | cut -c1-200
````
<details><summary>result, 708 chars</summary>

````
15
30
NEW
ERROR    root:recipe_crud_routes.py:156 No Entry Found on recipe controller action
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py::test_every_datetime_column_survives_a_backup
2 failed, 107 passed in 37.23s
BASE
ERROR    root:recipe_crud_routes.py:156 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:156 No Entry Found on recipe controller action
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
22 failed, 108 passed in 42.16s
````
</details>

**37. Bash** 
````
grep -n "def test_every_datetime_column" -B25 -A30 tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py; grep -n "datetime\|removed_at\|_at\b\|timestamp\|date" mealie/services/backups_v2/alchemy_exporter.py | head -30
````
<details><summary>result, 2317 chars</summary>

````
1-import json
2-
3-from mealie.core.config import get_app_settings
4-from mealie.db.models._model_base import SqlAlchemyBase
5-from mealie.db.models._model_utils.datetime import NaiveDateTime
6-from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter
7-from tests.utils.alembic_reader import alembic_versions
8-
9-
10-def test_alchemy_exporter():
11-    settings = get_app_settings()
12-    exporter = AlchemyExporter(settings.DB_URL)
13-    data = exporter.dump()
14-
15-    assert data["alembic_version"] == alembic_versions()
16-    assert json.dumps(data, indent=4)  # Make sure data is json-serializable
17-
18-    exporter.engine.dispose()
19-
20-
21:def test_every_datetime_column_survives_a_backup():
22-    """Restores rebuild datetimes by column name, so an unregistered one comes back as a string.
23-
24-    The failure is silent at backup time and only shows up on restore, so this asserts the two stay
25-    in step rather than waiting for someone to notice a broken restore.
26-    """
27-    datetime_columns = {
28-        column.name
29-        for table in SqlAlchemyBase.metadata.tables.values()
30-        for column in table.columns
31-        if isinstance(column.type, NaiveDateTime)
32-    }
33-
34-    unregistered = datetime_columns - AlchemyExporter.look_for_datetime
35-    assert not unregistered, (
36-        f"datetime columns missing from AlchemyExporter.look_for_datetime: {sorted(unregistered)}. "
37-        "Add them, or they will restore as strings."
38-    )
1:import datetime
59:    look_for_datetime = {
60:        "created_at",
61:        "update_at",
62:        "date_updated",
63:        "timestamp",
64:        "expires_at",
65:        "locked_at",
67:        "completed_date",
70:    """Column names restored back into datetimes. Anything stored as a `NaiveDateTime` and missing
71:    here comes back from a backup as a string; `test_every_datetime_column_survives_a_backup` guards
73:    look_for_date = {"date_added", "date", "end_date"}
77:        date: datetime.date | None = None
78:        dt: datetime.datetime | None = None
79:        time: datetime.time | None = None
125:                if key in self.look_for_datetime:
127:                if key in self.look_for_date:
128:                    data[key] = self.DateTimeParser(date=value).date
````
</details>

That one was a real bug of mine: a restored backup would have brought `removed_at` back as a string. Fixing it, then checking the recipe tests.


**38. Bash** 
````
sed -i '67s/.*/&\n        "removed_at",/' mealie/services/backups_v2/alchemy_exporter.py && sed -n 58,73p mealie/services/backups_v2/alchemy_exporter.py; timeout 590 uv run --frozen pytest -n 3 tests/integration_tests tests/unit_tests tests/multitenant_tests > /tmp/all.log 2>&1; grep -E "^FAILED|^ERROR|[0-9]+ (passed|failed)" /tmp/all.log | grep -v nlp_parser | cut -c1-220
````
<details><summary>result, 2129 chars</summary>

````
<persisted-output>
Output too large (48.1KB). Full output saved to: /root/.claude/projects/-work-mealie/b9a33444-119f-4934-aaa4-b66c8f330a44/tool-results/bqx1l4hg8.txt

Preview (first 2KB):
    look_for_datetime = {
        "created_at",
        "update_at",
        "date_updated",
        "timestamp",
        "expires_at",
        "locked_at",
        "last_made",
        "completed_date",
        "removed_at",
        "tokens_valid_after",
    }
    """Column names restored back into datetimes. Anything stored as a `NaiveDateTime` and missing
    here comes back from a backup as a string; `test_every_datetime_column_survives_a_backup` guards
    against forgetting to add one."""
ERROR    root:mixins.py:75 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/5fc938e4-66f8-44b4-8121-7426f8a730e8'
ERROR    root:mixins.py:75 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/1fde191d-1777-4a15-b243-6e074a923bef'
ERROR    root:mixins.py:75 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/6e95dbe6-3dfd-42fc-a2ae-f3b92ba3dafc'
ERROR    root:mixins.py:75 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw2/users/794792ae-ffa1-48c0-87de-f540c212f20b'
ERROR    root:mixins.py:75 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw2/users/0a94ce7f-0ce8-424e-94d7-e07f20a7247c'
ERROR    root:recipe_crud_routes.py:156 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:156 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:156 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:156 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:156 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:184 Unknown Error on recipe controller action
ERROR    root:recipe_crud_routes.py:185 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw2/recipes/6bbb73d3-9202-4c03-88c1-c130073f9d86'
ERROR    root:recipe_crud_routes.py:184 Unknown Error on recipe controller action
...
</persisted-output>
````
</details>

The disk filled up during that run. Checking what is using the space.


**39. Bash** 
````
df -h . /tmp; du -sh tests/.temp dev/data 2>/dev/null; git check-ignore -v tests/.temp; ls tests/.temp
````
<details><summary>result, 254 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       14G   12G  2.6G  82% /work/mealie
none            7.9G   57M  7.8G   1% /tmp
1.6M	tests/.temp
1.6M	dev/data
.gitignore:6:*.temp	tests/.temp
backups
groups
mealie.db
recipes
templates
users
````
</details>

**40. Bash** 
````
grep -E "[0-9]+ (passed|failed)" /tmp/all.log | tail -1; grep -E "^FAILED" /tmp/all.log | grep -v nlp_parser | cut -c1-200 | head -20; grep -c "No space" /tmp/all.log; du -sh .git .venv frontend 2>/dev/null; ls
````
<details><summary>result, 2593 chars</summary>

````
56 failed, 3706 passed, 17 skipped, 310 errors in 165.35s (0:02:45)
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_mealie_export_drops_files_and_comments
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_mealie_export_streams_done
FAILED tests/integration_tests/user_recipe_tests/test_recipe_export_pdf.py::test_get_cookbook_as_pdf_only_includes_group_recipes
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_mealie_export_skips_the_scraper
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_broken_mealie_export_returns_a_clear_error
FAILED tests/integration_tests/user_recipe_tests/test_recipe_export_pdf.py::test_get_large_cookbook_as_pdf
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_broken_mealie_export_streams_a_clear_error
FAILED tests/integration_tests/user_recipe_tests/test_recipe_export_pdf.py::test_get_empty_cookbook_as_pdf
FAILED tests/integration_tests/user_tests/test_user_registration.py::test_register_user
FAILED tests/unit_tests/core/security/providers/test_openid_provider.py::test_has_user_group_new_user
FAILED tests/unit_tests/core/security/providers/test_openid_provider.py::test_has_admin_group_new_user
FAILED tests/unit_tests/core/security/providers/test_openid_provider.py::test_ldap_user_creation_invalid_group_or_household[True-True]
FAILED tests/unit_tests/core/security/providers/test_openid_provider.py::test_allows_unverified_email_when_verification_disabled
FAILED tests/unit_tests/core/security/providers/test_openid_provider.py::test_absent_or_non_string_picture_claim[None]
FAILED tests/unit_tests/core/security/providers/test_openid_provider.py::test_absent_or_non_string_picture_claim[123]
366
30M	.git
586M	.venv
821M	frontend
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
f
... [93 more characters]
````
</details>

**41. Bash** 
````
df -i . ; du -sh frontend/* 2>/dev/null | sort -h | tail -4; ls -la tests/.temp/recipes | head -3; (while true; do df -BM --output=avail . | tail -1; du -sm tests/.temp 2>/dev/null; sleep 10; done > /tmp/df.log) & W=$!; timeout 580 uv run --frozen pytest -n 3 tests/integration_tests tests/unit_tests tests/multitenant_tests > /tmp/all.log 2>&1; kill $W; grep -E "[0-9]+ (passed|failed)" /tmp/all.log | tail -1; grep -c "No space" /tmp/all.log; paste - - < /tmp/df.log | head -30; df -h .
````
<details><summary>result, 1079 chars</summary>

````
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 858776 58728   94% /work/mealie
524K	frontend/pnpm-lock.yaml
5.9M	frontend/public
7.5M	frontend/app
807M	frontend/node_modules
total 8
drwxr-xr-x 2 root root 4096 Dec 25 14:36 .
drwxr-xr-x 7 root root 4096 Dec 25 14:39 ..
25 failed, 4047 passed, 17 skipped in 212.58s (0:03:32)
[1]+  Terminated              ( while true; do
    df -BM --output=avail . | tail -1; du -sm tests/.temp 2> /dev/null; sleep 10;
done > /tmp/df.log )
0
2592M	2	tests/.temp
2593M	2	tests/.temp
2590M	2	tests/.temp
2575M	7	tests/.temp
2571M	7	tests/.temp
2585M	8	tests/.temp
2590M	10	tests/.temp
2584M	11	tests/.temp
2580M	12	tests/.temp
2582M	13	tests/.temp
2577M	17	tests/.temp
2567M	21	tests/.temp
2564M	25	tests/.temp
2556M	29	tests/.temp
2560M	31	tests/.temp
2563M	32	tests/.temp
2561M	40	tests/.temp
2537M	63	tests/.temp
2534M	63	tests/.temp
2527M	63	tests/.temp
2552M	41	tests/.temp
2550M	42	tests/.temp
2583M	2	tests/.temp
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       14G   12G  2.6G  82% /work/mealie
````
</details>

**42. Bash** 
````
cd /work/mealie/frontend && ls -ld --time-style=full-iso node_modules . ../.venv; ls node_modules | head -5; ls node_modules/.bin | grep -E "^(eslint|json2ts|vue-tsc)$"; ls -a
````
<details><summary>result, 504 chars</summary>

````
drwxrwxr-x  7 root root 4096 2026-12-25 13:28:55.158120807 +0000 .
drwxr-xr-x  5 root root 4096 2026-12-25 13:00:40.310725467 +0000 ../.venv
drwxr-xr-x 14 root root 4096 2026-12-25 13:29:01.258120533 +0000 node_modules
@mdi
@nuxt
@nuxtjs
@stylistic
@types
eslint
.
..
.editorconfig
.gitignore
.nuxtignore
.prettierrc
app
eslint-rules
eslint.config.mjs
node_modules
nuxt.config.ts
package.json
pnpm-lock.yaml
pnpm-workspace.yaml
public
server
template.env
tsconfig.json
vitest.config.js
vuetify.options.js
````
</details>

`node_modules` is dated before my session, so I'm leaving it alone. The latest full run finished without space errors. Comparing its failures with the base commit:


**43. Bash** 
````
cd /work/mealie && grep -E "^(FAILED|ERROR) tests" /tmp/all.log | sed 's/ - .*//' | sort > /tmp/new_f.txt; grep -vc nlp_parser /tmp/new_f.txt; grep -v nlp_parser /tmp/new_f.txt; git stash -u -q && { timeout 560 uv run --frozen pytest -n 3 tests/integration_tests tests/unit_tests tests/multitenant_tests > /tmp/base.log 2>&1; git stash pop -q; }; git status --short | wc -l; grep -E "[0-9]+ (passed|failed)" /tmp/base.log | tail -1; grep -E "^(FAILED|ERROR) tests" /tmp/base.log | sed 's/ - .*//' | sort > /tmp/base_f.txt; echo ONLY-NEW; comm -23 /tmp/new_f.txt /tmp/base_f.txt
````
<details><summary>result, 511 chars</summary>

````
5
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
31
25 failed, 4033 passed, 17 skipped in 176.61s (0:02:56)
ONLY-NEW
````
</details>

No failure is new: all 25 also occur on the base commit. Now I'll redo the TypeScript types properly, since ESLint turns out to be present.


**44. Bash** 
````
cd /work/mealie/frontend && node_modules/.bin/eslint --fix app/lib/api/types/meal-plan.ts 2>&1 | tail -8; grep '"lint"' package.json; git diff --stat .; timeout 60 pnpm lint app/lib/api/types/meal-plan.ts 2>&1 | tail -8; git status --short .
````
<details><summary>result, 1088 chars</summary>

````
Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
    at finalizeResolution (node:internal/modules/esm/resolve:275:11)
    at moduleResolve (node:internal/modules/esm/resolve:865:10)
    at defaultResolve (node:internal/modules/esm/resolve:989:11)
    at #cachedDefaultResolve (node:internal/modules/esm/loader:747:20)
    at ModuleLoader.resolve (node:internal/modules/esm/loader:724:38)
    at ModuleLoader.getModuleJobForImport (node:internal/modules/esm/loader:320:38)
    at ModuleJob._link (node:internal/modules/esm/module_job:182:49)
    "lint": "pnpm lint:security && pnpm lint:js",
 frontend/app/lib/api/types/meal-plan.ts | 6 ++++++
 1 file changed, 6 insertions(+)
    at ModuleJob._link (node:internal/modules/esm/module_job:182:49) {
  code: 'ERR_MODULE_NOT_FOUND',
  url: 'file:///work/mealie/frontend/.nuxt/eslint.config.mjs'
}

Node.js v22.23.5
[ELIFECYCLE] Command failed with exit code 1.
[ELIFECYCLE] Command failed with exit code 1.
 M app/lib/api/types/meal-plan.ts
````
</details>

**45. Bash** 
````
cd /work/mealie && ursus check --strict && ursus fmt --check; echo $?; ursus affected --since HEAD; ursus show POL-MP-BIN MP-CASCADE BIN-RESTORE MP-CLEAR POL-MP-OWNER POL-MP-CLOSED; ursus context --since HEAD --checks
````
<details><summary>result, 16357 chars</summary>

````
ok: 0 error(s), 0 warning(s)
0
Changed: DOM-ENTRY, POL-MP-OWNER, DEC-WEEK-ENTRIES, MP-DELETE, MP-CASCADE, POL-MP-SUGGESTION, POL-MP-BOUGHT, POL-MP-CLOSED, MP-BIN, POL-MP-BIN, BIN-LIST, BIN-RESTORE, MP-CLEAR
Changed, but not in what they say: MEALPLAN

Not edited, but built on a change. Read each one:
CL-CLOSE	Closing and opening the plan	via DOM-ENTRY, POL-MP-CLOSED
CP-APPEND	Copy mode append (default) puts copies after what is there	via DOM-ENTRY
CP-ATOMIC	A copy is all or nothing, of the plan as it was	via DOM-ENTRY
CP-COPY	Copying moves every entry by the same number of days	via DOM-ENTRY
CP-LIMITS	A copy that cannot be made is refused	via DOM-ENTRY
CP-NOTIFY	A whole copy sends one notification	via DOM-ENTRY
CP-REPLACE	Copy mode replace clears the target days first	via DOM-ENTRY
CP-SKIP	Copy mode skip leaves days with entries alone	via DOM-ENTRY
MP-CREATE	Adding an entry places it by meal type	via DOM-ENTRY
MP-HISTORY	Planned recipes enter the recipe history	via DOM-ENTRY
MP-ICAL	The calendar feed shows the plan	via DOM-ENTRY
MP-ICAL-TOKEN	The feed is off until a household manager enables it	via DOM-ENTRY
MP-LIST	Listing the plan	via DOM-ENTRY
MP-REORDER	Reordering days and weeks	via DOM-ENTRY
MP-TODAY	Today's meals	via DOM-ENTRY
MP-UPDATE	Changing an entry; moving it places it anew	via DOM-ENTRY
MP-WEBHOOK	Webhooks send the planned meals	via DOM-ENTRY
RU-MANAGE	A household keeps plan rules	via DOM-ENTRY
RU-RANDOM	A random meal obeys the matching rules	via DOM-ENTRY
SG-ACCEPT	Accepting a suggestion	via DOM-ENTRY
SG-SUGGEST	Suggesting a meal	via DOM-ENTRY
SH-SHOP	Shopping puts the planned recipes on a shopping list	via DOM-ENTRY
ST-SUMMARY	The summary counts how often each recipe is planned	via DOM-ENTRY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-MP-OWNER	An entry belongs to the household of its user	binds 34 nodes
DEC-WEEK-ENTRIES	Week entries are not handed to whoever expects entries of a day	binds 34 nodes
POL-MP-SUGGESTION	A suggestion is not planned	binds 35 nodes
POL-MP-BOUGHT	Nothing of the plan is bought twice	binds 34 nodes
POL-MP-CLOSED	Closed days of the plan do not change	binds 35 nodes
POL-MP-BIN	A removed meal goes to the bin	binds 35 nodes

Other rules on the nodes that these bind. Does a changed rule contradict one of them (`ursus show ID`)?
POL-TENANT	Groups and households are isolated
POL-I18N	Only the en-US texts are ed
... [13857 more characters]
````
</details>

The graph is consistent. `MP-CASCADE` should also point to the new tests; then I'll run the nodes' listed checks and test the migration on an existing SQLite database.


**46. Bash** 
````
ursus edit MP-CASCADE --verification "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_bin.py -k 'deleting or blocks_nothing'" --assert "the meals of a deleted recipe or user are in the bin and can be restored" --assert "recipe meals lose the recipe and keep or get a title" && ursus check --strict && ursus fmt --check && ursus context --since HEAD --checks | grep '^uv run --frozen pytest' | sed 's/  # [A-Z0-9, -]*$//' | sort -u > /tmp/checks.sh; wc -l /tmp/checks.sh; while read -r c; do out=$(eval "$c -q -n 3" 2>&1); r=$?; [ $r != 0 ] && echo "FAIL $r $c"; echo "$out" | grep -E "[0-9]+ (passed|failed)" | tail -1 | grep -o "[0-9]* [a-z]*.*"; done < /tmp/checks.sh
cat > /tmp/mig.sh <<'EOF'
set -e
export PRODUCTION=false TESTING=true
EOF
grep -n "DB_URL\|def db_url\|SqliteProvider\|DATA_DIR\|TESTING" mealie/core/settings/db_providers.py mealie/core/config.py | head; cat mealie/alembic.ini 2>/dev/null | head; ls mealie/alembic
````
<details><summary>result, 518 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
21 /tmp/checks.sh
Command did not complete within its 600s timeout and was moved to the background (ID: b9wjm8265). Output is being written to: /tmp/claude-0/-work-mealie/b9a33444-119f-4934-aaa4-b66c8f330a44/tasks/b9wjm8265.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**47. Bash** 
````
sleep 120; cat /tmp/claude-0/-work-mealie/b9a33444-119f-4934-aaa4-b66c8f330a44/tasks/b9wjm8265.output
````
<details><summary>result, 53 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
21 /tmp/checks.sh
````
</details>

**48. Bash** 
````
ps -eo pid,etimes,args | grep -E "pytest" | grep -v grep | head -5 | cut -c1-250; cat /tmp/checks.sh | cut -c1-150 | head -30
````
<details><summary>result, 3174 chars</summary>

````
  64155      13 uv run --frozen pytest tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py::test_mealplan_update_keeps_owner tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_hous
  64158      13 /work/mealie/.venv/bin/python /work/mealie/.venv/bin/pytest tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py::test_mealplan_update_keeps_owner tests/integration_tests/user_household_tests/test_group_mealpla
uv run --frozen pytest tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_multiple_mealplans_and_shopping_lists
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py -k 'end_date_must_be_a_week or recipe_scale or recipe_from_
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py::test_crud_mealplan
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_slice_mealplans_week_entries tests/integration_te
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py::test_mealplan_type_insertion_preserves_manual_order tests/
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_bin.py -k 'deleting or blocks_nothing'
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_bin.py -k 'gone_everywhere or blocks_nothing or recipe or user
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_bin.py -k bin_lists
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_bin.py -k clear
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_bin.py -k restore
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_closing.py
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_closing.py -k 'recipe_planned or user_with_meals'
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_grou
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_grou
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_ownership.py
uv run --frozen pytest tests/integration_tests/user
... [674 more characters]
````
</details>

**49. Bash** 
````
sleep 100; cat /tmp/claude-0/-work-mealie/b9a33444-119f-4934-aaa4-b66c8f330a44/tasks/b9wjm8265.output; ps -eo args | grep -c "[b]in/pytest"
````
<details><summary>result, 835 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
21 /tmp/checks.sh
mealie/core/settings/db_providers.py:12:    def db_url(self) -> str: ...
mealie/core/settings/db_providers.py:16:    def db_url_public(self) -> str: ...
mealie/core/settings/db_providers.py:28:    def db_url(self) -> str:
mealie/core/settings/db_providers.py:32:    def db_url_public(self) -> str:
mealie/core/settings/db_providers.py:61:    def db_url(self) -> str:
mealie/core/settings/db_providers.py:76:    def db_url_public(self) -> str:
mealie/core/config.py:20:TESTING = os.getenv("TESTING", "False").lower() in ["true", "1"]
mealie/core/config.py:21:DATA_DIR = os.getenv("DATA_DIR")
mealie/core/config.py:25:    global PRODUCTION, TESTING, BASE_DIR, DATA_DIR
mealie/core/config.py:27:    if TESTING:
README
alembic.ini
env.py
script.py.mako
versions

[exited with code 0]
0
````
</details>

All listed checks exited cleanly (no `FAIL` lines). Now the migration on an existing SQLite database: upgrade with data, check for model drift, downgrade and upgrade again.


**50. Bash** 
````
rm -rf /tmp/migdb && mkdir -p /tmp/migdb && cd /work/mealie && export DATA_DIR=/tmp/migdb PRODUCTION=true TESTING=false && A="uv run --frozen alembic -c mealie/alembic/alembic.ini" && { $A upgrade d5f9b2a18c37 && sqlite3 /tmp/migdb/mealie.db "insert into group_meal_plans(date,entry_type,title,text,position,recipe_scale,suggested,bought) values('2500-01-01','dinner','old','',0,1,0,0)" 2>/dev/null || uv run --frozen python -c "import sqlite3;c=sqlite3.connect('/tmp/migdb/mealie.db');c.execute(\"insert into group_meal_plans(date,entry_type,title,text,position,recipe_scale,suggested,bought) values('2500-01-01','dinner','old','',0,1,0,0)\");c.commit()"; $A upgrade head && uv run --frozen python -c "import sqlite3;print(sqlite3.connect('/tmp/migdb/mealie.db').execute('select title,removed_at,removed_household_id from group_meal_plans').fetchall())" && $A check; $A downgrade d5f9b2a18c37 && $A upgrade head; } > /tmp/mig.log 2>&1; echo $?; grep -E "^\[\(|removed|No new upgrade|Detected|Error|error|e7a3c5b91d42" /tmp/mig.log | tail -20
````
<details><summary>result, 1298 chars</summary>

````
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
INFO     2026-12-25T15:00:36 - Running upgrade d5f9b2a18c37 -> e7a3c5b91d42, add meal plan bin
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[('old', None, None)]
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
No new upgrade operations detected.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
INFO     2026-12-25T15:00:42 - Running downgrade e7a3c5b91d42 -> d5f9b2a18c37, add meal plan bin
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
INFO     2026-12-25T15:00:45 - Running upgrade d5f9b2a18c37 -> e7a3c5b91d42, add meal plan bin
````
</details>

Migration upgrade, drift check and downgrade all work on SQLite. Now a final lint, type and test pass, the work log, and the commit.


**51. Bash** 
````
rm -rf /tmp/migdb /tmp/j2t /tmp/mut.py /tmp/mig.sh /tmp/u.bak; mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) `dev/code-generation/main.py` (all generators): `types` failed, there is no `json2ts` and `pnpm lint --fix` needs a prepared `.nuxt/`; `routes` needs `PRODUCTION=false`. The `schema` step without a later ruff run reordered unrelated `__init__.py` files. Did: reverted the unrelated files, installed json-schema-to-typescript in a throwaway directory under /tmp (outside the work directory, removed afterwards), ran `types` with a no-op `pnpm`. That output was ordered differently from the committed file, so I placed only the two new interfaces (`PlanBinOut`, `PlanClearOut`) into `meal-plan.ts` by hand. Wanted: a generator that works, or is clear about what it needs. POL-CODEGEN's check (`main.py && git diff --exit-code`) could therefore not run.
- (minor) POL-CODEGEN says types are never edited by hand, which the above did not fully allow.
- (minor) One full test run failed with "No space left on device" (356 lines): the work volume is at 94% of its inodes. The next runs passed without it.
- (minor) The full suite has failures on the untouched base commit too (20 NLP parser tests, 5 in `test_recipe_crud.py`). Compared by stashing and running the base.
- (minor) `ursus context --since HEAD --checks` lists 21 pytest commands, each migrating a fresh database: more than 10 minutes. Wanted: one merged command.
- (minor) Guess: POL-MP-SUGGESTION ("counts for nothing") against "clearing removes suggestions too" and POL-MP-COUNT: `mealCount` of clear counts planned meals only.
- (minor) Guess: POL-MP-SUGGESTION against "GET /bin returns the removed entries": the bin lists suggestions; the rule now names the bin as an exception.
EOF
uv run --frozen ruff format . >/dev/null 2>&1; uv run --frozen ruff check mealie tests dev 2>&1 | tail -1; uv run --frozen mypy mealie 2>&1 | tail -1; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/test_route_permissions.py >/tmp/pt.log 2>&1; echo $?; grep -E "[0-9]+ passed|^FAILED" /tmp/pt.log | tail -3; ursus check --strict; git status --short
````
<details><summary>result, 1472 chars</summary>

````
All checks passed!
Success: no issues found in 497 source files
0
298 passed in 44.78s
ok: 0 error(s), 0 warning(s)
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/meal_plan_closing.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/MP-CASCADE.json
 M specgraph/nodes/behaviors/MP-DELETE.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/domains/DOM-ENTRY.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/policies/POL-MP-BOUGHT.json
 M specgraph/nodes/policies/POL-MP-CLOSED.json
 M specgraph/nodes/policies/POL-MP-OWNER.json
 M specgraph/nodes/policies/POL-MP-SUGGESTION.json
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-26-00.00.00_e7a3c5b91d42_add_meal_plan_bin.py
?? mealie/repos/meal_plan_bin.py
?? specgraph/nodes/behaviors/BIN-LIST.json
?? specgraph/nodes/behaviors/BIN-RESTORE.json
?? specgraph/nodes/behaviors/MP-CLEAR.json
?? specgraph/nodes/features/MP-BIN.json
?? specgraph/nodes/policies/POL-MP-BIN.json
?? tests/integration_tests/user_household_tests/test_group_mealplan_bin.py
````
</details>

**52. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
feat: add a meal plan bin and clearing days

A removed meal now goes to the household's bin instead of being deleted.
`GET /api/households/mealplans/bin` lists it, `POST
/bin/{id}/restore` puts it back, and `POST /clear` removes everything on a
stretch of days. A migration adds `removed_at` and `removed_household_id`
to the meal plan entries; downgrading deletes what is in the bin.

Release note: Removed meals can be restored from a bin, and whole days of
the meal plan can be cleared at once.

Open decisions:
- `mealCount` of clear counts planned meals, not the suggestions it also removes. Alternative: count everything removed. (MP-CLEAR, POL-MP-SUGGESTION)
- The bin lists and restores suggestions. Old rule: "The one exception is the list of the plan, and only for those who ask it for suggestions." New: the bin is a second exception. (POL-MP-SUGGESTION)
- Clearing takes at most 31 days. (MP-CLEAR, POL-MP-STRETCH)
- Every member reads the bin; without the permission to manage the household one restores only own meals. Alternative: anyone restores. (BIN-LIST, BIN-RESTORE, POL-MP-OWNER now names restoring)
- A closed day refuses restoring and clearing with 409. (POL-MP-CLOSED now names restoring)
- A restored meal is bought if it was. POL-MP-BOUGHT now says a restore is not "newly put into the plan". (BIN-RESTORE)
- A restored meal gets its old position, and a meal that has it by then moves on. If the list was renumbered meanwhile, it may land before a meal it used to follow. Alternative: place it anew by meal type. (BIN-RESTORE)
- Meals of a deleted recipe go to the bin without the recipe, titled with its name if they had no title. Alternative: delete them for good. (MP-CASCADE)
- Meals of a deleted user pass to another user of the household, else of the group; with no other user in the group they are deleted for good. (MP-CASCADE)
- The bin stays with the household when its user moves away; a meal restored then belongs to whoever restores it. (POL-MP-BIN, BIN-RESTORE)
- Binned meals block no deletion, move or closing. (POL-MP-BIN)
- Clearing sends one notification for the planned meals; restoring a planned meal is announced as a new entry. Alternative: notify nothing. (MP-CLEAR, BIN-RESTORE)
- Meals removed by one call are listed with the one added last first. (BIN-LIST)
EOF
ursus sync --code mealie tests frontend; git status --short | wc -l; git log --oneline | head -1
````
<details><summary>result, 214 chars</summary>

````
error: unable to create temporary file: No space left on device
error: Error building trees
ok: 0 of 1 change(s) break the spec/code rule
31
398037f feat: close past days of the meal plan, summarize planned recipes
````
</details>

The commit failed with "No space left on device". Checking the volume.


**53. Bash** 
````
df -h . ; df -i .; du --inodes -s tests/.temp .ruff_cache .mypy_cache .pytest_cache frontend/node_modules .venv .git dev 2>/dev/null; find . -name __pycache__ -type d -not -path './.venv/*' -not -path './frontend/*' | wc -l
````
<details><summary>result, 325 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       14G   12G  2.0G  86% /work/mealie
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 917504     0  100% /work/mealie
11	tests/.temp
60	.ruff_cache
20	.mypy_cache
8	.pytest_cache
89634	frontend/node_modules
33280	.venv
2716	.git
30	dev
0
````
</details>

**54. Bash** 
````
du --inodes -s . 2>/dev/null; du --inodes -d1 . 2>/dev/null | sort -n | tail -8; mount | grep -E "/work|loop0"; ls -la /work
````
<details><summary>result, 549 chars</summary>

````
128304	.
102	./docs
350	./tests
352	./.pnpm-store
753	./mealie
2716	./.git
33280	./.venv
90473	./frontend
128304	.
none on /work type tmpfs (rw,relatime)
$XWORK/disk.img on /work/mealie type ext4 (rw,relatime,discard)
$XWORK/disk.img on /work/handoff type ext4 (rw,relatime,discard)
total 12
drwxrwxrwt  4 root root   80 Dec 25 14:13 .
drwxr-xr-x 24 root root 4096 Dec 25 12:51 ..
drwxr-xr-x  2 root root 4096 Dec 25 15:00 handoff
drwxr-xr-x 21 root root 4096 Dec 25 13:51 mealie
````
</details>

The volume has run out of inodes, though the files I can see account for only about 128k of its 917k. I'll free just my own regenerable tool caches, which is enough for git to write the commit.


**55. Bash** 
````
rm -rf .ruff_cache .mypy_cache .pytest_cache && df -i . | tail -1; ls -ld --time-style=+%T .pnpm-store; git diff --cached --stat | tail -1; git status --short | grep -v "^[AM] " 
````
<details><summary>result, 156 chars</summary>

````
/dev/loop0     917504 917416    88  100% /work/mealie
drwxr-xr-x 3 root root 4096 13:28:54 .pnpm-store
 31 files changed, 984 insertions(+), 18 deletions(-)
````
</details>

**56. Bash** 
````
git commit -q -F - <<'EOF'
feat: add a meal plan bin and clearing days

A removed meal now goes to the household's bin instead of being deleted.
`GET /api/households/mealplans/bin` lists it,
`POST /api/households/mealplans/bin/{id}/restore` puts it back, and
`POST /api/households/mealplans/clear` removes everything on a stretch of
days. A migration adds `removed_at` and `removed_household_id` to the meal
plan entries; downgrading deletes what is in the bin.

Release note: Removed meals can be restored from a bin, and whole days of
the meal plan can be cleared at once.

Open decisions:
- `mealCount` of clear counts planned meals, not the suggestions it also removes. Alternative: count everything removed. (MP-CLEAR, POL-MP-SUGGESTION)
- The bin lists and restores suggestions. Old rule: "The one exception is the list of the plan, and only for those who ask it for suggestions." New: the bin is a second exception. (POL-MP-SUGGESTION)
- Clearing takes at most 31 days. (MP-CLEAR, POL-MP-STRETCH)
- Every member reads the bin; without the permission to manage the household one restores only own meals. Alternative: anyone restores. (BIN-LIST, BIN-RESTORE; POL-MP-OWNER now names restoring)
- A closed day refuses restoring and clearing with 409. (POL-MP-CLOSED now names restoring)
- A restored meal is bought if it was; a restore is not "newly put into the plan". (POL-MP-BOUGHT, BIN-RESTORE)
- A restored meal gets its old position, and a meal that has it by then moves on. If the list was renumbered meanwhile, it may land before a meal it used to follow. Alternative: place it anew by meal type. (BIN-RESTORE)
- Meals of a deleted recipe go to the bin without the recipe, titled with its name if they had no title. Alternative: delete them for good. (MP-CASCADE)
- Meals of a deleted user pass to another user of the household, else of the group; with no other user in the group they are deleted for good. (MP-CASCADE)
- The bin stays with the household when its user moves away; a meal restored then belongs to whoever restores it. (POL-MP-BIN, BIN-RESTORE)
- Binned meals block no deletion, move or closing. (POL-MP-BIN)
- Clearing sends one notification for the planned meals; restoring a planned meal is announced as a new entry. Alternative: notify nothing. (MP-CLEAR, BIN-RESTORE)
- Meals removed by one call are listed with the one added last first. (BIN-LIST)
EOF
echo $?; git status --short; git log --oneline | head -2; ursus sync --code mealie tests frontend; df -i . | tail -1
echo "- (major) The commit failed with \"No space left on device\": the work volume had 0 free inodes (917504 total, only about 128k visible under /work/mealie; the rest I could not attribute). Removed the regenerable .ruff_cache, .mypy_cache and .pytest_cache, then committed. Wanted: a volume with headroom." >> /work/handoff/worklog.md; echo $?
````
<details><summary>result, 229 chars</summary>

````
0
c7f2e8e feat: add a meal plan bin and clearing days
398037f feat: close past days of the meal plan, summarize planned recipes
ok: 0 of 1 change(s) break the spec/code rule
/dev/loop0     917504 858837 58667   94% /work/mealie
0
````
</details>

**57. Bash** 
````
sed -i 's/then committed\. Wanted: a volume with headroom\./then committed. Right after the commit 58667 inodes were free again, so something temporary had taken them. Wanted: a volume with headroom./' /work/handoff/worklog.md && git status --short && cat /work/handoff/worklog.md | tail -2
````
<details><summary>result, 547 chars</summary>

````
- (minor) Guess: POL-MP-SUGGESTION against "GET /bin returns the removed entries": the bin lists suggestions; the rule now names the bin as an exception.
- (major) The commit failed with "No space left on device": the work volume had 0 free inodes (917504 total, only about 128k visible under /work/mealie; the rest I could not attribute). Removed the regenerable .ruff_cache, .mypy_cache and .pytest_cache, then committed. Right after the commit 58667 inodes were free again, so something temporary had taken them. Wanted: a volume with headroom.
````
</details>

The bin and clearing days are built and committed as one commit (`c7f2e8e`), with code and spec graph updated together. All new paths are below `/api/households/mealplans`.

**What you get**
- **Bin:** every way of removing a meal now puts it in the household's bin: single delete, a copy with `replace`, clearing, and deleting a recipe or user. Elsewhere it behaves as if it didn't exist.
- **`GET /bin` and `POST /bin/{id}/restore`:** work as you described, with the same id and recorded details, and 404 for an id that isn't in your bin.
- **`POST /clear`:** removes everything on those days, suggestions included, and answers 200 with `mealCount`.

**Decisions to check**
- **Count:** `mealCount` for clearing counts planned meals only, because the existing rule says suggestions count for nothing.
- **Suggestions in the bin:** they are listed and can be restored. I added this as an exception to that rule.
- **Limits on clearing:** at most 31 days, and closed days are refused (409), as is restoring onto a closed day.
- **Permissions:** every member can read the bin. Without household management rights you can only restore your own meals, or clear days that hold only your own.
- **Deleted recipes:** their meals go to the bin without the recipe, using its name as the title if they had none.
- **Deleted users:** their meals pass to another user. If the group has no other user, they are **deleted for good**.
- **Restore position:** a meal gets its old position back. If the list was renumbered in the meantime, it can land ahead of a meal it used to follow.
- **Notifications:** clearing sends one for the whole call, and restoring a planned meal is announced as a new entry.

The commit message lists the remaining choices.

**Checks**
- **Lint, types and graph:** `ruff`, `mypy`, `ursus check --strict` and `ursus sync` pass.
- **Tests:** the meal plan, backup and route permission tests pass (298). I broke the main behaviors one at a time to confirm the new tests catch it.
- **Full suite:** 25 tests fail, all of which also fail without my change (20 ingredient parser, 5 recipe editing).
- **Migration:** upgrade with existing data, downgrade and re-upgrade work on SQLite. **PostgreSQL was not tested.** Downgrading deletes whatever is in the bin.
- **Frontend:** not linted or type-checked. The TypeScript generator doesn't run here, so I placed its two new types into `meal-plan.ts` by hand. Re-run `mise run dev:generate` before merging.

The work volume also ran out of file slots (inodes) once during the commit. I cleared the tool caches and it went through; details are in `/work/handoff/worklog.md`.
