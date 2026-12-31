# 0-2 / judge


**1. Bash** 
````
cd /work/mealie; cat docs/spec/README.md; ls -R docs/spec; cat docs/spec/product/shopping-lists/*.md docs/spec/technical/shopping-lists.md docs/spec/technical/general.md
````
<details><summary>result, 12726 chars</summary>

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
... [10226 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/mealie; ls -R services/household_services; cat services/household_services/shopping_lists.py; cat routes/households/controller_shopping_lists.py
````
<details><summary>result, 2178 chars</summary>

````
<persisted-output>
Output too large (42.5KB). Full output saved to: /root/.claude/projects/-work-mealie/41c5f6b8-f202-4f99-a53d-360b0dc76ad3/tool-results/bbbnq3kgh.txt

Preview (start and end):
services/household_services:
__init__.py
household_service.py
mealplan_ical_service.py
shopping_lists.py
from collections.abc import Iterable
from typing import cast

from pydantic import UUID4
from sqlalchemy import select

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models.recipe.ingredient import RecipeIngredientModel
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
[… 40.6KB omitted …]
        )

        return updated_list

    @router.post("/{item_id}/recipe", response_model=ShoppingListOut)
    def add_recipe_ingredients_to_list(self, item_id: UUID4, data: list[ShoppingListAddRecipeParamsBulk]):
        shopping_list, items = self.service.add_recipe_ingredients_to_list(item_id, data)

        publish_list_item_events(self.publish_event, items)
        return shopping_list

    @router.post("/{item_id}/recipe/{recipe_id}", response_model=ShoppingListOut, deprecated=True)
    def add_single_recipe_ingredients_to_list(
        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListAddRecipeParams | None = None
    ):
        # Compatibility function for old API
        # TODO: remove this function in the future

        data = data or ShoppingListAddRecipeParams(recipe_increment_quantity=1)
        bulk_data = [data.cast(ShoppingListAddRecipeParamsBulk, recipe_id=recipe_id)]
        return self.add_recipe_ingredients_to_list(item_id, bulk_data)

    @router.post("/{item_id}/recipe/{recipe_id}/delete", response_model=ShoppingListOut)
    def remove_recipe_ingredients_from_list(
        self, item_id: UUID4, recipe_id: UUID4, data: ShoppingListRemoveRecipeParams | None = None
    ):
        shopping_list, items = self.service.remove_recipe_ingredients_from_list(
            item_id, recipe_id, data.recipe_decrement_quantity if data else 1
        )

        publish_list_item_events(self.publish_event, items)
        return shopping_list
</persisted-output>
````
</details>

**3. Read** 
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

**4. Read** 
````
{
 "file_path": "/work/mealie/mealie/routes/households/controller_shopping_lists.py"
}
````
<details><summary>result, 13601 chars</summary>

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
56	                # since these are all the same shopping list, they share a group_id and household_id
57	                group_id=items[0].group_id,
58	                household_id=items[0].household_id,
59	            )
60	
6
... [11101 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/mealie; cat schema/household/group_shopping_list.py db/models/household/shopping_list.py; grep -rniE "shopping_?list|ShoppingList" --include=*.py . | grep -vE "^./(alembic|schema/household/group_shopping|db/models/household/shopping_list|services/household_services/shopping_lists|routes/households/controller_shopping)" | grep -v __init__
````
<details><summary>result, 2193 chars</summary>

````
<persisted-output>
Output too large (32.9KB). Full output saved to: /root/.claude/projects/-work-mealie/41c5f6b8-f202-4f99-a53d-360b0dc76ad3/tool-results/b47t4onj3.txt

Preview (start and end):
from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import UUID4, ConfigDict, field_validator, model_validator
from sqlalchemy.orm import joinedload, selectinload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.household import (
    ShoppingList,
    ShoppingListItem,
    ShoppingListMultiPurposeLabel,
    ShoppingListRecipeReference,
)
from mealie.db.models.users.users import User
[… 31KB omitted …]
./services/event_bus_service/event_types.py:48:    shopping_list_created = auto()
./services/event_bus_service/event_types.py:49:    shopping_list_updated = auto()
./services/event_bus_service/event_types.py:50:    shopping_list_deleted = auto()
./services/event_bus_service/event_types.py:77:    shopping_list = "shopping_list"
./services/event_bus_service/event_types.py:78:    shopping_list_item = "shopping_list_item"
./services/event_bus_service/event_types.py:137:class EventShoppingListData(EventDocumentDataBase):
./services/event_bus_service/event_types.py:138:    document_type: EventDocumentType = EventDocumentType.shopping_list
./services/event_bus_service/event_types.py:139:    shopping_list_id: UUID4
./services/event_bus_service/event_types.py:142:class EventShoppingListItemData(EventDocumentDataBase):
./services/event_bus_service/event_types.py:143:    document_type: EventDocumentType = EventDocumentType.shopping_list_item
./services/event_bus_service/event_types.py:144:    shopping_list_id: UUID4
./services/event_bus_service/event_types.py:145:    shopping_list_item_id: UUID4
./services/event_bus_service/event_types.py:148:class EventShoppingListItemBulkData(EventDocumentDataBase):
./services/event_bus_service/event_types.py:149:    document_type: EventDocumentType = EventDocumentType.shopping_list_item
./services/event_bus_service/event_types.py:150:    shopping_list_id: UUID4
./services/event_bus_service/event_types.py:151:    shopping_list_item_ids: list[UUID4]
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/mealie/schema/household/group_shopping_list.py"
}
````
<details><summary>result, 9508 chars</summary>

````
1	from __future__ import annotations
2	
3	from datetime import datetime
4	from uuid import UUID
5	
6	from pydantic import UUID4, ConfigDict, field_validator, model_validator
7	from sqlalchemy.orm import joinedload, selectinload
8	from sqlalchemy.orm.interfaces import LoaderOption
9	
10	from mealie.db.models.household import (
11	    ShoppingList,
12	    ShoppingListItem,
13	    ShoppingListMultiPurposeLabel,
14	    ShoppingListRecipeReference,
15	)
16	from mealie.db.models.users.users import User
17	from mealie.schema._mealie import MealieModel
18	from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
19	from mealie.schema._mealie.types import NoneFloat
20	from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelSummary
21	from mealie.schema.recipe.recipe import RecipeSummary
22	from mealie.schema.recipe.recipe_ingredient import (
23	    IngredientFoodOut,
24	    IngredientUnitOut,
25	    RecipeIngredient,
26	    RecipeIngredientBase,
27	)
28	from mealie.schema.response.pagination import PaginationBase
29	
30	
31	class ShoppingListItemRecipeRefCreate(MealieModel):
32	    recipe_id: UUID4
33	    recipe_quantity: float = 0
34	    """the quantity of this item in a single recipe (scale == 1)"""
35	
36	    recipe_scale: NoneFloat = 1
37	    """the number of times this recipe has been added"""
38	
39	    recipe_note: str | None = None
40	    """the original note from the recipe"""
41	
42	    @field_validator("recipe_quantity", mode="before")
43	    @classmethod
44	    def default_none_to_zero(cls, v):
45	        return 0 if v is None else v
46	
47	
48	class ShoppingListItemRecipeRefUpdate(ShoppingListItemRecipeRefCreate):
49	    id: UUID4
50	    shopping_list_item_id: UUID4
51	
52	
53	class ShoppingListItemRecipeRefOut(ShoppingListItemRecipeRefUpdate, MealieOutModel):
54	    model_config = ConfigDict(from_attributes=True)
55	
56	
57	class ShoppingListItemBase(RecipeIngredientBase):
58	    shopping_list_id: UUID4
59	    checked: bool = False
60	    position: int = 0
61	
62	    quantity: float = 1
63	
64	    food_id: UUID4 | None = None
65	    label_id: UUID4 | None = None
66	    unit_id: UUID4 | None = None
67	
68	    extras: dict | None = {}
69	
70	    @field_validator("extras", mode="before")
71	    def convert_extras_to_dict(cls, v):
72	        if isinstance(v, dict):
73	            return v
74	
75	        return {x.key_name: x.value for x in v} if v else {}
76	
77	
78	class ShoppingListItemCreate(ShoppingListItemBase):
79	 
... [7008 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/mealie/db/models/household/shopping_list.py"
}
````
<details><summary>result, 11232 chars</summary>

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
48	
49	
50	class ShoppingListItem(SqlAlchemyBase, BaseMixins):
51	    __tablename__ = "shopping_list_items"
52	
53	    # Id's
54	    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True
... [8732 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/mealie; grep -rniE "shopping_?list|ShoppingList" --include=*.py . | grep -vE "^./(alembic|schema/household/group_shopping|db/models/household/shopping_list|services/household_services/shopping_lists|routes/households/controller_shopping|services/event_bus_service/event_types)" | grep -v __init__
````
<details><summary>result, 13318 chars</summary>

````
./schema/recipe/recipe_ingredient.py:460:    # kept off RecipeIngredientBase: its only other subclass is ShoppingListItemBase, which has
./schema/analytics/analytics.py:18:    shopping_lists: int
./schema/household/group_events.py:37:    shopping_list_created: bool = False
./schema/household/group_events.py:38:    shopping_list_updated: bool = False
./schema/household/group_events.py:39:    shopping_list_deleted: bool = False
./db/models/recipe/api_extras.py:53:class ShoppingListExtras(ExtrasGeneric, SqlAlchemyBase):
./db/models/recipe/api_extras.py:54:    __tablename__ = "shopping_list_extras"
./db/models/recipe/api_extras.py:55:    shopping_list_id: FilterableColumn[GUID | None] = mapped_column(
./db/models/recipe/api_extras.py:56:        GUID, sa.ForeignKey("shopping_lists.id"), index=True
./db/models/recipe/api_extras.py:60:class ShoppingListItemExtras(ExtrasGeneric, SqlAlchemyBase):
./db/models/recipe/api_extras.py:61:    __tablename__ = "shopping_list_item_extras"
./db/models/recipe/api_extras.py:62:    shopping_list_item_id: FilterableColumn[GUID | None] = mapped_column(
./db/models/recipe/api_extras.py:63:        GUID, sa.ForeignKey("shopping_list_items.id"), index=True
./db/models/recipe/labels.py:13:    from ..household.shopping_list import ShoppingListItem, ShoppingListMultiPurposeLabel
./db/models/recipe/labels.py:28:    shopping_list_items: Mapped[list[ShoppingListItem]] = orm.relationship("ShoppingListItem", back_populates="label")
./db/models/recipe/labels.py:30:    shopping_lists_label_settings: Mapped[list[ShoppingListMultiPurposeLabel]] = orm.relationship(
./db/models/recipe/labels.py:31:        "ShoppingListMultiPurposeLabel", back_populates="label", cascade="all, delete, delete-orphan"
./db/models/recipe/recipe.py:36:    from ..household import Household, ShoppingListItemRecipeReference, ShoppingListRecipeReference
./db/models/recipe/recipe.py:156:    shopping_list_refs: Mapped[list[ShoppingListRecipeReference]] = orm.relationship(
./db/models/recipe/recipe.py:157:        "ShoppingListRecipeReference",
./db/models/recipe/recipe.py:161:    shopping_list_item_refs: Mapped[list[ShoppingListItemRecipeReference]] = orm.relationship(
./db/models/recipe/recipe.py:162:        "ShoppingListItemRecipeReference",
./db/models/group/group.py:25:    from ..household.shopping_list import ShoppingList
./db/models/group/group.py:85:    shopping_lists: Mapped[list[ShoppingList]] = orm.relationship("ShoppingList", **common_args)
./db/models/group/group.py
... [10818 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/mealie; cat repos/repository_shopping_list.py; cat routes/_base/base_controllers.py; cat repos/repository_generic.py | sed -n 1,420p
````
<details><summary>result, 22589 chars</summary>

````
from pydantic import UUID4

from mealie.db.models.household.shopping_list import ShoppingList
from mealie.schema.household.group_shopping_list import ShoppingListOut, ShoppingListUpdate

from .repository_generic import HouseholdRepositoryGeneric


class RepositoryShoppingList(HouseholdRepositoryGeneric[ShoppingListOut, ShoppingList]):
    def update(self, item_id: UUID4, data: ShoppingListUpdate | dict) -> ShoppingListOut:  # type: ignore[override]
        return super().update(item_id, data)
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
            self._logg
... [20089 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/mealie; sed -n 420,560p repos/repository_generic.py; echo ----; cat services/scheduler/tasks/delete_old_checked_shopping_list_items.py; grep -n "old_checked" -r app.py services/scheduler; echo ----; cat services/group_services/labels_service.py; sed -n 195,260p repos/repository_factory.py; sed -n 470,540p repos/repository_factory.py; grep -rn "labels_service\|LabelService\|group_multi_purpose_labels\.\(create\|create_many\)\|\.merge(" --include=*.py . 
````
<details><summary>result, 18239 chars</summary>

````
        # interpret -1 as "last page"
        if pagination.page == -1:
            pagination.page = total_pages

        # failsafe for user input error
        if pagination.page < 1:
            pagination.page = 1

        offset = (pagination.page - 1) * pagination.per_page
        # A query that is already ordered (e.g. by search relevance) keeps random as a tiebreaker only,
        # so it has to go through the full ORDER BY.
        if pagination.order_by == "random" and not query._order_by_clauses:
            return self._select_random_page(query, pagination.pagination_seed, offset, limit), count, total_pages

        query = self.add_order_by_to_query(query, pagination)

        if limit is not None:
            # Databases can return tied rows in a different order for each page. The primary key makes the order unique.
            query = query.order_by(*primary_key).limit(limit)

        return query.offset(offset), count, total_pages

    def _shuffled_ids(self, query: Select, seed: str | None) -> list:
        """
        All ids the query matches, in a random order that is stable for a given seed.

        Shuffled outside of the database, since not all databases can seed their random function.
        """
        ids = self.session.execute(query.with_only_columns(self.model.id)).scalars().all()
        positions = list(range(len(ids)))
        random.Random(seed).shuffle(positions)

        shuffled = list(ids)
        for id_, position in zip(ids, positions, strict=True):
            shuffled[position] = id_
        return shuffled

    def _select_random_page(self, query: Select, seed: str | None, offset: int, limit: int | None) -> Select:
        """
        Selects one page of a random order by picking the page's ids up front, rather than making the
        database sort every matching row by a CASE with one branch per row.
        """
        page_ids = self._shuffled_ids(query, seed)[offset : None if limit is None else offset + limit]
        query = query.filter(self.model.id.in_(page_ids))
        if not page_ids:
            return query

        return query.order_by(case({id_: i for i, id_ in enumerate(page_ids)}, value=self.model.id))

    def add_order_attr_to_query(
        self,
        query: Select,
        order_attr: ColumnElement,
        order_dir: OrderDirection,
        order_by_null: OrderByNullPosition | None,
    ) -> Select:
        if order_dir is OrderDirection.asc:
            order_attr = order_attr.asc()
   
... [15739 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/mealie; sed -n 130,175p repos/repository_foods.py; sed -n 120,150p repos/repository_units.py; cat db/models/_model_base.py; cat db/models/_model_utils/auto_init.py; grep -n "HouseholdRepositoryGeneric" -A45 repos/repository_generic.py | sed -n 1,80p; cat routes/_base/mixins.py
````
<details><summary>result, 18804 chars</summary>

````
            )

    def merge(self, from_food: UUID4, to_food: UUID4) -> IngredientFoodOut | None:
        from_model = self._get_food(from_food)
        to_model = self._get_food(to_food)

        to_model.ingredients += from_model.ingredients
        self._merge_substitutions(from_model, to_model)
        self._merge_recipe_substitutions(from_food, to_food)

        # Shopping list items reference the food directly rather than through the ingredients
        # relationship, so they have to be repointed explicitly. Without this the delete below
        # either violates a foreign key constraint or leaves the item pointing at a missing food.
        self.session.execute(
            update(ShoppingListItem).where(ShoppingListItem.food_id == from_food).values(food_id=to_food)
        )

        try:
            self.session.delete(from_model)
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            raise e

        return self.get_one(to_food)
    def create_many(self, data: Iterable[BaseModel | dict]) -> list[IngredientUnitOut]:
        data = [self._add_standardized_unit(i) for i in data]
        return super().create_many(data)

    def merge(self, from_unit: UUID4, to_unit: UUID4) -> IngredientUnitOut | None:
        from_model = self._get_unit(from_unit)
        to_model = self._get_unit(to_unit)

        to_model.ingredients += from_model.ingredients

        # Shopping list items reference the unit directly rather than through the ingredients
        # relationship, so they have to be repointed explicitly. Without this the delete below
        # either violates a foreign key constraint or leaves the item pointing at a missing unit.
        self.session.execute(
            update(ShoppingListItem).where(ShoppingListItem.unit_id == from_unit).values(unit_id=to_unit)
        )

        try:
            self.session.delete(from_model)
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            raise e

        return self.get_one(to_unit)
import string
from datetime import datetime

from sqlalchemy import Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, declared_attr, mapped_column, synonym
from text_unidecode import unidecode

from ._filterable_column import FilterableColumn
from ._model_utils.datetime import NaiveDateTime, get_utc_now

# Punctuation characters replaced with spaces during text normalization.
# Mirrors SearchFilter in q
... [16304 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/mealie; sed -n 150,175p db/models/recipe/recipe.py; grep -rn "households_with_ingredient_food" --include=*.py . | grep -v alembic; grep -n "referenced_recipe\b\|referenced_recipe:\|class RecipeIngredient\b" -B3 -A8 schema/recipe/recipe_ingredient.py | head -90; grep -n "find_food_match" -A30 services/parser_services/_base.py; grep -n "def merge_quantity_and_unit" -B3 -A45 services/parser_services/parser_utils/*.py
````
<details><summary>result, 10412 chars</summary>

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
            "assets",
            "notes",
            "nutrition",
./schema/recipe/recipe_ingredient.py:202:    households_with_ingredient_food: list[str] = []
./schema/recipe/recipe_ingredient.py:240:            selectinload(IngredientFoodModel.households_with_ingredient_food),
./schema/recipe/recipe_ingredient.py:247:    @field_validator("households_with_ingredient_food", mode="before")
./db/models/recipe/ingredient.py:218:    households_with_ingredient_food: Mapped[list[Household]] = orm.relationship(
./db/models/recipe/ingredient.py:268:            "households_with_ingredient_food",
./db/models/recipe/ingredient.py:320:        households_with_ingredient_food: list[str] | None = None,
./db/models/recipe/ingredient.py:331:        if not households_with_ingredient_food:
./db/models/recipe/ingredient.py:332:            self.households_with_ingredient_food = []
./db/models/recipe/ingredient.py:334:            self.households_with_ingredient_food = (
./db/models/recipe/ingredient.py:336:                .filter(Household.group_id == group_id, Household.slug.in_(households_with_ingredient_food))
./db/models/household/household.py:74:        back_populates="households_with_ingredient_food",
./services/household_services/shopping_lists.py:565:        return household.slug in food.households_with_ingredient_food
318-    quantity: NoneFloat = 0
319-    unit: IngredientUnitOut | IngredientUnitCreate | None = None
320-    food: IngredientFoodOut | IngredientFoodCreate | None = None
321:    referenced_recipe: RecipeDraft | None = N
... [7912 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/mealie; cat routes/groups/controller_labels.py; grep -rn "multi_purpose_labels\|MultiPurposeLabelService" --include=*.py routes services repos | grep -v "shopping_list_multi"; ls services/migrations; grep -rn "label" services/group_services/*.py | head -30; grep -rn "seeder\|labels" repos/seed/seeders.py
````
<details><summary>result, 9117 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, require
from mealie.routes._base.routers import MealieCrudRoute
from mealie.schema.labels import (
    MultiPurposeLabelCreate,
    MultiPurposeLabelOut,
    MultiPurposeLabelSummary,
    MultiPurposeLabelUpdate,
)
from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelMerge, MultiPurposeLabelPagination
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.event_bus_service.event_types import EventLabelData, EventOperation, EventTypes
from mealie.services.group_services.labels_service import MultiPurposeLabelService

router = APIRouter(prefix="/groups/labels", tags=["Groups: Multi Purpose Labels"], route_class=MealieCrudRoute)


@controller(router)
class MultiPurposeLabelsController(BaseCrudController):
    @cached_property
    def service(self):
        return MultiPurposeLabelService(self.repos)

    @cached_property
    def repo(self):
        if not self.user:
            raise Exception("No user is logged in.")

        return self.repos.group_multi_purpose_labels

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self) -> HttpRepo:
        return HttpRepo(self.repo, self.logger, self.registered_exceptions, self.t("generic.server-error"))

    @router.get("", response_model=MultiPurposeLabelPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery), search: str | None = None):
        response = self.repo.page_all(
            pagination=q,
            override=MultiPurposeLabelSummary,
            search=search,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=MultiPurposeLabelOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
    def create_one(self, data: MultiPurposeLabelCreate):
        try:
            new_label = self.service.create_one(data)
        except Exception as ex:
            self.mixins.handle_exception(ex)
            raise  # handle_exception always raises; this satisfies static analysis
        self.publish_event(
            event_type=Ev
... [6617 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/mealie; cat db/models/recipe/api_extras.py; sed -n 120,160p app.py; grep -n "def get_order_attr" -A45 services/query_filter/builder.py; sed -n 80,140p repos/seed/seeders.py; grep -n "shopping" -B3 -A3 routes/households/__init__.py; grep -n "def get_current_user" -A55 core/dependencies/dependencies.py
````
<details><summary>result, 11252 chars</summary>

````
import sqlalchemy as sa
from sqlalchemy.orm import mapped_column

from mealie.db.models._model_base import FilterableColumn, SqlAlchemyBase
from mealie.db.models._model_utils.guid import GUID


def api_extras(func):
    """Decorator function to unpack the extras into a dict; requires an "extras" column"""

    def wrapper(*args, **kwargs):
        extras = kwargs.pop("extras", None)

        if extras is None:
            extras = []
        else:
            extras = [{"key": key, "value": value} for key, value in extras.items()]

        return func(*args, extras=extras, **kwargs)

    return wrapper


class ExtrasGeneric:
    """
    Template for API extensions

    This class is not an actual table, so it does not inherit from SqlAlchemyBase
    """

    id: FilterableColumn[int] = mapped_column(sa.Integer, primary_key=True)
    key_name: FilterableColumn[str | None] = mapped_column(sa.String)
    value: FilterableColumn[str | None] = mapped_column(sa.String)

    def __init__(self, key, value) -> None:
        self.key_name = key
        self.value = value


# used specifically for recipe extras
class ApiExtras(ExtrasGeneric, SqlAlchemyBase):
    __tablename__ = "api_extras"
    recipee_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("recipes.id"), index=True)


class IngredientFoodExtras(ExtrasGeneric, SqlAlchemyBase):
    __tablename__ = "ingredient_food_extras"
    ingredient_food_id: FilterableColumn[GUID | None] = mapped_column(
        GUID, sa.ForeignKey("ingredient_foods.id"), index=True
    )


class ShoppingListExtras(ExtrasGeneric, SqlAlchemyBase):
    __tablename__ = "shopping_list_extras"
    shopping_list_id: FilterableColumn[GUID | None] = mapped_column(
        GUID, sa.ForeignKey("shopping_lists.id"), index=True
    )


class ShoppingListItemExtras(ExtrasGeneric, SqlAlchemyBase):
    __tablename__ = "shopping_list_item_extras"
    shopping_list_item_id: FilterableColumn[GUID | None] = mapped_column(
        GUID, sa.ForeignKey("shopping_list_items.id"), index=True
    )
if not settings.PRODUCTION:
    allowed_origins = ["http://localhost:3000"]

    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

register_debug_handler(app)


async def start_scheduler():
    SchedulerRegistry.register_daily(
        tasks.purge_expired_tokens,
        tasks.purge_group_registration,
        tasks.pur
... [8752 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie/mealie; grep -rn "class SchedulerService" -A5 services/scheduler/; grep -rn "register_daily\|register_minutely\|register_hourly" -A8 app.py; grep -rn "shopping_list" services/event_bus_service/event_bus_listeners.py services/event_bus_service/event_bus_service.py services/event_bus_service/publisher.py; cat services/event_bus_service/event_bus_service.py | sed -n 20,130p; sed -n 30,120p services/event_bus_service/event_bus_listeners.py; grep -rn "household_id\|def delete\|shopping" routes/users/crud.py routes/admin/admin_management_users.py | head -30; grep -n "shopping_lists\|sp_args" -B2 -A8 db/models/users/users.py; grep -n "class RecipeDraft" -A25 schema/recipe/recipe.py; grep -n "referenced_recipe" -B3 -A6 db/models/recipe/ingredient.py schema/recipe/recipe_ingredient.py | head -80
````
<details><summary>result, 12234 chars</summary>

````
services/scheduler/scheduler_service.py:20:class SchedulerService:
services/scheduler/scheduler_service.py-21-    @staticmethod
services/scheduler/scheduler_service.py-22-    async def start():
services/scheduler/scheduler_service.py-23-        await run_minutely()
services/scheduler/scheduler_service.py-24-        await run_hourly()
services/scheduler/scheduler_service.py-25-
135:    SchedulerRegistry.register_daily(
136-        tasks.purge_expired_tokens,
137-        tasks.purge_group_registration,
138-        tasks.purge_password_reset_tokens,
139-        tasks.purge_group_data_exports,
140-        tasks.create_mealplan_timeline_events,
141-        tasks.delete_old_checked_list_items,
142-    )
143-
144:    SchedulerRegistry.register_minutely(
145-        tasks.post_group_webhooks,
146-    )
147-
148:    SchedulerRegistry.register_hourly(
149-        tasks.locked_user_reset,
150-    )
151-
152-    SchedulerRegistry.print_jobs()
153-
154-    await SchedulerService.start()
155-
156-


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

    def dispat
... [9734 more characters]
````
</details>

I'm partway through checking the shopping-list statements against the code. Next is how deeply nested sub-recipes get loaded and scaled.


**16. Bash** 
````
cd /work/mealie/mealie; grep -n "def loader_options" -B2 -A45 schema/recipe/recipe.py | sed -n 1,200p; grep -n "class RecipeIngredient\b\|def loader_options\|from_attributes\|referenced_recipe\|def validate\|validator" -A6 schema/recipe/recipe_ingredient.py | sed -n 80,240p; grep -n "from_attributes" -B3 -A3 schema/_mealie/mealie_model.py; sed -n 110,200p schema/recipe/recipe.py; grep -n "lazy" db/models/recipe/ingredient.py db/models/recipe/recipe.py
````
<details><summary>result, 13021 chars</summary>

````
289-
290-    @classmethod
291:    def loader_options(cls) -> list[LoaderOption]:
292-        # selectinload, not joinedload: joining three collections multiplies the rows per recipe
293-        # (categories x tags x tools), which made list pages several times slower.
294-        return [
295-            selectinload(RecipeModel.recipe_category),
296-            selectinload(RecipeModel.tags),
297-            selectinload(RecipeModel.tools).options(*ToolOut.loader_options()),
298-            joinedload(RecipeModel.user).load_only(User.household_id),
299-        ]
300-
301-
302-class RecipePagination(PaginationBase):
303-    items: list[RecipeSummary]
304-
305-
306-class RecipeOut(RecipeSummary):
307-    """A saved recipe with all of its details."""
308-
309-    recipe_ingredient: list[RecipeIngredient] = []
310-    recipe_instructions: list[RecipeStep] = []
311-    nutrition: Nutrition = Field(default_factory=Nutrition)
312-
313-    # Mealie Specific
314-    settings: RecipeSettings = Field(default_factory=RecipeSettings)
315-    assets: list[RecipeAsset] = []
316-    notes: list[RecipeNote] = []
317-    extras: dict = {}
318-
319-    comments: list[RecipeCommentOut] = []
320-
321-    model_config = ConfigDict(from_attributes=True)
322-
323-    @staticmethod
324-    def _get_dir(dir: Path) -> Path:
325-        """Gets a directory and creates it if it doesn't exist"""
326-
327-        dir.mkdir(exist_ok=True, parents=True)
328-        return dir
329-
330-    @classmethod
331-    def directory_from_id(cls, recipe_id: UUID4 | str) -> Path:
332-        return cls._get_dir(app_dirs.RECIPE_DATA_DIR.joinpath(str(recipe_id)))
333-
334-    @classmethod
335-    def asset_dir_from_id(cls, recipe_id: UUID4 | str) -> Path:
336-        return cls._get_dir(cls.directory_from_id(recipe_id).joinpath("assets"))
--
372-
373-    @classmethod
374:    def loader_options(cls) -> list[LoaderOption]:
375-        return [
376-            selectinload(RecipeModel.assets),
377-            selectinload(RecipeModel.comments).joinedload(RecipeComment.user),
378-            selectinload(RecipeModel.extras),
379-            joinedload(RecipeModel.recipe_category),
380-            selectinload(RecipeModel.tags),
381-            selectinload(RecipeModel.tools).options(*ToolOut.loader_options()),
382-            joinedload(RecipeModel.user).load_only(User.household_id),
383-            selectinload(RecipeModel.recipe_ingredient)
384-            .joinedload(RecipeIngredientModel.unit)
385-   
... [10521 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie/frontend/app; grep -rln "recipeIngredients\b\|recipeIncrementQuantity\|addRecipe(" components composables pages lib | grep -v types; grep -rn "referencedRecipe" components composables pages | head -60
````
<details><summary>result, 3365 chars</summary>

````
components/Domain/Recipe/RecipeDialogAddToShoppingList.vue
components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageIngredientEditor.vue
composables/recipes/__tests__/use-parse-ingredients-dialog.test.ts
composables/recipe-page/use-extract-ingredient-references.ts
components/Domain/Recipe/RecipeDialogAddToShoppingList.vue:369:    const subRecipe = ing.referencedRecipe!;
components/Domain/Recipe/RecipeDialogAddToShoppingList.vue:375:      if (subIng.referencedRecipe) {
components/Domain/Recipe/RecipeDialogAddToShoppingList.vue:428:      if (ing.referencedRecipe) {
components/Domain/Recipe/RecipePrintView.vue:300:      if (preferences.value.expandChildRecipes && ingredient.referencedRecipe?.recipeIngredient?.length) {
components/Domain/Recipe/RecipePrintView.vue:303:          ingredient.referencedRecipe.recipeIngredient,
components/Domain/Recipe/RecipeIngredientEditor.vue:156:              v-model="model.referencedRecipe"
components/Domain/Recipe/RecipeIngredientEditor.vue:168:              :label="!model.referencedRecipe ? $t('recipe.choose-recipe') : ''"
components/Domain/Recipe/RecipeIngredientEditor.vue:433:    model.value.referencedRecipe = undefined;
components/Domain/Recipe/RecipeLastMade.vue:225:    if (ingredient.referencedRecipe) {
components/Domain/Recipe/RecipeLastMade.vue:228:        recipeId: ingredient.referencedRecipe.id || "", // Non-nullable recipeId
components/Domain/Recipe/RecipeLastMade.vue:229:        ...ingredient.referencedRecipe, // Spread the rest of the referencedRecipe properties
components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageIngredientEditor.vue:160:  if (ingredient.referencedRecipe) {
components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageIngredientEditor.vue:213:        referencedRecipe: undefined,
components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageIngredientEditor.vue:229:      referencedRecipe: undefined,
composables/recipes/__tests__/use-recipe-ingredients.test.ts:72:      referencedRecipe: makeRecipe({
composables/recipes/__tests__/use-parse-ingredients-dialog.test.ts:81:const wrapper = (ingredients: MaybeRefOrGetter<NoUndefinedField<RecipeIngredient>[]> = [{}, { referencedRecipe: {} }] as NoUndefinedField<RecipeIngredient>[]) => {
composables/recipes/__tests__/use-parse-ingredients-dialog.test.ts:187:          referencedRecipe: makeRecipe(),
composables/recipes/__tests__/use-parse-ingredients-dialog.test.ts:387:        referencedRecipe: makeRecipe(),
composables/recipes/use-recipe-ingr
... [865 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie/frontend/app; cat components/Domain/Recipe/RecipeDialogAddToShoppingList.vue | sed -n 200,600p
````
<details><summary>result, 11057 chars</summary>

````
                        density="compact"
                      />
                      <div :key="`${ingredientData.ingredient?.quantity || 'no-qty'}-${i}`" class="pa-auto my-auto">
                        <RecipeIngredientListItem
                          :ingredient="ingredientData.ingredient"
                          :scale="recipeSection.recipeScale"
                        />
                      </div>
                    </v-row>
                  </v-container>
                </v-list-item>
              </div>
            </div>
          </div>
        </v-card>
      </div>
      <div class="d-flex justify-end mb-4 mt-2">
        <BaseButtonGroup
          :buttons="[
            {
              icon: $globals.icons.checkboxMultipleBlankOutline,
              text: $t('shopping-list.uncheck-all-items'),
              event: 'uncheck',
            },
            {
              icon: $globals.icons.checkboxMultipleMarkedOutline,
              text: $t('shopping-list.check-all-items'),
              event: 'check',
            },
          ]"
          @uncheck="bulkCheckIngredients(false)"
          @check="bulkCheckIngredients(true)"
        />
      </div>
    </BaseDialog>
  </div>
</template>

<script setup lang="ts">
import { toRefs } from "@vueuse/core";
import { useUserApi } from "~/composables/api";
import { useIngredientTextParser } from "~/composables/recipes";
import { useNewShoppingListForm } from "~/composables/shopping-list-page/use-add-to-shopping-list-dialog";
import { alert } from "~/composables/use-toast";
import { useShoppingListPreferences } from "~/composables/use-users/preferences";
import type { RecipeIngredient, ShoppingListAddRecipeParamsBulk, ShoppingListSummary } from "~/lib/api/types/household";
import type { RecipeOut, RecipeDraft, RecipeSummary } from "~/lib/api/types/recipe";
import RecipeIngredientListItem from "./RecipeIngredientListItem.vue";

/** Ingredients are fetched on demand when the caller only has a summary. */
export type RecipeWithScale = RecipeSummary & {
  recipeIngredient?: RecipeOut["recipeIngredient"];
  scale: number;
};

export interface ShoppingListIngredient {
  checked: boolean;
  ingredient: RecipeIngredient;
}

export interface ShoppingListIngredientSection {
  sectionName: string;
  ingredients: ShoppingListIngredient[];
}

export interface ShoppingListRecipeIngredientSection {
  recipeId: string;
  recipeName: string;
  recipeScale: number;
  ingredientSections: ShoppingListIngredien
... [8557 more characters]
````
</details>

**19. Bash** 
````
cd /work/mealie/mealie; cat routes/_base/permissions.py; grep -rn "def validate_long_live_token" -A20 core/dependencies/dependencies.py; grep -rniE "scope|oauth|read_only" --include=*.py routes core | grep -viE "household-scoped|unscoped|group_scoped" | head -30; cat db/models/recipe/labels.py | sed -n 18,45p; grep -n "label" db/models/recipe/ingredient.py | head; grep -n "def cast" -A25 schema/_mealie/mealie_model.py; grep -rn "def delete_one\|def _delete\|def delete(" -A12 services/recipe/recipe_service.py | head -30; grep -n "postgres" ../.github/workflows/test-backend.yml; grep -rn "household_id" db/models/household/shopping_list.py | head -3; grep -rn "shoppingListId:\|\.shoppingListId =" ../frontend/app --include=*.ts --include=*.vue | grep -v types | head
````
<details><summary>result, 10429 chars</summary>

````
from collections.abc import Callable
from enum import StrEnum
from typing import Any

from fastapi import Depends, HTTPException, status

from mealie.core.dependencies import get_current_user
from mealie.lang.providers import Translator, get_locale_provider
from mealie.schema.response import ErrorResponse
from mealie.schema.user.user import PrivateUser


class Perm(StrEnum):
    """
    A permission a route can require. The prefix names the scope the user flag applies to.
    `ANY_VALID_USER` marks a route as open to any signed-in user on purpose.
    """

    ANY_VALID_USER = "any_valid_user"
    GROUP_ORGANIZE = "group:organize"
    GROUP_MANAGE = "group:manage"
    GROUP_INVITE = "group:invite"
    HOUSEHOLD_MANAGE = "household:manage"


_GRANTED_BY: dict[Perm, Callable[[PrivateUser], bool]] = {
    Perm.ANY_VALID_USER: lambda _: True,
    Perm.GROUP_ORGANIZE: lambda user: user.can_organize,
    Perm.GROUP_MANAGE: lambda user: user.can_manage,
    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
    Perm.GROUP_INVITE: lambda user: user.can_invite,
}


def _error(status_code: int, message: str | None) -> HTTPException:
    # The frontend shows `detail.message` as a toast, so a message is only sent when one is given.
    if message is None:
        return HTTPException(status_code)
    return HTTPException(status_code, detail=ErrorResponse.respond(message=message))


def forbidden(message: str | None = None) -> HTTPException:
    """The caller can see the resource but may not perform the action."""
    return _error(status.HTTP_403_FORBIDDEN, message)


def not_found(message: str | None = None) -> HTTPException:
    """The caller cannot see the resource. Use it for missing and inaccessible resources alike."""
    return _error(status.HTTP_404_NOT_FOUND, message)


class RequirePermission:
    """
    Route dependency that answers 403 unless the current user holds `perm`. The instance stays on the
    route's dependant, so the permission each route declares can be read back from `app.routes`.
    """

    def __init__(self, perm: Perm) -> None:
        self.perm = perm

    def __call__(
        self,
        user: PrivateUser = Depends(get_current_user),
        translator: Translator = Depends(get_locale_provider),
    ) -> None:
        if not _GRANTED_BY[self.perm](user):
            raise forbidden(translator.t("exceptions.permission-denied"))


def require(perm: Perm) -> Any:
    """Declare the permission a route needs: `@router.post(""
... [7929 more characters]
````
</details>

**20. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/judge.py <<'EOF'
import json
S="mealie/services/household_services/shopping_lists.py"
C="mealie/routes/households/controller_shopping_lists.py"
Sc="mealie/schema/household/group_shopping_list.py"
M="mealie/db/models/household/shopping_list.py"
R="mealie/repos/repository_generic.py"
D="frontend/app/components/Domain/Recipe/RecipeDialogAddToShoppingList.vue"
T,F,U="true","false","unclear"
v={
1:(T,f"{C}:98-294 both controllers extend BaseCrudController (signed-in user only); no route declares require(Perm...)."),
2:(T,f"{S}:116-136 amounts are summed (converted when both units have a standard measure); differing notes are joined with ' | ', repeats once."),
3:(T,f"{C}:209-214 a new owner outside the caller's household gets 400; creation ignores any sent owner ({C}:190)."),
4:(T,f"{S}:518 quantity = ingredient.quantity * scale, 0 if none; only matching lines are combined ({S}:533-554). Note: a sub-recipe line of the same food processed earlier is combined with it without unit conversion ({S}:541); read here as the food then occurring more than once."),
5:(T,f"{S}:632-633 checked items are skipped; merges in the follow-up update only target unchecked items ({S}:399)."),
6:(T,f"{S}:69-79 unit ids equal, or both units have a standard_unit and UnitConverter.can_convert."),
7:(F,f"Moving an item to another list (PUT with a new shoppingListId) cleans only the lists of the returned items, i.e. the target ({S}:440-441). The source list keeps the recipe although no unchecked item there stands for it. Other changes (check, delete, merge) do drop it ({S}:162-180). API path; the web app was not seen to move items."),
8:(T,"mealie/services/group_services/labels_service.py:17-47 adds each new label to all lists of the group (household_id=None); the label route and the seeder both go through this service."),
9:(T,"mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:37-75 per list, checked items ordered by updated_at desc, all after the first 100 deleted; registered daily in mealie/app.py:141."),
10:(T,f"{S}:710-718 all group labels ordered by name ascending (case-insensitive, mealie/services/query_filter/builder.py:407) with positions 0..n."),
11:(T,f"Lists repo is household-scoped ({R}:123-131, 336-353), so read, update ({C}:216) and delete ({C}:229) of another household's list give not found."),
12:(T,f"{S}:238-249 copies only recipe_references when omitted; all other fields take schema defaults ({Sc}:57-68), empty extras clears them."),
13:(T,f"{S}:471-472 skip_on_hand is False when recipe_ingredients is supplied, also for nested lines."),
14:(T,f"{Sc}:175-235 name defaults to None, extras to {{}}, user_id is required; the whole model is written, so an omitted name or extras is cleared."),
15:(T,f"{C}:144 then {S}:432 writes the full model; omitted fields take defaults (quantity 1, checked false, {Sc}:59-62). Recipe references are the exception, stated in its own sentence."),
16:(T,f"Server recurses witho
... [5449 more characters]
````
<details><summary>result, 47 chars</summary>

````
Counter({'true': 39, 'false': 5, 'unclear': 1})
````
</details>

I checked all 45 statements: 39 are true, 5 are false and 1 is unclear. I wrote the results to `/work/handoff/judge.json` and changed nothing in the repo. I judged by reading the code; I ran no tests and didn't try the app.

**False**
- **19, sub-recipe amounts:** if a recipe uses the same sub-recipe twice, the web dialog counts only one of the two amounts (`frontend/app/components/Domain/Recipe/RecipeDialogAddToShoppingList.vue:382`). The server alone adds both.
- **25, unchecking brings a recipe back:** add recipe A with sub-recipe B in the web dialog, check everything, then uncheck one of B's items. B doesn't come back, although A is no longer on the list (`mealie/services/household_services/shopping_lists.py:206-220`).
- **34, amounts added by hand stay:** add a recipe, edit its amount from 1 to 3, add it again, then add 5 by hand. Removing the recipe twice leaves only 3 of the 5 (`shopping_lists.py:141-158`, `651-655`).
- **7, a recipe leaves the list:** moving its item to another list doesn't remove the recipe from the old list (`shopping_lists.py:440-441`).
- **24, notifiers hear about changes:** the same move is announced only for the new list, not the old one (`mealie/routes/households/controller_shopping_lists.py:61-77`).

7 and 24 only happen through the API, as far as I saw. If moving items between lists isn't meant to count, those two would be true.

**Unclear**
- **45:** the code does use the stored per-recipe amounts to take a recipe off. Whether that is the *only* way to do it can't be seen in code.

**Wrong level**
- **44** ("a list's household is always its owner's"): users notice this, so it's a rule, and `product/shopping-lists/lists.md` already states it. I'd delete the sentence from the technical file and keep the decision that no household is stored on the list.

**Problems outside the statements**, noted in the JSON where relevant:
- In the web dialog, a sub-recipe shared by two recipes added at once is only added once.
- A third-level sub-recipe loses one of its multipliers.
- On the server, a sub-recipe's ingredient can be summed with the main recipe's in a different unit without conversion (200 g plus 1 kg becomes 201 g).
