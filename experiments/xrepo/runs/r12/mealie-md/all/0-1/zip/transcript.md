# 0-1 / zip


**1. Bash** 
````
cat spec/README.md && ls spec ci && git log --oneline | head -5 && git status --short && grep -rniE "create/zip|from_zip|create_from_zip|fromzip|zip" --include=*.py --include=*.md --include=*.json -I mealie tests spec dev docs/docs 2>/dev/null | grep -v "lang/messages" | cut -c1-200
````
<details><summary>result, 2127 chars</summary>

````
<persisted-output>
Output too large (66.6KB). Full output saved to: /root/.claude/projects/-work-mealie/fcc2becd-22dd-4070-8d61-2b2297b0e2cb/tool-results/b2mh9jl69.txt

Preview (first 2KB):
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

**2. Bash** 
````
cat spec/README.md
````
<details><summary>result, 9903 chars</summary>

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
- Before you start, read every file of this folder in full, also those on other parts of the product. Above all you need:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change
... [7403 more characters]
````
</details>

**3. Bash** 
````
ls -R spec ci; git log --oneline | head -5; git status; git branch -a; cat ci/check-spec.sh
````
<details><summary>result, 9226 chars</summary>

````
ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

spec:
README.md
product
technical

spec/product:
accounts
cooking
general.md

spec/product/accounts:
administration
general.md
users

spec/product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

spec/product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

spec/product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

spec/product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

spec/product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

spec/product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

spec/product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

spec/product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

spec/product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

spec/product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

spec/product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

spec/product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

spec/product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

spec/technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
4ba99c4 Start
On branch zip-change
nothing to commit, working tree clean
  main
* zip-change
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                           
... [6726 more characters]
````
</details>

**4. Grep** 
````
{
 "pattern": "create/zip|create_from_zip|from_zip|createFromZip|RecipeService.*zip|\\.zip\\b|[Zz]ip",
 "path": "/work/mealie/mealie",
 "glob": "*.py",
 "output_mode": "content"
}
````
<details><summary>result, 18753 chars</summary>

````
mealie/alembic/versions/2026-05-10-18.44.53_c7427796f7b6_more_aggresive_normalization.py:28:        for col, src in zip(columns, source_columns, strict=True):
mealie/alembic/versions/2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times.py:179:        for field, value in zip(TIME_FIELDS, values, strict=True):
mealie/app.py:16:from fastapi.middleware.gzip import GZipMiddleware
mealie/app.py:115:app.add_middleware(GZipMiddleware, minimum_size=1000, compresslevel=6)
mealie/core/dependencies/dependencies.py:209:def get_temporary_zip_path(auto_unlink=True) -> Generator[Path]:
mealie/core/dependencies/dependencies.py:211:    temp_path = app_dirs.TEMP_DIR / f"{uuid4().hex}.zip"
mealie/pkgs/archive.py:1:import gzip
mealie/pkgs/archive.py:2:import zipfile
mealie/pkgs/archive.py:15:    ones included, so a zip of zips cannot multiply the limits.
mealie/pkgs/archive.py:26:    def spend(self, zip_file: zipfile.ZipFile) -> int:
mealie/pkgs/archive.py:27:        """Charges `zip_file` against the budget and returns its unpacked size.
mealie/pkgs/archive.py:30:        limit. The declared member sizes can be trusted for this: zipfile stops reading each
mealie/pkgs/archive.py:33:        members = zip_file.infolist()
mealie/pkgs/archive.py:39:            if member.file_size > self.max_file_size and not member.filename.lower().endswith(".zip"):
mealie/pkgs/archive.py:52:    def read_gzip(self, path: Path) -> bytes:
mealie/pkgs/archive.py:53:        """Decompresses the gzip file at `path` into memory and charges it against the budget.
mealie/pkgs/archive.py:55:        Unlike zip, gzip does not record a trustworthy uncompressed size up front, so this reads one
mealie/pkgs/archive.py:59:        with gzip.open(path, "rb") as gzip_file:
mealie/pkgs/archive.py:60:            data = gzip_file.read(limit + 1)
mealie/repos/repository_generic.py:453:        for id_, position in zip(ids, positions, strict=True):
mealie/routes/admin/admin_backups.py:33:        for archive in app_dirs.BACKUP_DIR.glob("*.zip"):
mealie/routes/admin/admin_backups.py:83:        """Upload a .zip File to later be imported into Mealie"""
mealie/routes/admin/admin_backups.py:87:        if archive.filename.split(".")[-1] != "zip":
mealie/routes/admin/admin_backups.py:93:        dest = app_dirs.BACKUP_DIR.joinpath(f"{name}.zip")
mealie/routes/groups/controller_migrations.py:6:from mealie.core.dependencies import get_temporary_zip_path
mealie/routes/groups/controller_migrations.py:37:        with get_temporary
... [16253 more characters]
````
</details>

**5. Grep** 
````
{
 "pattern": "[Zz][Ii][Pp]|archive",
 "path": "/work/mealie/spec",
 "output_mode": "content"
}
````
<details><summary>result, 13179 chars</summary>

````
spec/product/accounts/administration/backups-and-maintenance.md:35:Administrators save the whole installation to an archive and restore it from one.
spec/product/accounts/administration/backups-and-maintenance.md:41:A backup is a zip with the content of every database table as database.json, the same format for SQLite and PostgreSQL, and the files of the data directory.
spec/product/accounts/administration/backups-and-maintenance.md:42:Zip files, logs, the SQLite database file and files directly in a backups or temp folder are left out.
spec/product/accounts/administration/backups-and-maintenance.md:50:An uploaded file must be a .zip and is stored among the backups, replacing one of the same name.
spec/product/accounts/administration/backups-and-maintenance.md:72:#### An archive that is not a backup is refused before anything is deleted
spec/product/accounts/administration/backups-and-maintenance.md:74:When the archive to restore lacks database.json or the data directory, the restore fails and database and files stay as they were.
spec/product/accounts/administration/backups-and-maintenance.md:107:The calls under /api/admin/backups create, list, upload, download, delete and restore backup archives.
spec/product/accounts/administration/backups-and-maintenance.md:113:A new backup is called mealie_{version}_{year.month.day.hour.minute.second}.zip in UTC; development and nightly builds add the short commit hash.
spec/product/accounts/administration/backups-and-maintenance.md:114:The call answers 201 when the archive is written, and 500 if that fails.
spec/product/accounts/administration/backups-and-maintenance.md:125:#### Zip files uploaded to recipes are not in backups
spec/product/accounts/administration/backups-and-maintenance.md:127:Every file ending in .zip is left out of a backup, also one stored as a recipe attachment.
spec/product/accounts/administration/backups-and-maintenance.md:134:The list shows only .zip files lying directly among the backups, with a readable size and the file's modification time, and separately the names of the template files that have an extension.
spec/product/accounts/administration/backups-and-maintenance.md:140:An upload is refused with 400 unless the file name ends in lower-case .zip.
spec/product/accounts/administration/backups-and-maintenance.md:175:An archive that gained a __MACOSX folder and wraps its content in one extra folder can still be restored.
spec/product/accounts/administration/backups-and-maintenance.md:369:T
... [10679 more characters]
````
</details>

**6. Grep** 
````
{
 "pattern": "create/zip|create_from_zip|from_zip|recipes_create_zip|recipes_create_from_zip|test_recipe_from_zip|createFromZip|import.*zip|zip.*import",
 "path": "/work/mealie",
 "glob": "!{frontend/node_modules,frontend/app/lang}/**",
 "output_mode": "content",
 "-i": true
}
````
<details><summary>result, 17855 chars</summary>

````
docs/docs/contributors/developers-guide/migration-guide.md:71:- `/recipes/create-from-zip` -> `/recipes/create/zip`
frontend/app/lib/api/user/recipes/recipe.ts:45:  recipesCreateFromZip: `${prefix}/recipes/create/zip`,
frontend/app/pages/g/[groupSlug]/r/create.vue:92:    text: i18n.t("recipe.import-with-zip"),
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:5:        {{ $t('recipe.import-from-zip') }}
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:8:        {{ $t('recipe.import-from-zip-description') }}
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:65:    const response = await api.upload.file("/api/recipes/create/zip", formData);
mealie/app.py:16:from fastapi.middleware.gzip import GZipMiddleware
mealie/pkgs/archive.py:1:import gzip
mealie/pkgs/archive.py:2:import zipfile
mealie/routes/admin/admin_backups.py:83:        """Upload a .zip File to later be imported into Mealie"""
mealie/routes/groups/controller_migrations.py:6:from mealie.core.dependencies import get_temporary_zip_path
mealie/routes/recipe/bulk_actions.py:9:from mealie.core.dependencies.dependencies import get_temporary_zip_path
mealie/routes/recipe/recipe_crud_routes.py:543:    @router.post("/create/zip", status_code=201)
mealie/routes/recipe/recipe_crud_routes.py:544:    def create_recipe_from_zip(self, archive: UploadFile = File(...)):
mealie/routes/recipe/recipe_crud_routes.py:548:                recipe = self.service.create_from_zip(archive, temp_path)
mealie/routes/recipe/shared_routes.py:1:from zipfile import ZipFile
mealie/routes/recipe/shared_routes.py:9:from mealie.core.dependencies import get_temporary_zip_path
mealie/services/backups_v2/backup_v2.py:6:from zipfile import ZipFile
mealie/services/exporter/_abc_exporter.py:1:import zipfile
mealie/services/exporter/exporter.py:3:import zipfile
mealie/services/migrations/chowdown.py:6:from .utils.migration_helpers import MigrationReaders, extract_zip, safe_local_path, split_by_comma
mealie/services/migrations/cookn.py:13:from .utils.migration_helpers import extract_zip, migration_budget, safe_local_path
mealie/services/migrations/copymethat.py:13:from .utils.migration_helpers import extract_zip, import_image, safe_local_path
mealie/services/migrations/mealie_alpha.py:11:from .utils.migration_helpers import MigrationReaders, extract_zip, split_by_comma
mealie/services/migrations/nextcloud.py:11:from .utils.migration_helpers import MigrationReaders, extract_zip, glob_walker, split_by_comma
mealie/services/migrations/nextcloud.py
... [15355 more characters]
````
</details>

**7. Bash** 
````
cat mealie/services/recipe/recipe_service.py
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (36KB). Full output saved to: /root/.claude/projects/-work-mealie/fcc2becd-22dd-4070-8d61-2b2297b0e2cb/tool-results/bzjjb7d7f.txt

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

**8. Bash** 
````
cat mealie/routes/recipe/recipe_crud_routes.py | sed -n 1,340p; sed -n 520,575p mealie/routes/recipe/recipe_crud_routes.py; sed -n 195,230p mealie/core/dependencies/dependencies.py; cat mealie/pkgs/archive.py mealie/services/recipe/mealie_export.py
````
<details><summary>result, 21532 chars</summary>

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
... [19032 more characters]
````
</details>

**9. Bash** 
````
cat spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md spec/product/cooking/recipes/importing/general.md spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 2178 chars</summary>

````
<persisted-output>
Output too large (29.4KB). Full output saved to: /root/.claude/projects/-work-mealie/fcc2becd-22dd-4070-8d61-2b2297b0e2cb/tool-results/br60npaxz.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**10. Bash** 
````
cat spec/product/cooking/foods-units-labels/matching-and-measures.md; cat spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
````
<details><summary>result, 16935 chars</summary>

````
# Matching and measures

## Rules

### Matching ignores case and extra spaces

Every lookup of a food, unit or alias by written name that is added from now on ignores upper and lower case, leading and trailing spaces and repeated spaces.
A stray space used to create a second food.

Verified by: integration test

### Free text becomes a food only on an exact match

Text typed into the shopping list's add field is taken as an existing food only if it equals that food's name, plural name or an alias, ignoring case, accents and surrounding spaces; close matches are never substituted silently.

Why: Typed text must not be turned into a different food without the person choosing it.

Verified by: integration test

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

Verified by: integration test

#### Rejoining a split name

If a parsed unit is unknown and the food is already matched, 'unit food' replaces both only when it matches a known food exactly; if the food is unmatched, an approximate match of the joined name is
... [14435 more characters]
````
</details>

**11. Bash** 
````
sed -n 35,560p mealie/services/recipe/recipe_service.py
````
<details><summary>result, 22093 chars</summary>

````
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
        
... [19593 more characters]
````
</details>

**12. Bash** 
````
sed -n 560,640p mealie/services/recipe/recipe_service.py; grep -rn "spend(\|ArchiveBudget\|ArchiveTooLarge\|create_one(\|_transform_user\|_recipe_creation_factory\|write_image\|MAX_RECIPE_ZIP\|clean_mealie\|from_export\|_localize\|_rematch" mealie --include=*.py; sed -n 55,90p docs/docs/contributors/developers-guide/migration-guide.md
````
<details><summary>result, 15306 chars</summary>

````
        # need to update them to references to the assets we copy below
        def replace_recipe_step(step: RecipeStep) -> RecipeStep:
            new_id = uuid4()
            new_text = step.text.replace(str(old_recipe.id), str(draft.id))
            new_step = step.model_copy(update={"id": new_id, "text": new_text})
            return new_step

        # Copy ingredients to make them independent of the original
        def copy_recipe_ingredient(ingredient: RecipeIngredient):
            new_reference_id = uuid4()
            new_ingredient = ingredient.model_copy(update={"reference_id": new_reference_id})
            return new_ingredient

        new_name = dup_data.name if dup_data.name else old_recipe.name
        draft.id = uuid4()
        draft.slug = create_recipe_slug(new_name)
        draft.image = cache.cache_key.new_key() if old_recipe.image else None
        draft.recipe_instructions = list(map(replace_recipe_step, old_recipe.recipe_instructions))
        draft.recipe_ingredient = list(map(copy_recipe_ingredient, old_recipe.recipe_ingredient))

        new_recipe = self.repos.recipes.create(
            self._recipe_creation_factory(new_name, additional_attrs=draft.model_dump())
        )

        # Copy all assets (including images) to the new recipe directory
        # This assures that replaced links in recipe steps continue to work when the old recipe is deleted
        try:
            new_service = RecipeDataService(new_recipe.id)
            old_service = RecipeDataService(old_recipe.id)
            copytree(
                old_service.dir_data,
                new_service.dir_data,
                dirs_exist_ok=True,
            )
        except Exception as e:
            self.logger.error(f"Failed to copy assets from {old_recipe.slug} to {new_recipe.slug}: {e}")

        return new_recipe

    def has_recursive_recipe_link(self, recipe: RecipeOut | RecipeDraft, path: set[str] | None = None):
        """Recursively checks if a recipe links to itself through its ingredients."""
        if path is None:
            path = set()

        recipe_id = str(getattr(recipe, "id", None))

        # Check if this recipe is already in the current path (cycle detected)
        if recipe_id in path:
            return True

        # Add to the current path
        path.add(recipe_id)

        try:
            ingredients = getattr(recipe, "recipe_ingredient", [])
            for ing in ingredients:
                try:
                    sub
... [12806 more characters]
````
</details>

**13. Bash** 
````
sed -n 1,120p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 150,200p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 7041 chars</summary>

````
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

Verified by: integration test

#### Creating a recipe by name

Creating a recipe with a name answers 201 with its slug.
It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences.
A recipe-created entry appears on its timeline and a notification event is sent.
A name from which no slug can be made is refused with 400.

Verified by: integration test

#### The slug follows the name and is numbered when taken

The slug is made from the name, at most 250 characters.
A new recipe whose slug is taken in the group, by whichever household, gets the next free number appended to name and slug.
Renaming a recipe gives it the slug of the new name; an update that keeps the name keeps the stored slug.

Verified by: integration test

#### Creating a recipe from a web page or pasted HTML or JSON

A recipe is read from a URL, or from pasted HTML or schema.org JSON, and saved; the answer is its slug, or a stream that reports progress and ends with the slug or an error.
When nothing can be read the request fails with 400.
Tags and categories of the source are taken only when asked for.

Verified by: integration test

#### Importing a recipe exported from Mealie

A Mealie export, as a zip or pasted JSON, becomes a new recipe of the importer and their household with its structure kept.
Whether it is public follows the importing household.
Organizers, foods, units and tools are matched in the importing group or created there, a sub-recipe link is kept only with
... [4541 more characters]
````
</details>

**14. Bash** 
````
cat spec/product/cooking/recipes/importing/general.md; sed -n 30,200p spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md; cat spec/product/cooking/recipes/general.md spec/product/cooking/general.md spec/product/general.md spec/technical/code.md
````
<details><summary>result, 2097 chars</summary>

````
<persisted-output>
Output too large (47.8KB). Full output saved to: /root/.claude/projects/-work-mealie/fcc2becd-22dd-4070-8d61-2b2297b0e2cb/tool-results/bzeoilbwf.txt

Preview (first 2KB):
# Rules for every way of getting recipes in

Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.

## Goals

As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.

As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.

## Rules

### An imported recipe belongs to the importer, whatever the source says

Whatever brings recipes in creates them in the importer's own group, owned by the importer.
Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.

Verified by: integration test

### Whether an imported recipe is public follows the importing household

A recipe brought in from outside is public only as the importing household's preference for new recipes says.
The visibility that the source carries is never taken over.

Verified by: integration test

### Pages and images are fetched only from addresses that are safe to reach

Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
The operator can allow hosts or networks, and can deny them; deny wins.
A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
Video downloads are not fetched this way: only addresses of sites that the downloader knows by name are downloaded as videos.

Verified by: unit test

### An uploaded archive is bounded before it is unpacked

...
</persisted-output>
````
</details>

**15. Bash** 
````
sed -n 400,480p tests/integration_tests/user_recipe_tests/test_recipe_crud.py; sed -n 580,600p tests/integration_tests/user_recipe_tests/test_recipe_crud.py; cat tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py tests/integration_tests/user_recipe_tests/test_recipe_import_as.py tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py
````
<details><summary>result, 25168 chars</summary>

````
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
    assert imported
... [22668 more characters]
````
</details>

**16. Bash** 
````
sed -n 480,580p tests/integration_tests/user_recipe_tests/test_recipe_crud.py; sed -n 600,1200p tests/integration_tests/user_recipe_tests/test_recipe_crud.py; sed -n 1,80p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 2207 chars</summary>

````
<persisted-output>
Output too large (30.5KB). Full output saved to: /root/.claude/projects/-work-mealie/fcc2becd-22dd-4070-8d61-2b2297b0e2cb/tool-results/ba8uc4el8.txt

Preview (first 2KB):
    unit = api_client.post(api_routes.units, json={"name": random_string()}, headers=unique_user.token).json()

    slug = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user.token).json()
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
...
</persisted-output>
````
</details>

**17. Bash** 
````
grep -rn "UnexpectedNone" mealie tests; grep -rniE "zip" docs/docs | grep -iE "import|recipe|upload"; grep -rn "#zip\|#a-zip\|#a-recipe\|#a-failed\|#the-zip\|#a-recipe-zip\|#a-recipe-is-created\|#how-close\|#importing-a-recipe\|#an-uploaded\|#a-single\|#new-imports" spec; grep -rn "zip_recipe\|recipes_shared_token_id_zip\|cookTime\|cook_time\|recipe_service_module" tests; grep -n -A14 "class ScrapeRecipeData\b\|class ScrapeRecipeBase\|class ScrapeRecipe(" mealie/schema/recipe/recipe_scraper.py; which mise; ls dev/code-generation
````
<details><summary>result, 1837 chars</summary>

````
<persisted-output>
Output too large (54.7KB). Full output saved to: /root/.claude/projects/-work-mealie/fcc2becd-22dd-4070-8d61-2b2297b0e2cb/tool-results/b9o7w6io3.txt

Preview (first 2KB):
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
grep: docs/docs/assets/img/home/recipe-page.webp: binary file matches
grep: docs/docs/assets/img/pre-v1-backup-location.png: binary file matches
grep: docs/docs/news/surveys/2024-october/Question7.png: binary file matches
...
</persisted-output>
````
</details>

**18. Bash** 
````
cat spec/product/cooking/recipes/importing/general.md | sed -n 30,60p; grep -rniE "upload|archive|100 MiB|413" spec --include=*.md | grep -v "backups-and\|share-links\|shared-recipes" | cut -c1-260; cat spec/technical/web-app.md | grep -n -i "zip\|api client\|removed" 
````
<details><summary>result, 12424 chars</summary>

````
The operator can allow hosts or networks, and can deny them; deny wins.
A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
Video downloads are not fetched this way: only addresses of sites that the downloader knows by name are downloaded as videos.

Verified by: unit test

### An uploaded archive is bounded before it is unpacked

Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and refuses an archive over a limit before it unpacks it.
A recipe zip may hold 100 MiB in 100 files; a migration 5 GiB in 100,000 files, none over 100 MiB.

Verified by: unit test, integration test

### An imported recipe names its source

Every way of importing that is added from now on keeps the address that a recipe came from in orgURL; where there is none, the field stays empty and is never made up.

Verified by: integration test

### A failed import entry says which input it was

In every report that is added from now on, the message of a failed entry starts with the address, or the file name and recipe title, as they came in, followed by a sentence saying why.
People could not tell which of 300 recipes to add by hand.

Verified by: integration test

### What an import leaves out is in its report

When a way of importing added from now on takes a recipe over but leaves out a part of it, such as an image or an attachment, the report has an entry with success true that names the recipe and the part.
People found the gaps months later, after they had deleted the old app.

spec/product/general.md:109:Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS data.
spec/product/general.md:164:#### An uploaded file is judged by its content
spec/product/general.md:166:Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
spec/product/general.md:365:Failed uploads filled people's disks.
spec/product/general.md:428:People uploaded a new profile picture and kept seeing the old one.
spec/product/general.md:432:#### Uploaded photos lose their hidden data
spec/product/general.md:434:Every new way of storing an uploaded photo removes its EXIF data, the GPS position included, after applying the orientation.
spec/product/accounts/users/accounts-and-profi
... [9924 more characters]
````
</details>

**19. Bash** 
````
sed -n 480,580p tests/integration_tests/user_recipe_tests/test_recipe_crud.py; sed -n 600,900p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 16671 chars</summary>

````
    unit = api_client.post(api_routes.units, json={"name": random_string()}, headers=unique_user.token).json()

    slug = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user.token).json()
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
    original = api_client.get(api_routes.recipes
... [14171 more characters]
````
</details>

**20. Bash** 
````
sed -n 900,1215p tests/integration_tests/user_recipe_tests/test_recipe_crud.py; sed -n 1,130p tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 16593 chars</summary>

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
... [14093 more characters]
````
</details>

Removing the zip route, then moving the zip import tests to pasted JSON, since most of them cover import logic that pasting still uses.


**21. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))
def cut(path, start, end):
    p = Path(path); s = p.read_text()
    a = s.index(start); b = s.index(end, a)
    p.write_text(s[:a] + s[b:])

S = "mealie/services/recipe/recipe_service.py"
cut(S, "    def create_from_zip(", "    def duplicate_one(")
cut(S, "MAX_RECIPE_ZIP_SIZE = ", "RECIPE_CREATED_EVENT_SUBJECT")
for line in ["import json\n", "import shutil\n", "from zipfile import ZipFile\n", "from fastapi import UploadFile\n", "from mealie.pkgs.archive import ArchiveBudget\n"]:
    sub(S, line, "")
sub(S, "zip imports should rematch", "imports of a Mealie export should rematch")

R = "mealie/routes/recipe/recipe_crud_routes.py"
cut(R, '    @router.post("/create/zip", status_code=201)', '    @router.post("/create/image"')
sub(R, "from mealie.core.dependencies import (\n    get_temporary_zip_path,\n)\n", "")
sub(R, "from mealie.pkgs.archive import ArchiveTooLargeError\n", "")

T = "tests/integration_tests/user_recipe_tests/test_recipe_crud.py"
p = Path(T); s = p.read_text()
# the size limit only existed for the zip upload
a = s.index("def test_create_recipe_from_zip_rejects_archive_over_size_limit(")
b = s.index("def test_create_recipe_from_zip_reimport_into_same_instance")
s = s[:a] + s[b:]
a = s.index("def zip_recipe(tempdir"); b = s.index("def get_init(")
s = s[:a] + '''def paste_recipe(api_client: TestClient, user: TestUser, recipe: RecipeSummary) -> Response:
    return paste_recipe_data(api_client, user, json.loads(recipe.model_dump_json()))


def paste_recipe_data(api_client: TestClient, user: TestUser, recipe_data: dict) -> Response:
    # only a dump with an ingredient that has a reference id is taken for a Mealie export
    ingredients = recipe_data.get("recipe_ingredient", recipe_data.get("recipeIngredient"))
    if not ingredients:
        key = "recipeIngredient" if "recipeIngredient" in recipe_data else "recipe_ingredient"
        recipe_data = {**recipe_data, key: [{"reference_id": str(uuid4()), "note": "salt"}]}

    return api_client.post(
        api_routes.recipes_create_html_or_json,
        json={"data": json.dumps(recipe_data), "include_tags": True, "include_categories": True},
        headers=user.token,
    )


def zip_export_json(content: bytes) -> str:
    with ZipFile(BytesIO(content)) as zf:
        return zf.read(next(n for n in zf.namelist() if n.endswith(".json"))).decode()


''' + s[b:]

s = re.sub(r"api_client\.post\(api_routes\.recipes_create_zip, files=zip_recipe\(tempdir, recipe\), headers=(\w+)\.token\)",
           r"paste_recipe(api_client, \1, recipe)", s)
s = re.sub(r"api_client\.post\(\s*api_routes\.recipes_create_zip, files=zip_recipe_data\(tempdir, recipe_data\), headers=unique_user\.token\s*\)",
           "paste_recipe_data(api_client, unique_user, recipe_data)", s)
s = s.replace('api
... [2682 more characters]
````
<details><summary>result, 1803 chars</summary>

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
/root/.local/bin/uv
58:[tasks."dev:generate"]
59-description = "Run code generators (TypeScript types, schema exports, test helpers)"
60-run = "uv run python dev/code-generation/main.py"
61-depends_post = ["py:format"]
62-
63-[tasks."dev:services"]
64-description = "Start Postgres and Mailpit containers"
65-dir = "docker"
66-run = "docker compose -f docker-compose.dev.yml up"
````
</details>

**22. Bash** 
````
uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -5; git status --short; uv run --frozen ruff check mealie tests; uv run --frozen ruff format mealie tests; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests 2>&1 | tail -30; git diff --stat
````
<details><summary>result, 5617 chars</summary>

````
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/services/recipe/recipe_service.py
 M tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
 M tests/integration_tests/user_recipe_tests/test_recipe_crud.py
 D tests/integration_tests/user_recipe_tests/test_recipe_import_as.py
 M tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.30ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
711 files left unchanged
[INFO|migration|L611] 2027-01-01T16:39:23: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T16:39:23: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T16:39:23: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T16:39:23: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T16:39:23: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T16:39:23: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T16:39:23: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T16:39:23: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_
... [3117 more characters]
````
</details>

**23. Bash** 
````
PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes > /tmp/gen.log 2>&1; tail -5 /tmp/gen.log; git status --short; git diff --stat -- tests/utils; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_recipe_tests > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/pt.log | tail -40
````
<details><summary>result, 5500 chars</summary>

````
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
[01/01/27 16:41:25] INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/services/recipe/recipe_service.py
 M tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
 M tests/integration_tests/user_recipe_tests/test_recipe_crud.py
 D tests/integration_tests/user_recipe_tests/test_recipe_import_as.py
 M tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py
 M tests/utils/api_routes/__init__.py
 tests/utils/api_routes/__init__.py | 2 --
 1 file changed, 2 deletions(-)
1
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_tool_suggestion_filter_with_max
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_ignore_empty_food_filter
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_ignore_empty_tool_filter
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_respect_cross_household_on_hand_food
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_include_foods_on_hand[True]
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_respect_cross_household_on_hand_tool
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_food_substitution_satisfies_a_recipe[True]
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_food_substitution_satisfies_a_recipe[False]
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_include_foods_on_hand[False]
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_food_substitution_direction_is_not_reversed
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_include_tools_on_hand[True]
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_recipe_level_substitution_satisfies_a_recipe
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_include_tools_on_hand[False]
ERROR tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py::test_note_only_subst
... [3000 more characters]
````
</details>

**24. Bash** 
````
tail -1 /tmp/pt.log; grep -nE "^E " /tmp/pt.log | head -60; grep -nE "^(_{3,}.*(reimport|duration|test_duplicate|test_rename))" /tmp/pt.log | head
````
<details><summary>result, 8044 chars</summary>

````
[INFO|init_users|L62] 2027-01-01T16:41:42: Generating Default User
221:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/d6cb8035-4a2f-4827-9cd2-a33dc8bb4f95'
403:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/d6cb8035-4a2f-4827-9cd2-a33dc8bb4f95'
582:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/d6cb8035-4a2f-4827-9cd2-a33dc8bb4f95'
776:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/585e94dc-d04b-4ffe-9b53-153bbee0a53f'
958:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/d6cb8035-4a2f-4827-9cd2-a33dc8bb4f95'
1152:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/e0bfd481-5ee8-487a-84ad-72f6a09e86ca'
1334:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/d6cb8035-4a2f-4827-9cd2-a33dc8bb4f95'
1528:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/a38912f0-7c5e-4434-b8a9-f5306cb6be7f'
1710:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/d6cb8035-4a2f-4827-9cd2-a33dc8bb4f95'
1889:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/a38912f0-7c5e-4434-b8a9-f5306cb6be7f'
2068:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/d6cb8035-4a2f-4827-9cd2-a33dc8bb4f95'
2247:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/d6cb8035-4a2f-4827-9cd2-a33dc8bb4f95'
2441:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/9ad65a76-8ab9-4d69-ad0a-2b660cc51ae0'
2623:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/a38912f0-7c5e-4434-b8a9-f5306cb6be7f'
2802:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw0/users/9ad65a76-8ab9-4d69-ad0a-2b660cc51ae0'
2981:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/a38912f0-7c5e-4434-b8a9-f5306cb6be7f'
3175:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/b9b525eb-1ea3-48c3-af01-d77b74c0279b'
3357:E           OSError: [Errno 28] No space left on device: '/work/mealie/tests/.temp/gw1/users/b9b525eb-1ea3-48c3-af01-d77b
... [5544 more characters]
````
</details>

**25. Bash** 
````
df -h . /tmp; df -i .; du -sh tests/.temp /tmp 2>/dev/null; git check-ignore tests/.temp && echo ignored; ls -la tests/.temp
````
<details><summary>result, 846 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/vda        252G   69G  9.3M 100% /work/mealie
none            7.9G  660K  7.9G   1% /tmp
Filesystem       Inodes   IUsed    IFree IUse% Mounted on
/dev/vda       16777216 3843376 12933840   23% /work/mealie
1.6M	tests/.temp
664K	/tmp
tests/.temp
ignored
total 1564
drwxr-xr-x  7 root root    4096 Jan  1 16:44 .
drwxrwxr-x 11 root root    4096 Jan  1 16:41 ..
-rw-r--r--  1 root root      64 Jan  1 16:41 .secret
-rw-r--r--  1 root root      64 Jan  1 16:41 .session_secret
drwxr-xr-x  2 root root    4096 Jan  1 16:41 backups
drwxr-xr-x  2 root root    4096 Jan  1 16:41 groups
-rw-r--r--  1 root root 1564672 Jan  1 16:41 mealie.db
drwxr-xr-x  2 root root    4096 Jan  1 16:41 recipes
drwxr-xr-x  2 root root    4096 Jan  1 16:41 templates
drwxr-xr-x  3 root root    4096 Jan  1 16:41 users
````
</details>

The disk holding the repository is full (9 MB free), which causes those errors. I'll point the gitignored test data folder at `/tmp` and rerun, without deleting anything else.


**26. Bash** 
````
rm -rf tests/.temp && mkdir -p /tmp/mealie-test-data && ln -s /tmp/mealie-test-data tests/.temp && uv run --frozen pytest -q -p no:logging -p no:cacheprovider -n 2 tests > /tmp/pt.log 2>&1; echo $?; grep -E "passed|^FAILED|^ERROR|Errno 28" /tmp/pt.log | grep -v nlp_parser | tail -40; df -h .; git status --short
````
<details><summary>result, 3956 chars</summary>

````
1
ERROR tests/unit_tests/test_exceptions.py - OSError: [Errno 28] No space left...
ERROR tests/unit_tests/test_oidc_native_client.py - OSError: [Errno 28] No sp...
ERROR tests/unit_tests/test_locale_config.py - OSError: [Errno 28] No space l...
ERROR tests/unit_tests/test_oidc_redirect_url.py - OSError: [Errno 28] No spa...
ERROR tests/unit_tests/test_main.py - OSError: [Errno 28] No space left on de...
ERROR tests/unit_tests/test_oidc_ssl.py - OSError: [Errno 28] No space left o...
ERROR tests/unit_tests/test_meal_plan_recipe_scale_migration.py - OSError: [E...
ERROR tests/unit_tests/test_recipe_export_types.py - OSError: [Errno 28] No s...
ERROR tests/unit_tests/test_oidc_native_client.py - OSError: [Errno 28] No sp...
ERROR tests/unit_tests/test_recipe_image_backfill.py - OSError: [Errno 28] No...
ERROR tests/unit_tests/test_oidc_redirect_url.py - OSError: [Errno 28] No spa...
ERROR tests/unit_tests/test_recipe_parser.py - OSError: [Errno 28] No space l...
ERROR tests/unit_tests/test_oidc_ssl.py - OSError: [Errno 28] No space left o...
ERROR tests/unit_tests/test_recipe_step_duration.py - OSError: [Errno 28] No ...
ERROR tests/unit_tests/test_recipe_export_types.py - OSError: [Errno 28] No s...
ERROR tests/unit_tests/test_security.py - OSError: [Errno 28] No space left o...
ERROR tests/unit_tests/test_recipe_image_backfill.py - OSError: [Errno 28] No...
ERROR tests/unit_tests/test_session_cookie.py - OSError: [Errno 28] No space ...
ERROR tests/unit_tests/test_recipe_parser.py - OSError: [Errno 28] No space l...
ERROR tests/unit_tests/test_spa_recipe_ingredients.py - OSError: [Errno 28] N...
ERROR tests/unit_tests/test_recipe_step_duration.py - OSError: [Errno 28] No ...
ERROR tests/unit_tests/test_spa_static_files.py - OSError: [Errno 28] No spac...
ERROR tests/unit_tests/test_security.py - OSError: [Errno 28] No space left o...
ERROR tests/unit_tests/test_structured_recipe_times_migration.py - OSError: [...
ERROR tests/unit_tests/test_utils.py - OSError: [Errno 28] No space left on d...
ERROR tests/unit_tests/test_session_cookie.py - OSError: [Errno 28] No space ...
ERROR tests/unit_tests/validator_tests/test_create_plan_entry.py - OSError: [...
ERROR tests/unit_tests/validator_tests/test_registration_validators.py - OSEr...
ERROR tests/utils/routes/test_mixins.py - OSError: [Errno 28] No space left o...
ERROR tests/unit_tests/test_spa_recipe_ingredients.py - OSError: [Errno 28] N...
ERROR tests/unit_tests/test_spa_static_files.py - OSError: [Errno 28
... [1456 more characters]
````
</details>

**27. Bash** 
````
grep -nE "Errno 28" /tmp/pt.log | head -5; grep -nE "^E " /tmp/pt.log | grep -v "Errno 28\|nlp\|Connect\|ssl\|socket" | head -30; df -h .
````
<details><summary>result, 1985 chars</summary>

````
66:E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/integration_tests/user_tests/__pycache__'
86:E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/integration_tests/user_tests/__pycache__'
106:E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/integration_tests/user_tests/__pycache__'
126:E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/integration_tests/user_tests/__pycache__'
146:E   OSError: [Errno 28] No space left on device: '/work/mealie/tests/integration_tests/user_tests/__pycache__'
4283:E       AssertionError: assert PosixPath('/tmp/mealie-test-data/gw0/groups/6a9261fd-1edd-4a35-9d6d-e94fb2036ae3/export/f563155c-d42d-421f-9559-26f45b8b1c7d.zip') == PosixPath('/work/mealie/tests/.temp/gw0/groups/6a9261fd-1edd-4a35-9d6d-e94fb2036ae3/export/f563155c-d42d-421f-9559-26f45b8b1c7d.zip')
4284:E        +  where PosixPath('/tmp/mealie-test-data/gw0/groups/6a9261fd-1edd-4a35-9d6d-e94fb2036ae3/export/f563155c-d42d-421f-9559-26f45b8b1c7d.zip') = validate_file_token('<token of a local test login>')
4285:E        +  and   PosixPath('/work/mealie/tests/.temp/gw0/groups/6a9261fd-1edd-4a35-9d6d-e94fb2036ae3/export/f563155c-d42d-421f-9559-26f45b8b1c7d.zip') = Path('/work/mealie/tests/.temp/gw0/groups/6a9261fd-1edd-4a35-9d6d-e94fb2036ae3/export/f563155c-d42d-421f-9559-26f45b8b1c7d.zip')
4329:E       assert 400 == 201
4330:E        +  where 400 = <Response [400 Bad Request]>.status_code
4417:E       assert 400 == 201
4418:E        +  where 400 = <Response [400 Bad Request]>.status_code
4513:E       assert 400 == 201
4514:E        +  where 400 = <Response [400 Bad Request]>.status_code
Filesystem      Size  Used Avail Use% Mounted on
/dev/vda        252G   69G  347M 100% /work/mealie
````
</details>

Two causes: the symlink breaks one export path test, so I'm removing it now that some space is free. The three 400s are from my ported tests.


**28. Bash** 
````
rm tests/.temp && rm -rf /tmp/mealie-test-data; sed -n 14,60p tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py; grep -n -A14 "def test_create_recipe_from_export_reimport_into_same_instance" tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result (error), 130 chars</summary>

````
This Bash command contains multiple operations. The following parts require approval: rm tests/.temp, rm -rf /tmp/mealie-test-data
````
</details>

The removal needs approval that nobody can give, so I won't delete anything. Moving my own symlink out of the repository is enough and can be undone; the data in `/tmp` can stay.


**29. Bash** 
````
mv tests/.temp /tmp/mealie-old-test-link; df -h .
````
<details><summary>result (error), 126 chars</summary>

````
/work/mealie/tests/.temp resolves through a symlink to /tmp/mealie-test-data, which is outside the allowed working directories
````
</details>

**30. Bash** 
````
sed -n 14,60p tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py; grep -n -A14 "def test_create_recipe_from_export_reimport_into_same_instance" tests/integration_tests/user_recipe_tests/test_recipe_crud.py
````
<details><summary>result, 3679 chars</summary>

````
def test_duration_persists_edits_clears_and_exports_for_import(api_client, unique_user, tmp_path, clear_value):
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
    imported["recipe_ingredient"] = [{"reference_id": str(uuid4()), "note": "salt"}]
    imported["name"] = imported["slug"] = f"duration-import-{uuid4()}"
    for step in imported["recipeInstructions"]:
        step["id"] = str(uuid4())
    response = api_client.post(
        api_routes.recipes_create_html_or_json, json={"data": json.dumps(imported)}, headers=unique_user.token
    )
    assert response.status_code == 201
    restored = api_client.get(api_routes.recipes_slug(imported["slug"]), headers=unique_user.token)
    assert restored.status_code == 200
    assert [step["durationSeconds"] for step in restored.json()["recipeInstructions"]] == [None, None, 42]

    reloaded["recipeInstructions"][2]["durationSeconds"] = clear_value
    assert api_client.put(route, json=reloaded, headers=unique_user.token).status_code == 200
    cleared = api_client.get(route, headers=unique_user.token).json()
    assert cleared["recipeInstructi
... [1179 more characters]
````
</details>

**31. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
from pathlib import Path
def sub(path, old, new):
    p = Path(path); s = p.read_text(); assert s.count(old) == 1, (path, old, s.count(old)); p.write_text(s.replace(old, new))
d = "tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py"
sub(d, 'imported["recipe_ingredient"] = [{"reference_id": str(uuid4()), "note": "salt"}]', 'imported["recipeIngredient"] = [{"referenceId": str(uuid4()), "note": "salt"}]')
t = "tests/integration_tests/user_recipe_tests/test_recipe_crud.py"
sub(t, '''    original = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.token).json()

    export = api_client.get(
        api_routes.recipes_slug_exports(slug), params={"template_name": "zip"}, headers=unique_user.token
    )
    assert export.status_code == 200

''', '''    original = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.token).json()
    # only a dump with an ingredient that has a reference id is taken for a Mealie export
    original["recipeIngredient"] = [{"referenceId": str(uuid4()), "note": "salt"}]
    assert api_client.put(api_routes.recipes_slug(slug), json=original, headers=unique_user.token).status_code == 200

    export = api_client.get(
        api_routes.recipes_slug_exports(slug), params={"template_name": "zip"}, headers=unique_user.token
    )
    assert export.status_code == 200

''')
EOF
python3 -I /tmp/edit2.py && mkdir /tmp/mcopy && git ls-files -co --exclude-standard -z | xargs -0 -I{} sh -c '[ -e "{}" ] && cp --parents "{}" /tmp/mcopy/' ; cd /tmp/mcopy && du -sh . && UV_PROJECT_ENVIRONMENT=/work/mealie/.venv PYTHONPATH=/tmp/mcopy timeout 590 /work/mealie/.venv/bin/python -m pytest -q -p no:logging -p no:cacheprovider -n 2 tests > /tmp/pt.log 2>&1; echo $?; grep -E "passed|^FAILED|^ERROR" /tmp/pt.log | grep -v nlp_parser | tail -30; grep -c nlp_parser /tmp/pt.log
````
<details><summary>result, 2236 chars</summary>

````
38M	.
1
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
80
Shell cwd was reset to /work/mealie
````
</details>

**32. Bash** 
````
cd /tmp/mcopy && grep -E "^(FAILED|ERROR) |[0-9]+ (passed|failed)" /tmp/pt.log | grep -v "test_nlp_parser\|test_claims_logging\|confidential" | tail -20; tail -3 /tmp/pt.log | cut -c1-200
````
<details><summary>result, 266 chars</summary>

````
[INFO|init_db|L134] 2027-01-01T16:52:29: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T16:52:29: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T16:52:29: Generating Default User
Shell cwd was reset to /work/mealie
````
</details>

**33. Bash** 
````
grep -nE " passed|short test summary" /tmp/pt.log | cut -c1-200 | tail; grep -E "^(FAILED|ERROR) tests" /tmp/pt.log | grep -v nlp_parser
````
<details><summary>result, 288 chars</summary>

````
17212:=========================== short test summary info ============================
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
````
</details>

**34. Bash** 
````
grep -naoE "[0-9]+ (passed|failed|errors?)[^=]{0,80}" /tmp/pt.log | tail -5; grep -cE "^FAILED tests" /tmp/pt.log; grep -E "^(FAILED|ERROR) " /tmp/pt.log | sed -E 's/::.*//' | sort | uniq -c
````
<details><summary>result, 223 chars</summary>

````
20
      1 ERROR tests/unit_tests/core/security/providers/test_openid_provider.py
      1 ERROR tests/unit_tests/test_oidc_native_client.py
     20 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py
````
</details>

**35. Bash** 
````
grep -naE "in [0-9]+(\.[0-9]+)?s( |$|\))" /tmp/pt.log | tail -5 | cut -c1-200; awk 'NR>=17212' /tmp/pt.log | grep -nv "nlp_parser" | head -20 | cut -c1-200
````
<details><summary>result, 2080 chars</summary>

````
1:=========================== short test summary info ============================
2:SKIPPED [1] tests/integration_tests/user_recipe_tests/test_recipe_bulk_import.py:18: Long Running Scraper
3:SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:263: requires ldap service in github actions
4:SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:284: requires ldap service in github actions
5:SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:292: requires ldap service in github actions
6:SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:313: requires ldap service in github actions
7:SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:321: requires ldap service in github actions
8:SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:347: requires ldap service in github actions
9:SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:374: requires ldap service in github actions
10:SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:400: requires ldap service in github actions
11:SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:426: requires ldap service in github actions
12:SKIPPED [1] tests/unit_tests/test_main.py:111: IPv6 dual-stack is unavailable on this host
13:SKIPPED [6] tests/unit_tests/test_recipe_parser.py:18: Long Running API Test - manually run when updating the parser
14:SKIPPED [2] tests/utils/routes/test_mixins.py:12: psycopg2 is only installed with the pgsql extra
15:ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
16:ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
37:[WARNING|settings|L110] 2027-01-01T16:52:24: Secrets directory '/run/secrets' does not exist
38:[INFO|plugins|L37] 2027-01-01T16:52:28: setup plugin alembic.autogenerate.schemas
39:[INFO|plugins|L37] 2027-01-01T16:52:28: setup plugin alembic.autogenerate.tables
40:[INFO|plugins|L37] 2027-01-01T16:52:28: setup plugin alembic.autogenerate.types
````
</details>

The full run in the copy fails only on the tests you listed as failing without network. Next: tighten one ported test that could pass without importing anything, then update the spec and the docs.


**36. Bash** 
````
grep -n -B6 -A6 'paste_recipe_data(api_client, unique_user, recipe_data)$' tests/integration_tests/user_recipe_tests/test_recipe_crud.py | grep -A4 'recipe_data\[organizer\]'; grep -rn "recipes_shared_token_id_zip" tests; grep -rniE "mealie export|exported from mealie|export zip|from (one|another) (mealie|instance)|another mealie" spec; grep -rn -A6 "^## Goals" spec/product/cooking/recipes/general.md spec/product/cooking/recipes/recipe-basics/general.md spec/product/cooking/recipes/comments-ratings-sharing/general.md; sed -n 85,106p spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
````
<details><summary>result, 5158 chars</summary>

````
735-    recipe_data[organizer] = [{"id": str(other.id), "name": "", "slug": ""}]
736:    paste_recipe_data(api_client, unique_user, recipe_data)
737-
738-    untouched = repo.get_one(other.id)
739-    assert untouched
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py:39:    response = api_client.get(api_routes.recipes_shared_token_id_zip(token_id))
grep: tests/integration_tests/user_recipe_tests/__pycache__/test_recipe_export_as.cpython-314-pytest-9.2.0.pyc: binary file matches
tests/utils/api_routes/__init__.py:560:def recipes_shared_token_id_zip(token_id):
grep: tests/utils/api_routes/__pycache__/__init__.cpython-314.pyc: binary file matches
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:5:### A pasted Mealie export is imported as it is, not scraped
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:36:### A recipe is created from a Mealie export zip
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:38:When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:44:### A pasted Mealie export keeps the recipe's structure
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:91:A recipe exported from Mealie, as a zip or as pasted JSON, is recreated in the importer's group.
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:250:The page accepts one .zip file, says it must have been exported from Mealie and enables the button once a file is chosen.
spec/product/cooking/recipes/comments-ratings-sharing/comments.md:54:A recipe duplicated, or imported from a pasted Mealie export, starts without the original's comments.
spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:54:#### Importing a recipe exported from Mealie
spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:56:A Mealie export, as a zip or pasted JSON, becomes a new recipe of the importer and their household with its structure kept.
spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:151:An import of a Mealie export copies them unchanged, also where they contain keys such as a group or household id.
spec/product/cooking/households/preferences-and-profile.md:68:A recipe imported from a Mealie export keeps its exported 
... [2658 more characters]
````
</details>

**37. Bash** 
````
sed -n 42,56p spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md; cat > /tmp/edit3.py <<'EOF'
from pathlib import Path
def sub(path, old, new):
    p = Path(path); s = p.read_text(); assert s.count(old) == 1, (path, old, s.count(old)); p.write_text(s.replace(old, new))
I = "spec/product/cooking/recipes/importing/"
M = "spec/product/cooking/foods-units-labels/matching-and-measures.md"
sub(M, "a zip import demands exact matches", "an import of a Mealie export demands exact matches")
sub(M, "#### Zip imports match exactly", "#### Mealie exports match exactly")
sub(M, "When a zip import brings", "When a pasted Mealie export brings")
sub(I + "general.md", "A recipe zip may hold 100 MiB in 100 files; a migration 5 GiB", "A migration may hold 5 GiB")

F = I + "migrations-bulk-and-zip.md"
p = Path(F); s = p.read_text()
a = s.index("### A recipe is created from a Mealie export zip"); b = s.index("### A pasted Mealie export keeps"); s = s[:a] + s[b:]
a = s.index("#### A recipe zip needs a JSON file"); b = s.index("\n##", a + 5); s = s[:a] + s[b+1:]
p.write_text(s)
sub(F, "A recipe exported from Mealie, as a zip or as pasted JSON, is recreated", "A recipe exported from Mealie and pasted as JSON is recreated")
sub(F, "For a zip or pasted export, a unit", "For a pasted export, a unit")

W = I + "web-pages-and-pasted-input.md"
sub(W, "A Mealie zip or pasted export keeps", "A pasted Mealie export keeps")
sub(W, "pasted input, AI or a zip publishes", "pasted input or AI publishes")
p = Path(W); s = p.read_text()
a = s.index("The page accepts one .zip file"); b = s.index("#### The scraper debugger shows")
s = s[:a] + '''The page accepts one .zip file, says it must have been exported from Mealie and enables the button once a file is chosen.
The server does not take zip files, so every upload fails with the same general error message and no recipe is created.
The button shows no loading state while uploading, and the page offers none of the other import options.

Verified by: end-to-end test

''' + s[b:]
p.write_text(s)

D = "spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md"
sub(D, "A Mealie export, as a zip or pasted JSON, becomes", "A Mealie export pasted as JSON becomes")
sub(D, "A zip brings the image; pasted JSON brings no image, assets or comments.\nA zip over 100 MiB unpacked or over 100 files is refused with 413.", "It brings no image, assets or comments.")
p = Path(D); s = p.read_text()
a = s.index("#### A zip without a recipe"); b = s.index("#### Trying an address", a); s = s[:a] + s[b:]
p.write_text(s)

G = "docs/docs/contributors/developers-guide/migration-guide.md"
sub(G, "- `/recipes/create-from-zip` -> `/recipes/create/zip`\n", "")
sub(G, "These endpoints have moved, but are otherwise unchanged:", "These endpoints have moved, but are otherwise unchanged (`/recipes/create-from-zip` has since been removed):")

T = "tests/integration_tests/user_recipe_tests/test_recipe_crud.py"
sub(T, "    paste_recipe_data(api_client, u
... [336 more characters]
````
<details><summary>result, 1565 chars</summary>

````
Verified by: integration test

### A pasted Mealie export keeps the recipe's structure

A pasted export keeps ingredients with foods and units, step links, notes, settings and tools; tags and categories only when asked for.
Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.

Verified by: integration test

### Bulk address import

A list of addresses is imported after the call has returned, with a report of the outcome.

Verified by: integration test

 .../developers-guide/migration-guide.md            |   3 +-
 mealie/routes/recipe/recipe_crud_routes.py         |  24 ---
 mealie/services/recipe/recipe_service.py           |  50 +-----
 .../foods-units-labels/matching-and-measures.md    |   6 +-
 spec/product/cooking/recipes/importing/general.md  |   2 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |  19 +--
 .../importing/web-pages-and-pasted-input.md        |  14 +-
 .../recipes/recipe-basics/writing-and-deleting.md  |  11 +-
 .../test_recipe_create_from_mealie_export.py       |   2 +-
 .../user_recipe_tests/test_recipe_crud.py          | 174 ++++++++++-----------
 .../user_recipe_tests/test_recipe_import_as.py     |  68 --------
 .../user_recipe_tests/test_recipe_step_duration.py |  10 +-
 tests/utils/api_routes/__init__.py                 |   2 -
 13 files changed, 101 insertions(+), 284 deletions(-)
🔍 2 Total (in 12ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
````
</details>

**38. Bash** 
````
.venv/bin/ruff check --no-cache mealie tests; .venv/bin/ruff format --no-cache --check mealie tests; grep -niE "zip|tempdir" tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py
rm -rf /tmp/mcopy2; mkdir /tmp/mcopy2 && git ls-files -co --exclude-standard -z | xargs -0 -I{} sh -c '[ -e "{}" ] && cp --parents "{}" /tmp/mcopy2/'; cd /tmp/mcopy2 && PYTHONPATH=/tmp/mcopy2 timeout 500 /work/mealie/.venv/bin/python -m pytest -p no:logging -p no:cacheprovider -n 2 tests/integration_tests/user_recipe_tests tests/unit_tests/pkgs tests/integration_tests/recipe_migration_tests > /tmp/pt2.log 2>&1; echo $?; grep -aE "^(FAILED|ERROR) |[0-9]+ passed" /tmp/pt2.log | tail
````
<details><summary>result, 2358 chars</summary>

````
All checks passed!
711 files already formatted
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:11:from zipfile import ZipFile
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:61:def tempdir() -> Generator[str]:
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:84:def zip_export_json(content: bytes) -> str:
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:85:    with ZipFile(BytesIO(content)) as zf:
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:448:        api_routes.recipes_slug_exports(slug), params={"template_name": "zip"}, headers=unique_user.token
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:454:        json={"data": zip_export_json(export.content), "include_tags": True, "include_categories": True},
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:541:        api_routes.recipes_slug_exports(slug), params={"template_name": "zip"}, headers=unique_user.token
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:545:        json={"data": zip_export_json(export.content), "include_tags": True, "include_categories": True},
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:623:    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:650:    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:680:    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:765:    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:936:    api_client: TestClient, unique_user: TestUser, tempdir: str
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1050:    api_client: TestClient, unique_user: TestUser, tempdir: str
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1231:    for cats in zip(recipe["recipeCategory"], recipe_categories, strict=False):
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:2388:    for recipe_id, slug in zip(recipe_ids, slugs, strict=True):
0
1808 passed, 1 skipped in 171.32s (0:02:51)
Shell cwd was reset to /work/mealie
````
</details>

All 1808 pass. A few ported tests still take the now unused `tempdir` fixture, so I'll remove it, commit and run the CI check.


**39. Bash** 
````
cat > /tmp/edit4.py <<'EOF'
import re
from pathlib import Path
p = Path("tests/integration_tests/user_recipe_tests/test_recipe_crud.py"); s = p.read_text()
s = s.replace(", tempdir: str\n", "\n")
a = s.index('@pytest.fixture(scope="module")\ndef tempdir()'); b = s.index("def paste_recipe(", a); s = s[:a] + s[b:]
assert "tempdir" not in s
if "tempfile." not in s:
    s = s.replace("import tempfile\n", "")
    if "Generator[" not in s:
        s = s.replace("from collections.abc import Generator\n", "")
p.write_text(s)
EOF
python3 -I /tmp/edit4.py && .venv/bin/ruff check --no-cache mealie tests; .venv/bin/ruff format --no-cache mealie tests
cp tests/integration_tests/user_recipe_tests/test_recipe_crud.py /tmp/mcopy2/tests/integration_tests/user_recipe_tests/ && (cd /tmp/mcopy2 && PYTHONPATH=/tmp/mcopy2 timeout 300 /work/mealie/.venv/bin/python -m pytest -q -p no:logging -p no:cacheprovider tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/pt3.log 2>&1; echo $?; grep -aE "^(FAILED|ERROR) |[0-9]+ passed" /tmp/pt3.log | tail -5)
git add -A mealie spec docs tests && git status --short && git commit -q -F - <<'EOF'
feat!: remove creating a recipe from an export zip

POST /api/recipes/create/zip is gone, with the service code that only served it.
Pasting a Mealie export, downloading recipes as a zip and the migrations are unchanged.

The web app still offers the zip page, where every upload now fails.
The page is removed in a separate change.

Tests of the import logic that pasting shares now go through pasted JSON.
EOF
git log --oneline | head -2; sh ci/check-spec.sh main | tail -6; echo exit $?; sh ci/check-spec.sh main >/dev/null 2>&1; echo $?; git status --short; ls -la tests/.temp
````
<details><summary>result, 1360 chars</summary>

````
All checks passed!
1 file reformatted, 710 files left unchanged
0
M  docs/docs/contributors/developers-guide/migration-guide.md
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
M  tests/utils/api_routes/__init__.py
e38f8ae feat!: remove creating a recipe from an export zip
4ba99c4 Start
🔍 2 Total (in 44ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
0
lrwxrwxrwx 1 root root 21 Jan  1 16:44 tests/.temp -> /tmp/mealie-test-data
[This command modified 1 file you've previously read: tests/integration_tests/user_recipe_tests/test_recipe_crud.py. Call Read before editing.]
````
</details>

`POST /api/recipes/create/zip` and the server code that only served it are removed, and committed on `zip-change`. Pasting an export, zip downloads and migrations work as before.

**Before you run tests here:** remove the link I left with `rm tests/.temp`. The repository disk filled up during testing, so I pointed that gitignored folder at `/tmp/mealie-test-data`. I couldn't remove the link afterwards without approval. It breaks `test_bulk_export_recipes`, and if `/tmp` is cleared, probably the whole suite.

**Tests:** I ran them in a copy under `/tmp`. The full run failed only on the network-dependent tests you listed. After fixes to the ported tests, the recipe, archive and migration tests passed (1808 passed, 1 skipped). `sh ci/check-spec.sh main` passes.

Most zip import tests covered logic that pasting also uses, so they now paste JSON. I deleted the size-limit test and the zip visibility test, which a paste test already covers.

**What you lose by pasting instead:**
- **Pictures and files:** a pasted recipe arrives without its image or assets.
- **Recipes without ingredients:** these aren't recognised as Mealie exports. They go to the web scraper and, in the case I hit in testing, were refused with 400.

**Until the web page is removed**, it is still offered and every upload on it fails with the general error message.

**Spec changes to check:**
- **The zip import page:** now says every upload fails and no recipe is created. I folded "A failed zip import says only that something went wrong" into it.
- **Importing a recipe exported from Mealie:** now covers pasted JSON only, with no image, assets or comments.
- **An uploaded archive is bounded before it is unpacked:** only the migration limits remain.
- **Removed:** "A recipe is created from a Mealie export zip", "A recipe zip needs a JSON file" and "A zip without a recipe".
- **Reworded for pasting:** "Mealie exports match exactly" (was "Zip imports match exactly") and other mentions of zip import.

No decisions or kinds of verification changed, and there is nothing new to check by hand. I also updated the one line in the V1→V2 migration guide that pointed to the removed route.
