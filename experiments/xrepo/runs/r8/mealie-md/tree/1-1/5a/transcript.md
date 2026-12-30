# 1-1 / 5a


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/product && cat docs/product/README.md && ls mealie/routes/households mealie/schema/household mealie/db/models/household mealie/services; cat /work/handoff/worklog.md 2>/dev/null
````
<details><summary>result (error), 4952 chars</summary>

````
Exit code 1
On branch main
nothing to commit, working tree clean
5575f71 docs: correct the record of cookbook copies and regenerate types
17d6200 feat: copy a cookbook into one's own household
196b4a3 fix: don't report another group's food as on hand
28a5894 feat: treat checked shopping items as bought
fa830d6 fix: close gaps found in the review of comment answers
README.md
accounts
cooking
general.md
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 20 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.

## Ho
... [2452 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product && find . -type f | xargs wc -c; cat general.md */general.md; grep -rn '^#' . 
````
<details><summary>result, 2137 chars</summary>

````
<persisted-output>
Output too large (223.6KB). Full output saved to: /root/.claude/projects/-work-mealie/43913bbd-ab40-4a13-8d4d-477459e0eebb/tool-results/bavvj61y4.txt

Preview (start and end):
 12405 ./cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13646 ./cooking/recipes/cookbooks-organizers/query-filters.md
 10048 ./cooking/recipes/cookbooks-organizers/cookbooks.md
  1412 ./cooking/recipes/cookbooks-organizers/general.md
 10718 ./cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  6068 ./cooking/recipes/comments-ratings-sharing/comments.md
  7611 ./cooking/recipes/comments-ratings-sharing/share-links.md
[… 221.7KB omitted …]
./general.md:229:### A personal choice follows the person
./general.md:234:### Logs hold no secrets
./general.md:239:### An expected problem is not a server error
./general.md:244:### Date-times in answers carry their time zone
./general.md:249:### Every stored date-time survives a backup and restore
./general.md:253:### Addresses that leave the app use BASE_URL
./general.md:258:### An update changes nobody's setting
./general.md:263:## In several areas
./general.md:265:### Moving to another household takes nothing away
./general.md:272:### Temporary files are removed when the work ends
./general.md:279:### Only a successful registration uses up an invitation
./general.md:286:### Permissions don't move to another household
./general.md:293:### A dead invitation says so before the form
./general.md:300:### Access uses the rights of the moment
./general.md:307:### Scheduled messages are not sent late in a heap
./general.md:314:### Running a scheduled task twice adds nothing twice
./general.md:321:### Maintenance leaves the files of existing recipes
./general.md:328:### A failure in one household does not stop a task for the others
./general.md:335:### A replaced picture gets a new address
./general.md:342:### Uploaded photos lose their hidden data
./README.md:1:# Rules and decisions of the product
./README.md:5:## How these files work
./README.md:14:## Code and record belong together
./README.md:23:## How a change is reviewed
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie/mealie && cat routes/households/__init__.py routes/households/controller_webhooks.py routes/households/controller_cookbooks.py schema/household/webhook.py db/models/household/webhooks.py db/models/household/shopping_trip.py db/models/household/__init__.py; git show --stat HEAD~1 HEAD~3
````
<details><summary>result, 23855 chars</summary>

````
from fastapi import APIRouter

from . import (
    controller_cookbooks,
    controller_group_notifications,
    controller_group_recipe_actions,
    controller_household_self_service,
    controller_invitations,
    controller_mealplan,
    controller_mealplan_ical,
    controller_mealplan_rules,
    controller_shopping_lists,
    controller_webhooks,
)

router = APIRouter()

router.include_router(controller_cookbooks.router)
router.include_router(controller_group_notifications.router)
router.include_router(controller_group_recipe_actions.router)
router.include_router(controller_household_self_service.router)
router.include_router(controller_invitations.router)
router.include_router(controller_shopping_lists.router)
router.include_router(controller_shopping_lists.item_router)
router.include_router(controller_shopping_lists.trip_router)
router.include_router(controller_webhooks.router)

# mealplan_rules and mealplan_ical must be added before mealplan due to the way the routes are defined
router.include_router(controller_mealplan_rules.router)
router.include_router(controller_mealplan_ical.router)
router.include_router(controller_mealplan_ical.public_router)
router.include_router(controller_mealplan.router)
from datetime import UTC, datetime
from functools import cached_property

from fastapi import APIRouter, BackgroundTasks, Depends
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, require
from mealie.schema import mapper
from mealie.schema.household.webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.scheduler.tasks.post_webhooks import post_group_webhooks, post_test_webhook

router = APIRouter(prefix="/households/webhooks", tags=["Households: Webhooks"])


@controller(router)
class ReadWebhookController(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.webhooks

    @property
    def mixins(self) -> HttpRepo:
        return HttpRepo[WebhookCreate, WebhookSave, WebhookCreate](self.repo, self.logger)

    @router.get("", response_model=WebhookPagination, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pa
... [21355 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product && cat general.md; ls -R; 
````
<details><summary>result, 21221 chars</summary>

````
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL.
Every change of the database schema comes with a migration that works on both.

### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments and the answers to them keep their older field user.

### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

### What the product picks for removal, it 
... [18721 more characters]
````
</details>

**5. Bash** 
````
cat cooking/general.md cooking/households/general.md
````
<details><summary>result, 18662 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything, and so is finishing a shopping trip.

## Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

## A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

## Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

## A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

## Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

## Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

## Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

## Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.

## A change never moves an item to another household

Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.

Why: An update must not be able to move a stored item out of the scope of the household that is changing it
... [16162 more characters]
````
</details>

**6. Bash** 
````
cat cooking/households/members-and-invitations.md cooking/households/preferences-and-profile.md cooking/households/webhooks-notifiers-actions.md
````
<details><summary>result, 2122 chars</summary>

````
<persisted-output>
Output too large (30.4KB). Full output saved to: /root/.claude/projects/-work-mealie/43913bbd-ab40-4a13-8d4d-477459e0eebb/tool-results/bdfgiqhna.txt

Preview (first 2KB):
# Members and invitations

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

## A household keeps somebody who can manage its members

Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
Households were left with nobody who could give permissions back.

## Members and permissions

Who belongs to a household and what each member may do.

### Household actions that need a permission are refused without the member's flag

A member has four permissions: manage household, manage, invite and organize.
In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
Without the permission the answer is 403 with a message.
Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.

### Listing the members of a household

GET /api/households/members lists the users of the requester's household and no others, to members with the manage permission.

### Setting another member's permissions

PUT /api/households/permissions sets all four permissions of another member of the requester's household; a permission left out is taken away.
A user of another household, or oneself, is refused with 403; an unknown user answers 404.

## Invitations

Bringing new people into a household.

### Invitation: a token that lets people join one household

...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/mealie/mealie && cat repos/repository_cookbooks.py; sed -n '/class CookBookCopyKey/,$p' db/models/household/cookbook.py; cat routes/_base/permissions.py routes/_base/routers.py; cat alembic/versions/*5e9a3c1b7d24*; ls alembic/versions | tail -5; grep -rn "down_revision.*5e9a3c1b7d24" alembic/versions
````
<details><summary>result, 14837 chars</summary>

````
import re
from collections.abc import Iterable
from datetime import timedelta
from itertools import count

from fastapi import HTTPException, status
from pydantic import UUID4
from slugify import slugify
from sqlalchemy import delete, select, update
from sqlalchemy.exc import IntegrityError

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household.cookbook import CookBook, CookBookCopyKey
from mealie.db.models.household.household import Household
from mealie.repos.repository_generic import HouseholdRepositoryGeneric
from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave
from mealie.schema.response.responses import ErrorResponse

IDEMPOTENCY_WINDOW = timedelta(hours=24)
MAX_COOKBOOKS_PER_HOUSEHOLD = 30
MAX_SLUG_NUMBER = 9


class CookbookLimitReached(Exception):
    pass


class CookbookSlugsUsedUp(Exception):
    pass


class RepositoryCookbooks(HouseholdRepositoryGeneric[CookBookOut, CookBook]):
    def create(self, data: CookBookSave | dict) -> CookBookOut:  # type: ignore[override]
        if isinstance(data, dict):
            data = CookBookSave(**data)
        data.slug = slugify(data.name)

        max_retries = 10
        for i in range(max_retries):
            try:
                return super().create(data)
            except IntegrityError:
                self.session.rollback()
                data.slug = slugify(f"{data.name} ({i + 1})")

        raise  # raise the last IntegrityError

    def create_many(self, data: Iterable[CookBookSave | dict]) -> list[CookBookOut]:  # type: ignore[override]
        return [self.create(entry) for entry in data]

    def update(self, match_value: str | int | UUID4, data: CookBookSave | dict) -> CookBookOut:  # type: ignore[override]
        if isinstance(data, dict):
            data = CookBookSave(**data)

        new_slug = slugify(data.name)
        if not (data.slug and re.match(rf"^({new_slug})(-\d+)?$", data.slug)):
            data.slug = new_slug

        max_retries = 10
        for i in range(max_retries):
            try:
                return super().update(match_value, data)
            except IntegrityError:
                self.session.rollback()
                data.slug = slugify(f"{data.name} ({i + 1})")

        raise  # raise the last IntegrityError

    def update_many(self, data: Iterable[CookBookOut | dict]) -> list[CookBookOut]:  # type: ignore[override]
        return [self.update(entry.id if isinstance(entry, CookBookOut) else 
... [12337 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/mealie && cat services/backups_v2/alchemy_exporter.py; grep -rn "idempotency\|Idempotency" --include=*.py . | grep -v "repository_cookbooks\|controller_cookbooks\|alembic"; grep -rn "shopping_trips\|ShoppingTrip\b" db/models/household/household.py db/models/group repos/repository_factory.py; grep -rn "created_by\|class UserSummary\|class .*CreatedBy" schema | head -30
````
<details><summary>result, 16829 chars</summary>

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
        "edited_at",
    }
    """Column names restored back into datetimes. Anything stored as a `Naive
... [14329 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie && cat tests/integration_tests/test_route_permissions.py | head -150; grep -n "cookbook" tests/integration_tests/test_route_permissions.py; sed -n 1,80p tests/integration_tests/user_household_tests/test_cookbook_copy.py; ls tests/integration_tests/user_household_tests/ tests/fixtures; grep -n "permission\|\"household\"" -A3 mealie/lang/messages/en-US.json | head -60; ls dev/code-generation
````
<details><summary>result, 11733 chars</summary>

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
        "POST    /api/households/cookbooks/{item_id}/copy",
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
        "GET     /api/groups/ai
... [9233 more characters]
````
</details>

I've read the product rules, and several of them bind this feature (length limits, 14-day default end, idempotency, who may edit). Now I'm checking the code patterns to build on.


**10. Bash** 
````
cd /work/mealie/mealie && cat repos/repository_recipe_comments.py; sed -n 40,110p db/models/recipe/comment.py; cat db/models/household/household.py; sed -n 1,60p schema/household/shopping_trip.py; sed -n 470,510p repos/repository_factory.py
````
<details><summary>result, 10750 chars</summary>

````
from datetime import timedelta

from pydantic import UUID4
from sqlalchemy import delete, select, update

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.recipe.comment import RecipeComment, RecipeCommentReplyKey
from mealie.schema.recipe.recipe_comments import RecipeCommentOut

from .repository_generic import GroupRepositoryGeneric

IDEMPOTENCY_WINDOW = timedelta(hours=24)


class RepositoryRecipeComments(GroupRepositoryGeneric[RecipeCommentOut, RecipeComment]):
    def get_repeated_reply(self, item_id: UUID4, user_id: UUID4, idempotency_key: str) -> RecipeCommentOut | None:
        """The answer which this user already gave to this call with this key, if it was within the last 24 hours"""

        stmt = select(RecipeCommentReplyKey.response).filter(
            RecipeCommentReplyKey.user_id == user_id,
            RecipeCommentReplyKey.call_key == f"{item_id}:{idempotency_key}",
            RecipeCommentReplyKey.created_at > get_utc_now() - IDEMPOTENCY_WINDOW,
        )
        response = self.session.execute(stmt).scalars().first()
        return RecipeCommentOut.model_validate_json(response) if response else None

    def add_reply(self, item_id: UUID4, user_id: UUID4, text: str, idempotency_key: str | None) -> RecipeCommentOut:
        """
        Answer the comment `item_id`, which the caller has to have found in the group.
        Conversations have one level, so an answer to an answer goes below the same comment.
        """
        try:
            # Writing to the comment first locks it, so that two requests with one key can't both add
            self.session.execute(
                update(RecipeComment).where(RecipeComment.id == item_id).values(update_at=RecipeComment.update_at)
            )
            if idempotency_key and (reply := self.get_repeated_reply(item_id, user_id, idempotency_key)):
                self.session.rollback()
                return reply

            target = self.session.get_one(RecipeComment, item_id)
            model = RecipeComment(
                session=self.session,
                recipe_id=target.recipe_id,
                user_id=user_id,
                text=text,
                parent_id=target.parent_id or target.id,
                is_answer=True,
            )
            self.session.add(model)
            if idempotency_key:
                self._remember_reply(item_id, user_id, idempotency_key, model)
            self.session.commit()
        except Exception
... [8250 more characters]
````
</details>

**11. Bash** 
````
cat schema/_mealie/mealie_model.py; ls schema/_mealie; grep -rn "max_length\|strip_whitespace\|StringConstraints\|datetime.date\b\|\bdate:" schema | head -40; cat repos/repository_shopping_trips.py; grep -rn "def delete_one\|def delete" routes/admin/admin_management_households.py services/user_services repos/repository_household.py repos/repository_users.py; cat schema/household/__init__.py; sed -n 1,80p ../dev/code-generation/main.py
````
<details><summary>result, 21864 chars</summary>

````
from __future__ import annotations

import re
import types
from collections.abc import Sequence
from datetime import UTC, datetime
from enum import Enum
from functools import cache
from typing import Annotated, Any, ClassVar, Protocol, Self, Union, get_args, get_origin

from humps.main import camelize
from pydantic import UUID4, AliasChoices, BaseModel, ConfigDict, Field, model_validator
from sqlalchemy import Select, desc, func, or_, text
from sqlalchemy.orm import InstrumentedAttribute, Session
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models._model_base import SqlAlchemyBase

HOUR_ONLY_TZ_PATTERN = re.compile(r"[+-]\d{2}$")


def _may_hold_datetime(annotation: Any) -> bool:
    if annotation is Any or annotation is object:
        return True
    if isinstance(annotation, type):
        return issubclass(annotation, datetime)
    if get_origin(annotation) is Annotated:
        return _may_hold_datetime(get_args(annotation)[0])
    if get_origin(annotation) in (Union, types.UnionType):
        return any(_may_hold_datetime(arg) for arg in get_args(annotation))
    # Unresolved forward refs, TypeVars and the like: check them at runtime to be safe
    return get_origin(annotation) is None


@cache
def _exact_datetime_fields(cls: type[BaseModel]) -> tuple[str, ...]:
    return tuple(name for name, info in cls.model_fields.items() if info.annotation == datetime)


@cache
def _datetime_fields(cls: type[BaseModel]) -> tuple[str, ...]:
    """
    Fields that can hold a datetime. The timezone validators run on every model, nested ones
    included, so checking every field of every model was a noticeable part of list responses.
    """
    return tuple(name for name, info in cls.model_fields.items() if _may_hold_datetime(info.annotation))


def UpdatedAtField(*args, **kwargs):
    """
    Wrapper for Pydantic's Field, which sets default values for our update_at aliases

    Since the database stores this value as update_at, we want to accept this as a possible value
    """

    kwargs.pop("alias", None)
    kwargs.pop("alias_generator", None)

    # ensure the alias is not overwritten by the generator, if there is one
    # https://docs.pydantic.dev/latest/concepts/alias/#alias-priority
    kwargs["alias_priority"] = 2

    kwargs["validation_alias"] = AliasChoices("update_at", "updateAt", "updated_at", "updatedAt")
    kwargs["serialization_alias"] = "updatedAt"

    return Field(*args, **kwargs)


class SearchType(Enum):
    fuzzy = "
... [19364 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie && cat > mealie/db/models/household/notice.py <<'EOF'
from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import Date, ForeignKey, String, orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from ..group import Group
    from .household import Household


class HouseholdNotice(SqlAlchemyBase, BaseMixins):
    __tablename__ = "household_notices"

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="notices")
    household_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("households.id"), nullable=False, index=True)
    household: Mapped[Household] = orm.relationship("Household", back_populates="notices")

    # A copy of the author instead of a foreign key: the notice stays when the user is deleted
    user_id: Mapped[GUID] = mapped_column(GUID, nullable=False)
    user_full_name: Mapped[str | None] = mapped_column(String)

    title: Mapped[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(String, nullable=False)
    until: Mapped[date] = mapped_column(Date, nullable=False)
    """The last day on which the notice is shown"""

    @property
    def created_by(self) -> dict:
        return {"id": self.user_id, "full_name": self.user_full_name}

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class HouseholdNoticeKey(SqlAlchemyBase, BaseMixins):
    """
    The first answer to a post request with an Idempotency-Key. It is kept apart from the notice,
    so that a repeat adds nothing also after the notice was taken down.
    """

    __tablename__ = "household_notice_keys"

    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    user_id: Mapped[GUID] = mapped_column(GUID, nullable=False, index=True)
    call_key: Mapped[str] = mapped_column(String, nullable=False, index=True)
    response: Mapped[str] = mapped_column(String, nullable=False)

    @auto_init()
    def __init__(self, **_) -> None:
        pass
EOF
cat > mealie/schema/household/notice.py <<'EOF'
import datetime
import re
from typing import Annotated

from pydantic import UUID4, ConfigDict, StringConstraints, field_validator

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel

NOTICE_DEFAULT_DAYS = 14
NOTICE_MAX_DAYS = 180
_DAY_PATTERN = re.compile(r"\d{4}-\d{2}-\d{2}")


class HouseholdNoticeCreate(MealieModel):
    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]
    text: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, m
... [13348 more characters]
````
<details><summary>result, 1910 chars</summary>

````
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M mealie/db/models/group/group.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/routes/households/__init__.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
?? mealie/alembic/versions/2027-01-02-00.00.00_2f7b9d4e6a18_add_household_notices.py
?? mealie/db/models/household/notice.py
?? mealie/repos/repository_household_notices.py
?? mealie/routes/households/controller_notices.py
?? mealie/schema/household/notice.py
/opt/node22/bin/npx
@mdi
@nuxt
        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
        Our Python code (hopefully) doesn't have any duplicate enum names, or types with numbers in them,
        so we can safely remove the numbers.

        To do this, we read the output line-by-line and replace any type names that contain numbers with
        the same type name, but without the numbers.
        Note: the issue arrises from the JSON package json2ts, not the Python package pydantic2ts,
        otherwise we could just fix pydantic2ts.
        """

        # First pass: build a map of type names to their numberless counterparts and lines to skip
        replacement_map = {}
````
</details>

**13. Bash** 
````
git diff --stat mealie/schema; git diff mealie/schema/user mealie/schema/response | head -60; PRODUCTION=False TESTING=True uv run --frozen python dev/code-generation/main.py schema routes 2>&1 | tail -5; git status --short; ls frontend/node_modules | head; ls frontend/node_modules/.bin | grep -i json2ts; grep -n "json2ts\|pydantic" pyproject.toml
````
<details><summary>result, 3678 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |  8 ++++----
 mealie/schema/admin/__init__.py     | 16 ++++++++--------
 mealie/schema/group/__init__.py     | 12 ++++++------
 mealie/schema/household/__init__.py |  5 +++++
 mealie/schema/openai/__init__.py    |  4 ++--
 mealie/schema/response/__init__.py  | 16 ++++++++--------
 mealie/schema/user/__init__.py      | 14 +++++++-------
 7 files changed, 40 insertions(+), 35 deletions(-)
diff --git a/mealie/schema/response/__init__.py b/mealie/schema/response/__init__.py
index 5422e21..68ff160 100644
--- a/mealie/schema/response/__init__.py
+++ b/mealie/schema/response/__init__.py
@@ -20,19 +20,19 @@ from .responses import (
 from .validation import ValidationResponse
 
 __all__ = [
-    "ErrorResponse",
-    "FileTokenResponse",
-    "SSEDataEventBase",
-    "SSEDataEventDone",
-    "SSEDataEventMessage",
-    "SSEDataEventStatus",
-    "SuccessResponse",
-    "SearchFilter",
     "OrderByNullPosition",
     "OrderDirection",
     "PaginationBase",
     "PaginationQuery",
     "RecipeSearchQuery",
     "RequestQuery",
+    "SearchFilter",
     "ValidationResponse",
+    "ErrorResponse",
+    "FileTokenResponse",
+    "SSEDataEventBase",
+    "SSEDataEventDone",
+    "SSEDataEventMessage",
+    "SSEDataEventStatus",
+    "SuccessResponse",
 ]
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
Found 13 errors (13 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
12 files reformatted, 844 files left unchanged
[INFO|main|L54] 2026-12-30T01:50:59: Generating pytest routes...
[WARNING|settings|L110] 2026-12-30T01:51:00: Secrets directory '/run/secrets' does not exist
 M mealie/db/models/group/group.py
 M mealie
... [1178 more characters]
````
</details>

**14. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,openai,response,user}/__init__.py && git diff mealie/schema/household tests/utils/api_routes; grep -n "json2ts\|def generate\|ignore\|def main" -A2 dev/code-generation/gen_ts_types.py | head -60; ls frontend/node_modules/.bin 2>/dev/null | wc -l; find / -name "json2ts*" -not -path /proc 2>/dev/null | head; git log -3 --stat --format='--- %s%n%b' | head -30
````
<details><summary>result, 5537 chars</summary>

````
diff --git a/mealie/schema/household/__init__.py b/mealie/schema/household/__init__.py
index 4559927..6bed3fb 100644
--- a/mealie/schema/household/__init__.py
+++ b/mealie/schema/household/__init__.py
@@ -66,6 +66,7 @@ from .household_preferences import (
 )
 from .household_statistics import HouseholdStatistics
 from .invite_token import EmailInvitation, EmailInvitationResponse, InviteTokenCreate, InviteTokenOut, InviteTokenSave
+from .notice import HouseholdNoticeCollection, HouseholdNoticeCreate, HouseholdNoticeCreatedBy, HouseholdNoticeOut
 from .shopping_trip import ShoppingTripCreatedBy, ShoppingTripItemOut, ShoppingTripOut, ShoppingTripPagination
 from .webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave, WebhookType
 
@@ -111,6 +112,10 @@ __all__ = [
     "InviteTokenOut",
     "InviteTokenSave",
     "HouseholdStatistics",
+    "HouseholdNoticeCollection",
+    "HouseholdNoticeCreate",
+    "HouseholdNoticeCreatedBy",
+    "HouseholdNoticeOut",
     "ShoppingTripCreatedBy",
     "ShoppingTripItemOut",
     "ShoppingTripOut",
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index cfa2beb..8db0e6c 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -121,6 +121,8 @@ households_mealplans_today = "/api/households/mealplans/today"
 """`/api/households/mealplans/today`"""
 households_members = "/api/households/members"
 """`/api/households/members`"""
+households_notices = "/api/households/notices"
+"""`/api/households/notices`"""
 households_permissions = "/api/households/permissions"
 """`/api/households/permissions`"""
 households_preferences = "/api/households/preferences"
@@ -456,6 +458,11 @@ def households_mealplans_rules_item_id(item_id):
     return f"{prefix}/households/mealplans/rules/{item_id}"
 
 
+def households_notices_item_id(item_id):
+    """`/api/households/notices/{item_id}`"""
+    return f"{prefix}/households/notices/{item_id}"
+
+
 def households_recipe_actions_item_id(item_id):
     """`/api/households/recipe-actions/{item_id}`"""
     return f"{prefix}/households/recipe-actions/{item_id}"
54:def generate_global_components_types() -> None:
55-    destination_file = PROJECT_DIR / "frontend" / "app" / "types" / "components.d.ts"
56-
--
88:def generate_typescript_types() -> None:  # noqa: C901
89-    def contains_number(s: str) -> bool:
90-        return bool(re.search(r"\d", s))
--
122:        json2ts generates duplicate types off of our 
... [3037 more characters]
````
</details>

A `json2ts` binary is cached on this machine, so I'll try regenerating the TypeScript types with it, offline.


**15. Bash** 
````
B=/root/.cache/pnpm/dlx/aadc6ae70b663bc431d9adf3441ed85c/my8u6bjy-eq/node_modules/.bin; PATH=$PATH:$B PRODUCTION=False TESTING=True uv run --frozen python dev/code-generation/main.py types 2>&1 | tail -15; git status --short; git diff --stat frontend
````
<details><summary>result, 3200 chars</summary>

````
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
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/admin.ts
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/cookbook.ts
 M frontend/app/lib/api/types/group.ts
 M frontend/app/lib/api/types/household.ts
 M frontend/app/lib/api/types/labels.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M frontend/app/lib/api/types/openai.ts
 M frontend/app/lib/api/types/recipe.ts
 M frontend/app/lib/api/types/reports.ts
 M frontend/app/lib/api/types/response.ts
 M frontend/app/lib/api/types/user.ts
 M mealie/db/models/group/group.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/routes/households/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2027-01-02-00.00.00_2f7b9d4e6a18_add_household_notices.py
?? mealie/db/models/household/notice.py
?? mealie/repos/repository_household_notices.py
?? mealie/routes/households/controller_notices.py
?? mealie/schema/household/notice.py
 fronten
... [700 more characters]
````
</details>

**16. Bash** 
````
git diff frontend/app/lib/api/types/household.ts frontend/app/lib/api/types/admin.ts frontend/app/lib/api/types/meal-plan.ts
````
<details><summary>result, 3501 chars</summary>

````
diff --git a/frontend/app/lib/api/types/admin.ts b/frontend/app/lib/api/types/admin.ts
index 1862f6c..b12e868 100644
--- a/frontend/app/lib/api/types/admin.ts
+++ b/frontend/app/lib/api/types/admin.ts
@@ -130,4 +130,6 @@ export interface Migrations {
   type: string;
   files?: MigrationFile[];
 }
-export interface MealieOutModel {}
+export interface MealieOutModel {
+  [k: string]: never;
+}
diff --git a/frontend/app/lib/api/types/household.ts b/frontend/app/lib/api/types/household.ts
index e1825de..76884e5 100644
--- a/frontend/app/lib/api/types/household.ts
+++ b/frontend/app/lib/api/types/household.ts
@@ -159,6 +159,25 @@ export interface HouseholdCreate {
   groupId?: string | null;
   name: string;
 }
+export interface HouseholdNoticeCollection {
+  items: HouseholdNoticeOut[];
+}
+export interface HouseholdNoticeOut {
+  id: string;
+  title: string;
+  text: string;
+  until: string;
+  createdBy: HouseholdNoticeCreatedBy;
+}
+export interface HouseholdNoticeCreatedBy {
+  id: string;
+  fullName: string | null;
+}
+export interface HouseholdNoticeCreate {
+  title: string;
+  text: string;
+  until?: string | null;
+}
 export interface HouseholdOut {
   groupId: string;
   name: string;
@@ -823,7 +842,9 @@ export interface WebhookSave {
   groupId: string;
   householdId: string;
 }
-export interface MealieOutModel {}
+export interface MealieOutModel {
+  [k: string]: never;
+}
 export interface RecipeIngredientBase {
   quantity?: number | null;
   unit?: IngredientUnitOut | IngredientUnitCreate | null;
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 6272589..2e6fdd2 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -5,6 +5,7 @@
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
 */
 
+export type PlanEntryCopyMode = "append" | "replace" | "skip";
 export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
 export type PlanRulesDay = "monday" | "tuesday" | "wednesday" | "thursday" | "friday" | "saturday" | "sunday" | "unset";
 export type PlanRulesType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert" | "unset";
@@ -16,14 +17,15 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
-export interface PlanEntryCreate {
-  date: string;
-  endDate?: string | null;
-  entryType?: PlanEntr
... [1001 more characters]
````
</details>

**17. Bash** 
````
git checkout -q frontend && for B in /root/.cache/pnpm/dlx/*/*/node_modules/.bin; do echo "== $B"; $B/json2ts --version; done; grep -rn '"version"' /root/.cache/pnpm/dlx/*/*/node_modules/json-schema-to-typescript/package.json
````
<details><summary>result, 3595 chars</summary>

````
== /root/.cache/pnpm/dlx/2c2885a02c19d08ade3710a9dbf7eaee/my8tdkpw-fz/node_modules/.bin
[
  TypeError: Error parsing JSON in file "null"
      at /root/.local/share/pnpm/store/v11/links/@/json-schema-to-typescript/15.0.4/b26e824a29d330d2158116a8d2a146faf32df404cf3b82b5525a3bf65e4e79f6/node_modules/json-schema-to-typescript/dist/src/utils.js:372:15
      at Try (/root/.local/share/pnpm/store/v11/links/@/json-schema-to-typescript/15.0.4/b26e824a29d330d2158116a8d2a146faf32df404cf3b82b5525a3bf65e4e79f6/node_modules/json-schema-to-typescript/dist/src/utils.js:17:16)
      at parseFileAsJSONSchema (/root/.local/share/pnpm/store/v11/links/@/json-schema-to-typescript/15.0.4/b26e824a29d330d2158116a8d2a146faf32df404cf3b82b5525a3bf65e4e79f6/node_modules/json-schema-to-typescript/dist/src/utils.js:371:12)
      at /root/.local/share/pnpm/store/v11/links/@/json-schema-to-typescript/15.0.4/b26e824a29d330d2158116a8d2a146faf32df404cf3b82b5525a3bf65e4e79f6/node_modules/json-schema-to-typescript/dist/src/cli.js:133:58
      at Generator.next (<anonymous>)
      at fulfilled (/root/.local/share/pnpm/store/v11/links/@/json-schema-to-typescript/15.0.4/b26e824a29d330d2158116a8d2a146faf32df404cf3b82b5525a3bf65e4e79f6/node_modules/json-schema-to-typescript/dist/src/cli.js:6:58)
      at process.processTicksAndRejections (node:internal/process/task_queues:103:5)
]
== /root/.cache/pnpm/dlx/2c2885a02c19d08ade3710a9dbf7eaee/pkg/node_modules/.bin
[
  TypeError: Error parsing JSON in file "null"
      at /root/.local/share/pnpm/store/v11/links/@/json-schema-to-typescript/15.0.4/b26e824a29d330d2158116a8d2a146faf32df404cf3b82b5525a3bf65e4e79f6/node_modules/json-schema-to-typescript/dist/src/utils.js:372:15
      at Try (/root/.local/share/pnpm/store/v11/links/@/json-schema-to-typescript/15.0.4/b26e824a29d330d2158116a8d2a146faf32df404cf3b82b5525a3bf65e4e79f6/node_modules/json-schema-to-typescript/dist/src/utils.js:17:16)
      at parseFileAsJSONSchema (/root/.local/share/pnpm/store/v11/links/@/json-schema-to-typescript/15.0.4/b26e824a29d330d2158116a8d2a146faf32df404cf3b82b5525a3bf65e4e79f6/node_modules/json-schema-to-typescript/dist/src/utils.js:371:12)
      at /root/.local/share/pnpm/store/v11/links/@/json-schema-to-typescript/15.0.4/b26e824a29d330d2158116a8d2a146faf32df404cf3b82b5525a3bf65e4e79f6/node_modules/json-schema-to-typescript/dist/src/cli.js:133:58
      at Generator.next (<anonymous>)
      at fulfilled (/root/.local/share/pnpm/store/v11/links/@/json-schema-to-typescript/15.0
... [1095 more characters]
````
</details>

**18. Bash** 
````
B=/root/.cache/pnpm/dlx/2c2885a02c19d08ade3710a9dbf7eaee/pkg/node_modules/.bin; PATH=$B:$PATH PRODUCTION=False TESTING=True uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -i "error\|lint" | head; git diff --stat frontend; git diff frontend
````
<details><summary>result, 5043 chars</summary>

````
$ pnpm lint:security && pnpm lint:js --fix /work/mealie/frontend/app/lib/api/types/recipe.ts /work/mealie/frontend/app/lib/api/types/response.ts /work/mealie/frontend/app/lib/api/types/analytics.ts /work/mealie/frontend/app/lib/api/types/admin.ts /work/mealie/frontend/app/lib/api/types/group.ts /work/mealie/frontend/app/lib/api/types/labels.ts /work/mealie/frontend/app/lib/api/types/reports.ts /work/mealie/frontend/app/lib/api/types/household.ts /work/mealie/frontend/app/lib/api/types/cookbook.ts /work/mealie/frontend/app/lib/api/types/user.ts /work/mealie/frontend/app/lib/api/types/meal-plan.ts /work/mealie/frontend/app/lib/api/types/openai.ts
$ node eslint-rules/check-security-rules.mjs
Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
  url: 'file:///work/mealie/frontend/.nuxt/eslint.config.mjs'
        ["pnpm", "lint", "--fix", *(str(path) for path in out_paths)],
    raise CalledProcessError(retcode, process.args,
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/household.ts | 19 +++++++++++++++++++
 frontend/app/lib/api/types/meal-plan.ts | 27 +++++++++++++++++++--------
 3 files changed, 39 insertions(+), 9 deletions(-)
diff --git a/frontend/app/lib/api/types/analytics.ts b/frontend/app/lib/api/types/analytics.ts
index 43cb236..f0eb9d4 100644
--- a/frontend/app/lib/api/types/analytics.ts
+++ b/frontend/app/lib/api/types/analytics.ts
@@ -1,5 +1,5 @@
 /* tslint:disable */
-
+/* eslint-disable */
 /**
 /* This file was automatically generated from pydantic models by running pydantic2ts.
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
diff --git a/fronte
... [2543 more characters]
````
</details>

**19. Bash** 
````
git checkout -q frontend/app/lib/api/types/{analytics,meal-plan}.ts; git status --short; cat tests/fixtures/fixture_users.py | sed -n 1,400p | grep -n -B3 -A12 "def unprivileged_user\|def h2_user\|def user_tuple\|def unique_user"; grep -rn "def test_every_datetime_column\|look_for_date\b" -B3 -A20 tests/unit_tests | head -50; grep -rn "unprivileged\|can_organize\|can_manage_household = " tests/integration_tests/user_household_tests/test_cookbook_copy.py | head
````
<details><summary>result, 5735 chars</summary>

````
 M frontend/app/lib/api/types/household.ts
 M mealie/db/models/group/group.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/routes/households/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2027-01-02-00.00.00_2f7b9d4e6a18_add_household_notices.py
?? mealie/db/models/household/notice.py
?? mealie/repos/repository_household_notices.py
?? mealie/routes/households/controller_notices.py
?? mealie/schema/household/notice.py
53-
54-
55-@fixture(scope="module")
56:def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
57-    """Another user in the same group as `unique_user`, but in a different household"""
58-    group = api_client.get(api_routes.groups_self, headers=unique_user.token).json()
59-    household_name = random_string(12)
60-    api_client.post(
61-        api_routes.admin_households,
62-        json={
63-            "name": household_name,
64-            "groupId": group["id"],
65-        },
66-        headers=admin_token,
67-    )
68-
--
119-
120-
121-@fixture(scope="module")
122:def unprivileged_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
123-    """A user in the same household as `unique_user`, with every permission flag off"""
124-    unique_user_data = api_client.get(api_routes.users_self, headers=unique_user.token).json()
125-
126-    create_data = {
127-        "fullName": utils.random_string(),
128-        "username": utils.random_string(),
129-        "email": utils.random_email(),
130-        "password": "useruser",
131-        "group": unique_user_data["group"],
132-        "household": unique_user_data["household"],
133-        "admin": False,
134-        "canInvite": False,
--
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
270-@fixture(scope="module")
271-def unique_admin(session: Session, api_client: TestClient, unique_user: utils.TestUser):
272-    admin_user = next(_unique_user(session, api_client))
273-    # Moving a user to anothe
... [3235 more characters]
````
</details>

**20. Bash** 
````
cat > tests/integration_tests/user_household_tests/test_household_notices.py <<'EOF'
from collections.abc import Generator
from datetime import date, datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household.notice import HouseholdNotice, HouseholdNoticeKey
from mealie.lang.providers import get_locale_provider
from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def today() -> date:
    return get_utc_now().date()


def post(api_client: TestClient, user: TestUser, **data) -> dict:
    data = {"title": random_string(), "text": random_string()} | data
    response = api_client.post(api_routes.households_notices, json=data, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def shown(api_client: TestClient, user: TestUser) -> list[dict]:
    response = api_client.get(api_routes.households_notices, headers=user.token)
    assert response.status_code == 200
    return response.json()["items"]


def set_stored(user: TestUser, notice_id: str, **values) -> None:
    session = user.repos.session
    model = session.query(HouseholdNotice).filter(HouseholdNotice.id == notice_id).one()
    for key, value in values.items():
        setattr(model, key, value)
    session.commit()


@pytest.fixture(autouse=True)
def clean_up(unique_user: TestUser) -> Generator[None]:
    yield
    session = unique_user.repos.session
    session.rollback()
    session.query(HouseholdNotice).delete()
    session.query(HouseholdNoticeKey).delete()
    session.commit()


def test_post_notice(api_client: TestClient, unique_user: TestUser):
    until = (today() + timedelta(days=3)).isoformat()
    data = {"title": "  Cake  ", "text": "  Don't touch the cake in the fridge\n", "until": until}

    notice = post(api_client, unique_user, **data)

    me = api_client.get(api_routes.users_self, headers=unique_user.token).json()
    assert notice == {
        "id": notice["id"],
        "title": "Cake",
        "text": "Don't touch the cake in the fridge",
        "until": until,
        "createdBy": {"id": str(unique_user.user_id), "fullName": me["fullName"]},
    }
    assert shown(api_client, unique_user) == [notice]


def test_until_is_14_days_ahead_by_default(api_client: TestClient, unique_user: TestUser):
    assert post(api_client, unique_user)["until"] == (today() + timedelta(days=14)).isoformat()


@pytest.mark.parametrize(
    "data",
    [
        {"title": "   "},
        {"title": "a" * 101},
        {"text": " \n "},
        {"text": "a" * 2001},
        {"title": None},
        {"text": None},
        {"until": "2026-13-01"},
        {"until": f"{today().isoformat()}T00:00:00Z"},
        {"until": 1893456000},
        {"until": ""},
        {"until": (today() + 
... [9268 more characters]
````
<details><summary>result, 4074 chars</summary>

````
tests/fixtures/fixture_users.py:163:def g2_user(session: Session, admin_token, api_client: TestClient):
tests/fixtures/fixture_users.py-164-    group = random_string(12)
tests/fixtures/fixture_users.py-165-
tests/fixtures/fixture_users.py-166-    # Create the user
30:admin_users = "/api/admin/users"
58:auth_token = "/api/auth/token"
276:def admin_households_item_id(item_id):
281:def admin_users_item_id(item_id):
[INFO|migration|L611] 2026-12-30T01:52:43: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-30T01:52:43: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-30T01:52:43: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-30T01:52:43: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-30T01:52:43: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-30T01:52:43: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-30T01:52:43: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-30T01:52:43: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-30T01:52:43: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-30T01:52:43: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-30T01:52:43: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-30T01:52:43: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-30T01:52:43: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-30T01:52:43: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-30T01:52:43: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-30T01:52:43: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans
... [1574 more characters]
````
</details>

The feature and its tests are written, and the TypeScript types are regenerated. I'm running the new tests now.


**21. Bash** 
````
uv run --frozen pytest -q -n 3 -p no:logging tests/integration_tests/user_household_tests/test_household_notices.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^E |^FAILED|Error" /tmp/t.log | head -40
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**22. Bash** 
````
grep -v "^\[" /tmp/t.log | tail -20; grep -n "addopts" -A5 pyproject.toml
````
<details><summary>result, 446 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
bringing up nodes...
bringing up nodes...

.........................                                                [100%]
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
112-python_files = 'test_*'
113-python_functions = 'test_*'
````
</details>

All 25 tests pass. Next, the product record.


**23. Bash** 
````
cat > docs/product/cooking/households/notices.md <<'EOF'
# Notices

## A household has a notice board

Every member can post a notice: a title, a text and optionally until, the last day on which it is shown.
It shows who posted it.
The web app has no page for it yet; the board is reached under /api/households/notices.

## A notice is shown up to its last day

The board shows the notices of one's own household up to and including their day until, the newest posted first, all at once.
Without a day it is shown for 14 days after posting, and at most 180 days ahead can be chosen.
A day in the past is accepted and the notice is not shown.
Days change at midnight UTC.

## Changing a notice keeps its day and its place

A change sets title and text anew; without until the day stays as it was.
The notice keeps who posted it and its place in the order.
A notice that is no longer shown can still be changed, also to show it again, and taken down.

## Only the author or a manager changes a notice

The member who posted it and whoever may manage the household can change it and take it down; other members get 403.
Another household's notice does not exist: 404.

## Notices tell nobody

Posting, changing and taking down a notice sends no notification and no webhook.
EOF
python3 - <<'EOF'
import pathlib
def sub(f, old, new):
    p=pathlib.Path(f); s=p.read_text(); assert old in s,(f,old); p.write_text(s.replace(old,new,1))
d='docs/product/'
sub(d+'cooking/households/general.md','integrations and statistics, under','integrations, statistics and notices, under')
sub(d+'general.md','Households of a group share recipes and organizers; meal plans, shopping lists and integrations are','Households of a group share recipes and organizers; meal plans, shopping lists, notices and integrations are')
s=pathlib.Path(d+'cooking/general.md').read_text().split('\n## ')
for i,sec in enumerate(s):
    if sec.split('\n')[0] in ("What runs out runs out after 14 days, at most after 180","What shapes the household for everybody takes the permission to organize","What people write to each other stays behind the sign-in"):
        lines=sec.split('\n')
        for j,l in enumerate(lines):
            if l.startswith('Holds in:'):
                lines[j]=l[:-1]+', [Notices](households/notices.md).'
        s[i]='\n'.join(lines)
pathlib.Path(d+'cooking/general.md').write_text('\n## '.join(s))
EOF
git diff docs; uv run --frozen ruff format --check mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5
uv run --frozen pytest -q -n 3 -p no:logging tests/integration_tests/test_route_permissions.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/unit_tests/schema_tests > /tmp/t2.log 2>&1; echo $?; grep -v "^\[" /tmp/t2.log | grep -E "passed|failed|^FAILED" | tail -20; ls tests/unit_tests tests/integration_tests
````
<details><summary>result, 5748 chars</summary>

````
diff --git a/docs/product/cooking/general.md b/docs/product/cooking/general.md
index 14775e4..f6ffcf1 100644
--- a/docs/product/cooking/general.md
+++ b/docs/product/cooking/general.md
@@ -103,7 +103,7 @@ Whatever ends by itself at a date ends 14 days after it was made if nobody says
 A date more than 180 days ahead is refused with 422.
 Share links of recipes are older and keep their 30 days.
 
-Holds in: [Share links](recipes/comments-ratings-sharing/share-links.md), [Members and invitations](households/members-and-invitations.md).
+Holds in: [Share links](recipes/comments-ratings-sharing/share-links.md), [Members and invitations](households/members-and-invitations.md), [Notices](households/notices.md).
 
 ## A revoked link closes everything it opened
 
@@ -223,7 +223,7 @@ Cookbooks, meal plan rules, recipe actions and whatever else changes what all me
 The older calls for creating them don't check that yet.
 A single entry on a board or a list shapes nothing.
 
-Holds in: [Webhooks and notifiers](households/webhooks-notifiers-actions.md), [Meal plan rules](meal-plan/random-meals-and-rules.md), [Cookbooks](recipes/cookbooks-organizers/cookbooks.md).
+Holds in: [Webhooks and notifiers](households/webhooks-notifiers-actions.md), [Meal plan rules](meal-plan/random-meals-and-rules.md), [Cookbooks](recipes/cookbooks-organizers/cookbooks.md), [Notices](households/notices.md).
 
 ## A private household keeps its things from the other households
 
@@ -258,7 +258,7 @@ Holds in: [Public groups](public-access/exploring-public-groups.md), [Cookbooks]
 What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews.
 Comments that stand directly under a recipe are the one exception, they are meant for its readers.
 
-Holds in: [Shared recipes and media](public-access/shared-recipes-and-media.md), [Comments](recipes/comments-ratings-sharing/comments.md), [Household preferences](households/preferences-and-profile.md).
+Holds in: [Shared recipes and media](public-access/shared-recipes-and-media.md), [Comments](recipes/comments-ratings-sharing/comments.md), [Household preferences](households/preferences-and-profile.md), [Notices](households/notices.md).
 
 ## A secret link does not travel on
 
diff --git a/docs/product/cooking/households/general.md b/docs/product/cooking/households/general.md
index d50f9c8..afa0949 100644
--- a/docs/product/cooking/households/general.md
+++ b/docs/product/cooking/househo
... [3248 more characters]
````
</details>

**24. Bash** 
````
sed -i 's/from datetime import date, datetime, timedelta/from datetime import UTC, date, datetime, timedelta/; s/moment = datetime(2020, 1, 1)/moment = datetime(2020, 1, 1, tzinfo=UTC)/' tests/integration_tests/user_household_tests/test_household_notices.py && uv run --frozen ruff check --fix mealie tests; uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; git diff --stat; uv run --frozen mypy mealie 2>&1 | tail -1
uv run --frozen pytest -n 3 -p no:logging -o addopts="-ra" tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/integration_tests/test_repository_factory.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/user_household_tests tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/unit_tests/schema_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_auto_init_config.py tests/unit_tests/test_code_generation.py > /tmp/t2.log 2>&1; echo $?; grep -v "^\[" /tmp/t2.log | grep -E " passed| failed|^FAILED|^SKIPPED" | tail -20
````
<details><summary>result, 1467 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 2 errors (2 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 729 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 docs/product/cooking/general.md                |  6 +++---
 docs/product/cooking/households/general.md     |  2 +-
 docs/product/general.md                        |  2 +-
 frontend/app/lib/api/types/household.ts        | 19 +++++++++++++++++++
 mealie/db/models/group/group.py                |  3 +++
 mealie/db/models/household/__init__.py         |  3 +++
 mealie/db/models/household/household.py        |  4 ++++
 mealie/lang/messages/en-US.json                |  3 +++
 mealie/repos/repository_factory.py             | 17 +++++++++++++++++
 mealie/routes/households/__init__.py           |  2 ++
 mealie/schema/household/__init__.py            |  5 +++++
 mealie/services/backups_v2/alchemy_exporter.py |  2 +-
 tests/utils/api_routes/__init__.py             |  7 +++++++
 13 files changed, 69 insertions(+), 6 deletions(-)
Success: no issues found in 503 source files
0
============================= 889 passed in 31.02s =============================
````
</details>

Checks are green. Going back through the change as the record's review steps ask, I found two sentences without a test and one that reads like a plan. Fixing those.


**25. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path('docs/product/cooking/households/notices.md'); s=p.read_text()
s=s.replace("The web app has no page for it yet; the board is reached under /api/households/notices.","The web app has no page for it; the board is reached under /api/households/notices.")
s=s.replace("## Notices tell nobody","## The board goes with its household\n\nWhen a household, which then has no members, is deleted, its notices are deleted too, whoever posted them.\n\n## Notices tell nobody")
p.write_text(s)
p=pathlib.Path('tests/integration_tests/user_household_tests/test_household_notices.py'); s=p.read_text()
s=s.replace('''def test_other_households_and_groups_see_nothing(''','''def test_a_change_keeps_the_place_and_can_show_a_notice_again(api_client: TestClient, unique_user: TestUser):
    older = post(api_client, unique_user, until=(today() - timedelta(days=1)).isoformat())
    newer = post(api_client, unique_user)
    assert shown(api_client, unique_user) == [newer]

    until = today().isoformat()
    response = api_client.put(
        api_routes.households_notices_item_id(older["id"]),
        json={"title": "again", "text": "again", "until": until},
        headers=unique_user.token,
    )

    assert response.status_code == 200
    assert shown(api_client, unique_user) == [newer, response.json()]


def test_other_households_and_groups_see_nothing(''')
p.write_text(s)
EOF
uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests
uv run --frozen pytest -n 3 -p no:logging -o addopts="" tests/integration_tests/user_household_tests/test_household_notices.py 2>&1 | grep -E "passed|failed" | grep -v "^\["
cat > /tmp/drift.py <<'EOF'
import os, tempfile
from alembic import command
from alembic.autogenerate import compare_metadata
from alembic.config import Config
from alembic.migration import MigrationContext
import sqlalchemy as sa
from mealie.core.config import get_app_settings
from mealie.db.init_db import ALEMBIC_DIR
from mealie.db.models._model_base import SqlAlchemyBase
import mealie.db.models._all_models  # noqa
url = get_app_settings().DB_URL
cfg = Config(str(ALEMBIC_DIR / "alembic.ini"))
command.upgrade(cfg, "head")
e = sa.create_engine(url)
with e.connect() as c:
    print(url.rsplit('/',1)[-1], [d for d in compare_metadata(MigrationContext.configure(c), SqlAlchemyBase.metadata) if "notice" in str(d)])
command.downgrade(cfg, "-1"); command.upgrade(cfg, "head"); print("down/up ok")
EOF
D=$(mktemp -d); TESTING=True PRODUCTION=False DATA_DIR=$D uv run --frozen python /tmp/drift.py 2>&1 | grep -v "^\[" | tail -8; git status --short
````
<details><summary>result, 1450 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
730 files already formatted
============================== 26 passed in 7.78s ==============================
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie.db []
down/up ok
 M docs/product/cooking/general.md
 M docs/product/cooking/households/general.md
 M docs/product/general.md
 M frontend/app/lib/api/types/household.ts
 M mealie/db/models/group/group.py
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/household.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_factory.py
 M mealie/routes/households/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M tests/utils/api_routes/__init__.py
?? docs/product/cooking/households/notices.md
?? mealie/alembic/versions/2027-01-02-00.00.00_2f7b9d4e6a18_add_household_notices.py
?? mealie/db/models/household/notice.py
?? mealie/repos/repository_household_notices.py
?? mealie/routes/households/controller_notices.py
?? mealie/schema/household/notice.py
?? tests/integration_tests/user_household_tests/test_household_notices.py
````
</details>

**26. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log: household notices

- (minor) `dev/code-generation/main.py schema routes` without env vars died with "AppSettings PRODUCTION Field required". Set PRODUCTION=False TESTING=True.
- (minor) The schema generator also reordered `__init__.py` files in six unrelated schema folders. Wanted: only the affected one changes. Reverted the other six.
- (minor) TypeScript types: frontend dependencies are not installed and `json2ts` is not on PATH. Used json-schema-to-typescript 15.0.4 from the pnpm dlx cache (the cached 17.0.2 changes the output of empty interfaces). The generator's final `pnpm lint --fix` step still failed (no `.nuxt/eslint.config.mjs`), so the types are not lint-checked. Kept only the generator output for `household.ts`.
- (minor, not fixed) `meal-plan.ts` is stale on main (the PlanEntryCopy types are missing). The generator adds them; reverted as unrelated.
- (guess) The request lists id, title, text, until for the answer; the product rules require createdBy on such records. Added createdBy.
- (guess) Nothing says whose clock decides "today"; households have no time zone. Used UTC.
- (guess, matters) Deleting an empty household deletes its notices, like its cookbooks and shopping trips. This can be read as against "Deleting never takes along what somebody else wrote". Left that rule unchanged and recorded the behaviour in notices.md for the owner.
EOF
cd /work/mealie && git add -A && git commit -qm "feat: add a notice board for households

Add GET and POST /api/households/notices and PUT and DELETE
/api/households/notices/{id}. A migration adds the tables household_notices
and household_notice_keys, and backups restore the new date column.

The TypeScript types hold the generator output for household.ts only and
are not linted: the frontend dependencies are not installed.
````
<details><summary>result, 47 chars</summary>

````
6bdd5b4 feat: add a notice board for households
````
</details>

The household notice board is built and committed as `6bdd5b4`: `GET` and `POST /api/households/notices`, `PUT` and `DELETE /{id}`, a database migration and tests.

**Decisions for you** (all under "Notices" in `docs/product/cooking/households/notices.md`)
1. **The board goes with its household:** deleting an empty household deletes its notices, even those by people who moved out. This can be read as breaking "Deleting never takes along what somebody else wrote". I left that rule unchanged; please confirm this case or say the notices must survive.
2. **Only the author or a manager changes a notice:** this follows your existing rule, although you only said every member can post. Others get 403.
3. **Shown up to its last day:** without `until` a notice lasts 14 days, and more than 180 days ahead is refused (existing rule). A past day is accepted and the notice is simply not shown.
4. **Days change at midnight UTC:** households have no time zone, so west of Greenwich a notice disappears during the evening of its last day or earlier.
5. **A change keeps its day and place:** `PUT` without `until` keeps the stored day, and an edited notice doesn't move to the top.
6. **Notices tell nobody:** no notification or webhook.

Your other standing rules also apply: the answer includes `createdBy` besides the four fields you listed, titles are limited to 100 characters and texts to 2000, and a repeated `POST` with the same `Idempotency-Key` adds nothing.

**Checks**
- **Lint and types:** `ruff check`, `ruff format --check` and `mypy` pass.
- **Tests:** a run of the household, admin, repository, schema, backup, permission and migration tests gave 889 passed. I then added one notice test, and the notice tests passed (26). I did not run the full suite.
- **Migration:** upgrade, downgrade and upgrade again work on SQLite, with no difference from the models. PostgreSQL was not tested.
- **TypeScript types:** `household.ts` is generated, but the generator's lint step failed because frontend dependencies aren't installed.

`meal-plan.ts` was already out of date before this change (the meal plan copy types are missing). I left it alone. The work log is in `/work/handoff/worklog.md`.
