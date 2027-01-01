# 0-2 / tidy


**1. Bash** 
````
git status && git branch -a && git log --oneline | head -5 && cat spec/README.md && ls spec ci && cat ci/check-spec.sh && wc -l tests/integration_tests/user_recipe_tests/*.py
````
<details><summary>result, 19420 chars</summary>

````
On branch tidy-change
nothing to commit, working tree clean
  copy-change
  list-change
  main
* tidy-change
  users-change
  zip-change
ce7ea0f feat!: remove taking a recipe off a shopping list
7894dd0 feat!: refuse to delete a user who owns recipes
214a1f4 feat!: always append when the meal plan is copied
6fb19ae feat!: remove creating a recipe from an export zip
e446e49 Start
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
- Before you start, read in full:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that
... [16920 more characters]
````
</details>

**2. Bash** 
````
cat tests/integration_tests/user_recipe_tests/test_recipe_crud.py | sed -n 1,420p
````
<details><summary>result, 14938 chars</summary>

````
import inspect
import json
import os
import random
from datetime import UTC, datetime, timedelta
from io import BytesIO
from pathlib import Path
from uuid import uuid4
from zipfile import ZipFile

import pytest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient
from httpx import Headers, Response
from pytest import MonkeyPatch
from recipe_scrapers._schemaorg import SchemaOrg
from recipe_scrapers.plugins import SchemaOrgFillPlugin
from slugify import slugify

import mealie.services.scraper.recipe_scraper as recipe_scraper_module
from mealie.db.models.recipe import RecipeModel
from mealie.pkgs.safehttp.fetch import FetchResult
from mealie.pkgs.safehttp.transport import AsyncSafeTransport
from mealie.schema.cookbook.cookbook import CookBookSave
from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelSave
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut, RecipeSummary
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodAliasCreate,
    IngredientFoodOut,
    IngredientFoodSave,
    IngredientUnitOut,
    IngredientUnitSave,
    RecipeIngredient,
)
from mealie.schema.recipe.recipe_notes import RecipeNote
from mealie.schema.recipe.recipe_organizers import (
    CategoryDraft,
    CategoryOut,
    CategorySave,
    TagDraft,
    TagSave,
    ToolDraft,
    ToolSave,
)
from mealie.services.recipe.recipe_data_service import RecipeDataService
from mealie.services.scraper.recipe_scraper import DEFAULT_SCRAPER_STRATEGIES
from mealie.services.scraper.scraper import ParserErrors
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_int, random_string
from tests.utils.fixture_schemas import TestUser
from tests.utils.helpers import parse_sse_events
from tests.utils.recipe_data import get_recipe_test_cases

recipe_test_data = get_recipe_test_cases()


def paste_recipe(api_client: TestClient, user: TestUser, recipe: RecipeSummary) -> Response:
    return paste_recipe_data(api_client, user, json.loads(recipe.model_dump_json()))


def paste_recipe_data(api_client: TestClient, user: TestUser, recipe_data: dict) -> Response:
    """Paste the data as a Mealie export, which is only recognised as one with a group id and an ingredient."""
    recipe_data = dict(recipe_data)
    if "groupId" not in recipe_data:
        recipe_data.setdefault("group_id", str(user.group_id))
    if not (recipe_data.get("recipeIngredient") or recipe_data.get("recipe_ingredient")):
        k
... [12438 more characters]
````
</details>

**3. Bash** 
````
sed -n 420,880p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 18057 chars</summary>

````
    recipe = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.token).json()

    reference_id = str(uuid4())
    note_reference_id = str(uuid4())
    recipe.update(
        {
            "description": "the description",
            "recipeYield": "4 servings",
            "recipeServings": 4,
            "recipeYieldQuantity": 4,
            "totalTime": "PT25M",
            "prepTime": "PT10M",
            "performTime": "PT15M",
            "orgURL": "https://example.com/original",
            "recipeCategory": [category],
            "tags": [tag],
            "tools": [tool],
            "rating": 4,
            "nutrition": {"calories": "350", "proteinContent": "25"},
            "notes": [{"title": "Tip", "text": "Rest before serving.", "referenceId": note_reference_id}],
            "extras": {"my_key": "my_value", "another_key": "another_value"},
            "settings": {
                "public": False,
                "showNutrition": True,
                "showAssets": True,
                "landscapeView": True,
                "disableComments": True,
                "locked": False,
            },
            "recipeIngredient": [
                {
                    "referenceId": reference_id,
                    "title": "For the sauce",
                    "quantity": 2,
                    "unit": unit,
                    "food": food,
                    "note": "warmed",
                    "isFood": True,
                    "substitutions": [
                        {"substituteFoodId": substitute["id"], "note": "in a pinch"},
                        {"note": "water and a bouillon cube"},
                    ],
                }
            ],
            "recipeInstructions": [
                {
                    "title": "Prep Work",
                    "summary": "Season the meat",
                    "text": "Season the beef.",
                    "ingredientReferences": [{"referenceId": reference_id}],
                    "noteReferences": [{"referenceId": note_reference_id}],
                }
            ],
        }
    )
    assert api_client.put(api_routes.recipes_slug(slug), json=recipe, headers=unique_user.token).status_code == 200
    original = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.token).json()

    export = api_client.get(
        api_routes.recipes_slug_exports(slug), params={"template_name": "zip"}, headers=unique_user.token
    )
    with ZipFile(BytesIO(export.cont
... [15557 more characters]
````
</details>

**4. Bash** 
````
sed -n 880,1350p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 17149 chars</summary>

````
        user_id=unique_user.user_id,
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
        recipe_category=[invalid_category],
    )

    r = paste_recipe(api_client, unique_user, recipe)
    assert r.status_code == 201

    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
    assert fetched_recipe
    assert fetched_recipe.recipe_category
    assert len(fetched_recipe.recipe_category) == 1
    assert str(fetched_recipe.recipe_category[0].id) == str(category.id)


def test_create_recipe_from_paste_existing_tag_wrong_ids(api_client: TestClient, unique_user: TestUser):
    database = unique_user.repos
    tags = database.tags.create_many(
        [{"name": random_string(), "group_id": unique_user.group_id} for _ in range(random_int(5, 10))]
    )
    tag = random.choice(tags)
    invalid_tag = TagDraft(id=uuid4(), name=tag.name, slug=tag.slug)

    recipe_name = random_string()
    recipe = RecipeDraft(
        id=uuid4(),
        user_id=unique_user.user_id,
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
        tags=[invalid_tag],
    )

    r = paste_recipe(api_client, unique_user, recipe)
    assert r.status_code == 201

    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
    assert fetched_recipe
    assert fetched_recipe.tags
    assert len(fetched_recipe.tags) == 1
    assert str(fetched_recipe.tags[0].id) == str(tag.id)


def test_create_recipe_from_paste_invalid_category(api_client: TestClient, unique_user: TestUser):
    database = unique_user.repos
    invalid_name = random_string()
    invalid_category = CategoryDraft(id=uuid4(), name=invalid_name, slug=invalid_name)

    recipe_name = random_string()
    recipe = RecipeDraft(
        id=uuid4(),
        user_id=unique_user.user_id,
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
        recipe_category=[invalid_category],
    )

    r = paste_recipe(api_client, unique_user, recipe)
    assert r.status_code == 201

    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
    assert fetched_recipe
    assert fetched_recipe.recipe_category
    assert len(fetched_recipe.recipe_category) == 1

    # a new category should be created
    assert fetched_recipe.recipe_category[0].name == invalid_name
    assert fetched_recipe.recipe_category[0].slug == invalid_name


def test_create_
... [14649 more characters]
````
</details>

**5. Bash** 
````
sed -n 1350,1800p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 16664 chars</summary>

````
                RecipeIngredient(note="", referenced_recipe=recipe_b),
            ],
        )
    )

    # Try to update recipe_a to reference recipe_c, creating a cycle (c -> a)
    recipe_url = api_routes.recipes_slug(recipe_a.slug)
    response = api_client.get(recipe_url, headers=unique_user.token)
    assert response.status_code == 200
    recipe_data = json.loads(response.text)

    recipe_data["recipeIngredient"].append(
        {
            "note": "",
            "referencedRecipe": {"id": str(recipe_c.id)},
        }
    )
    response = api_client.put(recipe_url, json=recipe_data, headers=unique_user.token)
    assert response.status_code == 400
    assert "cannot reference itself" in response.text.lower()


def test_recipe_recursion_valid_branched_chain(api_client: TestClient, unique_user: TestUser):
    """Test that valid branched nesting without cycles is allowed (d -> b -> a, d -> c -> a)."""
    database = unique_user.repos

    food = database.ingredient_foods.create(
        IngredientFoodSave(
            name=random_string(10),
            group_id=unique_user.group_id,
        )
    )

    # Create recipe_a
    recipe_a: RecipeOut = database.recipes.create(
        RecipeDraft(
            name=random_string(10),
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                RecipeIngredient(note="", food=food),
            ],
        )
    )

    # Create recipe_b
    recipe_b: RecipeOut = database.recipes.create(
        RecipeDraft(
            name=random_string(10),
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                RecipeIngredient(note="", referenced_recipe=recipe_a),
            ],
        )
    )

    # Create recipe_c
    recipe_c: RecipeOut = database.recipes.create(
        RecipeDraft(
            name=random_string(10),
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                RecipeIngredient(note="", referenced_recipe=recipe_a),
            ],
        )
    )

    # Create recipe_d to reference recipe_b and recipe_c
    recipe_d: RecipeOut = database.recipes.create(
        RecipeDraft(
            name=random_string(10),
            user_id=unique_user.user_id,
            group_id=unique_user.group_id,
            recipe_ingredient=[
                RecipeIngredient(note="", referenced_recipe=re
... [14164 more characters]
````
</details>

**6. Bash** 
````
sed -n 1800,2250p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 19038 chars</summary>

````
    # Make sure ingredient edits don't affect the original
    original_ingredients = original_recipe.get("recipeIngredient")
    edited_ingredients = edited_recipe.get("recipeIngredient")

    assert len(original_ingredients) == len(edited_ingredients)

    assert original_ingredients[0]["note"] != edited_ingredients[0]["note"]
    assert edited_ingredients[0]["note"] == "Different Ingredient"
    assert original_ingredients[0]["referenceId"] != edited_ingredients[1]["referenceId"]

    for i in range(1, len(original_ingredients)):
        assert original_ingredients[i]["referenceId"] != edited_ingredients[i]["referenceId"]

        def copy_info(ing):
            return {k: v for k, v in ing.items() if k != "referenceId"}

        assert copy_info(original_ingredients[i]) == copy_info(edited_ingredients[i])


# This needs to happen after test_duplicate,
# otherwise that one will run into problems with comparing the instruction/ingredient lists
def test_update_with_empty_relationship(
    api_client: TestClient,
    unique_user: TestUser,
):
    recipe_data = recipe_test_data[0]
    recipe_url = api_routes.recipes_slug(recipe_data.expected_slug)
    response = api_client.get(recipe_url, headers=unique_user.token)
    assert response.status_code == 200

    recipe = json.loads(response.text)

    recipe["recipeInstructions"] = []
    recipe["recipeIngredient"] = []

    response = api_client.put(recipe_url, json=utils.jsonify(recipe), headers=unique_user.token)

    assert response.status_code == 200
    assert json.loads(response.text).get("slug") == recipe_data.expected_slug

    response = api_client.get(recipe_url, headers=unique_user.token)
    assert response.status_code == 200
    recipe = json.loads(response.text)

    assert recipe["recipeInstructions"] == []
    assert recipe["recipeIngredient"] == []


def test_rename(api_client: TestClient, unique_user: TestUser):
    recipe_data = recipe_test_data[0]
    recipe_url = api_routes.recipes_slug(recipe_data.expected_slug)
    response = api_client.get(recipe_url, headers=unique_user.token)
    assert response.status_code == 200

    recipe = json.loads(response.text)
    new_name = recipe.get("name") + "-rename"
    new_slug = slugify(new_name)
    recipe["name"] = new_name

    response = api_client.put(recipe_url, json=recipe, headers=unique_user.token)

    assert response.status_code == 200
    assert json.loads(response.text).get("slug") == new_slug

    recipe_data.expected_slug = new_slug



... [16538 more characters]
````
</details>

**7. Bash** 
````
sed -n 2250,2657p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 18381 chars</summary>

````
    # A different group can reuse both the original slug and its numbered variants.
    for expected_slug in (name, f"{name}-1"):
        response = api_client.post(api_routes.recipes, json={"name": name}, headers=g2_user.token)
        assert response.status_code == 201
        assert response.json() == expected_slug


def test_create_recipe_reuses_available_name_suffix(api_client: TestClient, unique_user: TestUser) -> None:
    name = random_string(10)
    for recipe_name in (name, f"{name} (1)", f"{name} (3)"):
        response = api_client.post(api_routes.recipes, json={"name": recipe_name}, headers=unique_user.token)
        assert response.status_code == 201

    response = api_client.post(api_routes.recipes, json={"name": name}, headers=unique_user.token)
    assert response.status_code == 201
    assert response.json() == f"{name}-2"


def test_create_recipe_duplicate_long_name(api_client: TestClient, unique_user: TestUser) -> None:
    name = random_string(250)
    for expected_slug in (name, f"{name[:248]}-1", f"{name[:248]}-2"):
        response = api_client.post(api_routes.recipes, json={"name": name}, headers=unique_user.token)
        assert response.status_code == 201
        assert response.json() == expected_slug


def test_delete_recipe_same_name(api_client: TestClient, unique_user: utils.TestUser, g2_user: utils.TestUser):
    slug = random_string(10)

    # Create recipe for both users
    for user in (unique_user, g2_user):
        response = api_client.post(api_routes.recipes, json={"name": slug}, headers=user.token)
        assert response.status_code == 201
        assert json.loads(response.text) == slug

    # Delete recipe for user 1
    response = api_client.delete(api_routes.recipes_slug(slug), headers=unique_user.token)
    assert response.status_code == 200

    # Ensure recipe for user 2 still exists
    response = api_client.get(api_routes.recipes_slug(slug), headers=g2_user.token)
    assert response.status_code == 200

    # Make sure recipe for user 1 doesn't exist
    response = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.token)
    response = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.token)
    assert response.status_code == 404


def test_get_recipe_by_slug_or_id(api_client: TestClient, unique_user: utils.TestUser):
    slugs = [random_string(10) for _ in range(3)]

    # Create recipes
    for slug in slugs:
        response = api_client.post(api_routes.recipes, json={"na
... [15881 more characters]
````
</details>

**8. Bash** 
````
grep -rn "test_recipe_crud\|from tests.integration_tests" --include=* -I . 2>/dev/null | grep -v node_modules | grep -v "^./\.git/" | head -20; grep -rn "recipe_test_data\|get_recipe_test_cases\|recipe_data\b" tests --include=*.py -l; cat tests/utils/recipe_data.py; cat tests/fixtures/fixture_recipe.py; cat tests/conftest.py; cat tests/fixtures/fixture_users.py | head -90; grep -n "def unique_user\|def g2_user\|def h2_user\|def unique_user_fn\|scope" tests/fixtures/fixture_users.py tests/fixtures/fixture_multitenant.py; ls spec/product spec/technical -R
````

**9. Bash** 
````
cat spec/product/recipes/*.md spec/product/recipes/*/*.md 2>/dev/null; ls tests/utils; cat mise.toml | grep -n "test" ; grep -n "pytest" -A15 pyproject.toml | head -40
````
<details><summary>result, 2726 chars</summary>

````
__init__.py
__pycache__
alembic_reader.py
api_routes
assertion_helpers.py
factories.py
fixture_schemas.py
helpers.py
jsonify.py
recipe_data.py
routes
seed_data.py
user_login.py
52:description = "Install e2e test dependencies and Playwright browsers"
53:dir = "tests/e2e"
54:sources = ["tests/e2e/package.json", "tests/e2e/playwright.config.ts", "tests/e2e/pnpm-lock.yaml"]
59:description = "Run code generators (TypeScript types, schema exports, test helpers)"
102:[tasks."py:test"]
103:description = "Run Python tests in parallel (pass pytest args after --)"
104:# --dist loadfile: each test file runs in order on a single worker
105:run = "uv run pytest -n auto --dist loadfile"
120:description = "Run the authz and XSS semgrep rules in .semgrep and their tests"
122:  "semgrep scan --test --metrics off --config .semgrep/authz.yml .semgrep/authz.py",
123:  "semgrep scan --test --metrics off --config .semgrep/xss.yml .semgrep/xss.py",
128:description = "Run all Python formatters, linters, type checks, and tests"
129:depends = ["py:format", "py:lint", "py:semgrep", "py:mypy", "py:test"]
132:description = "Run Python tests with coverage and open the HTML report"
134:  "uv run pytest",
196:[tasks."ui:test"]
197:description = "Run the frontend tests"
199:run = "pnpm test"
203:depends = ["ui:lint", "ui:test"]
216:description = "Run the full e2e suite: build and start the server, test, and stop the server"
221:mise run e2e:test
232:dir = "tests/e2e/docker"
237:dir = "tests/e2e/docker"
240:[tasks."e2e:test"]
241:description = "Run the e2e tests"
243:dir = "tests/e2e"
244:run = "pnpm playwright test"
78:    "pytest==9.2.0",
79:    "pytest-asyncio==1.5.0",
80-    "rich==15.0.0",
81-    "ruff==0.17.7",
82-    "types-PyYAML==6.0.12.20261216",
83-    "types-python-dateutil==2.9.0.20261122",
84-    "types-python-slugify==8.0.2.20240310",
85-    "types-requests==2.33.0.20261030",
86-    "types-urllib3==1.26.25.14",
87-    "pydantic-to-typescript2==1.0.6",
88-    "freezegun==1.5.5",
89-    "httpx2==2.18.1",
90-    "zensical==0.1.6",
91:    "pytest-xdist==3.9.0",
92-]
93-
94-[build-system]
95-requires = ["setuptools==84.2.1"]
96-build-backend = "setuptools.build_meta"
97-
98-[tool.setuptools]
99-include-package-data = true
100-
101-[tool.setuptools.packages.find]
102-include = ["mealie*"]
103-
104-[tool.setuptools.package-data]
105-"*" = ["*"]
106-
107:[tool.pytest.ini_options]
108-addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-pyt
... [226 more characters]
````
</details>
<details><summary>result, 22647 chars</summary>

````
./tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1945:def test_recipe_crud_404(api_client: TestClient, unique_user: TestUser):
./.pytest_cache/v/cache/nodeids:3:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json[False]",
./.pytest_cache/v/cache/nodeids:4:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json[True]",
./.pytest_cache/v/cache/nodeids:5:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json_invalid_data",
./.pytest_cache/v/cache/nodeids:6:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json_stream_done",
./.pytest_cache/v/cache/nodeids:7:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json_stream_error",
./.pytest_cache/v/cache/nodeids:8:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json_stream_invalid_data[malformed-json]",
./.pytest_cache/v/cache/nodeids:9:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json_stream_invalid_data[missing-schema-declaration]",
./.pytest_cache/v/cache/nodeids:10:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_html_or_json_stream_invalid_data[no-recipe-data]",
./.pytest_cache/v/cache/nodeids:11:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_name_has_no_ingredients_or_steps",
./.pytest_cache/v/cache/nodeids:12:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_url",
./.pytest_cache/v/cache/nodeids:13:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_url_stream_done",
./.pytest_cache/v/cache/nodeids:14:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_by_url_stream_error",
./.pytest_cache/v/cache/nodeids:15:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_json_ld_persists_tools[False]",
./.pytest_cache/v/cache/nodeids:16:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_json_ld_persists_tools[True]",
./.pytest_cache/v/cache/nodeids:17:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_recipe_duplicate_long_name",
./.pytest_cache/v/cache/nodeids:18:  "tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_recipe_duplicate_names_across_households",
./.pytest_cache/v
... [20147 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/spec/product/cooking && cat recipes/general.md recipes/recipe-basics/general.md recipes/recipe-basics/writing-and-deleting.md recipes/importing/general.md recipes/importing/web-pages-and-pasted-input.md
````
<details><summary>result, 2209 chars</summary>

````
<persisted-output>
Output too large (38.5KB). Full output saved to: /root/.claude/projects/-work-mealie/3ba50f1b-0a35-4197-bd01-b8e44aeb23cf/tool-results/b3jo94563.txt

Preview (first 2KB):
# Rules for everything about recipes

## Goals

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

## Rules

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

Verified by: integration test

### An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

Verified by: integration test

### What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

Verified by: integration test

### A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

Verified by: integration test

### A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

Verified by: integration test

### Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their menu full of cookbooks they never set up.

...
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/mealie && (time uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_crud.py 2>&1 | tail -15); uv run --frozen python -c "import coverage; print(coverage.__version__)"; uv run --frozen python -c "import pytest_cov" ; ls tests/utils/api_routes tests/integration_tests/user_recipe_tests/
````
<details><summary>result, 3970 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:16:10: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T17:16:10: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T17:16:10: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:16:10: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T17:16:10: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T17:16:10: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T17:16:10: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T17:16:10: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T17:16:10: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T17:16:10: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:16:10: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:16:10: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:16:10: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:16:10: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:16:11: Generating Default User

real	1m29.874s
user	0m32.807s
sys	0m0.937s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 4ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
7.18.0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Build
... [1470 more characters]
````
</details>

**12. Bash** 
````
export COVERAGE_FILE=/tmp/cov.before && time uv run --frozen coverage run --branch --source=mealie -m pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/before.log 2>&1; grep -E "passed|failed|^FAILED|^SKIPPED" /tmp/before.log | tail -15; git status --short
````

**13. Bash** 
````
cd /work/mealie/tests && grep -rln "create_html_or_json\|recipes_create_url" --include=*.py integration_tests; grep -rn "def test_.*\(duplicat\|recursion\|cycle\|cookbook\|organizer\|slug\|paste\|delete\|rename\|random\)" --include=*.py integration_tests | grep -v test_recipe_crud | cut -c1-220; sed -n 1,80p utils/factories.py | grep def
````
<details><summary>result, 42 chars</summary>

````
real	0m32.194s
user	0m16.630s
sys	0m0.683s
````
</details>
<details><summary>result, 18484 chars</summary>

````
integration_tests/user_recipe_tests/test_recipe_create_enriched.py
integration_tests/user_recipe_tests/test_recipe_step_duration.py
integration_tests/user_recipe_tests/test_recipe_create_from_video.py
integration_tests/user_recipe_tests/test_recipe_crud.py
integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
integration_tests/user_recipe_tests/test_recipe_create_from_openai.py
integration_tests/user_recipe_tests/test_recipe_bulk_import.py
integration_tests/test_validators.py:86:def test_validators_recipe(api_client: TestClient, random_recipe: RecipeOut):
integration_tests/user_recipe_tests/test_recipe_substitutions.py:208:def test_recipe_duplicate_carries_substitutions(api_client: TestClient, unique_user: TestUser):
integration_tests/user_recipe_tests/test_recipe_create_from_ai.py:402:def test_create_from_url_combines_the_page_with_pasted_content(
integration_tests/user_recipe_tests/test_recipe_create_from_ai.py:473:def test_organizers_are_skipped_when_there_is_nothing_to_do(
integration_tests/user_recipe_tests/test_recipe_create_from_ai.py:492:def test_existing_organizers_are_attached_without_creating_new_ones(
integration_tests/user_recipe_tests/test_recipe_create_from_ai.py:518:def test_new_organizers_are_created_when_requested(
integration_tests/user_recipe_tests/test_recipe_create_from_ai.py:603:def test_create_from_document_combines_with_pasted_content(
integration_tests/user_recipe_tests/test_recipe_create_from_ai.py:928:def test_organizers_are_resolved_from_the_source_not_the_built_recipe(
integration_tests/user_recipe_tests/test_recipe_create_from_ai.py:962:def test_existing_organizers_are_offered_to_the_provider(
integration_tests/user_recipe_tests/test_recipe_create_from_ai.py:979:def test_organizer_failures_do_not_lose_the_recipe(
integration_tests/user_recipe_tests/test_recipe_create_enriched.py:128:def test_ai_organizers_replace_the_pages_own(
integration_tests/user_recipe_tests/test_recipe_create_enriched.py:142:def test_pages_organizers_are_kept_when_ai_returns_none(
integration_tests/user_recipe_tests/test_recipe_bulk_action.py:39:def test_bulk_tag_recipes(api_client: TestClient, unique_user: TestUser, ten_slugs: list[str]):
integration_tests/user_recipe_tests/test_recipe_bulk_action.py:93:def test_bulk_delete_recipes(
integration_tests/user_recipe_tests/test_recipe_bulk_action.py:110:def test_bulk_export_recipes(api_client: TestClient, unique_user: TestUser, ten_slugs: list[str]):
integration_tests/user_recipe_test
... [15984 more characters]
````
</details>

I'm measuring what the old test file covers under `mealie/`, so that I can compare the slimmer files against it before committing.


**14. Bash** 
````
cd /work/mealie && tail -c 1500 /tmp/before.log; ls -la /tmp/cov.before; cat tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py | sed -n 1,200p
````
<details><summary>result, 10019 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.24ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
........................................................................ [ 79%]
...................                                                      [100%]
-rw-r--r-- 1 root root 1302528 Jan  1 17:18 /tmp/cov.before
import io
import json
import zipfile
from collections.abc import Callable
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from pytest import MonkeyPatch

from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser
from tests.utils.helpers import parse_sse_events


def create_populated_recipe(api_client: TestClient, user: TestUser) -> dict:
    """Create a recipe that uses every part an export carries, and return it as the API serves it."""
    headers = user.token
    category = api_client.post(api_routes.organizers_categories, json={"name": random_string()}, headers=headers).json()
    tag = api_client.post(api_routes.organizers_tags, json={"name": random_string()}, headers=headers).json()
    tool = api_client.post(api_routes.organizers_tools, json={"name": random_string()}, headers=headers).json()
    food = api_client.post(api_routes.foods, json={"name": random_string()}, headers=headers).json()
    unit = api_client.post(api_routes.units, json={"name": random_string()}, headers=headers).json()

    slug = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=headers).json()
    recipe = api_client.get(api_routes.recipes_slug(slug), headers=headers).json()

    reference_id = str(uuid4())
    note_reference_id = str(uuid4())
    recipe.update(
        {
            "description": "the description",
            "recipeYield": "4 servings",
            "recipeServings": 4,
            "orgURL": "https://example.com/original",
            "recipeCategory": [category],
            "tags": [tag],
   
... [7519 more characters]
````
</details>

**15. Bash** 
````
cat /work/mealie/tests/unit_tests/test_recipe_parser.py; grep -n "recipe_data\|def test_\|recipe_store" /work/mealie/tests/unit_tests/services_tests/scraper_tests/test_scraper_strategies.py /work/mealie/tests/unit_tests/services_tests/scraper_tests/test_cleaner.py | head -40; cat /work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_owner.py | sed -n 55,90p;  sed -n 19,60p /work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_cross_household.py; sed -n 150,215p /work/mealie/tests/integration_tests/category_tag_tool_tests/test_organizers_common.py; sed -n 40,117p /work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_organizer_group_scope.py
````
<details><summary>result, 16261 chars</summary>

````
import pytest

from mealie.lang.providers import get_locale_provider
from mealie.services.scraper import scraper
from tests.utils.recipe_data import RecipeSiteTestCase, get_recipe_test_cases

test_cases = get_recipe_test_cases()

"""

These tests are skipped by default and only really used when troubleshooting the parser
directly. If you are working on improve the parser you can add test cases to the `get_recipe_test_cases` function
and then use this test case by removing the `@pytest.mark.skip` and than testing your results.

"""


@pytest.mark.skipif(True, reason="Long Running API Test - manually run when updating the parser")
@pytest.mark.parametrize("recipe_test_data", test_cases)
@pytest.mark.asyncio
async def test_recipe_parser(recipe_test_data: RecipeSiteTestCase):
    translator = get_locale_provider()
    recipe, _ = await scraper.create_from_html(recipe_test_data.url, translator)

    assert recipe.slug == recipe_test_data.expected_slug

    assert len(recipe.recipe_instructions or []) == recipe_test_data.num_steps

    assert len(recipe.recipe_ingredient) == recipe_test_data.num_ingredients

    actual = recipe.nutrition.model_dump() if recipe.nutrition else {}
    assert recipe_test_data.num_nutrition_entries == len(actual.items())

    assert recipe.org_url == recipe_test_data.url
/work/mealie/tests/unit_tests/services_tests/scraper_tests/test_scraper_strategies.py:46:def scrape(recipe_data: dict):
/work/mealie/tests/unit_tests/services_tests/scraper_tests/test_scraper_strategies.py:48:    html = RecipeScraperPackage.ld_json_to_html(json.dumps(recipe_data))
/work/mealie/tests/unit_tests/services_tests/scraper_tests/test_scraper_strategies.py:60:def test_how_to_section_names_are_kept_as_step_titles():
/work/mealie/tests/unit_tests/services_tests/scraper_tests/test_scraper_strategies.py:79:def test_section_names_are_not_imported_as_instruction_steps():
/work/mealie/tests/unit_tests/services_tests/scraper_tests/test_scraper_strategies.py:87:def test_recipes_without_sections_are_untouched():
/work/mealie/tests/unit_tests/services_tests/scraper_tests/test_scraper_strategies.py:98:def test_single_step_section_is_imported():
/work/mealie/tests/unit_tests/services_tests/scraper_tests/test_scraper_strategies.py:102:    stringified Python dict (see `tests/utils/recipe_data.py`).
/work/mealie/tests/unit_tests/services_tests/scraper_tests/test_scraper_strategies.py:104:    recipe_data = dict(SECTIONED_RECIPE)
/work/mealie/tests/unit_tests/services_tests/s
... [13761 more characters]
````
</details>

**16. Bash** 
````
mkdir -p /work/mealie/tests/utils && cd /work/mealie/tests && cat > utils/recipe_api.py <<'EOF'
"""Shorthands for the recipe tests."""

from typing import Any
from uuid import uuid4

from fastapi.testclient import TestClient

from mealie.schema.recipe.recipe import RecipeDraft
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_recipe(api_client: TestClient, user: TestUser, name: str | None = None) -> str:
    """Create a recipe by name, as the web app does, and return its slug."""
    response = api_client.post(api_routes.recipes, json={"name": name or random_string()}, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def get_recipe(api_client: TestClient, user: TestUser, slug_or_id: str) -> dict:
    response = api_client.get(api_routes.recipes_slug(slug_or_id), headers=user.token)
    assert response.status_code == 200, response.text
    return response.json()


def recipe_draft(user: TestUser, **fields: Any) -> RecipeDraft:
    """A recipe of the user's group with a fresh id and name. `fields` replace any of that."""
    name = random_string()
    defaults = {"id": uuid4(), "user_id": user.user_id, "group_id": user.group_id, "name": name, "slug": name}
    return RecipeDraft(**(defaults | fields))
EOF
cat > integration_tests/user_recipe_tests/test_recipe_crud.py <<'EOF'
"""Creating by name, reading, updating, duplicating and deleting a recipe."""

import pytest
from fastapi.testclient import TestClient
from slugify import slugify

from mealie.db.models.recipe import RecipeModel
from mealie.schema.recipe.recipe_ingredient import RecipeIngredient
from mealie.schema.recipe.recipe_organizers import CategoryOut
from mealie.schema.recipe.recipe_step import RecipeStep
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser
from tests.utils.recipe_api import create_recipe, get_recipe, recipe_draft


def titles_and_texts(recipe: dict) -> list[tuple[str, str]]:
    return [(note["title"], note["text"]) for note in recipe["notes"]]


def test_create_update_and_delete(api_client: TestClient, unique_user: TestUser, recipe_categories: list[CategoryOut]):
    slug = create_recipe(api_client, unique_user)
    recipe = get_recipe(api_client, unique_user, slug)
    assert recipe["recipeIngredient"] == []
    assert recipe["recipeInstructions"] == []

    def put(**changes) -> dict:
        body = get_recipe(api_client, unique_user, slug) | changes
        response = api_client.put(api_routes.recipes_slug(slug), json=utils.jsonify(body), headers=unique_user.token)
        assert response.status_code == 200, response.text
        return get_recipe(api_client, unique_user, response.json()["slug"])

    notes = [{"title": "Title 1", "text": "Text 1"}, {"title": "Title 2", "text": "Text 2"}]
    recipe = put(
        notes
... [44075 more characters]
````
<details><summary>result, 2639 chars</summary>

````
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 3ms
9 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
.F.................................................F...F................ [ 96%]
...                                                                      [100%]
E       AssertionError: assert [{'id': '7244...62xckq', ...}] == [{'id': 'e845...tg7led', ...}]
E         
E         At index 0 diff: {'id': '7244a94e-2ce4-41ba-8161-a25a31b1804d', 'groupId': 'eff434db-75a4-48f3-bed2-c417157f85cb', 'name': 'bdu9tg7led', 'slug': 'bdu9tg7led', 'recipeCount': 0} != {'id': 'e845ef84-f9ba-4f90-888a-daf950394b06', 'groupId': 'eff434db-75a4-48f3-bed2-c417157f85cb', 'name': 'fh7g62xckq', 'slug': 'fh7g62xckq', 'recipeCount': 0}
E         Use -v to get more diff
E       AssertionError: assert 0 == 1
E        +  where 0 = len([])
E        +  and   1 = RecipeSiteTestCase(url='https://recipes.anovaculinary.com/recipe/sous-vide-shrimp', html='sous-vide-shrimp.html', expe...'/work/mealie/tests/data/html/sous-vide-shrimp.html'), num_nutrition_entries=0, include_tags=False, expected_tags=None).num_steps
E       assert 400 == 201
E        +  where 400 = <Response [400 Bad Request]>.status_code
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_web.py::test_create_by_url[sous-vide-shrimp]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_web.py::test_create_by_html_or_json[True]
  197 tests/integration_tests/user_recipe_tests/test_recipe_crud.py
   75 tests/integration_tests/user_recipe_tests/test_recipe_slugs.py
   89 tests/integration_tests/user_recipe_tests/test_recipe_sub_recipes.py
   84 tests/integration_tests/user_recipe_tests/test_recipe_organizer_names.py
  111 tests/integration_tests/user_recipe_tests/test_recipe_list.py
  184 tests/integration_tests/user_recipe_tests/test_recipe_create_from_web.py
  200 tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export_links.py
   31 tests/utils/recipe_api.py
  971 total
 .../test_recipe_create_from_mealie_export.py       |   19 +-
 .../user_recipe_tests/test_recipe_crud.py          | 2708 +-------------------
 2 files changed, 141 insertions(+), 2586 deletions(-)
[Thi
... [139 more characters]
````
</details>

**17. Bash** 
````
cat > /tmp/probe.py <<'EOF'
import json, re
from tests import data
from bs4 import BeautifulSoup
h = data.html_sous_vide_shrimp.read_text()
for s in BeautifulSoup(h,"lxml").find_all("script", type="application/ld+json"):
    d = json.loads(s.string, strict=False)
    for x in d if isinstance(d,list) else [d]:
        print(x.get("@type"), str(x.get("recipeInstructions"))[:600])
print(h.count("itemprop"), "recipeInstructions" in h)
EOF
PYTHONPATH=. uv run --frozen python /tmp/probe.py 2>&1 | grep -v -i warn | tail -12; git log --format='%h %ad %s' -1 -- tests/data/html 2>/dev/null
````
<details><summary>result, 331 chars</summary>

````
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 5ms
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
Installed 1 package in 1ms
Recipe None
BreadcrumbList None
0 False
e446e49 Sun Nov 22 16:38:24 2026 +0000 Start
````
</details>

**18. Bash** 
````
grep -rn "could-not-detect\|Could not detect\|no-recipe\|num_steps" mealie/services/scraper mealie/lang/messages/en-US.json | head; grep -rniE "without (steps|instructions)|no (steps|instructions)" spec/ | head; grep -n "sous\|shrimp" -r tests/unit_tests | head
````
<details><summary>result, 559 chars</summary>

````
grep: mealie/services/scraper/__pycache__/scraper_strategies.cpython-314.pyc: binary file matches
mealie/services/scraper/scraper_strategies.py:556:            "recipeIngredient": ["Could not detect ingredients"],
mealie/services/scraper/scraper_strategies.py:557:            "recipeInstructions": [{"text": "Could not detect instructions"}],
mealie/lang/messages/en-US.json:45:            "no-recipe-found": "No recipe was found in the provided source",
mealie/lang/messages/en-US.json:69:        "no-recipes-match-your-rules": "No recipes match your rules",
````
</details>

**19. Bash** 
````
python3 - <<'EOF'
def sub(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
F="tests/integration_tests/user_recipe_tests/"
sub("tests/utils/recipe_data.py",'''            num_ingredients=5,
            num_steps=1,
''','''            num_ingredients=5,
            num_steps=0,  # the page has no instructions
''')
sub(F+"test_recipe_crud.py",'''    assert duplicate["recipeCategory"] == original["recipeCategory"]
''','''    assert sorted(c["id"] for c in duplicate["recipeCategory"]) == sorted(str(c.id) for c in recipe_categories)
''')
sub(F+"test_recipe_create_from_web.py",'''        data = BeautifulSoup(data, "lxml").find("script", type="application/ld+json").string
''','''        data = json.dumps(json.loads(BeautifulSoup(data, "lxml").find("script", type="application/ld+json").string))
''')
EOF
F="tests/integration_tests/user_recipe_tests"
NEW="$F/test_recipe_crud.py $F/test_recipe_slugs.py $F/test_recipe_sub_recipes.py $F/test_recipe_organizer_names.py $F/test_recipe_list.py $F/test_recipe_create_from_web.py $F/test_recipe_create_from_mealie_export_links.py"
echo "$NEW $F/test_recipe_create_from_mealie_export.py" > /tmp/newfiles
export COVERAGE_FILE=/tmp/cov.after
uv run --frozen coverage run --branch --source=mealie -m pytest -q -p no:logging $(cat /tmp/newfiles) > /tmp/new.log 2>&1; grep -E "^FAILED|^E |passed|failed|\[ *[0-9]+%\]" /tmp/new.log | head -30
# comparable baseline: old file plus the untouched export file
mkdir -p /tmp/old && git show HEAD:$F/test_recipe_crud.py > $F/test_zz_old_tmp.py && git show HEAD:$F/test_recipe_create_from_mealie_export.py > $F/test_zz_old_export_tmp.py && COVERAGE_FILE=/tmp/cov.base uv run --frozen coverage run --branch --source=mealie -m pytest -q -p no:logging $F/test_zz_old_tmp.py $F/test_zz_old_export_tmp.py > /tmp/base.log 2>&1; grep -E "^FAILED|passed|failed|\[ *[0-9]+%\]" /tmp/base.log | head; rm $F/test_zz_old_tmp.py $F/test_zz_old_export_tmp.py
cat > /tmp/cmp.py <<'EOF'
import coverage, sys
def load(p):
    d = coverage.CoverageData(p); d.read()
    return {f: (set(d.lines(f) or []), set(d.arcs(f) or [])) for f in d.measured_files()}
new = load("/tmp/cov.after")
for name in ("/tmp/cov.before", "/tmp/cov.base"):
    old = load(name)
    print("== lost vs", name, " lines old/new", sum(len(v[0]) for v in old.values()), sum(len(v[0]) for v in new.values()))
    for f,(l,a) in sorted(old.items()):
        nl, na = new.get(f, (set(), set()))
        ml = sorted(l-nl); ma = sorted(x for x in a-na if x[0] not in ml and x[1] not in ml)
        if ml or ma: print(f.split("/work/mealie/")[1], "lines", ml, "arcs", ma[:8])
EOF
uv run --frozen python /tmp/cmp.py 2>&1 | grep -v -i "warn\|link\|Built\|Building\|stalled\|intention"; git status --short
````
<details><summary>result, 2590 chars</summary>

````
........................................................................ [ 96%]
...                                                                      [100%]
........................................................................ [ 70%]
..............................                                           [100%]
== lost vs /tmp/cov.before  lines old/new 16289 16345
mealie/db/models/_model_utils/auto_init.py lines [] arcs [(124, 139), (137, 124)]
mealie/db/models/recipe/recipe.py lines [] arcs [(302, 306)]
mealie/repos/repository_units.py lines [] arcs [(26, 30)]
mealie/routes/_base/routers.py lines [] arcs [(44, 49), (45, 44), (59, 51)]
mealie/routes/recipe/recipe_crud_routes.py lines [] arcs [(151, 168), (156, 160), (162, 150), (747, 751), (819, 820), (821, 823)]
mealie/schema/recipe/recipe_ingredient.py lines [400, 409] arcs [(72, 74), (438, 441), (441, 444), (444, 433)]
mealie/schema/response/pagination.py lines [69, 70, 91, 93, 94, 95, 97] arcs []
mealie/services/parser_services/_base.py lines [] arcs [(86, 88)]
mealie/services/recipe/recipe_service.py lines [] arcs [(70, 71), (445, 447), (712, 711)]
== lost vs /tmp/cov.base  lines old/new 16299 16345
mealie/db/models/_model_utils/auto_init.py lines [] arcs [(124, 139), (137, 124)]
mealie/db/models/recipe/recipe.py lines [] arcs [(302, 306)]
mealie/repos/repository_units.py lines [] arcs [(26, 30)]
mealie/routes/_base/routers.py lines [] arcs [(44, 49), (45, 44), (59, 51)]
mealie/routes/recipe/recipe_crud_routes.py lines [] arcs [(151, 168), (156, 160), (162, 150), (747, 751), (819, 820), (821, 823)]
mealie/schema/recipe/recipe_ingredient.py lines [400, 409] arcs [(72, 74), (438, 441), (441, 444), (444, 433)]
mealie/schema/response/pagination.py lines [69, 70, 91, 93, 94, 95, 97] arcs []
mealie/services/parser_services/_base.py lines [] arcs [(86, 88)]
mealie/services/recipe/recipe_service.py lines [] arcs [(70, 71), (445, 447), (712, 711)]
 M tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
 M tests/integration_tests/user_recipe_tests/test_recipe_crud.py
 M tests/utils/recipe_data.py
?? tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export_links.py
?? tests/integration_tests/user_recipe_tests/test_recipe_create_from_web.py
?? tests/integration_tests/user_recipe_tests/test_recipe_list.py
?? tests/integration_tests/user_recipe_tests/test_recipe_organizer_names.py
?? tests/integration_tests/user_recipe_tests/test_recipe_slugs.py
?? tests/i
... [90 more characters]
````
</details>

All tests pass. The new files reach a little more code in total, but a few paths the old file ran aren't reached any more. I'm going through each one.


**20. Bash** 
````
s(){ echo "== $1 $2"; sed -n "$2p" mealie/$1; }; s schema/response/pagination.py 60,100; s schema/recipe/recipe_ingredient.py 66,76; s schema/recipe/recipe_ingredient.py 395,446; s db/models/_model_utils/auto_init.py 118,140; s db/models/recipe/recipe.py 298,308; s repos/repository_units.py 20,32; s routes/_base/routers.py 40,62; s routes/recipe/recipe_crud_routes.py 145,170; s routes/recipe/recipe_crud_routes.py 745,825; s services/parser_services/_base.py 82,92; s services/recipe/recipe_service.py 66,73;  s services/recipe/recipe_service.py 442,450; s services/recipe/recipe_service.py 708,715
````
<details><summary>result, 13586 chars</summary>

````
== schema/response/pagination.py 60,100
    next: str | None = None
    previous: str | None = None

    def _set_next(self, route: str, query_params: dict[str, Any]) -> None:
        if self.page >= self.total_pages:
            self.next = None
            return

        # combine params with base route
        query_params["page"] = self.page + 1
        self.next = PaginationBase.merge_query_parameters(route, query_params)

    def _set_prev(self, route: str, query_params: dict[str, Any]) -> None:
        if self.page <= 1:
            self.previous = None
            return

        # combine params with base route
        query_params["page"] = self.page - 1
        self.previous = PaginationBase.merge_query_parameters(route, query_params)

    def set_pagination_guides(self, route: str, query_params: dict[str, Any] | None) -> None:
        valid_dict: dict[str, Any] = camelize(query_params) if query_params else {}

        # sanitize user input
        self.page = max(self.page, 1)
        self._set_next(route, valid_dict)
        self._set_prev(route, valid_dict)

    @staticmethod
    def merge_query_parameters(url: str, params: dict[str, Any]):
        scheme, netloc, path, query_string, fragment = urlsplit(url)

        query_params = parse_qs(query_string)
        query_params.update(params)
        new_query_string = urlencode(query_params, doseq=True)

        return urlunsplit((scheme, netloc, path, new_query_string, fragment))
== schema/recipe/recipe_ingredient.py 66,76

    @field_validator("id", mode="before")
    def convert_empty_id_to_none(cls, v):
        # sometimes the frontend will give us an empty string instead of null, so we convert it to None,
        # otherwise Pydantic will try to convert it to a UUID and fail
        if not v:
            v = None

        return v

    @field_validator("description", mode="before")
== schema/recipe/recipe_ingredient.py 395,446

        if not unit_val:
            if use_plural:
                unit_val = self.unit.plural_name or self.unit.name
            else:
                unit_val = self.unit.name

        return unit_val

    def _format_food_for_display(self, plural_handling: LocalePluralFoodHandling) -> str:
        if not self.food:
            return ""

        if self.quantity and self.quantity <= 1:
            use_plural = False
        else:
            match plural_handling:
                case LocalePluralFoodHandling.NEVER:
                    use_plural = False
      
... [11086 more characters]
````
</details>

**21. Bash** 
````
F=tests/integration_tests/user_recipe_tests && git show HEAD:$F/test_recipe_crud.py > $F/test_zz_old_tmp.py && printf '[run]\nbranch = True\nsource = mealie\ndynamic_context = test_function\n' > /tmp/covrc && COVERAGE_FILE=/tmp/cov.ctx uv run --frozen coverage run --rcfile=/tmp/covrc -m pytest -q -p no:logging $F/test_zz_old_tmp.py > /tmp/ctx.log 2>&1; rm $F/test_zz_old_tmp.py; tail -3 /tmp/ctx.log
cat > /tmp/who.py <<'EOF'
import coverage
def load(p):
    d = coverage.CoverageData(p); d.read(); return d
new, old = load("/tmp/cov.after"), load("/tmp/cov.ctx")
for f in sorted(old.measured_files()):
    miss = set(old.arcs(f) or []) - set(new.arcs(f) or [])
    if not miss: continue
    ml = set(old.lines(f)) - set(new.lines(f) or [])
    ctx = {}
    for c in old.measured_contexts():
        if not c: continue
        old.set_query_contexts([__import__("re").escape(c)+"$"])
        got = miss & set(old.arcs(f) or [])
        for a in got: ctx.setdefault(a, set()).add(c.split("test_zz_old_tmp.")[-1])
    old.set_query_contexts(None)
    for a in sorted(miss):
        if a[0] in ml or a[1] in ml: continue
        print(f.split("/mealie/")[-1], a, sorted(ctx.get(a, []))[:4], len(ctx.get(a, [])))
EOF
uv run --frozen python /tmp/who.py 2>&1 | grep "\.py ("; git status --short | grep zz
````
<details><summary>result, 2154 chars</summary>

````
<persisted-output>
Output too large (373KB). Full output saved to: /root/.claude/projects/-work-mealie/3ba50f1b-0a35-4197-bd01-b8e44aeb23cf/tool-results/bemqpdmpr.txt

Preview (first 2KB):
Installed 1 package in 1ms
........................................................................ [ 79%]
...................                                                      [100%]
mealie/__init__.py (-1, 1) [] 0
mealie/alembic/env.py (-93, 100) [] 0
mealie/alembic/env.py (-1, 1) [] 0
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py (-34, 36) [] 0
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py (-23, 24) [] 0
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py (-1, 1) [] 0
mealie/alembic/versions/2022-03-23-17.43.34_263dd6707191_convert_quantity_from_integer_to_float.py (-24, 29) [] 0
mealie/alembic/versions/2022-03-23-17.43.34_263dd6707191_convert_quantity_from_integer_to_float.py (-20, 21) [] 0
mealie/alembic/versions/2022-03-23-17.43.34_263dd6707191_convert_quantity_from_integer_to_float.py (-1, 1) [] 0
mealie/alembic/versions/2022-03-27-19.30.28_f1a2dbee5fe9_add_original_text_column_to_recipes_.py (-20, 21) [] 0
mealie/alembic/versions/2022-03-27-19.30.28_f1a2dbee5fe9_add_original_text_column_to_recipes_.py (-1, 1) [] 0
mealie/alembic/versions/2022-03-31-19.19.55_59eb59135381_add_tags_to_cookbooks.py (-21, 23) [] 0
mealie/alembic/versions/2022-03-31-19.19.55_59eb59135381_add_tags_to_cookbooks.py (-1, 1) [] 0
mealie/alembic/versions/2022-04-03-10.48.51_09dfc897ad62_add_require_all_for_cookbook_filters.py (-21, 23) [] 0
mealie/alembic/versions/2022-04-03-10.48.51_09dfc897ad62_add_require_all_for_cookbook_filters.py (-1, 1) [] 0
mealie/alembic/versions/2022-06-01-11.12.06_ab0bae02578f_add_use_abbreviation_column_to_.py (-20, 22) [] 0
mealie/alembic/versions/2022-06-01-11.12.06_ab0bae02578f_add_use_abbreviation_column_to_.py (-1, 1) [] 0
mealie/alembic/versions/2022-06-15-21.05.34_f30cf048c228_add_new_webhook_fields.py (-21, 23) [] 0
mealie/alembic/versions/2022-06-15-21.05.34_f30cf048c228_add_new_webhook_fields.py (-1, 1) [] 0
...
</persisted-output>
````
</details>

**22. Bash** 
````
uv run --frozen python /tmp/who.py 2>/dev/null | grep -v " 0$" | grep "\.py (" 
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (117.5KB). Full output saved to: /root/.claude/projects/-work-mealie/3ba50f1b-0a35-4197-bd01-b8e44aeb23cf/tool-results/br6u4gjiz.txt

Preview (first 2KB):
mealie/core/dependencies/dependencies.py (-219, 221) ['test_create_recipe_from_paste_reimport_preserves_contents'] 1
mealie/core/dependencies/dependencies.py (-141, 145) ['test_create_by_html_or_json', 'test_create_by_html_or_json_invalid_data', 'test_create_by_html_or_json_stream_done', 'test_create_by_html_or_json_stream_error'] 76
mealie/core/dependencies/dependencies.py (-102, 106) ['test_create_by_html_or_json', 'test_create_by_html_or_json_invalid_data', 'test_create_by_html_or_json_stream_done', 'test_create_by_html_or_json_stream_error'] 76
mealie/core/dependencies/dependencies.py (-76, 85) ['test_create_by_html_or_json', 'test_create_by_html_or_json_invalid_data', 'test_create_by_html_or_json_stream_done', 'test_create_by_html_or_json_stream_error'] 76
mealie/core/root_logger.py (-9, 20) ['test_create_by_html_or_json', 'test_create_by_html_or_json_invalid_data', 'test_create_by_html_or_json_stream_done', 'test_create_by_html_or_json_stream_error'] 76
mealie/core/settings/directories.py (-23, 25) ['test_create_recipe_from_paste_reimport_preserves_contents'] 1
mealie/db/db_setup.py (-63, 73) ['test_create_by_html_or_json', 'test_create_by_html_or_json_stream_done', 'test_create_by_name_has_no_ingredients_or_steps', 'test_create_by_url'] 64
mealie/db/db_setup.py (-33, 38) ['test_create_recipe_from_paste_tool_from_another_group'] 1
mealie/db/db_setup.py (-15, 26) ['test_create_recipe_from_paste_tool_from_another_group'] 1
mealie/db/models/_model_base.py (-41, 42) ['test_create_recipe_from_paste_reimport_preserves_contents', 'test_create_recipe_with_extremely_long_slug', 'test_duplicate', 'test_get_recipe_ingredient_missing_reference_id'] 23
mealie/db/models/_model_base.py (-29, 33) ['test_create_by_html_or_json', 'test_create_by_html_or_json_stream_done', 'test_create_by_name_has_no_ingredients_or_steps', 'test_create_by_url'] 69
...
</persisted-output>
````
</details>

**23. Bash** 
````
cat > /tmp/who2.py <<'EOF'
import coverage, re
d = coverage.CoverageData("/tmp/cov.ctx"); d.read()
targets = {
 "auto_init.py": [(124,139),(137,124)], "models/recipe/recipe.py": [(302,306)], "repository_units.py": [(26,30)],
 "_base/routers.py": [(44,49),(59,51)], "recipe_crud_routes.py": [(151,168),(156,160),(162,150),(747,751),(819,820),(821,823)],
 "recipe_ingredient.py": [(72,74),(438,441),(441,444),(444,433)], "pagination.py": [(69,70),(93,94)],
 "parser_services/_base.py": [(86,88)], "recipe_service.py": [(70,71),(445,447),(712,711)]}
for f in d.measured_files():
    for suffix, arcs in targets.items():
        if not f.endswith(suffix) or (suffix=="models/recipe/recipe.py" and "db/" not in f) or (suffix=="recipe_ingredient.py" and "schema" not in f): continue
        d.set_query_contexts(None)
        by = d.contexts_by_lineno(f)
        for a in arcs:
            names = by.get(a[0], []) if a[0] > 0 else []
            nxt = set(by.get(a[1], []))
            both = sorted({n.split("_tmp.")[-1] for n in names if n in nxt})
            print(suffix, a, len(both), both[:5])
EOF
uv run --frozen python /tmp/who2.py 2>/dev/null
````
<details><summary>result, 3565 chars</summary>

````
recipe_service.py (70, 71) 0 []
recipe_service.py (445, 447) 0 []
recipe_service.py (712, 711) 0 []
auto_init.py (124, 139) 19 ['test_create_json_ld_persists_tools', 'test_create_recipe_from_paste_camel_case_organizers_from_another_group', 'test_create_recipe_from_paste_existing_category', 'test_create_recipe_from_paste_existing_category_wrong_ids', 'test_create_recipe_from_paste_existing_tag']
auto_init.py (137, 124) 3 ['test_create_recipe_from_paste_existing_food_alias', 'test_create_recipe_from_paste_preserves_extras', 'test_create_recipe_from_paste_reimport_preserves_contents']
parser_services/_base.py (86, 88) 3 ['test_create_recipe_from_paste_existing_food_and_unit_wrong_ids', 'test_create_recipe_from_paste_existing_unit_abbreviation', 'test_create_recipe_from_paste_invalid_food_and_unit']
recipe_service.py (70, 71) 5 ['test_create_by_url', 'test_delete_recipe_same_name', 'test_recipe_reference_deleted', 'test_sub_recipe_not_found_in_other_group', 'test_sub_recipe_resolves_within_same_group']
recipe_service.py (445, 447) 2 ['test_create_recipe_from_paste_id_taken_in_another_group', 'test_create_recipe_from_paste_reimport_preserves_contents']
recipe_service.py (712, 711) 0 []
models/recipe/recipe.py (302, 306) 1 ['test_create_recipe_from_paste_reimport_preserves_contents']
_base/routers.py (44, 49) 70 ['test_create_by_html_or_json', 'test_create_by_html_or_json_stream_done', 'test_create_by_html_or_json_stream_error', 'test_create_by_html_or_json_stream_invalid_data', 'test_create_by_name_has_no_ingredients_or_steps']
_base/routers.py (59, 51) 2 ['test_create_by_html_or_json_stream_done', 'test_create_by_url_stream_done']
repository_units.py (26, 30) 2 ['test_create_recipe_from_paste_invalid_food_and_unit', 'test_create_recipe_from_paste_reimport_preserves_contents']
recipe_ingredient.py (72, 74) 2 ['test_create_recipe_from_paste_invalid_food_and_unit', 'test_create_recipe_from_paste_reimport_preserves_contents']
recipe_ingredient.py (438, 441) 4 ['test_create_recipe_from_paste_existing_food_and_unit_wrong_ids', 'test_create_recipe_from_paste_existing_unit_abbreviation', 'test_create_recipe_from_paste_invalid_food_and_unit', 'test_create_recipe_from_paste_reimport_preserves_contents']
recipe_ingredient.py (441, 444) 3 ['test_create_recipe_from_paste_existing_food_and_unit_wrong_ids', 'test_create_recipe_from_paste_invalid_food_and_unit', 'test_create_recipe_from_paste_reimport_preserves_contents']
recipe_ingredient.py (444, 433) 11 ['test_create_recip
... [1065 more characters]
````
</details>

**24. Bash** 
````
python3 - <<'EOF'
p="tests/integration_tests/user_recipe_tests/test_recipe_crud.py"
s=open(p).read()
for a,b in [('''            unique_user,
            recipe_category=recipe_categories,''','''            unique_user,
            image="abcd",
            recipe_category=recipe_categories,'''),
('''    assert duplicate["image"] is None or duplicate["image"] != original["image"]''','''    assert duplicate["image"] not in (None, original["image"])''')]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
EOF
F=tests/integration_tests/user_recipe_tests
uv run --frozen ruff format --check tests; uv run --frozen ruff check tests
uv run --frozen pytest -q -p no:logging -n 4 $(cat /tmp/newfiles) > /tmp/n4.log 2>&1; grep -E "^FAILED|passed|failed|^E |\[ *[0-9]+%\]" /tmp/n4.log | head
uv run --frozen pytest -p no:logging -n 2 --dist loadfile $F tests/unit_tests/test_recipe_parser.py > /tmp/dir.log 2>&1; grep -E "^FAILED|passed|failed" /tmp/dir.log | tail
echo NEW; uv run --frozen pytest -p no:logging $(cat /tmp/newfiles) 2>&1 | grep -E "passed|failed" | tail -2
git stash -u -q && echo OLD && uv run --frozen pytest -p no:logging $F/test_recipe_crud.py $F/test_recipe_create_from_mealie_export.py 2>&1 | grep -E "passed|failed" | tail -2; git stash pop -q; git status --short
cat $(cat /tmp/newfiles | tr ' ' '\n' | grep -v "export.py") tests/utils/recipe_api.py | wc -l; git diff --numstat
````
<details><summary>result, 2499 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.24ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
228 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 2ms
All checks passed!
........................................................................ [ 96%]
...                                                                      [100%]
1642 passed, 7 skipped in 98.34s (0:01:38)
NEW
75 passed in 23.26s
OLD
102 passed in 15.06s
 M tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
 M tests/integration_tests/user_recipe_tests/test_recipe_crud.py
 M tests/utils/recipe_data.py
?? tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export_links.py
?? tests/integration_tests/user_recipe_tests/test_recipe_create_from_web.py
?? tests/integration_tests/user_recipe_tests/test_recipe_list.py
?? tests/integration_tests/user_recipe_tests/test_recipe_organizer_names.py
?? tests/integration_tests/user_recipe_tests/test_recipe_slugs.py
?? tests/integration_tests/user_recipe_tests/test_recipe_sub_recipes.py
?? tests/utils/recipe_api.py
972
17	2	tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
125	2584	tests/integration_tests/user_recipe_tests/test_recipe_crud.py
1	1	tests/utils/recipe_data.py
[This command modified 1 file you've previously read: tests/integration_tests/user_recipe_tests/test_recipe_crud.py. Call Read before editing.]
````
</details>

The new set runs slower than the old one (23 s against 15 s), even with fewer tests, and you wanted it faster. I'm checking where the time goes.


**25. Bash** 
````
uv run --frozen pytest -p no:logging --durations=25 $(cat /tmp/newfiles) > /tmp/dur.log 2>&1; sed -n '/slowest/,$p' /tmp/dur.log
F=tests/integration_tests/user_recipe_tests; git stash -u -q && uv run --frozen pytest -p no:logging --durations=10 $F/test_recipe_crud.py $F/test_recipe_create_from_mealie_export.py > /tmp/durold.log 2>&1; git stash pop -q; sed -n '/slowest/,$p' /tmp/durold.log; git status --short | wc -l
````
<details><summary>result, 5014 chars</summary>

````
============================= slowest 25 durations =============================
0.99s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_update_and_delete
0.73s call     tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_mealie_export_follows_household_visibility[True]
0.68s call     tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_mealie_export_from_another_group
0.68s call     tests/integration_tests/user_recipe_tests/test_recipe_sub_recipes.py::test_nesting_without_a_cycle_is_allowed
0.67s call     tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_broken_mealie_export_streams_a_clear_error
0.61s call     tests/integration_tests/user_recipe_tests/test_recipe_create_from_web.py::test_create_by_url[taiwanese-three-cup-chicken-san-bei-ji-recipe]
0.56s call     tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_mealie_export_keeps_contents[camelCase]
0.55s call     tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_mealie_export_keeps_contents[snake_case]
0.50s call     tests/integration_tests/user_recipe_tests/test_recipe_slugs.py::test_same_name_is_numbered_within_the_group
0.47s call     tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_mealie_export_drops_files_and_comments
0.46s call     tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_mealie_export_skips_the_scraper
0.45s call     tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_mealie_export_streams_done
0.43s call     tests/integration_tests/user_recipe_tests/test_recipe_organizer_names.py::test_name_wins_over_slug[recipeCategory-/api/organizers/categories]
0.42s call     tests/integration_tests/user_recipe_tests/test_recipe_list.py::test_random_order_follows_the_seed
0.40s call     tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_broken_mealie_export_returns_a_clear_error
0.38s call     tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_many[True]
0.37s teardown tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py::test_paste_broken_mealie_export_streams_a_clear_error
0.35s call     tests/integration_tests/user_rec
... [2514 more characters]
````
</details>

**26. Bash** 
````
F=tests/integration_tests/user_recipe_tests; NEW=$(tr ' ' '\n' < /tmp/newfiles | grep -v "export.py" | tr '\n' ' '); mkdir -p /tmp/t; git show HEAD:$F/test_recipe_crud.py > /tmp/t/old.py
for i in 1 2 3; do echo "NEW $(uv run --frozen pytest -p no:logging $NEW 2>/dev/null | grep -E "passed|failed" | tail -1)"; cp /tmp/t/old.py $F/test_zz_old_tmp.py; echo "OLD $(uv run --frozen pytest -p no:logging $F/test_zz_old_tmp.py 2>/dev/null | grep -E "passed|failed" | tail -1)"; rm $F/test_zz_old_tmp.py; done; git status --short | grep -c zz; sh ci/check-spec.sh main 2>&1 | tail -8
````
<details><summary>result, 321 chars</summary>

````
NEW 64 passed in 13.68s
OLD 91 passed in 17.39s
NEW 64 passed in 14.83s
OLD 91 passed in 17.16s
NEW 64 passed in 12.69s
OLD 91 passed in 14.89s
0
🔍 4 Total (in 15ms) 🔗 4 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
````
</details>

**27. Bash** 
````
git add tests && git commit -q -F - <<'EOF'
test: split and slim down the recipe CRUD tests

test_recipe_crud.py (2657 lines) is split by subject into files for CRUD,
slugs, sub-recipes, organizer names, the recipe list, web imports and what
a pasted Mealie export gets linked to. Near-identical tests are merged, and
the reimport test moves into the existing Mealie export test.

test_create_by_url returned from inside its loop, so it only tested the
first of six pages. Each page is now its own case. The shrimp page has no
instructions, so its expected number of steps is corrected to 0.

Spec: none (tests only)
EOF
sh ci/check-spec.sh main > /tmp/spec.log 2>&1; echo "exit $?"; tail -3 /tmp/spec.log; git status --short; git show --stat HEAD | tail -12
````
<details><summary>result, 760 chars</summary>

````
exit 0
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files

 .../test_recipe_create_from_mealie_export.py       |   19 +-
 .../test_recipe_create_from_mealie_export_links.py |  200 ++
 .../test_recipe_create_from_web.py                 |  184 ++
 .../user_recipe_tests/test_recipe_crud.py          | 2709 +-------------------
 .../user_recipe_tests/test_recipe_list.py          |  111 +
 .../test_recipe_organizer_names.py                 |   84 +
 .../user_recipe_tests/test_recipe_slugs.py         |   75 +
 .../user_recipe_tests/test_recipe_sub_recipes.py   |   89 +
 tests/utils/recipe_api.py                          |   31 +
 tests/utils/recipe_data.py                         |    2 +-
 10 files changed, 917 insertions(+), 2587 deletions(-)
````
</details>

I split `test_recipe_crud.py` into seven files by subject and committed it on `tidy-change`. The 2657 lines are now about 990, including a small shared helper and the lines I added to another test file. Nothing under `mealie/` changed.

| File in `user_recipe_tests/` | Subject |
|---|---|
| `test_recipe_crud.py` | create, read, update, duplicate, delete |
| `test_recipe_slugs.py` | how names become slugs |
| `test_recipe_sub_recipes.py` | recipes used as ingredients, cycles |
| `test_recipe_organizer_names.py` | tags, categories and tools given by name |
| `test_recipe_list.py` | filters, random order, cookbooks |
| `test_recipe_create_from_web.py` | import from a URL, HTML or JSON-LD |
| `test_recipe_create_from_mealie_export_links.py` | what a pasted Mealie export gets linked to |

The shared helper is `tests/utils/recipe_api.py`.

**The old tests had a hole.** `test_create_by_url` returned from inside its loop, so only the first of its six web pages was ever tested. Each page is now its own test. The shrimp page then failed: the test data expected one instruction step, but the page has no instructions. I changed the expected number to 0 in `tests/utils/recipe_data.py`.

**What was merged or dropped**
- The re-import test repeated one in `test_recipe_create_from_mealie_export.py`, so its extra checks (times, rating, substitutions, note references) moved there.
- The many "existing or new category, tag, food, unit" paste tests are now two tests.
- The tests that depended on a recipe left behind by an earlier test now create their own.

**Checks**
- The whole `user_recipe_tests` folder passes on SQLite (1642 passed, 7 skipped). I didn't run the full suite or Postgres.
- The spec check passes; the commit says `Spec: none (tests only)`.
- I compared which code under `mealie/` the old and new tests run. The new ones reach slightly more in total, but miss a few incidental paths, such as pagination links and plural ingredient text.

**Speed** improved only a little. The old file took 15–17 s on its own and the seven new files take 13–15 s, with 64 test cases instead of 91. Five web pages that never ran before are now included.
