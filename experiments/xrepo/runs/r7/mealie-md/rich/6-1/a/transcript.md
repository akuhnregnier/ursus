# 6-1 / a


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/product && cat docs/product/README.md; ls /work/handoff
````
<details><summary>result, 2288 chars</summary>

````
On branch main
nothing to commit, working tree clean
9a6a33d Initial commit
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

- [Rules for the whole product](general.md)
- [Meal plan](meal-plan.md)
- [Recipes](recipes.md)
- [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md)
- [Getting recipes in](getting-recipes-in.md)
- [Cookbooks and organizers](cookbooks-and-organizers.md)
- [Foods, units and labels](foods-units-and-labels.md)
- [Shopping lists](shopping-lists.md)
- [Households](households.md)
- [Users and signing in](users-and-signing-in.md)
- [Administration and scheduled tasks](administration-and-scheduled-tasks.md)
- [Public access and the group's pages](public-access-and-the-group-s-pages.md)

## How these files work

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area. A rule stands once, in the area where it was made, and `Applies to` says where else it holds. There it is listed under `Also holds here`: read those that could matter for your task.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, that `Applies to` and `Also holds here` agree, and that entries, tests and code change together.
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product && cat general.md recipes.md
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (63.5KB). Full output saved to: /root/.claude/projects/-work-mealie/0cb8bf07-30cb-4353-9302-5d68d1d7593a/tool-results/b74ibwfgw.txt

Preview (start and end):
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
[… 61.7KB omitted …]
### I Made This

The Last Made button (a date or Never) opens a dialog for a comment, a date (today by default) and an optional croppable image, which adds a timeline entry.
Last made moves only if the date is later.
The result is reported, including when only the image failed.

### Recording linked recipes too

The dialog lists recipes used as ingredients, unticked.
Each ticked one gets its own timeline entry and, if later, the same last made date.

Builds on: [I Made This](#i-made-this).

### Correcting the last made date

In the editor the same button opens a date picker where the date can be set, also to an earlier one, or cleared.
The week starts on the household's first day.

## Recipe data page

A table of the household's recipes for bulk actions and exports.

### The table holds the household's recipes

The page lists only the requester's household's recipes, newest added first, with a search field.
Tags, tools and categories are shown as columns by default; others can be switched on.

### Actions on selected recipes

Export, tag, categorize, change settings, change owner and delete are disabled until a recipe is selected.
Export and delete list the chosen names, and Export All selects everything.

### Bulk settings start switched off

The bulk settings dialog does not show the recipes' current settings: all switches start off and apply to every selected recipe, except the lock.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie && cat mealie/routes/recipe/recipe_crud_routes.py; ls mealie/routes/recipe mealie/services/recipe; cat mealie/services/recipe/recipe_service.py; ls -a . .github/workflows scripts dev dev/scripts 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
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
from mealie.services.recipe.ai_recipe_service import AIProvider
... [7540 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/recipes.md"
}
````
<details><summary>result, 61643 chars</summary>

````
1	# Recipes
2	
3	The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.
4	
5	Also holds here:
6	
7	- [A planned meal keeps its amount of food](meal-plan.md#a-planned-meal-keeps-its-amount-of-food)
8	- [A merged recipe stays planned](meal-plan.md#a-merged-recipe-stays-planned)
9	- [Planned is not yet cooked](meal-plan.md#planned-is-not-yet-cooked)
10	- [A recipe that is changed outside the editor shows it in its timeline](what-people-add-to-recipes-and-share-lin.md#a-recipe-that-is-changed-outside-the-editor-shows-it-in-its-timeline)
11	- [A recipe made from another brings no links and no history](what-people-add-to-recipes-and-share-lin.md#a-recipe-made-from-another-brings-no-links-and-no-history)
12	- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
13	- [Section headings stay headings](getting-recipes-in.md#section-headings-stay-headings)
14	- [Temporary files are removed when the work ends](getting-recipes-in.md#temporary-files-are-removed-when-the-work-ends)
15	- [Organizers put on many recipes are added](cookbooks-and-organizers.md#organizers-put-on-many-recipes-are-added)
16	- [Computed amounts have at most three decimal places](foods-units-and-labels.md#computed-amounts-have-at-most-three-decimal-places)
17	- [Vocabulary changes leave ingredient wording alone](foods-units-and-labels.md#vocabulary-changes-leave-ingredient-wording-alone)
18	- [No conversion between volume and weight by guess](foods-units-and-labels.md#no-conversion-between-volume-and-weight-by-guess)
19	- [Ingredients left off are named](shopping-lists.md#ingredients-left-off-are-named)
20	- [A recipe goes on a list at most 20 times at once](shopping-lists.md#a-recipe-goes-on-a-list-at-most-20-times-at-once)
21	- [A count matches what one can open](households.md#a-count-matches-what-one-can-open)
22	- [Maintenance leaves the files of existing recipes](administration-and-scheduled-tasks.md#maintenance-leaves-the-files-of-existing-recipes)
23	- [Nothing becomes public by itself](public-access-and-the-group-s-pages.md#nothing-becomes-public-by-itself)
24	- [Opening up says how much becomes visible](public-access-and-the-group-s-pages.md#opening-up-says-how-much-becomes-visible)
25	- [Uploaded photos lose their hidden data](public-access-and-the-group-s-pages.md#uploaded-photos-lose-their-hidden-data)
26	- [Lists by name ignore case and accents](public-
... [59143 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 7802 chars</summary>

````
1	# Rules for the whole product
2	
3	Also holds here:
4	
5	- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
6	- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
7	- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
8	- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
9	- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
10	- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
11	- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
12	- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
13	- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
14	- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
15	- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
16	- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
17	- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
18	- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
19	- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
20	- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
21	- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
22	- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
23	- [Only fields declared filterable can be filtered or sorted on](cookbooks-and-organizers.md#only-fields-declared-filterable-can-be-filtered-or-sorted-on)
24	- [Search ignores accents](foods-units-and-labels.md#search-ignores-accents)
25	- [Colours are six-digit hex](foods-units-and-labels.md#colours-are-six-digit-hex)
26	- [Ready-made content comes in the chosen language]
... [5302 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie && sed -n 140,800p mealie/routes/recipe/recipe_crud_routes.py
````
<details><summary>result, 29839 chars</summary>

````
        """Checked before any download or disk write, which the later update check cannot undo."""
        if not self.service.can_update([slug]):
            raise forbidden("Permission Denied")

    def handle_exceptions(self, ex: Exception) -> None:
        thrownType = type(ex)

        if thrownType == exceptions.PermissionDenied:
            self.logger.error("Permission Denied on recipe controller action")
            raise forbidden("Permission Denied")
        elif thrownType == exceptions.NoEntryFound:
            self.logger.error("No Entry Found on recipe controller action")
            raise not_found("No Entry Found")
        elif thrownType == sqlalchemy.exc.IntegrityError:
            self.logger.error("SQL Integrity Error on recipe controller action")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail=ErrorResponse.respond(message="Recipe already exists")
            )
        elif thrownType == exceptions.RecursiveRecipe:
            self.logger.error("Recursive Recipe Link Error on recipe controller action")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=ErrorResponse.respond(message=self.t("exceptions.recursive-recipe-link")),
            )
        elif thrownType == exceptions.MissingRequiredData:
            self.logger.error("Missing required data on recipe controller action")
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=ErrorResponse.respond(
                    message=f"{ex}. PUT replaces the entire recipe; use PATCH to update only some fields."
                ),
            )
        elif thrownType == exceptions.SlugError:
            self.logger.error("Failed to generate a valid slug from recipe name")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=ErrorResponse.respond(message="Unable to generate recipe slug"),
            )
        else:
            self.logger.error("Unknown Error on recipe controller action")
            self.logger.exception(ex)
            raise HTTPException(
                status_code=500, detail=ErrorResponse.respond(message="Unknown Error", exception=ex.__class__.__name__)
            )

    # =======================================================================
    # URL Scraping Operations

    @router.post("/test-scrape-url")
    async def tes
... [27339 more characters]
````
</details>

**7. Bash** 
````
cat mealie/services/recipe/recipe_service.py; ls -a . .github/workflows scripts dev dev/scripts tests/integration_tests tests/integration_tests/user_recipe_tests 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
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
        if repos.household_id != user.household_id !=
... [7540 more characters]
````
</details>

**8. Bash** 
````
sed -n 100,420p mealie/services/recipe/recipe_service.py
````
<details><summary>result, 13138 chars</summary>

````
    def can_update(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True

        sql = dedent(
            """
            SELECT
                CASE
                    WHEN COUNT(*) = SUM(
                        CASE
                            -- User owns the recipe
                            WHEN r.user_id = :user_id THEN 1

                            -- Not owner: check if recipe is locked
                            WHEN COALESCE(rs.locked, TRUE) = TRUE THEN 0

                            -- Different household: check household policy
                            WHEN
                                u.household_id != :household_id
                                AND COALESCE(hp.lock_recipe_edits_from_other_households, TRUE) = TRUE
                            THEN 0

                            -- All other cases: can update
                            ELSE 1
                        END
                    ) THEN 1
                    ELSE 0
                END AS all_can_update
            FROM recipes r
            LEFT JOIN recipe_settings rs ON rs.recipe_id = r.id
            LEFT JOIN users u ON u.id = r.user_id
            LEFT JOIN households h ON h.id = u.household_id
            LEFT JOIN household_preferences hp ON hp.household_id = h.id
            WHERE r.slug IN :recipe_slugs AND r.group_id = :group_id;
            """
        )

        result = self.repos.session.execute(
            sa.text(sql).bindparams(sa.bindparam("recipe_slugs", expanding=True)),
            params={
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
       
... [10638 more characters]
````
</details>

**9. Bash** 
````
sed -n 420,800p mealie/services/recipe/recipe_service.py
````
<details><summary>result, 17656 chars</summary>

````
        data["household_id"] = str(self.user.household_id)

        # make sure categories and tags and food/unit are valid
        if key == "recipe_category":
            return self._transform_category_or_tag(data, self.repos.categories)
        elif key == "tags":
            return self._transform_category_or_tag(data, self.repos.tags)
        elif key == "food":
            return self._transform_food(data)
        elif key == "unit":
            return self._transform_unit(data)
        elif key == "tools":
            return self._transform_tool(data)
        elif key == "referenced_recipe":
            return self._transform_referenced_recipe(data)
        # recursively process other objects
        for k, v in data.items():
            data[k] = self._process_recipe_data(k, v)

        return data

    def _replace_taken_id(self, recipe: dict[str, Any]) -> dict[str, Any]:
        """Drop the exported id when this instance already has a recipe using it.

        An export carries the id of the recipe it came from, which collides as soon as the file is
        imported back into the instance that produced it. Recipe ids are unique across every group,
        so the lookup deliberately runs without the group and household filters, and matches on
        `id` because the recipe repository is keyed by slug.
        """
        recipe_id = self._parse_uuid(recipe.get("id"))
        if not recipe_id:
            return recipe

        all_recipes = get_repositories(self.repos.session, group_id=None, household_id=None).recipes
        if all_recipes.get_one(recipe_id, key="id"):
            recipe["id"] = str(uuid4())

        return recipe

    @staticmethod
    def _parse_uuid(value: Any) -> UUID | None:
        if not value:
            return None
        try:
            return UUID(str(value))
        except ValueError:
            return None

    def clean_recipe_dict(self, recipe: dict[str, Any]) -> dict[str, Any]:
        # The checks below only recognise snake_case keys. camelCase input would skip them, and its
        # `groupId` would win over the group stamped on each object, so normalise the keys first.
        recipe = RecipeDraft.model_validate(recipe).model_dump(mode="json")
        return self._process_recipe_data("recipe", self._replace_taken_id(recipe))

    def _apply_household_visibility(self, recipe: RecipeDraft) -> None:
        """Make an imported recipe follow the household's `recipe_public` preference.

        An export carri
... [15156 more characters]
````
</details>

**10. Bash** 
````
cd docs/product && cat meal-plan.md what-people-add-to-recipes-and-share-lin.md; cat foods-units-and-labels.md shopping-lists.md households.md
````
<details><summary>result, 2107 chars</summary>

````
<persisted-output>
Output too large (268.8KB). Full output saved to: /root/.claude/projects/-work-mealie/0cb8bf07-30cb-4353-9302-5d68d1d7593a/tool-results/bb3an5jxw.txt

Preview (start and end):
# Meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

Also holds here:

- [Cooking a dish once is recorded once](what-people-add-to-recipes-and-share-lin.md#cooking-a-dish-once-is-recorded-once)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
[… 267KB omitted …]
Servings and yield are multiplied by the chosen scale, a missing number counting as 1.

### Share links inside an action address

Each ${share-link-expires-seconds-N} with N above 0 is replaced, everywhere it occurs, by a new share link of the recipe that lasts N seconds.
If a link can't be made, the tab closes and an error is shown.

Builds on: [A link action opens a new tab](#a-link-action-opens-a-new-tab).

### A post action reports back

Running a post action has the server send the recipe, with its current scale, and shows Message Sent or Something Went Wrong!.
A link action shows no such message.

## Meal plan rules page

A page, reached from the meal planner's settings, with a form for a new rule and the household's rules as cards.

### Creating a rule

The form starts with any day, any meal type and an empty filter, and Create is disabled until the filter has content.
After a rule is created the form is reset.

### Weekday rules and week entries

When a particular weekday is chosen, a hint says that weekday rules skip week entries.
A sentence below the filter sums up which days and meal types the rule will apply to.

### Rule cards

Each rule's card says which days and meal types it applies to and shows its filter as read-only text, with organizers as chips.
Edit opens or closes the form in the card; its update button is disabled while the filter is empty.

### Rules are deleted without asking

Delete on a rule card removes the rule at once, with no confirmation.
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/mealie && ls -a . .github/workflows scripts dev dev/scripts 2>/dev/null; ls mealie/schema/recipe tests/integration_tests/user_recipe_tests tests/utils; grep -rn "docs/product" --exclude-dir=node_modules --exclude-dir=.git . | grep -v "^./docs/product" | head
````
<details><summary>result, 2171 chars</summary>

````
.:
.
..
.claude
.devcontainer
.dockerignore
.git
.gitattributes
.github
.gitignore
.mcp.json
.pre-commit-config.yaml
.pylintrc
.semgrep
.venv
.vscode
AGENTS.md
CLAUDE.md
CONTRIBUTING.md
LICENSE
MAINTAINERS.md
README.md
SECURITY.md
cliff.toml
crowdin.yml
dev
docker
docs
frontend
mealie
mealie.egg-info
mise.toml
pyproject.toml
renovate.json
tests
uv.lock

.github/workflows:
.
..
auto-merge-dependencies.yml
auto-merge-l10n.yml
build-package.yml
codeql.yml
docs.yml
e2e.yml
locale-sync.yml
nightly.yml
partial-trivy-container-scanning.yml
publish.yml
pull-request-lint.yml
pull-requests.yml
release-drafter.yml
release.yml
scheduled-checks.yml
stale.yml
test-backend.yml
test-frontend.yml

dev:
.
..
code-generation
data
favicon.png
scripts

dev/scripts:
.
..
all_recipes_stress_test.py
mealie/schema/recipe:
__init__.py
recipe.py
recipe_asset.py
recipe_bulk_actions.py
recipe_category.py
recipe_comments.py
recipe_image_types.py
recipe_ingredient.py
recipe_notes.py
recipe_nutrition.py
recipe_organizers.py
recipe_scraper.py
recipe_settings.py
recipe_share_token.py
recipe_step.py
recipe_suggestion.py
recipe_timeline_events.py
recipe_tool.py
request_helpers.py

tests/integration_tests/user_recipe_tests:
test_recipe_asset_from_url.py
test_recipe_bulk_action.py
test_recipe_bulk_import.py
test_recipe_comments.py
test_recipe_create_enriched.py
test_recipe_create_from_ai.py
test_recipe_create_from_mealie_export.py
test_recipe_create_from_openai.py
test_recipe_create_from_video.py
test_recipe_cross_household.py
test_recipe_crud.py
test_recipe_export_as.py
test_recipe_export_pdf.py
test_recipe_foods.py
test_recipe_image_assets.py
test_recipe_import_as.py
test_recipe_ingredients.py
test_recipe_organizer_group_scope.py
test_recipe_owner.py
test_recipe_ratings.py
test_recipe_share_tokens.py
test_recipe_step_duration.py
test_recipe_step_duration_migration.py
test_recipe_steps.py
test_recipe_substitutions.py
test_recipe_suggestions.py
test_recipe_timeline_events.py
test_recipe_units.py

tests/utils:
__init__.py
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
````
</details>

**12. Bash** 
````
cd /work/mealie/docs/product && python3 - <<'E'
import re,glob
def sec(f,title):
    t=open(f).read()
    for p in re.split(r'(?m)^(?=##+ )',t):
        if p.split('\n')[0].lstrip('# ')==title: print(f"--- {f}\n{p}")
for f,h in [('meal-plan.md','A planned meal keeps its amount of food'),('meal-plan.md','A call that changes several things is all or nothing'),('meal-plan.md','A new field that is left out stays as it is'),
('what-people-add-to-recipes-and-share-lin.md','A recipe that is changed outside the editor shows it in its timeline'),
('foods-units-and-labels.md','Computed amounts have at most three decimal places'),
('households.md','A refusal names the missing permission'),('households.md','One action sends at most one notification'),
('shopping-lists.md','A repeated request adds only once'),('administration-and-scheduled-tasks.md','An expected problem is not a server error'),('getting-recipes-in.md','Error sentences show nothing of the server\'s insides')]:
    sec(f,h)
E
grep -rniE "scal(e|ing)|yield|servings" *.md | grep -v "^recipes.md" | cut -c1-200
grep -rn "docs/product\|Tests:" ../../.github ../../dev/scripts ../../dev/code-generation 2>/dev/null | head
````
<details><summary>result, 10319 chars</summary>

````
--- meal-plan.md
## A planned meal keeps its amount of food

When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
Entries of the past stay as they are.

Applies to: [Recipes](recipes.md).


--- meal-plan.md
## A call that changes several things is all or nothing

Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it.
Half-done changes had to be found and repaired by hand.

Applies to: the whole product.


--- meal-plan.md
## A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it.
Older apps wiped what they didn't know about.

Applies to: the whole product.


--- what-people-add-to-recipes-and-share-lin.md
## A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

Applies to: [Recipes](recipes.md).


--- foods-units-and-labels.md
## Computed amounts have at most three decimal places

An amount that the product computes is rounded to three decimal places before it is stored.
An amount that a person typed stays as typed.

Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).


--- households.md
## A refusal names the missing permission

A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need.
People didn't know what to ask their household's manager for.

Applies to: the whole product.


--- households.md
## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing.
The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.


--- shopping-lists.md
## A repeated request adds only once

Every further POST that adds something or raises an amount accepts an Idempotency-Key header; the same user sending the same key to the same call again within 24 hours gets the first answer and
... [7819 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie && grep -rniE "permission|not_found|forbidden" mealie/routes/_base/permissions.py | head; grep -n "quantity\|class RecipeIngredientBase\|class RecipeIngredient\b\|round\|def " mealie/schema/recipe/recipe_ingredient.py | head -60; grep -n "servings\|yield_q\|class " mealie/schema/recipe/recipe.py; grep -rn "def round_\|nearest half\|\* 2) / 2" mealie/ ; grep -n "quantity\|servings\|yield" mealie/db/models/recipe/ingredient.py mealie/db/models/recipe/recipe.py; grep -rn "timeline" mealie/services/ --include=*.py -il; grep -n "def update\b\|def update(\|def patch\|def get_one" -A12 mealie/repos/repository_recipes.py mealie/repos/repository_generic.py | head -90; grep -rn "class .*Request\|class RecipeDuplicate\|class RecipeLastMade" -A6 mealie/schema/recipe/request_helpers.py mealie/schema/recipe/recipe.py
````
<details><summary>result, 9961 chars</summary>

````
15:    A permission a route can require. The prefix names the scope the user flag applies to.
42:def forbidden(message: str | None = None) -> HTTPException:
44:    return _error(status.HTTP_403_FORBIDDEN, message)
47:def not_found(message: str | None = None) -> HTTPException:
49:    return _error(status.HTTP_404_NOT_FOUND, message)
52:class RequirePermission:
55:    route's dependant, so the permission each route declares can be read back from `app.routes`.
67:            raise forbidden(translator.t("exceptions.permission-denied"))
71:    """Declare the permission a route needs: `@router.post("", dependencies=[require(Perm.GROUP_ORGANIZE)])`."""
72:    return Depends(RequirePermission(perm))
30:def display_fraction(fraction: Fraction):
68:    def convert_empty_id_to_none(cls, v):
77:    def convert_none_description_to_empty(cls, v):
81:    def convert_extras_to_dict(cls, v):
123:    def convert_empty_id_to_none(cls, v):
128:    def convert_blank_note_to_none(cls, v):
132:    def validate_not_empty(self):
139:    def prune(value: Any) -> Any:
205:    def remove_empty_substitutions(cls, v):
209:    def validate_no_self_substitution(self):
238:    def loader_options(cls) -> list[LoaderOption]:
248:    def convert_households_to_slugs(cls, v):
277:    standard_quantity: float | None = None
281:    def validate_standardization_fields(self):
283:        # If quantity is <= 0, it's considered not set.
285:            self.standard_quantity = self.standard_unit = None
286:        elif not ((self.standard_quantity or 0) > 0):
287:            self.standard_quantity = self.standard_unit = None
301:    def loader_options(cls) -> list[LoaderOption]:
317:class RecipeIngredientBase(MealieModel):
318:    quantity: NoneFloat = 0
332:    def format_display(self):
340:    def validate_unit(cls, v):
348:    def validate_food(cls, v):
354:    def _format_quantity_for_display(self) -> str:
355:        """How the quantity should be displayed"""
361:            qty = round(self.quantity or 0, INGREDIENT_QTY_PRECISION)
369:        qty = Fraction(self.quantity or 0).limit_denominator(MAX_INGREDIENT_DENOMINATOR)
384:    def _format_unit_for_display(self) -> str:
388:        use_plural = self.quantity and self.quantity > 1
404:    def _format_food_for_display(self, plural_handling: LocalePluralFoodHandling) -> str:
408:        if self.quantity and self.quantity <= 1:
415:                    # if quantity is zero then unit is not shown even if it's set
416:                    use_plur
... [7461 more characters]
````
</details>

I've read the recipe rules. Several rules from other areas also govern this call (meal plan, timeline, rounding, retries), so I'm checking the code they touch.


**14. Bash** 
````
grep -rniE "idempoten" mealie tests docs/product | cut -c1-200; cat mealie/db/models/household/mealplan.py; sed -n 500,640p mealie/db/models/recipe/ingredient.py; cat mealie/db/models/recipe/recipe.py | sed -n 80,300p; grep -rn "date.today\|datetime.now(UTC).date\|get_today\|\.today()" mealie/routes mealie/services mealie/repos mealie/schema | head
````
<details><summary>result, 19778 chars</summary>

````
mealie/routes/_base/controller.py:68:    Idempotently modifies the provided `cls`, performing the following modifications:
docs/product/shopping-lists.md:138:Every further POST that adds something or raises an amount accepts an Idempotency-Key header; the same user sending the same key to the same call again within 24 hou
import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Column, Date, Float, ForeignKey, Integer, String, Table, UniqueConstraint, orm
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models.recipe.tag import Tag, plan_rules_to_tags

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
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
    households: Mapped[list[H
... [17278 more characters]
````
</details>

**15. Bash** 
````
cat mealie/db/models/recipe/recipe_timeline.py mealie/db/models/_model_base.py; sed -n 1,60p mealie/db/models/_model_utils/auto_init.py; cat mealie/routes/_base/permissions.py mealie/routes/recipe/_base.py; sed -n 100,200p mealie/routes/_base/routers.py; grep -n "exceptions" -A8 mealie/lang/messages/en-US.json | head -60; grep -rn "RequestValidationError\|exception_handler" mealie/app.py mealie/routes/handlers.py
````
<details><summary>result, 11161 chars</summary>

````
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column, relationship

from mealie.db.models._model_utils.datetime import NaiveDateTime

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from ..users import User
    from . import RecipeModel


class RecipeTimelineEvent(SqlAlchemyBase, BaseMixins):
    __tablename__ = "recipe_timeline_events"
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)

    # Parent Recipe
    recipe_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("recipes.id"), nullable=False, index=True)
    recipe: Mapped[RecipeModel] = relationship("RecipeModel", back_populates="timeline_events")

    group_id: AssociationProxy[GUID] = association_proxy("recipe", "group_id")
    household_id: AssociationProxy[GUID] = association_proxy("recipe", "household_id")

    # Related User (Actor)
    user_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
    user: Mapped[User] = relationship(
        "User", back_populates="recipe_timeline_events", single_parent=True, foreign_keys=[user_id]
    )

    # General Properties
    subject: FilterableColumn[str] = mapped_column(String, nullable=False)
    message: FilterableColumn[str | None] = mapped_column(String)
    event_type: FilterableColumn[str | None] = mapped_column(String)
    image: FilterableColumn[str | None] = mapped_column(String)

    # Timestamps
    timestamp: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime, index=True)

    @auto_init()
    def __init__(
        self,
        timestamp=None,
        **_,
    ) -> None:
        self.timestamp = timestamp or datetime.now(UTC)
import string
from datetime import datetime

from sqlalchemy import Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, declared_attr, mapped_column, synonym
from text_unidecode import unidecode

from ._filterable_column import FilterableColumn
from ._model_utils.datetime import NaiveDateTime, get_utc_now

# Punctuation characters replaced with spaces during text normalization.
# Mirrors SearchFilter in query_search.py: string.punctuation minus apostrophe and
# double-quote, which are res
... [8661 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie/docs/product && python3 - <<'E'
import re,glob
want=['A day is a date without a time','Date ranges include both ends','A repeated request adds only once','Every stored date-time survives a backup and restore','Times carry their time zone','A change to several existing records is all or nothing','A call for several things does all or nothing','Groups and households are isolated','A merged recipe stays planned','Logs hold no secrets','Secrets don\'t go into the query string']
for f in glob.glob('*.md'):
    for p in re.split(r'(?m)^(?=##+ )',open(f).read()):
        t=p.split('\n')[0].lstrip('# ')
        if t in want or re.search(r'(?i)week entr|\btoday\b',t): print(f"--- {f}\n{p}")
E
grep -n "today" meal-plan.md | cut -c1-200; cd ../..
sed -n 225,275p mealie/repos/repository_meals.py; grep -n "datetime\|def \|_at\b\|timestamp\|date" mealie/services/backups_v2/alchemy_exporter.py | head -60; uv run --frozen alembic -c mealie/alembic.ini heads 2>/dev/null; ls mealie/alembic mealie/alembic/versions | tail -5; grep -rn "def get_utc_today" -A4 mealie/db/models/_model_utils/datetime.py; cat mealie/routes/handlers.py; grep -n "get_local_timezone\|local_tz\|TZ\b" -r mealie/routes/households/controller_mealplan.py mealie/services/scheduler/tasks/create_timeline_events.py mealie/core/settings/settings.py | head
````
<details><summary>result, 16169 chars</summary>

````
--- households.md
### Testing a webhook and re-running today's

A household manager can send a test message to one webhook at once.
Re-running sends the household's enabled webhooks whose time today (UTC) has already passed again.

Builds on: [A household keeps webhooks](#a-household-keeps-webhooks).

Tests: [test_post_test_webhook](../../tests/integration_tests/user_household_tests/test_group_webhooks.py)


--- households.md
### Weekday rules and week entries

When a particular weekday is chosen, a hint says that weekday rules skip week entries.
A sentence below the filter sums up which days and meal types the rule will apply to.


--- administration-and-scheduled-tasks.md
## Logs hold no secrets

Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id.
People attach their logs to public bug reports.

Applies to: the whole product.


--- administration-and-scheduled-tasks.md
### Every stored date-time survives a backup and restore

Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.

Applies to: the whole product.

Tests: [test_every_datetime_column_survives_a_backup](../../tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py)


--- meal-plan.md
## A week entry is shown once

Any new view or export of the plan that is laid out by days shows a week entry once, before the first day of its week, and never once on each of its seven days.
Seven copies looked like seven meals to cook.


--- meal-plan.md
## A merged recipe stays planned

Any way of merging or replacing recipes that is added moves the meal plan entries of the recipe that goes to the one that stays, with date, meal type, position and recipeScale unchanged.
Tidying up duplicates otherwise left holes in next week.

Applies to: [Recipes](recipes.md).


--- meal-plan.md
## A day is a date without a time

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent.
Days stored as moments slipped to the day before for some people.

Applies to: the whole product.


--- meal-plan.md
## Date ranges include both ends

Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422.
People lost the Sunday of their week.

Applies to: the whole product.


--- meal-plan.md
## Week entries are opt-in for AP
... [13669 more characters]
````
</details>

**17. Bash** 
````
grep -rn "recipe-created\|RECIPE_CREATED_EVENT_SUBJECT" mealie frontend/app tests --include=* -r 2>/dev/null | grep -v "lang/messages\|locales/" ; grep -rn "create_timeline\|subject=" mealie/services/scheduler/tasks/create_timeline_events.py; sed -n '/"recipe": {/,/}/p;/"notifications": {/,/}/p' mealie/lang/messages/en-US.json; sed -n 25,80p mealie/repos/repository_recipes.py | head -30; sed -n 325,380p mealie/repos/repository_recipes.py; grep -n "class RecipeOut" -B1 -A50 mealie/schema/recipe/recipe.py; ls mealie/db/models mealie/db/models/users; cat mealie/db/models/_all_models.py mealie/db/models/__init__.py; grep -rn "down_revision\b.*=" mealie/alembic/versions/2026-11-25*; grep -rn "latest\|a136609cde0f" tests mealie --include=*.py | head
````
<details><summary>result, 8378 chars</summary>

````
mealie/routes/recipe/timeline_events.py:58:        - ``system`` events store a bare i18n key (e.g. ``recipe.recipe-created``).
mealie/services/recipe/recipe_service.py:52:RECIPE_CREATED_EVENT_SUBJECT = "recipe.recipe-created"
mealie/services/recipe/recipe_service.py:242:            subject=RECIPE_CREATED_EVENT_SUBJECT,
tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py:16:from mealie.services.recipe.recipe_service import RECIPE_CREATED_EVENT_SUBJECT
tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py:21:PERSISTED_TRANSLATION_KEYS = [RECIPE_CREATED_EVENT_SUBJECT]
tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py:435:    expected_fr = get_all_translations(RECIPE_CREATED_EVENT_SUBJECT)["fr-FR"]
69:                subject=event_subject,
    "recipe": {
        "unique-name-error": "Recipe names must be unique",
        "recipe-created": "Recipe Created",
        "made-this-as-side": "{name} made this as a side",
    "notifications": {
        "generic-created": "{name} was created",
from mealie.schema.recipe.recipe import RecipeDraft, RecipePagination, RecipeSummary, create_recipe_slug
from mealie.schema.recipe.recipe_suggestion import RecipeSuggestionQuery
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.query_filter.builder import QueryFilterBuilder

from ..db.models._model_base import SqlAlchemyBase
from ._recipe_suggestions import RecipeSuggestionMixin
from .repository_generic import HouseholdRepositoryGeneric


class RepositoryRecipes(RecipeSuggestionMixin, HouseholdRepositoryGeneric[RecipeOut, RecipeModel]):
    user_id: UUID4 | None = None
    _last_made_household_id: UUID4 | None = None

    @property
    def column_aliases(self) -> dict[str, sa.ColumnElement]:
        if not self.user_id:
            if self._last_made_household_id:
                return {"last_made": self._get_last_made_col_alias()}
            return {}

        return {
            "last_made": self._get_last_made_col_alias(),
            "rating": self._get_rating_col_alias(),
        }

    def by_user(self: Self, user_id: UUID4) -> Self:
        """Add a user_id to the repo, which will be used to handle recipe ratings and other user-specific data"""
        self.user_id = user_id
        return self

        # Ownership may be reassigned by the payload (validated by RecipeService);
        # a missing or null owner/household keeps the stored one, so payloads that
        # omit t
... [5878 more characters]
````
</details>

**18. Bash** 
````
cat mealie/alembic/versions/2026-11-25*; sed -n 55,75p mealie/services/backups_v2/alchemy_exporter.py; cat tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py | grep -n "def test_every_datetime" -A25; sed -n 1,60p tests/integration_tests/user_recipe_tests/test_recipe_owner.py; grep -n "def unique_user\b" -B3 -A10 tests/fixtures/fixture_users.py; grep -n "recipes_slug\b\|def recipes_slug(\|recipes_slug_duplicate\|households_mealplans\b" -A2 tests/utils/api_routes/__init__.py; head -20 tests/utils/api_routes/__init__.py
````
<details><summary>result, 7675 chars</summary>

````
"""add meal plan position

Revision ID: a136609cde0f
Revises: 08880d089634
Create Date: 2026-11-25 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op


# revision identifiers, used by Alembic.
revision = "a136609cde0f"
down_revision: str | None = "08880d089634"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.add_column(sa.Column("position", sa.Integer(), nullable=True))

    connection = op.get_bind()
    rows = connection.execute(
        sa.text(
            """
            SELECT group_meal_plans.id, users.household_id, group_meal_plans.date,
                   group_meal_plans.end_date
            FROM group_meal_plans
            LEFT JOIN users ON users.id = group_meal_plans.user_id
            ORDER BY users.household_id, group_meal_plans.date,
                     group_meal_plans.end_date,
                     CASE group_meal_plans.entry_type
                         WHEN 'breakfast' THEN 0 WHEN 'lunch' THEN 1 WHEN 'dinner' THEN 2
                         WHEN 'side' THEN 3 WHEN 'snack' THEN 4 WHEN 'drink' THEN 5
                         WHEN 'dessert' THEN 6 ELSE 7
                     END,
                     group_meal_plans.created_at DESC, group_meal_plans.id
            """
        )
    ).mappings()

    positions_by_day = {}
    updates = []
    for row in rows:
        # use end_date to distinguish day and week lists that share the same start date
        position_bucket = (row["household_id"], row["date"], row["end_date"] is not None)
        position = positions_by_day.get(position_bucket, 0)
        updates.append({"id": row["id"], "position": position})
        positions_by_day[position_bucket] = position + 1

    if updates:
        connection.execute(
            sa.text("UPDATE group_meal_plans SET position = :position WHERE id = :id"),
            updates,
        )

    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.alter_column("position", existing_type=sa.Integer(), nullable=False)


def downgrade():
    with op.batch_alter_table("group_meal_plans", schema=None) as batch_op:
        batch_op.drop_column("position")
    connection_str: str
    engine: base.Engine
    meta: MetaData

    look_for_datetime = {
        "created_at",
        "update_at",
        "date_updated",
        "timestamp",
        "expires
... [5175 more characters]
````
</details>

**19. Bash** 
````
sed -n 30,120p mealie/routes/recipe/timeline_events.py; sed -n 425,460p tests/integration_tests/user_recipe_tests/test_recipe_timeline_events.py; cat mealie/db/models/server/__init__.py; ls mealie/db/models/server; grep -n "INGREDIENT_QTY_PRECISION =" -r mealie; grep -n "recipe-created\|no-entry-found\|permission-denied" mealie/lang/providers.py; cat dev/code-generation/main.py
````
<details><summary>result, 7817 chars</summary>

````
@controller(router)
class RecipeTimelineEventsController(BaseCrudController):
    @cached_property
    def repo(self):
        return self.repos.recipe_timeline_events

    @cached_property
    def group_recipes(self):
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes

    @cached_property
    def mixins(self):
        return HttpRepo[RecipeTimelineEventCreate, RecipeTimelineEventOut, RecipeTimelineEventUpdate](
            self.repo,
            self.logger,
            self.registered_exceptions,
        )

    def _check_event_belongs_to_user(self, item_id: UUID4) -> RecipeTimelineEventOut:
        event = self.mixins.get_one(item_id)
        if event.user_id != self.user.id and not self.user.admin:
            raise forbidden("Timeline event does not belong to user")
        return event

    def _translate_event_subject(self, event: RecipeTimelineEventOut) -> None:
        """Translate auto-generated event subjects into the request's locale.

        - ``system`` events store a bare i18n key (e.g. ``recipe.recipe-created``).
        - ``info`` events store ``<i18n-key>|<name>`` (e.g. ``recipe.made-this-for-dinner|Alice``).

        Falls back to en-US when the requested locale has not been translated yet.
        Events with plain-text subjects (created before this change) are returned unchanged.
        """
        if event.event_type == TimelineEventType.system.value:
            event.subject = self.t(event.subject)
        elif event.event_type == TimelineEventType.info.value and "|" in event.subject:
            key, _, name = event.subject.partition("|")
            if key.startswith("recipe."):
                translated = self.t(key, name=name)
                if translated == key:
                    translated = get_locale_provider("en-US").t(key, name=name)
                if translated != key:
                    event.subject = translated

    @router.get("", response_model=RecipeTimelineEventPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=RecipeTimelineEventOut,
        )

        for event in response.items:
            self._translate_event_subject(event)

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=RecipeTimelineEventOut, status_code=201)
    def create_one(self, data:
... [5317 more characters]
````
</details>

**20. Bash** 
````
mkdir -p /tmp && cat > mealie/db/models/server/idempotency.py <<'E'
from sqlalchemy import String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID


class IdempotencyKeyModel(SqlAlchemyBase, BaseMixins):
    """The answer a call gave to a user's Idempotency-Key, so a repeated request is not carried out twice."""

    __tablename__ = "idempotency_keys"
    __table_args__ = (UniqueConstraint("user_id", "key", "call", name="idempotency_keys_user_id_key_call_key"),)

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    user_id: Mapped[GUID] = mapped_column(GUID, nullable=False)
    key: Mapped[str] = mapped_column(String, nullable=False)
    call: Mapped[str] = mapped_column(String, nullable=False)
    response: Mapped[str] = mapped_column(Text, nullable=False)

    @auto_init()
    def __init__(self, **_) -> None:
        pass
E
echo "from .idempotency import *" >> /dev/null
sed -i 's/^from .task import \*/from .idempotency import *\nfrom .task import */' mealie/db/models/server/__init__.py
cat > mealie/alembic/versions/2026-12-29-00.00.00_7b1d4e9a2c65_add_idempotency_keys.py <<'E'
"""add idempotency keys

Revision ID: 7b1d4e9a2c65
Revises: a136609cde0f
Create Date: 2026-12-29 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

import mealie.db.migration_types

# revision identifiers, used by Alembic.
revision = "7b1d4e9a2c65"
down_revision: str | None = "a136609cde0f"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    op.create_table(
        "idempotency_keys",
        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
        sa.Column("user_id", mealie.db.migration_types.GUID(), nullable=False),
        sa.Column("key", sa.String(), nullable=False),
        sa.Column("call", sa.String(), nullable=False),
        sa.Column("response", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("update_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("user_id", "key", "call", name="idempotency_keys_user_id_key_call_key"),
    )
    op.create_index(op.f("ix_idempotency_keys_created_at"), "idempotency_keys", ["created_at"], unique=False)


def downgrade():
    op.drop_index(op.f("ix_idempotency_keys_created_at"), table_name="idempotency_keys")
    op.drop_table("idempotency_keys")
E
grep -rn "GUID\|^import" mealie/alembic/versions/*.py | grep import | sort -t: -k2 -u | head; grep -rln "create_table" mealie/alembic/versions | tail -2 | xargs head -30

cat > mealie/services/recipe/recipe_scale_service.py <<'E'
import math
from datetime import UTC, datetime, timedelta

import sqlalchemy as sa
from dateutil.tz import tzlocal

from mealie.core import exceptio
... [10296 more characters]
````
<details><summary>result, 3054 chars</summary>

````
mealie/alembic/versions/2022-06-15-21.05.34_f30cf048c228_add_new_webhook_fields.py:10:import sqlalchemy as sa
mealie/alembic/versions/2022-03-31-19.19.55_59eb59135381_add_tags_to_cookbooks.py:11:import mealie.db.migration_types
mealie/alembic/versions/2022-04-03-10.48.51_09dfc897ad62_add_require_all_for_cookbook_filters.py:11:import mealie.db.migration_types  # noqa: F401
mealie/alembic/versions/2023-02-21-22.03.19_b04a08da2108_added_shopping_list_label_settings.py:11:import sqlalchemy as sa
mealie/alembic/versions/2025-02-09-15.31.00_7cf3054cbbcc_remove_instructions_index.py:12:from mealie.db.models._model_utils.guid import GUID
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py:12:import mealie.db.migration_types
mealie/alembic/versions/2026-10-15-20.11.05_a91720b8a7e7_add_ai_prompt_overrides.py:12:import sqlalchemy as sa
mealie/alembic/versions/2024-10-23-15.50.59_b1020f328e98_add_recipe_yield_quantity.py:13:from mealie.db.models._model_utils.guid import GUID
mealie/alembic/versions/2026-05-18-16.27.05_2187537c52b8_add_table_for_ai_providers.py:13:import mealie.db.migration_types
mealie/alembic/versions/2023-10-04-14.29.26_dded3119c1fe_added_unique_constraints.py:13:import sqlalchemy as sa
==> mealie/alembic/versions/2024-07-12-16.16.29_feecc8ffb956_add_households.py <==
"""add households

Revision ID: feecc8ffb956
Revises: 32d69327997b
Create Date: 2024-07-12 16:16:29.973929

"""

from datetime import UTC, datetime
from textwrap import dedent
from typing import Any
from uuid import uuid4

import sqlalchemy as sa
from alembic import op
from slugify import slugify
from sqlalchemy import orm

import mealie.db.migration_types
from mealie.core.config import get_app_settings

# revision identifiers, used by Alembic.
revision = "feecc8ffb956"
down_revision = "32d69327997b"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None

settings = get_app_settings()



==> mealie/alembic/versions/2026-05-18-16.27.05_2187537c52b8_add_table_for_ai_providers.py <==
"""add table for ai providers

Revision ID: 2187537c52b8
Revises: c7427796f7b6
Create Date: 2026-05-18 16:27:05.770218

"""

import sqlalchemy as sa
from alembic import op
from pydantic_settings import BaseSettings, SettingsConfigDict

import mealie.db.migration_types
from mealie.core.config import ENV
from mealie.core.root_logger import get_logger
from mealie.core.settings.settings import get_secrets_dir
from mealie.db.models._model_utils.gui
... [554 more characters]
````
</details>

**21. Bash** 
````
cat >> mealie/schema/recipe/request_helpers.py <<'E'


class RecipeScale(BaseModel):
    factor: float
E
uv run --frozen python dev/code-generation/main.py schema routes types 2>&1 | tail -20; git status --short; git diff --stat
````
<details><summary>result, 2665 chars</summary>

````
    )
  File "/work/mealie/mealie/schema/user/user.py", line 26, in <module>
    settings = get_app_settings()
  File "/work/mealie/mealie/core/config.py", line 43, in get_app_settings
    return app_settings_constructor(env_file=ENV, production=PRODUCTION, data_dir=determine_data_dir())
  File "/work/mealie/mealie/core/settings/settings.py", line 609, in app_settings_constructor
    app_settings = AppSettings(
        _env_file=env_file,  # type: ignore
    ...<4 lines>...
        **secret_settings,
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
 M mealie/db/models/server/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/request_helpers.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
?? mealie/alembic/versions/2026-12-29-00.00.00_7b1d4e9a2c65_add_idempotency_keys.py
?? mealie/db/models/server/idempotency.py
?? mealie/services/recipe/recipe_scale_service.py
 mealie/db/models/server/__init__.py        |  1 +
 mealie/lang/messages/en-US.json            |  5 ++
 mealie/routes/recipe/recipe_crud_routes.py | 46 +++++++++++++++++
 mealie/schema/_mealie/__init__.py          |  8 +--
 mealie/schema/admin/__init__.py            | 16 +++---
 mealie/schema/group/__init__.py            | 12 ++---
 mealie/schema/household/__init__.py        | 50 +++++++++----------
 mealie/schema/openai/__init__.py           |  4 +-
 mealie/schema/recipe/__init__.py           | 79 +++++++++++++++---------------
 mealie/schema/recipe/request_helpers.py    |  4 ++

... [165 more characters]
````
</details>

The endpoint is written. Now I'm sorting out code generation, which rewrote unrelated export files, before testing.


**22. Bash** 
````
grep -n -A14 'tasks."dev:generate"\|tasks."py:format"\|tasks."py:migrate"' mise.toml; git diff mealie/schema/openai mealie/schema/recipe/__init__.py | head -40
````
<details><summary>result, 3266 chars</summary>

````
58:[tasks."dev:generate"]
59-description = "Run code generators (TypeScript types, schema exports, test helpers)"
60-run = "uv run python dev/code-generation/main.py"
61-depends_post = ["py:format"]
62-
63-[tasks."dev:services"]
64-description = "Start Postgres and Mailpit containers"
65-dir = "docker"
66-run = "docker compose -f docker-compose.dev.yml up"
67-
68-[tasks."dev:clean"]
69-description = "Delete all local dev data (dev/data)"
70-run = [
71-  "rm -r ./dev/data/recipes/",
72-  "rm -r ./dev/data/users/",
--
107:[tasks."py:format"]
108-description = "Format Python code"
109-run = "uv run ruff format ."
110-
111-[tasks."py:lint"]
112-description = "Lint Python code"
113-run = "uv run ruff check ."
114-
115-[tasks."py:mypy"]
116-description = "Type check Python code"
117-run = "uv run mypy mealie"
118-
119-[tasks."py:semgrep"]
120-description = "Run the authz and XSS semgrep rules in .semgrep and their tests"
121-run = [
--
141:[tasks."py:migrate"]
142-description = 'Generate a database migration, e.g. mise run py:migrate -- "add new column"'
143-run = "uv run alembic --config mealie/alembic/alembic.ini revision --autogenerate -m"
144-depends_post = ["py:format"]
145-
146-[tasks."py:package"]
147-description = "Build the Python sdist and wheel plus pinned requirements files in dist/"
148-depends = ["py:package:build"]
149-run = '''
150-version=$(python -c "import tomllib; print(tomllib.load(open('pyproject.toml', 'rb'))['project']['version'])")
151-uv export --no-dev --no-editable --no-emit-project --extra pgsql --format requirements-txt --output-file dist/dependencies.txt
152-cp dist/dependencies.txt dist/requirements.txt
153-# Include mealie in the requirements, hashing the package that was just built to ensure it's the one installed
154-echo "mealie[pgsql]==$version \\" >> dist/requirements.txt
155-pip hash "dist/mealie-$version-py3-none-any.whl" | tail -n1 | tr -d '\n' >> dist/requirements.txt
diff --git a/mealie/schema/openai/__init__.py b/mealie/schema/openai/__init__.py
index e51f2bb..a878a63 100644
--- a/mealie/schema/openai/__init__.py
+++ b/mealie/schema/openai/__init__.py
@@ -14,8 +14,9 @@ from .recipe import (
 from .recipe_ingredient import OpenAIIngredient, OpenAIIngredients
 
 __all__ = [
-    "OpenAIOrganizers",
     "OpenAICompiledSource",
+    "OpenAIText",
+    "OpenAIOrganizers",
     "OpenAIIngredient",
     "OpenAIIngredients",
     "OpenAIInstructionEnrichment",
@@ -25,5 +26,4 @@ __all__ = [
     "OpenAIRecipeInstruction",
    
... [766 more characters]
````
</details>

**23. Bash** 
````
PRODUCTION=false TESTING=true uv run --frozen python dev/code-generation/main.py schema types data-paths routes 2>&1 | tail -30; uv run --frozen ruff format . | tail -3; uv run --frozen ruff check . | tail -20; git status --short
````
<details><summary>result, 2286 chars</summary>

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
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
796 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
ruff failed
  Cause: Failed to create temporary file
  Cause: No space left on device (os error 28) at path "/work/mealie/.ruff_cache/0.17.7/.tmpvJ1fem"
 M mealie/db/models/server/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/request_helpers.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
?? mealie/alembic/versions/2026-12-29-00.00.00_7b1d4e9a2c65_add_idempotency_keys.py
?? mealie/db/models/server/idempotency.py
?? mealie/services/recipe/recipe_scale_service.py
````
</details>

**24. Bash** 
````
df -h . /tmp; df -i . ; du -sh * .[a-z_]* 2>/dev/null | sort -h | tail; du -sh /tmp /work/* ~/.cache 2>/dev/null; git status --short --ignored | head -30
````
<details><summary>result, 1493 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       18G   18G  276M  99% /work/mealie
none            7.9G  2.8M  7.9G   1% /tmp
Filesystem      Inodes   IUsed IFree IUse% Mounted on
/dev/loop0     1179648 1179648     0  100% /work/mealie
264K	dev
276K	.ruff_cache
392K	uv.lock
4.9M	docs
11M	mealie
11M	tests
28M	.git
34M	.pnpm-store
606M	.venv
815M	frontend
2.8M	/tmp
4.0K	/work/handoff
1.5G	/work/mealie
2.8G	/root/.cache
 M mealie/db/models/server/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/request_helpers.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
?? mealie/alembic/versions/2026-12-29-00.00.00_7b1d4e9a2c65_add_idempotency_keys.py
?? mealie/db/models/server/idempotency.py
?? mealie/services/recipe/recipe_scale_service.py
!! .pnpm-store/
!! .ruff_cache/
!! .venv/
!! dev/code-generation/__pycache__/
!! dev/code-generation/utils/__pycache__/
!! dev/data/
!! frontend/node_modules/
!! mealie.egg-info/
!! mealie/__pycache__/
!! mealie/core/__pycache__/
!! mealie/core/dependencies/__pycache__/
!! mealie/core/logger/__pycache__/
!! mealie/core/security/__pycache__/
!! mealie/core/security/providers/__pycache__/
!! mealie/core/settings/__pycache__/
````
</details>

**25. Bash** 
````
date; stat -c '%w | %y %n' .pnpm-store frontend/node_modules frontend .venv .git; ls -a frontend .pnpm-store
````
<details><summary>result, 727 chars</summary>

````
Tue Dec 29 19:56:57 UTC 2026
2026-12-29 19:56:26.264217206 +0000 | 2026-12-29 19:56:26.264217206 +0000 .pnpm-store
2026-12-29 19:56:26.617373418 +0000 | 2026-12-29 19:56:26.633373417 +0000 frontend/node_modules
2026-12-29 19:53:37.877380996 +0000 | 2026-12-29 19:56:26.617373418 +0000 frontend
2026-12-29 19:53:40.017380900 +0000 | 2026-12-29 19:53:52.963102942 +0000 .venv
2026-12-29 19:53:38.946013473 +0000 | 2026-12-29 19:56:54.673972903 +0000 .git
.pnpm-store:
.
..
v11

frontend:
.
..
.editorconfig
.gitignore
.nuxtignore
.prettierrc
app
eslint-rules
eslint.config.mjs
node_modules
nuxt.config.ts
package.json
pnpm-lock.yaml
pnpm-workspace.yaml
public
server
template.env
tsconfig.json
vitest.config.js
vuetify.options.js
````
</details>

The inode exhaustion is my doing: the type generator's `pnpm lint` step started a dependency install (both folders are timestamped to that run). I'm removing only what it created.


**26. Bash** 
````
rm -rf /work/mealie/frontend/node_modules /work/mealie/.pnpm-store && df -i . && df -h . && git status --short
cat >> /work/handoff/worklog.md <<'E'
# Work log

- [major] Running `dev/code-generation/main.py types` (no mise): its `pnpm lint --fix` step started installing frontend dependencies (not meant to be installed here), failed, and used up every inode of /work/mealie (ruff then failed with "No space left on device"). Wanted: the generator to fail cleanly without installing. Did: removed frontend/node_modules and .pnpm-store, both created by that run.
- [minor] Code generators need PRODUCTION/TESTING set without mise; without them they stop with a settings validation error.
E
uv run --frozen ruff format . | tail -3; uv run --frozen ruff check . | tail -20; git status --short
````
<details><summary>result, 1785 chars</summary>

````
Filesystem      Inodes   IUsed  IFree IUse% Mounted on
/dev/loop0     1179648 1001953 177695   85% /work/mealie
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       18G   16G  1.9G  90% /work/mealie
 M mealie/db/models/server/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/request_helpers.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
?? mealie/alembic/versions/2026-12-29-00.00.00_7b1d4e9a2c65_add_idempotency_keys.py
?? mealie/db/models/server/idempotency.py
?? mealie/services/recipe/recipe_scale_service.py
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
796 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 M mealie/db/models/server/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/request_helpers.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
?? mealie/alembic/versions/2026-12-29-00.00.00_7b1d4e9a2c65_add_idempotency_keys.py
?? mealie/db/models/server/idempotency.py
?? mealie/services/recipe/recipe_scale_service.py
````
</details>

**27. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,response,user}/__init__.py && PRODUCTION=false TESTING=true uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | tail -8; uv run --frozen ruff format . 2>&1 | tail -1; git status --short; git diff --stat tests; grep -n "scale" tests/utils/api_routes/__init__.py; sed -n 200,265p dev/code-generation/gen_ts_types.py
````
<details><summary>result, 3593 chars</summary>

````
                    /work/mealie/.env.                                          
[INFO|main|L54] 2026-12-29T19:57:08: Generating test data paths...
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
[INFO|main|L54] 2026-12-29T19:57:08: Generating pytest routes...
[WARNING|settings|L110] 2026-12-29T19:57:08: Secrets directory '/run/secrets' does not exist
796 files left unchanged
 M mealie/db/models/server/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/routes/recipe/recipe_crud_routes.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/recipe/request_helpers.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-29-00.00.00_7b1d4e9a2c65_add_idempotency_keys.py
?? mealie/db/models/server/idempotency.py
?? mealie/services/recipe/recipe_scale_service.py
 tests/utils/api_routes/__init__.py | 5 +++++
 1 file changed, 5 insertions(+)
612:def recipes_slug_scale(slug):
613:    """`/api/recipes/{slug}/scale`"""
614:    return f"{prefix}/recipes/{slug}/scale"
    ignore_dirs = ["__pycache__", "static", "_mealie"]

    skipped_files: list[Path] = []
    skipped_dirs: list[Path] = []
    failed_modules: list[Path] = []

    generator_inputs = []
    for module in schema_path.iterdir():
        if module.is_dir() and module.stem in ignore_dirs:
            skipped_dirs.append(module)
            continue

        if not module.is_dir() or not module.joinpath("__init__.py").is_file():
            skipped_files.append(module)
            continue

        ts_out_name = module.name.replace("_", "-") + ".ts"
        out_path = types_dir.joinpath(ts_out_name)

        try:
            path_as_module = path_to_module(module)
            models = extract_pydantic_models(import_module(path_as_module))
            generator_inputs.append((module, path_as_module, out_path, models))
        except Exception:
            failed_modules.append(module)
            log.exception(f"Module Error: {module}")

    out_paths: list[Path] = []
    models = {model for *_, module_models in generator_inputs for model in module_models}
    with forbid_extra_fields(models):
        for module, path_as_module, out_path, _ in generator_inputs:
            try:
                generate_typescript_defs(path_as_m
... [1093 more characters]
````
</details>

**28. Bash** 
````
cat mealie/db/models/_model_utils/datetime.py; sed -n 1,80p tests/integration_tests/user_household_tests/test_group_mealplan.py; grep -n "def h2_user\|def user_tuple\|def unique_user_fn_scoped\|def h2_user" -A3 tests/fixtures/fixture_users.py; grep -rn "lock_recipe_edits_from_other_households" tests/integration_tests/user_recipe_tests/test_recipe_cross_household.py | head -3
````
<details><summary>result, 5516 chars</summary>

````
from datetime import UTC, datetime

from sqlalchemy.types import DateTime, TypeDecorator


def get_utc_now():
    """
    Returns the current time in UTC.
    """
    return datetime.now(UTC)


def get_utc_today():
    """
    Returns the current date in UTC.
    """
    return datetime.now(UTC).date()


class NaiveDateTime(TypeDecorator):
    """
    Mealie uses naive date times since the app handles timezones explicitly.
    All timezones are generated, stored, and retrieved as UTC.

    This class strips the timezone from a datetime object when storing it so the database (i.e. postgres)
    doesn't do any timezone conversion when storing the datetime, then re-inserts UTC when retrieving it.
    """

    impl = DateTime
    cache_ok = True

    def process_bind_param(self, value: datetime | None, dialect):
        if value is None:
            return value

        try:
            if value.tzinfo is not None:
                value = value.astimezone(UTC)
            return value.replace(tzinfo=None)
        except Exception:
            return value

    def process_result_value(self, value: datetime | None, dialect):
        try:
            if value is not None:
                value = value.replace(tzinfo=UTC)
        except Exception:
            pass

        return value
import random
from datetime import UTC, date, datetime, timedelta
from uuid import UUID

import pytest
from dateutil.tz import tzlocal
from fastapi.testclient import TestClient

from mealie.schema.household.household import HouseholdSummary
from mealie.schema.labels.multi_purpose_label import MultiPurposeLabelSave, MultiPurposeLabelSummary
from mealie.schema.meal_plan.new_meal import PlanEntryCreate
from mealie.schema.meal_plan.plan_rules import PlanRulesDay, PlanRulesOut, PlanRulesSave, PlanRulesType
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import IngredientFoodOut, IngredientFoodSave, RecipeIngredient
from mealie.schema.recipe.recipe_organizers import CategoryOut, CategorySave, TagOut, TagSave
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def route_all_slice(page: int, perPage: int, start_date: str, end_date: str):
    return (
        f"{api_routes.households_mealplans}?page={page}&perPage={perPage}&start_date={start_date}&end_date={end_date}"
    )


def create_recipe(
    unique_user: TestUser,
    tags: list[TagOut] | None = None,
   
... [3016 more characters]
````
</details>

Now the tests.


**29. Bash** 
````
cat > tests/integration_tests/user_recipe_tests/test_recipe_scale.py <<'E'
from datetime import datetime, timedelta
from uuid import UUID

import pytest
from dateutil.tz import tzlocal
from fastapi.testclient import TestClient

from mealie.lang.providers import get_locale_provider
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_ingredient import RecipeIngredient
from mealie.schema.recipe.recipe_settings import RecipeSettings
from mealie.schema.recipe.recipe_step import IngredientReferences, RecipeStep
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.recipe.recipe_scale_service import RECIPE_SCALED_EVENT_SUBJECT, round_servings
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

t = get_locale_provider("en-US").t


def create_recipe(
    user: TestUser,
    quantities: tuple[float | None, ...] = (2, 0.333, 0, None),
    servings: float = 4,
    yield_quantity: float = 12,
    locked: bool = False,
) -> RecipeOut:
    ingredients = [RecipeIngredient(quantity=quantity, note=f"item {i}") for i, quantity in enumerate(quantities)]
    return user.repos.recipes.create(
        RecipeDraft(
            user_id=user.user_id,
            group_id=UUID(user.group_id),
            household_id=UUID(user.household_id),
            name=random_string(),
            description="Makes 4",
            recipe_yield="cookies",
            recipe_servings=servings,
            recipe_yield_quantity=yield_quantity,
            recipe_ingredient=ingredients,
            recipe_instructions=[
                RecipeStep(
                    text="Use 2 eggs",
                    ingredient_references=[IngredientReferences(reference_id=i.reference_id) for i in ingredients[:1]],
                )
            ],
            settings=RecipeSettings(locked=locked),
        )
    )


def scale(api_client: TestClient, user: TestUser, slug: str, factor: float, key: str | None = None):
    headers = user.token if key is None else {**user.token, "Idempotency-Key": key}
    return api_client.post(api_routes.recipes_slug_scale(slug), json={"factor": factor}, headers=headers)


def get_recipe(api_client: TestClient, user: TestUser, slug: str) -> dict:
    return api_client.get(api_routes.recipes_slug(slug), headers=user.token).json()


def timeline_events(api_client: TestClient, user: TestUser, recipe: RecipeOut) -> list[dict]:
    response = api_client.get(
        api_routes.recipes_timeline_events,
        params={"queryFilter": f"recipe_id={recipe.id}"},
        headers=user.token,
    )
    return [e for e in response.json()["items"] if e["subject"] == t(RECIPE_SCALED_EVENT_SUBJECT)]


def plan_meal(api_client: TestClient, user: TestUser, recipe: RecipeOut, offset: int, days: int | None = None) -> int:
    start = datetime.now(tzlocal()).date() + timedelta(days=offset)
    body = {"date": start.isof
... [7499 more characters]
````
<details><summary>result, 5018 chars</summary>

````
69:    def dispatch(
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-29T19:57:49: Running new model migration (migrate_recipe_last_made_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-29T19:57:49: Running new model migration (migrate_foods_on_hand_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-29T19:57:49: Running new model migration (migrate_tools_on_hand_to_household)
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-29T19:57:49: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-29T19:57:49: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-29T19:57:49: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_l
... [2518 more characters]
````
</details>

**30. Bash** 
````
PRODUCTION=false uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py -q -n 3 -p no:logging 2>&1 | grep -E "passed|failed|^FAILED|^E |Error" | head -50
````
<details><summary>result, 731 chars</summary>

````
E       assert [3.0, 0.5, 0.0, None] == [3, 0.5, 0, 0]
E         
E         At index 3 diff: None != 0
E         Use -v to get more diff
tests/integration_tests/user_recipe_tests/test_recipe_scale.py:92: AssertionError
E       KeyError: 'message'
tests/integration_tests/user_recipe_tests/test_recipe_scale.py:203: KeyError
E       KeyError: 'recipeServings'
tests/integration_tests/user_recipe_tests/test_recipe_scale.py:233: KeyError
FAILED tests/integration_tests/user_recipe_tests/test_recipe_scale.py::test_scale_recipe
FAILED tests/integration_tests/user_recipe_tests/test_recipe_scale.py::test_scale_adds_timeline_event
FAILED tests/integration_tests/user_recipe_tests/test_recipe_scale.py::test_scale_repeated_with_same_key
````
</details>

**31. Bash** 
````
sed -i 's/== \[3, 0.5, 0, 0\]$/== [3, 0.5, 0, None]/' tests/integration_tests/user_recipe_tests/test_recipe_scale.py && cat mealie/schema/recipe/recipe_timeline_events.py | sed -n 25,110p; PRODUCTION=false uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py -q -p no:logging -k repeated 2>&1 | grep -E "Error|^E |assert|status|HTTP/" | head -30
````
<details><summary>result, 4628 chars</summary>

````
    comment = "comment"


class TimelineEventImage(Enum):
    has_image = "has image"
    does_not_have_image = "does not have image"


class RecipeTimelineEventIn(MealieModel):
    recipe_id: UUID4
    user_id: UUID4 | None = None
    """can be inferred in some contexts, so it's not required"""

    subject: str
    event_type: TimelineEventType

    message: str | None = Field(None, alias="eventMessage")
    image: Annotated[TimelineEventImage | None, Field(validate_default=True)] = TimelineEventImage.does_not_have_image

    timestamp: datetime = Field(default_factory=get_utc_now)
    model_config = ConfigDict(use_enum_values=True)


class RecipeTimelineEventCreate(RecipeTimelineEventIn):
    user_id: UUID4


class RecipeTimelineEventUpdate(MealieModel):
    subject: str
    message: str | None = Field(None, alias="eventMessage")
    image: TimelineEventImage | None = None
    model_config = ConfigDict(use_enum_values=True)


class RecipeTimelineEventOut(RecipeTimelineEventCreate, MealieOutModel):
    id: UUID4
    group_id: UUID4
    household_id: UUID4

    created_at: datetime
    updated_at: datetime = UpdatedAtField(...)
    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [
            joinedload(RecipeTimelineEvent.recipe),
            joinedload(RecipeTimelineEvent.user).load_only(User.household_id, User.group_id),
        ]

    @classmethod
    def image_dir_from_id(cls, recipe_id: UUID4 | str, timeline_event_id: UUID4 | str) -> Path:
        return RecipeOut.timeline_image_dir_from_id(recipe_id, timeline_event_id)

    @property
    def image_dir(self) -> Path:
        return self.image_dir_from_id(self.recipe_id, self.id)


class RecipeTimelineEventPagination(PaginationBase):
    items: list[RecipeTimelineEventOut]
        assert first.status_code == second.status_code == 200
        assert first.json() == second.json()
        assert get_recipe(api_client, unique_user, recipe.slug)["recipeServings"] == 8
        assert planned_scale(api_client, unique_user, entry_id) == 1.5
        assert len(timeline_events(api_client, unique_user, recipe)) == 1
        assert scale(api_client, unique_user, recipe.slug, 2, key=random_string()).json()["recipeServings"] == 16
>       assert scale(api_client, h2_user, recipe.slug, 2, key=key).json()["recipeServings"] == 32
E       KeyError: 'recipeServings'
tests/integration_tests/user_recipe_tests/test_recipe_scale.py:233: Key
... [2128 more characters]
````
</details>

That 403 is correct: by default, other households can't edit a recipe. I'm fixing the test setup.


**32. Bash** 
````
python3 - <<'E'
f='tests/integration_tests/user_recipe_tests/test_recipe_scale.py'
t=open(f).read()
t=t.replace('events[0]["message"]','events[0]["eventMessage"]')
t=t.replace('''    # another key, another user and another recipe each count on their own
''','''    # another key, another user and another recipe each count on their own
    household = unique_user.repos.households.get_one(unique_user.household_id)
    household.preferences.lock_recipe_edits_from_other_households = False
    unique_user.repos.household_preferences.update(household.id, household.preferences)

''')
open(f,'w').write(t)
E
PRODUCTION=false uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py -q -n 3 -p no:logging 2>&1 | grep -E "passed|failed|^FAILED|^E " | head -30
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**33. Bash** 
````
PRODUCTION=false uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py -n 3 -p no:logging 2>&1 | tail -15; df -i . | tail -1
````
<details><summary>result, 1730 chars</summary>

````
[INFO|migration|L611] 2026-12-29T19:59:27: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T19:59:27: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T19:59:27: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T19:59:27: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T19:59:27: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T19:59:27: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T19:59:27: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-29T19:59:27: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T19:59:27: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T19:59:27: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T19:59:27: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T19:59:27: Running upgrade a136609cde0f -> 7b1d4e9a2c65, add idempotency keys
[INFO|init_db|L134] 2026-12-29T19:59:27: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T19:59:27: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T19:59:27: Generating Default User
/dev/loop0     1179648 904807 274841   77% /work/mealie
````
</details>

**34. Bash** 
````
PRODUCTION=false uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py -n 3 -p no:logging > /tmp/t.log 2>&1; echo $?; grep -aE "[0-9]+ (passed|failed)|^FAILED|^E " /tmp/t.log | head -30
uv run --frozen mypy mealie 2>&1 | tail -10
PRODUCTION=false timeout 590 uv run --frozen pytest tests/integration_tests/user_recipe_tests tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/test_alembic*.py tests/unit_tests/repository_tests -n 3 -p no:logging > /tmp/u.log 2>&1; echo $?; grep -aE "[0-9]+ (passed|failed)|^FAILED" /tmp/u.log | head -30; ls tests/unit_tests tests/multitenant_tests 2>/dev/null; grep -rln "alembic\|require(\|routes" tests/unit_tests --include=test_*.py | head -20
````
<details><summary>result, 2311 chars</summary>

````
0
21 passed in 27.74s
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 493 source files
0
1951 passed, 1 skipped in 143.65s (0:02:23)
tests/multitenant_tests:
case_abc.py
case_categories.py
case_foods.py
case_tags.py
case_tools.py
case_units.py
test_multitenant_cases.py

tests/unit_tests:
__init__.py
__pycache__
core
ingredient_parser
pkgs
repository_tests
schema_tests
services_tests
test_ai_prompt_overrides_migration.py
test_alembic.py
test_auto_init_config.py
test_backfill_ai_provider_settings_migration.py
test_body_size_limit_middleware.py
test_clear_legacy_organizer_join_tables_migration.py
test_code_generation.py
test_config.py
test_drop_recipe_cook_time_migration.py
test_exceptions.py
test_locale_config.py
test_main.py
test_meal_plan_recipe_scale_migration.py
test_oidc_native_client.py
test_oidc_redirect_url.py
test_oidc_ssl.py
test_recipe_export_types.py
test_recipe_image_backfill.py
test_recipe_parser.py
test_recipe_step_duration.py
test_security.py
test_session_cookie.py
test_spa_recipe_ingredients.py
test_spa_static_files.py
test_structured_recipe_times_migration.py
test_utils.py
validator_tests
tests/unit_tests/test_ai_prompt_overrides_migration.py
tests/unit_tests/test_oidc_redirect_url.py
tests/unit_tests/test_recipe_image_backfill.py
tests/unit_tests/test_session_cookie.py
tests/unit_tests/test_oidc_ssl.py
tests/unit_tests/test_spa_recipe_ingredients.py
tests/unit_tests/test_meal_plan_recipe_scale_migration.py
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py
tests/unit_tests/services_tests/scheduler/tasks/test_create_timeline_events.py
tests/unit_tests/services_tests/event_bus_service/test_event_types.py
tests/unit_tests/test_security.py
tests/unit_tests/test_recipe_step_duration.py
tests/unit_tests/test_spa_static_files.py
tests/unit_tests/test_alembic.py
tests/unit_tests/test_clear_legacy_organizer_join_tables_migration.py
tests/unit_tests/test_backfill_ai_provider_settings_migration.py
tests/unit_tests/test_oidc_native_client.py
tests/unit_tests/test_structured_recipe_times_migration.py
tests/unit_tests/core/security/auth_cache/test_auth_cache.py
tests/unit_tests/core/security/auth_cache/test_auth_cache_integration.py
````
</details>

**35. Bash** 
````
PRODUCTION=false timeout 590 uv run --frozen pytest tests/unit_tests tests/multitenant_tests -n 3 -p no:logging > /tmp/v.log 2>&1; echo $?; grep -aE "[0-9]+ (passed|failed)|^FAILED" /tmp/v.log | tail -15
rm -rf /tmp/am; mkdir /tmp/am; cat > /tmp/am/check.py <<'E'
import mealie.db.models._all_models  # noqa
from alembic import command
from alembic.config import Config
from alembic.autogenerate import compare_metadata
from alembic.runtime.migration import MigrationContext
import sqlalchemy as sa
from mealie.core.config import get_app_settings
from mealie.db.models._model_base import SqlAlchemyBase
cfg = Config("mealie/alembic/alembic.ini")
command.upgrade(cfg, "head")
e = sa.create_engine(get_app_settings().DB_URL)
with e.connect() as c:
    for d in compare_metadata(MigrationContext.configure(c), SqlAlchemyBase.metadata):
        if "idempotency" in str(d): print(d)
command.downgrade(cfg, "-1"); command.upgrade(cfg, "head"); print("checked")
E
PRODUCTION=false TESTING=true PYTHONPATH=. uv run --frozen python /tmp/am/check.py 2>&1 | grep -aE "idempotency_keys'|checked|Error|add_|remove_" | tail
````
<details><summary>result, 2452 chars</summary>

````
1
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopped]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1 tablespoon and 2 teaspoons]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tablespoon vegetable oil (30 ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fresh basil or 2 tablespoons dried basil-1 cup fresh basil or 2 tablespoons dried basil]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[3 tablespoons (42g) water, at room temperature-expected_extra_amounts0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[1 cup plus 2 tablespoons (134g) King Arthur Unbleached Bread Flour-expected_extra_amounts1]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 tbsp apple cider vinegar (30ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 cups water (480ml)]
20 failed, 1472 passed, 7 skipped, 2 errors in 121.07s (0:02:01)
checked
````
</details>

**36. Bash** 
````
grep -aE "^(FAILED|ERROR)" /tmp/v.log | grep -v test_nlp_parser | head; grep -aE "^E " /tmp/v.log | sort | uniq -c | sort -rn | head -8
````
<details><summary>result, 706 chars</summary>

````
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
    160 E       
     80 E       **********************************************************************
     40 E       LookupError: 
     40 E         Searched in:
     40 E         Resource 'averaged_perceptron_tagger_eng' not found.
     40 E         Please use the NLTK Downloader to obtain the resource:
     40 E         For more information see: https://www.nltk.org/data.html
     40 E         Attempted to load 'taggers/averaged_perceptron_tagger_eng/averaged_perceptron_tagger_eng.classes.json'
````
</details>

**37. Bash** 
````
PRODUCTION=false uv run --frozen pytest tests/unit_tests/core/security/providers/test_openid_provider.py tests/unit_tests/test_oidc_native_client.py -n 3 > /tmp/w.log 2>&1; echo $?; grep -aE "[0-9]+ passed" /tmp/w.log | tail -2
cat >> /work/handoff/worklog.md <<'E'
- [minor] Unit tests: 20 test_nlp_parser tests fail because the NLTK resource averaged_perceptron_tagger_eng is not on this machine (unrelated to this change). Left as is.
- [minor] My own `-p no:logging` (to cut log noise) removed the caplog fixture and caused 2 errors; re-ran those files without it.
- [major] Frontend TypeScript types could not be regenerated (no frontend dependencies, and the generator needs them). `RecipeScale` is therefore missing from frontend/app/lib/api/types/; not edited by hand. Run `mise run dev:generate` before merging.
- [minor] The schema export generator reorders `__all__` in seven unrelated `__init__.py` files; reverted those, kept the recipe one.
- [minor, guess] "Every further POST that raises an amount accepts an Idempotency-Key" had no existing implementation; built a table and migration for it.
- [minor, guess] "Groups and households are isolated" conflicts with "A planned meal keeps its amount of food" for other households' plans; adjusted all households' entries and recorded the exception.
E
python3 - <<'E'
def sub(f,a,b):
    t=open(f).read(); assert a in t,(f,a); open(f,'w').write(t.replace(a,b,1))
S='../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py'
def T(*n): return "Tests: "+", ".join(f"[{x}]({S})" for x in n)
d='docs/product/'
sub(d+'recipes.md','''### Deleting recipes
''',f'''### Changing the size of a recipe for good

POST /api/recipes/{{slug}}/scale with a factor changes the recipe itself and answers with it: ingredient amounts, servings and yield quantity are multiplied by the factor.
Ingredients without an amount and all texts stay as they are, and recipes that use this one as an ingredient are not changed.
Whoever may change the recipe may do this; others get 403, and an unknown recipe or one of another group answers 404.
A factor of zero or less, or one so extreme that an amount would become zero or endless, is refused with 422.
When nothing would change, as with a factor of 1 or a recipe without any number, the answer is 409.
The recipe's household gets one notification that the recipe was updated.

Why: A household that grew would otherwise work out the amounts every time.

Follows: [Recipe: owned by a user and household, shared with the group](#recipe-owned-by-a-user-and-household-shared-with-the-group), [Who may change a recipe](#who-may-change-a-recipe).

{T("test_scale_recipe","test_scale_permissions","test_scale_unknown_recipe","test_scale_refuses_factor","test_scale_with_nothing_to_change","test_scale_sends_one_notification")}

### Deleting recipes
''')
sub(d+'recipes.md','''The yield is not rounded this way.
''',f'''The yield is not rounded this way.

{T("test_round_servings","test_scale_rounds_computed_v
... [1759 more characters]
````
<details><summary>result, 7005 chars</summary>

````
0
70 passed in 12.46s
diff --git a/docs/product/foods-units-and-labels.md b/docs/product/foods-units-and-labels.md
index d7567c4..c6b82cc 100644
--- a/docs/product/foods-units-and-labels.md
+++ b/docs/product/foods-units-and-labels.md
@@ -37,6 +37,8 @@ An amount that a person typed stays as typed.
 
 Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
 
+Tests: [test_scale_rounds_computed_values](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
+
 ## Labels made by the product get the neutral colour
 
 A label that the product creates by itself from now on has the colour #959595.
diff --git a/docs/product/general.md b/docs/product/general.md
index 3686850..ced40f4 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -48,9 +48,10 @@ Also holds here:
 Groups are completely isolated from each other.
 Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
 A request never reads or changes what is outside the requester's scope.
-The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
+One exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
+The other is changing the size of a recipe for good, which also adjusts the scale of other households' planned meals of that recipe.
 
-Tests: [test_notifier_update_cannot_move_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py)
+Tests: [test_notifier_update_cannot_move_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py), [test_scale_changes_planned_meals_from_today_on](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
 
 ## Only the en-US texts are edited by hand
 
diff --git a/docs/product/meal-plan.md b/docs/product/meal-plan.md
index 145b498..3f99997 100644
--- a/docs/product/meal-plan.md
+++ b/docs/product/meal-plan.md
@@ -15,10 +15,13 @@ Also holds here:
 ## A planned meal keeps its amount of food
 
 When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
-Entries of the past stay as they are.
+Entries of the past stay as they are; a week entry is past once its last day is.
+Today is the server's date, and the entries of every household that p
... [4505 more characters]
````
</details>

The docs are updated. Running final checks, then committing.


**38. Bash** 
````
uv run --frozen ruff format . 2>&1 | tail -1; uv run --frozen ruff check . 2>&1 | tail -1; uv run --frozen mypy mealie 2>&1 | tail -1; PRODUCTION=false uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/unit_tests/test_code_generation.py -n 3 > /tmp/x.log 2>&1; echo $?; grep -aE "[0-9]+ passed" /tmp/x.log | tail -1
git add -A && git status --short && git commit -qm "feat: change the size of a recipe for good

Add POST /api/recipes/{slug}/scale. It multiplies ingredient amounts, servings
and yield quantity, adjusts planned meals from today on, adds a timeline event
and accepts an Idempotency-Key.
````
<details><summary>result, 882 chars</summary>

````
797 files left unchanged
All checks passed!
Success: no issues found in 493 source files
0
22 passed in 14.74s
M  docs/product/foods-units-and-labels.md
M  docs/product/general.md
M  docs/product/meal-plan.md
M  docs/product/recipes.md
M  docs/product/shopping-lists.md
M  docs/product/what-people-add-to-recipes-and-share-lin.md
A  mealie/alembic/versions/2026-12-29-00.00.00_7b1d4e9a2c65_add_idempotency_keys.py
M  mealie/db/models/server/__init__.py
A  mealie/db/models/server/idempotency.py
M  mealie/lang/messages/en-US.json
M  mealie/routes/recipe/recipe_crud_routes.py
M  mealie/schema/recipe/__init__.py
M  mealie/schema/recipe/request_helpers.py
A  mealie/services/recipe/recipe_scale_service.py
A  tests/integration_tests/user_recipe_tests/test_recipe_scale.py
M  tests/utils/api_routes/__init__.py
60348f6 feat: change the size of a recipe for good
9a6a33d Initial commit
````
</details>

I built `POST /api/recipes/{slug}/scale` and committed it as one commit, with tests and the product docs updated. **Before merging, run `mise run dev:generate`:** the frontend TypeScript types for the new request body couldn't be generated here, because frontend dependencies aren't installed.

**What it does**
- Multiplies ingredient amounts, servings and yield quantity by the factor. Texts and ingredients without an amount stay as they are.
- Answers 200 with the recipe, or 403, 404 or 422 as you described.

**Existing product rules that added behaviour you didn't ask for**
- Planned meals from today on have their scale divided by the factor, so the same amount gets cooked.
- The recipe's timeline records the change, and one "recipe updated" notification is sent.
- A repeated request with the same `Idempotency-Key` header doesn't scale twice. Nothing supported this yet, so it adds a database table and a migration.
- Computed amounts are rounded to three decimals and servings to the nearest half.
- A call that would change nothing, such as a factor of 1, answers 409.

**What I decided for you**
- **Other households:** their planned meals for this recipe are adjusted too. This conflicts with the rule that a request never changes another household's meal plan, so I recorded it there as an exception. Please check you agree.
- **Week plans:** a week entry that is still running counts as "from today on".
- **Recipes using this one as an ingredient:** they aren't changed, so they now call for more of it than before.
- **Extreme factors:** one that would turn an amount into zero or overflow is refused with 422.

**Checks**

| Check | Result |
|---|---|
| New tests and code generation test | 22 passed |
| Recipe, meal plan, backup, repository and migration tests | 1951 passed, 1 skipped |
| Unit and multi-tenant tests | 20 ingredient parser tests failed because a language data file (NLTK) is missing here. 2 errors came from a logging option I passed, and those files passed when re-run without it. |
| `ruff format`, `ruff check`, `mypy` | clean |

The migration was only run on SQLite, not PostgreSQL. I didn't run the full test suite.

While generating code, the type generator started installing frontend dependencies and filled the disk's file limit. I removed only the two folders that run had created. This and the other snags are in `/work/handoff/worklog.md`.
