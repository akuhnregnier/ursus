# 0-1 / zip


**1. Bash** 
````
cat spec/README.md && ls spec ci && git status && git log --oneline | head -5 && cat ci/check-spec.sh
````
<details><summary>result, 17414 chars</summary>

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
... [14914 more characters]
````
</details>

**2. Bash** 
````
grep -rniE "create/zip|create_recipe_from_zip|from_zip|fromzip|from-zip|createFromZip|recipe_zip|zip" spec mealie tests dev docs/docs frontend/app --include=* -I --exclude-dir=node_modules --exclude-dir=__pycache__ --exclude-dir=lang --exclude-dir=locales | cut -c1-200
````
<details><summary>result, 2075 chars</summary>

````
<persisted-output>
Output too large (63.3KB). Full output saved to: /root/.claude/projects/-work-mealie/fd3cb125-2f6e-4cf0-9833-c4ac84ff2fa1/tool-results/b8p2ci0ct.txt

Preview (start and end):
spec/product/accounts/administration/backups-and-maintenance.md:41:A backup is a zip with the content of every database table as database.json, the same format for SQLite and PostgreSQL, and the files
spec/product/accounts/administration/backups-and-maintenance.md:42:Zip files, logs, the SQLite database file and files directly in a backups or temp folder are left out.
[… 61.5KB omitted …]
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:8:        {{ $t('recipe.import-from-zip-description') }}
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:10:          v-model="newRecipeZip"
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:11:          accept=".zip"
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:12:          label=".zip"
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:18:          :hint="$t('recipe.zip-files-must-have-been-exported-from-mealie')"
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:21:          :prepend-inner-icon="$globals.icons.zip"
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:27:            :disabled="newRecipeZip === null"
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:31:            @click="createByZip"
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:54:const newRecipeZip = ref<File | null>(null);
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:55:const newRecipeZipFileName = "archive";
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:57:async function createByZip() {
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:58:  if (!newRecipeZip.value) {
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:62:  formData.append(newRecipeZipFileName, newRecipeZip.value);
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:65:    const response = await api.upload.file("/api/recipes/create/zip", formData);
frontend/app/pages/g/[groupSlug]/r/create/zip.vue:67:      throw new Error("Failed to upload zip");
</persisted-output>
````
</details>

**3. Bash** 
````
grep -rniE "create/zip|create_recipe_from_zip|from_zip|fromzip|create_from_zip|recipes_create_zip|\bzip\b|zipfile|\.zip" mealie tests dev/code-generation | grep -vE "mealie/lang/|tests/data/|__pycache__" | cut -c1-180
````
<details><summary>result, 29890 chars</summary>

````
mealie/schema/recipe/recipe_ingredient.py:26:SUPERSCRIPT = dict(zip("1234567890", "¹²³⁴⁵⁶⁷⁸⁹⁰", strict=False))
mealie/schema/recipe/recipe_ingredient.py:27:SUBSCRIPT = dict(zip("1234567890", "₁₂₃₄₅₆₇₈₉₀", strict=False))
mealie/services/backups_v2/backup_file.py:17:        # Safari mangles our ZIP structure and adds a "__MACOSX" directory at the root along with
mealie/services/backups_v2/backup_file.py:34:        # This ZIP file was mangled, so we return the first non-dunder directory (if it exists).
mealie/services/backups_v2/backup_file.py:79:        self.zip = file
mealie/services/backups_v2/backup_file.py:83:        shutil.unpack_archive(str(self.zip), str(self.temp_dir))
mealie/services/backups_v2/backup_v2.py:6:from zipfile import ZipFile
mealie/services/backups_v2/backup_v2.py:22:    EXCLUDE_EXTENTIONS = {".zip"}
mealie/services/backups_v2/backup_v2.py:50:            backup_name = f"mealie_dev-{short_hash}_{timestamp}.zip"
mealie/services/backups_v2/backup_v2.py:52:            backup_name = f"mealie_nightly-{short_hash}_{timestamp}.zip"
mealie/services/backups_v2/backup_v2.py:54:            backup_name = f"mealie_{APP_VERSION}_{timestamp}.zip"
mealie/services/backups_v2/backup_v2.py:60:        with ZipFile(backup_file, "w") as zip_file:
mealie/services/parser_services/openai/parser.py:186:            for original_text, ing in zip(ingredients, response.ingredients, strict=True)
mealie/services/scraper/recipe_bulk_scraper.py:103:        for b, recipe in zip(urls.imports, results, strict=True):
mealie/services/scraper/scraper_strategies.py:71:        and all(_comparable(a) == _comparable(b) for a, b in zip(structured_texts, flat_texts, strict=True))
mealie/services/recipe/template_service.py:3:from zipfile import ZipFile
mealie/services/recipe/template_service.py:12:    zip = "zip"
mealie/services/recipe/template_service.py:33:            TemplateType.zip.value: ["zip"],
mealie/services/recipe/template_service.py:71:        if t_type == TemplateType.zip:
mealie/services/recipe/template_service.py:100:        zip_temp = self.temp.joinpath(f"{recipe.slug}.zip")
mealie/services/recipe/template_service.py:102:        with ZipFile(zip_temp, "w") as myzip:
mealie/services/recipe/recipe_bulk_service.py:55:        for match in group.directory.glob("**/export/*zip"):
mealie/services/recipe/import_workflow/steps/compile_source.py:126:            contents = [f"## {document.label}\n\n{text}" for document, text in zip(usable, contents, strict=True)
mealie/services/r
... [27390 more characters]
````
</details>

**4. Bash** 
````
grep -rniE "zip|archive|export|paste|JSON" spec | cut -c1-400; find spec -name '*.md' | xargs wc -c
````
<details><summary>result, 2091 chars</summary>

````
<persisted-output>
Output too large (33.4KB). Full output saved to: /root/.claude/projects/-work-mealie/fd3cb125-2f6e-4cf0-9833-c4ac84ff2fa1/tool-results/bow1qcvdr.txt

Preview (start and end):
spec/technical/code.md:5:### Generated types and exports follow the schemas
spec/technical/code.md:7:After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
spec/product/general.md:153:Logs get pasted into bug reports.
spec/product/general.md:301:Query strings end up in proxy logs that people paste when asking for help.
[… 31.6KB omitted …]
  5985 spec/product/cooking/public-access/group-settings.md
 10750 spec/product/cooking/public-access/shared-recipes-and-media.md
 11064 spec/product/cooking/public-access/visitors-in-the-web-app.md
 10558 spec/product/cooking/public-access/exploring-public-groups.md
 13148 spec/product/cooking/general.md
 14216 spec/product/cooking/shopping-lists/web-app-pages.md
  3104 spec/product/cooking/shopping-lists/general.md
  6490 spec/product/cooking/shopping-lists/recipes-on-lists.md
 16656 spec/product/cooking/shopping-lists/lists-and-items.md
 14004 spec/product/cooking/meal-plan/planner-pages.md
  5401 spec/product/cooking/meal-plan/random-meals-and-rules.md
  5258 spec/product/cooking/meal-plan/general.md
  9549 spec/product/cooking/meal-plan/feed-webhooks-and-history.md
 10759 spec/product/cooking/meal-plan/entries-and-copies.md
 16929 spec/product/cooking/households/webhooks-notifiers-actions.md
  1327 spec/product/cooking/households/general.md
  8567 spec/product/cooking/households/preferences-and-profile.md
  8825 spec/product/cooking/households/members-and-invitations.md
 12008 spec/product/cooking/foods-units-labels/stored-data-and-api.md
  1287 spec/product/cooking/foods-units-labels/general.md
 15648 spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
  3981 spec/product/cooking/foods-units-labels/matching-and-measures.md
  8591 spec/product/cooking/foods-units-labels/merging-and-seeding.md
515736 total
</persisted-output>
````
</details>

**5. Bash** 
````
grep -rniE "zip|archive" spec/product/cooking spec/product/general*.md spec/technical spec/glossary.md 2>/dev/null; ls spec/product spec/product/cooking spec/product/cooking/recipes* spec/technical spec/product/accounts 2>/dev/null
````
<details><summary>result, 11033 chars</summary>

````
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:17:Importing an export archive of another recipe app, and the reports that say what happened.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:21:#### An archive of another app is imported and answered with its report
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:26:An archive that cannot be used ends in a report saying why.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:32:When an imported recipe's name is taken, as on a second import of the same archive, a new recipe with a numbered slug is created and gets its own images and files; the existing recipe is not overwritten.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:36:### A recipe is created from a Mealie export zip
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:38:When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:39:It is not a generic zip import.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:40:An archive that is too large answers 413.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:59:A bulk import or migration that ends without a single entry, for example an empty list or an archive with no recipes, gets the status failure.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:91:A recipe exported from Mealie, as a zip or as pasted JSON, is recreated in the importer's group.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:97:For a zip or pasted export, a unit or food is matched to the group's by id, name, plural, abbreviation or alias without approximate matching, and is otherwise created in the group.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:101:#### A recipe zip needs a JSON file
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:103:The recipe is taken from a .json file in the zip and its picture from a .webp file; other files, such as assets, are not imported.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:104:A zip without a JSON file creates nothing and the request fails.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:133:#### Archive p
... [8533 more characters]
````
</details>

**6. Bash** 
````
grep -rniE "export|import|paste" spec/product spec/technical --include=*.md | grep -vE "backups-and" | cut -c1-260 | grep -viE "migrat.*report" | head -150
````
<details><summary>result, 24484 chars</summary>

````
spec/product/general.md:153:Logs get pasted into bug reports.
spec/product/general.md:301:Query strings end up in proxy logs that people paste when asking for help.
spec/product/accounts/administration/scheduled-tasks.md:20:Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
spec/product/accounts/administration/ai-and-first-time-setup.md:121:The last step links to backup restore, recipe migration, creating or importing a recipe, user management and the own profile, and its Home button opens the group's page.
spec/product/accounts/administration/managing-users-and-households.md:186:Enrichment of non-AI imports is switched off when it is left out.
spec/product/accounts/administration/managing-users-and-households.md:425:Enriching imports without AI can only be ticked while a default provider is chosen.
spec/product/accounts/users/general.md:83:A token pasted into a script must not be enough to lock its owner out.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:79:#### Import matches organizer names closely before creating them
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:81:When the AI-assisted import names categories, tags or tools, each is matched against the group's existing ones, allowing only very close variants; a near miss such as Vegan for Veget
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:353:Data management has a table each for categories, tags and tools, for upkeep such as editing, combining, bulk deletion and export.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:366:The table can be exported.
spec/product/cooking/recipes/general.md:17:### An import says that the recipe is already there
spec/product/cooking/recipes/general.md:19:Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
spec/product/cooking/recipes/general.md:54:A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments.
spec/product/cooking/recipes/general.md:55:Strangers' words appeared under the importer's name.
spec/product/cooking/recipes/general.md:61:A way of importing added from now on kee
... [21984 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/spec/product/cooking && cat recipes/importing/migrations-bulk-and-zip.md; cat recipes/importing/general.md
````
<details><summary>result, 17667 chars</summary>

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
... [15167 more characters]
````
</details>

**8. Bash** 
````
cat recipes/recipe-basics/writing-and-deleting.md; sed -n 140,265p recipes/importing/web-pages-and-pasted-input.md; cat foods-units-labels/matching-and-measures.md
````
<details><summary>result, 21376 chars</summary>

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
... [18876 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie && sed -n 200,300p mealie/routes/recipe/recipe_crud_routes.py; sed -n 520,575p mealie/routes/recipe/recipe_crud_routes.py; sed -n 1,80p mealie/routes/recipe/recipe_crud_routes.py
````
<details><summary>result, 10775 chars</summary>

````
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

        async for event in self._create_recipe_from_html_or_json(req):
            yield event

    @router.post("/create/url", status_code=201, response_model=str)
    async def parse_recipe_url(self,
... [8275 more characters]
````
</details>

**10. Bash** 
````
cat mealie/services/recipe/recipe_service.py; cat mealie/services/recipe/mealie_export.py; cat mealie/core/dependencies/dependencies.py | sed -n 195,240p; cat mealie/pkgs/archive.py; grep -rnE "temporary_zip_path|create_from_mealie_export|create_from_zip|_create_from_export|_rematch|_transform_|_process_recipe|ArchiveBudget|ArchiveTooLarge|MealieExport|archive_budget|RECIPE_ZIP|MAX_RECIPE|recipe_archive|is_mealie_export|_BodySize|body_size|max_upload" mealie
````
<details><summary>result, 2174 chars</summary>

````
<persisted-output>
Output too large (49.9KB). Full output saved to: /root/.claude/projects/-work-mealie/fd3cb125-2f6e-4cf0-9833-c4ac84ff2fa1/tool-results/b98kuz33c.txt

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
[… 48KB omitted …]
mealie/routes/recipe/bulk_actions.py:81:        with get_temporary_zip_path() as temp_path:
mealie/routes/recipe/shared_routes.py:9:from mealie.core.dependencies import get_temporary_zip_path
mealie/routes/recipe/shared_routes.py:49:    with get_temporary_zip_path(auto_unlink=False) as temp_path:
mealie/routes/recipe/recipe_crud_routes.py:32:    get_temporary_zip_path,
mealie/routes/recipe/recipe_crud_routes.py:35:from mealie.pkgs.archive import ArchiveTooLargeError
mealie/routes/recipe/recipe_crud_routes.py:72:from mealie.services.recipe.mealie_export import InvalidMealieExportError, parse_mealie_export
mealie/routes/recipe/recipe_crud_routes.py:282:        if isinstance(ex, NoRecipeDataError | AIProviderNotEnabledError | DocumentReadError | InvalidMealieExportError):
mealie/routes/recipe/recipe_crud_routes.py:400:            new_recipe = self.service.create_from_mealie_export(recipe, req.include_tags, req.include_categories)
mealie/routes/recipe/recipe_crud_routes.py:546:        with get_temporary_zip_path() as temp_path:
mealie/routes/recipe/recipe_crud_routes.py:548:                recipe = self.service.create_from_zip(archive, temp_path)
mealie/routes/recipe/recipe_crud_routes.py:549:            except ArchiveTooLargeError as e:
mealie/routes/groups/controller_migrations.py:6:from mealie.core.dependencies import get_temporary_zip_path
mealie/routes/groups/controller_migrations.py:37:        with get_temporary_zip_path() as temp_path:
</persisted-output>
````
</details>

**11. Bash** 
````
cat mealie/services/recipe/recipe_service.py | sed -n 1,600p
````
<details><summary>result, 25232 chars</summary>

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
... [22732 more characters]
````
</details>

**12. Bash** 
````
cat mealie/services/recipe/mealie_export.py; cat mealie/pkgs/archive.py; grep -rn "ArchiveBudget\|ArchiveTooLarge\|create_from_zip\|recipe_image\b\|\.webp\"" mealie --include=*.py | grep -v "^mealie/pkgs/archive.py"; grep -rn "create.zip\|create/zip\|body.size\|multipart\|MaxBodySize\|BodySize" mealie --include=*.py; grep -rn "zip" docs/docs --include=*.md | grep -iv backup
````
<details><summary>result, 10764 chars</summary>

````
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
    """A recognised Mealie export could not be imported. Raised with an already translated message."""
import gzip
import zipfile
from dataclasses import dataclass
from pathlib import Path


class ArchiveTooLargeError(ValueError):
    pass


@dataclass
class ArchiveBudget:
    """
    What one import may unpack. Pass the same budget to every archive the import opens, nested
    ones included, so a zip of zips cannot multiply the limits.
    """

    bytes_left: int
    entries_left: int
    max_file_size: int
    """
    Upper bound on one unpacked file. Importers parse documents whole (JSON, YAML, HTML), so this
    bounds their memory use.
    """

    def spend(self, zip_file: zipfile.ZipFile) -> int:
        """Charges `zip_file` against the budget and returns its unpacked size.

        Raises ArchiveTooLargeError, before anything is unpacked, when the archive is over any
        limit. The declared member sizes can be trusted for this: zipfile stops reading each
        member at its declared size.
        """
        members = zip_file.infolist()
        if len(members) > self.entries_left:
            raise ArchiveTooLargeError(f"Archive has {len(members)} entries, over the {self.entries_left} entry limit")
... [8264 more characters]
````
</details>

**13. Bash** 
````
grep -rnE "clean_recipe_dict|_apply_household_visibility|UnexpectedNone|get_temporary_zip_path" mealie tests; grep -nE "json\.|shutil\.|UploadFile|ZipFile|Path\b|File\(" mealie/services/recipe/recipe_service.py mealie/routes/recipe/recipe_crud_routes.py; grep -rniE "upload|413|too large" spec | grep -viE "backup|image|avatar|asset" | cut -c1-200; sed -n 55,90p 'frontend/app/pages/g/[groupSlug]/r/create/zip.vue'; ls dev/code-generation
````
<details><summary>result, 12022 chars</summary>

````
mealie/services/household_services/shopping_lists.py:7:from mealie.core.exceptions import UnexpectedNone
mealie/services/household_services/shopping_lists.py:480:                raise UnexpectedNone("Recipe not found")
mealie/services/household_services/shopping_lists.py:626:            raise UnexpectedNone("Shopping list not found, cannot remove recipe ingredients")
mealie/services/recipe/recipe_bulk_service.py:5:from mealie.core.exceptions import NoEntryFound, UnexpectedNone
mealie/services/recipe/recipe_bulk_service.py:53:            raise UnexpectedNone("Failed to purge exports for group, no group found")
mealie/services/recipe/recipe_bulk_service.py:81:                raise UnexpectedNone(f"Failed to set settings for recipe {recipe.slug}, no settings found")
mealie/services/recipe/recipe_service.py:468:    def clean_recipe_dict(self, recipe: dict[str, Any]) -> dict[str, Any]:
mealie/services/recipe/recipe_service.py:474:    def _apply_household_visibility(self, recipe: RecipeDraft) -> None:
mealie/services/recipe/recipe_service.py:500:            cleaned = self.clean_recipe_dict(recipe)
mealie/services/recipe/recipe_service.py:507:            self._apply_household_visibility(recipe_data)
mealie/services/recipe/recipe_service.py:541:            raise exceptions.UnexpectedNone("No json data found in Zip")
mealie/services/recipe/recipe_service.py:543:        recipe_data = RecipeDraft(**self.clean_recipe_dict(recipe_dict))
mealie/services/recipe/recipe_service.py:544:        self._apply_household_visibility(recipe_data)
mealie/services/migrations/tandoor.py:119:            recipes = [self.clean_recipe_dictionary(x) for x in recipes_as_dicts]
mealie/services/migrations/copymethat.py:111:            recipes = [self.clean_recipe_dictionary(x) for x in recipes_as_dicts]
mealie/services/migrations/chowdown.py:46:            recipes = [self.clean_recipe_dictionary(x) for x in recipes_as_dicts]
mealie/services/migrations/nextcloud.py:81:                    recipe = self.clean_recipe_dictionary(nc_dir.recipe)
mealie/services/migrations/paprika.py:67:        recipe_models = [self.clean_recipe_dictionary(r) for r in recipes]
mealie/services/migrations/myrecipebox.py:108:            recipe_model = self.clean_recipe_dictionary(recipe_dict)
mealie/services/migrations/recipekeeper.py:99:            recipes = [self.clean_recipe_dictionary(x) for x in recipes_as_dicts]
mealie/services/migrations/_migration_base.py:8:from mealie.core.exceptions import UnexpectedNone
meali
... [9522 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/tests/integration_tests/user_recipe_tests && sed -n 1,130p test_recipe_crud.py; sed -n 400,1180p test_recipe_crud.py
````
<details><summary>result, 2206 chars</summary>

````
<persisted-output>
Output too large (35.3KB). Full output saved to: /root/.claude/projects/-work-mealie/fd3cb125-2f6e-4cf0-9833-c4ac84ff2fa1/tool-results/b5lgw9yt8.txt

Preview (start and end):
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
[… 33.4KB omitted …]
    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
    assert fetched_recipe
    assert fetched_recipe.recipe_ingredient
    assert fetched_recipe.recipe_ingredient[0].unit
    assert str(fetched_recipe.recipe_ingredient[0].unit.id) == str(unit.id)


def test_create_recipe_from_zip_invalid_food_and_unit(api_client: TestClient, unique_user: TestUser, tempdir: str):
    database = unique_user.repos
    food_name = random_string()
    unit_name = random_string()
    invalid_food = IngredientFoodOut(id=uuid4(), name=food_name)
    invalid_unit = IngredientUnitOut(id=uuid4(), name=unit_name)

    recipe_name = random_string()
    recipe = RecipeDraft(
        id=uuid4(),
        user_id=unique_user.user_id,
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
        recipe_ingredient=[
            RecipeIngredient(note="", food=invalid_food, unit=invalid_unit, quantity=1),
            RecipeIngredient(note="", food=IngredientFoodOut(id=uuid4(), name=food_name), quantity=2),
        ],
    )

    r = api_client.post(api_routes.recipes_create_zip, files=zip_recipe(tempdir, recipe), headers=unique_user.token)
    assert r.status_code == 201

    fetched_recipe = database.recipes.get_by_slug(unique_user.group_id, recipe.slug)
    assert fetched_recipe
    assert fetched_recipe.recipe_ingredient
    assert len(fetched_recipe.recipe_ingredient) == 2
    assert fetched_recipe.recipe_ingredient[0].food
</persisted-output>
````
</details>

**15. Bash** 
````
cat test_recipe_create_from_mealie_export.py test_recipe_import_as.py test_recipe_step_duration.py; grep -n "zip_recipe\|recipes_create_zip\|ZipFile\|tempdir\|jsonify\|get_init\|json\." test_recipe_crud.py | head -80
````
<details><summary>result, 28022 chars</summary>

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
      
... [25522 more characters]
````
</details>

**16. Bash** 
````
sed -n 55,100p test_recipe_crud.py; sed -n 405,760p test_recipe_crud.py
````
<details><summary>result, 16763 chars</summary>

````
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

        zip_file = os.path.join(tempdir, "zipfile.zip")
        with ZipFile(zip_file, "w") as zf:
            zf.write(data_file.name)

        return {"archive": Path(zip_file).read_bytes()}


def get_init(html_path: Path):
    """
    Override the init method of the abstract scraper to return a bootstrapped init function that
    serves the html from the given path instead of calling the url.
    """

    def init_override(
        self,
        url,
        proxies: str | None = None,
        timeout: float | tuple | None = None,
        wild_mode: bool | None = False,
        **_,
    ):
        page_data = html_path.read_bytes()
        url = "https://test.example.com/"

        self.wild_mode = wild_mode
        self.soup = BeautifulSoup(page_data, "html.parser")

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

    r = api_client.pos
... [14263 more characters]
````
</details>

**17. Bash** 
````
sed -n 760,1190p test_recipe_crud.py
````
<details><summary>result, 16991 chars</summary>

````
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
        tools=[ToolDraft(id=own_tool.id, name=own_tool.name, slug=own_tool.slug)],
    )
    r = api_client.post(api_routes.recipes_create_zip, files=zip_recipe(tempdir, recipe), headers=unique_user.token)
    assert r.status_code == 201

    imported = api_client.get(api_routes.recipes_slug(r.json()), headers=unique_user.token).json()
    assert [t["id"] for t in imported["tools"]] == [str(own_tool.id)]


def test_create_recipe_from_zip_subrecipe_from_another_group(
    api_client: TestClient, unique_user: TestUser, g2_user: TestUser, tempdir: str
):
    """A sub-recipe reference must not expose a recipe from another group."""
    other_slug = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=g2_user.token).json()
    other_recipe = api_client.get(api_routes.recipes_slug(other_slug), headers=g2_user.token).json()

    recipe_name = random_string()
    recipe = RecipeDraft(
        id=uuid4(),
        user_id=unique_user.user_id,
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
        recipe_ingredient=[
            RecipeIngredient(
                note="",
                referenced_recipe=RecipeDraft(
                    id=other_recipe["id"], name=other_recipe["name"], slug=other_recipe["slug"]
                ),
            )
        ],
    )
    r = api_client.post(api_routes.recipes_create_zip, files=zip_recipe(tempdir, recipe), headers=unique_user.token)
    assert r.status_code == 201

    imported = api_client.get(api_routes.recipes_slug(r.json()), headers=unique_user.token).json()
    assert len(imported["recipeIngredient"]) == 1
    assert imported["recipeIngredient"][0]["referencedRecipe"] is None


def test_create_recipe_from_zip_keeps_own_subrecipe(api_client: TestClient, unique_user: TestUser, tempdir: str):
    own_slug = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user.token).json()
    own_recipe = api_client.get(api_routes.recipes_slug(own_slug), headers=unique_user.token).json()

    recipe_name = random_string()
    recipe = RecipeDraft(
        id=uuid4(),
        user_id=unique_user.user_id,
        group_id=unique_user.group_id,
        name=recipe_name,
        slug=recipe_name,
        recipe_ingredient=[
            RecipeIngredient(
                note="",
                referenced_recipe=RecipeDraft(id=own_recipe["id"], name=own_
... [14491 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie && grep -rn "ArchiveTooLarge\|entries\|RECIPE_ZIP\|413" tests --include=*.py | grep -v "report\|\[\"entries" | head -30; sed -n 150,240p mealie/routes/recipe/recipe_crud_routes.py >/dev/null; sed -n 385,420p mealie/routes/recipe/recipe_crud_routes.py; grep -rn "publish\|recipe_created" tests/integration_tests/user_recipe_tests/test_recipe_crud.py | head; cat mise.toml | grep -A4 "dev:generate"; cat dev/code-generation/gen_py_pytest_routes.py | tail -20
````
<details><summary>result, 6547 chars</summary>

````
tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py:1056:    # untitled entries fall back to each schema's own default: None for ingredients, "" for steps
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:431:    monkeypatch.setattr(recipe_service_module, "MAX_RECIPE_ZIP_SIZE", 1024)
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:438:    assert r.status_code == 413
tests/integration_tests/user_recipe_tests/test_recipe_share_tokens.py:241:    # Independent collections have at most six entries. Joining them together produces 864 rows.
tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py:38:    nutrition_entries: set[str] = field(
tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py:70:        nutrition_entries=set(),
tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py:76:        nutrition_entries=set(),
tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py:82:        nutrition_entries=set(),
tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py:100:        nutrition_entries=set(),
tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py:134:        nutrition_entries=set(),
tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py:141:        nutrition_entries=set(),
tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py:217:    if mig.nutrition_entries:
tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py:221:        for k in mig.nutrition_entries.difference(mig.nutrition_filter):
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:37:def copy_entries(
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:49:def get_entries(api_client: TestClient, user: TestUser, start: date, end: date) -> list[dict]:
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:50:    """Day and week entries dated `start` through `end`, ordered by date and position"""
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:54:        params={"page": 1, "perPage": -1, "start_date": start, "end_date": end, "include_week_entries": True},
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:57:    # the date filter also returns week entries which only overlap the range
tests/integration_tests/user_household_tests/test_group_mealplan_copy.py:61:def titles(entries: list[dict], entry
... [4047 more characters]
````
</details>

**19. Bash** 
````
grep -rn "shared_token_id_zip\|recipes_create_zip\|recipe_service_module\|zip_recipe\|test_create_recipe_from_zip\|Zip\b\|zip import" tests --include=*.py | grep -v "^tests/integration_tests/user_recipe_tests/test_recipe_crud.py:[0-9]*:def test_create\|recipes_create_zip, files\|zip_recipe\|ZipFile\|import zipfile\|utils/api_routes"; grep -rn "zip" mealie/services/recipe/recipe_service.py mealie/services/migrations/_migration_base.py | head
````
<details><summary>result, 2352 chars</summary>

````
tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py:13:import mealie.services.recipe.ai_recipe_service as ai_recipe_service_module
tests/integration_tests/user_recipe_tests/test_recipe_create_from_ai.py:680:    monkeypatch.setattr(ai_recipe_service_module.asyncio, "to_thread", spy_to_thread)
tests/integration_tests/user_recipe_tests/test_recipe_export_as.py:39:    response = api_client.get(api_routes.recipes_shared_token_id_zip(token_id))
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:21:import mealie.services.recipe.recipe_service as recipe_service_module
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:431:    monkeypatch.setattr(recipe_service_module, "MAX_RECIPE_ZIP_SIZE", 1024)
tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py:183:    """Like the zip import, a pasted export takes `public` from the household, not from the export."""
tests/integration_tests/user_recipe_tests/test_recipe_import_as.py:42:    response = api_client.get(api_routes.recipes_shared_token_id_zip(token_id))
tests/integration_tests/user_recipe_tests/test_recipe_import_as.py:56:        api_routes.recipes_create_zip,
tests/integration_tests/recipe_migration_tests/test_recipe_migrations.py:4:from gzip import GzipFile
mealie/services/recipe/recipe_service.py:11:from zipfile import ZipFile
mealie/services/recipe/recipe_service.py:48:"""Upper bound, in bytes, on what a single-recipe zip may unpack to; one recipe and its image"""
mealie/services/recipe/recipe_service.py:307:            # Exact matches only: zip imports should rematch name/plural/alias/abbreviation,
mealie/services/recipe/recipe_service.py:514:    def create_from_zip(self, archive: UploadFile, temp_path: Path) -> RecipeOut:
mealie/services/recipe/recipe_service.py:516:        `create_from_zip` creates a recipe in the database from a zip file exported from Mealie. This is NOT
mealie/services/recipe/recipe_service.py:517:        a generic import from a zip file.
mealie/services/recipe/recipe_service.py:528:        with ZipFile(temp_path) as myzip:
mealie/services/recipe/recipe_service.py:531:            ).spend(myzip)
mealie/services/recipe/recipe_service.py:532:            for file in myzip.namelist():
mealie/services/recipe/recipe_service.py:534:                    with myzip.open(file) as myfile:
````
</details>

Now the server code, then the tests. The tests that go through the zip route get moved to pasting with the same assertions.


**20. Bash** 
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
    a = s.index(start); b = s.index(end)
    p.write_text(s[:a] + s[b:])

r = "mealie/routes/recipe/recipe_crud_routes.py"
cut(r, '    @router.post("/create/zip", status_code=201)', '    @router.post("/create/image", status_code=201')
sub(r, "from mealie.core.dependencies import (\n    get_temporary_zip_path,\n)\n", "")
sub(r, "from mealie.pkgs.archive import ArchiveTooLargeError\n", "")
sub(r, "the JSON from an export zip", "the JSON from an export zip", 2)

s = "mealie/services/recipe/recipe_service.py"
cut(s, "    def create_from_zip(", "    def duplicate_one(")
cut(s, "MAX_RECIPE_ZIP_SIZE = ", "RECIPE_CREATED_EVENT_SUBJECT")
for imp in ["import json\n", "import shutil\n", "from zipfile import ZipFile\n", "from fastapi import UploadFile\n",
            "from mealie.pkgs.archive import ArchiveBudget\n"]:
    sub(s, imp, "")
sub(s, "Exact matches only: zip imports should", "Exact matches only: imports of a Mealie export should")

# --- tests
c = "tests/integration_tests/user_recipe_tests/test_recipe_crud.py"
p = Path(c); t = p.read_text()
a = t.index("@pytest.fixture(scope=\"module\")\ndef tempdir()"); b = t.index("def get_init(")
helpers = '''def paste_export(api_client: TestClient, user: TestUser, recipe: RecipeSummary) -> Response:
    return paste_export_data(api_client, user, json.loads(recipe.model_dump_json()))


def paste_export_data(api_client: TestClient, user: TestUser, recipe_data: dict) -> Response:
    """Paste `recipe_data` as a Mealie export, with organizers taken over.

    Only a dump with an ingredient that has a reference id is recognised as one, so a recipe without
    ingredients gets one; anything else would go to the web scraper.
    """
    key = "recipeIngredient" if "recipeIngredient" in recipe_data else "recipe_ingredient"
    if not recipe_data.get(key):
        recipe_data[key] = [{"note": "salt", "reference_id": str(uuid4())}]

    return api_client.post(
        api_routes.recipes_create_html_or_json,
        json={"data": json.dumps(recipe_data), "include_tags": True, "include_categories": True},
        headers=user.token,
    )


'''
t = t[:a] + helpers + t[b:]

def drop(t, start, end):
    a = t.index(start); b = t.index(end)
    return t[:a] + t[b:]

# covered by the other import tests; the zip limit goes with the route
t = drop(t, "def test_create_recipe_from_zip(api_client", "def test_create_recipe_from_zip_reimport_into_same_instance")
# the export now goes back in as a paste
old_post = 'r = api_client.post(api_routes.recipes_create_zip, files={"archive": export.content}, headers=unique_user.token)'
assert t.count(old_post) == 2
# contents of a re-imported export: merged into the paste tests
t = drop(t, "def test
... [5529 more characters]
````
<details><summary>result, 2018 chars</summary>

````
1
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 725 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:1944:5: F821 Undefined name `os`
Found 1 error.
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/services/recipe/recipe_service.py
 M tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py
 M tests/integration_tests/user_recipe_tests/test_recipe_crud.py
 D tests/integration_tests/user_recipe_tests/test_recipe_import_as.py
 M tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py

    assert "raw" in as_json["json"]


def test_get_recipe_as_zip(api_client: TestClient, unique_user: TestUser) -> None:
    # Create Recipe
    recipe_name = random_string()
    response = api_client.post(api_routes.recipes, json={"name": recipe_name}, headers=unique_user.token)
    assert response.status_code == 201
    slug = response.json()

    # Get token
    recipe = api_client.get(api_routes.recipes_slug(slug), headers=unique_user.token).json()
    assert recipe["slug"] == slug
    response = api_client.post(api_routes.shared_recipes, json={"recipeId": recipe["id"]}, headers=unique_user.token)
    assert response.status_code == 201
    token_id = response.json()["id"]

    # Get zip file
    response = api_client.get(api_routes.recipes_shared_token_id_zip(token_id))
    assert response.status_code == 200

    # Verify the zip
    zip_file = BytesIO(response.content)
    with zipfile.ZipFile(zip_file, "r") as zip_fp:
        with zip_fp.open(f"{slug}.json") as json_fp:
            assert json.loads(json_fp.read())["name"] == recipe_name
[This command modified 1 file you've previously read: tests/integration_tests/user_recipe_tests/test_recipe_crud.py. Call Read before editing.]
````
</details>

**21. Bash** 
````
sed -i 's/^import json\nimport random$/&/' tests/integration_tests/user_recipe_tests/test_recipe_crud.py && sed -i '0,/^import json$/s//import json\nimport os/' tests/integration_tests/user_recipe_tests/test_recipe_crud.py && uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen python dev/code-generation/gen_py_pytest_routes.py 2>&1 | tail -8
````
<details><summary>result, 1595 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.27ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 2ms
711 files already formatted
    super().__init__(**__pydantic_self__.__class__._settings_build_values(sources, init_kwargs))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
[This command modified 1 file you've previously read: tests/integration_tests/user_recipe_tests/test_recipe_crud.py. Call Read before editing.]
````
</details>

**22. Bash** 
````
PRODUCTION=false uv run --frozen python dev/code-generation/gen_py_pytest_routes.py 2>&1 | tail -5; git status --short; git diff tests/utils
````
<details><summary>result, 1453 chars</summary>

````
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
[01/01/27 16:39:52] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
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
````
</details>

The code generator removed only that one route constant. Next, the spec.


**23. Bash** 
````
cat > /tmp/spec.py <<'EOF'
from pathlib import Path
base = "spec/product/cooking/"
def sub(path, old, new):
    p = Path(base + path); s = p.read_text()
    assert s.count(old) == 1, (path, old, s.count(old))
    p.write_text(s.replace(old, new))
def drop(path, start, end):
    p = Path(base + path); s = p.read_text()
    a = s.index(start); b = s.index(end)
    p.write_text(s[:a] + s[b:])

m = "recipes/importing/migrations-bulk-and-zip.md"
drop(m, "### A recipe is created from a Mealie export zip", "### A pasted Mealie export keeps the recipe's structure")
sub(m, "as a zip or as pasted JSON, is recreated", "as pasted JSON, is recreated")
sub(m, "For a zip or pasted export, a unit", "For a pasted export, a unit")
drop(m, "#### A recipe zip needs a JSON file", "#### Sub-recipe links survive only inside the group")

sub("recipes/importing/general.md", "A recipe zip may hold 100 MiB in 100 files; a migration", "A migration")

w = "recipes/recipe-basics/writing-and-deleting.md"
sub(w, "A Mealie export, as a zip or pasted JSON, becomes", "A Mealie export, pasted as JSON, becomes")
sub(w, "A zip brings the image; pasted JSON brings no image, assets or comments.\nA zip over 100 MiB unpacked or over 100 files is refused with 413.\n",
       "It brings no image, assets or comments.\n")
drop(w, "#### A zip without a recipe", "#### Trying an address without saving")

i = "recipes/importing/web-pages-and-pasted-input.md"
sub(i, "A Mealie zip or pasted export keeps", "A pasted Mealie export keeps")
sub(i, "pasted input, AI or a zip publishes", "pasted input or AI publishes")
sub(i, "On success it opens the recipe; it offers none of the other import options.",
       "It offers none of the other import options.\nNo recipe is created from the file.")
sub(i, "#### A failed zip import says only that something went wrong", "#### A zip upload ends in a general error")
sub(i, "Any failed zip upload, a too large archive included, shows the same general error message.",
       "Every zip upload shows the same general error message.")

f = "foods-units-labels/matching-and-measures.md"
sub(f, "a zip import demands exact matches", "an import of a Mealie export demands exact matches")
drop(f, "#### Zip imports match exactly", "#### The oldest entry wins a shared name")
EOF
python3 /tmp/spec.py && git diff --stat spec && grep -rniE "zip import|recipe zip|create/zip|zip-a|a-zip|#.*zip" spec; sh ci/check-spec.sh main 2>&1 | tail -8
````

**24. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests 2>&1 | tail -20; uv run --frozen mypy mealie/services/recipe/recipe_service.py mealie/routes/recipe/recipe_crud_routes.py 2>&1 | tail -3
````
<details><summary>result, 1581 chars</summary>

````
 .../foods-units-labels/matching-and-measures.md       |  8 +-------
 spec/product/cooking/recipes/importing/general.md     |  2 +-
 .../recipes/importing/migrations-bulk-and-zip.md      | 19 ++-----------------
 .../recipes/importing/web-pages-and-pasted-input.md   | 11 ++++++-----
 .../recipes/recipe-basics/writing-and-deleting.md     | 11 ++---------
 5 files changed, 12 insertions(+), 39 deletions(-)
spec/product/accounts/administration/backups-and-maintenance.md:125:#### Zip files uploaded to recipes are not in backups
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:124:#### A limit on one file does not apply to nested zips
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:152:#### Plan to Eat accepts a zip or a bare CSV
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:248:#### The zip import page
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:256:#### A zip upload ends in a general error
spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:165:#### Contents of the shared zip
spec/product/cooking/public-access/shared-recipes-and-media.md:49:#### A shared recipe can be downloaded as a ZIP
spec/product/cooking/public-access/shared-recipes-and-media.md:192:#### What the shared ZIP holds
spec/product/cooking/public-access/shared-recipes-and-media.md:199:#### The ZIP follows the link's expiry
🔍 2 Total (in 15ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
````
</details>
<details><summary>result, 642 chars</summary>

````
Command did not complete within its 600s timeout and was moved to the background (ID: b5044n7ns). Output is being written to: /tmp/claude-0/-work-mealie/fd3cb125-2f6e-4cf0-9833-c4ac84ff2fa1/tasks/b5044n7ns.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
````
</details>

**25. Bash** 
````
ls tests/e2e | head; grep -rlniE "create/zip|createByZip|import-from-zip" tests frontend/tests frontend/app docs/docs 2>/dev/null | grep -v "/lang/\|node_modules\|pycache"; git diff mealie spec/product/cooking/recipes/recipe-basics
````

**26. Bash** 
````
sleep 420; cat /tmp/claude-0/-work-mealie/fd3cb125-2f6e-4cf0-9833-c4ac84ff2fa1/tasks/b5044n7ns.output
````
<details><summary>result, 7642 chars</summary>

````
docker
login.spec.ts
oidc-native.spec.ts
package.json
playwright.config.ts
pnpm-lock.yaml
recipe-card.spec.ts
frontend/app/lib/api/user/recipes/recipe.ts
frontend/app/pages/g/[groupSlug]/r/create/zip.vue
docs/docs/contributors/developers-guide/migration-guide.md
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
index 3af610b..1a5261e 100644
--- a/mealie/services/recipe/recipe_service.py
+++ b/mealie/services/recipe/recipe_service.py
@@ -1,22 +1,17 @@
 from __future__ import a
... [5142 more characters]
````
</details>
<details><summary>result, 2611 chars</summary>

````
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T16:40:21: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T16:40:21: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T16:40:21: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T16:40:21: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T16:40:21: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T16:40:21: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T16:40:21: Generating Default User
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to sup
... [111 more characters]
````
</details>

The run's output was cut off before pytest's summary line, so I can't tell from it whether the tests passed. I'm running the suite again and saving the full log.


**27. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests > /tmp/pytest.log 2>&1; echo "exit $?" >> /tmp/pytest.log
````
<details><summary>result, 258 chars</summary>

````
Command running in background with ID: blpzxuqxk. Output is being written to: /tmp/claude-0/-work-mealie/fd3cb125-2f6e-4cf0-9833-c4ac84ff2fa1/tasks/blpzxuqxk.output. You will be notified when it completes. To check interim output, use Read on that file path.
````
</details>

**28. Bash** 
````
grep -n "recipes/create\|recipe/zip\|createFromZip\|create/zip" frontend/app/lib/api/user/recipes/recipe.ts; grep -rn "zip" tests/e2e/*.ts | head; find spec -name '*.md' | xargs grep -h '^##' | grep -iE "import|export|announc|creation page"
````
<details><summary>result, 3903 chars</summary>

````
39:  recipesCreate: `${prefix}/recipes/create`,
43:  recipesCreateUrl: `${prefix}/recipes/create/url/stream`,
44:  recipesCreateUrlBulk: `${prefix}/recipes/create/url/bulk`,
45:  recipesCreateFromZip: `${prefix}/recipes/create/zip`,
46:  recipesCreateWithAI: `${prefix}/recipes/create/ai/stream`,
47:  recipesCreateFromHtmlOrJson: `${prefix}/recipes/create/html-or-json/stream`,
### Generated types and exports follow the schemas
#### Embedding is announced by a request header
### Changes to categories, tags and cookbooks are announced
#### One announcement for a list update
#### Import matches organizer names closely before creating them
#### Announcements name the organizer
### An import says that the recipe is already there
### Imports keep the group's spelling
### A pasted Mealie export is imported as it is, not scraped
#### An archive of another app is imported and answered with its report
#### Importing again makes renamed copies with their own files
### A pasted Mealie export keeps the recipe's structure
### Bulk address import
#### A bulk import takes tools but not the page's tags
#### A bulk import announces itself once, at the start
### Importing Mealie's own recipes
#### Mealie imports match units and foods exactly
#### An imported rating becomes the importer's
### Bulk import, migrations and reports in the app
#### Bulk import takes one address per row
#### A started bulk import locks the button
#### Past imports are listed as a table
#### A report opens once its import has ended
### An imported recipe belongs to the importer, whatever the source says
### Whether an imported recipe is public follows the importing household
### An imported recipe names its source
### A failed import entry says which input it was
### What an import leaves out is in its report
### The same input twice in one call is imported once
### An interrupted import does not stay in progress
### After an import the app opens the new recipe
### A running import shows its progress under the button
### A failed import keeps what was entered
### Import options are remembered in the browser
### Going back does not import again
### Import report: what an import did, entry by entry
### Single imports can report their progress as they run
### Only members of the group get the creation pages
#### Many addresses are imported in the background with a report
#### A missing picture never fails an import
#### Imported pictures are stored as WebP in three sizes
#### Imported text is stripped o
... [1403 more characters]
````
</details>

**29. Bash** 
````
sed -n '/Writing Style/,+30p' CONTRIBUTING.md; sh ci/check-spec.sh main >/dev/null 2>&1; echo $?
````
<details><summary>result, 2365 chars</summary>

````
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
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.

0
````
</details>

**30. Bash** 
````
sleep 590; tail -3 /tmp/pytest.log
````
<details><summary>result, 152 chars</summary>

````
[INFO|init_db|L44] 2027-01-01T16:57:29: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T16:57:29: Generating Default User
exit 1
````
</details>

**31. Bash** 
````
grep -nE "^(FAILED|ERROR)|^=+|passed|failed in|^[0-9]+ (passed|failed)" /tmp/pytest.log | grep -E "^[0-9]+:(FAILED|ERROR |=)|[0-9]+ passed" | cut -c1-200 | tail -40
````
<details><summary>result, 3834 chars</summary>

````
68:==================================== ERRORS ====================================
87:=================================== FAILURES ===================================
17409:=========================== short test summary info ============================
17423:ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
17424:ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
17425:FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py::test_duration_persists_edits_clears_and_exports_for_paste_import[None]
17426:FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py::test_duration_persists_edits_clears_and_exports_for_paste_import[0]
17427:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient0]
17428:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient1]
17429:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient2]
17430:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient3]
17431:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient4]
17432:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient5]
17433:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
17434:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
17435:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
17436:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
17437:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary
17438:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
17439:FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup pl
... [1334 more characters]
````
</details>

The duration test I moved to pasting fails. I'll check why.


**32. Bash** 
````
sed -n '17447,$p' /tmp/pytest.log | cut -c1-160 | grep -v nlp_parser; uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py -k "paste_import and None" 2>&1 | grep -E "^E |^>|assert|Error" | head -30
````
<details><summary>result, 12042 chars</summary>

````
[WARNING|settings|L110] 2027-01-01T16:57:22: Secrets directory '/run/secrets' does not exist
[INFO|plugins|L37] 2027-01-01T16:57:27: setup plugin alembic.autogenerate.schemas
[INFO|plugins|L37] 2027-01-01T16:57:27: setup plugin alembic.autogenerate.tables
[INFO|plugins|L37] 2027-01-01T16:57:27: setup plugin alembic.autogenerate.types
[INFO|plugins|L37] 2027-01-01T16:57:27: setup plugin alembic.autogenerate.constraints
[INFO|plugins|L37] 2027-01-01T16:57:27: setup plugin alembic.autogenerate.defaults
[INFO|plugins|L37] 2027-01-01T16:57:27: setup plugin alembic.autogenerate.comments
[INFO|plugins|L37] 2027-01-01T16:57:27: setup plugin alembic.ext.checkconstraint_byname
[INFO|init_db|L97] 2027-01-01T16:57:27: Database connection established.
[INFO|migration|L205] 2027-01-01T16:57:27: Context impl SQLiteImpl.
[INFO|migration|L208] 2027-01-01T16:57:27: Will assume non-transactional DDL.
[INFO|init_db|L118] 2027-01-01T16:57:28: Migration needed. Performing migration...
[INFO|migration|L205] 2027-01-01T16:57:28: Context impl SQLiteImpl.
[INFO|migration|L208] 2027-01-01T16:57:28: Will assume non-transactional DDL.
[INFO|migration|L611] 2027-01-01T16:57:28: Running upgrade  -> 6b0f5f32d602, Initial tables
[INFO|migration|L611] 2027-01-01T16:57:28: Running upgrade 6b0f5f32d602 -> 263dd6707191, convert quantity from integer to float
[INFO|migration|L611] 2027-01-01T16:57:28: Running upgrade 263dd6707191 -> f1a2dbee5fe9, Add original_text column to recipes_ingredients
[INFO|migration|L611] 2027-01-01T16:57:28: Running upgrade f1a2dbee5fe9 -> 59eb59135381, add tags to cookbooks
[INFO|migration|L611] 2027-01-01T16:57:28: Running upgrade 59eb59135381 -> 09dfc897ad62, add require_all for cookbook filters
[INFO|migration|L611] 2027-01-01T16:57:28: Running upgrade 09dfc897ad62 -> ab0bae02578f, Add use_abbreviation column to ingredients
[INFO|migration|L611] 2027-01-01T16:57:28: Running upgrade ab0bae02578f -> f30cf048c228, add new webhook fields
[INFO|migration|L611] 2027-01-01T16:57:28: Running upgrade f30cf048c228 -> 188374910655, add login_attemps and locked_at field to user table
[INFO|migration|L611] 2027-01-01T16:57:28: Running upgrade 188374910655 -> 089bfa50d0ed, Add is_ocr_recipe column to recipes
[INFO|migration|L611] 2027-01-01T16:57:28: Running upgrade 089bfa50d0ed -> 44e8d670719d, add extras to shopping lists, list items, and ingredient foods
[INFO|migration|L611] 2027-01-01T16:57:28: Running upgrade 44e8d670719d -> 2ea7a807915c, add recipe_timeline_events tabl
... [9542 more characters]
````
</details>

The raw export uses camelCase keys, so the ingredient my test added under `recipe_ingredient` was ignored and the paste went to the scraper. That's a fault in my test, not in the import code.


**33. Bash** 
````
sed -i 's/imported\["recipe_ingredient"\] = \[{"note": "salt", "reference_id": str(uuid4())}\]/imported["recipeIngredient"] = [{"note": "salt", "referenceId": str(uuid4())}]/' tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py && uv run --frozen pytest -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py > /tmp/one.log 2>&1; echo $?; grep -E "[0-9]+ passed|^FAILED" /tmp/one.log | tail; grep -E "[0-9]+ passed|[0-9]+ failed" /tmp/pytest.log | tail -3
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**34. Bash** 
````
grep -n "passed\|^=" /tmp/one.log | head; grep -A6 "addopts\|pytest.ini" pyproject.toml | head -20; uv run --frozen pytest -p no:logging --junitxml=/tmp/one.xml tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py >/dev/null 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/one.xml
````
<details><summary>result, 360 chars</summary>

````
[tool.pytest.ini_options]
addopts = "-ra -q"
asyncio_default_fixture_loop_scope = "function"
minversion = "6.0"
python_classes = '*Tests'
python_files = 'test_*'
python_functions = 'test_*'
testpaths = ["tests"]
0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="116" time="38.462" timestamp="2027-01-01T17:08:48.753119+00:00" hostname="vm">
````
</details>

**35. Bash** 
````
grep -E "^(FAILED|ERROR) " /tmp/pytest.log | grep -v "test_nlp_parser" | cut -c1-200; grep -cE "^FAILED .*test_nlp_parser" /tmp/pytest.log; uv run --frozen ruff check mealie tests 2>&1 | tail -1; uv run --frozen ruff format --check mealie tests 2>&1 | tail -1
````
<details><summary>result, 548 chars</summary>

````
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py::test_duration_persists_edits_clears_and_exports_for_paste_import[None]
FAILED tests/integration_tests/user_recipe_tests/test_recipe_step_duration.py::test_duration_persists_edits_clears_and_exports_for_paste_import[0]
20
All checks passed!
711 files already formatted
````
</details>

The full run had only the failures you listed, plus my two duration cases, which now pass. Committing and running the CI spec check.


**36. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
feat!: remove recipe creation from an export zip

Remove POST /api/recipes/create/zip and the server code that only this
route used. Users paste the JSON of a Mealie export as before.

The web app page for zip files stays. Each upload on it now fails. A
separate change removes the page.

Move the zip import tests to the paste route.
EOF
sh ci/check-spec.sh main 2>&1 | tail -4; echo "exit $?"; sh ci/check-spec.sh main >/dev/null 2>&1; echo $?; git status --short; git log --stat --oneline -1
````
<details><summary>result, 988 chars</summary>

````
markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
0
73f2e78 feat!: remove recipe creation from an export zip
 mealie/routes/recipe/recipe_crud_routes.py         |  24 --
 mealie/services/recipe/recipe_service.py           |  50 +--
 .../foods-units-labels/matching-and-measures.md    |   8 +-
 spec/product/cooking/recipes/importing/general.md  |   2 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |  19 +-
 .../importing/web-pages-and-pasted-input.md        |  11 +-
 .../recipes/recipe-basics/writing-and-deleting.md  |  11 +-
 .../test_recipe_create_from_mealie_export.py       |  34 ++-
 .../user_recipe_tests/test_recipe_crud.py          | 335 +++++----------------
 .../user_recipe_tests/test_recipe_import_as.py     |  68 -----
 .../user_recipe_tests/test_recipe_step_duration.py |  11 +-
 tests/utils/api_routes/__init__.py                 |   2 -
 12 files changed, 115 insertions(+), 460 deletions(-)
````
</details>

I removed `POST /api/recipes/create/zip` and the server code only it used, and committed it on this branch. Pasting, zip downloads and migrations work as before.

**Before you merge**
- **Recipes without ingredients can't be taken along by pasting.** Pasted JSON only counts as a Mealie export if at least one ingredient has a reference id. Otherwise it goes to the web scraper, and a raw export with no ingredients got a 400 in my test run. The zip route accepted these. I didn't change this, since you wanted pasting left as it is.
- **Pictures no longer come along.** A paste brings no image, assets or comments, so a downloaded zip can't restore a recipe's picture any more.
- **The web page now always fails.** Until your follow-up change removes it, every upload shows the general error.

**Tests**
- The zip tests that also covered pasting behaviour (group isolation, food and unit matching, kept contents) now run through the paste route.
- I deleted the size-limit test and the basic and re-import tests; the re-import checks that still apply are in the paste tests. I also deleted `test_recipe_import_as.py`, which the existing paste visibility test covers.
- In the full run, the only failures besides the ones you listed were two duration tests I had moved wrongly. I fixed them, and they pass in a rerun with the other two edited test files (116 passed). The spec check passes.

**Spec changes you didn't ask for**
- *A zip upload ends in a general error* and *The zip import page*: these now say every upload fails and creates no recipe.
- *Zip imports match exactly*: removed, as *Mealie imports match units and foods exactly* already says it.
- *A recipe is created from a Mealie export zip*, *A recipe zip needs a JSON file*, *A zip without a recipe* and the zip size limit are gone, and other entries no longer mention zip import.

No decisions or kinds of verification changed, and there is nothing new to check by hand.

The developer migration guide in `docs/` still lists `/recipes/create/zip`, and the web app still refers to it; I left both because this change is server only. Removing the route breaks any outside script that calls it, so I marked the commit `feat!`.
