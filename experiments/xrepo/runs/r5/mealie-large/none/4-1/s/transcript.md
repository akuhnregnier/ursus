# 4-1 / s


**1. Bash** 
````
git status && git log --oneline | head -5 && ls mealie/routes mealie/routes/unit_and_foods mealie/repos mealie/services /work/handoff; cat CONTRIBUTING.md | sed -n 1,200p
````
<details><summary>result, 6464 chars</summary>

````
On branch main
nothing to commit, working tree clean
3665718 Initial commit
/work/handoff:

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

mealie/routes:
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

mealie/routes/unit_and_foods:
__init__.py
foods.py
units.py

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
... [3964 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/unit_and_foods/foods.py; cat mealie/db/models/recipe/ingredient.py; grep -rnE "food_id|ingredient_foods\.id|IngredientFoodModel|households_to_ingredient_foods|foods_on_hand|ingredient_food" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (59.3KB). Full output saved to: /root/.claude/projects/-work-mealie/93f6bdb2-1c46-4c07-b547-ea6cd1598e53/tool-results/btx2xbha3.txt

Preview (start and end):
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
[… 57.4KB omitted …]
mealie/services/parser_services/_base.py:6:from mealie.db.models.recipe.ingredient import IngredientFoodModel, IngredientUnitModel
mealie/services/parser_services/_base.py:42:            foods_repo = self.repos.ingredient_foods
mealie/services/parser_services/_base.py:65:                    foods_by_alias[IngredientFoodModel.normalize(food.name)] = food
mealie/services/parser_services/_base.py:67:                    foods_by_alias[IngredientFoodModel.normalize(food.plural_name)] = food
mealie/services/parser_services/_base.py:71:                        foods_by_alias[IngredientFoodModel.normalize(alias.name)] = food
mealie/services/parser_services/_base.py:110:        match_value = IngredientFoodModel.normalize(food_name)
mealie/services/parser_services/_base.py:184:                food_match = self.data_matcher.foods_by_alias.get(IngredientFoodModel.normalize(whole_food_name))
mealie/services/parser_services/ingredient_parser.py:196:                    substitutions.append(RecipeIngredientSubstitution(substitute_food_id=food_match.id))
mealie/services/parser_services/openai/parser.py:104:        ingredient_food = self.data_matcher.find_food_match(food) if food else None
mealie/services/parser_services/openai/parser.py:115:            elif not ingredient_food or food_match.id != ingredient_food.id:
mealie/services/parser_services/openai/parser.py:117:                substitutions.append(RecipeIngredientSubstitution(substitute_food_id=food_match.id))
</persisted-output>
````
</details>

**3. Bash** 
````
cat mealie/routes/unit_and_foods/foods.py; cat mealie/db/models/recipe/ingredient.py
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (33.3KB). Full output saved to: /root/.claude/projects/-work-mealie/93f6bdb2-1c46-4c07-b547-ea6cd1598e53/tool-results/byxn2hby1.txt

Preview (start and end):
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
[… 31.4KB omitted …]
    else:
        target.name_normalized = None


@event.listens_for(IngredientFoodModel.plural_name, "set")
def receive_food_plural_name(target: IngredientFoodModel, value: str | None, oldvalue, initiator):
    if value is not None:
        target.plural_name_normalized = IngredientFoodModel.normalize(value)
    else:
        target.plural_name_normalized = None


@event.listens_for(IngredientUnitAliasModel.name, "set")
def receive_unit_alias_name(target: IngredientUnitAliasModel, value: str, oldvalue, initiator):
    target.name_normalized = IngredientUnitAliasModel.normalize(value)


@event.listens_for(IngredientFoodAliasModel.name, "set")
def receive_food_alias_name(target: IngredientFoodAliasModel, value: str, oldvalue, initiator):
    target.name_normalized = IngredientFoodAliasModel.normalize(value)


@event.listens_for(RecipeIngredientModel.note, "set")
def receive_ingredient_note(target: RecipeIngredientModel, value: str | None, oldvalue, initiator):
    if value is not None:
        target.note_normalized = RecipeIngredientModel.normalize(value)
    else:
        target.note_normalized = None


@event.listens_for(RecipeIngredientModel.original_text, "set")
def receive_ingredient_original_text(target: RecipeIngredientModel, value: str | None, oldvalue, initiator):
    if value is not None:
        target.original_text_normalized = RecipeIngredientModel.normalize(value)
    else:
        target.original_text_normalized = None
</persisted-output>
````
</details>

**4. Bash** 
````
grep -rnE "ForeignKey\(\"ingredient_foods|IngredientFoodModel|households_to_ingredient_foods|foods_on_hand|ingredient_foods_on_hand|households_with_ingredient_food" mealie --include=*.py | grep -v "alembic\|parser_services"; grep -rnE "food_id|foodId|\"food\"|\.food\b" mealie --include=*.py | grep -v "alembic\|parser_services\|schema/openai"
````
<details><summary>result, 27064 chars</summary>

````
mealie/schema/recipe/recipe_ingredient.py:14:from mealie.db.models.recipe import IngredientFoodModel, IngredientFoodSubstitutionModel, IngredientUnitModel
mealie/schema/recipe/recipe_ingredient.py:202:    households_with_ingredient_food: list[str] = []
mealie/schema/recipe/recipe_ingredient.py:240:            selectinload(IngredientFoodModel.households_with_ingredient_food),
mealie/schema/recipe/recipe_ingredient.py:241:            selectinload(IngredientFoodModel.aliases),
mealie/schema/recipe/recipe_ingredient.py:242:            joinedload(IngredientFoodModel.extras),
mealie/schema/recipe/recipe_ingredient.py:243:            joinedload(IngredientFoodModel.label),
mealie/schema/recipe/recipe_ingredient.py:244:            selectinload(IngredientFoodModel.substitutions).joinedload(IngredientFoodSubstitutionModel.substitute_food),
mealie/schema/recipe/recipe_ingredient.py:247:    @field_validator("households_with_ingredient_food", mode="before")
mealie/schema/recipe/recipe_suggestion.py:15:    include_foods_on_hand: bool = True
mealie/db/models/recipe/ingredient.py:21:households_to_ingredient_foods = sa.Table(
mealie/db/models/recipe/ingredient.py:22:    "households_to_ingredient_foods",
mealie/db/models/recipe/ingredient.py:25:    sa.Column("food_id", GUID, sa.ForeignKey("ingredient_foods.id"), index=True),
mealie/db/models/recipe/ingredient.py:56:                sa.select(IngredientFoodModel.id).filter(
mealie/db/models/recipe/ingredient.py:57:                    IngredientFoodModel.group_id == group_id,
mealie/db/models/recipe/ingredient.py:58:                    IngredientFoodModel.id.in_(requested_food_ids),
mealie/db/models/recipe/ingredient.py:211:class IngredientFoodModel(SqlAlchemyBase, BaseMixins):
mealie/db/models/recipe/ingredient.py:218:    households_with_ingredient_food: Mapped[list[Household]] = orm.relationship(
mealie/db/models/recipe/ingredient.py:219:        "Household", secondary=households_to_ingredient_foods, back_populates="ingredient_foods_on_hand"
mealie/db/models/recipe/ingredient.py:268:            "households_with_ingredient_food",
mealie/db/models/recipe/ingredient.py:320:        households_with_ingredient_food: list[str] | None = None,
mealie/db/models/recipe/ingredient.py:331:        if not households_with_ingredient_food:
mealie/db/models/recipe/ingredient.py:332:            self.households_with_ingredient_food = []
mealie/db/models/recipe/ingredient.py:334:            self.households_with_ingredient_food = (
mealie/db/models
... [24564 more characters]
````
</details>

**5. Bash** 
````
cat mealie/repos/repository_foods.py; cat mealie/routes/unit_and_foods/foods.py
````
<details><summary>result, 10511 chars</summary>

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
... [8011 more characters]
````
</details>

**6. Bash** 
````
sed -n 418,700p mealie/db/models/recipe/ingredient.py; sed -n 210,345p mealie/db/models/recipe/ingredient.py; sed -n 35,70p mealie/db/models/recipe/api_extras.py
````
<details><summary>result, 19093 chars</summary>

````
                        },
                    ),
                ]
            )

        self.__table_args__ = tableargs


class IngredientFoodAliasModel(SqlAlchemyBase, BaseMixins):
    __tablename__ = "ingredient_foods_aliases"
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)

    food_id: FilterableColumn[GUID] = mapped_column(
        GUID, ForeignKey("ingredient_foods.id"), primary_key=True, index=True
    )
    food: Mapped[IngredientFoodModel] = orm.relationship("IngredientFoodModel", back_populates="aliases")

    name: FilterableColumn[str] = mapped_column(String)

    # Automatically updated by sqlalchemy event, do not write to this manually
    name_normalized: FilterableColumn[str | None] = mapped_column(sa.String, index=True)

    @auto_init()
    def __init__(self, session: Session, name: str, **_) -> None:
        self.name_normalized = self.normalize(name)
        tableargs = [
            sa.Index(
                "ix_ingredient_foods_aliases_name_normalized",
                "name_normalized",
                unique=False,
            ),
        ]

        if session.get_bind().name == "postgresql":
            tableargs.extend(
                [
                    sa.Index(
                        "ix_ingredient_foods_aliases_name_normalized_gin",
                        "name_normalized",
                        unique=False,
                        postgresql_using="gin",
                        postgresql_ops={
                            "name_normalized": "gin_trgm_ops",
                        },
                    ),
                ]
            )

        self.__table_args__ = tableargs


class IngredientFoodSubstitutionModel(SqlAlchemyBase, BaseMixins):
    """
    A directed "this food may be replaced by that one" substitution.

    Both the substitute food and the note are optional, but at least one must be
    present: a substitution can be another food ("chicken broth"), a free-text
    workaround ("water and a bouillon cube"), or a food with a caveat attached.
    """

    __tablename__ = "ingredient_foods_substitutions"
    __table_args__ = (
        sa.UniqueConstraint("food_id", "substitute_food_id", name="ingredient_foods_substitutions_food_ids_key"),
        sa.CheckConstraint("food_id != substitute_food_id", name="ingredient_foods_substitutions_no_self_substitution"),
        sa.CheckConstraint(
            "substitute_food_id IS NOT NULL OR note IS NOT NULL",
        
... [16593 more characters]
````
</details>

**7. Bash** 
````
grep -rn "get_empty\|clean_up\|clean-up\|cleanup\|Cleanup\|can_organize\|Perm\." mealie --include=*.py | grep -v alembic; cat mealie/routes/_base/permissions.py; grep -rn "queryFilter\|query_filter_string\|QueryFilter" mealie/db/models mealie/schema/household mealie/schema/cookbook mealie/schema/meal_plan | head -30; ls tests/integration_tests tests/integration_tests/*food* tests/integration_tests/*/*food* tests/unit_tests/repository_tests; grep -rn "def publish_event" -A3 mealie/routes/_base/base_controllers.py
````
<details><summary>result, 19040 chars</summary>

````
mealie/routes/organizers/controller_tags.py:42:    def get_empty_tags(self):
mealie/routes/organizers/controller_tags.py:44:        return self.repo.get_empty()
mealie/routes/organizers/controller_tags.py:46:    @router.post("/merge", response_model=TagOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tags.py:67:    @router.post("", response_model=TagOut, status_code=201, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tags.py:88:    @router.put("/{item_id}", response_model=TagWithRecipes, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tags.py:109:    @router.delete("/{item_id}", dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tools.py:39:    @router.post("", response_model=ToolOut, status_code=201, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tools.py:47:        return self.repo.get_empty()
mealie/routes/organizers/controller_tools.py:49:    @router.post("/merge", response_model=ToolOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tools.py:66:    @router.put("/{item_id}", response_model=ToolOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tools.py:71:    @router.delete("/{item_id}", response_model=ToolOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_categories.py:50:    @router.post("", response_model=CategoryOut, status_code=201, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_categories.py:73:        return self.repos.categories.get_empty()
mealie/routes/organizers/controller_categories.py:75:    @router.post("/merge", response_model=CategoryOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_categories.py:92:    @router.put("/{item_id}", response_model=CategoryOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_categories.py:113:    @router.delete("/{item_id}", dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/households/controller_mealplan_ical.py:40:    @router.post("", response_model=MealPlanICalTokenOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
mealie/routes/households/controller_mealplan_ical.py:45:    @router.delete("", response_model=MealPlanICalTokenOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
mealie/routes/households/controller_group_recipe_acti
... [16540 more characters]
````
</details>

**8. Bash** 
````
grep -n "def delete\b\|def delete_many\|def delete(" -A30 mealie/repos/repository_generic.py; sed -n 1,90p tests/unit_tests/repository_tests/test_food_repository.py; cat tests/integration_tests/test_route_permissions.py | head -60; grep -n "class IngredientFood\|class IngredientMerge\|class IngredientFoodMerge" -A8 mealie/schema/recipe/recipe_ingredient.py; grep -n "food" tests/utils/api_routes/__init__.py; grep -n "def unique_user\b\|def user_tuple\|def h2_user\b" -r tests/fixtures; grep -n "foreign_keys" -ri mealie/db/db_setup.py; grep -n -A12 "dev:generate\"\]\|tasks.\"dev:generate\"\|dev:generate" mise.toml
````
<details><summary>result, 11401 chars</summary>

````
269:    def delete(self, value, match_key: str | None = None) -> Schema:
270-        match_key = match_key or self.primary_key
271-
272-        result = self._query_one(value, match_key)
273-        result_as_model = self.schema.model_validate(result)
274-
275-        try:
276-            self.session.delete(result)
277-            self.session.commit()
278-        except Exception as e:
279-            self.session.rollback()
280-            raise e
281-
282-        return result_as_model
283-
284:    def delete_many(self, values: Iterable) -> list[Schema]:
285-        query = self._query().filter(self.model.id.in_(values)).filter_by(**self._filter_builder())
286-        results = self.session.execute(query).unique().scalars().all()
287-        results_as_model = [self.schema.model_validate(result) for result in results]
288-
289-        try:
290-            # we create a delete statement for each row
291-            # we don't delete the whole query in one statement because postgres doesn't cascade correctly
292-            for result in results:
293-                self.session.delete(result)
294-
295-            self.session.commit()
296-        except Exception as e:
297-            self.session.rollback()
298-            raise e
299-
300-        return results_as_model
301-
302-    def delete_all(self) -> None:
303-        delete(self.model)
304-        self.session.commit()
305-
306-    def count_all(self, match_key=None, match_value=None) -> int:
307-        q = select(func.count(self.model.id))
308-        if None not in [match_key, match_value]:
309-            q = q.where(getattr(self.model, match_key) == match_value)
310-        return self.session.scalar(q)
311-
312-    def _count_attribute(
313-        self,
314-        attribute_name: str,
from uuid import UUID

import sqlalchemy as sa

from mealie.db.models.recipe.ingredient import IngredientFoodSubstitutionModel
from mealie.schema.household.group_shopping_list import ShoppingListItemCreate, ShoppingListSave
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodAliasCreate,
    IngredientFoodOut,
    IngredientFoodSave,
    IngredientFoodSubstitutionCreate,
    RecipeIngredient,
    RecipeIngredientSubstitution,
)
from mealie.schema.response.pagination import PaginationQuery
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def test_food_merger(unique_user: TestUs
... [8901 more characters]
````
</details>

**9. Bash** 
````
python3 - <<'EOF'
import re
def sub(p, old, new):
    s = open(p).read(); assert s.count(old) == 1, (p, old); open(p,'w').write(s.replace(old, new))
p='mealie/repos/repository_foods.py'
sub(p, "from sqlalchemy import func, select, update", "from sqlalchemy import func, or_, select, update")
sub(p, "    IngredientFoodModel,\n    RecipeIngredientModel,", "    IngredientFoodModel,\n    IngredientFoodSubstitutionModel,\n    RecipeIngredientModel,")
sub(p, "    RecipeIngredientSubstitutionModel,\n)\n", "    RecipeIngredientSubstitutionModel,\n    households_to_ingredient_foods,\n)\n")
sub(p, '''    def _merge_substitutions(''', '''    def _get_not_in_use(self) -> Sequence[IngredientFoodModel]:
        """
        Returns the foods of the group that are not in use.

        A food is in use if a recipe, a recipe substitution, a shopping list item, or the on-hand list of a
        household refers to it. A substitute for a food in use is also in use.
        """

        group_filter = self._filter_builder()
        used_in_shopping_lists = (
            select(ShoppingListItem.id)
            .where(ShoppingListItem.food_id == IngredientFoodModel.id)
            .correlate(IngredientFoodModel)
            .exists()
        )
        on_hand = (
            select(households_to_ingredient_foods.c.food_id)
            .where(households_to_ingredient_foods.c.food_id == IngredientFoodModel.id)
            .correlate(IngredientFoodModel)
            .exists()
        )
        in_use = (
            select(IngredientFoodModel.id)
            .filter_by(**group_filter)
            .filter(
                or_(
                    IngredientFoodModel.ingredients.any(),
                    IngredientFoodModel.recipe_substitution_references.any(),
                    used_in_shopping_lists,
                    on_hand,
                )
            )
            .cte(recursive=True)
        )
        # UNION removes duplicate rows, so substitutions that form a cycle do not recurse forever
        in_use = in_use.union(
            select(IngredientFoodSubstitutionModel.substitute_food_id)
            .join(in_use, IngredientFoodSubstitutionModel.food_id == in_use.c.id)
            .where(IngredientFoodSubstitutionModel.substitute_food_id.is_not(None))
        )

        stmt = (
            select(IngredientFoodModel)
            .filter_by(**group_filter)
            .filter(IngredientFoodModel.id.not_in(select(in_use.c.id)))
        )
        return self.session.execute(stmt).scalars().all()

    def clean_up(self) -> list[str]:
        """Deletes the foods of the group that are not in use, and returns their names in alphabetical order."""

        foods = self._get_not_in_use()
        names = sorted((food.name or "" for food in foods), key=lambda name: (IngredientFoodModel.normalize(name), name))

        try:
            # delete row by row, so that the ORM cascades to aliases, substitutions, and extras
            for food in foods:
                self.s
... [1196 more characters]
````
<details><summary>result, 2497 chars</summary>

````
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
 mealie/repos/repository_foods.py                  | 71 ++++++++++++++++++++-
 mealie/routes/unit_and_foods/foods.py             |  6 ++
 mealie/schema/_mealie/__init__.py                 |  8 +--
 mealie/schema/admin/__init__.py                   | 16 ++---
 mealie/schema/group/__init__.py                   | 12 ++--
 mealie/schema/household/__init__.py               | 50 +++++++--------
 mealie/schema/openai/__init__.py                  |  4 +-
 mealie/schema/recipe/__init__.py                  | 78 ++++++++++++-----------
 mealie/schema/recipe/recipe_ingredient.py         |  4 ++
 mealie/schema/response/__init__.py                | 16 ++---
 mealie/schema/user/__init__.py                    | 14 ++--
 tests/integration_tests/test_route_permissions.py |  1 +
 12 files changed, 181 insertions(+), 99 deletions(-)
````
</details>

I'm now tidying the code generator's output. Its TypeScript step failed because the frontend dependencies aren't installed, so I'll run the remaining steps separately.


**10. Bash** 
````
cat dev/code-generation/main.py; sed -n 180,265p dev/code-generation/gen_ts_types.py; ls frontend/app/lib/api/types; grep -n "IngredientFoodMerge" -B3 -A8 frontend/app/lib/api/types/recipe.ts; uv run --frozen ruff format mealie; uv run --frozen ruff check mealie --fix; git diff --stat
````
<details><summary>result, 6819 chars</summary>

````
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
        with open(file) as f:
            for i, line in enumerate(f.readlines()):
                if i in lines_to_skip:
                    continue

                if type_name := extract_property_type_name(line):
                    if type_name in replacement_map:
                        line = line.replace(type_name, replacement
... [4319 more characters]
````
</details>

**11. Bash** 
````
git diff mealie/schema/recipe/__init__.py mealie/schema/user/__init__.py | head -60; uv run --frozen python dev/code-generation/main.py routes data-paths 2>&1 | tail; uv run --frozen ruff format mealie tests; git status --short
````
<details><summary>result, 3124 chars</summary>

````
diff --git a/mealie/schema/recipe/__init__.py b/mealie/schema/recipe/__init__.py
index 7c62bb0..473e2fc 100644
--- a/mealie/schema/recipe/__init__.py
+++ b/mealie/schema/recipe/__init__.py
@@ -33,6 +33,7 @@ from .recipe_ingredient import (
     IngredientConfidence,
     IngredientFoodAlias,
     IngredientFoodAliasCreate,
+    IngredientFoodCleanUpOut,
     IngredientFoodCreate,
     IngredientFoodMerge,
     IngredientFoodOut,
@@ -110,7 +111,6 @@ from .recipe_tool import ToolWithRecipes
 from .request_helpers import RecipeDuplicate, UpdateImageResponse
 
 __all__ = [
-    "ToolWithRecipes",
     "RecipeTimelineEventCreate",
     "RecipeTimelineEventIn",
     "RecipeTimelineEventOut",
@@ -118,38 +118,19 @@ __all__ = [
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
w
... [624 more characters]
````
</details>

The generator only reordered the other schema export files, so I'll discard that churn. The route helper step needs the environment variable that `mise` would normally set.


**12. Bash** 
````
git checkout -q -- mealie/schema/{_mealie,admin,group,household,openai,response,user}/__init__.py; grep -n -A8 "^\[env\]" mise.toml; PRODUCTION=false TESTING=true uv run --frozen python dev/code-generation/main.py routes data-paths 2>&1 | tail -8; git status --short; git diff tests/utils
````
<details><summary>result, 1702 chars</summary>

````
10:[env]
11-DEFAULT_GROUP = "Home"
12-DEFAULT_HOUSEHOLD = "Family"
13-PRODUCTION = "false"
14-# Install from the committed lockfile; never re-resolve. Required because the
15-# rolling `exclude-newer` cooling window (pyproject [tool.uv]) would otherwise
16-# make every `uv run`/`uv sync` re-resolve and fail on in-window pins.
17-UV_FROZEN = "1"
18-API_PORT = "9000"
                    /work/mealie/.env.                                          
[INFO|main|L54] 2026-12-25T19:55:01: Generating pytest routes...
[WARNING|settings|L110] 2026-12-25T19:55:01: Secrets directory '/run/secrets' does not exist
[INFO|main|L54] 2026-12-25T19:55:07: Generating test data paths...
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
 M mealie/repos/repository_foods.py
 M mealie/routes/unit_and_foods/foods.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe_ingredient.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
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
````
</details>

Next, the tests.


**13. Bash** 
````
cat > tests/integration_tests/user_recipe_tests/test_recipe_foods_clean_up.py <<'EOF'
from uuid import UUID

import sqlalchemy as sa
from fastapi.testclient import TestClient

from mealie.db.models.recipe.ingredient import IngredientFoodAliasModel, IngredientFoodSubstitutionModel
from mealie.schema.household.group_shopping_list import ShoppingListItemCreate, ShoppingListSave
from mealie.schema.recipe.recipe import Recipe
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodAliasCreate,
    IngredientFoodOut,
    IngredientFoodSave,
    IngredientFoodSubstitutionCreate,
    RecipeIngredient,
    RecipeIngredientSubstitution,
)
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_food(user: TestUser, name: str | None = None, **kwargs) -> IngredientFoodOut:
    data = IngredientFoodSave(name=name or random_string(), group_id=user.group_id, **kwargs)
    return user.repos.ingredient_foods.create(data)


def substitute(food: IngredientFoodOut) -> IngredientFoodSubstitutionCreate:
    return IngredientFoodSubstitutionCreate(substitute_food_id=food.id)


def create_recipe(user: TestUser, *ingredients: RecipeIngredient) -> None:
    user.repos.recipes.create(
        Recipe(
            name=random_string(),
            user_id=user.user_id,
            group_id=UUID(user.group_id),
            recipe_ingredient=list(ingredients),
        )
    )


def clean_up(api_client: TestClient, user: TestUser) -> list[str]:
    response = api_client.post(api_routes.foods_clean_up, headers=user.token)
    assert response.status_code == 200
    return response.json()["removed"]


def exists(user: TestUser, food: IngredientFoodOut) -> bool:
    return user.repos.ingredient_foods.get_one(food.id) is not None


def test_clean_up_removes_unused_foods_in_alphabetical_order(api_client: TestClient, unique_user: TestUser):
    clean_up(api_client, unique_user)
    foods = [create_food(unique_user, name) for name in ["zucchini", "Éclair", "apple", "Fig"]]

    assert clean_up(api_client, unique_user) == ["apple", "Éclair", "Fig", "zucchini"]
    assert not any(exists(unique_user, food) for food in foods)
    assert clean_up(api_client, unique_user) == []


def test_clean_up_keeps_foods_in_use(api_client: TestClient, unique_user: TestUser):
    clean_up(api_client, unique_user)
    database = unique_user.repos

    in_recipe = create_food(unique_user)
    in_recipe_substitution = create_food(unique_user)
    in_shopping_list = create_food(unique_user)
    household = database.households.get_one(unique_user.household_id)
    assert household
    on_hand = create_food(unique_user, households_with_ingredient_food=[household.slug])

    create_recipe(
        unique_user,
        RecipeIngredient(
            food=in_recipe,
            substitutions=[RecipeIngredientSubstitution(substitute_food_id=in_recipe_substitution.id)],
        ),
    )
    shopping_list = database
... [4060 more characters]
````
<details><summary>result, 3378 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
223 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T19:55:31: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T19:55:31: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-25T19:55:31: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-25T19:55:31: Running upgrade 071e03b4f851 -> 127804c19431, drop rec
... [878 more characters]
````
</details>

**14. Bash** 
````
timeout 590 uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_foods_clean_up.py tests/integration_tests/user_recipe_tests/test_recipe_foods.py tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py tests/unit_tests/repository_tests/test_food_repository.py tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^E " /tmp/t.log | tail -30
timeout 590 uv run --frozen mypy mealie 2>&1 | tail -5; git status --short
````
<details><summary>result, 632 chars</summary>

````
1
E   ImportError: cannot import name 'Recipe' from 'mealie.schema.recipe.recipe' (/work/mealie/mealie/schema/recipe/recipe.py)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 490 source files
 M mealie/repos/repository_foods.py
 M mealie/routes/unit_and_foods/foods.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe_ingredient.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? tests/integration_tests/user_recipe_tests/test_recipe_foods_clean_up.py
````
</details>

**15. Bash** 
````
f=tests/integration_tests/user_recipe_tests/test_recipe_foods_clean_up.py; sed -i 's/import Recipe$/import RecipeDraft/; s/        Recipe($/        RecipeDraft(/' $f; uv run --frozen ruff format $f; uv run --frozen ruff check $f
timeout 590 uv run --frozen pytest -n 3 -q -p no:logging $f tests/integration_tests/user_recipe_tests/test_recipe_foods.py tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py tests/unit_tests/repository_tests/test_food_repository.py tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^E " /tmp/t.log | tail -30
````
<details><summary>result, 314 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
0
````
</details>

**16. Bash** 
````
tail -8 /tmp/t.log; mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log: food clean-up

- **Codegen, TypeScript types (minor).** I ran `uv run --frozen python dev/code-generation/main.py`. It stopped at `pnpm lint --fix` with exit code 1, because the frontend dependencies are not installed. I wanted a new `IngredientFoodCleanUpOut` type in `frontend/app/lib/api/types/recipe.ts`. The types files did not change and I did not edit them by hand. Run `mise run dev:generate` on a machine with frontend dependencies.
- **Codegen, schema exports (minor).** The same run reordered `__all__` in eight `mealie/schema/*/__init__.py` files. Seven of them had only that noise, so I reverted them. I kept `recipe/__init__.py`, which has the new export and also some reorder lines.
- **Codegen, route helpers (minor).** `main.py routes data-paths` failed with `PRODUCTION Field required` outside `mise`. I set `PRODUCTION=false TESTING=true`, as `mise.toml` does for `PRODUCTION`.
- **Meaning of "in use" (guess, major for behaviour).** The request does not define it. I counted recipe ingredients, recipe substitutions, shopping list items, household on-hand lists, and substitutes of foods in use (transitively). I did not count aliases, labels, extras, the food's own substitution list, or cookbook and meal plan filters.
EOF
cd /work/mealie && git add -A && git commit -qm "feat: add endpoint to clean up unused foods

POST /api/foods/clean-up deletes the foods of the group that are not in use.
The response gives the names of the removed foods in alphabetical order.
The route needs the same permission as the deletion of one food.

A food is in use if one of these refers to it:
- a recipe ingredient or a recipe substitution
- a shopping list item
- the on-hand list of a household
- the substitution list of a food that is in use
````
<details><summary>result, 1374 chars</summary>

````
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-25T19:57:05: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-25T19:57:05: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-25T19:57:05: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-25T19:57:05: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-25T19:57:05: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2026-12-25T19:57:05: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T19:57:05: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T19:57:05: Generating Default User
 mealie/repos/repository_foods.py                   |  71 ++++++++-
 mealie/routes/unit_and_foods/foods.py              |   6 +
 mealie/schema/recipe/__init__.py                   |  78 +++++-----
 mealie/schema/recipe/recipe_ingredient.py          |   4 +
 tests/integration_tests/test_route_permissions.py  |   1 +
 .../test_recipe_foods_clean_up.py                  | 170 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   2 +
 7 files changed, 293 insertions(+), 39 deletions(-)
````
</details>

**17. Bash** 
````
timeout 590 uv run --frozen pytest -n 3 -p no:logging --junitxml=/tmp/j.xml tests/integration_tests/user_recipe_tests/test_recipe_foods_clean_up.py tests/integration_tests/user_recipe_tests/test_recipe_foods.py tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py tests/unit_tests/repository_tests/test_food_repository.py tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py >/dev/null 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/j.xml; git status --short
````
<details><summary>result, 148 chars</summary>

````
0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="164" time="12.998" timestamp="2026-12-25T19:57:41.735373+00:00" hostname="vm">
````
</details>

I added `POST /api/foods/clean-up`. It deletes the group's unused foods and returns their names in `removed`, in alphabetical order (ignoring case and accents). It needs the same organize permission as deleting one food. It's committed as one commit.

**What I decided for you**

A food counts as **in use**, and is kept, if any of these refer to it in any household of the group:
- a recipe ingredient, or a substitution on a recipe line
- a shopping list item
- a household's on-hand list
- the substitution list of a food that is itself kept (this follows chains)

These **don't** count:
- **The food's own details:** its aliases, label, extra fields and its own substitution list are deleted with it.
- **Links between unused foods:** foods that only substitute for each other are removed.
- **Saved filters:** a cookbook or meal plan filter that names a food doesn't keep it. For filters that pick foods by ID, no recipe results change.

**Before you run it**
- **No preview or undo:** it also removes unused foods that someone added by hand or loaded from the built-in food list.
- **The existing list differs:** `GET /api/foods/empty` still only checks recipe ingredients and shopping lists. It can list foods that clean-up keeps, such as on-hand ones. I left it unchanged.

**Checks**

| Check | Result |
|---|---|
| Tests (new clean-up tests, food, merge, route permission and OpenAPI tests), SQLite | 164 passed |
| `ruff format` and `ruff check` | clean |
| `mypy mealie` | no issues |

I didn't run the full test suite or test against PostgreSQL.

**Left to do:** the frontend TypeScript types weren't regenerated, because the frontend dependencies aren't installed here. Run `mise run dev:generate` on a machine that has them. The work log is in `/work/handoff/worklog.md`.
