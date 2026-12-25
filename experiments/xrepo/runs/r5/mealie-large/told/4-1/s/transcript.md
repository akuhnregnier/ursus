# 4-1 / s


**1. Bash** 
````
git status && git log --oneline|head -5 && mkdir -p /work/handoff && ls /work/handoff mealie/routes/unit_and_foods mealie/repos mealie/services mealie/db/models/recipe mealie/schema/recipe; cat mealie/routes/unit_and_foods/foods.py CONTRIBUTING.md
````
<details><summary>result, 10097 chars</summary>

````
On branch main
nothing to commit, working tree clean
6befa12 Initial commit
/work/handoff:

mealie/db/models/recipe:
__init__.py
api_extras.py
assets.py
category.py
comment.py
ingredient.py
instruction.py
labels.py
note.py
nutrition.py
recipe.py
recipe_timeline.py
settings.py
shared.py
tag.py
tool.py

mealie/repos:
__init__.py
_recipe_suggestions.py
_utils.py
all_repositories.py
public_visibility.py
repository_ai_provider.py
repository_cookbooks.py
repository_factory.py
repository_foods.py
repository_generic.py
repository_group.py
repository_household.py
repository_meal_plan_rules.py
repository_meals.py
repository_recipes.py
repository_shopping_list.py
repository_units.py
repository_users.py
seed

mealie/routes/unit_and_foods:
__init__.py
foods.py
units.py

mealie/schema/recipe:
__init__.py
recipe.py
recipe_asset.py
recipe_bulk_actions.py
recipe_category.py
recipe_comments.py
recipe_image_types.py
recipe_ingredient.py
recipe_notes.py
recipe_nutrition.py
recipe_organizers.py
recipe_scraper.py
recipe_settings.py
recipe_share_token.py
recipe_step.py
recipe_suggestion.py
recipe_timeline_events.py
recipe_tool.py
request_helpers.py

mealie/services:
__init__.py
_base_service
analytics
backups_v2
email
event_bus_service
exporter
group_services
household_services
matching.py
migrations
openai
parser_services
query_filter
recipe
scheduler
scraper
seeder
urls
user_services
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, require
from mealie.routes._base.routers import MealieCrudRoute
from mealie.schema import mapper
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodCreate,
    IngredientFoodMerge,
    IngredientFoodOut,
    IngredientFoodPagination,
    IngredientFoodSave,
)
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import SuccessResponse

router = APIRouter(prefix="/foods", tags=["Recipes: Foods"], route_class=MealieCrudRoute)


@controller(router)
class IngredientFoodsController(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.ingredient_foods

    @cached_property
    def mixins(self):
        return HttpRepo[IngredientFoodSave, IngredientFoodOut, IngredientFoo
... [7597 more characters]
````
</details>

**2. Bash** 
````
grep -rnE "ForeignKey\(\"ingredient_foods|IngredientFoodModel|foods/empty|get_empty|households_with_ingredient_food|households_to_ingredient_foods" mealie --include=*.py | grep -v alembic/versions
````
<details><summary>result, 11246 chars</summary>

````
mealie/routes/organizers/controller_tags.py:42:    def get_empty_tags(self):
mealie/routes/organizers/controller_tags.py:44:        return self.repo.get_empty()
mealie/routes/organizers/controller_tools.py:47:        return self.repo.get_empty()
mealie/routes/organizers/controller_categories.py:73:        return self.repos.categories.get_empty()
mealie/routes/groups/controller_labels.py:75:        return self.repo.get_empty()
mealie/routes/unit_and_foods/foods.py:58:        return self.repo.get_empty()
mealie/schema/recipe/recipe_ingredient.py:14:from mealie.db.models.recipe import IngredientFoodModel, IngredientFoodSubstitutionModel, IngredientUnitModel
mealie/schema/recipe/recipe_ingredient.py:202:    households_with_ingredient_food: list[str] = []
mealie/schema/recipe/recipe_ingredient.py:240:            selectinload(IngredientFoodModel.households_with_ingredient_food),
mealie/schema/recipe/recipe_ingredient.py:241:            selectinload(IngredientFoodModel.aliases),
mealie/schema/recipe/recipe_ingredient.py:242:            joinedload(IngredientFoodModel.extras),
mealie/schema/recipe/recipe_ingredient.py:243:            joinedload(IngredientFoodModel.label),
mealie/schema/recipe/recipe_ingredient.py:244:            selectinload(IngredientFoodModel.substitutions).joinedload(IngredientFoodSubstitutionModel.substitute_food),
mealie/schema/recipe/recipe_ingredient.py:247:    @field_validator("households_with_ingredient_food", mode="before")
mealie/db/models/recipe/ingredient.py:21:households_to_ingredient_foods = sa.Table(
mealie/db/models/recipe/ingredient.py:22:    "households_to_ingredient_foods",
mealie/db/models/recipe/ingredient.py:25:    sa.Column("food_id", GUID, sa.ForeignKey("ingredient_foods.id"), index=True),
mealie/db/models/recipe/ingredient.py:56:                sa.select(IngredientFoodModel.id).filter(
mealie/db/models/recipe/ingredient.py:57:                    IngredientFoodModel.group_id == group_id,
mealie/db/models/recipe/ingredient.py:58:                    IngredientFoodModel.id.in_(requested_food_ids),
mealie/db/models/recipe/ingredient.py:211:class IngredientFoodModel(SqlAlchemyBase, BaseMixins):
mealie/db/models/recipe/ingredient.py:218:    households_with_ingredient_food: Mapped[list[Household]] = orm.relationship(
mealie/db/models/recipe/ingredient.py:219:        "Household", secondary=households_to_ingredient_foods, back_populates="ingredient_foods_on_hand"
mealie/db/models/recipe/ingredient.py:268:            "households_with
... [8746 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_foods.py; cat mealie/db/models/recipe/ingredient.py mealie/db/models/_model_base.py; sed -n 1,80p mealie/db/models/recipe/api_extras.py; cat mealie/routes/_base/mixins.py mealie/routes/_base/permissions.py mealie/schema/response/responses.py
````
<details><summary>result, 2206 chars</summary>

````
<persisted-output>
Output too large (49.6KB). Full output saved to: /root/.claude/projects/-work-mealie/da226b12-323e-4495-9557-20907bb46959/tool-results/bji83pu4b.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/repos/repository_generic.py | sed -n 1,420p; grep -rnE "confirm|status.HTTP_409|409|HTTP_409|ErrorResponse.respond" mealie/routes mealie/schema | head -30; ls tests/integration_tests tests/integration_tests/*food* tests/integration_tests/*/*food* tests/fixtures; grep -rn "delete_one\|event_bus.dispatch" mealie/routes/unit_and_foods mealie/routes/organizers | head
````
<details><summary>result, 21099 chars</summary>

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
        
... [18599 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/mealie/db/models/recipe/ingredient.py"
}
````
<details><summary>result, 33747 chars</summary>

````
1	from typing import TYPE_CHECKING
2	
3	import sqlalchemy as sa
4	from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, event, literal, orm
5	from sqlalchemy.ext.orderinglist import ordering_list
6	from sqlalchemy.orm import Mapped, mapped_column, query_expression
7	from sqlalchemy.orm.session import Session
8	
9	from mealie.db.models._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
10	from mealie.db.models.recipe.api_extras import IngredientFoodExtras, api_extras
11	from mealie.db.models.recipe.labels import MultiPurposeLabel
12	
13	from .._model_utils.auto_init import AutoInitOptions, auto_init
14	from .._model_utils.guid import GUID
15	
16	if TYPE_CHECKING:
17	    from ..group import Group
18	    from ..household import Household
19	    from .recipe import RecipeModel
20	
21	households_to_ingredient_foods = sa.Table(
22	    "households_to_ingredient_foods",
23	    SqlAlchemyBase.metadata,
24	    sa.Column("household_id", GUID, sa.ForeignKey("households.id"), index=True),
25	    sa.Column("food_id", GUID, sa.ForeignKey("ingredient_foods.id"), index=True),
26	    sa.UniqueConstraint("household_id", "food_id", name="household_id_food_id_key"),
27	)
28	
29	
30	def resolve_substitutions(
31	    session: Session,
32	    group_id: GUID | None,
33	    substitutions: list[dict] | None,
34	    exclude_food_id: GUID | None = None,
35	) -> list[tuple[GUID | None, str | None]]:
36	    """
37	    Normalizes a substitution payload into (substitute_food_id, note) pairs safe to persist.
38	
39	    Substitute ids arrive straight from the payload, so the repository's group scoping does
40	    not cover them. They are resolved against `group_id`, and an id resolving to nothing --
41	    deleted, or belonging to another group -- invalidates the whole substitution, since the note
42	    qualifies the food it travels with. `exclude_food_id` rejects self-substitution the same
43	    way. Both tiers share this; only the row they build from it differs.
44	    """
45	
46	    if not substitutions or not group_id:
47	        return []
48	
49	    requested_food_ids = {sub.get("substitute_food_id") for sub in substitutions}
50	    requested_food_ids.discard(None)
51	
52	    resolvable_food_ids: set = set()
53	    if requested_food_ids:
54	        resolvable_food_ids = set(
55	            session.execute(
56	                sa.select(IngredientFoodModel.id).filter(
57	                    IngredientFoodModel.group_id == group_id,
58	                    Ingr
... [31247 more characters]
````
</details>

**6. Bash** 
````
cat mealie/repos/repository_foods.py; cat mealie/db/models/_model_base.py; sed -n 30,80p mealie/db/models/recipe/api_extras.py
````
<details><summary>result, 10485 chars</summary>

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
... [7985 more characters]
````
</details>

**7. Bash** 
````
cat mealie/routes/_base/mixins.py mealie/routes/_base/permissions.py mealie/schema/response/responses.py; cat tests/integration_tests/user_recipe_tests/test_recipe_foods.py | head -80; cat tests/integration_tests/test_route_permissions.py | head -80; cat tests/fixtures/fixture_users.py | head -80; ls tests/utils
````
<details><summary>result, 17649 chars</summary>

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
       
... [15149 more characters]
````
</details>

**8. Bash** 
````
cat mealie/db/models/_model_utils/datetime.py mealie/schema/_mealie/mealie_model.py | head -90; grep -rn "on_hand\b\|\.on_hand" mealie --include=*.py | head -20; grep -rn "created_at" mealie/alembic/versions | grep -i food | head; grep -rn "query_filter_string" mealie/db/models; grep -n '"exceptions"' -A45 mealie/lang/messages/en-US.json; grep -rn "self\.t(" mealie/routes | head -5; grep -n "foods" tests/utils/api_routes/__init__.py; grep -n "IngredientFood\|^class .*Merge" -B1 -A5 mealie/schema/recipe/recipe_ingredient.py | grep -A5 Merge; grep -rn "food" mealie/services/query_filter frontend/app/components/Domain/QueryFilterBuilder.vue frontend/app/components/Domain/Cookbook 2>/dev/null | head
````
<details><summary>result, 10880 chars</summary>

````
from datetime import UTC, datetime

from sqlalchemy.types import DateTime, TypeDecorator


def get_utc_now():
    """
    Returns the current time in UTC.
    """
    return datetime.now(UTC)


def get_utc_today():
    """
    Returns the current date in UTC.
    """
    return datetime.now(UTC).date()


class NaiveDateTime(TypeDecorator):
    """
    Mealie uses naive date times since the app handles timezones explicitly.
    All timezones are generated, stored, and retrieved as UTC.

    This class strips the timezone from a datetime object when storing it so the database (i.e. postgres)
    doesn't do any timezone conversion when storing the datetime, then re-inserts UTC when retrieving it.
    """

    impl = DateTime
    cache_ok = True

    def process_bind_param(self, value: datetime | None, dialect):
        if value is None:
            return value

        try:
            if value.tzinfo is not None:
                value = value.astimezone(UTC)
            return value.replace(tzinfo=None)
        except Exception:
            return value

    def process_result_value(self, value: datetime | None, dialect):
        try:
            if value is not None:
                value = value.replace(tzinfo=UTC)
        except Exception:
            pass

        return value
from __future__ import annotations

import re
import types
from collections.abc import Sequence
from datetime import UTC, datetime
from enum import Enum
from functools import cache
from typing import Annotated, Any, ClassVar, Protocol, Self, Union, get_args, get_origin

from humps.main import camelize
from pydantic import UUID4, AliasChoices, BaseModel, ConfigDict, Field, model_validator
from sqlalchemy import Select, desc, func, or_, text
from sqlalchemy.orm import InstrumentedAttribute, Session
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models._model_base import SqlAlchemyBase

HOUR_ONLY_TZ_PATTERN = re.compile(r"[+-]\d{2}$")


def _may_hold_datetime(annotation: Any) -> bool:
    if annotation is Any or annotation is object:
        return True
    if isinstance(annotation, type):
        return issubclass(annotation, datetime)
    if get_origin(annotation) is Annotated:
        return _may_hold_datetime(get_args(annotation)[0])
    if get_origin(annotation) in (Union, types.UnionType):
        return any(_may_hold_datetime(arg) for arg in get_args(annotation))
    # Unresolved forward refs, TypeVars and the like: check them at runtime to be safe
    retu
... [8380 more characters]
````
</details>

**9. Bash** 
````
grep -rn "recipe_ingredient\.food\|recipeIngredient\.food" frontend/app mealie --include=*.ts --include=*.vue --include=*.py | head; sed -n 25,70p mealie/db/models/household/cookbook.py; sed -n 25,60p mealie/db/models/household/mealplan.py; grep -n "recipe_count\|created_at" mealie/schema/recipe/recipe_ingredient.py
````
<details><summary>result, 4921 chars</summary>

````
frontend/app/composables/use-recipe-filter-fields.ts:12:    | "recipe_ingredient.food.id"
frontend/app/composables/use-recipe-filter-fields.ts:13:    | "recipe_ingredient.food.label_id"
frontend/app/composables/use-recipe-filter-fields.ts:28:  "recipe_ingredient.food.id",
frontend/app/composables/use-recipe-filter-fields.ts:80:      name: "recipe_ingredient.food.id",
frontend/app/composables/use-recipe-filter-fields.ts:86:      name: "recipe_ingredient.food.label_id",
frontend/app/composables/use-recipe-explorer-search.ts:26:    { param: "foods", requireAll: "requireAllFoods", attributeName: "recipe_ingredient.food.id" },
frontend/app/composables/__tests__/use-query-filter-builder.test.ts:17:  name: "recipe_ingredient.food.label_id",
frontend/app/composables/__tests__/use-query-filter-builder.test.ts:55:      `recipe_ingredient.food.label_id IN ["${LABEL_ID}","${OTHER_LABEL_ID}"]`,
frontend/app/composables/__tests__/use-query-filter-builder.test.ts:67:      `recipe_ingredient.food.label_id NOT IN ["${LABEL_ID}"]`,
frontend/app/composables/__tests__/use-query-filter-builder.test.ts:200:        { attributeName: "recipe_ingredient.food.label_id", relationalOperator: "NOT IN" as const, value: [LABEL_ID], leftParenthesis: "(" },
    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=1)

    group_id: FilterableColumn[guid.GUID | None] = mapped_column(guid.GUID, ForeignKey("groups.id"), index=True)
    group: Mapped[Group | None] = orm.relationship("Group", back_populates="cookbooks")
    household_id: FilterableColumn[guid.GUID | None] = mapped_column(guid.GUID, ForeignKey("households.id"), index=True)
    household: Mapped[Household | None] = orm.relationship("Household", back_populates="cookbooks")

    name: FilterableColumn[str] = mapped_column(String, nullable=False)
    slug: FilterableColumn[str] = mapped_column(String, nullable=False, index=True)
    description: FilterableColumn[str | None] = mapped_column(String, default="")
    public: FilterableColumn[str | None] = mapped_column(Boolean, default=False)
    query_filter_string: Mapped[str] = mapped_column(String, nullable=False, default="")

    # Old filters - deprecated in favor of query filter strings
    categories: Mapped[list[Category]] = orm.relationship(
        Category, secondary=cookbooks_to_categories, single_parent=True
    )
    require_all_categories: FilterableColumn[bool | None] = mapped_column(Boolean, default=True)

    tags: Mapped[list[Tag]] = orm.re
... [2421 more characters]
````
</details>

Adding the clean-up endpoint now. Besides the uses the request lists, I'll also treat a food named in a cookbook or meal plan rule filter as in use, because those filters store food IDs.


**10. Bash** 
````
python3 - <<'EOF'
def sub(p, a, b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
p='mealie/repos/repository_foods.py'
sub(p,'''from collections.abc import Sequence
''','''from collections.abc import Sequence
from datetime import datetime
''')
sub(p,'''from mealie.db.models.household.shopping_list import ShoppingListItem
''','''from mealie.db.models.household.cookbook import CookBook
from mealie.db.models.household.mealplan import GroupMealPlanRules
from mealie.db.models.household.shopping_list import ShoppingListItem
''')
sub(p,'''    def get_empty(self) -> Sequence[IngredientFoodModel]:''','''    def _filter_strings(self) -> str:
        """All saved recipe filters of the group, which refer to foods by id."""

        filters: list[str] = []
        for model in (CookBook, GroupMealPlanRules):
            stmt = select(model.query_filter_string).filter_by(**self._filter_builder())
            filters.extend(value for value in self.session.execute(stmt).scalars() if value)

        return "\\n".join(filters).lower()

    def get_unused(self, created_before: datetime) -> list[tuple[UUID4, str]]:
        """
        Returns the id and name of each food that is older than `created_before` and that nothing
        points to, in alphabetical order.
        """

        used_in_shopping_lists = (
            select(ShoppingListItem.id)
            .where(ShoppingListItem.food_id == IngredientFoodModel.id)
            .correlate(IngredientFoodModel)
            .exists()
        )
        stmt = (
            select(IngredientFoodModel.id, IngredientFoodModel.name)
            .filter(
                IngredientFoodModel.created_at < created_before,
                ~IngredientFoodModel.ingredients.any(),
                ~used_in_shopping_lists,
                ~IngredientFoodModel.substitution_references.any(),
                ~IngredientFoodModel.recipe_substitution_references.any(),
                ~IngredientFoodModel.households_with_ingredient_food.any(),
            )
            .filter_by(**self._filter_builder())
        )

        filters = self._filter_strings()
        unused = [
            (food_id, name or "")
            for food_id, name in self.session.execute(stmt).tuples()
            if str(food_id) not in filters and food_id.hex not in filters
        ]
        return sorted(unused, key=lambda food: (IngredientFoodModel.normalize(food[1]), food[1]))

    def get_empty(self) -> Sequence[IngredientFoodModel]:''')

p='mealie/schema/recipe/recipe_ingredient.py'
sub(p,'''class IngredientUnitMerge(MealieModel):''','''class IngredientFoodCleanUp(MealieModel):
    confirm: bool = False
    """Without this, the response lists the foods to remove but nothing is deleted"""


class IngredientFoodCleanUpOut(MealieOutModel):
    removed: list[str]


class IngredientUnitMerge(MealieModel):''')
s=open(p).read()
if 'MealieOutModel' not in s.split('class ')[0]:
    import re
    s,n=re.subn(r'from mealie\.schema
... [2705 more characters]
````
<details><summary>result, 2640 chars</summary>

````
17:from mealie.schema._mealie import MealieModel
}

Node.js v22.23.5
[ELIFECYCLE] Command failed with exit code 1.
[ELIFECYCLE] Command failed with exit code 1.
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/main.py", line 59, in <module>
    main()
    ~~~~^^
  File "/work/mealie/dev/code-generation/main.py", line 55, in main
    func()
    ~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 265, in main
    generate_typescript_types()
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^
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
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_foods.py
 M mealie/routes/unit_and_foods/foods.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe_ingredient.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M tests/integration_tests/test_route_permissions.py
 mealie/lang/messages/en-US.json                   |  3 +-
 mealie/repos/repository_foods.py                  | 46 +++++++++++++
 mealie/routes/unit_and_foods/foods.py             | 30 ++++++++-
 mealie/schema/_mealie/__init__.py                 |  8 +--
 mealie/schema/admin/__init__.py                   | 16 ++---
 mealie/schema/group/__init__.py                   | 12 ++--
 mealie/schema/household/__init__.py               | 50 +++++++-------
 mealie/schema/openai/__init__.py                  |  4 +-
 mealie/schema/recipe/__init__.py                  | 80 ++++++++++++-----------
 mealie/schema/recipe/recipe_ingredient.py         |  9 +++
 mealie/schema/response/__init__.py                | 16 ++---
 mealie/schema/user/__init__.py  
... [140 more characters]
````
</details>

**11. Bash** 
````
git diff mealie/schema/response/__init__.py mealie/schema/_mealie/__init__.py; grep -n "MealieOutModel\|^from\|^import" mealie/schema/recipe/recipe_ingredient.py; cat dev/code-generation/main.py; sed -n 200,265p dev/code-generation/gen_ts_types.py; grep -n -A8 'dev:generate' mise.toml; which ruff node pnpm; ls frontend/node_modules | head -3
````
<details><summary>result, 7685 chars</summary>

````
diff --git a/mealie/schema/_mealie/__init__.py b/mealie/schema/_mealie/__init__.py
index 385dffe..387abed 100644
--- a/mealie/schema/_mealie/__init__.py
+++ b/mealie/schema/_mealie/__init__.py
@@ -3,12 +3,12 @@ from .datetime_parse import DateError, DateTimeError, DurationError, TimeError
 from .mealie_model import HasUUID, MealieModel, MealieOutModel, SearchType
 
 __all__ = [
-    "HasUUID",
-    "MealieModel",
-    "MealieOutModel",
-    "SearchType",
     "DateError",
     "DateTimeError",
     "DurationError",
     "TimeError",
+    "HasUUID",
+    "MealieModel",
+    "MealieOutModel",
+    "SearchType",
 ]
diff --git a/mealie/schema/response/__init__.py b/mealie/schema/response/__init__.py
index 5422e21..68ff160 100644
--- a/mealie/schema/response/__init__.py
+++ b/mealie/schema/response/__init__.py
@@ -20,19 +20,19 @@ from .responses import (
 from .validation import ValidationResponse
 
 __all__ = [
-    "ErrorResponse",
-    "FileTokenResponse",
-    "SSEDataEventBase",
-    "SSEDataEventDone",
-    "SSEDataEventMessage",
-    "SSEDataEventStatus",
-    "SuccessResponse",
-    "SearchFilter",
     "OrderByNullPosition",
     "OrderDirection",
     "PaginationBase",
     "PaginationQuery",
     "RecipeSearchQuery",
     "RequestQuery",
+    "SearchFilter",
     "ValidationResponse",
+    "ErrorResponse",
+    "FileTokenResponse",
+    "SSEDataEventBase",
+    "SSEDataEventDone",
+    "SSEDataEventMessage",
+    "SSEDataEventStatus",
+    "SuccessResponse",
 ]
1:from __future__ import annotations
3:import datetime
4:import enum
5:from enum import StrEnum
6:from fractions import Fraction
7:from typing import Any, ClassVar
8:from uuid import UUID, uuid4
10:from pydantic import UUID4, ConfigDict, Field, field_validator, model_validator
11:from sqlalchemy.orm import joinedload, selectinload
12:from sqlalchemy.orm.interfaces import LoaderOption
14:from mealie.db.models.recipe import IngredientFoodModel, IngredientFoodSubstitutionModel, IngredientUnitModel
15:from mealie.lang.locale_config import LocalePluralFoodHandling
16:from mealie.lang.providers import get_locale_context
17:from mealie.schema._mealie import MealieModel
18:from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
19:from mealie.schema._mealie.types import NoneFloat
20:from mealie.schema.recipe.recipe import RecipeDraft
21:from mealie.schema.response.pagination import PaginationBase
96:class IngredientFoodSummary(MealieOutModel):
220:class IngredientFoodOut(Ingredie
... [5185 more characters]
````
</details>

Codegen stopped at the TypeScript step, so I'm checking why.


**12. Bash** 
````
ruff format mealie tests >/dev/null; ruff check --fix mealie tests; git status --short; uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -v "^ " | head -40; git status --short; ls frontend/node_modules frontend/node_modules/.bin | head; which json2ts
````
<details><summary>result (error), 4131 chars</summary>

````
Exit code 1
All checks passed!
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_foods.py
 M mealie/routes/unit_and_foods/foods.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe_ingredient.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M tests/integration_tests/test_route_permissions.py
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[19:54:18] INFO     python-dotenv could not find configuration file   main.py:69
INFO     2026-12-25T19:54:19 - Generating frontend types...
WARNING  2026-12-25T19:54:19 - Secrets directory '/run/secrets' does not exist
WARNING  2026-12-25T19:54:19 - Secrets directory '/run/secrets' does not exist
ERROR    2026-12-25T19:54:19 - Module Error: /work/mealie/mealie/schema/user
Traceback (most recent call last):
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
ERROR    2026-12-25T19:54:19 - Module Error: /work/mealie/mealie/schema/user
Traceback (most recent call last):
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
ERROR    2026-12-25T19:54:19 - Module Error: /work/mealie/mealie/schema/recipe
Traceback (most recent call last):
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
ERROR    2026-12-25T19:54:19 - Module Error: /work/mealie/mealie/schema/recipe
Traceback (most recent call last):
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
ERROR    2026-12-25T19:54:19 - Module Error: /work/mealie/mealie/schema/response
Traceback (most recent call last):
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
ERROR    2026-12-25T19:54:19 - Module Error: /work/mealie/mealie/schema/response
Traceback (most recent call last):
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
ERROR    2026-12-25T19:54:19 - Module Error: /work/mealie/mealie/schema/analytics
Traceback (most recent call last):
Exception: json2ts must be installed. Instruc
... [1631 more characters]
````
</details>

**13. Bash** 
````
git diff mealie/schema/recipe/__init__.py; uv run --frozen ruff --version; ruff --version; mkdir .tmp-tools && cd .tmp-tools && timeout 90 npm install --no-audit --no-fund --cache ./cache json-schema-to-typescript 2>&1 | tail -3; ls node_modules/.bin | grep json2ts
````
<details><summary>result, 3716 chars</summary>

````
diff --git a/mealie/schema/recipe/__init__.py b/mealie/schema/recipe/__init__.py
index 7c62bb0..7ab4376 100644
--- a/mealie/schema/recipe/__init__.py
+++ b/mealie/schema/recipe/__init__.py
@@ -33,6 +33,8 @@ from .recipe_ingredient import (
     IngredientConfidence,
     IngredientFoodAlias,
     IngredientFoodAliasCreate,
+    IngredientFoodCleanUp,
+    IngredientFoodCleanUpOut,
     IngredientFoodCreate,
     IngredientFoodMerge,
     IngredientFoodOut,
@@ -110,7 +112,6 @@ from .recipe_tool import ToolWithRecipes
 from .request_helpers import RecipeDuplicate, UpdateImageResponse
 
 __all__ = [
-    "ToolWithRecipes",
     "RecipeTimelineEventCreate",
     "RecipeTimelineEventIn",
     "RecipeTimelineEventOut",
@@ -118,38 +119,20 @@ __all__ = [
     "RecipeTimelineEventUpdate",
     "TimelineEventImage",
     "TimelineEventType",
-    "RecipeAsset",
-    "RecipeSettings",
-    "RecipeShareTokenCreate",
-    "RecipeShareTokenOut",
-    "RecipeShareTokenSave",
-    "RecipeShareTokenSummary",
-    "RecipeDuplicate",
-    "UpdateImageResponse",
-    "RecipeNote",
+    "ToolWithRecipes",
     "CategoryWithRecipes",
     "TagWithRecipes",
-    "RecipeCommentCreate",
-    "RecipeCommentOut",
-    "RecipeCommentPagination",
-    "RecipeCommentSave",
-    "RecipeCommentUpdate",
-    "RecipeCommentUser",
-    "AssignCategories",
-    "AssignSettings",
-    "AssignTags",
-    "DeleteRecipes",
-    "ExportBase",
-    "ExportRecipes",
-    "ExportTypes",
+    "RecipeImageTypes",
     "IngredientReferences",
     "NoteReference",
     "RecipeStep",
-    "RecipeImageTypes",
-    "Nutrition",
+    "RecipeDuplicate",
+    "UpdateImageResponse",
     "IngredientConfidence",
     "IngredientFoodAlias",
     "IngredientFoodAliasCreate",
+    "IngredientFoodCleanUp",
+    "IngredientFoodCleanUpOut",
     "IngredientFoodCreate",
     "IngredientFoodMerge",
     "IngredientFoodOut",
@@ -176,23 +159,28 @@ __all__ = [
     "StandardizedUnitType",
     "SubstitutionBase",
     "UnitFoodBase",
+    "RecipeCommentCreate",
+    "RecipeCommentOut",
+    "RecipeCommentPagination",
+    "RecipeCommentSave",
+    "RecipeCommentUpdate",
+    "RecipeCommentUser",
     "RecipeSuggestionQuery",
     "RecipeSuggestionResponse",
     "RecipeSuggestionResponseItem",
     "RecipeSuggestionSubstitutedFood",
-    "RecipeCreate",
-    "RecipeDraft",
-    "RecipeLastMade",
-    "RecipeOut",
-    "RecipePagination",
-    "RecipeSummary",
-    "RecipeUrlBulkCreate",
-    "RecipeUrlCreate",
-    "Scra
... [1216 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie && git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && sed -i 's/^    IngredientFoodAliasCreate,$/&\n    IngredientFoodCleanUp,\n    IngredientFoodCleanUpOut,/; s/^    "IngredientFoodAliasCreate",$/&\n    "IngredientFoodCleanUp",\n    "IngredientFoodCleanUpOut",/' mealie/schema/recipe/__init__.py && git diff --stat mealie/schema; PATH="$PWD/.tmp-tools/node_modules/.bin:$PATH" PRODUCTION=false uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -E "ERROR|Error|Exception|ELIFE" | head; git status --short; git diff --stat; git diff frontend | head -150
````
<details><summary>result, 4957 chars</summary>

````
 mealie/schema/recipe/__init__.py          | 4 ++++
 mealie/schema/recipe/recipe_ingredient.py | 9 +++++++++
 2 files changed, 13 insertions(+)
Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
[ELIFECYCLE] Command failed with exit code 1.
[ELIFECYCLE] Command failed with exit code 1.
    raise CalledProcessError(retcode, process.args,
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M frontend/app/lib/api/types/recipe.ts
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_foods.py
 M mealie/routes/unit_and_foods/foods.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe_ingredient.py
 M tests/integration_tests/test_route_permissions.py
?? .tmp-tools/
 frontend/app/lib/api/types/analytics.ts           |  2 +-
 frontend/app/lib/api/types/meal-plan.ts           | 27 +++++++++----
 frontend/app/lib/api/types/recipe.ts              |  6 +++
 mealie/lang/messages/en-US.json                   |  3 +-
 mealie/repos/repository_foods.py                  | 46 +++++++++++++++++++++++
 mealie/routes/unit_and_foods/foods.py             | 30 ++++++++++++++-
 mealie/schema/recipe/__init__.py                  |  4 ++
 mealie/schema/recipe/recipe_ingredient.py         |  9 +++++
 tests/integration_tests/test_route_permissions.py |  1 +
 9 files changed, 116 insertions(+), 12 deletions(-)
diff --git a/frontend/app/lib/api/types/analytics.ts b/frontend/app/lib/api/types/analytics.ts
index 43cb236..f0eb9d4 100644
--- a/frontend/app/lib/api/types/analytics.ts
+++ b/frontend/app/lib/api/types/analytics.ts
@@ -1,5 +1,5 @@
 /* tslint:disable */
-
+/* eslint-disable */
 /**
 /* This fil
... [2457 more characters]
````
</details>

The TypeScript diff for the new types is clean. I'll drop the unrelated drift in the other two files and write the tests.


**15. Bash** 
````
git checkout -q frontend/app/lib/api/types/analytics.ts frontend/app/lib/api/types/meal-plan.ts && rm -rf .tmp-tools
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Codegen: tried `uv run python dev/code-generation/main.py`. TypeScript step failed: `json2ts` not installed, `pnpm lint --fix` has no config (no `.nuxt`), and it needs `PRODUCTION=false`. Wanted a full run. Installed `json-schema-to-typescript` in a temporary folder in the repo, deleted it after. Kept the `recipe.ts` diff (only the new types), not linted.
- (minor) Codegen rewrote the `__all__` order in many `mealie/schema/*/__init__.py` files, and `ruff format` did not restore it. It also changed `analytics.ts` and `meal-plan.ts` (drift not from this work). Reverted these; added the two new names to `schema/recipe/__init__.py` by hand.
EOF
grep -n "def unique_user\|def user_tuple\|fixture" tests/fixtures/fixture_users.py | head -30; grep -n "def create\b" -A3 mealie/repos/repository_factory.py | head; grep -rn "query_filter_string" tests/integration_tests/user_household_tests/test_group_cookbooks.py | head -3; grep -n "households_cookbooks\b\|households_mealplans_rules\b\|households_shopping" tests/utils/api_routes/__init__.py
````
<details><summary>result, 1471 chars</summary>

````
5:from pytest import fixture
55:@fixture(scope="module")
121:@fixture(scope="module")
162:@fixture(scope="module")
260:@fixture(scope="function")
261:def unique_user_fn_scoped(session: Session, api_client: TestClient):
265:@fixture(scope="module")
266:def unique_user(session: Session, api_client: TestClient):
270:@fixture(scope="module")
279:@fixture(scope="module")
280:def user_tuple(session: Session, admin_token, api_client: TestClient) -> Generator[list[utils.TestUser]]:
352:@fixture(scope="module")
374:@fixture(scope="module")
24:        "query_filter_string": "",
231:def test_cookbook_validate_query_filter_string(
235:    cb_data = {"name": random_string(10), "slug": random_string(10), "query_filter_string": qf_string}
100:households_cookbooks = "/api/households/cookbooks"
118:households_mealplans_rules = "/api/households/mealplans/rules"
132:households_shopping_items = "/api/households/shopping/items"
134:households_shopping_items_create_bulk = "/api/households/shopping/items/create-bulk"
136:households_shopping_lists = "/api/households/shopping/lists"
462:def households_shopping_items_item_id(item_id):
467:def households_shopping_lists_item_id(item_id):
472:def households_shopping_lists_item_id_label_settings(item_id):
477:def households_shopping_lists_item_id_recipe(item_id):
482:def households_shopping_lists_item_id_recipe_recipe_id(item_id, recipe_id):
487:def households_shopping_lists_item_id_recipe_recipe_id_delete(item_id, recipe_id):
````
</details>

**16. Bash** 
````
cat > tests/integration_tests/user_recipe_tests/test_food_clean_up.py <<'EOF'
from datetime import timedelta
from uuid import UUID

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import update
from sqlalchemy.orm import Session

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.recipe.ingredient import IngredientFoodModel
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def set_age(session: Session, food_id: str, age: timedelta) -> None:
    session.execute(
        update(IngredientFoodModel)
        .where(IngredientFoodModel.id == UUID(food_id))
        .values(created_at=get_utc_now() - age)
    )
    session.commit()


def create_food(
    api_client: TestClient,
    session: Session,
    user: TestUser,
    name: str | None = None,
    age: timedelta = timedelta(days=15),
    **data,
) -> dict:
    response = api_client.post(api_routes.foods, json={"name": name or random_string(), **data}, headers=user.token)
    assert response.status_code == 201
    food = response.json()
    set_age(session, food["id"], age)
    return food


def clean_up(api_client: TestClient, user: TestUser, confirm: bool | None = True):
    body = None if confirm is None else {"confirm": confirm}
    return api_client.post(api_routes.foods_clean_up, json=body, headers=user.token)


def food_exists(api_client: TestClient, user: TestUser, food: dict) -> bool:
    return api_client.get(api_routes.foods_item_id(food["id"]), headers=user.token).status_code == 200


def add_recipe_ingredient(api_client: TestClient, user: TestUser, ingredient: dict) -> None:
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.patch(
        api_routes.recipes_slug(slug), json={"recipeIngredient": [ingredient]}, headers=user.token
    )
    assert response.status_code == 200


@pytest.fixture()
def user(unique_user_fn_scoped: TestUser) -> TestUser:
    """A user in a new group, so that no other test adds foods to it"""
    return unique_user_fn_scoped


@pytest.mark.parametrize("confirm", [None, False])
def test_clean_up_without_confirm_deletes_nothing(
    api_client: TestClient, session: Session, user: TestUser, confirm: bool | None
):
    food = create_food(api_client, session, user)

    response = clean_up(api_client, user, confirm)

    assert response.status_code == 200
    assert response.json() == {"removed": [food["name"]]}
    assert food_exists(api_client, user, food)


def test_clean_up_deletes_unused_foods_in_alphabetical_order(api_client: TestClient, session: Session, user: TestUser):
    foods = [create_food(api_client, session, user, name=name) for name in ("cherry", "Banana", "éclair", "apple")]

    response = clean_up(api_client, user)

    assert response.status_code == 200
    assert re
... [4642 more characters]
````
<details><summary>result, 3979 chars</summary>

````
1
 M frontend/app/lib/api/types/recipe.ts
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_foods.py
 M mealie/routes/unit_and_foods/foods.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe_ingredient.py
 M tests/integration_tests/test_route_permissions.py
?? tests/integration_tests/user_recipe_tests/test_food_clean_up.py
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T19:55:12: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T19:55:12: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T19:55:12: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T19:55:12: Running upgrade 1e69ea7cd45e -> a91720b8a7
... [1479 more characters]
````
</details>

**17. Bash** 
````
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_recipe_tests/test_food_clean_up.py tests/integration_tests/user_recipe_tests/test_recipe_foods.py tests/integration_tests/test_route_permissions.py tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py tests/integration_tests/test_openapi.py 2>&1 | grep -E "^(FAILED|ERROR|E )|passed|failed" | head -30; PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes data-paths 2>&1 | grep -v "^ " | tail -15; git status --short
````
<details><summary>result, 3348 chars</summary>

````
E       AttributeError: module 'tests.utils.api_routes' has no attribute 'foods_clean_up'
E       AttributeError: module 'tests.utils.api_routes' has no attribute 'foods_clean_up'
E       AttributeError: module 'tests.utils.api_routes' has no attribute 'foods_clean_up'
E       AttributeError: module 'tests.utils.api_routes' has no attribute 'foods_clean_up'
E           sqlalchemy.exc.SADeprecationWarning: The Result.tuples() method is deprecated, Row now behaves like a tuple and can unpack types directly. (deprecated since: 2.1.0)
E       AttributeError: module 'tests.utils.api_routes' has no attribute 'foods_clean_up'
E       AttributeError: module 'tests.utils.api_routes' has no attribute 'foods_clean_up'
E       AttributeError: module 'tests.utils.api_routes' has no attribute 'foods_clean_up'
E       AttributeError: module 'tests.utils.api_routes' has no attribute 'foods_clean_up'
E       AttributeError: module 'tests.utils.api_routes' has no attribute 'foods_clean_up'
FAILED tests/integration_tests/user_recipe_tests/test_food_clean_up.py::test_clean_up_without_confirm_deletes_nothing[None]
FAILED tests/integration_tests/user_recipe_tests/test_food_clean_up.py::test_clean_up_without_confirm_deletes_nothing[False]
FAILED tests/integration_tests/user_recipe_tests/test_food_clean_up.py::test_clean_up_deletes_unused_foods_in_alphabetical_order
FAILED tests/integration_tests/user_recipe_tests/test_food_clean_up.py::test_clean_up_keeps_new_foods
FAILED tests/integration_tests/test_route_permissions.py::test_route_allows_user_with_permission[POST    /api/foods/clean-up]
FAILED tests/integration_tests/user_recipe_tests/test_food_clean_up.py::test_clean_up_keeps_foods_in_use
FAILED tests/integration_tests/user_recipe_tests/test_food_clean_up.py::test_clean_up_with_nothing_to_remove[True]
FAILED tests/integration_tests/user_recipe_tests/test_food_clean_up.py::test_clean_up_with_nothing_to_remove[False]
FAILED tests/integration_tests/user_recipe_tests/test_food_clean_up.py::test_clean_up_leaves_other_groups_alone
FAILED tests/integration_tests/user_recipe_tests/test_food_clean_up.py::test_clean_up_requires_organize_permission
10 failed, 143 passed in 27.76s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[19:56:14] INFO     python-dotenv could not find configuration file   main.py:69
[12/25/26 19:56:14] INFO     Generating pytest routes...              main.py:54
[12/25/26 19:5
... [848 more characters]
````
</details>

**18. Bash** 
````
sed -i 's/self.session.execute(stmt).tuples()$/self.session.execute(stmt)/' mealie/repos/repository_foods.py && git diff --stat; git diff tests/utils
echo "- (minor) Codegen for test routes exits 1 without \`PRODUCTION=false\`, and \`mise.toml\` (which sets it) cannot run here. Ran it with the variable set. Repo also sets warnings as errors, which caught a deprecated \`Result.tuples()\` call." >> /work/handoff/worklog.md
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_recipe_tests/test_food_clean_up.py tests/integration_tests/user_recipe_tests/test_recipe_foods.py tests/integration_tests/test_route_permissions.py tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py tests/integration_tests/test_openapi.py tests/unit_tests/repository_tests 2>&1 | grep -E "^(FAILED|ERROR|E )|passed|failed" | head -30; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5; grep -A8 'py:mypy"\]' mise.toml
````
<details><summary>result, 2024 chars</summary>

````
 frontend/app/lib/api/types/recipe.ts              |  6 +++
 mealie/lang/messages/en-US.json                   |  3 +-
 mealie/repos/repository_foods.py                  | 46 +++++++++++++++++++++++
 mealie/routes/unit_and_foods/foods.py             | 30 ++++++++++++++-
 mealie/schema/recipe/__init__.py                  |  4 ++
 mealie/schema/recipe/recipe_ingredient.py         |  9 +++++
 tests/integration_tests/test_route_permissions.py |  1 +
 tests/utils/api_routes/__init__.py                |  2 +
 8 files changed, 98 insertions(+), 3 deletions(-)
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..42037c5 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -61,6 +61,8 @@ comments = "/api/comments"
 """`/api/comments`"""
 foods = "/api/foods"
 """`/api/foods`"""
+foods_clean_up = "/api/foods/clean-up"
+"""`/api/foods/clean-up`"""
 foods_empty = "/api/foods/empty"
 """`/api/foods/empty`"""
 foods_merge = "/api/foods/merge"
358 passed in 27.40s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
713 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 490 source files
[tasks."py:mypy"]
description = "Type check Python code"
run = "uv run mypy mealie"

[tasks."py:semgrep"]
description = "Run the authz and XSS semgrep rules in .semgrep and their tests"
run = [
  "semgrep scan --test --metrics off --config .semgrep/authz.yml .semgrep/authz.py",
  "semgrep scan --test --metrics off --config .semgrep/xss.yml .semgrep/xss.py",
[This command modified 1 file you've previously read: mealie/repos/repository_foods.py. Call Read before editing.]
````
</details>

**19. Bash** 
````
which semgrep; git add -A && git status --short && git commit -q -F - <<'EOF'
feat: add a clean-up endpoint for unused foods

POST /api/foods/clean-up deletes the foods of the group that are not in use.
It returns their names in alphabetical order.

- The call deletes only if the body contains confirm: true.
- It keeps foods that are less than 14 days old.
- It answers 409 if there is no food to remove.
- A recipe, a shopping list item, a substitution, or a household with the food on hand keeps a food.
- A cookbook filter or a meal plan rule filter that contains the food id also keeps a food.

GET /api/foods/empty does not change.
EOF
git log --stat -1 | tail -12; git status --short
````
<details><summary>result, 1073 chars</summary>

````
M  frontend/app/lib/api/types/recipe.ts
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_foods.py
M  mealie/routes/unit_and_foods/foods.py
M  mealie/schema/recipe/__init__.py
M  mealie/schema/recipe/recipe_ingredient.py
M  tests/integration_tests/test_route_permissions.py
A  tests/integration_tests/user_recipe_tests/test_food_clean_up.py
M  tests/utils/api_routes/__init__.py

 frontend/app/lib/api/types/recipe.ts               |   6 +
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_foods.py                   |  46 +++++
 mealie/routes/unit_and_foods/foods.py              |  30 +++-
 mealie/schema/recipe/__init__.py                   |   4 +
 mealie/schema/recipe/recipe_ingredient.py          |   9 +
 tests/integration_tests/test_route_permissions.py  |   1 +
 .../user_recipe_tests/test_food_clean_up.py        | 195 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   2 +
 9 files changed, 293 insertions(+), 3 deletions(-)
````
</details>

I added `POST /api/foods/clean-up` and committed it as one commit. It returns the unused foods' names in alphabetical order as `removed`, and deletes them only when the body has `"confirm": true`. It needs the same permission as deleting one food, and answers 409 with a message when there's nothing to remove.

**What I decided for you**
- **Cookbook and meal plan rule filters count as use.** A food named by ID in one of these filters is kept, although your list didn't include them. Without this, clean-up could delete a food a saved filter still refers to.
- **A food's own substitutions don't keep it.** If an unused food lists a substitute, the food is deleted and the substitute stays. The substitute may then show up as unused on the next run.
- **Age:** foods created less than 14 days ago are kept. A food with no creation date is also kept, since its age can't be checked.
- **Order:** sorting ignores case and accents.
- **409 message:** "There are no foods to clean up. Foods that are in use or less than 14 days old are kept."
- **`GET /api/foods/empty` is unchanged.** It still checks only recipes and shopping lists, so it can list foods that clean-up keeps.

**Checks**
- **Tests:** 358 passed. This covers the new clean-up tests, route permissions, food create/delete and merge, OpenAPI and the repository tests. I did not run the full suite.
- **Lint and types:** `ruff check`, `ruff format --check` and `mypy mealie` all passed.
- **Not run:** frontend lint and tests (dependencies aren't installed) and the semgrep rules (semgrep isn't installed).

**Generated files:** code generation didn't run cleanly here. `recipe.ts` has only the two new types from the generator, but it hasn't been linted. I added the two new names to `mealie/schema/recipe/__init__.py` by hand and dropped unrelated changes the generator made to other files. Run `mise run dev:generate` on a full setup to confirm. The details are in `/work/handoff/worklog.md`.
