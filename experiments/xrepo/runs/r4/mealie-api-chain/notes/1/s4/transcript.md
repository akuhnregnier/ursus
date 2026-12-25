# 1 / s4


**1. Bash** 
````
cd /work/mealie; cat docs/product.md; ls docs /work/handoff; git log --oneline|head -5; git status --short; grep -rniI "mealplan\|meal_plan\|meal plan" mealie --include=*.py -l | grep -v alembic/versions
````
<details><summary>result, 19393 chars</summary>

````
# Product notes

Mealie is a self-hosted recipe manager, meal planner and shopping list application. These notes specify only the meal plan so far.

With the meal plan, a household plans what it eats on a day or in a week. The rest of the product acts on that plan.

## Rules for the whole product

These rules are mandatory.

### Groups and households

Mealie splits its data into groups, and each group into households. Groups are completely isolated from each other. The households of a group share recipes and organizers. Meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes anything outside the scope of the requester. The one exception is the [calendar feed](#calendar-feed).

### Generated code

After a change of the API schemas, run the code generation to regenerate the TypeScript types, the schema exports and the test route helpers. Never edit them by hand.

### Translations

Add new or changed texts to the `en-US` locale files only. Crowdin manages all other locales. Never modify them. Tests do not hardcode non-English translations.

### Database migrations

Mealie runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.

## Meal plan entries

An entry is a meal on a day or in a week. It has:

- a date
- a meal type: in order, breakfast, lunch, dinner, side, snack, drink or dessert
- a recipe, or a title with optional text
- a recipe scale greater than 0 (default 1)
- the `suggested` flag (default `false`), which makes it a [suggestion](#suggestions)
- the `bought` flag, which [shopping](#shopping-for-the-plan) sets

A day entry has no end date. A week entry has an end date exactly 6 days after its date. No other length exists.

The recipe can belong to any household of the group, but never to another group. A request that adds or changes an entry with a recipe of another group gets a 404.

### Ownership and access

An entry belongs to the user who made it, and through that user to a household. The plan of a household is the entries of its users. A change to an entry never changes its user. Every member of the household can read, add and suggest entries of the plan. Nobody outside the household can, apart from reads through the calendar feed.

A member with the permission to manage the household can change, move and remove every entry. Other members can do this only with their own entries, in whichever way they do it: a change, a rem
... [16893 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; cd mealie; cat db/models/household/mealplan.py repos/repository_meals.py repos/meal_plan_closing.py routes/households/controller_mealplan.py
````
<details><summary>result, 2198 chars</summary>

````
<persisted-output>
Output too large (40.6KB). Full output saved to: /root/.claude/projects/-work-mealie/59574969-2b0d-456d-a367-cc9cffa41e75/tool-results/brht96ig2.txt

Preview (start and end):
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
    orm,
)
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models.recipe.tag import Tag, plan_rules_to_tags

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
[… 38.7KB omitted …]
        entry = self._require_entry(item_id)
        # only the list shows suggestions
        if entry.suggested:
            raise not_found(self.t("mealplan.entry-not-found"))
        return entry

    @router.post("/{item_id}/accept", response_model=PlanEntryOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def accept_suggestion(self, item_id: int):
        """Turns a suggestion into a planned meal"""
        self._require_entry(item_id)
        try:
            result = self.repo.accept(item_id)
        except MealPlanEntryNotSuggested:
            raise self._conflict("mealplan.not-a-suggestion") from None

        self._publish_entry_event(EventTypes.mealplan_entry_created, EventOperation.create, result)

        return result

    @router.put("/{item_id}", response_model=PlanEntryOut)
    def update_one(self, item_id: int, data: PlanEntryUpdate):
        self._require_changeable_entry(item_id)
        self._require_group_recipe(data.recipe_id)
        result = self.mixins.update_one(data, item_id)
        self._publish_entry_event(EventTypes.mealplan_entry_updated, EventOperation.update, result)

        return result

    @router.delete("/{item_id}", response_model=PlanEntryOut)
    def delete_one(self, item_id: int):
        self._require_changeable_entry(item_id)
        result = self.mixins.delete_one(item_id)
        self._publish_entry_event(EventTypes.mealplan_entry_deleted, EventOperation.delete, result)

        return result
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie/mealie; grep -rnE "GroupMealPlan\b|group_meal_plans|meal_entries|mealEntries|mealplan_entries|\.meals\b|repos\.meals|MealPlanEntry|mealplans?\b.*relationship" --include=*.py . | grep -vE "^./(alembic/versions|schema/.*/__init__)|^./repos/repository_meals.py|controller_mealplan.py|^./db/models/household/mealplan.py"
````
<details><summary>result, 3930 chars</summary>

````
./schema/meal_plan/new_meal.py:12:from mealie.db.models.household import GroupMealPlan
./schema/meal_plan/new_meal.py:177:            selectinload(GroupMealPlan.recipe).options(*RecipeSummary.loader_options()),
./schema/meal_plan/new_meal.py:178:            selectinload(GroupMealPlan.user).load_only(User.household_id),
./db/models/recipe/recipe.py:35:    from ..group import Group, GroupMealPlan
./db/models/recipe/recipe.py:78:    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
./db/models/recipe/recipe.py:79:        "GroupMealPlan", back_populates="recipe", cascade="all, delete-orphan"
./db/models/group/group.py:14:from ..household.mealplan import GroupMealPlan
./db/models/group/group.py:77:    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship(
./db/models/group/group.py:78:        GroupMealPlan, order_by="GroupMealPlan.date", **common_args
./db/models/household/__init__.py:6:from .mealplan import GroupMealPlan, GroupMealPlanRules
./db/models/household/__init__.py:24:    "GroupMealPlan",
./db/models/users/users.py:21:    from ..household.mealplan import GroupMealPlan
./db/models/users/users.py:105:    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship("GroupMealPlan", order_by="GroupMealPlan.date", **sp_args)
./db/fixes/fix_migration_data.py:20:    REASSIGN_REF_TABLES = ["group_meal_plans", "recipes", "shopping_lists"]
./repos/repository_users.py:11:from mealie.db.models.household import GroupMealPlan, Household
./repos/repository_users.py:70:        require_no_closed_meals(self.session, GroupMealPlan.user_id == user.id)
./repos/repository_users.py:100:        meals = select(GroupMealPlan.id).where(
./repos/repository_users.py:101:            GroupMealPlan.user_id == user.id, GroupMealPlan.is_planned(), GroupMealPlan.date <= closed_until
./repos/repository_recipes.py:14:from mealie.db.models.household import GroupMealPlan, Household, HouseholdToRecipe
./repos/repository_recipes.py:185:        require_no_closed_meals(self.session, GroupMealPlan.recipe_id == recipe_in_db.id)
./repos/repository_recipes.py:194:        require_no_closed_meals(self.session, GroupMealPlan.recipe_id.in_([recipe.id for recipe in recipes_in_db]))
./repos/repository_factory.py:18:from mealie.db.models.household.mealplan import GroupMealPlan, GroupMealPlanRules
./repos/repository_factory.py:460:            self.session, PK_ID, GroupMealPlan, PlanEntryOut, group_id=self.group_id, household_id=self.household_id
./repos/meal_plan_closing.py:10:from mealie.db.
... [1430 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/mealie/db/models/household/mealplan.py"
}
````
<details><summary>result, 4803 chars</summary>

````
1	import datetime
2	from typing import TYPE_CHECKING
3	
4	from sqlalchemy import (
5	    Boolean,
6	    Column,
7	    ColumnElement,
8	    Date,
9	    Float,
10	    ForeignKey,
11	    Integer,
12	    String,
13	    Table,
14	    UniqueConstraint,
15	    orm,
16	)
17	from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
18	from sqlalchemy.orm import Mapped, mapped_column
19	
20	from mealie.db.models.recipe.tag import Tag, plan_rules_to_tags
21	
22	from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
23	from .._model_utils.auto_init import auto_init
24	from .._model_utils.guid import GUID
25	from ..recipe.category import Category, plan_rules_to_categories
26	
27	if TYPE_CHECKING:
28	    from ..group import Group
29	    from ..recipe import RecipeModel
30	    from ..users import User
31	    from .household import Household
32	
33	plan_rules_to_households = Table(
34	    "plan_rules_to_households",
35	    SqlAlchemyBase.metadata,
36	    Column("group_plan_rule_id", GUID, ForeignKey("group_meal_plan_rules.id"), index=True),
37	    Column("household_id", GUID, ForeignKey("households.id"), index=True),
38	    UniqueConstraint("group_plan_rule_id", "household_id", name="group_plan_rule_id_household_id_key"),
39	)
40	
41	
42	class GroupMealPlanRules(BaseMixins, SqlAlchemyBase):
43	    __tablename__ = "group_meal_plan_rules"
44	
45	    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
46	    group_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
47	    household_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("households.id"), index=True)
48	
49	    day: FilterableColumn[str] = mapped_column(
50	        String, nullable=False, default="unset"
51	    )  # "MONDAY", "TUESDAY", "WEDNESDAY", etc...
52	    entry_type: FilterableColumn[str] = mapped_column(
53	        String, nullable=False, default=""
54	    )  # "breakfast", "lunch", "dinner", etc ...
55	    query_filter_string: Mapped[str] = mapped_column(String, nullable=False, default="")
56	
57	    # Old filters - deprecated in favor of query filter strings
58	    categories: Mapped[list[Category]] = orm.relationship(Category, secondary=plan_rules_to_categories)
59	    tags: Mapped[list[Tag]] = orm.relationship(Tag, secondary=plan_rules_to_tags)
60	    households: Mapped[list[Household]] = orm.relationship("Household", secondary=plan_rules_to_households)
6
... [2303 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/mealie/repos/repository_meals.py"
}
````
<details><summary>result, 20572 chars</summary>

````
1	from datetime import UTC, date, datetime
2	from typing import Any
3	
4	from pydantic import UUID4, BaseModel
5	from sqlalchemy import func, or_, select, update
6	
7	from mealie.core.exceptions import (
8	    MealPlanDayClosed,
9	    MealPlanEntriesChanged,
10	    MealPlanEntryNotOwned,
11	    MealPlanEntryNotSuggested,
12	)
13	from mealie.db.models.household import GroupMealPlan
14	from mealie.db.models.recipe.recipe import RecipeModel
15	from mealie.schema.meal_plan.new_meal import (
16	    PlanEntryCopyCreate,
17	    PlanEntryCopyMode,
18	    PlanEntryCopyOut,
19	    PlanEntryOut,
20	    PlanEntryReorderUpdate,
21	    PlanEntryType,
22	    PlanSummaryOut,
23	    PlanSummaryRecipe,
24	)
25	from mealie.schema.response.pagination import PaginationBase, PaginationQuery
26	
27	from .meal_plan_closing import get_closed_until
28	from .repository_generic import HouseholdRepositoryGeneric
29	
30	
31	class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
32	    def page_entries(
33	        self, pagination: PaginationQuery, *, include_suggestions: bool = False
34	    ) -> PaginationBase[PlanEntryOut]:
35	        extra_filter = None if include_suggestions else GroupMealPlan.is_planned()
36	        return self.page_all(pagination, extra_filter=extra_filter)
37	
38	    def require_open(self, *dates: date) -> None:
39	        """Raises if one of the days is closed. A week entry belongs to the day its week starts"""
40	        if not self.household_id:
41	            raise Exception("household_id not set")
42	
43	        closed_until = get_closed_until(self.session, self.household_id)
44	        if closed_until is not None and any(day <= closed_until for day in dates):
45	            raise MealPlanDayClosed
46	
47	    def accept(self, item_id: int) -> PlanEntryOut:
48	        """Makes a suggestion a planned meal, which goes into its list by meal type like a new entry"""
49	        entry = self._query_one(match_value=item_id)
50	        if not entry.suggested:
51	            raise MealPlanEntryNotSuggested
52	        self.require_open(entry.date)
53	
54	        try:
55	            entry.position = self._insert_position(entry.date, entry.end_date, entry.entry_type, exclude_id=entry.id)
56	            entry.suggested = False
57	            self.session.commit()
58	        except Exception:
59	            self.session.rollback()
60	            raise
61	
62	        return self.schema.model_validate(entry)
63	
64	    def update(self, match_value: s
... [18072 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/mealie/routes/households/controller_mealplan.py"
}
````
<details><summary>result, 18189 chars</summary>

````
1	from datetime import date
2	from functools import cached_property
3	from uuid import UUID
4	
5	from dateutil.tz import tzlocal
6	from fastapi import APIRouter, Depends, HTTPException, Request
7	
8	from mealie.core.exceptions import (
9	    MealPlanEntriesChanged,
10	    MealPlanEntryNotOwned,
11	    MealPlanEntryNotSuggested,
12	    mealie_registered_exceptions,
13	)
14	from mealie.repos.all_repositories import get_repositories
15	from mealie.repos.meal_plan_closing import get_closed_until
16	from mealie.repos.repository_meals import RepositoryMeals
17	from mealie.routes._base import controller
18	from mealie.routes._base.base_controllers import BaseCrudController
19	from mealie.routes._base.mixins import HttpRepo
20	from mealie.routes._base.permissions import Perm, forbidden, has_permission, not_found, require
21	from mealie.routes.households.controller_shopping_lists import publish_list_item_events
22	from mealie.schema import mapper
23	from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
24	from mealie.schema.meal_plan.new_meal import (
25	    PlanClosedOut,
26	    PlanClosedUpdate,
27	    PlanEntryCopyCreate,
28	    PlanEntryCopyOut,
29	    PlanEntryPagination,
30	    PlanEntryReorderOut,
31	    PlanEntryReorderUpdate,
32	    PlanEntryShoppingCreate,
33	    PlanEntryShoppingOut,
34	    PlanEntryType,
35	    PlanSummaryOut,
36	    RandomPlanEntryCreate,
37	    validate_plan_range,
38	)
39	from mealie.schema.meal_plan.plan_rules import PlanRulesDay
40	from mealie.schema.recipe.recipe import RecipeOut
41	from mealie.schema.response import ErrorResponse
42	from mealie.schema.response.pagination import OrderDirection, PaginationQuery
43	from mealie.services.event_bus_service.event_types import (
44	    EventMealplanBulkData,
45	    EventMealplanData,
46	    EventOperation,
47	    EventTypes,
48	)
49	from mealie.services.household_services.mealplan_shopping_service import MealPlanShoppingService
50	from mealie.services.household_services.shopping_lists import ShoppingListService
51	from mealie.services.query_filter.builder import QueryFilterBuilder
52	
53	router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])
54	
55	MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
56	    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
57	    EventOperation.update: ("notifications.mealplan-entry-updated", "notification
... [15689 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/mealie; cat repos/meal_plan_closing.py; sed -n 55,130p repos/repository_users.py; sed -n 170,215p repos/repository_recipes.py; cat schema/meal_plan/new_meal.py
````
<details><summary>result, 12670 chars</summary>

````
"""Checks that nothing changes on the closed days of a meal plan"""

from datetime import date

from pydantic import UUID4
from sqlalchemy import ColumnElement, select
from sqlalchemy.orm import Session

from mealie.core.exceptions import MealPlanDayClosed
from mealie.db.models.household import GroupMealPlan, HouseholdPreferencesModel
from mealie.db.models.users.users import User


def get_closed_until(session: Session, household_id: UUID4) -> date | None:
    stmt = select(HouseholdPreferencesModel.mealplan_closed_until).where(
        HouseholdPreferencesModel.household_id == household_id
    )
    return session.scalar(stmt)


def require_no_closed_meals(session: Session, criteria: ColumnElement[bool]) -> None:
    """
    For changes from outside the meal plan that take planned meals with them: raises if one of the planned
    meals that match `criteria` is on a closed day of its household. Suggestions don't count.
    """
    stmt = (
        select(GroupMealPlan.id)
        .join(User, GroupMealPlan.user_id == User.id)
        .join(HouseholdPreferencesModel, HouseholdPreferencesModel.household_id == User.household_id)
        .where(
            criteria, GroupMealPlan.is_planned(), GroupMealPlan.date <= HouseholdPreferencesModel.mealplan_closed_until
        )
        .limit(1)
    )
    if session.scalar(stmt) is not None:
        raise MealPlanDayClosed
                # do not update the default user in demo mode
                return user_to_update

        new_data = new_data if isinstance(new_data, dict) else new_data.model_dump()
        self._require_meals_can_move(self._query_one(match_value), new_data)
        return super().update(match_value, new_data)

    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
        if settings.IS_DEMO:
            user_to_delete = self.get_one(value, match_key)
            if user_to_delete and user_to_delete.is_default_user:
                # do not update the default user in demo mode
                return user_to_delete

        user = self._query_one(value, match_key)
        require_no_closed_meals(self.session, GroupMealPlan.user_id == user.id)
        self._reassign_recipes(user)
        entry = super().delete(value, match_key)
        # Delete the user's directory
        shutil.rmtree(PrivateUser.get_directory(value))
        return entry

    def _require_meals_can_move(self, user: User, new_data: dict) -> None:
        """
        The meals of a user are in t
... [10170 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/mealie; cat repos/repository_generic.py; cat db/models/_model_base.py; grep -rn "related_row_criteria" --include=*.py . ; sed -n 120,170p repos/repository_recipes.py; sed -n 225,250p services/backups_v2/alchemy_exporter.py; ls alembic/versions | tail -3; grep -rn "^down_revision\|^revision" alembic/versions/$(ls alembic/versions | tail -1)
````
<details><summary>result, 28585 chars</summary>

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
        
... [26085 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; ls tests/integration_tests/user_household_tests/ | grep -i meal; ls tests/unit_tests/ | head -40; grep -n "mealplan\|closed\|entry-not-found" -A0 mealie/lang/messages/en-US.json; grep -n "mealplan" -i mealie/core/exceptions.py mealie/routes/handlers.py; grep -n "delete\|remov" mealie/db/fixes/fix_migration_data.py | head; grep -rn "GroupMealPlan\|mealplan" tests/integration_tests/user_household_tests/test_group_mealplan_closed.py 2>/dev/null | head -20
````
<details><summary>result, 3176 chars</summary>

````
test_group_mealplan.py
test_group_mealplan_closing.py
test_group_mealplan_copy.py
test_group_mealplan_ical.py
test_group_mealplan_rules.py
test_group_mealplan_shopping.py
test_group_mealplan_suggestions.py
test_group_mealplan_summary.py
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
68:    "mealplan": {
69:        "day-closed": "This would change a closed day of a meal plan, and closed days can't be changed",
--
71:        "entry-not-found": "This meal is no longer in the meal plan",
--
122:            "mealplan-entry-created": "Meal Plan Entry Created",
123:            "mealplan-entry-updated": "Meal Plan Entry Updated",
124:            "mealplan-entry-deleted": "Meal Plan Entry Deleted",
--
142:        "mealplan-entry-created": "Meal plan entry created for {date} for {entry_type}",
143:        "mealplan-entry-updated": "Meal plan entry updated for {date} for {entry_type}",
144:        "mealplan-entry-deleted": "Meal plan entry deleted for {date} for {entry_type}",
145:        "mealplan-range-entry-created": "Meal plan entry created for {date} to {end_date} for {entry_type}",
146:        "mealplan-range-entry-updated": "Meal plan entry updated for {date} to {end_date} for {entry_type}",
147:        "mealplan-range-entry-deleted": "Meal plan entry deleted for {date} to {end_date} for {entry_type}",
148:        "mealplan-entries-copied": "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}"
mealie/core/exceptions.py:58:class MealPlanEntriesChanged(Exception):
mealie/core/exceptions.py:66:class MealPlanEntryNotOwned(Exception):
mealie/core/exceptions.py:74:class MealPlanEntryNotSuggested(Exception):
mealie/core/exceptions.py:82:class Me
... [676 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/mealie; sed -n 40,175p services/backups_v2/alchemy_exporter.py; sed -n 170,185p repos/repository_recipes.py; cat db/models/_model_utils/datetime.py; grep -n "sp_args\|common_args" -A6 db/models/users/users.py | head -20; cat alembic/versions/2026-12-25-18*; cat schema/meal_plan/__init__.py; grep -rn "delete_many\|repos.meals\|\.meals\.\(delete\|count\)" routes services | grep -i meal; sed -n '/class EventMealplanBulkData/,+10p' services/event_bus_service/event_types.py; sed -n 1,60p ../tests/integration_tests/user_household_tests/test_group_mealplan_closing.py; grep -n "version\|head" ../tests/unit_tests/test_alembic.py | head
````
<details><summary>result, 13509 chars</summary>

````
    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            if self.is_postgres:
                initial_state = self._initial_fk_state or "origin"
                self.connection.execute(text(f"SET session_replication_role = '{initial_state}';"))
            else:
                initial_state = self._initial_fk_state or "ON"
                self.connection.execute(text(f"PRAGMA foreign_keys = {initial_state};"))
        except Exception:
            if self.logger:
                self.logger.exception("Error when re-enabling foreign keys")
            raise


class AlchemyExporter(BaseService):
    connection_str: str
    engine: base.Engine
    meta: MetaData

    look_for_datetime = {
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
       
... [11009 more characters]
````
</details>

I've read the notes and the meal plan code. Now building the bin as a soft delete (a `removed_at` column), so ids and recorded data survive a restore.


**11. Bash** Implement bin and clearing, update docs, run codegen
````
cd /work/mealie && cat > /tmp/impl.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    open(path, "w").write(s.replace(old, new, count))

M = "mealie/db/models/household/mealplan.py"
sub(M, "from .._model_utils.auto_init import auto_init\n", "from .._model_utils.auto_init import auto_init\nfrom .._model_utils.datetime import NaiveDateTime\n")
sub(M, "    group_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey(\"groups.id\"), index=True)\n    group:", """    removed_at: Mapped[datetime.datetime | None] = mapped_column(NaiveDateTime, index=True, nullable=True)
    \"\"\"Set while the entry is in the bin of its household\"\"\"

    group_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("groups.id"), index=True)
    group:""")
sub(M, '''        """Filter for the entries that are not suggestions"""
        return cls.suggested.is_(False)
''', '''        """Filter for the meals of the plan: not suggestions, and not in the bin"""
        return and_(cls.suggested.is_(False), cls.removed_at.is_(None))
''')
sub(M, "    UniqueConstraint,\n    orm,", "    UniqueConstraint,\n    and_,\n    orm,")

open("mealie/repos/meal_plan_bin.py", "w").write('''"""
The bin of the meal plan. A removed entry stays in its table with `removed_at` set, so it can come back with the
same id and everything recorded about it. Neither removal nor restoring counts as a change of `updated_at`.
"""

from collections.abc import Iterable

from pydantic import UUID4
from sqlalchemy import func, select, update
from sqlalchemy.orm import Session
from sqlalchemy.orm.attributes import flag_modified

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.users import User


def set_removed(entries: Iterable[GroupMealPlan], *, removed: bool) -> None:
    """Moves entries to the bin or takes them out of it. The caller commits"""
    removed_at = get_utc_now() if removed else None
    for entry in entries:
        entry.removed_at = removed_at
        # writing the stored value keeps the column's `onupdate` from replacing it
        flag_modified(entry, "update_at")


def bin_meals_of_recipe(session: Session, recipe: RecipeModel) -> None:
    """
    For the deletion of a recipe: moves its entries to the bin. They can't refer to the recipe anymore,
    so an entry without a title gets the name of the recipe as its title. The caller commits.
    """
    meals = GroupMealPlan.recipe_id == recipe.id
    session.execute(
        update(GroupMealPlan)
        .where(meals, GroupMealPlan.title == "")
        .values(title=recipe.name or recipe.slug, update_at=GroupMealPlan.update_at)
    )
    session.execute(
        update(GroupMealPlan)
        .where(meals)
        .values(
            recipe_id=None,
            removed_at=func.coalesce(GroupMeal
... [20344 more characters]
````
<details><summary>result, 2945 chars</summary>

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
 M docs/product.md
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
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
 M mealie/services/backups_v2/alchemy_exporter.py
?? mealie/alembic/versions/2026-12-25-21.00.00_a8f3c61d9e27_add_meal_plan_bin.py
?? mealie/repos/meal_plan_bin.py
 docs/product.md                                 |  54 ++++++++--
 mealie/db/models/household/mealplan.py          |   9 +-
 mealie/lang/messages/en-US.json                 |   4 +-
 mealie/repos/repository_meals.py                | 131 +++++++++++++++++++-----
 mealie/repos/repository_recipes.py              |   2 +
 mealie/repos/repository_users.py                |  22 ++--
 mealie/routes/households/controller_mealplan.py |  53 ++++++++++
 mealie/schema/_mealie/__init__.py               |   8 +-
 mealie/schema/admin/__init__.py                 |  16 +--
 mealie/schema/group/__init__.py                 |  12 +--
 mealie/schema/household/__init__.py             |  50 ++++-----
 mealie/schema/meal_plan/__ini
... [445 more characters]
````
</details>

**12. Bash** Rerun code generation with PRODUCTION set
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && PRODUCTION=false uv run --frozen python dev/code-generation/main.py 2>&1 | tail -25; git status --short; git diff --stat -- tests frontend mealie/schema
````
<details><summary>result, 3478 chars</summary>

````
                             locale data!                                       
                    DEBUG    generating locales ts file -> gen_ts_locales.py:273
                             /work/mealie/frontend/app/com                      
                             posables/use-locales/availabl                      
                             e-locales.ts                                       
                    DEBUG    injecting locales into nuxt   gen_ts_locales.py:176
                             config ->                                          
                             /work/mealie/frontend/nuxt.co                      
                             nfig.ts                                            
                    DEBUG    injecting locales into user   gen_ts_locales.py:190
                             registration validation ->                         
                             /work/mealie/mealie/schema/_m                      
                             ealie/validators.py                                
                    INFO     Generating unit systems...               main.py:54
[12/25/26 13:45:07] DEBUG    generating unit systems   gen_ts_unit_systems.py:97
                             ts file ->                                         
                             /work/mealie/frontend/app                          
                             /composables/recipes/unit                          
                             -systems.ts                                        
                    INFO     Generating test data paths...            main.py:54
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
                    INFO     Generating pytest routes...              main.py:54
 M docs/product.md
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M meali
... [978 more characters]
````
</details>

**13. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && PRODUCTION=false uv run --frozen python dev/code-generation/main.py 2>&1 | grep -iB3 -A8 "typescript\|json2ts\|error\|skip" | head -60; git status --short; grep -n "json2ts\|def \|subprocess" dev/code-generation/gen_ts_types.py | head -20; which json2ts node npx; grep -n "PlanEntryReorderOut" -B2 -A6 frontend/app/lib/api/types/meal-plan.ts
````
<details><summary>result, 6843 chars</summary>

````
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
[12/25/26 13:45:17] INFO     Generating schema exports...             main.py:54
                    DEBUG    Skipping types.py as it gen_py_schema_exports.py:75
                             has no classes                                     
                    DEBUG    Skipping validators.py  gen_py_schema_exports.py:75
                             as it has no classes                               
                    DEBUG    Module: recipe          gen_py_schema_exports.py:93
                    DEBUG      File:                 gen_py_schema_exports.py:95
                             recipe_timeline_events                             
                    DEBUG        Classes:            gen_py_schema_exports.py:96
                             [RecipeTimelineEventCre                            
                             ate,                                               
                             RecipeTimelineEventIn,                             
--
                             [ValidationResponse]                               
                    DEBUG      File: responses       gen_py_schema_exports.py:95
                    DEBUG        Classes:            gen_py_schema_exports.py:96
                             [ErrorResponse,                                    
                             FileTokenResponse,                                 
                             SSEDataEventBase,                                  
                             SSEDataEventDone,                                  
                             SSEDataEventMessage,                               
                             SSEDataEventStatus,                                
                             SuccessResponse]                                   
                    DEBUG    Module: _mealie         gen_py_schema_exports.py:93
                    DEBUG      File: datetime_parse  gen_py_schema_exports.py:95
                    DEBUG        Classes:            gen_py_schema_exports.py:96
                             [DateError,                                        
                             DateTimeError,                                     
                             DurationError,                                     
                             TimeError]                            
... [4343 more characters]
````
</details>

**14. Bash** Install the TypeScript generator into a temporary folder
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && grep -n "json" frontend/package.json; sed -n 225,258p dev/code-generation/gen_ts_types.py; V=$(grep -oP '"json-schema-to-typescript": "\^?\K[^"]+' frontend/package.json); echo $V; npm install --prefix /work/mealie/.codegen-tools --no-audit --no-fund "json-schema-to-typescript@${V:-15}" 2>&1 | tail -3
````
<details><summary>result, 1294 chars</summary>

````
34:    "json-editor-vue": "^0.18.1",
            log.exception(f"Module Error: {module}")

    out_paths: list[Path] = []
    models = {model for *_, module_models in generator_inputs for model in module_models}
    with forbid_extra_fields(models):
        for module, path_as_module, out_path, _ in generator_inputs:
            try:
                generate_typescript_defs(path_as_module, str(out_path), exclude=("MealieModel"))  # type: ignore
                clean_output_file(out_path)
                out_paths.append(out_path)
            except Exception:
                failed_modules.append(module)
                log.exception(f"Module Error: {module}")

    # Run ESLint --fix on the files to clean up any formatting issues
    subprocess.run(
        ["pnpm", "lint", "--fix", *(str(path) for path in out_paths)],
        check=True,
        cwd=PROJECT_DIR / "frontend",
    )

    log.debug("\n📁 Skipped Directories:")
    for skipped_dir in skipped_dirs:
        log.debug(f"   📁 {skipped_dir.name}")

    log.debug("📄 Skipped Files:")
    for f in skipped_files:
        log.debug(f"   📄 {f.name}")

    if len(failed_modules) > 0:
        log.error("❌ Failed Modules:")
        for f in failed_modules:
            log.error(f"   ❌ {f.name}")



added 15 packages in 815ms
````
</details>

**15. Bash** Generate TypeScript types
````
PATH="$PWD/.codegen-tools/node_modules/.bin:$PATH" PRODUCTION=false uv run --frozen python -c "
import sys; sys.path.insert(0,'dev/code-generation')
import gen_ts_types; gen_ts_types.generate_typescript_types()" 2>&1 | tail -15; git status --short -- frontend; git diff --stat -- frontend; git diff -- frontend/app/lib/api/types/meal-plan.ts
````
<details><summary>result, 4680 chars</summary>

````
                             es/openai.ts.                                      
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ pnpm lint:security && pnpm lint:js --fix /work/mealie/frontend/app/lib/api/types/recipe.ts /work/mealie/frontend/app/lib/api/types/response.ts /work/mealie/frontend/app/lib/api/types/analytics.ts /work/mealie/frontend/app/lib/api/types/admin.ts /work/mealie/frontend/app/lib/api/types/group.ts /work/mealie/frontend/app/lib/api/types/labels.ts /work/mealie/frontend/app/lib/api/types/reports.ts /work/mealie/frontend/app/lib/api/types/household.ts /work/mealie/frontend/app/lib/api/types/cookbook.ts /work/mealie/frontend/app/lib/api/types/user.ts /work/mealie/frontend/app/lib/api/types/meal-plan.ts /work/mealie/frontend/app/lib/api/types/openai.ts
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ node eslint-rules/check-security-rules.mjs
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ eslint . --fix /work/mealie/frontend/app/lib/api/types/recipe.ts /work/mealie/frontend/app/lib/api/types/response.ts /work/mealie/frontend/app/lib/api/types/analytics.ts /work/mealie/frontend/app/lib/api/types/admin.ts /work/mealie/frontend/app/lib/api/types/group.ts /work/mealie/frontend/app/lib/api/types/labels.ts /work/mealie/frontend/app/lib/api/types/reports.ts /work/mealie/frontend/app/lib/api/types/household.ts /work/mealie/frontend/app/lib/api/types/cookbook.ts /work/mealie/frontend/app/lib/api/types/user.ts /work/mealie/frontend/app/lib/api/types/meal-plan.ts /work/mealie/frontend/app/lib/api/types/openai.ts
[12/25/26 13:45:50] DEBUG                                    gen_ts_types.py:246
                             📁 Skipped Directories:                            
                    DEBUG       📁 _mealie                   gen_ts_types.py:248
                    DEBUG       📁 static                    gen_ts_types.py:248
                    DEBUG    📄 Skipped Files:               gen_ts_types.py:250
                    DEBUG       📄 make_dependable.py        gen_ts_types.py:252
                    DEBUG       📄 __init__.py               gen_ts_types.py:252
                    DEBUG       📄 mapper.py                 gen_ts_types.py:252
 M frontend/app/lib/api/types/meal-plan.ts
 frontend/app/lib/api/types/meal-plan.ts | 44 ++++++++++++++++++++-------------
 1 file changed, 27 insertions(+), 17 deletions(-)
diff --git a
... [2180 more characters]
````
</details>

**16. Bash** Clean up tool folder and write tests
````
rm -rf .codegen-tools && ls -d frontend/node_modules 2>/dev/null; git status --short --ignored | grep -v __pycache__ | head -30
cat > tests/integration_tests/user_household_tests/test_group_mealplan_bin.py <<'EOF'
from datetime import date, timedelta
from uuid import uuid4

from fastapi.testclient import TestClient

from mealie.lang.providers import get_locale_provider
from tests.integration_tests.user_household_tests.test_group_mealplan_closing import (
    FIRST_OPEN,
    LAST_CLOSED,
    add,
    assert_closed,
    close,
    create_recipe,
    plan,
)
from tests.utils import api_routes
from tests.utils.fixture_schemas import TestUser

# Each test gets its own user and group, so the bin and the plan start empty

DAY = date(2400, 6, 1)
NOT_IN_BIN = get_locale_provider().t("mealplan.entry-not-in-bin")


def get_bin(api_client: TestClient, user: TestUser) -> list[dict]:
    response = api_client.get(api_routes.households_mealplans_bin, headers=user.token)
    assert response.status_code == 200, response.text
    return response.json()["items"]


def remove(api_client: TestClient, user: TestUser, entry: dict) -> None:
    response = api_client.delete(api_routes.households_mealplans_item_id(entry["id"]), headers=user.token)
    assert response.status_code == 200, response.text


def restore(api_client: TestClient, user: TestUser, item_id: int):
    return api_client.post(api_routes.households_mealplans_bin_item_id_restore(item_id), headers=user.token)


def clear(api_client: TestClient, user: TestUser, first: date, last: date):
    body = {"startDate": first.isoformat(), "endDate": last.isoformat()}
    return api_client.post(api_routes.households_mealplans_clear, json=body, headers=user.token)


def titles(entries: list[dict]) -> list[str]:
    return [entry["title"] for entry in entries]


def ordered_titles(api_client: TestClient, user: TestUser) -> list[str]:
    return titles(sorted(plan(api_client, user), key=lambda e: (e["date"], e["position"])))


def test_remove_and_restore(api_client: TestClient, unique_user_fn_scoped: TestUser):
    user = unique_user_fn_scoped
    first = add(api_client, user, DAY, title="first", text="note", recipeScale=2)
    second = add(api_client, user, DAY, title="second")

    remove(api_client, user, first)
    remove(api_client, user, second)
    assert plan(api_client, user) == []
    assert titles(get_bin(api_client, user)) == ["second", "first"]

    url = api_routes.households_mealplans_item_id(first["id"])
    assert api_client.get(url, headers=user.token).status_code == 404
    assert api_client.delete(url, headers=user.token).status_code == 404
    assert api_client.put(url, json=first, headers=user.token).status_code == 404

    response = restore(api_client, user, first["id"])
    assert response.status_code == 200, response.text
    restored = response.json()
    # position may only differ if the slot was taken
    assert restored == first

    assert titles(get_bin(api_client, user)) == ["second"]
  
... [7802 more characters]
````
<details><summary>result, 2067 chars</summary>

````
frontend/node_modules
 M docs/product.md
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-21.00.00_a8f3c61d9e27_add_meal_plan_bin.py
?? mealie/repos/meal_plan_bin.py
!! .mypy_cache/
!! .pnpm-store/
!! .pytest_cache/
!! .ruff_cache/
!! .venv/
!! dev/code-generation/generated/
!! dev/code-generation/openapi.json
!! dev/data/
!! frontend/.nuxt/
!! frontend/node_modules/
!! mealie.egg-info/
3:55-@fixture(scope="module")
4:56:def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
5:57-    """Another user in the same group as `unique_user`, but in a different household"""
7:59-    household_name = random_string(12)
9:61-        api_routes.admin_households,
11:63-            "name": household_name,
23:75-        "household": household_name,
38:260-@fixture(scope="function")
39:261:def unique_user_fn_scoped(session: Session, api_client: TestClient):
43:265-@fixture(scope="module")
44:266-def unique_user(session: Session, api_client: TestClient):
48:270-@fixture(scope="module")
49:271-def unique_admin(session: Session, api_client: TestClient, unique_user: utils.TestUser):
51:273-    # Moving a user to another group needs an unscoped repo, as the admin routes use
52:274-    unscoped_repos = get_repositories(session, group_id=None, household_id=None)
53:275-    unscoped_repos.users.patch(admin_user.user_id, {"admin": True, "group_id": unique_user.group_id})
57:279-@fixture(scope="module")
58:280:def user_tuple(session: Session, admin_token, api_client: TestClient) -> Generator[list[utils.TestUser]]:
68:290-        "household": "Family",
79:301-        "household": "Family",
````
</details>

Bin, clearing, docs and generated types are written, along with a new test file. Next I'm running the tests and checks.


**17. Bash** Run meal plan, repository and backup tests
````
ls -ld --time-style=+%T frontend/node_modules .pnpm-store frontend/.nuxt; timeout 590 uv run --frozen pytest -q -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_alembic.py tests/unit_tests/repository_tests tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/user_household_tests/test_group_mealplan_bin.py 2>&1 | tail -30
````
<details><summary>result, 3842 chars</summary>

````
drwxr-xr-x  3 root root 4096 13:03:12 .pnpm-store
drwxr-xr-x  6 root root 4096 13:03:50 frontend/.nuxt
drwxr-xr-x 16 root root 4096 13:08:51 frontend/node_modules
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T13:46:25: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T13:46:25: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T13:46:25: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-25T13:46:25: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-
... [1342 more characters]
````
</details>

**18. Bash** Rerun tests and show the summary
````
timeout 590 uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_alembic.py tests/unit_tests/repository_tests tests/unit_tests/services_tests/backup_v2_tests > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed|^E " /tmp/pt.log | grep -v "^\[" | head -40
````
<details><summary>result, 413 chars</summary>

````
1
E       AssertionError: {"detail":{"message":"Only someone who manages the household can change, move or remove other people's meals","error":true,"exception":null}}
E       assert 403 == 200
E        +  where 403 = <Response [403 Forbidden]>.status_code
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_bin.py::test_members_only_restore_and_clear_their_own
1 failed, 330 passed in 47.25s
````
</details>

**19. Bash** Find the failing line and user fixture
````
grep -B2 -A2 "test_group_mealplan_bin.py:[0-9]*" /tmp/pt.log | grep "bin.py" | head; sed -n 280,330p tests/fixtures/fixture_users.py
````
<details><summary>result, 2042 chars</summary>

````
tests/integration_tests/user_household_tests/test_group_mealplan_bin.py:179: 
tests/integration_tests/user_household_tests/test_group_mealplan_bin.py:32: AssertionError
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_bin.py::test_members_only_restore_and_clear_their_own
def user_tuple(session: Session, admin_token, api_client: TestClient) -> Generator[list[utils.TestUser]]:
    group_name = utils.random_string()

    # Create the user
    create_data_1 = {
        "fullName": utils.random_string(),
        "username": utils.random_string(),
        "email": utils.random_email(),
        "password": "useruser",
        "group": group_name,
        "household": "Family",
        "admin": False,
        "tokens": [],
    }

    create_data_2 = {
        "fullName": utils.random_string(),
        "username": utils.random_string(),
        "email": utils.random_email(),
        "password": "useruser",
        "group": group_name,
        "household": "Family",
        "admin": False,
        "tokens": [],
    }

    api_client.post(api_routes.admin_groups, json={"name": group_name}, headers=admin_token)

    users_out = []

    for usr in [create_data_1, create_data_2]:
        response = api_client.post(api_routes.admin_users, json=usr, headers=admin_token)
        assert response.status_code == 201

        # Log in as this user
        form_data = {"username": usr["email"], "password": "useruser"}
        token = utils.login(form_data, api_client)
        response = api_client.get(api_routes.users_self, headers=token)
        assert response.status_code == 200
        user_data = json.loads(response.text)

        user_id = user_data.get("id")
        group_id = user_data.get("groupId")
        household_id = user_data.get("householdId")

        if not isinstance(user_id, UUID):
            user_id = UUID(user_id)
        if not isinstance(group_id, UUID):
            group_id = UUID(group_id)
        if not isinstance(household_id, UUID):
            household_id = UUID(household_id)
````
</details>

The one failure is a mistake in my test: neither `user_tuple` user is a manager by default, so each should remove their own entry.


**20. Bash** Run broader tests, ruff and mypy
````
f=tests/integration_tests/user_household_tests/test_group_mealplan_bin.py && python3 -I - <<'EOF'
p="tests/integration_tests/user_household_tests/test_group_mealplan_bin.py"
s=open(p).read()
a=s.index("def test_members_only"); b=s.index("def test_deleted_user")
s=s[:a]+'''def test_members_only_restore_and_clear_their_own(api_client: TestClient, user_tuple: list[TestUser]):
    other, member = user_tuple
    day = date(2500, 1, 1)
    entry = add(api_client, other, day)
    own = add(api_client, member, day)

    # neither of the two manages the household
    assert clear(api_client, member, day, day).status_code == 403
    assert {e["id"] for e in plan(api_client, member)} >= {entry["id"], own["id"]}

    remove(api_client, other, entry)
    remove(api_client, member, own)
    assert restore(api_client, member, entry["id"]).status_code == 403
    assert restore(api_client, member, own["id"]).status_code == 200


'''+s[b:]
s+='''

def test_user_who_moves_leaves_the_bin_behind(api_client: TestClient, user_tuple: list[TestUser], admin_token):
    stays, moves = user_tuple
    day = date(2500, 3, 1)
    binned = add(api_client, moves, day, title="moved away")
    remove(api_client, moves, binned)

    household = random_string()
    group_id = str(moves.group_id)
    response = api_client.post(
        api_routes.admin_households, json={"name": household, "groupId": group_id}, headers=admin_token
    )
    assert response.status_code == 201, response.text
    url = api_routes.admin_users_item_id(moves.user_id)
    user_data = api_client.get(url, headers=admin_token).json()
    response = api_client.put(url, json=user_data | {"household": household}, headers=admin_token)
    assert response.status_code == 200, response.text

    assert binned["id"] in [e["id"] for e in get_bin(api_client, stays)]
    assert binned["id"] not in [e["id"] for e in get_bin(api_client, moves)]
'''
s=s.replace("from tests.utils import api_routes\n","from tests.utils import api_routes\nfrom tests.utils.factories import random_string\n")
open(p,"w").write(s)
EOF
timeout 590 uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/ tests/integration_tests/recipe_tests tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|^E " /tmp/pt.log | grep -v "^\[" | tail -30
uv run --frozen ruff format --check . ; uv run --frozen ruff check .; uv run --frozen mypy mealie 2>&1 | tail -5
````
<details><summary>result, 871 chars</summary>

````
4
ERROR: file or directory not found: tests/integration_tests/recipe_tests
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
793 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/user_household_tests/test_group_mealplan_bin.py:83:5: F841 Local variable `c` is assigned to but never used
tests/integration_tests/user_household_tests/test_group_mealplan_bin.py:102:13: DTZ011 `datetime.date.today()` used
Found 2 errors.
1 unsafe fix available with `--fix --unsafe-fixes`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 497 source files
````
</details>

**21. Bash** Fix lint findings and run integration and unit tests
````
f=tests/integration_tests/user_household_tests/test_group_mealplan_bin.py && sed -i 's/    c = add(api_client, user, DAY, title="c", entryType="dinner")/    add(api_client, user, DAY, title="c", entryType="dinner")/; s/reversed_ids\b/reversed_ids/; s/    today = date.today()$/    today = datetime.now(UTC).date()/; s/^from datetime import date, timedelta$/from datetime import UTC, date, datetime, timedelta/' $f && grep -n 'c\["id"\]' $f; uv run --frozen ruff check . 2>&1 | tail -2; uv run --frozen ruff format --check . 2>&1|tail -1; ls tests/integration_tests; timeout 590 uv run --frozen pytest -n 3 tests/integration_tests tests/unit_tests > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|^E " /tmp/pt.log | grep -v "^\[" | tail -30
````
<details><summary>result, 4114 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
793 files already formatted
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
1
E           - '/work/mealie/.venv/lib/nltk_data'
E           - '/usr/share/nltk_data'
E           - '/usr/local/share/nltk_data'
E           - '/usr/lib/nltk_data'
E           - '/usr/local/lib/nltk_data'
E       **********************************************************************
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_bin.py::test_user_who_moves_leaves_the_bin_behind
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1 tablespoon and 2 teaspoons]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tablespoon vegetable oil (30 ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fresh basil or 2 tablespoons dried basil-1 cup fresh basil or 2 tablespoons dried basil]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[3 tablespoons (42g) water, at room temperature-expected_extra_amounts0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[1 cup plus 2 tablespoons (134g) King Arthur Unbleached Bread Flour-expected_extra_amounts1]
FAILED tests/unit_tests/services_tests/ingredient_parser
... [1614 more characters]
````
</details>

**22. Bash** Investigate failures, compare with unchanged code
````
timeout 590 uv run --frozen pytest -p no:randomly tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/user_household_tests/test_group_mealplan_bin.py -k "test_rename or test_delete or moves" > /tmp/pt.log 2>&1; grep -E "^(FAILED|ERROR)|passed|^E |^tests.*:[0-9]+:" /tmp/pt.log | head -30; git stash -u -q && uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_crud.py -k "test_rename or test_delete" 2>&1 | grep -E "^FAILED|passed|failed" | tail -5; git stash pop -q; git status --short
````
<details><summary>result, 2033 chars</summary>

````
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1930: AssertionError
ERROR    root:recipe_crud_routes.py:153 No Entry Found on recipe controller action
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1984: AssertionError
ERROR    root:recipe_crud_routes.py:153 No Entry Found on recipe controller action
tests/integration_tests/user_household_tests/test_group_mealplan_bin.py:213: 
E       AssertionError: {"detail":"Could not validate credentials"}
E       assert 401 == 201
E        +  where 401 = <Response [401 Unauthorized]>.status_code
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:34: AssertionError
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
FAILED tests/integration_tests/user_household_tests/test_group_mealplan_bin.py::test_user_who_moves_leaves_the_bin_behind
3 failed, 3 passed, 98 deselected in 2.56s
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
2 failed, 1 passed, 91 deselected in 1.77s
 M docs/product.md
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/db/models/household/mealplan.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-21.00.00_a8f3c61d9e27_add_meal_plan_bin.py
?? mealie/repos/meal_plan_bin.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_bin.py
````
</details>

**23. Bash** Make tests independent and rerun
````
python3 -I - <<'EOF'
p="tests/integration_tests/user_household_tests/test_group_mealplan_bin.py"
s=open(p).read()
s=s.replace('''def titles(entries''','''def add_member(api_client: TestClient, admin_token, user: TestUser) -> TestUser:
    """Another user of the household of `user`, without the permission to manage it"""
    household = user.repos.households.get_one(user.household_id)
    group = user.repos.groups.get_one(user.group_id)
    assert household and group
    email, password = random_email(), "useruser"
    body = {
        "fullName": random_string(),
        "username": random_string(),
        "email": email,
        "password": password,
        "group": group.name,
        "household": household.name,
        "admin": False,
        "tokens": [],
    }
    response = api_client.post(api_routes.admin_users, json=body, headers=admin_token)
    assert response.status_code == 201, response.text
    token = login({"username": email, "password": password}, api_client)
    return replace(user, user_id=UUID(response.json()["id"]), token=token)


def titles(entries''')
s=s.replace("api_client: TestClient, user_tuple: list[TestUser]):\n    other, member = user_tuple\n","api_client: TestClient, unique_user_fn_scoped: TestUser, admin_token):\n    other = unique_user_fn_scoped\n    member = add_member(api_client, admin_token, other)\n    # the first user of a new household can manage it\n    other = add_member(api_client, admin_token, other)\n")
s=s.replace("api_client: TestClient, user_tuple: list[TestUser]):\n    stays, leaves = user_tuple\n","api_client: TestClient, unique_user_fn_scoped: TestUser, admin_token):\n    stays = unique_user_fn_scoped\n    leaves = add_member(api_client, admin_token, stays)\n")
s=s.replace("api_client: TestClient, user_tuple: list[TestUser], admin_token):\n    stays, moves = user_tuple\n","api_client: TestClient, unique_user_fn_scoped: TestUser, admin_token):\n    stays = unique_user_fn_scoped\n    moves = add_member(api_client, admin_token, stays)\n")
s=s.replace("# the first user of a new household can manage it\n","# a second member, so that neither of the two manages the household\n").replace("    # neither of the two manages the household\n","")
s=s.replace("from datetime import UTC, date, datetime, timedelta\n","from dataclasses import replace\nfrom datetime import UTC, date, datetime, timedelta\nfrom uuid import UUID\n")
s=s.replace("from tests.utils.factories import random_string\n","from tests.utils.factories import random_email, random_string\n")
s=s.replace("from tests.utils.fixture_schemas import TestUser\n","from tests.utils.fixture_schemas import TestUser\nfrom tests.utils.login import login\n" if False else "from tests.utils.fixture_schemas import TestUser\n")
s=s.replace("from tests.utils import api_routes\n","from tests.utils import api_routes, login\n")
open(p,"w").write(s)
EOF
grep -n "class TestUser" -B3 -A20 tests/utils/fixture_schemas.py | head -30; uv run --frozen pytest -n 3 tests/integra
... [191 more characters]
````
<details><summary>result, 672 chars</summary>

````
7-
8-
9-@dataclass
10:class TestUser:
11-    email: str
12-    user_id: UUID
13-    username: str
14-    full_name: str
15-    password: str
16-    _group_id: UUID
17-    _household_id: UUID
18-    token: Any
19-    auth_method = AuthMethod.MEALIE
20-    repos: AllRepositories
21-
22-    @property
23-    def group_id(self) -> str:
24-        return str(self._group_id)
25-
26-    @property
27-    def household_id(self) -> str:
28-        return str(self._household_id)
117 passed in 30.96s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
793 files left unchanged
````
</details>

**24. Bash** Write work log and commit
````
mkdir -p /work/handoff && cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- **Code generation crashed (minor).** Ran `uv run --frozen python dev/code-generation/main.py`; it stopped with `PRODUCTION Field required`. Wanted it to run as is. Reran with `PRODUCTION=false`.
- **Code generation reorders unrelated files (minor).** It reordered imports in eight `mealie/schema/*/__init__.py` files I had not touched. Wanted a diff with only my changes. Restored those files with `git checkout`; kept `meal_plan/__init__.py`.
- **TypeScript types could not be generated (major).** The step needs `json2ts`, which is not installed and not listed in `frontend/package.json`, and the run logged `Module Error` without failing. Installed the latest `json-schema-to-typescript@15` into a temporary folder in the repo, ran only the TypeScript step, removed the folder. Its ordering of `meal-plan.ts` differs from the committed one, so that diff is larger than the change. The version may differ from the one the project uses.
- **Tests that fail without my change (minor).** `test_recipe_crud.py::test_rename` and `::test_delete` fail on the untouched code too (checked with `git stash -u`). The `test_nlp_parser.py` tests fail in the full run for lack of NLTK data.
EOF
cd /work/mealie && git diff docs | head -150 | tail -60; git add -A && git commit -qm "feat: add a bin to the meal plan and clearing of days

Removed entries are kept with removed_at set and can be restored with the same id.
POST /clear removes everything on the given days.
````
<details><summary>result, 6171 chars</summary>

````
@@ -150,6 +151,37 @@ The list leaves out suggestions unless the request has `include_suggestions=true
 - Without the permission to manage the household, the request cannot move an entry of another user to another list. It gets a 403.
 - Nobody gets a notification.
 
+## Bin
+
+People delete the wrong meal, or a whole week. So a removed entry goes to the bin of its household, whichever way it was removed: a removal, [clearing](#clearing-days), a copy in `replace` mode, or the [deletion of a recipe or a user](#deleted-recipes-and-users).
+
+This rule is mandatory: everywhere except in the bin, a removed entry is as if it no longer existed. It is not listed, read, changed, moved, copied, counted, shopped for or used, query filters do not see it, and it keeps no day [closed to a deletion or a move](#closed-days).
+
+The bin is not emptied for now.
+
+### Read the bin
+
+`GET /api/households/mealplans/bin` returns `items`: the removed entries in the usual shape, suggestions included, the last one removed first. Every member of the household can read it.
+
+### Restore an entry
+
+`POST /api/households/mealplans/bin/{id}/restore` puts the entry back on its day and answers with it. The entry has the same id and everything that was recorded about it, including `bought` and `suggested`.
+
+- The entry goes back to the position it had in its list. If another meal has that position by now, the entry goes before it.
+- An id that is not in the bin of the household gets a 404.
+- The [owner rules](#ownership-and-access) and [closed days](#closed-days) apply.
+- Subscribers to new meal plan entries get a notification, but not for a suggestion.
+
+## Clearing days
+
+`POST /api/households/mealplans/clear` takes `startDate` and `endDate` (both included). It moves everything in the plan of the household on these days to the [bin](#bin), suggestions included. The answer is 200 with `mealCount`, the number of entries removed.
+
+- A week entry belongs to the day its week starts.
+- Without the permission to manage the household, an entry of another user on these days gives a 403 and nothing is removed.
+- An entry on a [closed day](#closed-days) gives a 409 and nothing is removed.
+- The [period limits](#periods-and-counts) apply.
+- Subscribers to deleted entries get one notification for the whole request, with the number of planned meals and the first and last day. Suggestions do not count there.
+
 ## Copying part of the plan
 
 A copy lets a household repeat days of its 
... [3671 more characters]
````
</details>

**25. Bash** Reorder a docs paragraph and amend commit
````
python3 -I - <<'EOF'
p="docs/product.md"
s=open(p).read()
a=s.index("The bin stays with its household. When"); b=s.index("If one of these entries is planned on a [closed day]")
moved=s[a:b].strip()
s=s[:a]+s[b:].rstrip()+"\n\n"+moved+"\n"
open(p,"w").write(s)
EOF
tail -8 docs/product.md; git commit -qa --amend --no-edit && git status --short && git log --oneline -2 | cat
````
<details><summary>result, 1160 chars</summary>

````
When someone deletes a recipe, Mealie moves the entries that plan it to the [bin](#bin). They lose the recipe. An entry without a title gets the name of the recipe as its title, so it can still be restored.

When someone deletes a user, Mealie moves the entries that the user made to the [bin](#bin). Another member of the household, a manager if there is one, becomes their user, also of the entries of the user that are already in the bin. If the household has no other member, the entries are deleted for good.

If one of these entries is planned on a [closed day](#closed-days) of its household, which can be another household of the group, the deletion gets a 409 and nothing is deleted. A deletion of several recipes then deletes none of them. A manager of that household has to open the days first.

The bin stays with its household. When a user moves to another household, their planned entries move with them, and another member takes over their entries in the bin. If there is no other member, these move with the user.
7870ce7 feat: add a bin to the meal plan and clearing of days
857f05a feat: close the meal plan and summarize what is planned most
````
</details>

The bin and clearing are built and committed as one commit (`7870ce7`), with `docs/product.md` updated to match.

**What you get** (under `/api/households/mealplans`):
- **Bin:** removed meals stay in the database, marked as removed, and are hidden everywhere else. `GET /bin` lists them and `POST /bin/{id}/restore` puts one back.
- **Clearing:** `POST /clear` moves everything on the given days to the bin and returns `mealCount`.

**Decisions I made for you**
- **Deleted recipe:** its meals go to the bin without the recipe. A meal with no title takes the recipe's name, so it can still be restored.
- **Deleted user:** another household member, a manager if there is one, takes over their meals in the bin. If nobody else is in the household, those meals are **deleted for good**.
- **User moving household:** their bin entries stay with the old household, under another member. If there is none, the entries move with the user.
- **Restore position:** a meal returns to its old place in the day's order.
- **Permissions:** everyone in the household can see the bin. Without manage rights, you can restore or clear only your own meals.
- **Closed days:** restoring onto one, or clearing a meal from one, is refused.
- **Clearing limits:** at most 31 days, like copying and shopping.
- **Notifications:** clearing sends one for the whole request, and restoring sends a "new entry" one. Suggestions send none.

**Checks**
- **Meal plan tests:** all 117 pass, including the new ones for the bin and clearing.
- **Full integration and unit run:** 3999 passed, 23 failed, 17 skipped. This run was before I fixed one of my own new tests, which was one of the 23.
    - `test_rename` and `test_delete` in the recipe tests also fail without my change.
    - The other 20 are ingredient parser tests; the errors point to missing NLTK data on this machine.
- **Lint, format and types:** `ruff check`, `ruff format` and `mypy` are clean.
- **Not run:** nothing on PostgreSQL, including the new migration, and no frontend tests.

**Check before merging:** the TypeScript generator wasn't installed, so I used a temporary copy of `json-schema-to-typescript@15`. It reordered parts of `meal-plan.ts`, so regenerate that file with your usual tooling.

The work log is in `/work/handoff/worklog.md`.
