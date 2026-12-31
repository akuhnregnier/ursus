# 0-2 / adopt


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
git status --short | head; git log --oneline | head -5; git branch -a; ls; ls -a /work/ursus/template; find /work/ursus/template -type f; ls docs AGENTS.md .github/workflows
````
<details><summary>result, 917 chars</summary>

````
8fcf3f6 Start
* main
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
.
..
ci
docs
skills
/work/ursus/template/skills/ursus-adopt/SKILL.md
/work/ursus/template/skills/ursus-audit/SKILL.md
/work/ursus/template/skills/ursus-sync/SKILL.md
/work/ursus/template/docs/spec/README.md
/work/ursus/template/ci/spec.markdownlint.json
/work/ursus/template/ci/check-spec.sh
/work/ursus/template/ci/github-workflow.yml
AGENTS.md

.github/workflows:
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
stale.yml
test-backend.yml
test-frontend.yml

docs:
docs
mkdocs.yml
overrides
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/*; cat /work/mealie/AGENTS.md | head -20; ls -la /work/mealie/CLAUDE.md /work/mealie/.claude /work/mealie/.claude/skills
````
<details><summary>result, 12575 chars</summary>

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
... [10075 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; grep -rli -E "shopping" mealie tests --include=* -I | grep -v -E "lang/messages|__pycache__"; 
````
<details><summary>result, 3759 chars</summary>

````
mealie/routes/households/controller_shopping_lists.py
mealie/routes/households/__init__.py
mealie/routes/spa/manifest.py
mealie/routes/groups/controller_labels.py
mealie/schema/recipe/recipe_ingredient.py
mealie/schema/analytics/analytics.py
mealie/schema/household/group_shopping_list.py
mealie/schema/household/group_events.py
mealie/schema/household/__init__.py
mealie/db/models/recipe/api_extras.py
mealie/db/models/recipe/labels.py
mealie/db/models/recipe/recipe.py
mealie/db/models/group/group.py
mealie/db/models/household/shopping_list.py
mealie/db/models/household/__init__.py
mealie/db/models/household/events.py
mealie/db/models/users/users.py
mealie/db/fixes/fix_migration_data.py
mealie/repos/repository_shopping_list.py
mealie/repos/repository_foods.py
mealie/repos/repository_units.py
mealie/repos/repository_factory.py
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
mealie/app.py
mealie/services/household_services/shopping_lists.py
mealie/services/analytics/service_analytics.py
mealie/services/backups_v2/alchemy_exporter.py
mealie/services/group_services/labels_service.py
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py
mealie/services/scheduler/tasks/__init__.py
mealie/services/urls/url_constructors.py
mealie/services/event_bus_service/event_types.py
tests/data/html/detroit-style-pepperoni-pizza.html
tests/data/html/jam-roly-poly-with-custard.html
tests/data/html/carottes-rapps-with-rice-and-sunflower-seeds.html
tests/data/html/healthy-pasta-bake-60759.html
tests/data/html/nutty-umami-noodles-with-scallion-brown-butter-and-snow-peas-recipe.html
tests/data/html/schinken-kase-waff
... [1259 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_shopping_lists.py; cat services/household_services/shopping_lists.py
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (42.4KB). Full output saved to: /root/.claude/projects/-work-mealie/34b2128e-7ce2-4dac-9024-e75e11c51942/tool-results/b8a76yt2v.txt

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
cd /work/mealie/mealie; cat schema/household/group_shopping_list.py db/models/household/shopping_list.py repos/repository_shopping_list.py services/scheduler/tasks/delete_old_checked_shopping_list_items.py; cat services/group_services/labels_service.py routes/groups/controller_labels.py; grep -n -i shopping -B3 -A3 repos/repository_factory.py app.py
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (38.6KB). Full output saved to: /root/.claude/projects/-work-mealie/34b2128e-7ce2-4dac-9024-e75e11c51942/tool-results/b3fqe38uw.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/34b2128e-7ce2-4dac-9024-e75e11c51942/tool-results/b8a76yt2v.txt"
}
````
<details><summary>result, 47369 chars</summary>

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
... [44869 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/34b2128e-7ce2-4dac-9024-e75e11c51942/tool-results/b3fqe38uw.txt"
}
````
<details><summary>result, 43050 chars</summary>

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
... [40550 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/mealie; cat repos/repository_generic.py | sed -n 1,520p
````
<details><summary>result, 19687 chars</summary>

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
        
... [17187 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/mealie; cat routes/_base/base_controllers.py routes/_base/mixins.py; cat routes/_base/permissions.py; cat routes/households/__init__.py
````
<details><summary>result, 14929 chars</summary>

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
... [12429 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/mealie; cat services/parser_services/parser_utils/unit_utils.py; sed -n 1,200p schema/recipe/recipe_ingredient.py; sed -n '/class RecipeIngredientBase/,+5p;/def _format_quantity_for_display\|def _format_display\|def update_display_properties\|def auto_display/,+40p' schema/recipe/recipe_ingredient.py; cat services/scheduler/tasks/__init__.py; grep -n -B3 -A8 "checked_list\|delete_old_checked" app.py
````
<details><summary>result, 16696 chars</summary>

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
       
... [14196 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/mealie; grep -rn -i "shopping" services/event_bus_service/ db/models/household/events.py schema/household/group_events.py services/group_services services/household_services services/user_services services/recipe routes/users routes/admin routes/households/controller_household* routes/recipe db/models/users/users.py db/models/recipe/recipe.py db/models/group/group.py repos/repository_foods.py repos/repository_units.py repos/repository_recipes.py repos/repository_users.py ; grep -rn "data_matcher\|food_match" services/parser_services/_base.py
````
<details><summary>result, 20373 chars</summary>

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
db/models/household/events.py:35:    shopping_list_created: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
db/models/household/events.py:36:    shopping_list_updated: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
db/models/household/events.py:37:    shopping_list_deleted: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
schema/household/group_events.py:37:    shopping_list_created: bool = False
schema/household/group_events.py:38:    shopping_list_updated: bool = False
schema/household/group_events.py:39:    shopping_list_deleted: bool = False
services/group_services/labels_service.py:3:from mealie.schema.household.group_shopping_list import ShoppingListMultiPurposeLabelCreate
services/group_services/labels_service.py:17:    def _update_shopping_list_label_references(self, new_labels: list[MultiPurpos
... [17873 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/mealie; grep -n "class HouseholdRepositoryGeneric" -B2 -A40 repos/repository_generic.py; cat services/event_bus_service/event_bus_service.py services/event_bus_service/event_bus_listeners.py services/event_bus_service/publisher.py; sed -n 90,130p services/parser_services/_base.py; grep -n -A12 "sp_args\b" db/models/users/users.py | head -30; grep -n -A10 "common_args\|def __init__" db/models/group/group.py | head -40; sed -n 150,175p db/models/recipe/recipe.py
````
<details><summary>result, 21819 chars</summary>

````
557-
558-
559:class HouseholdRepositoryGeneric[Schema: MealieModel, Model: SqlAlchemyBase](RepositoryGeneric[Schema, Model]):
560-    def __init__(
561-        self,
562-        session: Session,
563-        primary_key: str,
564-        sql_model: type[Model],
565-        schema: type[Schema],
566-        *,
567-        group_id: UUID4 | None | NotSet,
568-        household_id: UUID4 | None | NotSet,
569-    ) -> None:
570-        super().__init__(session, primary_key, sql_model, schema)
571-        if isinstance(group_id, NotSet):
572-            raise ValueError("group_id must be set")
573-        self._group_id = group_id or None
574-
575-        if isinstance(household_id, NotSet):
576-            raise ValueError("household_id must be set")
577-        self._household_id = household_id or None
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
        r
... [19319 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/tests; cat integration_tests/user_household_tests/test_group_shopping_list_items.py | grep -n "def test\|^ *#\|assert.*404\|403" ; grep -n "def test\|\"\"\"\|^ *#\|status_code == 4" integration_tests/user_household_tests/test_group_shopping_lists.py integration_tests/user_household_tests/test_shopping_list_labels.py unit_tests/services_tests/scheduler/tasks/test_delete_old_checked_shopping_list_items.py unit_tests/schema_tests/test_shopping_list_ingredient.py
````
<details><summary>result, 24019 chars</summary>

````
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
312:    # retrieve list and check positions against list
324:def test_shopping_list_items_delete_one(
331:    # Delete Item
335:    # Validate Get Item Returns 404
337:    assert response.status_code == 404
340:def test_shopping_list_items_update_many_consolidates_common_items(
349:    # set quantity and note to trigger consolidation
354:    # update list
362:    # retrieve list and check positions against list
374:def test_shopping_list_items_add_mergeable(
377:    # add a bunch of items that can be consolidated
406:    # add more items that can be merged into the existing items
415:    # we should have received an updated item, not a created item
422:    # fetch the list and make sure we have the correct number of items
431:def test_shopping_list_items_update_mergable(
434:    # update every other item so it merges into the previous item
449:    # check that every other item was updated, and its quantity matches the sum of itself and the previous item
459:    # confirm the number of items on the list matches
468:    # update two of the items so th
... [21519 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie; grep -rn -i "shopping" docs/docs --include=*.md | grep -v "api-usage" | head -60
````
<details><summary>result, 17468 chars</summary>

````
docs/docs/documentation/getting-started/faq.md:10:    You might have noticed that scaling up a recipe or making a shopping list doesn't by default handle the ingredients in a way you might expect. Depending on your settings, scaling up might yield things like `2 1 cup broth` instead of `2 cup broth`. And, making shopping lists from recipes that have shared ingredients can yield multiple lines of the same ingredient. **But**, Mealie has a mechanism to intelligently handle ingredients and make your day better. How?
docs/docs/documentation/getting-started/faq.md:37:    Scaling up this recipe or adding it to a Shopping List will now smartly take care of ingredient amounts and duplicate combinations.
docs/docs/documentation/getting-started/usage/backups-and-restoring.md:33:    If for some reason the restore does not succeed, you can review the logs of what the issue may be, download the backup .ZIP and edit the contents of database.json to potentially resolve the issue. For example, if you receive an error restoring 'shopping-list' you can edit out the contents of that list while allowing other sections to restore. If you would like any assistance on this, reach out over Discord.
docs/docs/documentation/getting-started/features.md:92:Each recipe on your meal plan has its own serving size, which you can adjust right from the planner without changing the recipe itself. When you add a day or the whole plan to a shopping list, the ingredient quantities follow the serving sizes you've planned, and opening a recipe from the planner shows it at that size too.
docs/docs/documentation/getting-started/features.md:125:## Shopping Lists
docs/docs/documentation/getting-started/features.md:127:The shopping lists feature is a great way to keep track of what you need to buy for your next meal. You can add items directly to the shopping list or link a recipe and all of it's ingredients to track meals during the week.
docs/docs/documentation/getting-started/features.md:129:Managing shopping lists can be done from the Sidebar > Shopping Lists.
docs/docs/documentation/getting-started/features.md:133:- See items already on the Shopping List
docs/docs/documentation/getting-started/features.md:143:    If you accidentally checked off an item, you can uncheck it by expanding 'items checked' and unchecking it. This will add it back to the Shopping List.
docs/docs/documentation/getting-started/features.md:151:[Shopping List Demo](https://demo.mealie.io/shopping-lists){ .md-button .md-but
... [14968 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; sed -n 120,150p docs/docs/documentation/getting-started/features.md; grep -rn "group_multi_purpose_labels\b\|MultiPurposeLabelService" mealie --include=*.py | grep -v "^mealie/repos/repository_factory.py"; grep -n "standard_unit\|standard_quantity" -B3 -A3 mealie/schema/recipe/recipe_ingredient.py | sed -n 1,80p; grep -n "def auto_display\|def update_display\|def format_display\|def post_validate\|model_validator" -A8 mealie/schema/recipe/recipe_ingredient.py | sed -n 1,80p
````
<details><summary>result, 5243 chars</summary>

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


mealie/routes/explore/controller_public_labels.py:17:        return self.repos.group_multi_purpose_labels
mealie/routes/groups/controller_labels.py:20:from mealie.services.group_services.labels_service import MultiPurposeLabelService
mealie/routes/groups/controller_labels.py:29:        return MultiPurposeLabelService(self.repos)
mealie/routes/groups/controller_labels.py:36:        return self.repos.group_multi_purpose_labels
mealie/repos/seed/seeders.py:13:from mealie.services.group_services.labels_service import MultiPurposeLabelService
mealie/repos/seed/seeders.py:72:    def label_service(self) -> MultiPurposeLabelService:
mealie/repos/seed/seeders.py:73:        return MultiPurposeLabelService(self.repos)
mealie/repos/seed/seeders.py:81:        return self.repos.group_multi_purpose_labels.get_one(value, "name")
mealie/repos/seed/seeders.py:88:        seen_label_names = {label.name for label in self.repos.group_multi_purpose_labels.get_all()}
mealie/services/household_services/shopping_lists.py:710:        labels = self.repos.group_multi_purpose_labels.page_all(
mealie/services/group_services/labels_service.py:12:class MultiPurposeLabelService:
mealie/servi
... [2743 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie; sed -n 110,177p tests/integration_tests/user_household_tests/test_group_shopping_list_items.py; sed -n 1709,1760p tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n "def get_current_user" -A45 mealie/core/dependencies/dependencies.py; grep -n "delete_one\|def delete_user\|household" mealie/routes/admin/admin_management_users.py mealie/routes/users/crud.py | head -30; grep -n "households_with_ingredient_food" -B3 -A8 mealie/schema/recipe/recipe_ingredient.py | head -40; grep -n "daily\|DAILY_SCHEDULE" mealie/services/scheduler/scheduler_service.py mealie/core/settings/settings.py
````
<details><summary>result, 10510 chars</summary>

````
    assert not created_item_ids


def test_shopping_list_items_auto_assign_label_with_food_without_label(
    api_client: TestClient, unique_user: TestUser, shopping_list: ShoppingListOut
):
    database = unique_user.repos
    food = database.ingredient_foods.create(IngredientFoodSave(name=random_string(10), group_id=unique_user.group_id))

    item = create_item(shopping_list.id, food_id=str(food.id))
    response = api_client.post(api_routes.households_shopping_items, json=item, headers=unique_user.token)
    as_json = utils.assert_deserialize(response, 201)
    assert len(as_json["createdItems"]) == 1

    item_out = ShoppingListItemOut.model_validate(as_json["createdItems"][0])
    assert item_out.label_id is None
    assert item_out.label is None


def test_shopping_list_items_auto_assign_label_with_food_with_label(
    api_client: TestClient, unique_user: TestUser, shopping_list: ShoppingListOut
):
    database = unique_user.repos
    label = database.group_multi_purpose_labels.create({"name": random_string(10), "group_id": unique_user.group_id})
    food = database.ingredient_foods.create(
        IngredientFoodSave(name=random_string(10), group_id=unique_user.group_id, label_id=label.id)
    )

    item = create_item(shopping_list.id, food_id=str(food.id))
    response = api_client.post(api_routes.households_shopping_items, json=item, headers=unique_user.token)
    as_json = utils.assert_deserialize(response, 201)
    assert len(as_json["createdItems"]) == 1

    item_out = ShoppingListItemOut.model_validate(as_json["createdItems"][0])
    assert item_out.label_id == label.id
    assert item_out.label
    assert item_out.label.id == label.id


@pytest.mark.parametrize("use_fuzzy_name", [True, False])
def test_shopping_list_items_auto_assign_label_with_food_search(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_list: ShoppingListOut,
    use_fuzzy_name: bool,
):
    database = unique_user.repos
    label = database.group_multi_purpose_labels.create({"name": random_string(10), "group_id": unique_user.group_id})
    food = database.ingredient_foods.create(
        IngredientFoodSave(name=random_string(20), group_id=unique_user.group_id, label_id=label.id)
    )

    item = create_item(shopping_list.id)
    name = food.name
    if use_fuzzy_name:
        name = name + random_string(2)
    item["note"] = name

    response = api_client.post(api_routes.households_shopping_items, json=item, headers=unique_user.token)
    as_json = ut
... [8010 more characters]
````
</details>

**18. MarkChapter** 
````
{
 "title": "Writing the spec"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**19. Bash** 
````
git checkout -q -b spec && T=/work/ursus/template && mkdir -p docs/spec/product/shopping-lists docs/spec/technical ci && cp $T/docs/spec/README.md docs/spec/ && cp $T/ci/* ci/ && cp $T/ci/github-workflow.yml .github/workflows/spec.yml && python3 -I - <<'E'
p='AGENTS.md'; s=open(p).read()
s=s.replace("## Project Overview","Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\n\n## Project Overview",1)
open(p,'w').write(s)
E
git add ci docs/spec/README.md .github/workflows/spec.yml AGENTS.md && git commit -qm "chore: set up the ursus spec

Spec: none (setup)

cat > docs/spec/product/shopping-lists/general.md <<'E'
# Shopping lists

## Goals

As a cook I want to keep track of what I need to buy for my next meals, so that nothing is missing when I cook.

## Rules

### A household shares its shopping lists

Every signed-in member of a household can see, create, change and delete its lists and their items, also through apps that act for them.
No extra permission is needed.

### Other households stay out

Members of another household, also of the same group, cannot read, rename or delete a list.
They cannot read, add, change or delete its items.

### Notifiers hear about changes

Creating, renaming and deleting a list is announced to the notifiers of the list's household that subscribe to it.
Added, changed and removed items are announced to them as updates of their list, also when a recipe or the daily clean-up causes them.
E

cat > docs/spec/product/shopping-lists/lists.md <<'E'
# Lists

## Goals

As a shopper I want a list to be sorted the way I walk through the shop, so that I don't go back and forth.

## Rules

### A list belongs to one member

Whoever creates a list owns it, and the list is in the household of its owner.
Ownership can be handed only to a member of the household of whoever hands it over.

### A list follows its owner

When the owner moves to another household, the list moves with them.
When the owner's account is deleted, the list and its items are deleted too.

### A change replaces the list's details

A change of a list states its name, owner and extra fields anew.
A name or extra field that is left out is cleared.

### Deleting a list deletes what is on it

Its items are gone with it.

### Every list has its own order of labels

A new list starts with all labels of the group in alphabetical order.
A label that is created later is added to every list of the group.
The order can be changed for each list by itself.

### Integrations can keep their own data

Lists and items take extra fields that other systems set and read back.
On items this holds as long as the item is not merged with another.
E

cat > docs/spec/product/shopping-lists/items.md <<'E'
# Items

## Goals

As a shopper I want the same thing to stand on the list once with its whole amount, so that I buy it in one go and in the right 
... [7853 more characters]
````
<details><summary>result, 264 chars</summary>

````
docs/spec:
README.md
open.md
product
technical

docs/spec/product:
shopping-lists

docs/spec/product/shopping-lists:
general.md
items.md
lists.md
recipes.md

docs/spec/technical:
general.md
shopping-lists.md
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
````
</details>

**20. Bash** 
````
cd /work/mealie; cat mealie/db/models/recipe/api_extras.py | sed -n 1,75p; grep -n "def delete\b\|def delete(" -A25 mealie/repos/repository_users.py
````
<details><summary>result, 3421 chars</summary>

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
56:    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
57-        if settings.IS_DEMO:
58-            user_to_delete = self.get_one(value, match_key)
59-            if user_to_delete and user_to_delete.is_default_user:
60-                # do not update the default user in demo mode
61-                return user_to_delete
62-
63-        self._reassign_recipes(self._query_one(value, match_key))
64-        entry =
... [921 more characters]
````
</details>

**21. Bash** 
````
python3 -I - <<'E'
def sub(f,a,b):
    p='docs/spec/'+f; s=open(p).read(); assert a in s,(f,a); open(p,'w').write(s.replace(a,b,1))
g='product/shopping-lists/general.md'
sub(g,"They cannot read, add, change or delete its items.\n","They cannot read, add, change or delete its items through the list.\nThe group's shared foods, units and labels still reach into every list.\n\n### Items follow the group's foods, units and labels\n\nWhen two foods, units or labels are merged, items on all lists of the group move to the one that stays.\nDeleting a label takes it off the items.\n")
sub(g,"Added, changed and removed items are announced to them as updates of their list, also when a recipe or the daily clean-up causes them.","Items that are added, changed or removed on a list, by hand, by a recipe or by the daily clean-up, are announced to them as updates of that list.")
l='product/shopping-lists/lists.md'
sub(l,"When the owner's account is deleted, the list and its items are deleted too.\n","")
i='product/shopping-lists/items.md'
sub(i,"A label that is sent with an item is kept.","A new item keeps a label that is sent with it.")
r='product/shopping-lists/recipes.md'
sub(r,"A recipe that is used as an ingredient adds its own ingredients instead, at any depth, multiplied by the amount it is used in.","A recipe that is used as an ingredient adds its own ingredients instead, at any depth.\nThey are multiplied by the amount it is used in, or taken once if it has none.")
sub(r,"Unchecking an item brings its recipe back, unless that recipe is also part of another recipe on the list.","Unchecking an item brings back its recipe if it had left, unless that recipe is also part of another recipe on the list.\nIt comes back with the highest number of times that its unchecked items know.")
sub(r,"Taking a recipe off, once or several times, lowers the unchecked items by what its own ingredient lines brought, for food that is not marked as on hand.","Taking a recipe off, once or several times, lowers the unchecked items by the amounts of its own ingredient lines, for food that is not marked as on hand.\nThis gives back what was brought if every addition had the same amounts and nobody changed the item's unit.")
sub(r,"An item is removed when nothing of it is left and no other recipe stands for it.","An item is removed when this leaves it with no amount and no recipe.")
o='open.md'
sub(o,"## Recipes: taking off food that","""## Lists: deleting the owner's account

The spec would say what happens to a list then.
The recipes of a deleted account pass to another member, but its shopping lists are deleted, also those the household shares.

- Fault: "A list follows its owner" says "When the account is deleted, the list passes to another member of the household".
- Intended: it says "When the account is deleted, the list and its items are deleted too".

## Recipes: taking off food that""")
sub(o,"## Integrations: extra fields of merged items\n","## Recipes: amounts that changed
... [882 more characters]
````
<details><summary>result, 352 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
exit 1
11
e599e96 docs: add the first spec for the server's shopping lists
5c808bd chore: set up the ursus spec
8fcf3f6 Start
````
</details>

Both commits are made, and the spec check fails only on the open questions. I'm verifying one last claim, about what deleting a label does to items.


**22. Grep** 
````
{
 "pattern": "shopping_list_items|shopping_lists_label_settings|foods: Mapped",
 "path": "/work/mealie/mealie/db/models/recipe/labels.py",
 "output_mode": "content",
 "-A": 3
}
````
<details><summary>result, 455 chars</summary>

````
28:    shopping_list_items: Mapped[list[ShoppingListItem]] = orm.relationship("ShoppingListItem", back_populates="label")
29:    foods: Mapped[list[IngredientFoodModel]] = orm.relationship("IngredientFoodModel", back_populates="label")
30:    shopping_lists_label_settings: Mapped[list[ShoppingListMultiPurposeLabel]] = orm.relationship(
31-        "ShoppingListMultiPurposeLabel", back_populates="label", cascade="all, delete, delete-orphan"
32-    )
33-
````
</details>

Branch `spec` has the first spec for the server's shopping lists in `docs/spec/` (access, notifications, lists, items, recipes), plus the setup in a separate commit; nothing is pushed.
Not described: the web app, the rest of the product, and managing labels, foods and units beyond their effect on lists.
I checked 27 sentences against the code, mostly from my earlier reading rather than reopening each file; 7 were wrong and are narrowed. No app code or tests were run.
`ci/check-spec.sh main` fails only because `docs/spec/open.md` is waiting for you: 10 suspected faults and 1 question confirming guessed goals and reasons.
Look first at wrong amounts (1 cup + 2 tablespoons in one recipe becomes 3 cups), inner recipes' ingredients staying after removal, and lists being deleted with their owner's account.
Not asked there: merging can lose an item's extra fields, and after a label is deleted a new label may not land last in a list's order.
