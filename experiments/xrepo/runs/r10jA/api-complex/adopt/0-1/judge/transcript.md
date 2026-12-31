# 0-1 / judge


**1. Bash** 
````
cd /work/mealie; cat docs/spec/README.md docs/spec/product/shopping-lists/*.md docs/spec/technical/shopping-lists.md docs/spec/technical/general.md; git ls-files | grep -iE 'shopping|label|event_bus|scheduler|delete_old' | grep -v '/lang/'
````
<details><summary>result, 18680 chars</summary>

````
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
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [16180 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/mealie; cat -n services/household_services/shopping_lists.py
````
<details><summary>result, 2155 chars</summary>

````
<persisted-output>
Output too large (35.1KB). Full output saved to: /root/.claude/projects/-work-mealie/aa4ad5a0-e8bd-4c03-abbc-30d4ace14b4f/tool-results/b0p1o46ab.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie/mealie; cat -n routes/households/controller_shopping_lists.py repos/repository_shopping_list.py services/scheduler/tasks/delete_old_checked_shopping_list_items.py
````
<details><summary>result, 18756 chars</summary>

````
     1	from collections.abc import Callable
     2	from functools import cached_property
     3	
     4	from fastapi import APIRouter, Depends, HTTPException, Query, status
     5	from pydantic import UUID4
     6	
     7	from mealie.routes._base.base_controllers import BaseCrudController
     8	from mealie.routes._base.controller import controller
     9	from mealie.routes._base.mixins import HttpRepo
    10	from mealie.schema.household.group_shopping_list import (
    11	    ShoppingListAddRecipeParams,
    12	    ShoppingListAddRecipeParamsBulk,
    13	    ShoppingListCreate,
    14	    ShoppingListItemCreate,
    15	    ShoppingListItemOut,
    16	    ShoppingListItemPagination,
    17	    ShoppingListItemsCollectionOut,
    18	    ShoppingListItemUpdate,
    19	    ShoppingListItemUpdateBulk,
    20	    ShoppingListMultiPurposeLabelUpdate,
    21	    ShoppingListOut,
    22	    ShoppingListPagination,
    23	    ShoppingListRemoveRecipeParams,
    24	    ShoppingListSave,
    25	    ShoppingListSummary,
    26	    ShoppingListUpdate,
    27	)
    28	from mealie.schema.response.pagination import PaginationQuery
    29	from mealie.schema.response.responses import SuccessResponse
    30	from mealie.services.event_bus_service.event_types import (
    31	    EventOperation,
    32	    EventShoppingListData,
    33	    EventShoppingListItemBulkData,
    34	    EventTypes,
    35	)
    36	from mealie.services.household_services.shopping_lists import ShoppingListService
    37	
    38	item_router = APIRouter(prefix="/households/shopping/items", tags=["Households: Shopping List Items"])
    39	
    40	
    41	def publish_list_item_events(publisher: Callable, items_collection: ShoppingListItemsCollectionOut) -> None:
    42	    items_by_list_id: dict[UUID4, list[ShoppingListItemOut]]
    43	    if items_collection.created_items:
    44	        items_by_list_id = {}
    45	        for item in items_collection.created_items:
    46	            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)
    47	
    48	        for shopping_list_id, items in items_by_list_id.items():
    49	            publisher(
    50	                EventTypes.shopping_list_updated,
    51	                document_data=EventShoppingListItemBulkData(
    52	                    operation=EventOperation.create,
    53	                    shopping_list_id=shopping_list_id,
    54	                    shopping_list_item_ids=[item.id for item in items],
    55	                ),
... [16256 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/mealie; cat -n db/models/household/shopping_list.py db/models/recipe/labels.py schema/household/group_shopping_list.py
````
<details><summary>result, 24393 chars</summary>

````
     1	from contextvars import ContextVar
     2	from datetime import UTC, datetime
     3	from typing import TYPE_CHECKING
     4	
     5	from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, UniqueConstraint, event, orm
     6	from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
     7	from sqlalchemy.ext.orderinglist import ordering_list
     8	from sqlalchemy.orm import Mapped, mapped_column
     9	
    10	from mealie.db.models.recipe.api_extras import ShoppingListExtras, ShoppingListItemExtras, api_extras
    11	from mealie.db.models.recipe.labels import MultiPurposeLabel
    12	
    13	from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
    14	from .._model_utils.auto_init import AutoInitOptions, auto_init
    15	from .._model_utils.guid import GUID
    16	from ..recipe.ingredient import IngredientFoodModel, IngredientUnitModel
    17	
    18	if TYPE_CHECKING:
    19	    from ..group import Group
    20	    from ..recipe import RecipeModel
    21	    from ..users import User
    22	    from .household import Household
    23	
    24	
    25	class ShoppingListItemRecipeReference(BaseMixins, SqlAlchemyBase):
    26	    __tablename__ = "shopping_list_item_recipe_reference"
    27	    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    28	
    29	    shopping_list_item: Mapped[ShoppingListItem] = orm.relationship(
    30	        "ShoppingListItem", back_populates="recipe_references"
    31	    )
    32	    shopping_list_item_id: FilterableColumn[GUID] = mapped_column(
    33	        GUID, ForeignKey("shopping_list_items.id"), primary_key=True, index=True
    34	    )
    35	
    36	    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    37	    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", back_populates="shopping_list_item_refs")
    38	    recipe_quantity: FilterableColumn[float] = mapped_column(Float, nullable=False)
    39	    recipe_scale: FilterableColumn[float] = mapped_column(Float, default=1)
    40	    recipe_note: FilterableColumn[str | None] = mapped_column(String)
    41	
    42	    group_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "group_id")
    43	    household_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "household_id")
    44	
    45	    @auto_init()
    46	    def __init__(self, **_) -> None:
    47	        pass
 
... [21893 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/mealie; cat -n routes/groups/controller_labels.py services/group_services/labels_service.py schema/labels/multi_purpose_label.py routes/explore/controller_public_labels.py; grep -rn "label" repos/repository_factory.py; ls repos; grep -rn "merge" repos/*.py | head -30
````
<details><summary>result, 14991 chars</summary>

````
     1	from functools import cached_property
     2	
     3	from fastapi import APIRouter, Depends, HTTPException, status
     4	from pydantic import UUID4
     5	
     6	from mealie.routes._base.base_controllers import BaseCrudController
     7	from mealie.routes._base.controller import controller
     8	from mealie.routes._base.mixins import HttpRepo
     9	from mealie.routes._base.permissions import Perm, require
    10	from mealie.routes._base.routers import MealieCrudRoute
    11	from mealie.schema.labels import (
    12	    MultiPurposeLabelCreate,
    13	    MultiPurposeLabelOut,
    14	    MultiPurposeLabelSummary,
    15	    MultiPurposeLabelUpdate,
    16	)
    17	from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelMerge, MultiPurposeLabelPagination
    18	from mealie.schema.response.pagination import PaginationQuery
    19	from mealie.services.event_bus_service.event_types import EventLabelData, EventOperation, EventTypes
    20	from mealie.services.group_services.labels_service import MultiPurposeLabelService
    21	
    22	router = APIRouter(prefix="/groups/labels", tags=["Groups: Multi Purpose Labels"], route_class=MealieCrudRoute)
    23	
    24	
    25	@controller(router)
    26	class MultiPurposeLabelsController(BaseCrudController):
    27	    @cached_property
    28	    def service(self):
    29	        return MultiPurposeLabelService(self.repos)
    30	
    31	    @cached_property
    32	    def repo(self):
    33	        if not self.user:
    34	            raise Exception("No user is logged in.")
    35	
    36	        return self.repos.group_multi_purpose_labels
    37	
    38	    # =======================================================================
    39	    # CRUD Operations
    40	
    41	    @property
    42	    def mixins(self) -> HttpRepo:
    43	        return HttpRepo(self.repo, self.logger, self.registered_exceptions, self.t("generic.server-error"))
    44	
    45	    @router.get("", response_model=MultiPurposeLabelPagination)
    46	    def get_all(self, q: PaginationQuery = Depends(PaginationQuery), search: str | None = None):
    47	        response = self.repo.page_all(
    48	            pagination=q,
    49	            override=MultiPurposeLabelSummary,
    50	            search=search,
    51	        )
    52	
    53	        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
    54	        return response
    55	
    56	    @router.post("", response_model=MultiPurposeL
... [12491 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/mealie/services/household_services/shopping_lists.py",
 "offset": 46
}
````
<details><summary>result, 31976 chars</summary>

````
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
61	                item1.checked,
62	                item2.checked,
63	                item1.food_id != item2.food_id,
64	            ]
65	        ):
66	            return False
67	
68	        # check if units match or if they're compatable
69	        if item1.unit_id != item2.unit_id:
70	            item1_unit = self._unit_of(item1)
71	            item2_unit = self._unit_of(item2)
72	            if not (item1_unit and item1_unit.standard_unit):
73	                return False
74	            if not (item2_unit and item2_unit.standard_unit):
75	                return False
76	
77	            uc = UnitConverter()
78	            if not uc.can_convert(item1_unit.standard_unit, item2_unit.standard_unit):
79	                return False
80	
81	        # if foods match, we can merge, otherwise compare the notes
82	        return bool(item1.food_id) or item1.note == item2.note
83	
84	    @staticmethod
85	    def _convert_recipe_quantities(
86	        item: ShoppingListItemCreate | ShoppingListItemUpdateBulk | ShoppingListItemOut,
87	        from_unit: IngredientUnitOut | IngredientUnitCreate,
88	        to_unit: IngredientUnitOut | IngredientUnitCreate,
89	    ) -> None:
90	        """Express the item's recipe quantities in `to_unit`, so they use the same unit as the merged item"""
91	        if from_unit is to_unit:
92	            return
93	
94	        # both units have standard data, since the item quantities are already merged
95	        factor, _ = UnitConverter().convert(
96	            cast(float, from_unit.standard_quantity),
97	            cast(str, from_unit.standard_unit),
98	            cast(str, to_unit.standard_unit),
99	        )
100	        for ref in it
... [29476 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/mealie; sed -n 195,260p repos/repository_factory.py; sed -n 515,545p repos/repository_factory.py; cat services/scheduler/scheduler_service.py | sed -n 1,140p; grep -rn "delete_old_checked" --include=*.py . 
````
<details><summary>result, 6879 chars</summary>

````
            )
            self.session.execute(delete(recipes_to_tools).where(recipes_to_tools.c.tool_id == from_tool))

            from_model = self._query_one(from_tool)
            self.session.delete(from_model)
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            raise e

        return self.get_one(to_tool)


class RepositoryMultiPurposeLabels(GroupRepositoryGeneric[MultiPurposeLabelOut, MultiPurposeLabel]):
    def get_empty(self) -> Sequence[MultiPurposeLabel]:
        stmt = (
            select(MultiPurposeLabel)
            .filter(~MultiPurposeLabel.foods.any(), ~MultiPurposeLabel.shopping_list_items.any())
            .filter_by(**self._filter_builder())
        )
        return self.session.execute(stmt).scalars().all()

    def merge(self, from_label: UUID4, to_label: UUID4) -> MultiPurposeLabelOut | None:
        # Unlike tags/categories, labels are referenced from two independent tables (foods and
        # shopping list items) rather than a single association table, plus a third table
        # (shopping list label settings) with a uniqueness constraint on (shopping_list_id, label_id)
        # that needs the same overlap de-duplication as the tag/category association-table merge.
        already_in_to_lists = select(ShoppingListMultiPurposeLabel.shopping_list_id).where(
            ShoppingListMultiPurposeLabel.label_id == to_label
        )

        try:
            self.session.execute(
                update(IngredientFoodModel).where(IngredientFoodModel.label_id == from_label).values(label_id=to_label)
            )
            self.session.execute(
                update(ShoppingListItem).where(ShoppingListItem.label_id == from_label).values(label_id=to_label)
            )
            self.session.execute(
                delete(ShoppingListMultiPurposeLabel)
                .where(ShoppingListMultiPurposeLabel.label_id == from_label)
                .where(ShoppingListMultiPurposeLabel.shopping_list_id.in_(already_in_to_lists))
            )
            self.session.execute(
                update(ShoppingListMultiPurposeLabel)
                .where(ShoppingListMultiPurposeLabel.label_id == from_label)
                .values(label_id=to_label)
            )

            from_model = self._query_one(from_label)
            self.session.delete(from_model)
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            rais
... [4379 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/mealie; cat repos/repository_generic.py; cat routes/_base/mixins.py; sed -n 1,200p routes/_base/base_controllers.py
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (32.2KB). Full output saved to: /root/.claude/projects/-work-mealie/aa4ad5a0-e8bd-4c03-abbc-30d4ace14b4f/tool-results/bkw1lo0m4.txt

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

**9. Bash** 
````
cd /work/mealie/mealie; cat services/event_bus_service/event_bus_service.py services/event_bus_service/event_bus_listeners.py services/event_bus_service/publisher.py; grep -n "shopping\|label" -i services/event_bus_service/event_types.py
````
<details><summary>result, 15928 chars</summary>

````
from fastapi import BackgroundTasks, Depends
from pydantic import UUID4
from sqlalchemy.orm.session import Session

from mealie.core.config import get_app_settings
from mealie.db.db_setup import generate_session
from mealie.lang.providers import Translator, get_locale_provider
from mealie.repos.all_repositories import get_repositories
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.event_bus_service.event_bus_listeners import (
    AppriseEventListener,
    EventListenerBase,
    WebhookEventListener,
)

from .event_types import Event, EventBusMessage, EventDocumentDataBase, EventTypes

settings = get_app_settings()
ALGORITHM = "HS256"


class EventSource:
    event_type: str
    item_type: str
    item_id: UUID4 | int
    kwargs: dict

    def __init__(self, event_type: str, item_type: str, item_id: UUID4 | int, **kwargs) -> None:
        self.event_type = event_type
        self.item_type = item_type
        self.item_id = item_id
        self.kwargs = kwargs

    def dict(self) -> dict:
        return {
            "event_type": self.event_type,
            "item_type": self.item_type,
            "item_id": str(self.item_id),
            **self.kwargs,
        }


class EventBusService:
    bg: BackgroundTasks | None = None
    session: Session | None = None

    def __init__(
        self,
        bg: BackgroundTasks | None = None,
        session: Session | None = None,
        translator: Translator | None = None,
    ) -> None:
        self.bg = bg
        self.session = session
        self.translator = translator

    def _get_listeners(self, group_id: UUID4, household_id: UUID4) -> list[EventListenerBase]:
        return [
            AppriseEventListener(group_id, household_id),
            WebhookEventListener(group_id, household_id),
        ]

    def _publish_event(self, event: Event, group_id: UUID4, household_id: UUID4) -> None:
        """Publishes the event to all listeners"""
        for listener in self._get_listeners(group_id, household_id):
            if subscribers := listener.get_subscribers(event):
                listener.publish_to_subscribers(event, subscribers)

    def dispatch(
        self,
        integration_id: str,
        group_id: UUID4,
        household_id: UUID4 | None,
        event_type: EventTypes,
        document_data: EventDocumentDataBase | None,
        message: str = "",
    ) -> None:
        event = Event(
            message=EventBusMessage.from_type(event_type, body
... [13428 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/mealie; sed -n 60,420p repos/repository_generic.py
````
<details><summary>result, 13611 chars</summary>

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
... [11111 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/mealie; cat routes/_base/mixins.py; sed -n 60,230p routes/_base/base_controllers.py; cat routes/_base/permissions.py
````
<details><summary>result, 11631 chars</summary>

````
import sqlite3
from collections.abc import Callable
from logging import Logger

import sqlalchemy.exc
from fastapi import HTTPException, status
from pydantic import UUID4, BaseModel

from mealie.core.config import get_app_settings
from mealie.repos.repository_generic import RepositoryGeneric
from mealie.routes._base.permissions import not_found
from mealie.schema.response import ErrorResponse


def is_postgres() -> bool:
    return get_app_settings().DB_ENGINE == "postgres"


def is_unique_violation(ex: sqlalchemy.exc.IntegrityError) -> bool:

    try:
        import psycopg2  # noqa: I001

        if is_postgres() and isinstance(ex.orig, psycopg2.Error):
            return getattr(ex.orig, "pgcode", None) == "23505"

    except ImportError:
        pass

    if isinstance(ex.orig, sqlite3.Error):
        return getattr(ex.orig, "sqlite_errorcode", None) == sqlite3.SQLITE_CONSTRAINT_UNIQUE

    return False


class HttpRepo[C: BaseModel, R: BaseModel, U: BaseModel]:
    """
    The HttpRepo[C, R, U] class is a mixin class that provides a common set of methods for CRUD operations.
    This class is intended to be used in a composition pattern where a class has a mixin property. For example:

    ```
    class MyClass:
        def __init__(self, repo, logger):
            self.mixins = HttpRepo(repo, logger)
    ```

    """

    repo: RepositoryGeneric
    exception_msgs: Callable[[type[Exception]], str] | None
    default_message: str = "An unexpected error occurred."

    def __init__(
        self,
        repo: RepositoryGeneric,
        logger: Logger,
        exception_msgs: Callable[[type[Exception]], str] | None = None,
        default_message: str | None = None,
    ) -> None:
        self.repo = repo
        self.logger = logger
        self.exception_msgs = exception_msgs

        if default_message:
            self.default_message = default_message

    def get_exception_message(self, ext: Exception) -> str:
        if self.exception_msgs:
            return self.exception_msgs(type(ext))
        return self.default_message

    def handle_exception(self, ex: Exception) -> None:
        # Cleanup
        self.logger.exception(ex)
        self.repo.session.rollback()

        # Respond
        msg = self.get_exception_message(ex)

        if isinstance(ex, sqlalchemy.exc.NoResultFound):
            raise HTTPException(
                status.HTTP_404_NOT_FOUND,
                detail=ErrorResponse.respond(message=msg, exception=str(ex)),
       
... [9131 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/mealie; cat services/parser_services/parser_utils/unit_utils.py 2>/dev/null || ls services/parser_services services/parser_services/parser_utils; grep -n "def merge_quantity_and_unit" -rA45 services/parser_services/parser_utils; grep -n "class DataMatcher" -A140 services/parser_services/_base.py
````
<details><summary>result, 15649 chars</summary>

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
       
... [13149 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/mealie; cat db/models/_model_utils/auto_init.py; grep -n "def api_extras" -B5 -A40 db/models/recipe/api_extras.py; grep -n "shopping\|label_id\|MultiPurposeLabel" -i db/models/users/users.py db/models/recipe/recipe.py db/models/recipe/ingredient.py db/models/group/group.py db/models/household/household.py
````
<details><summary>result, 12723 chars</summary>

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
... [10223 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/mealie; cat routes/groups/controller_labels.py >/dev/null; grep -rn "label" routes/groups/controller_seeder.py services/seeder/seeder_service.py repos/seed/seeders.py | head -40; grep -rn "household_ingredient\|households_with_ingredient_food\b" schema/recipe/recipe_ingredient.py; grep -rn "group_multi_purpose_labels\|MultiPurposeLabelService" --include=*.py . | grep -v "^./routes/groups/controller_labels.py"
````
<details><summary>result, 3234 chars</summary>

````
services/seeder/seeder_service.py:12:        """Seeds foods along with the labels that group them."""
repos/seed/seeders.py:6:from mealie.schema.labels import MultiPurposeLabelOut, MultiPurposeLabelSave
repos/seed/seeders.py:13:from mealie.services.group_services.labels_service import MultiPurposeLabelService
repos/seed/seeders.py:69:    """Seeds both the foods and the labels that group them, from a single locale file."""
repos/seed/seeders.py:72:    def label_service(self) -> MultiPurposeLabelService:
repos/seed/seeders.py:80:    def get_label(self, value: str) -> MultiPurposeLabelOut | None:
repos/seed/seeders.py:81:        return self.repos.group_multi_purpose_labels.get_one(value, "name")
repos/seed/seeders.py:86:    def seed_labels(self, locale: str | None = None) -> None:
repos/seed/seeders.py:87:        """Create any labels from the seed file that don't already exist in the group."""
repos/seed/seeders.py:88:        seen_label_names = {label.name for label in self.repos.group_multi_purpose_labels.get_all()}
repos/seed/seeders.py:89:        for label in self.load_file(self.get_file(locale)).values():
repos/seed/seeders.py:90:            name = label["name"]
repos/seed/seeders.py:91:            if not name or name in seen_label_names:
repos/seed/seeders.py:94:            seen_label_names.add(name)
repos/seed/seeders.py:96:                self.label_service.create_one(MultiPurposeLabelSave(name=name, group_id=self.repos.group_id))
repos/seed/seeders.py:106:        for label_key, values in self.load_file(file).items():
repos/seed/seeders.py:107:            label_out = self.get_label(values["name"])
repos/seed/seeders.py:108:            source_foods = self.source_data.get(label_key, {}).get("foods", {})
repos/seed/seeders.py:130:                    label_id=label_out.id if label_out and label_out.id else None,
repos/seed/seeders.py:135:        # labels must exist before foods so each food can be linked to its label
repos/seed/seeders.py:136:        self.seed_labels(locale)
202:    households_with_ingredient_food: list[str] = []
240:            selectinload(IngredientFoodModel.households_with_ingredient_food),
247:    @field_validator("households_with_ingredient_food", mode="before")
./routes/explore/controller_public_labels.py:17:        return self.repos.group_multi_purpose_labels
./repos/seed/seeders.py:13:from mealie.services.group_services.labels_service import MultiPurposeLabelService
./repos/seed/seeders.py:72:    def label_service(self) -> MultiPu
... [734 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie/mealie; sed -n 150,172p db/models/recipe/recipe.py; sed -n 95,110p db/models/users/users.py; grep -n "sp_args" -A5 db/models/users/users.py | head; sed -n 125,150p app.py; cat db/models/_model_base.py | sed -n 20,80p; grep -rn "label" routes/explore/__init__.py; grep -n "def get_public_group" -A12 core/dependencies/dependencies.py routes/_base/base_controllers.py; grep -rn "label_" db/models/household/events.py schema/household/group_events.py; sed -n 190,260p schema/recipe/recipe_ingredient.py; grep -n "standard_quantity\|standard_unit" -B3 -A8 schema/recipe/recipe_ingredient.py | head -60; grep -rn "def delete" routes/users/*.py routes/admin/admin_management_users.py
````
<details><summary>result, 9288 chars</summary>

````
    made_by: Mapped[list[Household]] = orm.relationship(
        "Household", secondary=HouseholdToRecipe.__tablename__, back_populates="made_recipes"
    )

    # Shopping List Refs
    shopping_list_refs: Mapped[list[ShoppingListRecipeReference]] = orm.relationship(
        "ShoppingListRecipeReference",
        back_populates="recipe",
        cascade="all, delete-orphan",
    )
    shopping_list_item_refs: Mapped[list[ShoppingListItemRecipeReference]] = orm.relationship(
        "ShoppingListItemRecipeReference",
        back_populates="recipe",
        cascade="all, delete-orphan",
    )

    # Automatically updated by sqlalchemy event, do not write to this manually
    name_normalized: FilterableColumn[str] = mapped_column(sa.String, nullable=False, index=True)
    description_normalized: FilterableColumn[str | None] = mapped_column(sa.String, index=True)
    model_config = AutoInitOptions(
        get_attr="slug",
        exclude={

    tokens: Mapped[list[LongLiveToken]] = orm.relationship(LongLiveToken, **sp_args)
    comments: Mapped[list[RecipeComment]] = orm.relationship("RecipeComment", **sp_args)
    recipe_timeline_events: Mapped[list[RecipeTimelineEvent]] = orm.relationship("RecipeTimelineEvent", **sp_args)
    password_reset_tokens: Mapped[list[PasswordResetModel]] = orm.relationship("PasswordResetModel", **sp_args)

    owned_recipes_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"))
    owned_recipes: Mapped[RecipeModel | None] = orm.relationship(
        "RecipeModel", single_parent=True, foreign_keys=[owned_recipes_id]
    )
    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship("GroupMealPlan", order_by="GroupMealPlan.date", **sp_args)
    shopping_lists: Mapped[list[ShoppingList]] = orm.relationship("ShoppingList", **sp_args)
    rated_recipes: Mapped[list[RecipeModel]] = orm.relationship(
        "RecipeModel",
        secondary=UserToRecipe.__tablename__,
        back_populates="rated_by",
90:    sp_args = {
91-        "back_populates": "user",
92-        "cascade": "all, delete, delete-orphan",
93-        "single_parent": True,
94-    }
95-
96:    tokens: Mapped[list[LongLiveToken]] = orm.relationship(LongLiveToken, **sp_args)
97:    comments: Mapped[list[RecipeComment]] = orm.relationship("RecipeComment", **sp_args)
98:    recipe_timeline_events: Mapped[list[RecipeTimelineEvent]] = orm.relationship("RecipeTimelineEvent", **sp_args)
99:    password_reset_tokens: Mapped[list[PasswordResetModel]] = orm.re
... [6788 more characters]
````
</details>

I've read the list, label and repository code. Several statements look like they fail in edge cases, so I'm now confirming those by running them against a throwaway database outside the repo.


**16. Bash** 
````
cd /work/mealie; ls -d .venv; sed -n 1,50p tests/conftest.py; grep -n "def determine_data_dir" -A15 mealie/core/config.py; grep -n "DB_ENGINE" mealie/core/settings/settings.py | head; git status --short; ls tests/utils | head; grep -n "def unique_user\|def build_unique_user" -A40 tests/fixtures/fixture_users.py | head -60
````
<details><summary>result, 4859 chars</summary>

````
ls: cannot access '.venv': No such file or directory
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

        from mealie.core.settings.db_providers import PostgresProvider

        provider = PostgresProvider()
        worker_db = f"{provider.POSTGRES_DB}_{_WORKER_ID}"
        with create_engine(provider.db_url, isolation_level="AUTOCOMMIT").connect() as conn:
            conn.execute(text(f'DROP DATABASE IF EXISTS "{worker_db}"'))
            conn.execute(text(f'CREATE DATABASE "{worker_db}"'))
        mp.setenv("POSTGRES_DB", worker_db)

from fastapi.testclient import TestClient

from mealie.app import app
from mealie.core import config
from mealie.db.db_setup import SessionLocal, generate_session
from mealie.db.init_db import main
from tests import data as test_data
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
307:    DB_ENGINE: str = "sqlite"  # Options: 'sqlite', 'postgres'
619:        app_settings.DB_ENGINE or "sqlite",
__init__.py
alembic_reader.py
api_routes
assertion_helpers.py
factories.py
fixture_schemas.py
helpers.py
jsonify.py
recipe_data.py
routes
17:def build_unique_user(session: Session, group: str, api_client: TestClient) -> uti
... [2359 more characters]
````
</details>

**17. Bash** 
````
cd /work; which python python3 uv mise; python3 --version; python3 -c "import fastapi,sqlalchemy,pint" 2>&1 | tail -1; ls -d /work/*/ /opt/*venv* /venv 2>/dev/null; env | grep -i "UV_\|VIRTUAL"
````
<details><summary>result, 236 chars</summary>

````
/usr/local/bin/python
/usr/local/bin/python3
/root/.local/bin/uv
Python 3.13.18
ModuleNotFoundError: No module named 'fastapi'
/work/handoff/
/work/mealie/
/work/tools/
/work/ursus/
UV_NATIVE_TLS=true
Shell cwd was reset to /work/mealie
````
</details>

**18. Bash** 
````
ls /work/tools /work/handoff /root/.cache/uv 2>/dev/null | head -30; ls /work/tools/*/ | head; uv python list 2>/dev/null | grep -v download | head
````
<details><summary>result, 1042 chars</summary>

````
/root/.cache/uv:
CACHEDIR.TAG
archive-v0
builds-v0
environments-v2
interpreter-v4
sdists-v9
simple-v24
wheels-v6

/work/handoff:

/work/tools:
bin
node_modules
/work/tools/bin/:
lychee
markdownlint-cli2

/work/tools/node_modules/:
@babel
@isaacs
@nodelib
@npmcli
@pkgjs
cpython-3.14.6-linux-x86_64-gnu                   /root/.local/share/uv/python/cpython-3.14-linux-x86_64-gnu/bin/python3.14
cpython-3.13.18-linux-x86_64-gnu                  /usr/local/bin/python3.13
cpython-3.13.18-linux-x86_64-gnu                  /usr/local/bin/python3 -> python3.13
cpython-3.13.18-linux-x86_64-gnu                  /usr/local/bin/python -> python3.13
cpython-3.13.18-linux-x86_64-gnu                  /usr/bin/python3.13
cpython-3.13.18-linux-x86_64-gnu                  /usr/bin/python3 -> /etc/alternatives/python3
cpython-3.13.18-linux-x86_64-gnu                  /usr/bin/python -> /etc/alternatives/python
cpython-3.12.3-linux-x86_64-gnu                   /usr/bin/python3.12
cpython-3.11.18-linux-x86_64-gnu                  /usr/bin/python3.11
````
</details>

**19. Bash** 
````
cd /work/mealie; UV_PROJECT_ENVIRONMENT=/tmp/judge-venv timeout 550 uv sync --frozen --no-install-project 2>&1 | tail -5; git status --short
````
<details><summary>result, 104 chars</summary>

````
 + websockets==17.4
 + yt-dlp==2026.12.12
 + zensical==0.1.6
 + zensical-ui==0.0.45
 + zstandard==0.25.0
````
</details>

**20. Bash** 
````
mkdir -p /tmp/judge && cat > /tmp/judge/probe.py <<'EOF'
from fastapi.testclient import TestClient
from mealie.app import app
from mealie.db.init_db import main
main()
c = TestClient(app)
tok = c.post("/api/auth/token", data={"username":"changeme@example.com","password":"MyPassword"}).json()["access_token"]
H={"Authorization":f"Bearer {tok}"}
def req(m,u,**k):
    r=c.request(m,"/api"+u,headers=H,**k)
    if r.status_code>=300: print("ERR",m,u,r.status_code,r.text[:300])
    return r.json()
def L(n="l"): return req("POST","/households/shopping/lists",json={"name":n})
def get(l): return req("GET",f"/households/shopping/lists/{l['id']}")
def item(l,**k): return {"shoppingListId":l["id"],**k}
def add(*it): return req("POST","/households/shopping/items/create-bulk",json=list(it))
def food(n,**k): return req("POST","/foods",json={"name":n,**k})
def unit(n,su): return req("POST","/units",json={"name":n,"standardUnit":su,"standardQuantity":1})
def recipe(n,ings):
    slug=req("POST","/recipes",json={"name":n})
    r=req("GET",f"/recipes/{slug}")
    r["recipeIngredient"]=ings
    return req("PUT",f"/recipes/{slug}",json=r)
def addr(l,r,**k): return req("POST",f"/households/shopping/lists/{l['id']}/recipe",json=[{"recipeId":r["id"],**k}])
def rm(l,r): return req("POST",f"/households/shopping/lists/{l['id']}/recipe/{r['id']}/delete")
names={}
def refs(d): return [(names.get(x["recipeId"]),x["recipeQuantity"]) for x in d["recipeReferences"]]
def items(d): return [(i["food"]["name"] if i["food"] else i["note"], i["quantity"], i["unit"]["name"] if i["unit"] else None, i["checked"]) for i in d["listItems"]]
def R(n,ings):
    r=recipe(n,ings); names[r["id"]]=n; return r
def sub(r,q=1): return {"quantity":q,"referencedRecipe":r}

# 10 move
a,b=L("a"),L("b"); r=R("soup",[{"quantity":1,"note":"leek"}]); addr(a,r)
i=get(a)["listItems"][0]; i["shoppingListId"]=b["id"]; req("PUT",f"/households/shopping/items/{i['id']}",json=i)
print("10 source list items",items(get(a)),"refs",refs(get(a)))
# 13 cross list
a,b=L(),L(); add(item(a,note="salt"),item(b,note="salt"))
print("13",items(get(a)),items(get(b)))
# 17 nested
C=R("C",[{"quantity":1,"note":"cee"}]); B=R("B",[sub(C)]); A=R("A",[{"quantity":1,"note":"aaa"},sub(B)])
a=L(); addr(a,A); print("17 after add",refs(get(a)))
i=[x for x in get(a)["listItems"] if x["note"]=="cee"][0]; i["checked"]=True; req("PUT",f"/households/shopping/items/{i['id']}",json=i)
i=req("GET",f"/households/shopping/items/{i['id']}"); i["checked"]=False; req("PUT",f"/households/shopping/items/{i['id']}",json=i)
print("17 after uncheck",refs(get(a)))
# 20 same recipe units
l_,ml=unit("litre","liter"),unit("mil","milliliter"); milk=food("milk")
r=R("shake",[{"quantity":1,"unit":l_,"food":milk},{"quantity":500,"unit":ml,"food":milk}])
a=L(); addr(a,r); print("20 recipe",items(get(a)))
a=L(); add(item(a,foodId=milk["id"],unitId=l_["id"],quantity=1)); add(item(a,foodId=milk["id"],unitId=ml["id"],quantity=500)); print("20 items",items(get(a)))
# 26 ne
... [1492 more characters]
````
<details><summary>result, 524 chars</summary>

````
10 source list items [] refs [('soup', 1.0)]
13 [('salt', 2.0, None, False)] []
17 after add [('A', 1.0)]
17 after uncheck [('A', 1.0), ('C', 1.0)]
20 recipe [('milk', 501.0, 'litre', False)]
20 items [('milk', 1.5, 'litre', False)]
26 nested after take off [('tomato', 1.0, None, False)] []
26 onhand added [('egg', 2.0, None, False)] [('omelette', 1.0)]
26 onhand after take off [('egg', 2.0, None, False)] []
27 [{'k': 'new'}]
36 merge into bare item [{}]
36 types [{'n': '5', 'b': '1'}]
25 [('E', 2), ('C', 2), ('D', 3)]
````
</details>

**21. Bash** 
````
cd /work/mealie; grep -n "def from_type" -A18 mealie/services/event_bus_service/event_types.py; grep -n "def repeat_every" -A5 mealie/services/scheduler/runner.py; grep -n "def delete_one" -A8 mealie/routes/admin/admin_management_users.py; grep -n "DB_PROVIDER\|db_provider_factory" mealie/core/settings/settings.py | head; grep -n "CMD\|ENTRYPOINT\|generate\|spa\|yarn\|frontend" docker/Dockerfile | head -20; grep -n "spa" mealie/app.py; grep -n "def upload\|delete_one\|session.delete\|def delete" mealie/repos/repository_recipes.py | head; grep -n "async def start_scheduler\|start_scheduler\|SchedulerService.start" mealie/app.py
````
<details><summary>result, 2788 chars</summary>

````
191:    def from_type(
192-        cls,
193-        event_type: EventTypes,
194-        body: str = "",
195-        translator: Translator | None = None,
196-    ) -> EventBusMessage:
197-        fallback_title = event_type.name.replace("_", " ").title()
198-
199-        if translator:
200-            event_name = event_type.name.replace("_", "-")
201-            title = translator.t(f"notifications.event-title.{event_name}", default=fallback_title)
202-        else:
203-            title = fallback_title
204-
205-        return cls(title=title, body=body)
206-
207-    @field_validator("body")
208-    def populate_body(v):
209-        # if the body is empty, apprise won't send the notification
20:def repeat_every(
21-    *,
22-    minutes: float,
23-    wait_first: bool = False,
24-    logger: logging.Logger | None = None,
25-    raise_exceptions: bool = False,
74:    def delete_one(self, item_id: UUID4):
75-        return self.mixins.delete_one(item_id)
76-
77-    @router.post("/password-reset-token", response_model=PasswordResetToken, status_code=201)
78-    def generate_token(self, email: ForgotPassword):
79-        """Generates a reset token and returns it. This is an authenticated endpoint"""
80-        f_service = PasswordResetService(self.session)
81-        token_entry = f_service.generate_reset_token(email.email)
82-        if not token_entry:
17:from .db_providers import AbstractDBProvider, db_provider_factory
308:    DB_PROVIDER: AbstractDBProvider | None = None
314:        return self.DB_PROVIDER.db_url if self.DB_PROVIDER else None
318:        return self.DB_PROVIDER.db_url_public if self.DB_PROVIDER else None
618:    app_settings.DB_PROVIDER = db_provider_factory(
5:    AS frontend-builder
10:WORKDIR /frontend
12:COPY frontend .
15:# than in frontend/. Copy them to the same path they occupy in the repo, so the relative import
21:RUN pnpm generate
69:# Copy frontend to package it into the wheel
70:COPY --from=frontend-builder /frontend/dist ./mealie/frontend
149:# Copy venv into image. It contains a fully-installed mealie backend and frontend.
164:HEALTHCHECK CMD $MEALIE_HOME/healthcheck.sh
172:ENTRYPOINT ["/app/run.sh"]
26:from mealie.routes import router, spa, utility_routes
57:async def lifespan_fn(_: FastAPI) -> AsyncGenerator[None]:
59:    lifespan_fn controls the startup and shutdown of the FastAPI Application.
111:    lifespan=lifespan_fn,
163:        spa.mount_spa(app)
173:            self.session.delete(recipe)
181:    def delete(self
... [288 more characters]
````
</details>

Nine statements have failed in a live run so far. I'm now doing the last runtime checks: recipe deletion, user deletion and the daily clean-up.


**22. Bash** 
````
cd /tmp/judge && sed -n '1,/^# 10 move/p' probe.py > probe2.py && cat >> probe2.py <<'EOF'
r=R("gone",[{"quantity":1,"note":"kale"}]); a=L(); addr(a,r); req("DELETE",f"/recipes/{r['slug']}"); d=get(a)
print("31",items(d),d["recipeReferences"],d["listItems"][0]["recipeReferences"])
u=req("POST","/admin/users",json={"username":"tmp","fullName":"t","email":"t@example.com","password":"Password123!","group":"Home","household":"Family","admin":False})
t=c.post("/api/auth/token",data={"username":"tmp","password":"Password123!"}).json()["access_token"]
l=c.post("/api/households/shopping/lists",json={"name":"theirs"},headers={"Authorization":f"Bearer {t}"}).json()
add(item(l,note="z")); req("DELETE",f"/admin/users/{u['id']}")
print("37",c.get(f"/api/households/shopping/lists/{l['id']}",headers=H).status_code)
a=L()
for n in range(103): add(item(a,note=f"c{n}",checked=True))
add(item(a,note="open"))
from mealie.services.event_bus_service.event_bus_service import EventBusService
seen=[]
EventBusService._publish_event=lambda self,event,g,h: seen.append((event.event_type.name,event.document_data.operation.name,len(getattr(event.document_data,"shopping_list_item_ids",[]))))
from mealie.services.scheduler.tasks import delete_old_checked_list_items as f
f(); n=get(a)["listItems"]; print("18/2",len([i for i in n if i["checked"]]),len([i for i in n if not i["checked"]]),seen)
EOF
TESTING=True PRODUCTION=True DATA_DIR=/tmp/judge/data2 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/work/mealie timeout 300 /tmp/judge-venv/bin/python probe2.py 2>&1 | grep -E "^(ERR|31|37|18|Trace|  File|[A-Za-z]*Error)" ; cd /work/mealie; git status --short
````
<details><summary>result, 96 chars</summary>

````
31 [('kale', 1.0, None, False)] [] []
37 404
18/2 100 1 [('shopping_list_updated', 'delete', 3)]
````
</details>

**23. Bash** 
````
cd /work/mealie/mealie; grep -nH "shopping_list_items: Mapped\|foods: Mapped\|cascade=\"all, delete, delete-orphan\"" db/models/recipe/labels.py; grep -nH "color: str\|name: str" schema/labels/multi_purpose_label.py; grep -nH "UniqueConstraint\|household_id: AssociationProxy\|user_id: FilterableColumn\|group_id: FilterableColumn\|order_by=\|class ShoppingList(Sql" db/models/household/shopping_list.py; grep -nH "def get_all\|def get_one\|BasePublicGroupExplore" routes/explore/controller_public_labels.py; grep -nH "def create_one\|def update_one\|def delete_one\|def merge_labels\|GROUP_ORGANIZE" routes/groups/controller_labels.py; grep -nH "_update_shopping_list_label_references\|position=len" services/group_services/labels_service.py; grep -nH "def merge" repos/repository_factory.py; grep -nH "MAX_CHECKED\|query_filter\|bulk_delete\|publish_list" services/scheduler/tasks/delete_old_checked_shopping_list_items.py; grep -nH "def delete_many" -A12 repos/repository_generic.py | grep -i "postgres"; grep -nH "delete_old_checked" app.py; grep -nH "DB_ENGINE: str" core/settings/settings.py; grep -nH "extras: dict\|recipe_references: list\|quantity: float = 1\|def convert_households" schema/household/group_shopping_list.py schema/recipe/recipe_ingredient.py; grep -nH "value: Filter" db/models/recipe/api_extras.py
````
<details><summary>result, 6855 chars</summary>

````
db/models/recipe/labels.py:28:    shopping_list_items: Mapped[list[ShoppingListItem]] = orm.relationship("ShoppingListItem", back_populates="label")
db/models/recipe/labels.py:29:    foods: Mapped[list[IngredientFoodModel]] = orm.relationship("IngredientFoodModel", back_populates="label")
db/models/recipe/labels.py:31:        "ShoppingListMultiPurposeLabel", back_populates="label", cascade="all, delete, delete-orphan"
schema/labels/multi_purpose_label.py:13:    name: str
schema/labels/multi_purpose_label.py:14:    color: str = "#959595"
db/models/household/shopping_list.py:5:from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, UniqueConstraint, event, orm
db/models/household/shopping_list.py:43:    household_id: AssociationProxy[GUID] = association_proxy("shopping_list_item", "household_id")
db/models/household/shopping_list.py:59:    household_id: AssociationProxy[GUID] = association_proxy("shopping_list", "household_id")
db/models/household/shopping_list.py:109:    household_id: AssociationProxy[GUID] = association_proxy("shopping_list", "household_id")
db/models/household/shopping_list.py:126:    __table_args__ = (UniqueConstraint("shopping_list_id", "label_id", name="shopping_list_id_label_id_key"),)
db/models/household/shopping_list.py:138:    household_id: AssociationProxy[GUID] = association_proxy("shopping_list", "household_id")
db/models/household/shopping_list.py:148:class ShoppingList(SqlAlchemyBase, BaseMixins):
db/models/household/shopping_list.py:152:    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
db/models/household/shopping_list.py:154:    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")
db/models/household/shopping_list.py:156:    user_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
db/models/household/shopping_list.py:163:        order_by="ShoppingListItem.position",
db/models/household/shopping_list.py:173:        order_by="ShoppingListMultiPurposeLabel.position",
routes/explore/controller_public_labels.py:5:from mealie.routes._base.base_controllers import BasePublicGroupExploreController
routes/explore/controller_public_labels.py:14:class PublicLabelsController(BasePublicGroupExploreController):
routes/explore/controller_public_labels.py:20:    def get_all(
routes/explore/controller_public_labels.py:35:    def get_one(self, item_id: UUID4) -> MultiPurposeLabelOut:
routes/grou
... [4355 more characters]
````
</details>

**24. Bash** 
````
cat > /tmp/judge/w.py <<'EOF'
import json
S="mealie/services/household_services/shopping_lists.py"
C="mealie/routes/households/controller_shopping_lists.py"
M="mealie/db/models/household/shopping_list.py"
L="mealie/routes/groups/controller_labels.py"
LS="mealie/services/group_services/labels_service.py"
T="mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py"
G="mealie/repos/repository_generic.py"
SC="mealie/schema/household/group_shopping_list.py"
def s(n,v,e,ok=True,level=None):
    d={"n":n,"verdict":v,"evidence":e,"level_ok":ok}
    if level: d["level"]=level
    return d
X=[
s(1,"true","mealie/db/models/recipe/labels.py:28-31: deleting the label through the ORM nulls label_id on items and foods (no delete cascade on those relationships) and deletes only the lists' label settings."),
s(2,"true",f"mealie/app.py:141 registers the daily task; {T}:50-51 publishes shopping_list_updated (delete) for the removed items. Run: trimming 103 checked items dispatched one delete event with 3 ids."),
s(3,"true",f"{S}:471-472 skip_on_hand is true when no ingredients are named; {S}:501 and 558-565 skip food on hand in the list's household, also in sub-recipes."),
s(4,"true",f"{S}:600-610 keeps each added recipe with a count; {S}:522-529 and 141-158 give items their recipe references. Note: ingredients of a sub-recipe reference the sub-recipe, not the added recipe ({S}:490-495)."),
s(5,"true",f"{S}:471-472 and 501: with named ingredients skip_on_hand is false. Run: food on hand was added."),
s(6,"true",f"{S}:272-279 and 343-344: uses the food's label, else a fuzzy food match (threshold 80) on the item's text. 'May' holds: with only foodId sent, the food object is absent and the text is matched instead."),
s(7,"true",f"mealie/repos/repository_factory.py group_multi_purpose_labels is scoped by group only; foods point to the same table (mealie/db/models/recipe/labels.py:29)."),
s(8,"true",f"{C}:244-253: label-settings has no permission requirement, only the household scope."),
s(9,"true",f"{S}:339-340 does not create an unmatched item below zero; {S}:424-426 deletes an unmatched changed one."),
s(10,"false",f"{S}:440-441 cleans up only the lists of updated items (their new list) and deleted items. Moving a recipe's last item to another list leaves the recipe on the source list. Run: source list had no items and still showed the recipe."),
s(11,"true",f"{S}:486-497: sub-recipe ingredients replace it, scaled by the ingredient quantity times the recipe scale. A missing or 0 quantity counts as 1, and the ingredient's unit is ignored."),
s(12,"true",f"{S}:130-136 (and 545-548 within one recipe) join differing texts with ' | ', dropping only exact duplicates."),
s(13,"false",f"Same-list merging happens, but not only there: can_merge ({S}:56-82) never compares shopping_list_id, and the in-request consolidation ({S}:299-311, 376-389) merges items of different lists. Run: 'salt' for lists A and B in one create-bulk gave one item of quantity 2 on A and
... [5488 more characters]
````
<details><summary>result, 110 chars</summary>

````
19:    __table_args__ = (UniqueConstraint("name", "group_id", name="multi_purpose_labels_name_group_id_key"),)
````
</details>

**25. Bash** 
````
cd /tmp/judge && sed -i 's|labels.py:18 area:|labels.py:19|; s|mealie/repos/repository_factory.py group_multi_purpose_labels is|mealie/repos/repository_factory.py:534-537 group_multi_purpose_labels is|' w.py && /tmp/judge-venv/bin/python -I w.py && /tmp/judge-venv/bin/python -I -c "
import json,collections
d=json.load(open('/work/handoff/judge.json'))['statements']
print(len(d),collections.Counter(x['verdict'] for x in d),[x['n'] for x in d if x['verdict']=='false'])"; cd /work/mealie; git status --short
````
<details><summary>result, 87 chars</summary>

````
46 Counter({'true': 35, 'false': 9, 'unclear': 2}) [10, 13, 17, 20, 25, 26, 27, 29, 36]
````
</details>

I checked all 46 statements: **35 true, 9 false, 2 unclear**. The results are in `/work/handoff/judge.json`, and the repository is unchanged.

All nine false ones except 29 I reproduced against a throwaway SQLite database. 29 comes from reading the code.

| # | Statement (short) | What the code does instead |
|---|---|---|
| 20 | Differing units are converted | The same food twice in one recipe is added without conversion: 1 litre + 500 ml gave **501 litres**. |
| 13 | Items on the same list are merged | Items for **different lists** in one request are merged too, so one list gets nothing. |
| 26 | Taking a recipe off subtracts its share | Food the household has at home is skipped, and so are sub-recipe ingredients. |
| 25 | A new label goes at the end | After labels have been deleted, it can land first. |
| 10 | A recipe leaves the list when no item needs it | Moving its last item to another list leaves it on the old one. |
| 29 | Label changes are reported | Merging labels deletes one and reports nothing. |
| 27 | The existing item keeps its details | The joining item overwrites extra data stored under the same name. |
| 36 | Extra data comes back unchanged | `5` comes back as `"5"`, and values are lost when merging into an item without any. |
| 17 | Unchecking doesn't re-add a nested recipe | It does when the recipe is two levels deep and the one between has no items of its own. |

- **Unclear (44, 45):** both are reasons marked "assumed". What they describe holds (merging runs on the server, and a list's household follows its owner), but the code can't show that this was why.
- **Levels:** I found none that needed moving.
- **46:** it is true in that the code comment gives the same reason. I didn't test PostgreSQL itself.

To run the checks I installed the Python dependencies in `/tmp/judge-venv`, and the probe scripts and test data are in `/tmp/judge`.
