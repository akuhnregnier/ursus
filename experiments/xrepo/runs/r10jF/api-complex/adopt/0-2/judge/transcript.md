# 0-2 / judge


**1. Bash** 
````
ls docs/spec docs/spec/*; cat docs/spec/README.md docs/spec/product/shopping-lists/*.md docs/spec/technical/shopping-lists.md docs/spec/technical/general.md; git status --short; ls /work/handoff
````
<details><summary>result, 12485 chars</summary>

````
docs/spec/README.md

docs/spec:
README.md
product
technical

docs/spec/product:
shopping-lists

docs/spec/technical:
general.md
shopping-lists.md
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions o
... [9985 more characters]
````
</details>

**2. Bash** 
````
cat mealie/services/household_services/shopping_lists.py; ls mealie/routes/households; cat mealie/routes/households/controller_shopping_lists.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (42.7KB). Full output saved to: /root/.claude/projects/-work-mealie/22919c24-e1ac-4def-9483-6ba859b65ed6/tool-results/b73v8xbo3.txt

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

**3. Bash** 
````
cat mealie/repos/repository_shopping_list.py mealie/db/models/household/shopping_list.py mealie/schema/household/group_shopping_list.py; grep -rn "shopping" mealie --include=*.py -il | grep -v alembic/versions
````
<details><summary>result, 20662 chars</summary>

````
from pydantic import UUID4

from mealie.db.models.household.shopping_list import ShoppingList
from mealie.schema.household.group_shopping_list import ShoppingListOut, ShoppingListUpdate

from .repository_generic import HouseholdRepositoryGeneric


class RepositoryShoppingList(HouseholdRepositoryGeneric[ShoppingListOut, ShoppingList]):
    def update(self, item_id: UUID4, data: ShoppingListUpdate | dict) -> ShoppingListOut:  # type: ignore[override]
        return super().update(item_id, data)
from contextvars import ContextVar
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, UniqueConstraint, event, orm
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.ext.orderinglist import ordering_list
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models.recipe.api_extras import ShoppingListExtras, ShoppingListItemExtras, api_extras
from mealie.db.models.recipe.labels import MultiPurposeLabel

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import AutoInitOptions, auto_init
from .._model_utils.guid import GUID
from ..recipe.ingredient import IngredientFoodModel, IngredientUnitModel

if TYPE_CHECKING:
    from ..group import Group
    from ..recipe import RecipeModel
    from ..users import User
    from .household import Household


class ShoppingListItemRecipeReference(BaseMixins, SqlAlchemyBase):
    __tablename__ = "shopping_list_item_recipe_reference"
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)

    shopping_list_item: Mapped[ShoppingListItem] = orm.relationship(
        "ShoppingListItem", back_populates="recipe_references"
    )
    shopping_list_item_id: FilterableColumn[GUID] = mapped_column(
        GUID, ForeignKey("shopping_list_items.id"), primary_key=True, index=True
    )

    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", back_populates="shopping_list_item_refs")
    recipe_quantity: FilterableColumn[float] = mapped_column(Float, nullable=False)
    recipe_scale: FilterableColumn[float] = mapped_column(Float, default=1)
    recipe_note: FilterableColumn[str | None] = mapped_column(String)

    group_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "group_id")
... [18162 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/mealie/services/household_services/shopping_lists.py"
}
````
<details><summary>result, 33650 chars</summary>

````
1	from collections.abc import Iterable
2	from typing import cast
3	
4	from pydantic import UUID4
5	from sqlalchemy import select
6	
7	from mealie.core.exceptions import UnexpectedNone
8	from mealie.db.models.recipe.ingredient import RecipeIngredientModel
9	from mealie.repos.all_repositories import get_repositories
10	from mealie.repos.repository_factory import AllRepositories
11	from mealie.routes._base.permissions import not_found
12	from mealie.schema.household.group_shopping_list import (
13	    ShoppingListAddRecipeParamsBulk,
14	    ShoppingListCreate,
15	    ShoppingListItemBase,
16	    ShoppingListItemCreate,
17	    ShoppingListItemOut,
18	    ShoppingListItemRecipeRefCreate,
19	    ShoppingListItemRecipeRefOut,
20	    ShoppingListItemRecipeRefUpdate,
21	    ShoppingListItemsCollectionOut,
22	    ShoppingListItemUpdate,
23	    ShoppingListItemUpdateBulk,
24	    ShoppingListMultiPurposeLabelCreate,
25	    ShoppingListOut,
26	    ShoppingListSave,
27	)
28	from mealie.schema.recipe.recipe_ingredient import (
29	    IngredientFoodOut,
30	    IngredientUnitCreate,
31	    IngredientUnitOut,
32	    RecipeIngredient,
33	)
34	from mealie.schema.response.pagination import OrderDirection, PaginationQuery
35	from mealie.services.parser_services._base import DataMatcher
36	from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit
37	
38	
39	class ShoppingListService:
40	    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80
41	
42	    def __init__(self, repos: AllRepositories):
43	        self.repos = repos
44	        self.shopping_lists = repos.group_shopping_lists
45	        self.list_items = repos.group_shopping_list_item
46	        self.list_item_refs = repos.group_shopping_list_item_references
47	        self.list_refs = repos.group_shopping_list_recipe_refs
48	        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)
49	
50	    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
51	        """The item's unit, looked up by id when only the id is set."""
52	        if item.unit:
53	            return item.unit
54	        return self.data_matcher.units_by_id.get(item.unit_id) if item.unit_id else None
55	
56	    def can_merge(self, item1: ShoppingListItemBase, item2: ShoppingListItemBase) -> bool:
57	        """Check to see if this item can be merged with another item"""
58	
59	        if any(
60	            [
61	            
... [31150 more characters]
````
</details>

**5. Bash** 
````
cat mealie/routes/households/controller_shopping_lists.py
````
<details><summary>result, 12532 chars</summary>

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
... [10032 more characters]
````
</details>

**6. Bash** 
````
cat mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py mealie/services/group_services/labels_service.py mealie/routes/groups/controller_labels.py; cat mealie/repos/repository_foods.py mealie/repos/repository_units.py; grep -n "shopping" -B3 -A12 mealie/repos/repository_factory.py; grep -rn "shopping\|delete_old_checked" mealie/app.py
````
<details><summary>result, 2184 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-mealie/22919c24-e1ac-4def-9483-6ba859b65ed6/tool-results/b13mub0tn.txt

Preview (first 2KB):
from collections.abc import Callable

from pydantic import UUID4

from mealie.db.db_setup import session_context
from mealie.repos.all_repositories import get_repositories
from mealie.routes.households.controller_shopping_lists import publish_list_item_events
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.schema.user.user import DEFAULT_INTEGRATION_ID
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventDocumentDataBase, EventTypes
from mealie.services.household_services.shopping_lists import ShoppingListService

MAX_CHECKED_ITEMS = 100


def _create_publish_event(event_bus_service: EventBusService):
    def publish_event(
        event_type: EventTypes,
        document_data: EventDocumentDataBase,
        group_id: UUID4,
        household_id: UUID4 | None,
        message: str = "",
    ):
        event_bus_service.dispatch(
            integration_id=DEFAULT_INTEGRATION_ID,
            group_id=group_id,
            household_id=household_id,
            event_type=event_type,
            document_data=document_data,
            message=message,
        )

    return publish_event


def _trim_list_items(shopping_list_service: ShoppingListService, shopping_list_id: UUID4, event_publisher: Callable):
    pagination = PaginationQuery(
        page=1,
        per_page=-1,
        query_filter=f'shopping_list_id="{shopping_list_id}" AND checked=true',
        order_by="updated_at",
        order_direction=OrderDirection.desc,
    )
    query = shopping_list_service.list_items.page_all(pagination)
    if len(query.items) <= MAX_CHECKED_ITEMS:
        return

    items_to_delete = query.items[MAX_CHECKED_ITEMS:]
    items_response = shopping_list_service.bulk_delete_items([item.id for item in items_to_delete])
    publish_list_item_events(event_publisher, items_response)


def delete_old_checked_list_items():
...
</persisted-output>
````
</details>

**7. Bash** 
````
cat mealie/repos/repository_generic.py; cat mealie/routes/_base/base_controllers.py mealie/routes/_base/mixins.py; cat mealie/routes/households/__init__.py
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (33.4KB). Full output saved to: /root/.claude/projects/-work-mealie/22919c24-e1ac-4def-9483-6ba859b65ed6/tool-results/bt7f6to2j.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**8. Bash** 
````
sed -n 60,200p mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py; cat mealie/services/scheduler/tasks/__init__.py; grep -n -A25 "delete_old_checked\|SchedulerRegistry" mealie/app.py; cat mealie/services/group_services/labels_service.py mealie/routes/groups/controller_labels.py
````
<details><summary>result, 11628 chars</summary>

````
            group_repos = get_repositories(session, group_id=group.id)
            households = group_repos.households.page_all(PaginationQuery(page=1, per_page=-1)).items
            event_bus_service = EventBusService(session=session)
            event_publisher = _create_publish_event(event_bus_service)

            for household in households:
                household_repos = get_repositories(session, group_id=group.id, household_id=household.id)

                shopping_list_service = ShoppingListService(household_repos)
                shopping_list_data = household_repos.group_shopping_lists.page_all(PaginationQuery(page=1, per_page=-1))
                for shopping_list in shopping_list_data.items:
                    _trim_list_items(
                        shopping_list_service,
                        shopping_list.id,
                        event_publisher,
                    )
from .create_timeline_events import create_mealplan_timeline_events
from .delete_old_checked_shopping_list_items import delete_old_checked_list_items
from .post_webhooks import post_group_webhooks
from .purge_expired_share_tokens import purge_expired_tokens
from .purge_group_exports import purge_group_data_exports
from .purge_password_reset import purge_password_reset_tokens
from .purge_registration import purge_group_registration
from .reset_locked_users import locked_user_reset

__all__ = [
    "create_mealplan_timeline_events",
    "delete_old_checked_list_items",
    "post_group_webhooks",
    "purge_expired_tokens",
    "purge_password_reset_tokens",
    "purge_group_data_exports",
    "purge_group_registration",
    "locked_user_reset",
]

"""
Tasks Package

Common recurring tasks for the server to perform. Tasks here are registered to the SchedulerRegistry class
in the app.py file as a post-startup task. This is done to ensure that the tasks are run after the server has
started up and the Scheduler object is only available to a single worker.

"""
29:from mealie.services.scheduler import SchedulerRegistry, SchedulerService, tasks
30-
31-settings = get_app_settings()
32-
33-description = """
34-Mealie is a web application for managing your recipes, meal plans, and shopping lists. This is the Restful
35-API interactive documentation that can be used to explore the API. If you're justing getting started with
36-the API and want to get started quickly, you can use the
37-[API Usage | Mealie Docs](https://docs.mealie.io/documentation/getting-started/api-usage/)
38
... [9128 more characters]
````
</details>

**9. Bash** 
````
cat mealie/repos/repository_foods.py mealie/repos/repository_units.py; grep -n -i "shopping" -A12 mealie/repos/repository_factory.py
````
<details><summary>result, 20775 chars</summary>

````
from collections.abc import Sequence

from pydantic import UUID4
from sqlalchemy import func, select, update
from sqlalchemy.orm import joinedload, with_expression

from mealie.db.models.household.shopping_list import ShoppingListItem
from mealie.db.models.recipe.ingredient import (
    IngredientFoodModel,
    RecipeIngredientModel,
    RecipeIngredientSubstitutionModel,
)
from mealie.schema.recipe.recipe_ingredient import IngredientFoodOut

from .repository_generic import GroupRepositoryGeneric


class RepositoryFood(GroupRepositoryGeneric[IngredientFoodOut, IngredientFoodModel]):
    def _query(self, override_schema=None, with_options=True):
        q = super()._query(override_schema=override_schema, with_options=with_options)
        count_sq = (
            select(func.count(func.distinct(RecipeIngredientModel.recipe_id)))
            .where(RecipeIngredientModel.food_id == IngredientFoodModel.id)
            .correlate(IngredientFoodModel)
            .scalar_subquery()
        )
        return q.options(with_expression(IngredientFoodModel.recipe_count, count_sq))

    def _get_food(self, id: UUID4) -> IngredientFoodModel:
        stmt = select(self.model).filter_by(**self._filter_builder(**{"id": id}))
        return self.session.execute(stmt).scalars().one()

    def get_empty(self) -> Sequence[IngredientFoodModel]:
        # a food is only "unused" if it's absent from both recipe ingredients and
        # shopping list items; IngredientFoodModel has no ORM relationship to
        # ShoppingListItem, so we check the latter via an EXISTS subquery
        used_in_shopping_lists = (
            select(ShoppingListItem.id)
            .where(ShoppingListItem.food_id == IngredientFoodModel.id)
            .correlate(IngredientFoodModel)
            .exists()
        )
        stmt = (
            select(IngredientFoodModel)
            .filter(~IngredientFoodModel.ingredients.any(), ~used_in_shopping_lists)
            .filter_by(**self._filter_builder())
        )
        return self.session.execute(stmt).scalars().all()

    def _merge_substitutions(self, from_model: IngredientFoodModel, to_model: IngredientFoodModel) -> None:
        """
        Moves both directions of the merged-away food's substitutions onto the target.

        Left alone these are cascade-deleted with the food, silently dropping substitutions
        the user never touched. Substitutions that would become self-referential or duplicate once
        the two foods are one are delib
... [18275 more characters]
````
</details>

**10. Bash** 
````
sed -n 60,520p mealie/repos/repository_generic.py
````
<details><summary>result, 17890 chars</summary>

````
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
            schema = override_schema or self.schema
            return q.options(*schema.loader_options())
        else:
            return q

    def _filter_builder(self, **kwargs) -> dict[str, Any]:
        dct = {}
        if self.group_id:
            dct["group_id"] = self.group_id

        if self.household_id:
            dct["household_id"] = self.household_id

        return {**dct, **kwargs}

    def _keep_scope(self, entry: Model, new_data: dict) -> dict:
        """
        Overwrites the scope fields in `new_data` with the stored values, so an update can't move a row
        out of the group or household this repo is scoped to.
        """
        for field, scope in (("group_id", self.group_id), ("household_id", self.household_id)):
            if scope and field in new_data:
                new_data[field] = getattr(entry, field)

        return new_data

    def get_all(
        self,
        limit: int | None = None,
        order_by: str | None = None,
        order_descending: bool = True,
        override=None,
    ) -> list[Schema]:
        pq = PaginationQuery(
            per_page=limit or -1,
            order_by=order_by,
            order_direction=OrderDirection.desc if order_descending else OrderDirection.asc,
            page=1,
        )

        results = self.page_all(pq, override=override)

        return results.items

    def multi_query(
        self,
        query_by: dict[str, str | bool | int | UUID4],
        start=0,
        limit: int | None = None,
        override_schema=None,
        order_by: str | None = None,
    ) -> list[Schema]:
        # sourcery skip: remove-unnecessary-cast
        eff_schema = override_schema or self.schema

        fltr = self._filter_builder(**query_by)
        q = self._query(override_schema=eff_sche
... [15390 more characters]
````
</details>

**11. Bash** 
````
cat mealie/routes/_base/base_controllers.py; sed -n 60,250p mealie/routes/_base/mixins.py; cat mealie/routes/households/__init__.py
````
<details><summary>result, 10619 chars</summary>

````
from abc import ABC
from logging import Logger

from fastapi import Depends, HTTPException
from pydantic import UUID4, ConfigDict
from sqlalchemy.orm import Session

from mealie.core.config import get_app_dirs, get_app_settings
from mealie.core.dependencies.dependencies import (
    get_admin_user,
    get_current_user,
    get_integration_id,
    get_public_group,
)
from mealie.core.exceptions import mealie_registered_exceptions
from mealie.core.root_logger import get_logger
from mealie.core.settings.directories import AppDirectories
from mealie.core.settings.settings import AppSettings
from mealie.db.db_setup import generate_session
from mealie.lang import get_locale_config, get_locale_provider
from mealie.lang.locale_config import LocaleConfig
from mealie.lang.providers import Translator
from mealie.repos._utils import NOT_SET, NotSet
from mealie.repos.all_repositories import AllRepositories, get_repositories
from mealie.schema.household.household import HouseholdOut
from mealie.schema.user.user import GroupOut, PrivateUser
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventDocumentDataBase, EventTypes


class _BaseController(ABC):  # noqa: B024
    session: Session = Depends(generate_session)
    translator: Translator = Depends(get_locale_provider)
    locale_config: LocaleConfig = Depends(get_locale_config)

    _repos: AllRepositories | None = None
    _logger: Logger | None = None
    _settings: AppSettings | None = None
    _folders: AppDirectories | None = None

    @property
    def t(self):
        return self.translator.t if self.translator else get_locale_provider().t

    @property
    def repos(self):
        if not self._repos:
            self._repos = AllRepositories(self.session, group_id=self.group_id, household_id=self.household_id)
        return self._repos

    @property
    def logger(self) -> Logger:
        if not self._logger:
            self._logger = get_logger()
        return self._logger

    @property
    def settings(self) -> AppSettings:
        if not self._settings:
            self._settings = get_app_settings()
        return self._settings

    @property
    def folders(self) -> AppDirectories:
        if not self._folders:
            self._folders = get_app_dirs()
        return self._folders

    @property
    def group_id(self) -> UUID4 | None | NotSet:
        return NOT_SET

    @property
    def household_id(self) ->
... [8119 more characters]
````
</details>

**12. Bash** 
````
cat mealie/db/models/_model_utils/auto_init.py mealie/db/models/recipe/api_extras.py mealie/db/models/recipe/labels.py; grep -n "shopping\|households_with\|on_hand" -B3 -A8 mealie/db/models/recipe/recipe.py mealie/db/models/users/users.py mealie/db/models/group/group.py
````
<details><summary>result, 19528 chars</summary>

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
... [17028 more characters]
````
</details>

**13. Bash** 
````
cat mealie/schema/recipe/recipe_ingredient.py; cat mealie/services/parser_services/_base.py; grep -n "def merge_quantity_and_unit" -B5 -A60 mealie/services/parser_services/parser_utils/unit_utils.py; ls mealie/services/parser_services/parser_utils
````
<details><summary>result, 27276 chars</summary>

````
from __future__ import annotations

import datetime
import enum
from enum import StrEnum
from fractions import Fraction
from typing import Any, ClassVar
from uuid import UUID, uuid4

from pydantic import UUID4, ConfigDict, Field, field_validator, model_validator
from sqlalchemy.orm import joinedload, selectinload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.recipe import IngredientFoodModel, IngredientFoodSubstitutionModel, IngredientUnitModel
from mealie.lang.locale_config import LocalePluralFoodHandling
from mealie.lang.providers import get_locale_context
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
from mealie.schema._mealie.types import NoneFloat
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.response.pagination import PaginationBase

INGREDIENT_QTY_PRECISION = 3
MAX_INGREDIENT_DENOMINATOR = 32

SUPERSCRIPT = dict(zip("1234567890", "¹²³⁴⁵⁶⁷⁸⁹⁰", strict=False))
SUBSCRIPT = dict(zip("1234567890", "₁₂₃₄₅₆₇₈₉₀", strict=False))


def display_fraction(fraction: Fraction):
    return (
        "".join([SUPERSCRIPT[c] for c in str(fraction.numerator)])
        + "/"
        + "".join([SUBSCRIPT[c] for c in str(fraction.denominator)])
    )


class StandardizedUnitType(StrEnum):
    """
    An arbitrary list of standardized units supported by unit conversions.
    The backend doesn't really care what standardized unit you use, as long as it's recognized,
    but defining them here keeps it consistant with the frontend.
    """

    # Imperial
    FLUID_OUNCE = "fluid_ounce"
    CUP = "cup"

    OUNCE = "ounce"
    POUND = "pound"

    # Metric
    MILLILITER = "milliliter"
    LITER = "liter"

    GRAM = "gram"
    KILOGRAM = "kilogram"


class UnitFoodBase(MealieModel):
    id: UUID4 | None = None
    name: str
    plural_name: str | None = None
    description: str = ""
    extras: dict | None = {}

    @field_validator("id", mode="before")
    def convert_empty_id_to_none(cls, v):
        # sometimes the frontend will give us an empty string instead of null, so we convert it to None,
        # otherwise Pydantic will try to convert it to a UUID and fail
        if not v:
            v = None

        return v

    @field_validator("description", mode="before")
    def convert_none_description_to_empty(cls, v):
        return "" if v is None else v

    @field_validator("extras", mode="before")
    def convert_extras_to_dict(cls,
... [24776 more characters]
````
</details>

**14. Bash** 
````
grep -n "class RecipeDraft" -B3 -A25 mealie/schema/recipe/recipe.py; grep -n "referenced_recipe\|recipe_ingredient" mealie/schema/recipe/recipe.py; grep -rn "referenced_recipe" mealie/db/models/recipe/ingredient.py; cat mealie/db/models/_model_base.py | sed -n 20,120p; grep -n "def get_order_attr" -A30 mealie/services/query_filter/builder.py
````
<details><summary>result, 5030 chars</summary>

````
84-    return None if isinstance(value, int) else value
85-
86-
87:class RecipeDraft(MealieModel):
88-    """
89-    A recipe that is not saved yet, or a client's edit of a saved one.
90-
91-    Scrapers, importers and migrations build drafts, and the recipe write routes accept them as request
92-    bodies. Every field is optional: RecipeService sets the owner when it saves a new draft, and the
93-    repository keeps the stored id and owner when a draft updates a saved recipe. Read a saved recipe
94-    back as `Recipe`, which guarantees those fields.
95-
96-    A draft can carry an id before it is saved, so that files such as a scraped image can be written to
97-    the recipe's directory first.
98-    """
99-
100-    id: UUID4 | None = None
101-    user_id: UUID4 | None = None
102-    household_id: UUID4 | None = None
103-    group_id: UUID4 | None = None
104-
105-    name: str | None = None
106-    slug: Annotated[str, Field(validate_default=True)] = ""
107-    image: Any | None = None
108-    recipe_servings: float = 0
109-    recipe_yield_quantity: float = 0
110-    recipe_yield: str | None = None
111-
112-    total_time: str | None = None
131:    recipe_ingredient: Annotated[list[RecipeIngredient], Field(validate_default=True)] = []
185:    @field_validator("recipe_ingredient", mode="before")
186:    def validate_ingredients(recipe_ingredient):
187:        if recipe_ingredient is None:
189:        if not isinstance(recipe_ingredient, list):
190:            return recipe_ingredient
192:        if recipe_ingredient and all(isinstance(elem, str) for elem in recipe_ingredient):
193:            return [RecipeIngredient(note=x) for x in recipe_ingredient]
195:        return recipe_ingredient
309:    recipe_ingredient: list[RecipeIngredient] = []
383:            selectinload(RecipeModel.recipe_ingredient)
386:            selectinload(RecipeModel.recipe_ingredient)
389:            selectinload(RecipeModel.recipe_ingredient)
471:from mealie.schema.recipe.recipe_ingredient import IngredientFoodOut, IngredientUnitOut, RecipeIngredient  # noqa: E402
530:    referenced_recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
531:    referenced_recipe: Mapped[RecipeModel] = orm.relationship(
532:        "RecipeModel", back_populates="referenced_ingredients", foreign_keys=[referenced_recipe_id]
    created_at: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime, default=get_utc_now, index=True)
    update_at
... [2530 more characters]
````
</details>

**15. Bash** 
````
grep -rnE "group_multi_purpose_labels\b|MultiPurposeLabel\(|MultiPurposeLabelService|group_shopping_list|\.shopping_lists\b|ShoppingListService" mealie --include=*.py | grep -v "services/household_services/shopping_lists.py\|controller_shopping_lists.py\|repository_factory.py"; sed -n 40,62p mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py; grep -n "def dispatch" -A45 mealie/services/event_bus_service/event_bus_service.py
````
<details><summary>result, 5429 chars</summary>

````
mealie/routes/explore/controller_public_labels.py:17:        return self.repos.group_multi_purpose_labels
mealie/routes/groups/controller_labels.py:20:from mealie.services.group_services.labels_service import MultiPurposeLabelService
mealie/routes/groups/controller_labels.py:29:        return MultiPurposeLabelService(self.repos)
mealie/routes/groups/controller_labels.py:36:        return self.repos.group_multi_purpose_labels
mealie/schema/household/__init__.py:20:from .group_shopping_list import (
mealie/db/models/recipe/labels.py:17:class MultiPurposeLabel(SqlAlchemyBase, BaseMixins):
mealie/db/models/household/shopping_list.py:124:class ShoppingListMultiPurposeLabel(SqlAlchemyBase, BaseMixins):
mealie/db/fixes/fix_migration_data.py:122:            new_label_setting = ShoppingListMultiPurposeLabel(
mealie/repos/repository_shopping_list.py:4:from mealie.schema.household.group_shopping_list import ShoppingListOut, ShoppingListUpdate
mealie/repos/seed/seeders.py:13:from mealie.services.group_services.labels_service import MultiPurposeLabelService
mealie/repos/seed/seeders.py:72:    def label_service(self) -> MultiPurposeLabelService:
mealie/repos/seed/seeders.py:73:        return MultiPurposeLabelService(self.repos)
mealie/repos/seed/seeders.py:81:        return self.repos.group_multi_purpose_labels.get_one(value, "name")
mealie/repos/seed/seeders.py:88:        seen_label_names = {label.name for label in self.repos.group_multi_purpose_labels.get_all()}
mealie/alembic/versions/2023-02-21-22.03.19_b04a08da2108_added_shopping_list_label_settings.py:37:class MultiPurposeLabel(SqlAlchemyBase):
mealie/services/group_services/labels_service.py:3:from mealie.schema.household.group_shopping_list import ShoppingListMultiPurposeLabelCreate
mealie/services/group_services/labels_service.py:12:class MultiPurposeLabelService:
mealie/services/group_services/labels_service.py:15:        self.labels = repos.group_multi_purpose_labels
mealie/services/group_services/labels_service.py:20:        shopping_lists_repo = household_repos.group_shopping_lists
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:12:from mealie.services.household_services.shopping_lists import ShoppingListService
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:37:def _trim_list_items(shopping_list_service: ShoppingListService, shopping_list_id: UUID4, event_publisher: Callable):
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:68:  
... [2929 more characters]
````
</details>

**16. Bash** 
````
sed -n 1,125p mealie/services/parser_services/parser_utils/unit_utils.py; grep -rn "postgres" .github/workflows | head; ls /work/mealie/.venv/bin/pytest; which uv; ls tests/integration_tests/user_household_tests | grep -i shop
````
<details><summary>result, 4819 chars</summary>

````
from __future__ import annotations

from functools import lru_cache
from typing import TYPE_CHECKING, Literal, overload

if TYPE_CHECKING:
    from pint import Quantity, Unit, UnitRegistry

    from mealie.schema.recipe.recipe_ingredient import IngredientUnitCreate


class UnitNotFound(Exception):
    """Raised when trying to access a unit not found in the unit registry."""

    def __init__(self, message: str = "Unit not found in unit registry"):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f"{self.message}"


@lru_cache(maxsize=1)
def _shared_unit_registry() -> UnitRegistry:
    from pint import UnitRegistry

    return UnitRegistry()


class UnitConverter:
    def __init__(self, *, private_registry: bool = False):
        """Converters share one registry, since building one is expensive.

        Pass `private_registry` before calling `define` on `ureg`, so the definition does not
        reach every other converter.
        """

        if private_registry:
            from pint import UnitRegistry

            self.ureg = UnitRegistry()
        else:
            self.ureg = _shared_unit_registry()

    def _resolve_ounce(self, unit_1: Unit, unit_2: Unit) -> tuple[Unit, Unit]:
        """
        Often times "ounce" is used in place of "fluid ounce" in recipes.
        When trying to convert/combine ounces with a volume, we can assume it should have been a fluid ounce.
        This function will convert ounces to fluid ounces if the other unit is a volume.
        """

        OUNCE = self.ureg("ounce")
        FL_OUNCE = self.ureg("fluid_ounce")
        VOLUME = "[length] ** 3"

        if unit_1 == OUNCE and unit_2.dimensionality == VOLUME:
            return FL_OUNCE, unit_2
        if unit_2 == OUNCE and unit_1.dimensionality == VOLUME:
            return unit_1, FL_OUNCE

        return unit_1, unit_2

    @overload
    def parse(self, unit: str | Unit, strict: Literal[False] = False) -> str | Unit: ...

    @overload
    def parse(self, unit: str | Unit, strict: Literal[True]) -> Unit: ...

    def parse(self, unit: str | Unit, strict: bool = False) -> str | Unit:
        """
        Parse a string unit into a pint.Unit.

        If strict is False (default), returns a pint.Unit if it exists, otherwise returns the original string.
        If strict is True, raises UnitNotFound instead of returning a string.
        If the input is already a parsed pint.Unit, returns it as-is.
       
... [2319 more characters]
````
</details>

Reading is done for most statements. A few look broken only in particular paths, so I'll run those, on a scratch copy so the repository stays untouched.


**17. Bash** 
````
ls -d .venv; ls .venv/bin | head; which python python3; python3 -c "import fastapi,sqlalchemy,pytest; print('ok')"; sed -n 1,60p tests/fixtures/fixture_users.py | head -30; ls tests/fixtures; cat tests/conftest.py
````
<details><summary>result, 4806 chars</summary>

````
ls: cannot access '.venv': No such file or directory
ls: cannot access '.venv/bin': No such file or directory
/usr/local/bin/python
/usr/local/bin/python3
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fastapi,sqlalchemy,pytest; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'fastapi'
import json
from collections.abc import Generator
from uuid import UUID

from pytest import fixture
from sqlalchemy.orm import Session
from starlette.testclient import TestClient

from mealie.db.db_setup import session_context
from mealie.db.models.users.users import AuthMethod
from mealie.repos.all_repositories import get_repositories
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_string


def build_unique_user(session: Session, group: str, api_client: TestClient) -> utils.TestUser:
    group = group or random_string(12)

    registration = utils.user_registration_factory()
    response = api_client.post("/api/users/register", json=registration.model_dump(by_alias=True))
    assert response.status_code == 201

    form_data = {"username": registration.username, "password": registration.password}

    token = utils.login(form_data, api_client)

    user_data = api_client.get(api_routes.users_self, headers=token).json()
    assert token is not None

__init__.py
fixture_admin.py
fixture_database.py
fixture_multitenant.py
fixture_recipe.py
fixture_shopping_lists.py
fixture_users.py
import contextlib
import os
from collections.abc import Generator
from pathlib import Path

from pytest import MonkeyPatch, fixture

# Under pytest-xdist each worker (gw0, gw1, ...) gets its own data dir, so workers
# don't share one SQLite file.
_WORKER_ID = os.environ.get("PYTEST_XDIST_WORKER", "")
_TEMP_DIR = Path(__file__).parent / (f".temp/{_WORKER_ID}" if _WORKER_ID else ".temp")


def _clean_temp_dir():
    with contextlib.suppress(Exception):
        if _TEMP_DIR.exists():
            import shutil

            shutil.rmtree(_TEMP_DIR, ignore_errors=True)


_clean_temp_dir()

mp = MonkeyPatch()
mp.setenv("PRODUCTION", "True")
mp.setenv("TESTING", "True")
mp.setenv("ALLOW_SIGNUP", "True")
if _WORKER_ID:
    mp.setenv("DATA_DIR", f"tests/.temp/{_WORKER_ID}")

    if os.environ.get("DB_ENGINE") == "postgres":
        # Postgres workers get their own database too, because test_database_restore drops every table.
        from sqlalchemy import create_engine, text

      
... [2306 more characters]
````
</details>

**18. Bash** 
````
rm -rf /tmp/mcopy && mkdir /tmp/mcopy && cd /work/mealie && git ls-files -z | xargs -0 cp --parents -t /tmp/mcopy && cd /tmp/mcopy && timeout 500 uv sync --frozen 2>&1 | tail -15
````
<details><summary>result, 353 chars</summary>

````
 + typing-extensions==4.16.0
 + typing-inspection==0.4.5
 + tzdata==2026.6
 + urllib3==2.8.0
 + uvicorn==0.57.0
 + uvloop==0.23.0
 + virtualenv==21.15.6
 + w3lib==2.6.0
 + watchfiles==1.3.0
 + webencodings==0.6.1
 + websockets==17.4
 + yt-dlp==2026.12.12
 + zensical==0.1.6
 + zensical-ui==0.0.45
 + zstandard==0.25.0
Shell cwd was reset to /work/mealie
````
</details>

**19. Bash** 
````
mkdir -p /tmp/mcopy/tests/zz && cat > /tmp/mcopy/tests/integration_tests/test_zz_probe.py <<'EOF'
from tests.utils import api_routes
from tests.utils.factories import random_string

L = "/api/households/shopping/lists"
I = "/api/households/shopping/items"


def mk(c, u):
    return c.post(L, json={"name": random_string()}, headers=u.token).json()["id"]


def show(c, u, lid, tag):
    d = c.get(f"{L}/{lid}", headers=u.token).json()
    print(tag, "items", [(i["quantity"], (i["food"] or {}).get("name"), (i["unit"] or {}).get("name"), i["note"],
        [(r["recipeId"][:4], r["recipeQuantity"], r["recipeScale"]) for r in i["recipeReferences"]]) for i in d["listItems"]],
        "recipes", [(r["recipeId"][:4], r["recipeQuantity"]) for r in d["recipeReferences"]])
    return d


def recipe(c, u, ings):
    slug = c.post("/api/recipes", json={"name": random_string()}, headers=u.token).json()
    r = c.get(f"/api/recipes/{slug}", headers=u.token).json()
    r["recipeIngredient"] = ings(r) if callable(ings) else ings
    res = c.put(f"/api/recipes/{slug}", json=r, headers=u.token)
    assert res.status_code == 200, res.text
    return res.json()


def test_probe(api_client, unique_user):
    c, u = api_client, unique_user
    food = c.post("/api/foods", json={"name": "flourx"}, headers=u.token).json()
    cup = c.post("/api/units", json={"name": "cup"}, headers=u.token).json()
    tbsp = c.post("/api/units", json={"name": "tablespoon"}, headers=u.token).json()

    # cross-list
    a, b = mk(c, u), mk(c, u)
    c.post(I + "/create-bulk", json=[{"shoppingListId": a, "note": "milk"}, {"shoppingListId": b, "note": "milk"}], headers=u.token)
    show(c, u, a, "bulk A"); show(c, u, b, "bulk B")

    # units within one recipe
    r = recipe(c, u, [{"quantity": 1, "unit": cup, "food": food, "note": ""}, {"quantity": 2, "unit": tbsp, "food": food, "note": ""}])
    l = mk(c, u)
    c.post(f"{L}/{l}/recipe", json=[{"recipeId": r["id"]}], headers=u.token)
    show(c, u, l, "units")

    # sub recipe then own line
    s = recipe(c, u, [{"quantity": 1, "food": food, "note": ""}])
    p = recipe(c, u, [{"quantity": 1, "referencedRecipe": s, "note": ""}, {"quantity": 2, "food": food, "note": ""}])
    print("S", s["id"][:4], "P", p["id"][:4])
    l = mk(c, u)
    c.post(f"{L}/{l}/recipe", json=[{"recipeId": p["id"]}], headers=u.token)
    show(c, u, l, "sub added")
    c.post(f"{L}/{l}/recipe/{p['id']}/delete", headers=u.token)
    show(c, u, l, "sub removed P")

    # move item between lists
    r = recipe(c, u, [{"quantity": 1, "food": food, "note": ""}])
    a, b = mk(c, u), mk(c, u)
    c.post(f"{L}/{a}/recipe", json=[{"recipeId": r["id"]}], headers=u.token)
    it = show(c, u, a, "move before")["listItems"][0]
    it["shoppingListId"] = b
    print(c.put(f"{I}/{it['id']}", json=it, headers=u.token).status_code)
    show(c, u, a, "move A"); show(c, u, b, "move B")

    # hand amount with recipe edited between additions
    r = recipe(c, u, [{"quantity": 1, "food":
... [1185 more characters]
````
<details><summary>result, 4953 chars</summary>

````
[INFO|_client|L1085] 2026-12-31T09:27:36: HTTP Request: POST http://testserver/api/households/shopping/lists "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: POST http://testserver/api/households/shopping/lists/4bf13238-5d4a-48e8-af53-cf73038bc69d/recipe "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: GET http://testserver/api/households/shopping/lists/4bf13238-5d4a-48e8-af53-cf73038bc69d "HTTP/1.1 200 OK"
move before items [(1.0, 'flourx', None, '', [('b726', 1.0, 1.0)])] recipes [('b726', 1.0)]
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: PUT http://testserver/api/households/shopping/items/a5cd49e6-a2ac-4582-8f77-3a177aebe81b "HTTP/1.1 200 OK"
200
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: GET http://testserver/api/households/shopping/lists/4bf13238-5d4a-48e8-af53-cf73038bc69d "HTTP/1.1 200 OK"
move A items [] recipes [('b726', 1.0)]
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: GET http://testserver/api/households/shopping/lists/76dbdcf2-8cfc-4eec-a2d0-01031c08aa5e "HTTP/1.1 200 OK"
move B items [(1.0, 'flourx', None, '', [('b726', 1.0, 1.0)])] recipes []
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: POST http://testserver/api/recipes "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: GET http://testserver/api/recipes/5slohvsvdn "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: PUT http://testserver/api/recipes/5slohvsvdn "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: POST http://testserver/api/households/shopping/lists "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: POST http://testserver/api/households/shopping/items "HTTP/1.1 201 Created"
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: POST http://testserver/api/households/shopping/lists/ac93e39c-e2ad-4887-8bc8-0d1f85b02616/recipe "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: PUT http://testserver/api/recipes/5slohvsvdn "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: POST http://testserver/api/households/shopping/lists/ac93e39c-e2ad-4887-8bc8-0d1f85b02616/recipe "HTTP/1.1 200 OK"
[INFO|_client|L1085] 2026-12-31T09:27:37: HTTP Request: GET http://testserver/api/households/shopping/lists/ac93e39c-e2ad-4887-8bc8-0d1f85b02616 "HTTP/1.1 200 OK"
edited added (5 hand + 1 + 3) items [(9.0, 'flourx', None, '', [('63d1', 3.0, 2.0)])] recipes [
... [2453 more characters]
````
</details>

**20. Bash** 
````
cd /tmp/mcopy && timeout 500 uv run --frozen pytest tests/integration_tests/test_zz_probe.py -q -s -p no:cacheprovider 2>&1 | grep "^bulk\|^units\|^sub\|^S \|^move\|^edited\|^deep\|passed\|failed"
````
<details><summary>result, 855 chars</summary>

````
bulk A items [(2.0, None, None, 'milk', [])] recipes []
bulk B items [] recipes []
units items [(3.0, 'flourx', 'cup', '', [('3bfd', 3.0, 1.0)])] recipes [('3bfd', 1.0)]
S 3f14 P 8198
sub added items [(3.0, 'flourx', None, '', [('3f14', 3.0, 1.0)])] recipes [('8198', 1.0)]
sub removed P items [(3.0, 'flourx', None, '', [('3f14', 3.0, 1.0)])] recipes []
move before items [(1.0, 'flourx', None, '', [('b2e2', 1.0, 1.0)])] recipes [('b2e2', 1.0)]
move A items [] recipes [('b2e2', 1.0)]
move B items [(1.0, 'flourx', None, '', [('b2e2', 1.0, 1.0)])] recipes []
edited added (5 hand + 1 + 3) items [(9.0, 'flourx', None, '', [('0255', 3.0, 2.0)])] recipes [('0255', 2.0)]
edited removed items [(3.0, 'flourx', None, '', [])] recipes []
deep items [(6.0, None, None, 'deep', [('0af1', 1.0, 6.0)])] recipes [('1bdd', 1.0)]
Shell cwd was reset to /work/mealie
````
</details>

**21. Bash** 
````
grep -n "def _transform_model_attr" -A14 mealie/services/query_filter/builder.py; grep -n "class .*Provider\|def db_url\b" mealie/core/settings/db_providers.py; grep -n "referenced_recipe\|render_as_batch" mealie/alembic/env.py; grep -n "name_normalized" mealie/db/models/recipe/labels.py; git status --short; rm -rf /tmp/mcopy
````
<details><summary>result, 901 chars</summary>

````
406:    def _transform_model_attr(cls, model_attr: InstrumentedAttribute, model_attr_type: Any) -> InstrumentedAttribute:
407-        if isinstance(model_attr_type, sqltypes.String):
408-            model_attr = sa.func.lower(model_attr)
409-
410-        return model_attr
411-
412-    @classmethod
413-    def _get_filter_element[Model: SqlAlchemyBase](
414-        cls,
415-        component: QueryFilterBuilderComponent,
416-        model: type[Model],
417-        model_attr: InstrumentedAttribute,
418-        model_attr_type: Any,
419-        relationships: RelationshipChain,
420-    ) -> sa.ColumnElement:
9:class AbstractDBProvider(ABC):
12:    def db_url(self) -> str: ...
19:class SQLiteProvider(AbstractDBProvider, BaseModel):
28:    def db_url(self) -> str:
36:class PostgresProvider(AbstractDBProvider, BaseSettings):
61:    def db_url(self) -> str:
111:            render_as_batch=True,
````
</details>

**22. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/j.py <<'EOF'
import json
S="mealie/services/household_services/shopping_lists.py"
C="mealie/routes/households/controller_shopping_lists.py"
M="mealie/db/models/household/shopping_list.py"
Sc="mealie/schema/household/group_shopping_list.py"
T,F,U="true","false","unclear"
sub=f"{S}:497 appends a sub-recipe's items to the same working list and {S}:534-551 merges a later own line of the parent into them, adding its amount to the sub-recipe's reference (recipe_references[0])."
R={
1:(T,f"{C}:100,185: controllers only require a signed-in user (BaseCrudController, routes/_base/base_controllers.py:148); no permission dependency on any list or item route."),
2:(F,f"Within one request the pre-merge ignores the list: can_merge ({S}:56-82) never compares shopping_list_id, and {S}:299-311 (create) and {S}:376-386 (update) use it across all items. Run: create-bulk of 'milk' for lists A and B gave A one item of 2 and B nothing; on update the second list's item is deleted. Merging with saved items is per list ({S}:322, {S}:399)."),
3:(T,f"{S}:272-274, {S}:343-344: a sent label_id is returned unchanged."),
4:(T,f"{M}: ShoppingList.list_items has order_by='ShoppingListItem.position'; a list is returned with that order and the server does not reassign client positions. (The separate GET items endpoint defaults to created_at, mealie/repos/repository_generic.py page_all.)"),
5:(T,f"{S}:489: sub_scale = (ingredient.quantity or 1) * scale."),
6:(T,f"Lists are read, updated and deleted through household-filtered repos (mealie/repos/repository_factory.py:478-481; mealie/routes/_base/mixins.py get_one/update_one; repository_generic.py delete/_query_one), so a foreign list is not found."),
7:(T,"mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:37-52 keeps the 100 checked items with the newest updated_at per list; :55-77 covers every group, household and list; registered daily at mealie/app.py:135-142."),
8:(T,f"{S}:518: quantity is 0 when the ingredient has none ({Sc} turns a None recipe_quantity into 0)."),
9:(T,f"{S}:582-596 looks recipes up group-wide and takes a list of them with a float count each; {S}:603-608 sums repeats."),
10:(T,f"{M}: ShoppingList.household_id is association_proxy('user','household_id'); nothing stores it on the list."),
11:(F,f"{sub} Taking the parent off ({S}:638-663, matched by recipe_id) then doesn't give that line back, although amounts were equal and no unit changed. Run: parent = sub-recipe (1 flour) + own line 2 flour; added once, then taken off: the item stays at 3."),
12:(F,f"{sub} Run: taking the parent off lowered nothing (flour stayed 3 instead of 1); taking the sub-recipe off would remove the parent's 2 as well."),
13:(T,f"{S}:238-249 restores only recipe_references; other omitted fields take the schema defaults of ShoppingListItemBase ({Sc}), including extras."),
14:(F,f"{sub} The parent has an own ingredient, but no item refers to it. It is listed right after adding ({S
... [5070 more characters]
````
<details><summary>result, 50 chars</summary>

````
45 Counter({'true': 36, 'false': 8, 'unclear': 1})
````
</details>

I've written the verdicts file and confirmed the repository is unchanged; here's the summary.

I wrote all 45 verdicts to `/work/handoff/judge.json`: 36 true, 8 false, 1 unclear.

**False**

| # | What the code does instead | How I know |
|---|---|---|
| 2 | Matching items in one request are merged even across lists, so one list's item ends up on the other. | run for create; update read from code |
| 11, 12 | If a recipe's own line matches a sub-recipe line listed before it, its amount is credited to the sub-recipe. Taking the parent off then lowers nothing. | run |
| 14 | In the same case, the parent recipe drops off the list at the next item change, though its ingredient is still there. | missing reference run; drop read from code |
| 44 | In the same case, nothing is kept for the parent, and the sub-recipe's one-time amount is wrong. | run |
| 21 | Moving an item to another list leaves the old list still naming the recipe. | run |
| 23 | If a recipe's amount was raised between two additions, taking it off also removes hand-added amounts. | run |
| 26 | Within one recipe, 1 cup plus 2 tablespoons becomes 3 cups. | run |

- **Unclear:** 41. The code shows that removal uses the stored per-recipe amounts, but not that this is the only possible way.
- **Wrong level:** only 45. It's a rule a user would notice, and `lists.md` already states it.

The runs used a temporary copy of the project on SQLite, which I deleted afterwards. I didn't run anything on PostgreSQL, so 42 rests on the database providers and the CI setup.
