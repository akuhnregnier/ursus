# 0-1 / zip


**1. Bash** 
````
cat spec/README.md && ls spec ci && git status && git log --oneline | head -5 && grep -rnIi "zip" mealie tests spec docs/docs --exclude-dir=node_modules --exclude-dir=frontend --exclude-dir=lang | grep -v "_zip\b\|zip(" | head -150
````
<details><summary>result, 26068 chars</summary>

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
... [23568 more characters]
````
</details>

**2. Bash** 
````
find spec -type f | xargs wc -c && grep -rnIiE "create/zip|create_zip|from_zip|from zip|zip import|export zip|RECIPE_ZIP|ArchiveTooLarge|recipes_create_zip|create_from_zip|upload a (recipe|zip)|\.zip" spec mealie tests docs dev frontend/app --exclude-dir=node_modules --exclude-dir=lang --exclude-dir=.nuxt --exclude-dir=.output | grep -v "migrations/\|backups" 
````
<details><summary>result, 2143 chars</summary>

````
<persisted-output>
Output too large (29.6KB). Full output saved to: /root/.claude/projects/-work-mealie/d432993d-31f8-44ba-907c-6d9d579b3491/tool-results/bqlccsm8a.txt

Preview (first 2KB):
 10233 spec/README.md
   731 spec/technical/outgoing-requests.md
   200 spec/technical/database.md
  1016 spec/technical/sign-in.md
   443 spec/technical/code.md
   688 spec/technical/queries.md
   697 spec/technical/stored-data.md
   289 spec/technical/translations.md
   944 spec/technical/web-app.md
   523 spec/technical/ai-imports.md
 18675 spec/product/general.md
  2535 spec/product/accounts/administration/general.md
  2409 spec/product/accounts/administration/scheduled-tasks.md
  5092 spec/product/accounts/administration/ai-and-first-time-setup.md
 15619 spec/product/accounts/administration/backups-and-maintenance.md
 17074 spec/product/accounts/administration/managing-users-and-households.md
 15083 spec/product/accounts/users/sign-in-and-sessions.md
  3493 spec/product/accounts/users/general.md
  6308 spec/product/accounts/users/external-sign-in.md
  5675 spec/product/accounts/users/passwords-and-api-tokens.md
  8274 spec/product/accounts/users/registration.md
  9967 spec/product/accounts/users/accounts-and-profiles.md
  1127 spec/product/accounts/general.md
  1720 spec/product/cooking/recipes/cookbooks-organizers/general.md
 11147 spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
 15328 spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 15871 spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  3267 spec/product/cooking/recipes/general.md
 11206 spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
  8381 spec/product/cooking/recipes/importing/general.md
 13482 spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6396 spec/product/cooking/recipes/importing/ingredient-parsing.md
 12197 spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 12819 spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5754 spec/product/cooking/recipes/comments-ratings-sharing/comments.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat mealie/services/recipe/recipe_service.py | sed -n 1,620p; cat mealie/routes/recipe/recipe_crud_routes.py; cat mealie/services/recipe/mealie_export.py mealie/pkgs/archive.py; cat ci/check-spec.sh
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (79KB). Full output saved to: /root/.claude/projects/-work-mealie/d432993d-31f8-44ba-907c-6d9d579b3491/tool-results/bbc5hjrhg.txt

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

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/d432993d-31f8-44ba-907c-6d9d579b3491/tool-results/bqlccsm8a.txt"
}
````
<details><summary>result, 31188 chars</summary>

````
1	 10233 spec/README.md
2	   731 spec/technical/outgoing-requests.md
3	   200 spec/technical/database.md
4	  1016 spec/technical/sign-in.md
5	   443 spec/technical/code.md
6	   688 spec/technical/queries.md
7	   697 spec/technical/stored-data.md
8	   289 spec/technical/translations.md
9	   944 spec/technical/web-app.md
10	   523 spec/technical/ai-imports.md
11	 18675 spec/product/general.md
12	  2535 spec/product/accounts/administration/general.md
13	  2409 spec/product/accounts/administration/scheduled-tasks.md
14	  5092 spec/product/accounts/administration/ai-and-first-time-setup.md
15	 15619 spec/product/accounts/administration/backups-and-maintenance.md
16	 17074 spec/product/accounts/administration/managing-users-and-households.md
17	 15083 spec/product/accounts/users/sign-in-and-sessions.md
18	  3493 spec/product/accounts/users/general.md
19	  6308 spec/product/accounts/users/external-sign-in.md
20	  5675 spec/product/accounts/users/passwords-and-api-tokens.md
21	  8274 spec/product/accounts/users/registration.md
22	  9967 spec/product/accounts/users/accounts-and-profiles.md
23	  1127 spec/product/accounts/general.md
24	  1720 spec/product/cooking/recipes/cookbooks-organizers/general.md
25	 11147 spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
26	 15328 spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
27	 15871 spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
28	  3267 spec/product/cooking/recipes/general.md
29	 11206 spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
30	  8381 spec/product/cooking/recipes/importing/general.md
31	 13482 spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
32	  6396 spec/product/cooking/recipes/importing/ingredient-parsing.md
33	 12197 spec/product/cooking/recipes/importing/ai-imports-and-providers.md
34	 12819 spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
35	  5754 spec/product/cooking/recipes/comments-ratings-sharing/comments.md
36	  8011 spec/product/cooking/recipes/comments-ratings-sharing/general.md
37	  7627 spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
38	  9489 spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
39	  7944 spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
40	  4667 spec/product/cooking/recipes/recipe-basics/general.md
41	 10822 spec/product/cooking/recipes/recipe-basics/recipe-page.md
42	 14761 spec/prod
... [28688 more characters]
````
</details>

**5. Bash** 
````
sed -n 40,600p mealie/services/recipe/recipe_service.py
````
<details><summary>result, 23719 chars</summary>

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
... [21219 more characters]
````
</details>

**6. Bash** 
````
sed -n 195,300p mealie/routes/recipe/recipe_crud_routes.py; sed -n 520,600p mealie/routes/recipe/recipe_crud_routes.py; cat mealie/services/recipe/mealie_export.py; cat mealie/pkgs/archive.py; cat ci/check-spec.sh; cat spec/technical/{stored-data,web-app,code,ai-imports}.md
````
<details><summary>result, 23194 chars</summary>

````
                    result = await scraper.parse()
                except NoRecipeDataError:
                    result = None

                if result and result[0]:
                    return result[0].model_dump(by_alias=True)

                return "AI was unable to extract a recipe from this URL"

            # Debugger should produce the same result as the scraper sees before cleaning
            if scraped_data := await RecipeScraperPackage(data.url, self.translator, self.repos).scrape_url():
                return scraped_data.schema.data
        except ForceTimeoutException as e:
            raise HTTPException(
                status_code=408, detail=ErrorResponse.respond(message="Recipe Scraping Timed Out")
            ) from e

        return "recipe_scrapers was unable to scrape this URL"

    @router.post("/create/html-or-json", status_code=201, response_model=str)
    async def create_recipe_from_html_or_json(self, req: ScrapeRecipeData) -> str:
        """Takes in raw HTML or a https://schema.org/Recipe object as a JSON string and parses it like a URL.

        A complete recipe exported from Mealie (the JSON from an export zip, or the recipe as
        returned by the API) is imported with its full structure instead of being parsed as
        schema.org.
        """

        async for event in self._create_recipe_from_html_or_json(req):
            if isinstance(event.data, SSEDataEventDone):
                return event.data.slug
            if isinstance(event.data, SSEDataEventMessage) and event.event == SSEDataEventStatus.ERROR:
                raise HTTPException(status_code=400, detail=ErrorResponse.respond(message=event.data.message))

        # This should never be reachable, since we should always hit DONE or hit an exception/ERROR
        raise HTTPException(status_code=500, detail=ErrorResponse.respond(message="Unknown Error"))

    @router.post("/create/html-or-json/stream", response_class=EventSourceResponse)
    async def create_recipe_from_html_or_json_stream(self, req: ScrapeRecipeData) -> AsyncIterable[ServerSentEvent]:
        """
        Takes in raw HTML or a https://schema.org/Recipe object as a JSON string and parses it like a URL,
        streaming progress via SSE.

        A complete recipe exported from Mealie (the JSON from an export zip, or the recipe as
        returned by the API) is imported with its full structure instead of being parsed as
        schema.org.
        """

        async for event in self.
... [20694 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/spec/product && cat cooking/recipes/importing/migrations-bulk-and-zip.md | sed -n 1,75p; cat cooking/recipes/importing/general.md
````
<details><summary>result, 12260 chars</summary>

````
# Migrations and bulk imports

## Rules

### A pasted Mealie export is imported as it is, not scraped

Pasted JSON that is recognisably a complete recipe of Mealie (slug, group id and ingredients with reference ids, in either key style, without schema.org markers) goes to Mealie's own import.
When that import fails, the answer says the export is invalid; it never falls back to the web scraper.
All other pasted input is scraped.

Why: The scraper only reads schema.org data and would lose foods, units, step links and organizers; a silent fallback would produce exactly that degraded recipe.

Verified by: integration test (test_paste_broken_mealie_export_returns_a_clear_error, test_paste_broken_mealie_export_streams_a_clear_error, test_paste_mealie_export_skips_the_scraper)

### Migrations from other apps

Importing an export archive of another recipe app, and the reports that say what happened.

Verified by: end-to-end test

#### An archive of another app is imported and answered with its report

A user uploads an export and names its source (POST /api/groups/migrations): Nextcloud, Chowdown, Copy Me That, Paprika, older Mealie, Tandoor, Plan to Eat, MyRecipeBox, Recipe Keeper or Cook'n.
The recipes are created with what the source holds, such as nutrition, times and images, and can all be tagged with the source.
A recipe that fails gets a failure entry and the others are imported.
An archive that cannot be used ends in a report saying why.

Verified by: integration test (test_recipe_migration)

#### Importing again makes renamed copies with their own files

When an imported recipe's name is taken, as on a second import of the same archive, a new recipe with a numbered slug is created and gets its own images and files; the existing recipe is not overwritten.

Verified by: integration test (test_cookn_reimport_attaches_image_to_renamed_duplicate, test_mealie_alpha_reimport_copies_files_to_renamed_duplicate, test_reimport_attaches_image_to_renamed_duplicate)

### A recipe is created from a Mealie export zip

When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
It is not a generic zip import.
An archive that is too large answers 413.

Verified by: integration test (test_create_recipe_from_zip, test_create_recipe_from_zip_preserves_extras, test_create_recipe_from_zip_reimport
... [9760 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/spec && cat product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 225,300p product/cooking/recipes/importing/web-pages-and-pasted-input.md; sed -n 1,100p product/cooking/foods-units-labels/matching-and-measures.md; sed -n 70,90p product/cooking/foods-units-labels/stored-data-and-api.md; cat product/cooking/recipes/recipe-basics/pictures-files-exports.md
````
<details><summary>result, 2189 chars</summary>

````
<persisted-output>
Output too large (29.4KB). Full output saved to: /root/.claude/projects/-work-mealie/d432993d-31f8-44ba-907c-6d9d579b3491/tool-results/bxn5yfjme.txt

Preview (first 2KB):
# Writing and deleting recipes

## Rules

### A copy starts without a history

Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
A new variant otherwise looked as if the family had already cooked it.

Verified by: integration test

### Writing recipes

Creating, changing, duplicating and deleting recipes, one at a time or in bulk.

Verified by: integration test

#### PUT replaces the whole recipe, PATCH changes only what is sent

PUT on a recipe replaces it as a whole and needs its name; PATCH changes only the fields in the body.
Under both, a body without owner or household keeps the stored ones, and no body moves a recipe to another id or group.
PUT keeps the image when the body does not mention it.

Why: Two write verbs need distinct meanings.
The image belongs to the image endpoints, so a client that sends back a recipe without it must not clear it.

Verified by: integration test (test_patch_without_name_still_updates, test_recipe_update_can_still_clear_image, test_recipe_update_without_image_field_keeps_image, test_update_missing_name_returns_error_not_500)

#### Creating a recipe by name

Creating a recipe with a name answers 201 with its slug.
It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences.
A recipe-created entry appears on its timeline and a notification event is sent.
A name from which no slug can be made is refused with 400.

Verified by: integration test (test_create_by_name_has_no_ingredients_or_steps, test_create_recipe_slug_not_empty, test_ownership_on_new_with_user, test_recipe_created_system_event_is_translated)

#### The slug follows the name and is numbered when taken

The slug is made from the name, at most 250 characters.
A new recipe whose slug is taken in the group, by whichever household, gets the next free number appended to name and slug.
...
</persisted-output>
````
</details>

**9. Bash** 
````
cat product/general.md | grep -n "^#\|zip\|Zip\|upload\|Upload\|import" ; cat product/cooking/general.md product/cooking/recipes/general.md; grep -rniE "zip|export|\bimport|upload|archive|413|too large" product technical --include=*.md | grep -v "importing/migrations-bulk-and-zip.md\|recipe-basics/writing-and-deleting\|pictures-files-exports" | cut -c1-260
````
<details><summary>result, 2201 chars</summary>

````
<persisted-output>
Output too large (53.6KB). Full output saved to: /root/.claude/projects/-work-mealie/d432993d-31f8-44ba-907c-6d9d579b3491/tool-results/bf8m3e3of.txt

Preview (first 2KB):
1:# Rules for the whole product
3:## Goals
7:## Rules
9:### In every area
11:#### Groups and households are isolated
20:#### The product runs on SQLite and on PostgreSQL
26:#### An action that finds nothing to do says so
34:#### Names have at most 100 characters, texts at most 2000
42:#### Whoever did something is shown with id and full name
50:#### The product numbers a name that is taken
58:#### What the product picks for removal, it shows first
66:#### What the product picks for removal is at least 14 days old
72:#### A day is a date without a time
79:#### Date ranges include both ends
86:#### A new field that is left out stays as it is
93:#### A call that changes several things is all or nothing
100:#### Pages neither repeat nor skip
107:#### Photos are stored upright and without location
109:Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS data.
114:#### A removed file is really gone
121:#### Deleting never takes along what somebody else wrote
129:#### Times are sent with their time zone
136:#### Spaces alone are no text
143:#### What people type loads nothing from elsewhere
150:#### Secret addresses stay out of logs and messages
157:#### Work in the background answers with something to look up
164:#### An uploaded file is judged by its content
166:Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
171:#### Error sentences show nothing of the server's insides
178:#### There is one filter language
185:#### Equal entries keep one order
192:#### A change to several existing records is all or nothing
199:#### Only fields declared filterable can be filtered or sorted on
207:#### Search ignores accents
214:#### Colours are six-digit hex
221:#### Ready-made content comes in the chosen language
228:#### A repeated request adds only once
...
</persisted-output>
````
</details>

**10. Bash** 
````
cd /work/mealie/tests/integration_tests/user_recipe_tests && sed -n 1,130p test_recipe_crud.py; sed -n 390,1190p test_recipe_crud.py
````
<details><summary>result, 2193 chars</summary>

````
<persisted-output>
Output too large (36.3KB). Full output saved to: /root/.claude/projects/-work-mealie/d432993d-31f8-44ba-907c-6d9d579b3491/tool-results/bwc1im4cp.txt

Preview (first 2KB):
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


...
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/mealie/tests && cat integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py integration_tests/user_recipe_tests/test_recipe_step_duration.py integration_tests/user_recipe_tests/test_recipe_import_as.py; sed -n 20,80p unit_tests/test_body_size_limit_middleware.py; grep -rn "create_from_zip\|clean_recipe_dict\|get_temporary_zip_path\|UnexpectedNone\|create/zip\|_apply_household_visibility\|_get_data_matcher\|_replace_taken_id" ../mealie
````
<details><summary>result, 27060 chars</summary>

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
      
... [24560 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/spec/product && cat cooking/recipes/recipe-basics/writing-and-deleting.md | sed -n 40,200p
````
<details><summary>result, 8728 chars</summary>

````
The slug is made from the name, at most 250 characters.
A new recipe whose slug is taken in the group, by whichever household, gets the next free number appended to name and slug.
Renaming a recipe gives it the slug of the new name; an update that keeps the name keeps the stored slug.

Verified by: integration test (test_patch_recipe_after_name_changes_without_slug_update, test_put_recipe_name_change_updates_slug, test_rename)

#### Creating a recipe from a web page or pasted HTML or JSON

A recipe is read from a URL, or from pasted HTML or schema.org JSON, and saved; the answer is its slug, or a stream that reports progress and ends with the slug or an error.
When nothing can be read the request fails with 400.
Tags and categories of the source are taken only when asked for.

Verified by: integration test (test_create_by_html_or_json, test_create_by_url, test_create_by_url_stream_done)

#### Importing a recipe exported from Mealie

A Mealie export, as a zip or pasted JSON, becomes a new recipe of the importer and their household with its structure kept.
Whether it is public follows the importing household.
Organizers, foods, units and tools are matched in the importing group or created there, a sub-recipe link is kept only within that group, and an id already in use is replaced.
A zip brings the image; pasted JSON brings no image, assets or comments.
A zip over 100 MiB unpacked or over 100 files is refused with 413.

Verified by: integration test (test_create_recipe_from_zip, test_create_recipe_from_zip_id_taken_in_another_group, test_create_recipe_from_zip_reimport_into_same_instance, test_create_recipe_from_zip_reimport_preserves_contents, test_create_recipe_from_zip_rejects_archive_over_size_limit, test_paste_mealie_export_drops_files_and_comments, test_paste_mealie_export_follows_household_visibility, test_paste_mealie_export_from_another_group, test_paste_mealie_export_honours_organizer_options, test_paste_mealie_export_keeps_contents, test_paste_mealie_export_skips_the_scraper, test_paste_mealie_export_streams_done, test_zip_import_applies_household_public_preference)

#### Saving changes to a recipe

An update, of one recipe or of a list of them, stores the new content and answers with it.
On PUT, references from steps to ingredients or notes that the recipe no longer has are dropped.

Verified by: integration test (test_read_update, test_update_many, test_update_with_empty_relationship, test_update_with_non_existent_ingredient_references)

#### Ta
... [6228 more characters]
````
</details>

**13. Bash** 
````
sed -n 225,290p cooking/recipes/importing/web-pages-and-pasted-input.md; sed -n 30,90p cooking/foods-units-labels/matching-and-measures.md; sed -n 70,90p cooking/foods-units-labels/stored-data-and-api.md
````
<details><summary>result, 5779 chars</summary>

````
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

The page accepts one .zip file, says it must have been exported from Mealie and enables the button once a file is chosen.
On success it opens the recipe; it offers none of the other import options.

Verified by: end-to-end test

#### A failed zip import says only that something went wrong

Any failed zip upload, a too large archive included, shows the same general error message.
The button shows no loading state while uploading.

Verified by: end-to-end test

#### The scraper debugger shows what would be read

The debugger takes an address and shows the scraped recipe as read-only JSON, as text or as a tree; it saves no recipe.
With AI enabled a checkbox, off each time, makes it use AI.

Verified by: integration test

### Import pages for addresses and pasted data

The pages for importing one address or pasted HTML or JSON, with their options, progress and errors.

Verified by: integration test

#### A shared link opens the import page

The address /r/create/url forwards a signed-in user to their group's import page with its parameters; anyone else goes to sign-in and comes back afterwards.

Verified by: end-to-end test

#### The address is taken from shared data

The address field is filled from the shared address parameter, or else from the first http or https address in the shared text.
The user still has to press the button; nothing is submitted automatically.

Verified by: end-to-end test

#### Old bookmarklet parameters set the options

With a pre-filled address, use_keywords=1 or 0 and edit=1 or 0 in the address bar set the keyword and edit-mode checkboxes, and so change the remembered choices.
Verified by: integration test

#### How close is close enough depen
... [3279 more characters]
````
</details>

**14. Bash** 
````
grep -niE "zip|export|import|upload|archive|413|too large|\.webp|image" general.md cooking/general.md cooking/recipes/general.md cooking/recipes/recipe-basics/general.md cooking/recipes/recipe-basics/pictures-files-exports.md | cut -c1-300; grep -rniE "zip|mealie export|export zip|413" . --include=*.md | grep -v "importing/migrations-bulk-and-zip.md\|recipe-basics/writing-and-deleting\|web-pages-and-pasted\|matching-and-measures" | cut -c1-300
````
<details><summary>result, 16133 chars</summary>

````
general.md:109:Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS data.
general.md:145:Every further place that shows text typed by people loads no image or other content from an outside address named in it, and shows such an address as a link to tap.
general.md:164:#### An uploaded file is judged by its content
general.md:166:Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
general.md:365:Failed uploads filled people's disks.
general.md:413:A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name.
general.md:427:Wherever the product hands out the address of an image from now on, the address carries a version that changes when the image is replaced.
general.md:428:People uploaded a new profile picture and kept seeing the old one.
general.md:432:#### Uploaded photos lose their hidden data
general.md:434:Every new way of storing an uploaded photo removes its EXIF data, the GPS position included, after applying the orientation.
cooking/general.md:148:### An import creates no food or unit unasked
cooking/general.md:150:A way of importing added from now on links only foods and units that the group already has; the others stay as words in the ingredient's note and are created only if the request sets createFoodsAndUnits to true.
cooking/general.md:151:Imports filled the lists with near-duplicates.
cooking/general.md:193:They are what the cook wrote or imported, and the only way to check a wrong merge.
cooking/general.md:199:Every further parse or import preview creates no food, unit, alias or label; they are created only when the person saves the result.
cooking/general.md:200:Abandoned imports left junk behind.
cooking/general.md:241:Every further view, export or print of a list grouped by label follows that list's label order and puts items without a label after all the others.
cooking/recipes/general.md:17:### An import says that the recipe is already there
cooking/recipes/general.md:19:Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
cooking/recipes/general.md:54:A way of importing added from now on stores reviews and remarks th
... [13633 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie/tests/integration_tests/user_recipe_tests && sed -n 60,82p test_recipe_crud.py; sed -n 400,860p test_recipe_crud.py
````
<details><summary>result, 20400 chars</summary>

````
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

        zip_file = os.path.join(tempdir, "zipfile.zip")
        with ZipFile(zip_file, "w") as zf:
            zf.write(data_file.name)

        return {"archive": Path(zip_file).read_bytes()}


def get_init(html_path: Path):
    response = api_client.post(
        api_routes.recipes_create_html_or_json,
        json={"data": json.dumps({"name": "Test"})},
        headers=unique_user.token,
    )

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

    The export keeps the original id, which collides wit
... [17900 more characters]
````
</details>

**16. Bash** 
````
sed -n 860,1200p test_recipe_crud.py
````
<details><summary>result, 13329 chars</summary>

````
    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
    assert fetched_recipe

    # the group should always be set to the current user's group
    assert str(fetched_recipe.group_id) == str(unique_user.group_id)


def test_create_recipe_from_zip_invalid_user(api_client: TestClient, unique_user: TestUser, tempdir: str):
    database = unique_user.repos
    recipe_name = random_string()
    recipe = RecipeDraft(
        id=uuid4(),
        user_id=uuid4(),
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
    )

    r = api_client.post(api_routes.recipes_create_zip, files=zip_recipe(tempdir, recipe), headers=unique_user.token)
    assert r.status_code == 201

    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
    assert fetched_recipe

    # invalid users should default to the current user
    assert str(fetched_recipe.user_id) == str(unique_user.user_id)


def test_create_recipe_from_zip_existing_category(api_client: TestClient, unique_user: TestUser, tempdir: str):
    database = unique_user.repos
    categories = database.categories.create_many(
        [{"name": random_string(), "group_id": unique_user.group_id} for _ in range(random_int(5, 10))]
    )
    category = random.choice(categories)

    recipe_name = random_string()
    recipe = RecipeDraft(
        id=uuid4(),
        user_id=unique_user.user_id,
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
        name=recipe_
... [10829 more characters]
````
</details>

I'm moving the ownership, matching and contents tests that went through the zip upload over to pasting, because spec rules rely on them. Then I'll remove the server code and update the spec.


**17. Bash** 
````
cd /work/mealie && grep -rn "def test_get_recipe_as_zip" -A30 tests; grep -n "class ScrapeRecipeData\b" -B8 -A10 mealie/schema/recipe/recipe_scraper.py; grep -rn "#zip-imports-match\|#a-recipe-is-created-from\|#a-zip-without\|#the-zip\|#a-failed-zip" spec; grep -rhn "^As " spec/product | head -60; ls dev/code-generation; cat mise.toml | grep -A8 "dev:generate"
````
<details><summary>result, 5902 chars</summary>

````
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py:24:def test_get_recipe_as_zip(api_client: TestClient, unique_user: TestUser) -> None:
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-25-    # Create Recipe
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-26-    recipe_name = random_string()
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-27-    response = api_client.post(api_routes.recipes, json={"name": recipe_name}, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-28-    assert response.status_code == 201
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-29-    slug = response.json()
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-30-
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-31-    # Get token
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-32-    recipe = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.token).json()
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-33-    assert recipe["slug"] == slug
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-34-    response = api_client.post(api_routes.shared_recipes, json={"recipeId": recipe["id"]}, headers=unique_user.token)
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-35-    assert response.status_code == 201
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-36-    token_id = response.json()["id"]
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-37-
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-38-    # Get zip file
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-39-    response = api_client.get(api_routes.recipes_shared_token_id_zip(token_id))
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-40-    assert response.status_code == 200
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-41-
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-42-    # Verify the zip
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-43-    zip_file = BytesIO(response.content)
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-44-    with zipfile.ZipFile(zip_file, "r") as zip_fp:
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py-45-        with zip_fp.open(f"{slug}.json") as json_fp:
tests/i
... [3402 more characters]
````
</details>

Now the server code, then the tests.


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
    p.write_text(s[:a] + s[b:])

routes = "mealie/routes/recipe/recipe_crud_routes.py"
cut(routes, '    @router.post("/create/zip", status_code=201)', '    @router.post("/create/image"')
sub(routes, "    get_temporary_zip_path,\n", "")
sub(routes, "from mealie.pkgs.archive import ArchiveTooLargeError\n", "")

svc = "mealie/services/recipe/recipe_service.py"
cut(svc, "    def create_from_zip(", "    def duplicate_one(")
cut(svc, "MAX_RECIPE_ZIP_SIZE =", "RECIPE_CREATED_EVENT_SUBJECT")
for line in ["import json\n", "import shutil\n", "from zipfile import ZipFile\n", "from fastapi import UploadFile\n",
             "from mealie.pkgs.archive import ArchiveBudget\n"]:
    sub(svc, line, "")
sub(svc, "zip imports should rematch", "imports should rematch")
EOF
python3 -I /tmp/edit.py && uv run --frozen ruff check mealie; uv run --frozen ruff format mealie; grep -n "File\b\|File(\|UploadFile\|status\.\|^from fastapi" mealie/routes/recipe/recipe_crud_routes.py | head; git diff --stat; uv run --frozen python dev/code-generation/gen_py_pytest_routes.py; git status --short
````
<details><summary>result, 5599 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.30ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
mealie/routes/recipe/recipe_crud_routes.py:32:1: invalid-syntax: Expected one or more symbol names after import
Found 1 error.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
error: Failed to parse mealie/routes/recipe/recipe_crud_routes.py:32:1: Expected one or more symbol names after import
489 files left unchanged
13:from fastapi import (
16:    File,
24:from fastapi.datastructures import UploadFile
25:from fastapi.sse import EventSourceResponse, ServerSentEvent
154:                status_code=status.HTTP_400_BAD_REQUEST, detail=ErrorResponse.respond(message="Recipe already exists")
159:                status_code=status.HTTP_400_BAD_REQUEST,
165:                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
173:                status_code=status.HTTP_400_BAD_REQUEST,
449:        images: list[UploadFile] = File(default_factory=list),
450:        documents: list[UploadFile] = File(default_factory=list),
 mealie/routes/recipe/recipe_crud_routes.py | 22 -------------
 mealie/services/recipe/recipe_service.py   | 50 +-----------------------------
 2 files changed, 1 insertion(+), 71 deletions(-)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
WARNING  2027-01-01T16:39:15 - Secrets directory '/run/secrets' does not exist
WARNING  2027-01-01T16:39:15 - Secrets directory '/run/secrets' does not exist
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/gen_py_pytest_routes.py", line 91, in <module>
    main()
    ~~~~^^
  File "/work/mealie/dev/code-generation/gen_py_pytest_routes.py", line 76, in main
    from mealie.app import app
  File "/work/mealie/mealie/app.py", line 26, in <module>
    from mealie.routes import router, spa, utility_routes
  File "/work/mealie/me
... [3099 more characters]
````
</details>

**19. Bash** 
````
sed -n 10,40p mealie/routes/recipe/recipe_crud_routes.py
````
<details><summary>result, 946 chars</summary>

````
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
)
from mealie.pkgs import cache, img, safehttp
from mealie.repos.all_repositories import get_repositories
from mealie.routes._base import controller
from mealie.routes._base.permissions import forbidden, not_found
from mealie.routes._base.routers import MealieCrudRoute, UserAPIRouter
from mealie.schema.cookbook.cookbook import CookBookOut
from mealie.schema.make_dependable import make_dependable
from mealie.schema.recipe import RecipeOut, ScrapeRecipe, ScrapeRecipeData
````
</details>

**20. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
from pathlib import Path
p = Path("mealie/routes/recipe/recipe_crud_routes.py"); s = p.read_text()
s = s.replace("from mealie.core.dependencies import (\n)\n", ""); p.write_text(s)
EOF
python3 -I /tmp/edit2.py && uv run --frozen ruff check mealie 2>/dev/null; uv run --frozen ruff format mealie 2>/dev/null; PRODUCTION=false uv run --frozen python dev/code-generation/gen_py_pytest_routes.py 2>&1 | tail -3; uv run --frozen ruff format tests/utils 2>/dev/null; git diff --stat
````
<details><summary>result, 736 chars</summary>

````
All checks passed!
490 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[01/01/27 16:39:19] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
19 files left unchanged
 mealie/routes/recipe/recipe_crud_routes.py | 24 --------------
 mealie/services/recipe/recipe_service.py   | 50 +-----------------------------
 tests/utils/api_routes/__init__.py         |  2 --
 3 files changed, 1 insertion(+), 75 deletions(-)
[This command modified 1 file you've previously read: mealie/routes/recipe/recipe_crud_routes.py. Call Read before editing.]
````
</details>

The route generator removed only the zip route. Next, the tests.


**21. Bash** 
````
cat > /tmp/tests.py <<'EOF'
import re
from pathlib import Path

base = Path("tests/integration_tests/user_recipe_tests")

def sub(s, old, new, count=1):
    assert s.count(old) == count, (old, s.count(old))
    return s.replace(old, new)

p = base / "test_recipe_crud.py"
s = p.read_text()

# helpers
a = s.index("def zip_recipe(tempdir"); b = s.index("def get_init(")
s = s[:a] + '''def paste_recipe(api_client: TestClient, user: TestUser, recipe: RecipeDraft) -> Response:
    return paste_recipe_data(api_client, user, json.loads(recipe.model_dump_json()))


def paste_recipe_data(api_client: TestClient, user: TestUser, recipe_data: dict) -> Response:
    """Paste `recipe_data` as a Mealie export, which is only recognised as one with an ingredient."""
    key = "recipeIngredient" if "recipeIngredient" in recipe_data else "recipe_ingredient"
    if not recipe_data.get(key):
        recipe_data[key] = [{"reference_id": str(uuid4()), "note": random_string()}]

    return api_client.post(
        api_routes.recipes_create_html_or_json,
        json={"data": json.dumps(recipe_data), "include_tags": True, "include_categories": True},
        headers=user.token,
    )


''' + s[b:]

# gone with the feature: plain upload and size limit, and the two round trips handled below
def drop(s, name, nxt):
    a = s.index(f"def {name}("); b = s.index(f"def {nxt}(")
    return s[:a] + s[b:]

s = drop(s, "test_create_recipe_from_zip", "test_create_recipe_from_zip_rejects_archive_over_size_limit")
s = drop(s, "test_create_recipe_from_zip_rejects_archive_over_size_limit", "test_create_recipe_from_zip_reimport_into_same_instance")
s = drop(s, "test_create_recipe_from_zip_reimport_into_same_instance", "test_create_recipe_from_zip_reimport_preserves_contents")

# a full export round trip
s = sub(s, '''    r = api_client.post(api_routes.recipes_create_zip, files={"archive": export.content}, headers=unique_user.token)
    assert r.status_code == 201
''', '''    with ZipFile(BytesIO(export.content)) as zf:
        data = zf.read(next(name for name in zf.namelist() if name.endswith(".json"))).decode()
    r = api_client.post(
        api_routes.recipes_create_html_or_json,
        json={"data": data, "include_tags": True, "include_categories": True},
        headers=unique_user.token,
    )
    assert r.status_code == 201, r.text
''')

# recipe without an id
a = s.index('def test_create_recipe_from_zip_without_id('); b = s.index('def test_create_recipe_from_zip_id_taken_in_another_group(')
s = s[:a] + '''def test_paste_export_without_id(api_client: TestClient, unique_user: TestUser):
    """A pasted export whose recipe has no id at all is imported as-is."""
    recipe_name = random_string()
    recipe_data = {"name": recipe_name, "slug": recipe_name, "group_id": str(unique_user.group_id)}

    r = paste_recipe_data(api_client, unique_user, recipe_data)
    assert r.status_code == 201


''' + s[b:]

s = re.sub(r"api_client\.post\(\s*api_routes\.recipes_create_zip, files=zip_reci
... [3516 more characters]
````
<details><summary>result, 3998 chars</summary>

````
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:26:65: F401 [*] `mealie.schema.recipe.recipe.RecipeSummary` imported but unused
Found 1 error.
[*] 1 fixable with `--fix`.
1 file reformatted, 221 files left unchanged
[INFO|migration|L611] 2027-01-01T16:39:51: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T16:39:52: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T16:39:52: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T16:39:52: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T16:39:52: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T16:39:52: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T16:39:52: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T16:39:52: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T16:39:52: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T16:39:52: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T16:39:52: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T16:39:52: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T16:39:52: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T16:39:52: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T16:39:52: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T16:39:52: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T16:39:52: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T16:39:52: Secrets directory '/run/secrets' does not exist
[INF
... [1498 more characters]
````
</details>

**22. Bash** 
````
uv run --frozen ruff check tests --fix 2>/dev/null; uv run --frozen ruff format tests 2>/dev/null
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests > /tmp/t.log 2>&1; grep -E "^FAILED|^ERROR|passed|failed" /tmp/t.log | tail -30
````
<details><summary>result, 4156 chars</summary>

````
Found 1 error (1 fixed, 0 remaining).
222 files left unchanged
ERROR tests/integration_tests/user_recipe_tests/test_recipe_units.py::test_delete_unit
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_recipe_with_extremely_long_slug
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py::test_create_from_content_and_images
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_json_ld_persists_tools[False]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py::test_create_from_url
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_create_json_ld_persists_tools[True]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py::test_create_from_video_url
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py::test_create_from_facebook_share_url_follows_redirect_to_video
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py::test_create_from_video_url_keeps_accompanying_text
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py::test_create_from_url_combines_the_page_with_pasted_content
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py::test_create_from_video_url_without_audio_provider_falls_back_to_fetching
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py::test_organizers_are_skipped_when_there_is_nothing_to_do
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py::test_existing_organizers_are_attached_without_creating_new_ones
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py::test_new_organizers_are_created_when_requested
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py::test_create_from_document[path0-recipe.pdf-application/pdf]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py::test_create_from_document[path1-recipe.docx-application/vnd.openxmlformats-officedocument.wordprocessingml.document]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py::test_create_from_document[path
... [1656 more characters]
````
</details>

**23. Bash** 
````
grep -E "^E |^____|^tests.*Error" /tmp/t.log | head -70; grep -E "[0-9]+ (passed|failed)" /tmp/t.log | tail -2
````
<details><summary>result, 5905 chars</summary>

````
_________________ ERROR at setup of test_get_available_exports _________________
E               OSError: [Errno 28] No space left on device: '/work/mealie/mealie/assets/users/random_3.webp' -> '/work/mealie/tests/.temp/gw1/users/fbe4faf9-d546-480d-9dbb-0658fc421129/profile.webp'
___________________ ERROR at setup of test_get_recipe_as_zip ___________________
E               OSError: [Errno 28] No space left on device: '/work/mealie/mealie/assets/users/random_3.webp' -> '/work/mealie/tests/.temp/gw1/users/fbe4faf9-d546-480d-9dbb-0658fc421129/profile.webp'
E       sqlite3.OperationalError: database or disk is full
E       sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) database or disk is full
E       (Background on this error at: https://sqlalche.me/e/21/e3q8)
E       sqlite3.OperationalError: database or disk is full
E       sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) database or disk is full
E       (Background on this error at: https://sqlalche.me/e/21/e3q8)
________ ERROR at setup of test_create_from_document_combines_with_url _________
E       sqlite3.OperationalError: database or disk is full
E       sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) database or disk is full
E       (Background on this error at: https://sqlalche.me/e/21/e3q8)
___________________ ERROR at setup of test_get_recipe_as_pdf ___________________
E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/b033960d-0819-4b11-b2b7-19e038d5499c'
________ ERROR at setup of test_get_recipe_as_pdf_other_group_not_found ________
E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/b033960d-0819-4b11-b2b7-19e038d5499c'
____ ERROR at setup of test_get_cookbook_as_pdf_only_includes_group_recipes ____
E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/b033960d-0819-4b11-b2b7-19e038d5499c'
_______ ERROR at setup of test_document_parsing_runs_in_a_worker_thread ________
E       sqlite3.OperationalError: database or disk is full
E       sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) database or disk is full
E       (Background on this error at: https://sqlalche.me/e/21/e3q8)
______ ERROR at setup of test_create_from_document_empty_text_returns_400 ______
E       sqlite3.OperationalError: database or disk is full
E       sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) database or disk is full
E       (Background on 
... [3405 more characters]
````
</details>

The failures are from a full disk, not from the code. Checking what is using the space.


**24. Bash** 
````
df -h /work /tmp /dev/shm 2>&1; du -sh tests/.temp /tmp/* 2>/dev/null; git status --short --ignored | head -30; ls -la tests/.temp
````
<details><summary>result, 2214 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
none            7.9G     0  7.9G   0% /work
none            7.9G  1.6M  7.9G   1% /tmp
tmpfs            16G  4.0K   16G   1% /dev/shm
1.6M	tests/.temp
0	/tmp/cc-socks
8.0K	/tmp/claude-0
24K	/tmp/claude-code-2898511272.diag.log
4.0K	/tmp/claude-code-2898511272.diag.log.disk-watchdog.pid
4.0K	/tmp/edit.py
4.0K	/tmp/edit2.py
24K	/tmp/pytest-of-root
1.6M	/tmp/t.log
8.0K	/tmp/tests.py
0	/tmp/uv-3b76d9ba1aa8e2ad.lock
0	/tmp/uv-setuptools-3b76d9ba1aa8e2ad.lock
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/services/recipe/recipe_service.py
 M tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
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
!! mealie/core/security/providers/__pycache__/
!! mealie/core/settings/__pycache__/
!! mealie/db/__pycache__/
!! mealie/db/fixes/__pycache__/
!! mealie/db/models/__pycache__/
!! mealie/db/models/_model_utils/__pycache__/
!! mealie/db/models/group/__pycache__/
!! mealie/db/models/household/__pycache__/
total 1564
drwxr-xr-x  7 root root    4096 Jan  1 16:45 .
drwxrwxr-x 11 root root    4096 Jan  1 16:42 ..
-rw-r--r--  1 root root      64 Jan  1 16:42 .secret
-rw-r--r--  1 root root      64 Jan  1 16:42 .session_secret
drwxr-xr-x  2 root root    4096 Jan  1 16:42 backups
drwxr-xr-x  2 root root    4096 Jan  1 16:42 groups
-rw-r--r--  1 root root 1564672 Jan  1 16:42 mealie.db
drwxr-xr-x  2 root root    4096 Jan  1 16:42 recipes
drwxr-xr-x  2 root root    4096 Jan  1 16:42 templates
drwxr-xr-x  3 root root    4096 Jan  1 16:42 users
````
</details>

The disk has space again now. I'll rerun and watch usage while the tests run.


**25. Bash** 
````
(uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests > /tmp/t.log 2>&1 &) ; max=0; sleep 5; while pgrep -f "pytest -q" >/dev/null; do u=$(df -k --output=used /work | tail -1); [ $u -gt $max ] && max=$u; sleep 2; done; echo "max KB used $max"; df -i /work; grep -E "^FAILED|^ERROR|passed|failed" /tmp/t.log | tail -30; grep -c "No space\|disk is full" /tmp/t.log
````
<details><summary>result, 119 chars</summary>

````
max KB used 0
Filesystem      Inodes IUsed   IFree IUse% Mounted on
none           2059152     5 2059147    1% /work
22
````
</details>
<details><summary>result, 1380 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/vda        252G   69G     0 100% /work/mealie
/dev/vda        252G   69G     0 100% /work/mealie
/dev/vda        252G   69G     0 100% /work/mealie
Filesystem       Inodes   IUsed    IFree IUse% Mounted on
/dev/vda       16777216 3844063 12933153   23% /work/mealie
none on /work type tmpfs (rw,relatime)
/dev/vda on /work/mealie type ext4 (rw,relatime,discard,nobarrier,no_prefetch_block_bitmaps,resv_strict,resuid=65534,resgid=65534)
/dev/vda on /work/handoff type ext4 (rw,relatime,discard,nobarrier,no_prefetch_block_bitmaps,resv_strict,resuid=65534,resgid=65534)
$XWORK/disk.img on /work/tools type ext4 (rw,relatime)
$XWORK/disk.img on /work/ursus type ext4 (rw,relatime)
$XWORK/disk.img on /work/mealie/.venv type ext4 (rw,relatime)
[INFO|migration|L611] 2027-01-01T16:46:23: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T16:46:23: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T16:46:23: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T16:46:23: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T16:46:23: Generating Default User
````
</details>

**26. Bash** 
````
rm -rf /tmp/run && mkdir /tmp/run && tar --exclude=./.venv --exclude=./frontend --exclude=./docs --exclude=./tests/.temp --exclude=__pycache__ --exclude=./.git -cf - . | tar -xf - -C /tmp/run && du -sh /tmp/run && cd /tmp/run && PYTHONDONTWRITEBYTECODE=1 /work/mealie/.venv/bin/python -c "import mealie,sys;print(mealie.__file__)" && timeout 590 /work/mealie/.venv/bin/python -m pytest -q -p no:logging -n 2 tests > /tmp/t.log 2>&1; echo $?; grep -E "^FAILED|^ERROR|[0-9]+ passed" /tmp/t.log | cut -c1-220 | tail -30; grep -c "No space\|disk is full" /tmp/t.log
````
<details><summary>result, 3557 chars</summary>

````
21M	/tmp/run
/tmp/run/mealie/__init__.py
1
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py::test_duration_persists_edits_clears_and_exports_for_paste_import[None]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py::test_duration_persists_edits_clears_and_exports_for_paste_import[0]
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
FAILED tests/unit_tests/services_tests/ingredient_p
... [1057 more characters]
````
</details>

Apart from the failures you listed as expected, only my rewritten step-duration test fails in what the output shows. Looking at it:


**27. Bash** 
````
cd /tmp/run && grep -E "[0-9]+ (passed|failed)" /tmp/t.log | tail -2; grep -E "^FAILED|^ERROR" /tmp/t.log | grep -v "nlp_parser\|claims_logging\|without_native\|step_duration"; /work/mealie/.venv/bin/python -m pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py -k paste 2>&1 | grep -E "^E |^>|test_recipe_step_duration.py:|passed|failed" | head -30
````
<details><summary>result, 780 chars</summary>

````
>       assert response.status_code == 201
E       assert 400 == 201
E        +  where 400 = <Response [400 Bad Request]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py:45: AssertionError
>       assert response.status_code == 201
E       assert 400 == 201
E        +  where 400 = <Response [400 Bad Request]>.status_code
tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py:45: AssertionError
FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py::test_duration_persists_edits_clears_and_exports_for_paste_import[None]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py::test_duration_persists_edits_clears_and_exports_for_paste_import[0]
Shell cwd was reset to /work/mealie
````
</details>

**28. Bash** 
````
cd /tmp/run && sed -i 's/            raise InvalidMealieExportError(self.t/            import traceback; traceback.print_exc()\n            raise InvalidMealieExportError(self.t/' mealie/services/recipe/recipe_service.py && /work/mealie/.venv/bin/python -m pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py -k "paste and None" 2>&1 | grep -B3 -A60 "^Traceback" | grep -vE "^\[INFO" | tail -30
````
<details><summary>result, 1799 chars</summary>

````
  File "/work/mealie/.venv/lib/python3.14/site-packages/w3lib/html.py", line 560, in get_base_url
    _warn_relative_baseurl("get_base_url")
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/w3lib/html.py", line 521, in _warn_relative_baseurl
    warnings.warn(
    ~~~~~~~~~~~~~^
        f"Passing a relative or empty baseurl to w3lib.html.{function}() is "
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<4 lines>...
        stacklevel=3,
        ^^^^^^^^^^^^^
    )
    ^
DeprecationWarning: Passing a relative or empty baseurl to w3lib.html.get_base_url() is deprecated, pass the absolute URL of the document instead. In a future version, baseurl will be required, and a relative one will raise ValueError.
[ERROR|recipe_crud_routes|L339] 2027-01-01T16:54:52: Error in streaming recipe creation
Traceback (most recent call last):
  File "/tmp/run/mealie/routes/recipe/recipe_crud_routes.py", line 331, in run
    slug = await create(on_progress)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/run/mealie/routes/recipe/recipe_crud_routes.py", line 364, in create
    recipe, extras = await create_from_html(
                     ^^^^^^^^^^^^^^^^^^^^^^^
    ...<7 lines>...
    )
    ^
  File "/tmp/run/mealie/services/scraper/scraper.py", line 64, in create_from_html
    raise HTTPException(status.HTTP_400_BAD_REQUEST, {"details": ParserErrors.BAD_RECIPE_DATA.value})
fastapi.exceptions.HTTPException: 400: {'details': 'BAD_RECIPE_DATA'}
=========================== short test summary info ============================
FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py::test_duration_persists_edits_clears_and_exports_for_paste_import[None]
Shell cwd was reset to /work/mealie
````
</details>

The raw export in this test is camelCase, so my added `recipe_ingredient` key was ignored. Fixing the test.


**29. Bash** 
````
cat > /tmp/edit3.py <<'EOF'
from pathlib import Path
p = Path("tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py"); s = p.read_text()
old = 'imported["recipe_ingredient"] = [{"reference_id": str(uuid4()), "note": "salt"}]'
assert old in s
p.write_text(s.replace(old, 'imported["recipeIngredient"] = [{"referenceId": str(uuid4()), "note": "salt"}]'))
EOF
python3 -I /tmp/edit3.py && cp tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py /tmp/run/tests/integration_tests/user_recipe_tests/ && cp mealie/services/recipe/recipe_service.py /tmp/run/mealie/services/recipe/ && cd /tmp/run && /work/mealie/.venv/bin/python -m pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests 2>&1 | grep -E "^FAILED|^ERROR|[0-9]+ passed" | tail
````
<details><summary>result, 305 chars</summary>

````
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
Shell cwd was reset to /work/mealie
````
</details>

**30. Bash** 
````
cd /tmp/run && /work/mealie/.venv/bin/python -m pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests > /tmp/t2.log 2>&1; grep -E "^E  |^FAILED|^>|[0-9]+ passed" /tmp/t2.log | cut -c1-200| head -30
````
<details><summary>result, 701 chars</summary>

````
>       assert response.status_code == 200
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
>       assert response.status_code == 200
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
>       assert response.status_code == 200
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
Shell cwd was reset to /work/mealie
````
</details>

Those three fail the same way each time when only this folder runs, though they didn't show up in the full run. Checking whether they also fail on the untouched starting commit.


**31. Bash** 
````
mkdir -p /tmp/base && cd /work/mealie && git archive HEAD mealie tests pyproject.toml alembic.ini 2>/dev/null | tar -xf - -C /tmp/base || git archive HEAD | tar -xf - -C /tmp/base; ls /tmp/base | head; cd /tmp/base && /work/mealie/.venv/bin/python -m pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests 2>&1 | grep -E "^FAILED|^ERROR|[0-9]+ passed" | tail
````
<details><summary>result, 596 chars</summary>

````
tar: This does not look like a tar archive
tar: Exiting with failure status due to previous errors
AGENTS.md
CLAUDE.md
CONTRIBUTING.md
LICENSE
MAINTAINERS.md
README.md
SECURITY.md
ci
cliff.toml
crowdin.yml
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
Shell cwd was reset to /work/mealie
````
</details>

The same three fail on the untouched commit (plus `test_duplicate`), so they were there before this change. Now the spec.


**32. Bash** 
````
cat > /tmp/spec.py <<'EOF'
import re
from pathlib import Path
R = Path("spec/product/cooking")

def sub(path, old, new, count=1):
    p = R / path; s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

def retest(path):
    """Point entries at the renamed tests and drop the ones that went with the upload."""
    p = R / path; lines = p.read_text().split("\n")
    gone = {"test_create_recipe_from_zip", "test_create_recipe_from_zip_rejects_archive_over_size_limit",
            "test_create_recipe_from_zip_reimport_into_same_instance"}
    ren = {"test_create_recipe_from_zip_reimport_preserves_contents": "test_paste_export_reimport_preserves_contents",
           "test_zip_import_applies_household_public_preference": "test_paste_of_shared_zip_follows_household_visibility"}
    for i, line in enumerate(lines):
        m = re.match(r"^(Verified by: .*?\()(test_[^)]*)(\).*)$", line)
        while m:
            break
        def fix(m):
            names = m.group(1).split(", ")
            out = {ren.get(n, n.replace("test_create_recipe_from_zip_", "test_paste_export_")) for n in names if n not in gone}
            return "(" + ", ".join(sorted(out)) + ")"
        if line.startswith("Verified by:"):
            lines[i] = re.sub(r"\((test_[A-Za-z0-9_, ]*)\)", fix, line)
    p.write_text("\n".join(lines))

m = "recipes/importing/migrations-bulk-and-zip.md"
s = (R / m).read_text()
a = s.index("### A recipe is created from a Mealie export zip"); b = s.index("### A pasted Mealie export keeps")
(R / m).write_text(s[:a] + s[b:])

g = "recipes/importing/general.md"
sub(g, "A recipe zip may hold 100 MiB in 100 files; a migration", "A migration")

w = "recipes/recipe-basics/writing-and-deleting.md"
sub(w, "A Mealie export, as a zip or pasted JSON, becomes", "A Mealie export, pasted as JSON, becomes")
sub(w, "A zip brings the image; pasted JSON brings no image, assets or comments.\nA zip over 100 MiB unpacked or over 100 files is refused with 413.\n",
       "It brings no image, assets or comments.\n")
s = (R / w).read_text()
a = s.index("#### A zip without a recipe"); b = s.index("#### Trying an address without saving")
(R / w).write_text(s[:a] + s[b:])

pa = "recipes/importing/web-pages-and-pasted-input.md"
sub(pa, "On success it opens the recipe; it offers none of the other import options.",
        "It offers none of the other import options.\nThe server takes no recipe zip, so no upload from this page succeeds.")
sub(pa, "#### A failed zip import says only that something went wrong\n\nAny failed zip upload, a too large archive included, shows the same general error message.",
        "#### A failed zip import says only that something went wrong\n\nAny failed zip upload shows the same general error message.")

mm = "foods-units-labels/matching-and-measures.md"
sub(mm, "a zip import demands exact matches", "a recipe import demands exact matches")
sub(mm, "#### Zip imports match exactly\n\nWhen a 
... [432 more characters]
````
<details><summary>result, 8936 chars</summary>

````
 .../cooking/foods-units-labels/matching-and-measures.md |  6 +++---
 .../cooking/foods-units-labels/stored-data-and-api.md   |  2 +-
 .../cooking/households/preferences-and-profile.md       |  2 +-
 .../cooking/public-access/shared-recipes-and-media.md   |  2 +-
 spec/product/cooking/recipes/importing/general.md       |  8 ++++----
 .../recipes/importing/migrations-bulk-and-zip.md        |  8 --------
 .../recipes/importing/web-pages-and-pasted-input.md     |  5 +++--
 .../recipes/recipe-basics/writing-and-deleting.md       | 17 +++++------------
 8 files changed, 18 insertions(+), 32 deletions(-)
--- a/spec/product/cooking/foods-units-labels/matching-and-measures.md
+++ b/spec/product/cooking/foods-units-labels/matching-and-measures.md
-Why: Uses differ in risk: a zip import demands exact matches so that distinct foods or units from another server are not merged.
+Why: Uses differ in risk: a recipe import demands exact matches so that distinct foods or units from another server are not merged.
-#### Zip imports match exactly
+#### Recipe imports match exactly
-When a zip import brings a food or unit unknown by id, only an exact normalized name, plural, alias or abbreviation reuses an existing one.
+When an imported recipe brings a food or unit unknown by id, only an exact normalized name, plural, alias or abbreviation reuses an existing one.
--- a/spec/product/cooking/foods-units-labels/stored-data-and-api.md
+++ b/spec/product/cooking/foods-units-labels/stored-data-and-api.md
-Verified by: integration test (test_create_recipe_from_zip_existing_food_alias, test_create_recipe_from_zip_existing_unit_abbreviation)
+Verified by: integration test (test_paste_export_existing_food_alias, test_paste_export_existing_unit_abbreviation)
--- a/spec/product/cooking/households/preferences-and-profile.md
+++ b/spec/product/cooking/households/preferences-and-profile.md
-Verified by: integration test (test_zip_import_applies_household_public_preference)
+Verified by: integration test (test_paste_of_shared_zip_follows_household_visibility)
--- a/spec/product/cooking/public-access/shared-recipes-and-media.md
+++ b/spec/product/cooking/public-access/shared-recipes-and-media.md
-Verified by: integration test (test_get_available_exports, test_zip_import_applies_household_public_preference)
+Verified by: integration test (test_get_available_exports, test_paste_of_shared_zip_follows_household_visibility)
--- a/spec/product/cooking/recipes/importing/general.md
+++ b/spec/product
... [6436 more characters]
````
</details>

The spec check passes. I'll fix one sentence that now reads badly, then check the commit message rules.


**33. Bash** 
````
cat > /tmp/edit4.py <<'EOF'
from pathlib import Path
p = Path("spec/product/cooking/recipes/importing/general.md"); s = p.read_text()
old = "\nA migration 5 GiB in 100,000 files, none over 100 MiB."
assert old in s
p.write_text(s.replace(old, "\nA migration may hold 5 GiB in 100,000 files, none over 100 MiB."))
EOF
python3 -I /tmp/edit4.py; grep -n -A25 "Writing Style" CONTRIBUTING.md; git status --short
````
<details><summary>result, 3104 chars</summary>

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
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/services/recipe/recipe_service.py
 M spec/product/cooking/foods-units-labels/matching-and-measures.md
 M spec/product/cooking/foods-units-labels/stored-data-and-api.md
 M spec/product/cooking/households/preferences-and-profile.md
 M spec/product/cooking/public-access/shared-recipes-and-m
... [604 more characters]
````
</details>

**34. Bash** 
````
export UV_LINK_MODE=copy; uv run --frozen ruff check mealie tests 2>&1 | tail -2; uv run --frozen ruff format --check mealie tests 2>&1 | tail -1; uv run --frozen mypy mealie/routes/recipe/recipe_crud_routes.py mealie/services/recipe/recipe_service.py 2>&1 | tail -3
git add -u && git commit -q -F - <<'EOF'
feat!: remove recipe creation from an export zip

BREAKING CHANGE: The server removes POST /api/recipes/create/zip.
To copy a recipe, paste its JSON export. A pasted export has no image
and no assets.

The web app page for the zip upload stays until a separate change
removes it. Until then, each upload from that page fails.

The tests for ownership, matching and contents now paste the export.
EOF
git status --short; git log --oneline | head -2; sh ci/check-spec.sh main 2>&1 | tail -6; echo "exit $?"; git branch --show-current
````
<details><summary>result, 625 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
712 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 2 source files
1cffcd1 feat!: remove recipe creation from an export zip
8040757 Start
🔍 2 Total (in 8ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
zip-change
````
</details>

Committed. My earlier full run printed no final summary line, so I'm running the whole suite once more on the committed code before I report.


**35. Bash** 
````
rm -rf /tmp/run && mkdir /tmp/run && cd /work/mealie && git archive --format=tar -o /tmp/head.tar HEAD && tar -xf /tmp/head.tar -C /tmp/run && cd /tmp/run && timeout 590 /work/mealie/.venv/bin/python -m pytest -q -p no:logging -n 2 tests > /tmp/full.log 2>&1; echo "exit $?"; tail -c 600 /tmp/full.log; echo; grep -E "^(FAILED|ERROR) tests" /tmp/full.log | grep -v nlp_parser | cut -c1-200; grep -cE "^FAILED tests.*nlp_parser" /tmp/full.log
````
<details><summary>result, 848 chars</summary>

````
exit 1
[INFO|migration|L611] 2027-01-01T17:03:40: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:03:40: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:03:40: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:03:40: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:03:40: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:03:40: Generating Default User

ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
20
Shell cwd was reset to /work/mealie
````
</details>

**36. Bash** 
````
grep -aE " passed|short test summary|^=+ " /tmp/full.log | cut -c1-300 | tail -5; grep -acE "^FAILED " /tmp/full.log; cd /work/mealie && git status --short
````
<details><summary>result, 245 chars</summary>

````
==================================== ERRORS ====================================
=================================== FAILURES ===================================
=========================== short test summary info ============================
20
````
</details>

I removed `POST /api/recipes/create/zip` and the server code that only served it, and committed it on `zip-change`. Pasting an export, the zip downloads and the migrations keep their code.

**What you lose or need to know**
- **Pictures:** a pasted export brings no image or assets, so a recipe copied this way arrives without its picture.
- **Web page:** the zip upload page is still there, and every upload from it now fails until your other change removes it. Its client entry, `recipesCreateFromZip`, should go with it.
- **Old docs:** `docs/.../migration-guide.md` still lists the endpoint in its v1 route changes. I left it.

**Tests**
- Many rules (ownership, food and unit matching, extras) were only tested, or partly tested, through the zip upload. I moved those tests to pasting, and removed the ones for plain upload, the size limit and a re-import that pasting already covers.
- On the committed code, the full suite listed only the failures you expected: the parser tests and the two others. The log has no final pass count.
- Running only `user_recipe_tests` also fails `test_update_with_empty_relationship`, `test_rename` and `test_delete`. They fail on the starting commit too.
- Ruff, mypy on the two changed server files, and `ci/check-spec.sh main` pass.

**Disk:** the filesystem holding `/work/mealie` shows 0 bytes free to me (69G of 252G used), and my first test runs there failed with "No space left". I ran the later tests from a copy in `/tmp` and deleted nothing to make room.

**Spec, for the owner**
- **The zip import page:** now says the server takes no recipe zip, so no upload succeeds. "On success it opens the recipe" is gone.
- **Removed:** "A recipe is created from a Mealie export zip" and "A zip without a recipe", along with the zip size limits in other entries.
- **Renamed:** "Zip imports match exactly" is now "Recipe imports match exactly".
- **Decisions and kinds of verification:** none changed, and there is nothing new to check by hand.
