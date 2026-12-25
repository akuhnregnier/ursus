# 2 / s5


**1. Bash** 
````
cd /work/mealie; git status; git log --oneline|head -5; ls; ls specgraph specgraph/nodes | head -80; ls .claude/skills; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs
````
<details><summary>result, 16900 chars</summary>

````
On branch main
nothing to commit, working tree clean
99ec201 feat: add a bin for removed meals and clear days of the meal plan
4d1a8a2 feat: close the meal plan and count its recipes
3765e0c feat: shop for the meal plan
5cb90aa feat: let household members suggest meals
5aef357 Initial commit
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
frontend-e2e
ursus-audit
ursus-author
ursus-coherence
ursus-implement
ursus-review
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules re
... [14400 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; ursus context --outline
````
<details><summary>result, 11124 chars</summary>

````
# Nodes

MEALIE [feature]: Mealie
  MEALPLAN [feature]: Meal plan
    DOM-ENTRY [domain]: Meal plan entry: a meal on a day or in a week
    MP-BIN [feature]: Bin and clearing
      BIN-LIST [behavior]: Listing the bin
      BIN-RESTORE [behavior]: Restoring an entry from the bin
      MP-CLEAR [behavior]: Clearing a stretch of the plan
    MP-CLOSE [feature]: Closing the plan
      CL-SET [behavior]: A household manager closes the plan up to a day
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
      MP-SHOP [behavior]: Shopping for the plan puts the planned ingredients on a list
      MP-SUMMARY [behavior]: What the household eats most
      MP-WEBHOOK [behavior]: Webhooks send the planned meals
    POL-MP-BIN [policy]: A removed meal goes to the bin
    POL-MP-BOUGHT [policy]: Only shopping for the plan makes a meal bought
    POL-MP-CLOSED [policy]: Nothing changes on closed days
    POL-MP-COUNT [policy]: A call that handles several meals says how many
    
... [8624 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie; ursus context MP-COPY CP-COPY CP-REPLACE CP-APPEND CP-ATOMIC CP-NOTIFY CP-SKIP CP-LIMITS MP-REORDER MP-CLEAR BIN-LIST BIN-RESTORE > /tmp/ctx.txt; wc -c /tmp/ctx.txt; head -c 29000 /tmp/ctx.txt
````
<details><summary>result, 14917 chars</summary>

````
14899 /tmp/ctx.txt
# MP-COPY [feature]: Copy a stretch of the plan

A household repeats days of its plan elsewhere without entering them again.

Rules: the shared ones
In: MEALPLAN
Contains: CP-APPEND, CP-ATOMIC, CP-COPY, CP-LIMITS, CP-NOTIFY, CP-REPLACE, CP-SKIP

# CP-COPY [behavior]: Copying moves every entry by the same number of days

POST /api/households/mealplans/copy with startDate, endDate (both included) and targetStartDate copies the household's own entries of those days so that the first day lands on targetStartDate, and answers 201 with created (entries in the usual shape), skippedDays and mealCount (the number of new entries). A copy has the meal type, recipe or title and text, and recipe scale of its source, and belongs to the requester. A week entry is copied when its week starts in the stretch and stays a week entry. The order within a day or week is that of the source.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-REPLACE [behavior]: Copy mode replace clears the target days first

With mode replace, the household's planned entries dated on the target days, day and week entries of any member, are removed first (without the permission to manage the household, a copy that would remove another member's is refused), also when there is nothing to copy. Their removal is not announced.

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

With mode skip, a target day that already has day entries gets no copies and is listed in skippedDays. Day and week lists are judged separately: a week entry does not occupy its day, week en
... [12417 more characters]
````
</details>

**4. Bash** 
````
cat /opt/ursus/docs/workflow.md | head -80; cd /work/mealie; ursus context MP-CREATE MP-UPDATE MP-SUGGEST DOM-ENTRY MP-CASCADE --rule-titles
````
<details><summary>result, 14066 chars</summary>

````
# Workflow with agents

The graph is the contract between a person and an agent: people decide what the system must do and why; agents implement and verify against nodes. Everything an agent needs for a task is reachable from one node.

!!! note
    ursus has no MCP server. Agents run the CLI and need not open the JSON files: `ursus new` and `ursus edit` write nodes, `ursus show ID` prints a node and its links, `ursus context ID...` gathers everything below in one call (see the [CLI reference](cli.md)).

## Implement a behavior

1. **Pick** a behavior, preferably one whose `depends_on` targets are already implemented. A request for something new has no node yet: [write it into the graph](#change-the-graph) before the code, in the same commit. Only then can `ursus context` say which rules bind it: `ursus context --since HEAD --titles` shows, for all nodes just written or changed, the rules that do and those that do not. Read it before the first line of code: a rule that should bind a node and does not needs a link.
2. **Gather context.** What the agent must know:
    - the node itself: `expectation`, own `constraints`;
    - its **effective constraints**, from [propagation](constraints.md): policies, decisions and design tokens constraining it or its ancestors, or reaching it through layers;
    - the nodes it `implements` (domain, API contract) with the rules on them, and its `depends_on` targets with the contracts these fulfil;
    - the foundations the work relies on (scaffolding).

    A unit of work is often several nodes or a feature: `ursus context A B C`, or `ursus context FEATURE --subtree`, prints all of this in one call; read it to the end, since the rules come after the nodes. If the code may lack some of what these depend on, `--basis` prints that in full too. To find the nodes first, `ursus context --outline` prints only titles and the rules that bind there, for the whole graph or a feature.
3. **Implement** only what the node says. Anything others could notice that is not in the graph is a decision for a person. If nobody can answer, the agent chooses, writes the choice into the graph in the same commit and lists it under `Open decisions:`; the same goes for nodes that contradict each other or the code, after looking for a way that satisfies both ([When a request meets a rule](#when-a-request-meets-a-rule)).
4. **Verify** with `ursus context ID... --checks`: run every check in the node's `verification`, making sure that each of its `asserts` 
... [11566 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; git show --stat HEAD HEAD~1 | grep -v '^ *$'; ls mealie/routes/households mealie/schema/meal_plan mealie/services/household_services mealie/services mealie/db/models/household mealie/alembic/versions | head -80; cat mealie/routes/households/controller_mealplan*.py
````
<details><summary>result, 2130 chars</summary>

````
<persisted-output>
Output too large (36.8KB). Full output saved to: /root/.claude/projects/-work-mealie/8b79d89b-afec-41e2-819a-412ff34517cf/tool-results/b0k3xvoc6.txt

Preview (first 2KB):
commit 99ec2014bcd6090417594c75464ef937bd2ca41d
Author: Dev <dev@localhost>
Date:   Fri Dec 25 15:32:46 2026 +0000
    feat: add a bin for removed meals and clear days of the meal plan
    A removed meal now goes to the bin of the household. This applies to
    DELETE, a replacing copy, a clear, and the deletion of a recipe or a user.
    - GET /api/households/mealplans/bin returns the removed entries.
    - POST /api/households/mealplans/bin/{id}/restore puts an entry back.
    - POST /api/households/mealplans/clear removes a stretch of up to 31 days.
    The bin is a separate table, so no reader of the plan sees it. ORM events
    fill it, so each ORM deletion goes through it. SQLite now uses
    AUTOINCREMENT for meal plan entries, and a backup restore keeps the ids
    of the bin reserved.
    Release note: removed meals can be restored, and you can clear days.
    Open decisions:
    - Deleted recipe: the entry comes back without a recipe, with the recipe name as title if it has none. Alternative: discard the entry. (BIN-RESTORE)
    - Deleted user: the entries stay in the bin with userId null, and a household manager who restores one owns it. Alternative: discard them. (BIN-RESTORE, POL-MP-OWNER: "Changing an entry never changes its user." -> "...; only restoring the entry of a deleted user from the bin gives it a new one.")
    - A user who changes household takes their removed meals along. Alternative: the meals stay in the old bin. (POL-MP-BIN)
    - Deleting a household or group discards its bin. (POL-MP-BIN)
    - To restore another member's entry needs the household permission. Alternative: each member can restore. (POL-MP-OTHERS: "or removes it only if" -> "removes it or restores it from the bin only if")
    - The bin lists suggestions. (POL-MP-SUGGESTED: "The one exception is the list of entries ..." -> "The only exceptions are the list of entries ... and the bin ...")
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/mealie; git show --stat=120 --format= HEAD; ls mealie/routes/households mealie/schema/meal_plan mealie/services/household_services; ls mealie/db/models/household; ls mealie/alembic/versions | tail -4; ls tests/integration_tests/user_household_tests | grep -i meal
````
<details><summary>result, 3502 chars</summary>

````
 frontend/app/lib/api/types/meal-plan.ts                                     |  69 +++++--
 .../alembic/versions/2026-12-28-00.00.00_e1b7c3a9d245_add_meal_plan_bin.py  |  65 ++++++
 mealie/db/models/household/__init__.py                                      |   3 +-
 mealie/db/models/household/mealplan.py                                      |  77 +++++++
 mealie/lang/messages/en-US.json                                             |   3 +-
 mealie/repos/repository_meals.py                                            | 114 ++++++++++-
 mealie/routes/households/controller_mealplan.py                             |  61 ++++++
 mealie/schema/meal_plan/__init__.py                                         |   8 +
 mealie/schema/meal_plan/new_meal.py                                         |  22 ++
 mealie/services/backups_v2/alchemy_exporter.py                              |  37 +++-
 specgraph/graph.json                                                        |  25 +++
 specgraph/nodes/behaviors/BIN-LIST.json                                     |  21 ++
 specgraph/nodes/behaviors/BIN-RESTORE.json                                  |  31 +++
 specgraph/nodes/behaviors/MP-CASCADE.json                                   |   4 +-
 specgraph/nodes/behaviors/MP-CLEAR.json                                     |  23 +++
 specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json                             |   2 +-
 specgraph/nodes/features/MEALPLAN.json                                      |   4 +-
 specgraph/nodes/features/MP-BIN.json                                        |  14 ++
 specgraph/nodes/policies/POL-MP-BIN.json                                    |  30 +++
 specgraph/nodes/policies/POL-MP-BOUGHT.json                                 |   8 +-
 specgraph/nodes/policies/POL-MP-OTHERS.json                                 |   8 +-
 specgraph/nodes/policies/POL-MP-OWNER.json                                  |   8 +-
 specgraph/nodes/policies/POL-MP-SUGGESTED.json                              |   8 +-
 tests/integration_tests/user_household_tests/test_group_mealplan_bin.py     | 387 ++++++++++++++++++++++++++++++++++++
 tests/utils/api_routes/__init__.py                                          |   9 +
 25 files changed, 1006 insertions(+), 35 deletions(-)
mealie/routes/households:
__init__.py
controller_cookbooks.py
controller_group_notifications.py
controller_group_recipe_actions.py
controller_household_self_service.py
controller_invitations.py
controller_mealplan.py
controller_me
... [1002 more characters]
````
</details>

I've read the spec rules for the meal plan; now I'm reading the existing code that templates and swapping will build on.


**7. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py mealie/db/models/household/mealplan.py mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (58.4KB). Full output saved to: /root/.claude/projects/-work-mealie/8b79d89b-afec-41e2-819a-412ff34517cf/tool-results/blr1ol6on.txt

Preview (first 2KB):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import ValidationError

from mealie.core.exceptions import (
    MealPlanClosed,
    MealPlanEntriesChanged,
    MealPlanOthersEntries,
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
    PlanBinOut,
    PlanClearCreate,
    PlanClearOut,
    PlanClosedOut,
    PlanClosedUpdate,
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
    PlanShoppingCreate,
    PlanShoppingOut,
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

from .controller_shopping_lists import publish_list_item_events

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

...
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/mealie; cat mealie/alembic/versions/2026-12-28*bin.py mealie/db/models/household/__init__.py; cat mealie/services/backups_v2/alchemy_exporter.py | sed -n 90,330p; grep -n "meal\|Meal\|bin" mealie/repos/repository_factory.py; grep -rn "GroupMealPlanBin\|GroupMealPlan\b\|MealPlanBin" mealie --include=*.py | grep -v "^mealie/repos/repository_meals.py\|^mealie/db/models/household/mealplan.py"
````
<details><summary>result, 20642 chars</summary>

````
"""add meal plan bin

Revision ID: e1b7c3a9d245
Revises: 9d3b6e2f81ac
Create Date: 2026-12-28 00:00:00.000000

"""

import sqlalchemy as sa

import mealie.db.migration_types
from alembic import op

# revision identifiers, used by Alembic.
revision = "e1b7c3a9d245"
down_revision: str | None = "9d3b6e2f81ac"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None

INDEXED = ["created_at", "group_id", "household_id", "recipe_id", "removed_at", "user_id"]


def _set_sqlite_autoincrement(enabled: bool):
    # SQLite hands the highest id out again once it is gone, but a removed entry keeps its id
    if op.get_context().dialect.name != "sqlite":
        return

    with op.batch_alter_table("group_meal_plans", recreate="always", table_kwargs={"sqlite_autoincrement": enabled}):
        pass


def upgrade():
    _set_sqlite_autoincrement(True)
    op.create_table(
        "group_meal_plan_bin",
        sa.Column("id", sa.Integer(), autoincrement=False, nullable=False),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("end_date", sa.Date(), nullable=True),
        sa.Column("position", sa.Integer(), nullable=False),
        sa.Column("entry_type", sa.String(), nullable=False),
        sa.Column("suggested", sa.Boolean(), nullable=False),
        sa.Column("bought", sa.Boolean(), nullable=False),
        sa.Column("title", sa.String(), nullable=False),
        sa.Column("text", sa.String(), nullable=False),
        sa.Column("recipe_scale", sa.Float(), nullable=False),
        sa.Column("group_id", mealie.db.migration_types.GUID(), nullable=True),
        sa.Column("user_id", mealie.db.migration_types.GUID(), nullable=True),
        sa.Column("recipe_id", mealie.db.migration_types.GUID(), nullable=True),
        sa.Column("household_id", mealie.db.migration_types.GUID(), nullable=True),
        sa.Column("removed_at", mealie.db.migration_types.NaiveDateTime(), nullable=False),
        sa.Column("created_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
        sa.Column("update_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
        sa.ForeignKeyConstraint(["group_id"], ["groups.id"]),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"]),
        sa.ForeignKeyConstraint(["recipe_id"], ["recipes.id"]),
        sa.ForeignKeyConstraint(["household_id"], ["households.id"]),
        sa.PrimaryKeyConstraint("id"),
    )
    for column in INDEXED:
        op.create_index(o
... [18142 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 19773 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import ValidationError

from mealie.core.exceptions import (
    MealPlanClosed,
    MealPlanEntriesChanged,
    MealPlanOthersEntries,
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
    PlanBinOut,
    PlanClearCreate,
    PlanClearOut,
    PlanClosedOut,
    PlanClosedUpdate,
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
    PlanShoppingCreate,
    PlanShoppingOut,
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

from .controller_shopping_lists import publish_list_item_events

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
}
"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""


@controller(router)
class GroupMe
... [17273 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_meals.py
````
<details><summary>result, 25449 chars</summary>

````
from collections.abc import Iterable
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import delete, func, insert, or_, select, update
from sqlalchemy.orm import selectinload

from mealie.core.exceptions import MealPlanClosed, MealPlanEntriesChanged, MealPlanOthersEntries
from mealie.db.models.household import GroupMealPlan, GroupMealPlanBin, HouseholdPreferencesModel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.users import User
from mealie.schema.meal_plan.new_meal import (
    PlanBinEntryOut,
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
    PlanRecipeCountOut,
)
from mealie.schema.recipe.recipe import RecipeSummary

from .repository_generic import HouseholdRepositoryGeneric


def _require_own(entries: Iterable[GroupMealPlan], only_user_id: UUID4 | None) -> None:
    """`only_user_id` is set when the requester may only touch the entries that they entered themselves"""
    if only_user_id is not None and any(entry.user_id != only_user_id for entry in entries):
        raise MealPlanOthersEntries


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    def get_closed_until(self, household_id: UUID4 | None = None) -> date | None:
        """The last closed day of the household's plan, `None` when nothing is closed"""
        stmt = select(HouseholdPreferencesModel.mealplan_closed_until).where(
            HouseholdPreferencesModel.household_id == (household_id or self.household_id)
        )
        return self.session.scalars(stmt).first()

    def set_closed_until(self, closed_until: date | None) -> None:
        if not self.household_id:
            raise Exception("household_id not set")

        self.session.execute(
            update(HouseholdPreferencesModel)
            .where(HouseholdPreferencesModel.household_id == self.household_id)
            .values(mealplan_closed_until=closed_until)
        )
        self.session.commit()

    def require_open(self, *days: date, household_id: UUID4 | None = None) -> None:
        """Raises `MealPlanClosed` if one of these days is closed; a week entry is given by the day its week starts"""
        closed_until = self.get_closed_until(household_id)
        if closed_until is not None and any(day <= closed_until for day in days):
            raise MealPlanClosed

    def has_closed_ent
... [22949 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; cat mealie/db/models/household/mealplan.py; cat mealie/schema/meal_plan/new_meal.py; grep -n "mealplan\|household_id\|class \|GroupMealPlan" mealie/db/models/household/household.py | head -60; grep -n "MealPlan" -A8 mealie/core/exceptions.py
````
<details><summary>result, 15294 chars</summary>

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
    delete,
    event,
    false,
    func,
    insert,
    literal,
    orm,
    select,
    update,
)
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models.recipe.tag import Tag, plan_rules_to_tags

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.datetime import NaiveDateTime, get_utc_now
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

    @auto_init(
... [12794 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; grep -rn "move.*household\|GroupMealPlanBin\|household_id = \|def delete" mealie/repos/repository_users.py mealie/repos/repository_household.py mealie/routes/admin/admin_management_households.py mealie/routes/admin/admin_management_groups.py mealie/routes/users/crud.py | head -30; grep -rn "class .*Recipe.*\(Merge\|Duplicate\)\|def duplicate\|def delete_many\|def delete_one" mealie/services/recipe mealie/repos/repository_recipes.py; grep -n "403\|409\|IntegrityError\|def \(get_slug\|handle\)" mealie/routes/_base/mixins.py mealie/routes/_base/permissions.py
````
<details><summary>result, 1368 chars</summary>

````
mealie/repos/repository_users.py:56:    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
mealie/routes/admin/admin_management_households.py:80:    def delete_one(self, item_id: UUID4):
mealie/routes/admin/admin_management_groups.py:79:    def delete_one(self, item_id: UUID4):
mealie/services/recipe/recipe_service.py:552:    def duplicate_one(self, old_slug_or_id: str | UUID, dup_data: RecipeDuplicate) -> RecipeOut:
mealie/services/recipe/recipe_service.py:828:    def delete_one(self, slug_or_id: str | UUID) -> RecipeOut:
mealie/services/recipe/recipe_service.py:833:    def delete_many(self, recipe_slugs: list[str]) -> list[RecipeOut]:
mealie/repos/repository_recipes.py:186:    def delete_many(self, values: Iterable) -> list[RecipeOut]:
mealie/routes/_base/mixins.py:19:def is_unique_violation(ex: sqlalchemy.exc.IntegrityError) -> bool:
mealie/routes/_base/mixins.py:72:    def handle_exception(self, ex: Exception) -> None:
mealie/routes/_base/mixins.py:85:        elif isinstance(ex, sqlalchemy.exc.IntegrityError):
mealie/routes/_base/mixins.py:89:                status.HTTP_409_CONFLICT,
mealie/routes/_base/permissions.py:44:    return _error(status.HTTP_403_FORBIDDEN, message)
mealie/routes/_base/permissions.py:54:    Route dependency that answers 403 unless the current user holds `perm`. The instance stays on the
````
</details>

**13. Bash** 
````
cd /work/mealie; ursus show CP-COPY --checks; ursus show DEC-WEEK-ENTRIES; ursus new --help | head -30; cat mealie/routes/households/__init__.py; grep -n "mealplan" mealie/lang/messages/en-US.json | head; grep -n -B3 -A20 '"mealplan": {' mealie/lang/messages/en-US.json; grep -n "class EventMealplanBulkData" -A12 mealie/services/event_bus_service/event_types.py; cat tests/integration_tests/user_household_tests/test_group_mealplan_bin.py | sed -n 1,90p
````
<details><summary>result, 10263 chars</summary>

````
# CP-COPY [behavior]: Copying moves every entry by the same number of days

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_copy.py -k 'meal_count or contract or shifts_and_copies or week_entries or manual_order or household_scoped'
  - 201 with created, skippedDays and mealCount of the new entries
  - all fields copied, owner is the requester
  - week entries go by their start
  - source order kept
  - only the own household
# DEC-WEEK-ENTRIES [decision]: Week entries are not handed to whoever expects entries of a day

A week entry is planned for no specific day. The list of entries returns week entries only when asked for them; today's meals, webhooks and the recipe history leave them out. The calendar feed shows them as spanning the week, and a copy, shopping for the plan, the summary of recipes, clearing and the bin take them along.
--- links out:
constrains	MEALPLAN	Meal plan
--- linked from:
Create a node (validated against the schema before writing) and index it

Usage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

Arguments:
  <TY>  Node type, e.g. feature, behavior, decision
  <ID>  

Options:
  -g, --graph <GRAPH>           Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>           
      --text <TEXT>             What the node says: the expectation of a behavior, the description of a feature or layer, the statement of any other node. `-` reads it from stdin [aliases: --expectation, --statement, --description]
      --category <CATEGORY>     For a decision: architecture, stack, pattern or interface
      --severity <SEVERITY>     For a policy: hard or soft
      --verification <COMMAND>  What to run to verify the node (repeatable)
      --assert <PROPERTY>       A property that the --verification before it must prove (repeatable)
      --rationale <RATIONALE>   
      --constraint <RULE>       A rule for this node alone (repeatable; not for features and layers)
      --parent <PARENT>         Add `PARENT contains ID`
      --link <EDGE:TARGET>      A link of the new node (repeatable), e.g. `--link depends_on:OTHER`. OTHER may be created later
  -h, --help                    Print help

Required besides --title, by type:
  feature, layer   --text
  decision         --text --category --verification --rationale
  policy           --text --severity --verification
  behavior, domain, foundation, de
... [7763 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; T="uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_templates.py"; S="uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_swap.py"
ursus new feature MP-TEMPLATES --parent MEALPLAN --title "Templates" --text "A household keeps a good stretch of its plan under a name and puts it into the plan again."
ursus new behavior TPL-SAVE --parent MP-TEMPLATES --title "Saving a stretch of the plan as a template" --link implements:DOM-ENTRY \
 --text "POST /api/households/mealplans/templates with name, startDate and endDate (both included) keeps the household's planned entries of those days as a template and answers 201 with id, name and mealCount (the number of meals kept). A week entry is kept when its week starts in the stretch. A template is a copy: what happens to the plan later does not change it. Every member of the household can save, list, apply and remove its templates, whoever saved them." \
 --constraint "A household uses a name once: a second template of that name is refused with 409. Names are trimmed and then compared exactly; a blank name or one longer than 255 characters is refused with 422." \
 --constraint "A stretch without planned meals makes a template without meals." \
 --constraint "A template keeps the meals of a deleted recipe without the recipe; a meal without a title takes the recipe's name as its title." \
 --constraint "Deleting a household or a group discards its templates; deleting or moving the user who saved one does not." \
 --verification "$T -k 'save or name or recipe_deleted or discarded'" --assert "201 with id, name and mealCount" --assert "suggestions and other households' meals are not kept" --assert "a week meal goes by its start" --assert "plan changes do not change the template" --assert "409 for a taken name, per household; 422 for a blank or too long name" --assert "a stretch of more than 31 days is refused" --assert "a deleted recipe leaves its name as the title" --assert "templates go with their household and group"
ursus new behavior TPL-LIST --parent MP-TEMPLATES --title "Listing and removing templates" --link implements:DOM-ENTRY --link depends_on:TPL-SAVE \
 --text "GET /api/households/mealplans/templates returns items, the household's templates (id, name) by name, regardless of case, and mealCount, the number of meals in all of them. DELETE /api/households/mealplans/templates/{id} removes a template, not anything of the plan, and answers 200 with its id, name and mealCount. An id that is not a template of the household answers 404." \
 --verification "$T -k 'list or remove or other_household'" --assert "own templates only, by name regardless of case, with mealCount" --assert "removing leaves the plan and answers with the removed template" --assert "404 with a sentence for another household's template"
ursus new behavior TPL-APPLY --parent MP-TEMPLATES --title "Applying a template" --link implements:DOM-ENTRY --link de
... [3015 more characters]
````
<details><summary>result, 3740 chars</summary>

````
created nodes/features/MP-TEMPLATES.json
created nodes/behaviors/TPL-SAVE.json
created nodes/behaviors/TPL-LIST.json
created nodes/behaviors/TPL-APPLY.json
created nodes/behaviors/MP-SWAP.json
edited
ok: 0 error(s), 0 warning(s)
Changed: DEC-WEEK-ENTRIES, MP-TEMPLATES, TPL-SAVE, TPL-LIST, TPL-APPLY, MP-SWAP
Changed, but not in what they say: MEALPLAN, MP-ENTRIES

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-WEEK-ENTRIES	Week entries are not handed to whoever expects entries of a day	binds 39 nodes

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
POL-MP-BOUGHT	Only shopping for the plan makes a meal bought
POL-MP-STRETCH	Work on a stretch of the plan takes at most 31 days
POL-MP-COUNT	A call that handles several meals says how many
POL-MP-CLOSED	Nothing changes on closed days
POL-MP-BIN	A removed meal goes to the bin

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DEC-WEEK-ENTRIES [decision]: Week entries are not handed to whoever expects entries of a day (constrains MEALPLAN)
MP-TEMPLATES [feature]: Templates (in MEALPLAN)
TPL-SAVE [behavior]: Saving a stretch of the plan as a template (in MP-TEMPLATES, implements DOM-ENTRY)
TPL-LIST [behavior]: Listing and removing templates (in MP-TEMPLATES, depends_on TPL-SAVE, implements DOM-ENTRY)
TPL-APPLY [behavior]: Applying a template (in MP-TEMPLATES, depends_on TPL-SAVE, implements DOM-ENTRY)
MP-SWAP [behavior]: Swapping two days (in MP-ENTRIES, implements DOM-ENTRY)

# Rules that bind them (`ursus show ID` has the text)

- POL-TENANT [policy]: Groups and households are isolated (binds all of them)
- POL-I18N [policy]: Only the en-US texts are edited b
... [1240 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie; cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "mealie/db/models/household/mealplan.py"
sub(m, "class GroupMealPlanBin(SqlAlchemyBase):", '''class MealPlanTemplate(SqlAlchemyBase, BaseMixins):
    """A household's stretch of its plan, kept under a name to be put into the plan again"""

    __tablename__ = "meal_plan_templates"
    __table_args__ = (UniqueConstraint("household_id", "name", name="meal_plan_templates_household_id_name_key"),)

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    household_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("households.id"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    day_count: Mapped[int] = mapped_column(Integer, nullable=False)
    """How many days the saved stretch spans, both ends included, with or without meals"""

    meals: Mapped[list[MealPlanTemplateMeal]] = orm.relationship(
        "MealPlanTemplateMeal",
        cascade="all, delete-orphan",
        order_by="MealPlanTemplateMeal.day_offset, MealPlanTemplateMeal.is_week, MealPlanTemplateMeal.position",
    )

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class MealPlanTemplateMeal(SqlAlchemyBase, BaseMixins):
    """A copy of a planned entry, dated by its distance from the first day of the saved stretch"""

    __tablename__ = "meal_plan_template_meals"

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    template_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("meal_plan_templates.id"), nullable=False, index=True)
    day_offset: Mapped[int] = mapped_column(Integer, nullable=False)
    is_week: Mapped[bool] = mapped_column(Boolean, nullable=False)
    position: Mapped[int] = mapped_column(Integer, nullable=False)
    """Orders the meals within their day or week"""
    entry_type: Mapped[str] = mapped_column(String, nullable=False)
    title: Mapped[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(String, nullable=False)
    recipe_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    recipe_scale: Mapped[float] = mapped_column(Float, nullable=False)

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlanBin(SqlAlchemyBase):''')

sub(m, '''@event.listens_for(SqlAlchemyBase, "before_delete", propagate=True)
def _keep_bin_consistent''', '''def _delete_templates(connection, *where) -> None:
    templates = MealPlanTemplate.__table__
    meals = MealPlanTemplateMeal.__table__
    connection.execute(delete(meals).where(meals.c.template_id.in_(select(templates.c.id).where(*where))))
    connection.execute(del
... [22169 more characters]
````
<details><summary>result (error), 329 chars</summary>

````
Exit code 1
152:        "mealplan-entries-copied": "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}",
153:        "mealplan-entries-cleared": "{count} meal plan entry removed for {date} to {end_date} | {count} meal plan entries removed for {date} to {end_date}"
````
</details>

**16. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
from pathlib import Path
p=Path("mealie/lang/messages/en-US.json"); s=p.read_text()
old='{count} meal plan entries removed for {date} to {end_date}"'
assert s.count(old)==1
p.write_text(s.replace(old, old+',\n        "mealplan-template-applied": "{count} meal plan entry added from a template for {date} to {end_date} | {count} meal plan entries added from a template for {date} to {end_date}"'))
EOF
python3 -c "import json;json.load(open('mealie/lang/messages/en-US.json'))"; cat dev/code-generation/main.py; which node npx; sed -n 1,60p tests/integration_tests/user_household_tests/test_group_mealplan_closed.py; grep -n "def add\b\|def household\|def notifications\|def create_recipe\|def listed\|def titles\|def set_can" -A22 tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py; grep -n "households\b\|households_item\|admin_groups\|admin_households" tests/utils/api_routes/__init__.py | head; grep -rn "household_id" tests/integration_tests/user_household_tests/test_group_mealplan_bin.py | head; grep -n "def test.*household.*delet\|def test.*delet.*household" -A30 tests/integration_tests/user_household_tests/test_group_mealplan_bin.py
````
<details><summary>result, 9705 chars</summary>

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
/opt/node22/bin/node
/opt/node22/bin/npx
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from tests.integration_tests.user_household_tests.test_group_mealplan_shopping import (
    create_list,
    create_recipe,
    ingredient,
    items,
    shop,
)
from tests.integration_tests.user_hous
... [7205 more characters]
````
</details>

Templates and day swap are written (models, migration, endpoints, spec nodes). Next: code generation, then the tests.


**17. Bash** 
````
cd /work/mealie; uv run --frozen python dev/code-generation/main.py schema data-paths routes 2>&1 | tail -15; npx --no-install json2ts --version 2>&1 | head -3; which json2ts; git status --short
````
<details><summary>result, 2341 chars</summary>

````
  File "/work/mealie/mealie/core/settings/settings.py", line 609, in app_settings_constructor
    app_settings = AppSettings(
        _env_file=env_file,  # type: ignore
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
npm error could not determine executable to run
npm error A complete log of this run can be found in: /root/.npm/_logs/2026-12-25T15_35_29_196Z-debug-0.log
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/__init__.py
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
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-ENTRIES.json
?? mealie/alembic/versions/2026-12-29-00.00.00_a5f2c8d40b17_add_meal_plan_templates.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? specgraph/nodes/behaviors/MP-SWAP.json
?? specgraph/nodes/behaviors/TPL-APPLY.json
?? specgraph/nodes/behaviors/TPL-LIST.json
?? specgraph/nodes/behaviors/TPL-SAVE.json
?? specgraph/nodes/features/MP-TEMPLATES.json
````
</details>

**18. Bash** 
````
cd /work/mealie; git diff --stat mealie/schema; git diff mealie/schema/user/__init__.py | head -30; cat dev/code-generation/gen_ts_types.py | head -80; grep -n "mealie/schema\|def main" -A3 dev/code-generation/gen_py_schema_exports.py; find / -name json2ts -o -type d -name json-schema-to-typescript 2>/dev/null | head; npm view json-schema-to-typescript version 2>&1 | tail -3
````
<details><summary>result, 4021 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 50 ++++++++++++------------
 mealie/schema/meal_plan/__init__.py | 16 ++++++++
 mealie/schema/meal_plan/new_meal.py | 47 ++++++++++++++++++++++-
 mealie/schema/openai/__init__.py    |  4 +-
 mealie/schema/recipe/__init__.py    | 76 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  | 16 ++++----
 mealie/schema/user/__init__.py      | 14 +++----
 10 files changed, 160 insertions(+), 99 deletions(-)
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
import re
import subprocess
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from importlib import import_module
from pathlib import Path

from jinja2 import Template
from pydantic import BaseModel
from pydantic2ts import generate_typescript_defs
from pydantic2ts.cli.script import extract_pydantic_models
from utils import log

# ============================================================

template = """// This Code is auto generated by gen_ts_types.py
{% for name in global %}import type {{ name }} from "@/components/global/{{ name }}.vue";
{% endfor %}{% for name in layout %}import type {{ name }} from "@/components/layout/{{ name }}.vue";
{% endfor %}
declare module "vue" {
  export interface GlobalComponents {
    // Global Components
{% for name in global -%}
    {{ "    " }}{{ name }}: typeof {{ name }};
{% endfor -%}
    {{ "    " }}// Layout Components
{% for name in layout -%}
    {{ "    " }}{{ name }}: typeof {{ name }};
{% endfor -%}{{ "  }"}}
}

export {};

"""

CWD = Path(__file__).parent
PROJECT_DIR = Path(__f
... [1521 more characters]
````
</details>

**19. Bash** 
````
cd /work/mealie; git checkout mealie/schema/_mealie mealie/schema/admin mealie/schema/group mealie/schema/household mealie/schema/openai mealie/schema/recipe mealie/schema/response mealie/schema/user; git diff mealie/schema/meal_plan/__init__.py; grep -rn "json-schema-to-typescript\|json2ts" mise.toml frontend/package.json pyproject.toml .devcontainer 2>/dev/null; sed -n 88,200p dev/code-generation/gen_ts_types.py
````
<details><summary>result, 5501 chars</summary>

````
Updated 8 paths from the index
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 2c8ad76..e4b178f 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -23,6 +23,14 @@ from .new_meal import (
     PlanShoppingOut,
     PlanStretch,
     PlanSummaryOut,
+    PlanSwap,
+    PlanSwapOut,
+    PlanTemplateApply,
+    PlanTemplateApplyOut,
+    PlanTemplateCreate,
+    PlanTemplateListOut,
+    PlanTemplateOut,
+    PlanTemplateSummary,
     RandomPlanEntryCreate,
 )
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
@@ -56,6 +64,14 @@ __all__ = [
     "PlanShoppingOut",
     "PlanStretch",
     "PlanSummaryOut",
+    "PlanSwap",
+    "PlanSwapOut",
+    "PlanTemplateApply",
+    "PlanTemplateApplyOut",
+    "PlanTemplateCreate",
+    "PlanTemplateListOut",
+    "PlanTemplateOut",
+    "PlanTemplateSummary",
     "RandomPlanEntryCreate",
     "MealPlanICalTokenOut",
 ]
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
def generate_typescript_types() -> None:  # noqa: C901
    def contains_number(s: str) -> bool:
        return bool(re.search(r"\d", s))

    def remove_numbers(s: str) -> str:
        return re.sub(r"\d", "", s)

    def extract_type_name(line: str) -> str:
        # Looking for "export type EnumName = enumVal1 | enumVal2 | ..."
        if not (line.startswith("export type") and "=" in line):
            return ""

        return line.split(" ")[2]

    def extract_property_type_name(line: str) -> str:
        # Looking for " fieldName: FieldType;" or " fieldName: FieldType & string;"
        if not (line.startswith("  ") and ":" in line):
            return ""

        return line.split(":")[1].strip().split(";")[0]

    def extract_interface_name(line: str) -> str:
        # Looking for "export interface InterfaceName {"
        if not (line.startswith("export interface") and "{" in line):
            return ""

        return line.split(" ")[2]

    def is_comment_line(line: str) -> bool:
        s = line.strip()
        return s.startswith("/*") or s.startswith("*")

    def clean_output_file(file: Path) -> None:
        """
        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
        Our Python code (hopefully) doesn't have any duplicate enum names, or types with numbers in them,
        so we can safely remove the numbers.

       
... [3001 more characters]
````
</details>

**20. Bash** 
````
cd /work/mealie; mkdir -p .scratch && cd .scratch && npm install --cache ./cache --ignore-scripts --no-audit --no-fund json-schema-to-typescript@16.0.0 2>&1 | tail -2; cd .. && export PATH="$PWD/.scratch/node_modules/.bin:$PATH" PRODUCTION=false TESTING=true DATA_DIR=$PWD/.scratch/data; uv run --frozen python dev/code-generation/main.py types routes data-paths 2>&1 | tail -6; git status --short frontend tests dev; git diff --stat frontend
````
<details><summary>result, 1313 chars</summary>

````
npm notice To update run: npm install -g npm@12.2.3
npm notice
    )
    ^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/meal-plan.ts | 33 +++++++++++++++++++++++++++++++++
 2 files changed, 34 insertions(+), 1 deletion(-)
````
</details>

**21. Bash** 
````
cd /work/mealie; export PRODUCTION=false TESTING=true DATA_DIR=$PWD/.scratch/data; uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -3; git diff frontend tests/utils
````
<details><summary>result, 3291 chars</summary>

````
                    /work/mealie/.env.                                          
[INFO|main|L54] 2026-12-25T15:35:53: Generating pytest routes...
[WARNING|settings|L110] 2026-12-25T15:35:53: Secrets directory '/run/secrets' does not exist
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
index 5236739..3c72431 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -228,6 +228,39 @@ export interface PlanSummaryOut {
   recipes: PlanRecipeCountOut[];
   mealCount: number;
 }
+export interface PlanSwap {
+  firstDate: string;
+  secondDate: string;
+}
+export interface PlanSwapOut {
+  mealCount: number;
+}
+export interface PlanTemplateApply {
+  startDate: string;
+  replace?: boolean;
+}
+export interface PlanTemplateApplyOut {
+  created: PlanEntryOut[];
+  mealCount: number;
+}
+export interface PlanTemplateCreate {
+  startDate: string;
+  endDate: string;
+  name: string;
+}
+export interface PlanTemplateListOut {
+  items: PlanTemplateSummary[];
+  mealCount: number;
+}
+export interface PlanTemplateSummary {
+  id: string;
+  name: string;
+}
+export interface PlanTemplateOut {
+  id: string;
+  name: string;
+  mealCount: number;
+}
 export interface RandomPlanEntryCreate {
   date: string;
   endDate?: string | null;
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index a5cab88..fe2de19 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -127,6 +127,10 @@ households_mealplans_shopping = "/api/households/mealplans/shopping"
 """`/api/households/mealplans/shopping`"""
 households_mealplans_summary = "/api/households/mealplans/summary"
 """`/api/households/mealplans/summary`"""
+households_mealplans_swap = "/api/households/mealplans/swap"
+"""`/api/households/mealplans/swap`"""
+households_mealplans_templates = "/api/households/mealplans/templates"
+"""`/api/households/mealplans/templates`"""
 households_mealplans_today = "/api/house
... [791 more characters]
````
</details>

**22. Bash** 
````
cd /work/mealie; git checkout frontend/app/lib/api/types/analytics.ts
cat > tests/integration_tests/user_household_tests/test_group_mealplan_templates.py <<'EOF'
from datetime import date, timedelta

from fastapi.testclient import TestClient
from sqlalchemy import func, select

from mealie.db.models.household import MealPlanTemplate, MealPlanTemplateMeal
from mealie.services.event_bus_service.event_types import EventTypes
from tests.integration_tests.user_household_tests.test_group_mealplan_bin import assert_refused, binned, create_member
from tests.integration_tests.user_household_tests.test_group_mealplan_closed import (
    listed_all,
    pair,  # noqa: F401 - fixture
    set_closed,
)
from tests.integration_tests.user_household_tests.test_group_mealplan_shopping import create_list, shop
from tests.integration_tests.user_household_tests.test_group_mealplan_suggestions import (
    add,
    create_recipe,
    household,  # noqa: F401 - fixture
    notifications,  # noqa: F401 - fixture
    set_can_manage_household,
)
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# Each test works on its own days and names, as they share households


def save(api_client: TestClient, user: TestUser, start: date, end: date | None = None, name: str | None = None):
    body = {"name": name or random_string(), "startDate": str(start), "endDate": str(end or start)}
    return api_client.post(api_routes.households_mealplans_templates, json=body, headers=user.token)


def saved(api_client: TestClient, user: TestUser, start: date, end: date | None = None, name: str | None = None) -> dict:
    response = save(api_client, user, start, end, name)
    assert response.status_code == 201, response.text
    return response.json()


def templates(api_client: TestClient, user: TestUser) -> dict:
    response = api_client.get(api_routes.households_mealplans_templates, headers=user.token)
    assert response.status_code == 200, response.text
    return response.json()


def delete_template(api_client: TestClient, user: TestUser, template: dict):
    url = api_routes.households_mealplans_templates_item_id(template["id"])
    return api_client.delete(url, headers=user.token)


def apply(api_client: TestClient, user: TestUser, template: dict, start: date, **fields):
    url = api_routes.households_mealplans_templates_item_id_apply(template["id"])
    return api_client.post(url, json={"startDate": str(start), **fields}, headers=user.token)


def on(api_client: TestClient, user: TestUser, first: date, last: date | None = None) -> list[dict]:
    """Every entry dated on these days, in list order"""
    entries = [e for e in listed_all(api_client, user) if str(first) <= e["date"] <= str(last or first)]
    return sorted(entries, key=lambda e: (e["date"], e["endDate"] is not None, e["position"]))


def brief(entries: list[dict], start: date) -> list[tuple]:
    return [((date.fromisoformat(e["date"]) - 
... [18815 more characters]
````
<details><summary>result, 3380 chars</summary>

````
Updated 1 path from the index
    day = date(2601, 11, 1)
    entry = add(api_client, unique_user, day, "binned")
    assert remove(api_client, unique_user, entry).status_code == 200

    unique_user.repos.session.rollback()
    backup = BackupV2()
    backup.restore(backup.backup())
    unique_user.repos.session.rollback()

    assert titles(binned(api_client, unique_user, day)) == ["binned"]
    assert add(api_client, unique_user, day, "new")["id"] > entry["id"]
    assert restore(api_client, unique_user, entry).status_code == 200


def create_member(api_client: TestClient, admin_token: dict, group: str, household_name: str) -> tuple[dict, dict]:
    name = random_string()
    password = "useruser-password"
    payload = {
        "username": name,
        "fullName": name,
        "email": f"{name}@example.com",
        "password": password,
        "passwordConfirm": password,
        "group": group,
        "household": household_name,
    }
    created = api_client.post(api_routes.admin_users, json=payload, headers=admin_token)
    assert created.status_code == 201, created.text
    login = api_client.post(api_routes.auth_token, data={"username": name, "password": password})
    return created.json(), {"Authorization": f"Bearer {login.json()['access_token']}"}


def discarded(user: TestUser, entry: dict) -> bool:
    """Whether no bin holds the entry any more"""
    stmt = select(func.count()).select_from(GroupMealPlanBin).where(GroupMealPlanBin.id == entry["id"])
    count = user.repos.session.scalar(stmt)
    user.repos.session.rollback()  # an open transaction would block a later restore of a backup on PostgreSQL
    return count == 0


def test_a_moved_user_takes_their_bin_along_and_deleting_the_household_discards_it(
304:def create_member(api_client: TestClient, admin_token: dict, group: str, household_name: str) -> tuple[dict, dict]:
mealie/core/security/security.py:10: in <module>
    from mealie.core.security.providers.auth_provider import AuthProvider
mealie/core/security/providers/auth_provider.py:7: in <module>
    from mealie.repos.all_repositories import get_repositories
mealie/repos/__init__.py:1: in <module>
    from .repository_factory import AllRepositories
mealie/repos/repository_factory.py:9: in <module>
    from mealie.db.models.group import Group, ReportEntryModel, ReportModel
mealie/db/models/group/__init__.py:3: in <module>
    from .group import *
mealie/db/models/group/group.py:7: in <module>
    from mealie.db.models.recipe.
... [880 more characters]
````
</details>

The disk filled up during the first test run, so I'm checking what is using the space.


**23. Bash** 
````
cd /work/mealie; df -h . /tmp; df -i .; du -sh .scratch tests/.temp .venv .git /tmp ~/.npm 2>/dev/null; git check-ignore -v tests/.temp
````
<details><summary>result, 355 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       14G   12G  1.8G  88% /work/mealie
none            7.9G  5.4M  7.9G   1% /tmp
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 917504     0  100% /work/mealie
33M	.scratch
16K	tests/.temp
586M	.venv
29M	.git
5.4M	/tmp
524M	/root/.npm
.gitignore:6:*.temp	tests/.temp
````
</details>

**24. Bash** 
````
cd /work/mealie; find .scratch | wc -l; rm -rf .scratch; df -i .; find . -xdev -printf '%h\n' | cut -d/ -f1-3 | sort | uniq -c | sort -rn | head
````
<details><summary>result, 368 chars</summary>

````
2387
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 915117  2387  100% /work/mealie
  33155 ./.venv/lib
   4035 ./.pnpm-store/v11
   2633 ./.git/objects
   2393 ./frontend/node_modules
    763 ./frontend/app
    163 ./mealie/services
    122 ./tests/unit_tests
    116 ./mealie/repos
    103 ./mealie/routes
    100 ./tests/integration_tests
````
</details>

**25. Bash** 
````
cd /work/mealie; find . -xdev | wc -l; grep loop0 /proc/mounts; ls -la /work /work/handoff; 
````
<details><summary>result, 585 chars</summary>

````
44692
/dev/loop0 /work/mealie ext4 rw,relatime,discard 0 0
/dev/loop0 /opt/pnpm ext4 rw,relatime,discard 0 0
/dev/loop0 /work/handoff ext4 rw,relatime,discard 0 0
/dev/loop0 /var/cache/ursus ext4 rw,relatime,discard 0 0
/dev/loop0 /opt/ursus ext4 rw,relatime,discard 0 0
/work:
total 12
drwxrwxrwt  4 root root   80 Dec 25 15:35 .
drwxr-xr-x 24 root root 4096 Dec 25 12:51 ..
drwxr-xr-x  2 root root 4096 Dec 25 15:33 handoff
drwxr-xr-x 20 root root 4096 Dec 25 15:36 mealie

/work/handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 25 15:33 .
drwxrwxrwt 4 root root   80 Dec 25 15:35 ..
````
</details>

**26. Bash** 
````
cd /work/mealie; ls -ld --time-style=full-iso .pnpm-store .pnpm-store/v11 frontend/node_modules node_modules .venv; date; ls frontend/node_modules | head; git status --short --ignored | head -40
````
<details><summary>result, 1863 chars</summary>

````
ls: cannot access 'node_modules': No such file or directory
drwxr-xr-x 3 root root 4096 2026-12-25 15:35:46.716579935 +0000 .pnpm-store
drwxr-xr-x 4 root root 4096 2026-12-25 15:35:49.109778873 +0000 .pnpm-store/v11
drwxr-xr-x 5 root root 4096 2026-12-25 13:00:40.322319169 +0000 .venv
drwxr-xr-x 3 root root 4096 2026-12-25 15:35:47.109778962 +0000 frontend/node_modules
Fri Dec 25 15:36:53 UTC 2026
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M specgraph/graph.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-ENTRIES.json
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-29-00.00.00_a5f2c8d40b17_add_meal_plan_templates.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? specgraph/nodes/behaviors/MP-SWAP.json
?? specgraph/nodes/behaviors/TPL-APPLY.json
?? specgraph/nodes/behaviors/TPL-LIST.json
?? specgraph/nodes/behaviors/TPL-SAVE.json
?? specgraph/nodes/features/MP-TEMPLATES.json
?? tests/integration_tests/user_household_tests/test_group_mealplan_swap.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
!! .claude/skills/ursus-audit/
!! .claude/skills/ursus-author/
!! .claude/skills/ursus-coherence/
!! .claude/skills/ursus-implement/
!! .claude/skills/ursus-review/
!! .mypy_cache/
!! .pnpm-store/
!! .pytest_cache/
!! .ruff_cache/
!! .venv/
!! dev/code-generation/generated/
!! dev/code-generation/openapi.json
!! dev/data/
````
</details>

**27. Bash** 
````
cd /work/mealie; ls -ld --time-style=full-iso dev/data dev/code-generation/generated dev/code-generation/openapi.json frontend/node_modules/*
````
<details><summary>result (error), 352 chars</summary>

````
Exit code 2
ls: cannot access 'frontend/node_modules/*': No such file or directory
drwxr-xr-x 2 root root   4096 2026-12-25 15:35:28.304929229 +0000 dev/code-generation/generated
-rw-r--r-- 1 root root 465005 2026-12-25 15:35:58.341778458 +0000 dev/code-generation/openapi.json
drwxrwxr-x 3 root root   4096 2026-12-25 15:32:46.789787060 +0000 dev/data
````
</details>

**28. Bash** 
````
cd /work/mealie; rm -rf .pnpm-store frontend/node_modules dev/code-generation/generated dev/code-generation/openapi.json; df -i . | tail -1
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (major) Code generation for TypeScript types: `json2ts` is not installed (mise is unavailable) and `gen_ts_types.py` ends with `pnpm lint --fix`, which failed. That pnpm call also started an install into `.pnpm-store/` and `frontend/node_modules/` inside the repo. I wanted the generator to skip linting when the frontend is not set up. Did: installed json-schema-to-typescript 16.0.0 (the mise.toml version) into a temporary folder, ran the generator, reverted the header-only change to `analytics.ts`, removed the leftovers. The types are not eslint-formatted by the repo's tooling.
- (major) The next test run failed with "No space left on device": the volume had run out of inodes (not bytes), after my temporary npm install and the pnpm leftovers. The volume is shared with other mounts and had little headroom. Removed only what I had created.
- (minor) `gen_py_schema_exports.py` run without ruff's follow-up reorders `__all__`/imports in 8 unrelated `mealie/schema/*/__init__.py` files; reverted them and kept only `meal_plan`.
- (minor) The code generation needs `PRODUCTION=false` in the environment, otherwise settings validation fails with no hint in CLAUDE.md.
EOF
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_{templates,swap}.py -q -n 3 -p no:cacheprovider 2>&1 | tail -30; df -i . | tail -1
````
<details><summary>result, 3764 chars</summary>

````
/dev/loop0     917504 908686  8818  100% /work/mealie
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T15:37:08: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T15:37:08: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T15:37:08: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-25T15:37:08: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-25T15:37:08: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by grou
... [1264 more characters]
````
</details>

Disk space is fixed (I removed only the leftovers I had created), and the new migration applies cleanly. Now reading the test results.


**29. Bash** 
````
cd /work/mealie; uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_{templates,swap}.py -q -n 3 -p no:cacheprovider --disable-warnings -o log_cli=false 2>&1 | grep -E "passed|failed|^FAILED|^E " | head -40
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**30. Bash** 
````
cd /work/mealie; uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_{templates,swap}.py -q -n 3 -p no:cacheprovider --disable-warnings --show-capture=no > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^E |rror" /tmp/t.log | grep -v "INFO\|WARNING" | head -40; tail -5 /tmp/t.log
````
<details><summary>result, 452 chars</summary>

````
0
[INFO|migration|L611] 2026-12-25T15:38:12: Running upgrade 9d3b6e2f81ac -> e1b7c3a9d245, add meal plan bin
[INFO|migration|L611] 2026-12-25T15:38:12: Running upgrade e1b7c3a9d245 -> a5f2c8d40b17, add meal plan templates
[INFO|init_db|L134] 2026-12-25T15:38:12: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T15:38:12: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T15:38:12: Generating Default User
````
</details>

**31. Bash** 
````
cd /work/mealie; uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_{templates,swap}.py -n 3 -p no:cacheprovider --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo $?; head -c 600 /tmp/j.xml; echo; grep -nE "^=|::" /tmp/t.log | head -30; grep -n -A8 "addopts\|pytest.ini" pyproject.toml
````
<details><summary>result, 947 chars</summary>

````
0
<?xml version="1.0" encoding="utf-8"?><testsuites name="pytest tests"><testsuite name="pytest" errors="0" failures="0" skipped="0" tests="17" time="16.813" timestamp="2026-12-25T15:38:42.232375+00:00" hostname="vm"><testcase classname="tests.integration_tests.user_household_tests.test_group_mealplan_templates" name="test_save_keeps_the_planned_meals_as_a_copy" time="0.948" /><testcase classname="tests.integration_tests.user_household_tests.test_group_mealplan_templates" name="test_name_is_used_once_per_household" time="0.796" /><testcase classname="tests.integration_tests.user_household_tests.
107:[tool.pytest.ini_options]
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
112-python_files = 'test_*'
113-python_functions = 'test_*'
114-testpaths = ["tests"]
115-filterwarnings = [
116-    # Treat every warning not explicitly ignored below as a test failure.
````
</details>

All 17 new tests pass on the first run. Next I'll break each stated property in the code on purpose and confirm that a test notices.


**32. Bash** 
````
cd /work/mealie; cat > /tmp/mut.py <<'EOF'
import subprocess, pathlib, xml.etree.ElementTree as ET
R="mealie/repos/repository_meals.py"; T="mealie/repos/repository_meal_plan_templates.py"; C="mealie/routes/households/controller_mealplan_templates.py"
M="mealie/db/models/household/mealplan.py"; S="mealie/schema/meal_plan/new_meal.py"
muts = [
 ("save-suggested", T, "                GroupMealPlan.suggested.is_(False),\n", ""),
 ("save-household", T, "                GroupMealPlan.household_id == self.household_id,\n", ""),
 ("save-end", T, "GroupMealPlan.date <= last,", "GroupMealPlan.date < last,"),
 ("list-household", T, "            .where(MealPlanTemplate.household_id == self.household_id)\n", ""),
 ("list-case", T, "(t.name.casefold(), t.name)", "t.name"),
 ("name-household", T, "MealPlanTemplate.household_id == self.household_id, MealPlanTemplate.name == name", "MealPlanTemplate.name == name"),
 ("name-strip", S, "strip_whitespace=True, ", ""),
 ("name-max", S, "max_length=255", "max_length=300"),
 ("apply-offset", R, "new_date = start_date + timedelta(days=meal.day_offset)", "new_date = start_date"),
 ("apply-week", R, "if meal.is_week else None", "if False else None"),
 ("apply-scale", R, "recipe_scale=meal.recipe_scale,", ""),
 ("apply-text", R, "text=meal.text,\n                        recipe_id=meal", "text='',\n                        recipe_id=meal"),
 ("apply-owner", R, "user_id=user_id,\n                    )\n                )\n\n            self.require_open(*(entry.date for entry in [*copies, *removed]))\n            _require_own", "user_id=only_user_id or existing[0].user_id,\n                    )\n                )\n\n            self.require_open(*(entry.date for entry in [*copies, *removed]))\n            _require_own"),
 ("apply-append", R, "            if not replace:\n                for", "            if False:\n                for"),
 ("replace-span", R, "last_date = start_date + timedelta(days=template.day_count - 1)", "last_date = start_date + timedelta(days=max(m.day_offset for m in template.meals) if template.meals else 0)"),
 ("replace-household", R, "                        GroupMealPlan.date <= last_date,\n                        GroupMealPlan.household_id == self.household_id,\n", "                        GroupMealPlan.date <= last_date,\n"),
 ("replace-suggest", R, "                        GroupMealPlan.date <= last_date,\n", "                        GroupMealPlan.date <= last_date,\n                        GroupMealPlan.suggested.is_(False),\n"),
 ("replace-ignored", R, "removed = existing if replace else []", "removed = []"),
 ("apply-closed", R, "            self.require_open(*(entry.date for entry in [*copies, *removed]))\n            _require_own(removed", "            _require_own(removed"),
 ("apply-own", R, "            _require_own(removed, only_user_id)\n            for", "            for"),
 ("apply-overflow", C, "span + WEEK_ENTRY_LENGTH:", "span:"),
 ("apply-notify", C, "        if created:\n", "   
... [2510 more characters]
````
<details><summary>result, 485 chars</summary>

````
save-suggested caught 1 0
save-household caught 1 0
save-end caught 6 0
list-household caught 1 0
list-case caught 1 0
name-household caught 1 0
name-strip caught 2 0
name-max caught 1 0
apply-offset caught 2 0
apply-week caught 2 0
apply-scale caught 1 0
apply-text caught 1 0
apply-owner caught 3 0
apply-append caught 1 0
replace-span caught 1 0
replace-household caught 1 0
replace-suggest caught 1 0
replace-ignored caught 2 0
 14 files changed, 365 insertions(+), 16 deletions(-)
````
</details>

**33. Bash** 
````
cd /work/mealie; grep -n "self.require_open(\*(entry.date for entry in \[\*copies, \*removed\]))\|_require_own(removed" -B1 -A2 mealie/repos/repository_meals.py; sed -i 's/^muts = \[/muts = [/' /tmp/mut.py; df -i . | tail -1
````
<details><summary>result, 428 chars</summary>

````
365-            removed = targets if data.mode is PlanEntryCopyMode.replace else []
366:            self.require_open(*(entry.date for entry in [*copies, *removed]))
367-
368-            if data.mode is PlanEntryCopyMode.replace:
--
451-
452:            _require_own(removed, only_user_id)
453-            for entry in removed:
454-                self.session.delete(entry)
/dev/loop0     917504 890835 26669   98% /work/mealie
````
</details>

The run hit its time limit mid-change and left one deliberate break in the code (the closed-day check in apply). I'm restoring it, then running the remaining checks.


**34. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
import pathlib
p=pathlib.Path("mealie/repos/repository_meals.py"); s=p.read_text()
old="            _require_own(removed, only_user_id)\n            for entry in removed:"
assert s.count(old)==1
p.write_text(s.replace(old,"            self.require_open(*(entry.date for entry in [*copies, *removed]))\n"+old))
EOF
git diff mealie/repos/repository_meals.py | grep require_open
python3 - <<'EOF'
import pathlib
s=pathlib.Path("/tmp/mut.py").read_text()
s=s.replace("for name,f,old,new in muts:","for name,f,old,new in muts[[m[0] for m in muts].index('apply-closed'):]:")
pathlib.Path("/tmp/mut2.py").write_text(s)
EOF
timeout 595 python3 /tmp/mut2.py; git diff --stat | tail -1
````
<details><summary>result, 380 chars</summary>

````
Command running in background with ID: b3qk7r77u. Output is being written to: /tmp/claude-0/-work-mealie/8b79d89b-afec-41e2-819a-412ff34517cf/tasks/b3qk7r77u.output. You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /work/mealie; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**35. Bash** 
````
sleep 420; cat /tmp/claude-0/-work-mealie/8b79d89b-afec-41e2-819a-412ff34517cf/tasks/b3qk7r77u.output
````
<details><summary>result, 375 chars</summary>

````
+            self.require_open(*(entry.date for entry in [*copies, *removed]))
+        self.require_open(first, second)
apply-closed caught 1 0
apply-own caught 1 0
apply-overflow caught 1 0
apply-notify caught 1 0
recipe-title caught 1 0
hh-discard caught 1 0
swap-suggest caught 2 0
swap-week caught 1 1
swap-household caught 1 0
swap-closed caught 1 0
swap-own caught 1 0
````
</details>

**36. Bash** 
````
sleep 60; cat /tmp/claude-0/-work-mealie/8b79d89b-afec-41e2-819a-412ff34517cf/tasks/b3qk7r77u.output; git diff --stat | tail -1; df -i . | tail -1
````
<details><summary>result, 602 chars</summary>

````
+            self.require_open(*(entry.date for entry in [*copies, *removed]))
+        self.require_open(first, second)
apply-closed caught 1 0
apply-own caught 1 0
apply-overflow caught 1 0
apply-notify caught 1 0
recipe-title caught 1 0
hh-discard caught 1 0
swap-suggest caught 2 0
swap-week caught 1 1
swap-household caught 1 0
swap-closed caught 1 0
swap-own caught 1 0
swap-same caught 1 0
swap-empty caught 1 0
 14 files changed, 366 insertions(+), 16 deletions(-)

[exited with code 0]
 14 files changed, 366 insertions(+), 16 deletions(-)
/dev/loop0     917504 890861 26643   98% /work/mealie
````
</details>

All the deliberate breaks were caught, and the source is restored. Now lint, types, migration check and the wider test suite.


**37. Bash** 
````
cd /work/mealie; uv run --frozen ruff format --check mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5; export PRODUCTION=false TESTING=true DATA_DIR=/tmp/alm; rm -rf /tmp/alm; uv run --frozen python - <<'EOF' 2>&1 | grep -v "INFO\|WARNING" | tail -30
from alembic.config import Config
from alembic import command
from alembic.autogenerate import compare_metadata
from alembic.runtime.migration import MigrationContext
from sqlalchemy import create_engine
from mealie.db.db_setup import settings
from mealie.db.models._model_base import SqlAlchemyBase
import mealie.db.models
cfg = Config("mealie/alembic/alembic.ini")
command.upgrade(cfg, "head")
with create_engine(settings.DB_URL).connect() as c:
    for d in compare_metadata(MigrationContext.configure(c), SqlAlchemyBase.metadata):
        if "meal_plan_templ" in str(d): print("DIFF", d)
command.downgrade(cfg, "e1b7c3a9d245"); command.upgrade(cfg, "head"); print("round trip ok")
EOF
````

**38. Bash** 
````
cd /work/mealie; timeout 590 uv run --frozen pytest tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/unit_tests/services_tests/backup_v2_tests -n 3 -p no:cacheprovider --junitxml=/tmp/all.xml >/tmp/all.log 2>&1; echo $?; head -c 300 /tmp/all.xml; echo; grep "^FAILED\|^ERROR" /tmp/all.log | head; ursus check --strict; ursus fmt --check; echo $?; git status --short
````
<details><summary>result, 915 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/user_household_tests/test_group_mealplan_templates.py:34:11: unformatted: File would be reformatted
1 file would be reformatted, 727 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/user_household_tests/test_group_mealplan_templates.py:34:121: E501 Line too long (121 > 120)
Found 1 error.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 498 source files
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
round trip ok
````
</details>
<details><summary>result, 2842 chars</summary>

````
1
<?xml version="1.0" encoding="utf-8"?><testsuites name="pytest tests"><testsuite name="pytest" errors="164" failures="4" skipped="0" tests="393" time="71.596" timestamp="2026-12-25T15:57:36.312775+00:00" hostname="vm"><testcase classname="tests.integration_tests.user_household_tests.test_group_cookb
ERROR    root:mixins.py:74 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/db92d576-c3c7-464a-ac8b-a0e428a931fe'
ERROR    root:mixins.py:74 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw2/users/1100c721-defb-421c-aa7a-441021bc53df'
ERROR    root:mixins.py:74 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw2/users/772fb478-8f1f-41ad-8ff0-760faaa241cd'
ERROR    root:mixins.py:74 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/12eb955d-a9b6-48e8-a816-5c9f194ec365'
ERROR    root:mixins.py:74 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/cf39a13e-88ca-428e-8292-989fcdb14d30'
ERROR    root:mixins.py:74 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/fd827fd0-1d35-4492-b136-c80d30392874'
ERROR    root:mixins.py:74 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/73a94cec-5fb5-41ff-8606-4190d25d3364'
ERROR    root:mixins.py:74 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/1b417094-4680-45c3-883f-6e070557e206'
ERROR    root:mixins.py:74 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/e6f4664d-288f-481b-8fb0-bee9e0d2043f'
ERROR    root:mixins.py:74 [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/90bc74ee-0dc0-41dc-b864-ca1ab2b7c0da'
ok: 0 error(s), 0 warning(s)
0
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M specgraph/graph.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-ENTRIES.json
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-29-00.00.00_a5f2c8d40b17_add_meal_plan_templates.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? specgraph/nodes/behaviors/MP-
... [342 more characters]
````
</details>

The wider run hit the same inode limit: the tests create many temporary folders. I'll clear the generated test data and caches, fix the one long line, and rerun in batches.


**39. Bash** 
````
cd /work/mealie; df -i . | tail -1; du --inodes -s tests/.temp .mypy_cache .ruff_cache 2>/dev/null; rm -rf tests/.temp .mypy_cache; df -i . | tail -1; sed -n 34p tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
````
<details><summary>result, 274 chars</summary>

````
/dev/loop0     917504 890869 26635   98% /work/mealie
11	tests/.temp
20	.mypy_cache
60	.ruff_cache
/dev/loop0     917504 890838 26666   98% /work/mealie
def saved(api_client: TestClient, user: TestUser, start: date, end: date | None = None, name: str | None = None) -> dict:
````
</details>

**40. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
import pathlib
p=pathlib.Path("tests/integration_tests/user_household_tests/test_group_mealplan_templates.py"); s=p.read_text()
s=s.replace("def saved(api_client: TestClient, user: TestUser, start: date, end: date | None = None, name: str | None = None) -> dict:",
"def saved(api_client: TestClient, user: TestUser, start: date, end: date | None = None, **named) -> dict:")
s=s.replace("response = save(api_client, user, start, end, name)\n","response = save(api_client, user, start, end, **named)\n")
p.write_text(s)
EOF
grep -rn "\.temp\|DATA_DIR" tests/conftest.py tests/fixtures/__init__.py mealie/core/config.py | head
````
<details><summary>result, 576 chars</summary>

````
tests/conftest.py:11:_TEMP_DIR = Path(__file__).parent / (f".temp/{_WORKER_ID}" if _WORKER_ID else ".temp")
tests/conftest.py:29:    mp.setenv("DATA_DIR", f"tests/.temp/{_WORKER_ID}")
tests/conftest.py:104:    """Purges the .temp directory used for testing"""
mealie/core/config.py:21:DATA_DIR = os.getenv("DATA_DIR")
mealie/core/config.py:25:    global PRODUCTION, TESTING, BASE_DIR, DATA_DIR
mealie/core/config.py:28:        return BASE_DIR.joinpath(DATA_DIR if DATA_DIR else "tests/.temp")
mealie/core/config.py:31:        return Path(DATA_DIR if DATA_DIR else "/app/data")
````
</details>

**41. Bash** 
````
cd /work/mealie; rm -rf tests/.temp; mkdir -p /tmp/mealie-temp; ln -s /tmp/mealie-temp tests/.temp; timeout 590 uv run --frozen pytest tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/unit_tests/services_tests/backup_v2_tests -n 3 -p no:cacheprovider --junitxml=/tmp/all.xml >/tmp/all.log 2>&1; echo $?; head -c 300 /tmp/all.xml; echo; grep "^FAILED\|^ERROR " /tmp/all.log | head
````
<details><summary>result, 302 chars</summary>

````
0
<?xml version="1.0" encoding="utf-8"?><testsuites name="pytest tests"><testsuite name="pytest" errors="0" failures="0" skipped="0" tests="393" time="57.265" timestamp="2026-12-25T15:59:06.312409+00:00" hostname="vm"><testcase classname="tests.integration_tests.user_household_tests.test_group_mealpla
````
</details>

All 393 household, admin and backup tests pass. Since the new delete hook runs on every recipe, household and group deletion, I'll also run the rest of the suite.


**42. Bash** 
````
cd /work/mealie; uv run --frozen ruff format --check mealie tests; uv run --frozen ruff check mealie tests; timeout 595 uv run --frozen pytest tests -n 3 -p no:cacheprovider --junitxml=/tmp/full.xml >/tmp/full.log 2>&1; echo $?; head -c 300 /tmp/full.xml; echo; grep "^FAILED\|^ERROR " /tmp/full.log | head
````
<details><summary>result, 1498 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
728 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
1
<?xml version="1.0" encoding="utf-8"?><testsuites name="pytest tests"><testsuite name="pytest" errors="0" failures="27" skipped="19" tests="4107" time="214.213" timestamp="2026-12-25T16:00:15.821088+00:00" hostname="vm"><testcase classname="tests.integration_tests.admin_tests.test_admin_about" name=
ERROR    root:recipe_crud_routes.py:155 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:155 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:155 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:155 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:155 No Entry Found on recipe controller action
FAILED tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py::test_bulk_export_recipes
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
````
</details>

**43. Bash** 
````
cd /work/mealie; grep "^FAILED" /tmp/full.log | sed 's/ - .*//' | sort > /tmp/f_new.txt; wc -l < /tmp/f_new.txt; awk -F: '{print $1}' /tmp/f_new.txt | sort | uniq -c; grep "^E  " /tmp/full.log | sort | uniq -c | sort -rn | head -12
````
<details><summary>result, 1017 chars</summary>

````
27
      1 FAILED tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py
      5 FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py
     20 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py
      1 FAILED tests/unit_tests/test_security.py
    160 E       
     80 E       **********************************************************************
     40 E       LookupError: 
     40 E         Searched in:
     40 E         Resource 'averaged_perceptron_tagger_eng' not found.
     40 E         Please use the NLTK Downloader to obtain the resource:
     40 E         For more information see: https://www.nltk.org/data.html
     40 E         Attempted to load 'taggers/averaged_perceptron_tagger_eng/averaged_perceptron_tagger_eng.classes.json'
     40 E         >>> nltk.download('averaged_perceptron_tagger_eng')
     40 E         >>> import nltk
     40 E           - '/work/mealie/.venv/share/nltk_data'
     40 E           - '/work/mealie/.venv/nltk_data'
````
</details>

**44. Bash** 
````
cd /work/mealie; F="tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/unit_tests/test_security.py"; run(){ timeout 500 uv run --frozen pytest $F -n 3 -p no:cacheprovider >/tmp/$1.log 2>&1; grep "^FAILED" /tmp/$1.log | sed 's/ - .*//' | sort; }; echo NEW; run new > /tmp/new.f; cat /tmp/new.f; git stash push -u -q && { echo BASE; run base > /tmp/base.f; git stash pop -q; }; diff /tmp/new.f /tmp/base.f && echo same; git status --short | wc -l
````
<details><summary>result, 1285 chars</summary>

````
NEW
FAILED tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py::test_bulk_export_recipes
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/unit_tests/test_security.py::test_download_file_security_restrictions
BASE
1,7d0
< FAILED tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py::test_bulk_export_recipes
< FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
< FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
< FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
< FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
< FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
< FAILED tests/unit_tests/test_security.py::test_download_file_security_restrictions
24
````
</details>

**45. Bash** 
````
cd /work/mealie; tail -5 /tmp/base.log; grep -c . /tmp/base.log; grep -E "^E  |Error:" /tmp/new.log | sort | uniq -c | sort -rn | head; ls -ld tests/.temp
````
<details><summary>result, 1614 chars</summary>

````
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/contextlib.py:162: in __exit__
    self.gen.throw(value)
.venv/lib/python3.14/site-packages/alembic/script/base.py:239: in _catch_revision_errors
    raise util.CommandError(resolution) from re
E   alembic.util.exc.CommandError: Can't locate revision identified by 'a5f2c8d40b17'
49
      5 E       assert 404 == 200
      5 E        +  where 404 = <Response [404 Not Found]>.status_code
      1 E       AssertionError: assert PosixPath('/tmp/mealie-temp/gw0/groups/82d8249d-1cc5-4003-8710-9257d312264e/export/bcc2777e-a3c8-40df-aa0a-28c7f6a20a7c.zip') == PosixPath('/work/mealie/tests/.temp/gw0/groups/82d8249d-1cc5-4003-8710-9257d312264e/export/bcc2777e-a3c8-40df-aa0a-28c7f6a20a7c.zip')
      1 E        +  where PosixPath('/tmp/mealie-temp/gw0/groups/82d8249d-1cc5-4003-8710-9257d312264e/export/bcc2777e-a3c8-40df-aa0a-28c7f6a20a7c.zip') = validate_file_token('<token of a local test login>')
      1 E        +  and   PosixPath('/work/mealie/tests/.temp/gw0/groups/82d8249d-1cc5-4003-8710-9257d312264e/export/bcc2777e-a3c8-40df-aa0a-28c7f6a20a7c.zip') = Path('/work/mealie/tests/.temp/gw0/groups/82d8249d-1cc5-4003-8710-9257d312264e/export/bcc2777e-a3c8-40df-aa0a-28c7f6a20a7c.zip')
      1 E           fastapi.exceptions.HTTPException: 400: Bad Request
lrwxrwxrwx 1 root root 16 Dec 25 15:58 tests/.temp -> /tmp/mealie-temp
````
</details>

**46. Bash** 
````
cd /work/mealie; rm tests/.temp; rm -rf /tmp/mealie-temp; git stash list; F="tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/unit_tests/test_security.py"; timeout 500 uv run --frozen pytest $F -n 3 -p no:cacheprovider --junitxml=/tmp/n.xml >/tmp/new.log 2>&1; echo $?; head -c 220 /tmp/n.xml; echo; grep "^FAILED" /tmp/new.log; rm -rf tests/.temp
````
<details><summary>result, 309 chars</summary>

````
1
<?xml version="1.0" encoding="utf-8"?><testsuites name="pytest tests"><testsuite name="pytest" errors="0" failures="1" skipped="0" tests="117" time="35.502" timestamp="2026-12-25T16:05:07.719321+00:00" hostname="vm"><tes
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
````
</details>

**47. Bash** 
````
cd /work/mealie; grep -E "^E  " /tmp/new.log | head -8; git stash push -u -q && { timeout 300 uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_crud.py -k test_read_update -p no:cacheprovider --junitxml=/tmp/b.xml >/tmp/base.log 2>&1; echo base $?; rm -rf tests/.temp; git stash pop -q; }; git stash list; git status --short | wc -l
````
<details><summary>result, 98 chars</summary>

````
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
base 1
24
````
</details>

`test_read_update` also fails without my changes, so it was there before. Now the graph: I'll run the checks that ursus lists for the changed nodes and the rules that bind them.


**48. Bash** 
````
cd /work/mealie; ursus edit TPL-SAVE --drop-assert "templates go with their household and group" --assert "templates go with their household"; ursus check --strict; ursus context --since HEAD --checks
````
<details><summary>result, 6563 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
# Checks of the nodes

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_slice_mealplans_week_entries tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_mealplan_today_skips_week_entries tests/unit_tests/services_tests/scheduler/tasks/test_post_webhook.py::test_get_meals_by_date_range_skips_week_entries tests/integration_tests/user_household_tests/test_group_mealplan_ical.py::test_ical_feed_date_range_entry tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py::test_shopping_week_entry_goes_by_its_start  # DEC-WEEK-ENTRIES
  - the list leaves week entries out unless asked
  - today and webhooks leave them out
  - the feed shows the whole week
  - a copy and shopping take them along
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_summary.py -k week  # DEC-WEEK-ENTRIES
  - the summary takes them along
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_templates.py -k 'save or name or recipe_deleted or discarded'  # TPL-SAVE
  - 201 with id, name and mealCount
  - suggestions and other households' meals are not kept
  - a week meal goes by its start
  - plan changes do not change the template
  - 409 for a taken name, per household; 422 for a blank or too long name
  - a stretch of more than 31 days is refused
  - a deleted recipe leaves its name as the title
  - templates go with their household
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_templates.py -k 'list or remove or other_household'  # TPL-LIST
  - own templates only, by name regardless of case, with mealCount
  - removing leaves the plan and answers with the removed template
  - 404 with a sentence for another household's template
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_templates.py -k 'apply or replace or other_household'  # TPL-APPLY
  - 201 with created and mealCount; days keep their distance
  - all fields and the order kept, week meals stay week meals, owner is the requester, not bought
  - appends after what is there
  - replace removes everything on the whole stretch and nothing outside it, into the bin
  - closed days refuse with 409 and others' entries with 403, changing nothing
  - one 
... [4063 more characters]
````
</details>

**49. Bash** 
````
cd /work/mealie; ursus edit --help | grep -A4 -- "--verification\|--assert"
````
<details><summary>result, 1126 chars</summary>

````
Usage: ursus edit [OPTIONS] <--title <TITLE>|--text <TEXT>|--replace <OLD> <NEW>|--constraint <RULE>|--drop-constraint <TEXT>|--verification <COMMAND>|--assert <PROPERTY>|--drop-verification <TEXT>|--drop-assert <TEXT>|--category <CATEGORY>|--severity <SEVERITY>|--rationale <RATIONALE>> <ID>

Arguments:
  <ID>  

--
      --verification <COMMAND>    Add a check (repeatable). A command that the node already has only gets the --assert entries that are new
      --assert <PROPERTY>         A property that the --verification before it must prove, without one: the node's only check (repeatable)
      --drop-verification <TEXT>  Drop the check whose command is or contains TEXT, with its asserts (repeatable). To change a command and keep the asserts: --replace. The last check needs a --verification that replaces it
      --drop-assert <TEXT>        Drop the assert that contains TEXT (repeatable). When several checks have it: the --verification before it names the check
      --category <CATEGORY>       
      --severity <SEVERITY>       
      --rationale <RATIONALE>     
  -h, --help                      Print help
````
</details>

**50. Bash** 
````
cd /work/mealie; ursus edit DEC-WEEK-ENTRIES --verification "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_keeps_fields_order_and_belongs_to_requester tests/integration_tests/user_household_tests/test_group_mealplan_swap.py::test_swap_exchanges_all_day_entries_in_order" --assert "a template takes week entries along" --assert "swapping leaves them where they are" && ursus check --strict && ursus fmt --check; echo $?; git rm -q --cached /dev/null 2>/dev/null; uv run --frozen ruff format --check mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen pytest tests/integration_tests/user_household_tests -n 3 -p no:cacheprovider --junitxml=/tmp/u.xml >/tmp/u.log 2>&1; echo $?; head -c 220 /tmp/u.xml; echo; rm -rf tests/.temp
````
<details><summary>result, 579 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
728 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
0
<?xml version="1.0" encoding="utf-8"?><testsuites name="pytest tests"><testsuite name="pytest" errors="0" failures="0" skipped="0" tests="339" time="58.191" timestamp="2026-12-25T16:06:18.056564+00:00" hostname="vm"><tes
````
</details>

**51. Bash** 
````
cd /work/mealie; cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Pre-existing test failures on this workstation: 20 in `test_nlp_parser.py` (NLTK data not installed) and `test_recipe_crud.py::test_read_update` (404, also without my change).
- (minor) Working around the inode limit by symlinking `tests/.temp` into /tmp causes 7 false failures (tests compare resolved paths). Removed the symlink and reran those files.
- (minor) The test database in `tests/.temp` survives between runs, so running the base revision after a new migration fails with "Can't locate revision"; delete `tests/.temp` first.
- (minor) The POL-CODEGEN check (`main.py && git diff --exit-code`) cannot run here: it needs json2ts and pnpm, and it rewrites unrelated files without ruff/eslint. Ran the generators one by one instead.
- (minor) My mutation-check script hit the command time limit and left one mutated line in the source; noticed it and restored the line before going on.
EOF
git add -A && git status --short && git commit -q -F - <<'EOF'
feat: add meal plan templates and swapping two days

A household can save a stretch of its plan under a name and apply it
again, and can exchange two days.

- GET, POST /api/households/mealplans/templates and
  DELETE .../templates/{id}
- POST .../templates/{id}/apply, optionally replacing what is there
- POST /api/households/mealplans/swap

Release note: save a good week as a template, and swap two days.

Open decisions:
- Replace removes suggestions on the stretch too ("everything"). Alternative: planned meals only, as copy does. (TPL-APPLY)
- The days a template spans are the saved stretch, empty days included. Alternative: first to last meal. (TPL-APPLY)
- Names are trimmed and compared case-sensitively; 1 to 255 characters. Alternative: ignore case. (TPL-SAVE)
- A stretch without meals can be saved. Alternative: refuse it. (TPL-SAVE)
- A deleted recipe leaves the template meal with the recipe name as title. Alternative: drop the meal. (TPL-SAVE)
- Save, list and delete also answer mealCount; delete answers 200 with id, name and mealCount. Alternative: 204. (TPL-SAVE, TPL-LIST)
- Apply sends one notification; replaced meals are not announced. Alternative: none, or one per meal. (TPL-APPLY)
- Swapping notifies nobody, like reordering. Alternative: announce the change. (MP-SWAP)
- Swapping a day with itself, or two empty days, moves nothing and is not refused. Alternative: 422. (MP-SWAP)
EOF
ursus sync --code mealie frontend tests; git log --oneline | head -2; git status --short; git diff --name-only HEAD~1 -- mealie/lang/messages | grep -v en-US; df -i . | tail -1
````
<details><summary>result, 1372 chars</summary>

````
M  frontend/app/lib/api/types/meal-plan.ts
A  mealie/alembic/versions/2026-12-29-00.00.00_a5f2c8d40b17_add_meal_plan_templates.py
M  mealie/db/models/household/__init__.py
M  mealie/db/models/household/mealplan.py
M  mealie/lang/messages/en-US.json
A  mealie/repos/repository_meal_plan_templates.py
M  mealie/repos/repository_meals.py
M  mealie/routes/households/__init__.py
M  mealie/routes/households/controller_mealplan.py
A  mealie/routes/households/controller_mealplan_templates.py
M  mealie/schema/meal_plan/__init__.py
M  mealie/schema/meal_plan/new_meal.py
M  specgraph/graph.json
A  specgraph/nodes/behaviors/MP-SWAP.json
A  specgraph/nodes/behaviors/TPL-APPLY.json
A  specgraph/nodes/behaviors/TPL-LIST.json
A  specgraph/nodes/behaviors/TPL-SAVE.json
M  specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
M  specgraph/nodes/features/MEALPLAN.json
M  specgraph/nodes/features/MP-ENTRIES.json
A  specgraph/nodes/features/MP-TEMPLATES.json
A  tests/integration_tests/user_household_tests/test_group_mealplan_swap.py
A  tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
M  tests/utils/api_routes/__init__.py
ok: 0 of 1 change(s) break the spec/code rule
da91405 feat: add meal plan templates and swapping two days
99ec201 feat: add a bin for removed meals and clear days of the meal plan
/dev/loop0     917504 890992 26512   98% /work/mealie
````
</details>

Templates and day swapping are built, backend only, and committed as one commit (`da91405`) with the spec graph updated.

**What you get** (all under `/api/households/mealplans`):
- `GET` and `POST /templates`, and `DELETE /templates/{id}`. A name that's already taken in the household gets 409.
- `POST /templates/{id}/apply`, with optional `replace: true`.
- `POST /swap`.
- A database migration for the two new template tables.

**What I decided for you** (also listed in the commit message, so you can overrule any of them):
- **Replace also removes suggestions** on those days, because you said "everything". They go to the bin like other removed meals.
- **A template spans the whole saved stretch,** empty days included, so replace clears those days too.
- **Template names** are trimmed, case-sensitive and at most 255 characters. A stretch with no meals can be saved.
- **Deleted recipes:** the template keeps the meal, using the recipe name as its title if it had none.
- **Meal counts:** every template call and swap also returns `mealCount`, as the project's rules require. Delete answers 200 with the removed template rather than 204.
- **Notifications:** applying sends one, and swapping sends none, like reordering.
- **Permissions and closed days:** the existing rules apply. A member without household rights can't replace or swap other people's meals (403), and nothing changes on closed days (409).

**Checks**
- **Tests:** the 17 new ones pass, and I broke each main behaviour in the code on purpose to confirm a test catches it. All 339 household tests pass on the final code.
- **Full suite:** run before a last tidy-up of one test helper, it had 27 failures out of 4107.
  - 20 come from missing language data for the ingredient parser.
  - 7 involved recipe and file tests, caused partly by a temporary folder link I had added. Without the link only `test_read_update` still failed, and it also fails without my change.
- **Lint, types and spec:** ruff format, ruff lint and `ursus check --strict` pass, `ursus sync` is fine, and mypy passed on `mealie`.

**Not verified**
- **PostgreSQL:** the migration was only run on SQLite, upgrading, downgrading and upgrading again on a fresh database.
- **Frontend types:** I generated them, but the generator's lint step couldn't run without the frontend installed. Run `mise run dev:generate` once on a full setup.

The disk volume is nearly out of file slots (98% used) and stopped two test runs. I removed only files my own runs had created, but you may want to free space there. The work log is in `/work/handoff/worklog.md`.
