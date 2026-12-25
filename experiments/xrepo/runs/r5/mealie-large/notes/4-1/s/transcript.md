# 4-1 / s


**1. Bash** 
````
git log --oneline | head -5 && git status --short && ls docs/product /work/handoff && cat docs/product/README.md && ls mealie/routes/unit_and_foods && cat mealie/routes/unit_and_foods/foods.py
````
<details><summary>result, 4894 chars</summary>

````
fa1db63 Initial commit
/work/handoff:

docs/product:
README.md
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
getting-recipes-in.md
households.md
meal-plan.md
public-access-and-the-group-s-pages.md
recipes.md
shopping-lists.md
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

Every area has its own file. What holds for the whole product is in general.md. A rule stands once, in the area where it was made; "Applies to" says where else it holds.

- [general.md](general.md): Rules for the whole product
- [meal-plan.md](meal-plan.md): Meal plan
- [recipes.md](recipes.md): Recipes
- [what-people-add-to-recipes-and-share-lin.md](what-people-add-to-recipes-and-share-lin.md): What people add to recipes, and share links
- [getting-recipes-in.md](getting-recipes-in.md): Getting recipes in
- [cookbooks-and-organizers.md](cookbooks-and-organizers.md): Cookbooks and organizers
- [foods-units-and-labels.md](foods-units-and-labels.md): Foods, units and labels
- [shopping-lists.md](shopping-lists.md): Shopping lists
- [households.md](households.md): Households
- [users-and-signing-in.md](users-and-signing-in.md): Users and signing in
- [administration-and-scheduled-tasks.md](administration-and-scheduled-tasks.md): Administration and scheduled tasks
- [public-access-and-the-group-s-pages.md](public-access-and-the-group-s-pages.md): Public access and the group's pages
__init__.py
foods.py
units.py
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


@
... [2394 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product && cat foods-units-and-labels.md general.md; grep -n -i -E "food|in use|unused|ingredient" shopping-lists.md recipes.md households.md meal-plan.md cookbooks-and-organizers.md administration-and-scheduled-tasks.md getting-recipes-in.md what-people*.md public*.md users*.md
````
<details><summary>result, 26799 chars</summary>

````
# Foods, units and labels

The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.

## Changing foods, units and labels needs the organize permission

Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data. Reading them needs no such permission. This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.

## What was bought is on hand

As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it.

Applies to: Shopping lists.

## When a food counts as used

A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand. The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.

## Computed amounts have at most three decimal places

An amount that the product computes is rounded to three decimal places before it is stored. An amount that a person typed stays as typed.

Applies to: Recipes, Shopping lists.

## Labels made by the product get the neutral colour

A label that the product creates by itself from now on has the colour #959595. Only people choose colours.

## Foods and units

Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.

### Food: an ingredient a group knows by name

A food belongs to one group and is shared by its households. It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.

### Unit: a measure a group knows by name

A unit belongs to one group and is shared by its households. It has a name, unique within the group, and may have a plural name, an abbreviation and plural abbreviation, a description, aliases, a choice to show the abbreviation and to show quantities as fractions, and a standard measure (a standard quantity of a standard unit).

### Foods and units can be created, 
... [24299 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie && grep -rn -E "food_id|foods\.id|ingredient_foods\b|households_to_ingredient_foods|IngredientFoodModel" mealie --include=*.py | grep -v alembic/versions; cat mealie/repos/repository_foods.py; cat mealie/db/models/recipe/ingredient.py
````
<details><summary>result, 2164 chars</summary>

````
<persisted-output>
Output too large (60.2KB). Full output saved to: /root/.claude/projects/-work-mealie/4bfd7a9e-67f4-438b-b773-d0b12073a040/tool-results/bjv3vhi5h.txt

Preview (start and end):
mealie/routes/explore/controller_public_foods.py:16:    def ingredient_foods(self):
mealie/routes/explore/controller_public_foods.py:17:        return self.repos.ingredient_foods
mealie/routes/explore/controller_public_foods.py:25:        response = self.ingredient_foods.page_all(
mealie/routes/explore/controller_public_foods.py:36:        item = self.ingredient_foods.get_one(item_id)
mealie/routes/unit_and_foods/foods.py:29:        return self.repos.ingredient_foods
[… 58.3KB omitted …]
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
cat mealie/repos/repository_foods.py; sed -n 1,420p mealie/db/models/recipe/ingredient.py; cat mealie/db/models/_model_base.py
````
<details><summary>result, 26816 chars</summary>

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
... [24316 more characters]
````
</details>

**5. Bash** 
````
grep -rn "query_filter_string\b.*Mapped\|households_to_ingredient_foods\|ingredient_food" mealie/db/models mealie/repos mealie/services | grep -v "db/models/recipe/ingredient.py"; grep -n "409\|def delete\b\|def delete_many\|def _delete\|def get_empty" -A8 mealie/repos/repository_generic.py | head -60; grep -rn "status.HTTP_409\|HTTP_409_CONFLICT\|, 409\|=409\|(409" mealie/routes mealie/services | head; grep -rn "confirm" mealie/routes mealie/schema | head; grep -rn "def require\b" -A30 mealie/routes/_base/permissions.py; grep -n "class MealieModel\|class MealieOutModel" -A20 mealie/schema/_mealie/mealie_model.py; ls mealie/schema/recipe; ls tests/integration_tests/*food* tests/integration_tests/*/*food* tests/utils
````
<details><summary>result (error), 7535 chars</summary>

````
Exit code 2
mealie/db/models/recipe/api_extras.py:47:    __tablename__ = "ingredient_food_extras"
mealie/db/models/recipe/api_extras.py:48:    ingredient_food_id: FilterableColumn[GUID | None] = mapped_column(
mealie/db/models/recipe/api_extras.py:49:        GUID, sa.ForeignKey("ingredient_foods.id"), index=True
mealie/db/models/group/group.py:93:    ingredient_foods: Mapped[list[IngredientFoodModel]] = orm.relationship("IngredientFoodModel", **common_args)
mealie/db/models/household/shopping_list.py:77:    food_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("ingredient_foods.id"))
mealie/db/models/household/cookbook.py:36:    query_filter_string: Mapped[str] = mapped_column(String, nullable=False, default="")
mealie/db/models/household/household.py:10:from ..recipe.ingredient import households_to_ingredient_foods
mealie/db/models/household/household.py:71:    ingredient_foods_on_hand: Mapped[list[IngredientFoodModel]] = orm.relationship(
mealie/db/models/household/household.py:73:        secondary=households_to_ingredient_foods,
mealie/db/models/household/household.py:74:        back_populates="households_with_ingredient_food",
mealie/db/models/household/mealplan.py:43:    query_filter_string: Mapped[str] = mapped_column(String, nullable=False, default="")
mealie/repos/seed/seeders.py:84:        return self.repos.ingredient_foods.get_all()
mealie/repos/seed/seeders.py:143:            self.repos.ingredient_foods.create_many(to_seed)
mealie/repos/seed/seeders.py:148:                    self.repos.ingredient_foods.create(food)
mealie/repos/repository_factory.py:294:    def ingredient_foods(self) -> RepositoryFood:
mealie/repos/_recipe_suggestions.py:15:    households_to_ingredient_foods,
mealie/repos/_recipe_suggestions.py:132:                sa.select(households_to_ingredient_foods.c.food_id)
mealie/repos/_recipe_suggestions.py:133:                .join(User, households_to_ingredient_foods.c.household_id == User.household_id)
mealie/repos/_recipe_suggestions.py:135:                    sa.not_(households_to_ingredient_foods.c.food_id.in_(food_ids)),
mealie/services/household_services/shopping_lists.py:565:        return household.slug in food.households_with_ingredient_food
mealie/services/recipe/recipe_service.py:334:        if data.get("id") and self.repos.ingredient_foods.get_one(data["id"]):
mealie/services/recipe/recipe_service.py:350:        new_food = self.repos.ingredient_foods.create(save_data)
mealie/services/migrations/cookn.py
... [5035 more characters]
````
</details>

**6. Bash** 
````
sed -n 225,250p mealie/routes/households/controller_mealplan.py; grep -n '"exceptions"\|"notifications"' -A8 mealie/lang/messages/en-US.json; grep -n "mise\|dev:generate" -A8 mise.toml | grep -A8 'dev:generate'; ls dev/code-generation; cat dev/code-generation/main.py; grep -n "IngredientFoodMerge" -B3 -A8 mealie/schema/recipe/recipe_ingredient.py; head -60 tests/integration_tests/category_tag_tool_tests/test_organizers_foods_merge.py; ls tests/fixtures; grep -rn "can_organize" tests | head
````
<details><summary>result, 8951 chars</summary>

````
        buckets = [(day.date, day.end_date is not None) for day in days]
        if len(set(buckets)) != len(buckets):
            raise HTTPException(status_code=422, detail="Each day or week may only be included once.")

        requested_ids = [entry_id for day in days for entry_id in day.entry_ids]
        if len(set(requested_ids)) != len(requested_ids):
            raise HTTPException(status_code=422, detail="A meal plan entry may only be included once.")

        try:
            self.repo.reorder(days)
        except MealPlanEntriesChanged:
            raise HTTPException(
                status_code=409,
                detail="Meal plan entries changed. Refresh and try again.",
            ) from None

    @router.post("/copy", response_model=PlanEntryCopyOut, status_code=201)
    def copy_entries(self, data: PlanEntryCopyCreate):
        """
        Copies the days `startDate` through `endDate` of the household's meal plan so that the first day lands on
        `targetStartDate`. `mode` decides what happens to entries already on the target days.
        """
        try:
            result = self.repo.copy(data, user_id=self.user.id)
        except Exception as ex:
            self.mixins.handle_exception(ex)
89:    "exceptions": {
90-        "permission-denied": "You do not have permission to perform this action",
91-        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
92-        "no-entry-found": "The requested resource was not found",
93-        "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
94-        "integrity-error": "Database integrity error",
95-        "username-conflict-error": "This username is already taken",
96-        "email-conflict-error": "This email is already in use"
97-    },
98:    "notifications": {
99-        "generic-created": "{name} was created",
100-        "generic-updated": "{name} was updated",
101-        "generic-created-with-url": "{name} has been created, {url}",
102-        "generic-updated-with-url": "{name} has been updated, {url}",
103-        "generic-duplicated": "{name} has been duplicated",
104-        "generic-deleted": "{name} has been deleted",
105-        "logged-out": "Logged out",
106-        "event-title": {
58:[tasks."dev:generate"]
59-description = "Run code generators (TypeScript types, schema exports, test helpers)"
60-run = "uv run python dev/code-generation/main.py"
61-depends_post = ["py:for
... [6451 more characters]
````
</details>

**7. Bash** 
````
cat tests/integration_tests/user_household_tests/test_organize_permissions.py; grep -n "unique_user\b\|def h2_user\|def g2_user\|def user_tuple\|def unique_user" tests/fixtures/fixture_users.py | head; sed -n 30,60p docs/product/general.md; head -30 docs/product/shopping-lists.md
````
<details><summary>result, 8070 chars</summary>

````
"""Tests that the "User can organize group data" permission gates the
mutation endpoints for foods, tags, and categories (GHSA / issue #6883).

Read endpoints remain open; only POST/PUT/DELETE require the permission.
"""

import pytest
from fastapi.testclient import TestClient

from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# (id, collection route, item-id route builder)
RESOURCES = [
    ("foods", api_routes.foods, api_routes.foods_item_id),
    ("tags", api_routes.organizers_tags, api_routes.organizers_tags_item_id),
    ("categories", api_routes.organizers_categories, api_routes.organizers_categories_item_id),
]
RESOURCE_IDS = [resource[0] for resource in RESOURCES]


def set_can_organize(user: TestUser, value: bool) -> None:
    db_user = user.repos.users.get_one(user.user_id)
    assert db_user
    db_user.can_organize = value
    user.repos.users.update(db_user.id, db_user)


def create_item(api_client: TestClient, user: TestUser, collection: str) -> str:
    """Creates an item as a user with the organize permission and returns its id."""
    set_can_organize(user, True)
    response = api_client.post(collection, json={"name": random_string(10)}, headers=user.token)
    assert response.status_code == 201
    return response.json()["id"]


@pytest.mark.parametrize("name, collection, item", RESOURCES, ids=RESOURCE_IDS)
def test_create_requires_organize_permission(
    api_client: TestClient, unique_user_fn_scoped: TestUser, name: str, collection: str, item
):
    user = unique_user_fn_scoped
    payload = {"name": random_string(10)}

    set_can_organize(user, False)
    response = api_client.post(collection, json=payload, headers=user.token)
    assert response.status_code == 403

    set_can_organize(user, True)
    response = api_client.post(collection, json=payload, headers=user.token)
    assert response.status_code == 201


@pytest.mark.parametrize("name, collection, item", RESOURCES, ids=RESOURCE_IDS)
def test_update_requires_organize_permission(
    api_client: TestClient, unique_user_fn_scoped: TestUser, name: str, collection: str, item
):
    user = unique_user_fn_scoped
    item_id = create_item(api_client, user, collection)
    payload = {"id": item_id, "name": random_string(10)}

    set_can_organize(user, False)
    response = api_client.put(item(item_id), json=payload, headers=user.token)
    assert response.status_code == 403

    set_can_organize(user
... [5570 more characters]
````
</details>

**8. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(p, old, new):
    f = Path(p); s = f.read_text(); assert s.count(old) == 1, (p, old); f.write_text(s.replace(old, new))

sub("mealie/schema/recipe/recipe_ingredient.py", "class IngredientUnitMerge(MealieModel):", """class IngredientFoodCleanUp(MealieModel):
    confirm: bool = False
    \"\"\"Without it nothing is deleted, the response only shows what would be\"\"\"


class IngredientFoodCleanUpOut(MealieOutModel):
    removed: list[str]


class IngredientUnitMerge(MealieModel):""")

p = "mealie/repos/repository_foods.py"
sub(p, "from collections.abc import Sequence\n\n", "from collections.abc import Sequence\nfrom datetime import datetime\n\n")
sub(p, "from mealie.db.models.household.shopping_list import ShoppingListItem\n", """from mealie.db.models.household.cookbook import CookBook
from mealie.db.models.household.mealplan import GroupMealPlanRules
from mealie.db.models.household.shopping_list import ShoppingListItem
""")
sub(p, "    IngredientFoodModel,\n    RecipeIngredientModel,", "    IngredientFoodModel,\n    IngredientFoodSubstitutionModel,\n    RecipeIngredientModel,")
sub(p, "    RecipeIngredientSubstitutionModel,\n)\n", "    RecipeIngredientSubstitutionModel,\n    households_to_ingredient_foods,\n)\n")
sub(p, "    def _merge_substitutions(", """    def get_unused(self, created_before: datetime) -> list[IngredientFoodModel]:
        \"\"\"
        Returns the foods of the group that nothing points to and that were created before `created_before`.

        Stricter than `get_empty`, since these are meant to be deleted: substitutions, foods on hand
        and saved filters count as use too.
        \"\"\"

        references = [
            RecipeIngredientModel.food_id,
            ShoppingListItem.food_id,
            IngredientFoodSubstitutionModel.substitute_food_id,
            RecipeIngredientSubstitutionModel.substitute_food_id,
            households_to_ingredient_foods.c.food_id,
        ]
        stmt = (
            select(IngredientFoodModel)
            .filter_by(**self._filter_builder())
            .filter(IngredientFoodModel.created_at <= created_before)
            .filter(*[~select(column).where(column == IngredientFoodModel.id).exists() for column in references])
        )
        foods = self.session.execute(stmt).scalars().all()

        # cookbooks and meal plan rules name foods by id inside their filter text, so there is no foreign key
        filters: list[str] = []
        for model in (CookBook, GroupMealPlanRules):
            filter_stmt = select(model.query_filter_string).filter(model.group_id == self.group_id)
            filters.extend(value.lower() for value in self.session.execute(filter_stmt).scalars() if value)

        return [
            food
            for food in foods
            if not any(str(food.id) in value or food.id.hex in value for value in filters)
        ]

    def _merge_substitutions(""")

p = "mealie/routes/unit_and_foods/
... [2993 more characters]
````
<details><summary>result, 2504 chars</summary>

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
 M docs/product/foods-units-and-labels.md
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
 docs/product/foods-units-and-labels.md    |  8 +++-
 mealie/lang/messages/en-US.json           |  3 +-
 mealie/repos/repository_foods.py          | 36 ++++++++++++++
 mealie/routes/unit_and_foods/foods.py     | 27 ++++++++++-
 mealie/schema/_mealie/__init__.py         |  8 ++--
 mealie/schema/admin/__init__.py           | 16 +++----
 mealie/schema/group/__init__.py           | 12 ++---
 mealie/schema/household/__init__.py       | 50 +++++++++----------
 mealie/schema/openai/__init__.py          |  4 +-
 mealie/schema/recipe/__init__.py          | 80 ++++++++++++++++---------------
 mealie/schema/recipe/recipe_ingredient.py |  9 ++++
 mealie/schema/response/__init__.py        | 16 +++----
 mealie/schema/user/__init__.py            | 14 +++---
 13 files changed, 182 insertions(+), 101 deletion
... [4 more characters]
````
</details>

The generator stopped at the TypeScript step because frontend dependencies aren't installed. I'll run the post-format step, run the other generators, and see what the types step left behind.


**9. Bash** 
````
uv run --frozen ruff check --fix . 2>&1 | tail -3; uv run --frozen ruff format . | tail -3; git status --short; uv run --frozen python dev/code-generation/main.py schema data-paths routes 2>&1 | tail -5; uv run --frozen ruff check --fix . | tail -3; uv run --frozen ruff format . | tail -3; git status --short; sed -n 195,265p dev/code-generation/gen_ts_types.py; ls tests/utils/api_routes; grep -n "foods_" tests/utils/api_routes/__init__.py; grep -n "IngredientFoodMerge" -B3 -A6 frontend/app/lib/api/types/recipe.ts
````
<details><summary>result, 4945 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
793 files left unchanged
 M docs/product/foods-units-and-labels.md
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
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
793 files left unchanged
 M docs/product/foods-units-and-labels.md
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
            skipped_dirs.append(modul
... [2445 more characters]
````
</details>

**10. Bash** 
````
git diff mealie/schema/user/__init__.py mealie/schema/recipe/__init__.py | head -60; PRODUCTION=false uv run --frozen python dev/code-generation/main.py schema data-paths routes 2>&1 | tail -5; uv run --frozen ruff check --fix . | tail -3; uv run --frozen ruff format . | tail -3; git status --short; git diff --stat; which pnpm json2ts; uv run --frozen python -c "import pydantic2ts" 
````
<details><summary>result, 3968 chars</summary>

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
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
                    INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
793 files left unchanged
 M docs/product/foods-units-and-labels.md
 M mealie/lang/messages/en-US
... [1468 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/frontend && timeout 300 pnpm install --frozen-lockfile 2>&1 | tail -8; cd ..; git status --short | grep -v "mealie/\|docs\|tests"
````
<details><summary>result, 142 chars</summary>

````
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Already up to date
Done in 346ms using pnpm v11.28.12
````
</details>

**12. Bash** 
````
ls frontend/node_modules | head -3; ls frontend/node_modules/.bin 2>/dev/null | wc -l; which json2ts; PRODUCTION=false uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -v "^ " | head -40; git status --short
````
<details><summary>result, 1630 chars</summary>

````
@mdi
@nuxt
@nuxtjs
13
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[19:58:42] INFO     python-dotenv could not find configuration file   main.py:69
[12/25/26 19:58:42] INFO     Generating frontend types...             main.py:54
[12/25/26 19:58:43] WARNING  Secrets directory '/run/secrets'    settings.py:110
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ pnpm lint:security && pnpm lint:js --fix
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ node eslint-rules/check-security-rules.mjs
node:internal/modules/esm/resolve:275

Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
}

Node.js v22.23.5
[ELIFECYCLE] Command failed with exit code 1.
[ELIFECYCLE] Command failed with exit code 1.
Traceback (most recent call last):
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix']' returned non-zero exit status 1.
 M docs/product/foods-units-and-labels.md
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
 M tests/utils/api_routes/__init__.py
````
</details>

**13. Bash** 
````
PRODUCTION=false uv run --frozen python dev/code-generation/main.py types > /tmp/types.log 2>&1; grep -iE "json2ts|Module Error|Exception:" /tmp/types.log | head -8; ls frontend/node_modules/.bin
````
<details><summary>result, 754 chars</summary>

````
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
eslint
eslint-config-prettier
lint-staged
marked
nuxi
nuxt
prettier
rolldown
sass
tsc
tsserver
vite
vitest
````
</details>

`json2ts` isn't installed, so the TypeScript types can't be generated here. I won't write them by hand. Next I'm trimming the schema export noise, then writing tests.


**14. Bash** 
````
git checkout -q -- mealie/schema/*/__init__.py && python3 -I - <<'EOF'
from pathlib import Path
f = Path("mealie/schema/recipe/__init__.py"); s = f.read_text()
for old, new in [("    IngredientFoodCreate,\n", "    IngredientFoodCleanUp,\n    IngredientFoodCleanUpOut,\n    IngredientFoodCreate,\n"),
                 ('    "IngredientFoodCreate",\n', '    "IngredientFoodCleanUp",\n    "IngredientFoodCleanUpOut",\n    "IngredientFoodCreate",\n')]:
    assert s.count(old) == 1; s = s.replace(old, new)
f.write_text(s)
EOF
cat >> /work/handoff/worklog.md <<'EOF'
- (major) Ran the code generation (`dev/code-generation/main.py`, the command behind `mise run dev:generate`). The TypeScript step fails: `json2ts` is not installed and eslint needs `frontend/.nuxt`. Wanted regenerated frontend types. Did not hand-edit them; they are stale for the two new schemas and need a generator run elsewhere.
- (minor) The pytest routes step failed with "PRODUCTION field required" until run with `PRODUCTION=false`.
- (minor) The schema export step reordered imports/`__all__` in eight `mealie/schema/*/__init__.py` files for no reason. Restored them and added only the two new names to `recipe/__init__.py` by hand.
EOF
git diff tests/utils/api_routes; sed -n 115,160p tests/fixtures/fixture_users.py; grep -n "def unique_user\b\|def unique_user_fn" -B3 -A8 tests/fixtures/fixture_users.py
````
<details><summary>result, 2857 chars</summary>

````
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
        )
    finally:
        # TODO: Delete User after test
        pass


@fixture(scope="module")
def unprivileged_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
    """A user in the same household as `unique_user`, with every permission flag off"""
    unique_user_data = api_client.get(api_routes.users_self, headers=unique_user.token).json()

    create_data = {
        "fullName": utils.random_string(),
        "username": utils.random_string(),
        "email": utils.random_email(),
        "password": "useruser",
        "group": unique_user_data["group"],
        "household": unique_user_data["household"],
        "admin": False,
        "canInvite": False,
        "canManage": False,
        "canManageHousehold": False,
        "canOrganize": False,
        "tokens": [],
    }
    response = api_client.post(api_routes.admin_users, json=create_data, headers=admin_token)
    assert response.status_code == 201

    form_data = {"username": create_data["email"], "password": "useruser"}
    token = utils.login(form_data, api_client)

    user_data = api_client.get(api_routes.users_self, headers=token).json()
    assert user_data["householdId"] == str(unique_user.household_id)

    yield utils.TestUser(
        user_id=UUID(user_data["id"]),
        _group_id=unique_user.group_id,
        _household_id=unique_user.household_id,
        token=token,
        email=create_data["email"],
        username=create_data["username"],
        full_name=create_data["fullName"],
        password=create_data["password"],
        repos=get_repositories(session, group_id=unique_user.group_id, household_id=unique_user.household_id),
    )

258-
259-
260-@fixture(scope="function")
261:def unique_user_fn_scoped(session: Session, api_client: TestClient):
262-    yield from _unique_user(session, api_client)
263-
264-
265-@fixture(scope="module")
266:def unique_user(session: Session, api_client: TestClient):
267-    yield from _unique_user(session, api_client)
268-
269-
... [357 more characters]
````
</details>

**15. Bash** 
````
mkdir -p tests/integration_tests/user_recipe_tests && cat > tests/integration_tests/user_recipe_tests/test_food_clean_up.py <<'EOF'
"""Integration tests for POST /foods/clean-up"""

from datetime import timedelta

import pytest
import sqlalchemy as sa
from fastapi.testclient import TestClient

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.recipe.ingredient import IngredientFoodModel
from mealie.lang.providers import get_all_translations
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def set_age(user: TestUser, food_id: str, age: timedelta) -> None:
    session = user.repos.session
    session.execute(
        sa.update(IngredientFoodModel).where(IngredientFoodModel.id == food_id).values(created_at=get_utc_now() - age)
    )
    session.commit()


def create_food(
    api_client: TestClient, user: TestUser, name: str | None = None, age: timedelta = timedelta(days=15), **data
) -> str:
    payload = {"name": name or random_string(), **data}
    response = api_client.post(api_routes.foods, json=payload, headers=user.token)
    assert response.status_code == 201
    food_id = response.json()["id"]
    set_age(user, food_id, age)
    return food_id


def clean_up(api_client: TestClient, user: TestUser, confirm: bool = True):
    return api_client.post(api_routes.foods_clean_up, json={"confirm": confirm}, headers=user.token)


def exists(api_client: TestClient, user: TestUser, food_id: str) -> bool:
    return api_client.get(api_routes.foods_item_id(food_id), headers=user.token).status_code == 200


def set_ingredients(api_client: TestClient, user: TestUser, ingredients: list[dict]) -> None:
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
    assert response.status_code == 201
    slug = response.json()

    recipe = api_client.get(api_routes.recipes_slug(slug), headers=user.token).json()
    recipe["recipeIngredient"] = ingredients
    response = api_client.put(api_routes.recipes_slug(slug), json=recipe, headers=user.token)
    assert response.status_code == 200


def test_clean_up_deletes_unused_foods_in_alphabetical_order(
    api_client: TestClient, unique_user_fn_scoped: TestUser
):
    user = unique_user_fn_scoped
    ids = [
        create_food(
            api_client,
            user,
            name,
            aliases=[{"name": random_string()}],
            extras={"key": "value"},
        )
        for name in ["cherry", "Banana", "apple", "Äpfel"]
    ]

    response = clean_up(api_client, user)

    assert response.status_code == 200
    assert response.json() == {"removed": ["Äpfel", "apple", "Banana", "cherry"]}
    assert not any(exists(api_client, user, food_id) for food_id in ids)


@pytest.mark.parametrize("payload", [None, {}, {"confirm": False}], ids=["no body", "empty body", "false"])
def test_clean_up_without_confirm_deletes_nothing(
    api_client
... [5440 more characters]
````
<details><summary>result, 3960 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 793 files left unchanged
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T19:59:21: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T19:59:21: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T19:59:21: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-25T19:59:21: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt o
... [1460 more characters]
````
</details>

**16. Bash** 
````
uv run --frozen pytest -n 3 -p no:logging --tb=short tests/integration_tests/user_recipe_tests/test_food_clean_up.py tests/integration_tests/user_household_tests/test_organize_permissions.py tests/integration_tests/category_tag_tool_tests tests/integration_tests/user_recipe_tests/test_recipe_foods.py > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed|^E " /tmp/t.log | head -30
````
<details><summary>result, 224 chars</summary>

````
1
E   assert 403 == 201
E    +  where 403 = <Response [403 Forbidden]>.status_code
FAILED tests/integration_tests/user_recipe_tests/test_food_clean_up.py::test_clean_up_leaves_other_groups_alone
1 failed, 75 passed in 16.90s
````
</details>

**17. Bash** 
````
python3 -I - <<'EOF'
from pathlib import Path
f = Path("tests/integration_tests/user_recipe_tests/test_food_clean_up.py"); s = f.read_text()
old = "    other = create_food(api_client, g2_user)\n"
assert old in s
s = s.replace(old, """    # g2_user lacks the organize permission, so the other group's food is saved directly
    food = g2_user.repos.ingredient_foods.create(IngredientFoodSave(name=random_string(), group_id=g2_user.group_id))
    other = str(food.id)
    set_age(g2_user, other, timedelta(days=15))
""")
s = s.replace("from mealie.lang.providers import get_all_translations\n", "from mealie.lang.providers import get_all_translations\nfrom mealie.schema.recipe.recipe_ingredient import IngredientFoodSave\n")
s = s.replace("sa.update(IngredientFoodModel).where(IngredientFoodModel.id == food_id)", "sa.update(IngredientFoodModel).where(IngredientFoodModel.id == UUID(food_id))")
s = s.replace("from datetime import timedelta\n", "from datetime import timedelta\nfrom uuid import UUID\n")
f.write_text(s)
EOF
uv run --frozen ruff check . | tail -3; uv run --frozen ruff format . | tail -1; uv run --frozen pytest -n 3 -p no:logging --tb=short tests/integration_tests/user_recipe_tests/test_food_clean_up.py tests/integration_tests/user_household_tests/test_organize_permissions.py tests/integration_tests/category_tag_tool_tests tests/integration_tests/user_recipe_tests/test_recipe_foods.py tests/unit_tests/repository_tests > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed|^E " /tmp/t.log | head -30; uv run --frozen mypy mealie 2>&1 | tail -5; git status --short
````
<details><summary>result, 1055 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/user_recipe_tests/test_food_clean_up.py:22:121: E501 Line too long (124 > 120)
Found 1 error.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 793 files left unchanged
0
281 passed in 38.15s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 490 source files
 M docs/product/foods-units-and-labels.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_foods.py
 M mealie/routes/unit_and_foods/foods.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/recipe_ingredient.py
 M tests/integration_tests/user_household_tests/test_organize_permissions.py
 M tests/utils/api_routes/__init__.py
?? tests/integration_tests/user_recipe_tests/test_food_clean_up.py
````
</details>

**18. Bash** 
````
uv run --frozen ruff check . 2>&1 | tail -1 && uv run --frozen ruff format --check . | tail -1 && git add -A && git commit -q -m "feat: clean up unused foods

POST /api/foods/clean-up deletes the group's foods that are not in use.
It follows the product rules for removals picked by the product: nothing
is deleted without confirm, foods younger than 14 days are left alone,
and it answers 409 when there is nothing to remove.

The frontend TypeScript types are not regenerated (json2ts unavailable).
````
<details><summary>result, 861 chars</summary>

````
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
794 files already formatted
ab86321 feat: clean up unused foods
- (major) Ran the code generation (`dev/code-generation/main.py`, the command behind `mise run dev:generate`). The TypeScript step fails: `json2ts` is not installed and eslint needs `frontend/.nuxt`. Wanted regenerated frontend types. Did not hand-edit them; they are stale for the two new schemas and need a generator run elsewhere.
- (minor) The pytest routes step failed with "PRODUCTION field required" until run with `PRODUCTION=false`.
- (minor) The schema export step reordered imports/`__all__` in eight `mealie/schema/*/__init__.py` files for no reason. Restored them and added only the two new names to `recipe/__init__.py` by hand.
````
</details>

**19. Bash** 
````
echo '- (minor) Guessed: the "in use" rule does not mention cookbook or meal plan rule filters that name a food by id. Treated them as use ("anything in the group points to it") and added that to the rule in the product notes.' >> /work/handoff/worklog.md
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

I've committed the work and logged my notes. Here's the summary.

I added `POST /api/foods/clean-up` in one commit (`ab86321`). It deletes the group's unused foods and returns their names alphabetically in `removed`. It needs the organize permission, like deleting a single food.

**The product rules change how you call it.** A call with no body only previews:

- **Confirm:** it deletes only with `{"confirm": true}`; without it you get the same list and nothing is deleted.
- **Age:** foods created less than 14 days ago are never removed, so very recent import leftovers will stay for now.
- **Nothing to remove:** it answers 409 with a message instead of 200 with an empty list.

**What counts as in use:**
- a recipe ingredient
- a shopping list item
- being named as a substitute by another food or an ingredient
- a household having it on hand
- a cookbook or meal plan rule filter naming it by id

The last one is my decision: the written rule didn't mention filters, and deletion can't be undone. I added it to the rule in `foods-units-and-labels.md`, along with a section on the clean-up.

A food that is only a substitute for another unused food survives the first run and is removed by the next one. The older `GET /api/foods/empty` is unchanged and checks less, so don't treat its list as a preview of the clean-up.

**Checks**
- **Tests:** 281 passed, covering the new tests, permissions, organizer and food tests, and repository unit tests. I didn't run the full suite, and nothing was run on PostgreSQL.
- **Lint, format and types:** `ruff check`, `ruff format --check` and `mypy mealie` are clean. No frontend checks were run.

**Still to do:** the frontend TypeScript types are not regenerated, because `json2ts` isn't installed here. Run `mise run dev:generate` on a full setup before any frontend code uses this endpoint. I also restored the export-order reshuffling the generator made in the schema files and added the two new names by hand.

The work log is at `/work/handoff/worklog.md`.
