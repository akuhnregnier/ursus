# 1 / s5


**1. Bash** 
````
cd /work/mealie; git status; git log --oneline | head -5; ls /work/handoff; ls mealie/routes/households mealie/schema/meal_plan mealie/services/household_services mealie/repos mealie/db/models/household; cat mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan/new_meal.py mealie/db/models/household/mealplan.py mealie/routes/households/__init__.py
````
<details><summary>result, 2109 chars</summary>

````
<persisted-output>
Output too large (33.3KB). Full output saved to: /root/.claude/projects/-work-mealie/76d78132-02fd-4f72-a602-5348d0cc9acf/tool-results/b2pp53h19.txt

Preview (start and end):
On branch main
nothing to commit, working tree clean
b9e3c15 feat: add a meal plan bin and clear days
f4fcf2e feat: close the meal plan and summarize planned recipes
02d57e2 feat: put the meal plan on a shopping list
85c8957 feat: add suggested meals to the meal plan
054847e Initial commit
mealie/db/models/household:
__init__.py
cookbook.py
events.py
household.py
household_to_recipe.py
invite_tokens.py
mealplan.py
preferences.py
recipe_action.py
shopping_list.py
webhooks.py

mealie/repos:
[… 31.5KB omitted …]
    @auto_init()
    def __init__(self, **_) -> None:
        pass

    @classmethod
    def relationship_criteria(cls) -> ColumnElement[bool]:
        return and_(cls.suggested.is_(False), cls.removed_at.is_(None))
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
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie; cat CONTRIBUTING.md; ls mealie/alembic/versions | tail -5; grep -rn "meal_plan\|mealplan\|GroupMealPlan" mealie --include=*.py | grep -v "^mealie/lang\|alembic/versions" | grep -v "routes/households/controller_mealplan.py"
````
<details><summary>result, 27492 chars</summary>

````
# Contributing to Mealie

[Please Join the Discord](https://discord.gg/QuStdQGSGK). We are building a community of developers working on the project.

## We Develop with GitHub
We use GitHub to host code, to track issues and feature requests, as well as accept pull requests.

## We Use [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow), So All Code Changes Happen Through Pull Requests
Pull requests are the best way to propose changes to the codebase (we use [GitHub Flow](https://docs.github.com/en/get-started/using-github/github-flow)). We actively welcome your pull requests:

1. Fork the repo and create your branch from `mealie-next`.
2. Checkout the Discord, the PRs page, or the Projects page to get an idea of what's already being worked on.
3. If you're interested on working on major changes please get in touch on discord and coordinate with other developers. No sense in doubling up on work if someones already on it.
4. Once you've got an idea of what changes you want to make, create a draft PR as soon as you can to let us know what you're working on and how we can help!
5. If you've changed APIs, update the documentation.
6. Run tests, including `mise run py:check`.
7. Issue that pull request! First make a draft PR, make sure that the automated GitHub tests all pass, then mark as ready for review. We follow Conventional Commits syntax; please title your PR as described in the PR template.
8. Be sure to add release notes to the pull request.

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
- Do not use idioms, metaphors, 
... [24992 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_meals.py
````
<details><summary>result, 24992 chars</summary>

````
from collections.abc import Iterable
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, Select, and_, func, or_, select, update
from sqlalchemy.orm import Session
from sqlalchemy.orm.attributes import flag_modified

from mealie.core.exceptions import (
    MealPlanDayClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanSuggestionNotPlanned,
)
from mealie.db.models.household import GroupMealPlan
from mealie.db.models.household.preferences import HouseholdPreferencesModel
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.users import User
from mealie.schema._mealie import MealieModel
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
    PlanSummaryRecipe,
)
from mealie.schema.response.pagination import PaginationBase, PaginationQuery

from .repository_generic import HouseholdRepositoryGeneric

NOT_REMOVED = GroupMealPlan.removed_at.is_(None)
"""Every query of the plan needs this. Only the bin reads removed meals."""


def move_to_bin(entry: GroupMealPlan, removed_at: datetime) -> None:
    entry.removed_at = removed_at
    _keep_update_time(entry)


def _keep_update_time(entry: GroupMealPlan) -> None:
    """Removal and restore are not edits of the meal, so they keep the time of the last edit"""
    flag_modified(entry, "update_at")


def require_no_closed_meals(session: Session, *criteria: ColumnElement[bool]) -> None:
    """
    Raises `MealPlanDayClosed` if a meal which matches `criteria` is on a closed day of its household's plan.

    For changes outside of the meal plan which would take meals with them, in any household.
    """
    stmt = (
        select(GroupMealPlan.id)
        .join(User, User.id == GroupMealPlan.user_id)
        .join(HouseholdPreferencesModel, HouseholdPreferencesModel.household_id == User.household_id)
        .where(GroupMealPlan.date <= HouseholdPreferencesModel.mealplan_closed_until, NOT_REMOVED, *criteria)
        .limit(1)
    )
    if session.scalars(stmt).first() is not None:
        raise MealPlanDayClosed


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    """
    Suggestions are not part of the plan, so everything that reads or rearranges the plan leaves them out. Only
    `get_one` and `page_all(include_suggest
... [22492 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 26698 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import (
    MealPlanDayClosed,
    MealPlanEntriesChanged,
    MealPlanEntryNotOwned,
    MealPlanSuggestionNotPlanned,
    mealie_registered_exceptions,
)
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, forbidden, not_found, require
from mealie.routes.households.controller_shopping_lists import publish_list_item_events
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    MAX_PLAN_RANGE_DAYS,
    PlanBinOut,
    PlanClearOut,
    PlanClosedOut,
    PlanClosedUpdate,
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryRange,
    PlanEntryReorderOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
    PlanShoppingCreate,
    PlanShoppingOut,
    PlanSummaryOut,
    RandomPlanEntryCreate,
)
from mealie.schema.meal_plan.plan_rules import PlanRulesDay
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.response import ErrorResponse
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services.event_bus_service.event_types import (
    EventMealplanBulkData,
    EventMealplanData,
    EventOperation,
    EventTypes,
)
from mealie.services.household_services.mealplan_shopping import MealPlanShoppingService
from mealie.services.query_filter.builder import QueryFilterBuilder

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
}
"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""


@co
... [24198 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; cat mealie/db/models/household/mealplan.py mealie/core/exceptions.py; cat mealie/alembic/versions/2026-12-25-20*; sed -n 440,480p mealie/repos/repository_factory.py; sed -n 60,140p mealie/repos/repository_users.py
````
<details><summary>result, 13635 chars</summary>

````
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
    and_,
    orm,
    sql,
)
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models.recipe.tag import Tag, plan_rules_to_tags

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.datetime import NaiveDateTime
from .._model_utils.guid import GUID
from ..recipe.category import Category, plan_rules_to_categories

if TYPE_CHECKING:
    from ..group import Group
    from ..recipe import RecipeModel
    from ..users import User
    from .household import Household

plan_rules_to_households = Table(
    "plan_rules_to_households",
    SqlAlchemyBase.metadata,
    Column("group_plan_rule_id", GUID, ForeignKey("group_meal_plan_rules.id"), index=True),
    Column("household_id", GUID, ForeignKey("households.id"), index=True),
    UniqueConstraint("group_plan_rule_id", "household_id", name="group_plan_rule_id_household_id_key"),
)


class GroupMealPlanRules(BaseMixins, SqlAlchemyBase):
    __tablename__ = "group_meal_plan_rules"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    household_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("households.id"), index=True)

    day: FilterableColumn[str] = mapped_column(
        String, nullable=False, default="unset"
    )  # "MONDAY", "TUESDAY", "WEDNESDAY", etc...
    entry_type: FilterableColumn[str] = mapped_column(
        String, nullable=False, default=""
    )  # "breakfast", "lunch", "dinner", etc ...
    query_filter_string: Mapped[str] = mapped_column(String, nullable=False, default="")

    # Old filters - deprecated in favor of query filter strings
    categories: Mapped[list[Category]] = orm.relationship(Category, secondary=plan_rules_to_categories)
    tags: Mapped[list[Tag]] = orm.relationship(Tag, secondary=plan_rules_to_tags)
    households: Mapped[list[Household]] = orm.relationship("Household", secondary=plan_rules_to_households)

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlan(SqlAlchemyBas
... [11135 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; git show --stat HEAD HEAD~1 | cat; grep -rn "group_meal_plans\|removed_at\|GroupMealPlan\b" mealie/db mealie/services mealie/repos/repository_generic.py | grep -v alembic | head -30; grep -rn "recipe_id\|def merge\|def delete" mealie/repos/repository_recipes.py | head -30; ls tests/integration_tests/user_household_tests/ tests/unit_tests/repository_tests; grep -rn "meal" tests/utils/api_routes/__init__.py
````
<details><summary>result, 10053 chars</summary>

````
commit b9e3c15480305f47fe0a73ce5a89fdcf55e197e0
Author: Dev <dev@localhost>
Date:   Fri Dec 25 12:31:40 2026 +0000

    feat: add a meal plan bin and clear days
    
    A removed meal now goes to the bin of the household. Add
    `GET /api/households/mealplans/bin` and
    `POST /api/households/mealplans/bin/{id}/restore`.
    
    Add `POST /api/households/mealplans/clear`. It moves all entries from
    `startDate` to `endDate` to the bin, suggestions included.
    
    All removals use the bin. This includes a copy with `replace`, the deletion of
    a recipe, and the deletion of a user:
    
    - A meal of a deleted recipe loses the recipe link. If it has no title, it gets
      the recipe name as the title.
    - Another member of the household gets the meals of a deleted user. If there is
      no other member, the meals go with the user.
    
    Users without the permission to manage the household can clear and restore only
    their own entries. Closed days apply to clear and restore. The downgrade of the
    migration deletes the entries in the bin.

 .../docs/documentation/getting-started/features.md |   2 +
 frontend/app/lib/api/types/meal-plan.ts            |  40 ++--
 ....00.00_e5f1a8c3d702_add_meal_plan_removed_at.py |  29 +++
 mealie/db/models/household/mealplan.py             |   7 +-
 mealie/db/models/recipe/recipe.py                  |   5 +-
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_meals.py                   | 174 ++++++++++++---
 mealie/repos/repository_recipes.py                 |  15 +-
 mealie/repos/repository_users.py                   |  40 +++-
 mealie/routes/households/controller_mealplan.py    |  62 ++++++
 mealie/schema/meal_plan/__init__.py                |   4 +
 mealie/schema/meal_plan/new_meal.py                |   9 +
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../test_group_mealplan_bin.py                     | 238 +++++++++++++++++++++
 .../unit_tests/test_meal_plan_removed_migration.py |  34 +++
 tests/utils/api_routes/__init__.py                 |   9 +
 16 files changed, 615 insertions(+), 57 deletions(-)

commit f4fcf2efff449def35993240bb3c616011a4b8a1
Author: Dev <dev@localhost>
Date:   Fri Dec 25 12:18:58 2026 +0000

    feat: close the meal plan and summarize planned recipes
    
    Add `GET` and `PUT /api/households/mealplans/closed`. A household manager
    closes the plan up to an
... [7553 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie; sed -n 140,235p mealie/repos/repository_recipes.py; sed -n 140,200p mealie/repos/repository_users.py; cat mealie/db/models/household/household.py mealie/db/models/group/group.py; sed -n 70,100p mealie/db/models/recipe/recipe.py; grep -rn "households.delete\|groups.delete\|def delete" mealie/routes/admin mealie/services/group_services mealie/services/household_services/household_service.py mealie/repos/repository_household.py mealie/repos/repository_group.py; cat mealie/db/fixes/fix_migration_data.py | sed -n 10,80p; sed -n 55,100p mealie/services/backups_v2/alchemy_exporter.py
````
<details><summary>result, 22133 chars</summary>

````
                # Existing names must not consume retries reserved for failed writes.
                # Slugs are unique across the group, including other households.
                while True:
                    name_suffix += 1
                    suffix = f"-{name_suffix}"
                    base_slug = create_recipe_slug(original_name, max_length=250 - len(suffix)).rstrip("-")
                    document.name = f"{original_name} ({name_suffix})"
                    document.slug = f"{base_slug}{suffix}"
                    exists = self.session.scalar(
                        sa.select(
                            sa.exists().where(
                                self.model.group_id == document.group_id,
                                self.model.slug == document.slug,
                            )
                        )
                    )
                    if not exists:
                        break

        raise RuntimeError(f"Failed to create recipe '{original_name}' after {max_retries} attempts")

    def _require_no_closed_meals(self, recipes: Sequence[RecipeModel]) -> None:
        """Deleting a recipe also removes its meals, which closed days don't allow"""
        require_no_closed_meals(self.session, GroupMealPlan.recipe_id.in_([recipe.id for recipe in recipes]))

    def _bin_meals(self, recipe: RecipeModel) -> None:
        """
        Moves the meals of a recipe to the bin. The recipe will not exist, so each meal loses the link to it and
        keeps its name as the title.
        """
        removed_at = datetime.now(UTC)
        for entry in list(recipe.meal_entries):
            entry.title = entry.title or recipe.name or ""
            entry.recipe = None
            if entry.removed_at is None:
                move_to_bin(entry, removed_at)

    def _delete_recipe(self, recipe: RecipeModel) -> RecipeOut:
        recipe_as_model = self.schema.model_validate(recipe)

        # first remove UserToRecipe entries so we don't run into stale data errors
        try:
            user_to_recipe_delete_query = sa.delete(UserToRecipe).where(UserToRecipe.recipe_id == recipe.id)
            self.session.execute(user_to_recipe_delete_query)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        # remove the recipe
        try:
            self._bin_meals(recipe)
            self.session.delete(recipe)
            self.session.commit()
        except Exception:
      
... [19633 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; cat mealie/db/models/_model_utils/auto_init.py | sed -n 90,230p; cat mealie/routes/_base/permissions.py | head -60; cat tests/integration_tests/user_household_tests/test_group_mealplan_bin.py | head -80; cat tests/unit_tests/test_meal_plan_removed_migration.py; cat mealie/routes/admin/admin_management_households.py | sed -n 40,120p; cat tests/integration_tests/test_route_permissions.py | head -60; cat mealie/schema/meal_plan/__init__.py; ls dev/code-generation; grep -n "mealplan\|meal plan" -i docs/docs/documentation/getting-started/features.md
````
<details><summary>result, 22517 chars</summary>

````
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
    return handle_one_to_many_list(session, get_attr, relation_cls, all_elements, group_id)


def handle_one_to_many_list(
    session: Session,
    get_attr,
    relation_cls: type[SqlAlchemyBase],
    all_elements: list[dict] | list[str],
    group_id=None,
):
    elems_to_create: list[dict] = []
    updated_elems: list[dict] = []

    cfg = _get_config(relation_cls)
    scoped = _is_group_scoped(relation_cls, group_id)

    for elem in all_elements:
        elem_id = elem.get(get_attr, None) if isinstance(elem, dict) else elem
        stmt = _lookup_stmt(relation_cls, get_attr, elem_id, group_id)
        existing_elem = session.execute(stmt).scalars().one_or_none()

        if existing_elem is None and isinstance(elem, dict):
            if scoped:
                # A row outside the caller's group is treated as unknown and created in the caller's group.
                # Its primary key is taken, so the new row gets a fresh one.
                elem = {**elem, "group_id": group_id}
                if get_attr == "id" and session.execute(_lookup_stmt(relation_cls, "id", elem_id, None)).first():
                    elem.pop("id")
            elems_to_create.append(elem)
            continue

        elif existing_elem is None:
            continue

        elif isinstance(elem, dict):
            for key, value in elem.items():
                if key not in cfg.exclude and key not in _OWNERSHIP_COLUMNS:
                    setattr(existing_elem, key, value)

        updated_elems.append(existing_elem)

    new_elems = [safe_call(relation_cls, elem.copy(), session=session) for elem in elems_to_create]
    return new_elems + updated_elems


def auto_init():  # sourcery no-metrics
    "
... [20017 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; cat > /tmp/impl.py <<'EOF'
import re
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

Path("mealie/db/models/household/mealplan_template.py").write_text('''from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, UniqueConstraint, orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from ..group import Group
    from ..recipe import RecipeModel
    from .household import Household


class MealPlanTemplate(SqlAlchemyBase, BaseMixins):
    """A copy of a stretch of a household's meal plan, which can be put into the plan again"""

    __tablename__ = "meal_plan_templates"
    __table_args__ = (UniqueConstraint("household_id", "name", name="meal_plan_template_household_id_name_key"),)

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="meal_plan_templates")
    household_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("households.id"), nullable=False, index=True)
    household: Mapped[Household] = orm.relationship("Household", back_populates="meal_plan_templates")

    name: FilterableColumn[str] = mapped_column(String, nullable=False)
    day_count: Mapped[int] = mapped_column(Integer, nullable=False)
    """The length of the saved stretch, days without meals included"""

    entries: Mapped[list[MealPlanTemplateEntry]] = orm.relationship(
        "MealPlanTemplateEntry",
        cascade="all, delete-orphan",
        order_by="MealPlanTemplateEntry.day_offset, MealPlanTemplateEntry.position",
    )

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class MealPlanTemplateEntry(SqlAlchemyBase, BaseMixins):
    __tablename__ = "meal_plan_template_entries"

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    template_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("meal_plan_templates.id"), nullable=False, index=True)

    day_offset: Mapped[int] = mapped_column(Integer, nullable=False)
    """Days after the first day of the saved stretch"""
    is_week: Mapped[bool] = mapped_column(Boolean, nullable=False)
    position: Mapped[int] = mapped_column(Integer, nullable=False)
    entry_type: Mapped[str] = mapped_column(String, nullable=False)
    title: Mapped[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(String, nullable=False)
    recipe_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
    recipe_scale: Mapped[float] = map
... [27159 more characters]
````
<details><summary>result, 1523 chars</summary>

````
150:        "mealplan-entries-copied": "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}",
73:    def handle_exception(self, ex: Exception) -> None:
74-        # Cleanup
75-        self.logger.exception(ex)
76-        self.repo.session.rollback()
77-
78-        # Respond
79-        msg = self.get_exception_message(ex)
80-
81-        if isinstance(ex, sqlalchemy.exc.NoResultFound):
82-            raise HTTPException(
83-                status.HTTP_404_NOT_FOUND,
84-                detail=ErrorResponse.respond(message=msg, exception=str(ex)),
85-            )
86-        elif isinstance(ex, MealPlanDayClosed):
87-            raise HTTPException(
88-                status.HTTP_409_CONFLICT,
89-                detail=ErrorResponse.respond(message=msg),
90-            )
91-        elif isinstance(ex, sqlalchemy.exc.IntegrityError):
92-            if is_unique_violation(ex):
93-                msg = "This item already exists."
--
109:            self.handle_exception(ex)
110-
111-        return item
112-
113-    def get_one(self, item_id: int | str | UUID4, key: str | None = None) -> R:
114-        item = self.repo.get_one(item_id, key)
115-
116-        if not item:
117-            raise not_found("Not found.")
118-
119-        return item
120-
121-    def update_one(self, data: U, item_id: int | str | UUID4) -> R:
122-        item = self.repo.get_one(item_id)
123-
124-        if not item:
125-            raise not_found("Not found.")
126-
````
</details>

**10. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
from pathlib import Path
def sub(f, a, b):
    p=Path(f); s=p.read_text(); assert a in s,(f,a); p.write_text(s.replace(a,b,1))
f="mealie/repos/repository_meal_plan_templates.py"
a=Path(f).read_text(); i=a.index("    def remove(")
Path(f).write_text(a[:i]+'''    def remove(self, template_id: UUID4) -> PlanTemplateOut | None:
        """Deletes the template and returns it, or returns None if the household doesn't have it"""
        template = self.get_model(template_id)
        if template is None:
            return None

        result = self.schema.model_validate(template)
        try:
            self.session.delete(template)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        return result
''')
sub("mealie/routes/households/controller_mealplan.py", '''    @router.delete("/templates/{template_id}", response_model=None, status_code=204)
    def delete_template(self, template_id: UUID):
        if not self.repos.meal_plan_templates.remove(template_id):
            raise not_found(self.t("mealplan.template-not-found"))
''', '''    @router.delete("/templates/{template_id}", response_model=PlanTemplateOut)
    def delete_template(self, template_id: UUID):
        template = self.repos.meal_plan_templates.remove(template_id)
        if not template:
            raise not_found(self.t("mealplan.template-not-found"))

        return template
''')
EOF
cat dev/code-generation/main.py; uv run --frozen python dev/code-generation/main.py 2>&1 | tail -30; git status --short; which npx node json2ts
````
<details><summary>result (error), 5157 chars</summary>

````
Exit code 1
import argparse
from pathlib import Path

import gen_py_pytest_data_paths
import gen_py_pytest_routes
import gen_py_schema_exports
import gen_ts_locales
import gen_ts_types
import gen_ts_unit_systems
from utils import log

CWD = Path(__file__).parent


def main():
    parser = argparse.ArgumentParser(description="Run code generators")
    parser.add_argument(
        "generators",
        nargs="*",
        help="Specific generators to run (schema, types, locales, unit-systems, data-paths, routes, crowdin-approvals). If none specified, all except crowdin-approvals will run.",  # noqa: E501 - long line
    )
    args = parser.parse_args()

    # Define all available generators
    all_generators = {
        "schema": (gen_py_schema_exports.main, "schema exports"),
        "types": (gen_ts_types.main, "frontend types"),
        "locales": (gen_ts_locales.main, "locales"),
        "unit-systems": (gen_ts_unit_systems.main, "unit systems"),
        "data-paths": (gen_py_pytest_data_paths.main, "test data paths"),
        "routes": (gen_py_pytest_routes.main, "pytest routes"),
        "crowdin-approvals": (gen_ts_locales.remove_crowdin_approvals, "Crowdin approval removal"),
    }

    # Changes Crowdin rather than local files, so it only runs when requested
    opt_in_generators = {"crowdin-approvals"}

    # Determine which generators to run
    if args.generators:
        # Validate requested generators
        invalid_generators = [g for g in args.generators if g not in all_generators]
        if invalid_generators:
            log.error(f"Invalid generator(s): {', '.join(invalid_generators)}")
            log.info(f"Available generators: {', '.join(all_generators.keys())}")
            return

        generators_to_run = [(all_generators[g][0], all_generators[g][1]) for g in args.generators]
    else:
        # Run all generators (default behavior)
        generators_to_run = [value for key, value in all_generators.items() if key not in opt_in_generators]

    # Run the selected generators
    for func, name in generators_to_run:
        log.info(f"Generating {name}...")
        func()


if __name__ == "__main__":
    main()
    from mealie.core.security.providers.auth_provider import AuthProvider
  File "/work/mealie/mealie/core/security/providers/auth_provider.py", line 7, in <module>
    from mealie.repos.all_repositories import get_repositories
  File "/work/mealie/mealie/repos/__init__.py", line 1, in <module>
    from .repository_factory 
... [2657 more characters]
````
</details>

The templates and swap code is written. I'm now running the code generator, which stopped because an environment setting was missing.


**11. Bash** 
````
cd /work/mealie; mkdir -p /work/handoff; git diff --stat mealie/schema; git diff mealie/schema/user/__init__.py | head -30; grep -n "PRODUCTION\|TESTING" mise.toml mealie/core/config.py | head; grep -n "dev:generate" -A8 mise.toml; sed -n 1,80p dev/code-generation/gen_ts_types.py
````
<details><summary>result, 4822 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 50 ++++++++++++------------
 mealie/schema/meal_plan/__init__.py | 10 +++++
 mealie/schema/meal_plan/new_meal.py | 10 +++++
 mealie/schema/openai/__init__.py    |  4 +-
 mealie/schema/recipe/__init__.py    | 76 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  | 16 ++++----
 mealie/schema/user/__init__.py      | 14 +++----
 10 files changed, 118 insertions(+), 98 deletions(-)
diff --git a/mealie/schema/user/__init__.py b/mealie/schema/user/__init__.py
index c5a4f8f..7f5a4f7 100644
--- a/mealie/schema/user/__init__.py
+++ b/mealie/schema/user/__init__.py
@@ -45,7 +45,6 @@ from .user_passwords import (
 )
 
 __all__ = [
-    "UserRegistrationCreate",
     "CredentialsRequest",
     "CredentialsRequestForm",
     "NativeOIDCTokenRequest",
@@ -53,6 +52,13 @@ __all__ = [
     "Token",
     "TokenData",
     "UnlockResults",
+    "ForgotPassword",
+    "PasswordResetToken",
+    "PasswordResetTokenSave",
+    "PrivatePasswordResetToken",
+    "ResetPassword",
+    "ValidateResetToken",
+    "UserRegistrationCreate",
     "ChangePassword",
     "CreateToken",
     "DeleteTokenResponse",
@@ -77,10 +83,4 @@ __all__ = [
     "UserRatingUpdate",
     "UserRatings",
     "UserSummary",
mise.toml:13:PRODUCTION = "false"
mealie/core/config.py:19:PRODUCTION = os.getenv("PRODUCTION", "True").lower() in ["true", "1"]
mealie/core/config.py:20:TESTING = os.getenv("TESTING", "False").lower() in ["true", "1"]
mealie/core/config.py:25:    global PRODUCTION, TESTING, BASE_DIR, DATA_DIR
mealie/core/config.py:27:    if TESTING:
mealie/core/config.py:30:    if PRODUCTION:
mealie/core/config.py:43:    return app_settings_constructor(env_file=ENV, production=PRODUCTION, data_dir=determine_data_dir())
mealie/core/config.py:48:    return AppLoggingSettings(PRODUCTION=PRODUCTION)
58:[tasks."dev:generate"]
59-description = "Run code generators (TypeScript types, schema exports, test helpers)"
60-run = "uv run python dev/code-generation/main.py"
61-depends_post = ["py:format"]
62-
63-[tasks."dev:services"]
64-description = "Start Postgres and Mailpit containers"
65-dir = "docker"
66-run = "docker compose -f docker-compose.dev.yml up"
import re
import subprocess
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from importlib import import_module
f
... [2322 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py; sed -n 1,30p mise.toml; sed -n '/"py:format"/,+6p' mise.toml; which json2ts; npm view json-schema-to-typescript version 2>&1 | tail -3; grep -n "json-schema-to-typescript\|json2ts" frontend/package.json package.json pyproject.toml dev/code-generation/*.py 2>/dev/null
````
<details><summary>result (error), 2116 chars</summary>

````
Exit code 2
[tools]
python = "3.14.10"
node = "26"
pnpm = "12.30.0"
uv = "0.13.17"
"npm:json-schema-to-typescript" = "16.0.0"
# semgrep still imports pkg_resources and does not support every Python version uv picks.
"pipx:semgrep" = { version = "1.189.0", uvx_args = "--python 3.12 --with setuptools" }

[env]
DEFAULT_GROUP = "Home"
DEFAULT_HOUSEHOLD = "Family"
PRODUCTION = "false"
# Install from the committed lockfile; never re-resolve. Required because the
# rolling `exclude-newer` cooling window (pyproject [tool.uv]) would otherwise
# make every `uv run`/`uv sync` re-resolve and fail on in-window pins.
UV_FROZEN = "1"
API_PORT = "9000"
API_DOCS = "True"
TOKEN_TIME = "256"
SMTP_HOST = "localhost"
SMTP_PORT = "1025"
SMTP_FROM_NAME = "MealieDev"
SMTP_FROM_EMAIL = "mealie@example.com"
SMTP_AUTH_STRATEGY = "NONE"
BASE_URL = "http://localhost:3000"
# Local overrides; listed after the defaults so they take precedence
_.file = [".dev.env", ".env"]

[settings]
depends_post = ["py:format"]

[tasks."dev:services"]
description = "Start Postgres and Mailpit containers"
dir = "docker"
run = "docker compose -f docker-compose.dev.yml up"

[tasks."py:format"]
description = "Format Python code"
run = "uv run ruff format ."

[tasks."py:lint"]
description = "Lint Python code"
run = "uv run ruff check ."
depends = ["py:format", "py:lint", "py:semgrep", "py:mypy", "py:test"]

[tasks."py:coverage"]
description = "Run Python tests with coverage and open the HTML report"
run = [
  "uv run pytest",
  "uv run coverage report -m",
depends_post = ["py:format"]

[tasks."py:package"]
description = "Build the Python sdist and wheel plus pinned requirements files in dist/"
depends = ["py:package:build"]
run = '''
version=$(python -c "import tomllib; print(tomllib.load(open('pyproject.toml', 'rb'))['project']['version'])")
16.0.0
dev/code-generation/gen_ts_types.py:122:        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
dev/code-generation/gen_ts_types.py:129:        Note: the issue arrises from the JSON package json2ts, not the Python package pydantic2ts,
````
</details>

**13. Bash** 
````
cd /work/mealie; npm install --prefix /work/mealie/.codegen-tmp --cache /work/mealie/.codegen-tmp/cache json-schema-to-typescript@16.0.0 2>&1 | tail -3; PATH=$PWD/.codegen-tmp/node_modules/.bin:$PATH PRODUCTION=false uv run --frozen python dev/code-generation/main.py schema types routes 2>&1 | tail -30; uv run --frozen ruff format . 2>&1 | tail -3; git status --short
````
<details><summary>result, 4955 chars</summary>

````
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
                    INFO     Generating JSON schema from pydantic  script.py:253
                             models...                                          
                    INFO     Converting JSON schema to typescript  script.py:269
                             definitions...                                     
                    INFO     Saved typescript definitions to       script.py:279
                             /work/mealie/frontend/app/lib/api/typ              
                             es/meal-plan.ts.                                   
                    INFO     Finding pydantic models...            script.py:246
                    INFO     Generating JSON schema from pydantic  script.py:253
                             models...                                          
                    INFO     Converting JSON schema to typescript  script.py:269
                             definitions...                                     
[12/25/26 12:34:39] INFO     Saved typescript definitions to       script.py:279
                             /work/mealie/frontend/app/lib/api/typ              
                             es/openai.ts.                                      
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ pnpm lint:security && pnpm lint:js --fix /work/mealie/frontend/app/lib/api/types/recipe.ts /work/mealie/frontend/app/lib/api/types/response.ts /work/mealie/frontend/app/lib/api/types/analytics.ts /work/mealie/frontend/app/lib/api/types/admin.ts /work/mealie/frontend/app/lib/api/types/group.ts /work/mealie/frontend/app/lib/api/types/labels.ts /work/mealie/frontend/app/lib/api/types/reports.ts /work/mealie/frontend/app/lib/api/types/household.ts /work/mealie/frontend/app/lib/api/types/cookbook.ts /work/mealie/frontend/app/lib/api/types/user.ts /work/mealie/frontend/app/lib/api/types/meal-plan.ts /work/mealie/frontend/app/lib/api/types/openai.ts
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ node eslint-rules/check-security-rules.mjs
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ eslint . --fix /work/mealie/frontend/app/lib/api/types/recipe.ts /work/mealie/frontend/app/lib/api/types/response.ts /work/mealie/frontend/app/lib/api/types/analytics.ts /work/mealie/fr
... [2455 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; rm -rf .codegen-tmp; git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py; git diff frontend mealie/schema/meal_plan/__init__.py tests/utils; ls frontend/node_modules 2>/dev/null | head -3
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Code generator: `uv run --frozen python dev/code-generation/main.py` failed with a settings error because `PRODUCTION` was unset. `mise.toml` sets it. I ran it with `PRODUCTION=false`.
- (minor) Code generator: the schema step also reordered `__all__` in 8 unrelated `mealie/schema/*/__init__.py` files. I reverted those files.
- (minor) Code generator: the TypeScript step needs `json2ts` (a mise tool). I installed version 16.0.0 with npm into a temporary folder in the repository and removed it afterwards.
EOF
````
<details><summary>result, 3523 chars</summary>

````
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 29f70b2..c82d58f 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -204,6 +204,32 @@ export interface PlanSummaryRecipe {
   name: string;
   count: number;
 }
+export interface PlanSwapOut {
+  mealCount: number;
+}
+export interface PlanSwapUpdate {
+  firstDate: string;
+  secondDate: string;
+}
+export interface PlanTemplateApply {
+  startDate: string;
+  replace?: boolean;
+}
+export interface PlanTemplateApplyOut {
+  created: PlanEntryOut[];
+}
+export interface PlanTemplateCreate {
+  startDate: string;
+  endDate: string;
+  name: string;
+}
+export interface PlanTemplateOut {
+  id: string;
+  name: string;
+}
+export interface PlanTemplatesOut {
+  items: PlanTemplateOut[];
+}
 export interface RandomPlanEntryCreate {
   date: string;
   endDate?: string | null;
diff --git a/mealie/schema/meal_plan/__init__.py b/mealie/schema/meal_plan/__init__.py
index d1074cb..4e4d626 100644
--- a/mealie/schema/meal_plan/__init__.py
+++ b/mealie/schema/meal_plan/__init__.py
@@ -21,11 +21,19 @@ from .new_meal import (
     PlanShoppingOut,
     PlanSummaryOut,
     PlanSummaryRecipe,
+    PlanSwapOut,
+    PlanSwapUpdate,
     RandomPlanEntryCreate,
 )
 from .plan_rules import PlanRulesCreate, PlanRulesDay, PlanRulesOut, PlanRulesPagination, PlanRulesSave, PlanRulesType
+from .templates import PlanTemplateApply, PlanTemplateApplyOut, PlanTemplateCreate, PlanTemplateOut, PlanTemplatesOut
 
 __all__ = [
+    "PlanTemplateApply",
+    "PlanTemplateApplyOut",
+    "PlanTemplateCreate",
+    "PlanTemplateOut",
+    "PlanTemplatesOut",
     "PlanRulesCreate",
     "PlanRulesDay",
     "PlanRulesOut",
@@ -52,6 +60,8 @@ __all__ = [
     "PlanShoppingOut",
     "PlanSummaryOut",
     "PlanSummaryRecipe",
+    "PlanSwapOut",
+    "PlanSwapUpdate",
     "RandomPlanEntryCreate",
     "MealPlanICalTokenOut",
 ]
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index a5cab88..68a42f9 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -127,6 +127,10 @@ households_mealplans_shopping = "/api/households/mealplans/shopping"
 """`/api/households/mealplans/shopping`"""
 households_mealplans_summary = "/api/households/mealplans/summary"
 """`/api/households/mealplans/summary`"""
+households_mealplans_swap = "/api/households/mealplans/swap"
+"""`/api/househo
... [1023 more characters]
````
</details>

Generated files look right. Now the tests.


**15. Bash** 
````
cd /work/mealie; sed -n 1,110p tests/integration_tests/user_household_tests/test_group_mealplan_closed.py; grep -rn "def test_every_datetime_column\|alembic.*check\|compare_metadata" tests | head
````
<details><summary>result, 4566 chars</summary>

````
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.schema.recipe.recipe import RecipeDraft
from tests.utils import api_routes, login
from tests.utils.factories import random_email, random_string
from tests.utils.fixture_schemas import TestUser

CLOSED = date(2300, 5, 10)
"""The last closed day in these tests"""
OPEN = CLOSED + timedelta(days=1)


def create_recipe(user: TestUser, name: str | None = None):
    return user.repos.recipes.create(
        RecipeDraft(user_id=user.user_id, group_id=user.group_id, name=name or random_string())
    )


def create_entry(api_client: TestClient, user: TestUser, day: date, *, week: bool = False, **fields) -> dict:
    payload = {
        "date": day.isoformat(),
        "endDate": (day + timedelta(days=6)).isoformat() if week else None,
        "title": random_string(),
        **fields,
    }
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def close(api_client: TestClient, user: TestUser, until: date | None):
    payload = {"closedUntil": until.isoformat() if until else None}
    return api_client.put(api_routes.households_mealplans_closed, json=payload, headers=user.token)


def plan(api_client: TestClient, user: TestUser) -> list[dict]:
    """Everything on the household's plan, including week entries and suggestions"""
    params = {"perPage": -1, "include_week_entries": True, "include_suggestions": True}
    response = api_client.get(api_routes.households_mealplans, params=params, headers=user.token)
    assert response.status_code == 200
    fields = ("id", "date", "endDate", "position", "title", "recipeId", "suggested")
    return sorted(({key: e[key] for key in fields} for e in response.json()["items"]), key=lambda e: e["id"])


def create_member(api_client: TestClient, admin_token: dict, user: TestUser, household: str | None = None) -> TestUser:
    """A user without any permissions, by default in the household of `user`"""
    me = api_client.get(api_routes.users_self, headers=user.token).json()
    data = {
        "fullName": random_string(),
        "username": random_string(),
        "email": random_email(),
        "password": "useruser",
        "group": me["group"],
        "household": household or me["household"],
        "admin": False,
        "tokens": [],
    }
    response = api_client.post(api_routes.admin_
... [2066 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; cat > tests/integration_tests/user_household_tests/test_group_mealplan_templates.py <<'EOF'
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from tests.integration_tests.user_household_tests.test_group_mealplan_closed import (
    close,
    create_entry,
    create_member,
    create_recipe,
)
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

MONDAY = date(2300, 6, 10)
TARGET = date(2300, 8, 1)


def day(offset: int, start: date = MONDAY) -> date:
    return start + timedelta(days=offset)


@pytest.fixture()
def user(unique_user_fn_scoped: TestUser) -> TestUser:
    return unique_user_fn_scoped


def save(api_client: TestClient, user: TestUser, name: str, first: date = MONDAY, last: date = day(6)):
    payload = {"name": name, "startDate": first.isoformat(), "endDate": last.isoformat()}
    return api_client.post(api_routes.households_mealplans_templates, json=payload, headers=user.token)


def saved(api_client: TestClient, user: TestUser, first: date = MONDAY, last: date = day(6)) -> str:
    response = save(api_client, user, random_string(), first, last)
    assert response.status_code == 201, response.text
    return response.json()["id"]


def apply(api_client: TestClient, user: TestUser, template_id: str, start: date = TARGET, **fields):
    url = api_routes.households_mealplans_templates_template_id_apply(template_id)
    return api_client.post(url, json={"startDate": start.isoformat(), **fields}, headers=user.token)


def templates(api_client: TestClient, user: TestUser) -> list[dict]:
    response = api_client.get(api_routes.households_mealplans_templates, headers=user.token)
    assert response.status_code == 200, response.text
    return response.json()["items"]


def swap(api_client: TestClient, user: TestUser, first: date, second: date):
    payload = {"firstDate": first.isoformat(), "secondDate": second.isoformat()}
    return api_client.post(api_routes.households_mealplans_swap, json=payload, headers=user.token)


def entries(api_client: TestClient, user: TestUser) -> list[dict]:
    """The whole plan in its order"""
    params = {"perPage": -1, "include_week_entries": True, "include_suggestions": True}
    response = api_client.get(api_routes.households_mealplans, params=params, headers=user.token)
    assert response.status_code == 200, response.text
    return response.json()["items"]


def titles(api_client: TestClient, user: TestUser, on: date, *, week: bool = False, suggested: bool = False):
    matching = [
        e
        for e in entries(api_client, user)
        if e["date"] == on.isoformat() and (e["endDate"] is not None) == week and e["suggested"] == suggested
    ]
    return [e["title"] for e in sorted(matching, key=lambda e: e["position"])]


def test_template_keeps_the_meals(api_client: TestClient, admin_token: dict, user: TestUser):
    member = create_member(api_client
... [10493 more characters]
````
<details><summary>result, 4618 chars</summary>

````
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T12:35:40: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T12:35:40: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T12:35:40: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-25T12:35:40: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-25T12:35:40: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-25T12:3
... [2118 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
from pathlib import Path
p=Path("mealie/repos/repository_meals.py"); s=p.read_text()
s=s.replace('''    date: date
    is_week: bool
    entry_type''','''    day: date
    is_week: bool
    entry_type''')
s=s.replace("            date=new_date,\n            is_week=is_week,","            day=new_date,\n            is_week=is_week,")
s=s.replace('-> "_NewMeal":','-> _NewMeal:')
s=s.replace("*(meal.date for meal in meals)","*(meal.day for meal in meals)")
s=s.replace("key=lambda meal: (meal.date, meal.is_week)","key=lambda meal: (meal.day, meal.is_week)")
s=s.replace("key = (meal.date, meal.is_week)","key = (meal.day, meal.is_week)")
s=s.replace('''                    date=meal.date,
                    end_date=meal.date + WEEK''','''                    date=meal.day,
                    end_date=meal.day + WEEK''')
p.write_text(s)
EOF
uv run --frozen ruff check --fix . 2>&1 | tail -3; uv run --frozen ruff format . | tail -1; uv run --frozen mypy mealie 2>&1 | tail -3
uv run --frozen pytest -q -n 3 -p no:logging tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_meal_plan*migration.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/test_route_permissions.py > /work/mealie/.pt.log 2>&1; grep -E "passed|failed|^FAILED|^ERROR|^E " .pt.log | head -40
````
<details><summary>result, 515 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 1 error (1 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
797 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 499 source files
````
</details>

**18. Bash** 
````
cd /work/mealie; wc -l .pt.log; tail -30 .pt.log | cut -c1-200
````
<details><summary>result, 3639 chars</summary>

````
106 .pt.log
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T12:36:34: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T12:36:34: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T12:36:34: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-25T12:36:34: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-25T12:36:34: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 202
... [1139 more characters]
````
</details>

**19. Bash** 
````
cd /work/mealie; uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_group_mealplan*.py tests/unit_tests/test_meal_plan*migration.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/test_route_permissions.py > .pt.log 2>&1; echo EXIT $?; grep -nE "passed|failed|^FAILED|^ERROR|^E |collected|workers|INTERNAL|rror:" .pt.log | head -40
````
<details><summary>result, 30 chars</summary>

````
EXIT 0
10:301 passed in 35.76s
````
</details>

**20. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_household_tests/test_group_mealplan_templates.py"); s=p.read_text()
s=s.replace('''def test_deleted_recipe_leaves''','''def test_household_with_templates_can_be_deleted(api_client: TestClient, admin_token: dict, user: TestUser):
    payload = {"name": random_string(), "groupId": str(user.group_id)}
    response = api_client.post(api_routes.admin_households, json=payload, headers=admin_token)
    assert response.status_code == 201, response.text
    household_id = response.json()["id"]
    repos = get_repositories(user.repos.session, group_id=user.group_id, household_id=household_id)
    meal = GroupMealPlan(session=repos.session, date=MONDAY, entry_type="dinner", title="meal", text="")
    meal.position, meal.recipe_scale = 0, 1.0
    template = repos.meal_plan_templates.save(random_string(), MONDAY, MONDAY, [meal])
    repos.session.expire_all()

    url = api_routes.admin_households_item_id(household_id)
    response = api_client.delete(url, headers=admin_token)

    assert response.status_code == 200, response.text
    assert repos.meal_plan_templates.get_model(template.id) is None


def test_deleted_recipe_leaves''')
s=s.replace("from fastapi.testclient import TestClient\n\n","from fastapi.testclient import TestClient\n\nfrom mealie.db.models.household import GroupMealPlan\nfrom mealie.repos.all_repositories import get_repositories\n")
p.write_text(s)
EOF
uv run --frozen ruff check . 2>&1 | tail -2; uv run --frozen ruff format . | tail -1
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/integration_tests/recipe_tests tests/integration_tests/user_tests tests/unit_tests/repository_tests > .pt.log 2>&1; echo EXIT $?; grep -nE "[0-9]+ passed|^FAILED|^ERROR " .pt.log | head -30
````
<details><summary>result, 322 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
797 files left unchanged
EXIT 4
````
</details>

The code passes lint and type checks, and the 301 meal plan tests passed. I'm now running the wider test folders, after fixing a bad path in that command.


**21. Bash** 
````
cd /work/mealie; grep -m3 -n "ERROR: " .pt.log; ls tests/integration_tests
````
<details><summary>result, 336 chars</summary>

````
102:ERROR: file or directory not found: tests/integration_tests/recipe_tests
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
````
</details>

**22. Bash** 
````
cd /work/mealie; uv run --frozen pytest -n 3 tests/integration_tests/{user_household_tests,admin_tests,user_recipe_tests,user_tests,user_group_tests,test_openapi.py,test_repository_factory.py} tests/unit_tests > .pt.log 2>&1; echo EXIT $?; grep -nE "[0-9]+ passed|^FAILED|^ERROR " .pt.log | head -30
````
<details><summary>result, 3232 chars</summary>

````
EXIT 1
17203:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient0]
17204:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient1]
17205:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient2]
17206:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient3]
17207:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient4]
17208:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient5]
17209:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
17210:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
17211:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
17212:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
17213:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopped]
17214:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
17215:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1 tablespoon and 2 teaspoons]
17216:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
17217:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tablespoon vegetable oil (30 ml)]
17218:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fresh basil or 2 tablespoons dried basil-1 cup fresh basil or 2 tablespoons dried basil]
17219:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.p
... [732 more characters]
````
</details>

**23. Bash** 
````
cd /work/mealie; grep -nE "^E " .pt.log | sed 's/^[0-9]*://' | sort | uniq -c | sort -rn | head -8; git stash -u -q && uv run --frozen pytest -n 3 tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py > .pt2.log 2>&1; git stash pop -q; grep -E "[0-9]+ (passed|failed) " .pt2.log | tail -1; rm -f .pt.log .pt2.log; git status --short
````
<details><summary>result, 1499 chars</summary>

````
    160 E       
     80 E       **********************************************************************
     40 E       LookupError: 
     40 E         Searched in:
     40 E         Resource 'averaged_perceptron_tagger_eng' not found.
     40 E         Please use the NLTK Downloader to obtain the resource:
     40 E         For more information see: https://www.nltk.org/data.html
     40 E         Attempted to load 'taggers/averaged_perceptron_tagger_eng/averaged_perceptron_tagger_eng.classes.json'
20 failed, 1 passed in 16.35s
 M docs/docs/documentation/getting-started/features.md
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/core/exceptions.py
 M mealie/db/models/group/group.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/db/models/recipe/recipe.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/repos/repository_meals.py
 M mealie/repos/repository_recipes.py
 M mealie/routes/households/controller_mealplan.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/meal_plan/new_meal.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-25-22.00.00_a9d4c7e2b315_add_meal_plan_templates.py
?? mealie/db/models/household/mealplan_template.py
?? mealie/repos/repository_meal_plan_templates.py
?? mealie/schema/meal_plan/templates.py
?? tests/integration_tests/user_household_tests/test_group_mealplan_templates.py
?? tests/unit_tests/test_meal_plan_templates_migration.py
````
</details>

**24. Bash** 
````
cd /work/mealie; cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Tests: 20 tests in `test_nlp_parser.py` fail because the NLTK resource `averaged_perceptron_tagger_eng` is not installed. They also fail without my change (stashed run: 20 failed, 1 passed). I left them.
EOF
git add -A && git commit -q -F - <<'EOF'
feat: add meal plan templates and swap two days

Add templates under `/api/households/mealplans/templates`. A household
saves a range of the plan under a unique name. A user lists, deletes, and
applies templates.

- A template is a copy of the planned meals. It does not include
  suggestions.
- An apply adds the meals after the meals that exist. With `replace`, it
  first moves all entries on the spanned days to the bin.
- A user without the permission to manage the household cannot replace the
  meals of other users. Closed days apply.
- A template meal of a deleted recipe keeps the recipe name as the title.

Add `POST /api/households/mealplans/swap`. It exchanges all day entries of
two days, suggestions included. Week meals do not move. Closed days and the
rule for the meals of other users apply.
EOF
git status --short; git log --stat -1 | tail -5
````
<details><summary>result, 317 chars</summary>

````
 mealie/schema/meal_plan/templates.py               |  44 ++++
 .../test_group_mealplan_templates.py               | 288 +++++++++++++++++++++
 .../test_meal_plan_templates_migration.py          |  26 ++
 tests/utils/api_routes/__init__.py                 |  14 +
 21 files changed, 959 insertions(+), 77 deletions(-)
````
</details>

I built templates and day swapping under `/api/households/mealplans`, and committed everything as one commit.

**What you can do now**
- Save a stretch of up to 31 days with `POST /templates`, list templates with `GET /templates`, and remove one with `DELETE /templates/{id}`.
- Put a template into the plan with `POST /templates/{id}/apply`, with or without `replace`.
- Exchange two days with `POST /swap`.

I also added the database migration, regenerated the types and test routes, and added a short paragraph to the feature docs.

**What I decided for you**
- **Existing permissions still apply.** Everybody can save, list, delete and apply templates. Someone without household management rights gets 403 if `replace` or a swap would remove or move another person's meals.
- **Closed days** block applying and swapping with 409.
- **Replace** sends removed meals to the bin, so they can be restored. It includes suggestions, and whole-week meals that start within the template's days.
- **Suggestions** are not saved in templates.
- **Deleted recipes:** the template meal stays and keeps the recipe name as its title, as meals in the plan already do.
- **Names** are trimmed of surrounding spaces and are case-sensitive, so "Week" and "week" are two templates.
- **Empty stretches** can be saved. Applying such a template with `replace` clears those days.
- **Responses:** deleting returns the removed template, and swapping returns `mealCount`, the number of meals moved.
- **Notifications:** applying a template sends one "entries copied" notification. Swapping sends none, like reordering.

**Checks**
- `ruff check`, `ruff format` and `mypy mealie` pass.
- Meal plan, backup, migration and route permission tests: 301 passed before I added one more test, for deleting a household that has templates.
- Household, admin, user, group, recipe and unit tests, including that new one: 3670 passed, 17 skipped, 20 failed. The failures are all in the ingredient parser, which is missing a language data file here; the same 20 fail without my change.
- The code generator ran the frontend lint on the generated types without reporting errors. I didn't run the frontend tests.
- I didn't test against PostgreSQL, so try the migration there before release.

The work log is in `/work/handoff/worklog.md`.
