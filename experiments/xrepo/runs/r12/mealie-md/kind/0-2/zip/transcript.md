# 0-2 / zip


**1. Bash** 
````
cat spec/README.md && ls spec spec/* ci && git status && git log --oneline -5
````
<details><summary>result, 10179 chars</summary>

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
- Before you start, read in full:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change can go against a need that stands elsewhere.
- Follow the links that lead to something 
... [7679 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "create/zip|create_from_zip|from_zip|createZip|create_recipe_from_zip|RecipeFromZip|recipe_from_zip|ZipFile|zipfile",
 "output_mode": "content",
 "glob": "!{**/node_modules/**,frontend/app/lang/**}"
}
````
<details><summary>result, 10962 chars</summary>

````
docs/docs/contributors/developers-guide/migration-guide.md:71:- `/recipes/create-from-zip` -> `/recipes/create/zip`
frontend/app/lib/api/user/recipes/recipe.ts:45:  recipesCreateFromZip: `${prefix}/recipes/create/zip`,
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:55:const newRecipeZipFileName = "archive";
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:62:  formData.append(newRecipeZipFileName, newRecipeZip.value);
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:65:    const response = await api.upload.file("/api/recipes/create/zip", formData);
mealie/pkgs/archive.py:2:import zipfile
mealie/pkgs/archive.py:26:    def spend(self, zip_file: zipfile.ZipFile) -> int:
mealie/pkgs/archive.py:30:        limit. The declared member sizes can be trusted for this: zipfile stops reading each
mealie/routes/recipe/recipe_crud_routes.py:543:    @router.post("/create/zip", status_code=201)
mealie/routes/recipe/recipe_crud_routes.py:544:    def create_recipe_from_zip(self, archive: UploadFile = File(...)):
mealie/routes/recipe/recipe_crud_routes.py:548:                recipe = self.service.create_from_zip(archive, temp_path)
mealie/routes/recipe/shared_routes.py:1:from zipfile import ZipFile
mealie/routes/recipe/shared_routes.py:50:        with ZipFile(temp_path, "w") as myzip:
mealie/services/backups_v2/backup_v2.py:6:from zipfile import ZipFile
mealie/services/backups_v2/backup_v2.py:60:        with ZipFile(backup_file, "w") as zip_file:
mealie/services/exporter/_abc_exporter.py:1:import zipfile
mealie/services/exporter/_abc_exporter.py:48:    def export(self, zip: zipfile.ZipFile) -> list[ReportEntryCreate]:  # type: ignore
mealie/services/exporter/_abc_exporter.py:54:            zip (zipfile.ZipFile): Zip file destination
mealie/services/exporter/_abc_exporter.py:72:    def write_dir_to_zip_func(self, zip: zipfile.ZipFile):
mealie/services/exporter/_abc_exporter.py:76:            zip (zipfile.ZipFile):
mealie/services/exporter/exporter.py:3:import zipfile
mealie/services/exporter/exporter.py:29:        with zipfile.ZipFile(self.temp_path, "w") as zip:
mealie/services/migrations/plantoeat.py:4:import zipfile
mealie/services/migrations/plantoeat.py:21:    if zipfile.is_zipfile(file):
mealie/services/migrations/plantoeat.py:123:        if zipfile.is_zipfile(self.archive):
mealie/services/migrations/utils/migration_helpers.py:2:import zipfile
mealie/services/migrations/utils/migration_helpers.py:76:    with zipfile.ZipFile(archive) as zip_file:
mealie/services/rec
... [8462 more characters]
````
</details>

**3. Bash** 
````
cat mealie/routes/recipe/recipe_crud_routes.py | sed -n 1,80p; sed -n 520,600p mealie/routes/recipe/recipe_crud_routes.py; cat mealie/services/recipe/recipe_service.py; cat mealie/pkgs/archive.py ci/check-spec.sh
````
<details><summary>result, 2207 chars</summary>

````
<persisted-output>
Output too large (52KB). Full output saved to: /root/.claude/projects/-work-mealie/ae3176a1-7828-436e-8e95-00272bc6d424/tool-results/bkhtosvlh.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md; cat spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; ls -R spec; cat spec/technical/{code,web-app,database,stored-data}.md
````
<details><summary>result, 27280 chars</summary>

````
# Migrations and bulk imports

## Rules

### A pasted Mealie export is imported as it is, not scraped

Pasted JSON that is recognisably a complete recipe of Mealie (slug, group id and ingredients with reference ids, in either key style, without schema.org markers) goes to Mealie's own import.
When that import fails, the answer says the export is invalid; it never falls back to the web scraper.
All other pasted input is scraped.

Why: The scraper only reads schema.org data and would lose foods, units, step links and organizers; a silent fallback would produce exactly that degraded recipe.

Verified by: integration test

### Migrations from other apps

Importing an export archive of another recipe app, and the reports that say what happened.

Verified by: end-to-end test

#### An archive of another app is imported and answered with its report

A user uploads an export and names its source (POST /api/groups/migrations): Nextcloud, Chowdown, Copy Me That, Paprika, older Mealie, Tandoor, Plan to Eat, MyRecipeBox, Recipe Keeper or Cook'n.
The recipes are created with what the source holds, such as nutrition, times and images, and can all be tagged with the source.
A recipe that fails gets a failure entry and the others are imported.
An archive that cannot be used ends in a report saying why.

Verified by: integration test

#### Importing again makes renamed copies with their own files

When an imported recipe's name is taken, as on a second import of the same archive, a new recipe with a numbered slug is created and gets its own images and files; the existing recipe is not overwritten.

Verified by: integration test

### A recipe is created from a Mealie export zip

When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
It is not a generic zip import.
An archive that is too large answers 413.

Verified by: integration test

### A pasted Mealie export keeps the recipe's structure

A pasted export keeps ingredients with foods and units, step links, notes, settings and tools; tags and categories only when asked for.
Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.

Verified by: integration test

### Bulk address import

A list of addresses is imported after the call has returned, with a report of the outcome.

Verified by
... [24780 more characters]
````
</details>

**5. Bash** 
````
grep -rniE "zip|archive|export" spec --include=*.md; grep -rn "RECIPE_ZIP\|ZipLimit\|zip_limit\|max_archive\|ArchiveLimit\|SizeLimit\|create_from_zip\|recipes/create/zip\|recipes_create_zip" mealie tests dev docs/docs --include=* -I | grep -v "\.pyc"
````
<details><summary>result, 28384 chars</summary>

````
spec/technical/code.md:5:### Generated types and exports follow the schemas
spec/technical/code.md:7:After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
spec/product/accounts/administration/scheduled-tasks.md:20:Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
spec/product/accounts/administration/backups-and-maintenance.md:35:Administrators save the whole installation to an archive and restore it from one.
spec/product/accounts/administration/backups-and-maintenance.md:41:A backup is a zip with the content of every database table as database.json, the same format for SQLite and PostgreSQL, and the files of the data directory.
spec/product/accounts/administration/backups-and-maintenance.md:42:Zip files, logs, the SQLite database file and files directly in a backups or temp folder are left out.
spec/product/accounts/administration/backups-and-maintenance.md:50:An uploaded file must be a .zip and is stored among the backups, replacing one of the same name.
spec/product/accounts/administration/backups-and-maintenance.md:58:The download serves only files among the backups and group exports, and no other kind of token works.
spec/product/accounts/administration/backups-and-maintenance.md:72:#### An archive that is not a backup is refused before anything is deleted
spec/product/accounts/administration/backups-and-maintenance.md:74:When the archive to restore lacks database.json or the data directory, the restore fails and database and files stay as they were.
spec/product/accounts/administration/backups-and-maintenance.md:107:The calls under /api/admin/backups create, list, upload, download, delete and restore backup archives.
spec/product/accounts/administration/backups-and-maintenance.md:113:A new backup is called mealie_{version}_{year.month.day.hour.minute.second}.zip in UTC; development and nightly builds add the short commit hash.
spec/product/accounts/administration/backups-and-maintenance.md:114:The call answers 201 when the archive is written, and 500 if that fails.
spec/product/accounts/administration/backups-and-maintenance.md:120:Before the database is exported, known data fixes are applied to the live database.
spec/product/accounts/administration/backups-and-maintenance.md:125:#### Zip files uploaded to recipes are not in backups
spec/p
... [25884 more characters]
````
</details>

**6. Bash** 
````
cat mealie/services/recipe/recipe_service.py
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (36KB). Full output saved to: /root/.claude/projects/-work-mealie/ae3176a1-7828-436e-8e95-00272bc6d424/tool-results/bqkrtrq0w.txt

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

**7. Bash** 
````
sed -n 80,130p mealie/routes/recipe/recipe_crud_routes.py; sed -n 520,600p mealie/routes/recipe/recipe_crud_routes.py; cat mealie/pkgs/archive.py ci/check-spec.sh; cat spec/product/cooking/recipes/importing/general.md; sed -n 225,265p spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md; sed -n 140,150p spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md; sed -n 20,70p spec/product/cooking/foods-units-labels/matching-and-measures.md
````
<details><summary>result, 25440 chars</summary>

````
from mealie.services.scraper.scraper import create_from_html
from mealie.services.scraper.scraper_strategies import (
    ForceTimeoutException,
    RecipeScraperOpenAI,
    RecipeScraperPackage,
)

from ._base import BaseRecipeController, JSONBytes

ASSET_ALLOWED_EXTENSIONS = {
    # image
    "avif",
    "bmp",
    "gif",
    "heic",
    "heif",
    "jpg",
    "jpeg",
    "png",
    "webp",
    # video
    "m4v",
    "mov",
    "mp4",
    "webm",
    # audio
    "m4a",
    "mp3",
    # document
    "docx",
    "md",
    "odt",
    "pdf",
    "rtf",
    "txt",
    # data
    "csv",
    "json",
}

# A downloaded asset is stored as-is rather than re-encoded, so the download needs its own
# ceiling. Matches the budget `openid_provider` uses for remotely-fetched profile images.
ASSET_MAX_DOWNLOAD_BYTES = 5 * 1024 * 1024


def asset_name_from_url(url: str) -> str:
    """Derives an asset name from a URL's filename, e.g. `.../pancakes.jpg?v=2` -> `pancakes`."""
    stem = PurePosixPath(unquote(urlparse(url).path)).stem

    # The name is slugified into the filename, so a stem that slugifies to nothing (an
    # extensionless URL, or one whose filename is entirely non-ASCII) needs a fallback.
            return recipe.slug

        return self._stream_recipe_creation(create)

    @router.post("/create/url/bulk", status_code=202)
    def parse_recipe_url_bulk(self, bulk: RecipeUrlBulkCreate, bg_tasks: BackgroundTasks):
        """Takes in a URL and attempts to scrape data and load it into the database"""
        bulk_scraper = RecipeBulkScraperService(self.service, self.repos, self.group, self.translator)
        report_id = bulk_scraper.get_report_id()
        bg_tasks.add_task(bulk_scraper.scrape, bulk)

        self.publish_event(
            event_type=EventTypes.recipe_created,
            document_data=EventRecipeBulkReportData(operation=EventOperation.create, report_id=report_id),
            group_id=self.group_id,
            household_id=self.household_id,
        )

        return {"reportId": report_id}

    # ==================================================================================================================
    # Other Create Operations

    @router.post("/create/zip", status_code=201)
    def create_recipe_from_zip(self, archive: UploadFile = File(...)):
        """Create recipe from archive"""
        with get_temporary_zip_path() as temp_path:
            try:
                recipe = self.service.create_from_zip(archive, temp_path)
... [22940 more characters]
````
</details>

**8. Bash** 
````
cat tests/integration_tests/user_recipe_tests/test_recipe_import_as.py; sed -n 1,120p tests/integration_tests/user_recipe_tests/test_recipe_crud.py; sed -n 380,1200p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 2169 chars</summary>

````
<persisted-output>
Output too large (39.6KB). Full output saved to: /root/.claude/projects/-work-mealie/ae3176a1-7828-436e-8e95-00272bc6d424/tool-results/bov95frw7.txt

Preview (first 2KB):
import json
import zipfile
from io import BytesIO

from fastapi.testclient import TestClient

from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def test_zip_import_applies_household_public_preference(api_client: TestClient, unique_user: TestUser) -> None:
    """Recipes imported from a zip should follow the household's recipe_public preference.

    Regression test for https://github.com/mealie-recipes/mealie/issues/7172
    """
    # 1. Make sure the household default is public
    response = api_client.get(api_routes.households_preferences, headers=unique_user.token)
    assert response.status_code == 200
    prefs = response.json()
    prefs["recipePublic"] = True

    response = api_client.put(api_routes.households_preferences, json=prefs, headers=unique_user.token)
    assert response.status_code == 200

    # 2. Create a recipe, then force its `public` setting to False
    recipe_name = random_string()
    response = api_client.post(api_routes.recipes, json={"name": recipe_name}, headers=unique_user.token)
    assert response.status_code == 201
    slug = response.json()

    recipe = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.token).json()
    recipe["settings"]["public"] = False
    response = api_client.put(api_routes.recipes_slug(slug), json=recipe, headers=unique_user.token)
    assert response.status_code == 200

    # 3. Export it as a zip
    response = api_client.post(api_routes.shared_recipes, json={"recipeId": recipe["id"]}, headers=unique_user.token)
    assert response.status_code == 201
    token_id = response.json()["id"]

    response = api_client.get(api_routes.recipes_shared_token_id_zip(token_id))
    assert response.status_code == 200
    zip_bytes = BytesIO(response.content)

    # Sanity check: the exported zip really contains a private recipe
    with zipfile.ZipFile(zip_bytes) as zip_fp:
...
</persisted-output>
````
</details>

**9. Bash** 
````
cat tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py; grep -rn "mealie export\|from_mealie\|clean_recipe_dict\|import_mealie\|RecipeDataService\|get_temporary_zip_path\|unpack_budget\|UnpackBudget\|ArchiveTooLargeError" mealie
````
<details><summary>result, 24584 chars</summary>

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
    restored = api_client.get(api_routes.recipes_slug(imported["slug"]), headers=unique_us
... [22084 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/work/mealie/mealie/services/recipe/recipe_service.py"
}
````
<details><summary>result, 40175 chars</summary>

````
1	from __future__ import annotations
2	
3	import json
4	import shutil
5	from datetime import UTC, datetime
6	from pathlib import Path
7	from shutil import copytree, rmtree
8	from textwrap import dedent
9	from typing import Any
10	from uuid import UUID, uuid4
11	from zipfile import ZipFile
12	
13	import sqlalchemy as sa
14	from fastapi import UploadFile
15	
16	from mealie.core import exceptions
17	from mealie.lang.providers import Translator
18	from mealie.pkgs import cache
19	from mealie.pkgs.archive import ArchiveBudget
20	from mealie.repos.all_repositories import get_repositories
21	from mealie.repos.repository_factory import AllRepositories
22	from mealie.repos.repository_generic import RepositoryGeneric
23	from mealie.schema import mapper
24	from mealie.schema.household.household import HouseholdOut, HouseholdRecipeUpdate
25	from mealie.schema.recipe.recipe import RecipeCreate, RecipeDraft, RecipeOut, create_recipe_slug
26	from mealie.schema.recipe.recipe_ingredient import (
27	    IngredientFoodCreate,
28	    IngredientFoodSave,
29	    IngredientUnitCreate,
30	    IngredientUnitSave,
31	    RecipeIngredient,
32	)
33	from mealie.schema.recipe.recipe_organizers import ToolSave
34	from mealie.schema.recipe.recipe_settings import RecipeSettings
35	from mealie.schema.recipe.recipe_step import RecipeStep
36	from mealie.schema.recipe.recipe_timeline_events import RecipeTimelineEventCreate, TimelineEventType
37	from mealie.schema.recipe.request_helpers import RecipeDuplicate
38	from mealie.schema.user.user import PrivateUser, UserRatingSave
39	from mealie.services._base_service import BaseService
40	from mealie.services.household_services.household_service import HouseholdService
41	from mealie.services.parser_services._base import DataMatcher
42	from mealie.services.recipe.mealie_export import InvalidMealieExportError
43	from mealie.services.recipe.recipe_data_service import RecipeDataService
44	
45	from .template_service import TemplateService
46	
47	MAX_RECIPE_ZIP_SIZE = 100 * 1024**2
48	"""Upper bound, in bytes, on what a single-recipe zip may unpack to; one recipe and its image"""
49	
50	MAX_RECIPE_ZIP_ENTRIES = 100
51	
52	RECIPE_CREATED_EVENT_SUBJECT = "recipe.recipe-created"
53	
54	
55	class RecipeServiceBase(BaseService):
56	    def __init__(self, repos: AllRepositories, user: PrivateUser, household: HouseholdOut, translator: Translator):
57	        self.repos = repos
58	        self.user = user
59	        self.household = household
60	
61	        if 
... [37675 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_crud.py",
 "offset": 1,
 "limit": 135
}
````
<details><summary>result, 4953 chars</summary>

````
1	import inspect
2	import json
3	import os
4	import random
5	import tempfile
6	from collections.abc import Generator
7	from datetime import UTC, datetime, timedelta
8	from pathlib import Path
9	from uuid import uuid4
10	from zipfile import ZipFile
11	
12	import pytest
13	from bs4 import BeautifulSoup
14	from fastapi.testclient import TestClient
15	from httpx import Headers, Response
16	from pytest import MonkeyPatch
17	from recipe_scrapers._schemaorg import SchemaOrg
18	from recipe_scrapers.plugins import SchemaOrgFillPlugin
19	from slugify import slugify
20	
21	import mealie.services.recipe.recipe_service as recipe_service_module
22	import mealie.services.scraper.recipe_scraper as recipe_scraper_module
23	from mealie.db.models.recipe import RecipeModel
24	from mealie.pkgs.safehttp.fetch import FetchResult
25	from mealie.pkgs.safehttp.transport import AsyncSafeTransport
26	from mealie.schema.cookbook.cookbook import CookBookSave
27	from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelSave
28	from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut, RecipeSummary
29	from mealie.schema.recipe.recipe_ingredient import (
30	    IngredientFoodAliasCreate,
31	    IngredientFoodOut,
32	    IngredientFoodSave,
33	    IngredientUnitOut,
34	    IngredientUnitSave,
35	    RecipeIngredient,
36	)
37	from mealie.schema.recipe.recipe_notes import RecipeNote
38	from mealie.schema.recipe.recipe_organizers import (
39	    CategoryDraft,
40	    CategoryOut,
41	    CategorySave,
42	    TagDraft,
43	    TagSave,
44	    ToolDraft,
45	    ToolSave,
46	)
47	from mealie.services.recipe.recipe_data_service import RecipeDataService
48	from mealie.services.scraper.recipe_scraper import DEFAULT_SCRAPER_STRATEGIES
49	from mealie.services.scraper.scraper import ParserErrors
50	from tests import utils
51	from tests.utils import api_routes
52	from tests.utils.factories import random_int, random_string
53	from tests.utils.fixture_schemas import TestUser
54	from tests.utils.helpers import parse_sse_events
55	from tests.utils.recipe_data import get_recipe_test_cases
56	
57	recipe_test_data = get_recipe_test_cases()
58	
59	
60	@pytest.fixture(scope="module")
61	def tempdir() -> Generator[str]:
62	    with tempfile.TemporaryDirectory() as td:
63	        yield td
64	
65	
66	def zip_recipe(tempdir: str, recipe: RecipeSummary) -> dict:
67	    return zip_recipe_data(tempdir, json.loads(recipe.model_dump_json()))
68	
69	
70	def zip_recipe_data(tempdir: str, recipe_data: dict)
... [2453 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_recipe_tests/test_recipe_crud.py",
 "offset": 395,
 "limit": 800
}
````
<details><summary>result, 36388 chars</summary>

````
395	    assert error_events
396	    assert error_events[0]["data"]["message"] == ParserErrors.BAD_RECIPE_DATA.value
397	
398	
399	def test_create_by_html_or_json_invalid_data(api_client: TestClient, unique_user: TestUser):
400	    response = api_client.post(
401	        api_routes.recipes_create_html_or_json,
402	        json={"data": json.dumps({"name": "Test"})},
403	        headers=unique_user.token,
404	    )
405	
406	    assert response.status_code == 400
407	    assert response.json()["detail"]["message"] == ParserErrors.BAD_RECIPE_DATA.value
408	
409	
410	def test_create_recipe_from_zip(api_client: TestClient, unique_user: TestUser, tempdir: str):
411	    database = unique_user.repos
412	    recipe_name = random_string()
413	    recipe = RecipeDraft(
414	        id=uuid4(),
415	        user_id=unique_user.user_id,
416	        group_id=unique_user.group_id,
417	        name=recipe_name,
418	        slug=recipe_name,
419	    )
420	
421	    r = api_client.post(api_routes.recipes_create_zip, files=zip_recipe(tempdir, recipe), headers=unique_user.token)
422	    assert r.status_code == 201
423	
424	    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
425	    assert fetched_recipe
426	
427	
428	def test_create_recipe_from_zip_rejects_archive_over_size_limit(
429	    api_client: TestClient, unique_user: TestUser, tempdir: str, monkeypatch: MonkeyPatch
430	):
431	    monkeypatch.setattr(recipe_service_module, "MAX_RECIPE_ZIP_SIZE", 1024)
432	    recipe_name = random_string()
433	    recipe_data = {"name": recipe_name, "slug": recipe_name, "description": "0" * 2048}
434	
435	    r = api_client.post(
436	        api_routes.recipes_create_zip, files=zip_recipe_data(tempdir, recipe_data), headers=unique_user.token
437	    )
438	    assert r.status_code == 413
439	
440	    assert unique_user.repos.recipes.get_by_slug(unique_user.group_id, recipe_name) is None
441	
442	
443	def test_create_recipe_from_zip_reimport_into_same_instance(api_client: TestClient, unique_user: TestUser):
444	    """A recipe exported from this instance can be imported back into it.
445	
446	    The export keeps the original id, which collides with the recipe it was exported from.
447	    """
448	    recipe_name = random_string()
449	    slug = api_client.post(api_routes.recipes, json={"name": recipe_name}, headers=unique_user.token).json()
450	    original = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.token).json()
451	
452	    export =
... [33888 more characters]
````
</details>

**13. Bash** 
````
cat tests/integration_tests/user_recipe_tests/test_recipe_import_as.py | sed -n 40,80p; cat mealie/services/recipe/mealie_export.py; cat tests/unit_tests/pkgs/test_archive.py; grep -rn "MealieExport\|create_from_mealie\|clean_recipe_dict\|extras\|cookTime\|cook_time\|recipe_zip\|zip" tests --include=test_*.py | grep -v "test_recipe_crud.py\|ZipFile\|zipfile" 
````
<details><summary>result, 25260 chars</summary>

````
    token_id = response.json()["id"]

    response = api_client.get(api_routes.recipes_shared_token_id_zip(token_id))
    assert response.status_code == 200
    zip_bytes = BytesIO(response.content)

    # Sanity check: the exported zip really contains a private recipe
    with zipfile.ZipFile(zip_bytes) as zip_fp:
        json_name = next(n for n in zip_fp.namelist() if n.endswith(".json"))
        exported = json.loads(zip_fp.read(json_name))
        assert exported["settings"]["public"] is False

    zip_bytes.seek(0)

    # 4. Import the zip
    response = api_client.post(
        api_routes.recipes_create_zip,
        files={"archive": ("recipe.zip", zip_bytes, "application/zip")},
        headers=unique_user.token,
    )
    assert response.status_code == 201
    imported_slug = response.json()
    assert imported_slug != slug

    # 5. The imported recipe should be public, following the household preference
    imported = api_client.get(api_routes.recipes_slug(imported_slug), headers=unique_user.token).json()
    assert imported["settings"]["public"] is True, (
        "Imported recipe should inherit the household's recipe_public=True preference"
    )
import json
from typing import Any


def parse_mealie_export(data: str) -> dict[str, Any] | None:
    """Return the parsed recipe when `data` is a complete recipe dump produced by Mealie, else None.

    Deliberately strict, so schema.org JSON and loose hand-written JSON keep going through the
    web scraper: only a dump carrying a slug, a group id and ingredient objects with reference
    ids qualifies. Both key styles qualify, snake_case from an export zip and camelCase from the
    API and the recipe page's JSON editor.
    """
    try:
        recipe = json.loads(data)
    except ValueError, RecursionError:
        return None

    if not isinstance(recipe, dict) or "@context" in recipe or "@type" in recipe:
        return None

    slug = recipe.get("slug")
    if not isinstance(slug, str) or not slug.strip():
        return None

    if "groupId" not in recipe and "group_id" not in recipe:
        return None

    ingredients = recipe.get("recipeIngredient", recipe.get("recipe_ingredient"))
    if not isinstance(ingredients, list):
        return None

    if not any(isinstance(i, dict) and ("referenceId" in i or "reference_id" in i) for i in ingredients):
        return None

    return recipe


class InvalidMealieExportError(Exception):
    """A recognised Mealie export could not be imported.
... [22760 more characters]
````
</details>

**14. Bash** 
````
grep -rn "UnexpectedNone" mealie tests; grep -n "json\.\|shutil\.\|UploadFile\|ZipFile" mealie/services/recipe/recipe_service.py; grep -rniE "(recipe|mealie).{0,30}zip|zip.{0,30}(import|recipe)" docs/docs README.md | head -30; sed -n 60,80p docs/docs/contributors/developers-guide/migration-guide.md; grep -rn -A4 "^## Goals" spec/product | grep -iE "recipe|take|move|keep|share"; grep -n "dev:generate" -A8 mise.toml
````
<details><summary>result, 7588 chars</summary>

````
mealie/services/household_services/shopping_lists.py:7:from mealie.core.exceptions import UnexpectedNone
mealie/services/household_services/shopping_lists.py:480:                raise UnexpectedNone("Recipe not found")
mealie/services/household_services/shopping_lists.py:626:            raise UnexpectedNone("Shopping list not found, cannot remove recipe ingredients")
mealie/services/recipe/recipe_bulk_service.py:5:from mealie.core.exceptions import NoEntryFound, UnexpectedNone
mealie/services/recipe/recipe_bulk_service.py:53:            raise UnexpectedNone("Failed to purge exports for group, no group found")
mealie/services/recipe/recipe_bulk_service.py:81:                raise UnexpectedNone(f"Failed to set settings for recipe {recipe.slug}, no settings found")
mealie/services/recipe/recipe_service.py:541:            raise exceptions.UnexpectedNone("No json data found in Zip")
mealie/services/migrations/_migration_base.py:8:from mealie.core.exceptions import UnexpectedNone
mealie/services/migrations/_migration_base.py:61:            raise UnexpectedNone(f"Cannot find user {user_id}")
mealie/services/migrations/_migration_base.py:65:            raise UnexpectedNone(f"Cannot find household {household_id}")
mealie/services/migrations/_migration_base.py:69:            raise UnexpectedNone(f"Cannot find group {group_id}")
mealie/core/exceptions.py:6:class UnexpectedNone(Exception):
11:from zipfile import ZipFile
14:from fastapi import UploadFile
514:    def create_from_zip(self, archive: UploadFile, temp_path: Path) -> RecipeOut:
523:            shutil.copyfileobj(archive.file, buffer)
528:        with ZipFile(temp_path) as myzip:
535:                        recipe_dict = json.loads(myfile.read())
docs/docs/documentation/getting-started/features.md:298:The backups page provides a full system backup of your installation including all assets and images related to recipes. These are archived into a zip file and stored on the server but can also be downloaded through the UI. Due to some issues in the past, Mealie no longer performs automatic backups; **it is advised that during setup you also set up a backup strategy to ensure your data is not lost.**
docs/docs/contributors/developers-guide/migration-guide.md:71:- `/recipes/create-from-zip` -> `/recipes/create/zip`

### `updateAt` is now `updatedAt`

We have renamed the `updateAt` field to `updatedAt`. While the API will still accept `updateAt` as an alias, the API will return it as `updatedAt`. The field's behav
... [5088 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

def cut(path, start, end):
    p = Path(path); s = p.read_text()
    a = s.index(start); b = s.index(end) if end else len(s)
    p.write_text(s[:a] + s[b:])

svc = "mealie/services/recipe/recipe_service.py"
cut(svc, "    def create_from_zip(", "    def duplicate_one(")
cut(svc, "MAX_RECIPE_ZIP_SIZE =", "RECIPE_CREATED_EVENT_SUBJECT =")
for line in ["import json\n", "import shutil\n", "from zipfile import ZipFile\n", "from fastapi import UploadFile\n", "from mealie.pkgs.archive import ArchiveBudget\n"]:
    sub(svc, line, "")
sub(svc, "zip imports should rematch", "imports should rematch")

routes = "mealie/routes/recipe/recipe_crud_routes.py"
cut(routes, '    @router.post("/create/zip"', '    @router.post("/create/image"')
sub(routes, "    get_temporary_zip_path,\n", "")
sub(routes, "from mealie.pkgs.archive import ArchiveTooLargeError\n", "")

# tests
Path("tests/integration_tests/user_recipe_tests/test_recipe_import_as.py").unlink()
sub("tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py",
    "Like the zip import, a pasted export takes", "A pasted export takes")

dur = "tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py"
sub(dur, "exports_for_zip_import", "exports_for_pasted_import")
a = Path(dur).read_text()
start = a.index("    archive = BytesIO()"); end = a.index("    assert response.status_code == 201\n    restored")
Path(dur).write_text(a[:start] + '''    imported["recipe_ingredient"] = [{"reference_id": str(uuid4()), "note": "salt"}]
    response = api_client.post(
        api_routes.recipes_create_html_or_json, json={"data": json.dumps(imported)}, headers=unique_user.token
    )
''' + a[end:])
sub(dur, "from io import BytesIO\n", "")
sub(dur, "from zipfile import ZipFile\n", "")

crud = "tests/integration_tests/user_recipe_tests/test_recipe_crud.py"
s = Path(crud).read_text()

# drop the helpers for building zips and the tests of the zip route itself
a = s.index("def zip_recipe("); b = s.index("def get_init(")
s = s[:a] + '''def paste_recipe(api_client: TestClient, user: TestUser, recipe: RecipeSummary) -> Response:
    return paste_recipe_data(api_client, user, json.loads(recipe.model_dump_json()))


def paste_recipe_data(api_client: TestClient, user: TestUser, recipe_data: dict) -> Response:
    """Paste the data as a Mealie export, which is only recognised as one with a group id and an ingredient."""
    recipe_data = dict(recipe_data)
    if "groupId" not in recipe_data:
        recipe_data.setdefault("group_id", str(user.group_id))
    if not (recipe_data.get("recipeIngredient") or recipe_data.get("recipe_ingredient")):
        key = "recipeIngredient" if "groupId" in recipe_data else "recipe_ingredient"
        recipe_data[key] = [{"reference_id": st
... [2702 more characters]
````
<details><summary>result, 2978 chars</summary>

````
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix']' returned non-zero exit status 1.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.29ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
error: Failed to parse mealie/routes/recipe/recipe_crud_routes.py:32:1: Expected one or more symbol names after import
710 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
mealie/routes/recipe/recipe_crud_routes.py:32:1: invalid-syntax: Expected one or more symbol names after import
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:2067:5: F821 Undefined name `os`
Found 2 errors.
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/recipe/recipe_service.py
 M tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
 M tests/integration_tests/user_recipe_tests/test_recipe_crud.py
 D tests/integration_tests/user_recipe_tests/test_recipe_import_as.py
 M tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py
8:
... [478 more characters]
````
</details>

**16. Bash** 
````
git checkout -q mealie/schema && python3 -I - <<'EOF'
from pathlib import Path
def sub(p, o, n):
    p = Path(p); s = p.read_text(); assert s.count(o) == 1, (p, o); p.write_text(s.replace(o, n))
sub("mealie/routes/recipe/recipe_crud_routes.py", "from mealie.core.dependencies import (\n)\n", "")
sub("tests/integration_tests/user_recipe_tests/test_recipe_crud.py", "import json\n", "import json\nimport os\n")
EOF
uv run --frozen python dev/code-generation/main.py >/tmp/gen.log 2>&1; grep -iE "error|fail" /tmp/gen.log | head; uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; git status --short; git diff --stat
````
<details><summary>result, 3929 chars</summary>

````
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
Found 13 errors (13 fixed, 0 remaining).
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
ERROR    2027-01-01T16:39:45 - Module Error: /work/mealie/mealie/schema/user
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
    For further information visit https://errors.pydantic.dev/2.14/v/missing
ERROR    2027-01-01T16:39:45 - Module Error: /work/mealie/mealie/schema/user
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
    For further information visit https://errors.pydantic.dev/2.14/v/missing
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.24ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
711 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/recipe/recipe_service.py
 M tests/integrat
... [1429 more characters]
````
</details>

**17. Bash** 
````
grep -n "AppSettings\|Traceback\|Error\|missing\|^[a-z_]* *$" -A2 /tmp/gen.log | head -60; git diff mealie/schema/user; cat dev/code-generation/main.py
````
<details><summary>result, 6645 chars</summary>

````
35:ERROR    2027-01-01T16:39:45 - Module Error: /work/mealie/mealie/schema/user
36:Traceback (most recent call last):
37-  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 221, in generate_typescript_types
38-    models = extract_pydantic_models(import_module(path_as_module))
--
58:    app_settings = AppSettings(
59-        _env_file=env_file,  # type: ignore
60-    ...<4 lines>...
--
68:pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
69-PRODUCTION
70:  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
71:    For further information visit https://errors.pydantic.dev/2.14/v/missing
72:ERROR    2027-01-01T16:39:45 - Module Error: /work/mealie/mealie/schema/user
73:Traceback (most recent call last):
74-  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 221, in generate_typescript_types
75-    models = extract_pydantic_models(import_module(path_as_module))
--
95:    app_settings = AppSettings(
96-        _env_file=env_file,  # type: ignore
97-    ...<4 lines>...
--
105:pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
106-PRODUCTION
107:  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
108:    For further information visit https://errors.pydantic.dev/2.14/v/missing
109:ERROR    2027-01-01T16:39:45 - Module Error: /work/mealie/mealie/schema/admin
110:Traceback (most recent call last):
111-  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 232, in generate_typescript_types
112-    generate_typescript_defs(path_as_module, str(out_path), exclude=("MealieModel"))  # type: ignore
--
119:ERROR    2027-01-01T16:39:45 - Module Error: /work/mealie/mealie/schema/admin
120:Traceback (most recent call last):
121-  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 232, in generate_typescript_types
122-    generate_typescript_defs(path_as_module, str(out_path), exclude=("MealieModel"))  # type: ignore
--
129:ERROR    2027-01-01T16:39:45 - Module Error: /work/mealie/mealie/schema/group
130:Traceback (most recent call last):
131-  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 232, in generate_typescript_types
132-    generate_typescript_defs(path_as_module, str(out_path), exclude=("MealieModel"))  # type: ignore
--
139:ERROR    2027-01-01T16:39:45 - Module Error: /work/mealie/mealie/schema/group
140:Traceback (most recent 
... [4145 more characters]
````
</details>

**18. Bash** 
````
git checkout -q mealie/schema frontend && PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes >/tmp/gen.log 2>&1; echo $?; uv run --frozen ruff format tests; git status --short; git diff tests/utils; uv run --frozen pytest -q -p no:logging -n 2 tests 2>&1 | tail -30
````
<details><summary>result, 2134 chars</summary>

````
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
221 files left unchanged
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/services/recipe/recipe_service.py
 M tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
 M tests/integration_tests/user_recipe_tests/test_recipe_crud.py
 D tests/integration_tests/user_recipe_tests/test_recipe_import_as.py
 M tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py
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
Command did not complete within its 600s timeout and was moved to the background (ID: b0o5yia6j). Output is being written to: /tmp/claude-0/-work-mealie/ae3176a1-7828-436e-8e95-00272bc6d424/tasks/b0o5yia6j.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

While the tests run, I'll bring the spec in line.


**19. Bash** 
````
cat > /tmp/spec.py <<'EOF'
from pathlib import Path
R = "spec/product/cooking/recipes/"
def sub(p, o, n):
    p = Path(p); s = p.read_text(); assert s.count(o) == 1, (p, o); p.write_text(s.replace(o, n))

m = R + "importing/migrations-bulk-and-zip.md"
s = Path(m).read_text()
a = s.index("### A recipe is created from a Mealie export zip"); b = s.index("### A pasted Mealie export keeps the recipe's structure")
s = s[:a] + s[b:]
a = s.index("#### A recipe zip needs a JSON file"); b = s.index("#### Sub-recipe links survive only inside the group")
Path(m).write_text(s[:a] + s[b:])
sub(m, "A recipe exported from Mealie, as a zip or as pasted JSON, is recreated in the importer's group.",
    "A recipe exported from Mealie and [pasted as JSON](#a-pasted-mealie-export-is-imported-as-it-is-not-scraped) is recreated in the importer's group.")
sub(m, "For a zip or pasted export, a unit", "For a pasted export, a unit")

w = R + "recipe-basics/writing-and-deleting.md"
sub(w, "A Mealie export, as a zip or pasted JSON, becomes", "A Mealie export, pasted as JSON, becomes")
sub(w, "A zip brings the image; pasted JSON brings no image, assets or comments.\nA zip over 100 MiB unpacked or over 100 files is refused with 413.",
    "It brings no image, assets or comments.")
s = Path(w).read_text()
a = s.index("#### A zip without a recipe"); b = s.index("#### Trying an address without saving")
Path(w).write_text(s[:a] + s[b:])

sub(R + "importing/general.md", "A recipe zip may hold 100 MiB in 100 files; a migration 5 GiB", "A migration may hold 5 GiB")

p = R + "importing/web-pages-and-pasted-input.md"
sub(p, "A Mealie zip or pasted export keeps", "A pasted Mealie export keeps")
sub(p, "An import from an address, pasted input, AI or a zip publishes", "An import from an address, pasted input or AI publishes")
s = Path(p).read_text()
a = s.index("#### The zip import page"); b = s.index("#### The scraper debugger shows what would be read")
Path(p).write_text(s[:a] + '''#### The zip import page cannot import

The page accepts one .zip file, says it must have been exported from Mealie and enables the button once a file is chosen.
The server takes no such upload, so every attempt shows the same general error message.

Verified by: end-to-end test

''' + s[b:])

f = "spec/product/cooking/foods-units-labels/matching-and-measures.md"
sub(f, "a zip import demands exact matches", "a recipe import demands exact matches")
sub(f, "#### Zip imports match exactly", "#### Recipe imports match exactly")
sub(f, "When a zip import brings", "When a pasted Mealie export or a migration brings")
EOF
python3 -I /tmp/spec.py && git diff --stat spec; grep -rniE "zip import|recipe zip|create/zip|export zip|\(#a-recipe-is-created|#a-zip|#a-recipe-zip|#zip-" spec
````
<details><summary>result, 521 chars</summary>

````
 .../foods-units-labels/matching-and-measures.md       |  6 +++---
 spec/product/cooking/recipes/importing/general.md     |  2 +-
 .../recipes/importing/migrations-bulk-and-zip.md      | 19 ++-----------------
 .../recipes/importing/web-pages-and-pasted-input.md   | 15 ++++-----------
 .../recipes/recipe-basics/writing-and-deleting.md     | 11 ++---------
 5 files changed, 12 insertions(+), 41 deletions(-)
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:248:#### The zip import page cannot import
````
</details>

**20. Bash** 
````
cat /tmp/claude-0/-work-mealie/ae3176a1-7828-436e-8e95-00272bc6d424/tasks/b0o5yia6j.output | tail -35
````
<details><summary>result, 3768 chars</summary>

````
 recipes_exports = "/api/recipes/exports"
 """`/api/recipes/exports`"""
 recipes_suggestions = "/api/recipes/suggestions"
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T16:40:22: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T16:40:22: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T16:40:22: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T16:40:22: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T16:40:22: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds
... [1268 more characters]
````
</details>

The output tail shows only startup logs, not the test summary. I'll run the suite again and capture the result.


**21. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests > /tmp/pytest.log 2>&1; echo exit $?; grep -E "^(FAILED|ERROR) |[0-9]+ passed" /tmp/pytest.log | cut -c1-220
````
<details><summary>result, 258 chars</summary>

````
Command running in background with ID: b162xw5rp. Output is being written to: /tmp/claude-0/-work-mealie/ae3176a1-7828-436e-8e95-00272bc6d424/tasks/b162xw5rp.output. You will be notified when it completes. To check interim output, use Read on that file path.
````
</details>

**22. Bash** 
````
python3 -I - <<'EOF'
from pathlib import Path
def sub(p, o, n):
    p = Path(p); s = p.read_text(); assert s.count(o) == 1, (p, o); p.write_text(s.replace(o, n))
sub("spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md",
    "every attempt shows the same general error message.\n", "every attempt shows the same general error message.\nThe button shows no loading state while uploading.\n")
sub("tests/integration_tests/user_recipe_tests/test_recipe_crud.py",
    "    recipe_data[organizer] = [{\"id\": str(other.id), \"name\": \"\", \"slug\": \"\"}]\n    paste_recipe_data(api_client, unique_user, recipe_data)\n",
    "    recipe_data[organizer] = [{\"id\": str(other.id), \"name\": \"\", \"slug\": \"\"}]\n    assert paste_recipe_data(api_client, unique_user, recipe_data).status_code == 201\n")
EOF
git diff spec mealie tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py; uv run --frozen ruff check tests; uv run --frozen ruff format --check tests; uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_crud.py -k blank_organizer 2>&1 | grep -E "passed|failed"
````
<details><summary>result, 15985 chars</summary>

````
diff --git a/mealie/routes/recipe/recipe_crud_routes.py b/mealie/routes/recipe/recipe_crud_routes.py
index 1c6bd44..9a10e37 100644
--- a/mealie/routes/recipe/recipe_crud_routes.py
+++ b/mealie/routes/recipe/recipe_crud_routes.py
@@ -28,11 +28,7 @@ from pydantic import UUID4
 from slugify import slugify
 
 from mealie.core import exceptions
-from mealie.core.dependencies import (
-    get_temporary_zip_path,
-)
 from mealie.pkgs import cache, img, safehttp
-from mealie.pkgs.archive import ArchiveTooLargeError
 from mealie.repos.all_repositories import get_repositories
 from mealie.routes._base import controller
 from mealie.routes._base.permissions import forbidden, not_found
@@ -540,26 +536,6 @@ class RecipeController(BaseRecipeController):
     # ==================================================================================================================
     # Other Create Operations
 
-    @router.post("/create/zip", status_code=201)
-    def create_recipe_from_zip(self, archive: UploadFile = File(...)):
-        """Create recipe from archive"""
-        with get_temporary_zip_path() as temp_path:
-            try:
-                recipe = self.service.create_from_zip(archive, temp_path)
-            except ArchiveTooLargeError as e:
-                raise HTTPException(
-                    status_code=status.HTTP_413_CONTENT_TOO_LARGE,
-                    detail=ErrorResponse.respond(message="Archive is too large to import"),
-                ) from e
-            self.publish_event(
-                event_type=EventTypes.recipe_created,
-                document_data=EventRecipeData(operation=EventOperation.create, recipe_slug=recipe.slug),
-                group_id=recipe.group_id,
-                household_id=recipe.household_id,
-            )
-
-        return recipe.slug
-
     @router.post("/create/image", status_code=201, deprecated=True, include_in_schema=False)
     async def create_recipe_from_image(
         self,
diff --git a/mealie/services/recipe/recipe_service.py b/mealie/services/recipe/recipe_service.py
index 3af610b..7c42ccf 100644
--- a/mealie/services/recipe/recipe_service.py
+++ b/mealie/services/recipe/recipe_service.py
@@ -1,22 +1,17 @@
 from __future__ import annotations
 
-import json
-import shutil
 from datetime import UTC, datetime
 from pathlib import Path
 from shutil import copytree, rmtree
 from textwrap import dedent
 from typing import Any
 from uuid import UUID, uuid4
-from zipfile import ZipFile
 
 import s
... [13485 more characters]
````
</details>

The code, tests and spec edits are in place. I'm waiting for the full test run to finish before committing.


**23. Bash** 
````
cat /tmp/claude-0/-work-mealie/ae3176a1-7828-436e-8e95-00272bc6d424/tasks/b162xw5rp.output; grep -nE "passed|failed|^FAILED|^ERROR " /tmp/pytest.log | grep -v "^\d*:\[" | tail -15 | cut -c1-220
````
<details><summary>result, 6080 chars</summary>

````
exit 1
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py::test_duration_persists_edits_clears_and_exports_for_pasted_import[None]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py::test_duration_persists_edits_clears_and_exports_for_pasted_import[0]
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
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp
... [3580 more characters]
````
</details>

Apart from the failures you listed, the two step duration tests I moved to pasting fail. Checking why.


**24. Bash** 
````
uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py -k pasted > /tmp/d.log 2>&1; grep -nE "^E |^>|passed|failed" /tmp/d.log | head -30 | cut -c1-600
````
<details><summary>result, 288 chars</summary>

````
50:>       assert response.status_code == 201
51:E       assert 400 == 201
52:E        +  where 400 = <Response [400 Bad Request]>.status_code
145:>       assert response.status_code == 201
146:E       assert 400 == 201
147:E        +  where 400 = <Response [400 Bad Request]>.status_code
````
</details>

The cause is in my test edit: this export uses camelCase keys, so the snake_case ingredient I added was ignored.


**25. Bash** 
````
python3 -I - <<'EOF'
from pathlib import Path
p = Path("tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py"); s = p.read_text()
o = 'imported["recipe_ingredient"] = [{"reference_id": str(uuid4()), "note": "salt"}]'
assert o in s
p.write_text(s.replace(o, 'imported["recipeIngredient"] = [{"referenceId": str(uuid4()), "note": "salt"}]'))
EOF
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py > /tmp/d.log 2>&1; echo $?; grep -E "^(FAILED|ERROR) | passed" /tmp/d.log | tail; uv run --frozen ruff format --check tests; uv run --frozen ruff check mealie tests
git add -A && git commit -q -F - <<'EOF'
feat!: remove creating a recipe from an export zip

Removes POST /api/recipes/create/zip and the service code and limits that
only served it. Pasting a Mealie export, recipe zip downloads and the
migrations are unchanged. Tests of rules that still hold for pasted
exports now go through the paste route.

The web app's zip import page is removed separately; until then every
upload there fails.
EOF
sh ci/check-spec.sh main; echo spec $?; git status --short; git log --stat -1 | tail -14
````
<details><summary>result, 1871 chars</summary>

````
1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.25ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
221 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
🔍 3 Total (in 23ms) 🔗 3 Unique ✅ 1 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
spec 0

 mealie/routes/recipe/recipe_crud_routes.py         |  24 ---
 mealie/services/recipe/recipe_service.py           |  50 +----
 .../foods-units-labels/matching-and-measures.md    |   6 +-
 spec/product/cooking/recipes/importing/general.md  |   2 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |  19 +-
 .../importing/web-pages-and-pasted-input.md        |  14 +-
 .../recipes/recipe-basics/writing-and-deleting.md  |  11 +-
 .../test_recipe_create_from_mealie_export.py       |   2 +-
 .../user_recipe_tests/test_recipe_crud.py          | 218 +++++++--------------
 .../user_recipe_tests/test_recipe_import_as.py     |  68 -------
 .../user_recipe_tests/test_recipe_step_duration.py |  10 +-
 tests/utils/api_routes/__init__.py                 |   2 -
 12 files changed, 87 insertions(+), 339 deletions(-)
````
</details>

The commit went through, but `test_read_update` failed in that last run. It passed in the full run, so I'm checking whether it's flaky or caused by my change.


**26. Bash** 
````
grep -nE "^E |^>|^tests.*Error|test_recipe_crud.py:[0-9]+" /tmp/d.log | head -30 | cut -c1-600; grep -n -A40 "^def test_read_update(" tests/integration_tests/user_recipe_tests/test_recipe_crud.py; for i in 1 2 3; do uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/e.log 2>&1; echo $?; grep -E "^(FAILED|ERROR) " /tmp/e.log; done
````
<details><summary>result (error), 1929 chars</summary>

````
Exit code 1
23:>       assert response.status_code == 200
24:E       assert 404 == 200
25:E        +  where 404 = <Response [404 Not Found]>.status_code
27:tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1134: AssertionError
1126:def test_read_update(
1127-    api_client: TestClient,
1128-    unique_user: TestUser,
1129-    recipe_categories: list[CategoryOut],
1130-):
1131-    recipe_data = recipe_test_data[0]
1132-    recipe_url = api_routes.recipes_slug(recipe_data.expected_slug)
1133-    response = api_client.get(recipe_url, headers=unique_user.token)
1134-    assert response.status_code == 200
1135-
1136-    recipe = json.loads(response.text)
1137-
1138-    test_notes = [
1139-        {"title": "My Test Title1", "text": "My Test Text1"},
1140-        {"title": "My Test Title2", "text": "My Test Text2"},
1141-    ]
1142-
1143-    recipe["notes"] = test_notes
1144-
1145-    recipe["recipeCategory"] = [x.model_dump() for x in recipe_categories]
1146-
1147-    response = api_client.put(recipe_url, json=utils.jsonify(recipe), headers=unique_user.token)
1148-
1149-    assert response.status_code == 200
1150-    assert json.loads(response.text).get("slug") == recipe_data.expected_slug
1151-
1152-    response = api_client.get(recipe_url, headers=unique_user.token)
1153-    assert response.status_code == 200
1154-    recipe = json.loads(response.text)
1155-
1156-    assert [{"title": n["title"], "text": n["text"]} for n in recipe["notes"]] == test_notes
1157-
1158-    assert len(recipe["recipeCategory"]) == len(recipe_categories)
1159-
1160-    test_name = [x.name for x in recipe_categories]
1161-    for cats in zip(recipe["recipeCategory"], recipe_categories, strict=False):
1162-        assert cats[0]["name"] in test_name
1163-
1164-
1165-@pytest.mark.parametrize("use_patch", [True, False])
1166-def test_update_many(api_client: TestClient, unique_user: TestUser, use_patch: bool):
0
0
0
````
</details>

`POST /api/recipes/create/zip` is gone, along with the service method and the two size limits that only served it. It's committed on this branch. Pasting, zip downloads and the migrations are unchanged, and the spec check passes.

**What you lose by pasting instead**
- **Pictures and attachments:** a paste brings neither, and the zip import did bring the picture.
- **Recipes without ingredients:** these aren't recognised as a Mealie export, so they go to the web scraper instead.
- **Downloaded zips:** they can't be uploaded again. The JSON file inside can still be pasted.
- **The web page:** until your follow-up change, the app still offers zip import and every upload fails.

**Tests**
- I moved the zip tests for rules that still apply (ownership, group isolation, matching, ids, extras, step durations) to the paste route, and deleted the zip-only ones.
- The last full run failed only on the tests you listed and my two step duration tests. I had edited those wrongly; they pass now, and I didn't repeat the full run afterwards.
- `test_read_update` failed once in a later three-file run. It relies on a recipe made by an earlier test, so splitting tests across two workers can break it. Its file passed three times on its own.
- I regenerated only the test route helpers, because no schema changed. A full code generation run hit an environment error in the TypeScript types step and reordered unrelated files, so I reverted that.

**Spec changes you didn't ask for**
- "The zip import page cannot import": every upload now shows the general error. It replaces the two entries about the page.
- "Importing Mealie's own recipes": now links to the rule on what counts as a pasted export.
- "Recipe imports match exactly" (was "Zip imports…"): now covers pasted exports and migrations.

No decisions changed. No kinds of verification changed, and there's nothing new to check by hand.

For the follow-up change: besides the page, `frontend/app/lib/api/user/recipes/recipe.ts` still names the removed address. The old v1 migration guide in `docs/` also still lists it, and I left that as it is.
