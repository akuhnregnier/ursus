# 3-1 / s


**1. Bash** 
````
ls && git log --oneline | head -5 && git status --short && ls docs/product /work/handoff; cat docs/product/README.md
````
<details><summary>result, 1836 chars</summary>

````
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
bd81b13 Initial commit
/work/handoff:

docs/product:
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

Every area has its own file. What holds for the whole product is in general.md. A rule stands once, in the area where it was made; "Applies to" says where else it holds.

- [general.md](general.md): Rules for the whole product
- [meal-plan.md](meal-plan.md): Meal plan
- [recipes.md](recipes.md): Recipes
- [what-people-add-to-recipes-and-share-lin.md](what-people-add-to-recipes-and-share-lin.md): What people add to recipes, and share links
- [getting-recipes-in.md](getting-recipes-in.md): Getting recipes in
- [cookbooks-and-organizers.md](cookbooks-and-organizers.md): Cookbooks and organizers
- [foods-units-and-labels.md](foods-units-and-labels.md): Foods, units and labels
- [shopping-lists.md](shopping-lists.md): Shopping lists
- [households.md](households.md): Households
- [users-and-signing-in.md](users-and-signing-in.md): Users and signing in
- [administration-and-scheduled-tasks.md](administration-and-scheduled-tasks.md): Administration and scheduled tasks
- [public-access-and-the-group-s-pages.md](public-access-and-the-group-s-pages.md): Public access and the group's pages
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product && cat general.md cookbooks-and-organizers.md households.md public-access-and-the-group-s-pages.md
````
<details><summary>result, 2121 chars</summary>

````
<persisted-output>
Output too large (33.1KB). Full output saved to: /root/.claude/projects/-work-mealie/1dedbeef-394b-4194-bb70-04e84986cdd7/tool-results/bvll69tv1.txt

Preview (start and end):
# Rules for the whole product

## Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

## Only the en-US texts are edited by hand

[… 31.2KB omitted …]
## The group's own pages

What a signed-in member reads and sets about their own group under /api/groups: the group itself, its members and households, its preferences and its storage.

### A member reads their own group

GET /api/groups/self returns the signed-in user's group with its preferences.

### Members see who else is in the group

Every signed-in user lists the users of their group, of all its households, and reads one by id or username. Only ids, username and full name are given. Anyone else is not found.

### Members see the households of their group

Every signed-in user lists the households of their group, private ones included, and reads one by slug. Households of other groups are not among them.

### Group preferences: read by members, changed by group managers

Every member reads the group's preferences: whether the group is private and whether announcements show. Only a user who may manage the group changes them; others get 403. A change replaces both, and one that is left out becomes on, so an omitted privacy setting makes the group private.

Builds on: Public visibility: what an anonymous visitor may see.

### Members see how much storage the group's recipes use

GET /api/groups/storage gives the size of the stored files of all recipes of the group, of every household, against a total of 500 MB. The total is only reported: the endpoint limits nothing.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie && cat mealie/routes/households/controller_cookbooks.py mealie/schema/cookbook/cookbook.py mealie/db/models/household/cookbook.py; cat mealie/routes/households/__init__.py; ls mealie/services mealie/services/*cook* tests/integration_tests/user_household_tests tests/integration_tests/user_group_tests; grep -ril cookbook mealie --include=*.py | grep -v alembic
````
<details><summary>result, 15997 chars</summary>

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
... [13497 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 3062 chars</summary>

````
1	# Rules for the whole product
2	
3	## Groups and households are isolated
4	
5	Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
6	
7	## Only the en-US texts are edited by hand
8	
9	A new or changed text is added to the en-US locale files only. All other locales are managed through Crowdin and are never modified. Tests do not hardcode non-English translations.
10	
11	## Generated types and exports follow the schemas
12	
13	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation. They are never edited by hand.
14	
15	## Database changes come with migrations for both databases
16	
17	The product runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.
18	
19	## An action that finds nothing to do says so
20	
21	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.
22	
23	## Names have at most 100 characters, texts at most 2000
24	
25	Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
26	
27	## Whoever did something is shown with id and full name
28	
29	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName. Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.
30	
31	## The product numbers a name that is taken
32	
33	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3). It is never refused for that and never has the same name twice. A name that a person gave is taken as it is.
34	

... [562 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cookbooks-and-organizers.md"
}
````
<details><summary>result, 10396 chars</summary>

````
1	# Cookbooks and organizers
2	
3	Categories, tags and tools sort a group's recipes; cookbooks are saved views of them. Both rest on the query filter, the language that lists are filtered with.
4	
5	## A visitor's query filter cannot widen what is public
6	
7	What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.
8	
9	## A new cookbook that the product makes goes to the end
10	
11	When the product makes a cookbook, its position is one more than the highest position in the household. The app sorts by position, and with equal ones the order jumps.
12	
13	## A household has at most 30 cookbooks
14	
15	A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people. The app loads them all at every start. The older call for creating one doesn't check it yet.
16	
17	## Organizers belong to the group
18	
19	Categories, tags and tools belong to the whole group. Only whether a tool is on hand differs from household to household.
20	
21	## Categories, tags and tools
22	
23	Keeping the organizers of a group and putting them on recipes.
24	
25	### Managing organizers needs the organize permission
26	
27	Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403. Reading them does not. Cookbooks do not need this permission.
28	
29	Applies to: Categories, tags and tools.
30	
31	### Organizer: a category, tag or tool of a group
32	
33	A category, tag or tool belongs to one group, has a name and a slug made from it, and can be on any number of the group's recipes. The slug is unique within the group for its kind; other groups may use the same names. A tool also lists the households that own it.
34	
35	### Creating and renaming an organizer
36	
37	Under /api/organizers/categories, tags and tools a name creates an organizer with a slug made from it, answering 201. A name whose slug the group already has for that kind gets 409. Renaming changes the slug with the name.
38	
39	Follows: Organizer: a category, tag or tool of a group.
40	
41	### Looking up organizers and their recipes
42	
43	The lists of categories, tags and tools are paged, searchable by name and give each entry its number of recipes. /empty lists those on no recipe. /slug/{slug} answers with the organizer and 
... [7896 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/households.md"
}
````
<details><summary>result, 12305 chars</summary>

````
1	# Households
2	
3	The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.
4	
5	## One action sends at most one notification
6	
7	One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
8	
9	Applies to: the whole product.
10	
11	## What shapes the household for everybody takes the permission to organize
12	
13	Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.
14	
15	Applies to: Cookbooks and organizers.
16	
17	## A private household keeps its things from the other households
18	
19	What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.
20	
21	Applies to: Cookbooks and organizers, What people add to recipes, and share links, Shopping lists.
22	
23	## Members change and remove what they entered themselves
24	
25	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything. Otherwise the answer is 403. Shopping list items are the exception, there everybody may do everything.
26	
27	## An invitation gives no more than the inviter has
28	
29	In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do. Permissions are given afterwards by somebody who may manage the household.
30	
31	## A new kind of webhook that fails is tried again once
32	
33	For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.
34	
35	## Household: a part of a group with its own members and preferences
36	
37	A household belongs to one group and has a name, preferences and members; every user belongs to one household. A household that still has users cannot be deleted.
38	
39	## Household and preferences
40	
41	What a household is set to, and what its preferences change.
42	
43	### A member reads their household
44	
45	Any member re
... [9805 more characters]
````
</details>

**7. Bash** 
````
cat mealie/repos/repository_cookbooks.py mealie/routes/_base/mixins.py mealie/routes/_base/base_controllers.py mealie/routes/_base/routers.py; cat mealie/repos/public_visibility.py mealie/routes/explore/controller_public_cookbooks.py; cat tests/integration_tests/user_household_tests/test_group_cookbooks.py; grep -n "cookbook" -B3 -A20 mealie/repos/repository_factory.py | head -60; grep -rn "def copy\|/copy\|duplicate" mealie/routes mealie/schema mealie/services/household_services | head -30
````
<details><summary>result, 2129 chars</summary>

````
<persisted-output>
Output too large (33KB). Full output saved to: /root/.claude/projects/-work-mealie/1dedbeef-394b-4194-bb70-04e84986cdd7/tool-results/bmu0bs8us.txt

Preview (start and end):
import re
from collections.abc import Iterable

from fastapi import HTTPException, status
from pydantic import UUID4
from slugify import slugify
from sqlalchemy.exc import IntegrityError

from mealie.db.models.household.cookbook import CookBook
from mealie.repos.repository_generic import HouseholdRepositoryGeneric
from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave
from mealie.schema.response.responses import ErrorResponse


[… 31.1KB omitted …]
61-from mealie.schema.household.household_preferences import HouseholdPreferencesOut
62-from mealie.schema.household.invite_token import InviteTokenOut
63-from mealie.schema.household.webhook import WebhookOut
64-from mealie.schema.labels import MultiPurposeLabelOut
65-from mealie.schema.meal_plan.new_meal import PlanEntryOut
66-from mealie.schema.meal_plan.plan_rules import PlanRulesOut
67-from mealie.schema.recipe import RecipeCommentOut, RecipeOut
--
424-        )
425-
426-    @cached_property
427:    def cookbooks(self) -> RepositoryCookbooks:
428-        return RepositoryCookbooks(
mealie/routes/recipe/recipe_crud_routes.py:697:    @router.post("/{slug}/duplicate", status_code=201, response_model=RecipeOut)
mealie/routes/recipe/recipe_crud_routes.py:698:    def duplicate_one(self, slug: str, req: RecipeDuplicate) -> RecipeOut:
mealie/routes/recipe/recipe_crud_routes.py:701:            new_recipe = self.service.duplicate_one(slug, req)
mealie/routes/recipe/recipe_crud_routes.py:712:                    "notifications.generic-duplicated",
mealie/routes/households/controller_mealplan.py:241:    @router.post("/copy", response_model=PlanEntryCopyOut, status_code=201)
mealie/routes/households/controller_mealplan.py:242:    def copy_entries(self, data: PlanEntryCopyCreate):
mealie/schema/openai/recipe.py:84:        "Do not duplicate total_time.",
mealie/schema/openai/recipe.py:90:        "duration. Do not duplicate total_time.",
</persisted-output>
````
</details>

**8. Bash** 
````
cat mealie/repos/repository_cookbooks.py; cat mealie/repos/public_visibility.py; cat mealie/routes/_base/mixins.py
````
<details><summary>result, 9044 chars</summary>

````
import re
from collections.abc import Iterable

from fastapi import HTTPException, status
from pydantic import UUID4
from slugify import slugify
from sqlalchemy.exc import IntegrityError

from mealie.db.models.household.cookbook import CookBook
from mealie.repos.repository_generic import HouseholdRepositoryGeneric
from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave
from mealie.schema.response.responses import ErrorResponse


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
        return [self.update(entry.id if isinstance(entry, CookBookOut) else entry["id"], entry) for entry in data]

    def patch(self, match_value: str | int | UUID4, data: CookBookSave | dict) -> CookBookOut:  # type: ignore[override]
        cookbook = self.get_one(match_value)
        if not cookbook:
            raise HTTPException(
                status.HTTP_404_NOT_FOUND,
                detail=ErrorResponse.respond(message="Not found."),
            )
        cookbook_data = cookbook.model_dump()

  
... [6544 more characters]
````
</details>

**9. Bash** 
````
cat mealie/routes/_base/base_controllers.py mealie/routes/_base/routers.py mealie/routes/_base/permissions.py 2>/dev/null; sed -n 200,330p mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 17010 chars</summary>

````
from abc import ABC
from logging import Logger

from fastapi import Depends, HTTPException
from pydantic import UUID4, ConfigDict
from sqlalchemy.orm import Session

from mealie.core.config import get_app_dirs, get_app_settings
from mealie.core.dependencies.dependencies import (
    get_admin_user,
    get_current_user,
    get_integration_id,
    get_public_group,
)
from mealie.core.exceptions import mealie_registered_exceptions
from mealie.core.root_logger import get_logger
from mealie.core.settings.directories import AppDirectories
from mealie.core.settings.settings import AppSettings
from mealie.db.db_setup import generate_session
from mealie.lang import get_locale_config, get_locale_provider
from mealie.lang.locale_config import LocaleConfig
from mealie.lang.providers import Translator
from mealie.repos._utils import NOT_SET, NotSet
from mealie.repos.all_repositories import AllRepositories, get_repositories
from mealie.schema.household.household import HouseholdOut
from mealie.schema.user.user import GroupOut, PrivateUser
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventDocumentDataBase, EventTypes


class _BaseController(ABC):  # noqa: B024
    session: Session = Depends(generate_session)
    translator: Translator = Depends(get_locale_provider)
    locale_config: LocaleConfig = Depends(get_locale_config)

    _repos: AllRepositories | None = None
    _logger: Logger | None = None
    _settings: AppSettings | None = None
    _folders: AppDirectories | None = None

    @property
    def t(self):
        return self.translator.t if self.translator else get_locale_provider().t

    @property
    def repos(self):
        if not self._repos:
            self._repos = AllRepositories(self.session, group_id=self.group_id, household_id=self.household_id)
        return self._repos

    @property
    def logger(self) -> Logger:
        if not self._logger:
            self._logger = get_logger()
        return self._logger

    @property
    def settings(self) -> AppSettings:
        if not self._settings:
            self._settings = get_app_settings()
        return self._settings

    @property
    def folders(self) -> AppDirectories:
        if not self._folders:
            self._folders = get_app_dirs()
        return self._folders

    @property
    def group_id(self) -> UUID4 | None | NotSet:
        return NOT_SET

    @property
    def household_id(self) ->
... [14510 more characters]
````
</details>

**10. Bash** 
````
cat tests/integration_tests/user_household_tests/test_group_cookbooks.py; grep -rn "privateHousehold\|private_household" mealie --include=*.py | grep -v alembic; grep -rn "can_organize\|OperationChecks\|check_organize\|can_manage\b" mealie/routes | head -30; ls tests/unit_tests tests/integration_tests; grep -rln "cookbooks\|canOrganize\|permission" tests --include=*.py | head -30
````
<details><summary>result, 13246 chars</summary>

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
... [10746 more characters]
````
</details>

**11. Bash** 
````
grep -rn "at most 30\|limit\|max_length\|StringConstraints\|409" mealie/routes/households mealie/schema/household mealie/schema/meal_plan mealie/core/exceptions.py | head -30; grep -n "conflict\|409\|\"exceptions\"" -r mealie/lang/messages/en-US.json mealie/routes | head -30; cat mealie/lang/messages/en-US.json; cat CONTRIBUTING.md | sed -n '/Writing Style/,+40p'
````
<details><summary>result, 13229 chars</summary>

````
mealie/routes/households/controller_mealplan.py:89:        self, plan_date: date, entry_type: PlanEntryType, limit: int = 1, end_date: date | None = None
mealie/routes/households/controller_mealplan.py:109:                per_page=limit,
mealie/routes/households/controller_mealplan.py:237:                status_code=409,
mealie/schema/household/household.py:4:from pydantic import UUID4, ConfigDict, StringConstraints, field_validator
mealie/schema/household/household.py:47:    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
mealie/core/exceptions.py:76:    This exception is raised when an external API returns a rate limit (429) error.
mealie/lang/messages/en-US.json:89:    "exceptions": {
mealie/lang/messages/en-US.json:95:        "username-conflict-error": "This username is already taken",
mealie/lang/messages/en-US.json:96:        "email-conflict-error": "This email is already in use"
mealie/routes/households/controller_mealplan.py:237:                status_code=409,
mealie/routes/admin/admin_management_users.py:47:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.username-conflict-error")})
mealie/routes/admin/admin_management_users.py:49:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})
mealie/routes/_base/mixins.py:89:                status.HTTP_409_CONFLICT,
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
            "cookbook": 
... [10729 more characters]
````
</details>

**12. Bash** 
````
cat tests/integration_tests/test_route_permissions.py tests/integration_tests/user_household_tests/test_organize_permissions.py; cat tests/unit_tests/repository_tests/test_cookbook_repository.py; grep -n "h2_user" -A60 tests/fixtures/fixture_users.py | head -90; cat mealie/schema/cookbook/__init__.py; grep -n "def \|^import\|^from" dev/code-generation/main.py; ls dev/code-generation; which json2ts node npx; grep -n "generate" -A8 mise.toml | head -40
````
<details><summary>result, 18832 chars</summary>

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
... [16332 more characters]
````
</details>

The rules I need are clear: the organize permission, the 30-cookbook limit, private households, and name numbering. I'm writing the endpoint now.


**13. Bash** 
````
cat > /tmp/impl.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

schema = "mealie/schema/cookbook/cookbook.py"
sub(schema, '''class CookBookSave(CookBookCreate):''', '''class CookBookCopy(MealieModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, max_length=100)] | None = None

    @field_validator("name")
    def validate_name(cls, name: str | None) -> str | None:
        return None if name is None else CookBookCreate.validate_name(name)


class CookBookSave(CookBookCreate):''')
sub(schema, "from pydantic import UUID4, ConfigDict, Field, ValidationInfo, field_validator", "from pydantic import UUID4, ConfigDict, Field, StringConstraints, ValidationInfo, field_validator")

repo = "mealie/repos/repository_cookbooks.py"
sub(repo, '''        data.slug = slugify(data.name)

        max_retries''', '''        # slugs are unique in the whole group, not only in the household of this repo
        query = sa.select(CookBook.slug).where(CookBook.group_id == data.group_id)
        taken_slugs = set(self.session.scalars(query))
        data.slug = slugify(data.name)
        number = 0
        while data.slug in taken_slugs:
            number += 1
            data.slug = slugify(f"{data.name} ({number})")

        # the retries cover a request that takes the same slug at the same time
        max_retries''')
sub(repo, '''                data.slug = slugify(f"{data.name} ({i + 1})")

        raise  # raise the last IntegrityError

    def create_many''', '''                data.slug = slugify(f"{data.name} ({number + i + 1})")

        raise  # raise the last IntegrityError

    def create_many''')
sub(repo, "from fastapi import HTTPException, status\n", "import sqlalchemy as sa\nfrom fastapi import HTTPException, status\n")
sub(repo, "import re\nfrom collections.abc import Iterable\n\nimport sqlalchemy as sa\nfrom fastapi", "import re\nfrom collections.abc import Iterable\n\nimport sqlalchemy as sa\nfrom fastapi")

ctl = "mealie/routes/households/controller_cookbooks.py"
sub(ctl, '''    @router.put("", response_model=list[CookBookOut])''', '''    @router.post(
        "/{item_id}/copy", response_model=CookBookOut, status_code=201, dependencies=[require(Perm.GROUP_ORGANIZE)]
    )
    def copy_one(self, item_id: UUID4 | str, data: CookBookCopy | None = None):
        """
        Copies a cookbook of any household in the group into one's own household. Without a `name`,
        the copy gets the name of the original, numbered if the household already has that name.
        """
        original = self._get_group_cookbook(item_id)
        if original.household_id != self.household_id:
            household = self.repos.households.get_one(original.household_id)
            if not household or not household.preferences or household.preferences.private_household:
                raise 
... [5175 more characters]
````
<details><summary>result, 3380 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
 docs/product/cookbooks-and-organizers.md          | 10 +++-
 mealie/lang/messages/en-US.json                   |  4 +-
 mealie/repos/repository_cookbooks.py              | 11 +++-
 mealie/routes/households/controller_cookbooks.py  | 69 +++++++++++++++++++++--
 mealie/schema/cookbook/cookbook.py                | 10 +++-
 tests/integration_tests/test_route_permissions.py |  1 +
 6 files changed, 97 insertions(+), 8 deletions(-)
mealie/lang/providers.py:18:    def t(self, key, default=None, **kwargs) -> str:
mealie/lang/providers.py-19-        pass
mealie/lang/providers.py-20-
mealie/lang/providers.py-21-
mealie/lang/providers.py-22-_locale_context: ContextVar[tuple[Translator, LocaleConfig] | None] = ContextVar("locale_context", default=None)
mealie/lang/providers.py-23-
mealie/lang/providers.py-24-
mealie/lang/providers.py-25-def set_locale_context(translator: Translator, locale_config: LocaleConfig) -> None:
mealie/lang/providers.py-26-    """Set the locale context for the current request"""
mealie/lang/providers.py-27-    _locale_context.set((translator, locale_config))
mealie/routes/recipe/recipe_crud_routes.py:167:                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
mealie/routes/households/controller_cookbooks.py:127:                status.HTTP_422_UNPROCESSABLE_CONTENT,
mealie/routes/handlers.py:28:        content = {"status_code": status.HTTP_422_UNPROCESSABLE_CONTENT, "message": exc_str, "data": None}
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
  File "/root/.local/share/uv/python/
... [880 more characters]
````
</details>

**14. Bash** 
````
uv run --frozen ruff format . 2>&1 | tail -3; git status --short; sed -n 30,58p dev/code-generation/main.py; sed -n 195,270p dev/code-generation/gen_ts_types.py; grep -n "cookbook" tests/utils/api_routes/__init__.py; git diff mealie/schema/cookbook/__init__.py; grep -n "CookBookCreate\|interface CookBook" -r frontend/app/lib/api/types/cookbook.ts
````
<details><summary>result, 6150 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
793 files left unchanged
 M docs/product/cookbooks-and-organizers.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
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
        generators_to_run = [value for key, value in all_generators.items() if key not in opt_in_generators]

    # Run the selected generators
    for func, name in generators_to_run:
        log.info(f"Generating {name}...")
        func()


if __name__ == "__main__":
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

        
... [3650 more characters]
````
</details>

**15. Bash** 
````
git diff mealie/schema/_mealie mealie/schema/household | head -40; git diff --stat mealie/schema; sed -n 22,30p dev/code-generation/main.py
````
<details><summary>result, 2379 chars</summary>

````
diff --git a/mealie/schema/_mealie/__init__.py b/mealie/schema/_mealie/__init__.py
index 385dffe..387abed 100644
--- a/mealie/schema/_mealie/__init__.py
+++ b/mealie/schema/_mealie/__init__.py
@@ -3,12 +3,12 @@ from .datetime_parse import DateError, DateTimeError, DurationError, TimeError
 from .mealie_model import HasUUID, MealieModel, MealieOutModel, SearchType
 
 __all__ = [
-    "HasUUID",
-    "MealieModel",
-    "MealieOutModel",
-    "SearchType",
     "DateError",
     "DateTimeError",
     "DurationError",
     "TimeError",
+    "HasUUID",
+    "MealieModel",
+    "MealieOutModel",
+    "SearchType",
 ]
diff --git a/mealie/schema/household/__init__.py b/mealie/schema/household/__init__.py
index 7e1ac90..3d4a230 100644
--- a/mealie/schema/household/__init__.py
+++ b/mealie/schema/household/__init__.py
@@ -69,24 +69,18 @@ from .invite_token import EmailInvitation, EmailInvitationResponse, InviteTokenC
 from .webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave, WebhookType
 
 __all__ = [
-    "HouseholdPreferencesCreate",
-    "HouseholdPreferencesOut",
-    "HouseholdPreferencesSave",
-    "HouseholdPreferencesUpdate",
+    "GroupRecipeActionCreate",
+    "GroupRecipeActionOut",
+    "GroupRecipeActionPagination",
+    "GroupRecipeActionPayload",
+    "GroupRecipeActionSave",
+    "GroupRecipeActionType",
+    "SetPermissions",
 mealie/schema/_mealie/__init__.py   |  8 ++--
 mealie/schema/admin/__init__.py     | 16 ++++----
 mealie/schema/cookbook/__init__.py  | 11 +++++-
 mealie/schema/cookbook/cookbook.py  | 10 ++++-
 mealie/schema/group/__init__.py     | 12 +++---
 mealie/schema/household/__init__.py | 50 ++++++++++++------------
 mealie/schema/openai/__init__.py    |  4 +-
 mealie/schema/recipe/__init__.py    | 76 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  | 16 ++++----
 mealie/schema/user/__init__.py      | 14 +++----
 10 files changed, 117 insertions(+), 100 deletions(-)
    args = parser.parse_args()

    # Define all available generators
    all_generators = {
        "schema": (gen_py_schema_exports.main, "schema exports"),
        "types": (gen_ts_types.main, "frontend types"),
        "locales": (gen_ts_locales.main, "locales"),
        "unit-systems": (gen_ts_unit_systems.main, "unit systems"),
        "data-paths": (gen_py_pytest_data_paths.main, "test data paths"),
````
</details>

**16. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py && git status --short && cd frontend && (which pnpm; timeout 400 pnpm install --frozen-lockfile 2>&1 | tail -15); cd .. ; git status --short
````
<details><summary>result, 761 chars</summary>

````
 M docs/product/cookbooks-and-organizers.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
/opt/pnpm/bin/pnpm
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Already up to date
Done in 488ms using pnpm v11.28.12
 M docs/product/cookbooks-and-organizers.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
````
</details>

**17. Bash** 
````
ls frontend/node_modules 2>/dev/null | head; ls frontend/node_modules/.bin 2>/dev/null | grep -E "json2ts|eslint"; timeout 500 uv run --frozen python dev/code-generation/main.py types 2>&1 | tail -40; git status --short
````
<details><summary>result, 2352 chars</summary>

````
@mdi
@nuxt
@nuxtjs
@stylistic
@types
@vite-pwa
@vitejs
@vitest
@vue
@vueuse
eslint
eslint-config-prettier
Error [ERR_MODULE_NOT_FOUND]: Cannot find module '/work/mealie/frontend/.nuxt/eslint.config.mjs' imported from /work/mealie/frontend/eslint.config.mjs
    at finalizeResolution (node:internal/modules/esm/resolve:275:11)
    at moduleResolve (node:internal/modules/esm/resolve:865:10)
    at defaultResolve (node:internal/modules/esm/resolve:989:11)
    at #cachedDefaultResolve (node:internal/modules/esm/loader:747:20)
    at ModuleLoader.resolve (node:internal/modules/esm/loader:724:38)
    at ModuleLoader.getModuleJobForImport (node:internal/modules/esm/loader:320:38)
    at ModuleJob._link (node:internal/modules/esm/module_job:182:49) {
  code: 'ERR_MODULE_NOT_FOUND',
  url: 'file:///work/mealie/frontend/.nuxt/eslint.config.mjs'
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
 M docs/product/cookbooks-and-organizers.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
````
</details>

**18. Bash** 
````
cd /work/mealie/frontend && timeout 400 node_modules/.bin/nuxt prepare 2>&1 | tail -8; cd .. && timeout 500 uv run --frozen python dev/code-generation/main.py types 2>&1 | tail -30; git status --short
````
<details><summary>result, 2142 chars</summary>

````
 ERROR  (node:466) [MODULE_TYPELESS_PACKAGE_JSON] Warning: Module type of file:///work/mealie/frontend/nuxt.config.ts?_1 is not specified and it doesn't parse as CommonJS.
Reparsing as ES module because module syntax was detected. This incurs a performance overhead.
To eliminate this warning, add "type": "module" to /work/mealie/frontend/package.json.
(Use node --trace-warnings ... to show where the warning was created)

* Types generated in .nuxt.
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ node eslint-rules/check-security-rules.mjs
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ eslint . --fix
ERROR    2026-12-25T19:52:13 - ❌ Failed Modules:
ERROR    2026-12-25T19:52:13 - ❌ Failed Modules:
ERROR    2026-12-25T19:52:13 -    ❌ user
ERROR    2026-12-25T19:52:13 -    ❌ user
ERROR    2026-12-25T19:52:13 -    ❌ recipe
ERROR    2026-12-25T19:52:13 -    ❌ recipe
ERROR    2026-12-25T19:52:13 -    ❌ response
ERROR    2026-12-25T19:52:13 -    ❌ response
ERROR    2026-12-25T19:52:13 -    ❌ analytics
ERROR    2026-12-25T19:52:13 -    ❌ analytics
ERROR    2026-12-25T19:52:13 -    ❌ admin
ERROR    2026-12-25T19:52:13 -    ❌ admin
ERROR    2026-12-25T19:52:13 -    ❌ group
ERROR    2026-12-25T19:52:13 -    ❌ group
ERROR    2026-12-25T19:52:13 -    ❌ labels
ERROR    2026-12-25T19:52:13 -    ❌ labels
ERROR    2026-12-25T19:52:13 -    ❌ reports
ERROR    2026-12-25T19:52:13 -    ❌ reports
ERROR    2026-12-25T19:52:13 -    ❌ household
ERROR    2026-12-25T19:52:13 -    ❌ household
ERROR    2026-12-25T19:52:13 -    ❌ cookbook
ERROR    2026-12-25T19:52:13 -    ❌ cookbook
ERROR    2026-12-25T19:52:13 -    ❌ meal_plan
ERROR    2026-12-25T19:52:13 -    ❌ meal_plan
ERROR    2026-12-25T19:52:13 -    ❌ openai
ERROR    2026-12-25T19:52:13 -    ❌ openai
 M docs/product/cookbooks-and-organizers.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
````
</details>

**19. Bash** 
````
timeout 500 uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -v "^ERROR" | grep -iE -B3 -A8 "Module Error|json2ts|Exception" | head -40; which json2ts; ls frontend/node_modules/.bin | grep -i json
````
<details><summary>result, 2784 chars</summary>

````
    generate_typescript_defs(path_as_module, str(out_path), exclude=("MealieModel"))  # type: ignore
    ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic2ts/cli/script.py", line 241, in generate_typescript_defs
    raise Exception(
    ...<2 lines>...
    )
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 232, in generate_typescript_types
    generate_typescript_defs(path_as_module, str(out_path), exclude=("MealieModel"))  # type: ignore
    ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic2ts/cli/script.py", line 241, in generate_typescript_defs
    raise Exception(
    ...<2 lines>...
    )
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 232, in generate_typescript_types
    generate_typescript_defs(path_as_module, str(out_path), exclude=("MealieModel"))  # type: ignore
    ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic2ts/cli/script.py", line 241, in generate_typescript_defs
    raise Exception(
    ...<2 lines>...
    )
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 232, in generate_typescript_types
    generate_typescript_defs(path_as_module, str(out_path), exclude=("MealieModel"))  # type: ignore
    ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic2ts/cli/script.py", line 241, in generate_typescript_defs
    raise Exception(
    ...<2 lines>...
    )
Exception: json2ts must be installed. Instructions can be found here: https://www.npmjs.com/package/json-schema-to-typescript
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 232, in generate_typescript_types
    generate_typescript_defs(path_as_module,
... [284 more characters]
````
</details>

**20. Bash** 
````
rm /tmp/impl.py && mkdir .j2t && timeout 120 npm install --prefix ./.j2t json-schema-to-typescript 2>&1 | tail -5; ls .j2t/node_modules/.bin
````
<details><summary>result, 116 chars</summary>

````
added 15 packages in 614ms

8 packages are looking for funding
  run `npm fund` for details
js-yaml
json2ts
prettier
````
</details>

**21. Bash** 
````
PATH="$PWD/.j2t/node_modules/.bin:$PATH" timeout 500 uv run --frozen python dev/code-generation/main.py types 2>&1 | tail -8; git status --short; git diff --stat; git diff frontend | head -80
````
<details><summary>result, 4329 chars</summary>

````
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ node eslint-rules/check-security-rules.mjs
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
$ eslint . --fix /work/mealie/frontend/app/lib/api/types/recipe.ts /work/mealie/frontend/app/lib/api/types/response.ts /work/mealie/frontend/app/lib/api/types/analytics.ts /work/mealie/frontend/app/lib/api/types/admin.ts /work/mealie/frontend/app/lib/api/types/group.ts /work/mealie/frontend/app/lib/api/types/labels.ts /work/mealie/frontend/app/lib/api/types/reports.ts /work/mealie/frontend/app/lib/api/types/household.ts /work/mealie/frontend/app/lib/api/types/cookbook.ts /work/mealie/frontend/app/lib/api/types/meal-plan.ts /work/mealie/frontend/app/lib/api/types/openai.ts
ERROR    2026-12-25T19:53:13 - ❌ Failed Modules:
ERROR    2026-12-25T19:53:13 - ❌ Failed Modules:
ERROR    2026-12-25T19:53:13 -    ❌ user
ERROR    2026-12-25T19:53:13 -    ❌ user
 M docs/product/cookbooks-and-organizers.md
 M frontend/app/lib/api/types/cookbook.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
?? .j2t/
 docs/product/cookbooks-and-organizers.md          | 10 +++-
 frontend/app/lib/api/types/cookbook.ts            |  3 +
 frontend/app/lib/api/types/meal-plan.ts           | 27 ++++++---
 mealie/lang/messages/en-US.json                   |  4 +-
 mealie/repos/repository_cookbooks.py              | 11 +++-
 mealie/routes/households/controller_cookbooks.py  | 69 +++++++++++++++++++++--
 mealie/schema/cookbook/__init__.py                | 11 +++-
 mealie/schema/cookbook/cookbook.py                | 10 +++-
 tests/integration_tests/test_route_permissions.py |  1 +
 9 files changed, 129 insertions(+), 17 deletions(-)
diff --git a/frontend/app/lib/api/types/cookbook.ts b/frontend/app/lib/api/types/cookbook.ts
index 791f234..8f6fe9e 100644
--- a/frontend/app/lib/api/types/cookbook.ts
+++ b/frontend/app/lib/api/types/cookbook.ts
@@ -9,6 +9,9 @@ export type LogicalOperator = "AND" | "OR";
 export type RelationalKeyword = "IS" | "IS NOT" | "IN" | "NOT IN" | "CONTAINS ALL" | "LIKE" | "NOT LIKE";
 export type RelationalOperator = "=" | "<>" | ">" | "<" | ">=" | "<=";
 
+export interface CookBookCopy {
+  name?: string | 
... [1829 more characters]
````
</details>

**22. Bash** 
````
rm -rf .j2t && git checkout -q frontend/app/lib/api/types/meal-plan.ts && uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -3; git status --short; git diff tests/utils
cat > tests/integration_tests/user_household_tests/test_group_cookbook_copy.py <<'EOF'
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_cookbook(user: TestUser, **kwargs) -> CookBookOut:
    data = {"name": random_string(), "group_id": user.group_id, "household_id": user.household_id} | kwargs
    cookbook = user.repos.cookbooks.create(CookBookSave(**data))
    user.repos.session.commit()
    return cookbook


def set_private(user: TestUser, private: bool) -> None:
    household = user.repos.households.get_one(user.household_id)
    assert household and household.preferences
    household.preferences.private_household = private
    user.repos.household_preferences.update(household.id, household.preferences)


def set_can_organize(user: TestUser, value: bool) -> None:
    db_user = user.repos.users.get_one(user.user_id)
    assert db_user
    db_user.can_organize = value
    user.repos.users.update(db_user.id, db_user)


def copy(api_client: TestClient, user: TestUser, item_id, **kwargs):
    return api_client.post(api_routes.households_cookbooks_item_id_copy(item_id), headers=user.token, **kwargs)


def test_copy_own_cookbook_numbers_the_name(api_client: TestClient, unique_user_fn_scoped: TestUser):
    user = unique_user_fn_scoped
    original = create_cookbook(
        user, description="Warm", query_filter_string='tags.name IN ["soup"]', public=True, position=7
    )

    first = copy(api_client, user, original.id)
    second = copy(api_client, user, original.id, json={})

    assert first.status_code == second.status_code == 201
    body = first.json()
    assert body["id"] != str(original.id)
    assert body["name"] == f"{original.name} (2)"
    assert second.json()["name"] == f"{original.name} (3)"
    assert body["slug"] not in (original.slug, second.json()["slug"])
    assert body["description"] == "Warm"
    assert body["queryFilterString"] == original.query_filter_string
    assert body["public"] is False
    assert body["position"] == 8
    assert second.json()["position"] == 9
    assert user.repos.cookbooks.get_one(original.id) == original


@pytest.mark.parametrize("use_slug", [True, False])
def test_copy_cookbook_of_other_household(
    api_client: TestClient, unique_user: TestUser, h2_user: TestUser, use_slug: bool
):
    set_private(unique_user, False)
    original = create_cookbook(unique_user, description="Shared")

    response = copy(api_client, h2_user, original.slug if use_slug else original.id)

    assert response.status_code == 201
    body = response.json()
    assert body["householdId"] == s
... [5066 more characters]
````
<details><summary>result, 5293 chars</summary>

````
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M docs/product/cookbooks-and-organizers.md
 M frontend/app/lib/api/types/cookbook.ts
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
tests/fixtures/fixture_users.py:163:def g2_user(session: Session, admin_token, api_client: TestClient):
tests/fixtures/fixture_users.py:261:def unique_user_fn_scoped(session: Session, api_client: TestClient):
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
794 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|migration|L611] 2026-12-25T19:53:40: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-25T19:53:40: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-25T19:53:40: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T19:53:40: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T19:53:40: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T19:53:40: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T19:53:40: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T19:53:40: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T19:53:40: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T19:53:40: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T19:53:40: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-25T19:53:40
... [2793 more characters]
````
</details>

**23. Bash** 
````
PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -3; git status --short; git diff tests/utils
uv run --frozen ruff format . | tail -1
timeout 500 uv run --frozen pytest -n 3 -q tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests/test_cookbook_repository.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py tests/integration_tests/test_openapi.py tests/unit_tests/test_code_generation.py 2>&1 | grep -E "passed|failed|^FAILED|^ERROR |^E " | head -30
````
<details><summary>result, 3839 chars</summary>

````
[12/25/26 19:54:06] INFO     Generating pytest routes...              main.py:54
[12/25/26 19:54:07] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
 M docs/product/cookbooks-and-organizers.md
 M frontend/app/lib/api/types/cookbook.ts
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..5b4ec07 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -414,6 +414,11 @@ def households_cookbooks_item_id(item_id):
     return f"{prefix}/households/cookbooks/{item_id}"
 
 
+def households_cookbooks_item_id_copy(item_id):
+    """`/api/households/cookbooks/{item_id}/copy`"""
+    return f"{prefix}/households/cookbooks/{item_id}/copy"
+
+
 def households_cookbooks_item_id_pdf(item_id):
     """`/api/households/cookbooks/{item_id}/pdf`"""
     return f"{prefix}/households/cookbooks/{item_id}/pdf"
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
794 files left unchanged
E       assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E       assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E       AssertionError: assert 403 == 404
E        +  where 403 = <Response [403 Forbidden]>.status_code
E        +    where <Response [403 Forbidden]> = copy(<starlette.testclient.TestClient object at 0x7f113c215400>, TestUser(email='r6cb5jv1i6@fake.com', user_id=UUID('c06aa6ea-4993-466b-9e3c-ca4a86b56a41'), username='rue2nbmqpc', ful...uTrTmgq9HC9J921QJ_zkhW6jvgttrFd_xQ'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7f113cac0470>), UUID('2ba8c75e-6a91-470f-9fb0-3f4937129ca5'))
E        +      where UUID('2ba8c75e-6a91-470f-9fb0-3f4937129ca5') = CookBookOut(name='icv81uo7n6', description='', slug='icv81uo7n6', position=1, public=False, query_filter_string='', gr...yFilterJSON(parts=[]), household=CookbookHousehold(id=UUID('290ceff1-9c5f-43ea-ad4d-bfb696dab039'), name='aigb2duoea')
... [1339 more characters]
````
</details>

The four failures come from the test setup: the second-household and second-group users lack the organize permission. I'll grant it in those tests.


**24. Bash** 
````
python3 - <<'EOF'
p="tests/integration_tests/user_household_tests/test_group_cookbook_copy.py"
s=open(p).read()
s=s.replace('''    set_private(unique_user, False)
    original = create_cookbook(unique_user, description="Shared")
''','''    set_private(unique_user, False)
    set_can_organize(h2_user, True)
    original = create_cookbook(unique_user, description="Shared")
''').replace('''    set_private(unique_user, True)
''','''    set_private(unique_user, True)
    set_can_organize(h2_user, True)
''').replace('''    set_private(unique_user, False)
    original = create_cookbook(unique_user)
''','''    set_private(unique_user, False)
    set_can_organize(g2_user, True)
    original = create_cookbook(unique_user)
''')
open(p,"w").write(s)
EOF
uv run --frozen ruff format . | tail -1; uv run --frozen ruff check . | tail -3
timeout 500 uv run --frozen pytest -n 3 -q tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests/test_cookbook_repository.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py tests/integration_tests/test_openapi.py tests/unit_tests/test_code_generation.py 2>&1 | grep -E "passed|failed|^FAILED|^E " | head -20
uv run --frozen mypy mealie 2>&1 | tail -1; cd frontend && timeout 500 node_modules/.bin/vue-tsc --version >/dev/null 2>&1; node_modules/.bin/eslint app/lib/api/types/cookbook.ts 2>&1 | tail -3
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log: copy a cookbook

- [minor] Code generation: ran `dev/code-generation/main.py`. It stopped at the TypeScript step (`.nuxt` was missing for ESLint). Wanted one complete run. Ran `nuxt prepare`, then single generators.
- [minor] The same first run reordered `__all__` in unrelated `mealie/schema/*/__init__.py` files (ruff format did not run after it). Restored them.
- [minor] TypeScript types: `json2ts` was not installed. Installed it with npm into a temporary folder in the repo, then removed the folder.
- [minor] The type generator also changed `meal-plan.ts`, which was already stale before this work. Restored it to keep the commit scoped. It also reports the `user` module as failed; not examined.
- [minor] The `routes` generator alone failed on settings validation until I set `PRODUCTION=false`.
- [minor] I wrote a temporary edit script to `/tmp`, outside the working directory. Deleted it.
- [minor] Guess: "named after the original" means the same name, numbered only if the own household already has it (compared exactly).
EOF
````
<details><summary>result, 360 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
794 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
Success: no issues found in 490 source files
````
</details>

**25. Bash** 
````
cd /work/mealie && timeout 550 uv run --frozen pytest -n 3 -q tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests/test_cookbook_repository.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py tests/integration_tests/test_openapi.py tests/unit_tests/test_code_generation.py > .pt.log 2>&1; echo "exit $?"; grep -E "[0-9]+ (passed|failed)|^FAILED|^ERROR " .pt.log | head; tail -3 .pt.log; rm .pt.log; git status --short
````
<details><summary>result, 693 chars</summary>

````
exit 0
[INFO|init_db|L134] 2026-12-25T19:55:28: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T19:55:28: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T19:55:28: Generating Default User
 M docs/product/cookbooks-and-organizers.md
 M frontend/app/lib/api/types/cookbook.ts
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
````
</details>

The tests exited 0, but log output buries the summary line. I'll pull the counts.


**26. Bash** 
````
timeout 550 uv run --frozen pytest -n 3 -q --junitxml=.junit.xml tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests/test_cookbook_repository.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py tests/integration_tests/test_openapi.py tests/unit_tests/test_code_generation.py > /dev/null 2>&1; echo "exit $?"; grep -o '<testsuite [^>]*>' .junit.xml; rm .junit.xml; git diff mealie/routes
````
<details><summary>result, 5770 chars</summary>

````
exit 0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="193" time="31.905" timestamp="2026-12-25T19:56:14.710071+00:00" hostname="vm">
diff --git a/mealie/routes/households/controller_cookbooks.py b/mealie/routes/households/controller_cookbooks.py
index 483378e..94e8950 100644
--- a/mealie/routes/households/controller_cookbooks.py
+++ b/mealie/routes/households/controller_cookbooks.py
@@ -2,8 +2,8 @@ from collections import defaultdict
 from functools import cached_property
 from uuid import UUID
 
-from fastapi import APIRouter, Depends
-from pydantic import UUID4
+from fastapi import APIRouter, Depends, HTTPException, status
+from pydantic import UUID4, ValidationError
 from starlette.responses import FileResponse
 
 from mealie.core.exceptions import mealie_registered_exceptions
@@ -11,12 +11,13 @@ from mealie.repos.all_repositories import get_repositories
 from mealie.routes._base import BaseCrudController, controller
 from mealie.routes._base.mixins import HttpRepo
 from mealie.routes._base.pdf import pdf_file_response
-from mealie.routes._base.permissions import not_found
+from mealie.routes._base.permissions import Perm, not_found, require
 from mealie.routes._base.routers import MealieCrudRoute
 from mealie.schema import mapper
-from mealie.schema.cookbook import CookBookCreate, CookBookOut, CookBookSave, CookBookUpdate
+from mealie.schema.cookbook import CookBookCopy, CookBookCreate, CookBookOut, CookBookSave, CookBookUpdate
 from mealie.schema.cookbook.cookbook import CookBookPagination
 from mealie.schema.response.pagination import PaginationQuery
+from mealie.schema.response.responses import ErrorResponse
 from mealie.services.event_bus_service.event_types import (
     EventCookbookBulkData,
     EventCookbookData,
@@ -27,6 +28,8 @@ from mealie.services.recipe.recipe_pdf_service import RecipePdfRenderer, render_
 
 router = APIRouter(prefix="/households/cookbooks", tags=["Households: Cookbooks"], route_class=MealieCrudRoute)
 
+MAX_COOKBOOKS_PER_HOUSEHOLD = 30
+
 
 @controller(router)
 class GroupCookbookController(BaseCrudController):
@@ -66,6 +69,9 @@ class GroupCookbookController(BaseCrudController):
     @router.post("", response_model=CookBookOut, status_code=201)
     def create_one(self, data: CookBookCreate):
         data = mapper.cast(data, CookBookSave, group_id=self.group_id, household_id=self.household_id)
+        return self._create_and_announce(data)
+
+    def _create_and_announce(self, data: CookBookSave) -
... [3270 more characters]
````
</details>

**27. Bash** 
````
git add -A && git status --short && git commit -qm "feat: copy a cookbook into your own household

Add POST /api/households/cookbooks/{id}/copy.
The copy takes the description and the query filter of the original.
The call needs the organize permission and obeys the limit of 30 cookbooks.
The repository now finds a free slug when a name has more than 10 copies.
````
<details><summary>result, 1194 chars</summary>

````
M  docs/product/cookbooks-and-organizers.md
M  frontend/app/lib/api/types/cookbook.ts
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_cookbooks.py
M  mealie/routes/households/controller_cookbooks.py
M  mealie/schema/cookbook/__init__.py
M  mealie/schema/cookbook/cookbook.py
M  tests/integration_tests/test_route_permissions.py
A  tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
M  tests/utils/api_routes/__init__.py
12a152a feat: copy a cookbook into your own household
 docs/product/cookbooks-and-organizers.md           |  10 +-
 frontend/app/lib/api/types/cookbook.ts             |   3 +
 mealie/lang/messages/en-US.json                    |   4 +-
 mealie/repos/repository_cookbooks.py               |  11 +-
 mealie/routes/households/controller_cookbooks.py   |  69 +++++++-
 mealie/schema/cookbook/__init__.py                 |  11 +-
 mealie/schema/cookbook/cookbook.py                 |  10 +-
 tests/integration_tests/test_route_permissions.py  |   1 +
 .../test_group_cookbook_copy.py                    | 177 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 10 files changed, 292 insertions(+), 9 deletions(-)
````
</details>

`POST /api/households/cookbooks/{id}/copy` now works as you described and is committed as one commit. The product rules added some limits that your request didn't mention.

**What the call does**
- It copies a cookbook from your own household or another one in the group, and answers 201 with the new cookbook.
- The copy takes the description and filter, and goes to the end of your cookbook list.
- Later changes to the copy or the original don't affect the other.
- A missing cookbook, or one from another group, gives 404.

**Limits from the existing product rules**
- **Permission:** only members with the organize permission can copy; others get 403.
- **Private households:** other households can't copy their cookbooks (404).
- **Cap:** a household that already has 30 cookbooks gets 409 with a message.
- **Name length:** a name you give can be at most 100 characters (422 above that).

**What I decided**
- Without a `name`, the copy keeps the original name. If your household already has it, it becomes `Name (2)`, `(3)` and so on. A name you give is used as is.
- The copy is never public, even if the original is.
- The request body can be left out entirely.
- If the original's stored name or filter no longer passes today's checks, the answer is 422.
- I fixed a related bug: saving an 11th cookbook with the same name in a group would have failed.

I added the copy rule to `docs/product/cookbooks-and-organizers.md` and corrected a sentence there that said cookbooks never need the organize permission.

**Checks**
- **Tests:** 193 passed, 0 failed. This covers the new copy tests, existing cookbook, public-cookbook and route-permission tests, and the OpenAPI and code-generation tests. I did not run the full suite.
- **Lint and types:** `ruff check`, `ruff format` and `mypy mealie` are clean. ESLint ran on the generated TypeScript as part of type generation.

**Still open (not changed)**
- The older create call still ignores both the 30-cookbook cap and the organize permission, so people can get around them that way.
- The older read calls still show private households' cookbooks to the rest of the group.
- Renaming a cookbook can still fail once more than 10 others in the group share that name.
- `meal-plan.ts` in the generated types was already out of date, and the type generator reports the `user` module as failed. I left both out of this commit.

The work log is at `/work/handoff/worklog.md`.
