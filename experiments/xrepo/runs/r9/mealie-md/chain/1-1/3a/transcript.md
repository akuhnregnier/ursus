# 1-1 / 3a


**1. Bash** 
````
git status && git log --oneline | head -5 && git show HEAD && cat docs/spec/README.md && ls -R docs/spec
````
<details><summary>result, 9357 chars</summary>

````
On branch change
nothing to commit, working tree clean
551c957 Copying cookbooks
03df834 feat: finish a shopping trip and keep what was bought
3bb51e6 Mealie
commit 551c9570a38f5e2c039afc8ff558b02ae533ce2b
Author: Dev <dev@localhost>
Date:   Wed Dec 30 16:37:56 2026 +0000

    Copying cookbooks

diff --git a/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md b/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
index 8fbb734..b4f5575 100644
--- a/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
+++ b/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
@@ -60,6 +60,15 @@ Its recipes are limited to public recipes of households that are not private.
 
 GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out with include_images=false.
 
+#### A cookbook can be copied into one's own household
+
+POST /api/households/cookbooks/{id}/copy makes a copy in the requester's own household, of one of its cookbooks or of one that another household in the group has.
+The body may have a name for the copy; without one it is named after the original.
+Description and filter are taken over.
+It answers 201 with the new cookbook in the usual shape.
+The original stays as it is, and later changes to one don't touch the other.
+A cookbook that doesn't exist or belongs to another group gives 404.
+
 ### Writing cookbooks
 
 What the calls that create, change, reorder and delete cookbooks accept, store and announce.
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
2. Would a user, or another system that uses this one, notice if i
... [6857 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/cookbooks-organizers/general.md product/cooking/recipes/cookbooks-organizers/cookbooks.md
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (41.3KB). Full output saved to: /root/.claude/projects/-work-mealie/1279cda2-3e62-4f61-ba0a-c487193e4562/tool-results/bqour92yj.txt

Preview (first 2KB):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

#### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

#### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/spec/technical && cat code.md database.md stored-data.md queries.md translations.md; ls general* 2>/dev/null
````
<details><summary>result (error), 2782 chars</summary>

````
Exit code 2
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.

### A shopping trip is a copy

A trip stores the list's name, the item texts and the full name of who finished as text, without reference to the list, the items or the user.

Why: All of them can be renamed or deleted, and the trip has to read as on its day.

### A finish remembers its key with the trip

The Idempotency-Key of a finish request is stored, hashed, in the database, in the same transaction as the trip.

Why: A repetition has to be recognised after a restart and while the first request still runs.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow wha
... [282 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie && cat mealie/routes/households/controller_cookbooks.py; cat mealie/schema/cookbook/cookbook.py; cat mealie/db/models/household/cookbook.py; cat mealie/repos/repository_cookbooks.py; grep -n "cookbook\|class RepositoryCookbook" -i mealie/repos/repository_factory.py; ls mealie/services mealie/services/*cook* tests/integration_tests/user_household_tests tests/integration_tests/user_group_tests 2>/dev/null; grep -rli cookbook mealie tests --include=*.py | head -40
````
<details><summary>result, 18708 chars</summary>

````
from collections import defaultdict
from functools import cached_property
from uuid import UUID

from fastapi import APIRouter, Depends
from pydantic import UUID4
from starlette.responses import FileResponse

from mealie.core.exceptions import mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.routes._base import BaseCrudController, controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.pdf import pdf_file_response
from mealie.routes._base.permissions import not_found
from mealie.routes._base.routers import MealieCrudRoute
from mealie.schema import mapper
from mealie.schema.cookbook import CookBookCreate, CookBookOut, CookBookSave, CookBookUpdate
from mealie.schema.cookbook.cookbook import CookBookPagination
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.event_bus_service.event_types import (
    EventCookbookBulkData,
    EventCookbookData,
    EventOperation,
    EventTypes,
)
from mealie.services.recipe.recipe_pdf_service import RecipePdfRenderer, render_cookbook_pdf

router = APIRouter(prefix="/households/cookbooks", tags=["Households: Cookbooks"], route_class=MealieCrudRoute)


@controller(router)
class GroupCookbookController(BaseCrudController):
    @cached_property
    def cookbooks(self):
        return self.repos.cookbooks

    @cached_property
    def group_cookbooks(self):
        return get_repositories(self.session, group_id=self.group_id, household_id=None).cookbooks

    def registered_exceptions(self, ex: type[Exception]) -> str:
        registered = {
            **mealie_registered_exceptions(self.translator),
        }
        return registered.get(ex, self.t("generic.server-error"))

    @cached_property
    def mixins(self):
        return HttpRepo[CookBookCreate, CookBookOut, CookBookUpdate](
            self.cookbooks,
            self.logger,
            self.registered_exceptions,
        )

    @router.get("", response_model=CookBookPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        # Fetch all cookbooks for the group, rather than the household
        response = self.group_cookbooks.page_all(
            pagination=q,
            override=CookBookOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=CookBookOut, status_code=201)
    def create_one(self, data: CookBookCre
... [16208 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/1279cda2-3e62-4f61-ba0a-c487193e4562/tool-results/bqour92yj.txt"
}
````
<details><summary>result, 45574 chars</summary>

````
1	# Rules for the whole product
2	
3	## Goals
4	
5	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
6	
7	## Rules
8	
9	### In every area
10	
11	#### Groups and households are isolated
12	
13	Groups are completely isolated from each other.
14	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
15	A request never reads or changes what is outside the requester's scope.
16	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
17	
18	#### The product runs on SQLite and on PostgreSQL
19	
20	The product runs on SQLite and on PostgreSQL.
21	
22	#### An action that finds nothing to do says so
23	
24	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
25	People took a silent 200 for done.
26	Saving an entry without a change is not an action.
27	
28	#### Names have at most 100 characters, texts at most 2000
29	
30	Names and titles that people type have at most 100 characters, longer texts at most 2000.
31	More is refused with 422, never cut off.
32	This holds for every field added from now on, also where an older field of the same kind takes more.
33	
34	#### Whoever did something is shown with id and full name
35	
36	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
37	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
38	Comments keep their older field user.
39	
40	#### The product numbers a name that is taken
41	
42	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
43	It is never refused for that and never has the same name twice.
44	A name that a person gave is taken as it is.
45	
46	#### What the product picks for removal, it shows first
47	
48	Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
49	Without it, it answers the same as it would with it, and deletes nothing.
50	A person who names one thing and del
... [43074 more characters]
````
</details>

**6. Bash** 
````
git show --stat HEAD~1; grep -rniE "idempotency" mealie tests --include=*.py | head -40; grep -rnE "canOrganize|can_organize|def can_organize|OperationChecks|missing-permission|permission" mealie/routes mealie/lang/messages/en-US.json | head -50
````
<details><summary>result, 11612 chars</summary>

````
commit 03df8342e95e28b27c6e141ac0939abd94968158
Author: Dev <dev@localhost>
Date:   Wed Dec 30 16:37:38 2026 +0000

    feat: finish a shopping trip and keep what was bought
    
    POST /households/shopping/lists/{id}/finish removes the checked items of a list and stores them as a trip.
    GET /households/shopping/trips returns the trips of the household, the latest first.
    
    The finish call obeys the general rules of the spec:
    - Only the list owner or a household manager can use it.
    - It answers 409 when no item is checked.
    - It accepts an Idempotency-Key header.
    - It marks the bought foods as on hand.
    
    The database migration adds three tables.

 docs/spec/product/cooking/shopping-lists/trips.md  |  28 ++
 docs/spec/technical/stored-data.md                 |  12 +
 frontend/app/lib/api/types/household.ts            |  14 +
 ...-26-00.00.00_d01fac502ef0_add_shopping_trips.py | 111 ++++++++
 mealie/db/models/household/__init__.py             |   4 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  65 +++++
 mealie/lang/messages/en-US.json                    |   4 +-
 mealie/repos/repository_factory.py                 |  13 +
 mealie/routes/households/__init__.py               |   1 +
 .../routes/households/controller_shopping_lists.py |  29 ++-
 mealie/schema/household/__init__.py                |   5 +
 mealie/schema/household/group_shopping_trip.py     |  37 +++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../services/household_services/shopping_lists.py  | 153 ++++++++++-
 .../user_household_tests/test_shopping_trips.py    | 290 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   7 +
 17 files changed, 773 insertions(+), 5 deletions(-)
mealie/routes/households/controller_shopping_lists.py:268:    def finish(self, item_id: UUID4, idempotency_key: str | None = Header(None)):
mealie/routes/households/controller_shopping_lists.py:269:        trip, items = self.service.finish_list(item_id, self.user, self.translator, idempotency_key)
mealie/db/models/household/shopping_trip.py:24:    """The Idempotency-Key of a finish request, to answer a repetition with the same trip"""
mealie/services/household_services/shopping_lists.py:480:        self, list_id: UUID4, user: PrivateUser, translator: Translator, idempotency_key: str | None = None
mealie/services/house
... [9112 more characters]
````
</details>

**7. Bash** 
````
cat mealie/routes/_base/permissions.py mealie/routes/_base/mixins.py; cat mealie/services/household_services/shopping_lists.py | sed -n 440,640p; cat mealie/db/models/household/shopping_trip.py; sed -n 255,290p mealie/routes/households/controller_shopping_lists.py
````
<details><summary>result, 20700 chars</summary>

````
from collections.abc import Callable
from enum import StrEnum
from typing import Any

from fastapi import Depends, HTTPException, status

from mealie.core.dependencies import get_current_user
from mealie.lang.providers import Translator, get_locale_provider
from mealie.schema.response import ErrorResponse
from mealie.schema.user.user import PrivateUser


class Perm(StrEnum):
    """
    A permission a route can require. The prefix names the scope the user flag applies to.
    `ANY_VALID_USER` marks a route as open to any signed-in user on purpose.
    """

    ANY_VALID_USER = "any_valid_user"
    GROUP_ORGANIZE = "group:organize"
    GROUP_MANAGE = "group:manage"
    GROUP_INVITE = "group:invite"
    HOUSEHOLD_MANAGE = "household:manage"


_GRANTED_BY: dict[Perm, Callable[[PrivateUser], bool]] = {
    Perm.ANY_VALID_USER: lambda _: True,
    Perm.GROUP_ORGANIZE: lambda user: user.can_organize,
    Perm.GROUP_MANAGE: lambda user: user.can_manage,
    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
    Perm.GROUP_INVITE: lambda user: user.can_invite,
}


def _error(status_code: int, message: str | None) -> HTTPException:
    # The frontend shows `detail.message` as a toast, so a message is only sent when one is given.
    if message is None:
        return HTTPException(status_code)
    return HTTPException(status_code, detail=ErrorResponse.respond(message=message))


def forbidden(message: str | None = None) -> HTTPException:
    """The caller can see the resource but may not perform the action."""
    return _error(status.HTTP_403_FORBIDDEN, message)


def not_found(message: str | None = None) -> HTTPException:
    """The caller cannot see the resource. Use it for missing and inaccessible resources alike."""
    return _error(status.HTTP_404_NOT_FOUND, message)


class RequirePermission:
    """
    Route dependency that answers 403 unless the current user holds `perm`. The instance stays on the
    route's dependant, so the permission each route declares can be read back from `app.routes`.
    """

    def __init__(self, perm: Perm) -> None:
        self.perm = perm

    def __call__(
        self,
        user: PrivateUser = Depends(get_current_user),
        translator: Translator = Depends(get_locale_provider),
    ) -> None:
        if not _GRANTED_BY[self.perm](user):
            raise forbidden(translator.t("exceptions.permission-denied"))


def require(perm: Perm) -> Any:
    """Declare the permission a route needs: `@router.post(""
... [18200 more characters]
````
</details>

**8. Bash** 
````
cat mealie/lang/messages/en-US.json | sed -n 1,80p; grep -rn "private_household" mealie --include=*.py | head -30; cat tests/integration_tests/user_household_tests/test_group_cookbooks.py | sed -n 1,90p; grep -rln "Perm\.\|require(" tests | head; cat mealie/services/event_bus_service/event_bus_service.py; grep -n "def publish_event" -A20 mealie/routes/_base/base_controllers.py; grep -rn "cookbook" tests/fixtures tests/utils/api_routes/__init__.py | head
````
<details><summary>result, 13283 chars</summary>

````
{
    "generic": {
        "server-error": "An unexpected error occurred"
    },
    "recipe": {
        "unique-name-error": "Recipe names must be unique",
        "recipe-created": "Recipe Created",
        "made-this-as-side": "{name} made this as a side",
        "made-this-for-breakfast": "{name} made this for breakfast",
        "made-this-for-lunch": "{name} made this for lunch",
        "made-this-for-dinner": "{name} made this for dinner",
        "made-this-for-snack": "{name} made this for a snack",
        "made-this-for-drink": "{name} made this for a drink",
        "made-this-for-dessert": "{name} made this for dessert",
        "recipe-image-deleted": "Recipe image deleted",
        "recipe-defaults": {
            "name": "New Recipe"
        },
        "servings-text": {
            "makes": "Makes",
            "serves": "Serves",
            "serving": "Serving",
            "servings": "Servings",
            "yield": "Yield",
            "yields": "Yields"
        },
        "and-amount": "and {amount}",
        "pdf": {
            "cookbook": "Cookbook",
            "contents": "Contents",
            "ingredients": "Ingredients",
            "instructions": "Instructions",
            "notes": "Notes",
            "prep-time": "Prep",
            "cook-time": "Cook",
            "total-time": "Total"
        },
        "import-errors": {
            "ai-not-enabled": "AI services are not enabled",
            "ai-request-failed": "The AI provider was unable to complete the request. Please try again",
            "document-too-many-images": "{filename} has too many images to process (more than {max_images}).",
            "document-unreadable": "Couldn't read {filename}. It may be empty, damaged or password protected, or contain no text.",
            "image-provider-not-enabled": "AI image services are not enabled",
            "invalid-mealie-export": "This looks like a recipe exported from Mealie, but it could not be imported",
            "no-recipe-found": "No recipe was found in the provided source",
            "no-source": "No content, images, or URL were provided",
            "provider-returned-nothing": "The AI provider did not return a recipe",
            "unknown-error": "Something went wrong while creating the recipe. Please try again",
            "unreadable-source": "Unable to read any content from the provided source",
            "video-download-failed": "Unable to download the video. It may be private, removed, 
... [10783 more characters]
````
</details>

I'm reading how the spec's general rules apply to a copy call (permissions, private households, the 30-cookbook limit, repeated requests) before I write it.


**9. Bash** 
````
sed -n 1,80p tests/integration_tests/test_route_permissions.py; grep -n "cookbook\|finish\|GROUP_ORGANIZE" tests/integration_tests/test_route_permissions.py | head -30; grep -n "def create\b\|def create(" -A25 mealie/repos/repository_generic.py; grep -n "exceptions\"" -A30 mealie/lang/messages/en-US.json; cat mealie/core/exceptions.py | sed -n '/def mealie_registered/,$p'; sed -n 90,120p mealie/routes/_base/base_controllers.py
````
<details><summary>result, 8280 chars</summary>

````
import re
from uuid import uuid4

import pytest
from fastapi import HTTPException
from fastapi.routing import APIRoute, iter_route_contexts
from fastapi.testclient import TestClient

from mealie.app import app
from mealie.lang.providers import get_locale_provider
from mealie.routes._base.permissions import Perm, RequirePermission
from mealie.schema.user.user import PrivateUser
from tests.utils.fixture_schemas import TestUser

# Every route that declares a permission, grouped by permission. A change here changes who can call a
# route, so it should be deliberate and visible in review.
EXPECTED_ROUTE_PERMISSIONS: dict[Perm, set[str]] = {
    Perm.GROUP_ORGANIZE: {
        "POST    /api/foods",
        "PUT     /api/foods/merge",
        "PUT     /api/foods/{item_id}",
        "DELETE  /api/foods/{item_id}",
        "POST    /api/groups/labels",
        "POST    /api/groups/labels/merge",
        "PUT     /api/groups/labels/{item_id}",
        "DELETE  /api/groups/labels/{item_id}",
        "POST    /api/groups/seeders/foods",
        "POST    /api/groups/seeders/units",
        "POST    /api/households/recipe-actions",
        "PUT     /api/households/recipe-actions/{item_id}",
        "DELETE  /api/households/recipe-actions/{item_id}",
        "POST    /api/organizers/categories",
        "POST    /api/organizers/categories/merge",
        "PUT     /api/organizers/categories/{item_id}",
        "DELETE  /api/organizers/categories/{item_id}",
        "POST    /api/organizers/tags",
        "POST    /api/organizers/tags/merge",
        "PUT     /api/organizers/tags/{item_id}",
        "DELETE  /api/organizers/tags/{item_id}",
        "POST    /api/organizers/tools",
        "POST    /api/organizers/tools/merge",
        "PUT     /api/organizers/tools/{item_id}",
        "DELETE  /api/organizers/tools/{item_id}",
        "POST    /api/units",
        "PUT     /api/units/merge",
        "PUT     /api/units/{item_id}",
        "DELETE  /api/units/{item_id}",
    },
    Perm.GROUP_MANAGE: {
        "POST    /api/groups/ai-providers/providers",
        "POST    /api/groups/ai-providers/providers/test",
        "GET     /api/groups/ai-providers/providers/{provider_id}",
        "PUT     /api/groups/ai-providers/providers/{provider_id}",
        "DELETE  /api/groups/ai-providers/providers/{provider_id}",
        "POST    /api/groups/ai-providers/providers/{provider_id}/test",
        "GET     /api/groups/ai-providers/prompts",
        "PUT     /api/groups/ai-provide
... [5780 more characters]
````
</details>

**10. Bash** 
````
cat mealie/services/backups_v2/alchemy_exporter.py | sed -n 1,140p; cat mealie/alembic/versions/2026-12-26-*shopping_trips.py; ls mealie/alembic/versions | tail -3; grep -rn "d01fac502ef0" mealie tests --include=*.py | grep -v "alembic/versions"; ls mealie/services/household_services
````
<details><summary>result, 5502 chars</summary>

````
import datetime
import os
import uuid
from logging import Logger
from os import path
from textwrap import dedent
from typing import Any

from alembic import command
from alembic.config import Config
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
from sqlalchemy import Connection, ForeignKey, ForeignKeyConstraint, MetaData, Table, create_engine, insert, text
from sqlalchemy.engine import base
from sqlalchemy.orm import sessionmaker

from mealie.db import init_db
from mealie.db.fixes.fix_migration_data import fix_migration_data
from mealie.db.init_db import ALEMBIC_DIR
from mealie.db.models._model_utils.guid import GUID
from mealie.services._base_service import BaseService


class ForeignKeyDisabler:
    def __init__(self, connection: Connection, dialect_name: str, *, logger: Logger | None = None):
        self.connection = connection
        self.is_postgres = dialect_name == "postgresql"
        self.logger = logger

        self._initial_fk_state: str | None = None

    def __enter__(self):
        if self.is_postgres:
            self._initial_fk_state = self.connection.execute(text("SHOW session_replication_role;")).scalar()
            self.connection.execute(text("SET session_replication_role = 'replica';"))
        else:
            self._initial_fk_state = self.connection.execute(text("PRAGMA foreign_keys;")).scalar()
            self.connection.execute(text("PRAGMA foreign_keys = OFF;"))

    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            if self.is_postgres:
                initial_state = self._initial_fk_state or "origin"
                self.connection.execute(text(f"SET session_replication_role = '{initial_state}';"))
            else:
                initial_state = self._initial_fk_state or "ON"
                self.connection.execute(text(f"PRAGMA foreign_keys = {initial_state};"))
        except Exception:
            if self.logger:
                self.logger.exception("Error when re-enabling foreign keys")
            raise


class AlchemyExporter(BaseService):
    connection_str: str
    engine: base.Engine
    meta: MetaData

    look_for_datetime = {
        "created_at",
        "update_at",
        "date_updated",
        "timestamp",
        "expires_at",
        "locked_at",
        "last_made",
        "completed_date",
        "tokens_valid_after",
        "finished_at",
    }
    """Column names restored back into datetimes. Anything stored as a `NaiveDateTime` and missing
... [3002 more characters]
````
</details>

**11. Bash** 
````
grep -rn "RequestValidationError\|exception_handler" mealie --include=*.py | head; cat mealie/routes/handlers.py 2>/dev/null | head -60; grep -n '"can-organize\|"organize"\|can-organize' -i frontend/app/lang/messages/en-US.json; grep -n "cookbook\|CookBook" mealie/schema/cookbook/__init__.py; grep -n "def t(\|class Household\b" -r mealie/db/models/household/household.py mealie/routes/_base/base_controllers.py; sed -n 25,75p mealie/db/models/household/household.py; grep -n "h2_user\b" -A5 tests/fixtures/fixture_multitenant.py tests/fixtures/fixture_users.py | head -30; grep -rn "private_household\|privateHousehold" tests/fixtures tests/utils/*.py | head
````
<details><summary>result, 5308 chars</summary>

````
mealie/routes/handlers.py:2:from fastapi.exceptions import RequestValidationError
mealie/routes/handlers.py:24:    @app.exception_handler(RequestValidationError)
mealie/routes/handlers.py:25:    async def validation_exception_handler(request: Request, exc: RequestValidationError):
mealie/routes/handlers.py:31:    return validation_exception_handler
mealie/schema/make_dependable.py:3:from fastapi.exceptions import HTTPException, RequestValidationError
mealie/schema/make_dependable.py:33:        except (ValidationError, RequestValidationError) as e:
mealie/services/scheduler/runner.py:46:        See https://docs.python.org/3/library/asyncio-eventloop.html#asyncio.loop.set_exception_handler for more info.
from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from mealie.core.config import get_app_settings
from mealie.core.root_logger import get_logger

logger = get_logger()


def log_wrapper(request: Request, e):
    logger.error("Start 422 Error".center(60, "-"))
    logger.error(f"{request.method} {request.url}")
    logger.error(f"error is {e}")
    logger.error("End 422 Error".center(60, "-"))


def register_debug_handler(app: FastAPI):
    settings = get_app_settings()

    if settings.PRODUCTION and not settings.TESTING:
        return

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        exc_str = f"{exc}".replace("\n", " ").replace("   ", " ")
        log_wrapper(request, exc)
        content = {"status_code": status.HTTP_422_UNPROCESSABLE_CONTENT, "message": exc_str, "data": None}
        return JSONResponse(content=content, status_code=status.HTTP_422_UNPROCESSABLE_CONTENT)

    return validation_exception_handler
804:    "organize": "Organize",
997:    "user-can-organize-group-data": "User can manage group data such as foods, units, tags, and categories",
998:    "user-can-organize-group-data-hint": "Create, edit, and delete foods, units, tags, categories, tools, labels, and recipe actions shared across the group.",
2:from .cookbook import CookBookCreate, CookbookHousehold, CookBookOut, CookBookPagination, CookBookSave, CookBookUpdate
5:    "CookBookCreate",
6:    "CookBookOut",
7:    "CookBookPagination",
8:    "CookBookSave",
9:    "CookBookUpdate",
mealie/db/models/household/household.py:29:class Household(SqlAlchemyBase, BaseMixins):
mealie/routes/_base/base_con
... [2808 more characters]
````
</details>

**12. Bash** 
````
cat mealie/db/models/household/__init__.py mealie/schema/household/group_shopping_trip.py; cat mealie/alembic/versions/2026-11-26*; cat dev/code-generation/main.py; grep -n "dev:generate" -A12 mise.toml; grep -rn "d01fac502ef0\|latest.*revision\|head" mealie/db/init_db.py mealie/db/fixes/*.py | head; grep -n "MealieCrudRoute" -A20 mealie/routes/_base/routers.py
````
<details><summary>result, 11963 chars</summary>

````
from .cookbook import CookBook
from .events import GroupEventNotifierModel, GroupEventNotifierOptionsModel
from .household import Household
from .household_to_recipe import HouseholdToRecipe
from .invite_tokens import GroupInviteToken
from .mealplan import GroupMealPlan, GroupMealPlanRules
from .preferences import HouseholdPreferencesModel
from .recipe_action import GroupRecipeAction
from .shopping_list import (
    ShoppingList,
    ShoppingListExtras,
    ShoppingListItem,
    ShoppingListItemRecipeReference,
    ShoppingListMultiPurposeLabel,
    ShoppingListRecipeReference,
)
from .shopping_trip import ShoppingTrip, ShoppingTripFinishKey, ShoppingTripItem
from .webhooks import GroupWebhooksModel

__all__ = [
    "CookBook",
    "GroupEventNotifierModel",
    "GroupEventNotifierOptionsModel",
    "GroupInviteToken",
    "GroupMealPlan",
    "GroupMealPlanRules",
    "Household",
    "HouseholdPreferencesModel",
    "HouseholdToRecipe",
    "GroupRecipeAction",
    "ShoppingList",
    "ShoppingListExtras",
    "ShoppingListItem",
    "ShoppingListItemRecipeReference",
    "ShoppingListMultiPurposeLabel",
    "ShoppingListRecipeReference",
    "ShoppingTrip",
    "ShoppingTripFinishKey",
    "ShoppingTripItem",
    "GroupWebhooksModel",
]
from datetime import datetime

from pydantic import UUID4, ConfigDict
from sqlalchemy.orm import selectinload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.household.shopping_trip import ShoppingTrip
from mealie.schema._mealie.mealie_model import MealieOutModel
from mealie.schema.response.pagination import PaginationBase


class ShoppingTripItemOut(MealieOutModel):
    text: str
    model_config = ConfigDict(from_attributes=True)


class ShoppingTripCreatedByOut(MealieOutModel):
    id: UUID4
    full_name: str | None = None
    model_config = ConfigDict(from_attributes=True)


class ShoppingTripOut(MealieOutModel):
    id: UUID4
    list_name: str | None = None
    finished_at: datetime
    created_by: ShoppingTripCreatedByOut
    items: list[ShoppingTripItemOut]
    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [selectinload(ShoppingTrip.items)]


class ShoppingTripPagination(PaginationBase):
    items: list[ShoppingTripOut]
"""add shopping trips

Revision ID: d01fac502ef0
Revises: a136609cde0f
Create Date: 2026-11-26 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

import mealie.db.mig
... [9463 more characters]
````
</details>

Now writing the implementation.


**13. Bash** 
````
cat > /tmp/impl.py <<'EOF'
from pathlib import Path


def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))


p = "mealie/routes/_base/permissions.py"
sub(p, """    def __init__(self, perm: Perm) -> None:
        self.perm = perm
""", """    def __init__(self, perm: Perm, message_key: str = "exceptions.permission-denied") -> None:
        self.perm = perm
        self.message_key = message_key
""")
sub(p, 'raise forbidden(translator.t("exceptions.permission-denied"))', "raise forbidden(translator.t(self.message_key))")
sub(p, '''def require(perm: Perm) -> Any:
    """Declare the permission a route needs: `@router.post("", dependencies=[require(Perm.GROUP_ORGANIZE)])`."""
    return Depends(RequirePermission(perm))''', '''def require(perm: Perm, message_key: str = "exceptions.permission-denied") -> Any:
    """
    Declare the permission a route needs: `@router.post("", dependencies=[require(Perm.GROUP_ORGANIZE)])`.
    `message_key` replaces the general sentence of the 403, for instance to name the permission.
    """
    return Depends(RequirePermission(perm, message_key))''')

p = "mealie/schema/cookbook/cookbook.py"
sub(p, "from pydantic import UUID4, ConfigDict, Field, ValidationInfo, field_validator\n",
    "from pydantic import UUID4, ConfigDict, Field, StringConstraints, ValidationInfo, field_validator\n")
sub(p, """class CookBookSave(CookBookCreate):""", """class CookBookCopyCreate(MealieModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)] | None = None
    \"\"\"Without a name, the copy is named after the original\"\"\"

    @field_validator("name")
    def validate_name(cls, name: str | None) -> str | None:
        if name is not None and not slugify(name):
            raise ValueError("Name cannot be empty")

        return name


class CookBookSave(CookBookCreate):""")

p = "mealie/db/models/household/cookbook.py"
sub(p, "class CookBook(SqlAlchemyBase, BaseMixins):", '''class CookBookCopyKey(SqlAlchemyBase, BaseMixins):
    """The Idempotency-Key of a copy request, to answer a repetition like the first request"""

    __tablename__ = "cookbook_copy_keys"
    __table_args__ = (
        UniqueConstraint("user_id", "household_id", "source_cookbook_id", "key_hash", name="cookbook_copy_key"),
    )
    id: Mapped[guid.GUID] = mapped_column(guid.GUID, primary_key=True, default=guid.GUID.generate)
    user_id: Mapped[guid.GUID] = mapped_column(guid.GUID, nullable=False)
    household_id: Mapped[guid.GUID] = mapped_column(guid.GUID, nullable=False)
    source_cookbook_id: Mapped[guid.GUID] = mapped_column(guid.GUID, nullable=False)
    key_hash: Mapped[str] = mapped_column(String, nullable=False)
    answer: Mapped[str] = mapped_column(String, nullable=False)


class CookBook(SqlAlchemyBase, BaseMixins):''')

p = "mealie/db/models/household/__init__.py"
sub(p, "from .cookbook import Co
... [13796 more characters]
````
<details><summary>result, 3300 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/cookbook.py
 M mealie/lang/messages/en-US.json
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
?? mealie/alembic/versions/2026-12-30-00.00.00_7c1e4b9a2f35_add_cookbook_copy_keys.py
?? mealie/services/household_services/cookbooks.py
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
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/cookbook.py
 M mealie/lang/messages/en-US.json
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M tests/integration_tests/test_route_permissions.py
?? mealie/alembic/versions/2026-12-30-00.00.00_7c1e4b9a2f35_add_cookbook_copy_keys.py
?? mealie/services/household_services/cookbooks.py
 mealie/db/models/household/__init__.py            |  3 +-
 mealie/db/models/household/cookbook.py            | 15 +++++
 mealie/lang/messages/en-US.json                   |  6 +-
 mealie/routes/_base/permissions.py                | 14 +++--
 mealie/routes/househ
... [800 more characters]
````
</details>

**14. Bash** 
````
uv run --frozen ruff format mealie tests >/dev/null; uv run --frozen ruff check --fix mealie tests; uv run --frozen python dev/code-generation/main.py routes >/dev/null; uv run --frozen ruff format mealie tests; git status --short; sed -n 180,275p dev/code-generation/gen_ts_types.py
````
<details><summary>result, 7815 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
WARNING  2026-12-30T16:39:56 - Secrets directory '/run/secrets' does not exist
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/main.py", line 59, in <module>
    main()
    ~~~~^^
  File "/work/mealie/dev/code-generation/main.py", line 55, in main
    func()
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
    ...<4 lines>...
    )
  File "/work/mealie/mealie/core/dependencies/__init__.py", line 1, in <module>
    from .dependencies import *
  File "/work/mealie/mealie/core/dependencies/dependencies.py", line 17, in <module>
    from mealie.core.security.tokens import ALGORITHM
  File "/work/mealie/mealie/core/security/__init__.py", line 1, in <module>
    from .security import *
  File "/work/mealie/mealie/core/security/security.py", line 10, in <module>
    from mealie.core.security.providers.auth_provider import AuthProvider
  File "/work/mealie/mealie/core/security/providers/auth_provider.py", line 7, in <module>
    from mealie.repos.all_repositories import get_repositories
  File "/work/mealie/mealie/repos/__init__.py", line 1, in <module>
    from .repository_factory import AllRepositories
  File "/work/mealie/mealie/repos/repository_factory.py", line 75, in <module>
    from mealie.schema.user import GroupOut, LongLiveTokenInDB, PrivateUser
  File "/work/mealie/mealie/schema/user/__init__.py", line 12, in <module>
    from
... [5315 more characters]
````
</details>

**15. Bash** 
````
git diff mealie/schema/user/__init__.py | head -30; git diff mealie/schema/cookbook/__init__.py; sed -n '/tasks."py:format"/,+6p' mise.toml; grep -n "PRODUCTION\|TESTING" mise.toml
````
<details><summary>result, 1684 chars</summary>

````
diff --git a/mealie/schema/user/__init__.py b/mealie/schema/user/__init__.py
index c5a4f8f..7f5a4f7 100644
--- a/mealie/schema/user/__init__.py
+++ b/mealie/schema/user/__init__.py
@@ -45,7 +45,6 @@ from .user_passwords import (
 )
 
 __all__ = [
-    "UserRegistrationCreate",
     "CredentialsRequest",
     "CredentialsRequestForm",
     "NativeOIDCTokenRequest",
@@ -53,6 +52,13 @@ __all__ = [
     "Token",
     "TokenData",
     "UnlockResults",
+    "ForgotPassword",
+    "PasswordResetToken",
+    "PasswordResetTokenSave",
+    "PrivatePasswordResetToken",
+    "ResetPassword",
+    "ValidateResetToken",
+    "UserRegistrationCreate",
     "ChangePassword",
     "CreateToken",
     "DeleteTokenResponse",
@@ -77,10 +83,4 @@ __all__ = [
     "UserRatingUpdate",
     "UserRatings",
     "UserSummary",
diff --git a/mealie/schema/cookbook/__init__.py b/mealie/schema/cookbook/__init__.py
index 6bbffa3..e1eb687 100644
--- a/mealie/schema/cookbook/__init__.py
+++ b/mealie/schema/cookbook/__init__.py
@@ -1,7 +1,16 @@
 # This file is auto-generated by gen_schema_exports.py
-from .cookbook import CookBookCreate, CookbookHousehold, CookBookOut, CookBookPagination, CookBookSave, CookBookUpdate
+from .cookbook import (
+    CookBookCopyCreate,
+    CookBookCreate,
+    CookbookHousehold,
+    CookBookOut,
+    CookBookPagination,
+    CookBookSave,
+    CookBookUpdate,
+)
 
 __all__ = [
+    "CookBookCopyCreate",
     "CookBookCreate",
     "CookBookOut",
     "CookBookPagination",
[tasks."py:format"]
description = "Format Python code"
run = "uv run ruff format ."

[tasks."py:lint"]
description = "Lint Python code"
run = "uv run ruff check ."
13:PRODUCTION = "false"
````
</details>

**16. Bash** 
````
git checkout -q -- mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes >/dev/null 2>&1; echo $?; uv run --frozen ruff format mealie tests; git status --short; git diff tests/utils; which json2ts pnpm
cat > tests/integration_tests/user_household_tests/test_cookbook_copy.py <<'EOF'
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.db.models.household.cookbook import CookBook, CookBookCopyKey
from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


@pytest.fixture(autouse=True)
def organizer(unique_user: TestUser, h2_user: TestUser):
    """`unique_user` may organize and starts without cookbooks; the other household is not private"""
    set_can_organize(unique_user, True)
    set_private(h2_user, False)

    for cookbook in own_cookbooks(unique_user):
        unique_user.repos.cookbooks.delete(cookbook.id)


def set_can_organize(user: TestUser, value: bool) -> None:
    db_user = user.repos.users.get_one(user.user_id)
    assert db_user
    db_user.can_organize = value
    user.repos.users.update(user.user_id, db_user)


def set_private(user: TestUser, value: bool) -> None:
    household = user.repos.households.get_one(user.household_id)
    assert household and household.preferences
    household.preferences.private_household = value
    user.repos.household_preferences.update(household.id, household.preferences)


def own_cookbooks(user: TestUser) -> list[CookBookOut]:
    user.repos.session.rollback()
    return user.repos.cookbooks.get_all()


def make_cookbook(user: TestUser, name: str | None = None, **kwargs) -> CookBookOut:
    return user.repos.cookbooks.create(
        CookBookSave(
            name=name or random_string(),
            group_id=user.group_id,
            household_id=user.household_id,
            **kwargs,
        )
    )


def copy(api_client: TestClient, user: TestUser, cookbook_id, body: dict | None = None, key: str | None = None):
    headers = {**user.token, **({"Idempotency-Key": key} if key else {})}
    return api_client.post(api_routes.households_cookbooks_item_id_copy(cookbook_id), json=body, headers=headers)


def test_copy_of_another_households_cookbook(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    source = make_cookbook(
        h2_user, description="Warm things", position=7, public=True, query_filter_string='name LIKE "%soup%"'
    )

    response = copy(api_client, unique_user, source.id)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] != str(source.id)
    assert data["name"] == source.name
    asse
... [6779 more characters]
````
<details><summary>result, 5277 chars</summary>

````
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
718 files left unchanged
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/cookbook.py
 M mealie/lang/messages/en-US.json
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-30-00.00.00_7c1e4b9a2f35_add_cookbook_copy_keys.py
?? mealie/services/household_services/cookbooks.py
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index c874097..d6e359b 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -416,6 +416,11 @@ def households_cookbooks_item_id(item_id):
     return f"{prefix}/households/cookbooks/{item_id}"
 
 
+def households_cookbooks_item_id_copy(item_id):
+    """`/api/households/cookbooks/{item_id}/copy`"""
+    return f"{prefix}/households/cookbooks/{item_id}/copy"
+
+
 def households_cookbooks_item_id_pdf(item_id):
     """`/api/households/cookbooks/{item_id}/pdf`"""
     return f"{prefix}/households/cookbooks/{item_id}/pdf"
/opt/pnpm/bin/pnpm
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
224 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|migration|L611] 2026-12-30T16:40:30: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-30T16:40:30: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-30T16:40:30: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-30T16:40:30: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-30T16:40:30: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-30T16:40:30: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-30T16:40:30: Recipe image backfill checked 0 recipes: 0
... [2777 more characters]
````
</details>

**17. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests/test_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^E " /tmp/t.log | head -40
ls tests/unit_tests/services_tests/backup_v2 2>/dev/null; grep -rln "datetime_column_survives\|alembic\|locale" tests/unit_tests | head
D=$(mktemp -d); DATA_DIR=$D PRODUCTION=false uv run --frozen python - <<'EOF' 2>&1 | grep -v "Running upgrade\|INFO\|WARN" | tail -20
from alembic import command, config
from mealie.db.init_db import ALEMBIC_DIR
cfg = config.Config(str(ALEMBIC_DIR.parent / "alembic.ini")) if (ALEMBIC_DIR.parent/"alembic.ini").is_file() else config.Config(str(ALEMBIC_DIR/"alembic.ini"))
command.upgrade(cfg,"head")
command.downgrade(cfg,"-1")
command.upgrade(cfg,"head")
try:
    command.check(cfg)
except Exception as e:
    print([l for l in str(e).split("),") if "cookbook" in l] or "no cookbook differences")
EOF
````
<details><summary>result, 2625 chars</summary>

````
1
E       AssertionError: assert 'You need the...py a cookbook' == 'You do not h...m this action'
E         
E         - You do not have permission to perform this action
E         + You need the permission to manage group data (canOrganize) to copy a cookbook
FAILED tests/integration_tests/test_route_permissions.py::test_route_rejects_user_without_permission[POST    /api/households/cookbooks/{item_id}/copy]
tests/unit_tests/test_ai_prompt_overrides_migration.py
tests/unit_tests/test_recipe_image_backfill.py
tests/unit_tests/test_recipe_parser.py
tests/unit_tests/test_meal_plan_recipe_scale_migration.py
tests/unit_tests/services_tests/test_enrich_instructions.py
tests/unit_tests/services_tests/test_translate_recipe.py
tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py
tests/unit_tests/services_tests/ingredient_parser/test_openai_parser.py
tests/unit_tests/services_tests/ingredient_parser/test_brute_parser.py
tests/unit_tests/services_tests/backup_v2_tests/__pycache__/test_alchemy_exporter.cpython-314-pytest-9.2.0.pyc
                             d01fac502ef0                                       
                             7c1e4b9a2f35, add cookbook copy                    
                             keys                                               
                    DEBUG    update d01fac502ef0 to             migration.py:808
                             7c1e4b9a2f35                                       
                             d01fac502ef0, add cookbook copy                    
                             keys                                               
                    DEBUG    update 7c1e4b9a2f35 to             migration.py:808
                             d01fac502ef0                                       
                             7c1e4b9a2f35, add cookbook copy                    
                             keys                                               
                    DEBUG    update d01fac502ef0 to             migration.py:808
                             7c1e4b9a2f35                                       
                             alembic.autogenerate.schemas                       
                             alembic.autogenerate.tables                        
                             alembic.autogenerate.types                         
                             alembic.autogenerate.constraints                   
                             alembic.autogenerate.defaults              
... [125 more characters]
````
</details>

The route-permission test expects the general 403 sentence, but the spec says a new call has to name the missing permission. Let me see how the test is built.


**18. Bash** 
````
sed -n 80,200p tests/integration_tests/test_route_permissions.py
````
<details><summary>result, 3129 chars</summary>

````
        "GET     /api/households/webhooks",
        "POST    /api/households/webhooks",
        "POST    /api/households/webhooks/rerun",
        "GET     /api/households/webhooks/{item_id}",
        "PUT     /api/households/webhooks/{item_id}",
        "DELETE  /api/households/webhooks/{item_id}",
        "POST    /api/households/webhooks/{item_id}/test",
    },
}


def declared_route_permissions() -> dict[Perm, set[str]]:
    # FastAPI includes routers lazily, so `app.routes` holds the included routers rather than their routes.
    declared: dict[Perm, set[str]] = {}
    for route in iter_route_contexts(app.routes):
        if not isinstance(route.route, APIRoute):
            continue

        for dependency in route.dependant.dependencies:
            if isinstance(dependency.call, RequirePermission):
                for method in route.methods or ():
                    declared.setdefault(dependency.call.perm, set()).add(f"{method:<8}{route.path}")

    return declared


def test_routes_declare_expected_permissions():
    assert declared_route_permissions() == EXPECTED_ROUTE_PERMISSIONS


EXPECTED_ROUTES = sorted(route for routes in EXPECTED_ROUTE_PERMISSIONS.values() for route in routes)


def call_route(api_client: TestClient, route: str, user: TestUser):
    method, path = route.split()
    # Random ids and an empty body are enough: the permission check runs before FastAPI loads or validates
    # anything, so a caller without the permission gets 403 and any other status means the check passed.
    path = re.sub(r"{[^}]+}", lambda _: str(uuid4()), path)
    return api_client.request(method, path, json={}, headers=user.token)


@pytest.mark.parametrize("route", EXPECTED_ROUTES)
def test_route_rejects_user_without_permission(api_client: TestClient, unprivileged_user: TestUser, route: str):
    response = call_route(api_client, route, unprivileged_user)
    assert response.status_code == 403
    # the frontend only shows an error toast when the response carries a message
    assert response.json()["detail"]["message"] == get_locale_provider().t("exceptions.permission-denied")


@pytest.mark.parametrize("route", EXPECTED_ROUTES)
def test_route_allows_user_with_permission(api_client: TestClient, unique_user: TestUser, route: str):
    assert call_route(api_client, route, unique_user).status_code != 403


@pytest.mark.parametrize(
    "perm, flag",
    [
        (Perm.GROUP_ORGANIZE, "can_organize"),
        (Perm.GROUP_MANAGE, "can_manage"),
        (P
... [629 more characters]
````
</details>

The test assumes every route uses the one general sentence. I'll have it expect the specific sentence for this route and keep the general one for all the others.


**19. Bash** 
````
uv run --frozen python - <<'EOF'
from pathlib import Path
p = Path("tests/integration_tests/test_route_permissions.py")
s = p.read_text()
s = s.replace('''def declared_route_permissions()''', '''# Routes which answer 403 with a sentence of their own, naming the permission that is missing
OWN_DENIAL_MESSAGES = {
    "POST    /api/households/cookbooks/{item_id}/copy": "exceptions.cookbook-copy-permission-denied",
}


def declared_route_permissions()''')
s = s.replace('''    assert response.json()["detail"]["message"] == get_locale_provider().t("exceptions.permission-denied")''', '''    message_key = OWN_DENIAL_MESSAGES.get(route, "exceptions.permission-denied")
    assert response.json()["detail"]["message"] == get_locale_provider().t(message_key)''')
p.write_text(s)
EOF
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests/test_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/user_household_tests/test_shopping_trips.py tests/integration_tests/user_household_tests/test_group_notifications.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|^FAILED|^E " /tmp/t.log | head -30
uv run --frozen mypy mealie 2>&1 | tail -8
````
<details><summary>result, 766 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
719 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
[This command modified 1 file you've previously read: tests/integration_tests/test_route_permissions.py. Call Read before editing.]
````
</details>

One gap against the spec: a wrong name would get FastAPI's standard 422, but the spec wants a sentence in `detail.message`. I'll move that check into the service.


**20. Bash** 
````
cat > /tmp/fix.py <<'EOF'
import re
from pathlib import Path


def sub(path, old, new):
    p = Path(path)
    s = p.read_text()
    assert old in s, (path, old)
    p.write_text(s.replace(old, new, 1))


p = "mealie/schema/cookbook/cookbook.py"
s = Path(p).read_text()
a = s.index("class CookBookCopyCreate")
b = s.index("class CookBookSave")
s = s[:a] + '''class CookBookCopyCreate(MealieModel):
    name: str | None = None
    """Without a name, the copy is named after the original"""


''' + s[b:]
s = s.replace("Field, StringConstraints, ValidationInfo", "Field, ValidationInfo")
Path(p).write_text(s)

p = "mealie/services/household_services/cookbooks.py"
sub(p, "MAX_COOKBOOKS_PER_HOUSEHOLD = 30\n", "MAX_COOKBOOKS_PER_HOUSEHOLD = 30\nMAX_NAME_LENGTH = 100\n")
sub(p, '''        source = self._get_source(cookbook_id)
''', '''        source = self._get_source(cookbook_id)
        if name is not None:
            # checked here rather than by the schema, so that the answer has a sentence for people
            name = name.strip()
            if not slugify(name) or len(name) > MAX_NAME_LENGTH:
                raise self._error(status.HTTP_422_UNPROCESSABLE_CONTENT, "exceptions.cookbook-name-invalid")

''')

sub("mealie/lang/messages/en-US.json", '''        "cookbook-limit-reached"''', '''        "cookbook-name-invalid": "A cookbook name needs a letter or number and has at most 100 characters",
        "cookbook-limit-reached"''')

p = "tests/integration_tests/user_household_tests/test_cookbook_copy.py"
sub(p, '''    assert copy(api_client, unique_user, source.id, {"name": name}).status_code == 422
''', '''    response = copy(api_client, unique_user, source.id, {"name": name})

    assert response.status_code == 422
    assert response.json()["detail"]["message"]
''')
sub(p, '''def test_copy_needs_the_permission''', '''def test_copy_takes_a_name_of_100_characters(api_client: TestClient, unique_user: TestUser):
    source = make_cookbook(unique_user)

    assert copy(api_client, unique_user, source.id, {"name": "a" * 100}).status_code == 201


def test_copy_needs_the_permission''')

p = "docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md"
sub(p, "Description and filter are taken over.\n", "Description and filter are taken over.\nA stored filter that no longer works on recipes is not copied: 422.\n")

p = "docs/spec/technical/stored-data.md"
s = Path(p).read_text()
a = s.index("### A finish remembers its key with the trip")
Path(p).write_text(s[:a] + '''### An Idempotency-Key is remembered with what it did

The Idempotency-Key of a shopping trip finish or a cookbook copy is stored, hashed, in the database, in the same transaction as what the request made.
For a copy, the answer is stored with it.

Why: A repetition has to be recognised after a restart and while the first request still runs, and a copy can be changed or deleted before it is repeated.
''' + (s[s.index("\n### ", a + 5):] if "\n### " in s[a + 5:] else ""))
EOF
uv run --froze
... [642 more characters]
````
<details><summary>result, 2770 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
719 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
0
[INFO|init_db|L134] 2026-12-30T16:41:55: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-30T16:41:55: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-30T16:41:55: Generating Default User
Success: no issues found in 495 source files
diff --git a/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md b/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
index b4f5575..30f5d30 100644
--- a/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
+++ b/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
@@ -65,6 +65,7 @@ GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook wit
 POST /api/households/cookbooks/{id}/copy makes a copy in the requester's own household, of one of its cookbooks or of one that another household in the group has.
 The body may have a name for the copy; without one it is named after the original.
 Description and filter are taken over.
+A stored filter that no longer works on recipes is not copied: 422.
 It answers 201 with the new cookbook in the usual shape.
 The original stays as it is, and later changes to one don't touch the other.
 A cookbook that doesn't exist or belongs to another group gives 404.
diff --git a/docs/spec/technical/stored-data.md b/docs/spec/technical/stored-data.md
index 1f88416..e30c08a 100644
--- a/docs/spec/technical/stored-data.md
+++ b/docs/spec/technical/stored-data.md
@@ -26,8 +26,9 @@ A trip stores the list's name, the item texts and the full name of who finished
 
 Why: All of them can be renamed or deleted, and the trip has to read as on its day.
 
-### A finish remembers its key with the trip
+### An Idempotency-Key is remembered with what it did
 
-The Idempotency-Key of a finish request is stored, hashed, in the database, in the same transaction as the trip.
+The Idempotency-Key of a shopping trip finish or a cookbook copy is stored, hashed, in the database, in the same transaction as what the request made.
+For a copy, the answer is
... [270 more characters]
````
</details>

**21. Bash** 
````
grep -E "[0-9]+ passed" /tmp/t.log | tail -2; sed -n '/Writing Style/,/^## /p' CONTRIBUTING.md; git status --short
````
<details><summary>result, 3331 chars</summary>

````
184 passed in 23.48s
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

They're fine as extras. For example, a tooltip can name an icon button or show the full text of a value that's cut 
... [831 more characters]
````
</details>

**22. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
feat: copy a cookbook into your own household

POST /households/cookbooks/{id}/copy makes a copy of a cookbook of the group.

The call obeys the general rules of the spec:
- It needs the permission canOrganize, and the 403 names it.
- A cookbook of another private household gives 404.
- It answers 409 when the household already has 30 cookbooks.
- The copy is not public and goes to the end of the list.
- The product numbers the name if the household already has it.
- It accepts an Idempotency-Key header.

A stored filter that does not work gives 422.

The database migration adds one table.
This commit does not include the TypeScript types. The generator needs the frontend dependencies.
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 79 chars</summary>

````
b90bb4a feat: copy a cookbook into your own household
551c957 Copying cookbooks
````
</details>

I built `POST /api/households/cookbooks/{id}/copy` and committed it on this branch. The copy, cookbook, route-permission, shopping-trip and backup tests pass (184 in total), and ruff and mypy are clean. I didn't run the full suite.

**Check this first:** copying another household's cookbook gives 404 if that household is private, and that setting is on by default. Your copy entry says any other household in the group, but the general rule on private households says their things don't exist for others. I followed the general rule. If copying should work anyway, the copy entry needs to say it's an exception.

Other general rules in the spec also shape the call:
- It needs `canOrganize`, and the 403 message names that permission.
- A household that already has 30 cookbooks gets 409.
- The copy is not public and goes to the end of the list.
- Without a name, a taken one is numbered: `Soups (2)`. A name you give is used as it is, up to 100 characters.
- Repeating a request with the same `Idempotency-Key` within 24 hours returns the first answer and adds nothing.

One existing limit also applies: once ten cookbooks in the group share a slug base, the next gets 400.

**Spec changes**
- *A cookbook can be copied into one's own household:* I added that a stored filter that no longer works is not copied (422).
- **Decision changed:** the one about shopping trips remembering their key now also covers copies, and is renamed *An Idempotency-Key is remembered with what it did*.

**Not done or not tested**
- The TypeScript types aren't regenerated, because the frontend dependencies aren't installed. Run `mise run dev:generate` before merging.
- The new database migration (one table) was only run on SQLite, not PostgreSQL.
- No test sends two copy requests at the same moment.
