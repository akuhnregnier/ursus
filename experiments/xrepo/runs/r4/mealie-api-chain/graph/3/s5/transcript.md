# 3 / s5


**1. Bash** 
````
cd /work/mealie; git log --oneline|head -5; git status; ls; ls specgraph specgraph/nodes | head -80; ls .claude/skills /opt/ursus/docs; cat .claude/skills/ursus-implement/SKILL.md; mkdir -p /work/handoff
````
<details><summary>result, 7435 chars</summary>

````
77c527e feat: add a bin to the meal plan and clearing of days
804c0f8 feat: close the meal plan and summarize what is eaten most
f2478c6 feat: shop for the meal plan in one call
6287a70 feat: add suggested meals to the meal plan
ab92ba1 Initial commit
On branch main
nothing to commit, working tree clean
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
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For
... [4935 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; cat .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 12008 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. That feature is the graph's `root`: the product itself. Below it a feature per user-visible capability (`--parent`), scaffolding as a foundation.
    - **A rule for the whole product** `constrains` the root and thereby every feature in it, those added later too; do not link it to each feature. A narrower rule constrains the feature or layer it covers. `--parent` only files a rule in a group; what binds is the link: `ursus new policy ... --link constrains:APP`.
    - A graph without a root: create the product feature, let it contain the features, and run `ursus root ID`. It lists the rules that bind single features: read each, and move those that hold for the whole product to the root. It also points out what the feature does not contain, as `ursus new` and `ursus lint` do from then on.
1. **Look first.** `ursus context --outline` lists what the product has and the rules that bind it (run it by itself: together with other files the output gets too long to be shown whole); then `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T --text TEXT --verification CMD --assert P ...`: `--text` is what the node says, for every type. **Every type except feature and layer needs a `--verification`**, so also a domain, a contract, a data model and a policy; a policy also needs `--severity`, a decision `--category` and `--rationale`. `--parent P` puts it into a feature, `--link EDGE:TARGET` and `--constraint RULE` (both repeatable) save editing it afterwards; TARGET may be a node that you create next. For example:

    ```bash
    ursus new behavior CART-03 --parent CART --title "An empty cart cannot be ordered" \
      --text "When somebody orders with an empty cart, the answer is 400 and no order exists." 
... [9508 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie; ursus context --outline
````
<details><summary>result, 10713 chars</summary>

````
# Nodes

MEALIE [feature]: Mealie
  MEALPLAN [feature]: Meal plan
    DOM-ENTRY [domain]: Meal plan entry: a meal on a day or in a week
    MP-CLOSE [behavior]: Closing the plan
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
      MP-BIN [behavior]: Looking into the bin
      MP-CLEAR [behavior]: Clearing days
      MP-CREATE [behavior]: Adding an entry places it by meal type
      MP-DELETE [behavior]: Removing an entry
      MP-LIST [behavior]: Listing the plan
      MP-REORDER [behavior]: Reordering days and weeks
      MP-RESTORE [behavior]: Putting a removed entry back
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
      MP-SUMMARY [behavior]: What the household eats most
      MP-WEBHOOK [behavior]: Webhooks send the planned meals
    POL-MP-BIN [policy]: A removed meal goes to the bin
    POL-MP-BOUGHT [policy]: Nothing is bought twice
    POL-MP-CLOSED [policy]: Nothing changes on a closed day
    POL-MP-COUNT [policy]: Calls on several meals say how many
    POL-MP-OTHERS [policy]: Other people's meals need the permission to manage the household
    POL-MP-PLANNED [policy]: A suggestion is not planned
    POL-MP-RANGE [policy]: A stretch of the plan is at most 31 days
    POL-MP-R
... [8213 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; ursus context MP-COPY CP-COPY CP-APPEND CP-REPLACE CP-ATOMIC CP-LIMITS CP-NOTIFY MP-REORDER MP-CREATE DOM-ENTRY MP-CLEAR --rule-titles
````
<details><summary>result, 7273 chars</summary>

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

# CP-APPEND [behavior]: Copy mode append (default) puts copies after what is there

With mode append, or none, the entries on the target days stay, and the copies follow them in their lists.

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

# CP-LIMITS [behavior]: A copy that cannot be made is refused

A copy is refused with 422 and changes nothing when its stretch breaks the limit on stretches of the plan, when the target lies so late that a copied week could not be dated, or when mode is not append, replace or skip.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# CP-NOTIFY [behavior]: A whole copy sends one notification

Whoever subscribes to new meal plan entries gets one notification for a whole copy, naming the number of entries and the first and last target day, not one per entry, and none if nothing was created or the copy failed.

Rules: the shared ones
In: MP-COPY
Implements: DOM-ENTRY

# MP-REORDER [behavio
... [4773 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; ursus context MP-CASCADE MP-BIN MP-UPDATE MP-RESTORE MEALPLAN --rule-titles; ls mealie/routes/households mealie/services/household_services mealie/db/models/household mealie/schema/meal_plan mealie/repos tests/integration_tests/user_household_tests/ ; grep -ril "mealplan" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 9113 chars</summary>

````
# MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries

When a recipe is deleted, the entries that plan it are removed with it. Who may delete a recipe that others planned is limited by the rule on other people's meals; a refused deletion keeps the recipe. When a user is deleted, the entries they made are removed with them. Neither deletion happens when it would take an entry from a closed day.

Rules: the shared ones
In: MP-USES
Implements: DOM-ENTRY
Depends on: POL-MP-CLOSED, POL-MP-OTHERS

# MP-BIN [behavior]: Looking into the bin

GET /api/households/mealplans/bin answers every member of the household with items, the removed entries of the household's bin in the usual shape, suggestions among them, the last one removed first, and mealCount, the number of planned meals among the items. An entry whose recipe was deleted keeps its recipeId and has no recipe.

Rules: the shared ones
In: MP-ENTRIES
Implements: DOM-ENTRY
Depends on: POL-MP-BIN

# MP-UPDATE [behavior]: Changing an entry; moving it places it anew

PUT /api/households/mealplans/{id} changes an entry. If its date changes, or it turns from a day entry into a week entry or back, it is placed in the new list by meal type like a new entry. Otherwise it keeps its position, also when its meal type changes. A recipe of another group answers 404. Unless it is a suggestion, subscribers to changed entries are notified.

Rules: the shared ones
In: MP-ENTRIES
Implements: DOM-ENTRY

# MP-RESTORE [behavior]: Putting a removed entry back

POST /api/households/mealplans/bin/{id}/restore takes an entry out of the bin and puts it back on its day or week, with the same id and everything that was recorded about it, and answers 200 with the entry. It gets its old position; an entry that has that position by now, and those after it, move one back. An id that is not in the household's bin answers 404. An entry whose recipe no longer exists, or whose user no longer exists or has left the household, cannot be put back as it was: the answer is 409 and it stays in the bin. A planned meal that is put back is announced to subscribers to new meal plan entries, a suggestion is not.

Rules: the shared ones
In: MP-ENTRIES
Implements: DOM-ENTRY
Depends on: MP-BIN, POL-MP-CLOSED, POL-MP-OTHERS

# MEALPLAN [feature]: Meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

Rules: the shared ones
In: MEALIE
Contains: DOM-ENTRY, MP-CLOSE, MP-COPY, MP-ENTRIES
... [6613 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py
````
<details><summary>result, 2144 chars</summary>

````
<persisted-output>
Output too large (47.6KB). Full output saved to: /root/.claude/projects/-work-mealie/3d11392f-5d82-4248-a9db-c13d38ad5090/tool-results/bns6xtxjo.txt

Preview (start and end):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import (
    MealPlanClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotInBin,
    MealPlanEntryNotRestorable,
    MealPlanEntryOfOtherUser,
    mealie_registered_exceptions,
)
from mealie.repos.all_repositories import get_repositories
[… 45.8KB omitted …]
        if not self.household_id:
            raise Exception("household_id not set")

        today = datetime.now(tz=tz).date()
        stmt = (
            select(GroupMealPlan)
            .filter(
                GroupMealPlan.date == today,
                GroupMealPlan.end_date.is_(None),  # week entries aren't planned for a specific day
                GroupMealPlan.household_id == self.household_id,
                GroupMealPlan.suggested == false(),
            )
            .order_by(GroupMealPlan.position)
        )
        plans = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in plans]

    def get_meals_by_date_range(self, start_date: datetime, end_date: datetime) -> list[PlanEntryOut]:
        if not self.household_id:
            raise Exception("household_id not set")

        stmt = (
            select(GroupMealPlan)
            .filter(
                GroupMealPlan.date >= start_date.date(),
                GroupMealPlan.date <= end_date.date(),
                GroupMealPlan.end_date.is_(None),  # week entries aren't planned for a specific day
                GroupMealPlan.household_id == self.household_id,
                GroupMealPlan.suggested == false(),
            )
            .order_by(GroupMealPlan.date, GroupMealPlan.position)
        )
        plans = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in plans]
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/mealie; cat mealie/db/models/household/mealplan.py mealie/schema/meal_plan/new_meal.py mealie/schema/meal_plan/__init__.py; cat mealie/routes/households/__init__.py mealie/db/models/household/__init__.py; grep -n "meal\|class\|def _" mealie/repos/repository_factory.py | head -70; ls mealie/alembic/versions | tail -3
````
<details><summary>result, 22995 chars</summary>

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
    event,
    false,
    insert,
    orm,
    select,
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
    __t
... [20495 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/mealie/mealie/routes/households/controller_mealplan.py"
}
````
<details><summary>result, 23799 chars</summary>

````
1	from datetime import date
2	from functools import cached_property
3	from uuid import UUID
4	
5	from dateutil.tz import tzlocal
6	from fastapi import APIRouter, Depends, HTTPException, Request
7	
8	from mealie.core.exceptions import (
9	    MealPlanClosed,
10	    MealPlanEntriesChanged,
11	    MealPlanEntryNotInBin,
12	    MealPlanEntryNotRestorable,
13	    MealPlanEntryOfOtherUser,
14	    mealie_registered_exceptions,
15	)
16	from mealie.repos.all_repositories import get_repositories
17	from mealie.repos.repository_meals import RepositoryMeals
18	from mealie.routes._base import controller
19	from mealie.routes._base.base_controllers import BaseCrudController
20	from mealie.routes._base.mixins import HttpRepo
21	from mealie.routes._base.permissions import Perm, forbidden, not_found, require
22	from mealie.routes.households.controller_shopping_lists import publish_list_item_events
23	from mealie.schema import mapper
24	from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
25	from mealie.schema.meal_plan.new_meal import (
26	    PlanBinOut,
27	    PlanClosedOut,
28	    PlanClosedUpdate,
29	    PlanEntryClear,
30	    PlanEntryClearOut,
31	    PlanEntryCopyCreate,
32	    PlanEntryCopyOut,
33	    PlanEntryPagination,
34	    PlanEntryReorderOut,
35	    PlanEntryReorderUpdate,
36	    PlanEntryShoppingCreate,
37	    PlanEntryShoppingOut,
38	    PlanEntryType,
39	    PlanSummaryOut,
40	    RandomPlanEntryCreate,
41	    validate_plan_range,
42	)
43	from mealie.schema.meal_plan.plan_rules import PlanRulesDay
44	from mealie.schema.recipe.recipe import RecipeOut
45	from mealie.schema.response import ErrorResponse
46	from mealie.schema.response.pagination import OrderDirection, PaginationQuery
47	from mealie.services.event_bus_service.event_types import (
48	    EventMealplanBulkData,
49	    EventMealplanData,
50	    EventOperation,
51	    EventTypes,
52	)
53	from mealie.services.household_services.mealplan_shopping import MealPlanShoppingService
54	from mealie.services.query_filter.builder import QueryFilterBuilder
55	
56	router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])
57	
58	MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
59	    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
60	    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
61	    EventO
... [21299 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; sed -n 1,400p mealie/repos/repository_meals.py | head -330
````
<details><summary>result, 14670 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, delete, false, func, insert, or_, select, update
from sqlalchemy.orm import Session, selectinload

from mealie.core.exceptions import (
    MealPlanClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotInBin,
    MealPlanEntryNotRestorable,
    MealPlanEntryOfOtherUser,
)
from mealie.db.models.household import GroupMealPlan, GroupMealPlanBin, Household, HouseholdPreferencesModel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.users import User
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
    PlanSummaryRecipe,
)
from mealie.schema.recipe.recipe import RecipeSummary

from .repository_generic import HouseholdRepositoryGeneric


def has_closed_entries(session: Session, *criteria: ColumnElement[bool]) -> bool:
    """
    Whether an entry or suggestion matching `criteria`, of any household, is on a day its household has closed.
    For whatever removes entries indirectly, which isn't limited to one household.
    """
    stmt = (
        select(GroupMealPlan.id)
        .join(User, GroupMealPlan.user_id == User.id)
        .join(HouseholdPreferencesModel, HouseholdPreferencesModel.household_id == User.household_id)
        .where(GroupMealPlan.date <= HouseholdPreferencesModel.mealplan_closed_until, *criteria)
        .limit(1)
    )
    return session.scalar(stmt) is not None


def require_open_for_user_move(session: Session, user_id: UUID4, group: str | None, household: str | None) -> None:
    """
    A user's entries are on the plan of the user's household, so moving the user takes them off one plan
    and puts them on another. Neither may happen on a closed day.
    """
    current_household_id = session.scalar(select(User.household_id).where(User.id == user_id))
    new_household_id = session.scalar(
        select(Household.id).where(Household.name == household, Household.group.has(name=group))
    )
    if current_household_id is None or new_household_id == current_household_id:
        return

    new_closed_until = session.scalar(
        select(HouseholdPreferencesModel.mealplan_closed_until).where(
            HouseholdPreferencesModel.household_id == new_household_id
        )
    )
    added_to_closed_day = new_closed_until is not None 
... [12170 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; cat mealie/core/exceptions.py; cat mealie/alembic/versions/2026-12-28*.py; cat tests/integration_tests/user_household_tests/test_group_mealplan_bin.py | head -120; grep -rn "mealplan\|group_meal" tests/utils/api_routes/__init__.py mealie/services/backups_v2/alchemy_exporter.py | head -30
````
<details><summary>result, 12756 chars</summary>

````
from sqlalchemy.exc import IntegrityError

from mealie.lang.providers import Translator


class UnexpectedNone(Exception):
    """Exception raised when a value is None when it should not be."""

    def __init__(self, message: str = "Unexpected None Value"):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f"{self.message}"


class PermissionDenied(Exception):
    """
    This exception is raised when a user tries to access a resource that they do not have permission to access.
    """

    pass


class RecursiveRecipe(Exception):
    """
    This exception is raised when a recipe references itself, either directly or indirectly.
    """

    pass


class SlugError(Exception):
    """
    This exception is raised when the recipe name generates an invalid slug.
    """

    pass


class MissingRequiredData(Exception):
    """
    This exception is raised when a full-replacement update is missing data that the
    resource cannot exist without.
    """

    pass


class NoEntryFound(Exception):
    """
    This exception is raised when a user tries to access a resource that does not exist.
    """

    pass


class MealPlanEntriesChanged(Exception):
    """
    This exception is raised when meal plan entries change during a reorder operation.
    """

    pass


class MealPlanEntryOfOtherUser(PermissionDenied):
    """
    This exception is raised when somebody who may not manage the household would change, move or remove
    a meal plan entry that another user entered
    """

    pass


class MealPlanClosed(Exception):
    """
    This exception is raised when something would change a day on which a household's meal plan is closed
    """

    pass


class MealPlanEntryNotInBin(Exception):
    """
    This exception is raised when a household's bin has no entry with the requested id
    """

    pass


class MealPlanEntryNotRestorable(Exception):
    """
    This exception is raised when a binned entry can't be put back as it was
    """

    pass


class OpenAIServiceError(Exception):
    """
    This exception is raised when there is an error communicating with OpenAI services.
    """

    pass


class RateLimitError(Exception):
    """
    This exception is raised when an external API returns a rate limit (429) error.
    """

    pass


class VideoDownloadError(Exception):
    """
    This exception is raised when there is an error downloading or processing a video.
    """

    pass


def me
... [10256 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; cat mealie/db/models/household/household.py mealie/db/models/group/group.py; grep -rn "household" mealie/services/household_services/household_service.py | head; grep -rn "def delete\|Household" mealie/routes/admin/admin_management_households.py mealie/routes/admin/admin_management_groups.py | head -20; grep -n "recipe_id\|meal" mealie/services/recipe/recipe_service.py | head -30; grep -rn "GroupMealPlan\b" mealie --include=*.py | grep -v "alembic\|repository_meals\|schema" 
````
<details><summary>result, 15354 chars</summary>

````
from typing import TYPE_CHECKING

import sqlalchemy as sa
import sqlalchemy.orm as orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import AutoInitOptions, auto_init
from .._model_utils.guid import GUID
from ..recipe.ingredient import households_to_ingredient_foods
from ..recipe.tool import households_to_tools
from .household_to_recipe import HouseholdToRecipe

if TYPE_CHECKING:
    from ..group import Group
    from ..recipe import IngredientFoodModel, RecipeModel, Tool
    from ..users import User
    from . import (
        CookBook,
        GroupEventNotifierModel,
        GroupInviteToken,
        GroupRecipeAction,
        GroupWebhooksModel,
        HouseholdPreferencesModel,
    )


class Household(SqlAlchemyBase, BaseMixins):
    __tablename__ = "households"
    __table_args__ = (
        sa.UniqueConstraint("group_id", "name", name="household_name_group_id_key"),
        sa.UniqueConstraint("group_id", "slug", name="household_slug_group_id_key"),
    )

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    name: FilterableColumn[str] = mapped_column(sa.String, index=True, nullable=False)
    slug: FilterableColumn[str | None] = mapped_column(sa.String, index=True)

    invite_tokens: Mapped[list[GroupInviteToken]] = orm.relationship(
        "GroupInviteToken", back_populates="household", cascade="all, delete-orphan"
    )
    preferences: Mapped[HouseholdPreferencesModel] = orm.relationship(
        "HouseholdPreferencesModel",
        back_populates="household",
        uselist=False,
        single_parent=True,
        cascade="all, delete-orphan",
    )

    group_id: FilterableColumn[GUID] = mapped_column(GUID, sa.ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="households")
    users: Mapped[list[User]] = orm.relationship("User", back_populates="household")

    COMMON_ARGS = {
        "back_populates": "household",
        "cascade": "all, delete-orphan",
        "single_parent": True,
    }

    recipe_actions: Mapped[list[GroupRecipeAction]] = orm.relationship("GroupRecipeAction", **COMMON_ARGS)
    cookbooks: Mapped[list[CookBook]] = orm.relationship("CookBook", **COMMON_ARGS)

    webhooks: Mapped[list[GroupWebhooksModel]] = orm.relationship("GroupWebhooksModel", **COMMON_ARGS)
    group_event_notifiers: Mapped[list[
... [12854 more characters]
````
</details>

I've read the meal plan rules and code. Next I'm reading the copy and clear logic, then writing the spec nodes before the code.


**12. Bash** 
````
cd /work/mealie; sed -n 330,520p mealie/repos/repository_meals.py; sed -n 820,860p mealie/services/recipe/recipe_service.py; grep -n "household\|group_meal\|mealplan" mealie/routes/admin/admin_management_households.py | head; grep -n "def delete" -A25 mealie/services/household_services/household_service.py mealie/routes/admin/admin_management_households.py; ursus show MP-CLOSE POL-MP-OWNER POL-MP-ORDER; ursus context CP-COPY --checks | head -30
````
<details><summary>result, 18913 chars</summary>

````
            # a list is identified by its date and whether it holds week entries
            next_positions: dict[tuple[date, bool], int] = {}
            occupied: set[tuple[date, bool]] = set()
            for entry in targets:
                if entry not in removed:
                    key = (entry.date, entry.end_date is not None)
                    # entries are in position order, so the last one of a list wins
                    next_positions[key] = entry.position + 1
                    if data.mode is PlanEntryCopyMode.skip and not entry.suggested:
                        occupied.add(key)

            added_days = [
                source.date + offset
                for source in sources
                if (source.date + offset, source.end_date is not None) not in occupied
            ]
            # a closed day refuses before anything else does
            self.require_open(*added_days, *(entry.date for entry in removed))
            if not can_manage and any(entry.user_id != user_id for entry in removed):
                raise MealPlanEntryOfOtherUser

            copies: list[GroupMealPlan] = []
            for source in sources:
                new_date = source.date + offset
                is_week = source.end_date is not None
                key = (new_date, is_week)
                if key in occupied:
                    continue

                position = next_positions.get(key, 0)
                next_positions[key] = position + 1
                copies.append(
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

            for entry in removed:
                self.session.delete(entry)

            # day lists before week lists on each date
            copies.sort(key=lambda entry: (entry.date, entry.end_date is not None, entry.position))
            for entry in copies:
                self.session.add(entry)
            self.session.flush()

    
... [16413 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie; python3 - <<'E'
import json;d=json.load(open('mealie/lang/messages/en-US.json'))
print(d['mealplan']);print({k:v for k,v in d['notifications'].items() if 'mealplan' in k})
E
cat mealie/routes/households/controller_mealplan_rules.py | head -60; grep -n "meal\|households" mealie/services/backups_v2/alchemy_exporter.py | head; grep -rn "GroupMealPlanBin\|__tablename__" tests | head; sed -n 1,80p tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; grep -n "def user_tuple\|def h2_user\|def unique_user\b\|def g2_user" -B3 tests/fixtures/*.py; ls tests/unit_tests | head -30; grep -rln "alembic\|migration" tests | head
````
<details><summary>result, 10400 chars</summary>

````
{'no-recipes-match-your-rules': 'No recipes match your rules', 'not-your-entry': 'Only someone who manages the household can change, move, remove or restore meals that others entered', 'not-a-suggestion': 'This meal is already planned, so there is nothing to accept', 'shopping-list-not-found': 'Shopping list not found', 'not-in-bin': 'This meal is not in the bin', 'cannot-restore': "This meal can't be restored, because its recipe or the person who entered it is no longer there", 'plan-closed': 'The meal plan is closed for that day, so nothing on it can change', 'recipe-planned-on-closed-day': "This recipe is in the meal plan on a closed day, so it can't be deleted", 'user-has-meals-on-closed-days': "Meals of this user are on closed days of a meal plan, so the user can't be moved or deleted", 'recipe-planned-by-others': 'Someone else has put this in the meal plan, so only someone who manages the household can delete it', 'entry-type': {'breakfast': 'breakfast', 'lunch': 'lunch', 'dinner': 'dinner', 'side': 'side', 'snack': 'snack', 'drink': 'drink', 'dessert': 'dessert'}}
{'mealplan-entry-created': 'Meal plan entry created for {date} for {entry_type}', 'mealplan-entry-updated': 'Meal plan entry updated for {date} for {entry_type}', 'mealplan-entry-deleted': 'Meal plan entry deleted for {date} for {entry_type}', 'mealplan-range-entry-created': 'Meal plan entry created for {date} to {end_date} for {entry_type}', 'mealplan-range-entry-updated': 'Meal plan entry updated for {date} to {end_date} for {entry_type}', 'mealplan-range-entry-deleted': 'Meal plan entry deleted for {date} to {end_date} for {entry_type}', 'mealplan-entries-cleared': '{count} meal plan entry deleted for {date} to {end_date} | {count} meal plan entries deleted for {date} to {end_date}', 'mealplan-entries-copied': '{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}'}
from functools import cached_property

from fastapi import Depends
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.routers import UserAPIRouter
from mealie.schema import mapper
from mealie.schema.meal_plan.plan_rules import PlanRulesCreate, PlanRulesOut, PlanRulesPagination, PlanRulesSave
from mealie.schema.response.pagination import PaginationQuery

router = UserAPIRouter(prefix="/households
... [7900 more characters]
````
</details>

Now the spec nodes, written before any code.


**14. Bash** 
````
cd /work/mealie; set -e
T=tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
P="uv run --frozen pytest $T"
S="uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_swap.py"
ursus new feature MP-TEMPLATES --parent MEALPLAN --title "Meal plan templates" --text "A household keeps a good week and uses it again."
ursus new domain DOM-TEMPLATE --parent MP-TEMPLATES --title "Template: a saved stretch of the plan" \
 --text "A template has a name and belongs to one household. It holds its own copy of the planned meals of a stretch of days: for each the distance of its day from the first day of the stretch, whether it is a week meal, meal type, title, text, recipe, recipe scale and its place in the order of its day or week. It also remembers how many days the stretch has. What happens to the plan later does not change it. A name is used once per household. Every member of the household may list, save, apply and delete its templates, whoever saved them." \
 --constraint "Surrounding spaces are not part of a name, a name that is then empty is refused with 422, and names that differ in upper and lower case are different names." \
 --constraint "A meal whose recipe has been deleted is not put into the plan any more; the other meals of the template are." \
 --link depends_on:DOM-ENTRY \
 --verification "$P -k 'copy_of_the_plan or names or household or deleted_recipe'" --assert "later changes to the plan leave the template as it was" --assert "a name once per household, another household may use it" --assert "names are trimmed, not empty, case matters" --assert "every member may use and delete templates of others, other households none" --assert "meals of a deleted recipe are left out"
ursus new behavior TPL-SAVE --parent MP-TEMPLATES --title "Saving a stretch as a template" \
 --text "POST /api/households/mealplans/templates with name, startDate and endDate (both included) saves what is planned on these days of the household's plan and answers 201 with id, name and mealCount, the number of meals saved. A week meal belongs to the stretch when its week starts in it. A stretch without meals can be saved. A name the household already uses answers 409." \
 --link implements:DOM-TEMPLATE --link depends_on:POL-MP-RANGE --link depends_on:POL-MP-PLANNED \
 --verification "$P -k 'save or copy_of_the_plan or names'" --assert "201 with id, name, mealCount" --assert "suggestions and meals outside the stretch are not saved" --assert "week meals by their start" --assert "a stretch over 31 days or ending before it starts answers 422" --assert "409 with a message for a used name" --assert "an empty stretch can be saved"
ursus new behavior TPL-MANAGE --parent MP-TEMPLATES --title "Listing and deleting templates" \
 --text "GET /api/households/mealplans/templates answers with items, the id and name of the household's templates, ordered by name without regard to case. DELETE on templates/{id} removes one and answers 200
... [3346 more characters]
````
<details><summary>result, 2641 chars</summary>

````
created nodes/features/MP-TEMPLATES.json
created nodes/domains/DOM-TEMPLATE.json
created nodes/behaviors/TPL-SAVE.json
created nodes/behaviors/TPL-MANAGE.json
created nodes/behaviors/TPL-APPLY.json
created nodes/behaviors/MP-SWAP.json
ok: 0 error(s), 0 warning(s)
Changed: MP-TEMPLATES, DOM-TEMPLATE, TPL-SAVE, TPL-MANAGE, TPL-APPLY, MP-SWAP
Changed, but not in what they say: MEALPLAN, MP-ENTRIES
Nothing else is reached.

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

MP-TEMPLATES [feature]: Meal plan templates (in MEALPLAN)
DOM-TEMPLATE [domain]: Template: a saved stretch of the plan (in MP-TEMPLATES, depends_on DOM-ENTRY)
TPL-SAVE [behavior]: Saving a stretch as a template (in MP-TEMPLATES, depends_on POL-MP-PLANNED, depends_on POL-MP-RANGE, implements DOM-TEMPLATE)
TPL-MANAGE [behavior]: Listing and deleting templates (in MP-TEMPLATES, implements DOM-TEMPLATE)
TPL-APPLY [behavior]: Applying a template (in MP-TEMPLATES, depends_on POL-MP-BIN, depends_on POL-MP-BOUGHT, depends_on POL-MP-CLOSED, depends_on POL-MP-OTHERS, implements DOM-TEMPLATE)
MP-SWAP [behavior]: Swapping two days (in MP-ENTRIES, depends_on POL-MP-CLOSED, depends_on POL-MP-OTHERS, implements DOM-ENTRY)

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
- POL-MP-C
... [141 more characters]
````
</details>

Rules all reach the new nodes. Now the code: models, migration, schemas, repository and routes.


**15. Bash** 
````
cd /work/mealie; cat > /tmp/edit.py <<'E'
import pathlib
def sub(f, old, new, count=1):
    p=pathlib.Path(f); s=p.read_text(); assert s.count(old)==count, (f,old,s.count(old)); p.write_text(s.replace(old,new))

m='mealie/db/models/household/mealplan.py'
sub(m, "class GroupMealPlanBin(SqlAlchemyBase, BaseMixins):", '''class GroupMealPlanTemplate(SqlAlchemyBase, BaseMixins):
    """A copy of a stretch of a household's plan, to put into the plan again"""

    __tablename__ = "group_meal_plan_templates"
    __table_args__ = (UniqueConstraint("household_id", "name", name="meal_plan_template_household_id_name_key"),)

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    household_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("households.id"), nullable=False, index=True)
    name: FilterableColumn[str] = mapped_column(String, nullable=False)
    day_count: Mapped[int] = mapped_column(Integer, nullable=False)
    """How many days the saved stretch has, with or without meals"""

    meals: Mapped[list[GroupMealPlanTemplateMeal]] = orm.relationship(
        "GroupMealPlanTemplateMeal",
        cascade="all, delete-orphan",
        order_by="GroupMealPlanTemplateMeal.day_offset, GroupMealPlanTemplateMeal.is_week, "
        "GroupMealPlanTemplateMeal.position",
    )

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlanTemplateMeal(SqlAlchemyBase, BaseMixins):
    __tablename__ = "group_meal_plan_template_meals"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    template_id: Mapped[GUID] = mapped_column(
        GUID, ForeignKey("group_meal_plan_templates.id"), nullable=False, index=True
    )

    day_offset: Mapped[int] = mapped_column(Integer, nullable=False)
    """Days from the first day of the saved stretch"""
    is_week: Mapped[bool] = mapped_column(Boolean, nullable=False)
    position: Mapped[int] = mapped_column(Integer, nullable=False)
    """Order within the day or week"""
    entry_type: Mapped[str] = mapped_column(String, nullable=False)
    title: Mapped[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(String, nullable=False)
    recipe_id: Mapped[GUID | None] = mapped_column(GUID)
    """No foreign key: the meal of a deleted recipe is left out when the template is applied"""
    recipe_scale: Mapped[float] = mapped_column(Float, nullable=False)


class GroupMealPlanBin(SqlAlchemyBase, BaseMixins):''')

sub('mealie/db/models/household/__init__.py', "from .mealplan import GroupMealPlan, GroupMealPlanBin, GroupMealPlanRules", '''from .mealplan import (
    GroupMealPlan,
    GroupMealPlanBin,
    GroupMealPlanRules,
    GroupMealPlanTemplate,
    GroupMealPlanTemplateMeal,
)''')
sub('mealie/db/models/household/__init__.py', '    "GroupMealPlanRules",\n', '    "GroupMealPlanRules",\n    "Gro
... [24009 more characters]
````
<details><summary>result, 1989 chars</summary>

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
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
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
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-ENTRIES.json
?? mealie/alembic/versions/2026-12-29-00.00.00_5f1d9b3a7c42_add_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/plan_templates.py
?? specgraph/nodes/behaviors/MP-SWAP.json
?? specgraph/nodes/behaviors/TPL-APPLY.json
?? specgraph/nodes/behaviors/TPL-MANAGE.json
?? specgraph/nodes/behaviors/TPL-SAVE.json
?? specgraph/nodes/domains/DOM-TEMPLATE.json
?? specgraph/nodes/features/MP-TEMPLATES.json
````
</details>

**16. Bash** 
````
cd /work/mealie; git diff mealie/schema/user/__init__.py mealie/schema/meal_plan/__init__.py | head -60; cat dev/code-generation/main.py; sed -n 180,250p dev/code-generation/gen_ts_types.py; ls frontend/node_modules 2>/dev/null | head -2; which pnpm json2ts npx
````
<details><summary>result (error), 6545 chars</summary>

````
Exit code 1
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 61356d9..4c97645 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -17,6 +17,8 @@ from .new_meal import (
     PlanEntrySave,
     PlanEntryShoppingCreate,
     PlanEntryShoppingOut,
+    PlanEntrySwap,
+    PlanEntrySwapOut,
     PlanEntryType,
     PlanEntryUpdate,
     PlanSummaryOut,
@@ -24,6 +26,14 @@ from .new_meal import (
     RandomPlanEntryCreate,
 )
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
+from .plan_templates import (
+    PlanTemplateApply,
+    PlanTemplateApplyOut,
+    PlanTemplateCreate,
+    PlanTemplateList,
+    PlanTemplateOut,
+    PlanTemplateSummary,
+)
 
 __all__ = [
     "PlanRulesCreate",
@@ -48,10 +58,18 @@ __all__ = [
     "PlanEntrySave",
     "PlanEntryShoppingCreate",
     "PlanEntryShoppingOut",
+    "PlanEntrySwap",
+    "PlanEntrySwapOut",
     "PlanEntryType",
     "PlanEntryUpdate",
     "PlanSummaryOut",
     "PlanSummaryRecipe",
     "RandomPlanEntryCreate",
+    "PlanTemplateApply",
+    "PlanTemplateApplyOut",
+    "PlanTemplateCreate",
+    "PlanTemplateList",
+    "PlanTemplateOut",
+    "PlanTemplateSummary",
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
        "schema": (gen_py_schema_exports.main, "schema exports")
... [4045 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie; git checkout mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py; ls -la frontend/app/lib/api/types/meal-plan.ts; grep -n "PlanEntryClearOut\|PlanEntrySwap\|PlanTemplate" -A4 frontend/app/lib/api/types/meal-plan.ts | head -30; git check-ignore -v frontend/app/lib/api/types/meal-plan.ts; uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iv "^ " | head -30; cat frontend/package.json | grep -n "lint\|json"
````
<details><summary>result, 3013 chars</summary>

````
Updated 8 paths from the index
-rw-r--r-- 1 root root 5302 Dec 25 17:22 frontend/app/lib/api/types/meal-plan.ts
102:export interface PlanEntryClearOut {
103-  mealCount: number;
104-}
105-export interface PlanEntryCopyCreate {
106-  startDate: string;
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[17:50:55] INFO     python-dotenv could not find configuration file   main.py:69
INFO     2026-12-25T17:50:55 - Generating frontend types...
WARNING  2026-12-25T17:50:55 - Secrets directory '/run/secrets' does not exist
WARNING  2026-12-25T17:50:55 - Secrets directory '/run/secrets' does not exist
ERROR    2026-12-25T17:50:55 - Module Error: /work/mealie/mealie/schema/user
Traceback (most recent call last):
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
ERROR    2026-12-25T17:50:55 - Module Error: /work/mealie/mealie/schema/user
Traceback (most recent call last):
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
ERROR    2026-12-25T17:50:55 - Module Error: /work/mealie/mealie/schema/recipe
Traceback (most recent call last):
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
ERROR    2026-12-25T17:50:55 - Module Error: /work/mealie/mealie/schema/recipe
Traceback (most recent call last):
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
ERROR    2026-12-25T17:50:55 - Module Error: /work/mealie/mealie/schema/response
Traceback (most recent call last):
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
ERROR    2026-12-25T17:50:55 - Module Error: /work/mealie/mealie/schema/response
Traceback (most recent call last):
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
ERROR    2026-12-25T17:50:55 - Module Error: /work/mealie/mealie/schema/analytics
Traceback (most recent call last):
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
ERROR    2026-12-25T17:50:55 - Module Error: /work/mealie/mealie/schema/analytics
Traceback (most recent call last):
10:    "lint:js": "eslint .",
11:    "lint:security": "node eslint-rules/check-se
... [513 more characters]
````
</details>

The TypeScript type generator needs `json2ts`, which isn't installed. I'll check whether it can be fetched into a temporary folder.


**18. Bash** 
````
cd /work/mealie; mkdir -p .tmptools && cd .tmptools && timeout 90 npm i json-schema-to-typescript --no-audit --no-fund 2>&1 | tail -3; ls node_modules/.bin | head
````
<details><summary>result, 51 chars</summary>

````
added 15 packages in 922ms
js-yaml
json2ts
prettier
````
</details>

**19. Bash** 
````
cd /work/mealie/frontend && git status --short . ; (timeout 400 pnpm install --frozen-lockfile 2>&1 | tail -8); git -C /work/mealie status --short | grep -v "^ M mealie\|??"
````
<details><summary>result, 252 chars</summary>

````
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Already up to date
Done in 358ms using pnpm v11.28.12
 M specgraph/graph.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-ENTRIES.json
````
</details>

Frontend dependencies turn out to be installed already, so only `json2ts` is missing.


**20. Bash** 
````
cd /work/mealie; PATH=$PWD/.tmptools/node_modules/.bin:$PATH PRODUCTION=false uv run --frozen python dev/code-generation/main.py 2>&1 | grep -E "ERROR|Error|error|Exception|✅|❌|Fail|fail" | head -20; git status --short
````
<details><summary>result, 2840 chars</summary>

````
                             [ErrorResponse,                                    
                             [DateError,                                        
                             DateTimeError,                                     
                             DurationError,                                     
                             TimeError]                                         
Found 13 errors (13 fixed, 0 remaining).
Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
[ELIFECYCLE] Command failed with exit code 1.
[ELIFECYCLE] Command failed with exit code 1.
    raise CalledProcessError(retcode, process.args,
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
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
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-ENTRIES.json
?? .tmptools/
?? mealie/alembic/versions/2026-12-29-00.00.00_5f1d9b3a7c42_add_meal_plan_templates.py
?? mealie/routes/households/co
... [340 more characters]
````
</details>

**21. Bash** 
````
cd /work/mealie; git checkout mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py; (cd frontend && timeout 300 pnpm exec nuxt prepare 2>&1 | tail -3); PATH=$PWD/.tmptools/node_modules/.bin:$PATH PRODUCTION=false uv run --frozen python dev/code-generation/main.py 2>&1 | grep -E "Error|Traceback" | head -5; git checkout mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py; git status --short | grep -v specgraph; git diff frontend tests/utils
````
<details><summary>result, 4019 chars</summary>

````
Updated 8 paths from the index
(Use node --trace-warnings ... to show where the warning was created)

* Types generated in .nuxt.
                             [ErrorResponse,                                    
                             [DateError,                                        
                             DateTimeError,                                     
                             DurationError,                                     
                             TimeError]                                         
Updated 8 paths from the index
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M tests/utils/api_routes/__init__.py
?? .tmptools/
?? mealie/alembic/versions/2026-12-29-00.00.00_5f1d9b3a7c42_add_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/plan_templates.py
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 5eb8ef0..edae126 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -151,6 +151,13 @@ export interface PlanEntryShoppingCreate {
 export interface PlanEntryShoppingOut {
   mealCount: number;
 }
+export interface PlanEntrySwap {
+  firstDate: string;
+  secondDate: string;
+}
+export interface PlanEntrySwapOut {
+  mealCount: number;
+}
 export interface PlanEntryUpdate {
   date: string;
   endDate?: string | null;
@@ -206,6 +213,31 @@ export interface PlanSummaryRecipe {
   name: string;
   count: number;
 }
+export interface PlanTemplateApply {
+  startDate: string;
+  replace?: boolean;
+}
+export interface PlanTemplateApplyOut {
+  created: PlanEntryOut[];
+  mealCount: number;
+}
+export interface PlanTemplateCreate {
+  name: string;
+  startDate: string;
+  endDate: string;
+}
+export interface PlanTemplateList {
+  items: PlanTemplateSummary[];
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
  
... [1519 more characters]
````
</details>

Generation is clean and only the expected files changed. Removing the temporary tool folder, then writing the tests.


**22. Bash** 
````
cd /work/mealie; rm -rf .tmptools
cat >> /work/handoff/worklog.md <<'E'
# Work log

- **Code generation needs `json2ts`, which is not installed** (minor). `dev/code-generation/main.py` failed per module and then in `pnpm lint --fix`. Installed `json-schema-to-typescript` into a temporary folder in the repo, ran `nuxt prepare` for ESLint, removed the folder afterwards.
- **The schema export generator rewrote 8 unrelated `mealie/schema/*/__init__.py`** (minor). Import order in `__all__` changed without any schema change there. Wanted a no-op for untouched modules; reverted them by hand with `git checkout`.
E
cat > tests/integration_tests/user_household_tests/test_group_mealplan_templates.py <<'E'
from datetime import date, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.services.event_bus_service.event_types import EventTypes
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

from .test_group_mealplan_bin import (
    add,
    bin_of,
    close,
    create_recipe,
    ids,
    plan,
    record_events,
    refused,
    set_manager,
    week,
)

# The tests share a household, so each one works on its own year

TEMPLATES = api_routes.households_mealplans_templates


@pytest.fixture
def users(api_client: TestClient, user_tuple: list[TestUser]):
    """A manager and an ordinary member of the same household"""
    manager, member = user_tuple
    set_manager(manager, True)
    set_manager(member, False)
    yield manager, member
    close(api_client, manager, None)


def day(start: date, offset: int) -> date:
    return start + timedelta(days=offset)


def save(api_client: TestClient, user: TestUser, first: date, last: date, name: str | None = None):
    body = {"name": name or random_string(), "startDate": str(first), "endDate": str(last)}
    return api_client.post(TEMPLATES, json=body, headers=user.token)


def saved(api_client: TestClient, user: TestUser, first: date, last: date, name: str | None = None) -> dict:
    response = save(api_client, user, first, last, name)
    assert response.status_code == 201, response.text
    return response.json()


def apply(api_client: TestClient, user: TestUser, template: dict | str, start: date, **fields):
    template_id = template if isinstance(template, str) else template["id"]
    url = api_routes.households_mealplans_templates_item_id_apply(template_id)
    return api_client.post(url, json={"startDate": str(start), **fields}, headers=user.token)


def applied(api_client: TestClient, user: TestUser, template: dict, start: date, **fields) -> list[dict]:
    response = apply(api_client, user, template, start, **fields)
    assert response.status_code == 201, response.text
    body = response.json()
    assert body["mealCount"] == len(body["created"])
    return body["created"]


def remove_template(api_client: TestClient, user: TestUser, template: dict | str):
    template_id
... [17551 more characters]
````
<details><summary>result, 4832 chars</summary>

````
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T17:52:35: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T17:52:35: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T17:52:35: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T17:52:35: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T17:52:35: Running u
... [2332 more characters]
````
</details>

**23. Bash** 
````
cd /work/mealie; uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan_templates.py tests/integration_tests/user_household_tests/test_group_mealplan_swap.py 2>&1 | grep -E "passed|failed|FAILED|^E " | head -40
````
<details><summary>result, 143 chars</summary>

````
E   ImportError: attempted relative import with no known parent package
E   ImportError: attempted relative import with no known parent package
````
</details>

**24. Bash** 
````
cd /work/mealie; sed -i 's/^from \.test_group_mealplan_bin import/from tests.integration_tests.user_household_tests.test_group_mealplan_bin import/' tests/integration_tests/user_household_tests/test_group_mealplan_{templates,swap}.py; grep -rn "^from tests.integration_tests\|^from tests.unit" tests | head -3; ruff_files="tests/integration_tests/user_household_tests/test_group_mealplan_templates.py tests/integration_tests/user_household_tests/test_group_mealplan_swap.py"; uv run --frozen pytest -n 3 $ruff_files 2>&1 | grep -E "passed|failed|^FAILED|^E " | head -40
````
<details><summary>result, 2441 chars</summary>

````
tests/integration_tests/user_household_tests/test_group_mealplan_swap.py:9:from tests.integration_tests.user_household_tests.test_group_mealplan_bin import add, close, plan, record_events, refused, set_manager, week
tests/integration_tests/user_household_tests/test_group_mealplan_templates.py:12:from tests.integration_tests.user_household_tests.test_group_mealplan_bin import (
E           AttributeError: 'GroupMealplanTemplateController' object has no attribute 'publish_event'
E           AttributeError: 'GroupMealplanTemplateController' object has no attribute 'publish_event'
E           AttributeError: 'GroupMealplanTemplateController' object has no attribute 'publish_event'
E           AttributeError: 'GroupMealplanTemplateController' object has no attribute 'publish_event'
E           AttributeError: 'GroupMealplanTemplateController' object has no attribute 'publish_event'
E           AttributeError: 'GroupMealplanTemplateController' object has no attribute 'publish_event'
E           AttributeError: 'GroupMealplanTemplateController' object has no attribute 'publish_event'
E           AttributeError: 'GroupMealplanTemplateController' object has no attribute 'publish_event'
E           AttributeError: 'GroupMealplanTemplateController' object has no attribute 'publish_event'
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_template_is_a_copy_of_the_plan
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_keeps_meals_distances_and_order
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_appends_after_what_is_there
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_does_not_carry_bought_over
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_leaves_out_meals_of_a_deleted_recipe
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_with_a_date_too_late
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_replace_clears_the_whole_stretch
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_refusals_change_nothing
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_apply_notifies_once
9 failed, 11 passed in 13.67s
````
</details>

**25. Bash** 
````
cd /work/mealie; f=mealie/routes/households/controller_mealplan_templates.py; sed -i 's/base_controllers import BaseUserController/base_controllers import BaseCrudController/; s/GroupMealplanTemplateController(BaseUserController)/GroupMealplanTemplateController(BaseCrudController)/' $f; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_{templates,swap}.py 2>&1 | grep -E "passed|failed|^FAILED|^E " | head -30
````
<details><summary>result, 19 chars</summary>

````
20 passed in 12.84s
````
</details>

**26. Bash** 
````
cd /work/mealie; cat >> tests/integration_tests/user_household_tests/test_group_mealplan_templates.py <<'E'


def test_a_household_with_templates_can_be_deleted(api_client: TestClient, admin_user: TestUser):
    group_id = api_client.get(api_routes.users_self, headers=admin_user.token).json()["groupId"]
    household = api_client.post(
        api_routes.admin_households, json={"name": random_string(), "groupId": group_id}, headers=admin_user.token
    ).json()
    with session_context() as session:
        session.add(
            GroupMealPlanTemplate(
                session=session, group_id=group_id, household_id=household["id"], name="left behind", day_count=1
            )
        )
        session.commit()

    response = api_client.delete(api_routes.admin_households_item_id(household["id"]), headers=admin_user.token)

    assert response.status_code == 200, response.text
    with session_context() as session:
        query = select(GroupMealPlanTemplate).where(GroupMealPlanTemplate.household_id == UUID(household["id"]))
        assert session.scalars(query).all() == []
E
python3 - <<'E'
import pathlib
p=pathlib.Path('tests/integration_tests/user_household_tests/test_group_mealplan_templates.py'); s=p.read_text()
s=s.replace("from uuid import uuid4\n","from uuid import UUID, uuid4\n").replace("from fastapi.testclient import TestClient\n\nfrom mealie.services","from fastapi.testclient import TestClient\nfrom sqlalchemy import select\n\nfrom mealie.db.db_setup import session_context\nfrom mealie.db.models.household import GroupMealPlanTemplate\nfrom mealie.services")
p.write_text(s)
E
ursus edit DOM-TEMPLATE --constraint "Templates go when their household is deleted." --assert "a household with templates can be deleted and takes them along" 2>&1 | tail -2
ursus edit DOM-TEMPLATE --replace "copy_of_the_plan or names or household or deleted_recipe" "copy_of_the_plan or names or household or deleted_recipe or list_and_delete" 2>&1 | tail -2
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5; git status --short | grep -v specgraph
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/test_auto_init_config.py tests/unit_tests/test_exceptions.py tests/integration_tests/admin_tests tests/integration_tests/user_group_tests tests/unit_tests/repository_tests tests/unit_tests/schema_tests 2>&1 | grep -E "passed|failed|^FAILED" | tail -20
````
<details><summary>result, 1766 chars</summary>

````
edited
edited
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 726 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_meals.py:1:1: I001 [*] Import block is un-sorted or un-formatted
tests/integration_tests/user_household_tests/test_group_mealplan_swap.py:1:1: I001 [*] Import block is un-sorted or un-formatted
tests/integration_tests/user_household_tests/test_group_mealplan_templates.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 3 errors.
[*] 3 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 498 source files
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-29-00.00.00_5f1d9b3a7c42_add_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/plan_templates.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_swap.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
818 passed, 1 skipped in 45.89s
````
</details>

**27. Bash** 
````
cd /work/mealie; uv run --frozen ruff check --fix mealie tests 2>&1 | tail -2; uv run --frozen ruff format --check mealie tests 2>&1 | tail -1; sed -n 70,240p mealie/services/backups_v2/alchemy_exporter.py
````
<details><summary>result, 7154 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 3 errors (3 fixed, 0 remaining).
727 files already formatted
        "created_at",
        "update_at",
        "date_updated",
        "timestamp",
        "expires_at",
        "locked_at",
        "last_made",
        "completed_date",
        "tokens_valid_after",
    }
    """Column names restored back into datetimes. Anything stored as a `NaiveDateTime` and missing
    here comes back from a backup as a string; `test_every_datetime_column_survives_a_backup` guards
    against forgetting to add one."""
    look_for_date = {"date_added", "date", "end_date", "mealplan_closed_until"}
    look_for_time = {"scheduled_time"}

    class DateTimeParser(BaseModel):
        date: datetime.date | None = None
        dt: datetime.datetime | None = None
        time: datetime.time | None = None

    def __init__(self, connection_str: str) -> None:
        super().__init__()

        self.connection_str = connection_str
        self.engine = create_engine(connection_str)
        self.meta = MetaData()
        self.session_maker = sessionmaker(bind=self.engine)

    @staticmethod
    def is_uuid(value: Any) -> bool:
        try:
            uuid.UUID(value)
            return True
        except ValueError:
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
                    # convert the data to the current
... [4654 more characters]
````
</details>

The feature tests, lint and type checks are clean. One fix before the mutation checks: restoring a backup on PostgreSQL doesn't reset integer ID sequences, so I'm giving template meals a GUID key.


**28. Bash** 
````
cd /work/mealie; python3 - <<'E'
import pathlib
def sub(f,o,n):
    p=pathlib.Path(f); s=p.read_text(); assert s.count(o)==1,(o,s.count(o)); p.write_text(s.replace(o,n))
sub('mealie/db/models/household/mealplan.py', '''    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    template_id''', '''    # not a number, whose sequence on PostgreSQL would fall behind when a backup is restored
    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    template_id''')
sub('mealie/alembic/versions/2026-12-29-00.00.00_5f1d9b3a7c42_add_meal_plan_templates.py', '''        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("template_id"''', '''        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
        sa.Column("template_id"''')
E
cat >> tests/integration_tests/user_household_tests/test_group_mealplan_templates.py <<'E'


def test_template_survives_a_backup(api_client: TestClient, users):
    manager, _ = users
    start = date(2215, 3, 1)
    recipe_id, _slug = create_recipe(api_client, manager)
    add(api_client, manager, start, recipeId=recipe_id, recipeScale=3)
    add(api_client, manager, start, title="week", **week(start))
    template = saved(api_client, manager, start, start)
    backup = AlchemyExporter(get_app_settings().DB_URL)
    dump = backup.dump()

    backup.drop_all()
    backup.restore(dump)

    created = applied(api_client, manager, template, date(2215, 6, 1))
    assert sorted((e["recipeId"], e["recipeScale"], e["endDate"] is not None) for e in created) == sorted(
        [(recipe_id, 3, False), (None, 1, True)]
    )
E
sed -i 's/^from mealie.db.db_setup import session_context$/from mealie.core.config import get_app_settings\nfrom mealie.db.db_setup import session_context/; s/^from mealie.db.models.household import GroupMealPlanTemplate$/from mealie.db.models.household import GroupMealPlanTemplate\nfrom mealie.services.backups_v2.alchemy_exporter import AlchemyExporter/' tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
uv run --frozen ruff check --fix mealie tests; uv run --frozen ruff format mealie tests
# mutation checks
cat > /tmp/mut.py <<'E'
import pathlib, subprocess
R='mealie/repos/repository_meals.py'; S='mealie/schema/meal_plan/plan_templates.py'; C='mealie/routes/households/controller_mealplan_templates.py'; M='mealie/db/models/household/mealplan.py'; H='mealie/db/models/household/household.py'
T='tests/integration_tests/user_household_tests/test_group_mealplan_templates.py'; W='tests/integration_tests/user_household_tests/test_group_mealplan_swap.py'
muts=[
 ('save suggestions',R,"            if not entry.suggested\n        ]\n        template","        ]\n        template",T),
 ('save order',R,"                position=position,\n                entry_type=entry.entry_type","                position=-position,\n                entry_type=entry.entry_type",T),
 ('name check',R,"        if self.session.scalar(name_taken) is 
... [4457 more characters]
````
<details><summary>result, 1129 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
727 files left unchanged
E       TypeError: '<' not supported between instances of 'NoneType' and 'str'
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_template_survives_a_backup
1 failed, 21 passed in 14.27s
Command did not complete within its 600s timeout and was moved to the background (ID: bq0435xo5). Output is being written to: /tmp/claude-0/-work-mealie/3d11392f-5d82-4248-a9db-c13d38ad5090/tasks/bq0435xo5.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /work/mealie; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

The new backup test has a bug: it sorts `None` against a string. That would make every mutant look caught, so I'm stopping the run and fixing it first.


**29. ToolSearch** 
````
{
 "query": "select:TaskStop"
}
````
<details><summary>result, 16 chars</summary>

````
[tool_reference]
````
</details>

**30. TaskStop** 
````
{
 "task_id": "bq0435xo5"
}
````
<details><summary>result, 1781 chars</summary>

````
{"message":"Successfully stopped task: bq0435xo5 (cd /work/mealie; python3 - <<'E'\nimport pathlib\ndef sub(f,o,n):\n    p=pathlib.Path(f); s=p.read_text(); assert s.count(o)==1,(o,s.count(o)); p.write_text(s.replace(o,n))\nsub('mealie/db/models/household/mealplan.py', '''    id: Mapped[int] = mapped_column(Integer, primary_key=True)\n    template_id''', '''    # not a number, whose sequence on PostgreSQL would fall behind when a backup is restored\n    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, def\n\n... [6696 characters truncated] ...\n\nes()[-1], flush=True)\nE\nuv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_{templates,swap}.py 2>&1 | grep -E \"passed|failed|^FAILED|^E \" | head; timeout 590 uv run --frozen python /tmp/mut.py 2>&1 | grep -v UV_NATIVE; git status --short | grep -v specgraph)","task_id":"bq0435xo5","task_type":"local_bash","command":"cd /work/mealie; python3 - <<'E'\nimport pathlib\ndef sub(f,o,n):\n    p=pathlib.Path(f); s=p.read_text(); assert s.count(o)==1,(o,s.count(o)); p.write_text(s.replace(o,n))\nsub('mealie/db/models/household/mealplan.py', '''    id: Mapped[int] = mapped_column(Integer, primary_key=True)\n    template_id''', '''    # not a number, whose sequence on PostgreSQL would fall behind when a backup is restored\n    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)\n    template_id'''\n\n... [6657 characters truncated] ...\n\nnes()[-1], flush=True)\nE\nuv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_{templates,swap}.py 2>&1 | grep -E \"passed|failed|^FAILED|^E \" | head; timeout 590 uv run --frozen python /tmp/mut.py 2>&1 | grep -v UV_NATIVE; git status --short | grep -v specgraph"}
````
</details>

**31. Bash** 
````
cd /work/mealie; cat /tmp/claude-0/-work-mealie/3d11392f-5d82-4248-a9db-c13d38ad5090/tasks/bq0435xo5.output; git status --short; git diff --stat
````
<details><summary>result, 2704 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
727 files left unchanged
E       TypeError: '<' not supported between instances of 'NoneType' and 'str'
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_template_survives_a_backup
1 failed, 21 passed in 14.27s

[killed]
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/households/__init__.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M specgraph/graph.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-ENTRIES.json
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-29-00.00.00_5f1d9b3a7c42_add_meal_plan_templates.py
?? mealie/routes/households/controller_mealplan_templates.py
?? mealie/schema/meal_plan/plan_templates.py
?? specgraph/nodes/behaviors/MP-SWAP.json
?? specgraph/nodes/behaviors/TPL-APPLY.json
?? specgraph/nodes/behaviors/TPL-MANAGE.json
?? specgraph/nodes/behaviors/TPL-SAVE.json
?? specgraph/nodes/domains/DOM-TEMPLATE.json
?? specgraph/nodes/features/MP-TEMPLATES.json
?? tests/integration_tests/user_household_tests/test_group_mealplan_swap.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
 frontend/app/lib/api/types/meal-plan.ts         |  32 +++
 mealie/core/exceptions.py                       |  24 +++
 mealie/db/models/household/__init__.py          |  10 +-
 mealie/db/models/household/household.py         |   5 +
 mealie/db/models/household/mealplan.py          |  47 +++++
 mealie/lang/messages/en-US.json                 |   5 +-
 mealie/repos/repository_meals.py                | 253 ++++++++++++++++++++++--
 mealie/routes/households/__init__.py            |   4 +-
 mealie/routes/households/controller_mealplan.py |  16 ++
 mealie/schema/meal_plan/__init__.py             |  18 ++
 mealie/schema/meal_plan/new_meal.py             |  10 +
 specgraph/graph.json                            |  30 +++
 specgraph/nodes/featur
... [204 more characters]
````
</details>

The run was killed partway, so a mutant could still be in the source. Checking that every original line is back.


**32. Bash** 
````
cd /work/mealie; python3 - <<'E'
import pathlib
src=pathlib.Path('/tmp/mut.py').read_text().split("for name,f,o,n,t in muts:")[0]
g={}; exec(src,g)
for name,f,o,n,t in g['muts']:
    c=pathlib.Path(f).read_text().count(o)
    if c!=1: print('NOT ORIGINAL', name, f, c)
print('checked', len(g['muts']))
E
sed -i 's/    assert sorted((e\["recipeId"\], e\["recipeScale"\], e\["endDate"\] is not None) for e in created) == sorted(/    assert {(e["recipeId"], e["recipeScale"], e["endDate"] is not None) for e in created} == {/; s/        \[(recipe_id, 3, False), (None, 1, True)\]$/        (recipe_id, 3, False),\n        (None, 1, True),/' tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
python3 - <<'E'
import pathlib
p=pathlib.Path('tests/integration_tests/user_household_tests/test_group_mealplan_templates.py'); s=p.read_text()
s=s.replace("        (None, 1, True),\n    )\n","        (None, 1, True),\n    }\n"); p.write_text(s)
E
uv run --frozen ruff format tests >/dev/null 2>&1; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_{templates,swap}.py 2>&1 | grep -E "passed|failed|^FAILED|^E " | head
````
<details><summary>result, 633 chars</summary>

````
NOT ORIGINAL swap count mealie/repos/repository_meals.py 0
checked 28
E       AssertionError: assert 4 == 3
E        +  where 4 = swapped(<starlette.testclient.TestClient object at 0x7feb04628980>, TestUser(email='r0jpjthlkh@fake.com', user_id=UUID('9f7ee207-23f2-4bc5-b750-0ee806f342dc'), username='5bau4y9itg', ful...TPO3WurZ6f_aBs1LlUWndGF_aXcNjemmr0'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7feb00e3f9d0>), datetime.date(2301, 3, 1), datetime.date(2301, 4, 1))
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_swap.py::test_swap_exchanges_the_days
1 failed, 21 passed in 15.45s
````
</details>

The "swap count" mutant was still in the source. Restoring it, then rerunning all the mutants in the background with a longer limit and a safe restore.


**33. Bash** 
````
cd /work/mealie; sed -i 's/planned_count = len(entries)$/planned_count = sum(not entry.suggested for entry in entries)/' mealie/repos/repository_meals.py; grep -n "planned_count = " mealie/repos/repository_meals.py; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan_{templates,swap}.py 2>&1 | tail -1
cat >> /work/handoff/worklog.md <<'E'
- **My own mutation-check script was killed at the tool's 10 min limit and left one mutant in the source** (minor, caught). Verified every mutated line against the original, restored it, and reran in the background.
E
sed -i "s/capture_output=True,text=True)/capture_output=True,text=True,timeout=200)/" /tmp/mut.py
````

**34. Bash** 
````
cd /work/mealie; uv run --frozen python /tmp/mut.py > /tmp/mut.log 2>&1
````
<details><summary>result, 185 chars</summary>

````
307:        planned_count = len(planned_ids)
456:        planned_count = sum(not entry.suggested for entry in entries)
[INFO|init_users|L62] 2026-12-25T18:06:13: Generating Default User
````
</details>
<details><summary>result, 380 chars</summary>

````
Command running in background with ID: bdkh788l2. Output is being written to: /tmp/claude-0/-work-mealie/3d11392f-5d82-4248-a9db-c13d38ad5090/tasks/bdkh788l2.output. You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /work/mealie; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**35. Bash** 
````
sleep 480; cat /tmp/mut.log
````
<details><summary>result, 1773 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
save suggestions CAUGHT [INFO|init_users|L62] 2026-12-25T18:06:38: Generating Default User
save order CAUGHT [INFO|init_users|L62] 2026-12-25T18:07:03: Generating Default User
name check SURVIVED [INFO|init_users|L62] 2026-12-25T18:07:28: Generating Default User
name check+constraint household CAUGHT [INFO|init_users|L62] 2026-12-25T18:07:52: Generating Default User
strip CAUGHT [INFO|init_users|L62] 2026-12-25T18:08:16: Generating Default User
range CAUGHT [INFO|init_users|L62] 2026-12-25T18:08:41: Generating Default User
sort SURVIVED [INFO|init_users|L62] 2026-12-25T18:09:05: Generating Default User
list scope CAUGHT [INFO|init_users|L62] 2026-12-25T18:09:30: Generating Default User
get scope CAUGHT [INFO|init_users|L62] 2026-12-25T18:09:54: Generating Default User
deleted recipe CAUGHT [INFO|init_users|L62] 2026-12-25T18:10:21: Generating Default User
append CAUGHT [INFO|init_users|L62] 2026-12-25T18:10:46: Generating Default User
replace span CAUGHT [INFO|init_users|L62] 2026-12-25T18:11:12: Generating Default User
replace keeps suggestions CAUGHT [INFO|init_users|L62] 2026-12-25T18:11:37: Generating Default User
apply closed CAUGHT [INFO|init_users|L62] 2026-12-25T18:12:02: Generating Default User
apply others CAUGHT [INFO|init_users|L62] 2026-12-25T18:12:26: Generating Default User
week kept CAUGHT [INFO|init_users|L62] 2026-12-25T18:12:50: Generating Default User
scale CAUGHT [INFO|init_users|L62] 2026-12-25T18:13:14: Generating Default User
too late CAUGHT [INFO|init_users|L62] 2026-12-25T18:13:38: Generating Default User
notify CAUGHT [INFO|init_users|L62] 2026-12-25T18:14:01: Generating Default User
````
</details>

**36. Bash** 
````
sleep 225; tail -9 /tmp/mut.log
````
<details><summary>result, 778 chars</summary>

````
household cascade CAUGHT [INFO|init_users|L62] 2026-12-25T18:14:25: Generating Default User
swap dates CAUGHT [INFO|init_users|L62] 2026-12-25T18:14:50: Generating Default User
swap week CAUGHT [INFO|init_users|L62] 2026-12-25T18:15:11: Generating Default User
swap scope CAUGHT [INFO|init_users|L62] 2026-12-25T18:15:32: Generating Default User
swap suggestions CAUGHT [INFO|init_users|L62] 2026-12-25T18:15:53: Generating Default User
swap count CAUGHT [INFO|init_users|L62] 2026-12-25T18:16:15: Generating Default User
swap closed CAUGHT [INFO|init_users|L62] 2026-12-25T18:16:36: Generating Default User
swap others CAUGHT [INFO|init_users|L62] 2026-12-25T18:16:58: Generating Default User
swap empty CAUGHT [INFO|init_users|L62] 2026-12-25T18:17:20: Generating Default User
````
</details>

**37. Bash** 
````
cd /work/mealie; f=tests/integration_tests/user_household_tests/test_group_mealplan_templates.py; sed -i 's/for suffix in \["c", "A", "b"\]\]/for suffix in ["c", "B", "a"]]/; s/assert listed == \[f"{prefix}A", f"{prefix}b", f"{prefix}c"\]/assert listed == [f"{prefix}a", f"{prefix}B", f"{prefix}c"]/; s/"name": f"{prefix}A"}/"name": f"{prefix}B"}/; s/== \[f"{prefix}b", f"{prefix}c"\]$/== [f"{prefix}a", f"{prefix}c"]/' $f
cp mealie/repos/repository_meals.py /tmp/rm.bak; sed -i 's/(template.name.casefold(), template.name)/template.name/' mealie/repos/repository_meals.py; uv run --frozen pytest -n 3 $f -k list_and_delete 2>&1 | grep -E "^FAILED|passed|failed" | tail -2; cp /tmp/rm.bak mealie/repos/repository_meals.py
python3 - <<'E'
import pathlib
g={}; exec(pathlib.Path('/tmp/mut.py').read_text().split("for name,f,o,n,t in muts:")[0],g)
print([n for n,f,o,_,_ in g['muts'] if pathlib.Path(f).read_text().count(o)!=1])
E
uv run --frozen ruff check mealie tests | tail -1; uv run --frozen ruff format --check mealie tests | tail -1; uv run --frozen mypy mealie | tail -1
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/integration_tests/user_group_tests tests/integration_tests/recipe_tests tests/unit_tests 2>&1 | grep -E "passed|failed|^FAILED" | tail -12
ls -d tests/integration_tests/*/ ; grep -rln "meal.plan/copy\|mealplans/copy\|meal plan.*bin" docs/docs | head
ursus check --strict; ursus fmt --check; ursus lint 2>&1 | head -20; ursus context --since HEAD --checks | head -20
````
<details><summary>result, 2347 chars</summary>

````
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_templates.py::test_list_and_delete
1 failed in 10.64s
[]
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
727 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 498 source files
tests/integration_tests/admin_tests/
tests/integration_tests/category_tag_tool_tests/
tests/integration_tests/public_explorer_tests/
tests/integration_tests/recipe_migration_tests/
tests/integration_tests/user_group_tests/
tests/integration_tests/user_household_tests/
tests/integration_tests/user_recipe_tests/
tests/integration_tests/user_tests/
ok: 0 error(s), 0 warning(s)
0 finding(s)
root: MEALIE
components: 1 (largest 56 node(s))
# Checks of the nodes

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_templates.py -k 'copy_of_the_plan or names or household or deleted_recipe or list_and_delete'  # DOM-TEMPLATE
  - later changes to the plan leave the template as it was
  - a name once per household, another household may use it
  - names are trimmed, not empty, case matters
  - every member may use and delete templates of others, other households none
  - meals of a deleted recipe are left out
  - a household with templates can be deleted and takes them along
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_templates.py -k 'save or copy_of_the_plan or names'  # TPL-SAVE
  - 201 with id, name, mealCount
  - suggestions and meals outside the stretch are not saved
  - week meals by their start
  - a stretch over 31 days or ending before it starts answers 422
  - 409 with a message for a used name
  - an empty stretch can be saved
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_templates.py -k 'list_and_delete or household'  # TPL-MANAGE
  - ordered by name
  - delete removes only that one and leaves the plan
  - 404 with a message for unknown ids and those of other households
````
</details>

**38. Bash** 
````
cd /work/mealie; T=tests/integration_tests/user_household_tests/test_group_mealplan_templates.py; for k in 'list_and_delete or household' 'save or copy_of_the_plan or names' apply; do echo "== $k"; uv run --frozen pytest $T -k "$k" --collect-only -q 2>&1 | grep -E "::|collected|selected" | sed 's/.*:://'; done
uv run --frozen pytest -n 3 tests/integration_tests tests/unit_tests 2>&1 | grep -E "passed|failed|^FAILED|^ERROR" | tail -12
````
<details><summary>result, 2178 chars</summary>

````
== list_and_delete or household
== save or copy_of_the_plan or names
== apply
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopped]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1 tablespoon and 2 teaspoons]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tablespoon vegetable oil (30 ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fresh basil or 2 tablespoons dried basil-1 cup fresh basil or 2 tablespoons dried basil]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[3 tablespoons (42g) water, at room temperature-expected_extra_amounts0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[1 cup plus 2 tablespoons (134g) King Arthur Unbleached Bread Flour-expected_extra_amounts1]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 tbsp apple cider vinegar (30ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 cups water (480ml)]
25 failed, 4061 passed, 18 skipped in 113.97s (0:01:53)
````
</details>

**39. Bash** 
````
cd /work/mealie; T=tests/integration_tests/user_household_tests/test_group_mealplan_templates.py; for k in 'list_and_delete or household' 'save or copy_of_the_plan or names'; do echo "== $k"; uv run --frozen pytest $T -k "$k" -v -n 3 2>&1 | grep -oE "(PASSED|FAILED) .*::\w+|[0-9]+ passed.*"; done
uv run --frozen pytest -n 3 tests/integration_tests tests/unit_tests 2>&1 | grep "^FAILED" | sed 's/::.*//' | sort | uniq -c
git stash -u -q && uv run --frozen pytest -n 3 tests/integration_tests tests/unit_tests 2>&1 | tail -1; git stash pop -q; git status --short | wc -l
````
<details><summary>result, 400 chars</summary>

````
== list_and_delete or household
16 passed in 13.49s ==============================
== save or copy_of_the_plan or names
3 passed in 11.23s ==============================
      5 FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py
     20 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py
[INFO|init_users|L62] 2026-12-25T18:24:44: Generating Default User
26
````
</details>

**40. Bash** 
````
cd /work/mealie; ursus edit DOM-TEMPLATE --replace "or household or deleted_recipe" "or household_scoped or with_templates or deleted_recipe"; ursus edit TPL-MANAGE --replace "list_and_delete or household" "list_and_delete or household_scoped"
cat >> /work/handoff/worklog.md <<'E'
- **`pytest -k household` selects every test under `user_household_tests/`** (minor). I had used it in two node verifications, which then ran the whole file. Changed to `household_scoped`. `ursus check` cannot notice this; the existing `ursus-author` advice on test filters only covers filters that select nothing.
- **Full test run has 25 failures outside the meal plan** (minor): `test_nlp_parser.py` (20), `test_recipe_crud.py` (5). Compared against the base revision with a stash; not touched.
E
git stash -u -q && { uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py 2>&1 | grep -E "[0-9]+ (passed|failed)" | tail -1; }; git stash pop -q; git status --short | wc -l
export DATA_DIR=/tmp/mig; rm -rf /tmp/mig; ls mealie/alembic/alembic.ini mealie/alembic.ini 2>/dev/null; grep -n "sqlalchemy.url\|DB_URL\|db_url" mealie/alembic/env.py | head
````
<details><summary>result, 235 chars</summary>

````
edited
edited
26 failed, 89 passed in 17.10s
26
mealie/alembic/alembic.ini
28:if not settings.DB_URL:
31:config.set_main_option("sqlalchemy.url", settings.DB_URL.replace("%", "%%"))
81:    url = config.get_main_option("sqlalchemy.url")
````
</details>

**41. Bash** 
````
cd /work/mealie; F="tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py"; run(){ uv run --frozen pytest -n 3 $F 2>&1 | grep "^FAILED" | sed 's/ - .*//' | sort; }; run > /tmp/new.txt; git stash -u -q; run > /tmp/base.txt; git stash pop -q; wc -l /tmp/new.txt /tmp/base.txt; diff /tmp/new.txt /tmp/base.txt; git status --short | wc -l
# existing-database migration on SQLite
export PRODUCTION=true DATA_DIR=/tmp/mig; rm -rf /tmp/mig; mkdir -p /tmp/mig
A="uv run --frozen alembic -c mealie/alembic/alembic.ini"
$A upgrade e7b4c92a1d35 2>&1 | tail -1; $A upgrade head 2>&1 | tail -1; $A check 2>&1 | tail -2; $A downgrade e7b4c92a1d35 2>&1 | tail -1; $A upgrade head 2>&1 | tail -1; ls /tmp/mig
````
<details><summary>result, 1023 chars</summary>

````
  22 /tmp/new.txt
  26 /tmp/base.txt
  48 total
1a2,3
> FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
> FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_get_random_order
2a5,6
> FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
> FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
26
INFO     2026-12-25T18:27:51 - Running upgrade c3d8a1f5e7b2 -> e7b4c92a1d35, add meal plan bin
INFO     2026-12-25T18:27:53 - Running upgrade e7b4c92a1d35 -> 5f1d9b3a7c42, add meal plan templates
INFO     2026-12-25T18:27:56 - setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
INFO     2026-12-25T18:27:58 - Running downgrade 5f1d9b3a7c42 -> e7b4c92a1d35, add meal plan templates
INFO     2026-12-25T18:28:01 - Running upgrade e7b4c92a1d35 -> 5f1d9b3a7c42, add meal plan templates
backups
groups
mealie.db
mealie.log
recipes
templates
users
````
</details>

The 22 failures with my change are a subset of the 26 on the base revision, so none are new. The SQLite upgrade, downgrade and model check are clean. Final checks and commit:


**42. Bash** 
````
cd /work/mealie; unset PRODUCTION DATA_DIR
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests 2>&1 | grep -E "[0-9]+ (passed|failed)" | tail -1
uv run --frozen ruff check mealie tests | tail -1; ursus check --strict; ursus fmt --check; ursus affected --since HEAD
git add -A; git status --short
cat > /tmp/msg <<'E'
feat: add meal plan templates and swapping two days

A household can save a stretch of its meal plan under a name and apply it
again (/households/mealplans/templates), and exchange two days of the plan
(/households/mealplans/swap). Backend only, with a migration for the two
template tables.

Open decisions:
- Apply with replace also removes suggestions (to the bin), as "everything" says; alternative: keep them as copy does (TPL-APPLY)
- Swapping notifies nobody, like reordering; alternative: an "entries changed" notification (MP-SWAP)
- Applying sends one "new entries" notification; removals by replace are not announced (TPL-APPLY)
- Template names are trimmed and case-sensitive; alternative: ignore case (DOM-TEMPLATE)
- Meals of a since deleted recipe are left out when applying; alternative: refuse, or keep them as text (DOM-TEMPLATE)
- Saving, applying and swapping answer with mealCount, as the rule on calls on several meals requires (TPL-SAVE, TPL-APPLY, MP-SWAP)
- A stretch without meals can be saved as a template; alternative: refuse (TPL-SAVE)
- Apply with replace and swap refuse other people's meals to members who may not manage the household, although everybody may use templates (TPL-APPLY, MP-SWAP)
E
git commit -qF /tmp/msg && ursus sync --code mealie tests frontend; git log --oneline | head -1; git status --short | wc -l
````
<details><summary>result, 1812 chars</summary>

````
358 passed, 1 skipped in 45.96s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
ok: 0 error(s), 0 warning(s)
Changed: MP-TEMPLATES, DOM-TEMPLATE, TPL-SAVE, TPL-MANAGE, TPL-APPLY, MP-SWAP
Changed, but not in what they say: MEALPLAN, MP-ENTRIES
Nothing else is reached.

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
M  frontend/app/lib/api/types/meal-plan.ts
A  mealie/alembic/versions/2026-12-29-00.00.00_5f1d9b3a7c42_add_meal_plan_templates.py
M  mealie/core/exceptions.py
M  mealie/db/models/household/__init__.py
M  mealie/db/models/household/household.py
M  mealie/db/models/household/mealplan.py
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_meals.py
M  mealie/routes/households/__init__.py
M  mealie/routes/households/controller_mealplan.py
A  mealie/routes/households/controller_mealplan_templates.py
M  mealie/schema/meal_plan/__init__.py
M  mealie/schema/meal_plan/new_meal.py
A  mealie/schema/meal_plan/plan_templates.py
M  specgraph/graph.json
A  specgraph/nodes/behaviors/MP-SWAP.json
A  specgraph/nodes/behaviors/TPL-APPLY.json
A  specgraph/nodes/behaviors/TPL-MANAGE.json
A  specgraph/nodes/behaviors/TPL-SAVE.json
A  specgraph/nodes/domains/DOM-TEMPLATE.json
M  specgraph/nodes/features/MEALPLAN.json
M  specgraph/nodes/features/MP-ENTRIES.json
A  specgraph/nodes/features/MP-TEMPLATES.json
A  tests/integration_tests/user_household_tests/test_group_mealplan_swap.py
A  tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
M  tests/utils/api_routes/__init__.py
ok: 0 of 1 change(s) break the spec/code rule
ed52c34 feat: add meal plan templates and swapping two days
0
````
</details>

Templates and swapping two days are built (backend only) and committed as `ed52c34`.

**What you get** (all under `/api/households/mealplans`):
- **Templates:** `POST`, `GET` and `DELETE` on `/templates`, plus `POST /templates/{id}/apply`.
- **Swapping:** `POST /swap`.
- **Also included:** a migration for two new tables, the English texts, the generated TypeScript types and test routes, and six new spec nodes.

**Decisions I made for you** (also listed in the commit message):
- **Replace removes suggestions too.** You wrote "everything", so they go to the bin. Copying with replace keeps them, so say if apply should match it.
- **Some existing rules limit "everybody can use templates".** A member who may not manage the household gets 403 if replace would remove someone else's meals, or a swap would move them. Closed days refuse both with 409.
- **Notifications:** applying sends one "new entries" notification. Swapping sends none, like reordering.
- **Template names:** surrounding spaces are trimmed, and upper and lower case count as different names.
- **Deleted recipes:** their meals are left out when you apply a template; the rest are added.
- **Meal counts:** saving, applying and swapping also answer with `mealCount`, because an existing rule requires it.
- **Empty stretches** can be saved as templates.

**Checks**

| Check | Result |
|---|---|
| Household tests, migration model test and backup tests, final run | 358 passed, 1 skipped |
| Ruff lint and format, mypy | clean |
| `ursus check --strict`, `fmt --check`, `sync` | ok |
| SQLite: upgrade from the previous revision, downgrade, `alembic check` | clean |
| Deliberately breaking the code to see tests fail | see below |

- **Breaking the code:** I tried 28 single changes, and the tests caught 26 at first. Removing the duplicate-name check goes unnoticed because the database constraint still returns 409. The sort-order test was too weak; I fixed it and it now catches that change.
- **Full test suite:** it has failures in `test_recipe_crud.py` and `test_nlp_parser.py` that also happen without my change. The count varies between runs, and none are new.
- **Not run:** PostgreSQL (not available here) and the frontend tests. I also didn't run each rule's check command one by one.

The work log is in `/work/handoff/worklog.md`. It covers the missing `json2ts` tool, the code generator rewriting unrelated files, and a `pytest -k` filter that selected far more tests than intended.
