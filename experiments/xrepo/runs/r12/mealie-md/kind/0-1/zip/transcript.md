# 0-1 / zip


**1. Bash** 
````
cat spec/README.md && ls spec && git status && git log --oneline | head -5 && grep -rniE "create/zip|from_zip|fromzip|recipe_zip|create_from_zip|createFromZip" --include=* -I . --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.venv --exclude-dir=.nuxt --exclude-dir=.output
````
<details><summary>result, 16769 chars</summary>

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
... [14269 more characters]
````
</details>

**2. Bash** 
````
cat mealie/services/recipe/recipe_service.py; sed -n 500,600p mealie/routes/recipe/recipe_crud_routes.py; sed -n 1,80p mealie/routes/recipe/recipe_crud_routes.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (43.5KB). Full output saved to: /root/.claude/projects/-work-mealie/c62f07c8-3b10-4c62-8196-e622d02c966a/tool-results/bhfjslqj9.txt

Preview (start and end):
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
[… 41.6KB omitted …]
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
from mealie.services.recipe.ai_recipe_service import AIProviderNotEnabledError, AIRecipeService, DocumentReadError
from mealie.services.recipe.import_workflow.exceptions import NoRecipeDataError
from mealie.services.recipe.mealie_export import InvalidMealieExportError, parse_mealie_export
from mealie.services.recipe.recipe_data_service import (
    InvalidDomainError,
    NotAnImageError,
    RecipeDataService,
)
from mealie.services.scraper.recipe_bulk_scraper import RecipeBulkScraperService
from mealie.services.scraper.scraped_extras import ScrapedExtras, ScraperContext
from mealie.services.scraper.scraper import create_from_html
</persisted-output>
````
</details>

**3. Bash** 
````
cat spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md; cat spec/glossary.md; find spec -name '*.md' | xargs wc -c; grep -rniE "zip|archive" spec
````
<details><summary>result, 27881 chars</summary>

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
... [25381 more characters]
````
</details>

**4. Bash** 
````
sed -n 1,140p mealie/services/recipe/recipe_service.py
````
<details><summary>result, 5411 chars</summary>

````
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

MAX_RECIPE_ZIP_ENTRIES = 100

RECIPE_CREATED_EVENT_SUBJECT = "recipe.recipe-created"


class RecipeServiceBase(BaseService):
    def __init__(self, repos: AllRepositories, user: PrivateUser, household: HouseholdOut, translator: Translator):
        self.repos = repos
        self.user = user
        self.household = household

        if repos.group_id != user.group_id != household.group_id:
            raise Exception("group ids do not match")
        if repos.household_id != user.household_id != household.i
... [2911 more characters]
````
</details>

**5. Bash** 
````
sed -n 140,640p mealie/services/recipe/recipe_service.py
````
<details><summary>result, 21400 chars</summary>

````
                "user_id": self.repos.uuid_to_str(self.user.id),
                "household_id": self.repos.uuid_to_str(self.household.id),
                "group_id": self.repos.uuid_to_str(self.user.group_id),
                "recipe_slugs": recipe_slugs,
            },
        ).scalar()

        return bool(result)

    def can_lock_unlock(self, recipe: RecipeOut) -> bool:
        return recipe.user_id == self.user.id

    def check_assets(self, recipe: RecipeOut, original_slug: str) -> None:
        """Checks if the recipe slug has changed, and if so moves the assets to a new file with the new slug."""
        if original_slug != recipe.slug:
            current_dir = self.directories.RECIPE_DATA_DIR.joinpath(original_slug)

            try:
                copytree(current_dir, recipe.directory, dirs_exist_ok=True)
                self.logger.debug(f"Renaming Recipe Directory: {original_slug} -> {recipe.slug}")
            except FileNotFoundError:
                self.logger.error(f"Recipe Directory not Found: {original_slug}")

        all_asset_files = [x.file_name for x in recipe.assets]

        for file in recipe.asset_dir.iterdir():
            if file.is_dir():
                continue
            if file.name not in all_asset_files:
                file.unlink()

    def delete_assets(self, recipe: RecipeOut) -> None:
        recipe_dir = recipe.directory
        rmtree(recipe_dir, ignore_errors=True)
        self.logger.info(f"Recipe Directory Removed: {recipe.slug}")

    def _recipe_creation_factory(self, name: str, additional_attrs: dict | None = None) -> RecipeDraft:
        """
        Builds the draft that a new recipe is saved from, owned by the current user and household.
        Recipes should not be saved from drafts built elsewhere, or they could keep another owner.
        """
        additional_attrs = additional_attrs or {}
        additional_attrs["name"] = name
        additional_attrs["user_id"] = self.user.id
        additional_attrs["household_id"] = self.household.id
        additional_attrs["group_id"] = self.household.group_id

        if additional_attrs.get("tags"):
            for i in range(len(additional_attrs.get("tags", []))):
                additional_attrs["tags"][i]["group_id"] = self.user.group_id

        return RecipeDraft(**additional_attrs)

    def get_one(self, slug_or_id: str | UUID) -> RecipeOut:
        if isinstance(slug_or_id, str):
            try:
                slug_or_id = UUID(slug_or_id)
 
... [18900 more characters]
````
</details>

**6. Bash** 
````
sed -n 520,600p mealie/routes/recipe/recipe_crud_routes.py; grep -nE "ArchiveTooLarge|zipfile|File\(|UploadFile|shutil|temporary|get_temporary|exceptions|handle_exceptions|def mixins|parse_mealie_export" -A0 mealie/routes/recipe/recipe_crud_routes.py; cat mealie/pkgs/archive*.py mealie/pkgs/archive/*.py 2>/dev/null; cat mealie/services/recipe/mealie_export.py
````
<details><summary>result, 10138 chars</summary>

````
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
            except ArchiveTooLargeError as e:
                raise HTTPException(
                    status_code=status.HTTP_413_CONTENT_TOO_LARGE,
                    detail=ErrorResponse.respond(message="Archive is too large to import"),
                ) from e
            self.publish_event(
                event_type=EventTypes.recipe_created,
                document_data=EventRecipeData(operation=EventOperation.create, recipe_slug=recipe.slug),
                group_id=recipe.group_id,
                household_id=recipe.household_id,
            )

        return recipe.slug

    @router.post("/create/image", status_code=201, deprecated=True, include_in_schema=False)
    async def create_recipe_from_image(
        self,
        images: list[UploadFile] = File(...),
        translate_language: str | None = Query(None, alias="translateLanguage"),
    ):
        """
        Deprecated in favor of `/create/ai`, which accepts images alongside other content.
        Kept so existing integrations keep working.
        """

        req = ScrapeRecipeAI(translate_language=translate_language)
        async for event in self._create_recipe_with_ai(req, images):
            if isinstance(
... [7638 more characters]
````
</details>

**7. Bash** 
````
grep -rnE "ArchiveBudget|ArchiveTooLarge|extract_zip|safe_extract|mealie.pkgs.archive|from_zip|old_group|_transform_user_id|_recipe_creation_factory|clean_zip|import_mealie|_resolve|_process_mealie|exported|recipe_zip|RecipeZip|too.large" mealie tests dev --include=*.py --include=*.json | grep -v "lang/messages/[a-df-z]" ; ls ci; cat ci/check-spec.sh
````
<details><summary>result, 2085 chars</summary>

````
<persisted-output>
Output too large (33.3KB). Full output saved to: /root/.claude/projects/-work-mealie/c62f07c8-3b10-4c62-8196-e622d02c966a/tool-results/bzbkedist.txt

Preview (start and end):
mealie/middleware/body_size_limit.py:9:        super().__init__(status_code=HTTP_413_CONTENT_TOO_LARGE, detail="Request body is too large")
mealie/middleware/body_size_limit.py:64:        response = JSONResponse({"detail": "Request body is too large"}, status_code=HTTP_413_CONTENT_TOO_LARGE)
mealie/services/parser_services/parser_utils/unit_utils.py:45:    def _resolve_ounce(self, unit_1: Unit, unit_2: Unit) -> tuple[Unit, Unit]:
[… 31.5KB omitted …]
}
code=$(changed Spec $CODE ":!$SPEC"); spec=$(changed Code "$SPEC" ":!$SPEC/README.md")
[ -z "$code" ] || [ -n "$spec" ] || no "The code changed and $SPEC didn't. Bring them together, or say in the commit message \`Spec: none (<reason>)\`:" $code
[ -z "$spec" ] || [ -n "$code" ] || no "$SPEC changed and the code didn't. Bring them together, or say in the commit message \`Code: none (<reason>)\`:" $spec

# A commit that says `Spec: moved` has the same sentences on the same levels, and the same entries, before and after, so nobody has to read it. Only the `#` headings that open a file and the paths in links may differ
lines() { git grep -h '' "$1" -- "$SPEC" ":!$SPEC/README.md" | awk '/^ *(```|~~~)/ {code = !code} code && /^#/ {$0 = " " $0} 1' | sed -E 's/\]\([^):#]*#/](#/g; s/\]\([^):#]*\/([^):#\/]*)\)/](\1)/g'; }
text() { lines "$1" | awk '/^# /{level=""} /^## /{level=$2} !/^#/ && NF {print level ": " $0}' | sort; }
heads() { lines "$1" | grep "^$2 " | sed 's/^#* *//' | sort -u; }
lost() { { heads "$1" '####*'; heads "$2" '##*'; heads "$2" '##*'; } | sort | uniq -u; } # the entries of one side that the other doesn't have
for c in $(git log --no-merges --format=%h --grep='^Spec: moved' "$base..HEAD"); do
    [ "$(text "$c~1")" = "$(text "$c")" ] && [ -z "$(lost "$c~1" "$c")$(lost "$c" "$c~1")" ] || no "$c says that it only moves, but it changes a sentence, an entry or its level"
done
exit $bad
</persisted-output>
````
</details>

**8. Bash** 
````
grep -rnE "ArchiveBudget|ArchiveTooLarge|mealie\.pkgs\.archive|get_temporary_zip_path|create_from_zip|_transform_|clean_recipe_dict|_get_data_matcher|_replace_taken_id|old_group|test_recipe_exports|safe_extract|extract_zip" mealie tests dev --include=*.py
````
<details><summary>result, 12340 chars</summary>

````
mealie/services/query_filter/builder.py:384:            return cls._transform_model_attr(column_alias, column_alias.type)
mealie/services/query_filter/builder.py:386:        order_attr = cls._transform_model_attr(order_attr, order_attr.type)
mealie/services/query_filter/builder.py:406:    def _transform_model_attr(cls, model_attr: InstrumentedAttribute, model_attr_type: Any) -> InstrumentedAttribute:
mealie/services/query_filter/builder.py:421:        model_attr = cls._transform_model_attr(model_attr, model_attr_type)
mealie/services/recipe/recipe_service.py:19:from mealie.pkgs.archive import ArchiveBudget
mealie/services/recipe/recipe_service.py:250:    def _transform_user_id(self, user_id: str) -> str:
mealie/services/recipe/recipe_service.py:258:    def _transform_category_or_tag(self, data: dict, repo: RepositoryGeneric) -> dict | None:
mealie/services/recipe/recipe_service.py:274:    def _transform_tool(self, data: dict) -> dict | None:
mealie/services/recipe/recipe_service.py:293:    def _transform_referenced_recipe(self, data: dict) -> dict | None:
mealie/services/recipe/recipe_service.py:305:    def _get_data_matcher(self) -> DataMatcher:
mealie/services/recipe/recipe_service.py:325:    def _transform_food(self, data: dict[str, Any] | Any) -> dict[str, Any] | None:
mealie/services/recipe/recipe_service.py:337:        existing_food = self._get_data_matcher().find_food_match(name)
mealie/services/recipe/recipe_service.py:355:    def _transform_unit(self, data: dict[str, Any] | Any) -> dict[str, Any] | None:
mealie/services/recipe/recipe_service.py:369:        matcher = self._get_data_matcher()
mealie/services/recipe/recipe_service.py:406:                return self._transform_user_id(str(data))
mealie/services/recipe/recipe_service.py:424:            return self._transform_category_or_tag(data, self.repos.categories)
mealie/services/recipe/recipe_service.py:426:            return self._transform_category_or_tag(data, self.repos.tags)
mealie/services/recipe/recipe_service.py:428:            return self._transform_food(data)
mealie/services/recipe/recipe_service.py:430:            return self._transform_unit(data)
mealie/services/recipe/recipe_service.py:432:            return self._transform_tool(data)
mealie/services/recipe/recipe_service.py:434:            return self._transform_referenced_recipe(data)
mealie/services/recipe/recipe_service.py:441:    def _replace_taken_id(self, recipe: dict[str, Any]) -> dict[str, Any]:
mealie/services/recipe/recipe
... [9840 more characters]
````
</details>

**9. Bash** 
````
sed -n 340,1200p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 2068 chars</summary>

````
<persisted-output>
Output too large (34.3KB). Full output saved to: /root/.claude/projects/-work-mealie/c62f07c8-3b10-4c62-8196-e622d02c966a/tool-results/bgp7yoer7.txt

Preview (start and end):
    assert "done" in event_types
    done_event = next(e for e in events if e["event"] == "done")
    assert done_event["data"]["slug"] == recipe_data.expected_slug

    assert any(e["event"] == "progress" for e in events)


def test_create_by_html_or_json_stream_error(
    api_client: TestClient,
    unique_user: TestUser,
    monkeypatch: MonkeyPatch,
):
    async def raise_error(*args, **kwargs):
        raise Exception("Test scrape error")

[… 32.5KB omitted …]
    assert r.status_code == 201

    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
    assert fetched_recipe
    assert fetched_recipe.recipe_ingredient
    assert len(fetched_recipe.recipe_ingredient) == 2
    assert fetched_recipe.recipe_ingredient[0].food
    assert fetched_recipe.recipe_ingredient[0].unit
    assert fetched_recipe.recipe_ingredient[0].food.name == food_name
    assert fetched_recipe.recipe_ingredient[0].unit.name == unit_name
    assert str(fetched_recipe.recipe_ingredient[0].food.id) != str(invalid_food.id)
    assert str(fetched_recipe.recipe_ingredient[0].unit.id) != str(invalid_unit.id)
    # the same new food should be reused for the second ingredient
    assert fetched_recipe.recipe_ingredient[1].food
    assert str(fetched_recipe.recipe_ingredient[1].food.id) == str(fetched_recipe.recipe_ingredient[0].food.id)


def test_create_by_name_has_no_ingredients_or_steps(api_client: TestClient, unique_user: TestUser):
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user.token)
    assert response.status_code == 201
    slug = json.loads(response.text)

    response = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.token)
    assert response.status_code == 200
    recipe = json.loads(response.text)

    assert recipe["recipeIngredient"] == []
</persisted-output>
````
</details>

**10. Bash** 
````
sed -n 1,80p tests/integration_tests/user_recipe_tests/test_recipe_crud.py; ls tests/integration_tests/user_recipe_tests/ tests/unit_tests tests/unit_tests/*/ | head -80; grep -rnE "mealie_export|create/url/html|html-or-json|create_html_or_json|include_categories|includeCategories" tests --include=*.py | head -30
````
<details><summary>result, 9151 chars</summary>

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
... [6651 more characters]
````
</details>

**11. Bash** 
````
for f in spec/product/general.md spec/product/cooking/general.md spec/product/cooking/recipes/general.md spec/product/cooking/recipes/importing/general.md spec/product/cooking/recipes/recipe-basics/general.md; do echo "=== $f"; cat $f; done; cat spec/technical/*.md
````
<details><summary>result, 2182 chars</summary>

````
<persisted-output>
Output too large (50.6KB). Full output saved to: /root/.claude/projects/-work-mealie/c62f07c8-3b10-4c62-8196-e622d02c966a/tool-results/ba70t34tr.txt

Preview (start and end):
=== spec/product/general.md
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
[… 48.7KB omitted …]
Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

### Randomize adds the new meal before it removes the old one

The new random entry is created first, so a failure does not lose the current entry.

### Recipe filtering has one list of fields

Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
Why: A field added once shows up everywhere.
</persisted-output>
````
</details>

**12. Bash** 
````
cd /work/mealie/spec/product && sed -n 20,60p cooking/foods-units-labels/matching-and-measures.md; sed -n 45,75p cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 165,185p cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 140,160p cooking/recipes/importing/web-pages-and-pasted-input.md; sed -n 212,265p cooking/recipes/importing/web-pages-and-pasted-input.md; grep -rn "migrations-bulk-and-zip\|#a-recipe-is-created\|#a-recipe-zip\|#zip-\|#a-zip\|#the-zip\|#a-failed-zip\|#importing-mealies\|#mealie-imports\|#zip" . 
````
<details><summary>result, 6908 chars</summary>

````
### Matching written names

The product finds the group's food or unit behind a piece of text, for parsing, imports and shopping items.

Verified by: integration test

#### Names are matched in a normalized form

Matching text to a food or unit ignores accents (letters are transliterated), case, surrounding spaces and punctuation other than quote marks, and compares at most 255 characters.

Verified by: integration test

#### How close is close enough depends on the use

An exact normalized match wins; otherwise the most similar name is taken only above a similarity threshold, which each use sets for itself.

Why: Uses differ in risk: a zip import demands exact matches so that distinct foods or units from another server are not merged.

Verified by: integration test

#### Thresholds when parsing ingredients

Parsing an ingredient line accepts a food from a similarity of 85 out of 100 and a unit from 70.

Verified by: integration test

#### Threshold when labelling shopping items

A shopping item's text takes a food's label from a similarity of 80 out of 100 to one of the food's names.

Verified by: integration test

#### Zip imports match exactly

When a zip import brings a food or unit unknown by id, only an exact normalized name, plural, alias or abbreviation reuses an existing one.

Verified by: integration test

#### The oldest entry wins a shared name

When several foods, or several units, answer to the same normalized name, plural, abbreviation or alias, matching picks the one created first.

#### Creating a recipe from a web page or pasted HTML or JSON

A recipe is read from a URL, or from pasted HTML or schema.org JSON, and saved; the answer is its slug, or a stream that reports progress and ends with the slug or an error.
When nothing can be read the request fails with 400.
Tags and categories of the source are taken only when asked for.

Verified by: integration test

#### Importing a recipe exported from Mealie

A Mealie export, as a zip or pasted JSON, becomes a new recipe of the importer and their household with its structure kept.
Whether it is public follows the importing household.
Organizers, foods, units and tools are matched in the importing group or created there, a sub-recipe link is kept only within that group, and an id already in use is replaced.
A zip brings the image; pasted JSON brings no image, assets or comments.
A zip over 100 MiB unpacked or over 100 files is refused with 413.

Verified by: integration test

#### Saving chang
... [4408 more characters]
````
</details>

**13. Bash** 
````
cat ci/check-spec.sh; grep -rn "UnexpectedNone" mealie; grep -n "json\.\|shutil\|ZipFile\|UploadFile" mealie/services/recipe/recipe_service.py
````
<details><summary>result, 8807 chars</summary>

````
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (30)
set -uf
SPEC=${SPEC:-spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-30}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $0; sub(/^## */, "", h); sub(/ *$/, "", h); if (end || (h != a && h 
... [6307 more characters]
````
</details>

**14. Bash** 
````
sed -n 405,620p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 9322 chars</summary>

````
    assert response.status_code == 400
    assert response.json()["detail"]["message"] == ParserErrors.BAD_RECIPE_DATA.value


def test_create_recipe_from_zip(api_client: TestClient, unique_user: TestUser, tempdir: str):
    database = unique_user.repos
    recipe_name = random_string()
    recipe = RecipeDraft(
        id=uuid4(),
        user_id=unique_user.user_id,
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
    )

    r = api_client.post(api_routes.recipes_create_zip, files=zip_recipe(tempdir, recipe), headers=unique_user.token)
    assert r.status_code == 201

    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
    assert fetched_recipe


def test_create_recipe_from_zip_rejects_archive_over_size_limit(
    api_client: TestClient, unique_user: TestUser, tempdir: str, monkeypatch: MonkeyPatch
):
    monkeypatch.setattr(recipe_service_module, "MAX_RECIPE_ZIP_SIZE", 1024)
    recipe_name = random_string()
    recipe_data = {"name": recipe_name, "slug": recipe_name, "description": "0" * 2048}

    r = api_client.post(
        api_routes.recipes_create_zip, files=zip_recipe_data(tempdir, recipe_data), headers=unique_user.token
    )
    assert r.status_code == 413

    assert unique_user.repos.recipes.get_by_slug(unique_user.group_id, recipe_name) is None


def test_create_recipe_from_zip_reimport_into_same_instance(api_client: TestClient, unique_user: TestUser):
    """A recipe exported from this instance can be imported back into it.

    The export keeps the original id, which collides with the recipe it was exported from.
    """
    recipe_name = random_string()
    slug = api_client.post(api_routes.recipes, json={"name": recipe_name}, headers=unique_user.token).json()
    original = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.token).json()

    export = api_client.get(
        api_routes.recipes_slug_exports(slug), params={"template_name": "zip"}, headers=unique_user.token
    )
    assert export.status_code == 200

    r = api_client.post(api_routes.recipes_create_zip, files={"archive": export.content}, headers=unique_user.token)
    assert r.status_code == 201

    imported = api_client.get(api_routes.recipes_slug(r.json()), headers=unique_user.token).json()
    assert imported["id"] != original["id"]

    # the recipe it was exported from is still there, untouched
    still_there = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.t
... [6822 more characters]
````
</details>

**15. Bash** 
````
sed -n 620,900p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 11653 chars</summary>

````
    r = api_client.post(
        api_routes.recipes_create_zip, files={"archive": Path(zip_file).read_bytes()}, headers=unique_user.token
    )
    assert r.status_code == 201


def test_create_recipe_from_zip_id_taken_in_another_group(
    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
):
    """Recipe ids are unique across groups, so a collision outside our own group must be handled."""
    recipe_name = random_string()
    other_slug = api_client.post(api_routes.recipes, json={"name": recipe_name}, headers=g2_user.token).json()
    other_recipe = api_client.get(api_routes.recipes_slug(other_slug), headers=g2_user.token).json()

    recipe = RecipeDraft(
        id=other_recipe["id"],
        user_id=unique_user.user_id,
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
    )
    r = api_client.post(api_routes.recipes_create_zip, files=zip_recipe(tempdir, recipe), headers=unique_user.token)
    assert r.status_code == 201

    imported = api_client.get(api_routes.recipes_slug(r.json()), headers=unique_user.token).json()
    assert imported["id"] != other_recipe["id"]

    # the other group's recipe is untouched
    still_there = api_client.get(api_routes.recipes_slug(other_slug), headers=g2_user.token)
    assert still_there.status_code == 200
    assert still_there.json()["id"] == other_recipe["id"]


def test_create_recipe_from_zip_tool_from_another_group(
    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
):
    """A tool id from another group must not move or rename that group's tool."""
    other_name = random_string()
    other_tool = g2_user.repos.tools.create(ToolSave(name=other_name, group_id=g2_user.group_id))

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
    assert 
... [9153 more characters]
````
</details>

**16. Bash** 
````
sed -n 900,1190p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 11388 chars</summary>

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
... [8888 more characters]
````
</details>

**17. Bash** 
````
cat tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
````
<details><summary>result, 13121 chars</summary>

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
      
... [10621 more characters]
````
</details>

**18. Bash** 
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
    a = s.index(start); b = s.index(end, a)
    p.write_text(s[:a] + s[b:]); return s[a:b]

svc = "mealie/services/recipe/recipe_service.py"
cut(svc, "    def create_from_zip(", "    def duplicate_one(")
cut(svc, "MAX_RECIPE_ZIP_SIZE = ", "RECIPE_CREATED_EVENT_SUBJECT")
for line in ["import json\n", "import shutil\n", "from zipfile import ZipFile\n", "from fastapi import UploadFile\n", "from mealie.pkgs.archive import ArchiveBudget\n"]:
    sub(svc, "\n" + line, "\n")
sub(svc, "zip imports should rematch", "imports should rematch")

routes = "mealie/routes/recipe/recipe_crud_routes.py"
cut(routes, '    @router.post("/create/zip"', '    @router.post("/create/image"')
sub(routes, "    get_temporary_zip_path,\n", "")
sub(routes, "from mealie.pkgs.archive import ArchiveTooLargeError\n", "")

sub("tests/utils/api_routes/__init__.py", 'recipes_create_zip = "/api/recipes/create/zip"\n"""`/api/recipes/create/zip`"""\n', "")

# move the tests of behaviour that pasting shares to the paste tests
crud = "tests/integration_tests/user_recipe_tests/test_recipe_crud.py"
block = cut(crud, "def test_create_recipe_from_zip(", "def test_create_by_name_has_no_ingredients_or_steps(")
tests = {}
for chunk in re.split(r"\n\n\n(?=@pytest|def )", block.rstrip()):
    name = re.search(r"def (\w+)", chunk).group(1)
    tests[name] = chunk
for name in ["test_create_recipe_from_zip", "test_create_recipe_from_zip_rejects_archive_over_size_limit",
             "test_create_recipe_from_zip_reimport_into_same_instance"]:
    del tests[name]
moved = "\n\n\n".join(tests.values()) + "\n"

k = "test_create_recipe_from_zip_without_id"
a = moved.index(f"def {k}("); b = moved.index("def test_create_recipe_from_zip_id_taken", a)
moved = moved[:a] + f'''def {k.replace("from_zip", "from_zip")}(api_client: TestClient, unique_user: TestUser):
    """An export whose recipe has no id at all is imported as-is."""
    recipe_name = random_string()
    recipe_data = {{"name": recipe_name, "slug": recipe_name, "group_id": str(unique_user.group_id)}}

    r = paste_data(api_client, unique_user, recipe_data)
    assert r.status_code == 201


''' + moved[b:]

old_export = '''    r = api_client.post(api_routes.recipes_create_zip, files={"archive": export.content}, headers=unique_user.token)'''
a = moved.index("    export = api_client.get(\n")
b = moved.index(old_export, a) + len(old_export)
moved = moved[:a] + "    r = paste(api_client, unique_user, snake_case_export(api_client, unique_user, slug))" + moved[b:]

moved = re.sub(r"api_client\.post\(\s*api_routes\.recipes_create_zip, files=zip_recipe\(tempdir, recipe\), headers=unique_user\.token\s*\)",
               "paste_recipe(api_client, unique_user, reci
... [5167 more characters]
````
<details><summary>result, 15888 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
error: Failed to parse mealie/routes/recipe/recipe_crud_routes.py:32:1: Expected one or more symbol names after import
1 file reformatted, 710 files left unchanged
 mealie/routes/recipe/recipe_crud_routes.py         |  22 -
 mealie/services/recipe/recipe_service.py           |  50 +-
 .../foods-units-labels/matching-and-measures.md    |   6 +-
 spec/product/cooking/recipes/importing/general.md  |   2 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |  19 +-
 .../importing/web-pages-and-pasted-input.md        |  10 +-
 .../recipes/recipe-basics/writing-and-deleting.md  |  11 +-
 .../test_recipe_create_from_mealie_export.py       | 733 ++++++++++++++++++-
 .../user_recipe_tests/test_recipe_crud.py          | 781 ---------------------
 tests/utils/api_routes/__init__.py                 |   2 -
 10 files changed, 745 insertions(+), 891 deletions(-)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[WARNING|settings|L110] 2027-01-01T16:39:27: Secrets directory '/run/secrets' does not exist
ImportError while loading conftest '/work/mealie/tests/conftest.py'.
tests/conftest.py:46: in <module>
    from mealie.app import app
mealie/app.py:26: in <module>
    from mealie.routes import router, spa, utility_routes
mealie/routes/__init__.py:3: in <module>
    from . import (
mealie/routes/explore/__init__.py:3: in <module>
    from . import (
mealie/routes/explore/controller_public_recipes.py:14: in <module>
    from mealie.routes.recipe.recipe_crud_routes import JSONBytes
mealie/routes/recipe/__init__.py:3: in <module>
    from . import bulk_actions, comments, exports, recipe_crud_routes, shared_routes, timeline_events
E     File "/work/mealie/mealie/routes/recipe/recipe_crud_routes.py", line 32
E       )
E       ^
E   SyntaxError: invalid syntax
import { useUserApi } from "~/composable
... [13388 more characters]
````
</details>

**19. Bash** 
````
sed -n 20,45p mealie/routes/recipe/recipe_crud_routes.py
````
<details><summary>result, 1229 chars</summary>

````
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
)
from mealie.pkgs import cache, img, safehttp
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
````
</details>

**20. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path("mealie/routes/recipe/recipe_crud_routes.py"); s=p.read_text()
p.write_text(s.replace("from mealie.core.dependencies import (\n)\n",""))
EOF
export UV_NATIVE_TLS= 
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests
grep -nE "zip_recipe|tempdir|^import|^from|ZipFile|recipe_service_module|os\.|tempfile|Path\(|random\.|random_int|CategorySave|IngredientFood|ToolSave" tests/integration_tests/user_recipe_tests/test_recipe_crud.py | head -80
````
<details><summary>result, 4425 chars</summary>

````
error: Failed to parse environment variable `UV_NATIVE_TLS` with invalid value ``: expected a boolish value
error: Failed to parse environment variable `UV_NATIVE_TLS` with invalid value ``: expected a boolish value
1:import inspect
2:import json
3:import os
4:import random
5:import tempfile
6:from collections.abc import Generator
7:from datetime import UTC, datetime, timedelta
8:from pathlib import Path
9:from uuid import uuid4
10:from zipfile import ZipFile
12:import pytest
13:from bs4 import BeautifulSoup
14:from fastapi.testclient import TestClient
15:from httpx import Headers, Response
16:from pytest import MonkeyPatch
17:from recipe_scrapers._schemaorg import SchemaOrg
18:from recipe_scrapers.plugins import SchemaOrgFillPlugin
19:from slugify import slugify
21:import mealie.services.recipe.recipe_service as recipe_service_module
22:import mealie.services.scraper.recipe_scraper as recipe_scraper_module
23:from mealie.db.models.recipe import RecipeModel
24:from mealie.pkgs.safehttp.fetch import FetchResult
25:from mealie.pkgs.safehttp.transport import AsyncSafeTransport
26:from mealie.schema.cookbook.cookbook import CookBookSave
27:from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelSave
28:from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut, RecipeSummary
29:from mealie.schema.recipe.recipe_ingredient import (
30:    IngredientFoodAliasCreate,
31:    IngredientFoodOut,
32:    IngredientFoodSave,
37:from mealie.schema.recipe.recipe_notes import RecipeNote
38:from mealie.schema.recipe.recipe_organizers import (
41:    CategorySave,
45:    ToolSave,
47:from mealie.services.recipe.recipe_data_service import RecipeDataService
48:from mealie.services.scraper.recipe_scraper import DEFAULT_SCRAPER_STRATEGIES
49:from mealie.services.scraper.scraper import ParserErrors
50:from tests import utils
51:from tests.utils import api_routes
52:from tests.utils.factories import random_int, random_string
53:from tests.utils.fixture_schemas import TestUser
54:from tests.utils.helpers import parse_sse_events
55:from tests.utils.recipe_data import get_recipe_test_cases
61:def tempdir() -> Generator[str]:
62:    with tempfile.TemporaryDirectory() as td:
66:def zip_recipe(tempdir: str, recipe: RecipeSummary) -> dict:
67:    return zip_recipe_data(tempdir, json.loads(recipe.model_dump_json()))
70:def zip_recipe_data(tempdir: str, recipe_data: dict) -> dict:
71:    with tempfile.NamedTemporaryFile(mode="w+", dir=tempdir, suffix=".json", delete=False
... [1925 more characters]
````
</details>

**21. Bash** 
````
unset UV_NATIVE_TLS; python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_recipe_tests/test_recipe_crud.py"); s=p.read_text()
a=s.index('@pytest.fixture(scope="module")\ndef tempdir'); b=s.index("return {\"archive\": Path(zip_file).read_bytes()}", a)
b=s.index("\n\n\n", b)+3
s=s[:a]+s[b:]
s=s.replace("import mealie.services.recipe.recipe_service as recipe_service_module\n","")
p.write_text(s)
EOF
uv run --frozen ruff check --fix tests mealie 2>&1 | tail -30; uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py 2>&1 | grep -v WARN | tail -30; git status --short
````
<details><summary>result, 5016 chars</summary>

````
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.43ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
Found 12 errors (12 fixed, 0 remaining).
712 files left unchanged
All checks passed!
[INFO|migration|L611] 2027-01-01T16:39:43: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2027-01-01T16:39:43: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2027-01-01T16:39:43: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T16:39:43: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T16:39:43: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[INFO|migration|L611] 2027-01-01T16:39:43: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T16:39:43: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T16:39:43: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T16:39:43: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T16:39:43: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T16:39:43: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T16:39:43: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T16:39:43: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T16:39:43: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T16:39:43: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal p
... [2516 more characters]
````
</details>

**22. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests > /tmp/all.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|[0-9]+ (passed|failed)" /tmp/all.log | grep -v nlp_parser | tail -30; grep -c "^FAILED.*nlp_parser" /tmp/all.log
````
<details><summary>result, 642 chars</summary>

````
Command did not complete within its 600s timeout and was moved to the background (ID: buqxrfdnr). Output is being written to: /tmp/claude-0/-work-mealie/c62f07c8-3b10-4c62-8196-e622d02c966a/tasks/buqxrfdnr.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
````
</details>

**23. Bash** 
````
git diff spec mealie; git diff --stat; grep -c . /tmp/all.log; tail -c 600 /tmp/all.log; grep -n "def test_paste" tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py | head -50
````
<details><summary>result, 17902 chars</summary>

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
... [15402 more characters]
````
</details>

Still going: the full test suite is running (about 60% through at 10 minutes), so I'm waiting for it before committing.


**24. Bash** 
````
until grep -qE "(passed|failed).* in [0-9]" /tmp/all.log || ! pgrep -f "pytest -q -p no:logging -n 2 tests" >/dev/null; do sleep 15; done; grep -E "^(FAILED|ERROR) " /tmp/all.log | grep -v nlp_parser | cut -c1-200 | head -30; grep -E "(passed|failed).* in [0-9]" /tmp/all.log | tail -3; grep -c "^FAILED.*nlp_parser" /tmp/all.log
````
<details><summary>result, 3851 chars</summary>

````
ERROR tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py::test_cookn_reimport_attaches_image_to_renamed_duplicate
ERROR tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py::test_reimport_attaches_image_to_renamed_duplicate[nextcloud]
ERROR tests/integration_tests/user_recipe_tests/test_recipe_bulk_import.py::test_bulk_import_persists_tools
ERROR tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py::test_reimport_attaches_image_to_renamed_duplicate[myrecipebox]
ERROR tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_create_comment
ERROR tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py::test_reimport_attaches_image_to_renamed_duplicate[plantoeat]
ERROR tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py::test_mealie_alpha_reimport_copies_files_to_renamed_duplicate
ERROR tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_create_comment_on_recipe_in_other_group
ERROR tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_update_comment
ERROR tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_delete_comment
ERROR tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_admin_can_delete
ERROR tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_user_can_comment_on_other_household
ERROR tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_whitespace_only_comment_rejected[]
ERROR tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_whitespace_only_comment_rejected[   ]
ERROR tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_whitespace_only_comment_rejected[\n\t  \n]
ERROR tests/integration_tests/test_route_permissions.py::test_route_rejects_user_without_permission[DELETE  /api/foods/{item_id}]
ERROR tests/integration_tests/test_route_permissions.py::test_route_rejects_user_without_permission[DELETE  /api/groups/ai-providers/prompts/{prompt_name}]
ERROR tests/integration_tests/test_route_permissions.py::test_route_rejects_user_without_permission[DELETE  /api/groups/ai-providers/providers/{provider_id}]
ERROR tests/integration_tests/user_recipe_tests/test_recipe_comments.py::test_comment_text_is_trimmed
ERROR tests/integration_tests/test_route_permissions.py::test_route_rejects_user_without_permission[DELETE  /api/groups/labels/{item_id}]
ERROR tests/integration_tests/user_recipe_tests/te
... [1351 more characters]
````
</details>

**25. Bash** 
````
tail -8 /tmp/all.log | cut -c1-300; cat /tmp/claude-0/-work-mealie/c62f07c8-3b10-4c62-8196-e622d02c966a/tasks/buqxrfdnr.output | tail -8 | cut -c1-200; grep -cE "^ERROR " /tmp/all.log; grep -E "^E  +[A-Za-z.]*(Error|Exception)" /tmp/all.log | cut -c1-200 | sort | uniq -c | sort -rn | head -15
````
<details><summary>result, 2904 chars</summary>

````
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T16:40:54: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T16:40:54: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T16:40:54: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T16:40:54: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T16:40:54: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T16:40:54: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T16:40:54: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T16:40:54: Generating Default User
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_json_ld_persists_tools[True]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_owner.py::test_ownership_on_new_with_admin
FAILED tests/integration_tests/user_group_tests/test_group_ai_providers.py::test_new_group_has_empty_ai_provider_settings
FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py::test_duration_persists_edits_clears_and_exports_for_zip_import[None]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py::test_duration_persists_edits_clears_and_exports_for_zip_import[0]
20

[exited with code 0]
362
    292 E       sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) database or disk is full
     59 E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/f0439afd-5f41-419e-85bb-a21bef00dc2e'
     40 E       LookupError: 
     10 E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/ad2cd847-8921-4ebc-b18c-8e1a9f5b458b'
      8 E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/0826b433-8ecc-4af0-9a16-1a9478236562'
      2 E       AttributeError: module 'tests.utils.api_routes' has no attribute 'recipes_create_zip'. Did you mean: 'recipes_create_ai'?
      2 E       AssertionError: assert 500 == 200
      2 E       AssertionError
      1 E       KeyError: 'id'
      1 E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/f078af85-c8a4-4f65-9763-856f963bda6e'
      1 E           OSError: [Errno 28]
... [404 more characters]
````
</details>

The full run hit a full disk, and it also turned up a test I had missed that still uses the removed route. I'm checking both.


**26. Bash** 
````
df -h . /tmp; du -sh tests/.temp /tmp/all.log 2>/dev/null; ls -la tests/.temp; git check-ignore tests/.temp; grep -rnE "create_zip|create-zip|zip import|from zip|zip_import|recipe zip" mealie tests dev docs/docs --include=* -I; cat tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py | sed -n 1,140p
````
<details><summary>result, 6745 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/vda        252G   67G  1.9G  98% /work/mealie
none            7.9G   53M  7.9G   1% /tmp
1.6M	tests/.temp
5.4M	/tmp/all.log
total 1564
drwxr-xr-x  7 root root    4096 Jan  1 16:52 .
drwxrwxr-x 11 root root    4096 Jan  1 16:40 ..
-rw-r--r--  1 root root      64 Jan  1 16:40 .secret
-rw-r--r--  1 root root      64 Jan  1 16:40 .session_secret
drwxr-xr-x  2 root root    4096 Jan  1 16:40 backups
drwxr-xr-x  2 root root    4096 Jan  1 16:40 groups
-rw-r--r--  1 root root 1564672 Jan  1 16:40 mealie.db
drwxr-xr-x  2 root root    4096 Jan  1 16:40 recipes
drwxr-xr-x  2 root root    4096 Jan  1 16:40 templates
drwxr-xr-x  3 root root    4096 Jan  1 16:40 users
tests/.temp
mealie/services/backups_v2/backup_v2.py:6:from zipfile import ZipFile
mealie/services/recipe/template_service.py:3:from zipfile import ZipFile
mealie/app.py:16:from fastapi.middleware.gzip import GZipMiddleware
mealie/routes/recipe/shared_routes.py:1:from zipfile import ZipFile
tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py:6:from zipfile import ZipFile
tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py:16:def test_duration_persists_edits_clears_and_exports_for_zip_import(api_client, unique_user, tmp_path, clear_value):
tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py:47:        api_routes.recipes_create_zip, files={"archive": archive.getvalue()}, headers=unique_user.token
tests/integration_tests/user_recipe_tests/test_recipe_import_as.py:12:def test_zip_import_applies_household_public_preference(api_client: TestClient, unique_user: TestUser) -> None:
tests/integration_tests/user_recipe_tests/test_recipe_import_as.py:56:        api_routes.recipes_create_zip,
tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py:4:from gzip import GzipFile
tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py:9:from zipfile import ZipFile
tests/unit_tests/pkgs/test_archive.py:4:from zipfile import ZipFile
tests/unit_tests/services_tests/test_migration_extract_zip.py:2:from zipfile import ZipFile
tests/unit_tests/services_tests/backup_v2_tests/test_backup_file.py:3:from zipfile import ZipFile
"""Canonical app/DB coverage. Requires migration review before running conftest."""

import json
from io import BytesIO
from uuid import uuid4
from zipfile import ZipFile

import pytest

from mealie.schema.recipe import RecipeDraft
from mealie.services.recipe.template_s
... [4245 more characters]
````
</details>

**27. Bash** 
````
cat tests/integration_tests/user_recipe_tests/test_recipe_import_as.py
````
<details><summary>result, 2816 chars</summary>

````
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

    # 5. The im
... [316 more characters]
````
</details>

**28. Bash** 
````
git rm -q tests/integration_tests/user_recipe_tests/test_recipe_import_as.py && python3 - <<'EOF'
from pathlib import Path
p=Path("tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py"); s=p.read_text()
a=s.index("    archive = BytesIO()\n"); b=s.index("    assert response.status_code == 201\n    restored = ", a)
s=s[:a]+'''    # only JSON with an ingredient that has a reference id is recognised as a Mealie export
    imported["recipeIngredient"] = [{"referenceId": str(uuid4()), "note": "water"}]
    response = api_client.post(
        api_routes.recipes_create_html_or_json, json={"data": json.dumps(imported)}, headers=unique_user.token
    )
'''+s[b:]
s=s.replace("exports_for_zip_import","exports_for_pasted_import").replace("from io import BytesIO\n","").replace("from zipfile import ZipFile\n","")
p.write_text(s)
EOF
unset UV_NATIVE_TLS
uv run --frozen ruff format tests; uv run --frozen ruff check mealie tests; df -h . | tail -1
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/some.log 2>&1; echo $?; grep -E "^(FAILED|ERROR) |(passed|failed).* in [0-9]" /tmp/some.log | cut -c1-200 | tail; df -h . | tail -1
````
<details><summary>result, 698 chars</summary>

````
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 1ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
221 files left unchanged
All checks passed!
/dev/vda        252G   67G  2.3G  97% /work/mealie
1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
/dev/vda        252G   66G  3.2G  96% /work/mealie
````
</details>

**29. Bash** 
````
grep -nE "passed|^E |test_read_update|Error" /tmp/some.log | grep -v "INFO|" | head -30 | cut -c1-250
````
<details><summary>result, 381 chars</summary>

````
7:_______________________________ test_read_update _______________________________
14:    def test_read_update(
23:E       assert 404 == 200
24:E        +  where 404 = <Response [404 Not Found]>.status_code
26:tests/integration_tests/user_recipe_tests/test_recipe_crud.py:398: AssertionError
31:FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
````
</details>

**30. Bash** 
````
tail -4 /tmp/some.log | cut -c1-300; sed -n 310,345p tests/integration_tests/user_recipe_tests/test_recipe_crud.py; uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py > /tmp/some.log 2>&1; echo $?; grep -E "^(FAILED|ERROR) |[0-9]+ (passed|failed)" /tmp/some.log | cut -c1-200 | tail
````
<details><summary>result, 1449 chars</summary>

````
[INFO|migration|L611] 2027-01-01T16:52:47: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T16:52:47: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T16:52:47: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T16:52:47: Generating Default User

    assert any(e["event"] == "progress" for e in events)


def test_create_by_html_or_json_stream_error(
    api_client: TestClient,
    unique_user: TestUser,
    monkeypatch: MonkeyPatch,
):
    async def raise_error(*args, **kwargs):
        raise Exception("Test scrape error")

    monkeypatch.setattr("mealie.routes.recipe.recipe_crud_routes.create_from_html", raise_error)

    response = api_client.post(
        api_routes.recipes_create_html_or_json_stream,
        json={"data": "<html><body>test</body></html>"},
        headers=unique_user.token,
    )

    assert response.status_code == 200
    events = parse_sse_events(response.text)
    event_types = [e["event"] for e in events]

    assert "error" in event_types


@pytest.mark.parametrize(
    "data",
    [
        # valid JSON, but not tagged as a schema.org Recipe
        json.dumps({"name": "Test", "recipeIngredient": ["1 cup flour"], "recipeInstructions": [{"text": "Mix"}]}),
        # not valid JSON at all
        '{"name": "Test",,,}',
        # no recipe data whatsoever
        "<html><body>not a recipe</body></html>",
0
````
</details>

**31. Bash** 
````
rm -f /tmp/all.log && df -h . | tail -1 && uv run --frozen pytest -q -p no:logging -n 2 tests > /tmp/all.log 2>&1; echo "exit $?"; df -h . | tail -1; grep -cE "No space left|disk is full" /tmp/all.log; grep -E "^(FAILED|ERROR) " /tmp/all.log | grep -vE "nlp_parser|test_claims_logging|warns_and_stays" | cut -c1-200 | head -30
````
<details><summary>result, 258 chars</summary>

````
Command running in background with ID: bq61m3fec. Output is being written to: /tmp/claude-0/-work-mealie/c62f07c8-3b10-4c62-8196-e622d02c966a/tasks/bq61m3fec.output. You will be notified when it completes. To check interim output, use Read on that file path.
````
</details>

**32. Bash** 
````
until grep -q "^exit " /tmp/claude-0/-work-mealie/c62f07c8-3b10-4c62-8196-e622d02c966a/tasks/bq61m3fec.output; do sleep 15; done; cat /tmp/claude-0/-work-mealie/c62f07c8-3b10-4c62-8196-e622d02c966a/tasks/bq61m3fec.output
````
<details><summary>result, 132 chars</summary>

````
/dev/vda        252G   65G  3.9G  95% /work/mealie
exit 1
/dev/vda        252G   65G  4.3G  94% /work/mealie
0

[exited with code 0]
````
</details>

**33. Bash** 
````
grep -E "^(FAILED|ERROR) " /tmp/all.log | sed -E 's/::([a-z_0-9]+).*/::\1/' | sort | uniq -c | cut -c1-200; tail -c 300 /tmp/all.log; grep -nE "[0-9]+ passed" /tmp/all.log | tail -3; git status --short; ls tests/.temp 2>/dev/null | head -3
git add -A mealie spec tests && git status --short && git commit -q -m "feat!: remove creating a recipe from an export zip

POST /api/recipes/create/zip is gone, with the service code that only served
it. A recipe is taken along by pasting its JSON; a paste carries no picture.
The tests of behaviour that pasting shares now go through pasting.

The web app's zip page is removed in a change of its own. Until then each
upload there ends in the general error message.
````
<details><summary>result, 2795 chars</summary>

````
      1 ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
      1 ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
     10 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser
      2 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence
      6 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text
      2 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions
Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T16:54:20: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T16:54:20: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T16:54:20: Generating Default User
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/services/recipe/recipe_service.py
 M spec/product/cooking/foods-units-labels/matching-and-measures.md
 M spec/product/cooking/recipes/importing/general.md
 M spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
 M spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
 M spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
 M tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
 M tests/integration_tests/user_recipe_tests/test_recipe_crud.py
D  tests/integration_tests/user_recipe_tests/test_recipe_import_as.py
 M tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py
 M tests/utils/api_routes/__init__.py
backups
groups
mealie.db
M  mealie/routes/recipe/recipe_crud_routes.py
M  mealie/services/recipe/recipe_service.py
M  spec/product/cooking/foods-units-labels/matching-and-measures.md
M  spec/product/cooking/recipes/importing/general.md
M  spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
M  spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
M  spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
M  tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
M  tests/integration_tests/user_recipe_tests/test_recipe_crud.py
D  tests/integration_tests/user_recipe_tests/test_recipe_import_as.py
M  tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py
... [295 more characters]
````
</details>

`POST /api/recipes/create/zip` is removed, along with the server code that only it used. It's committed on `zip-change` (1c55636), and `sh ci/check-spec.sh main` passes. In the last full test run, the only failures were the network ones you listed.

**What users lose**
- **Pictures:** a pasted recipe arrives without its picture, assets or comments, so there's no longer a way to take a single recipe's picture along. Recipe zips can still be downloaded, but not imported back.
- **The zip page:** it's still in the web app's menu, and every upload there now shows "something went wrong" until your change removes it.

**Tests:** many zip tests also covered behaviour that pasting shares, such as group isolation, food and unit matching and kept ids. I moved those to pasting, including the step duration test, and deleted the rest. `test_read_update` failed once in a partial `-n 2` run because it relies on recipes created by an earlier test; it passed when run serially and in the full run.

**Spec changes to read**
- **Importing a recipe exported from Mealie** (and related entries): pasted JSON is now the only way, with no picture, assets or comments.
- **Every zip upload fails with a general error:** new wording for the page that's left over.
- **An uploaded archive is bounded before it is unpacked:** the recipe zip limit is gone; migration limits are unchanged.
- **Removed:** "A recipe is created from a Mealie export zip", "A recipe zip needs a JSON file" and "A zip without a recipe".

No decisions or kinds of verification changed, and there's nothing new to check by hand.

**For the web app change:** remove the page, its menu entry, `recipesCreateFromZip` in `recipe.ts` and the two spec entries about the page. I left the old path listed in `docs/.../migration-guide.md`, since that records an earlier API change.
