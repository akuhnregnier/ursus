# 3-1 / s


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/product && cat docs/product/README.md && ls /work/handoff; grep -ril cookbook docs/product mealie tests | grep -v -e lang/messages -e __pycache__
````
<details><summary>result, 4921 chars</summary>

````
On branch main
nothing to commit, working tree clean
ef05e12 Initial commit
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
docs/product/getting-recipes-in.md
docs/product/households.md
docs/product/what-people-add-to-recipes-and-share-lin.md
docs/product/recipes.md
docs/product/cookbooks-and-organizers.md
docs/product/public-access-and-the-group-s-pages.md
docs/product/README.md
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
mealie
... [2421 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product && cat cookbooks-and-organizers.md general.md households.md public-access-and-the-group-s-pages.md
````
<details><summary>result, 2074 chars</summary>

````
<persisted-output>
Output too large (130.2KB). Full output saved to: /root/.claude/projects/-work-mealie/bfa4cc12-53a2-4402-b303-1d00f04b2e40/tool-results/bg4zkgy6q.txt

Preview (first 2KB):
# Cookbooks and organizers

Categories, tags and tools sort a group's recipes; cookbooks are saved views of them. Both rest on the query filter, the language that lists are filtered with.

## A visitor's query filter cannot widen what is public

What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.

## A new cookbook that the product makes goes to the end

When the product makes a cookbook, its position is one more than the highest position in the household. The app sorts by position, and with equal ones the order jumps.

## A household has at most 30 cookbooks

A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people. The app loads them all at every start. The older call for creating one doesn't check it yet.

## Organizers belong to the group

Categories, tags and tools belong to the whole group. Only whether a tool is on hand differs from household to household.

## Organizers and cookbooks are listed by name without regard to case or accents

A new list of categories, tags, tools or cookbooks that has no order of its own and is asked for none is sorted by name from A to Z, ignoring case and accents. People looked for Äpfel after Zucchini and made it a second time.

## Searching organizers ignores case and accents

Every search by name added for categories, tags, tools or cookbooks ignores case and accents, so that creme finds Crème. People who typed on a phone found nothing and created a twin.

## Links made by the product use the id

A link to a cookbook or organizer that the product stores or sends from now on contains its id, not its slug. Renaming changes the slug, and saved links stopped working.

## Reordering names every entry

...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie/mealie && cat routes/households/controller_cookbooks.py schema/cookbook/cookbook.py repos/repository_cookbooks.py db/models/household/cookbook.py; cat routes/_base/mixins.py; grep -n -A8 "cookbook" repos/repository_factory.py; cat ../tests/integration_tests/user_household_tests/test_group_cookbooks.py; cat ../CONTRIBUTING.md | sed -n '/Writing Style/,+40p'
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (33.2KB). Full output saved to: /root/.claude/projects/-work-mealie/bfa4cc12-53a2-4402-b303-1d00f04b2e40/tool-results/bl49rxxam.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/bfa4cc12-53a2-4402-b303-1d00f04b2e40/tool-results/bg4zkgy6q.txt",
 "limit": 250
}
````
<details><summary>result, 14728 chars</summary>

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
21	## Organizers and cookbooks are listed by name without regard to case or accents
22	
23	A new list of categories, tags, tools or cookbooks that has no order of its own and is asked for none is sorted by name from A to Z, ignoring case and accents. People looked for Äpfel after Zucchini and made it a second time.
24	
25	## Searching organizers ignores case and accents
26	
27	Every search by name added for categories, tags, tools or cookbooks ignores case and accents, so that creme finds Crème. People who typed on a phone found nothing and created a twin.
28	
29	## Links made by the product use the id
30	
31	A link to a cookbook or organizer that the product stores or sends from now on contains its id, not its slug. Renaming changes the slug, and saved links stopped working.
32	
33	## Reordering names every entry
34	
35	A new call that orders cookbooks or organizers by hand takes the ids of all entries of that list; if one is missing or unknown it answers 409 and changes nothing. A phone with an old list scrambled what somebody else had just arranged.
36	
37	## A new kind of organizer can be merged from the start
38	
39	A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once. Duplicates appear in the first week, and retagging them by hand annoyed people.
40	
41	## A saved filter 
... [12228 more characters]
````
</details>

**5. Bash** 
````
cat routes/households/controller_cookbooks.py
````
<details><summary>result, 6680 chars</summary>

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
... [4180 more characters]
````
</details>

**6. Bash** 
````
cat schema/cookbook/cookbook.py repos/repository_cookbooks.py db/models/household/cookbook.py
````
<details><summary>result, 8671 chars</summary>

````
from typing import Annotated

import sqlalchemy as sa
from pydantic import UUID4, ConfigDict, Field, ValidationInfo, field_validator
from slugify import slugify
from sqlalchemy.orm import joinedload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.core.root_logger import get_logger
from mealie.db.models.household.cookbook import CookBook
from mealie.db.models.recipe import RecipeModel
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel
from mealie.schema.response.pagination import PaginationBase
from mealie.services.query_filter.builder import QueryFilterBuilder, QueryFilterJSON

logger = get_logger()


class CookbookHousehold(MealieModel):
    id: UUID4
    name: str
    model_config = ConfigDict(from_attributes=True)


class CookBookCreate(MealieModel):
    name: str
    description: str = ""
    slug: Annotated[str | None, Field(validate_default=True)] = None
    position: int = 1
    public: Annotated[bool, Field(validate_default=True)] = False
    query_filter_string: str = ""

    @field_validator("public", mode="before")
    def validate_public(cls, public: bool | None) -> bool:
        return False if public is None else public

    @field_validator("name")
    def validate_name(cls, name: str) -> str:
        name = name.strip()

        # we calculate the slug later leveraging the database,
        # but we still need to validate the name can be slugified
        possible_slug = slugify(name)
        if not (name and possible_slug):
            raise ValueError("Name cannot be empty")

        return name

    @field_validator("query_filter_string")
    def validate_query_filter_string(cls, value: str) -> str:
        # The query filter builder does additional validations while building the
        # database query, so we make sure constructing the query is successful
        builder = QueryFilterBuilder(value)

        try:
            builder.filter_query(sa.select(RecipeModel), RecipeModel)
        except Exception as e:
            raise ValueError("Invalid query filter string") from e

        return value


class CookBookSave(CookBookCreate):
    group_id: UUID4
    household_id: UUID4


class CookBookUpdate(CookBookSave):
    id: UUID4


class CookBookOut(CookBookUpdate, MealieOutModel):
    query_filter: Annotated[QueryFilterJSON, Field(validate_default=True)] = None  # type: ignore
    household: CookbookHousehold | None = None

    model_config = ConfigDict(from_attr
... [6171 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/bfa4cc12-53a2-4402-b303-1d00f04b2e40/tool-results/bg4zkgy6q.txt",
 "offset": 249,
 "limit": 40
}
````
<details><summary>result, 1997 chars</summary>

````
249	## Changes to categories, tags and cookbooks are announced
250	
251	Creating, changing and deleting a category, tag or cookbook publishes an event to subscribers. Tools and merges publish none.
252	
253	## Reading a query filter
254	
255	How the text of a queryFilter is read: joining conditions, values, special cases and errors.
256	
257	### AND does not bind tighter than OR
258	
259	Without parentheses, conditions are grouped from right to left, whatever the operators: 'a AND b OR c' means a AND (b OR c), and 'a OR b AND c' means a OR (b AND c).
260	
261	Applies to: Reading a query filter, Writing cookbooks.
262	
263	### Values must fit the field's type
264	
265	A condition on an id needs a well-formed UUID and one on a date a readable date; otherwise a list request answers 400 and saving a cookbook with that filter 422.
266	
267	Applies to: Reading a query filter, Writing cookbooks.
268	
269	### The parsed filter keeps $NOW as written
270	
271	The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.
272	
273	Why: The stored filter is relative to whenever it is read, so showing a fixed date would change its meaning.
274	
275	Applies to: Reading cookbooks and their recipes, Reading a query filter.
276	
277	### Operator words may be in any case
278	
279	AND, OR and the word operators such as IN, LIKE or IS NOT are recognised in lower case as well as upper case.
280	
281	### Some malformed filters answer 500
282	
283	Two conditions written one after the other without AND or OR, or an operator with no value after it (name =), are not refused as a bad filter: the request fails with 500.
284	
285	### A filter without a condition matches nothing
286	
287	A queryFilter made only of spaces, of empty parentheses or of a single word with no operator gives an empty result, not an error. An empty string is treated as no filter and matches everything.
288	
````
</details>

**8. Bash** 
````
cd /work/mealie/docs/product && cat general.md households.md; grep -n -i -B3 -A6 "cookbook" public-access-and-the-group-s-pages.md recipes.md getting-recipes-in.md what-people*.md
````
<details><summary>result, 1993 chars</summary>

````
<persisted-output>
Output too large (74.8KB). Full output saved to: /root/.claude/projects/-work-mealie/bfa4cc12-53a2-4402-b303-1d00f04b2e40/tool-results/bx6546ogc.txt

Preview (first 2KB):
# Rules for the whole product

## Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

## Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only. All other locales are managed through Crowdin and are never modified. Tests do not hardcode non-English translations.

## Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation. They are never edited by hand.

## Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.

## An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.

## Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.

## Whoever did something is shown with id and full name

...
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/mealie && cat mealie/routes/_base/mixins.py mealie/routes/_base/base_controllers.py; cat tests/integration_tests/user_household_tests/test_group_cookbooks.py; grep -n -A8 "def cookbooks" mealie/repos/repository_factory.py; sed -n '/Writing Style/,+40p' CONTRIBUTING.md; grep -rn "409\|HTTP_409" mealie/routes mealie/services | head -20; grep -rn "exceptions\." mealie/lang/messages/en-US.json | head; cat mealie/lang/messages/en-US.json | head -60; grep -rn "locale_config\|strip_accents\|normalize" mealie/repos/repository_generic.py | head
````
<details><summary>result, 27739 chars</summary>

````
import sqlite3
from collections.abc import Callable
from logging import Logger

import sqlalchemy.exc
from fastapi import HTTPException, status
from pydantic import UUID4, BaseModel

from mealie.core.config import get_app_settings
from mealie.repos.repository_generic import RepositoryGeneric
from mealie.routes._base.permissions import not_found
from mealie.schema.response import ErrorResponse


def is_postgres() -> bool:
    return get_app_settings().DB_ENGINE == "postgres"


def is_unique_violation(ex: sqlalchemy.exc.IntegrityError) -> bool:

    try:
        import psycopg2  # noqa: I001

        if is_postgres() and isinstance(ex.orig, psycopg2.Error):
            return getattr(ex.orig, "pgcode", None) == "23505"

    except ImportError:
        pass

    if isinstance(ex.orig, sqlite3.Error):
        return getattr(ex.orig, "sqlite_errorcode", None) == sqlite3.SQLITE_CONSTRAINT_UNIQUE

    return False


class HttpRepo[C: BaseModel, R: BaseModel, U: BaseModel]:
    """
    The HttpRepo[C, R, U] class is a mixin class that provides a common set of methods for CRUD operations.
    This class is intended to be used in a composition pattern where a class has a mixin property. For example:

    ```
    class MyClass:
        def __init__(self, repo, logger):
            self.mixins = HttpRepo(repo, logger)
    ```

    """

    repo: RepositoryGeneric
    exception_msgs: Callable[[type[Exception]], str] | None
    default_message: str = "An unexpected error occurred."

    def __init__(
        self,
        repo: RepositoryGeneric,
        logger: Logger,
        exception_msgs: Callable[[type[Exception]], str] | None = None,
        default_message: str | None = None,
    ) -> None:
        self.repo = repo
        self.logger = logger
        self.exception_msgs = exception_msgs

        if default_message:
            self.default_message = default_message

    def get_exception_message(self, ext: Exception) -> str:
        if self.exception_msgs:
            return self.exception_msgs(type(ext))
        return self.default_message

    def handle_exception(self, ex: Exception) -> None:
        # Cleanup
        self.logger.exception(ex)
        self.repo.session.rollback()

        # Respond
        msg = self.get_exception_message(ex)

        if isinstance(ex, sqlalchemy.exc.NoResultFound):
            raise HTTPException(
                status.HTTP_404_NOT_FOUND,
                detail=ErrorResponse.respond(message=msg, exception=str(ex)),
       
... [25239 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/docs/product && cat general.md
````
<details><summary>result, 2944 chars</summary>

````
# Rules for the whole product

## Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

## Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only. All other locales are managed through Crowdin and are never modified. Tests do not hardcode non-English translations.

## Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation. They are never edited by hand.

## Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.

## An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.

## Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.

## Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName. Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.

## The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3). It is never refused for that and never has the same name twice. A name that a person gave is taken as it is.

## What the product picks for removal, it shows first

Where the product and not a person pic
... [444 more characters]
````
</details>

**11. Bash** 
````
cat households.md; grep -n -i -B3 -A6 "cookbook" public-access-and-the-group-s-pages.md recipes.md getting-recipes-in.md what-people*.md
````
<details><summary>result, 2212 chars</summary>

````
<persisted-output>
Output too large (71.9KB). Full output saved to: /root/.claude/projects/-work-mealie/bfa4cc12-53a2-4402-b303-1d00f04b2e40/tool-results/b7k6dgjv4.txt

Preview (first 2KB):
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.

## What shapes the household for everybody takes the permission to organize

Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.

Applies to: Cookbooks and organizers.

## A private household keeps its things from the other households

What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.

Applies to: Cookbooks and organizers, What people add to recipes, and share links, Shopping lists.

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything. Otherwise the answer is 403. Shopping list items are the exception, there everybody may do everything.

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do. Permissions are given afterwards by somebody who may manage the household.

## A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

...
</persisted-output>
````
</details>

I'm checking the product notes for rules that affect copying. Several do: permissions, private households, the 30-cookbook limit, position and naming.


**12. Bash** 
````
cd /work/mealie && sed -n 215,260p mealie/routes/households/controller_mealplan.py; grep -rn "can_organize\|def can_organize" mealie --include=*.py | grep -v alembic | head -20; cat mealie/routes/_base/checks.py; grep -rn '(2)\|f"{.*} ({' mealie --include=*.py | head; grep -n -A12 '"mealplan"\|"cookbook"\|"household"' mealie/lang/messages/en-US.json | head -60; grep -rn "private_household" mealie/routes mealie/repos | head; grep -n "h2_user\|def user_tuple\|can_organize" -r tests/fixtures/fixture_users.py | head; cat dev/code-generation/main.py
````
<details><summary>result, 8311 chars</summary>

````
            message=self._notification_message(EventOperation.create, result),
        )

        return result

    @router.put("/reorder", status_code=204)
    def reorder(self, days: list[PlanEntryReorderUpdate]):
        if not days:
            raise HTTPException(status_code=422, detail="At least one day is required.")

        buckets = [(day.date, day.end_date is not None) for day in days]
        if len(set(buckets)) != len(buckets):
            raise HTTPException(status_code=422, detail="Each day or week may only be included once.")

        requested_ids = [entry_id for day in days for entry_id in day.entry_ids]
        if len(set(requested_ids)) != len(requested_ids):
            raise HTTPException(status_code=422, detail="A meal plan entry may only be included once.")

        try:
            self.repo.reorder(days)
        except MealPlanEntriesChanged:
            raise HTTPException(
                status_code=409,
                detail="Meal plan entries changed. Refresh and try again.",
            ) from None

    @router.post("/copy", response_model=PlanEntryCopyOut, status_code=201)
    def copy_entries(self, data: PlanEntryCopyCreate):
        """
        Copies the days `startDate` through `endDate` of the household's meal plan so that the first day lands on
        `targetStartDate`. `mode` decides what happens to entries already on the target days.
        """
        try:
            result = self.repo.copy(data, user_id=self.user.id)
        except Exception as ex:
            self.mixins.handle_exception(ex)

        # one event for the whole copy; entries removed by `replace` aren't announced
        if result.created:
            target_end_date = data.target_start_date + (data.end_date - data.start_date)
            self.publish_event(
                event_type=EventTypes.mealplan_entry_created,
                document_data=EventMealplanBulkData(
                    operation=EventOperation.create,
                    mealplan_ids=[entry.id for entry in result.created],
                    date=data.target_start_date,
mealie/routes/households/controller_household_self_service.py:78:        target_user.can_organize = permissions.can_organize
mealie/routes/_base/permissions.py:28:    Perm.GROUP_ORGANIZE: lambda user: user.can_organize,
mealie/routes/users/_helpers.py:6:permission_attrs = ["can_invite", "can_manage", "can_manage_household", "can_organize", "admin"]
mealie/schema/household/household_permissions.py:11:    c
... [5811 more characters]
````
</details>

**13. Bash** 
````
sed -n 20,60p mealie/routes/_base/permissions.py; cat mealie/repos/repository_household.py | sed -n 25,75p; sed -n 130,160p mealie/repos/repository_recipes.py; sed -n 50,110p tests/fixtures/fixture_users.py; grep -rn "OperationChecks\|self.checks\|require_perm\|can_organize" mealie/routes | head
````
<details><summary>result, 7420 chars</summary>

````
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



class RepositoryHousehold(GroupRepositoryGeneric[HouseholdOut, Household]):
    def create(self, data: HouseholdCreate | dict) -> HouseholdOut:  # type: ignore[override]
        if isinstance(data, HouseholdCreate):
            data = data.model_dump()

        if not data.get("group_id"):
            data["group_id"] = self.group_id
        max_attempts = 10
        original_name = cast(str, data["name"])

        attempts = 0
        while True:
            try:
                data["slug"] = slugify(data["name"])
                return super().create(data)
            except IntegrityError:
                self.session.rollback()
                attempts += 1
                if attempts >= max_attempts:
                    raise

                data["name"] = f"{original_name} ({attempts})"

    def create_many(self, data: Iterable[HouseholdCreate | dict]) -> list[HouseholdOut]:  # type: ignore[override]
        # since create uses special logic for resolving 
... [4920 more characters]
````
</details>

**14. Bash** 
````
sed -n 55,130p mealie/routes/_base/permissions.py; grep -rn "RequirePermission(" mealie/routes | head -5; grep -rln "RequirePermission\|permissions" tests | head; sed -n 100,160p mealie/schema/recipe/recipe.py | grep -n max_length; grep -rn "StringConstraints\|max_length=100" mealie/schema | head
````
<details><summary>result, 2236 chars</summary>

````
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
    """Declare the permission a route needs: `@router.post("", dependencies=[require(Perm.GROUP_ORGANIZE)])`."""
    return Depends(RequirePermission(perm))
mealie/routes/_base/permissions.py:72:    return Depends(RequirePermission(perm))
tests/integration_tests/user_tests/test_user_crud.py
tests/integration_tests/user_household_tests/test_household_permissions.py
tests/integration_tests/test_route_permissions.py
tests/integration_tests/user_group_tests/test_group_registration.py
tests/integration_tests/user_group_tests/test_group_ai_providers.py
tests/utils/api_routes/__init__.py
mealie/schema/household/household.py:4:from pydantic import UUID4, ConfigDict, StringConstraints, field_validator
mealie/schema/household/household.py:47:    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
mealie/schema/user/auth.py:4:from pydantic import UUID4, BaseModel, StringConstraints
mealie/schema/user/auth.py:16:    username: Annotated[str, StringConstraints(to_lower=True, strip_whitespace=True)] | None = None  # type: ignore
mealie/schema/user/registration.py:3:from pydantic import Field, StringConstraints, field_validator
mealie/schema/user/registration.py:14:    email: Annotated[str, StringConstraints(to_lower=True, strip_whitespace=True)]
mealie/schema/user/registration.py:15:    username: Annotated[str, StringConstraints(to_lower=True, strip_whitespace=True)]
mealie/schema/user/registration.py:16:    full_name: Annotated[str, StringConstraints(strip_whitespace=True)]
mealie/schema/user/user.py:6:from pydantic import UUID4, BaseModel, ConfigDict, Field, StringConstraints, field_validator
mealie/schema/user/user.py:68:    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
````
</details>

**15. Bash** 
````
cat tests/integration_tests/test_route_permissions.py | head -90; ls mealie/services mealie/services/household_services; cat mealie/services/household_services/shopping_lists.py | sed -n 1,30p; grep -n "exceptions\"" -A20 mealie/lang/messages/en-US.json
````
<details><summary>result, 6527 chars</summary>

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
... [4027 more characters]
````
</details>

Writing it now: a schema, a small service, the route and an en-US message. I'm also raising the slug retry limit, because copies make many same-named cookbooks in one group likely.


**16. Bash** 
````
python3 - <<'E'
import re
def sub(p, old, new, c=1):
    s=open(p).read(); assert s.count(old)==c,(p,old,s.count(old)); open(p,'w').write(s.replace(old,new))
p='mealie/schema/cookbook/cookbook.py'
sub(p,'from pydantic import UUID4, ConfigDict, Field, ValidationInfo, field_validator\n','from pydantic import UUID4, ConfigDict, Field, StringConstraints, ValidationInfo, field_validator\n')
sub(p,'class CookBookSave(CookBookCreate):','''class CookBookCopy(MealieModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, max_length=100)] | None = None
    """Name of the copy. Without it, the copy gets the name of the original."""

    @field_validator("name")
    def validate_name(cls, name: str | None) -> str | None:
        if name is not None and not slugify(name):
            raise ValueError("Name cannot be empty")

        return name


class CookBookSave(CookBookCreate):''')
p='mealie/repos/repository_cookbooks.py'
sub(p,'''        data.slug = slugify(data.name)

        max_retries = 10
''','''        data.slug = slugify(data.name)

        # slugs are unique in the group, and many households can have a cookbook with the same name
        max_retries = 100
''')
p='mealie/lang/messages/en-US.json'
sub(p,'''        "email-conflict-error": "This email is already in use"
''','''        "email-conflict-error": "This email is already in use",
        "cookbook-limit-reached": "Your household already has {limit} cookbooks. Delete one to add another."
''')
p='mealie/routes/households/controller_cookbooks.py'
sub(p,'from mealie.routes._base.permissions import not_found\n','from mealie.routes._base.permissions import Perm, not_found, require\n')
sub(p,'import CookBookCreate, CookBookOut, CookBookSave, CookBookUpdate\n','import CookBookCopy, CookBookCreate, CookBookOut, CookBookSave, CookBookUpdate\n')
sub(p,'''from mealie.schema.response.pagination import PaginationQuery
''','''from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse
''')
sub(p,'''    EventTypes,
)
''','''    EventTypes,
)
from mealie.services.household_services.cookbook_service import (
    MAX_COOKBOOKS_PER_HOUSEHOLD,
    CookbookLimitReached,
    CookbookService,
    InvalidCookbookFilter,
)
''')
sub(p,'''    @router.put("/{item_id}", response_model=CookBookOut)''','''    @router.post(
        "/{item_id}/copy",
        response_model=CookBookOut,
        status_code=201,
        dependencies=[require(Perm.GROUP_ORGANIZE)],
    )
    def copy_one(self, item_id: UUID4 | str, data: CookBookCopy | None = None):
        """
        Copies a cookbook of any household in the group into the user's household. The copy takes over
        the description and the query filter, goes to the end of the list and is not public.
        """
        original = self._get_group_cookbook(item_id)

        # a private household's cookbooks don't exist for the other households
        if original.household_id != self.household_id:
... [12654 more characters]
````
<details><summary>result, 1525 chars</summary>

````
163:def g2_user(session: Session, admin_token, api_client: TestClient):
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
?? mealie/services/household_services/cookbook_service.py
?? tests/integration_tests/user_household_tests/test_cookbook_copy.py
````
</details>

**17. Bash** 
````
git diff --stat; git diff mealie/schema/recipe/__init__.py mealie/schema/cookbook/__init__.py mealie/schema/user/__init__.py | head -60; uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -3; git status --short; which pnpm node json2ts; sed -n 180,250p dev/code-generation/gen_ts_types.py; cat frontend/app/lib/api/types/cookbook.ts
````
<details><summary>result, 8214 chars</summary>

````
 docs/product/cookbooks-and-organizers.md          |  6 ++
 mealie/lang/messages/en-US.json                   |  3 +-
 mealie/repos/repository_cookbooks.py              |  3 +-
 mealie/routes/households/controller_cookbooks.py  | 54 +++++++++++++++-
 mealie/schema/_mealie/__init__.py                 |  8 +--
 mealie/schema/admin/__init__.py                   | 16 ++---
 mealie/schema/cookbook/__init__.py                | 11 +++-
 mealie/schema/cookbook/cookbook.py                | 14 ++++-
 mealie/schema/group/__init__.py                   | 12 ++--
 mealie/schema/household/__init__.py               | 50 +++++++--------
 mealie/schema/openai/__init__.py                  |  4 +-
 mealie/schema/recipe/__init__.py                  | 76 +++++++++++------------
 mealie/schema/response/__init__.py                | 16 ++---
 mealie/schema/user/__init__.py                    | 14 ++---
 tests/integration_tests/test_route_permissions.py |  1 +
 15 files changed, 183 insertions(+), 105 deletions(-)
diff --git a/mealie/schema/cookbook/__init__.py b/mealie/schema/cookbook/__init__.py
index 6bbffa3..3d56c11 100644
--- a/mealie/schema/cookbook/__init__.py
+++ b/mealie/schema/cookbook/__init__.py
@@ -1,7 +1,16 @@
 # This file is auto-generated by gen_schema_exports.py
-from .cookbook import CookBookCreate, CookbookHousehold, CookBookOut, CookBookPagination, CookBookSave, CookBookUpdate
+from .cookbook import (
+    CookBookCopy,
+    CookBookCreate,
+    CookbookHousehold,
+    CookBookOut,
+    CookBookPagination,
+    CookBookSave,
+    CookBookUpdate,
+)
 
 __all__ = [
+    "CookBookCopy",
     "CookBookCreate",
     "CookBookOut",
     "CookBookPagination",
diff --git a/mealie/schema/recipe/__init__.py b/mealie/schema/recipe/__init__.py
index 7c62bb0..05fae83 100644
--- a/mealie/schema/recipe/__init__.py
+++ b/mealie/schema/recipe/__init__.py
@@ -110,7 +110,6 @@ from .recipe_tool import ToolWithRecipes
 from .request_helpers import RecipeDuplicate, UpdateImageResponse
 
 __all__ = [
-    "ToolWithRecipes",
     "RecipeTimelineEventCreate",
     "RecipeTimelineEventIn",
     "RecipeTimelineEventOut",
@@ -118,35 +117,15 @@ __all__ = [
     "RecipeTimelineEventUpdate",
     "TimelineEventImage",
     "TimelineEventType",
-    "RecipeAsset",
-    "RecipeSettings",
-    "RecipeShareTokenCreate",
-    "RecipeShareTokenOut",
-    "RecipeShareTokenSave",
-    "RecipeShareTokenSummary",
-    "RecipeDuplicate",
-    "UpdateImageResponse",
-    "RecipeNote",
+    "ToolWithRecip
... [5714 more characters]
````
</details>

The generators need two fixes on this machine. The type step needs frontend tools, and the route step needs a settings value. I'm also reverting the unrelated reordering they caused.


**18. Bash** 
````
git checkout -q mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py
TESTING=true PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -5; git diff --stat -- tests
cd frontend && timeout 500 pnpm install --frozen-lockfile 2>&1 | tail -8
````
<details><summary>result, 695 chars</summary>

````
                    /work/mealie/.env.                                          
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
[INFO|main|L54] 2026-12-25T21:33:43: Generating pytest routes...
[WARNING|settings|L110] 2026-12-25T21:33:43: Secrets directory '/run/secrets' does not exist
 tests/integration_tests/test_route_permissions.py | 1 +
 tests/utils/api_routes/__init__.py                | 5 +++++
 2 files changed, 6 insertions(+)
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Already up to date
Done in 357ms using pnpm v11.28.12
````
</details>

**19. Bash** 
````
cd /work/mealie && ls frontend/node_modules | head; which json2ts; ls frontend/node_modules/.bin | grep -i -e json2ts -e eslint; git status --short; grep -n "json2ts\|json-schema-to" frontend/package.json pyproject.toml dev/code-generation/gen_ts_types.py mise.toml
````
<details><summary>result, 914 chars</summary>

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
 M docs/product/cookbooks-and-organizers.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/services/household_services/cookbook_service.py
?? tests/integration_tests/user_household_tests/test_cookbook_copy.py
dev/code-generation/gen_ts_types.py:122:        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
dev/code-generation/gen_ts_types.py:129:        Note: the issue arrises from the JSON package json2ts, not the Python package pydantic2ts,
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
````
</details>

**20. Bash** 
````
timeout 300 npm install --prefix /work/mealie/.tmp-json2ts --cache /work/mealie/.tmp-json2ts/cache --no-audit --no-fund json-schema-to-typescript@16.0.0 2>&1 | tail -3
PATH=$PWD/.tmp-json2ts/node_modules/.bin:$PATH TESTING=true PRODUCTION=false uv run --frozen python dev/code-generation/main.py types 2>&1 | tail -15; git status --short; git diff --stat -- frontend
````
<details><summary>result, 2349 chars</summary>

````
npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
npm notice To update run: npm install -g npm@12.2.3
npm notice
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
 M docs/product/cookbooks-and-organizers.md
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/cookbook.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? .tmp-json2ts/
?? mealie/services/household_services/cookbook_service.py
?? tests/integration_tests/user_household_tests/test_cookbook_copy.py
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/cookbook.ts  |  3 +++
 frontend/app/lib/api/types/meal-plan.ts | 27 +++++++++++++++++++--------
 3 files changed, 23 insertions(+), 9 deletions(-)
````
</details>

**21. Bash** 
````
git checkout -q frontend/app/lib/api/types/{analytics,meal-plan}.ts && rm -rf .tmp-json2ts && git diff frontend; git status --short
uv run --frozen pytest -n 3 -q tests/integration_tests/user_household_tests/test_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests/test_cookbook_repository.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py 2>&1 | tail -30
uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -8
````
<details><summary>result, 5224 chars</summary>

````
diff --git a/frontend/app/lib/api/types/cookbook.ts b/frontend/app/lib/api/types/cookbook.ts
index 791f234..8f6fe9e 100644
--- a/frontend/app/lib/api/types/cookbook.ts
+++ b/frontend/app/lib/api/types/cookbook.ts
@@ -9,6 +9,9 @@ export type LogicalOperator = "AND" | "OR";
 export type RelationalKeyword = "IS" | "IS NOT" | "IN" | "NOT IN" | "CONTAINS ALL" | "LIKE" | "NOT LIKE";
 export type RelationalOperator = "=" | "<>" | ">" | "<" | ">=" | "<=";
 
+export interface CookBookCopy {
+  name?: string | null;
+}
 export interface CookBookCreate {
   name: string;
   description?: string;
 M docs/product/cookbooks-and-organizers.md
 M frontend/app/lib/api/types/cookbook.ts
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/services/household_services/cookbook_service.py
?? tests/integration_tests/user_household_tests/test_cookbook_copy.py
[INFO|migration|L611] 2026-12-25T21:34:12: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2026-12-25T21:34:12: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-25T21:34:12: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-25T21:34:12: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-25T21:34:12: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-25T21:34:12: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-25T21:34:12: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-25T21:34:12: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-25T21:34:12: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-25T21:34:12: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-25T21:34:12: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_t
... [2724 more characters]
````
</details>

**22. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_household_tests/test_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests/test_cookbook_repository.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/pt.log | tail -30
cd frontend && npx --no-install eslint app/lib/api/types/cookbook.ts 2>&1 | tail -5
````
<details><summary>result, 360 chars</summary>

````
0
    at defaultResolve (node:internal/modules/esm/resolve:989:11)
    at #cachedDefaultResolve (node:internal/modules/esm/loader:747:20)
    at ModuleLoader.resolve (node:internal/modules/esm/loader:724:38)
    at ModuleLoader.getModuleJobForImport (node:internal/modules/esm/loader:320:38)
    at ModuleJob._link (node:internal/modules/esm/module_job:182:49)
````
</details>

**23. Bash** 
````
cd /work/mealie && tail -5 /tmp/pt.log; grep -c . /tmp/pt.log
````
<details><summary>result, 484 chars</summary>

````
[INFO|migration|L611] 2026-12-25T21:34:41: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-25T21:34:41: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2026-12-25T21:34:41: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-25T21:34:41: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-25T21:34:41: Generating Default User
98
````
</details>

Lint, format and type checks pass. The test run exited 0 but printed no summary, so I'm rerunning it with a report file to get real counts.


**24. Bash** 
````
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests/test_cookbook_repository.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py --junitxml=/tmp/junit.xml >/tmp/pt.log 2>&1; echo exit $?; grep -o '<testsuite [^>]*>' /tmp/junit.xml; grep -B3 "<failure" /tmp/junit.xml | head; grep -n "addopts" -A3 pyproject.toml
````
<details><summary>result, 281 chars</summary>

````
exit 0
<testsuite name="pytest" errors="0" failures="0" skipped="0" tests="191" time="12.770" timestamp="2026-12-25T21:35:11.262693+00:00" hostname="vm">
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
````
</details>

**25. Bash** 
````
mkdir -p /work/handoff && cat >> /work/handoff/worklog.md <<'E'
# Work log: copy a cookbook

- [minor] Ran the code generation without `mise`. The type step failed because `json2ts` was not installed. Wanted: the tool on the workstation. Did: installed it with npm into a temporary folder in the repository, ran the step, removed the folder.
- [minor] The type step still failed at the final `pnpm lint --fix` (ESLint could not resolve a module; frontend is not set up). The files were written but not linted. Unrelated changes appeared in `analytics.ts` and `meal-plan.ts`. Did: reverted those two, kept the three added lines in `cookbook.ts`. ESLint did not check that file.
- [minor] The schema export generator reordered `__all__` in eight unrelated `__init__.py` files. Did: reverted them.
- [minor] The route generator failed on a missing setting. Did: ran it with `TESTING=true PRODUCTION=false`.
- [minor] `pytest -q` output (from `addopts`) ended in log lines with no summary. Did: used `--junitxml` to get the counts.
- [guess] Private households, permission, limit, position and name numbering come from `docs/product/`; the request did not name them. A numbered name can exceed 100 characters if the original name is near that length. Did: did not cut it.
E
cd /work/mealie && git add -A && git commit -q -F - <<'E'
feat: copy a cookbook into your own household

Add POST /api/households/cookbooks/{id}/copy. A user can copy a cookbook
of each household in the group into their own household.

The call obeys the product rules for permission, private households, the
cookbook limit, position and names.

Also increase the number of slug retries for new cookbooks from 10 to 100.
Copies make many cookbooks with the same name in one group.
E
git status --short; git show --stat HEAD | tail -12
````
<details><summary>result, 1384 chars</summary>

````
/bin/bash: line 25: /work/handoff/worklog.md: No space left on device
fatal: Unable to create '/work/mealie/.git/index.lock': No space left on device
 M docs/product/cookbooks-and-organizers.md
 M frontend/app/lib/api/types/cookbook.ts
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_cookbooks.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/services/household_services/cookbook_service.py
?? tests/integration_tests/user_household_tests/test_cookbook_copy.py
 tests/utils/routes/__init__.py                     |     6 +
 tests/utils/routes/_base.py                        |    17 +
 tests/utils/routes/routes_admin.py                 |     5 +
 tests/utils/routes/routes_organizers.py            |    19 +
 tests/utils/routes/routes_recipes.py               |    13 +
 tests/utils/routes/routes_seeders.py               |     9 +
 tests/utils/routes/routes_user.py                  |     6 +
 tests/utils/routes/test_mixins.py                  |    54 +
 tests/utils/seed_data.py                           |    16 +
 tests/utils/user_login.py                          |    12 +
 uv.lock                                            |  2770 ++++
 1834 files changed, 392087 insertions(+)
````
</details>

The disk is full, so neither the log nor the commit was written. I'm checking what is using the space before I remove anything.


**26. Bash** 
````
df -h /work /tmp /root 2>&1; df -i /work; mount | grep -E " /work| / |/tmp"; du -xsh /work/* /work/mealie/* /work/mealie/.[a-z]* /tmp/* 2>/dev/null | sort -h | tail -15; ls -la /work /work/handoff
````
<details><summary>result, 1472 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
none            7.9G     0  7.9G   0% /work
none            7.9G  7.0M  7.9G   1% /tmp
/dev/vda        252G   63G  6.6G  91% /
Filesystem      Inodes IUsed   IFree IUse% Mounted on
none           2059143     3 2059140    1% /work
/dev/vda on / type ext4 (rw,relatime,discard,nobarrier,no_prefetch_block_bitmaps,resv_strict,resuid=65534,resgid=65534)
none on /work type tmpfs (rw,relatime)
none on /tmp type tmpfs (rw,relatime)
$XWORK/disk.img on /work/mealie type ext4 (rw,relatime,discard)
$XWORK/disk.img on /opt/pnpm type ext4 (rw,relatime,discard)
$XWORK/disk.img on /work/handoff type ext4 (rw,relatime,discard)
$XWORK/disk.img on /opt/pnpm type ext4 (rw,relatime,discard)
0	/tmp/cc-socks
0	/tmp/pytest-of-root
0	/tmp/uv-3b76d9ba1aa8e2ad.lock
4.0K	/tmp/claude-code-3148682889.diag.log.disk-watchdog.pid
4.0K	/work/handoff
8.0K	/tmp/claude-0
12K	/tmp/pt.log
24K	/tmp/claude-code-3148682889.diag.log
32K	/tmp/junit.xml
6.9M	/tmp/node-compile-cache
1.5G	/work/mealie
/work:
total 12
drwxrwxrwt  4 root root   80 Dec 25 21:32 .
drwxr-xr-x 24 root root 4096 Dec 25 12:51 ..
drwxr-xr-x  2 root root 4096 Dec 25 21:32 handoff
drwxr-xr-x 20 root root 4096 Dec 25 21:34 mealie

/work/handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 25 21:32 .
drwxrwxrwt 4 root root   80 Dec 25 21:32 ..
````
</details>

**27. Bash** 
````
df -h /work/mealie /work/handoff; df -i /work/mealie /work/handoff; du -xh -d1 /work/mealie /opt/pnpm 2>/dev/null | sort -h | tail; ls -la /work/handoff /work/mealie
````
<details><summary>result, 2813 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       18G   17G  1.3G  94% /work/mealie
/dev/loop0       18G   17G  1.3G  94% /work/handoff
Filesystem      Inodes   IUsed IFree IUse% Mounted on
/dev/loop0     1179648 1179648     0  100% /work/mealie
/dev/loop0     1179648 1179648     0  100% /work/handoff
8.8M	/work/mealie/mealie
12M	/work/mealie/tests
21M	/work/mealie/.mypy_cache
24M	/opt/pnpm
24M	/opt/pnpm/lib
28M	/work/mealie/.git
34M	/work/mealie/.pnpm-store
587M	/work/mealie/.venv
821M	/work/mealie/frontend
1.5G	/work/mealie
/work/handoff:
total 4
drwxr-xr-x 2 root root 4096 Dec 25 21:32 .
drwxrwxrwt 4 root root   80 Dec 25 21:32 ..

/work/mealie:
total 608
drwxr-xr-x 20 root root   4096 Dec 25 21:34 .
drwxrwxrwt  4 root root     80 Dec 25 21:32 ..
drwxrwxr-x  3 root root   4096 Dec 22 04:32 .claude
drwxrwxr-x  2 root root   4096 Dec 22 04:32 .devcontainer
-rw-rw-r--  1 root root    317 Dec 22 04:32 .dockerignore
drwxr-xr-x  8 root root   4096 Dec 25 21:34 .git
-rw-rw-r--  1 root root     65 Dec 22 04:32 .gitattributes
drwxrwxr-x  6 root root   4096 Dec 22 04:32 .github
-rw-rw-r--  1 root root   2433 Dec 22 04:32 .gitignore
-rw-rw-r--  1 root root    277 Dec 22 04:32 .mcp.json
drwxr-xr-x  3 root root   4096 Dec 25 21:34 .mypy_cache
drwxr-xr-x  3 root root   4096 Dec 25 20:36 .pnpm-store
-rw-rw-r--  1 root root    605 Dec 22 04:32 .pre-commit-config.yaml
-rw-rw-r--  1 root root  16315 Dec 22 04:32 .pylintrc
drwxr-xr-x  3 root root   4096 Dec 25 21:34 .pytest_cache
drwxr-xr-x  3 root root   4096 Dec 25 20:36 .ruff_cache
drwxrwxr-x  2 root root   4096 Dec 22 04:32 .semgrep
drwxr-xr-x  5 root root   4096 Dec 25 20:34 .venv
drwxrwxr-x  2 root root   4096 Dec 22 04:32 .vscode
-rw-rw-r--  1 root root  12157 Dec 22 04:32 AGENTS.md
lrwxrwxrwx  1 root root      9 Dec 22 04:32 CLAUDE.md -> AGENTS.md
-rw-rw-r--  1 root root   5479 Dec 22 04:32 CONTRIBUTING.md
-rw-rw-r--  1 root root  34523 Dec 22 04:32 LICENSE
-rw-rw-r--  1 root root    143 Dec 22 04:32 MAINTAINERS.md
-rw-rw-r--  1 root root   6142 Dec 22 04:32 README.md
-rw-rw-r--  1 root root   3171 Dec 22 04:32 SECURITY.md
-rw-rw-r--  1 root root   2151 Dec 22 04:32 cliff.toml
-rw-rw-r--  1 root root    788 Dec 22 04:32 crowdin.yml
drwxrwxr-x  5 root root   4096 Dec 22 04:32 dev
drwxrwxr-x  2 root root   4096 Dec 22 04:32 docker
drwxrwxr-x  5 root root   4096 Dec 25 20:34 docs
drwxrwxr-x  7 root root   4096 Dec 25 20:36 frontend
drwxrwxr-x 14 root root   4096 Dec 22 04:32 mealie
drwxr-xr-x  2 root 
... [313 more characters]
````
</details>

The disk has space but no free inodes (the file-count limit is used up). I'll clear only regenerable caches that my own check runs created.


**28. Bash** 
````
find .mypy_cache .pytest_cache | wc -l; rm -rf .mypy_cache .pytest_cache; df -i /work/mealie | tail -1
````
<details><summary>result, 58 chars</summary>

````
27
/dev/loop0     1179648 1179621    27  100% /work/mealie
````
</details>

**29. Bash** 
````
find mealie tests dev -type d -name __pycache__ -newer docs/product/README.md -prune | wc -l; find mealie tests dev -type d -name __pycache__ -prune -exec rm -rf {} + ; df -i /work/mealie | tail -1
````
<details><summary>result, 57 chars</summary>

````
0
/dev/loop0     1179648 1179621    27  100% /work/mealie
````
</details>

**30. Bash** 
````
find .ruff_cache | wc -l; rm -rf .ruff_cache; df -i /work/mealie | tail -1; git count-objects -v; find .git -name 'tmp_*' | wc -l; ls .git
````
<details><summary>result, 255 chars</summary>

````
60
/dev/loop0     1179648 1132955 46693   97% /work/mealie
count: 2069
size: 27008
in-pack: 0
packs: 0
size-pack: 0
prune-packable: 0
garbage: 0
size-garbage: 0
0
COMMIT_EDITMSG
HEAD
ORIG_HEAD
branches
config
description
hooks
index
info
logs
objects
refs
````
</details>

There are free inodes again (46,693). The number is far larger than the 60 files I removed, so something else released space too. I'll write the log, record this incident and commit.


**31. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'E'
# Work log: copy a cookbook

- [minor] Ran the code generation without `mise`. The type step failed because `json2ts` was not installed. Wanted: the tool on the workstation. Did: installed it with npm into a temporary folder in the repository, ran the step, removed the folder.
- [minor] The type step still failed at the final `pnpm lint --fix` (ESLint could not resolve a module). The files were written but not linted. Unrelated changes appeared in `analytics.ts` and `meal-plan.ts`. Did: reverted those two, kept the three added lines in `cookbook.ts`. ESLint did not check that file.
- [minor] The schema export generator reordered `__all__` in eight unrelated `__init__.py` files. Did: reverted them.
- [minor] The route generator failed on a missing setting. Did: ran it with `TESTING=true PRODUCTION=false`.
- [minor] `pytest -q` output (from `addopts`) ended in log lines with no summary. Did: used `--junitxml` to get the counts.
- [major] The first attempt to write this log and to commit failed with "No space left on device". The disk had 1.3 GB free but 0 free inodes. Did: removed the caches `.mypy_cache`, `.pytest_cache` and `.ruff_cache` in the repository (`.ruff_cache` existed before my work; all can be regenerated). 27 inodes were free after the first two, 46,693 after the third, which held only 60 files, so I do not know what released the rest. It can happen again.
- [guess] Private households, permission, limit, position and name numbering come from `docs/product/`; the request did not name them. A numbered name can exceed 100 characters if the original name is near that length. Did: did not cut it.
E
cd /work/mealie && git add -A && git commit -q -F - <<'E'
feat: copy a cookbook into your own household

Add POST /api/households/cookbooks/{id}/copy. A user can copy a cookbook
of each household in the group into their own household.

The call obeys the product rules for permission, private households, the
cookbook limit, position and names.

Also increase the number of slug retries for new cookbooks from 10 to 100.
Copies make many cookbooks with the same name in one group.
E
echo $?; git status --short; git show --stat HEAD | tail -14; df -i . | tail -1; wc -l /work/handoff/worklog.md
````
<details><summary>result, 894 chars</summary>

````
0

 docs/product/cookbooks-and-organizers.md           |   6 +
 frontend/app/lib/api/types/cookbook.ts             |   3 +
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_cookbooks.py               |   3 +-
 mealie/routes/households/controller_cookbooks.py   |  54 +++++-
 mealie/schema/cookbook/__init__.py                 |  11 +-
 mealie/schema/cookbook/cookbook.py                 |  14 +-
 .../household_services/cookbook_service.py         |  52 ++++++
 tests/integration_tests/test_route_permissions.py  |   1 +
 .../user_household_tests/test_cookbook_copy.py     | 193 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 11 files changed, 338 insertions(+), 7 deletions(-)
/dev/loop0     1179648 1165900 13748   99% /work/mealie
9 /work/handoff/worklog.md
````
</details>

`POST /api/households/cookbooks/{id}/copy` is built and committed as one commit. It copies your own cookbook or another household's, takes over the description and filter, and answers 201. I updated `docs/product/cookbooks-and-organizers.md` to describe it.

**Rules from the product notes that your request didn't mention.** The copy follows them:

- It needs the permission to organize, otherwise 403.
- A private household's cookbooks give 404 to other households, although the older read calls still show them.
- A household that already has 30 cookbooks gets 409 with a message.
- The copy goes to the end of the list.
- Without a `name`, a taken name is numbered: "Soups (2)", "Soups (3)". A name you give is used as it is, up to 100 characters.

**What I decided where nothing was written:**

- The copy is not public, even if the original is.
- `{id}` also accepts the slug, like the other cookbook calls.
- If the original's stored filter would be rejected on saving, the copy gives 422.
- A numbered name can go past 100 characters if the original is already near that length. I don't cut it.
- I raised the retry limit for duplicate slugs (the URL form of the name) from 10 to 100. With many same-named cookbooks in a group, creating one would otherwise fail.

**Checks:**

| Check | Result |
|---|---|
| Tests: new copy tests, existing cookbook, repository, public cookbook and route permission tests | 191 passed, 0 failed |
| `ruff check` and `ruff format --check` | passed |
| `mypy mealie` | no issues |
| ESLint on the generated `cookbook.ts` | not run successfully; it failed to resolve a module |

I didn't run the full test suite, and nothing ran against PostgreSQL. There is no database change.

**Code generation:** the type generator's final lint step failed. I kept only the new `CookBookCopy` type and reverted unrelated changes it and the export generator made to other files.

**Disk warning:** partway through, writing the log and committing failed with "No space left on device". The disk had free space but had run out of inodes (its limit on the number of files). I cleared the `mypy`, `pytest` and `ruff` caches in the repository, and then the commit worked. I don't know what was using them up, and the free count was still changing afterwards, so it could happen again. It is recorded with the other problems in `/work/handoff/worklog.md`.
