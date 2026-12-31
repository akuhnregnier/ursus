# 0-1 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
git status --short | head; git branch -a; git log --oneline | head -5; ls; ls docs docs/spec ci 2>&1; ls -la /work/ursus/template /work/ursus/template/*/ ; ls .claude .claude/skills; ls AGENTS.md CLAUDE.md
````
<details><summary>result, 1464 chars</summary>

````
* main
8fcf3f6 Start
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
tests
uv.lock
ls: cannot access 'docs/spec': No such file or directory
ls: cannot access 'ci': No such file or directory
docs:
docs
mkdocs.yml
overrides
/work/ursus/template:
total 20
drwxr-xr-x 5 root root 4096 Dec 30 17:15 .
drwxr-xr-x 3 root root 4096 Dec 30 17:38 ..
drwxr-xr-x 2 root root 4096 Dec 30 17:15 ci
drwxr-xr-x 3 root root 4096 Dec 30 17:15 docs
drwxr-xr-x 5 root root 4096 Dec 30 17:15 skills

/work/ursus/template/ci/:
total 24
drwxr-xr-x 2 root root 4096 Dec 30 17:15 .
drwxr-xr-x 5 root root 4096 Dec 30 17:15 ..
-rw-r--r-- 1 root root 4478 Dec 30 17:15 check-spec.sh
-rw-r--r-- 1 root root  562 Dec 30 17:15 github-workflow.yml
-rw-r--r-- 1 root root   65 Dec 30 17:15 spec.markdownlint.json

/work/ursus/template/docs/:
total 12
drwxr-xr-x 3 root root 4096 Dec 30 17:15 .
drwxr-xr-x 5 root root 4096 Dec 30 17:15 ..
drwxr-xr-x 2 root root 4096 Dec 30 17:15 spec

/work/ursus/template/skills/:
total 20
drwxr-xr-x 5 root root 4096 Dec 30 17:15 .
drwxr-xr-x 5 root root 4096 Dec 30 17:15 ..
drwxr-xr-x 2 root root 4096 Dec 30 17:15 ursus-adopt
drwxr-xr-x 2 root root 4096 Dec 30 17:15 ursus-audit
drwxr-xr-x 2 root root 4096 Dec 30 17:15 ursus-sync
.claude:
skills

.claude/skills:
frontend-e2e
ursus-adopt
ursus-audit
ursus-sync
AGENTS.md
CLAUDE.md
````
</details>

**3. Bash** 
````
cd /work/ursus/template && cat docs/spec/README.md; cat ci/*; 
````
<details><summary>result, 10768 chars</summary>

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
... [8268 more characters]
````
</details>

**4. Bash** 
````
grep -rliE "shopping" mealie --include=*.py | grep -v alembic | xargs wc -l; grep -rliE "shopping" mealie/alembic tests docs/docs | head -60
````
<details><summary>result, 4686 chars</summary>

````
   293 mealie/routes/households/controller_shopping_lists.py
    31 mealie/routes/households/__init__.py
   131 mealie/routes/spa/manifest.py
   117 mealie/routes/groups/controller_labels.py
   547 mealie/schema/recipe/recipe_ingredient.py
    19 mealie/schema/analytics/analytics.py
   270 mealie/schema/household/group_shopping_list.py
   104 mealie/schema/household/group_events.py
   138 mealie/schema/household/__init__.py
    64 mealie/db/models/recipe/api_extras.py
    36 mealie/db/models/recipe/labels.py
   309 mealie/db/models/recipe/recipe.py
   114 mealie/db/models/group/group.py
   239 mealie/db/models/household/shopping_list.py
    37 mealie/db/models/household/__init__.py
    81 mealie/db/models/household/events.py
   242 mealie/db/models/users/users.py
   209 mealie/db/fixes/fix_migration_data.py
    11 mealie/repos/repository_shopping_list.py
   154 mealie/repos/repository_foods.py
   144 mealie/repos/repository_units.py
   557 mealie/repos/repository_factory.py
   193 mealie/app.py
   719 mealie/services/household_services/shopping_lists.py
    33 mealie/services/analytics/service_analytics.py
   302 mealie/services/backups_v2/alchemy_exporter.py
    47 mealie/services/group_services/labels_service.py
    75 mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py
    28 mealie/services/scheduler/tasks/__init__.py
    36 mealie/services/urls/url_constructors.py
   226 mealie/services/event_bus_service/event_types.py
  5506 total
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py
mealie/alembic/versions/2024-02-23-16.15.07_2298bb460ffd_added_user_to_shopping_list.py
mealie/alembic/versions/2023-08-14-19.30.49_1825b5225403_added_recipe_note_to_shopping_list_.py
mealie/alembic/versions/2023-01-21-16.54.44_165d943c64ee_add_related_user_to_mealplan.py
mealie/alembic/versions/2023-02-07-20.57.21_ff5f73b01a7a_add_missing_foreign_key_and_order_.py
mealie/alembic/versions/2026-11-10-17.00.45_f3a1ae61d772_index_unindexed_foreign_keys.py
mealie/alembic/versions/2022-11-22-03.42.45_167eb69066ad_add_recipe_scale_to_shopping_list_item_.py
mealie/alembic/versions/2023-02-21-22.03.19_b04a08da2108_added_shopping_list_label_settings.py
mealie/alembic/versions/2022-08-29-13.57.40_44e8d670719d_add_extras_to_shopping_lists_list_items_.py
mealie/alembic/versions/2023-10-04-14.29.26_dded3119c1fe_added_unique_constraints.py
tests/data/migrations/tandoor.zip
tests/data/backups/backup-version-1d9a002d7234-1.zip
tests/data/html/d
... [2186 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/mealie && cat services/household_services/shopping_lists.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-mealie/1d70f955-6d04-4298-8fd1-86d32be23614/tool-results/bbs4hbb4n.txt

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

**6. Bash** 
````
cat routes/households/controller_shopping_lists.py routes/households/__init__.py
````
<details><summary>result, 13697 chars</summary>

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
... [11197 more characters]
````
</details>

**7. Bash** 
````
cat schema/household/group_shopping_list.py db/models/household/shopping_list.py repos/repository_shopping_list.py
````
<details><summary>result, 19409 chars</summary>

````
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
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
from mealie.schema._mealie.types import NoneFloat
from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelSummary
from mealie.schema.recipe.recipe import RecipeSummary
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodOut,
    IngredientUnitOut,
    RecipeIngredient,
    RecipeIngredientBase,
)
from mealie.schema.response.pagination import PaginationBase


class ShoppingListItemRecipeRefCreate(MealieModel):
    recipe_id: UUID4
    recipe_quantity: float = 0
    """the quantity of this item in a single recipe (scale == 1)"""

    recipe_scale: NoneFloat = 1
    """the number of times this recipe has been added"""

    recipe_note: str | None = None
    """the original note from the recipe"""

    @field_validator("recipe_quantity", mode="before")
    @classmethod
    def default_none_to_zero(cls, v):
        return 0 if v is None else v


class ShoppingListItemRecipeRefUpdate(ShoppingListItemRecipeRefCreate):
    id: UUID4
    shopping_list_item_id: UUID4


class ShoppingListItemRecipeRefOut(ShoppingListItemRecipeRefUpdate, MealieOutModel):
    model_config = ConfigDict(from_attributes=True)


class ShoppingListItemBase(RecipeIngredientBase):
    shopping_list_id: UUID4
    checked: bool = False
    position: int = 0

    quantity: float = 1

    food_id: UUID4 | None = None
    label_id: UUID4 | None = None
    unit_id: UUID4 | None = None

    extras: dict | None = {}

    @field_validator("extras", mode="before")
    def convert_extras_to_dict(cls, v):
        if isinstance(v, dict):
            return v

        return {x.key_name: x.value for x in v} if v else {}


class ShoppingListItemCreate(ShoppingListItemBase):
    id: UUID4 | None = None
    """The unique id of the item to create. If not supplied, one will be generated."""
    recipe_references: list[ShoppingListItemRecipeRefCreate] = []

    @field_validator("id", mode="before")
    d
... [16909 more characters]
````
</details>

**8. Bash** 
````
cat services/scheduler/tasks/delete_old_checked_shopping_list_items.py; cat services/scheduler/tasks/__init__.py; grep -n -iE "shopping|scheduler|delete_old|register_" app.py; cat services/group_services/labels_service.py routes/groups/controller_labels.py; grep -n -B3 -A25 "shopping" repos/repository_factory.py
````
<details><summary>result, 22295 chars</summary>

````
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
    with session_context() as session:
        repos = get_repositories(session)
        groups = repos.groups.page_all(PaginationQuery(page=1, per_page=-1)).items

        for group in groups:
            group_repos = get_repositories(session, group_id=group.id)
            households = group_repos.households.page_all(PaginationQuery(page=1, per_page=-1)).items
            event_bus_service = EventBusService(session=session)
            event_publisher = _create_publish_event(event_bus_service)

            for household 
... [19795 more characters]
````
</details>

**9. Read** 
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

**10. Bash** 
````
cat repos/repository_generic.py | sed -n 1,460p; cat routes/_base/mixins.py
````
<details><summary>result, 21733 chars</summary>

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
        
... [19233 more characters]
````
</details>

**11. Bash** 
````
cat routes/_base/base_controllers.py routes/_base/permissions.py; sed -n 120,193p app.py; sed -n 1,200p services/parser_services/parser_utils/string_utils.py 2>/dev/null | head -5; ls services/parser_services services/parser_services/parser_utils
````
<details><summary>result, 11306 chars</summary>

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
... [8806 more characters]
````
</details>

**12. Bash** 
````
cat services/parser_services/parser_utils/unit_utils.py services/parser_services/_base.py; sed -n 280,547p schema/recipe/recipe_ingredient.py; sed -n 1,120p schema/recipe/recipe_ingredient.py
````
<details><summary>result, 25963 chars</summary>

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
       
... [23463 more characters]
````
</details>

**13. Bash** 
````
sed -n 460,640p repos/repository_generic.py; cat db/models/users/users.py | sed -n 60,242p; grep -rniE "shopping" routes/groups routes/users routes/admin routes/households/controller_household_self_service.py services/group_services services/user_services services/household_services/household_service.py 2>/dev/null | grep -v labels_service
````
<details><summary>result, 12415 chars</summary>

````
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
        elif order_dir is OrderDirection.desc:
            order_attr = order_attr.desc()

        if order_by_null is OrderByNullPosition.first:
            order_attr = nulls_first(order_attr)
        elif order_by_null is OrderByNullPosition.last:
            order_attr = nulls_last(order_attr)

        return query.order_by(order_attr)

    def add_order_by_to_query(self, query: Select, request_query: RequestQuery) -> Select:
        if not request_query.order_by:
            return query

        elif request_query.order_by == "random":
            # randomize outside of database, since not all db's can set random seeds
            # this solution is db-independent & stable to paging
            shuffled_ids = self._shuffled_ids(query, request_query.pagination_seed)
            if not shuffled_ids:
                return query

            case_stmt = case({id_: i for i, id_ in enumerate(shuffled_ids)}, value=self.model.id)
            return query.order_by(case_stmt)

        else:
            for order_by_val in request_query.order_by.split(","):
                try:
                    order_by_val = order_by_val.strip()
                    if ":" in order_by_val:
                        order_by, order_dir_val = order_by_val.split(":")
                        order_dir = OrderDirection(order_dir_val)
                    else:
                        order_by = order_by_val
                        order_dir = request_query.order_direction

                    order_attr = QueryFilterBuilder.get_order_attr(
                        order_by,
                        self.model,
                        descending=order_dir is OrderDirection.desc,
                        column_aliases=self.column_aliases,
                    )

                    query = self.add_order
... [9915 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie && cat tests/integration_tests/user_household_tests/test_group_shopping_list*.py | grep -nE "^def |^async def " ; cat tests/integration_tests/user_household_tests/test_shopping_list_labels.py | grep -n "def test"; grep -n "def test" tests/unit_tests/services_tests/scheduler/tasks/test_delete_old_checked_shopping_list_items.py; grep -rn -i shopping docs/docs/documentation --include=*.md | cut -c1-260
````
<details><summary>result, 8817 chars</summary>

````
22:def create_item(list_id: UUID4, **kwargs) -> dict:
31:def serialize_list_items(list_items: list[ShoppingListItemOut]) -> list:
44:def test_shopping_list_items_create_one(
77:def test_shopping_list_items_create_many(
113:def test_shopping_list_items_auto_assign_label_with_food_without_label(
129:def test_shopping_list_items_auto_assign_label_with_food_with_label(
150:def test_shopping_list_items_auto_assign_label_with_food_search(
178:def test_shopping_list_items_get_one(
190:def test_shopping_list_items_get_all(
205:def test_shopping_list_items_get_one_404(api_client: TestClient, unique_user: TestUser) -> None:
210:def test_shopping_list_items_update_one(
245:def test_shopping_list_items_update_many(
287:def test_shopping_list_items_update_many_reorder(
324:def test_shopping_list_items_delete_one(
340:def test_shopping_list_items_update_many_consolidates_common_items(
374:def test_shopping_list_items_add_mergeable(
431:def test_shopping_list_items_update_mergable(
497:def test_shopping_list_items_checked_off(
564:def test_shopping_list_items_with_zero_quantity(
649:def test_shopping_list_merge_standard_unit(
679:def test_shopping_list_merge_standard_unit_different_foods(
709:def test_shopping_list_merge_standard_unit_incompatible_units(
739:def test_shopping_list_item_extras(
780:def _create_list_with_items(user: TestUser, item_count: int = 3) -> ShoppingListOut:
796:def test_shopping_list_items_cannot_update_other_household_items(
831:def test_shopping_list_items_cannot_delete_other_household_items(
861:def test_shopping_list_items_cannot_create_in_foreign_list(
890:def test_shopping_list_items_cannot_move_item_into_foreign_list(
926:def test_shopping_list_items_create_and_move_within_own_lists(
973:def test_shopping_lists_get_all(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
986:def test_shopping_lists_create_one(api_client: TestClient, unique_user: TestUser):
1000:def test_shopping_lists_get_one(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
1018:def test_shopping_lists_update_one(
1048:def test_shopping_lists_delete_one(
1066:def test_shopping_lists_add_recipe(
1128:def test_shopping_lists_add_recipes(
1200:def test_shopping_lists_add_nested_recipe_ingredients(
1317:def test_shopping_lists_add_cross_household_recipe(
1376:def test_shopping_lists_add_one_with_zero_quantity(
1438:def test_shopping_lists_add_custom_recipe_items(
1491:def test_shopping_list_ref_removes_itse
... [6317 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie/mealie && grep -niE "shopping" services/event_bus_service/*.py schema/household/group_events.py db/models/household/events.py; sed -n 1,200p services/event_bus_service/event_bus_service.py; cat services/event_bus_service/event_bus_listeners.py | sed -n 1,230p
````
<details><summary>result, 14407 chars</summary>

````
services/event_bus_service/event_types.py:27:    (like shopping list items), modify the event document type instead (which is not tied to a database entry).
services/event_bus_service/event_types.py:48:    shopping_list_created = auto()
services/event_bus_service/event_types.py:49:    shopping_list_updated = auto()
services/event_bus_service/event_types.py:50:    shopping_list_deleted = auto()
services/event_bus_service/event_types.py:77:    shopping_list = "shopping_list"
services/event_bus_service/event_types.py:78:    shopping_list_item = "shopping_list_item"
services/event_bus_service/event_types.py:137:class EventShoppingListData(EventDocumentDataBase):
services/event_bus_service/event_types.py:138:    document_type: EventDocumentType = EventDocumentType.shopping_list
services/event_bus_service/event_types.py:139:    shopping_list_id: UUID4
services/event_bus_service/event_types.py:142:class EventShoppingListItemData(EventDocumentDataBase):
services/event_bus_service/event_types.py:143:    document_type: EventDocumentType = EventDocumentType.shopping_list_item
services/event_bus_service/event_types.py:144:    shopping_list_id: UUID4
services/event_bus_service/event_types.py:145:    shopping_list_item_id: UUID4
services/event_bus_service/event_types.py:148:class EventShoppingListItemBulkData(EventDocumentDataBase):
services/event_bus_service/event_types.py:149:    document_type: EventDocumentType = EventDocumentType.shopping_list_item
services/event_bus_service/event_types.py:150:    shopping_list_id: UUID4
services/event_bus_service/event_types.py:151:    shopping_list_item_ids: list[UUID4]
schema/household/group_events.py:37:    shopping_list_created: bool = False
schema/household/group_events.py:38:    shopping_list_updated: bool = False
schema/household/group_events.py:39:    shopping_list_deleted: bool = False
db/models/household/events.py:35:    shopping_list_created: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
db/models/household/events.py:36:    shopping_list_updated: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
db/models/household/events.py:37:    shopping_list_deleted: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
from fastapi import BackgroundTasks, Depends
from pydantic import UUID4
from sqlalchemy.orm.session import Session

from mealie.core.config import get_app_settings
from mealie.db.db_setup import generate_session
from mealie.lang.providers import Translator, get_
... [11907 more characters]
````
</details>

**16. Bash** 
````
sed -n 60,154p repos/repository_foods.py; sed -n 60,144p repos/repository_units.py; grep -rn "shopping_list\|ShoppingList" db/models/recipe/recipe.py db/models/group/group.py db/models/household/__init__.py db/models/household/household.py db/models/recipe/labels.py db/models/recipe/ingredient.py; grep -rn "delete_one\|def delete" routes/groups/controller_labels.py routes/unit_and_foods/*.py routes/admin/admin_management_users.py routes/admin/admin_management_households.py; cat ../pyproject.toml | grep -i pint
````
<details><summary>result, 11580 chars</summary>

````
        # both sides are read up front, so the sets aren't invalidated as rows are moved
        existing_substitute_ids = {row.substitute_food_id for row in to_model.substitutions if row.substitute_food_id}
        existing_source_ids = {row.food_id for row in to_model.substitution_references}
        outbound = list(from_model.substitutions)
        inbound = list(from_model.substitution_references)

        for row in outbound:
            if row.substitute_food_id is not None:
                # `from -> to` becomes a self-substitution once the foods are one, and
                # `from -> S` duplicates an existing `to -> S`
                if row.substitute_food_id == to_food or row.substitute_food_id in existing_substitute_ids:
                    continue

                existing_substitute_ids.add(row.substitute_food_id)

            # note-only substitutions carry no food reference and always survive the merge
            to_model.substitutions.append(row)

        for row in inbound:
            # `to -> from` is the mirror self-substitution, and `X -> from` duplicates an `X -> to`
            if row.food_id == to_food or row.food_id in existing_source_ids:
                continue

            existing_source_ids.add(row.food_id)
            to_model.substitution_references.append(row)

    def _merge_recipe_substitutions(self, from_food: UUID4, to_food: UUID4) -> None:
        """
        Repoints the recipe-tier substitutions aimed at the merged-away food.

        These rows hang off ingredient lines rather than off the food, so moving the ingredients
        does not carry them along; left alone they are cascade-deleted with the food, dropping
        substitutions the recipes still want. Rows that would become self-referential or
        duplicate once the two foods are one are deleted instead, since that is what they say.
        """

        # both ids are matched, so this reads the same whether or not the ingredient move has
        # been flushed yet: either way those ingredients end up calling for the target
        merged_food_ids = [from_food, to_food]
        stmt = (
            select(RecipeIngredientSubstitutionModel)
            .filter(RecipeIngredientSubstitutionModel.substitute_food_id.in_(merged_food_ids))
            .options(joinedload(RecipeIngredientSubstitutionModel.ingredient))
            .order_by(
                RecipeIngredientSubstitutionModel.ingredient_id,
                RecipeIngredientSubstitutionModel.posit
... [9080 more characters]
````
</details>

I've read the shopping list service, controllers, models and permissions. I'm now checking the edge cases (recipe, user and label deletion, extras, existing tests) before writing the spec.


**17. Bash** 
````
sed -n 150,175p db/models/recipe/recipe.py; grep -n "api_extras" -A30 db/models/recipe/api_extras.py | sed -n 1,80p; grep -rn "group_multi_purpose_labels.create\|MultiPurposeLabelService(\|multi_purpose_labels.create\|MultiPurposeLabel(" --include=*.py . | grep -v "^./alembic"; sed -n 1200,1320p ../tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n -i -B5 -A15 shopping ../tests/integration_tests/admin_tests/test_admin_user_actions.py | head -60
````
<details><summary>result, 9665 chars</summary>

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
8:def api_extras(func):
9-    """Decorator function to unpack the extras into a dict; requires an "extras" column"""
10-
11-    def wrapper(*args, **kwargs):
12-        extras = kwargs.pop("extras", None)
13-
14-        if extras is None:
15-            extras = []
16-        else:
17-            extras = [{"key": key, "value": value} for key, value in extras.items()]
18-
19-        return func(*args, extras=extras, **kwargs)
20-
21-    return wrapper
22-
23-
24-class ExtrasGeneric:
25-    """
26-    Template for API extensions
27-
28-    This class is not an actual table, so it does not inherit from SqlAlchemyBase
29-    """
30-
31-    id: FilterableColumn[int] = mapped_column(sa.Integer, primary_key=True)
32-    key_name: FilterableColumn[str | None] = mapped_column(sa.String)
33-    value: FilterableColumn[str | None] = mapped_column(sa.String)
34-
35-    def __init__(self, key, value) -> None:
36-        self.key_name = key
37-        self.value = value
38-
--
42:    __tablename__ = "api_extras"
43-    recipee_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("recipes.id"), index=True)
44-
45-
46-class IngredientFoodExtras(ExtrasGeneric, SqlAlchemyBase):
47-    __tablename__ = "ingredient_food_extras"
48-    ingredient_food_id: FilterableColumn[GUID | None] = mapped_column(
49-        GUID, sa.ForeignKey("ingredient_foods.id"), index=True
50-    )
51-
52-
53-class ShoppingListExtras(ExtrasGeneric, SqlAlchemyBase):
54-    __tablenam
... [7165 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie && sed -n 120,150p docs/docs/documentation/getting-started/features.md; sed -n 40,70p docs/docs/documentation/getting-started/api-usage.md; sed -n 796,900p tests/integration_tests/user_household_tests/test_group_shopping_list_items.py; cat CONTRIBUTING.md | grep -n -A20 -i "writing style"; cat AGENTS.md | head; ls .github 2>/dev/null; git ls-files | grep -c github
````
<details><summary>result, 10419 chars</summary>

````
- ${categories}
- ${tools}

Recipe fields are left empty for note entries.

## Shopping Lists

The shopping lists feature is a great way to keep track of what you need to buy for your next meal. You can add items directly to the shopping list or link a recipe and all of it's ingredients to track meals during the week.

Managing shopping lists can be done from the Sidebar > Shopping Lists.

Here you will be able to:

- See items already on the Shopping List
- See linked recipes with ingredients
    - Toggling via the 'Pot' icon will show you the linked recipe, allowing you to click to access it.
- Check off an item
- Add / Change / Remove / Sort Items via the grid icon
    - Be sure if you are modifying an ingredient to click the 'Save' icon.
- Add / Change / Remove / Sort Labels
    - 'No Label' will always be on the top, others can be Reordered via the 'Reorder Labels' button

!!! tip
    If you accidentally checked off an item, you can uncheck it by expanding 'items checked' and unchecking it. This will add it back to the Shopping List.

!!! tip
    You can use Labels to categorize your ingredients. You may want to Label by Food Type (Frozen, Fresh, etc), by Store, Tool, Recipe, or more. Play around with this to see what works best for you.

[See FAQ for more information](../getting-started/faq.md)


Successful requests return `204 No Content`. An empty request, repeated buckets, or repeated IDs returns `422`. If the IDs do not match the entries currently in the submitted buckets, the API returns `409`. Fetch the affected buckets again before retrying.

New meal entries are placed after the last entry of the same meal type. If there are none, Mealie uses the meal type order: breakfast, lunch, dinner, side, snack, drink, dessert. This also applies when changing an entry's date through the regular update endpoint. Existing entries keep their relative order.

### Extras
#### Recipe Extras
Recipes extras are a key feature of the Mealie API. They allow you to create custom json key/value pairs within a recipe to reference from 3rd part applications. You can use these keys to contain information to trigger automation or custom messages to relay to your desired device.

For example you could add `{"message": "Remember to thaw the chicken"}` to a recipe and use the webhooks built into mealie to send that message payload to a destination to be processed.

#### Shopping List and Food Extras
Similarly to recipes, extras are supported on shopping lists, shopping lis
... [7919 more characters]
````
</details>

**19. Bash** 
````
cd /work/mealie/tests/integration_tests/user_household_tests && sed -n '/def test_shopping_lists_add_nested_recipe_ingredients/,/def test_shopping_lists_add_cross_household_recipe/p;/def test_shopping_list_nested_recipe_refs_restored_when_unchecked/,/def test_shopping_list_remove_recipe_ignores_checked_items/p' test_group_shopping_lists.py; cat ../../unit_tests/services_tests/scheduler/tasks/test_delete_old_checked_shopping_list_items.py | sed -n 12,100p
````
<details><summary>result, 10644 chars</summary>

````
def test_shopping_lists_add_nested_recipe_ingredients(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_lists: list[ShoppingListOut],
):
    """Test that adding a recipe with nested recipe ingredients flattens all ingredients (a -> b -> c)."""
    shopping_list = random.choice(shopping_lists)
    database = unique_user.repos

    # Create three food items for the base recipes
    food_c = database.ingredient_foods.create(
        IngredientFoodSave(
            name=random_string(10),
            group_id=unique_user.group_id,
        )
    )

    food_b = database.ingredient_foods.create(
        IngredientFoodSave(
            name=random_string(10),
            group_id=unique_user.group_id,
        )
    )

    food_a = database.ingredient_foods.create(
        IngredientFoodSave(
            name=random_string(10),
            group_id=unique_user.group_id,
        )
    )

    # Create recipe_c with a single food ingredient (base recipe)
    recipe_c: RecipeOut = database.recipes.create(
        RecipeDraft(
            name=random_string(10),
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                RecipeIngredient(note=f"ingredient from recipe c - {food_c.name}", food=food_c, quantity=1),
            ],
        )
    )

    # Create recipe_b with its own food ingredient and a reference to recipe_c (c -> b)
    recipe_b: RecipeOut = database.recipes.create(
        RecipeDraft(
            name=random_string(10),
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                RecipeIngredient(note=f"ingredient from recipe b - {food_b.name}", food=food_b, quantity=2),
                RecipeIngredient(note="nested recipe c", referenced_recipe=recipe_c),
            ],
        )
    )

    # Create recipe_a with its own food ingredient and a reference to recipe_b (b -> a, creating chain c -> b -> a)
    recipe_a: RecipeOut = database.recipes.create(
        RecipeDraft(
            name=random_string(10),
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                RecipeIngredient(note=f"ingredient from recipe a - {food_a.name}", food=food_a, quantity=3),
                RecipeIngredient(note="nested recipe b", referenced_recipe=recipe_b),
            ],
        )
    )

    # Add recipe_a to the shopping list
    response
... [8144 more characters]
````
</details>

**20. MarkChapter** 
````
{
 "title": "Write the spec"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**21. Bash** 
````
cd /work/mealie && git checkout -q -b spec && mkdir -p docs/spec/product/shopping-lists docs/spec/technical ci .github/workflows \
&& cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/* ci/ && cp ci/github-workflow.yml .github/workflows/spec.yml
ls -l AGENTS.md CLAUDE.md; cmp AGENTS.md CLAUDE.md && echo same
cat > docs/spec/product/shopping-lists/general.md <<'EOF'
# Shopping lists

## Goals

As a member of a household I want shopping lists that we share and can fill from recipes, so that whoever shops sees what is needed.

As somebody who uses another list app or an automation I want to attach my own data and hear about changes, so that I can keep both in step.

## Rules

### A household shares its shopping lists

Every member of a household can see, create, change and delete its lists and their items.
No special permission is needed.
Members of other households, also in the same group, cannot see, change or delete these lists and items.

### Lists and items carry extra data for other programs

A program can store its own keys with text values on a list and on an item, and reads them back.

### Changes are announced to the household

The household's enabled notifications that ask for it hear when a list is created, changed or deleted.
Items that are added, changed or removed, also through a recipe or the daily clean-up, count as a change of their list.
Such an announcement names the items and says whether they were added, changed or removed.
EOF
cat > docs/spec/product/shopping-lists/lists.md <<'EOF'
# Lists

## Rules

### A list belongs to one member of the household

Whoever creates a list owns it.
Any member of the household can make another member of the same household the owner.
Somebody outside the household cannot become the owner.
The name is optional.

### A list goes where its owner goes

When the owner moves to another household, the list moves there too.
When the owner's account is deleted, the list and its items are deleted.

### Deleting a list deletes its items

### Every list has its own order of labels

A new list starts with all labels of the group in alphabetical order.
A new label is added at the end of the order of every list in the group.
The household can change the order for each list.
A deleted label leaves every list, and its items no longer carry it.
When two labels are merged, lists and items take the remaining one.

### A list tells when its items last changed

The time of the last change of a list moves when an item is added to it, changed on it or removed from it.
Moving an item to another list moves the time of the list that receives it.
EOF
cat > docs/spec/product/shopping-lists/items.md <<'EOF'
# Items

## Rules

### Matching items are combined

Two items match if they have the same food, or both have no food and exactly the same note.
Their units also have to be the same, or both units have a standard measure and the two can be converted.
An item that is added or saved is comb
... [7967 more characters]
````
<details><summary>result, 723 chars</summary>

````
-rw-rw-r-- 1 root root 12157 Dec 22 04:32 AGENTS.md
lrwxrwxrwx 1 root root     9 Dec 22 04:32 CLAUDE.md -> AGENTS.md
same
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 7 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
auto-merge-dependencies.yml
auto-merge-l10n.yml
build-package.yml
codeql.yml
docs.yml
e2e.yml
locale-sync.yml
nightly.yml
partial-trivy-container-scanning.yml
publish.yml
pull-request-lint.yml
pull-requests.yml
release-drafter.yml
release.yml
scheduled-checks.yml
spec.yml
stale.yml
test-backend.yml
test-frontend.yml
````
</details>

**22. Bash** 
````
cd /work/mealie/mealie && grep -n "def delete\b\|def delete(\|def delete_many\|def _delete\|session.delete\|delete(" repos/repository_recipes.py services/recipe/recipe_service.py | head -30; grep -n "def handle_one_to_many_list" -A40 db/models/_model_utils/auto_init.py
````
<details><summary>result, 2535 chars</summary>

````
repos/repository_recipes.py:159:    def _delete_recipe(self, recipe: RecipeModel) -> RecipeOut:
repos/repository_recipes.py:164:            user_to_recipe_delete_query = sa.delete(UserToRecipe).where(UserToRecipe.recipe_id == recipe.id)
repos/repository_recipes.py:173:            self.session.delete(recipe)
repos/repository_recipes.py:181:    def delete(self, value, match_key: str | None = None) -> RecipeOut:
repos/repository_recipes.py:186:    def delete_many(self, values: Iterable) -> list[RecipeOut]:
services/recipe/recipe_service.py:83:    def can_delete(self, recipe_slugs: list[str]) -> bool:
services/recipe/recipe_service.py:833:    def delete_many(self, recipe_slugs: list[str]) -> list[RecipeOut]:
services/recipe/recipe_service.py:834:        if not self.can_delete(recipe_slugs):
111:def handle_one_to_many_list(
112-    session: Session,
113-    get_attr,
114-    relation_cls: type[SqlAlchemyBase],
115-    all_elements: list[dict] | list[str],
116-    group_id=None,
117-):
118-    elems_to_create: list[dict] = []
119-    updated_elems: list[dict] = []
120-
121-    cfg = _get_config(relation_cls)
122-    scoped = _is_group_scoped(relation_cls, group_id)
123-
124-    for elem in all_elements:
125-        elem_id = elem.get(get_attr, None) if isinstance(elem, dict) else elem
126-        stmt = _lookup_stmt(relation_cls, get_attr, elem_id, group_id)
127-        existing_elem = session.execute(stmt).scalars().one_or_none()
128-
129-        if existing_elem is None and isinstance(elem, dict):
130-            if scoped:
131-                # A row outside the caller's group is treated as unknown and created in the caller's group.
132-                # Its primary key is taken, so the new row gets a fresh one.
133-                elem = {**elem, "group_id": group_id}
134-                if get_attr == "id" and session.execute(_lookup_stmt(relation_cls, "id", elem_id, None)).first():
135-                    elem.pop("id")
136-            elems_to_create.append(elem)
137-            continue
138-
139-        elif existing_elem is None:
140-            continue
141-
142-        elif isinstance(elem, dict):
143-            for key, value in elem.items():
144-                if key not in cfg.exclude and key not in _OWNERSHIP_COLUMNS:
145-                    setattr(existing_elem, key, value)
146-
147-        updated_elems.append(existing_elem)
148-
149-    new_elems = [safe_call(relation_cls, elem.copy(), session=session) for elem in elems_to_create]
150-    re
... [35 more characters]
````
</details>

**23. Bash** 
````
sed -n 40,110p db/models/_model_utils/auto_init.py; sed -n 150,300p db/models/_model_utils/auto_init.py; grep -n "def update" -A20 db/models/_model_base.py; sed -n 155,200p repos/repository_recipes.py
````
<details><summary>result, 9523 chars</summary>

````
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
_OWNERSHIP_COLUMNS = frozenset({"group_id", "household_id"})


def _is_group_scoped(relation_cls: type[SqlAlchemyBase], group_id) -> bool:
    # Only a real `group_id` column counts. Models such as LongLiveToken proxy `group_id` through
    # their owner; scoping them to the parent's group misses existing rows when that group changes.
    return group_id is not None and "group_id" in inspect(relation_cls).columns


def _lookup_stmt(relation_cls: type[SqlAlchemyBase], lookup_attr: str, value, group_id):
    """Select the related row by `lookup_attr`, limited to `group_id` when the model is group-scoped.

    Without `group_id` (the parent carries no group) the lookup stays unscoped.
    """
    stmt = select(relation_cls).filter_by(**{lookup_attr: value})
    if _is_group_scoped(relation_cls, group_id):
        stmt = stmt.where(relation_cls.group_id == group_id)
    return stmt


def handle_many_to_many(session, get_attr, relation_cls, all_elements: list[dict], group_id=None):
    """
    Proxy call to `handle_one_to_many_list` for many-to-many relationships. Because functionally, they do the same
    """
    return handle_one_to_many_
... [7023 more characters]
````
</details>

**24. Bash** 
````
cd /work/mealie && cat > /tmp/fix.py <<'EOF'
import pathlib
def sub(f, old, new):
    p = pathlib.Path("docs/spec") / f
    t = p.read_text()
    assert t.count(old) == 1, (f, old)
    p.write_text(t.replace(old, new))
g = "product/shopping-lists/general.md"
sub(g, "Members of other households, also in the same group, cannot see, change or delete these lists and items.",
"Members of other households, also in the same group, cannot see these lists and items, and cannot rename or delete the lists.\nChanges that hold for the whole group, to labels, foods, units and recipes, do reach them.")
sub(g, """The household's enabled notifications that ask for it hear when a list is created, changed or deleted.
Items that are added, changed or removed, also through a recipe or the daily clean-up, count as a change of their list.
Such an announcement names the items and says whether they were added, changed or removed.""",
"""The household's enabled notifications that ask for it hear when a list is created, changed or deleted through the shopping lists.
Items that are added, changed or removed there, also through a recipe or the daily clean-up, count as a change of their list.
Receivers that take details, such as a JSON address, also learn which items were added, changed or removed.""")
l = "product/shopping-lists/lists.md"
sub(l, "A new label is added at the end of the order of every list in the group.", "A new label is added to the order of every list in the group.")
sub(l, "added to it, changed on it or removed from it.", "added to it, changed on it or deleted from it.")
i = "product/shopping-lists/items.md"
sub(i, "An item that is saved as checked off is not combined.", "Items already checked off are never joined, and an item that is being checked off does not join another.")
sub(i, "When two items with standard measures are combined, the sum", "When a new or saved item joins one on the list and both units have a standard measure, the sum")
r = "product/shopping-lists/recipes.md"
sub(r, "The list shows each added recipe and how many times it was added.", "An added recipe whose own ingredients are on the list is shown there with a count of how many times.")
sub(r, "When the last item that refers to a recipe and is not checked off is checked off or removed,", "When the last item that refers to a recipe and is not checked off is checked off or deleted,")
sub(r, "Checked items remember their recipe, and unchecking one brings the recipe back.", "Checked items remember their recipe.\nUnchecking an item from a recipe's own ingredients brings the recipe back, unless that recipe is also used inside another one on the list.")
sub(r, "An item is removed when its amount falls below zero, or reaches zero and no other recipe refers to it.", "An item is removed when this lowers its amount below zero, or to zero with no recipe left on it.")
sub("technical/general.md", """### Several rows are deleted one by one

The data layer deletes each row by itself instead of sending 
... [1247 more characters]
````
<details><summary>result, 296 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 7 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
11
 M AGENTS.md
?? .github/workflows/spec.yml
?? ci/
?? docs/spec/
58
````
</details>

The spec is written and the check now reports only the open questions, as expected. I'm committing it as two commits, then doing one last consistency pass.


**25. Bash** 
````
git add AGENTS.md .github/workflows/spec.yml ci docs/spec/README.md && git commit -q -F - <<'EOF'
chore: add the spec check and its instructions

Add the spec rules, the check script, the CI job and one instruction for agents.

Spec: none (setup)
EOF
git add docs/spec && git commit -q -F - <<'EOF'
docs: add the first spec for shopping lists

The spec describes the shopping lists of the server.
The file docs/spec/open.md holds the questions for the owner.

Code: none (first spec)
EOF
sh ci/check-spec.sh main 2>&1 | tail -3; git status --short; git log --stat --format='--- %s' main..HEAD; cat docs/spec/product/shopping-lists/recipes.md
````
<details><summary>result, 2744 chars</summary>

````
Linting: 7 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
--- docs: add the first spec for shopping lists

 docs/spec/open.md                           | 73 +++++++++++++++++++++++++++++
 docs/spec/product/shopping-lists/general.md | 26 ++++++++++
 docs/spec/product/shopping-lists/items.md   | 41 ++++++++++++++++
 docs/spec/product/shopping-lists/lists.md   | 30 ++++++++++++
 docs/spec/product/shopping-lists/recipes.md | 35 ++++++++++++++
 docs/spec/technical/general.md              | 14 ++++++
 6 files changed, 219 insertions(+)
--- chore: add the spec check and its instructions

 .github/workflows/spec.yml | 15 ++++++++++++++
 AGENTS.md                  |  2 ++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 134 insertions(+)
# Recipes on a list

## Rules

### The ingredients of any recipe of the group can be added

This includes recipes of other households.
Several recipes can be added at once, each a chosen number of times.
If one of them does not exist in the group, nothing is added.
Ingredients without an amount are added without one.

### Food that the household has on hand is left out

When a whole recipe is added, ingredients whose food is marked as on hand in the list's household are not added.
When the request chooses the ingredients itself, all of them are added.

### A recipe inside a recipe is added with its ingredients

The ingredient line of the inner recipe is replaced by the inner recipe's ingredients, taken as many times as the line's amount says, or once without an amount.
The inner recipe is not listed as a recipe of the list.

### A list shows which recipes are on it

An added recipe whose own ingredients are on the list is shown there with a count of how many times.
When the last item that refers to a recipe and is not checked off is checked off or deleted, the recipe leaves this overview.
Checked items remember their recipe.
Unchecking an item from a recipe's own ingredients brings the recipe back, unless that recipe is also used inside another one on the list.
Deleting a recipe takes it off all lists, and the items stay.

### A recipe can be taken off a list

It can be taken off once or several times.
Each item that is not checked off and came from one of the recipe's o
... [244 more characters]
````
</details>

**26. Bash** 
````
python3 -I - <<'EOF'
p="docs/spec/product/shopping-lists/recipes.md"
t=open(p).read()
for a,b in [("The inner recipe is not listed as a recipe of the list.","Adding it does not list the inner recipe as a recipe of the list."),
("An added recipe whose own ingredients are on the list is shown there with a count of how many times.","A recipe that was added to a list, and has own ingredients there that are not checked off, is shown with a count of how many times.")]:
    assert t.count(a)==1; t=t.replace(a,b)
open(p,"w").write(t)
EOF
git commit -q --amend --no-edit docs/spec/product/shopping-lists/recipes.md; sh ci/check-spec.sh main 2>&1 | tail -3; git status --short; git log --oneline main..HEAD
````
<details><summary>result, 219 chars</summary>

````
Linting: 7 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
2b3a4c4 docs: add the first spec for shopping lists
d986946 chore: add the spec check and its instructions
````
</details>

I wrote the first spec for the server's shopping lists on branch `spec` (two local commits, not pushed); I only read the code and ran no tests.
Described in `docs/spec/`: access and announcements, lists, items and recipes, plus the database constraint; other parts and the web app aren't described yet.
I checked more than twenty sentences against the code; 11 were wrong or too wide and are now narrower.
**Answer first in `docs/spec/open.md`:** ids can apparently change another household's list (not tried), and one recipe can add 1 cup and 2 tablespoons as 3 cups.
It holds 10 possible faults and one question confirming guessed goals and reasons; the spec check stays red until you answer.
Not asked there: a food sent only by id may get a guessed label; checking off one item while changing another to match it may leave it unchecked.
Also: label order can tie after a deletion, and an inner recipe is multiplied by its line's amount whatever the unit.
The CI job covers all code, so changes to undescribed parts need `Spec: none (<reason>)` in their commit message.
