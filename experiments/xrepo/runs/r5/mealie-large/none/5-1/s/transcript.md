# 5-1 / s


**1. Bash** 
````
git log --oneline|head -5 && git status && ls mealie/routes/households mealie/schema/household mealie/db/models/household mealie/repos mealie/alembic/versions | head -150; ls /work/handoff; cat mealie/routes/households/__init__.py; cat CONTRIBUTING.md
````
<details><summary>result, 12389 chars</summary>

````
05ff798 Initial commit
On branch main
nothing to commit, working tree clean
mealie/alembic/versions:
2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py
2022-03-23-17.43.34_263dd6707191_convert_quantity_from_integer_to_float.py
2022-03-27-19.30.28_f1a2dbee5fe9_add_original_text_column_to_recipes_.py
2022-03-31-19.19.55_59eb59135381_add_tags_to_cookbooks.py
2022-04-03-10.48.51_09dfc897ad62_add_require_all_for_cookbook_filters.py
2022-06-01-11.12.06_ab0bae02578f_add_use_abbreviation_column_to_.py
2022-06-15-21.05.34_f30cf048c228_add_new_webhook_fields.py
2022-08-12-19.05.59_188374910655_add_login_attemps_and_locked_at_field_.py
2022-08-13-17.07.07_089bfa50d0ed_add_is_ocr_recipe_column_to_recipes.py
2022-08-29-13.57.40_44e8d670719d_add_extras_to_shopping_lists_list_items_.py
2022-09-27-14.53.14_2ea7a807915c_add_recipe_timeline_events_table.py
2022-11-03-13.10.24_1923519381ad_renamed_timeline_event_message_and_.py
2022-11-22-03.42.45_167eb69066ad_add_recipe_scale_to_shopping_list_item_.py
2023-01-21-16.54.44_165d943c64ee_add_related_user_to_mealplan.py
2023-02-07-20.57.21_ff5f73b01a7a_add_missing_foreign_key_and_order_.py
2023-02-10-21.18.32_16160bf731a0_add_more_indices_necessary_for_search.py
2023-02-14-20.45.41_5ab195a474eb_add_normalized_search_properties.py
2023-02-21-22.03.19_b04a08da2108_added_shopping_list_label_settings.py
2023-02-22-21.45.52_38514b39a824_add_auth_method_to_user_table.py
2023-04-13-06.47.04_b3dbb554ba53_postgres_fuzzy_search.py
2023-08-06-21.00.34_04ac51cbe9a4_added_group_slug.py
2023-08-14-19.30.49_1825b5225403_added_recipe_note_to_shopping_list_.py
2023-08-15-16.25.07_bcfdad6b7355_remove_tool_name_and_slug_unique_.py
2023-09-01-14.55.42_0341b154f79a_added_normalized_unit_and_food_names.py
2023-10-04-14.29.26_dded3119c1fe_added_unique_constraints.py
2023-10-19-19.22.55_ba1e4a6cfe99_added_plural_names_and_alias_tables_for_.py
2024-02-23-16.15.07_2298bb460ffd_added_user_to_shopping_list.py
2024-03-10-05.08.32_09aba125b57a_add_oidc_auth_method.py
2024-03-18-02.28.15_d7c6efd2de42_migrate_favorites_and_ratings_to_user_.py
2024-04-07-01.05.20_7788478a0338_add_group_recipe_actions.py
2024-06-22-10.17.03_32d69327997b_add_staple_flag_to_foods.py
2024-07-12-16.16.29_feecc8ffb956_add_households.py
2024-09-02-21.39.49_be568e39ffdf_added_household_recipe_lock_setting_and_.py
2024-09-18-14.52.55_1fe4bd37ccc8_add_households_filter_to_meal_plans.py
2024-10-01-14.17.00_602927e1013e_add_the_rest_of_the_schema_org_.py
2024-10-08-21.17.31_86054b40fd06_ad
... [9889 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/households/controller_webhooks.py mealie/routes/households/controller_group_recipe_actions.py mealie/schema/household/webhook.py mealie/schema/household/group_recipe_action.py mealie/db/models/household/recipe_action.py mealie/db/models/household/__init__.py mealie/routes/_base/base_controllers.py mealie/routes/_base/mixins.py
````
<details><summary>result, 25039 chars</summary>

````
from datetime import UTC, datetime
from functools import cached_property

from fastapi import APIRouter, BackgroundTasks, Depends
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, require
from mealie.schema import mapper
from mealie.schema.household.webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.scheduler.tasks.post_webhooks import post_group_webhooks, post_test_webhook

router = APIRouter(prefix="/households/webhooks", tags=["Households: Webhooks"])


@controller(router)
class ReadWebhookController(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.webhooks

    @property
    def mixins(self) -> HttpRepo:
        return HttpRepo[WebhookCreate, WebhookSave, WebhookCreate](self.repo, self.logger)

    @router.get("", response_model=WebhookPagination, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=WebhookOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=WebhookOut, status_code=201, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def create_one(self, data: WebhookCreate):
        save = mapper.cast(data, WebhookSave, group_id=self.group_id, household_id=self.household_id)
        return self.mixins.create_one(save)

    @router.post("/rerun", dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def rerun_webhooks(self):
        """Manually re-fires all previously scheduled webhooks for today"""

        start_time = datetime.min.time()
        start_dt = datetime.combine(datetime.now(UTC).date(), start_time)
        post_group_webhooks(start_dt=start_dt, group_id=self.group.id, household_id=self.household.id)

    @router.get("/{item_id}", response_model=WebhookOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)

    @router.post("/{item_id}/test", dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def test_one(self, item_id: UUID4, bg_tasks: BackgroundTasks):
        webhoo
... [22539 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_generic.py mealie/db/models/_model_base.py mealie/db/models/_model_utils/datetime.py; grep -n "recipe_action\|RecipeAction\|webhook\|Webhook\|def household_id\|class AllRepositories\|def __init__" -A6 mealie/repos/repository_factory.py | head -90
````
<details><summary>result, 28022 chars</summary>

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
        
... [25522 more characters]
````
</details>

**4. Bash** 
````
cat mealie/db/models/household/household.py; cat mealie/db/models/_model_utils/auto_init.py | head -80; ls mealie/db/models/_model_utils; grep -rn "recipe_action\|GroupRecipeAction" --include=*.py mealie tests dev | grep -v "^mealie/alembic\|routes/households/controller_group_rec\|schema/household" | head -50; grep -rn "timezone\|local_now\|date.today\|datetime.now\|get_utc_today" mealie --include=*.py | grep -v alembic | head -50; grep -n "class Fixture\|class TestUser" -A15 tests/utils/fixture_schemas.py
````
<details><summary>result, 18154 chars</summary>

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
... [15654 more characters]
````
</details>

**5. Bash** 
````
sed -n 220,250p mealie/repos/repository_meals.py; grep -n "today" -B3 -A15 mealie/routes/households/controller_mealplan.py; grep -n "TZ\b\|TZ:" mealie/core/settings/settings.py; cat mealie/schema/_mealie/mealie_model.py | sed -n 20,140p; cat mealie/schema/household/__init__.py | head -30; sed -n 80,200p mealie/db/models/_model_utils/auto_init.py; cat dev/code-generation/main.py; grep -n "test_household\|households_" tests/utils/api_routes/__init__.py | head; grep -n "def user_tuple\|def unique_user\|def h2_user\|def \w*user\w*(" tests/fixtures/fixture_users.py; grep -n "dev:generate" -A20 mise.toml; ls tests/integration_tests/user_household_tests; grep -rn "households.*delete\|def delete_household\|households.delete" mealie/routes mealie/services | head
````
<details><summary>result, 16972 chars</summary>

````
    def _get_entries_starting_between(self, first: date, last: date) -> list[GroupMealPlan]:
        """The household's day and week entries dated `first` through `last`, each list in its own order"""
        stmt = (
            select(GroupMealPlan)
            .where(
                GroupMealPlan.date >= first,
                GroupMealPlan.date <= last,
                GroupMealPlan.household_id == self.household_id,
            )
            .order_by(GroupMealPlan.date, GroupMealPlan.position, GroupMealPlan.id)
        )
        return list(self.session.scalars(stmt).all())

    def get_today(self, tz=UTC) -> list[PlanEntryOut]:
        if not self.household_id:
            raise Exception("household_id not set")

        today = datetime.now(tz=tz).date()
        stmt = (
            select(GroupMealPlan)
            .filter(
                GroupMealPlan.date == today,
                GroupMealPlan.end_date.is_(None),  # week entries aren't planned for a specific day
                GroupMealPlan.household_id == self.household_id,
            )
            .order_by(GroupMealPlan.position)
        )
        plans = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in plans]

168-
169-        return result
170-
171:    @router.get("/today")
172:    def get_todays_meals(self):
173-        local_tz = tzlocal()
174:        return self.repo.get_today(tz=local_tz)
175-
176-    @router.post("/random", response_model=PlanEntryOut)
177-    def create_random_meal(self, data: RandomPlanEntryCreate):
178-        """
179-        `create_random_meal` is a route that provides the randomized functionality for meal planners.
180-        It operates by following the rules set out in the household's meal plan settings. If no settings
181-        are set, it will return any random meal.
182-
183-        Refer to the meal plan settings routes for more information on how rules can be applied
184-        to the random meal selector.
185-        """
186-        random_recipes = self._get_random_recipes_from_mealplan(data.date, data.entry_type, end_date=data.end_date)
187-        if not random_recipes:
188-            raise not_found(self.t("mealplan.no-recipes-match-your-rules"))
189-


def _may_hold_datetime(annotation: Any) -> bool:
    if annotation is Any or annotation is object:
        return True
    if isinstance(annotation, type):
        return issubclass(annotation, datetime)
    if get_origin(annotation) is Annotat
... [14472 more characters]
````
</details>

**6. Bash** 
````
grep -n 'py:migrate' -A10 mise.toml; cat dev/code-generation/gen_ts_types.py | head -150; sed -n 75,120p mealie/db/models/group/group.py; sed -n 1,20p mealie/repos/repository_factory.py; sed -n 440,455p mealie/repos/repository_factory.py; cat mealie/db/models/_all_models.py 2>/dev/null; cat tests/fixtures/fixture_users.py | sed -n 56,125p; which node npx json2ts
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
141:[tasks."py:migrate"]
142:description = 'Generate a database migration, e.g. mise run py:migrate -- "add new column"'
143-run = "uv run alembic --config mealie/alembic/alembic.ini revision --autogenerate -m"
144-depends_post = ["py:format"]
145-
146-[tasks."py:package"]
147-description = "Build the Python sdist and wheel plus pinned requirements files in dist/"
148-depends = ["py:package:build"]
149-run = '''
150-version=$(python -c "import tomllib; print(tomllib.load(open('pyproject.toml', 'rb'))['project']['version'])")
151-uv export --no-dev --no-editable --no-emit-project --extra pgsql --format requirements-txt --output-file dist/dependencies.txt
152-cp dist/dependencies.txt dist/requirements.txt
import re
import subprocess
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from importlib import import_module
from pathlib import Path

from jinja2 import Template
from pydantic import BaseModel
from pydantic2ts import generate_typescript_defs
from pydantic2ts.cli.script import extract_pydantic_models
from utils import log

# ============================================================

template = """// This Code is auto generated by gen_ts_types.py
{% for name in global %}import type {{ name }} from "@/components/global/{{ name }}.vue";
{% endfor %}{% for name in layout %}import type {{ name }} from "@/components/layout/{{ name }}.vue";
{% endfor %}
declare module "vue" {
  export interface GlobalComponents {
    // Global Components
{% for name in global -%}
    {{ "    " }}{{ name }}: typeof {{ name }};
{% endfor -%}
    {{ "    " }}// Layout Components
{% for name in layout -%}
    {{ "    " }}{{ name }}: typeof {{ name }};
{% endfor -%}{{ "  }"}}
}

export {};

"""

CWD = Path(__file__).parent
PROJECT_DIR = Path(__file__).parent.parent.parent


@contextmanager
def forbid_extra_fields(models: Iterable[type[BaseModel]]) -> Iterator[None]:
    model_configs = {model: model.model_config.copy() for model in models}
    try:
        for model in model_configs:
            if model.model_config.get("extra") != "allow":
                model.model_config["extra"] = "forbid"
        yield
    finally:
        for model, config in model_configs.items():
            model.model_config.clear()
            model.model_config.update(config)


def generate_global_components_types() -> None:
    destination_file = PROJECT_DIR / "frontend" / "app" / "types" / "components.d.ts"

    component_paths = {
        "global":
... [7539 more characters]
````
</details>

**7. Bash** 
````
cat > mealie/db/models/household/notice.py <<'EOF'
from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import Date, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from ..group import Group
    from .household import Household


class HouseholdNotice(SqlAlchemyBase, BaseMixins):
    __tablename__ = "household_notices"
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = relationship("Group", back_populates="household_notices", single_parent=True)
    household_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("households.id"), nullable=False, index=True)
    household: Mapped[Household] = relationship("Household", back_populates="notices")

    title: FilterableColumn[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(String, nullable=False)
    until: FilterableColumn[date | None] = mapped_column(Date)

    @auto_init()
    def __init__(self, **_) -> None:
        pass
EOF
cat > mealie/schema/household/notice.py <<'EOF'
import datetime
from typing import Annotated

from pydantic import UUID4, ConfigDict, StringConstraints

from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel

NonBlankStr = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class NoticeCreate(MealieModel):
    title: NonBlankStr
    text: NonBlankStr
    until: datetime.date | None = None
    """The last day on which the notice is shown"""


class NoticeSave(NoticeCreate):
    group_id: UUID4
    household_id: UUID4


class NoticeOut(MealieOutModel):
    id: UUID4
    title: str
    text: str
    until: datetime.date | None = None
    model_config = ConfigDict(from_attributes=True)


class NoticeBoardOut(MealieOutModel):
    items: list[NoticeOut]
EOF
cat > mealie/repos/repository_notices.py <<'EOF'
from datetime import date

from sqlalchemy import or_

from mealie.db.models.household.notice import HouseholdNotice
from mealie.schema.household.notice import NoticeOut

from .repository_generic import HouseholdRepositoryGeneric


class RepositoryNotices(HouseholdRepositoryGeneric[NoticeOut, HouseholdNotice]):
    def get_shown(self, day: date) -> list[NoticeOut]:
        """The notices that are shown on `day`, the newest first"""
        stmt = (
            self._query()
            .filter_by(**self._filter_builder())
            .where(or_(HouseholdNotice.until.is_(None), HouseholdNotice.until >= day))
            .order_by(HouseholdNotice.created_at.desc(), HouseholdNotice.id)
        )
        return [self.schema.model_validate(x) for x in self.session
... [5042 more characters]
````
<details><summary>result, 2852 chars</summary>

````
<stdin>:36: DeprecationWarning: 'count' is passed as positional argument
42:from mealie.repos.repository_ai_provider import GroupRepositoryAIPromptOverride, GroupRepositoryAIProvider
43:from mealie.repos.repository_cookbooks import RepositoryCookbooks
44:from mealie.repos.repository_foods import RepositoryFood
45:from mealie.repos.repository_household import RepositoryHousehold, RepositoryHouseholdRecipes
46:from mealie.repos.repository_meal_plan_rules import RepositoryMealPlanRules
47:from mealie.repos.repository_units import RepositoryUnit
80:from .repository_generic import GroupRepositoryGeneric, HouseholdRepositoryGeneric
81:from .repository_group import RepositoryGroup
82:from .repository_meals import RepositoryMeals
83:from .repository_recipes import RepositoryRecipes
84:from .repository_shopping_list import RepositoryShoppingList
85:from .repository_users import RepositoryUserRatings, RepositoryUsers
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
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
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   mealie/db/models/group/group.py
	modified:   mealie/db/models/household/__init__.py
	modified:   mealie/db/models/household/household.py
	modified:   mealie/repos/repository_factory.py
	mod
... [352 more characters]
````
</details>

I've written the model, schema, repository and controller. Next I'm fixing a missing import and generating the database migration.


**8. Bash** 
````
sed -i 's/^from .repository_meals import RepositoryMeals$/&\nfrom .repository_notices import RepositoryNotices/' mealie/repos/repository_factory.py && export PRODUCTION=false TESTING=false; uv run --frozen alembic --config mealie/alembic/alembic.ini upgrade head 2>&1 | tail -3; uv run --frozen alembic --config mealie/alembic/alembic.ini revision --autogenerate -m "add household notices" 2>&1 | tail -15; git status --short
````
<details><summary>result, 1940 chars</summary>

````
                             position                                           
                    DEBUG    update 08880d089634 to             migration.py:808
                             a136609cde0f                                       
                             alembic.autogenerate.defaults                      
                    INFO     setting up autogenerate plugin       plugins.py:121
                             alembic.autogenerate.comments                      
                    INFO     Detected added table                  tables.py:125
                             'household_notices'                                
                    INFO     Detected added index             constraints.py:261
                             'ix_household_notices_created_at                   
                             ' on '('created_at',)'                             
                    INFO     Detected added index             constraints.py:261
                             'ix_household_notices_group_id'                    
                             on '('group_id',)'                                 
                    INFO     Detected added index             constraints.py:261
                             'ix_household_notices_household_                   
                             id' on '('household_id',)'                         
Generating /work/mealie/mealie/alembic/versions/2026-12-25-19.59.13_e187b8c704d9_add_household_notices.py ...  done
 M mealie/db/models/group/group.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/repos/repository_factory.py
 M mealie/routes/households/__init__.py
?? mealie/alembic/versions/2026-12-25-19.59.13_e187b8c704d9_add_household_notices.py
?? mealie/db/models/household/notice.py
?? mealie/repos/repository_notices.py
?? mealie/routes/households/controller_notices.py
?? mealie/schema/household/notice.py
````
</details>

**9. Bash** 
````
cat mealie/alembic/versions/2026-12-25*; export PRODUCTION=false; uv run --frozen python dev/code-generation/main.py schema types data-paths routes 2>&1 | tail -20; git status --short; git diff --stat
````
<details><summary>result, 4557 chars</summary>

````
"""add household notices

Revision ID: e187b8c704d9
Revises: a136609cde0f
Create Date: 2026-12-25 19:59:13.362488

"""
import sqlalchemy as sa
from alembic import op

import mealie.db.migration_types

# revision identifiers, used by Alembic.
revision = 'e187b8c704d9'
down_revision: str | None = 'a136609cde0f'
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('household_notices',
    sa.Column('id', mealie.db.migration_types.GUID(), nullable=False),
    sa.Column('group_id', mealie.db.migration_types.GUID(), nullable=False),
    sa.Column('household_id', mealie.db.migration_types.GUID(), nullable=False),
    sa.Column('title', sa.String(), nullable=False),
    sa.Column('text', sa.String(), nullable=False),
    sa.Column('until', sa.Date(), nullable=True),
    sa.Column('created_at', mealie.db.migration_types.NaiveDateTime(), nullable=True),
    sa.Column('update_at', mealie.db.migration_types.NaiveDateTime(), nullable=True),
    sa.ForeignKeyConstraint(['group_id'], ['groups.id'], ),
    sa.ForeignKeyConstraint(['household_id'], ['households.id'], ),
    sa.PrimaryKeyConstraint('id')
    )
    with op.batch_alter_table('household_notices', schema=None) as batch_op:
        batch_op.create_index(batch_op.f('ix_household_notices_created_at'), ['created_at'], unique=False)
        batch_op.create_index(batch_op.f('ix_household_notices_group_id'), ['group_id'], unique=False)
        batch_op.create_index(batch_op.f('ix_household_notices_household_id'), ['household_id'], unique=False)

    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    with op.batch_alter_table('household_notices', schema=None) as batch_op:
        batch_op.drop_index(batch_op.f('ix_household_notices_household_id'))
        batch_op.drop_index(batch_op.f('ix_household_notices_group_id'))
        batch_op.drop_index(batch_op.f('ix_household_notices_created_at'))

    op.drop_table('household_notices')
    # ### end Alembic commands ###
    func()
    ~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 265, in main
    generate_typescript_types()
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 240, in generate_typescript_types
    subprocess.run(
    ~~~~~~~~~~~~~~^
        ["pnpm", "lint", "--fix", *(str(path
... [2057 more characters]
````
</details>

**10. Bash** 
````
sed -n 160,265p dev/code-generation/gen_ts_types.py; uv run --frozen ruff format mealie/schema mealie/alembic dev tests/utils; uv run --frozen ruff check --fix mealie tests; git status --short; grep -n notice tests/utils/api_routes/__init__.py; ls frontend/app/lib/api/types; which pnpm json2ts
````
<details><summary>result (error), 5136 chars</summary>

````
Exit code 1

                elif type_name := extract_interface_name(line):
                    if not contains_number(type_name):
                        continue

                    replacement_map[type_name] = remove_numbers(type_name)
                    if "}" not in line:
                        wait_for_close_bracket = True
                    lines_to_skip.add(i)

                elif skip_comments and is_comment_line(line):
                    lines_to_skip.add(i)

                # we've passed the opening comments and empty line at the header
                elif not skip_comments and not line.strip():
                    skip_comments = True

        # Second pass: rewrite or remove lines as needed.
        # We have to do two passes here because definitions don't always appear in the same order as their usage.
        lines = []
        with open(file) as f:
            for i, line in enumerate(f.readlines()):
                if i in lines_to_skip:
                    continue

                if type_name := extract_property_type_name(line):
                    if type_name in replacement_map:
                        line = line.replace(type_name, replacement_map[type_name])

                lines.append(line)

        with open(file, "w") as f:
            f.writelines(lines)

    def path_to_module(path: Path) -> str:
        return ".".join(path.relative_to(PROJECT_DIR).parts)

    schema_path = PROJECT_DIR / "mealie" / "schema"
    types_dir = PROJECT_DIR / "frontend" / "app" / "lib" / "api" / "types"

    ignore_dirs = ["__pycache__", "static", "_mealie"]

    skipped_files: list[Path] = []
    skipped_dirs: list[Path] = []
    failed_modules: list[Path] = []

    generator_inputs = []
    for module in schema_path.iterdir():
        if module.is_dir() and module.stem in ignore_dirs:
            skipped_dirs.append(module)
            continue

        if not module.is_dir() or not module.joinpath("__init__.py").is_file():
            skipped_files.append(module)
            continue

        ts_out_name = module.name.replace("_", "-") + ".ts"
        out_path = types_dir.joinpath(ts_out_name)

        try:
            path_as_module = path_to_module(module)
            models = extract_pydantic_models(import_module(path_as_module))
            generator_inputs.append((module, path_as_module, out_path, models))
        except Exception:
            failed_modules.append(module)
            log.exception(f"Module Error: {module}")

    
... [2636 more characters]
````
</details>

**11. Bash** 
````
export PRODUCTION=false; uv run --frozen python dev/code-generation/main.py schema data-paths routes 2>&1 | tail -5; uv run --frozen ruff format . | tail -2; git diff --stat; git diff mealie/schema/household/__init__.py mealie/schema/admin/__init__.py | head -60; cd frontend && timeout 500 pnpm install --frozen-lockfile 2>&1 | tail -8
````
<details><summary>result, 3434 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
                    INFO     Generating pytest routes...              main.py:54
[12/25/26 19:59:37] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
785 files left unchanged
 mealie/db/models/group/group.py         |  3 ++
 mealie/db/models/household/__init__.py  |  2 +
 mealie/db/models/household/household.py |  3 ++
 mealie/repos/repository_factory.py      | 14 ++++++
 mealie/routes/households/__init__.py    |  2 +
 mealie/schema/_mealie/__init__.py       |  8 ++--
 mealie/schema/admin/__init__.py         | 16 +++----
 mealie/schema/group/__init__.py         | 12 +++---
 mealie/schema/household/__init__.py     | 55 +++++++++++++-----------
 mealie/schema/openai/__init__.py        |  4 +-
 mealie/schema/recipe/__init__.py        | 76 ++++++++++++++++-----------------
 mealie/schema/response/__init__.py      | 16 +++----
 mealie/schema/user/__init__.py          | 14 +++---
 tests/utils/api_routes/__init__.py      |  7 +++
 14 files changed, 134 insertions(+), 98 deletions(-)
diff --git a/mealie/schema/admin/__init__.py b/mealie/schema/admin/__init__.py
index 17242b7..d7030fc 100644
--- a/mealie/schema/admin/__init__.py
+++ b/mealie/schema/admin/__init__.py
@@ -7,20 +7,20 @@ from .maintenance import MaintenanceStorageDetails, MaintenanceSummary
 from .migration import MigrationFile, Migrations
 
 __all__ = [
-    "AllBackups",
-    "BackupFile",
-    "MaintenanceStorageDetails",
-    "MaintenanceSummary",
+    "DebugResponse",
+    "EmailReady",
+    "EmailSuccess",
+    "EmailTest",
     "AdminAboutInfo",
     "AppInfo",
     "AppStartupInfo",
     "AppStatistics",
     "AppTheme",
     "CheckAppConfig",
-    "DebugResponse",
-    "EmailReady",
-    "EmailSuccess",
-    "EmailTest",
     "MigrationFile",
     "Migrations",
+    "MaintenanceStorageDetails",
+    "MaintenanceSummary",
+    "AllBackups",
+    "BackupFile",
 ]
diff --git a/mealie/schema/household/__init__.py b/mealie/schema/household/__init__.py
index 7e1ac90..c31e0b3 100644
--- a/mealie/schema/household/__init__.py
+++ b/mealie/schema/household/__init__.py
@@ -66,27 +66,22 @@ from .household_preferences import (
 )
... [934 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie && git checkout mealie/schema && python3 - <<'EOF'
p='mealie/schema/household/__init__.py'
s=open(p).read()
a="from .webhook import"
s=s.replace(a,"from .notice import NoticeBoardOut, NoticeCreate, NoticeOut, NoticeSave\n"+a,1)
s=s.replace("__all__ = [\n",'__all__ = [\n    "NoticeBoardOut",\n    "NoticeCreate",\n    "NoticeOut",\n    "NoticeSave",\n',1)
open(p,'w').write(s)
EOF
git status --short; ls frontend/node_modules 2>/dev/null | head -3; ls frontend/node_modules/.bin 2>/dev/null | grep -i "json2ts\|eslint"; git diff tests/utils; which json2ts
````
<details><summary>result (error), 1692 chars</summary>

````
Exit code 1
Updated 8 paths from the index
 M mealie/db/models/group/group.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/repos/repository_factory.py
 M mealie/routes/households/__init__.py
 M mealie/schema/household/__init__.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-19.59.13_e187b8c704d9_add_household_notices.py
?? mealie/db/models/household/notice.py
?? mealie/repos/repository_notices.py
?? mealie/routes/households/controller_notices.py
?? mealie/schema/household/notice.py
@mdi
@nuxt
@nuxtjs
eslint
eslint-config-prettier
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..875bd0a 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -121,6 +121,8 @@ households_mealplans_today = "/api/households/mealplans/today"
 """`/api/households/mealplans/today`"""
 households_members = "/api/households/members"
 """`/api/households/members`"""
+households_notices = "/api/households/notices"
+"""`/api/households/notices`"""
 households_permissions = "/api/households/permissions"
 """`/api/households/permissions`"""
 households_preferences = "/api/households/preferences"
@@ -444,6 +446,11 @@ def households_mealplans_rules_item_id(item_id):
     return f"{prefix}/households/mealplans/rules/{item_id}"
 
 
+def households_notices_item_id(item_id):
+    """`/api/households/notices/{item_id}`"""
+    return f"{prefix}/households/notices/{item_id}"
+
+
 def households_recipe_actions_item_id(item_id):
     """`/api/households/recipe-actions/{item_id}`"""
     return f"{prefix}/households/recipe-actions/{item_id}"
````
</details>

**13. Bash** 
````
cd /work/mealie && mkdir .codegen-tmp && timeout 200 npm install --prefix ./.codegen-tmp --cache ./.codegen-tmp/cache json-schema-to-typescript 2>&1 | tail -3; export PRODUCTION=false; PATH="$PWD/.codegen-tmp/node_modules/.bin:$PATH" uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -v "^ " | tail -15; git status --short; cd frontend && grep '"lint"' package.json
````
<details><summary>result, 2893 chars</summary>

````
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
[12/25/26 19:59:59] INFO     Saved typescript definitions to       script.py:279
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ pnpm lint:security && pnpm lint:js --fix /work/mealie/frontend/app/lib/api/types/recipe.ts /work/mealie/frontend/app/lib/api/types/response.ts /work/mealie/frontend/app/lib/api/types/analytics.ts /work/mealie/frontend/app/lib/api/types/admin.ts /work/mealie/frontend/app/lib/api/types/group.ts /work/mealie/frontend/app/lib/api/types/labels.ts /work/mealie/frontend/app/lib/api/types/reports.ts /work/mealie/frontend/app/lib/api/types/household.ts /work/mealie/frontend/app/lib/api/types/cookbook.ts /work/mealie/frontend/app/lib/api/types/user.ts /work/mealie/frontend/app/lib/api/types/meal-plan.ts /work/mealie/frontend/app/lib/api/types/openai.ts
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ node eslint-rules/check-security-rules.mjs
node:internal/modules/esm/resolve:275

Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
}

Node.js v22.23.5
[ELIFECYCLE] Command failed with exit code 1.
[ELIFECYCLE] Command failed with exit code 1.
Traceback (most recent call last):
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/household.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/db/models/group/group.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/repos/repository_factory.py
 M mealie/routes/households/__init__.py

... [393 more characters]
````
</details>

The TypeScript types generated; only the lint step after them failed. I'm now checking the diff and keeping only the changes that belong to notices.


**14. Bash** 
````
cd /work/mealie && rm -rf .codegen-tmp && git diff frontend
````
<details><summary>result, 3014 chars</summary>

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
diff --git a/frontend/app/lib/api/types/household.ts b/frontend/app/lib/api/types/household.ts
index 3b40020..0eaa33b 100644
--- a/frontend/app/lib/api/types/household.ts
+++ b/frontend/app/lib/api/types/household.ts
@@ -280,6 +280,27 @@ export interface InviteTokenSave {
   householdId: string;
   token: string;
 }
+export interface NoticeBoardOut {
+  items: NoticeOut[];
+}
+export interface NoticeOut {
+  id: string;
+  title: string;
+  text: string;
+  until: string | null;
+}
+export interface NoticeCreate {
+  title: string;
+  text: string;
+  until?: string | null;
+}
+export interface NoticeSave {
+  title: string;
+  text: string;
+  until?: string | null;
+  groupId: string;
+  householdId: string;
+}
 export interface SetPermissions {
   userId: string;
   canManageHousehold?: boolean;
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 6272589..f386d89 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -5,6 +5,7 @@
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
 */
 
+export type PlanEntryCopyMode = "append" | "replace" | "skip";
 export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
 export type PlanRulesDay = "monday" | "tuesday" | "wednesday" | "thursday" | "friday" | "saturday" | "sunday" | "unset";
 export type PlanRulesType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert" | "unset";
@@ -16,14 +17,15 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
-export interface PlanEntryCreate {
-  date: string;
-  endDate?: string | null;
-  entryType?: PlanEntryType;
-  title?: string;
-  text?: string;
-  recipeId?: string | null;
-  recipeScale?: number;
+export interface PlanEntryCopyCreate {
+  startDate: string;
+  endDate: string;
+  targetStartDate: string;
+  mode?: PlanEntryCopyMode;
+}
+export interface PlanEntryC
... [514 more characters]
````
</details>

**15. Bash** 
````
git checkout frontend/app/lib/api/types/analytics.ts frontend/app/lib/api/types/meal-plan.ts && python3 - <<'EOF'
p='mealie/routes/households/controller_notices.py'
s=open(p).read().replace("        self.mixins.get_one(item_id)\n        return self.mixins.delete_one(item_id)\n","        return self.mixins.delete_one(item_id)\n")
open(p,'w').write(s)
EOF
cat > tests/integration_tests/user_household_tests/test_household_notices.py <<'EOF'
from datetime import date, datetime, timedelta
from uuid import uuid4

import pytest
from dateutil.tz import tzlocal
from fastapi.testclient import TestClient

from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def today() -> date:
    return datetime.now(tz=tzlocal()).date()


def notice_data(until: date | None = None) -> dict:
    return {"title": random_string(), "text": random_string(), "until": until.isoformat() if until else None}


def post_notice(api_client: TestClient, user: TestUser, until: date | None = None) -> dict:
    response = api_client.post(api_routes.households_notices, json=notice_data(until), headers=user.token)
    assert response.status_code == 201
    return response.json()


def shown_ids(api_client: TestClient, user: TestUser) -> list[str]:
    response = api_client.get(api_routes.households_notices, headers=user.token)
    assert response.status_code == 200
    return [item["id"] for item in response.json()["items"]]


def test_create_notice(api_client: TestClient, unique_user: TestUser):
    data = notice_data(today() + timedelta(days=3))

    response = api_client.post(api_routes.households_notices, json=data, headers=unique_user.token)

    assert response.status_code == 201
    notice = response.json()
    assert notice == {"id": notice["id"], **data}
    assert notice["id"] in shown_ids(api_client, unique_user)


def test_every_member_can_use_the_board(api_client: TestClient, unique_user: TestUser, unprivileged_user: TestUser):
    notice = post_notice(api_client, unprivileged_user)
    assert notice["id"] in shown_ids(api_client, unique_user)

    url = api_routes.households_notices_item_id(post_notice(api_client, unique_user)["id"])
    assert api_client.put(url, json=notice_data(), headers=unprivileged_user.token).status_code == 200
    assert api_client.delete(url, headers=unprivileged_user.token).status_code == 200


@pytest.mark.parametrize(
    "data",
    [
        {"text": "text"},
        {"title": "title"},
        {"title": " ", "text": "text"},
        {"title": "title", "text": ""},
        {"title": "title", "text": "text", "until": "tomorrow"},
    ],
)
def test_create_notice_invalid(api_client: TestClient, unique_user: TestUser, data: dict):
    response = api_client.post(api_routes.households_notices, json=data, headers=unique_user.token)

    assert response.status_code == 422


def test_get_notices_hides_past_notices(api_client: TestClient, unique_user: TestUser):
    past = post_
... [2862 more characters]
````
<details><summary>result, 246 chars</summary>

````
Updated 2 paths from the index
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
..............                                                           [100%]
````
</details>

**16. Bash** 
````
cat >> tests/integration_tests/user_household_tests/test_household_notices.py <<'EOF'


def test_delete_household_with_notices(api_client: TestClient, admin_user: TestUser):
    household = api_client.post(
        api_routes.admin_households,
        json={"name": random_string(), "groupId": admin_user.group_id},
        headers=admin_user.token,
    ).json()
    repos = get_repositories(admin_user.repos.session, group_id=UUID(admin_user.group_id), household_id=household["id"])
    repos.notices.create(
        NoticeSave(title="title", text="text", group_id=admin_user.group_id, household_id=household["id"])
    )

    response = api_client.delete(api_routes.admin_households_item_id(household["id"]), headers=admin_user.token)

    assert response.status_code == 200
    assert repos.notices.get_all() == []
EOF
sed -i 's/^from uuid import uuid4$/from uuid import UUID, uuid4/; s/^from fastapi.testclient import TestClient$/&\n\nfrom mealie.repos.all_repositories import get_repositories\nfrom mealie.schema.household.notice import NoticeSave/' tests/integration_tests/user_household_tests/test_household_notices.py
grep -n "def admin_user" tests/fixtures/*.py; export PRODUCTION=false; uv run --frozen ruff format . | tail -1; uv run --frozen ruff check . ; uv run --frozen mypy mealie 2>&1 | tail -5; grep -n 'py:mypy' -A4 mise.toml; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/test_alembic* tests/integration_tests/user_group_tests -q 2>&1 | tail -25; ls tests/unit_tests; git status --short
````
<details><summary>result, 5577 chars</summary>

````
tests/fixtures/fixture_admin.py:22:def admin_user(session: Session, api_client: TestClient):
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
786 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/user_household_tests/test_household_notices.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 1 error.
[*] 1 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
115:[tasks."py:mypy"]
116-description = "Type check Python code"
117-run = "uv run mypy mealie"
118-
119-[tasks."py:semgrep"]
--
129:depends = ["py:format", "py:lint", "py:semgrep", "py:mypy", "py:test"]
130-
131-[tasks."py:coverage"]
132-description = "Run Python tests with coverage and open the HTML report"
133-run = [
[INFO|migration|L611] 2026-12-25T20:00:47: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T20:00:47: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T20:00:47: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T20:00:47: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T20:00:47: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T20:00:47: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T20:00:47: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T20:00:47: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T20:00:47: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T20:00:47: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T20:00:47: Running upgrade 1e
... [3077 more characters]
````
</details>

**17. Bash** 
````
export PRODUCTION=false; uv run --frozen ruff check --fix . 2>&1|tail -2; uv run --frozen ruff format --check .|tail -1; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/integration_tests/user_group_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py -q -p no:cacheprovider > /work/mealie/.pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" .pt.log | tail -20; rm .pt.log; git status --short
````
<details><summary>result, 1252 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 1 error (1 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
786 files already formatted
1
                                f'Migration "{migration_func.__name__}" failed on backup "{backup_path}"'
                            f'failed on backup "{backup_path}"'
FAILED tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py::test_database_restore_data
 M frontend/app/lib/api/types/household.ts
 M mealie/db/models/group/group.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/repos/repository_factory.py
 M mealie/routes/households/__init__.py
 M mealie/schema/household/__init__.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-19.59.13_e187b8c704d9_add_household_notices.py
?? mealie/db/models/household/notice.py
?? mealie/repos/repository_notices.py
?? mealie/routes/households/controller_notices.py
?? mealie/schema/household/notice.py
?? tests/integration_tests/user_household_tests/test_household_notices.py
````
</details>

**18. Bash** 
````
export PRODUCTION=false; uv run --frozen pytest tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py -q -p no:cacheprovider -k restore_data > .pt.log 2>&1; echo $?; grep -E "^E |Error|passed|failed" .pt.log | head -30; rm .pt.log; git stash -u && uv run --frozen pytest tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py -q -p no:cacheprovider -k restore_data 2>&1 | grep -E "passed|failed" | tail -5; git stash pop
````
<details><summary>result, 1182 chars</summary>

````
0
Saved working directory and index state WIP on main: 05ff798 Initial commit
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   frontend/app/lib/api/types/household.ts
	modified:   mealie/db/models/group/group.py
	modified:   mealie/db/models/household/__init__.py
	modified:   mealie/db/models/household/household.py
	modified:   mealie/repos/repository_factory.py
	modified:   mealie/routes/households/__init__.py
	modified:   mealie/schema/household/__init__.py
	modified:   tests/utils/api_routes/__init__.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	mealie/alembic/versions/2026-12-25-19.59.13_e187b8c704d9_add_household_notices.py
	mealie/db/models/household/notice.py
	mealie/repos/repository_notices.py
	mealie/routes/households/controller_notices.py
	mealie/schema/household/notice.py
	tests/integration_tests/user_household_tests/test_household_notices.py

no changes added to commit (use "git add" and/or "git commit -a")
Dropped refs/stash@{0} (b36e8ba3b0895b4729004299de30d482a206c330)
````
</details>

**19. Bash** 
````
export PRODUCTION=false; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/integration_tests/user_group_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py -p no:cacheprovider > .pt.log 2>&1; echo $?; grep -E "[0-9]+ passed|^FAILED|^E  " .pt.log | head -30; 
````
<details><summary>result, 21072 chars</summary>

````
1
E           TypeError: SQLite Date type only accepts Python date objects as input.
E           sqlalchemy.exc.StatementError: (builtins.TypeError) SQLite Date type only accepts Python date objects as input.
E           [SQL: INSERT INTO household_notices (id, group_id, household_id, title, text, until, created_at, update_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)]
E           [parameters: [{'id': '97d7d3fb3387490bb07ca0f995c21a5c', 'group_id': 'a76a44665a554a7eba955198a47dcbf3', 'household_id': 'de135cf07f1248139459ab59f5034fbe', 'title' ... (41 characters truncated) ... til': '2026-12-28', 'created_at': datetime.datetime(2026, 12, 25, 20, 4, 42, 593780), 'update_at': datetime.datetime(2026, 12, 25, 20, 4, 42, 593782)}, {'id': '062726569d384fd8bb4b13adedc76c7b', 'group_id': 'a76a44665a554a7eba955198a47dcbf3', 'household_id': 'de135cf07f1248139459ab59f5034fbe', 'title' ... (33 characters truncated) ... we', 'until': None, 'created_at': datetime.datetime(2026, 12, 25, 20, 4, 42, 668068), 'update_at': datetime.datetime(2026, 12, 25, 20, 4, 42, 668071)}, {'id': '5ad376dc703c49468e84b6d5b71b681f', 'group_id': 'a76a44665a554a7eba955198a47dcbf3', 'household_id': 'de135cf07f1248139459ab59f5034fbe', 'title' ... (41 characters truncated) ... til': '2026-12-24', 'created_at': datetime.datetime(2026, 12, 25, 20, 4, 42, 799555), 'update_at': datetime.datetime(2026, 12, 25, 20, 4, 42, 799557)}, {'id': '89b691697e60406fa6e3add31e72e485', 'group_id': 'a76a44665a554a7eba955198a47dcbf3', 'household_id': 'de135cf07f1248139459ab59f5034fbe', 'title' ... (41 characters truncated) ... til': '2026-12-25', 'created_at': datetime.datetime(2026, 12, 25, 20, 4, 42, 811174), 'update_at': datetime.datetime(2026, 12, 25, 20, 4, 42, 811176)}, {'id': 'b48d49bdc3e84ff5906cd2155e5b1738', 'group_id': 'a76a44665a554a7eba955198a47dcbf3', 'household_id': 'de135cf07f1248139459ab59f5034fbe', 'title' ... (33 characters truncated) ... st', 'until': None, 'created_at': datetime.datetime(2026, 12, 25, 20, 4, 42, 825303), 'update_at': datetime.datetime(2026, 12, 25, 20, 4, 42, 825306)}, {'id': '5591b2f286e044d18f041d769c6bd798', 'group_id': 'a76a44665a554a7eba955198a47dcbf3', 'household_id': 'de135cf07f1248139459ab59f5034fbe', 'title' ... (33 characters truncated) ... s6', 'until': None, 'created_at': datetime.datetime(2026, 12, 25, 20, 4, 42, 853639), 'update_at': datetime.datetime(2026, 12, 25, 20, 4, 43, 538884)}, {'id': '1e3404526bd44533840f6d0f22a4b0d0', 'group_id': 'a76a44665a554a7eba955198a47dcbf3',
... [18572 more characters]
````
</details>

This is a real bug in my change: a backup restore can't load the new `until` date column. I'm fixing how the restore converts it.


**20. Bash** 
````
rm .pt.log; grep -n "date\|Date\|def " mealie/services/backups_v2/alchemy_exporter.py | head -60
````
<details><summary>result, 1606 chars</summary>

````
1:import datetime
25:    def __init__(self, connection: Connection, dialect_name: str, *, logger: Logger | None = None):
32:    def __enter__(self):
40:    def __exit__(self, exc_type, exc_val, exc_tb):
59:    look_for_datetime = {
61:        "update_at",
62:        "date_updated",
67:        "completed_date",
70:    """Column names restored back into datetimes. Anything stored as a `NaiveDateTime` and missing
71:    here comes back from a backup as a string; `test_every_datetime_column_survives_a_backup` guards
73:    look_for_date = {"date_added", "date", "end_date"}
76:    class DateTimeParser(BaseModel):
77:        date: datetime.date | None = None
78:        dt: datetime.datetime | None = None
79:        time: datetime.time | None = None
81:    def __init__(self, connection_str: str) -> None:
90:    def is_uuid(value: Any) -> bool:
98:    def is_valid_foreign_key(db_dump: dict[str, list[dict]], fk: ForeignKey, fk_value: Any) -> bool:
111:    def convert_types(self, data: dict) -> dict:
125:                if key in self.look_for_datetime:
126:                    data[key] = self.DateTimeParser(dt=value).dt
127:                if key in self.look_for_date:
128:                    data[key] = self.DateTimeParser(date=value).date
130:                    data[key] = self.DateTimeParser(time=value).time
133:    def clean_rows(self, db_dump: dict[str, list[dict]], table: Table, rows: list[dict]) -> list[dict]:
160:    def dump_schema(self) -> dict:
179:    def dump(self) -> dict[str, list[dict]]:
202:    def restore(self, db_dump: dict) -> None:
262:    def drop_all(self) -> None:
````
</details>

**21. Bash** 
````
sed -i 's/look_for_date = {"date_added", "date", "end_date"}/look_for_date = {"date_added", "date", "end_date", "until"}/' mealie/services/backups_v2/alchemy_exporter.py && grep -rn "test_every_datetime_column_survives_a_backup" -B8 -A25 tests
````
<details><summary>result, 2962 chars</summary>

````
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-13-    data = exporter.dump()
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-14-
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-15-    assert data["alembic_version"] == alembic_versions()
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-16-    assert json.dumps(data, indent=4)  # Make sure data is json-serializable
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-17-
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-18-    exporter.engine.dispose()
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-19-
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-20-
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py:21:def test_every_datetime_column_survives_a_backup():
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-22-    """Restores rebuild datetimes by column name, so an unregistered one comes back as a string.
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-23-
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-24-    The failure is silent at backup time and only shows up on restore, so this asserts the two stay
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-25-    in step rather than waiting for someone to notice a broken restore.
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-26-    """
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-27-    datetime_columns = {
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-28-        column.name
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-29-        for table in SqlAlchemyBase.metadata.tables.values()
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-30-        for column in table.columns
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-31-        if isinstance(column.type, NaiveDateTime)
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-32-    }
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-33-
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-34-    unregistered = datetime_columns - AlchemyExporter.look_for_datetime
tests/unit_tests/services_tests/
... [462 more characters]
````
</details>

**22. Bash** 
````
f=tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py && cat >> $f <<'EOF'


def test_every_date_column_survives_a_backup():
    """Restores rebuild dates by column name, the same as datetimes"""
    date_columns = {
        column.name
        for table in SqlAlchemyBase.metadata.tables.values()
        for column in table.columns
        if isinstance(column.type, Date)
    }

    unregistered = date_columns - AlchemyExporter.look_for_date
    assert not unregistered, f"date columns missing from AlchemyExporter.look_for_date: {sorted(unregistered)}"
EOF
head -12 $f
````
<details><summary>result, 422 chars</summary>

````
import json

from mealie.core.config import get_app_settings
from mealie.db.models._model_base import SqlAlchemyBase
from mealie.db.models._model_utils.datetime import NaiveDateTime
from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter
from tests.utils.alembic_reader import alembic_versions


def test_alchemy_exporter():
    settings = get_app_settings()
    exporter = AlchemyExporter(settings.DB_URL)
````
</details>

**23. Bash** 
````
sed -i 's/^import json$/import json\n\nfrom sqlalchemy import Date/; ' tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py && sed -i '/^from sqlalchemy import Date$/{n;/^$/{n;/^from mealie.core/!b}}' tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py; export PRODUCTION=false; uv run --frozen ruff check --fix . | tail -2; uv run --frozen ruff format . | tail -1; uv run --frozen ruff check .; uv run --frozen mypy mealie | tail -1; head -8 tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/integration_tests/user_group_tests tests/unit_tests/repository_tests tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py -p no:cacheprovider > .pt.log 2>&1; echo $?; grep -E "[0-9]+ passed|^FAILED" .pt.log | tail -5; rm .pt.log
cat > /work/handoff/worklog.md <<'EOF'
# Work log

1. **Alembic without env** (minor): `uv run alembic ... revision --autogenerate` failed with a settings validation error. Wanted it to run like the `mise` task. Set `PRODUCTION=false` and it worked.
2. **Codegen, schema exports** (minor): the generator reordered `__all__` in eight `mealie/schema/*/__init__.py` files that I did not touch. Wanted a diff for notices only. Restored them and added the notice entries to `household/__init__.py` by hand.
3. **Codegen, TypeScript types** (major): `json2ts` was not installed. Installed `json-schema-to-typescript` into a temporary folder in the repo, then removed it. The final `pnpm lint --fix` step still failed (`frontend/.nuxt/eslint.config.mjs` is missing), so the frontend lint did not run. The crash also stops the later generators, so I ran `data-paths` and `routes` separately.
4. **Codegen, stale frontend types** (minor): the generator also changed `meal-plan.ts` and `analytics.ts`, unrelated to this task. Restored them; `meal-plan.ts` appears to be stale on `main`.
5. **Backup restore** (major, fixed): `AlchemyExporter` converts date columns from a fixed list of names, so `until` came back as a string and restore failed. The new tests did not show it; the wider backup tests did, only when notices existed in the database. Added `until` to the list and added a guard test for date columns.
EOF
git add -A && git status --short && git commit -qm "feat: add a notice board for households

Add \`/api/households/notices\`. Household members can post, read, change, and delete notices.
A notice with an \`until\` date shows until the end of that day, in the server time zone.

Add \`until\` to the date columns that a backup restore converts.
````
<details><summary>result, 2841 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
786 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
import json

from sqlalchemy import Date

from mealie.core.config import get_app_settings
from mealie.db.models._model_base import SqlAlchemyBase
from mealie.db.models._model_utils.datetime import NaiveDateTime
from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter
0
594 passed in 61.73s (0:01:01)
M  frontend/app/lib/api/types/household.ts
A  mealie/alembic/versions/2026-12-25-19.59.13_e187b8c704d9_add_household_notices.py
M  mealie/db/models/group/group.py
M  mealie/db/models/household/__init__.py
M  mealie/db/models/household/household.py
A  mealie/db/models/household/notice.py
M  mealie/repos/repository_factory.py
A  mealie/repos/repository_notices.py
M  mealie/routes/households/__init__.py
A  mealie/routes/households/controller_notices.py
M  mealie/schema/household/__init__.py
A  mealie/schema/household/notice.py
M  mealie/services/backups_v2/alchemy_exporter.py
A  tests/integration_tests/user_household_tests/test_household_notices.py
M  tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py
M  tests/utils/api_routes/__init__.py
a762836 feat: add a notice board for households
 frontend/app/lib/api/types/household.ts            |  21 +++
 ...-19.59.13_e187b8c704d9_add_household_notices.py |  59 ++++++++
 mealie/db/models/group/group.py                    |   3 +
 mealie/db/models/household/__init__.py             |   2 +
 mealie/db/models/household/household.py            |   3 +
 mealie/db/models/household/notice.py               |  30 ++++
 mealie/repos/repository_factory.py                 |  14 ++
 mealie/repos/repository_notices.py                 |  20 +++
 mealie/routes/households/__init__.py               |   2 +
 mealie/routes/households/controller_notices.py     |  44 ++++++
 mealie/schema/household/__init__.py                |   5 +
 mealie/schema/household/notice.py  
... [341 more characters]
````
</details>

The household notice board is built at `/api/households/notices` with post, read, change and delete, and it's committed as one commit (`a762836`).

**What's in it**
- A notices table with a migration, plus the schema, repository and controller. Deleting a household or group also removes its notices.
- A fix to backup restore. Without it, a backup containing a notice with an `until` date failed to restore. I added a test so a new date column can't be missed again.
- New tests for the endpoints, including that other households and other groups can't see, change or delete a notice.

**What I decided for you**
- **Who can change notices:** any household member can change or delete any notice, not only their own. Notices don't record who posted them.
- **"Today":** `until` is judged by the server's local date, the same way today's meal plan is.
- **No pagination:** `GET` returns every notice still shown, as `{"items": [...]}`. Other list endpoints here are paginated, but a default page size would have hidden notices.
- **Expired notices:** they are hidden, not deleted. You can still extend or delete one if you have its id, and posting with a past `until` is accepted.
- **Changing a notice:** `PUT` replaces all fields, so leaving out `until` removes the end date. It doesn't move the notice to the top.
- **Empty values:** a blank `title` or `text` is rejected with 422, as is an id that isn't a valid UUID.

**Checks**

| Check | Result |
|---|---|
| `ruff check` and `ruff format` | pass |
| `mypy mealie` | no issues |
| `pytest`, 3 workers: household, admin and group integration tests; repository, backup, Alembic and code generation unit tests | 594 passed |
| Frontend lint and tests | not run |
| PostgreSQL | not tested |
| Full test suite and semgrep | not run |

The TypeScript types for notices are generated and committed in `household.ts`, but the generator's final lint step failed because the frontend isn't fully set up. The generator also showed changes to `meal-plan.ts` that have nothing to do with notices, so that file looks out of date already. I left it alone.

The work log is in `/work/handoff/worklog.md`.
