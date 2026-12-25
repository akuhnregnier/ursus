# 2 / s3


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
cd /work/mealie; git log --oneline | head -5; git status --short; ls . specgraph /opt/ursus/docs .claude/skills /work/handoff; ls specgraph/nodes | head -80; grep -il mealplan -r specgraph/nodes mealie --include=*.md --include=*.py | head -50
````
<details><summary>result, 2437 chars</summary>

````
3765e0c feat: shop for the meal plan
5cb90aa feat: let household members suggest meals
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
behaviors
decisions
domains
features
policies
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
mealie/services/recipe/recipe_service.py
mealie/services/scheduler/tasks/post_webhooks.py
mealie/services/scheduler/tasks/create_timeline_events.py
mealie/services/scheduler/tasks/__init__.py
mealie/services/event_bus_service/event_bus_listeners.py
mealie/services/event_bus_service/event_types.py
mealie/core/exceptions.py
````
</details>

**3. Bash** 
````
cd /work/mealie; ursus context --outline
````
<details><summary>result, 8392 chars</summary>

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
      MP-SHOP [behavior]: Shopping for the plan puts the planned ingredients on a list
      MP-WEBHOOK [behavior]: Webhooks send the planned meals
    POL-MP-BOUGHT [policy]: Only shopping for the plan makes a meal bought
    POL-MP-COUNT [policy]: A call that handles several meals says how many
    POL-MP-STRETCH [policy]: Work on a stretch of the plan takes at most 31 days

# Rules that bind them

## POL-TENANT [policy, hard]: Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which who
... [5892 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; ursus context MEALPLAN DOM-ENTRY CP-APPEND CP-ATOMIC CP-COPY CP-LIMITS CP-NOTIFY CP-REPLACE CP-SKIP MP-ACCEPT MP-CREATE MP-DELETE MP-LIST MP-REORDER --rule-titles > /tmp/c1.txt; ursus context MP-SUGGEST MP-UPDATE RU-MANAGE RU-RANDOM MP-CASCADE MP-SHOP MP-ICAL MP-ICAL-TOKEN MP-HISTORY MP-WEBHOOK MP-TODAY --rule-titles > /tmp/c2.txt; wc -c /tmp/c1.txt /tmp/c2.txt
````
<details><summary>result, 47 chars</summary>

````
 8260 /tmp/c1.txt
 9169 /tmp/c2.txt
17429 total
````
</details>

**5. Read** 
````
{
 "file_path": "/tmp/c1.txt"
}
````
<details><summary>result, 8768 chars</summary>

````
1	# MEALPLAN [feature]: Meal plan
2	
3	A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.
4	
5	Rules: the shared ones
6	In: MEALIE
7	Contains: DOM-ENTRY, MP-COPY, MP-ENTRIES, MP-RANDOM, MP-USES, POL-MP-BOUGHT, POL-MP-COUNT, POL-MP-STRETCH
8	
9	# DOM-ENTRY [domain]: Meal plan entry: a meal on a day or in a week
10	
11	An entry has a date, a meal type, a recipe or a title (with optional text), and a recipe scale greater than 0 (default 1). It is either planned or, with suggested true, a suggestion (default false). The meal types, in their order, are breakfast, lunch, dinner, side, snack, drink, dessert. An entry is either a day entry (no end date) or a week entry, whose end date is exactly 6 days after its date; no other stretch exists. The recipe may be of any household of the group, never of another group.
12	
13	Rules: the shared ones
14	In: MEALPLAN
15	
16	# CP-APPEND [behavior]: Copy mode append (default) puts copies after what is there
17	
18	With mode append, or none, the entries on the target days stay, and the copies follow them in their lists.
19	
20	Rules: the shared ones
21	In: MP-COPY
22	Implements: DOM-ENTRY
23	
24	# CP-ATOMIC [behavior]: A copy is all or nothing, of the plan as it was
25	
26	Source and target may overlap: what is copied is the plan as it was before the copy. If anything fails, the plan is unchanged.
27	
28	Rules: the shared ones
29	In: MP-COPY
30	Implements: DOM-ENTRY
31	
32	# CP-COPY [behavior]: Copying moves every entry by the same number of days
33	
34	POST /api/households/mealplans/copy with startDate, endDate (both included) and targetStartDate copies the household's own entries of those days so that the first day lands on targetStartDate, and answers 201 with created (entries in the usual shape), skippedDays and mealCount (the number of new entries). A copy has the meal type, recipe or title and text, and recipe scale of its source, and belongs to the requester. A week entry is copied when its week starts in the stretch and stays a week entry. The order within a day or week is that of the source.
35	
36	Rules: the shared ones
37	In: MP-COPY
38	Implements: DOM-ENTRY
39	
40	# CP-LIMITS [behavior]: A copy covers at most 31 days
41	
42	A copy is refused with 422 and changes nothing when its stretch is not allowed, when the target lies so late that a copied week could not be dated, or when mode is not append, replace or skip.
43	
44	Rules: the shared ones
45	In: MP-COPY
46	Imp
... [6268 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/tmp/c2.txt"
}
````
<details><summary>result, 9665 chars</summary>

````
1	# MP-SUGGEST [behavior]: Every member can suggest a meal
2	
3	POST /api/households/mealplans with suggested true (default false) adds the entry as a suggestion of the requester, whatever their permissions. Suggesting notifies nobody.
4	
5	Rules: the shared ones
6	In: MP-ENTRIES
7	Implements: DOM-ENTRY
8	Depends on: MP-CREATE
9	
10	# MP-UPDATE [behavior]: Changing an entry; moving it places it anew
11	
12	PUT /api/households/mealplans/{id} changes an entry. Whether it is a suggestion stays as it was, whatever the request says; only accepting changes that. If its date changes, or it turns from a day entry into a week entry or back, it is placed in the new list by meal type like a new entry. Otherwise it keeps its position, also when its meal type changes. A recipe of another group answers 404. Subscribers to changed entries are notified of a change to a planned one.
13	
14	Rules: the shared ones
15	In: MP-ENTRIES
16	Implements: DOM-ENTRY
17	
18	# RU-MANAGE [behavior]: A household keeps plan rules
19	
20	Under /api/households/mealplans/rules household members keep rules. A rule limits recipes by a query filter, for one weekday or all days and for one meal type or all types. An invalid query filter is refused.
21	
22	Rules: the shared ones
23	In: MP-RANDOM
24	Implements: DOM-ENTRY
25	
26	# RU-RANDOM [behavior]: A random meal obeys the matching rules
27	
28	POST /api/households/mealplans/random (date, optional endDate, meal type, dinner by default) adds one random recipe that satisfies all of the household's rules for that weekday or all days and that meal type or all types. A week entry matches only rules for all days. Recipes of every household of the group qualify unless a rule limits households. It is added and announced like any new entry. If no recipe matches, the answer is 404 and nothing is added.
29	
30	Rules: the shared ones
31	In: MP-RANDOM
32	Implements: DOM-ENTRY
33	
34	# MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries
35	
36	When a recipe is deleted, the entries that plan or suggest it are removed with it. The deletion, of one recipe or of several, is refused with 403 as a whole when it would remove a planned meal that the requester may not remove. When a user is deleted, the entries they made are removed with them.
37	
38	Rules: the shared ones
39	In: MP-USES
40	Implements: DOM-ENTRY
41	Depends on: MP-SUGGEST
42	
43	# MP-SHOP [behavior]: Shopping for the plan puts the planned ingredients on a list
44	
45	POST /api/house
... [7165 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_mealplan.py repos/repository_meals.py services/household_services/mealplan_shopping.py
````
<details><summary>result, 2155 chars</summary>

````
<persisted-output>
Output too large (32.1KB). Full output saved to: /root/.claude/projects/-work-mealie/dd952237-bb5a-48ef-8254-ce092a961040/tool-results/bwupanon0.txt

Preview (start and end):
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanOthersEntries, mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
[… 30.2KB omitted …]
from mealie.schema.meal_plan.new_meal import PlanShoppingCreate

from .shopping_lists import ShoppingListService


class MealPlanShoppingService:
    def __init__(self, repos: AllRepositories):
        self.repos = repos
        self.shopping_lists = ShoppingListService(repos)

    def shop(
        self, data: PlanShoppingCreate, only_user_id: UUID4 | None
    ) -> tuple[int, ShoppingListItemsCollectionOut | None]:
        """
        Puts the ingredients of the meals of these days that aren't bought yet on the shopping list, which must be
        one of the household's. Returns the number of meals and the changed list items.
        """
        try:
            meals = self.repos.meals.claim_for_shopping(data.start_date, data.end_date, only_user_id)
            if not meals:
                return 0, None

            scales: dict[UUID4, float] = {}
            for recipe_id, scale in meals:
                scales[recipe_id] = scales.get(recipe_id, 0) + scale

            _, items = self.shopping_lists.add_recipe_ingredients_to_list(
                data.shopping_list_id,
                [
                    ShoppingListAddRecipeParamsBulk(recipe_id=recipe_id, recipe_increment_quantity=scale)
                    for recipe_id, scale in scales.items()
                ],
            )
            self.repos.session.commit()
        except Exception:
            self.repos.session.rollback()
            raise

        return len(meals), items
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/mealie/mealie; cat db/models/household/mealplan.py db/models/household/preferences.py core/exceptions.py routes/households/__init__.py schema/meal_plan/new_meal.py; grep -rnE "group_meal_plans|GroupMealPlan\b|\.meals\.|mealplan_entries|meal_entries" --include=*.py . | grep -v alembic
````
<details><summary>result, 22949 chars</summary>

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

  
... [20449 more characters]
````
</details>

Reading the meal plan code to find every path that can change an entry, since each one has to respect the closed days.


**9. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_mealplan.py
````
<details><summary>result, 15215 chars</summary>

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
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
    PlanShoppingCreate,
    PlanShoppingOut,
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
class GroupMealplanController(BaseCrudController):
    @cached_property
    def repo(self) -> RepositoryMeals:
        return self.repos.meals

    @cached_property
    def group_recipes(self):
        # Entries may refe
... [12715 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/mealie; cat repos/repository_meals.py; 
````
<details><summary>result, 15974 chars</summary>

````
from collections.abc import Iterable
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import or_, select, update

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanOthersEntries
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.users import User
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
)

from .repository_generic import HouseholdRepositoryGeneric


def _require_own(entries: Iterable[GroupMealPlan], only_user_id: UUID4 | None) -> None:
    """`only_user_id` is set when the requester may only touch the entries that they entered themselves"""
    if only_user_id is not None and any(entry.user_id != only_user_id for entry in entries):
        raise MealPlanOthersEntries


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
        current_entry = self._query_one(match_value=match_value)
        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
        new_data["user_id"] = current_entry.user_id
        # only `accept` turns a suggestion into a planned meal
        new_data["suggested"] = current_entry.suggested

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
            self._
... [13474 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/mealie; grep -rnE "recipes\.(delete|delete_many)|users\.delete|households\.delete|groups\.delete|MealPlanOthersEntries|require_removable|_require_own|delete_recipe|def delete_one|meals\.|merge" --include=*.py routes services repos core app.py | grep -v "^repos/repository_meals.py" | head -60; cat routes/households/controller_mealplan_rules.py | head -30; cat routes/households/controller_household_self_service.py; grep -n "mealplan" -A4 lang/messages/en-US.json
````
<details><summary>result, 12851 chars</summary>

````
routes/recipe/timeline_events.py:147:    def delete_one(self, item_id: UUID4):
routes/recipe/recipe_crud_routes.py:147:        if thrownType == exceptions.MealPlanOthersEntries:
routes/recipe/recipe_crud_routes.py:634:        # merge default pagination with the request's query params
routes/recipe/recipe_crud_routes.py:842:    def delete_one(self, slug: str):
routes/recipe/recipe_crud_routes.py:920:    def delete_recipe_image(self, slug: str):
routes/recipe/recipe_crud_routes.py:922:            self.service.delete_recipe_image(slug)
routes/recipe/bulk_actions.py:10:from mealie.core.exceptions import MealPlanOthersEntries, NoEntryFound, PermissionDenied
routes/recipe/bulk_actions.py:71:    def bulk_delete_recipes(self, delete_recipes: DeleteRecipes):
routes/recipe/bulk_actions.py:74:            self.recipe_service.delete_many(delete_recipes.recipes)
routes/recipe/bulk_actions.py:75:        except MealPlanOthersEntries as e:
routes/explore/controller_public_recipes.py:80:        # merge default pagination with the request's query params
routes/organizers/controller_tags.py:46:    @router.post("/merge", response_model=TagOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
routes/organizers/controller_tags.py:47:    def merge_tags(self, body: OrganizerMerge):
routes/organizers/controller_tags.py:57:        return self.repo.merge(body.from_id, body.to_id)
routes/organizers/controller_tags.py:110:    def delete_recipe_tag(self, item_id: UUID4):
routes/organizers/controller_tools.py:49:    @router.post("/merge", response_model=ToolOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
routes/organizers/controller_tools.py:50:    def merge_tools(self, body: OrganizerMerge):
routes/organizers/controller_tools.py:60:        return self.repo.merge(body.from_id, body.to_id)
routes/organizers/controller_tools.py:72:    def delete_one(self, item_id: UUID4):
routes/organizers/controller_categories.py:75:    @router.post("/merge", response_model=CategoryOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
routes/organizers/controller_categories.py:76:    def merge_categories(self, body: OrganizerMerge):
routes/organizers/controller_categories.py:86:        return self.repos.categories.merge(body.from_id, body.to_id)
routes/organizers/controller_categories.py:114:    def delete_one(self, item_id: UUID4):
routes/shared/__init__.py:49:    def delete_one(self, item_id: UUID4) -> None:
routes/households/controller_shopping_lists.py:154:    def delete_one(self, item_id: UUID4):
routes/ho
... [10351 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/mealie; sed -n 100,200p routes/recipe/recipe_crud_routes.py; sed -n 835,870p routes/recipe/recipe_crud_routes.py; sed -n 55,100p routes/recipe/bulk_actions.py; grep -nE -B3 -A25 "def (delete_one|delete_many|_pre_delete_check|_require)" services/recipe/recipe_service.py; grep -rn "removes_others_entries" . 
````
<details><summary>result, 9663 chars</summary>

````
    # video
    "m4v",
    "mov",
    "mp4",
    "webm",
    # audio
    "m4a",
    "mp3",
    # document
    "docx",
    "md",
    "odt",
    "pdf",
    "rtf",
    "txt",
    # data
    "csv",
    "json",
}

# A downloaded asset is stored as-is rather than re-encoded, so the download needs its own
# ceiling. Matches the budget `openid_provider` uses for remotely-fetched profile images.
ASSET_MAX_DOWNLOAD_BYTES = 5 * 1024 * 1024


def asset_name_from_url(url: str) -> str:
    """Derives an asset name from a URL's filename, e.g. `.../pancakes.jpg?v=2` -> `pancakes`."""
    stem = PurePosixPath(unquote(urlparse(url).path)).stem

    # The name is slugified into the filename, so a stem that slugifies to nothing (an
    # extensionless URL, or one whose filename is entirely non-ASCII) needs a fallback.
    return stem if slugify(stem) else "image"


router = UserAPIRouter(prefix="/recipes", route_class=MealieCrudRoute)


@controller(router)
class RecipeController(BaseRecipeController):
    def _require_can_update(self, slug: str) -> None:
        """Checked before any download or disk write, which the later update check cannot undo."""
        if not self.service.can_update([slug]):
            raise forbidden("Permission Denied")

    def handle_exceptions(self, ex: Exception) -> None:
        thrownType = type(ex)

        if thrownType == exceptions.MealPlanOthersEntries:
            raise forbidden(str(ex))
        elif thrownType == exceptions.PermissionDenied:
            self.logger.error("Permission Denied on recipe controller action")
            raise forbidden("Permission Denied")
        elif thrownType == exceptions.NoEntryFound:
            self.logger.error("No Entry Found on recipe controller action")
            raise not_found("No Entry Found")
        elif thrownType == sqlalchemy.exc.IntegrityError:
            self.logger.error("SQL Integrity Error on recipe controller action")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail=ErrorResponse.respond(message="Recipe already exists")
            )
        elif thrownType == exceptions.RecursiveRecipe:
            self.logger.error("Recursive Recipe Link Error on recipe controller action")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=ErrorResponse.respond(message=self.t("exceptions.recursive-recipe-link")),
            )
        elif thrownType == exceptions.MissingRequiredData:
 
... [7163 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/mealie; sed -n 60,140p routes/admin/admin_management_users.py; sed -n 70,110p routes/admin/admin_management_households.py; sed -n 70,100p routes/admin/admin_management_groups.py; cat routes/_base/permissions.py routes/_base/mixins.py; ls routes/users services/group_services repos; grep -rn "delete" routes/users/crud.py; grep -n "def delete" -A20 repos/repository_users.py; cat db/fixes/fix_migration_data.py | sed -n 15,80p; grep -rn "household_id\s*=" routes/admin services/user_services | head; grep -rn "def test\b\|def recipes\|MealPlan" -l ../tests | head -30
````
<details><summary>result, 15255 chars</summary>

````
    @router.get("/{item_id}", response_model=UserOut)
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)

    @router.put("/{item_id}", response_model=UserOut)
    def update_one(self, item_id: UUID4, data: UserOut):
        # Prevent self demotion
        if self.user.id == item_id and self.user.admin != data.admin:
            raise forbidden("you cannot demote yourself")

        return self.mixins.update_one(data, item_id)

    @router.delete("/{item_id}", response_model=UserOut)
    def delete_one(self, item_id: UUID4):
        return self.mixins.delete_one(item_id)

    @router.post("/password-reset-token", response_model=PasswordResetToken, status_code=201)
    def generate_token(self, email: ForgotPassword):
        """Generates a reset token and returns it. This is an authenticated endpoint"""
        f_service = PasswordResetService(self.session)
        token_entry = f_service.generate_reset_token(email.email)
        if not token_entry:
            raise HTTPException(status_code=500, detail=ErrorResponse.respond("error while generating reset token"))
        return PasswordResetToken(token=token_entry.token)
            household.preferences = self.repos.household_preferences.update(item_id, preferences)

        if data.name not in ["", household.name]:
            # only update the household if the name changed, since the name is the only field that can be updated
            household.name = data.name
            household = self.repo.update(item_id, household)

        return household

    @router.delete("/{item_id}", response_model=HouseholdOut)
    def delete_one(self, item_id: UUID4):
        item = self.repo.get_one(item_id)
        if item:
            stmt = select(func.count(User.id)).filter_by(group_id=item.group_id, household_id=item_id)
            user_count = self.session.scalar(stmt)
            if user_count:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=ErrorResponse.respond(message="Cannot delete household with users"),
                )

        return self.mixins.delete_one(item_id)

        if data.name not in ["", group.name]:
            # only update the group if the name changed, since the name is the only field that can be updated
            group.name = data.name
            group = self.repo.update(item_id, group)

        return group

    @router.delete("/{item_id}", response_model=GroupOut)
    def d
... [12755 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/mealie; cat routes/users/crud.py; grep -rn "users\.\(delete\|update\|patch\)\|\.household_id = \|household\b.*= data" --include=*.py . | grep -v alembic; sed -n 20,60p routes/admin/admin_management_users.py; grep -n "household\|def update\|def patch" -A3 repos/repository_users.py | head -60; grep -n "class UserBase\b" -A40 schema/user/user.py; grep -n "_date\|\"date\|DateTime\|def convert\|fromisoformat" -B2 -A6 services/backups_v2/alchemy_exporter.py | head -70
````
<details><summary>result, 11990 chars</summary>

````
from fastapi import HTTPException, status
from pydantic import UUID4

from mealie.core.security import hash_password
from mealie.core.security.providers.credentials_provider import CredentialsProvider
from mealie.db.models.users.users import AuthMethod
from mealie.routes._base import BaseUserController, controller
from mealie.routes._base.permissions import not_found
from mealie.routes._base.routers import UserAPIRouter
from mealie.routes.users._helpers import assert_user_change_allowed
from mealie.schema.response import ErrorResponse, SuccessResponse
from mealie.schema.user import ChangePassword, UserBase, UserOut
from mealie.schema.user.user import UserRatings, UserRatingSummary

user_router = UserAPIRouter(prefix="/users", tags=["Users: CRUD"])


@controller(user_router)
class UserController(BaseUserController):
    @user_router.get("/self", response_model=UserOut)
    def get_logged_in_user(self):
        return self.user

    @user_router.get("/self/ratings", response_model=UserRatings[UserRatingSummary])
    def get_logged_in_user_ratings(self):
        return UserRatings(ratings=self.repos.user_ratings.get_by_user(self.user.id))

    @user_router.get("/self/ratings/{recipe_id}", response_model=UserRatingSummary)
    def get_logged_in_user_rating_for_recipe(self, recipe_id: UUID4):
        user_rating = self.repos.user_ratings.get_by_user_and_recipe(self.user.id, recipe_id)
        if user_rating:
            return user_rating
        else:
            raise not_found("User has not rated this recipe")

    @user_router.get("/self/favorites", response_model=UserRatings[UserRatingSummary])
    def get_logged_in_user_favorites(self):
        return UserRatings(ratings=self.repos.user_ratings.get_by_user(self.user.id, favorites_only=True))

    @user_router.put("/password")
    def update_password(self, password_change: ChangePassword):
        """Resets the User Password"""
        if self.user.auth_method == AuthMethod.LDAP:
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST, ErrorResponse.respond(self.t("user.ldap-update-password-unavailable"))
            )
        if not CredentialsProvider.verify_password(password_change.current_password, self.user.password):
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST, ErrorResponse.respond(self.t("user.invalid-current-password"))
            )

        self.user.password = hash_password(password_change.new_password)
        try:
            self.repos.us
... [9490 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie; sed -n 1,80p tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py; cat specgraph/nodes/behaviors/MP-SHOP.md specgraph/graph.json | head -80; grep -n "household_preferences\|dev:generate" -A8 mise.toml; cat dev/code-generation/main.py; which node npx json2ts
````
<details><summary>result (error), 8059 chars</summary>

````
Exit code 1
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event, update

from mealie.db.db_setup import session_context
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.household.shopping_list import ShoppingListItem
from mealie.repos import repository_meals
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
    response = post_shopping(api_clie
... [5559 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; cat mealie/routes/users/_helpers.py; sed -n 40,70p mealie/repos/repository_users.py; sed -n 50,140p mealie/db/models/users/users.py; sed -n 140,240p mealie/db/models/users/users.py
````
<details><summary>result, 11010 chars</summary>

````
from pydantic import UUID4

from mealie.routes._base.permissions import forbidden
from mealie.schema.user.user import PrivateUser, UserBase

permission_attrs = ["can_invite", "can_manage", "can_manage_household", "can_organize", "admin"]


def _assert_non_admin_user_change_allowed(user_id: UUID4, current_user: PrivateUser, new_data: UserBase):
    if current_user.id != user_id:
        # User is trying to edit another user
        raise forbidden("User cannot edit other users")

    if any(getattr(current_user, p) != getattr(new_data, p) for p in permission_attrs):
        # User is trying to change their own permissions
        raise forbidden("User cannot change their own permissions")

    if current_user.group != new_data.group:
        # prevent a regular user from changing their group
        raise forbidden("User doesn't have permission to change their group")

    if current_user.household != new_data.household:
        # prevent a regular user from changing their household
        raise forbidden("User doesn't have permission to change their household")


def assert_user_change_allowed(user_id: UUID4, current_user: PrivateUser, new_data: UserBase):
    if not current_user.admin:
        _assert_non_admin_user_change_allowed(user_id, current_user, new_data)
        return

    if current_user.id != user_id:
        raise forbidden("Use the Admin API to update other users")

    # Admin is trying to edit themselves
    if any(getattr(current_user, p) != getattr(new_data, p) for p in permission_attrs):
        # prevent an admin from excalating their own permissions
        raise forbidden("Admins can't change their own permissions")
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
            if user_to_de
... [8510 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie/specgraph; for f in MP-SHOP MP-CASCADE DEC-WEEK-ENTRIES POL-MP-REFUSAL POL-MP-BOUGHT MP-COPY; do cat nodes/*/$f.json; echo; done; python3 -c "import json;g=json.load(open('graph.json'));print(json.dumps(g.get('edges'))[:2500])"; ursus --help
````
<details><summary>result, 10858 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MP-SHOP",
  "type": "behavior",
  "title": "Shopping for the plan puts the planned ingredients on a list",
  "expectation": "POST /api/households/mealplans/shopping with startDate, endDate (both included) and shoppingListId puts the ingredients of the household's meals with a recipe that are planned for these days, and not bought yet, on that shopping list, each as often as the entry's recipe scale says, and answers 200 with mealCount, the number of these meals. They are bought from then on, for every list. A week entry belongs to the day its week starts. Entries without a recipe are passed over: they are neither counted nor bought. A shopping list that does not exist or belongs to another household answers 404.",
  "constraints": [
    "Ingredients go on the list as when a recipe is added to it by hand: what the household has on hand is left off. The meal is counted and bought all the same, also when nothing of its recipe goes on the list.",
    "Marking a meal bought changes it: without the permission to manage the household, a call that would mark another member's meal is refused with 403, and nothing goes on the list and nothing is bought. Others' meals that are already bought or have no recipe do not hinder it.",
    "A failure that puts nothing on the list leaves every meal unbought; once something is on the list, the meals of that call stay bought, so that nothing goes on twice. Calls at the same time do not both add the same meal.",
    "Subscribers of the shopping list hear of its changed items; marking meals bought notifies nobody."
  ],
  "verification": [
    {
      "command": "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py -k 'shopping and not range_validation'",
      "asserts": [
        "200 with mealCount of the meals added",
        "both ends included, other days left out",
        "scale multiplies the quantities",
        "week entry goes by its start",
        "entries without recipe and suggestions passed over",
        "bought meals are left out, for any list",
        "unknown or other household's list is 404 with a message",
        "other households' meals stay",
        "on hand food left off, meal still bought",
        "403 for others' meals without the permission, nothing changes",
        "a failure that adds nothing leaves meals unbought",
        "list item events sent, no meal plan notification",
... [8358 more characters]
````
</details>

**18. Read** 
````
{
 "file_path": "/work/mealie/.claude/skills/ursus-author/SKILL.md"
}
````
<details><summary>result, 9650 chars</summary>

````
1	---
2	name: ursus-author
3	description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
4	---
5	
6	# Author a spec graph
7	
8	The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.
9	
10	0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. That feature is the graph's `root`: the product itself. Below it a feature per user-visible capability (`--parent`), scaffolding as a foundation.
11	    - **A rule for the whole product** `constrains` the root and thereby every feature in it, those added later too; do not link it to each feature. A narrower rule constrains the feature or layer it covers. `--parent` only files a rule in a group; what binds is the link: `ursus new policy ... --link constrains:APP`.
12	    - A graph without a root: create the product feature, let it contain the features, and run `ursus root ID`. It lists the rules that bind single features: read each, and move those that hold for the whole product to the root. It also points out what the feature does not contain, as `ursus new` and `ursus lint` do from then on.
13	1. **Look first.** `ursus context --outline` lists what the product has and the rules that bind it (run it by itself: together with other files the output gets too long to be shown whole); then `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
14	2. **Create.** `ursus new TYPE ID --title T --text TEXT --verification CMD --assert P ...`: `--text` is what the node says, for every type. **Every type except feature and layer needs a `--verification`**, so also a domain, a contract, a data model and a policy; a policy also needs `--severity`, a decision `--category` and `--rationale`. `--parent P` puts it into a feature, `--link EDGE:TARGET` and `--constraint RULE` (both repeatable) save editing it afterwards; TARGET may be a node that you create next. For example:
15	
16	    ```bash
17	    ursus new behavior CART-03 --parent CART --title "An empty cart cannot be ordered" \
18	      --text "When somebody orders with an empty c
... [7150 more characters]
````
</details>

**19. Bash** 
````
cd /work/mealie && T=tests/integration_tests/user_household_tests/test_group_mealplan_closed.py; S=tests/integration_tests/user_household_tests/test_group_mealplan_summary.py
P="uv run --frozen pytest"
ursus new feature MP-CLOSE --parent MEALPLAN --title "Closing the plan" --text "A household that settles its food budget by the plan closes past stretches of it, so that they stay as they were." &&
ursus new policy POL-MP-CLOSED --parent MEALPLAN --severity hard --link constrains:MEALPLAN --title "Nothing changes on closed days" \
 --text "A household may have closed its plan up to and including a day; every entry and every week entry is judged by its date (a week entry by the day its week starts). On closed days nothing changes, for nobody, administrators and those who closed the plan included, whichever way it is tried, now or added later, also as a side effect of something else: no entry, suggestions included, is added, changed, removed, accepted, moved there or moved away. Such a request is answered 409 and none of it is carried out, not even what concerns open days. Closed days can still be read and used: they can be copied from, and their meals can be put on a shopping list." \
 --constraint "What a request would do counts, not what it names: a list that reordering gets unchanged, or a copy that would add and remove nothing on a closed day, is not refused." \
 --constraint "Where a closed day and a missing permission both forbid a request, the answer is 409." \
 --constraint "Moving a user to another household moves their entries: it is refused when one of them lies on a closed day of the household they leave or of the one they join." \
 --verification "$P $T" --assert "409 with detail.message for adding, suggesting, random, changing, moving in and out, removing and accepting, also for managers and administrators" --assert "the closed day itself is closed, the next is open, a week entry goes by its start" --assert "a refused reorder, copy or recipe deletion changes nothing at all" --assert "copying from and shopping for closed days works" --assert "deleting a recipe or user and moving a user are refused" --assert "other households are not affected" &&
ursus new behavior CL-SET --parent MP-CLOSE --title "A household manager closes the plan up to a day" --link implements:DOM-ENTRY \
 --text "PUT /api/households/mealplans/closed with closedUntil closes the household's plan up to and including that day, and with null opens everything again; an earlier day than before reopens what follows it. It takes the permission to manage the household, else 403, and answers 200 with closedUntil. GET /api/households/mealplans/closed returns closedUntil (null when nothing is closed) to every member of the household." \
 --constraint "closedUntil is required: a request without it is refused with 422. The household preferences neither show it nor clear it." \
 --verification "$P $T -k closing" --assert "PUT and GET return closedUntil, null opens again, an earlier
... [3309 more characters]
````
<details><summary>result, 2629 chars</summary>

````
created nodes/features/MP-CLOSE.json
created nodes/policies/POL-MP-CLOSED.json
created nodes/behaviors/CL-SET.json
created nodes/behaviors/MP-SUMMARY.json
edited
edited
edited
edited
edited
edited
linked
ok: 0 error(s), 0 warning(s)
# Nodes

DEC-WEEK-ENTRIES [decision]: Week entries are not handed to whoever expects entries of a day (constrains MEALPLAN)
MP-CASCADE [behavior]: Deleting a recipe or a user removes their entries (in MP-USES, depends_on MP-SUGGEST, implements DOM-ENTRY)
POL-MP-OTHERS [policy]: Without the permission to manage the household, only one's own entries are touched (constrains MEALPLAN)
POL-MP-REFUSAL [policy]: A refusal of the meal plan says why (constrains MEALPLAN)
POL-MP-BOUGHT [policy]: Only shopping for the plan makes a meal bought (in MEALPLAN, constrains MEALPLAN)
MP-SHOP [behavior]: Shopping for the plan puts the planned ingredients on a list (in MP-USES, implements DOM-ENTRY)
MP-CLOSE [feature]: Closing the plan (in MEALPLAN)
POL-MP-CLOSED [policy]: Nothing changes on closed days (in MEALPLAN, constrains MEALPLAN)
CL-SET [behavior]: A household manager closes the plan up to a day (in MP-CLOSE, depends_on MP-CREATE, implements DOM-ENTRY)
MP-SUMMARY [behavior]: What the household eats most (in MP-USES, implements DOM-ENTRY)

# Rules that bind them (`ursus show ID` has the text)

- POL-TENANT [policy]: Groups and households are isolated (binds all of them)
- POL-I18N [policy]: Only the en-US texts are edited by hand (binds all of them)
- POL-CODEGEN [policy]: Generated types and exports follow the schemas (binds all of them)
- POL-MIGRATIONS [policy]: Database changes come with migrations for both databases (binds all of them)
- POL-MP-OWNER [policy]: An entry belongs to the household of its user (binds all of them)
- POL-MP-ORDER [policy]: The order a household gave its meals stays (binds all of them)
- DEC-WEEK-ENTRIES [decision]: Week entries are not handed to whoever expects entries of a day (binds all of them)
- POL-MP-SUGGESTED [policy]: A suggestion is not planned (binds all of them)
- POL-MP-OTHERS [policy]: Without the permission to manage the household, only one's own entries are touched (binds all of them)
- POL-MP-REFUSAL [policy]: A refusal of the meal plan says why (binds all of them)
- POL-MP-BOUGHT [policy]: Only shopping for the plan makes a meal bought (binds all of them)
- POL-MP-STRETCH [policy]: Work on a stretch of the plan takes at most 31 days (binds all of them)
- POL-MP-COUNT [policy]: A call that han
... [129 more characters]
````
</details>

Now the code.


**20. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s=open(path).read()
    assert s.count(old)>=1, (path, old)
    s=s.replace(old,new,count)
    open(path,'w').write(s)

p='mealie/core/exceptions.py'
sub(p,'''class OpenAIServiceError''','''class MealPlanClosed(Exception):
    """
    This exception is raised when something would change a day on which the meal plan is closed.
    """

    pass


class OpenAIServiceError''')

p='mealie/db/models/household/preferences.py'
sub(p,'''    # Recipe Defaults''','''    # The meal plan is closed up to and including this day; set only through the meal plan, not the preferences
    mealplan_closed_until: Mapped[datetime.date | None] = mapped_column(sa.Date, nullable=True)

    # Recipe Defaults''')
sub(p,'from typing import TYPE_CHECKING\n','import datetime\nfrom typing import TYPE_CHECKING\n')

sub('mealie/services/backups_v2/alchemy_exporter.py','look_for_date = {"date_added", "date", "end_date"}','look_for_date = {"date_added", "date", "end_date", "mealplan_closed_until"}')

p='mealie/schema/meal_plan/new_meal.py'
sub(p,'''class PlanEntryPagination''','''class PlanClosedUpdate(MealieModel):
    closed_until: date | None
    """The plan is closed up to and including this day; `null` opens everything again"""


class PlanClosedOut(MealieOutModel):
    closed_until: date | None = None


class PlanRecipeCountOut(MealieOutModel):
    recipe_id: UUID
    name: str
    count: int
    """How many meals plan the recipe"""


class PlanSummaryOut(MealieOutModel):
    recipes: list[PlanRecipeCountOut]
    meal_count: int
    """The number of meals counted"""


class PlanEntryPagination''')

p='mealie/repos/repository_meals.py'
sub(p,'from sqlalchemy import or_, select, update\n','from sqlalchemy import func, or_, select, update\n')
sub(p,'MealPlanEntriesChanged, MealPlanOthersEntries\n','MealPlanClosed, MealPlanEntriesChanged, MealPlanOthersEntries\n')
sub(p,'from mealie.db.models.household import GroupMealPlan\n','from mealie.db.models.household import GroupMealPlan, HouseholdPreferencesModel\n')
sub(p,'    PlanEntryType,\n)','    PlanEntryType,\n    PlanRecipeCountOut,\n)')
sub(p,'''    def update(self, match_value''','''    def get_closed_until(self, household_id: UUID4 | None = None) -> date | None:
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
        s
... [15045 more characters]
````
<details><summary>result, 1703 chars</summary>

````
mealie/repos/repository_household.py:69:    def get_by_name(self, name: str) -> HouseholdOut | None:
mealie/repos/repository_household.py-70-        if not self.group_id:
mealie/repos/repository_household.py-71-            raise Exception("group_id not set")
mealie/repos/repository_household.py-72-        dbhousehold = (
mealie/repos/repository_household.py-73-            self.session.execute(select(self.model).filter_by(name=name, group_id=self.group_id))
mealie/repos/repository_household.py-74-            .scalars()
mealie/repos/repository_household.py-75-            .one_or_none()
mealie/repos/repository_household.py-76-        )
mealie/repos/repository_household.py-77-        if dbhousehold is None:
--
mealie/repos/repository_group.py:53:    def get_by_name(self, name: str) -> GroupOut | None:
mealie/repos/repository_group.py-54-        dbgroup = self.session.execute(select(self.model).filter_by(name=name)).scalars().one_or_none()
mealie/repos/repository_group.py-55-        if dbgroup is None:
mealie/repos/repository_group.py-56-            return None
mealie/repos/repository_group.py-57-        return self.schema.model_validate(dbgroup)
mealie/repos/repository_group.py-58-
mealie/repos/repository_group.py-59-    def get_by_slug_or_id(self, slug_or_id: str | UUID) -> GroupOut | None:
mealie/repos/repository_group.py-60-        if isinstance(slug_or_id, str):
mealie/repos/repository_group.py-61-            try:
143:run = "uv run alembic --config mealie/alembic/alembic.ini revision --autogenerate -m"
2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py
2026-12-25-00.00.00_7b2f9c4d1e8a_add_meal_plan_suggested.py
2026-12-26-00.00.00_c4e8a1f7b2d9_add_meal_plan_bought.py
````
</details>

**21. Bash** 
````
cat mealie/alembic/versions/2026-12-26-00.00.00_c4e8a1f7b2d9_add_meal_plan_bought.py; grep -rn "c4e8a1f7b2d9\|a136609cde0f\|7b2f9c4d1e8a" --include=*.py mealie tests | grep -v "alembic/versions"; grep -n "def test_every_datetime" -B5 -A20 tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py 2>/dev/null | head; 
````
<details><summary>result, 1176 chars</summary>

````
"""add meal plan bought flag

Revision ID: c4e8a1f7b2d9
Revises: 7b2f9c4d1e8a
Create Date: 2026-12-26 00:00:00.000000

"""

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision = "c4e8a1f7b2d9"
down_revision: str | None = "7b2f9c4d1e8a"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.add_column(sa.Column("bought", sa.Boolean(), nullable=False, server_default=sa.false()))


def downgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.drop_column("bought")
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
````
</details>

**22. Bash** 
````
cat > mealie/alembic/versions/2026-12-27-00.00.00_9d3b6e2f81ac_add_meal_plan_closed_until.py <<'EOF'
"""add meal plan closed until to household preferences

Revision ID: 9d3b6e2f81ac
Revises: c4e8a1f7b2d9
Create Date: 2026-12-27 00:00:00.000000

"""

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision = "9d3b6e2f81ac"
down_revision: str | None = "c4e8a1f7b2d9"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("household_preferences", schema=None) as batch_op:
        batch_op.add_column(sa.Column("mealplan_closed_until", sa.Date(), nullable=True))


def downgrade():
    with op.batch_alter_table("household_preferences", schema=None) as batch_op:
        batch_op.drop_column("mealplan_closed_until")
EOF
uv run --frozen python dev/code-generation/main.py schema types routes 2>&1 | tail -15; uv run --frozen ruff format mealie tests dev; git status --short
````
<details><summary>result, 2407 chars</summary>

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
734 files left unchanged
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/admin/admin_management_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/_helpers.py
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
 M specgraph/nodes/behaviors/MP-SHOP.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-USES.json
 M specgraph/nodes/policies/POL-MP-BOUGHT.json
 M specgraph/nodes/policies/POL-MP-OTHERS.json
 M specgraph/nodes/policies/POL-MP-REFUSAL.json
?? mealie/alembic/versions/2026-12-27-00.00.00_9d3b6e2f81ac_add_meal_plan_closed_until.py
?? specgraph/nodes/behaviors/CL-SET.json
?? specgraph/nodes/behaviors/MP-SUMMARY.json
?? specgraph/nodes/features/MP-CLOSE.json
?? specgraph/nodes/policies/POL-MP-CLOSED.json
````
</details>

**23. Bash** 
````
git diff --stat mealie/schema; git diff mealie/schema/meal_plan/__init__.py mealie/schema/user/__init__.py; uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -v "^ " | head -20; which json2ts pnpm; ls frontend/app/lib/api/types; grep -n "def generate_typescript_types" -A60 dev/code-generation/gen_ts_types.py | head -90
````
<details><summary>result, 7153 chars</summary>

````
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
index a4a3d64..4106e25 100644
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
@@ -12,9 +14,11 @@ from .new_meal import (
     PlanEntrySave,
     PlanEntryType,
     PlanEntryUpdate,
+    PlanRecipeCountOut,
     PlanShoppingCreate,
     PlanShoppingOut,
     PlanStretch,
+    PlanSummaryOut,
     RandomPlanEntryCreate,
 )
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
@@ -26,6 +30,8 @@ __all__ = [
     "PlanRulesPagination",
     "PlanRulesSave",
     "PlanRulesType",
+    "PlanClosedOut",
+    "PlanClosedUpdate",
     "PlanEntryCopyCreate",
     "PlanEntryCopyMode",
     "PlanEntryCopyOut",
@@ -37,9 +43,11 @@ __all__ = [
     "PlanEntrySave",
     "PlanEntryType",
     "PlanEntryUpdate",
+    "PlanRecipeCountOut",
     "PlanShoppingCreate",
     "PlanShoppingOut",
     "PlanStretch",
+    "PlanSummaryOut",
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
+    "PrivatePasswordResetToken"
... [4653 more characters]
````
</details>

**24. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && mkdir .tmp-j2t && cd .tmp-j2t && timeout 90 npm install --silent --cache ./cache json-schema-to-typescript 2>&1 | tail -5; ls node_modules/.bin/json2ts
````
<details><summary>result (error), 164 chars</summary>

````
Exit code 2
fatal: Unable to create '/work/mealie/.git/index.lock': No space left on device
ls: cannot access 'node_modules/.bin/json2ts': No such file or directory
````
</details>

**25. Bash** 
````
cd /work/mealie; df -h . /tmp; df -i .; du -sh .tmp-j2t .git . 2>/dev/null; git status --short | head -50
````
<details><summary>result, 1775 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       14G   12G  2.0G  86% /work/mealie
none            7.9G  2.8M  7.9G   1% /tmp
Filesystem     Inodes  IUsed IFree IUse% Mounted on
/dev/loop0     917504 917504     0  100% /work/mealie
29M	.git
1.3G	.
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/admin/admin_management_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/_helpers.py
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
 M specgraph/nodes/behaviors/MP-SHOP.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-USES.json
 M specgraph/nodes/policies/POL-MP-BOUGHT.json
 M specgraph/nodes/policies/POL-MP-OTHERS.json
 M specgraph/nodes/policies/POL-MP-REFUSAL.json
?? mealie/alembic/versions/2026-12-27-00.00.00_9d3b6e2f81ac_add_meal_plan_closed_until.py
?? specgraph/nodes/behaviors/CL-SET.json
?? specgraph/nodes/behaviors/MP-SUMMARY.json
?? specgraph/nodes/features/MP-CLOSE.json
?? specgraph/nodes/policies/POL-MP-CLOSED.json
````
</details>

The disk has run out of inodes (free space is fine), and it stopped my git command. I'm removing the temporary directory I just made, then finding what else is using them.


**26. Bash** 
````
cd /work/mealie; ls -A; find .tmp-j2t | wc -l; rm -rf .tmp-j2t; df -i . | tail -1; du --inodes -d2 . 2>/dev/null | sort -rn | head -15; du --inodes -d1 /work 2>/dev/null | sort -rn
````
<details><summary>result, 809 chars</summary>

````
.claude
.devcontainer
.dockerignore
.git
.gitattributes
.github
.gitignore
.mcp.json
.mypy_cache
.pnpm-store
.pre-commit-config.yaml
.pylintrc
.pytest_cache
.ruff_cache
.semgrep
.venv
.vscode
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
find: ‘.tmp-j2t’: No such file or directory
0
/dev/loop0     917504 917504     0  100% /work/mealie
101900	.
54817	./.pnpm-store
54816	./.pnpm-store/v11
33280	./.venv
33156	./.venv/lib
9816	./frontend
8977	./frontend/node_modules
2539	./.git
2505	./.git/objects
764	./frontend/app
750	./mealie
336	./tests
164	./mealie/services
123	./tests/unit_tests
116	./mealie/repos
101902	/work
101900	/work/mealie
1	/work/handoff
````
</details>

**27. Bash** 
````
grep loop /proc/mounts; df -i /work/mealie | tail -1; touch /work/mealie/.probe && echo can-create; rm -f /work/mealie/.probe; ls /work/mealie/.git/*.lock 2>/dev/null; ls /work/mealie/frontend/node_modules | head; ls -ld /work/mealie/.pnpm-store /work/mealie/frontend/node_modules; cd /work/mealie && git check-ignore -v .pnpm-store frontend/node_modules
````
<details><summary>result, 624 chars</summary>

````
/dev/loop0 /work/mealie ext4 rw,relatime,discard 0 0
/dev/loop0 /opt/pnpm ext4 rw,relatime,discard 0 0
/dev/loop0 /work/handoff ext4 rw,relatime,discard 0 0
/dev/loop0 /var/cache/ursus ext4 rw,relatime,discard 0 0
/dev/loop0 /opt/ursus ext4 rw,relatime,discard 0 0
/dev/loop0     917504 917504     0  100% /work/mealie
touch: cannot touch '/work/mealie/.probe': No space left on device
drwxr-xr-x 3 root root 4096 Dec 25 14:02 /work/mealie/.pnpm-store
drwxr-xr-x 3 root root 4096 Dec 25 14:02 /work/mealie/frontend/node_modules
.gitignore:31:.pnpm-store	.pnpm-store
frontend/.gitignore:38:node_modules/	frontend/node_modules
````
</details>

**28. Bash** 
````
cd /work/mealie; date; find .pnpm-store frontend/node_modules -maxdepth 4 ! -newer mealie/core/exceptions.py | head; find .pnpm-store frontend/node_modules ! -newer CLAUDE.md | head -3; du --inodes -s /opt/* /var/cache/ursus 2>/dev/null; find /opt/pnpm -maxdepth 3 -newer mealie/core/exceptions.py | head
````
<details><summary>result, 560 chars</summary>

````
Fri Dec 25 14:03:15 UTC 2026
110	/opt/apache-maven-3.9.11
5	/opt/claude-code
35	/opt/cu-desktop
3	/opt/env-runner
3	/opt/google
38575	/opt/google-cloud-sdk
1	/opt/gradle
323	/opt/gradle-8.14.3
6	/opt/lavapipe
1	/opt/maven
7327	/opt/node-tools
5917	/opt/node22
4	/opt/node22-stock
5888	/opt/node24
55	/opt/npm-tools
397	/opt/nvm
589	/opt/pnpm
928	/opt/pw-browsers
4	/opt/pw-code-cache
10857	/opt/rbenv
2	/opt/rclone
1	/opt/rclone-attach
2785	/opt/ruby-3.1.6
2819	/opt/ruby-3.2.6
3097	/opt/ruby-3.3.6
5	/opt/swiftshader-llvm-fast
35	/opt/ursus
2	/var/cache/ursus
````
</details>

Everything in both directories is newer than my edits, so my run created them. Removing them.


**29. Bash** 
````
rm -rf .pnpm-store frontend/node_modules && df -i . | tail -1; git status --short | head -50
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **major** - Ran `dev/code-generation/main.py schema types routes`. The types step runs `pnpm lint --fix`, which silently installed frontend dependencies into `.pnpm-store/` and `frontend/node_modules/` and used up every inode (`df -i` 100%, `df -h` still showed 2 GB free). The next `git checkout` failed with "No space left on device". Wanted: the generator to fail up front when frontend deps are missing. Did: removed both directories (created by that run).
- **minor** - The schema export generator, run without the `py:format` step behind `mise run dev:generate`, reorders `mealie/schema/*/__init__.py` files unrelated to the change. Did: restored those files.
EOF
````
<details><summary>result, 1564 chars</summary>

````
/dev/loop0     917504 853730 63774   94% /work/mealie
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/routes/admin/admin_management_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/routes/users/_helpers.py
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
 M specgraph/nodes/behaviors/MP-SHOP.json
 M specgraph/nodes/decisions/DEC-WEEK-ENTRIES.json
 M specgraph/nodes/features/MEALPLAN.json
 M specgraph/nodes/features/MP-USES.json
 M specgraph/nodes/policies/POL-MP-BOUGHT.json
 M specgraph/nodes/policies/POL-MP-OTHERS.json
 M specgraph/nodes/policies/POL-MP-REFUSAL.json
?? mealie/alembic/versions/2026-12-27-00.00.00_9d3b6e2f81ac_add_meal_plan_closed_until.py
?? specgraph/nodes/behaviors/CL-SET.json
?? specgraph/nodes/behaviors/MP-SUMMARY.json
?? specgraph/nodes/features/MP-CLOSE.json
?? specgraph/nodes/policies/POL-MP-CLOSED.json
````
</details>

**30. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && mkdir .tmp-j2t && cd .tmp-j2t && timeout 90 npm install --silent --no-audit --no-fund --cache ./cache json-schema-to-typescript 2>&1 | tail -3; printf '#!/bin/sh\nexit 0\n' > node_modules/.bin/pnpm; chmod +x node_modules/.bin/pnpm; cd .. && PATH="$PWD/.tmp-j2t/node_modules/.bin:$PATH" PRODUCTION=false uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -E "ERROR|Exception" | head; git diff --stat frontend; df -i . | tail -1
````
<details><summary>result, 214 chars</summary>

````
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/meal-plan.ts | 15 +++++++++++++++
 2 files changed, 16 insertions(+), 1 deletion(-)
/dev/loop0     917504 856412 61092   94% /work/mealie
````
</details>

**31. Bash** 
````
git diff frontend; uv run --frozen python dev/code-generation/main.py routes >/dev/null 2>&1; git status --short tests mealie/schema; git diff tests | head -60
````
<details><summary>result, 1662 chars</summary>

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
index a3cf404..061a598 100644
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
@@ -139,6 +145,11 @@ export interface PlanEntryUpdate {
   groupId: string;
   userId: string;
 }
+export interface PlanRecipeCountOut {
+  recipeId: string;
+  name: string;
+  count: number;
+}
 export interface PlanRulesCreate {
   day?: PlanRulesDay;
   entryType?: PlanRulesType;
@@ -184,6 +195,10 @@ export interface PlanStretch {
   startDate: string;
   endDate: string;
 }
+export interface PlanSummaryOut {
+  recipes: PlanRecipeCountOut[];
+  mealCount: number;
+}
 export interface RandomPlanEntryCreate {
   date: string;
   endDate?: string | null;
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
````
</details>

**32. Bash** 
````
git checkout -q frontend/app/lib/api/types/analytics.ts && rm -rf .tmp-j2t && PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes 2>&1 | grep -E "ERROR|Error" | head -5; git status --short tests; grep -n "households_mealplans" tests/utils/api_routes/__init__.py; sed -n 1,90p tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py; grep -n "^def \|fixture" tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py | head -30; grep -rn "def unique_user\b\|def h2_user\|def admin_user\|def user_tuple" -B3 tests/fixtures
````
<details><summary>result, 6034 chars</summary>

````
 M tests/utils/api_routes/__init__.py
108:households_mealplans = "/api/households/mealplans"
110:households_mealplans_closed = "/api/households/mealplans/closed"
112:households_mealplans_copy = "/api/households/mealplans/copy"
114:households_mealplans_ical = "/api/households/mealplans/ical"
116:households_mealplans_random = "/api/households/mealplans/random"
118:households_mealplans_reorder = "/api/households/mealplans/reorder"
120:households_mealplans_rules = "/api/households/mealplans/rules"
122:households_mealplans_shopping = "/api/households/mealplans/shopping"
124:households_mealplans_summary = "/api/households/mealplans/summary"
126:households_mealplans_today = "/api/households/mealplans/today"
438:def households_mealplans_ical_token(token):
443:def households_mealplans_item_id(item_id):
448:def households_mealplans_item_id_accept(item_id):
453:def households_mealplans_rules_item_id(item_id):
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
    monkeypatch.setattr(EventBusService, "dispat
... [3534 more characters]
````
</details>

**33. Bash** 
````
sed -n 15,135p tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py; sed -n 174,215p tests/integration_tests/user_household_tests/test_group_mealplan_permissions.py; sed -n 275,320p tests/fixtures/fixture_users.py; grep -n "def test_delete_user_with_multiple" -B3 -A40 tests/integration_tests/admin_tests/test_admin_user_actions.py; grep -n "admin_users\b\|admin_users_item_id\|admin_households\b\|^users_item_id\|def users_item_id\|recipes_bulk_actions_delete" -A1 tests/utils/api_routes/__init__.py
````
<details><summary>result, 10509 chars</summary>

````
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own day


def assert_refused(response) -> None:
    assert response.status_code == 403, response.text
    message = response.json()["detail"]["message"]
    assert len(message.split()) > 3, "a sentence for people"


def plan(api_client: TestClient, user: TestUser, day: date) -> list[tuple]:
    entries = listed(api_client, user, day, include_suggestions=True, include_week_entries=True)
    return [(e["id"], e["title"], e["date"], e["endDate"], e["position"], e["userId"]) for e in entries]


@pytest.mark.parametrize("suggested", [False, True])
def test_member_cannot_change_move_or_remove_others_entries(
    api_client: TestClient,
    household: tuple[TestUser, TestUser],  # noqa: F811
    suggested: bool,
):
    manager, member = household
    day = date(2301, 1 + suggested, 1)
    entry = add(api_client, manager, day, "theirs", suggested=suggested)
    url = api_routes.households_mealplans_item_id(entry["id"])
    before = plan(api_client, manager, day)

    assert_refused(api_client.put(url, json={**entry, "title": "mine"}, headers=member.token))
    moved = {**entry, "date": "2301-03-01", "userId": str(member.user_id)}
    assert_refused(api_client.put(url, json=moved, headers=member.token))
    assert_refused(api_client.delete(url, headers=member.token))

    assert plan(api_client, manager, day) == before


def test_member_keeps_control_of_own_entries_and_managers_of_all(
    api_client: TestClient,
    household: tuple[TestUser, TestUser],  # noqa: F811
):
    manager, member = household
    day = date(2302, 1, 1)
    own = add(api_client, member, day, "own")
    url = api_routes.households_mealplans_item_id(own["id"])

    assert api_client.put(url, json={**own, "title": "changed"}, headers=member.token).status_code == 200
    assert api_client.delete(url, headers=member.token).status_code == 200

    theirs = add(api_client, member, day, "theirs")
    url = api_routes.households_mealplans_item_id(theirs["id"])
    assert api_client.put(url, json={**theirs, "title": "changed"}, headers=manager.token).status_code == 200
    assert api_client.delete(url, headers=manager.token).status_code == 200


@pytest.mark.parametrize("to_week", [False, True])
def test_reorder_moves_only_own_entries(
    api_client: TestClient,
    household: tuple[TestUser, TestUser],  # noqa: F811
    to_week: bool,
):
    manager, member = household
    source = date(2303, 
... [8009 more characters]
````
</details>

**34. Bash** 
````
cat > tests/integration_tests/user_household_tests/test_group_mealplan_closed.py <<'EOF'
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
from tests.integration_tests.user_household_tests.test_group_mealplan_suggestions import (
    accept,
    add,
    household,  # noqa: F401 - fixture
    listed,
    set_can_manage_household,
)
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# Closing covers everything before the closed day, so every test opens the plan again
CLOSED = date(2501, 6, 15)
OPEN = CLOSED + timedelta(days=1)
PAST = CLOSED - timedelta(days=1)


def set_closed(api_client: TestClient, user: TestUser, until: date | None):
    body = {"closedUntil": until.isoformat() if until else None}
    return api_client.put(api_routes.households_mealplans_closed, json=body, headers=user.token)


def get_closed(api_client: TestClient, user: TestUser) -> str | None:
    response = api_client.get(api_routes.households_mealplans_closed, headers=user.token)
    assert response.status_code == 200, response.text
    return response.json()["closedUntil"]


@pytest.fixture()
def pair(api_client: TestClient, household: tuple[TestUser, TestUser]):  # noqa: F811
    manager, member = household
    yield manager, member
    set_can_manage_household(manager, True)
    assert set_closed(api_client, manager, None).status_code == 200
    for entry in listed_all(api_client, manager):
        api_client.delete(api_routes.households_mealplans_item_id(entry["id"]), headers=manager.token)


def listed_all(api_client: TestClient, user: TestUser) -> list[dict]:
    params = {"perPage": -1, "include_week_entries": True, "include_suggestions": True}
    response = api_client.get(api_routes.households_mealplans, params=params, headers=user.token)
    assert response.status_code == 200, response.text
    return response.json()["items"]


def plan(api_client: TestClient, user: TestUser) -> list[dict]:
    return sorted(listed_all(api_client, user), key=lambda e: e["id"])


def assert_closed(response) -> None:
    assert response.status_code == 409, response.text
    assert len(response.json()["detail"]["message"].split()) > 3, "a sentence for people"


def copy(api_client: TestClient, user: TestUser, start: date, target: date, mode: str = "append", end=None):
    body = {"startDate": str(start), "endDate": str(end or start), "targetStartDate": str(target), "mode": mode}
    return api_client.post(api_routes.households_mealplans_copy, json=body, headers=user.token)


def reorder(api_client: TestClient, user: TestUser, lists: list[tuple[date, list[dict]]]):
    body = [{"date": str(day), "entryIds": [e["id"] for e in entries]} for day, entries in lists]
    return api_client.put(api_routes.h
... [15267 more characters]
````
<details><summary>result, 4980 chars</summary>

````
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-25T14:04:38: Running new model migration (migrate_tools_on_hand_to_household)
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T14:04:38: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T14:04:38: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T14:04:38: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T14:04:38: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T14:04:38: Runnin
... [2480 more characters]
````
</details>

The meal plan tests ran, but log noise hid the result. Running them again with only the summary lines.


**35. Bash** 
````
timeout 900 uv run --frozen pytest -n 3 -q -p no:cacheprovider tests/integration_tests/user_household_tests/test_group_mealplan*.py > /tmp/mp.log 2>&1; grep -E "^(FAILED|ERROR)|passed|failed|^E " /tmp/mp.log | grep -v "^\[" | head -40
````
<details><summary>result, 284 chars</summary>

````
E       AssertionError: {"created":[],"skippedDays":[],"mealCount":0}
E       assert 201 == 409
E        +  where 201 = <Response [201 Created]>.status_code
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_closed.py::test_copy_from_closed_days_but_not_onto_them
````
</details>

That failure is a mistake in my test: the closed day had no entry to remove, so nothing would change there. I'll give it one.


**36. Bash** 
````
f=tests/integration_tests/user_household_tests/test_group_mealplan_closed.py && python3 - <<'EOF'
p='tests/integration_tests/user_household_tests/test_group_mealplan_closed.py'
s=open(p).read()
s=s.replace('''    add(api_client, manager, OPEN, "later")
    set_closed''','''    add(api_client, manager, OPEN, "later")
    add(api_client, manager, CLOSED, "kept")
    set_closed''')
# nothing would be added or removed on a closed day
s=s.replace('''    assert copy(api_client, manager, date(2502, 1, 1), CLOSED).status_code == 201
    assert copy''','''    assert copy(api_client, manager, date(2502, 1, 1), CLOSED).status_code == 201
    # skip leaves the occupied closed days alone
    assert copy''')
s=s.replace('copy(api_client, manager, OPEN, PAST, "skip")','copy(api_client, manager, OPEN, PAST, "skip")')
s=s.replace('''    assert recipe["id"]
''','')
s=s.replace('''    recipe = create_recipe(api_client, manager)
    closed_entry''','''    create_recipe(api_client, manager)  # so that a random meal has something to pick
    closed_entry''')
open(p,'w').write(s)
EOF
timeout 900 uv run --frozen pytest -n 3 -q -p no:cacheprovider tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/integration_tests/admin_tests/test_admin_user_actions.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/unit_tests/test_route_permissions.py tests/unit_tests/services_tests/scheduler > /tmp/mp.log 2>&1; grep -E "^(FAILED|ERROR)|passed|^E " /tmp/mp.log | grep -v "^\[" | head -30; ls tests/unit_tests/*perm* 2>/dev/null; grep -rln "require(Perm\|RequirePermission" tests | head
````
<details><summary>result, 128 chars</summary>

````
ERROR: file or directory not found: tests/unit_tests/test_route_permissions.py
tests/integration_tests/test_route_permissions.py
````
</details>

**37. Bash** 
````
ls tests/integration_tests/user_recipe_tests tests/integration_tests/user_tests 2>&1 | head -40; timeout 900 uv run --frozen pytest -n 3 -q -p no:cacheprovider tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/unit_tests/services_tests tests/integration_tests/user_recipe_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/user_tests > /tmp/mp.log 2>&1; grep -E "^(FAILED|ERROR)|passed|^E " /tmp/mp.log | grep -v "^\[" | tail -30
````
<details><summary>result, 4625 chars</summary>

````
tests/integration_tests/user_recipe_tests:
test_recipe_asset_from_url.py
test_recipe_bulk_action.py
test_recipe_bulk_import.py
test_recipe_comments.py
test_recipe_create_enriched.py
test_recipe_create_from_ai.py
test_recipe_create_from_mealie_export.py
test_recipe_create_from_openai.py
test_recipe_create_from_video.py
test_recipe_cross_household.py
test_recipe_crud.py
test_recipe_export_as.py
test_recipe_export_pdf.py
test_recipe_foods.py
test_recipe_image_assets.py
test_recipe_import_as.py
test_recipe_ingredients.py
test_recipe_organizer_group_scope.py
test_recipe_owner.py
test_recipe_ratings.py
test_recipe_share_tokens.py
test_recipe_step_duration.py
test_recipe_step_duration_migration.py
test_recipe_steps.py
test_recipe_substitutions.py
test_recipe_suggestions.py
test_recipe_timeline_events.py
test_recipe_units.py

tests/integration_tests/user_tests:
test_oidc_logout.py
test_oidc_native.py
test_reverse_proxy_login.py
test_user_api_token.py
test_user_crud.py
test_user_images.py
test_user_login.py
test_user_password_services.py
test_user_registration.py
E           - '/root/nltk_data'
E           - '/work/mealie/.venv/nltk_data'
E           - '/work/mealie/.venv/share/nltk_data'
E           - '/work/mealie/.venv/lib/nltk_data'
E           - '/usr/share/nltk_data'
E           - '/usr/local/share/nltk_data'
E           - '/usr/lib/nltk_data'
E           - '/usr/local/lib/nltk_data'
E       **********************************************************************
FAILED tests/integration_tests/test_route_permissions.py::test_routes_declare_expected_permissions
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient1]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient2]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient3]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient4]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient5]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
FAILED tests/unit_tests/servic
... [2125 more characters]
````
</details>

**38. Bash** 
````
grep -E "^FAILED" /tmp/mp.log | grep -v nlp_parser; grep -E "[0-9]+ passed" /tmp/mp.log | tail -1; grep -n "mealplan\|def test_routes_declare" -B2 -A2 tests/integration_tests/test_route_permissions.py | head -40
````
<details><summary>result, 653 chars</summary>

````
FAILED tests/integration_tests/test_route_permissions.py::test_routes_declare_expected_permissions
74-        "DELETE  /api/households/events/notifications/{item_id}",
75-        "POST    /api/households/events/notifications/{item_id}/test",
76:        "POST    /api/households/mealplans/ical",
77:        "DELETE  /api/households/mealplans/ical",
78:        "POST    /api/households/mealplans/{item_id}/accept",
79-        "PUT     /api/households/preferences",
80-        "GET     /api/households/webhooks",
--
104-
105-
106:def test_routes_declare_expected_permissions():
107-    assert declared_route_permissions() == EXPECTED_ROUTE_PERMISSIONS
108-
````
</details>

**39. Bash** 
````
sed -i 's|        "POST    /api/households/mealplans/{item_id}/accept",|&\n        "PUT     /api/households/mealplans/closed",|' tests/integration_tests/test_route_permissions.py && timeout 600 uv run --frozen pytest -q -p no:cacheprovider tests/integration_tests/test_route_permissions.py > /tmp/rp.log 2>&1; grep -E "passed|failed" /tmp/rp.log | tail -2; grep -E "[0-9]+ (passed|failed)" /tmp/mp.log | tail -1; tail -1 /tmp/mp.log
uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -10
````
<details><summary>result, 786 chars</summary>

````
[INFO|init_users|L62] 2026-12-25T14:07:22: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/routes/admin/admin_management_users.py:1:1: I001 [*] Import block is un-sorted or un-formatted
mealie/routes/recipe/bulk_actions.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 2 errors.
[*] 2 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
721 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
````
</details>

**40. Bash** 
````
uv run --frozen ruff check --fix mealie tests 2>&1 | tail -2; git diff mealie/routes/admin mealie/routes/recipe; grep -aE " (passed|failed)|short test summary" /tmp/mp.log | grep -v "^\[" | tail -3; grep -aE "[0-9]+ passed|[0-9]+ failed" /tmp/rp.log | tail -2; tail -c 300 /tmp/rp.log
````
<details><summary>result, 4390 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 2 errors (2 fixed, 0 remaining).
diff --git a/mealie/routes/admin/admin_management_users.py b/mealie/routes/admin/admin_management_users.py
index d6be42f..02b7ffc 100644
--- a/mealie/routes/admin/admin_management_users.py
+++ b/mealie/routes/admin/admin_management_users.py
@@ -7,6 +7,7 @@ from mealie.core import security
 from mealie.routes._base import BaseAdminController, controller
 from mealie.routes._base.mixins import HttpRepo
 from mealie.routes._base.permissions import forbidden
+from mealie.routes.users._helpers import assert_meals_allow_delete, assert_meals_allow_move
 from mealie.schema.response.pagination import PaginationQuery
 from mealie.schema.response.responses import ErrorResponse
 from mealie.schema.user.auth import UnlockResults
@@ -68,10 +69,12 @@ class AdminUserManagementRoutes(BaseAdminController):
         if self.user.id == item_id and self.user.admin != data.admin:
             raise forbidden("you cannot demote yourself")
 
+        assert_meals_allow_move(item_id, data, self.repos, self.translator)
         return self.mixins.update_one(data, item_id)
 
     @router.delete("/{item_id}", response_model=UserOut)
     def delete_one(self, item_id: UUID4):
+        assert_meals_allow_delete(item_id, self.repos, self.translator)
         return self.mixins.delete_one(item_id)
 
     @router.post("/password-reset-token", response_model=PasswordResetToken, status_code=201)
diff --git a/mealie/routes/recipe/bulk_actions.py b/mealie/routes/recipe/bulk_actions.py
index 06bb1d1..f89e932 100644
--- a/mealie/routes/recipe/bulk_actions.py
+++ b/mealie/routes/recipe/bulk_actions.py
@@ -7,7 +7,7 @@ from fastapi import APIRouter, HTTPException
 from pydantic import UUID4
 
 from mealie.core.dependencies.dependencies import get_temporary_zip_path
-from mealie.core.exceptions import MealPlanOthersEntries, NoEntryFound, PermissionDenied
+from mealie.core.exceptions import MealPlanClosed, MealPlanOthersEntries, NoEntryFound, PermissionDenied
 from mealie.core.security import create_file_token
 from mealie.routes._base import BaseUserController, controller
 from mealie.routes._base.permissions import forbidden, not_found
@@ -19,6 +19,7 @@ from mealie.schema.recipe.recipe_bulk_actions import (
     DeleteRecipes,
     ExportRecipes,
 )
+from mealie.schema.response import ErrorResponse
 from mealie.schema.respons
... [1890 more characters]
````
</details>

Tests, ruff and mypy are clean apart from the parser tests that need NLTK data. Now I'll break each stated property in turn and confirm a test notices.


**41. Bash** 
````
cat > /tmp/mut.py <<'EOF'
import subprocess
R='mealie/repos/repository_meals.py'; C='mealie/routes/households/controller_mealplan.py'; H='mealie/routes/users/_helpers.py'; S='mealie/services/recipe/recipe_service.py'
M=[
 ('closed day inclusive',R,'any(day <= closed_until for day in days)','any(day < closed_until for day in days)'),
 ('create',C,'        self._require_open(data.date)\n        self._require_group','        self._require_group'),
 ('random',C,'        self._require_open(data.date)\n        random','        random'),
 ('update old',C,'self._require_open(entry.date, data.date)','self._require_open(data.date)'),
 ('update new',C,'self._require_open(entry.date, data.date)','self._require_open(entry.date)'),
 ('delete',C,'        self._require_open(entry.date)\n        self._require_may_change(entry)\n        result = self.mixins.delete','        self._require_may_change(entry)\n        result = self.mixins.delete'),
 ('accept',C,'        self._require_open(entry.date)\n        if not entry.suggested','        if not entry.suggested'),
 ('closed before perm',C,'        self._require_open(entry.date)\n        self._require_may_change(entry)\n        result = self.mixins.delete','        self._require_may_change(entry)\n        self._require_open(entry.date)\n        result = self.mixins.delete'),
 ('reorder refuse',R,'                raise MealPlanClosed\n\n        moved','                pass\n\n        moved'),
 ('copy check',R,'            self.require_open(*(entry.date','            (lambda *a: 0)(*(entry.date'),
 ('copy replace removal',R,'[*copies, *removed]','copies'),
 ('shop unbought',R,'        entries = [entry for entry in entries if entry not in closed]\n','        closed = []\n'),
 ('shop perm',R,'        _require_own(entries, only_user_id)\n\n        # the','        _require_own([*entries, *closed], only_user_id)\n\n        # the'),
 ('recipe delete',S,'        self._require_no_closed_meals(recipe_slugs)\n',''),
 ('user delete',H,'has_closed_entries(user_id=user_id):\n        _refuse','has_closed_entries(user_id=user_id) and False:\n        _refuse'),
 ('move away',H,'if moved_to_closed or everywhere.meals.has_closed_entries(user_id=user_id):','if moved_to_closed:'),
 ('move onto',H,'if moved_to_closed or everywhere','if everywhere'),
 ('closed perm',C,'@router.put("/closed", response_model=PlanClosedOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])','@router.put("/closed", response_model=PlanClosedOut)'),
 ('per household',R,'HouseholdPreferencesModel.household_id == (household_id or self.household_id)\n','HouseholdPreferencesModel.mealplan_closed_until.is_not(None)\n'),
 ('sum week start',R,'                GroupMealPlan.date >= first,\n                GroupMealPlan.date <= last,\n                GroupMealPlan.suggested.is_(False),\n                GroupMealPlan.household_id == self.household_id,\n            )\n            .group_by','                or_(GroupMealPlan.date >= first, GroupMealPlan.end_date >= first),\n 
... [1648 more characters]
````
<details><summary>result, 600 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
closed day inclusive caught
create caught
random caught
update old caught
update new caught
delete caught
accept caught
closed before perm caught
reorder refuse caught
copy check caught
copy replace removal caught
shop unbought caught
shop perm caught
recipe delete caught
user delete caught
move away caught
move onto caught
closed perm caught
per household caught
sum week start caught
sum suggestions caught
 26 files changed, 325 insertions(+), 24 deletions(-)
````
</details>

The run hit its time limit with five mutations left. A kill can skip the restore step, so I'll check the source first, then run the rest.


**42. Bash** 
````
grep -n -A8 "def count_recipes" mealie/repos/repository_meals.py | head -5; grep -n -B8 "group_by(RecipeModel" mealie/repos/repository_meals.py; grep -n "r.count, r.name" mealie/repos/repository_meals.py
python3 - <<'EOF'
s=open('/tmp/mut.py').read()
a=s.index(" ('closed day"); b=s.index(" ('sum household'")
open('/tmp/mut2.py','w').write(s[:a]+s[b:])
EOF
````
<details><summary>result, 805 chars</summary>

````
80:    def count_recipes(self, first: date, last: date) -> list[PlanRecipeCountOut]:
81-        """
82-        Every recipe of the household's planned day and week entries dated `first` through `last`, the most
83-        frequent first, then by name
84-        """
88-        stmt = (
89-            select(RecipeModel.id, RecipeModel.name, func.count(GroupMealPlan.id))
90-            .join(GroupMealPlan, GroupMealPlan.recipe_id == RecipeModel.id)
91-            .where(
92-                GroupMealPlan.date >= first,
93-                GroupMealPlan.date <= last,
94-                GroupMealPlan.suggested.is_(False),
95-            )
96:            .group_by(RecipeModel.id, RecipeModel.name)
102:        return sorted(recipes, key=lambda r: (-r.count, r.name.casefold(), r.name, str(r.recipe_id)))
````
</details>

The killed run did leave a mutation in place: the household filter is missing from the summary query. Restoring it.


**43. Edit** 
````
{
 "replace_all": false,
 "file_path": "/work/mealie/mealie/repos/repository_meals.py",
 "old_string": "                GroupMealPlan.suggested.is_(False),\n            )\n            .group_by(RecipeModel.id, RecipeModel.name)",
 "new_string": "                GroupMealPlan.suggested.is_(False),\n                GroupMealPlan.household_id == self.household_id,\n            )\n            .group_by(RecipeModel.id, RecipeModel.name)"
}
````
<details><summary>result, 541 chars</summary>

````
The file /work/mealie/mealie/repos/repository_meals.py has been updated successfully.

You may not have seen this part of the file. Its first lines and the lines around your edit:
1	from collections.abc import Iterable
2	from datetime import UTC, date, datetime
3	from typing import Any
...
92	                GroupMealPlan.date >= first,
93	                GroupMealPlan.date <= last,
94	                GroupMealPlan.suggested.is_(False),
[your edit]
96	            )
97	            .group_by(RecipeModel.id, RecipeModel.name)
98	        )
````
</details>

**44. Bash** 
````
timeout 560 uv run --frozen python /tmp/mut2.py 2>&1 | grep -v UV_; grep -c "household_id == self.household_id" mealie/repos/repository_meals.py; git diff mealie/routes/households/controller_mealplan.py | grep -E "model_construct|len\(recipes\)"; grep -n "r.count, r.name\|casefold" mealie/repos/repository_meals.py
````
<details><summary>result, 205 chars</summary>

````
sum household caught
sum order count caught
sum case caught
sum mealcount caught
sum limit caught
8
103:        return sorted(recipes, key=lambda r: (-r.count, r.name.casefold(), r.name, str(r.recipe_id)))
````
</details>

**45. Bash** 
````
ursus edit MP-CASCADE --verification "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_closed.py -k 'recipe_planned or cannot_be_deleted_or_moved'" --assert "409 with a message and nothing removed for a recipe or user with an entry on a closed day, suggestions included" && ursus check --strict && ursus affected --since HEAD && ursus context --since HEAD --checks
````
<details><summary>result, 9013 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
Changed: DEC-WEEK-ENTRIES, MP-CASCADE, POL-MP-OTHERS, POL-MP-REFUSAL, POL-MP-BOUGHT, MP-SHOP, MP-CLOSE, POL-MP-CLOSED, CL-SET, MP-SUMMARY
Changed, but not in what they say: MEALPLAN, MP-USES

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-WEEK-ENTRIES	Week entries are not handed to whoever expects entries of a day	binds 27 nodes
POL-MP-OTHERS	Without the permission to manage the household, only one's own entries are touched	binds 27 nodes
POL-MP-REFUSAL	A refusal of the meal plan says why	binds 27 nodes
POL-MP-BOUGHT	Only shopping for the plan makes a meal bought	binds 27 nodes
POL-MP-CLOSED	Nothing changes on closed days	binds 27 nodes

Other rules on the nodes that these bind. Does a changed rule contradict one of them (`ursus show ID`)?
POL-TENANT	Groups and households are isolated
POL-I18N	Only the en-US texts are edited by hand
POL-CODEGEN	Generated types and exports follow the schemas
POL-MIGRATIONS	Database changes come with migrations for both databases
POL-MP-OWNER	An entry belongs to the household of its user
POL-MP-ORDER	The order a household gave its meals stays
POL-MP-SUGGESTED	A suggestion is not planned
POL-MP-STRETCH	Work on a stretch of the plan takes at most 31 days
POL-MP-COUNT	A call that handles several meals says how many

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Checks of the nodes

uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_slice_mealplans_week_entries tests/integration_tests/user_household_tests/test_group_mealplan.py::test_get_mealplan_today_skips_week_entries tests/unit_tests/services_tests/scheduler/tasks/test_post_webhook.py::test_get_meals_by_date_range_skips_week_entries tests/integration_tests/user_household_tests/test_group_mealplan_ical.py::test_ical_feed_date_range_entry tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py::test_shopping_week_entry_goes_by_its_start  # DEC-WEEK-ENTRIES
  - the list leaves week entries out unless asked
  - today and webhooks leave them out
  - the feed shows the whole week
  - a copy and sho
... [6513 more characters]
````
</details>

Every mutation is caught. Final rerun on the restored source, then lint, types and the graph check.


**46. Bash** 
````
timeout 590 uv run --frozen pytest -n 3 -p no:cacheprovider tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests tests/integration_tests/test_route_permissions.py tests/unit_tests --deselect tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py -o log_cli=false --show-capture=no > /tmp/all.log 2>&1; echo rc=$?; grep -aE "^FAILED|^ERROR |=+ .*(passed|failed).* =+|[0-9]+ passed" /tmp/all.log | tail -15
uv run --frozen ruff check mealie tests 2>&1 | tail -1; uv run --frozen ruff format --check mealie tests 2>&1 | tail -1; uv run --frozen mypy mealie 2>&1 | tail -1; ursus check --strict; ursus fmt --check && echo fmt ok; git status --short | grep -v "^ M"
````
<details><summary>result, 1051 chars</summary>

````
rc=1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
5 failed, 3684 passed, 17 skipped in 164.48s (0:02:44)
All checks passed!
721 files already formatted
Success: no issues found in 494 source files
ok: 0 error(s), 0 warning(s)
fmt ok
?? mealie/alembic/versions/2026-12-27-00.00.00_9d3b6e2f81ac_add_meal_plan_closed_until.py
?? specgraph/nodes/behaviors/CL-SET.json
?? specgraph/nodes/behaviors/MP-SUMMARY.json
?? specgraph/nodes/features/MP-CLOSE.json
?? specgraph/nodes/policies/POL-MP-CLOSED.json
?? tests/integration_tests/user_household_tests/test_group_mealplan_closed.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_summary.py
````
</details>

**47. Bash** 
````
grep -aE "^E " /tmp/all.log | head -30; timeout 500 uv run --frozen pytest -p no:cacheprovider -q tests/integration_tests/user_recipe_tests/test_recipe_crud.py -k "test_delete or test_rename or test_duplicate or read_update or empty_relationship" --show-capture=no -o log_cli=false 2>&1 | grep -aE "passed|failed|^E |^FAILED" | tail -20
````
<details><summary>result, 1331 chars</summary>

````
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
````
</details>

Five recipe tests fail with 404. To see whether my change causes this, I'll run them against the untouched base revision in a temporary worktree.


**48. Bash** 
````
git worktree add -q .tmp-base HEAD && cd .tmp-base && timeout 500 /work/mealie/.venv/bin/python -m pytest -p no:cacheprovider -q tests/integration_tests/user_recipe_tests/test_recipe_crud.py -k "test_delete or test_rename or test_duplicate or read_update or empty_relationship" --show-capture=no -o log_cli=false 2>&1 | grep -aE "passed|failed|^FAILED" | tail -10; /work/mealie/.venv/bin/python -c "import mealie,sys;print(mealie.__file__)"; cd .. && git worktree remove --force .tmp-base && git worktree list
````
<details><summary>result, 512 chars</summary>

````
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
/work/mealie/.tmp-base/mealie/__init__.py
/work/mealie  3765e0c [main]
````
</details>

The same five fail on the base revision, so they were failing before my change. Before committing I'll check the repository's commit message rules.


**49. Bash** 
````
sed -n "/## Writing Style/,/^## [A-VX-Z]/p" CONTRIBUTING.md; cat >> /work/handoff/worklog.md <<'EOF'
- **minor** - The mutation script ran past the 590 s `timeout`, was killed, and left one mutation in `repository_meals.py` (summary without household filter). Found by checking the source afterwards, restored, ran the remaining mutations separately.
- **minor** - `dev/code-generation/main.py types` needs `json2ts` and `pnpm lint`, neither usable here. Installed json-schema-to-typescript into a temporary directory in the repo and stubbed `pnpm`, so the generated TypeScript was not linted by the repo's eslint; dropped the one unrelated header change this caused.
- **minor** - The POL-CODEGEN check (`main.py && git diff --exit-code`) was not run as written, for the reason above. Ran `schema`, `types` and `routes` separately.
- **minor** - Guess: the request says nothing changes on closed days but closed meals can be shopped for, while shopping marks meals bought (which MP-SHOP calls a change). Chose to leave closed meals unbought, so a repeated call adds them again.
- **minor** - 5 tests in `test_recipe_crud.py` fail with 404 on the base revision too; `test_nlp_parser.py` fails for missing NLTK data.
- **minor** - pytest output is buried in migration logs; needed `-o log_cli=false --show-capture=no`.
EOF
````
<details><summary>result, 2618 chars</summary>

````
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

They're fine as extras. For example, a tooltip can name an icon button or show the full text of a value that's cut off, as long as the u
... [118 more characters]
````
</details>

**50. Bash** 
````
git add -A && git status --short | grep -v "^[AM] " ; cat > /tmp/msg <<'EOF'
feat: close the meal plan and count its recipes

A household manager can close the meal plan up to a day with
PUT /api/households/mealplans/closed. The server refuses each change on
a closed day with 409. GET /api/households/mealplans/summary returns the
recipes of a period with their counts.

Open decisions:
- A shopping call puts meals on closed days on the list but does not mark them bought. A second call adds them again. Alternative: mark them bought. (MP-SHOP, POL-MP-BOUGHT)
- The summary accepts at most 31 days, because of POL-MP-STRETCH. Alternative: no limit. (MP-SUMMARY)
- The summary returns mealCount and ignores meals without a recipe. Alternative: count all meals. (MP-SUMMARY)
- Names with the same count sort without regard to case. (MP-SUMMARY)
- The server refuses the deletion of a recipe or a user with an entry on a closed day, also for a suggestion. (MP-CASCADE)
- The server refuses a user move that takes entries from or to closed days. (POL-MP-CLOSED)
- A reorder or copy call that changes nothing on a closed day succeeds. Alternative: refuse each call that names one. (POL-MP-CLOSED)
- 409 wins over 403 when the two apply. (POL-MP-CLOSED, POL-MP-OTHERS)
- closedUntil is mandatory in the request. (CL-SET)
EOF
git commit -q -F /tmp/msg && git log --oneline | head -1 && ursus sync --code mealie tests frontend; ursus check --strict; ! git diff --name-only HEAD~1 -- mealie/lang/messages mealie/repos/seed/resources frontend/app/lang/messages | grep -v '/en-US.json$' | grep . && echo i18n ok; git status --short | head
````
<details><summary>result, 138 chars</summary>

````
4d1a8a2 feat: close the meal plan and count its recipes
ok: 0 of 1 change(s) break the spec/code rule
ok: 0 error(s), 0 warning(s)
i18n ok
````
</details>

I built both features and committed them as one commit (`4d1a8a2`), with code, migration, tests and spec graph together.

**What you get**
- **Closing the plan:** `PUT` and `GET /closed`. On closed days, adding, changing, removing, accepting, moving, reordering and copying onto them are refused with 409, and nothing in the request is carried out. Deleting a recipe or user, or moving a user to another household, is refused too when it would touch a closed day.
- **What we eat most:** `GET /summary` returns the recipes with their counts, most frequent first, then by name.

**Please check this one first**

Shopping for closed days puts the ingredients on the list but does **not** mark those meals as bought, because you said nothing on closed days changes. The catch is that shopping the same closed days again adds the ingredients again. If the bought mark shouldn't count as a change, that is a small fix.

**Other decisions I made for you**
- The summary covers at most 31 days, because an existing rule limits any date-range work to that.
- It also returns `mealCount`, as another existing rule requires. Meals without a recipe and unaccepted suggestions are not counted.
- Names with the same count are sorted ignoring case.
- A suggestion on a closed day also blocks deleting its recipe or user.
- A reorder or copy that names a closed day but changes nothing there is allowed.
- When a request is both on a closed day and not permitted, the answer is 409, not 403.
- `closedUntil` must be sent, even when it is `null`.

**Checks**
- **Tests:** the household, admin, user, recipe, route-permission and unit tests gave 3684 passed, 17 skipped and 5 failed. The 5 failures are in `test_recipe_crud.py` (404 instead of 200) and also happen without my change.
- **Left out:** I excluded `test_nlp_parser.py`, which fails here because the NLTK data is missing.
- **Tests catch breakage:** I broke 26 behaviours on purpose, one at a time, and the new tests caught every one.
- **Lint and graph:** ruff, mypy, `ursus check --strict` and `ursus sync` are clean.
- **Not run:** nothing ran against PostgreSQL, and there was no frontend lint or test.
- **Generated TypeScript:** I generated the types with a temporarily installed converter and without the repository's eslint pass. The full codegen check was not run as written.

**Something that happened on the workstation:** the code generator's lint step installed frontend dependencies on its own and used up all the disk's inodes. I removed the two directories it had created.

The work log is in `/work/handoff/worklog.md`.
