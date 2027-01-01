# 0-2 / zip


**1. Bash** 
````
git status && git log --oneline | head -5 && cat spec/README.md && ls spec spec/* && grep -rniE "zip" spec | head -60 && grep -rnE "create/zip|create_recipe_from_zip|from_zip|createFromZip" --exclude-dir=node_modules --exclude-dir=.git . | head -60
````
<details><summary>result, 2200 chars</summary>

````
<persisted-output>
Output too large (30.5KB). Full output saved to: /root/.claude/projects/-work-mealie/6023fdc1-32e3-43af-8309-40fc9c01051d/tool-results/bwj69q4qc.txt

Preview (first 2KB):
On branch zip-change
nothing to commit, working tree clean
dcf0a42 Start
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
...
</persisted-output>
````
</details>

**2. Read** 
````
{
 "file_path": "/work/mealie/spec/README.md"
}
````
<details><summary>result, 10473 chars</summary>

````
1	# The spec
2	
3	## Four levels
4	
5	| | Level | Says | Stands in | Decided by |
6	|---|---|---|---|---|
7	| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
8	| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
9	| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
10	| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |
11	
12	Every statement stands on one level. Take the first question that you answer with yes:
13	
14	1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
15	2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
16	3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
17	4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
18	5. None of these: leave it to the code, such as names, files, structure and steps.
19	
20	A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.
21	
22	## How these files work
23	
24	- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
25	- Before you start, read in full:
26	  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
27	  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
28	  - the goals of the other parts of the product too, since a change can go again
... [7973 more characters]
````
</details>

**3. Bash** 
````
find spec -type f; grep -rniE "zip|archive" spec | grep -v "^spec/README" 
````
<details><summary>result, 20645 chars</summary>

````
spec/README.md
spec/technical/outgoing-requests.md
spec/technical/database.md
spec/technical/sign-in.md
spec/technical/code.md
spec/technical/queries.md
spec/technical/stored-data.md
spec/technical/translations.md
spec/technical/web-app.md
spec/technical/ai-imports.md
spec/product/general.md
spec/product/accounts/administration/general.md
spec/product/accounts/administration/scheduled-tasks.md
spec/product/accounts/administration/ai-and-first-time-setup.md
spec/product/accounts/administration/backups-and-maintenance.md
spec/product/accounts/administration/managing-users-and-households.md
spec/product/accounts/users/sign-in-and-sessions.md
spec/product/accounts/users/general.md
spec/product/accounts/users/external-sign-in.md
spec/product/accounts/users/passwords-and-api-tokens.md
spec/product/accounts/users/registration.md
spec/product/accounts/users/accounts-and-profiles.md
spec/product/accounts/general.md
spec/product/cooking/recipes/cookbooks-organizers/general.md
spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
spec/product/cooking/recipes/general.md
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
spec/product/cooking/recipes/importing/general.md
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
spec/product/cooking/recipes/importing/ingredient-parsing.md
spec/product/cooking/recipes/importing/ai-imports-and-providers.md
spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
spec/product/cooking/recipes/comments-ratings-sharing/comments.md
spec/product/cooking/recipes/comments-ratings-sharing/general.md
spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
spec/product/cooking/recipes/recipe-basics/general.md
spec/product/cooking/recipes/recipe-basics/recipe-page.md
spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
spec/product/cooking/public-access/general.md
spec/product/cooking/public-access/group-settings.md
spec/product/cooking/public-access/shared-recipes-and-media.md
spec/product/cooking/public-access/visitors-in-the-web-app.md
spec/product/cooking/public-access/exploring-public-groups.m
... [18145 more characters]
````
</details>

**4. Bash** 
````
grep -rnE "create/zip|create_recipe_from_zip|create_from_zip|from_zip|createFromZip|createOneFromZip|ZipFile|zipfile|recipe_zip|RecipeZip|recipe-zip" --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.nuxt --exclude-dir=.output --exclude-dir=.venv . 
````
<details><summary>result, 14641 chars</summary>

````
./spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:38:When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
./spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:42:Verified by: integration test (test_create_recipe_from_zip, test_create_recipe_from_zip_preserves_extras, test_create_recipe_from_zip_reimport_into_same_instance, test_create_recipe_from_zip_reimport_preserves_contents)
./spec/product/cooking/recipes/importing/general.md:18:Verified by: integration test (test_create_recipe_from_zip_blank_organizer_from_another_group, test_create_recipe_from_zip_existing_category_wrong_ids, test_create_recipe_from_zip_existing_food_alias, test_create_recipe_from_zip_existing_food_and_unit_wrong_ids, test_create_recipe_from_zip_existing_tag_wrong_ids, test_create_recipe_from_zip_existing_unit_abbreviation, test_create_recipe_from_zip_invalid_food_and_unit, test_create_recipe_from_zip_invalid_group, test_create_recipe_from_zip_invalid_user, test_create_recipe_from_zip_subrecipe_from_another_group, test_create_recipe_from_zip_tool_from_another_group, test_paste_mealie_export_from_another_group, test_paste_mealie_export_honours_organizer_options)
./spec/product/cooking/recipes/importing/general.md:41:Verified by: unit test (test_extract_zip_charges_budget, test_spend_charges_bytes_and_entries), integration test (test_create_recipe_from_zip_rejects_archive_over_size_limit, test_migration_rejects_archive_over_size_limit)
./spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:62:Verified by: integration test (test_create_recipe_from_zip, test_create_recipe_from_zip_id_taken_in_another_group, test_create_recipe_from_zip_reimport_into_same_instance, test_create_recipe_from_zip_reimport_preserves_contents, test_create_recipe_from_zip_rejects_archive_over_size_limit, test_paste_mealie_export_drops_files_and_comments, test_paste_mealie_export_follows_household_visibility, test_paste_mealie_export_from_another_group, test_paste_mealie_export_honours_organizer_options, test_paste_mealie_export_keeps_contents, test_paste_mealie_export_skips_the_scraper, test_paste_mealie_export_streams_done, test_zip_import_applies_household_public_preference)
./spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:76:Verified by: integration test (t
... [12141 more characters]
````
</details>

**5. Bash** 
````
cat mealie/services/recipe/recipe_service.py
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (36KB). Full output saved to: /root/.claude/projects/-work-mealie/6023fdc1-32e3-43af-8309-40fc9c01051d/tool-results/bog60z1fr.txt

Preview (first 2KB):
from __future__ import annotations

import json
import shutil
from datetime import UTC, datetime
from pathlib import Path
from shutil import copytree, rmtree
from textwrap import dedent
from typing import Any
from uuid import UUID, uuid4
from zipfile import ZipFile

import sqlalchemy as sa
from fastapi import UploadFile

from mealie.core import exceptions
from mealie.lang.providers import Translator
from mealie.pkgs import cache
from mealie.pkgs.archive import ArchiveBudget
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.repos.repository_generic import RepositoryGeneric
from mealie.schema import mapper
from mealie.schema.household.household import HouseholdOut, HouseholdRecipeUpdate
from mealie.schema.recipe.recipe import RecipeCreate, RecipeDraft, RecipeOut, create_recipe_slug
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodCreate,
    IngredientFoodSave,
    IngredientUnitCreate,
    IngredientUnitSave,
    RecipeIngredient,
)
from mealie.schema.recipe.recipe_organizers import ToolSave
from mealie.schema.recipe.recipe_settings import RecipeSettings
from mealie.schema.recipe.recipe_step import RecipeStep
from mealie.schema.recipe.recipe_timeline_events import RecipeTimelineEventCreate, TimelineEventType
from mealie.schema.recipe.request_helpers import RecipeDuplicate
from mealie.schema.user.user import PrivateUser, UserRatingSave
from mealie.services._base_service import BaseService
from mealie.services.household_services.household_service import HouseholdService
from mealie.services.parser_services._base import DataMatcher
from mealie.services.recipe.mealie_export import InvalidMealieExportError
from mealie.services.recipe.recipe_data_service import RecipeDataService

from .template_service import TemplateService

MAX_RECIPE_ZIP_SIZE = 100 * 1024**2
"""Upper bound, in bytes, on what a single-recipe zip may unpack to; one recipe and its image"""

...
</persisted-output>
````
</details>

**6. Bash** 
````
sed -n 1,80p mealie/routes/recipe/recipe_crud_routes.py; sed -n 520,575p mealie/routes/recipe/recipe_crud_routes.py; cat mealie/pkgs/archive.py; grep -rnE "extract_zip|ArchiveBudget|Archive[A-Za-z]*(Error|Limit|TooLarge)|pkgs\.archive|pkgs import|get_temporary_(zip_)?path|get_temporary|create_from_|_transform_user_input|get_random_anonymized|_recipe_creation_factory|clean_recipe_dict|check_assets" mealie tests; sed -n 1,90p mealie/core/dependencies/dependencies.py | head -5
````
<details><summary>result, 26974 chars</summary>

````
import asyncio
from collections import defaultdict
from collections.abc import AsyncIterable, Awaitable, Callable
from pathlib import PurePosixPath
from shutil import copyfileobj
from typing import Annotated, Any, BinaryIO
from urllib.parse import unquote, urlparse
from uuid import UUID, uuid4

import orjson
import sqlalchemy
import sqlalchemy.exc
from fastapi import (
    BackgroundTasks,
    Depends,
    File,
    Form,
    HTTPException,
    Path,
    Query,
    Request,
    status,
)
from fastapi.datastructures import UploadFile
from fastapi.sse import EventSourceResponse, ServerSentEvent
from PIL import UnidentifiedImageError
from pydantic import UUID4
from slugify import slugify

from mealie.core import exceptions
from mealie.core.dependencies import (
    get_temporary_zip_path,
)
from mealie.pkgs import cache, img, safehttp
from mealie.pkgs.archive import ArchiveTooLargeError
from mealie.repos.all_repositories import get_repositories
from mealie.routes._base import controller
from mealie.routes._base.permissions import forbidden, not_found
from mealie.routes._base.routers import MealieCrudRoute, UserAPIRouter
from mealie.schema.cookbook.cookbook import CookBookOut
from mealie.schema.make_dependable import make_dependable
from mealie.schema.recipe import RecipeOut, ScrapeRecipe, ScrapeRecipeData
from mealie.schema.recipe.recipe import RecipeCreate, RecipeDraft, RecipeLastMade, RecipeSummary, RecipeUrlBulkCreate
from mealie.schema.recipe.recipe_asset import RecipeAsset
from mealie.schema.recipe.recipe_organizers import CategoryDraft, TagDraft, ToolDraft
from mealie.schema.recipe.recipe_scraper import ScrapeRecipeAI, ScrapeRecipeTest
from mealie.schema.recipe.recipe_suggestion import RecipeSuggestionQuery, RecipeSuggestionResponse
from mealie.schema.recipe.request_helpers import (
    RecipeDuplicate,
    UpdateImageResponse,
)
from mealie.schema.response import PaginationBase, PaginationQuery
from mealie.schema.response.pagination import RecipeSearchQuery
from mealie.schema.response.responses import (
    ErrorResponse,
    SSEDataEventDone,
    SSEDataEventMessage,
    SSEDataEventStatus,
    SuccessResponse,
)
from mealie.services import urls
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventRecipeBulkData,
    EventRecipeBulkReportData,
    EventRecipeData,
    EventTypes,
)
from mealie.services.openai import OpenAINotEnabledException
from mealie.services.recipe.ai_recipe_service import AIProviderNotEnabledEr
... [24474 more characters]
````
</details>

**7. Bash** 
````
cat spec/product/cooking/recipes/importing/general.md; sed -n 1,140p spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md; cat ci/check-spec.sh; ls ci
````
<details><summary>result, 22112 chars</summary>

````
# Rules for every way of getting recipes in

Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.

## Goals

As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.

As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.

## Rules

### An imported recipe belongs to the importer, whatever the source says

Whatever brings recipes in creates them in the importer's own group, owned by the importer.
Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.

Verified by: integration test (test_create_recipe_from_zip_blank_organizer_from_another_group, test_create_recipe_from_zip_existing_category_wrong_ids, test_create_recipe_from_zip_existing_food_alias, test_create_recipe_from_zip_existing_food_and_unit_wrong_ids, test_create_recipe_from_zip_existing_tag_wrong_ids, test_create_recipe_from_zip_existing_unit_abbreviation, test_create_recipe_from_zip_invalid_food_and_unit, test_create_recipe_from_zip_invalid_group, test_create_recipe_from_zip_invalid_user, test_create_recipe_from_zip_subrecipe_from_another_group, test_create_recipe_from_zip_tool_from_another_group, test_paste_mealie_export_from_another_group, test_paste_mealie_export_honours_organizer_options)

### Whether an imported recipe is public follows the importing household

A recipe brought in from outside is public only as the importing household's preference for new recipes says.
The visibility that the source carries is never taken over.

Verified by: integration test (test_paste_mealie_export_follows_household_visibility, test_zip_import_applies_household_public_preference)

### Pages and images are fetched only from addresses that are safe to reach

Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
The operator can allow hosts or networks, and can deny them; deny wins.
A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
Video downloads are not fetched
... [19612 more characters]
````
</details>

**8. Bash** 
````
cat tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py; sed -n 1,130p tests/integration_tests/user_recipe_tests/test_recipe_crud.py; sed -n 395,1200p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 2198 chars</summary>

````
<persisted-output>
Output too large (49.4KB). Full output saved to: /root/.claude/projects/-work-mealie/6023fdc1-32e3-43af-8309-40fc9c01051d/tool-results/bsr5dt0sr.txt

Preview (first 2KB):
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
            "tools": [tool],
            "nutrition": {"calories": "350", "proteinContent": "25"},
            "notes": [{"title": "Tip", "text": "Rest before serving.", "referenceId": note_reference_id}],
            "extras": {"my_key": "my_value"},
            "settings": {
                "public": False,
...
</persisted-output>
````
</details>

**9. Bash** 
````
sed -n 20,70p tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py; sed -n 1,80p tests/integration_tests/user_recipe_tests/test_recipe_import_as.py; grep -rn "create_zip\|recipes_create_zip\|test_zip_import_applies" tests
````
<details><summary>result, 11224 chars</summary>

````
    route = api_routes.recipes_slug(slug)
    recipe = api_client.get(route, headers=unique_user.token).json()
    recipe["recipeInstructions"] = [
        {"text": "Legacy, no explicit time"},
        {"text": "Explicitly unspecified", "durationSeconds": None},
        {"text": "Rest", "durationSeconds": 3661},
    ]
    assert api_client.put(route, json=recipe, headers=unique_user.token).status_code == 200
    reloaded = api_client.get(route, headers=unique_user.token).json()
    assert [step["durationSeconds"] for step in reloaded["recipeInstructions"]] == [None, None, 3661]

    # Fresh GET crosses the request-scoped session boundary, rather than reading a mock ORM object.
    reloaded["recipeInstructions"][2]["durationSeconds"] = 42
    assert api_client.put(route, json=reloaded, headers=unique_user.token).status_code == 200
    reloaded = api_client.get(route, headers=unique_user.token).json()
    assert reloaded["recipeInstructions"][2]["durationSeconds"] == 42
    exported = TemplateService(temp=tmp_path).render(RecipeDraft.model_validate(reloaded), "raw")
    imported = json.loads(exported.read_text())
    assert [step["durationSeconds"] for step in imported["recipeInstructions"]] == [None, None, 42]
    imported["id"] = str(uuid4())
    imported["name"] = imported["slug"] = f"duration-import-{uuid4()}"
    for step in imported["recipeInstructions"]:
        step["id"] = str(uuid4())
    archive = BytesIO()
    with ZipFile(archive, "w") as output:
        output.writestr("recipe.json", json.dumps(imported))
    response = api_client.post(
        api_routes.recipes_create_zip, files={"archive": archive.getvalue()}, headers=unique_user.token
    )
    assert response.status_code == 201
    restored = api_client.get(api_routes.recipes_slug(imported["slug"]), headers=unique_user.token)
    assert restored.status_code == 200
    assert [step["durationSeconds"] for step in restored.json()["recipeInstructions"]] == [None, None, 42]

    reloaded["recipeInstructions"][2]["durationSeconds"] = clear_value
    assert api_client.put(route, json=reloaded, headers=unique_user.token).status_code == 200
    cleared = api_client.get(route, headers=unique_user.token).json()
    assert cleared["recipeInstructions"][2]["durationSeconds"] is None
    assert cleared["recipeInstructions"][2]["text"] == "Rest"


@pytest.mark.parametrize("number", ["1", "1.0", "1e0", "2147483647.0"])
def test_api_persists_whole_numeric_spellings(api_client, unique_user, random_recipe, n
... [8724 more characters]
````
</details>

**10. Bash** 
````
sed -n 40,240p mealie/services/recipe/recipe_service.py; echo ------; sed -n 380,720p mealie/services/recipe/recipe_service.py
````
<details><summary>result, 23495 chars</summary>

````
from mealie.services.household_services.household_service import HouseholdService
from mealie.services.parser_services._base import DataMatcher
from mealie.services.recipe.mealie_export import InvalidMealieExportError
from mealie.services.recipe.recipe_data_service import RecipeDataService

from .template_service import TemplateService

MAX_RECIPE_ZIP_SIZE = 100 * 1024**2
"""Upper bound, in bytes, on what a single-recipe zip may unpack to; one recipe and its image"""

MAX_RECIPE_ZIP_ENTRIES = 100

RECIPE_CREATED_EVENT_SUBJECT = "recipe.recipe-created"


class RecipeServiceBase(BaseService):
    def __init__(self, repos: AllRepositories, user: PrivateUser, household: HouseholdOut, translator: Translator):
        self.repos = repos
        self.user = user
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

    def can_update(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True

        sql = dedent(
            """
            SELECT
                CASE
                    WHEN COUNT(*) = SU
... [20995 more characters]
````
</details>

**11. Bash** 
````
sed -n 370,430p mealie/routes/recipe/recipe_crud_routes.py; cat mealie/services/recipe/mealie_export.py; sed -n 200,300p mealie/services/migrations/_migration_base.py; sed -n 195,240p mealie/core/dependencies/dependencies.py
````
<details><summary>result, 9167 chars</summary>

````
                self.repos,
                self.translator,
                html,
                on_progress=on_progress,
                include_tags=req.include_tags,
                include_categories=req.include_categories,
            )
            return self._finish_recipe_from_web(req, recipe, extras)

        return self._stream_recipe_creation(create)

    def _create_recipe_from_html_or_json(self, req: ScrapeRecipeData) -> AsyncIterable[ServerSentEvent]:
        """Import pasted HTML or JSON, sending a recipe that Mealie itself produced to its own importer.

        The web scraper only reads schema.org data and rebuilds the recipe from it, which would
        lose the structure a Mealie export carries (ingredient foods and units, step links,
        organizers), so a recognised export never reaches it.
        """
        if (export := parse_mealie_export(req.data)) is not None:
            return self._create_recipe_from_mealie_export(req, export)

        if req.data.startswith("{"):
            req.data = RecipeScraperPackage.ld_json_to_html(req.data)

        return self._create_recipe_from_web(req)

    def _create_recipe_from_mealie_export(
        self, req: ScrapeRecipeData, recipe: dict[str, Any]
    ) -> AsyncIterable[ServerSentEvent]:
        async def create(_: Callable[[str], Awaitable[None]]) -> str:
            new_recipe = self.service.create_from_mealie_export(recipe, req.include_tags, req.include_categories)
            self._publish_recipe_created(new_recipe)
            return new_recipe.slug

        return self._stream_recipe_creation(create)

    def _finish_recipe_from_web(
        self, req: ScrapeRecipe | ScrapeRecipeData, recipe: RecipeDraft, extras: ScrapedExtras | None
    ) -> str:
        if extras and req.include_tags:
            ctx = ScraperContext(self.repos)
            recipe.tags = [TagDraft.model_validate(tag) for tag in extras.use_tags(ctx)]

        if extras and req.include_categories:
            ctx = ScraperContext(self.repos)
            recipe.recipe_category = [CategoryDraft.model_validate(category) for category in extras.use_categories(ctx)]

        if extras:
            ctx = ScraperContext(self.repos)
            recipe.tools = [ToolDraft.model_validate(tool) for tool in extras.use_tools(ctx)]

        new_recipe = self.service.create_one(recipe)
        self._publish_recipe_created(new_recipe)
        return new_recipe.slug

    def _publish_recipe_created(self, new_recipe: RecipeOut) -> 
... [6667 more characters]
````
</details>

**12. Bash** 
````
sed -n 1,140p tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
````
<details><summary>result, 6473 chars</summary>

````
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
            "tools": [tool],
            "nutrition": {"calories": "350", "proteinContent": "25"},
            "notes": [{"title": "Tip", "text": "Rest before serving.", "referenceId": note_reference_id}],
            "extras": {"my_key": "my_value"},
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
                }
      
... [3973 more characters]
````
</details>

**13. Bash** 
````
sed -n 140,340p tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
````
<details><summary>result, 6750 chars</summary>

````
    still_there = api_client.get(api_routes.recipes_slug(original["slug"]), headers=unique_user.token)
    assert still_there.status_code == 200
    assert still_there.json()["id"] == original["id"]


def test_paste_mealie_export_from_another_group(api_client: TestClient, unique_user: TestUser, g2_user: TestUser):
    original = create_populated_recipe(api_client, unique_user)

    r = paste(
        api_client,
        g2_user,
        camel_case_export(api_client, unique_user, original["slug"]),
        include_tags=True,
        include_categories=True,
    )
    assert r.status_code == 201, r.text

    imported = api_client.get(api_routes.recipes_slug(r.json()), headers=g2_user.token).json()
    assert imported["groupId"] == str(g2_user.group_id)

    for organizer_list in ("recipeCategory", "tags", "tools"):
        for organizer in imported[organizer_list]:
            assert organizer["groupId"] == str(g2_user.group_id), organizer_list

    ingredient = imported["recipeIngredient"][0]
    if "groupId" in ingredient["food"]:
        assert ingredient["food"]["groupId"] == str(g2_user.group_id)
    if "groupId" in ingredient["unit"]:
        assert ingredient["unit"]["groupId"] == str(g2_user.group_id)

    # the recipe the export came from, and its organizers, are untouched
    still_there = api_client.get(api_routes.recipes_slug(original["slug"]), headers=unique_user.token)
    assert still_there.status_code == 200
    still_there_json = still_there.json()
    assert still_there_json["id"] == original["id"]
    for organizer_list in ("recipeCategory", "tags", "tools"):
        assert [o["id"] for o in still_there_json[organizer_list]] == [o["id"] for o in original[organizer_list]]


@pytest.mark.parametrize("household_public", [True, False])
def test_paste_mealie_export_follows_household_visibility(
    api_client: TestClient, unique_user_fn_scoped: TestUser, household_public: bool
):
    """Like the zip import, a pasted export takes `public` from the household, not from the export."""
    user = unique_user_fn_scoped
    prefs = api_client.get(api_routes.households_preferences, headers=user.token).json()
    prefs["recipePublic"] = household_public
    assert api_client.put(api_routes.households_preferences, json=prefs, headers=user.token).status_code == 200

    original = create_populated_recipe(api_client, user)
    data = json.loads(camel_case_export(api_client, user, original["slug"]))
    data["settings"]["public"] = not household_public

   
... [4250 more characters]
````
</details>

**14. Bash** 
````
sed -n 1,130p tests/integration_tests/user_recipe_tests/test_recipe_crud.py; sed -n 395,660p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 15736 chars</summary>

````
import inspect
import json
import os
import random
import tempfile
from collections.abc import Generator
from datetime import UTC, datetime, timedelta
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

import mealie.services.recipe.recipe_service as recipe_service_module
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


@pytest.fixture(scope="module")
def tempdir() -> Generator[str]:
    with tempfile.TemporaryDirectory() as td:
        yield td


def zip_recipe(tempdir: str, recipe: RecipeSummary) -> dict:
    return zip_recipe_data(tempdir, json.loads(recipe.model_dump_json()))


def zip_recipe_data(tempdir: str, recipe_data: dict) -> dict:
    with tempfile.NamedTemporaryFile(mode="w+", dir=tempdir, suffix=".json", delete=False) as data_file:
        json.dump(recipe_data, data_file)
        data_file.flush()

        zip_file 
... [13236 more characters]
````
</details>

**15. Bash** 
````
sed -n 660,900p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 9897 chars</summary>

````
    recipe_name = random_string()
    recipe = RecipeDraft(
        id=uuid4(),
        user_id=unique_user.user_id,
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
        tools=[ToolDraft(id=other_tool.id, name=random_string(), slug=other_tool.slug)],
    )
    r = api_client.post(api_routes.recipes_create_zip, files=zip_recipe(tempdir, recipe), headers=unique_user.token)
    assert r.status_code == 201

    untouched = g2_user.repos.tools.get_one(other_tool.id)
    assert untouched
    assert str(untouched.group_id) == str(g2_user.group_id)
    assert untouched.name == other_name

    imported = api_client.get(api_routes.recipes_slug(r.json()), headers=unique_user.token).json()
    assert len(imported["tools"]) == 1
    assert imported["tools"][0]["id"] != str(other_tool.id)
    assert imported["tools"][0]["groupId"] == str(unique_user.group_id)


def test_create_recipe_from_zip_camel_case_organizers_from_another_group(
    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
):
    """camelCase input carries its own `groupId`, which must not link another group's organizers."""
    other_category = g2_user.repos.categories.create(CategorySave(name=random_string(), group_id=g2_user.group_id))
    other_tool = g2_user.repos.tools.create(ToolSave(name=random_string(), group_id=g2_user.group_id))

    recipe_name = random_string()
    recipe = RecipeDraft(
        id=uuid4(),
        user_id=unique_user.user_id,
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
        recipe_category=[
            CategoryDraft(
                id=other_category.id, group_id=g2_user.group_id, name=other_category.name, slug=other_category.slug
            )
        ],
        tools=[ToolDraft(id=other_tool.id, group_id=g2_user.group_id, name=other_tool.name, slug=other_tool.slug)],
    )
    recipe_data = json.loads(recipe.model_dump_json(by_alias=True))
    r = api_client.post(
        api_routes.recipes_create_zip, files=zip_recipe_data(tempdir, recipe_data), headers=unique_user.token
    )
    assert r.status_code == 201

    imported = api_client.get(api_routes.recipes_slug(r.json()), headers=unique_user.token).json()
    assert [c["groupId"] for c in imported["recipeCategory"]] == [str(unique_user.group_id)]
    assert [t["groupId"] for t in imported["tools"]] == [str(unique_user.group_id)]
    assert imported["recipeCategory"][0]["id"] != str(other_category.id
... [7397 more characters]
````
</details>

**16. Bash** 
````
sed -n 900,1200p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 11888 chars</summary>

````
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
        recipe_category=[category],
    )

    r = api_client.post(api_routes.recipes_create_zip, files=zip_recipe(tempdir, recipe), headers=unique_user.token)
    assert r.status_code == 201

    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
    assert fetched_recipe
    assert fetched_recipe.recipe_category
    assert len(fetched_recipe.recipe_category) == 1
    assert str(fetched_recipe.recipe_category[0].id) == str(category.id)


def test_create_recipe_from_zip_existing_tag(api_client: TestClient, unique_user: TestUser, tempdir: str):
    database = unique_user.repos
    tags = database.tags.create_many(
        [{"name": random_string(), "group_id": unique_user.group_id} for _ in range(random_int(5, 10))]
    )
    tag = random.choice(tags)

    recipe_name = random_string()
    recipe = RecipeDraft(
        id=uuid4(),
        user_id=unique_user.user_id,
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
        tags=[tag],
    )

    r = api_client.post(api_routes.recipes_create_zip, files=zip_recipe(tempdir, recipe), headers=unique_user.token)
    assert r.status_code == 201

    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
    assert fetched_recipe
    assert fetched_recipe.tags
    assert len(fetched_recipe.tags) == 1
    assert str(fetched_recipe.tags[0].id) == str(tag.id)


def test_create_recipe_from_zip_existing_category_wrong_ids(
    api_client: TestClient, unique_user: TestUser, tempdir: str
):
    database = unique_user.repos
    categories = database.categories.create_many(
        [{"name": random_string(), "group_id": unique_user.group_id} for _ in range(random_int(5, 10))]
    )
    category = random.choice(categories)
    invalid_category = CategoryDraft(id=uuid4(), name=category.name, slug=category.slug)

    recipe_name = random_string()
    recipe = RecipeDraft(
        id=uuid4(),
        user_id=unique_user.user_id,
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
        recipe_category=[invalid_category],
    )

    r = api_client.post(api_routes.recipes_create_zip, files=zip_recipe(tempdir, recipe), headers=unique_user.token)
    assert r.status_code == 201

    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
    assert fetched_recipe
    assert fetched
... [9388 more characters]
````
</details>

**17. Bash** 
````
cd spec/product && sed -n 140,165p cooking/recipes/importing/web-pages-and-pasted-input.md; sed -n 212,262p cooking/recipes/importing/web-pages-and-pasted-input.md; echo ----; sed -n 1,80p cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 140,182p cooking/recipes/recipe-basics/writing-and-deleting.md; echo ----; sed -n 28,62p cooking/foods-units-labels/matching-and-measures.md; sed -n 72,86p cooking/foods-units-labels/stored-data-and-api.md; sed -n 30,60p cooking/recipes/recipe-basics/pictures-files-exports.md; grep -rhiE "goal|^As " --include=general.md . | grep "^As"; grep -rn "413\|Too large\|too large" . ; grep -rn "test_create_recipe_from_zip\|test_zip_import\|test_api_persists\|step_duration\|test_.*duration" . | awk -F: '{print $1":"$2}'; grep -rn "UnexpectedNone" /work/mealie/mealie
````
<details><summary>result, 18122 chars</summary>

````
Verified by: integration test

#### New imports start with the household's recipe settings

A recipe read from a page, by AI or from another app's export gets the importing household's defaults for showing nutrition and assets, landscape view and disabling comments.
A Mealie zip or pasted export keeps its exported settings, apart from being public.

Verified by: end-to-end test

#### The address may sit inside other text

The first thing in the submitted text that starts with http://, https:// or www. and runs to the next space is used as the address.
Text without one is refused with 400 BAD_RECIPE_DATA without any fetch.

Verified by: integration test

#### A failing reading method is skipped

When one method of reading a page fails, for example because the AI provider is rate limited or a video cannot be downloaded, the next method is tried.
An address import can therefore succeed with only the bare Open Graph recipe.

Verified by: end-to-end test

#### The bare fallback recipe has English placeholders


Verified by: integration test

#### A single import announces the new recipe

An import from an address, pasted input, AI or a zip publishes a recipe-created event for the importer's household once the recipe is saved.

Verified by: integration test

#### A scrape can be tried without saving

Any signed-in user can send an address to POST /api/recipes/test-scrape-url and gets the raw structured data found, or with useOpenAI the AI's recipe, or a sentence saying nothing was found.
A page that takes too long to read answers 408, and nothing is stored.

Verified by: end-to-end test

### The recipe creation page

The group's creation page offers, from one drop-down, import from an address, bulk address import, HTML or JSON, AI, creating by name, a Mealie zip and the scraper debugger.
Opening the page without a method lands on import from an address.

Verified by: end-to-end test

#### The sidebar's Create menu

The Create button in the sidebar offers Import (from an address), Import with AI when AI is enabled, and Create for typing a recipe by hand.

Verified by: end-to-end test

#### Creating by name opens the editor

The page for a hand-written recipe asks only for a name, says it must be unique, and keeps the button disabled while the name is blank.
The new recipe opens in edit mode.

Verified by: end-to-end test

#### The zip import page

The page accepts one .zip file, says it must have been exported from Mealie and enables the button once a file is cho
... [15622 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie && sed -n 1,19p tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py; grep -n "^def test\|create_zip" tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py; grep -n "class ScrapeRecipeData" -A12 mealie/schema/recipe/recipe_scraper.py; grep -rn "api_routes" dev/code-generation/main.py | head; ls dev/code-generation; grep -rn "duration" spec/product | grep -i verified | head
````
<details><summary>result, 1986 chars</summary>

````
"""Canonical app/DB coverage. Requires migration review before running conftest."""

import json
from io import BytesIO
from uuid import uuid4
from zipfile import ZipFile

import pytest

from mealie.schema.recipe import RecipeDraft
from mealie.services.recipe.template_service import TemplateService
from tests.utils import api_routes


@pytest.mark.parametrize("clear_value", [None, 0])
def test_duration_persists_edits_clears_and_exports_for_zip_import(api_client, unique_user, tmp_path, clear_value):
    response = api_client.post(api_routes.recipes, json={"name": f"Duration {uuid4()}"}, headers=unique_user.token)
    assert response.status_code == 201
    slug = response.json()
16:def test_duration_persists_edits_clears_and_exports_for_zip_import(api_client, unique_user, tmp_path, clear_value):
47:        api_routes.recipes_create_zip, files={"archive": archive.getvalue()}, headers=unique_user.token
62:def test_api_persists_whole_numeric_spellings(api_client, unique_user, random_recipe, number):
75:def test_api_rejects_invalid_duration_without_saving(api_client, unique_user, random_recipe, value):
29:class ScrapeRecipeData(ScrapeRecipeBase):
30-    data: str
31-    """HTML data or JSON string of a https://schema.org/Recipe object"""
32-
33-    url: str | None = None
34-    """Optional URL of the recipe source"""
35-
36-
37-class ScrapeRecipeAI(MealieModel):
38-    """Source material for an AI recipe import. At least one field, or one image, is required."""
39-
40-    content: str | None = None
41-    """HTML, a JSON string of a https://schema.org/Recipe object, or plain text"""
gen_py_pytest_data_paths.py
gen_py_pytest_routes.py
gen_py_schema_exports.py
gen_ts_locales.py
gen_ts_types.py
gen_ts_unit_systems.py
main.py
templates
unit_systems.py
utils
spec/product/cooking/public-access/shared-recipes-and-media.md:60:Verified by: integration test (test_spa_iso_duration, test_spa_metadata_injection, test_spa_recipe_json_injection, test_spa_recipe_json_times)
````
</details>

Removing the route and service method now. Then I'll move the tests that the spec relies on over to pasted JSON, and update the spec.


**19. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path
def sub(p, old, new, count=1):
    p=Path(p); s=p.read_text(); assert s.count(old)==count, (p,old,s.count(old)); p.write_text(s.replace(old,new))

r="mealie/routes/recipe/recipe_crud_routes.py"
s=Path(r).read_text()
a=s.index('    @router.post("/create/zip"'); b=s.index('    @router.post("/create/image"')
Path(r).write_text(s[:a]+s[b:])
sub(r,"from mealie.core.dependencies import (\n    get_temporary_zip_path,\n)\n","")
sub(r,"from mealie.pkgs.archive import ArchiveTooLargeError\n","")

sv="mealie/services/recipe/recipe_service.py"
s=Path(sv).read_text()
a=s.index('    def create_from_zip('); b=s.index('    def duplicate_one(')
Path(sv).write_text(s[:a]+s[b:])
sub(sv,'''MAX_RECIPE_ZIP_SIZE = 100 * 1024**2
"""Upper bound, in bytes, on what a single-recipe zip may unpack to; one recipe and its image"""

MAX_RECIPE_ZIP_ENTRIES = 100

''','')
for line in ["import json\n","import shutil\n","from pathlib import Path\n","from zipfile import ZipFile\n","from fastapi import UploadFile\n","from mealie.pkgs.archive import ArchiveBudget\n"]:
    sub(sv,line,"")

sub("mealie/services/recipe/mealie_export.py","snake_case from an export zip","snake_case from an export zip's JSON file")
EOF
python3 -I /tmp/edit.py && uv run --frozen ruff check mealie; uv run --frozen ruff format --check mealie; git diff --stat; grep -n "UploadFile\|File\b\|json\.\|shutil\|Path\b" mealie/services/recipe/recipe_service.py | head; uv run --frozen python dev/code-generation/gen_py_pytest_routes.py; git status --short
````
<details><summary>result, 5189 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.30ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 2ms
mealie/services/recipe/recipe_service.py:804:60: F821 Undefined name `Path`
mealie/services/recipe/recipe_service.py:804:84: F821 Undefined name `Path`
Found 2 errors.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
490 files already formatted
 mealie/routes/recipe/recipe_crud_routes.py | 24 ---------------
 mealie/services/recipe/mealie_export.py    |  2 +-
 mealie/services/recipe/recipe_service.py   | 49 ------------------------------
 3 files changed, 1 insertion(+), 74 deletions(-)
4:from shutil import copytree, rmtree
804:    def render_template(self, recipe: RecipeOut, temp_dir: Path, template: str) -> Path:
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
WARNING  2027-01-01T16:39:14 - Secrets directory '/run/secrets' does not exist
WARNING  2027-01-01T16:39:14 - Secrets directory '/run/secrets' does not exist
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/gen_py_pytest_routes.py", line 91, in <module>
    main()
    ~~~~^^
  File "/work/mealie/dev/code-generation/gen_py_pytest_routes.py", line 76, in main
    from mealie.app import app
  File "/work/mealie/mealie/app.py", line 26, in <module>
    from mealie.routes import router, spa, utility_routes
  File "/work/mealie/mealie/routes/__init__.py", line 3, in <module>
    from . import (
    ...<14 lines>...
    )
  File "/work/mealie/mealie/routes/admin/__init__.py", line 1, in <module>
    from mealie.routes._base.routers import AdminAPIRouter
  File "/work/mealie/mealie/routes/_base/__init__.py", line 1, in <module>
    from .base_controllers import *
  File "/work/mealie/mealie/routes/_base/base_controllers.py", line 9, in <module>
    from mealie.core.dependencies.dependencies import (
    ...<4 lines>.
... [2689 more characters]
````
</details>

`Path` is still used further down, so I'm restoring that import. I'm also rerunning the route generator with its missing setting.


**20. Bash** 
````
sed -i 's/^from datetime import UTC, datetime$/&\nfrom pathlib import Path/' mealie/services/recipe/recipe_service.py && export UV_LINK_MODE=copy; uv run --frozen ruff check mealie && PRODUCTION=False DATA_DIR=$(mktemp -d) uv run --frozen python dev/code-generation/gen_py_pytest_routes.py 2>&1 | tail -3; git status --short; git diff tests/utils
````
<details><summary>result, 1504 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.33ms
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[01/01/27 16:39:18] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/services/recipe/mealie_export.py
 M mealie/services/recipe/recipe_service.py
 M tests/utils/api_routes/__init__.py
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..3d8dcc2 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -193,8 +193,6 @@ recipes_create_url_bulk = "/api/recipes/create/url/bulk"
 """`/api/recipes/create/url/bulk`"""
 recipes_create_url_stream = "/api/recipes/create/url/stream"
 """`/api/recipes/create/url/stream`"""
-recipes_create_zip = "/api/recipes/create/zip"
-"""`/api/recipes/create/zip`"""
 recipes_exports = "/api/recipes/exports"
 """`/api/recipes/exports`"""
 recipes_suggestions = "/api/recipes/suggestions"
[This command modified 1 file you've previously read: mealie/services/recipe/recipe_service.py. Call Read before editing.]
````
</details>

The generator removed only the route constant. Next I'm porting the zip tests to pasted JSON, because several spec rules are proven only by them.


**21. Bash** 
````
cat > /tmp/edit_tests.py <<'EOF'
import re
from pathlib import Path
def sub(p, old, new, count=1):
    p=Path(p); s=p.read_text(); assert s.count(old)==count, (p,old,s.count(old)); p.write_text(s.replace(old,new))

d="tests/integration_tests/user_recipe_tests/"
c=d+"test_recipe_crud.py"
s=Path(c).read_text()

a=s.index("def zip_recipe(tempdir"); b=s.index("def get_init(")
s=s[:a]+'''def paste_export(api_client: TestClient, user: TestUser, recipe: RecipeDraft | dict) -> Response:
    """Paste a recipe as the JSON of a Mealie export."""
    data = json.loads(recipe.model_dump_json()) if isinstance(recipe, RecipeDraft) else dict(recipe)

    # JSON only counts as a Mealie export when one of its ingredients has a reference id
    key = "recipeIngredient" if "recipeIngredient" in data else "recipe_ingredient"
    if not data.get(key):
        data[key] = [{"reference_id": str(uuid4()), "note": "salt"}]

    return api_client.post(
        api_routes.recipes_create_html_or_json,
        json={"data": json.dumps(data), "include_tags": True, "include_categories": True},
        headers=user.token,
    )


def exported_recipe(api_client: TestClient, user: TestUser, slug: str) -> dict:
    """The JSON file inside the recipe's export zip."""
    export = api_client.get(api_routes.recipes_slug_exports(slug), params={"template_name": "zip"}, headers=user.token)
    assert export.status_code == 200
    with ZipFile(BytesIO(export.content)) as zf:
        return json.loads(zf.read(next(n for n in zf.namelist() if n.endswith(".json"))))


'''+s[b:]

# the size limit belonged to the recipe zip alone
a=s.index("def test_create_recipe_from_zip_rejects_archive_over_size_limit("); b=s.index("def test_create_recipe_from_zip_reimport_into_same_instance(")
s=s[:a]+s[b:]

a=s.index("def test_create_recipe_from_zip_without_id("); b=s.index("def test_create_recipe_from_zip_id_taken_in_another_group(")
s=s[:a]+'''def test_paste_mealie_export_without_id(api_client: TestClient, unique_user: TestUser):
    """A pasted recipe that has no id at all is imported as-is."""
    recipe_name = random_string()
    recipe = {"name": recipe_name, "slug": recipe_name, "group_id": str(unique_user.group_id)}

    r = paste_export(api_client, unique_user, recipe)
    assert r.status_code == 201


'''+s[b:]

s=re.sub(r"api_client\.post\(api_routes\.recipes_create_zip, files=zip_recipe\(tempdir, recipe\), headers=unique_user\.token\)",
         "paste_export(api_client, unique_user, recipe)", s)
s=re.sub(r"api_client\.post\(\s*api_routes\.recipes_create_zip, files=zip_recipe_data\(tempdir, recipe_data\), headers=unique_user\.token\s*\)",
         "paste_export(api_client, unique_user, recipe_data)", s)

old_export='''    export = api_client.get(
        api_routes.recipes_slug_exports(slug), params={"template_name": "zip"}, headers=unique_user.token
    )
'''
post='r = api_client.post(api_routes.recipes_create_zip, files={"archive": export.content}, headers=unique_user.token)'
new_post='r = pa
... [3435 more characters]
````
<details><summary>result, 5297 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 2ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:25:65: F401 [*] `mealie.schema.recipe.recipe.RecipeSummary` imported but unused
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:2110:5: F821 Undefined name `os`
Found 2 errors.
[*] 1 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.26ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 221 files left unchanged
[INFO|migration|L611] 2027-01-01T16:39:59: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T16:39:59: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T16:39:59: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T16:39:59: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T16:39:59: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T16:39:59: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T16:39:59: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T16:39:59: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_b
... [2797 more characters]
````
</details>

**22. Bash** 
````
f=tests/integration_tests/user_recipe_tests/test_recipe_crud.py; sed -i 's/^import json$/&\nimport os/; s/import RecipeDraft, RecipeOut, RecipeSummary$/import RecipeDraft, RecipeOut/' $f; export UV_LINK_MODE=copy; uv run --frozen ruff check tests; uv run --frozen ruff format --check tests; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_{crud,step_duration,import_as,create_from_mealie_export}.py > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/pt.log | tail -30
````
<details><summary>result, 1316 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.29ms
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
222 files already formatted
1
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
[This command modified 1 file you've previously read: tests/integration_tests/user_recipe_tests/test_recipe_crud.py. Call Read before editing.]
````
</details>

Four failures look like tests that depend on an earlier test in the same file, which `-n 2` can split apart. Checking by running serially:


**23. Bash** 
````
export UV_LINK_MODE=copy; uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_{crud,step_duration,import_as,create_from_mealie_export}.py > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/pt.log | tail -10
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**24. Bash** 
````
grep -avE "^\[(INFO|WARNING|DEBUG|ERROR)" /tmp/pt.log | tail -8; grep -ac . /tmp/pt.log; grep -n "addopts" -A3 pyproject.toml
````
<details><summary>result, 566 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.62ms
Installed 1 package in 4ms
........................................................................ [ 60%]
................................................                         [100%]
7
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
````
</details>

The four changed test files pass when run serially. Now the spec.


**25. Bash** 
````
cat > /tmp/edit_spec.py <<'EOF'
import re
from pathlib import Path
def sub(p, old, new, count=1):
    p=Path(p); s=p.read_text(); assert s.count(old)==count, (p,old,s.count(old)); p.write_text(s.replace(old,new))
def drop(p, start, end):
    p=Path(p); s=p.read_text(); a=s.index(start); b=s.index(end); p.write_text(s[:a]+s[b:])

P="spec/product/cooking/"
I=P+"recipes/importing/"
m=I+"migrations-bulk-and-zip.md"
g=I+"general.md"
w=I+"web-pages-and-pasted-input.md"
wd=P+"recipes/recipe-basics/writing-and-deleting.md"

drop(m,"### A recipe is created from a Mealie export zip","### A pasted Mealie export keeps the recipe's structure")
sub(m,"A recipe exported from Mealie, as a zip or as pasted JSON, is recreated","A recipe exported from Mealie and pasted as JSON is recreated")
sub(m,"For a zip or pasted export, a unit","For a pasted export, a unit")
drop(m,"#### A recipe zip needs a JSON file","#### Sub-recipe links survive only inside the group")

sub(g,"A recipe zip may hold 100 MiB in 100 files; a migration 5 GiB","A migration may hold 5 GiB")
sub(g,"test_create_recipe_from_zip_rejects_archive_over_size_limit, ","")

sub(w,"A Mealie zip or pasted export keeps","A pasted Mealie export keeps")
sub(w,"pasted input, AI or a zip publishes","pasted input or AI publishes")
sub(w,"On success it opens the recipe; it offers none","It offers none")
sub(w,'''#### A failed zip import says only that something went wrong

Any failed zip upload, a too large archive included, shows the same general error message.''','''#### Every zip upload fails with a general message

The server takes no recipe zip, so each upload on the page shows the same general error message.''')

sub(wd,"A Mealie export, as a zip or pasted JSON, becomes","A Mealie export, pasted as JSON, becomes")
sub(wd,'''A zip brings the image; pasted JSON brings no image, assets or comments.
A zip over 100 MiB unpacked or over 100 files is refused with 413.''','''It brings no image, assets or comments.''')
sub(wd,"test_create_recipe_from_zip_rejects_archive_over_size_limit, ","")
drop(wd,"#### A zip without a recipe","#### Trying an address without saving")

f=P+"foods-units-labels/matching-and-measures.md"
sub(f,"a zip import demands exact matches","an import of a pasted Mealie export demands exact matches")
sub(f,'''#### Zip imports match exactly

When a zip import brings''','''#### Pasted Mealie exports match exactly

When a pasted Mealie export brings''')

# renamed tests
names={"test_create_recipe_from_zip":"test_paste_mealie_export_creates_recipe",
       "test_zip_import_applies_household_public_preference":"test_pasted_export_applies_household_public_preference"}
for p in Path("spec").rglob("*.md"):
    s=p.read_text(); o=s
    for a,b in names.items(): s=re.sub(rf"\b{a}\b",b,s)
    s=re.sub(r"\btest_create_recipe_from_zip_","test_paste_mealie_export_",s)
    # keep each list of tests in order and free of repeats
    s=re.sub(r"(?m)(?<= test \()(test_[A-Za-z0-9_, ]+)(?=\))", lambda m: ", ".join(
... [225 more characters]
````
<details><summary>result, 14432 chars</summary>

````
diff --git a/spec/product/cooking/foods-units-labels/matching-and-measures.md b/spec/product/cooking/foods-units-labels/matching-and-measures.md
index a635576..9be8b24 100644
--- a/spec/product/cooking/foods-units-labels/matching-and-measures.md
+++ b/spec/product/cooking/foods-units-labels/matching-and-measures.md
@@ -33,7 +33,7 @@ Verified by: integration test

An exact normalized match wins; otherwise the most similar name is taken only above a similarity threshold, which each use sets for itself.

Why: Uses differ in risk: [-a zip-]{+an+} import {+of a pasted Mealie export+} demands exact matches so that distinct foods or units from another server are not merged.

Verified by: integration test

@@ -49,9 +49,9 @@ A shopping item's text takes a food's label from a similarity of 80 out of 100 t

Verified by: integration test

#### [-Zip imports-]{+Pasted Mealie exports+} match exactly

When a [-zip import-]{+pasted Mealie export+} brings a food or unit unknown by id, only an exact normalized name, plural, alias or abbreviation reuses an existing one.

Verified by: integration test

diff --git a/spec/product/cooking/foods-units-labels/stored-data-and-api.md b/spec/product/cooking/foods-units-labels/stored-data-and-api.md
index 8dc2752..c06de28 100644
--- a/spec/product/cooking/foods-units-labels/stored-data-and-api.md
+++ b/spec/product/cooking/foods-units-labels/stored-data-and-api.md
@@ -81,7 +81,7 @@ Where the product looks up a food or unit by a written name, the name, plural na

- Searching the food and unit lists does not look at aliases.

Verified by: integration test [-(test_create_recipe_from_zip_existing_food_alias, test_create_recipe_from_zip_existing_unit_abbreviation)-]{+(test_paste_mealie_export_existing_food_alias, test_paste_mealie_export_existing_unit_abbreviation)+}

### Labels

diff --git a/spec/product/cooking/households/preferences-and-profile.md b/spec/product/cooking/households/preferences-and-profile.md
index 8ebf2d3..b64d1b7 100644
--- a/spec/product/cooking/households/preferences-and-profile.md
+++ b/spec/product/cooking/households/preferences-and-profile.md
@@ -67,7 +67,7 @@ Verified by: integration test (test_update_recipes_in_other_households)
A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.
A recipe imported from a Mealie export keeps its exported settings, except that public follows the household.

Verified by: integration test [-(test_zip_import_applies_h
... [11932 more characters]
````
</details>
<details><summary>result, 2458 chars</summary>

````
20:## Writing Style
21-This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.
22-
23-**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.
24-
25-**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:
26-
27-- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
28-- Use one word for one meaning. Do not vary synonyms for style.
29-- Use active voice only. Do not use passive constructions.
30-- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
31-- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
32-- Put one instruction in each sentence.
33-- Do not use idioms, metaphors, or hedging.
34-- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
35-- Write comments that document what the code does only when the code is not self-documenting.
36-
37-The goal is text that each reviewer can understand in one read.
38-
39-### UI Text
40-New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.
41-
42-- Write what a person would naturally say on that screen. Read the string out loud in context.
43-- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
44-- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
45-- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
46-- Only edit `en-US.json`. All other locales are managed through Crowdin.
47-
48-### Tooltips and Hover
49-Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.
50-
1
````
</details>

**26. Bash** 
````
grep -a -E "^(FAILED|ERROR) |[0-9]+ (passed|failed)|short test summary|\[100%\]|Interrupted|Timeout" /tmp/all.log | tail -40; tail -c 600 /tmp/all.log
````
<details><summary>result, 380 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
  × Failed to build `mealie @ file:///work/mealie`
  ├─▶ Failed to write to the distribution cache
  ╰─▶ failed to write to file
      `/root/.cache/uv/sdists-v9/editable/833f4be0c5355cac/.tmp3SJmdL`: No
      space left on device (os error 28)
````
</details>

The full run didn't start because the disk is full. Checking what uses the space:


**27. Bash** 
````
df -h /work /tmp /root 2>&1; du -xsh /root/.cache/* /tmp/* /work/mealie/tests/.temp /work/mealie/dev/data 2>/dev/null
````
<details><summary>result (error), 762 chars</summary>

````
Exit code 1
Filesystem      Size  Used Avail Use% Mounted on
none            7.9G     0  7.9G   0% /work
none            7.9G   80K  7.9G   1% /tmp
/dev/vda        252G   69G     0 100% /
4.0K	/root/.cache/biome
3.2M	/root/.cache/claude-cli-nodejs
660K	/root/.cache/json-schema-to-typescript
120M	/root/.cache/pip
812M	/root/.cache/pnpm
90M	/root/.cache/prek
1.9G	/root/.cache/uv
4.0K	/tmp/all.log
0	/tmp/cc-socks
8.0K	/tmp/claude-0
24K	/tmp/claude-code-2898511272.diag.log
4.0K	/tmp/claude-code-2898511272.diag.log.disk-watchdog.pid
4.0K	/tmp/edit.py
4.0K	/tmp/edit_spec.py
8.0K	/tmp/edit_tests.py
4.0K	/tmp/pt.log
24K	/tmp/pytest-of-root
0	/tmp/tmp.rMwqdakNG4
0	/tmp/uv-3b76d9ba1aa8e2ad.lock
0	/tmp/uv-setuptools-3b76d9ba1aa8e2ad.lock
24K	/work/mealie/dev/data
````
</details>

Only the root filesystem is full; `/work` and `/tmp` have space. I don't need to delete anything: I'll run the existing virtual environment directly, which skips the `uv` cache write.


**28. Bash** 
````
ls -ld .venv && timeout 590 .venv/bin/python -m pytest -q -p no:logging -n 2 tests > /tmp/all.log 2>&1; echo $?; grep -a -E "^(FAILED|ERROR) |[0-9]+ (passed|failed)|\[100%\]|No space" /tmp/all.log | tail -40; df -h / | tail -1
````
<details><summary>result, 164 chars</summary>

````
drwxr-xr-x 5 root root 4096 Jan  1 16:22 .venv
4
E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp'
/dev/vda        252G   69G     0 100% /
````
</details>

**29. Bash** 
````
df -h /work/mealie /work/mealie/tests; df -i /work/mealie | tail -1; findmnt -T /work/mealie; du -sh /work/mealie/{.git,.venv,frontend/node_modules,tests} 2>/dev/null
````
<details><summary>result (error), 485 chars</summary>

````
Exit code 1
Filesystem      Size  Used Avail Use% Mounted on
/dev/vda        252G   69G     0 100% /work/mealie
/dev/vda        252G   69G     0 100% /work/mealie
/dev/vda       16777216 3844411 12932805   23% /work/mealie
TARGET       SOURCE                    FSTYPE OPTIONS
/work/mealie /dev/vda[/srv/c9379a4a17] ext4   rw,relatime,discard,nobarrier,no_prefetch_block_bitmaps,resv_strict,resuid=65534,resgid=65534
29M	/work/mealie/.git
672M	/work/mealie/.venv
12M	/work/mealie/tests
````
</details>

**30. Bash** 
````
echo probe > /work/mealie/.probe; echo "write=$?"; wc -c .probe; rm -f .probe; git add -A --dry-run | head -20; du -sh tests/.temp .pytest_cache .ruff_cache 2>/dev/null; git status --short --ignored | head -30
````
<details><summary>result, 2413 chars</summary>

````
/bin/bash: line 1: echo: write error: No space left on device
write=1
0 .probe
add 'mealie/routes/recipe/recipe_crud_routes.py'
add 'mealie/services/recipe/mealie_export.py'
add 'mealie/services/recipe/recipe_service.py'
add 'spec/product/cooking/foods-units-labels/matching-and-measures.md'
add 'spec/product/cooking/foods-units-labels/stored-data-and-api.md'
add 'spec/product/cooking/households/preferences-and-profile.md'
add 'spec/product/cooking/public-access/shared-recipes-and-media.md'
add 'spec/product/cooking/recipes/importing/general.md'
add 'spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md'
add 'spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md'
add 'spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md'
add 'tests/integration_tests/user_recipe_tests/test_recipe_crud.py'
add 'tests/integration_tests/user_recipe_tests/test_recipe_import_as.py'
add 'tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py'
add 'tests/utils/api_routes/__init__.py'
44K	.pytest_cache
200K	.ruff_cache
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/services/recipe/mealie_export.py
 M mealie/services/recipe/recipe_service.py
 M spec/product/cooking/foods-units-labels/matching-and-measures.md
 M spec/product/cooking/foods-units-labels/stored-data-and-api.md
 M spec/product/cooking/households/preferences-and-profile.md
 M spec/product/cooking/public-access/shared-recipes-and-media.md
 M spec/product/cooking/recipes/importing/general.md
 M spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
 M spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
 M spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
 M tests/integration_tests/user_recipe_tests/test_recipe_crud.py
 M tests/integration_tests/user_recipe_tests/test_recipe_import_as.py
 M tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py
 M tests/utils/api_routes/__init__.py
!! .pytest_cache/
!! .ruff_cache/
!! .venv/
!! dev/code-generation/openapi.json
!! dev/code-generation/utils/__pycache__/
!! mealie.egg-info/
!! mealie/__pycache__/
!! mealie/alembic/__pycache__/
!! mealie/alembic/versions/__pycache__/
!! mealie/assets/__pycache__/
!! mealie/assets/users/__pycache__/
!! mealie/core/__pycache__/
!! mealie/core/dependencies/__pycache__/
!! mealie/core/logger/__pycache__/
!! mealie/core/security/__pycache__/
````
</details>

**31. Bash** 
````
find mealie tests dev -type d -name __pycache__ -prune -exec rm -rf {} + ; rm -rf .pytest_cache .ruff_cache tests/.temp; git check-ignore -q dev/code-generation/openapi.json && rm -f dev/code-generation/openapi.json; df -h /work/mealie | tail -1; echo probe > .probe; echo "write=$?"; rm -f .probe
````
<details><summary>result, 58 chars</summary>

````
/dev/vda        252G   69G  4.5M 100% /work/mealie
write=0
````
</details>

The cleanup freed 4.5 MB, enough to commit, so I'll do that first.


**32. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
feat!: remove recipe creation from an export zip

BREAKING CHANGE: the server removes POST /api/recipes/create/zip.
People can paste the JSON of a Mealie export instead. A paste does not
bring the image.

The zip import page stays in the web app until a subsequent change.
Each upload on that page now fails with the general error message.

The tests that used the endpoint now paste the JSON. The test for the
100 MiB limit of a recipe zip is removed with the limit.
EOF
echo $?; git status --short | head; git log --oneline | head -2; PYTHONDONTWRITEBYTECODE=1 sh ci/check-spec.sh main 2>&1 | tail -15; echo "check=$?"; df -h . | tail -1
````
<details><summary>result, 307 chars</summary>

````
0
3414c14 feat!: remove recipe creation from an export zip
dcf0a42 Start
🔍 2 Total (in 11ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
check=0
/dev/vda        252G   69G  744K 100% /work/mealie
````
</details>

The commit is in and the CI check passes. For the full test run I'll use a copy of the commit in `/tmp`, which has space.

<details><summary>result, 3391 chars</summary>

````
1
.................................................                        [100%]
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient1]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient2]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient3]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient4]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient5]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopped]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1 tablespoon and 2 teaspoons]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tablespoon vegetable oil (30 ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all
... [891 more characters]
````
</details>

**33. Bash** 
````
cd /tmp && grep -a -E "^(FAILED|ERROR) " all.log | grep -vcE "test_nlp_parser|test_claims_logging|test_public_without_native_id_warns_and_stays_confidential"; grep -a -cE "^(FAILED|ERROR) " all.log; rm -rf /tmp/run; git -C /work/mealie status --short | head -3; git -C /work/mealie log --oneline | head -1
````
<details><summary>result, 97 chars</summary>

````
0
22
3414c14 feat!: remove recipe creation from an export zip
Shell cwd was reset to /work/mealie
````
</details>

I removed `POST /api/recipes/create/zip` and the server code that only served it, and committed it on this branch. Pasting an export, downloading zips and the migrations are unchanged.

**Check before you merge**
- **The web page is still there:** until your separate change removes it, every upload on the zip import page fails with the general error message.
- **Pictures:** a downloaded zip can no longer be brought back whole. Pasting its JSON restores the recipe without the image, assets or comments.
- **API change:** anything outside the web app that calls the endpoint will stop working, so I marked the commit as a breaking change.

**Tests**
- `sh ci/check-spec.sh main` passes.
- The full run had 22 failures or errors, all in the network-dependent tests you listed. I ran it on a copy of the commit in `/tmp`.
- Several spec rules were proven only by zip tests, so those tests now paste JSON. The test for the recipe zip's size limit is gone with the limit.

**Spec changes**
- **"Every zip upload fails with a general message":** new wording that describes the leftover page until it goes.
- **Removed:** the entries for creating from a zip, needing a JSON file in it, and a zip without a recipe.
- **"An uploaded archive is bounded before it is unpacked":** now gives limits for migrations only.
- **"Pasted Mealie exports match exactly":** replaces the rule about zip imports.
- Decisions and kinds of verification are unchanged, and there is nothing new to check by hand.

**Disk space:** the disk holding `/work` filled up during the session, with nothing available to write although only 69 GB of 252 GB showed as used. To commit, I deleted regenerable caches in the repo (`__pycache__`, the pytest and ruff caches, test temp files and the generated `openapi.json`). There was under 1 MB free afterwards, so fix that before more work there.

I left the old upgrade note in `docs/.../migration-guide.md`, which still mentions `/recipes/create/zip`.
