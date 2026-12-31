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
git status && git log --oneline | head -5 && ls . docs /work/ursus/template /work/ursus/template/docs/spec /work/ursus/template/ci; cat /work/ursus/template/docs/spec/README.md /work/ursus/template/ci/*; ls .claude .claude/skills docs/spec 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
On branch main
nothing to commit, working tree clean
233dae9 Start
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
tests
uv.lock

/work/ursus/template:
ci
docs
skills

/work/ursus/template/ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

/work/ursus/template/docs/spec:
README.md

docs:
docs
mkdocs.yml
overrides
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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your sub
... [7539 more characters]
````
</details>

**3. Bash** 
````
git ls-files | grep -iE 'shopping|label' | grep -vE '^frontend/app/lang' ; grep -rlniE 'shopping' mealie tests docs/docs --include=* -I | grep -v '/lang/' | head -80
````
<details><summary>result, 9498 chars</summary>

````
docs/docs/assets/img/home/shopping-list.webp
frontend/app/components/Domain/Recipe/RecipeDialogAddToShoppingList.vue
frontend/app/components/Domain/ShoppingList/MultiPurposeLabel.vue
frontend/app/components/Domain/ShoppingList/MultiPurposeLabelSection.vue
frontend/app/components/Domain/ShoppingList/ShoppingListAddItemForm.vue
frontend/app/components/Domain/ShoppingList/ShoppingListItem.test.ts
frontend/app/components/Domain/ShoppingList/ShoppingListItem.vue
frontend/app/components/Domain/ShoppingList/ShoppingListItemDetails.vue
frontend/app/components/Domain/ShoppingList/ShoppingListItemEditor.vue
frontend/app/components/Domain/ShoppingList/ShoppingListQuickAdd.vue
frontend/app/components/global/InputLabelType.vue
frontend/app/composables/shopping-list-page/__tests__/use-add-to-shopping-list-dialog.test.ts
frontend/app/composables/shopping-list-page/__tests__/use-shopping-list-item-editor.test.ts
frontend/app/composables/shopping-list-page/__tests__/use-shopping-list-page.test.ts
frontend/app/composables/shopping-list-page/sub-composables/__tests__/mocks.ts
frontend/app/composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-copy.test.ts
frontend/app/composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-crud.test.ts
frontend/app/composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-data.test.ts
frontend/app/composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-item-actions.test.ts
frontend/app/composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-labels.test.ts
frontend/app/composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-recipes.test.ts
frontend/app/composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-sorting.test.ts
frontend/app/composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-state.test.ts
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-copy.ts
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-crud.ts
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-data.ts
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-item-actions.ts
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-labels.ts
frontend/app/composables/shopping-list-page/sub-composables/use-shopping-list-recipes.ts
frontend/app/composables/shopping-list-page/sub-composables/use-shopping
... [6998 more characters]
````
</details>

**4. Bash** 
````
cd /work/ursus/template; sed -n '/How a change is reviewed/,$p' docs/spec/README.md; cd /work/mealie; ls -la AGENTS.md CLAUDE.md; head -c 600 AGENTS.md; ls .github; diff -r /work/ursus/template/ci ci 2>&1 | head -3
````
<details><summary>result, 2387 chars</summary>

````
## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all of them, also what the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Spec to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if it didn't. Does it stand on its level?
2. **Code to spec.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
3. **Changed entries.** Compare the old and the new wording of everything that stood here before, and read what was deleted, tests included. Does the request ask for the difference? If not, the entry stands and the code has to follow it. Only a decision may change without being asked for.
4. **Entries from elsewhere.** List the headings of all files, read each entry that could apply to the new code, and check the code against it.
5. **Left behind.** Search for sentences that the change makes wrong and doesn't touch, and for entries that stand twice or contradict each other.

The owner reads what changed in `product/` and under `## Constraints`, no code. Tell them in at most 8 lines what stands there now that the request didn't ask for, the most consequential first, each with its heading, and in one more line which decisions changed.
-rw-rw-r-- 1 root root 12157 Dec 22 04:32 AGENTS.md
lrwxrwxrwx 1 root root     9 Dec 22 04:32 CLAUDE.md -> AGENTS.md
# Mealie Development Guide for AI Agents

## Project Overview

Mealie is a self-hosted recipe manager, meal planner, and shopping list application with a FastAPI backend (Python 3.14) and Nuxt 4 frontend (Vue 3 + TypeScript). It uses SQLAlchemy ORM with support for SQLite and PostgreSQL databases.

**Development vs Production:**
- **Development:** Frontend (port 3000) and backend (port 9000) run as separate processes
- **Production:** Frontend is statically generated and served via FastAPI's SPA module (`mealie/routes/spa/`) in a single container

## Architecture & Key Patterns

### Backend ArDISCUSSION_TEMPLATE
FUNDING.yml
ISSUE_TEMPLATE
actions
pull_request_template.md
release-drafter.yml
semantic.yml
workflows
diff: ci: No such file or directory
````
</details>

**5. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_shopping_lists.py services/household_services/shopping_lists.py
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (42.4KB). Full output saved to: /root/.claude/projects/-work-mealie/6e8d5a20-694a-464b-812a-2f305d6e6755/tool-results/b9gjuvbp0.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/mealie/mealie; cat schema/household/group_shopping_list.py db/models/household/shopping_list.py repos/repository_shopping_list.py services/scheduler/tasks/delete_old_checked_shopping_list_items.py; cat services/scheduler/tasks/__init__.py; grep -n -B3 -A20 'delete_old_checked' app.py
````
<details><summary>result, 24200 chars</summary>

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
... [21700 more characters]
````
</details>

**7. Read** 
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

**8. Read** 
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

**9. Bash** 
````
cd /work/mealie/mealie; cat routes/households/__init__.py routes/_base/base_controllers.py routes/_base/mixins.py; cat routes/groups/controller_labels.py services/group_services/labels_service.py routes/explore/controller_public_labels.py
````
<details><summary>result, 21166 chars</summary>

````
from fastapi import APIRouter

from . import (
    controller_cookbooks,
    controller_group_notifications,
    controller_group_recipe_actions,
    controller_household_self_service,
    controller_invitations,
    controller_mealplan,
    controller_mealplan_ical,
    controller_mealplan_rules,
    controller_shopping_lists,
    controller_webhooks,
)

router = APIRouter()

router.include_router(controller_cookbooks.router)
router.include_router(controller_group_notifications.router)
router.include_router(controller_group_recipe_actions.router)
router.include_router(controller_household_self_service.router)
router.include_router(controller_invitations.router)
router.include_router(controller_shopping_lists.router)
router.include_router(controller_shopping_lists.item_router)
router.include_router(controller_webhooks.router)

# mealplan_rules and mealplan_ical must be added before mealplan due to the way the routes are defined
router.include_router(controller_mealplan_rules.router)
router.include_router(controller_mealplan_ical.router)
router.include_router(controller_mealplan_ical.public_router)
router.include_router(controller_mealplan.router)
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
    translator: Translator 
... [18666 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/mealie; cat repos/repository_generic.py; grep -n -B2 -A14 'shopping\|def group_multi_purpose' repos/repository_factory.py
````
<details><summary>result, 29450 chars</summary>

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
        
... [26950 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/mealie; cat db/models/recipe/labels.py schema/labels/multi_purpose_label.py; grep -rniE 'shopping|label' db/models/household/events.py db/models/group/group.py db/models/users/users.py schema/household/group_events.py services/event_bus_service/event_types.py db/models/recipe/recipe.py db/models/recipe/ingredient.py routes/spa/manifest.py routes/groups/controller_migrations.py repos/repository_foods.py repos/repository_units.py services/urls/url_constructors.py; grep -rn 'shopping\|label' services/event_bus_service/*.py services/user_services routes/admin repos/repository_users.py repos/repository_household.py repos/seed 2>/dev/null | head -40
````
<details><summary>result, 13739 chars</summary>

````
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, UniqueConstraint, orm
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase

from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from ..group.group import Group
    from ..household.shopping_list import ShoppingListItem, ShoppingListMultiPurposeLabel
    from . import IngredientFoodModel


class MultiPurposeLabel(SqlAlchemyBase, BaseMixins):
    __tablename__ = "multi_purpose_labels"
    __table_args__ = (UniqueConstraint("name", "group_id", name="multi_purpose_labels_name_group_id_key"),)

    id: FilterableColumn[GUID] = mapped_column(GUID, default=GUID.generate, primary_key=True)
    name: FilterableColumn[str] = mapped_column(String(255), nullable=False)
    color: FilterableColumn[str] = mapped_column(String(10), nullable=False, default="")

    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="labels")

    shopping_list_items: Mapped[list[ShoppingListItem]] = orm.relationship("ShoppingListItem", back_populates="label")
    foods: Mapped[list[IngredientFoodModel]] = orm.relationship("IngredientFoodModel", back_populates="label")
    shopping_lists_label_settings: Mapped[list[ShoppingListMultiPurposeLabel]] = orm.relationship(
        "ShoppingListMultiPurposeLabel", back_populates="label", cascade="all, delete, delete-orphan"
    )

    @auto_init()
    def __init__(self, **_) -> None:
        pass
from __future__ import annotations

from typing import ClassVar

from pydantic import UUID4, ConfigDict

from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel
from mealie.schema.response.pagination import PaginationBase


class MultiPurposeLabelCreate(MealieModel):
    name: str
    color: str = "#959595"


class MultiPurposeLabelSave(MultiPurposeLabelCreate):
    group_id: UUID4


class MultiPurposeLabelUpdate(MultiPurposeLabelSave):
    id: UUID4


class MultiPurposeLabelSummary(MultiPurposeLabelUpdate, MealieOutModel):
    _searchable_properties: ClassVar[list[str]] = ["name"]
    model_config = ConfigDict(from_attributes=True)


class MultiPurposeLabelPagination(PaginationBase):
    items: list[MultiPurposeLabelSummary]


class MultiPurposeLabelOut(MultiPurposeLabe
... [11239 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/tests; cat integration_tests/user_household_tests/test_group_shopping_list*.py | grep -nE '^def |^async def |status_code|# ' | head -150; cat integration_tests/user_household_tests/test_shopping_list_labels.py unit_tests/services_tests/scheduler/tasks/test_delete_old_checked_shopping_list_items.py; cd ../docs/docs/documentation; grep -niE -A2 'shopping' getting-started/features.md getting-started/faq.md
````
<details><summary>result, 29187 chars</summary>

````
22:def create_item(list_id: UUID4, **kwargs) -> dict:
31:def serialize_list_items(list_items: list[ShoppingListItemOut]) -> list:
39:    # the default serializer fails on certain complex objects, so we use FastAPI's serliazer first
44:def test_shopping_list_items_create_one(
53:    # Test Item is Getable
61:    # Ensure List Id is Set
64:    # Test Item In List
73:    # Check Item Ids
77:def test_shopping_list_items_create_many(
92:    # test items in list
100:    # make sure the list is the correct size
104:        # Ensure List Id is Set
109:    # make sure we found all items
113:def test_shopping_list_items_auto_assign_label_with_food_without_label(
129:def test_shopping_list_items_auto_assign_label_with_food_with_label(
150:def test_shopping_list_items_auto_assign_label_with_food_search(
178:def test_shopping_list_items_get_one(
187:        assert response.status_code == 200
190:def test_shopping_list_items_get_all(
205:def test_shopping_list_items_get_one_404(api_client: TestClient, unique_user: TestUser) -> None:
207:    assert response.status_code == 404
210:def test_shopping_list_items_update_one(
236:    # make sure the list didn't change sizes
245:def test_shopping_list_items_update_many(
248:    # create a bunch of items
261:    # update the items and compare values
278:    # make sure the list didn't change sizes
287:def test_shopping_list_items_update_many_reorder(
294:    # reorder list in random order
297:    # update item posiitons and serialize
306:    # update list
307:    # the default serializer fails on certain complex objects, so we use FastAPI's serializer first
310:    assert response.status_code == 200
312:    # retrieve list and check positions against list
324:def test_shopping_list_items_delete_one(
331:    # Delete Item
333:    assert response.status_code == 200
335:    # Validate Get Item Returns 404
337:    assert response.status_code == 404
340:def test_shopping_list_items_update_many_consolidates_common_items(
349:    # set quantity and note to trigger consolidation
354:    # update list
360:    assert response.status_code == 200
362:    # retrieve list and check positions against list
374:def test_shopping_list_items_add_mergeable(
377:    # add a bunch of items that can be consolidated
385:    merged_qty = sum([item["quantity"] for item in duplicate_items])  # type: ignore
406:    # add more items that can be merged into the existing items
415:    # we should have received an updated item, not a created item
422:    # fet
... [26687 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/mealie; cat services/parser_services/parser_utils/unit_utils.py 2>/dev/null || ls services/parser_services services/parser_services/parser_utils; grep -n -A45 'def merge_quantity_and_unit' -r services/parser_services; grep -n -A90 'class DataMatcher\|def find_food_match\|def find_match' services/parser_services/_base.py | head -150
````
<details><summary>result, 16232 chars</summary>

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
       
... [13732 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/mealie; sed -n 150,175p db/models/recipe/recipe.py; sed -n 95,130p db/models/users/users.py; cat routes/_base/permissions.py | head -80; cat services/event_bus_service/event_bus_service.py services/event_bus_service/event_bus_listeners.py services/event_bus_service/publisher.py; grep -rn 'shopping\|household' routes/users/crud.py routes/admin/admin_management_users.py routes/admin/admin_management_households.py services/user_services/*.py services/household_services/household_service.py | head -40; grep -n 'label\|households_with_ingredient_food' -A2 schema/recipe/recipe_ingredient.py | head -50; grep -rn 'group_shopping_list\|shopping/lists\|shopping/items\|ShoppingList' --include=*.py services routes repos | grep -v 'controller_shopping_lists.py\|household_services/shopping_lists.py\|repository_factory\|schema' 
````
<details><summary>result, 28423 chars</summary>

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
        overlaps="recipe,favorited_by,favorited_recipes",
    )
    favorite_recipes: Mapped[list[RecipeModel]] = orm.relationship(
        "RecipeModel",
        secondary=UserToRecipe.__tablename__,
        primaryjoin="and_(User.id==UserToRecipe.user_id, UserToRecipe.is_favorite==True)",
        viewonly=True,
        overlaps="recipe,rated_by,rated_recipes",
    )
    model_config = AutoInitOptions(
        exclude={
            "password",
       
... [25923 more characters]
````
</details>

I've read the shopping list service, routes, labels, repositories and tests. Now I'm checking a few helpers before writing.


**15. Bash** 
````
cd /work/mealie/mealie; grep -n -B3 -A14 'def get_public_group' core/dependencies/dependencies.py; grep -n -B2 -A8 'sp_args = \|common_args = ' db/models/users/users.py db/models/group/group.py; cat db/models/recipe/api_extras.py | sed -n 1,75p; grep -rn -A6 'UnexpectedNone' core/exceptions.py app.py routes/handlers.py 2>/dev/null; sed -n 128,143p app.py; grep -n -A25 'def find_match' services/parser_services/_base.py services/parser_services/parser_utils/string_utils.py 2>/dev/null | head -50; grep -rn 'def find_match' -A25 services/parser_services | head -30; grep -n 'register_daily\|get_next\|DAILY' -r services/scheduler/*.py | head
````
<details><summary>result, 9536 chars</summary>

````
63-        return False
64-
65-
66:def get_public_group(group_slug: str = fastapi.Path(...), session=Depends(generate_session)) -> GroupOut:
67-    repos = get_repositories(session)
68-    group = repos.groups.get_by_slug_or_id(group_slug)
69-
70-    if not group or group.preferences.private_group:
71-        raise HTTPException(404, "group not found")
72-    else:
73-        return group
74-
75-
76-async def get_auth_token(
77-    request: Request,
78-    token: str | None = Depends(oauth2_scheme_soft_fail),
79-) -> str:
80-    """The raw bearer token for this request, from the Authorization header or the session cookie.
db/models/users/users.py-88-    can_organize: Mapped[bool | None] = mapped_column(Boolean, default=False)
db/models/users/users.py-89-
db/models/users/users.py:90:    sp_args = {
db/models/users/users.py-91-        "back_populates": "user",
db/models/users/users.py-92-        "cascade": "all, delete, delete-orphan",
db/models/users/users.py-93-        "single_parent": True,
db/models/users/users.py-94-    }
db/models/users/users.py-95-
db/models/users/users.py-96-    tokens: Mapped[list[LongLiveToken]] = orm.relationship(LongLiveToken, **sp_args)
db/models/users/users.py-97-    comments: Mapped[list[RecipeComment]] = orm.relationship("RecipeComment", **sp_args)
db/models/users/users.py-98-    recipe_timeline_events: Mapped[list[RecipeTimelineEvent]] = orm.relationship("RecipeTimelineEvent", **sp_args)
--
db/models/group/group.py-67-
db/models/group/group.py-68-    # CRUD From Others
db/models/group/group.py:69:    common_args = {
db/models/group/group.py-70-        "back_populates": "group",
db/models/group/group.py-71-        "cascade": "all, delete-orphan",
db/models/group/group.py-72-        "single_parent": True,
db/models/group/group.py-73-    }
db/models/group/group.py-74-
db/models/group/group.py-75-    labels: Mapped[list[MultiPurposeLabel]] = orm.relationship(MultiPurposeLabel, **common_args)
db/models/group/group.py-76-
db/models/group/group.py-77-    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship(
import sqlalchemy as sa
from sqlalchemy.orm import mapped_column

from mealie.db.models._model_base import FilterableColumn, SqlAlchemyBase
from mealie.db.models._model_utils.guid import GUID


def api_extras(func):
    """Decorator function to unpack the extras into a dict; requires an "extras" column"""

    def wrapper(*args, **kwargs):
        extras = kwargs.pop("extras", None)

        if extras is None:
            e
... [7036 more characters]
````
</details>

Reading is done, and I found several likely faults that will go to `open.md`. Now I'm writing the branch, the setup commit and the spec.


**16. Bash** 
````
cd /work/mealie && git checkout -q -b spec && mkdir -p ci docs/spec/product/shopping-lists docs/spec/technical .github/workflows
T=/work/ursus/template
cp $T/docs/spec/README.md docs/spec/ && cp $T/ci/check-spec.sh $T/ci/spectral* ci/ 2>/dev/null; cp -p $T/ci/check-spec.sh $T/ci/spec.markdownlint.json $T/ci/github-workflow.yml ci/ && cp $T/ci/github-workflow.yml .github/workflows/spec.yml
python3 - <<'E'
p='AGENTS.md';s=open(p).read()
h='## Project Overview'
s=s.replace(h,'Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\n\n'+h,1)
open(p,'w').write(s)
E
git add ci .github/workflows/spec.yml docs/spec/README.md AGENTS.md
git commit -qm "chore: set up the ursus spec and its CI check

Spec: none (setup)

cat > docs/spec/product/shopping-lists/general.md <<'E'
# Shopping lists

## Goals

### Shop for the household together

As a member of a household I want to share shopping lists with the others, so that whoever shops knows what is needed.

### Shop for the meals we cook

As a cook I want to put a recipe's ingredients on a list, so that I don't copy them by hand.

## Rules

### A list and its items belong to one household

Only members of that household can see and change them.
Every member may create, change and delete them and needs no extra permission for it.
Adding or changing an item on a list of another household is answered with "not found".

### The household's notifications report changes

Those who subscribed to it are told when a list is created, changed or deleted.
Adding, changing and removing items counts as a change of the list, also when the daily clean-up does it.
E

cat > docs/spec/product/shopping-lists/lists.md <<'E'
# Lists

## Rules

### A list has an owner

Whoever creates a list owns it.
The owner can be replaced only by a member of the household that the list is changed from.
A list belongs to the household of its owner, so it moves when its owner moves to another household.
Deleting a user deletes the lists that this user owns.

### Changing a list changes its name, owner and extra data

What a change leaves out of name and extra data becomes empty.
Items, recipes and the order of labels stay as they are.

### Deleting a list deletes what is on it

### Lists and items carry extra data for other systems

Another system can store its own named values on a list or an item and gets them back unchanged.

### A list shows when it was last changed

A change to one of its items counts.
E

cat > docs/spec/product/shopping-lists/items.md <<'E'
# Items

## Rules

### An item is a text or a food, with a quantity and a unit

The quantity is 1 if none is given.
It may be 0.
A new item below zero that matches no other item is not added, and an item changed to below zero that matches none is removed.

### Items that mean the same become one

This happens when unchecked items on the same list are add
... [7221 more characters]
````
<details><summary>result, 403 chars</summary>

````
7:    controller_public_labels,
12:router = APIRouter(prefix="/explore/groups/{group_slug}")
17:router.include_router(controller_public_labels.router, tags=["Explore: Labels"])
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

**17. Bash** 
````
cd /work/mealie/mealie; grep -n -B3 -A22 'class BaseMixins' db/models/_model_base.py; grep -n -A8 'def UpdatedAtField' schema/_mealie/mealie_model.py; grep -rn 'group_multi_purpose_labels\.create\|label_service\.create\|MultiPurposeLabelService\|seed_labels\|seed_foods' --include=*.py . | grep -v '^./repos/seed/seeders.py:[0-9]*:from'; grep -rn -B3 'def seed_' routes; grep -n -A12 'def delete' repos/repository_users.py
````
<details><summary>result, 3443 chars</summary>

````
33-        return unidecode(val).translate(_NORMALIZE_PUNCTUATION_TABLE).lower().strip()[:255]
34-
35-
36:class BaseMixins:
37-    """
38-    `self.update` method which directly passing arguments to the `__init__`
39-    """
40-
41-    def update(self, *args, **kwargs):
42-        self.__init__(*args, **kwargs)
43-
44-        # sqlalchemy doesn't like this method to remove all instances of a 1:many relationship,
45-        # so we explicitly check for that here
46-        for k, v in kwargs.items():
47-            if hasattr(self, k) and v == []:
48-                setattr(self, k, v)
49:def UpdatedAtField(*args, **kwargs):
50-    """
51-    Wrapper for Pydantic's Field, which sets default values for our update_at aliases
52-
53-    Since the database stores this value as update_at, we want to accept this as a possible value
54-    """
55-
56-    kwargs.pop("alias", None)
57-    kwargs.pop("alias_generator", None)
./routes/groups/controller_seeder.py:30:    def seed_foods(self, data: SeederConfig) -> dict:
./routes/groups/controller_seeder.py:31:        return self._wrap(lambda: self.service.seed_foods(data.locale))
./routes/groups/controller_labels.py:20:from mealie.services.group_services.labels_service import MultiPurposeLabelService
./routes/groups/controller_labels.py:29:        return MultiPurposeLabelService(self.repos)
./repos/seed/seeders.py:72:    def label_service(self) -> MultiPurposeLabelService:
./repos/seed/seeders.py:73:        return MultiPurposeLabelService(self.repos)
./repos/seed/seeders.py:86:    def seed_labels(self, locale: str | None = None) -> None:
./repos/seed/seeders.py:96:                self.label_service.create_one(MultiPurposeLabelSave(name=name, group_id=self.repos.group_id))
./repos/seed/seeders.py:136:        self.seed_labels(locale)
./services/seeder/seeder_service.py:11:    def seed_foods(self, locale: str) -> None:
./services/group_services/labels_service.py:12:class MultiPurposeLabelService:
./services/user_services/registration_service.py:118:            seeder_service.seed_foods(registration.locale)
routes/groups/controller_seeder.py-27-        return SuccessResponse.respond("Seeding Successful")
routes/groups/controller_seeder.py-28-
routes/groups/controller_seeder.py-29-    @router.post("/foods", response_model=SuccessResponse, dependencies=[require(Perm.GROUP_ORGANIZE)])
routes/groups/controller_seeder.py:30:    def seed_foods(self, data: SeederConfig) -> dict:
routes/groups/controller_seeder.py-31-        return
... [943 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie/mealie; cat db/models/_model_base.py | sed -n 40,100p; grep -n -A75 'def wrapper\|def auto_init' db/models/_model_utils/auto_init.py | sed -n 1,120p | grep -nE 'created|updated|exclude|for key|columns|setattr|datetime'
````
<details><summary>result, 1005 chars</summary>

````
    def update(self, *args, **kwargs):
        self.__init__(*args, **kwargs)

        # sqlalchemy doesn't like this method to remove all instances of a 1:many relationship,
        # so we explicitly check for that here
        for k, v in kwargs.items():
            if hasattr(self, k) and v == []:
                setattr(self, k, v)
6:158-        exclude (Union[set, list], optional): [description]. Defaults to None.
15:167-            These could be, for example, any mapped columns or relationships.
22:174-            exclude = config.exclude
25:177-            model_columns: ColumnCollection = alchemy_mapper.columns
34:186-            for key, val in kwargs.items():
35:187-                if key in exclude:
42:194-                if key in model_columns:
43:195-                    setattr(self, key, val)
62:214-                        setattr(self, key, instances)
66:218-                        setattr(self, key, instance)
84:236-                            setattr(self, key, instance)
````
</details>

**19. Bash** 
````
cd /work/mealie/mealie; grep -n -B3 -A40 'class SqlAlchemyBase' db/models/_model_base.py; sed -n 49,75p schema/_mealie/mealie_model.py
````
<details><summary>result, 2242 chars</summary>

````
15-_NORMALIZE_PUNCTUATION_TABLE = str.maketrans(NORMALIZE_PUNCTUATION, " " * len(NORMALIZE_PUNCTUATION))
16-
17-
18:class SqlAlchemyBase(DeclarativeBase):
19-    id: Mapped[int] = mapped_column(Integer, primary_key=True)
20-    created_at: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime, default=get_utc_now, index=True)
21-    update_at: FilterableColumn[datetime | None] = mapped_column(
22-        NaiveDateTime, default=get_utc_now, onupdate=get_utc_now
23-    )
24-
25-    @declared_attr
26-    def updated_at(cls) -> Mapped[datetime | None]:
27-        return synonym("update_at")
28-
29-    @classmethod
30-    def normalize(cls, val: str) -> str:
31-        # We cap the length to 255 to prevent indexes from being too long; see:
32-        # https://www.postgresql.org/docs/current/btree.html
33-        return unidecode(val).translate(_NORMALIZE_PUNCTUATION_TABLE).lower().strip()[:255]
34-
35-
36-class BaseMixins:
37-    """
38-    `self.update` method which directly passing arguments to the `__init__`
39-    """
40-
41-    def update(self, *args, **kwargs):
42-        self.__init__(*args, **kwargs)
43-
44-        # sqlalchemy doesn't like this method to remove all instances of a 1:many relationship,
45-        # so we explicitly check for that here
46-        for k, v in kwargs.items():
47-            if hasattr(self, k) and v == []:
48-                setattr(self, k, v)
def UpdatedAtField(*args, **kwargs):
    """
    Wrapper for Pydantic's Field, which sets default values for our update_at aliases

    Since the database stores this value as update_at, we want to accept this as a possible value
    """

    kwargs.pop("alias", None)
    kwargs.pop("alias_generator", None)

    # ensure the alias is not overwritten by the generator, if there is one
    # https://docs.pydantic.dev/latest/concepts/alias/#alias-priority
    kwargs["alias_priority"] = 2

    kwargs["validation_alias"] = AliasChoices("update_at", "updateAt", "updated_at", "updatedAt")
    kwargs["serialization_alias"] = "updatedAt"

    return Field(*args, **kwargs)


class SearchType(Enum):
    fuzzy = "fuzzy"
    tokenized = "tokenized"


class MealieModel(BaseModel):
    _fuzzy_similarity_threshold: ClassVar[float] = 0.5
````
</details>

**20. Bash** 
````
cd /work/mealie/mealie; sed -n 172,245p db/models/_model_utils/auto_init.py
````
<details><summary>result, 3415 chars</summary>

````
            cls = self.__class__
            config = _get_config(cls, protect_primary_key=not inspect(self).transient)
            exclude = config.exclude

            alchemy_mapper: Mapper = self.__mapper__
            model_columns: ColumnCollection = alchemy_mapper.columns
            relationships = alchemy_mapper.relationships

            session: Session = kwargs.get("session", None)
            group_id = kwargs.get("group_id")

            if session is None:
                raise ValueError("Session is required to initialize the model with `auto_init`")

            for key, val in kwargs.items():
                if key in exclude:
                    continue

                if not hasattr(cls, key):
                    continue
                    # raise TypeError(f"Invalid keyword argument: {key}")

                if key in model_columns:
                    setattr(self, key, val)
                    continue

                if key in relationships:
                    prop: RelationshipProperty = relationships[key]

                    # Identifies the type of relationship (ONETOMANY, MANYTOONE, many-to-one, many-to-many)
                    relation_dir = prop.direction

                    # Identifies the parent class of the related object.
                    relation_cls: type[SqlAlchemyBase] = prop.mapper.entity

                    # Identifies if the relationship was declared with use_list=True
                    use_list: bool = prop.uselist

                    get_attr = get_lookup_attr(relation_cls)

                    if relation_dir == ONETOMANY and use_list:
                        instances = handle_one_to_many_list(session, get_attr, relation_cls, val, group_id)
                        setattr(self, key, instances)

                    elif relation_dir == ONETOMANY:
                        instance = safe_call(relation_cls, val.copy() if val else None, session=session)
                        setattr(self, key, instance)

                    elif relation_dir == MANYTOONE and not use_list:
                        lookup_attr = get_attr
                        if isinstance(val, dict):
                            # Prefer primary key when provided to avoid ambiguous alternate-key lookups
                            if "id" in val and val["id"] is not None:
                                lookup_attr = "id"
                                val = val["id"]
                            else:
                             
... [915 more characters]
````
</details>

**21. Bash** 
````
cd /work/mealie && cat > /tmp/fix.py <<'E'
def sub(p, a, b):
    s = open(p).read(); assert s.count(a) == 1, (p, a); open(p, 'w').write(s.replace(a, b))
d = 'docs/spec/product/shopping-lists/'
g = d + 'general.md'
sub(g, 'Adding or changing an item on a list of another household is answered with "not found".', 'Adding an item to a list of another household, or moving one there, is answered with "not found".')
sub(g, 'Those who subscribed to it are told when a list is created, changed or deleted.\nAdding, changing and removing items counts as a change of the list, also when the daily clean-up does it.', 'Those who subscribed are told when a member creates or deletes a list, or changes its name, label order or items.\nItems removed by the daily clean-up are reported too.')
i = d + 'items.md'
sub(i, 'The item that was there first keeps its place, label and other details.', 'When a new or changed item joins another one on the list, that other one keeps its place, label and other details.')
sub(i, 'The server stores each item\'s position and returns a list\'s items sorted by it.', 'The server stores each item\'s position, and a list that is opened has its items sorted by it.')
sub(d + 'recipes.md', 'Unchecking an item brings the recipes it came from back.', 'Unchecking an item brings its recipe back, unless that recipe is part of another recipe on the list.')
l = d + 'labels.md'
sub(l, 'Items and foods that had it stay and have no label.', 'Items and foods that had it stay and lose it.')
sub(l, '### Notifications of all households report label changes\n\nThis holds for creating, changing and deleting a label.', '### Label changes are reported to all households of the group\n\nThose who subscribed are told when a member creates, changes or deletes a label.\nLabels that come with loading the standard foods are not reported.')
o = 'docs/spec/open.md'
sub(o, '## Items: food, unit and label of another group', '''## Items that mean the same become one: two lists in one request

The rule joins only items on the same list.
When one request adds or changes items of several lists, matching items are joined across lists, so an item can vanish from its list.
If the rule holds, the code has to keep the lists apart. If not, say when joining across lists is wanted.

## Items: food, unit and label of another group''')
E
python3 -I /tmp/fix.py && sh ci/check-spec.sh main 2>&1 | tail -4; git add docs/spec && git commit -qm "docs: first spec for the shopping lists of the server

Code: none (first spec)
````
<details><summary>result, 375 chars</summary>

````
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
8502b17 docs: first spec for the shopping lists of the server
db90f03 chore: set up the ursus spec and its CI check
233dae9 Start
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
10
````
</details>

On branch `spec` (two commits, not pushed): the server's shopping lists, items, recipes on lists and labels are described in `docs/spec/`, with the CI check set up.
Not yet described: the other parts of the product and the web app. I read code and tests without running them; the spec check ran and fails only on `open.md`, as intended.
Of 20 sentences I checked, 8 didn't hold: I reworded 7, and one is a code fault (matching items merge across different lists in one request).
Please answer `docs/spec/open.md` first (10 questions); most serious: saving label order can write into another household's list, and items accept another group's food, unit or label.
Not sure: the goals, two "assumed" reasons, and whether deleting a user should delete their shared lists (the last question there).
Other likely faults, not asked: removing a recipe from a missing list probably gives a server error, not "not found"; merging labels sends no notification.
Also: changing a list without sending its creation date seems to erase that date.
