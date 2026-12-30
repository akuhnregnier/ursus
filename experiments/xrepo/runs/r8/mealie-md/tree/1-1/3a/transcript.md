# 1-1 / 3a


**1. Bash** 
````
cd /work/mealie; git log --oneline | head -5; git status --short; ls docs/product /work/handoff; cat docs/product/README.md
````
<details><summary>result, 3828 chars</summary>

````
196b4a3 fix: don't report another group's food as on hand
28a5894 feat: treat checked shopping items as bought
fa830d6 fix: close gaps found in the review of comment answers
48af83b feat: answer recipe comments
4f7a48d fix: answer bad trip requests with a clear 4xx
/work/handoff:

docs/product:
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

## How a change is reviewed

After the merge these files have to be true for
... [1328 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; find . -name '*.md' | xargs wc -c; cat general.md accounts/general.md cooking/general.md 2>/dev/null; grep -rn '^#' . 
````
<details><summary>result, 2137 chars</summary>

````
<persisted-output>
Output too large (223.3KB). Full output saved to: /root/.claude/projects/-work-mealie/d561ecba-0c27-4ff4-8897-c3ffd4df9b35/tool-results/bxoiwfndw.txt

Preview (start and end):
 12387 ./cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13646 ./cooking/recipes/cookbooks-organizers/query-filters.md
  9272 ./cooking/recipes/cookbooks-organizers/cookbooks.md
  1412 ./cooking/recipes/cookbooks-organizers/general.md
 10718 ./cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  6068 ./cooking/recipes/comments-ratings-sharing/comments.md
  7611 ./cooking/recipes/comments-ratings-sharing/share-links.md
[… 221.4KB omitted …]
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
cd /work/mealie; grep -rniI cookbook mealie --include=*.py -l | head -40; grep -rli cookbook docs/product tests; cat CONTRIBUTING.md | sed -n '/Writing Style/,+30p'
````
<details><summary>result, 7450 chars</summary>

````
mealie/routes/recipe/_base.py
mealie/routes/recipe/recipe_crud_routes.py
mealie/routes/explore/controller_public_recipes.py
mealie/routes/explore/__init__.py
mealie/routes/explore/controller_public_cookbooks.py
mealie/routes/households/controller_cookbooks.py
mealie/routes/households/__init__.py
mealie/schema/response/pagination.py
mealie/schema/analytics/analytics.py
mealie/schema/household/group_events.py
mealie/schema/cookbook/cookbook.py
mealie/schema/cookbook/__init__.py
mealie/db/models/recipe/category.py
mealie/db/models/recipe/tag.py
mealie/db/models/recipe/tool.py
mealie/db/models/group/group.py
mealie/db/models/household/cookbook.py
mealie/db/models/household/household.py
mealie/db/models/household/__init__.py
mealie/db/models/household/events.py
mealie/db/init_db.py
mealie/repos/public_visibility.py
mealie/repos/repository_recipes.py
mealie/repos/repository_cookbooks.py
mealie/repos/repository_factory.py
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py
mealie/alembic/versions/2023-02-07-20.57.21_ff5f73b01a7a_add_missing_foreign_key_and_order_.py
mealie/alembic/versions/2024-10-08-21.17.31_86054b40fd06_added_query_filter_string_to_cookbook_.py
mealie/alembic/versions/2026-10-13-12.00.00_3697d65c5f92_clear_legacy_organizer_join_tables.py
mealie/alembic/versions/2022-03-31-19.19.55_59eb59135381_add_tags_to_cookbooks.py
mealie/alembic/versions/2024-07-12-16.16.29_feecc8ffb956_add_households.py
mealie/alembic/versions/2022-04-03-10.48.51_09dfc897ad62_add_require_all_for_cookbook_filters.py
mealie/alembic/versions/2023-10-04-14.29.26_dded3119c1fe_added_unique_constraints.py
mealie/services/recipe/recipe_pdf_service.py
mealie/services/migrations/cookn.py
mealie/services/analytics/service_analytics.py
mealie/services/event_bus_service/event_types.py
docs/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
docs/product/cooking/recipes/cookbooks-organizers/query-filters.md
docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md
docs/product/cooking/recipes/cookbooks-organizers/general.md
docs/product/cooking/recipes/recipe-basics/search-and-suggestions.md
docs/product/cooking/recipes/importing/migrations-bulk-and-zip.md
docs/product/cooking/recipes/general.md
docs/product/cooking/households/preferences-and-profile.md
docs/product/cooking/households/webhooks-notifiers-actions.md
docs/product/cooking/general.md
docs/product/cooking/public-access/visitors-in-the-web-app.md
docs/product/cooking/public-access/
... [4950 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product; cat general.md
````
<details><summary>result, 19496 chars</summary>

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
... [16996 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product; cat cooking/general.md cooking/recipes/general.md cooking/recipes/cookbooks-organizers/general.md
````
<details><summary>result, 23582 chars</summary>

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
... [21082 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product/cooking; cat recipes/cookbooks-organizers/cookbooks.md recipes/cookbooks-organizers/query-filters.md
````
<details><summary>result, 22916 chars</summary>

````
# Cookbooks of a household

## A new cookbook that the product makes goes to the end

When the product makes a cookbook, its position is one more than the highest position in the household.
The app sorts by position, and with equal ones the order jumps.

## A household has at most 30 cookbooks

A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people.
The app loads them all at every start.
The older call for creating one doesn't check it yet.

## Cookbooks

Saved views of the group's recipes.

### The group reads a cookbook, only its household changes it

Every member of the group can list and open the cookbooks of all its households and see their recipes.
Only members of the cookbook's household can change, reorder or delete it; for others the answer is 404.
Nobody of another group can read it.

### A cookbook stores a query filter, not recipes

A cookbook holds no list of recipes: its recipes are whatever matches its query filter when it is read.
What a cookbook selects is expressed only in that filter, not in separate category, tag or tool fields.

Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
The earlier per-organizer fields are deprecated in favor of it.

### Cookbook: a named query filter over the group's recipes

A cookbook has a name, slug, description, position, a public flag (off by default) and a query filter.
It belongs to the household that made it, within its group; its slug is unique within the group.

### Saving a cookbook checks name and filter and sets the slug

Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
The slug follows the name, whatever slug is sent; a taken one gets a number appended.

### Several cookbooks are updated at once to reorder them

PUT /api/households/cookbooks takes a list of cookbooks and stores each with its position.

### A cookbook shows the matching recipes of all households

GET /api/recipes?cookbook={id or slug} returns the recipes of every household of the group that match the cookbook's filter; an empty filter matches all.
A queryFilter of the request narrows them further; its category, tag, tool, food and household parameters are ignored.
An unknown cookbook gets 404.

### Visitors see public cookbooks and only public recipes in them

Under /api/explore/groups/{g
... [20416 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_cookbooks.py schema/cookbook/cookbook.py repos/repository_cookbooks.py db/models/household/cookbook.py; grep -n 'cookbook' -i repos/repository_factory.py
````
<details><summary>result, 15747 chars</summary>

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
... [13247 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; grep -rniE 'idempot' mealie tests --include=*.py | head -20; grep -rniE 'canOrganize|can_organize' mealie --include=*.py | head -20; cat mealie/routes/_base/permissions.py mealie/routes/_base/mixins.py mealie/routes/_base/base_controllers.py; grep -rn '"exceptions"\|"cookbook\|permission' mealie/lang/messages/en-US.json; grep -rnE '\(\{?(n|i|count|counter|number)\}?\)|\(2\)' mealie --include=*.py | head; grep -rn 'private_household' mealie --include=*.py | head -20
````
<details><summary>result, 20229 chars</summary>

````
mealie/routes/households/controller_shopping_lists.py:246:    def finish_trip(self, item_id: UUID4, idempotency_key: str | None = Header(None)):
mealie/routes/households/controller_shopping_lists.py:250:            idempotency_key,
mealie/routes/comments/__init__.py:75:    def create_reply(self, item_id: UUID, data: RecipeCommentReplyCreate, idempotency_key: str | None = Header(None)):
mealie/routes/comments/__init__.py:82:        if idempotency_key and (reply := self.repo.get_repeated_reply(item_id, self.user.id, idempotency_key)):
mealie/routes/comments/__init__.py:93:        return self.repo.add_reply(item_id, self.user.id, data.text, idempotency_key)
mealie/routes/_base/controller.py:68:    Idempotently modifies the provided `cls`, performing the following modifications:
mealie/db/models/recipe/comment.py:60:    The first answer to a request with an Idempotency-Key. It is kept apart from the comment,
mealie/db/models/household/shopping_trip.py:53:    idempotency_key: Mapped[str | None] = mapped_column(String)
mealie/repos/repository_recipe_comments.py:12:IDEMPOTENCY_WINDOW = timedelta(hours=24)
mealie/repos/repository_recipe_comments.py:16:    def get_repeated_reply(self, item_id: UUID4, user_id: UUID4, idempotency_key: str) -> RecipeCommentOut | None:
mealie/repos/repository_recipe_comments.py:21:            RecipeCommentReplyKey.call_key == f"{item_id}:{idempotency_key}",
mealie/repos/repository_recipe_comments.py:22:            RecipeCommentReplyKey.created_at > get_utc_now() - IDEMPOTENCY_WINDOW,
mealie/repos/repository_recipe_comments.py:27:    def add_reply(self, item_id: UUID4, user_id: UUID4, text: str, idempotency_key: str | None) -> RecipeCommentOut:
mealie/repos/repository_recipe_comments.py:37:            if idempotency_key and (reply := self.get_repeated_reply(item_id, user_id, idempotency_key)):
mealie/repos/repository_recipe_comments.py:51:            if idempotency_key:
mealie/repos/repository_recipe_comments.py:52:                self._remember_reply(item_id, user_id, idempotency_key, model)
mealie/repos/repository_recipe_comments.py:61:    def _remember_reply(self, item_id: UUID4, user_id: UUID4, idempotency_key: str, model: RecipeComment) -> None:
mealie/repos/repository_recipe_comments.py:62:        expired = RecipeCommentReplyKey.created_at <= get_utc_now() - IDEMPOTENCY_WINDOW
mealie/repos/repository_recipe_comments.py:71:                call_key=f"{item_id}:{idempotency_key}",
mealie/repos/repository_shopping_trips.py:21:IDEMPOTE
... [17729 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; cat tests/integration_tests/user_household_tests/test_group_cookbooks.py | head -90; cat mealie/lang/messages/en-US.json | head -60; cat docs/product/cooking/households/preferences-and-profile.md | grep -B3 -A8 -i private; ls tests/fixtures; grep -n 'def ' tests/fixtures/fixture_users.py | head -20; ls mealie/db/models mealie/alembic/versions | tail -8; grep -rn 'session_context\|repeat\|scheduler' mealie/services/scheduler/scheduler_registry.py | head
````
<details><summary>result, 10102 chars</summary>

````
import random
from collections.abc import Generator
from dataclasses import dataclass
from uuid import UUID

import pytest
from fastapi.testclient import TestClient
from pydantic import UUID4

from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def get_page_data(group_id: UUID | str, household_id: UUID4 | str):
    name_and_slug = random_string(10)
    return {
        "name": name_and_slug,
        "slug": name_and_slug,
        "description": "",
        "position": 0,
        "query_filter_string": "",
        "group_id": str(group_id),
        "household_id": str(household_id),
    }


@dataclass
class TestCookbook:
    id: UUID4
    slug: str
    name: str
    data: dict


@pytest.fixture(scope="function")
def cookbooks(unique_user: TestUser) -> Generator[list[TestCookbook]]:
    database = unique_user.repos

    data: list[CookBookOut] = []
    yield_data: list[TestCookbook] = []
    for _ in range(3):
        cb = database.cookbooks.create(CookBookSave(**get_page_data(unique_user.group_id, unique_user.household_id)))
        assert cb.slug
        data.append(cb)
        yield_data.append(TestCookbook(id=cb.id, slug=cb.slug, name=cb.name, data=cb.model_dump()))

    yield yield_data

    for cb in data:
        try:
            database.cookbooks.delete(cb.id)
        except Exception:
            pass


def test_create_cookbook(api_client: TestClient, unique_user: TestUser):
    page_data = get_page_data(unique_user.group_id, unique_user.household_id)
    response = api_client.post(api_routes.households_cookbooks, json=page_data, headers=unique_user.token)
    assert response.status_code == 201
    assert response.json()["groupId"] == unique_user.group_id
    assert response.json()["householdId"] == unique_user.household_id


@pytest.mark.parametrize("name_input", ["", " ", "@"])
def test_create_cookbook_bad_name(api_client: TestClient, unique_user: TestUser, name_input: str):
    data = {
        "name": name_input,
        "slug": name_input,
        "description": "",
        "position": 0,
        "categories": [],
        "group_id": str(unique_user.group_id),
        "household_id": str(unique_user.household_id),
    }

    response = api_client.post(api_routes.households_cookbooks, json=data, headers=unique_user.token)
    assert response.status_code == 422


@pytest.m
... [7602 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; sed -n 85,120p mealie/lang/messages/en-US.json; cat mealie/db/models/recipe/comment.py mealie/repos/repository_recipe_comments.py; sed -n 60,105p mealie/routes/comments/__init__.py; grep -rln 'recipe_comment_reply_keys' mealie/alembic/versions; grep -rn 'RecipeCommentReplyKey' mealie tests; grep -rn '^down_revision\|^revision' mealie/alembic/versions | awk -F: '{print}' | python3 -c "
import sys,re
r=set();d=set()
for l in sys.stdin:
    f,v=l.split(':',1)
    ids=re.findall(r'[0-9a-f]{12}',v.split('=')[1])
    (r if v.startswith('revision') else d).update(ids)
print('head',r-d)"
grep -n 'head\|3697d\|latest' tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py | head; grep -rn 'def get_utc_now' mealie
````
<details><summary>result, 12464 chars</summary>

````
    },
    "group": {
        "report-deleted": "Report deleted."
    },
    "comment": {
        "answer-empty": "Write something before you answer",
        "answer-too-long": "An answer has at most {max} characters"
    },
    "exceptions": {
        "permission-denied": "You do not have permission to perform this action",
        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
        "no-entry-found": "The requested resource was not found",
        "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
        "integrity-error": "Database integrity error",
        "username-conflict-error": "This username is already taken",
        "email-conflict-error": "This email is already in use"
    },
    "notifications": {
        "generic-created": "{name} was created",
        "generic-updated": "{name} was updated",
        "generic-created-with-url": "{name} has been created, {url}",
        "generic-updated-with-url": "{name} has been updated, {url}",
        "generic-duplicated": "{name} has been duplicated",
        "generic-deleted": "{name} has been deleted",
        "logged-out": "Logged out",
        "event-title": {
            "test-message": "Test Message",
            "webhook-task": "Webhook Task",
            "recipe-created": "Recipe Created",
            "recipe-updated": "Recipe Updated",
            "recipe-deleted": "Recipe Deleted",
            "user-signup": "User Signup",
            "data-migrations": "Data Migrations",
            "data-export": "Data Export",
            "data-import": "Data Import",
            "mealplan-entry-created": "Meal Plan Entry Created",
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, ForeignKey, String, orm, sql
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models._model_base import BaseMixins, SqlAlchemyBase
from mealie.db.models._model_utils.auto_init import auto_init
from mealie.db.models._model_utils.datetime import NaiveDateTime, get_utc_now
from mealie.db.models._model_utils.guid import GUID

if TYPE_CHECKING:
    from ..users import User
    from . import RecipeModel


class RecipeComment(SqlAlchemyBase, BaseMixins):
    __tablename__ = "recipe_comments"
    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    text: Mapped[str | None]
... [9964 more characters]
````
</details>

I've read the rules that apply to a copy (permission, 30-cookbook limit, naming, private households, repeated requests). Next I'm checking how migrations and the repeat-request key are done here.


**11. Bash** 
````
cd /work/mealie; cat mealie/alembic/versions/2026-12-31*answers.py; uv run --frozen alembic -c mealie/alembic/alembic.ini heads 2>&1 | tail -3; ls mealie/alembic mealie/alembic.ini; sed -n 150,200p tests/unit_tests/services_tests/backup_v2_tests/test_backup_v2.py; grep -rn '8b2d5f0c7a41' mealie tests --include=*.py; grep -n 'recipe.comment\|RecipeComment' mealie/db/models/recipe/__init__.py; cat mealie/db/models/household/__init__.py; grep -n 'recipe_comment_reply_keys\|reply_keys' -r mealie/services; sed -n 120,175p tests/fixtures/fixture_users.py
````
<details><summary>result, 8189 chars</summary>

````
"""add answers to recipe comments

Revision ID: 8b2d5f0c7a41
Revises: c4e7a1b9d2f6
Create Date: 2026-12-31 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

import mealie.db.migration_types

# revision identifiers, used by Alembic.
revision = "8b2d5f0c7a41"
down_revision: str | None = "c4e7a1b9d2f6"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("recipe_comments") as batch_op:
        batch_op.add_column(sa.Column("edited_at", sa.DateTime(), nullable=True))
        batch_op.add_column(sa.Column("is_answer", sa.Boolean(), nullable=False, server_default=sa.false()))
        batch_op.add_column(sa.Column("parent_id", mealie.db.migration_types.GUID(), nullable=True))
        batch_op.create_foreign_key(
            "fk_recipe_comments_parent_id", "recipe_comments", ["parent_id"], ["id"], ondelete="SET NULL"
        )
        batch_op.create_index(op.f("ix_recipe_comments_parent_id"), ["parent_id"])

    op.create_table(
        "recipe_comment_reply_keys",
        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
        sa.Column("user_id", mealie.db.migration_types.GUID(), nullable=False),
        sa.Column("call_key", sa.String(), nullable=False),
        sa.Column("response", sa.String(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("update_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    for column in ["created_at", "user_id", "call_key"]:
        op.create_index(op.f(f"ix_recipe_comment_reply_keys_{column}"), "recipe_comment_reply_keys", [column])


def downgrade():
    op.drop_table("recipe_comment_reply_keys")

    with op.batch_alter_table("recipe_comments") as batch_op:
        batch_op.drop_index(op.f("ix_recipe_comments_parent_id"))
        batch_op.drop_constraint("fk_recipe_comments_parent_id", type_="foreignkey")
        batch_op.drop_column("parent_id")
        batch_op.drop_column("is_answer")
        batch_op.drop_column("edited_at")
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
ls: cannot access 'mealie/alembic.ini': No such file or directory
mealie/alembic:
README
__pycache__
alembic.ini
env.py
script.py.mako
versions
        | owner_ids("cookbooks_to_tools", "cookb
... [5689 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; grep -rln 'RequirePermission\|Perm\.' tests; grep -n -A12 'dev:generate' mise.toml; cat dev/code-generation/main.py; which npx node json2ts; cat mealie/schema/cookbook/__init__.py; ls mealie/services/household_services
````
<details><summary>result, 3205 chars</summary>

````
tests/integration_tests/test_route_permissions.py
tests/integration_tests/__pycache__/test_route_permissions.cpython-314-pytest-9.2.0.pyc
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
        invalid_generators = [g for g in args.generators if g not in all_generators]
        if invalid_generators:
            log.error(f"Invalid generator(s): {', '.join(invalid_generators)}")
            log.info(f"Available generators: {', '.join(all_generators.keys())}")
            return

        generators_to_run = [(all_generators[g][0], all_generators[g][1]) for g in args.generators]
    else:
        # Run all generators (default behavior)
        generators_to_run = 
... [705 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
import re
def sub(p, old, new, count=1):
    s=open(p).read(); assert old in s, (p,old); open(p,'w').write(s.replace(old,new,count))

p='mealie/schema/cookbook/cookbook.py'
sub(p,'''class CookBookSave(CookBookCreate):''','''class CookBookCopyCreate(MealieModel):
    name: str | None = None

    @field_validator("name")
    def validate_name(cls, name: str | None) -> str | None:
        if name is None:
            return None

        name = name.strip()
        if not slugify(name):
            raise ValueError("Name cannot be empty")
        if len(name) > MAX_NAME_LENGTH:
            raise ValueError(f"Name cannot have more than {MAX_NAME_LENGTH} characters")

        return name


class CookBookSave(CookBookCreate):''')
sub(p,'logger = get_logger()\n','logger = get_logger()\n\nMAX_NAME_LENGTH = 100\n')

p='mealie/db/models/household/cookbook.py'
s=open(p).read()
s+='''

class CookBookCopyKey(SqlAlchemyBase, BaseMixins):
    """
    The first answer to a copy request with an Idempotency-Key. It is kept apart from the cookbook,
    so that a repeat adds nothing also after the copy or the original was deleted.
    """

    __tablename__ = "cookbook_copy_keys"
    id: Mapped[guid.GUID] = mapped_column(guid.GUID, primary_key=True, default=guid.GUID.generate)
    user_id: Mapped[guid.GUID] = mapped_column(guid.GUID, nullable=False, index=True)
    call_key: Mapped[str] = mapped_column(String, nullable=False, index=True)
    response: Mapped[str] = mapped_column(String, nullable=False)

    @auto_init()
    def __init__(self, **_) -> None:
        pass
'''
open(p,'w').write(s)
p='mealie/db/models/household/__init__.py'
sub(p,'from .cookbook import CookBook\n','from .cookbook import CookBook, CookBookCopyKey\n')
sub(p,'    "CookBook",\n','    "CookBook",\n    "CookBookCopyKey",\n')

p='mealie/repos/repository_cookbooks.py'
sub(p,'''import re
from collections.abc import Iterable
''','''import re
from collections.abc import Iterable
from datetime import timedelta
from itertools import count
''')
sub(p,'from sqlalchemy.exc import IntegrityError\n','''from sqlalchemy import delete, select, update
from sqlalchemy.exc import IntegrityError
''')
sub(p,'''from mealie.db.models.household.cookbook import CookBook
''','''from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household.cookbook import CookBook, CookBookCopyKey
from mealie.db.models.household.household import Household
''')
sub(p,'''class RepositoryCookbooks''','''IDEMPOTENCY_WINDOW = timedelta(hours=24)
MAX_COOKBOOKS_PER_HOUSEHOLD = 30
MAX_SLUG_NUMBER = 9


class CookbookLimitReached(Exception):
    pass


class CookbookSlugsUsedUp(Exception):
    pass


class RepositoryCookbooks''')
s=open(p).read()
s+='''
    def get_repeated_copy(self, user_id: UUID4, call_key: str) -> CookBookOut | None:
        """The copy which this user already got from the call with this key, if it was within the last 24 hours"""

        stmt = select(Cook
... [11152 more characters]
````
<details><summary>result, 2758 chars</summary>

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
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/cookbook.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M mealie/schema/group/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
?? mealie/alembic/versions/2027-01-01-00.00.00_5e9a3c1b7d24_add_cookbook_copy_keys.py
 mealie/db/models/household/__init__.py           |   3 +-
 mealie/db/models/household/cookbook.py           |  17 ++++
 mealie/lang/messages/en-US.json                  |   6 ++
 mealie/repos/repository_cookbooks.py             | 121 ++++++++++++++++++++++-
 mealie/routes/_base/permissions.py               |   9 +-
 mealie/routes/households/controller_cookbooks.py |  93 ++++++++++++++---
 mealie/schema/_mealie/__init__.py                |   8 +-
 mealie/schema/admin/__init__.py                  |  16 +--
 mealie/schema/cookbook/__init__.py               |  11 ++-
 mealie/schema/cookbook/cookbook.py               |  19 ++++
 mealie/schema/group/__init__.py  
... [258 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; uv run --frozen python dev/code-generation/main.py schema data-paths routes locales 2>&1 | tail -5; uv run --frozen ruff format mealie tests; uv run --frozen ruff check --fix mealie tests; git status --short; sed -n 180,265p dev/code-generation/gen_ts_types.py; grep -n CookBookCreate -r frontend/app/lib/api/types; grep -n cookbook tests/utils/api_routes/__init__.py
````
<details><summary>result, 5258 chars</summary>

````
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
723 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 1 error (1 fixed, 0 remaining).
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/cookbook.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M mealie/schema/group/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
?? mealie/alembic/versions/2027-01-01-00.00.00_5e9a3c1b7d24_add_cookbook_copy_keys.py
        with open(file) as f:
            for i, line in enumerate(f.readlines()):
                if i in lines_to_skip:
                    continue

                if type_name := extract_property_type_name(line):
                    if type_name in replacement_map:
                        line = line.replace(type_name, replacement_map[type_name])

                lines.append(line)

        with open(file, "w") as f:
            f.writelines(lines)

    def path_to_module(path: Path) -> str:
        return ".".join(path.relative_to(PROJECT_DIR).parts)

    schema_path = PROJECT_DIR / "mealie" / "schema"
    types_dir = PROJECT_DIR / "frontend" / "app" / "lib" / "api" / "types"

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
 
... [2758 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie; git diff mealie/schema/group/__init__.py | head -30; git checkout -q mealie/schema/{_mealie,admin,group,openai,response,user}/__init__.py; cat mealie/schema/cookbook/__init__.py; PRODUCTION=false uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | tail -3; git status --short; PRODUCTION=false uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iE 'error|json2ts|not found|fail' | head -20; git status --short frontend; which json2ts pnpm
````
<details><summary>result (error), 3623 chars</summary>

````
Exit code 1
diff --git a/mealie/schema/group/__init__.py b/mealie/schema/group/__init__.py
index 5c5ff7b..563d093 100644
--- a/mealie/schema/group/__init__.py
+++ b/mealie/schema/group/__init__.py
@@ -22,14 +22,12 @@ from .group_seeder import SeederConfig
 from .group_statistics import GroupStorage
 
 __all__ = [
-    "GroupPreferencesCreate",
-    "GroupPreferencesOut",
-    "GroupPreferencesUpdate",
     "GroupDataExport",
+    "GroupAdminUpdate",
+    "SeederConfig",
     "DataMigrationCreate",
     "SupportedMigrations",
-    "SeederConfig",
-    "GroupAdminUpdate",
+    "GroupStorage",
     "AIPromptMode",
     "AIPromptOut",
     "AIPromptOverrideCreate",
@@ -43,5 +41,7 @@ __all__ = [
     "AIProviderSummary",
     "AIProviderTestResult",
     "AIProviderUpdate",
-    "GroupStorage",
+    "GroupPreferencesCreate",
+    "GroupPreferencesOut",
+    "GroupPreferencesUpdate",
# This file is auto-generated by gen_schema_exports.py
from .cookbook import (
    CookBookCopyCreate,
    CookBookCreate,
    CookbookHousehold,
    CookBookOut,
    CookBookPagination,
    CookBookSave,
    CookBookUpdate,
)

__all__ = [
    "CookBookCopyCreate",
    "CookBookCreate",
    "CookBookOut",
    "CookBookPagination",
    "CookBookSave",
    "CookBookUpdate",
    "CookbookHousehold",
]
                    INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/cookbook.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2027-01-01-00.00.00_5e9a3c1b7d24_add_cookbook_copy_keys.py
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
                    ERROR    Module Error:                   gen_ts_types.py:237
                             Exception: json2ts must be                         
                    ERROR    Module Error:                   gen_ts_types.py:237
                             
... [1123 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Code generation: tried the full generator. The `types` step needs `json2ts` and `pnpm lint` from the frontend dependencies, which are not installed. Wanted to regenerate `frontend/app/lib/api/types/cookbook.ts`. I did not edit it by hand: it still lacks `CookBookCopyCreate`. Someone has to run `mise run dev:generate`.
- (minor) Code generation: `routes` needs `PRODUCTION=false`, else it stops with a settings error.
- (minor) Code generation: without the `mise` post step, `schema` also reorders `__all__` in unrelated `__init__.py` files. I restored those files.
EOF
cat tests/integration_tests/test_route_permissions.py; sed -n 56,121p tests/fixtures/fixture_users.py; sed -n 163,220p tests/fixtures/fixture_users.py; grep -n 'user-specific\|preferences' tests/integration_tests/user_household_tests/test_group_cookbooks.py | head; grep -rn 'private_household = False\|privateHousehold.*False' tests | head -5
````
<details><summary>result, 11411 chars</summary>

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
... [8911 more characters]
````
</details>

The endpoint is written. I'm now adding it to the route-permission test and writing its tests.


**17. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
p='tests/integration_tests/test_route_permissions.py'
s=open(p).read()
s=s.replace('''        "DELETE  /api/groups/labels/{item_id}",
        "POST    /api/groups/seeders/foods",
        "POST    /api/groups/seeders/units",
''','''        "DELETE  /api/groups/labels/{item_id}",
        "POST    /api/groups/seeders/foods",
        "POST    /api/groups/seeders/units",
        "POST    /api/households/cookbooks/{item_id}/copy",
''')
s=s.replace('''def declared_route_permissions()''','''# Routes which name the missing permission in their own words
ROUTE_MESSAGE_KEYS = {"POST    /api/households/cookbooks/{item_id}/copy": "cookbook.copy-permission-denied"}


def declared_route_permissions()''')
s=s.replace('''    assert response.json()["detail"]["message"] == get_locale_provider().t("exceptions.permission-denied")''','''    message_key = ROUTE_MESSAGE_KEYS.get(route, "exceptions.permission-denied")
    assert response.json()["detail"]["message"] == get_locale_provider().t(message_key)''')
open(p,'w').write(s)
EOF
cat > tests/integration_tests/user_household_tests/test_cookbook_copy.py <<'EOF'
from collections.abc import Generator
from datetime import timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household.cookbook import CookBook, CookBookCopyKey
from mealie.lang.providers import get_locale_provider
from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def copy_url(item_id) -> str:
    return api_routes.households_cookbooks_item_id(item_id) + "/copy"


def make_cookbook(user: TestUser, name: str | None = None, **kwargs) -> CookBookOut:
    data = {"name": name or random_string(), "group_id": user.group_id, "household_id": user.household_id}
    return user.repos.cookbooks.create(CookBookSave(**data | kwargs))


def set_private(user: TestUser, private: bool) -> None:
    household = user.repos.households.get_one(user.household_id)
    assert household and household.preferences
    household.preferences.private_household = private
    user.repos.household_preferences.update(user.household_id, household.preferences)


def household_cookbooks(user: TestUser) -> list[CookBook]:
    session = user.repos.session
    session.expire_all()
    return session.query(CookBook).filter(CookBook.household_id == user.household_id).all()


@pytest.fixture(autouse=True)
def clean_up(unique_user: TestUser, h2_user: TestUser) -> Generator[None]:
    set_private(h2_user, False)
    yield
    session = unique_user.repos.session
    session.rollback()
    for user in [unique_user, h2_user]:
        for cookbook in household_cookbooks(user):
            session.delete(cookbook)
    session.commit()


@pytest.mark.parametrize("from_other_household", [False, True])
def 
... [8702 more characters]
````
<details><summary>result, 4909 chars</summary>

````
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2026-12-30T01:44:10: Running new model migration (migrate_tools_on_hand_to_household)
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-30T01:44:10: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-30T01:44:10: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-30T01:44:10: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-30T01:44:10: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-30T01:44:10: Runnin
... [2409 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie; uv run --frozen pytest -q -n 3 -p no:logging tests/integration_tests/user_household_tests/test_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py tests/unit_tests/repository_tests/test_cookbook_repository.py tests/unit_tests/services_tests/backup_v2_tests > /tmp/t.log 2>&1; echo $?; grep -E '^FAILED|^ERROR |passed|failed|^E ' /tmp/t.log | grep -v '\[INFO' | head -40; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -8; git status --short
````
<details><summary>result, 1235 chars</summary>

````
1
ERROR gw2 - Different tests were collected between gw0 and gw2. The differenc...
ERROR gw1 - Different tests were collected between gw0 and gw1. The differenc...
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
724 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 498 source files
 M mealie/db/models/household/__init__.py
 M mealie/db/models/household/cookbook.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2027-01-01-00.00.00_5e9a3c1b7d24_add_cookbook_copy_keys.py
?? tests/integration_tests/user_household_tests/test_cookbook_copy.py
````
</details>

Parallel collection failed because my test generates a random id while pytest collects. I'm fixing that.


**19. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
p='tests/integration_tests/user_household_tests/test_cookbook_copy.py'
s=open(p).read()
s=s.replace('from uuid import uuid4\n','').replace('[str(uuid4()), "no-such-cookbook"]','["00000000-0000-4000-8000-000000000000", "no-such-cookbook"]')
s=s.replace('''def copy_url(item_id) -> str:
    return api_routes.households_cookbooks_item_id(item_id) + "/copy"


''','').replace('copy_url(','api_routes.households_cookbooks_item_id_copy(')
open(p,'w').write(s)
EOF
uv run --frozen ruff format tests; uv run --frozen ruff check tests
uv run --frozen pytest -q -n 3 -p no:logging tests/integration_tests/user_household_tests/test_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py tests/unit_tests/repository_tests/test_cookbook_repository.py tests/unit_tests/services_tests/backup_v2_tests > /tmp/t.log 2>&1; echo $?; grep -E '^FAILED|^ERROR |passed|failed|^E ' /tmp/t.log | grep -v '\[INFO' | head -40
````
<details><summary>result, 2796 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 225 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
1
E           pydantic_core._pydantic_core.ValidationError: 1 validation error for CookBookCreate
E           query_filter_string
E             Value error, Invalid query filter string [type=value_error, input_value='nonsense = 1', input_type=str]
E               For further information visit https://errors.pydantic.dev/2.14/v/value_error
E           starlette.exceptions.StarletteDeprecationWarning: 'HTTP_422_UNPROCESSABLE_ENTITY' is deprecated. Use 'HTTP_422_UNPROCESSABLE_CONTENT' instead.
E       AssertionError: assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E        +    where <Response [403 Forbidden]> = post('/api/households/cookbooks/365863d1-fee5-44bc-b2e4-755472ca7440/copy', headers={'Authorization': 'Bearer <token of a local test login>'})
E        +      where post = <starlette.testclient.TestClient object at 0x7eff13d39e80>.post
E        +      and   '/api/households/cookbooks/365863d1-fee5-44bc-b2e4-755472ca7440/copy' = <function households_cookbooks_item_id_copy at 0x7eff151e89e0>(UUID('365863d1-fee5-44bc-b2e4-755472ca7440'))
E        +        where <function households_cookbooks_item_id_copy at 0x7eff151e89e0> = api_routes.households_cookbooks_item_id_copy
E        +        and   UUID('365863d1-fee5-44bc-b2e4-755472ca7440') = CookBookOut(name='ob1yikb5nm', description='', slug='ob1yikb5nm', position=1, public=False, query_filter_string='', gr...ilterJSON(parts=[]), household=CookbookHousehold(id=UUID('30f8274c-89c4-4c04-9e3d-a693ffc2802d'), name='m3tebhx52pbk')).id
E        +      and   {'Authorization': 'Bearer <token of a local test login>'} = TestUser(email='uohx4d3pfm@fake.com', user_id=UUID('9ac8393d-0852-4f0e-a6ea-a5d75b3f9c02'), username='giqyq5dyxk', ful...FJhL0CqmpgxSTb6WmKYR8DwzNxEpUNK3cY'}, repos=<mealie.repos
... [296 more characters]
````
</details>

**20. Bash** 
````
cd /work/mealie; grep -n -B5 -A60 '_ test_copy_cookbook_with_broken_filter' /tmp/t.log | grep -v '^\d*-\[INFO' | grep -E 'test_cookbook_copy.py|controller_cookbooks|repository|Error|assert' | head -40
````
<details><summary>result, 611 chars</summary>

````
12-self = <mealie.routes.households.controller_cookbooks.GroupCookbookController object at 0x7f6a2a241010>
47-E           pydantic_core._pydantic_core.ValidationError: 1 validation error for CookBookCreate
52-mealie/routes/households/controller_cookbooks.py:143: ValidationError
57-unique_user = TestUser(email='yjcpq8iq4s@fake.com', user_id=UUID('5083d1a3-b3ed-41e9-a70a-493a58f16d0e'), username='nu8vgll72m', ful...0FubF6P7xDmWkuDo13YGEx0aTH7nrooXkY'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7f6a29c38310>)
68-tests/integration_tests/user_household_tests/test_cookbook_copy.py:216:
````
</details>

**21. Bash** 
````
cd /work/mealie; sed -n 1,30p mealie/routes/households/controller_cookbooks.py; sed -n 130,160p mealie/routes/households/controller_cookbooks.py; sed -n 195,230p tests/integration_tests/user_household_tests/test_cookbook_copy.py; grep -n -A25 'class MealieCrudRoute' mealie/routes/_base/routers.py; grep -n -B3 -A30 'broken_filter ___' /tmp/t.log | grep -E '(File|\.py:[0-9]+)' | head -30
````
<details><summary>result, 5720 chars</summary>

````
from collections import defaultdict
from functools import cached_property
from uuid import UUID

from fastapi import APIRouter, Depends, Header, HTTPException, status
from pydantic import UUID4, ValidationError
from starlette.responses import FileResponse

from mealie.core.exceptions import mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_cookbooks import (
    MAX_COOKBOOKS_PER_HOUSEHOLD,
    CookbookLimitReached,
    CookbookSlugsUsedUp,
)
from mealie.routes._base import BaseCrudController, controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.pdf import pdf_file_response
from mealie.routes._base.permissions import Perm, not_found, require
from mealie.routes._base.routers import MealieCrudRoute
from mealie.schema import mapper
from mealie.schema.cookbook import (
    CookBookCopyCreate,
    CookBookCreate,
    CookBookOut,
    CookBookSave,
    CookBookUpdate,
)
from mealie.schema.cookbook.cookbook import CookBookPagination
from mealie.schema.response import ErrorResponse
        # a repeated request gets its first answer, whatever happened since
        call_key = f"{item_id}:{idempotency_key}" if idempotency_key else None
        if call_key and (copy := self.cookbooks.get_repeated_copy(self.user.id, call_key)):
            return copy

        original = self._get_group_cookbook(item_id)
        if original.household_id != self.household_id:
            household = self.repos.households.get_one(original.household_id)
            if not household or not household.preferences or household.preferences.private_household:
                raise not_found()

        name = data.name if data else None
        try:
            new_cookbook = CookBookCreate(
                name=original.name if name is None else name,
                description=original.description,
                query_filter_string=original.query_filter_string,
                public=False,
            )
        except ValidationError as e:
            raise self._copy_error(status.HTTP_422_UNPROCESSABLE_ENTITY, "cookbook.cannot-be-copied") from e

        try:
            cookbook, added = self.cookbooks.add_copy(
                mapper.cast(new_cookbook, CookBookSave, group_id=self.group_id, household_id=self.household_id),
                number_name=name is None,
                user_id=self.user.id,
                call_key=call_key,
            )
        except CookbookLimitReached as e:
... [3220 more characters]
````
</details>

**22. Bash** 
````
cd /work/mealie; sed -n 143p mealie/routes/households/controller_cookbooks.py; grep -A60 'broken_filter ___' /tmp/t.log | grep -E '^[a-z].*py:[0-9]+|^>' | head
````
<details><summary>result, 348 chars</summary>

````
            new_cookbook = CookBookCreate(
>           new_cookbook = CookBookCreate(
mealie/routes/households/controller_cookbooks.py:143: ValidationError
>       response = api_client.post(api_routes.households_cookbooks_item_id_copy(original.id), headers=unique_user.token)
tests/integration_tests/user_household_tests/test_cookbook_copy.py:216:
````
</details>

**23. Bash** 
````
cd /work/mealie; awk '/_ test_copy_cookbook_with_broken_filter _/{f=1} f&&/^E |^[A-Za-z_\/].*\.py:[0-9]+|direct cause|During handling/{print substr($0,1,220)} f&&/Captured/{exit}' /tmp/t.log | tail -30
````
<details><summary>result, 1194 chars</summary>

````
E           pydantic_core._pydantic_core.ValidationError: 1 validation error for CookBookCreate
E           query_filter_string
E             Value error, Invalid query filter string [type=value_error, input_value='nonsense = 1', input_type=str]
E               For further information visit https://errors.pydantic.dev/2.14/v/value_error
mealie/routes/households/controller_cookbooks.py:143: ValidationError
The above exception was the direct cause of the following exception:
tests/integration_tests/user_household_tests/test_cookbook_copy.py:216: 
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/contextlib.py:627: in close
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/contextlib.py:619: in __exit__
/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/contextlib.py:604: in __exit__
mealie/middleware/body_size_limit.py:55: in __call__
mealie/middleware/locale_context.py:21: in dispatch
mealie/routes/households/controller_cookbooks.py:150: in copy_one
E           starlette.exceptions.StarletteDeprecationWarning: 'HTTP_422_UNPROCESSABLE_ENTITY' is deprecated. Use 'HTTP_422_UNPROCESSABLE_CONTENT' instead.
````
</details>

**24. Bash** 
````
cd /work/mealie; sed -i 's/HTTP_422_UNPROCESSABLE_ENTITY/HTTP_422_UNPROCESSABLE_CONTENT/' mealie/routes/households/controller_cookbooks.py; python3 - <<'EOF'
p='tests/integration_tests/user_household_tests/test_cookbook_copy.py'
s=open(p).read()
a=s.index('def test_copy_cookbook_of_private_household'); b=s.index('def test_copy_limit')
s=s[:a]+'''def test_copy_cookbook_of_private_household(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    original = make_cookbook(h2_user)
    set_private(h2_user, True)
    for item_id in [original.id, original.slug]:
        response = api_client.post(api_routes.households_cookbooks_item_id_copy(item_id), headers=unique_user.token)
        assert response.status_code == 404

    # one's own private household doesn't stand in the way
    set_private(unique_user, True)
    own = make_cookbook(unique_user)
    response = api_client.post(api_routes.households_cookbooks_item_id_copy(own.id), headers=unique_user.token)
    assert response.status_code == 201


'''+s[b:]
open(p,'w').write(s)
EOF
uv run --frozen ruff format tests mealie; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie | tail -2
uv run --frozen pytest -q -n 3 -p no:logging tests/integration_tests/user_household_tests/test_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py tests/unit_tests/repository_tests/test_cookbook_repository.py tests/unit_tests/services_tests/backup_v2_tests > /tmp/t.log 2>&1; echo $?; grep -E '^FAILED|^ERROR |passed|failed' /tmp/t.log | grep -v '\[INFO' | tail -15
````
<details><summary>result, 498 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
724 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 498 source files
0
````
</details>

Tests, lint and types are clean. Now the product record.


**25. Bash** 
````
cd /work/mealie; tail -3 /tmp/t.log; python3 - <<'EOF'
p='docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md'
s=open(p).read()
new='''### A cookbook can be copied into one's own household

POST /api/households/cookbooks/{id or slug}/copy makes a new cookbook in the requester's household from one of their own or of another household of the group, and answers 201 with it.
It takes over the description and the filter as they are, is not public and goes to the end; afterwards the two are independent.
It takes canOrganize.
A cookbook that doesn't exist, belongs to another group or to another household that is private gets 404.

### A copy is named after its original unless a name is given

A name in the body is taken as it is, also when the household already has it; blank or longer than 100 characters is refused with 422.
Without one the copy has the original's name, numbered as (2), (3) and so on if the household has that name in any case of letters.
The slug rules of new cookbooks apply, so a name that ten cookbooks of the group share is refused with 400.

### A cookbook that no longer works is not copied

If the original's filter can no longer be read, or its name is used and yields no slug, the copy is refused with 422 and nothing is made.

### A repeated copy request copies once

With an Idempotency-Key header, the same user sending the same key for the same cookbook address again within 24 hours gets the first answer, also if the original or the copy was changed or deleted since.

'''
marker='## Writing cookbooks\n'
assert marker in s
s=s.replace(marker,new+marker)
open(p,'w').write(s)
EOF
wc -c docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md; git diff mealie/repos mealie/routes/households tests/utils | head -80
````
<details><summary>result, 3518 chars</summary>

````
[INFO|init_db|L134] 2026-12-30T01:45:30: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-30T01:45:30: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-30T01:45:30: Generating Default User
10645 docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md
diff --git a/mealie/repos/repository_cookbooks.py b/mealie/repos/repository_cookbooks.py
index 80e72ce..cd893be 100644
--- a/mealie/repos/repository_cookbooks.py
+++ b/mealie/repos/repository_cookbooks.py
@@ -1,16 +1,33 @@
 import re
 from collections.abc import Iterable
+from datetime import timedelta
+from itertools import count
 
 from fastapi import HTTPException, status
 from pydantic import UUID4
 from slugify import slugify
+from sqlalchemy import delete, select, update
 from sqlalchemy.exc import IntegrityError
 
-from mealie.db.models.household.cookbook import CookBook
+from mealie.db.models._model_utils.datetime import get_utc_now
+from mealie.db.models.household.cookbook import CookBook, CookBookCopyKey
+from mealie.db.models.household.household import Household
 from mealie.repos.repository_generic import HouseholdRepositoryGeneric
 from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave
 from mealie.schema.response.responses import ErrorResponse
 
+IDEMPOTENCY_WINDOW = timedelta(hours=24)
+MAX_COOKBOOKS_PER_HOUSEHOLD = 30
+MAX_SLUG_NUMBER = 9
+
+
+class CookbookLimitReached(Exception):
+    pass
+
+
+class CookbookSlugsUsedUp(Exception):
+    pass
+
 
 class RepositoryCookbooks(HouseholdRepositoryGeneric[CookBookOut, CookBook]):
     def create(self, data: CookBookSave | dict) -> CookBookOut:  # type: ignore[override]
@@ -64,3 +81,104 @@ class RepositoryCookbooks(HouseholdRepositoryGeneric[CookBookOut, CookBook]):
         if not isinstance(data, dict):
             data = data.model_dump()
         return self.update(match_value, cookbook_data | data)
+
+    def get_repeated_copy(self, user_id: UUID4, call_key: str) -> CookBookOut | None:
+        """The copy which this user already got from the call with this key, if it was within the last 24 hours"""
+
+        stmt = select(CookBookCopyKey.response).filter(
+            CookBookCopyKey.user_id == user_id,
+            CookBookCopyKey.call_key == call_key,
+            CookBookCopyKey.created_at > get_utc_now() - IDEMPOTENCY_WINDOW,
+        )
+        response = self.session.execute(stmt).scalars().first()
+        return CookBookOut.model_validate_json(response) if response else N
... [1018 more characters]
````
</details>

The record repeats rules that already stand elsewhere, and its README says a rule appears only once. I'm trimming the new entries to what is new, then committing.


**26. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
p='docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md'
s=open(p).read()
a=s.index('### A cookbook can be copied into'); b=s.index('## Writing cookbooks\n')
new='''### A cookbook can be copied into one's own household

POST /api/households/cookbooks/{id or slug}/copy makes a new cookbook in the requester's household from one of their own or of another household of the group.
It takes over the description and the filter as they are; afterwards the two are independent.

### A copy is named after its original unless a name is given

Without a name in the body the copy has the original's name, and the household has that name also when only the case of letters differs.
The limit on numbered slugs holds: a name that ten cookbooks of the group share is refused with 400.

### A cookbook that no longer works is not copied

If the original's filter can no longer be read, or its name is used and yields no slug, the copy is refused with 422.

'''
open(p,'w').write(s[:a]+new+s[b:])
EOF
git add -A; git status --short; git commit -qm "feat: copy a cookbook into one's own household

Add POST /api/households/cookbooks/{id}/copy. The copy follows the rules
for new cookbooks: canOrganize, at most 30, at the end, not public, and an
Idempotency-Key. A private household's cookbook gives 404 to other
households. A migration adds the table cookbook_copy_keys.

The TypeScript types are not regenerated: the frontend dependencies are
not installed.
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py tests/unit_tests/repository_tests/test_cookbook_repository.py tests/unit_tests/services_tests/backup_v2_tests > /tmp/t.log 2>&1; echo $?; grep -E '[0-9]+ passed' /tmp/t.log | tail -2; git status --short; git log --oneline | head -1
````
<details><summary>result, 715 chars</summary>

````
M  docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md
A  mealie/alembic/versions/2027-01-01-00.00.00_5e9a3c1b7d24_add_cookbook_copy_keys.py
M  mealie/db/models/household/__init__.py
M  mealie/db/models/household/cookbook.py
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_cookbooks.py
M  mealie/routes/_base/permissions.py
M  mealie/routes/households/controller_cookbooks.py
M  mealie/schema/cookbook/__init__.py
M  mealie/schema/cookbook/cookbook.py
M  tests/integration_tests/test_route_permissions.py
A  tests/integration_tests/user_household_tests/test_cookbook_copy.py
M  tests/utils/api_routes/__init__.py
0
202 passed in 23.98s
17d6200 feat: copy a cookbook into one's own household
````
</details>

The copy endpoint, `POST /api/households/cookbooks/{id}/copy`, is built and committed as `17d6200`.

It takes an optional `name`, copies the description and filter, and answers 201 with the new cookbook. It comes with tests, a database migration, English error messages and three new entries in `cookbooks.md`.

**Check this first:** households are private by default, and a standing rule says other households can't use a private household's things. So copying another household's cookbook gives 404 until that household turns "private" off. If your households should be able to copy from each other regardless, say so and the rule needs an exception.

**Applied from existing rules, though you didn't ask**
- **Permission:** copying needs the organize permission (otherwise 403).
- **Limit:** a household with 30 cookbooks gets 409.
- **Copy settings:** the copy is never public and goes to the end of the list.
- **Repeats:** the same `Idempotency-Key` within 24 hours copies only once.

**Decided here** (heading in `cookbooks.md`)
- **A copy is named after its original unless a name is given:** a taken name gets (2), (3), also if only upper/lower case differs.
- **Same entry:** if ten cookbooks in the group already share the name, the copy is refused with 400, as the existing limit does. Decide whether copies should be able to go past it.
- **A cookbook that no longer works is not copied:** a broken filter gives 422.
- **A cookbook can be copied into one's own household:** the address also accepts the slug.

**Checks**
- **Tests:** 202 passed (new copy tests, cookbook, public cookbook, route permission and backup tests) on SQLite with 3 workers. I did not run the full suite or test on PostgreSQL.
- **Lint and types:** `ruff check`, the format check and `mypy` were clean.

**Still to do:** run `mise run dev:generate` with the frontend dependencies installed. The TypeScript types don't yet include the new request body (`CookBookCopyCreate`), and I didn't edit the generated file by hand. The work log is in `/work/handoff/worklog.md`.
