# 2 / s3


**1. Bash** 
````
git log --oneline|head -5 && git status --short && ls /work /work/handoff; cat CONTRIBUTING.md | sed -n '/Writing Style/,+30p'; ls mealie/routes/households mealie/schema/meal_plan mealie/repos mealie/services/household_services; grep -rniE "mealplan|meal_plan|GroupMealPlan" mealie --include=*.py -l | grep -v alembic
````
<details><summary>result, 4940 chars</summary>

````
bd4b82c feat: add the meal plan to a shopping list in one call
caf113e feat: meal suggestions in the meal plan
054847e Initial commit
/work:
handoff
mealie

/work/handoff:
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
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feat
... [2440 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/mealie && cat routes/households/controller_mealplan.py routes/households/__init__.py services/household_services/mealplan_service.py repos/repository_meals.py schema/meal_plan/new_meal.py db/models/household/mealplan.py db/models/household/preferences.py core/exceptions.py
````
<details><summary>result, 2190 chars</summary>

````
<persisted-output>
Output too large (48.3KB). Full output saved to: /root/.claude/projects/-work-mealie/4bfe4956-9620-4110-a1d9-f0d23fb157f8/tool-results/b91em3qbh.txt

Preview (start and end):
from datetime import date, timedelta
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanEntriesOfOthers, mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
[… 46.4KB omitted …]
    """

    pass


class MissingRequiredData(Exception):
    """
    This exception is raised when a full-replacement update is missing data that the
    resource cannot exist without.
    """

    pass


class NoEntryFound(Exception):
    """
    This exception is raised when a user tries to access a resource that does not exist.
    """

    pass


class MealPlanEntriesChanged(Exception):
    """
    This exception is raised when meal plan entries change during a reorder operation.
    """

    pass


class OpenAIServiceError(Exception):
    """
    This exception is raised when there is an error communicating with OpenAI services.
    """

    pass


class RateLimitError(Exception):
    """
    This exception is raised when an external API returns a rate limit (429) error.
    """

    pass


class VideoDownloadError(Exception):
    """
    This exception is raised when there is an error downloading or processing a video.
    """

    pass


def mealie_registered_exceptions(t: Translator) -> dict:
    """
    This function returns a dictionary of all the globally registered exceptions in the Mealie application.
    """

    return {
        PermissionDenied: t.t("exceptions.permission-denied"),
        NoEntryFound: t.t("exceptions.no-entry-found"),
        IntegrityError: t.t("exceptions.integrity-error"),
        RecursiveRecipe: t.t("exceptions.recursive-recipe-link"),
    }


class UserLockedOut(Exception): ...


class MissingClaimException(Exception): ...
</persisted-output>
````
</details>

**3. Bash** 
````
grep -rnE "\.meals\b|GroupMealPlan\b|group_meal_plan|mealplan_service|MealPlanService|meal_plan_entries|mealplan_entries" --include=*.py . | grep -v "^./alembic\|^./schema/meal_plan/__init__"; cat routes/households/controller_household_self_service.py routes/_base/mixins.py routes/_base/base_controllers.py routes/_base/checks.py; ls alembic/versions | tail -5; git log -2 --stat | cat
````
<details><summary>result, 28066 chars</summary>

````
./routes/households/controller_mealplan_rules.py:21:        return self.repos.group_meal_plan_rules
./routes/households/controller_mealplan.py:40:from mealie.services.household_services.mealplan_service import MealPlanService
./routes/households/controller_mealplan.py:57:        return self.repos.meals
./routes/households/controller_mealplan.py:143:        rules = self.repos.group_meal_plan_rules.get_rules(day, entry_type.value)
./routes/households/controller_mealplan.py:273:        meal_count, items = MealPlanService(self.repos).add_to_shopping_list(data)
./schema/meal_plan/new_meal.py:12:from mealie.db.models.household import GroupMealPlan
./schema/meal_plan/new_meal.py:154:            selectinload(GroupMealPlan.recipe).options(*RecipeSummary.loader_options()),
./schema/meal_plan/new_meal.py:155:            selectinload(GroupMealPlan.user).load_only(User.household_id),
./db/models/recipe/category.py:31:    sa.Column("group_plan_rule_id", GUID, sa.ForeignKey("group_meal_plan_rules.id"), index=True),
./db/models/recipe/tag.py:31:    sa.Column("plan_rule_id", guid.GUID, sa.ForeignKey("group_meal_plan_rules.id"), index=True),
./db/models/recipe/recipe.py:35:    from ..group import Group, GroupMealPlan
./db/models/recipe/recipe.py:78:    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
./db/models/recipe/recipe.py:79:        "GroupMealPlan", back_populates="recipe", cascade="all, delete-orphan"
./db/models/group/group.py:14:from ..household.mealplan import GroupMealPlan
./db/models/group/group.py:77:    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship(
./db/models/group/group.py:78:        GroupMealPlan, order_by="GroupMealPlan.date", **common_args
./db/models/household/mealplan.py:36:    Column("group_plan_rule_id", GUID, ForeignKey("group_meal_plan_rules.id"), index=True),
./db/models/household/mealplan.py:43:    __tablename__ = "group_meal_plan_rules"
./db/models/household/mealplan.py:67:class GroupMealPlan(SqlAlchemyBase, BaseMixins):
./db/models/household/mealplan.py:68:    __tablename__ = "group_meal_plans"
./db/models/household/__init__.py:6:from .mealplan import GroupMealPlan, GroupMealPlanRules
./db/models/household/__init__.py:24:    "GroupMealPlan",
./db/models/users/users.py:21:    from ..household.mealplan import GroupMealPlan
./db/models/users/users.py:105:    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship("GroupMealPlan", order_by="GroupMealPlan.date", **sp_args)
./db/fixes/fix_migration_data.py:20:    REASSIGN_
... [25566 more characters]
````
</details>

**4. Bash** 
````
cat routes/households/controller_mealplan.py
````
<details><summary>result, 15279 chars</summary>

````
from datetime import date, timedelta
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanEntriesOfOthers, mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, forbidden, has_permission, not_found, require
from mealie.routes.households.controller_shopping_lists import publish_list_item_events
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    MAX_PLAN_RANGE_DAYS,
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
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.schema.response.responses import ErrorResponse
from mealie.services.event_bus_service.event_types import (
    EventMealplanBulkData,
    EventMealplanData,
    EventOperation,
    EventTypes,
)
from mealie.services.household_services.mealplan_service import MealPlanService
from mealie.services.query_filter.builder import QueryFilterBuilder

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
... [12779 more characters]
````
</details>

**5. Bash** 
````
cat repos/repository_meals.py services/household_services/mealplan_service.py
````
<details><summary>result, 18239 chars</summary>

````
from collections.abc import Sequence
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, and_, or_, select, update

from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanEntriesOfOthers
from mealie.db.models.household import GroupMealPlan
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
)
from mealie.schema.response.pagination import PaginationBase, PaginationQuery

from .repository_generic import HouseholdRepositoryGeneric


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    """
    Suggestions aren't part of the plan: everything here that reads or arranges the plan leaves them out.
    Only `page_all` can include them, on request. Lookups by id find them.
    """

    def page_all(
        self,
        pagination: PaginationQuery,
        override=None,
        search: str | None = None,
        extra_filter: ColumnElement[bool] | None = None,
        *,
        include_suggestions: bool = False,
    ) -> PaginationBase[PlanEntryOut]:
        if not include_suggestions:
            planned = GroupMealPlan.suggested.is_(False)
            extra_filter = planned if extra_filter is None else and_(extra_filter, planned)

        return super().page_all(pagination, override=override, search=search, extra_filter=extra_filter)

    def accept(self, item_id: int) -> PlanEntryOut:
        """Turns a suggestion into a planned meal, placed in its day or week like a new one"""
        entry = self._query_one(match_value=item_id)
        try:
            entry.position = self._insert_position(entry.date, entry.end_date, entry.entry_type)
            entry.suggested = False
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        return self.schema.model_validate(entry)

    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
        current_entry = self._query_one(match_value=match_value)
        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
        new_data["user_id"] = current_entry.user_id
        # only `accept` turns a suggestion into a plan
... [15739 more characters]
````
</details>

**6. Bash** 
````
cat schema/meal_plan/new_meal.py db/models/household/mealplan.py db/models/household/preferences.py routes/_base/permissions.py; sed -n 1,40p core/exceptions.py; grep -n "mealplan\|MealPlan" -B3 -A8 app.py | head -60
````
<details><summary>result, 16254 chars</summary>

````
import datetime
from datetime import date, timedelta
from enum import StrEnum
from typing import Annotated
from uuid import UUID

from pydantic import ConfigDict, Field, field_validator, model_validator
from pydantic_core.core_schema import ValidationInfo
from sqlalchemy.orm import selectinload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.household import GroupMealPlan
from mealie.db.models.users.users import User
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
from mealie.schema.recipe.recipe import RecipeSummary
from mealie.schema.response.pagination import PaginationBase


class PlanEntryType(StrEnum):
    breakfast = "breakfast"
    lunch = "lunch"
    dinner = "dinner"
    side = "side"
    snack = "snack"
    drink = "drink"
    dessert = "dessert"


WEEK_ENTRY_LENGTH = timedelta(days=6)
"""How far `end_date` is from `date` on an entry planned for a week instead of a specific day"""


def validate_end_date(value: date | None, info: ValidationInfo) -> date | None:
    """Only single-day entries (no `end_date`) and week entries are supported"""
    start = info.data.get("date")
    if value is not None and start is not None and value != start + WEEK_ENTRY_LENGTH:
        raise ValueError(f"`end_date` must be empty or {WEEK_ENTRY_LENGTH.days} days after `date`")

    return value


class RandomPlanEntryCreate(MealieModel):
    date: date
    end_date: datetime.date | None = None
    entry_type: PlanEntryType = PlanEntryType.dinner

    _validate_end_date = field_validator("end_date")(validate_end_date)


class PlanEntryReorderUpdate(MealieModel):
    date: date
    end_date: datetime.date | None = None
    entry_ids: list[int]

    _validate_end_date = field_validator("end_date")(validate_end_date)


MAX_PLAN_RANGE_DAYS = 31
"""The most days, both ends included, one call that works on a stretch of the meal plan can cover"""


def validate_plan_range(start_date: date, end_date: date) -> None:
    if end_date < start_date:
        raise ValueError("`end_date` must not be before `start_date`")
    if end_date - start_date >= timedelta(days=MAX_PLAN_RANGE_DAYS):
        raise ValueError(f"at most {MAX_PLAN_RANGE_DAYS} days of the meal plan can be handled at once")


class PlanEntryCopyMode(StrEnum):
    """What a copy does with entries already on the target days"""

    append = "append"
    replace = "replace"  # type: ignore[assignment]  # shadows `str
... [13754 more characters]
````
</details>

**7. Bash** 
````
sed -n 60,150p services/recipe/recipe_service.py; grep -rn "assert_can_delete\|delete_one\|delete_many\|\.delete(" routes/recipe services/recipe routes/admin services/user_services services/household_services services/group_services routes/users routes/groups services/scheduler | head -40; cat db/models/_model_base.py; grep -n "mealplan\|meal" db/fixes/fix_migration_data.py services/query_filter/builder.py; cat ../alembic.ini 2>/dev/null | head -3
````
<details><summary>result, 11006 chars</summary>

````
        self.household = household

        if repos.group_id != user.group_id != household.group_id:
            raise Exception("group ids do not match")
        if repos.household_id != user.household_id != household.id:
            raise Exception("household ids do not match")

        self._data_matcher: DataMatcher | None = None
        self.group_recipes = get_repositories(repos.session, group_id=repos.group_id, household_id=None).recipes
        """Recipes repo without a Household filter"""

        self.translator = translator
        self.t = translator.t

        super().__init__()


class RecipeService(RecipeServiceBase):
    def _get_recipe(self, data: str | UUID, key: str | None = None) -> RecipeOut:
        recipe = self.group_recipes.get_one(data, key)
        if recipe is None:
            raise exceptions.NoEntryFound("Recipe not found.")
        return recipe

    def can_delete(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True

        # Deletion requires ownership; collaborative editing rules (can_update) do not apply
        model = self.group_recipes.model
        owned_count = self.group_recipes.session.scalar(
            sa.select(sa.func.count())
            .select_from(model)
            .where(
                model.slug.in_(recipe_slugs),
                model.group_id == self.user.group_id,
                model.user_id == self.user.id,
            )
        )
        return owned_count == len(recipe_slugs)

    def _planned_by_others(self, recipe_slugs: list[str]) -> bool:
        model = self.group_recipes.model
        stmt = (
            sa.select(GroupMealPlan.id)
            .join(model, GroupMealPlan.recipe_id == model.id)
            .where(
                model.slug.in_(recipe_slugs),
                model.group_id == self.user.group_id,
                GroupMealPlan.suggested.is_(False),
                sa.or_(GroupMealPlan.user_id.is_(None), GroupMealPlan.user_id != self.user.id),
            )
            .limit(1)
        )
        return self.group_recipes.session.scalar(stmt) is not None

    def can_update(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True

        sql = dedent(
            """
            SELECT
                CASE
                    WHEN COUNT(*) = SUM(
                        CASE
                            -- User owns the recipe
                            WHEN r.user_id = :user_id THEN 1

           
... [8506 more characters]
````
</details>

**8. Bash** 
````
sed -n 20,200p db/models/users/users.py; cat routes/admin/admin_management_users.py routes/users/crud.py routes/admin/admin_management_households.py; cat repos/repository_users.py; grep -rn "meal_entries\|mealplans\|household_id = \|\.household_id=" --include=*.py . | grep -v "^./alembic"; grep -rn "users\.\(update\|patch\|delete\)\|recipes\.delete\|recipes\.delete_many\|households\.delete\|groups\.delete" --include=*.py .; cat ../tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py | head -60
````
<details><summary>result, 2198 chars</summary>

````
<persisted-output>
Output too large (29.6KB). Full output saved to: /root/.claude/projects/-work-mealie/4bfe4956-9620-4110-a1d9-f0d23fb157f8/tool-results/bei05m7yy.txt

Preview (first 2KB):
    from ..household import Household
    from ..household.mealplan import GroupMealPlan
    from ..household.shopping_list import ShoppingList
    from ..recipe import RecipeComment, RecipeModel, RecipeTimelineEvent
    from .password_reset import PasswordResetModel


class LongLiveToken(SqlAlchemyBase, BaseMixins):
    __tablename__ = "long_live_tokens"
    name: Mapped[str] = mapped_column(String, nullable=False)
    token: Mapped[str] = mapped_column(String, nullable=False, index=True)

    user_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("users.id"), index=True)
    user: Mapped[User | None] = orm.relationship("User")

    group_id: AssociationProxy[GUID] = association_proxy("user", "group_id")
    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")

    def __init__(self, name, token, user_id, **_) -> None:
        self.name = name
        self.token = token
        self.user_id = user_id


class AuthMethod(enum.Enum):
    MEALIE = "Mealie"
    LDAP = "LDAP"
    OIDC = "OIDC"
    REVERSE_PROXY = "ReverseProxy"


class User(SqlAlchemyBase, BaseMixins):
    __tablename__ = "users"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    full_name: FilterableColumn[str | None] = mapped_column(String, index=True)
    username: FilterableColumn[str | None] = mapped_column(String, index=True, unique=True)
    email: Mapped[str | None] = mapped_column(String, unique=True, index=True)
    password: Mapped[str | None] = mapped_column(String)
    auth_method: Mapped[Enum[AuthMethod]] = mapped_column(Enum(AuthMethod), default=AuthMethod.MEALIE)
    admin: Mapped[bool | None] = mapped_column(Boolean, default=False)
    advanced: Mapped[bool | None] = mapped_column(Boolean, default=False)

    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="users")
...
</persisted-output>
````
</details>

**9. Bash** 
````
sed -n 75,240p db/models/users/users.py; cat routes/admin/admin_management_users.py
````
<details><summary>result, 10140 chars</summary>

````
    locked_at: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    tokens_valid_after: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    """Tokens issued before this are rejected. Set when the password changes, so that changing it
    actually evicts whoever was already signed in."""

    # Announcements
    show_announcements: Mapped[bool] = mapped_column(Boolean, default=True)
    last_read_announcement: Mapped[str | None] = mapped_column(String)

    # Permissions
    can_manage_household: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_manage: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_invite: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_organize: Mapped[bool | None] = mapped_column(Boolean, default=False)

    sp_args = {
        "back_populates": "user",
        "cascade": "all, delete, delete-orphan",
        "single_parent": True,
    }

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
            "admin",
            "can_manage_household",
  
... [7640 more characters]
````
</details>

**10. Bash** 
````
cat routes/users/crud.py routes/admin/admin_management_households.py repos/repository_users.py
````
<details><summary>result, 12272 chars</summary>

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
... [9772 more characters]
````
</details>

**11. Bash** 
````
grep -rn "meal_entries\|mealplans\|household_id = \|\.household_id=" --include=*.py . | grep -v "^./alembic"; grep -rn "users\.\(update\|patch\|delete\)\|recipes\.delete\|households\.delete\|groups\.delete" --include=*.py .; grep -n "def delete_many" -A20 services/recipe/recipe_service.py; grep -n "def delete\b\|def delete(\|def delete_many\|def _delete" -A25 repos/repository_generic.py; grep -n "def delete" -A25 repos/repository_recipes.py; grep -n "except\|status\.\|def handle_exceptions" -B2 -A3 routes/recipe/_base.py routes/recipe/recipe_crud_routes.py | grep -n "RecipeInOthers" -B5 -A5; cat routes/recipe/bulk_actions.py | sed -n 55,100p
````
<details><summary>result, 12516 chars</summary>

````
./routes/households/controller_mealplan_ical.py:16:router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])
./routes/households/controller_mealplan_ical.py:18:public_router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])
./routes/households/controller_invitations.py:49:        body.household_id = body.household_id or self.household_id
./routes/households/controller_mealplan_rules.py:14:router = UserAPIRouter(prefix="/households/mealplans/rules", tags=["Households: Meal Plan Rules"])
./routes/households/controller_mealplan.py:43:router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])
./db/models/recipe/recipe.py:78:    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
./db/models/group/group.py:77:    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship(
./db/models/group/group.py:107:            "mealplans",
./db/models/household/household_to_recipe.py:25:    household_id = Column(GUID, ForeignKey("households.id"), index=True, primary_key=True)
./db/models/household/mealplan.py:82:    group: Mapped[Group | None] = orm.relationship("Group", back_populates="mealplans")
./db/models/household/mealplan.py:86:    user: Mapped[User | None] = orm.relationship("User", back_populates="mealplans")
./db/models/household/mealplan.py:90:    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeModel", back_populates="meal_entries", uselist=False)
./db/models/users/users.py:105:    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship("GroupMealPlan", order_by="GroupMealPlan.date", **sp_args)
./repos/repository_generic.py:577:        self._household_id = household_id or None
./repos/repository_recipes.py:62:        household_id = (
./repos/repository_recipes.py:432:            self._last_made_household_id = cookbook.household_id
./repos/repository_recipes.py:436:            self._last_made_household_id = None
./repos/repository_factory.py:271:        self.household_id = household_id
./services/household_services/household_service.py:19:        self.household_id = household_id
./services/household_services/household_service.py:66:        household_id = household_id or self.household_id
./services/recipe/recipe_service.py:148:            LEFT JOIN household_preferences hp ON hp.household_id = h.id
./services/recipe/recipe_service.py:692:        new_household_id = (
./services/recipe/recipe_service.py:713:                new_household_id = new_owner.hous
... [10016 more characters]
````
</details>

I'm mapping every path that can change a meal, including recipe deletion and moving or deleting a user, before I add the closed-day check.


**12. Bash** 
````
grep -n "exception_handler\|add_exception\|def register\|include_router\|handlers" -A3 app.py routes/handlers.py 2>/dev/null | head -50; ls routes; cat routes/handlers.py; grep -n "date\|_at\b" services/backups_v2/alchemy_exporter.py | head -30; sed -n 140,185p routes/recipe/recipe_crud_routes.py; sed -n 840,860p routes/recipe/recipe_crud_routes.py; cat routes/users/_helpers.py; grep -n "mealplan" lang/messages/en-US.json; grep -n '"mealplan"' -A25 lang/messages/en-US.json; cat ../tests/integration_tests/test_route_permissions.py | head -80
````
<details><summary>result, 14165 chars</summary>

````
app.py:27:from mealie.routes.handlers import register_debug_handler
app.py-28-from mealie.routes.media import media_router
app.py-29-from mealie.services.scheduler import SchedulerRegistry, SchedulerService, tasks
app.py-30-
--
app.py:158:    app.include_router(router)
app.py:159:    app.include_router(media_router)
app.py:160:    app.include_router(utility_routes.router)
app.py-161-
app.py-162-    if settings.PRODUCTION and not settings.TESTING:
app.py-163-        spa.mount_spa(app)
--
routes/handlers.py:18:def register_debug_handler(app: FastAPI):
routes/handlers.py-19-    settings = get_app_settings()
routes/handlers.py-20-
routes/handlers.py-21-    if settings.PRODUCTION and not settings.TESTING:
--
routes/handlers.py:24:    @app.exception_handler(RequestValidationError)
routes/handlers.py:25:    async def validation_exception_handler(request: Request, exc: RequestValidationError):
routes/handlers.py-26-        exc_str = f"{exc}".replace("\n", " ").replace("   ", " ")
routes/handlers.py-27-        log_wrapper(request, exc)
routes/handlers.py-28-        content = {"status_code": status.HTTP_422_UNPROCESSABLE_CONTENT, "message": exc_str, "data": None}
--
routes/handlers.py:31:    return validation_exception_handler
__init__.py
_base
admin
app
auth
comments
explore
groups
handlers.py
households
media
organizers
parser
recipe
shared
spa
unit_and_foods
users
utility_routes.py
validators
from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from mealie.core.config import get_app_settings
from mealie.core.root_logger import get_logger

logger = get_logger()


def log_wrapper(request: Request, e):
    logger.error("Start 422 Error".center(60, "-"))
    logger.error(f"{request.method} {request.url}")
    logger.error(f"error is {e}")
    logger.error("End 422 Error".center(60, "-"))


def register_debug_handler(app: FastAPI):
    settings = get_app_settings()

    if settings.PRODUCTION and not settings.TESTING:
        return

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        exc_str = f"{exc}".replace("\n", " ").replace("   ", " ")
        log_wrapper(request, exc)
        content = {"status_code": status.HTTP_422_UNPROCESSABLE_CONTENT, "message": exc_str, "data": None}
        return JSONResponse(content=content, status_code=status.HTTP_422_UNPROCESSABLE_CONTENT)

    retu
... [11665 more characters]
````
</details>

**13. Bash** 
````
cat > repos/meal_plan_closing.py <<'EOF'
"""
A household can close its meal plan up to a day. No meal on a closed day can change.
A week entry belongs to the day its week starts, so `date` alone decides.
"""

from datetime import date

from pydantic import UUID4
from sqlalchemy import ColumnElement, select
from sqlalchemy.orm import Session

from mealie.core.exceptions import MealPlanClosed
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.household.preferences import HouseholdPreferencesModel
from mealie.db.models.users.users import User


def get_closed_until(session: Session, household_id: UUID4) -> date | None:
    stmt = select(HouseholdPreferencesModel.mealplan_closed_until).where(
        HouseholdPreferencesModel.household_id == household_id
    )
    return session.scalar(stmt)


def require_open_days(session: Session, household_id: UUID4, *days: date) -> None:
    """Raises `MealPlanClosed` if any of the days is closed for the household"""
    closed_until = get_closed_until(session, household_id)
    if closed_until is not None and any(day <= closed_until for day in days):
        raise MealPlanClosed


def require_no_closed_meals(session: Session, *criteria: ColumnElement[bool]) -> None:
    """Raises `MealPlanClosed` if any meal matching `criteria`, in any household, is on a closed day"""
    stmt = (
        select(GroupMealPlan.id)
        .join(User, GroupMealPlan.user_id == User.id)
        .join(HouseholdPreferencesModel, HouseholdPreferencesModel.household_id == User.household_id)
        .where(GroupMealPlan.date <= HouseholdPreferencesModel.mealplan_closed_until, *criteria)
        .limit(1)
    )
    if session.scalar(stmt) is not None:
        raise MealPlanClosed
EOF
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    open(path, "w").write(s.replace(old, new, count))

p = "repos/repository_meals.py"
sub(p, "from .repository_generic import HouseholdRepositoryGeneric\n", "from .meal_plan_closing import get_closed_until, require_open_days\nfrom .repository_generic import HouseholdRepositoryGeneric\n")
sub(p, '''    Only `page_all` can include them, on request. Lookups by id find them.
    """
''', '''    Only `page_all` can include them, on request. Lookups by id find them.

    No method changes what is on a closed day. Each raises `MealPlanClosed` before it changes anything.
    The `bought` mark is not part of the plan, so closed meals can still go on a shopping list.
    """

    def _require_open(self, *days: date) -> None:
        if not self.household_id:
            raise Exception("household_id not set")

        require_open_days(self.session, self.household_id, *days)

    def get_closed_until(self) -> date | None:
        if not self.household_id:
            raise Exception("household_id not set")

        return get_closed_until(self.session, self.household_id)

    def set_closed_until(self, close
... [13908 more characters]
````
<details><summary>result, 2512 chars</summary>

````
"""add bought to meal plan

Revision ID: c4a9d2e7f1b3
Revises: b7c4e1f9a2d8
Create Date: 2026-12-25 12:00:00.000000

"""

import sqlalchemy as sa
from alembic import op


# revision identifiers, used by Alembic.
revision = "c4a9d2e7f1b3"
down_revision: str | None = "b7c4e1f9a2d8"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.add_column(sa.Column("bought", sa.Boolean(), nullable=False, server_default=sa.false()))


def downgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.drop_column("bought")
259:    def patch(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> Schema:
260-        new_data = new_data if isinstance(new_data, dict) else new_data.model_dump()
261-
262-        entry = self._query_one(match_value=match_value)
263-
264-        entry_as_dict = self.schema.model_validate(entry).model_dump()
265-        entry_as_dict.update(new_data)
266-
267-        return self.update(match_value, entry_as_dict)
268-
269-    def delete(self, value, match_key: str | None = None) -> Schema:
270-        match_key = match_key or self.primary_key
271-
272-        result = self._query_one(value, match_key)
273-        result_as_model = self.schema.model_validate(result)
274-
160:    def _delete_recipe(self, recipe: RecipeModel) -> RecipeOut:
161-        recipe_as_model = self.schema.model_validate(recipe)
162-
163-        # first remove UserToRecipe entries so we don't run into stale data errors
164-        try:
165-            user_to_recipe_delete_query = sa.delete(UserToRecipe).where(UserToRecipe.recipe_id == recipe.id)
166-            self.session.execute(user_to_recipe_delete_query)
167-            self.session.commit()
168-        except Exception:
169-            self.session.rollback()
170-            raise
gen_py_pytest_data_paths.py
gen_py_pytest_routes.py
gen_py_schema_exports.py
gen_ts_locales.py
gen_ts_types.py
gen_ts_unit_systems.py
generated
main.py
openapi.json
templates
unit_systems.py
utils
[tasks."dev:generate"]
description = "Run code generators (TypeScript types, schema exports, test helpers)"
run = "uv run python dev/code-generation/main.py"
depends_post = ["py:format"]

[tasks."dev:services"]
description = "Start Postgres and Mailpit containers"
dir = "docker"
run = "docker compose -f docker-compose.dev.yml up"

[tasks.
... [12 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie && timeout 600 uv run --frozen python dev/code-generation/main.py 2>&1 | tail -20; git status --short; git diff --stat
````
<details><summary>result, 3751 chars</summary>

````
    )
  File "/work/mealie/mealie/schema/user/user.py", line 26, in <module>
    settings = get_app_settings()
  File "/work/mealie/mealie/core/config.py", line 43, in get_app_settings
    return app_settings_constructor(env_file=ENV, production=PRODUCTION, data_dir=determine_data_dir())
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
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/handlers.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/recipe_crud_routes.py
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
 M tests/integration_tests/test_route_permissions.py
?? mealie/alembic/versions/2026-12-25-13.00.00_d5e8f1a2b3c4_add_mealplan_closed_until.py
?? mealie/repos/meal_plan_closing.py
 mealie/app.py                                     |  3 +-
 mealie/core/exceptions.py                         |  8 ++
 mealie/db/models/household/preferences.py         |  4 +
 mealie/lang/messages/en-US.json                
... [1251 more characters]
````
</details>

**15. Bash** 
````
PRODUCTION=false timeout 600 uv run --frozen python dev/code-generation/main.py 2>&1 | tail -20; uv run --frozen ruff check --fix . | tail -5; uv run --frozen ruff format .; git status --short
````
<details><summary>result, 3106 chars</summary>

````
                    DEBUG    injecting locales into nuxt   gen_ts_locales.py:176
                             config ->                                          
                             /work/mealie/frontend/nuxt.co                      
                             nfig.ts                                            
                    DEBUG    injecting locales into user   gen_ts_locales.py:190
                             registration validation ->                         
                             /work/mealie/mealie/schema/_m                      
                             ealie/validators.py                                
                    INFO     Generating unit systems...               main.py:54
                    DEBUG    generating unit systems   gen_ts_unit_systems.py:97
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
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_recipes.py:186:47: F821 Undefined name `GroupMealPlan`
mealie/repos/repository_recipes.py:195:47: F821 Undefined name `GroupMealPlan`
Found 2 errors.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
787 files left unchanged
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/handlers.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/_mealie/__i
... [606 more characters]
````
</details>

**16. Bash** 
````
grep -n -A4 'tasks."py:format"\|tasks."py:lint"\|tasks."py:mypy"' mise.toml; git diff mealie/schema/openai mealie/schema/group; grep -n "^from\|^import" mealie/repos/repository_recipes.py; git status --short frontend
````
<details><summary>result, 3388 chars</summary>

````
107:[tasks."py:format"]
108-description = "Format Python code"
109-run = "uv run ruff format ."
110-
111:[tasks."py:lint"]
112-description = "Lint Python code"
113-run = "uv run ruff check ."
114-
115:[tasks."py:mypy"]
116-description = "Type check Python code"
117-run = "uv run mypy mealie"
118-
119-[tasks."py:semgrep"]
diff --git a/mealie/schema/group/__init__.py b/mealie/schema/group/__init__.py
index 5c5ff7b..563d093 100644
--- a/mealie/schema/group/__init__.py
+++ b/mealie/schema/group/__init__.py
@@ -22,14 +22,12 @@ from .group_seeder import SeederConfig
 from .group_statistics import GroupStorage
 
 __all__ = [
-    "GroupPreferencesCreate",
-    "GroupPreferencesOut",
-    "GroupPreferencesUpdate",
     "GroupDataExport",
+    "GroupAdminUpdate",
+    "SeederConfig",
     "DataMigrationCreate",
     "SupportedMigrations",
-    "SeederConfig",
-    "GroupAdminUpdate",
+    "GroupStorage",
     "AIPromptMode",
     "AIPromptOut",
     "AIPromptOverrideCreate",
@@ -43,5 +41,7 @@ __all__ = [
     "AIProviderSummary",
     "AIProviderTestResult",
     "AIProviderUpdate",
-    "GroupStorage",
+    "GroupPreferencesCreate",
+    "GroupPreferencesOut",
+    "GroupPreferencesUpdate",
 ]
diff --git a/mealie/schema/openai/__init__.py b/mealie/schema/openai/__init__.py
index e51f2bb..a878a63 100644
--- a/mealie/schema/openai/__init__.py
+++ b/mealie/schema/openai/__init__.py
@@ -14,8 +14,9 @@ from .recipe import (
 from .recipe_ingredient import OpenAIIngredient, OpenAIIngredients
 
 __all__ = [
-    "OpenAIOrganizers",
     "OpenAICompiledSource",
+    "OpenAIText",
+    "OpenAIOrganizers",
     "OpenAIIngredient",
     "OpenAIIngredients",
     "OpenAIInstructionEnrichment",
@@ -25,5 +26,4 @@ __all__ = [
     "OpenAIRecipeInstruction",
     "OpenAIRecipeNotes",
     "OpenAIRecipeNutrition",
-    "OpenAIText",
 ]
1:import re as re
2:from collections.abc import Iterable, Sequence
3:from datetime import UTC, datetime
4:from typing import Self
5:from uuid import UUID
7:import sqlalchemy as sa
8:from fastapi import HTTPException
9:from humps import decamelize
10:from pydantic import UUID4
11:from slugify import slugify
12:from sqlalchemy.exc import IntegrityError
14:from mealie.db.models.household import Household, HouseholdToRecipe
15:from mealie.db.models.recipe.category import Category
16:from mealie.db.models.recipe.ingredient import RecipeIngredientModel, RecipeIngredientSubstitutionModel
17:from mealie.db.models.recipe.recipe import RecipeModel
18:from meal
... [888 more characters]
````
</details>

**17. Bash** 
````
sed -i 's/from mealie.db.models.household import Household, HouseholdToRecipe/from mealie.db.models.household import GroupMealPlan, Household, HouseholdToRecipe/' mealie/repos/repository_recipes.py && git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && git diff mealie/schema/meal_plan/__init__.py; uv run --frozen ruff check . 2>&1 | tail -3; cat dev/code-generation/gen_ts_types.py | sed -n 60,260p; which node npx; grep -n "PlanShopping" -B3 -A8 frontend/app/lib/api/types/meal-plan.ts
````
<details><summary>result, 9024 chars</summary>

````
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index 37d29c4..5cd8f20 100644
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
@@ -14,6 +16,8 @@ from .new_meal import (
     PlanEntryUpdate,
     PlanShoppingCreate,
     PlanShoppingOut,
+    PlanSummaryOut,
+    PlanSummaryRecipe,
     RandomPlanEntryCreate,
 )
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
@@ -25,6 +29,8 @@ __all__ = [
     "PlanRulesPagination",
     "PlanRulesSave",
     "PlanRulesType",
+    "PlanClosedOut",
+    "PlanClosedUpdate",
     "PlanEntryCopyCreate",
     "PlanEntryCopyMode",
     "PlanEntryCopyOut",
@@ -38,6 +44,8 @@ __all__ = [
     "PlanEntryUpdate",
     "PlanShoppingCreate",
     "PlanShoppingOut",
+    "PlanSummaryOut",
+    "PlanSummaryRecipe",
     "RandomPlanEntryCreate",
     "MealPlanICalTokenOut",
 ]
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
    }

    def render_template(template: str, data: dict) -> str | None:
        tmpl = Template(template)
        return tmpl.render(**data)

    def build_data() -> dict:
        data = {}
        for name, path in component_paths.items():
            components = [component.stem for component in path.glob("*.vue")]
            components.sort()
            data[name] = components

        return data

    def write_template(text: str) -> None:
        destination_file.write_text(text)

    text = render_template(template, build_data())

    if text:
        write_template(text)


# ============================================================
# Pydantic To Typescript Generator


def generate_typescript_types() -> None:  # noqa: C901
    def contains_number(s: str) -> bool:
        return bool(re.search(r"\d", s))

    def remove_numbers(s: str) -> str:
        return re.sub(r"\d", "", s)

    def extract_type_name(line: str) -> str:
        # Looking for "export type EnumName = enumVal1 | enumVal2 | ..."
        if not (line.startswith("export type") and "=" in line):
            return ""

        return line.s
... [6524 more characters]
````
</details>

Code, lint and schema exports are done. I'm checking whether the TypeScript types can be generated here, then I'll write the tests.


**18. Bash** 
````
which json2ts pnpm corepack; ls frontend/node_modules 2>/dev/null | head -3; mkdir -p /work/handoff; PRODUCTION=false uv run --frozen python -c "
import sys; sys.path.insert(0,'dev/code-generation')
import gen_ts_types as g; g.generate_typescript_types()" 2>&1 | tail -30; git status --short frontend
````
<details><summary>result, 2358 chars</summary>

````
/opt/pnpm/bin/pnpm
/opt/node22/bin/corepack
@mdi
@nuxt
@nuxtjs
                             found here:                                        
                             https://www.npmjs.com/package/j                    
                             son-schema-to-typescript                           
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ pnpm lint:security && pnpm lint:js --fix
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ node eslint-rules/check-security-rules.mjs
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ eslint . --fix
[12/25/26 12:21:37] DEBUG                                    gen_ts_types.py:246
                             📁 Skipped Directories:                            
                    DEBUG       📁 _mealie                   gen_ts_types.py:248
                    DEBUG       📁 static                    gen_ts_types.py:248
                    DEBUG    📄 Skipped Files:               gen_ts_types.py:250
                    DEBUG       📄 make_dependable.py        gen_ts_types.py:252
                    DEBUG       📄 __init__.py               gen_ts_types.py:252
                    DEBUG       📄 mapper.py                 gen_ts_types.py:252
                    ERROR    ❌ Failed Modules:              gen_ts_types.py:255
                    ERROR       ❌ recipe                    gen_ts_types.py:257
                    ERROR       ❌ response                  gen_ts_types.py:257
                    ERROR       ❌ analytics                 gen_ts_types.py:257
                    ERROR       ❌ admin                     gen_ts_types.py:257
                    ERROR       ❌ group                     gen_ts_types.py:257
                    ERROR       ❌ labels                    gen_ts_types.py:257
                    ERROR       ❌ reports                   gen_ts_types.py:257
                    ERROR       ❌ household                 gen_ts_types.py:257
                    ERROR       ❌ cookbook                  gen_ts_types.py:257
                    ERROR       ❌ user                      gen_ts_types.py:257
                    ERROR       ❌ meal_plan                 gen_ts_types.py:257
                    ERROR       ❌ openai                    gen_ts_types.py:257
````
</details>

**19. Bash** 
````
ls frontend/node_modules/.bin | grep -i json2ts; ls node_modules/.bin 2>/dev/null | grep -i json2ts; grep -n "json2ts\|json-schema-to" package.json frontend/package.json mise.toml; find / -name json2ts -not -path /proc 2>/dev/null | head
````
<details><summary>result, 100 chars</summary>

````
grep: package.json: No such file or directory
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
````
</details>

The TypeScript generator needs `json2ts`, which `mise` would normally provide. I'll try installing the version pinned in `mise.toml` into a temporary folder inside the repo.


**20. Bash** 
````
timeout 180 npm install --prefix /work/mealie/.tmpgen --cache /work/mealie/.tmpgen/cache --no-audit --no-fund json-schema-to-typescript@16.0.0 2>&1 | tail -3; ls .tmpgen/node_modules/.bin/json2ts
````
<details><summary>result, 166 chars</summary>

````
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
.tmpgen/node_modules/.bin/json2ts
````
</details>

**21. Bash** 
````
PATH="$PWD/.tmpgen/node_modules/.bin:$PATH" PRODUCTION=false timeout 600 uv run --frozen python -c "
import sys; sys.path.insert(0,'dev/code-generation')
import gen_ts_types as g; g.generate_typescript_types()" 2>&1 | grep -iE "error|fail|warn" | head; rm -rf .tmpgen; git status --short; git diff --stat frontend
````
<details><summary>result, 1361 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[12/25/26 12:21:48] WARNING  Secrets directory '/run/secrets'    settings.py:110
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/handlers.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-13.00.00_d5e8f1a2b3c4_add_mealplan_closed_until.py
?? mealie/repos/meal_plan_closing.py
 frontend/app/lib/api/types/meal-plan.ts | 14 ++++++++++++++
 1 file changed, 14 insertions(+)
````
</details>

TypeScript types generated cleanly. Now the tests.


**22. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_mealplan_shopping.py | sed -n 1,90p; cat tests/integration_tests/user_household_tests/test_group_mealplan_suggestions.py | sed -n 1,70p; grep -n "households_mealplans\b\|households_mealplans\|admin_users\b\|def admin_users_item_id\|def recipes_slug\|recipes_bulk_actions_delete\|admin_households" tests/utils/api_routes/__init__.py; grep -n "def user_tuple\|def unique_user\|def h2_user\|def admin_user" tests/fixtures/*.py
````
<details><summary>result, 9063 chars</summary>

````
from datetime import date, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.services.household_services.shopping_lists import ShoppingListService
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own year


def day(start: date, offset: int) -> date:
    return start + timedelta(days=offset)


def create_recipe(api_client: TestClient, user: TestUser, quantity: float = 2) -> tuple[str, str]:
    """A recipe with one note-only ingredient. Returns its id and the note."""
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
    assert response.status_code == 201
    recipe = api_client.get(api_routes.recipes_slug(response.json()), headers=user.token).json()

    note = random_string()
    recipe["recipeIngredient"] = [{"note": note, "quantity": quantity}]
    response = api_client.put(api_routes.recipes_slug(recipe["slug"]), json=recipe, headers=user.token)
    assert response.status_code == 200
    return recipe["id"], note


def create_entry(api_client: TestClient, user: TestUser, entry_date: date, *, week: bool = False, **fields) -> dict:
    payload = {
        "date": entry_date.isoformat(),
        "endDate": day(entry_date, 6).isoformat() if week else None,
        **fields,
    }
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def get_entry(api_client: TestClient, user: TestUser, entry: dict) -> dict:
    response = api_client.get(api_routes.households_mealplans_item_id(entry["id"]), headers=user.token)
    assert response.status_code == 200
    return response.json()


def create_list(api_client: TestClient, user: TestUser) -> str:
    response = api_client.post(api_routes.households_shopping_lists, json={"name": random_string()}, headers=user.token)
    assert response.status_code == 201
    return response.json()["id"]


def get_list(api_client: TestClient, user: TestUser, list_id: str) -> dict:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    assert response.status_code == 200
    return response.json()


def quantities(shopping_list: dict) -> dict[str, float]:
    return {item["note"]: item["quantity"] for item in shoppi
... [6563 more characters]
````
</details>

**23. Bash** 
````
sed -n 20,140p tests/fixtures/fixture_users.py; sed -n 180,340p tests/fixtures/fixture_users.py
````
<details><summary>result, 9809 chars</summary>

````
    registration = utils.user_registration_factory()
    response = api_client.post("/api/users/register", json=registration.model_dump(by_alias=True))
    assert response.status_code == 201

    form_data = {"username": registration.username, "password": registration.password}

    token = utils.login(form_data, api_client)

    user_data = api_client.get(api_routes.users_self, headers=token).json()
    assert token is not None

    user_id = user_data.get("id")
    group_id = user_data.get("groupId")
    household_id = user_data.get("householdId")

    if not isinstance(user_id, UUID):
        user_id = UUID(user_id)
    if not isinstance(group_id, UUID):
        group_id = UUID(group_id)
    if not isinstance(household_id, UUID):
        household_id = UUID(household_id)

    return utils.TestUser(
        _group_id=group_id,
        _household_id=household_id,
        user_id=user_id,
        email=user_data.get("email"),
        username=user_data.get("username"),
        full_name=user_data.get("fullName"),
        password=registration.password,
        token=token,
        repos=get_repositories(session, group_id=group_id, household_id=household_id),
    )


@fixture(scope="module")
def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
    """Another user in the same group as `unique_user`, but in a different household"""
    group = api_client.get(api_routes.groups_self, headers=unique_user.token).json()
    household_name = random_string(12)
    api_client.post(
        api_routes.admin_households,
        json={
            "name": household_name,
            "groupId": group["id"],
        },
        headers=admin_token,
    )

    user_data = {
        "fullName": utils.random_string(),
        "username": utils.random_string(),
        "email": utils.random_email(),
        "password": "useruser",
        "group": group["name"],
        "household": household_name,
        "admin": False,
        "tokens": [],
    }
    response = api_client.post(api_routes.admin_users, json=user_data, headers=admin_token)
    assert response.status_code == 201

    # Log in as this user
    form_data = {"username": user_data["email"], "password": "useruser"}
    token = utils.login(form_data, api_client)

    self_response = api_client.get(api_routes.users_self, headers=token)
    assert self_response.status_code == 200

    data = json.loads(self_response.text)
    user_id = data["id"]
    household_id = data["hous
... [7309 more characters]
````
</details>

**24. Bash** 
````
cat > tests/integration_tests/user_household_tests/test_group_mealplan_closing.py <<'EOF'
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.lang.providers import get_locale_provider
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# Closing affects a whole household, so each test gets its own one

CLOSED_DAY = date(2300, 3, 10)
"""The last closed day"""
EARLIER_DAY = CLOSED_DAY - timedelta(days=1)
OPEN_DAY = CLOSED_DAY + timedelta(days=1)
LATER_DAY = CLOSED_DAY + timedelta(days=2)


@pytest.fixture
def user(unique_user_fn_scoped: TestUser) -> TestUser:
    return unique_user_fn_scoped


def add_meal(api_client: TestClient, user: TestUser, day: date, *, week: bool = False, **data) -> dict:
    payload = {
        "date": day.isoformat(),
        "endDate": (day + timedelta(days=6)).isoformat() if week else None,
        "entryType": "dinner",
        "title": random_string(),
        **data,
    }
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def create_recipe(api_client: TestClient, user: TestUser, name: str | None = None) -> dict:
    response = api_client.post(api_routes.recipes, json={"name": name or random_string()}, headers=user.token)
    assert response.status_code == 201
    return api_client.get(api_routes.recipes_slug(response.json()), headers=user.token).json()


def set_closed(api_client: TestClient, user: TestUser, day: date | None):
    payload = {"closedUntil": day.isoformat() if day else None}
    return api_client.put(api_routes.households_mealplans_closed, json=payload, headers=user.token)


def close(api_client: TestClient, user: TestUser, day: date | None = CLOSED_DAY) -> None:
    assert set_closed(api_client, user, day).status_code == 200


def plan(api_client: TestClient, user: TestUser) -> list[dict]:
    """Everything in the household's plan, suggestions included"""
    params = {"perPage": -1, "include_week_entries": True, "include_suggestions": True}
    response = api_client.get(api_routes.households_mealplans, params=params, headers=user.token)
    assert response.status_code == 200
    return response.json()["items"]


def assert_closed(response) -> None:
    assert response.status_code == 409, response.text
    assert response.json()["detail"]["message"] == get_locale_provider().t("mealplan.closed")


def create_member(
    api_client: TestClient, admin_token: dict, user: TestUser, household: str | None = None, **permissions
) -> tuple[TestUser, dict]:
    """A second user, by default in the household of `user`. Returns it and its API representation"""
    own = api_client.get(api_routes.users_self, headers=user.token).json()
    data = {
        "fullName": random_string(),
        "username": random_string(),
        "e
... [15336 more characters]
````
<details><summary>result, 4060 chars</summary>

````
132:households_preferences = "/api/households/preferences"
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 224 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[WARNING|settings|L110] 2026-12-25T12:22:58: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T12:22:58: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T12:22:58: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T12:22:58: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T12:22:58: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T12:22:58: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T12:22:58: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T12:22:58: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T12:22:58: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T12:22:58: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T12:22:59: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T12:22:59: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T12:22:59: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T12:22:59: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T12:22:59: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T12:22:59: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T12:22:59: Running
... [1560 more characters]
````
</details>

**25. Bash** 
````
timeout 600 uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_closing.py -q -n 3 -p no:logging 2>&1 | grep -E "passed|failed|^FAILED|^E |assert " | head -60
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**26. Bash** 
````
timeout 600 uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_closing.py -q -n 3 > /tmp/t.log 2>&1; echo $?; grep -nE "passed|failed|^FAILED|^E  |ERROR" /tmp/t.log | head -40; tail -5 /tmp/t.log
````
<details><summary>result, 498 chars</summary>

````
0
[INFO|migration|L611] 2026-12-25T12:23:51: Running upgrade b7c4e1f9a2d8 -> c4a9d2e7f1b3, add bought to meal plan
[INFO|migration|L611] 2026-12-25T12:23:51: Running upgrade c4a9d2e7f1b3 -> d5e8f1a2b3c4, add closed_until date of the meal plan to household preferences
[INFO|init_db|L134] 2026-12-25T12:23:51: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T12:23:51: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T12:23:51: Generating Default User
````
</details>

**27. Bash** 
````
timeout 600 uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan_closing.py -n 3 --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo $?; head -c 300 /tmp/j.xml | grep -o 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"'; grep -n "addopts\|\[tool.pytest" -A6 pyproject.toml
````
<details><summary>result, 292 chars</summary>

````
0
errors="0" failures="0" skipped="0" tests="20"
107:[tool.pytest.ini_options]
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
112-python_files = 'test_*'
113-python_functions = 'test_*'
114-testpaths = ["tests"]
````
</details>

All 20 new tests pass. Now running mypy and the existing suites around the code I touched.


**28. Bash** 
````
timeout 600 uv run --frozen mypy mealie 2>&1 | tail -8; timeout 590 uv run --frozen pytest tests/integration_tests/user_household_tests tests/integration_tests/user_recipe_tests tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests -n 3 --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo $?; grep -o 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"' /tmp/j.xml; grep -n "^FAILED" /tmp/t.log | head -30; ls tests/unit_tests tests/unit_tests/services_tests; grep -rn "def test_every_datetime_column_survives_a_backup" -B3 -A30 tests
````
<details><summary>result, 4061 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
1
errors="0" failures="1" skipped="10" tests="2438"
85:FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_init_superuser
tests/unit_tests:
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

tests/unit_tests/services_tests:
backup_v2_tests
event_bus_service
ingredient_parser
scheduler
scraper_tests
test_compile_source.py
test_email_service.py
test_email_template.py
test_enrich_instructions.py
test_mealie_export.py
test_mealplan_ical.py
test_migration_extract_zip.py
test_openai_service.py
test_organizer_resolver.py
test_paprika_migration.py
test_recipe_data_service.py
test_recipe_import_workflow.py
test_transcription.py
test_translate_recipe.py
user_services
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-18-    exporter.engine.dispose()
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-19-
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-20-
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py:21:def test_every_datetime_column_survives_a_backup():
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-22-    """Restores rebuild datetimes by column name, so an unregistered one comes back as a string.
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-23-
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py-24-    The failure is silent at backup time and only shows up on restore, so this asserts the two stay
tests/unit_tests/services_tests/backup_v2_te
... [1561 more characters]
````
</details>

**29. Bash** 
````
git stash -u -q && timeout 300 uv run --frozen pytest tests/integration_tests/admin_tests/test_admin_user_actions.py -n 3 --junitxml=/tmp/b.xml > /tmp/b.log 2>&1; echo base $?; grep "^FAILED" /tmp/b.log; git stash pop -q; git status --short | wc -l; grep -A8 "_ test_init_superuser" /tmp/t.log | head; grep -E "^E " /tmp/t.log | head; timeout 500 uv run --frozen pytest tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py tests/unit_tests/test_exceptions.py tests/unit_tests/services_tests/scheduler tests/unit_tests/services_tests/test_mealplan_ical.py tests/unit_tests/services_tests/user_services -n 3 --junitxml=/tmp/j2.xml > /tmp/t2.log 2>&1; echo $?; grep -o 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"' /tmp/j2.xml; grep "^FAILED" /tmp/t2.log
````
<details><summary>result, 759 chars</summary>

````
base 0
20
_____________________________ test_init_superuser ______________________________
[gw2] linux -- Python 3.14.6 /work/mealie/.venv/bin/python

api_client = <starlette.testclient.TestClient object at 0x7fe8a6309be0>
admin_user = TestUser(email='changeme@example.com', user_id=UUID('9625e8c0-502f-4579-9d30-2b8e6d78c29f'), username='admin', full_na...zvML0PyTg5l4MMuosaB9iqOpd16JIm-Ewk'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7fe89fe5f540>)

    def test_init_superuser(api_client: TestClient, admin_user: TestUser):
        settings = get_app_settings()
    
E       AssertionError: assert 'a0nhd2kugy' == 'Change Me'
E         
E         - Change Me
E         + a0nhd2kugy
0
errors="0" failures="0" skipped="0" tests="36"
````
</details>

One existing test, `test_init_superuser`, failed in the combined run. I'm checking whether my change causes it.


**30. Bash** 
````
run(){ timeout 590 uv run --frozen pytest "$@" --junitxml=/tmp/k.xml > /tmp/k.log 2>&1; echo $?; grep -o 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"' /tmp/k.xml; grep "^FAILED" /tmp/k.log; }; run tests/integration_tests/admin_tests tests/integration_tests/user_household_tests/test_group_mealplan_closing.py -n 3; git stash -u -q; run tests/integration_tests/user_household_tests tests/integration_tests/user_recipe_tests tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests -n 3; git stash pop -q; git status --short | wc -l
````
<details><summary>result, 513 chars</summary>

````
0
errors="0" failures="0" skipped="0" tests="66"
Command did not complete within its 120s timeout and was moved to the background (ID: b1jsj90vf). Output is being written to: /tmp/claude-0/-work-mealie/4bfe4956-9620-4110-a1d9-f0d23fb157f8/tasks/b1jsj90vf.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

The baseline run of the same test set, without my change, is running in the background. My work is stashed until it finishes, so I'll wait before touching any files.


**31. Bash** 
````
while ! grep -q '^[0-9]' /tmp/claude-0/-work-mealie/4bfe4956-9620-4110-a1d9-f0d23fb157f8/tasks/b1jsj90vf.output 2>/dev/null || [ "$(cd /work/mealie && git stash list | wc -l)" != "0" ]; do sleep 10; done; cat /tmp/claude-0/-work-mealie/4bfe4956-9620-4110-a1d9-f0d23fb157f8/tasks/b1jsj90vf.output; cd /work/mealie; git stash list; git status --short | wc -l
````
<details><summary>result, 128 chars</summary>

````
0
errors="0" failures="0" skipped="0" tests="66"
0
errors="0" failures="0" skipped="10" tests="2416"
20

[exited with code 0]
20
````
</details>

The baseline passes all 2416 tests. I'll rerun the same set with my change to see whether the failure repeats.


**32. Bash** 
````
timeout 590 uv run --frozen pytest tests/integration_tests/user_household_tests tests/integration_tests/user_recipe_tests tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests -n 3 --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo $?; grep -o 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"' /tmp/j.xml; grep "^FAILED" /tmp/t.log; grep -rn "def test_init_superuser" -A12 tests/integration_tests/admin_tests; grep -rn "admin_user.user_id\|users_item_id(admin\|full_name=random\|\"fullName\": random" tests/integration_tests | head
````
<details><summary>result, 2893 chars</summary>

````
0
errors="0" failures="0" skipped="10" tests="2438"
tests/integration_tests/admin_tests/test_admin_user_actions.py:30:def test_init_superuser(api_client: TestClient, admin_user: TestUser):
tests/integration_tests/admin_tests/test_admin_user_actions.py-31-    settings = get_app_settings()
tests/integration_tests/admin_tests/test_admin_user_actions.py-32-
tests/integration_tests/admin_tests/test_admin_user_actions.py-33-    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py-34-    assert response.status_code == 200
tests/integration_tests/admin_tests/test_admin_user_actions.py-35-
tests/integration_tests/admin_tests/test_admin_user_actions.py-36-    admin_data = response.json()
tests/integration_tests/admin_tests/test_admin_user_actions.py-37-
tests/integration_tests/admin_tests/test_admin_user_actions.py-38-    assert admin_data["id"] == str(admin_user.user_id)
tests/integration_tests/admin_tests/test_admin_user_actions.py-39-    assert admin_data["groupId"] == admin_user.group_id
tests/integration_tests/admin_tests/test_admin_user_actions.py-40-
tests/integration_tests/admin_tests/test_admin_user_actions.py-41-    assert admin_data["fullName"] == "Change Me"
tests/integration_tests/admin_tests/test_admin_user_actions.py-42-    assert admin_data["email"] == settings._DEFAULT_EMAIL
tests/integration_tests/user_tests/test_user_crud.py:66:    response = api_client.put(api_routes.users_item_id(admin_user.user_id), json=form, headers=unique_user.token)
tests/integration_tests/user_tests/test_user_crud.py:95:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/user_tests/test_user_crud.py:101:    response = api_client.put(api_routes.users_item_id(admin_user.user_id), json=tmp_user, headers=admin_user.token)
tests/integration_tests/user_tests/test_user_crud.py:115:        response = api_client.put(api_routes.users_item_id(admin_user.user_id), json=tmp_user, headers=admin_user.token)
tests/integration_tests/user_household_tests/test_group_mealplan_closing.py:73:        "fullName": random_string(),
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:119:    admin_data = unfiltered_database.users.get_one(admin_user.user_id)
tests/integration_tests/user_recipe_tests/test_recipe_comments.py:123:    unfiltered_database.users.update(admin_user.user_id, admin_data)
t
... [393 more characters]
````
</details>

**33. Bash** 
````
f=$(grep -rl "mealplans" docs/docs/documentation/getting-started/api-usage.md); grep -n "^#\|mealplans" $f | head -40; sed -n "/mealplans\/shopping/,+30p" $f
````
<details><summary>result, 3792 chars</summary>

````
1:# Usage
3:## Getting a Token
7:## Key Components
9:### Exploring Your Local API
12:### Meal Plan Ordering
14:Meal plan entries have a `position` that determines their order within a day, starting at zero. By default, `GET /api/households/mealplans` returns entries ordered by date and then position. Without ordering parameters, both are sorted ascending.
18:To reorder your household's entries or move them between days or weeks, use `PUT /api/households/mealplans/reorder`. Each request item identifies a bucket by its `date` and, for a week entry, its `endDate`. Omit `endDate` or set it to `null` for a day bucket. A week entry's `endDate` is six days after its `date`. The IDs in each item are meal plan entry IDs in the desired order. For example:
44:### Meal Plan Periods
46:A copy (`POST /api/households/mealplans/copy`), a reorder, and a shopping call each cover at most 31 days. A longer period, or an end before the start, returns `422`. The list of the meal plan has no limit.
50:### Shopping for the Meal Plan
52:`POST /api/households/mealplans/shopping` puts the ingredients of all planned recipes on a shopping list:
62:### Extras
63:#### Recipe Extras
68:#### Shopping List and Food Extras
82:### Pagination and Filtering
85:#### Pagination
109:#### Filtering
114:##### Simple Filters
129:##### Keyword Filters
143:##### Placeholder Keywords
165:##### Nested Property filters
175:##### Compound Filters
187:##### Advanced Filters
193:#### Advanced Ordering
196:##### Order By
202:##### Order Direction
`POST /api/households/mealplans/shopping` puts the ingredients of all planned recipes on a shopping list:

```json
{"startDate": "2026-10-19", "endDate": "2026-10-25", "shoppingListId": "<list id>"}
```

Both dates are included. Each recipe is added at the scale of its entry. A week entry belongs to the day its week starts. Entries without a recipe are ignored.

Each added entry gets `bought: true`, and later calls ignore it, for all shopping lists. New entries, which include copies, are not bought. A shopping list that does not exist, or that belongs to another household, returns `404`.

### Extras
#### Recipe Extras
Recipes extras are a key feature of the Mealie API. They allow you to create custom json key/value pairs within a recipe to reference from 3rd part applications. You can use these keys to contain information to trigger automation or custom messages to relay to your desired device.

For example you could add `{"message": "Remember to thaw the chicken"}`
... [1292 more characters]
````
</details>

**34. Bash** 
````
python3 - <<'EOF'
p="docs/docs/documentation/getting-started/api-usage.md"
s=open(p).read()
new='''### Closing the Meal Plan

`PUT /api/households/mealplans/closed` closes the household's plan up to and including a day. It needs the permission to manage the household. `null` opens all days. `GET /api/households/mealplans/closed` returns the same field to all household members.

```json
{"closedUntil": "2026-10-31"}
```

No user can change a meal or a suggestion on a closed day. A week entry belongs to the day its week starts. These requests return `409` and change nothing:

- A request to add, change, move, accept, or delete a meal on a closed day, or to move a meal to a closed day.
- A reorder that changes the meals of a closed day or their order.
- A copy that adds a meal to a closed day, or that replaces a meal there.
- A recipe deletion, if the recipe is on a closed day of any household.
- An administrator request to delete a user who has meals on a closed day.
- An administrator request to move a user to another household, if this changes a closed day of one of the two households.

You can still read closed meals, copy from them, and put them on a shopping list.

### Most Planned Recipes

`GET /api/households/mealplans/summary?start_date=2026-01-01&end_date=2026-12-31` returns each recipe that the household planned in this period. Both dates are included, and the period has no limit.

```json
{"recipes": [{"recipeId": "<recipe id>", "name": "Lasagna", "count": 7}]}
```

The most frequent recipe is first. Recipes with the same count are in order of their names. A week entry counts on the day its week starts. Suggestions do not count.

### Extras
'''
s=s.replace("### Extras\n",new,1)
open(p,"w").write(s)
EOF
git diff mealie/repos mealie/routes frontend
````
<details><summary>result, 18694 chars</summary>

````
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index a4fb2da..de8c26a 100644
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
@@ -180,6 +186,14 @@ export interface PlanShoppingCreate {
 export interface PlanShoppingOut {
   mealCount: number;
 }
+export interface PlanSummaryOut {
+  recipes: PlanSummaryRecipe[];
+}
+export interface PlanSummaryRecipe {
+  recipeId: string;
+  name: string;
+  count: number;
+}
 export interface RandomPlanEntryCreate {
   date: string;
   endDate?: string | null;
diff --git a/mealie/repos/repository_meals.py b/mealie/repos/repository_meals.py
index 8881a62..b9f5982 100644
--- a/mealie/repos/repository_meals.py
+++ b/mealie/repos/repository_meals.py
@@ -3,10 +3,12 @@ from datetime import UTC, date, datetime
 from typing import Any
 
 from pydantic import UUID4, BaseModel
-from sqlalchemy import ColumnElement, and_, or_, select, update
+from sqlalchemy import ColumnElement, and_, func, or_, select, update
 
-from mealie.core.exceptions import MealPlanEntriesChanged, MealPlanEntriesOfOthers
+from mealie.core.exceptions import MealPlanClosed, MealPlanEntriesChanged, MealPlanEntriesOfOthers
 from mealie.db.models.household import GroupMealPlan
+from mealie.db.models.household.preferences import HouseholdPreferencesModel
+from mealie.db.models.recipe.recipe import RecipeModel
 from mealie.schema.meal_plan.new_meal import (
     PlanEntryCopyCreate,
     PlanEntryCopyMode,
@@ -14,9 +16,11 @@ from mealie.schema.meal_plan.new_meal import (
     PlanEntryOut,
     PlanEntryReorderUpdate,
     PlanEntryType,
+    PlanSummaryRecipe,
 )
 from mealie.schema.response.pagination import PaginationBase, PaginationQuery
 
+from .meal_plan_closing import get_closed_until, require_open_days
 from .repository_generic import HouseholdRepositoryGeneric
 
 
@@ -24,8 +28,59 @@ class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
     """
     Suggestions aren't part of the plan: everything here that reads or arranges the plan leaves them out.
     Only `page_all` can include them, on request. Loo
... [16194 more characters]
````
</details>

**35. Bash** 
````
python3 - <<'EOF'
p="mealie/repos/repository_meals.py"
s=open(p).read()
s=s.replace('''            if replaced:
                for entry in replaced:
                    self.session.delete(entry)
''','''            for entry in replaced:
                self.session.delete(entry)
''')
open(p,"w").write(s)
EOF
cat > /work/handoff/worklog.md <<'EOF'
# Work log

1. **`mise` not available, codegen needs `PRODUCTION`** (minor). Ran `dev/code-generation/main.py` directly. It failed with `PRODUCTION Field required`. `PRODUCTION=false` fixed it.
2. **Codegen reorders unrelated `__init__.py` exports** (minor). Seven schema `__init__.py` files had no schema change but got a new export order. I restored them.
3. **TypeScript types were not generated, with no clear failure** (major). The full codegen run left `frontend/app/lib/api/types/` unchanged. A second run of only `generate_typescript_types` showed the cause: `json2ts` was not installed, and the generator only logs "Failed Modules". Wanted: a non-zero exit. I installed `json-schema-to-typescript@16.0.0` (the version in `mise.toml`) into a temporary `.tmpgen/` folder in the repo, generated the types, and removed the folder. pnpm also warns that it is older than the project's pinned version.
4. **pytest summary line not in captured output** (minor). With `-q` and redirected output I saw no "N passed" line. I read the counts from `--junitxml`.
5. **Order-dependent test failure** (minor). `admin_tests/test_admin_user_actions.py::test_init_superuser` failed once in a combined `-n 3` run (admin full name was a random string). The same set passed on rerun, and passed without my change. Likely cause: `user_tests/test_user_crud.py` edits the shared admin user (not verified).
EOF
uv run --frozen ruff format --check . 2>&1 | tail -2; uv run --frozen ruff check . 2>&1 | tail -2; uv run --frozen mypy mealie 2>&1 | tail -2; timeout 590 uv run --frozen pytest tests/integration_tests/user_household_tests tests/integration_tests/user_recipe_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests -n 3 --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo $?; grep -o 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"' /tmp/j.xml; grep "^FAILED" /tmp/t.log; git status --short
````
<details><summary>result, 1468 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
788 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
0
errors="0" failures="0" skipped="1" tests="2317"
 M docs/docs/documentation/getting-started/api-usage.md
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/app.py
 M mealie/core/exceptions.py
 M mealie/db/models/household/preferences.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/repos/repository_users.py
 M mealie/routes/_base/mixins.py
 M mealie/routes/handlers.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-13.00.00_d5e8f1a2b3c4_add_mealplan_closed_until.py
?? mealie/repos/meal_plan_closing.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_closing.py
````
</details>

**36. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
feat: close the meal plan and count the planned recipes

`PUT /api/households/mealplans/closed` closes the meal plan of a household up
to a day. `GET` on the same path returns the date. No request can change a
meal or a suggestion on a closed day. Such a request returns 409 and changes
nothing.

This also applies to these requests:

- A recipe deletion, if the recipe is on a closed day of any household.
- An administrator request to delete a user who has meals on a closed day.
- An administrator request to move a user, if this changes a closed day.

`GET /api/households/mealplans/summary` returns how often each recipe is in the
plan between two dates.
EOF
git log --oneline | head -1; git status --short
````
<details><summary>result, 63 chars</summary>

````
8ea47bd feat: close the meal plan and count the planned recipes
````
</details>

Both features are built and committed as `8ea47bd`: closing the plan (`PUT`/`GET /closed`) and `GET /summary`.

**Closing.** Any change to a meal on a closed day returns 409 and nothing is saved. Besides the meal plan calls themselves, I also block three indirect ways of changing closed meals:
- deleting a recipe that is on a closed day;
- an admin deleting a user who has meals on closed days;
- an admin moving a user to another household, if that would change closed days in either household.

**Decisions I made for you**
- **Recipe deletion across households:** recipes are shared across the group, so one household closing its plan stops others, admins included, from deleting a recipe that is on its closed days. The alternative was letting closed meals disappear.
- **Suggestions** on closed days are frozen too: they can't be added, accepted or removed.
- **Reorder and copy:** a request may include a closed day if nothing on it would change. For example, a copy in `skip` mode passes over an occupied closed day.
- **Shopping:** closed meals still get marked `bought` when you put them on a list.
- **Summary:** it counts week meals on their start day and leaves out suggestions. It has no limit on the date range, and returns 422 if the end is before the start.

I also added a database migration for the closed date, regenerated the TypeScript types and updated the API docs.

**Checks**
- `ruff format --check`, `ruff check` and `mypy`: clean.
- Final test run (household, recipe, route permission, migration, code generation, backup and repository tests): 2317 tests, no failures, 1 skipped. This includes the new closing and summary tests.
- A wider run that added the user and admin tests failed once, on `test_init_superuser`. It passed on rerun (2438 tests, 10 skipped) and on the code without my change, so it looks order-dependent.
- Not run: PostgreSQL (tests use SQLite) and the frontend tests.

**One limitation:** a change that is already being saved at the moment someone closes the plan can still go through, because nothing locks the two against each other.

The work log is at `/work/handoff/worklog.md`. The main problem in it: type generation left the types unchanged without clearly failing because `json2ts` was missing. I installed it temporarily inside the repo and removed it afterwards.
