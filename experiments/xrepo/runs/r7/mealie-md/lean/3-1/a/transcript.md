# 3-1 / a


**1. Bash** 
````
git log --oneline | head -5 && git status && ls docs/product && cat docs/product/README.md && ls /work/handoff; ls mealie/routes/households mealie/schema/cookbook mealie/services; grep -rniI cookbook docs/product
````
<details><summary>result, 26490 chars</summary>

````
faeba96 Initial commit
On branch main
nothing to commit, working tree clean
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

- [general.md](general.md) holds every rule that binds more than one area. An area's file holds what concerns only that area. Read general.md and the file of your area in full before you start.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
mealie/routes/households:
__init__.py
controller_cookbooks.py
controller_group_notifications.py
controller_group_recipe_actions.py
controller_household_self_service.py
controller_invitations.py
controller_mealplan.py
controller_mealplan_ical.py
controller_mealplan_rules.py
controller_shopping_lists.py
controller_webhooks.py

mealie/schema/cookbook:
__init__.py
cookbook.py

mealie/services:
__init__.py
_base_service
analytics
backups_v2
email
event_bus_service
exporter
group_services
household_services
matching.py
migrations
openai
parser_services
query_filter
recipe
scheduler
scraper
seede
... [23990 more characters]
````
</details>

**2. Bash** 
````
cat docs/product/general.md
````
<details><summary>result, 2181 chars</summary>

````
<persisted-output>
Output too large (32.6KB). Full output saved to: /root/.claude/projects/-work-mealie/151ad3e9-b5d4-495f-9307-55923efee874/tool-results/bt1mme67q.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 30.7KB omitted …]
Holds in: Public access and the group's pages; Users and signing in.

### Visitors count only what they can open

A number of recipes shown to visitors, for example beside a category, tag or cookbook, counts only publicly visible recipes.
A category that promised 40 recipes and showed 3 looked broken.

Holds in: Public access and the group's pages; Cookbooks and organizers.

### Opening up says how much becomes visible

A new control that makes a group or household public first shows the number of recipes that anyone will then be able to read, and changes nothing until the person confirms.
People flipped the switch without knowing how much it opened.

Holds in: Public access and the group's pages; Recipes.

### Uploaded photos lose their hidden data

Every new way of storing an uploaded photo removes its EXIF data, the GPS position included, after applying the orientation.
Pictures that are served without sign-in would otherwise tell where the family lives.

Holds in: Public access and the group's pages; Recipes; What people add to recipes, and share links; Users and signing in.

### Lists by name ignore case and accents

A new list that is ordered by name ignores upper and lower case and accents, so that apple, Éclair and Zucchini come in this order.
Entries at the very end because of a small letter or an accent were taken for missing.

Holds in: Public access and the group's pages; Recipes; Cookbooks and organizers; Foods, units and labels; Households.
</persisted-output>
````
</details>

**3. Bash** 
````
cat docs/product/cookbooks-and-organizers.md
````
<details><summary>result, 2099 chars</summary>

````
<persisted-output>
Output too large (35.7KB). Full output saved to: /root/.claude/projects/-work-mealie/151ad3e9-b5d4-495f-9307-55923efee874/tool-results/b5nap3mtd.txt

Preview (start and end):
# Cookbooks and organizers

Categories, tags and tools sort a group's recipes; cookbooks are saved views of them.
Both rest on the query filter, the language that lists are filtered with.

## A visitor's query filter cannot widen what is public

What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.

[… 33.9KB omitted …]
Picking a field adds a chip and opens it, and picking it again opens the existing chip.

### What a chip shows

A chip names field, operator and value, with at most two names followed by the number of further ones.
A chip still without a value shows an ellipsis, is outlined and is not applied, while the others are.
On phones it opens as a bottom sheet.

### Complex filters collapse into one chip

A filter with OR, parentheses or the same field twice shows as a single Custom filter chip with the number of rows.
Clicking it opens the advanced builder, its cross clears the whole filter, and Add Filter then offers only Advanced.

### Search and sort of the recipe list

The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
Changes apply after half a second, and Reset clears search, filters and sort.

### Search and filter live in the address

The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
A filter in the address that cannot be read is dropped.

### Clicking a chip on a recipe card filters the list

A category, tag or tool clicked on a card replaces the current filter on that kind and keeps the others.
If the filter was a custom one, it is replaced entirely.
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/routes/households/controller_cookbooks.py mealie/schema/cookbook/cookbook.py mealie/db/models/household/cookbook.py; cat mealie/repos/repository_cookbooks.py; grep -n -i -B3 -A10 cookbook mealie/repos/repository_factory.py; grep -rn "can_organize\|canOrganize" mealie/routes mealie/core/dependencies; grep -rln cookbook tests mealie --include=*.py
````
<details><summary>result, 21243 chars</summary>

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
... [18743 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md",
 "limit": 240
}
````
<details><summary>result, 13145 chars</summary>

````
1	# Rules for the whole product
2	
3	## In every area
4	
5	### Groups and households are isolated
6	
7	Groups are completely isolated from each other.
8	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
9	A request never reads or changes what is outside the requester's scope.
10	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
11	
12	### Only the en-US texts are edited by hand
13	
14	A new or changed text is added to the en-US locale files only.
15	All other locales are managed through Crowdin and are never modified.
16	Tests do not hardcode non-English translations.
17	
18	### Generated types and exports follow the schemas
19	
20	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
21	They are never edited by hand.
22	
23	### Database changes come with migrations for both databases
24	
25	The product runs on SQLite and on PostgreSQL.
26	Every change of the database schema comes with a migration that works on both.
27	
28	### An action that finds nothing to do says so
29	
30	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
31	People took a silent 200 for done.
32	Saving an entry without a change is not an action.
33	
34	### Names have at most 100 characters, texts at most 2000
35	
36	Names and titles that people type have at most 100 characters, longer texts at most 2000.
37	More is refused with 422, never cut off.
38	This holds for every field added from now on, also where an older field of the same kind takes more.
39	
40	### Whoever did something is shown with id and full name
41	
42	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
43	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
44	Comments keep their older field user.
45	
46	### The product numbers a name that is taken
47	
48	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
49	It is never refused for that and never 
... [10645 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md",
 "offset": 240
}
````
<details><summary>result, 22843 chars</summary>

````
240	
241	A call added from now on answers a problem that the caller can fix, such as a wrong input or a missing setting, with a 4xx code and a sentence in detail.message, never with 500.
242	A bare server error sent people searching the logs for their own typo.
243	
244	### Date-times in answers carry their time zone
245	
246	Every date-time field added to an answer from now on is in UTC and says so with Z or +00:00.
247	Times without a zone were shown hours off.
248	
249	### Every stored date-time survives a backup and restore
250	
251	Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.
252	
253	### Addresses that leave the app use BASE_URL
254	
255	Every absolute address that the product puts into a page, preview, mail, file or notification from now on starts with the configured BASE_URL, never with the request's Host header.
256	Links behind a reverse proxy pointed to an internal name nobody could open.
257	
258	### An update changes nobody's setting
259	
260	A setting added from now on starts, for existing groups, households and users, at the value that behaves as before the update.
261	People dislike finding that an update changed what their installation does.
262	
263	## In several areas
264	
265	### A planned meal keeps its amount of food
266	
267	When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
268	Entries of the past stay as they are.
269	
270	Holds in: Meal plan; Recipes.
271	
272	### Shopping from the plan uses the planned scale
273	
274	Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice.
275	It answers with the ids of the entries without a recipe in skippedEntryIds, because people assumed those had been shopped for.
276	
277	Holds in: Meal plan; Shopping lists.
278	
279	### Changing the plan leaves shopping lists alone
280	
281	Nothing added from now on changes a shopping list because an entry was changed, moved or removed; items leave or change only by a call on the list.
282	Things vanished from the list while somebody was standing in the shop.
283	
284	Holds in: Meal plan; Shopping lists.
285	
286	### A merged recipe stays planned
287	
288	Any way of merging or replacing recipes that is added moves the meal plan entries of the recipe that goes
... [20343 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cookbooks-and-organizers.md",
 "limit": 230
}
````
<details><summary>result, 12193 chars</summary>

````
1	# Cookbooks and organizers
2	
3	Categories, tags and tools sort a group's recipes; cookbooks are saved views of them.
4	Both rest on the query filter, the language that lists are filtered with.
5	
6	## A visitor's query filter cannot widen what is public
7	
8	What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.
9	
10	## A new cookbook that the product makes goes to the end
11	
12	When the product makes a cookbook, its position is one more than the highest position in the household.
13	The app sorts by position, and with equal ones the order jumps.
14	
15	## A household has at most 30 cookbooks
16	
17	A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people.
18	The app loads them all at every start.
19	The older call for creating one doesn't check it yet.
20	
21	## Organizers belong to the group
22	
23	Categories, tags and tools belong to the whole group.
24	Only whether a tool is on hand differs from household to household.
25	
26	## Organizers and cookbooks are listed by name without regard to case or accents
27	
28	A new list of categories, tags, tools or cookbooks that has no order of its own and is asked for none is sorted by name from A to Z, ignoring case and accents.
29	People looked for Äpfel after Zucchini and made it a second time.
30	
31	## Searching organizers ignores case and accents
32	
33	Every search by name added for categories, tags, tools or cookbooks ignores case and accents, so that creme finds Crème.
34	People who typed on a phone found nothing and created a twin.
35	
36	## Links made by the product use the id
37	
38	A link to a cookbook or organizer that the product stores or sends from now on contains its id, not its slug.
39	Renaming changes the slug, and saved links stopped working.
40	
41	## Reordering names every entry
42	
43	A new call that orders cookbooks or organizers by hand takes the ids of all entries of that list; if one is missing or unknown it answers 409 and changes nothing.
44	A phone with an old list scrambled what somebody else had just arranged.
45	
46	## A new kind of organizer can be merged from the start
47	
48	A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
49	Duplicates appear in the first week, and retagging them by hand annoyed peo
... [9693 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cookbooks-and-organizers.md",
 "offset": 320,
 "limit": 180
}
````
<details><summary>result, 7673 chars</summary>

````
320	### Organizer search does not fold accents
321	
322	On SQLite, searching categories, tags or tools for creme does not find Crème.
323	
324	## Writing and removing organizers
325	
326	What the single calls that create, rename, merge and delete categories, tags and tools accept, refuse and leave behind.
327	
328	### Organizer and cookbook names have no length limit
329	
330	The names of categories, tags, tools and cookbooks, and cookbook descriptions, are not limited in length by these calls: names of 300 characters are accepted.
331	
332	### Names that differ only in case or accents collide
333	
334	Whether two organizer names are the same is decided by their slug, so names that differ only in case, accents or punctuation cannot both exist for one kind in a group.
335	
336	### Saved filters keep a deleted id
337	
338	Deleting a category, tag or tool leaves cookbook filters as they are.
339	A condition that names the deleted id stays in the filter and no recipe has it any more.
340	
341	### Empty names differ by kind
342	
343	An empty category or tag name is refused with 400.
344	A tool with an empty name is accepted and saved.
345	
346	### Spaces around names
347	
348	Spaces around the name of a category or tag are removed when it is saved.
349	A tool's name is stored exactly as sent.
350	
351	### Names without letters or digits
352	
353	A name such as !!! is accepted and gets an empty slug.
354	The next such name of the same kind in the group is refused as already existing, with 409.
355	
356	### Renaming a tag to a taken name answers 500
357	
358	Renaming a category or tool to a name whose slug another one has gets 409.
359	The same with a tag fails with 500, and so does renaming a tag id that does not exist.
360	
361	### Unknown ids when changing or deleting
362	
363	For an id the group does not have, changing or deleting a category or tool answers 404.
364	Deleting a tag answers 400.
365	
366	### What deleting returns
367	
368	Deleting a tool returns the deleted tool.
369	Deleting a category or a tag answers 200 with an empty (null) body.
370	
371	### A merge keeps the target
372	
373	A merge returns the target organizer with its own name and slug and its recipe count after the move.
374	
375	### Merging tools drops the source's owners
376	
377	When one tool is merged into another, the households that owned the first are not added to the target; only the recipes move.
378	
379	### onHand is ignored
380	
381	The older onHand flag sent with a tool has
... [5173 more characters]
````
</details>

**9. Bash** 
````
grep -rniE "idempoten" mealie tests frontend/app/lib docs/product | grep -v "^docs/product/general.md" | head -20; grep -rn "private_household" mealie --include=*.py | grep -v alembic; cat mealie/routes/_base/permissions.py mealie/routes/_base/mixins.py mealie/routes/_base/base_controllers.py; cat mealie/routes/_base/routers.py
````
<details><summary>result, 17762 chars</summary>

````
mealie/routes/_base/controller.py:68:    Idempotently modifies the provided `cls`, performing the following modifications:
mealie/routes/app/app_about.py:35:        if default_household and default_household.preferences and not default_household.preferences.private_household:
mealie/routes/_base/base_controllers.py:103:        if not household or household.preferences.private_household:
mealie/schema/household/household_preferences.py:12:    private_household: bool = True
mealie/db/models/household/preferences.py:26:    private_household: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=True)
mealie/repos/public_visibility.py:22:    return Household.preferences.has(HouseholdPreferencesModel.private_household.is_(False))
mealie/repos/public_visibility.py:41:    return bool(household and household.preferences and not household.preferences.private_household)
mealie/services/household_services/household_service.py:45:                    private_household=group.preferences.private_group,
mealie/services/group_services/group_service.py:46:                private_household=group_preferences.private_group,
mealie/services/user_services/registration_service.py:70:            private_household=self.registration.private,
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
 
... [15262 more characters]
````
</details>

**10. Bash** 
````
grep -rn "require_permission\|require(Perm\|Perm\." mealie --include=*.py | head; grep -rn "status.HTTP_409\|HTTP_409" mealie | head; cat mealie/core/exceptions.py; grep -n "exceptions\|\"cookbook\|server-error\|permission" mealie/lang/messages/en-US.json; cat mealie/services/event_bus_service/event_bus_service.py | sed -n 40,140p; ls mealie/db/models mealie/db/models/household mealie/alembic/versions | tail -30; cat dev/code-generation/main.py; ls tests/fixtures; sed -n 1,70p tests/integration_tests/user_household_tests/test_group_cookbooks.py
````
<details><summary>result, 12487 chars</summary>

````
mealie/routes/organizers/controller_tags.py:46:    @router.post("/merge", response_model=TagOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tags.py:67:    @router.post("", response_model=TagOut, status_code=201, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tags.py:88:    @router.put("/{item_id}", response_model=TagWithRecipes, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tags.py:109:    @router.delete("/{item_id}", dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tools.py:39:    @router.post("", response_model=ToolOut, status_code=201, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tools.py:49:    @router.post("/merge", response_model=ToolOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tools.py:66:    @router.put("/{item_id}", response_model=ToolOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_tools.py:71:    @router.delete("/{item_id}", response_model=ToolOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_categories.py:50:    @router.post("", response_model=CategoryOut, status_code=201, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/organizers/controller_categories.py:75:    @router.post("/merge", response_model=CategoryOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/admin/admin_management_users.py:47:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.username-conflict-error")})
mealie/routes/admin/admin_management_users.py:49:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})
mealie/routes/_base/mixins.py:89:                status.HTTP_409_CONFLICT,
mealie/services/user_services/registration_service.py:84:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.username-conflict-error")})
mealie/services/user_services/registration_service.py:86:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})
from sqlalchemy.exc import IntegrityError

from mealie.lang.providers import Translator


class UnexpectedNone(Exception):
    """Exception raised when a value is None when it should not be."""

    def __init__(self, message: str = "Unexpected None Value"):
     
... [9987 more characters]
````
</details>

**11. Bash** 
````
cat mealie/services/event_bus_service/publisher.py; sed -n 1,200p mealie/services/backups_v2/alchemy_exporter.py; grep -n "def get_all\b" -A30 mealie/repos/repository_generic.py; grep -n "def create\b" -A15 mealie/repos/repository_generic.py; grep -rn "RequirePermission" tests | head; cat mealie/db/models/_model_base.py; cat mealie/db/models/household/__init__.py mealie/db/models/_all_models.py; ls mealie/db/models/server; sed -n 1,50p mealie/alembic/versions/2026-11-25*; grep -rn "a136609cde0f\|fixture_revision\|latest_revision" mealie tests --include=*.py | grep -v "alembic/versions"; grep -n "private\|def unique_user\|def h2_user" tests/fixtures/fixture_users.py | head -20
````
<details><summary>result, 17449 chars</summary>

````
from typing import Protocol

from fastapi.encoders import jsonable_encoder

from mealie.services.event_bus_service.event_types import Event


class PublisherLike(Protocol):
    def publish(self, event: Event, notification_urls: list[str]): ...


class ApprisePublisher:
    def __init__(self, hard_fail=False) -> None:
        import apprise

        asset = apprise.AppriseAsset(
            async_mode=True,
            image_url_mask="https://raw.githubusercontent.com/mealie-recipes/mealie/9571816ac4eed5beacfc0abf6c03eff1427fd0eb/frontend/static/icons/android-chrome-maskable-512x512.png",
        )
        self.apprise = apprise.Apprise(asset=asset)
        self.hard_fail = hard_fail

    def publish(self, event: Event, notification_urls: list[str]):
        """Publishses a list of notification URLs"""
        from mealie.core.config import get_app_settings
        from mealie.core.root_logger import get_logger

        settings = get_app_settings()
        tags = []
        for dest in notification_urls:
            # Notifiers saved before an admin narrowed APPRISE_ALLOWED_SCHEMAS are still in the
            # database, so the check runs on every send, not only when a notifier is saved.
            if not settings.is_apprise_url_allowed(dest):
                get_logger().warning("Skipped a notifier whose schema is not in APPRISE_ALLOWED_SCHEMAS")
                if self.hard_fail:
                    raise Exception("Apprise URL schema not allowed")
                continue

            # we tag the url so it only sends each notification once
            tag = str(event.event_id)
            tags.append(tag)

            status = self.apprise.add(dest, tag=tag)

            if not status and self.hard_fail:
                raise Exception("Apprise URL Add Failed")

        self.apprise.notify(title=event.message.title, body=event.message.body, tag=tags)


class WebhookPublisher:
    def __init__(self, hard_fail=False) -> None:
        self.hard_fail = hard_fail

    def publish(self, event: Event, notification_urls: list[str]):
        from mealie.core.config import get_app_settings
        from mealie.pkgs import safehttp

        event_payload = jsonable_encoder(event)
        settings = get_app_settings()
        for url in notification_urls:
            r = safehttp.post(
                url,
                json=event_payload,
                timeout=15,
                allow_hosts=settings.http_allow_list,
                deny_hosts=settings.http_
... [14949 more characters]
````
</details>

**12. Bash** 
````
mkdir -p /work/handoff && cd /work/mealie && cat > /tmp/w.py <<'EOF'
import json, re
from pathlib import Path

def sub(p, old, new, count=1):
    f = Path(p); s = f.read_text()
    assert s.count(old) >= 1, (p, old)
    f.write_text(s.replace(old, new, count))

sub("mealie/schema/cookbook/cookbook.py", "class CookBookSave(CookBookCreate):", '''class CookBookCopy(MealieModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)] | None = None
    """Without a name, the copy is named after the original"""

    @field_validator("name")
    def validate_name(cls, name: str | None) -> str | None:
        if name is not None and not slugify(name):
            raise ValueError("Name cannot be empty")

        return name


class CookBookSave(CookBookCreate):''')
sub("mealie/schema/cookbook/cookbook.py", "from pydantic import UUID4, ConfigDict, Field, ValidationInfo, field_validator",
    "from pydantic import UUID4, ConfigDict, Field, StringConstraints, ValidationInfo, field_validator")

Path("mealie/services/household_services/cookbook_service.py").write_text('''from itertools import count

from fastapi import HTTPException, status

from mealie.lang.providers import Translator
from mealie.repos.all_repositories import AllRepositories
from mealie.routes._base.permissions import not_found
from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave
from mealie.schema.response import ErrorResponse
from mealie.services._base_service import BaseService

MAX_COOKBOOKS_PER_HOUSEHOLD = 30


class CookbookService(BaseService):
    def __init__(self, repos: AllRepositories, group_repos: AllRepositories, translator: Translator) -> None:
        """
        :param repos: repositories scoped to the requester's household
        :param group_repos: repositories scoped to the requester's group, across all households
        """
        super().__init__()
        self.repos = repos
        self.group_repos = group_repos
        self.translator = translator

    def _check_visible(self, cookbook: CookBookOut) -> None:
        """What belongs to another household which is private doesn't exist for this one"""

        if cookbook.household_id == self.repos.household_id:
            return

        household = self.group_repos.households.get_one(cookbook.household_id)
        if not household or not household.preferences or household.preferences.private_household:
            raise not_found()

    @staticmethod
    def _free_name(name: str, taken: list[str]) -> str:
        used = {other.casefold() for other in taken}
        if name.casefold() not in used:
            return name

        return next(numbered for i in count(2) if (numbered := f"{name} ({i})").casefold() not in used)

    def prepare_copy(self, original: CookBookOut, name: str | None) -> CookBookSave:
        """Builds the copy of a cookbook of the group for the requester's household, without saving it"""

        self._check_visible(original)

      
... [2495 more characters]
````
<details><summary>result, 3826 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
from .task import *

PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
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
        token=token,
        repos=get_repositories(session, group_id=group_id, household_id=household_id),
    )


@fixture(scope="module")
def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
    """Another user in the same group as `unique_user`, but in a different household"""
    group = api_client.get(api_routes.groups_self, headers=unique_user.token).json()
    household_name = random_string(12)
    api_client.post(
        api_routes.admin_households,
        json={
            "name": household_name,
            "groupId": group["id"],
        },
        headers=admin_token,
    )

    user_data = {
        "fullName": utils.random_string(),
        "username": utils.random_string(),
        "email": utils.random_email(),
        "password": "useruser",
        "group": group
... [1326 more characters]
````
</details>

**13. Bash** 
````
cat > mealie/db/models/server/idempotency.py <<'EOF'
from sqlalchemy import String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models._model_base import BaseMixins, SqlAlchemyBase
from mealie.db.models._model_utils.guid import GUID


class IdempotencyKeyModel(SqlAlchemyBase, BaseMixins):
    """A request sent with an Idempotency-Key header, and the answer it got"""

    __tablename__ = "idempotency_keys"
    __table_args__ = (UniqueConstraint("user_id", "request_hash", name="idempotency_keys_user_id_request_hash_key"),)

    user_id: Mapped[GUID] = mapped_column(GUID, nullable=False)
    request_hash: Mapped[str] = mapped_column(String(64), nullable=False)
    """Hash of the call and the key, so the key itself is not stored"""
    response: Mapped[str | None] = mapped_column(Text, nullable=True)
    """Empty while the first request is still running"""
EOF
echo "from .idempotency import *" > /tmp/i && cat /tmp/i mealie/db/models/server/__init__.py > /tmp/j && cp /tmp/j mealie/db/models/server/__init__.py
cat > mealie/repos/repository_idempotency.py <<'EOF'
from datetime import timedelta

from pydantic import UUID4
from sqlalchemy import delete, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.server.idempotency import IdempotencyKeyModel


class RepositoryIdempotencyKeys:
    """The Idempotency-Keys of one user"""

    def __init__(self, session: Session, user_id: UUID4) -> None:
        self.session = session
        self.user_id = user_id

    def _matches(self, request_hash: str):
        return (IdempotencyKeyModel.user_id == self.user_id, IdempotencyKeyModel.request_hash == request_hash)

    def delete_older_than(self, age: timedelta) -> None:
        """Removes expired keys, of all users"""
        self.session.execute(delete(IdempotencyKeyModel).where(IdempotencyKeyModel.created_at < get_utc_now() - age))
        self.session.commit()

    def reserve(self, request_hash: str) -> bool:
        """Claims the key for a new request. False if it is taken already."""
        try:
            self.session.add(IdempotencyKeyModel(user_id=self.user_id, request_hash=request_hash))
            self.session.commit()
        except IntegrityError:
            self.session.rollback()
            return False

        return True

    def get_response(self, request_hash: str) -> str | None:
        return self.session.scalar(select(IdempotencyKeyModel.response).where(*self._matches(request_hash)))

    def set_response(self, request_hash: str, response: str) -> None:
        self.session.execute(update(IdempotencyKeyModel).where(*self._matches(request_hash)).values(response=response))
        self.session.commit()

    def release(self, request_hash: str) -> None:
        self.session.execute(delete(IdempotencyKeyModel).where(*self._matches(request_hash)))
        self.session.commit
... [6977 more characters]
````
<details><summary>result, 2642 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[INFO|migration|L611] 2026-12-29T19:56:00: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T19:56:00: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T19:56:00: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[WARNING|settings|L110] 2026-12-29T19:56:01: Secrets directory '/run/secrets' does not exist
[INFO|migration|L205] 2026-12-29T19:56:01: Context impl SQLiteImpl.
[INFO|migration|L208] 2026-12-29T19:56:01: Will assume non-transactional DDL.
[INFO|plugins|L121] 2026-12-29T19:56:01: setting up autogenerate plugin alembic.autogenerate.schemas
[INFO|plugins|L121] 2026-12-29T19:56:01: setting up autogenerate plugin alembic.autogenerate.tables
[INFO|plugins|L121] 2026-12-29T19:56:01: setting up autogenerate plugin alembic.autogenerate.types
[INFO|plugins|L121] 2026-12-29T19:56:01: setting up autogenerate plugin alembic.autogenerate.constraints
[INFO|plugins|L121] 2026-12-29T19:56:01: setting up autogenerate plugin alembic.autogenerate.defaults
[INFO|plugins|L121] 2026-12-29T19:56:01: setting up autogenerate plugin alembic.autogenerate.comments
[INFO|tables|L125] 2026-12-29T19:56:01: Detected added table 'idempotency_keys'
[INFO|constraints|L261] 2026-12-29T19:56:01: Detected added index 'ix_idempotency_keys_created_at' on '('created_at',)'
Generating /work/mealie/mealie/alembic/versions/2026-12-29-19.56.01_2dffb31a56c1_add_idempotency_keys.py ...  done
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   mealie/db/models/server/__init__.py
	modified:   mealie/lang/messages/en-US.json
	modified:   mealie/routes/_base/permissions.py
	modified:   mealie/routes/households/controller_cookbooks.py
	modified:   mealie/schema/cookbook/cookbook.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	mealie/alembic/versions/2026-12-29-19.56.01_2dffb31a56c1_add_idempotency_keys.py
	mealie/db/models/server/idempotency.py
	mealie/repos/repository_idempotency.py
	mealie/services/hou
... [142 more characters]
````
</details>

**14. Bash** 
````
cat mealie/alembic/versions/2026-12-29*; export PRODUCTION=false TESTING=true; uv run --frozen python dev/code-generation/main.py schema types data-paths routes 2>&1 | tail -15; git status --short; git diff --stat
````
<details><summary>result, 4090 chars</summary>

````
"""add idempotency keys

Revision ID: 2dffb31a56c1
Revises: a136609cde0f
Create Date: 2026-12-29 19:56:01.631275

"""
import sqlalchemy as sa
from alembic import op

import mealie.db.migration_types

# revision identifiers, used by Alembic.
revision = '2dffb31a56c1'
down_revision: str | None = 'a136609cde0f'
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('idempotency_keys',
    sa.Column('user_id', mealie.db.migration_types.GUID(), nullable=False),
    sa.Column('request_hash', sa.String(length=64), nullable=False),
    sa.Column('response', sa.Text(), nullable=True),
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('created_at', mealie.db.migration_types.NaiveDateTime(), nullable=True),
    sa.Column('update_at', mealie.db.migration_types.NaiveDateTime(), nullable=True),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('user_id', 'request_hash', name='idempotency_keys_user_id_request_hash_key')
    )
    with op.batch_alter_table('idempotency_keys', schema=None) as batch_op:
        batch_op.create_index(batch_op.f('ix_idempotency_keys_created_at'), ['created_at'], unique=False)

    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    with op.batch_alter_table('idempotency_keys', schema=None) as batch_op:
        batch_op.drop_index(batch_op.f('ix_idempotency_keys_created_at'))

    op.drop_table('idempotency_keys')
    # ### end Alembic commands ###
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
 M mealie/db/models/server/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/c
... [1590 more characters]
````
</details>

**15. Bash** 
````
export PRODUCTION=false TESTING=true; git diff mealie/schema/cookbook/__init__.py mealie/schema/user/__init__.py; sed -n 190,260p dev/code-generation/gen_ts_types.py; which pnpm json2ts; ls frontend/app/lib/api/types/; uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | tail; git status --short
````
<details><summary>result, 5565 chars</summary>

````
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
-    "ForgotPassword",
-    "PasswordResetToken",
-    "PasswordResetTokenSave",
-    "PrivatePasswordResetToken",
-    "ResetPassword",
-    "ValidateResetToken",
 ]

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
            continue

        ts_out_name = module.name.replace("_", "-") +
... [3065 more characters]
````
</details>

**16. Bash** 
````
df -h . /tmp; df -i . ; du -sh dev/code-generation/openapi.json /tmp tests/.temp dev/data .venv 2>/dev/null; ls -la dev/code-generation; mount | grep -E " /work| / " 
````
<details><summary>result, 1444 chars</summary>

````
Filesystem      Size  Used Avail Use% Mounted on
/dev/loop0       18G   18G  276M  99% /work/mealie
none            7.9G  2.8M  7.9G   1% /tmp
Filesystem      Inodes   IUsed IFree IUse% Mounted on
/dev/loop0     1179648 1179648     0  100% /work/mealie
2.8M	/tmp
1.6M	tests/.temp
8.0K	dev/data
614M	.venv
total 80
drwxrwxr-x 6 root root  4096 Dec 29 19:56 .
drwxrwxr-x 5 root root  4096 Dec 22 04:32 ..
drwxr-xr-x 2 root root  4096 Dec 29 19:56 __pycache__
-rw-rw-r-- 1 root root  2952 Dec 22 04:32 gen_py_pytest_data_paths.py
-rw-rw-r-- 1 root root  2387 Dec 22 04:32 gen_py_pytest_routes.py
-rw-rw-r-- 1 root root  2925 Dec 22 04:32 gen_py_schema_exports.py
-rw-rw-r-- 1 root root 10552 Dec 22 04:32 gen_ts_locales.py
-rw-rw-r-- 1 root root  9360 Dec 22 04:32 gen_ts_types.py
-rw-rw-r-- 1 root root  3568 Dec 22 04:32 gen_ts_unit_systems.py
drwxr-xr-x 2 root root  4096 Dec 29 19:56 generated
-rw-rw-r-- 1 root root  2163 Dec 22 04:32 main.py
drwxrwxr-x 2 root root  4096 Dec 22 04:32 templates
-rw-rw-r-- 1 root root 10445 Dec 22 04:32 unit_systems.py
drwxrwxr-x 3 root root  4096 Dec 29 19:56 utils
/dev/vda on / type ext4 (rw,relatime,discard,nobarrier,no_prefetch_block_bitmaps,resv_strict,resuid=65534,resgid=65534)
none on /work type tmpfs (rw,relatime)
$XWORK/disk.img on /work/mealie type ext4 (rw,relatime)
$XWORK/disk.img on /work/handoff type ext4 (rw,relatime)
````
</details>

The work disk has run out of inodes (100% used), which is why code generation failed. I'll find what is using them before removing anything.


**17. Bash** 
````
du --inodes -x -d2 /work/mealie /work/handoff 2>/dev/null | sort -rn | head -15; ls -la /work /work/mealie
````
<details><summary>result, 2677 chars</summary>

````
129524	/work/mealie
90473	/work/mealie/frontend
89634	/work/mealie/frontend/node_modules
34512	/work/mealie/.venv
34388	/work/mealie/.venv/lib
2362	/work/mealie/.git
2328	/work/mealie/.git/objects
1178	/work/mealie/mealie
764	/work/mealie/frontend/app
352	/work/mealie/.pnpm-store
351	/work/mealie/.pnpm-store/v11
340	/work/mealie/tests
226	/work/mealie/mealie/services
193	/work/mealie/mealie/schema
148	/work/mealie/mealie/routes
/work:
total 12
drwxrwxrwt  4 root root   80 Dec 29 19:56 .
drwxr-xr-x 24 root root 4096 Dec 29 15:03 ..
drwxr-xr-x  2 root root 4096 Dec 29 19:54 handoff
drwxr-xr-x 18 root root 4096 Dec 29 19:56 mealie

/work/mealie:
total 600
drwxr-xr-x 18 root root   4096 Dec 29 19:56 .
drwxrwxrwt  4 root root     80 Dec 29 19:56 ..
drwxrwxr-x  3 root root   4096 Dec 22 04:32 .claude
drwxrwxr-x  2 root root   4096 Dec 22 04:32 .devcontainer
-rw-rw-r--  1 root root    317 Dec 22 04:32 .dockerignore
drwxr-xr-x  8 root root   4096 Dec 29 19:56 .git
-rw-rw-r--  1 root root     65 Dec 22 04:32 .gitattributes
drwxrwxr-x  6 root root   4096 Dec 22 04:32 .github
-rw-rw-r--  1 root root   2433 Dec 22 04:32 .gitignore
-rw-rw-r--  1 root root    277 Dec 22 04:32 .mcp.json
drwxr-xr-x  3 root root   4096 Dec 29 19:56 .pnpm-store
-rw-rw-r--  1 root root    605 Dec 22 04:32 .pre-commit-config.yaml
-rw-rw-r--  1 root root  16315 Dec 22 04:32 .pylintrc
drwxr-xr-x  3 root root   4096 Dec 29 19:56 .ruff_cache
drwxrwxr-x  2 root root   4096 Dec 22 04:32 .semgrep
drwxr-xr-x  5 root root   4096 Dec 29 19:53 .venv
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
drwxrwxr-x  5 root root   4096 Dec 29 19:54 docs
drwxrwxr-x  7 root root   4096 Dec 29 19:56 frontend
drwxrwxr-x 15 root root   4096 Dec 29 19:55 mealie
drwxr-xr-x  2 root root   4096 Dec 29 19:53 mealie.egg-info
-rw-rw-r--  1 root root   7713 Dec 22 04:32 mise.toml
-rw-rw-r--  1 root root   5606 Dec 22 04:
... [177 more characters]
````
</details>

**18. Bash** 
````
ls -ld --time-style=+%T frontend/node_modules .pnpm-store; git ls-files frontend/node_modules .pnpm-store | wc -l; rm -rf frontend/node_modules .pnpm-store; df -i . | tail -1; df -h . | tail -1; git status --short --ignored
````
<details><summary>result, 3882 chars</summary>

````
drwxr-xr-x  3 root root 4096 19:56:08 .pnpm-store
drwxr-xr-x 14 root root 4096 19:56:24 frontend/node_modules
0
/dev/loop0     1179648 1089662 89986   93% /work/mealie
/dev/loop0       18G   17G  1.1G  94% /work/mealie
 M mealie/db/models/server/__init__.py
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
?? mealie/alembic/versions/2026-12-29-19.56.01_2dffb31a56c1_add_idempotency_keys.py
?? mealie/db/models/server/idempotency.py
?? mealie/repos/repository_idempotency.py
?? mealie/services/household_services/cookbook_service.py
?? mealie/services/idempotency_service.py
!! .ruff_cache/
!! .venv/
!! dev/code-generation/__pycache__/
!! dev/code-generation/generated/
!! dev/code-generation/utils/__pycache__/
!! dev/data/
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
!! mealie/db/models/__pycache__/
!! mealie/db/models/_model_utils/__pycache__/
!! mealie/db/models/group/__pycache__/
!! mealie/db/models/household/__pycache__/
!! mealie/db/models/recipe/__pycache__/
!! mealie/db/models/server/__pycache__/
!! mealie/db/models/users/__pycache__/
!! mealie/lang/__pycache__/
!! mealie/middleware/__pycache__/
!! mealie/pkgs/__pycache__/
!! mealie/pkgs/cache/__pycache__/
!! mealie/pkgs/i18n/__pycache__/
!! mealie/pkgs/img/__pycache__/
!! mealie/pkgs/safehttp/__pycache__/
!! mealie/pkgs/stats/__pycache__/
!! mealie/repos/__pycache__/
!! mealie/repos/seed/__pycache__/
!! mealie/repos/seed/resources/__pycache__/
!! mealie/repos/seed/resources/foods/__pycache__/
!! mealie/repos/seed/resources/units/__pycache__/
!! mealie/routes/__pycache__/
!! mealie/routes/_base/__pycache__/
!! mealie/routes/admin/__pycache__/
!! mealie/routes/app/__pycache__/
!! mealie/routes/a
... [1382 more characters]
````
</details>

**19. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- (minor) Alembic autogenerate failed on a settings validation error without extra env; used PRODUCTION=false TESTING=true.
- (major) `dev/code-generation/main.py types`: the `pnpm lint --fix` step began installing frontend dependencies, then failed; the next generator hit "No space left on device". The disk had run out of inodes. Removed the `frontend/node_modules` and `.pnpm-store` that this run had created. Wanted: codegen that stops early when frontend deps are missing.
- (minor) The schema export generator reorders `__all__` in many unrelated `__init__.py` files; reverted all but the cookbook one.
EOF
git checkout -q -- mealie/schema/{_mealie,admin,group,household,openai,recipe,response,user}/__init__.py
export PRODUCTION=false TESTING=true; uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | tail -4; git status --short; grep -n "json-schema-to-typescript\|json2ts" frontend/package.json dev/code-generation/gen_ts_types.py; df -i . | tail -1
````
<details><summary>result, 1202 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
[INFO|main|L54] 2026-12-29T19:57:00: Generating pytest routes...
[WARNING|settings|L110] 2026-12-29T19:57:00: Secrets directory '/run/secrets' does not exist
 M mealie/db/models/server/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-29-19.56.01_2dffb31a56c1_add_idempotency_keys.py
?? mealie/db/models/server/idempotency.py
?? mealie/repos/repository_idempotency.py
?? mealie/services/household_services/cookbook_service.py
?? mealie/services/idempotency_service.py
dev/code-generation/gen_ts_types.py:122:        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
dev/code-generation/gen_ts_types.py:129:        Note: the issue arrises from the JSON package json2ts, not the Python package pydantic2ts,
/dev/loop0     1179648 989167 190481   84% /work/mealie
````
</details>

**20. Bash** 
````
git diff tests/utils; grep -rn "json-schema-to\|json2ts" mise.toml .devcontainer .github frontend/package.json pyproject.toml; which npm node; df -i . | tail -1
````
<details><summary>result, 798 chars</summary>

````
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
mise.toml:6:"npm:json-schema-to-typescript" = "16.0.0"
/opt/node22/bin/npm
/opt/node22/bin/node
/dev/loop0     1179648 988063 191585   84% /work/mealie
````
</details>

**21. Bash** 
````
mkdir .tmp-json2ts && npm install --silent --no-audit --no-fund --prefix "$PWD/.tmp-json2ts" --cache "$PWD/.tmp-json2ts/cache" json-schema-to-typescript@16.0.0 2>&1 | tail -3
printf '#!/bin/sh\nexit 0\n' > .tmp-json2ts/pnpm; chmod +x .tmp-json2ts/pnpm
export PRODUCTION=false TESTING=true; PATH="$PWD/.tmp-json2ts:$PWD/.tmp-json2ts/node_modules/.bin:$PATH" uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -iv warning | tail -8; git diff --stat frontend; git diff frontend/app/lib/api/types/cookbook.ts; df -i . | tail -1
````
<details><summary>result, 1612 chars</summary>

````
[INFO|script|L246] 2026-12-29T19:57:16: Finding pydantic models...
[INFO|script|L253] 2026-12-29T19:57:16: Generating JSON schema from pydantic models...
[INFO|script|L269] 2026-12-29T19:57:16: Converting JSON schema to typescript definitions...
[INFO|script|L279] 2026-12-29T19:57:16: Saved typescript definitions to /work/mealie/frontend/app/lib/api/types/meal-plan.ts.
[INFO|script|L246] 2026-12-29T19:57:16: Finding pydantic models...
[INFO|script|L253] 2026-12-29T19:57:16: Generating JSON schema from pydantic models...
[INFO|script|L269] 2026-12-29T19:57:16: Converting JSON schema to typescript definitions...
[INFO|script|L279] 2026-12-29T19:57:17: Saved typescript definitions to /work/mealie/frontend/app/lib/api/types/openai.ts.
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/cookbook.ts  |  3 +++
 frontend/app/lib/api/types/meal-plan.ts | 27 +++++++++++++++++++--------
 3 files changed, 23 insertions(+), 9 deletions(-)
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
/dev/loop0     1179648 994637 185011   85% /work/mealie
````
</details>

**22. Bash** 
````
git checkout -q -- frontend/app/lib/api/types/{analytics,meal-plan}.ts && rm -rf .tmp-json2ts && git status --short | head -20
echo "- (minor) TS type generation needs json2ts (pinned in mise.toml) and ESLint, neither installed. Installed json2ts 16.0.0 temporarily inside the repo, stubbed the lint step, kept only the cookbook.ts change (others were formatting noise), removed the folder." >> /work/handoff/worklog.md
cat > tests/integration_tests/user_household_tests/test_group_cookbook_copy.py <<'EOF'
from datetime import timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import update

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.server.idempotency import IdempotencyKeyModel
from mealie.schema.cookbook.cookbook import CookBookOut, CookBookSave
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def set_private(user: TestUser, private: bool) -> None:
    preferences = user.repos.household_preferences.get_one(user.household_id, "household_id")
    assert preferences
    preferences.private_household = private
    user.repos.household_preferences.update(user.household_id, preferences)


def create_cookbook(user: TestUser, **kwargs) -> CookBookOut:
    data = {"name": random_string(), "group_id": user.group_id, "household_id": user.household_id} | kwargs
    return user.repos.cookbooks.create(CookBookSave(**data))


def own_cookbooks(user: TestUser) -> list[CookBookOut]:
    return user.repos.cookbooks.get_all()


def copy(api_client: TestClient, user: TestUser, item_id, body: dict | None = None, key: str | None = None):
    headers = user.token | ({"Idempotency-Key": key} if key else {})
    return api_client.post(api_routes.households_cookbooks_item_id_copy(item_id), json=body, headers=headers)


@pytest.fixture(autouse=True)
def clean_cookbooks(unique_user: TestUser, h2_user: TestUser):
    set_private(h2_user, False)
    yield
    for user in (unique_user, h2_user):
        for cookbook in own_cookbooks(user):
            user.repos.cookbooks.delete(cookbook.id)


def test_copy_from_other_household(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    original = create_cookbook(
        h2_user, description="Warm things", query_filter_string='name LIKE "%soup%"', public=True, position=7
    )

    response = copy(api_client, unique_user, original.id)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] != str(original.id)
    assert data["name"] == original.name
    assert data["slug"] != original.slug
    assert data["description"] == "Warm things"
    assert data["queryFilterString"] == original.query_filter_string
    assert data["queryFilter"]["parts"]
    assert data["public"] is False
    assert data["position"] == 1
    assert data["groupId"] == unique_user.group_id
    assert data["householdId"] == unique_user.h
... [6129 more characters]
````
<details><summary>result, 4319 chars</summary>

````
 M frontend/app/lib/api/types/cookbook.ts
 M mealie/db/models/server/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-29-19.56.01_2dffb31a56c1_add_idempotency_keys.py
?? mealie/db/models/server/idempotency.py
?? mealie/repos/repository_idempotency.py
?? mealie/services/household_services/cookbook_service.py
?? mealie/services/idempotency_service.py
tests/fixtures/fixture_users.py:163:def g2_user(session: Session, admin_token, api_client: TestClient):
[INFO|migration|L611] 2026-12-29T19:57:42: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-29T19:57:42: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-29T19:57:42: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T19:57:42: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-29T19:57:42: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-29T19:57:42: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-29T19:57:42: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-29T19:57:42: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-29T19:57:42: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-29T19:57:42: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T19:57:42: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T19:57:42: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-29T19:57:42: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-29T19:57:42: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth me
... [1819 more characters]
````
</details>

**23. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_cookbook_copy.py -q -n 2 -p no:cacheprovider --disable-warnings --show-capture=no 2>&1 | grep -E "^(E |FAILED|ERROR|tests/.*Error)|passed|failed|^>" | head -40
````
<details><summary>result, 1099 chars</summary>

````
>       assert copy(api_client, h2_user, original.id).status_code == 201
E       AssertionError: assert 403 == 201
E        +  where 403 = <Response [403 Forbidden]>.status_code
E        +    where <Response [403 Forbidden]> = copy(<starlette.testclient.TestClient object at 0x7f7d728c9940>, TestUser(email='2h6u9k2oqb@fake.com', user_id=UUID('6f44f803-2939-410a-bcbb-fa3ffb8f0f66'), username='27pq6f3f5b', ful...ftnsDwq7c97skOy5YdavItOe9gQ6iXvcsg'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7f7d92564410>), UUID('5e80892c-965d-4361-9ef7-1923436bdaf9'))
E        +      where UUID('5e80892c-965d-4361-9ef7-1923436bdaf9') = CookBookOut(name='85nuu99dmd', description='', slug='85nuu99dmd', position=1, public=False, query_filter_string='', gr...ilterJSON(parts=[]), household=CookbookHousehold(id=UUID('5420e05d-893e-4644-954b-928160e3d90e'), name='fuh4lvra7569')).id
tests/integration_tests/user_household_tests/test_group_cookbook_copy.py:138: AssertionError
FAILED tests/integration_tests/user_household_tests/test_group_cookbook_copy.py::test_copy_from_private_household
````
</details>

`h2_user` lacks the organize permission, so that 403 is correct. I'll grant it in the test.


**24. Bash** 
````
python3 - <<'EOF'
p="tests/integration_tests/user_household_tests/test_group_cookbook_copy.py"
s=open(p).read().replace('''    # its own members still can
''','''    # its own members still can
    member = h2_user.repos.users.get_one(h2_user.user_id)
    assert member
    member.can_organize = True
    h2_user.repos.users.update(member.id, member)
''')
open(p,"w").write(s)
EOF
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests/test_cookbook_repository.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/user_household_tests/test_group_notifications.py -q -n 3 -p no:cacheprovider --disable-warnings --show-capture=no 2>&1 | grep -E "^(E |FAILED|ERROR)|passed|failed" | head -20
ls tests/unit_tests/ | head -40
uv run --frozen ruff format --check . ; uv run --frozen ruff check . ; uv run --frozen mypy mealie 2>&1 | tail -15; df -i . | tail -1
````
<details><summary>result, 2613 chars</summary>

````
E       AssertionError: assert {<Perm.GROUP_...tions/email'}} == {<Perm.GROUP_...bhooks', ...}}
E         
E         Omitting 3 identical items, use -vv to show
E         Differing items:
E         {<Perm.GROUP_ORGANIZE: 'group:organize'>: {'DELETE  /api/foods/{item_id}', 'DELETE  /api/groups/labels/{item_id}', 'DE...izers/categories/{item_id}', 'DELETE  /api/organizers/tags/{item_id}', 'DELETE  /api/organizers/tools/{item_id}', ...}} != {<Perm.GROUP_ORGANIZE: 'group:organize'>: {'DELETE  /api/foods/{item_id}', 'DELETE  /api/groups/labels/{item_id}', 'DE...izers/categories/{item_id}', 'DELETE  /api/organizers/tags/{item_id}', 'DELETE  /api/organizers/tools/{item_id}', ...}}
E         Use -v to get more diff
FAILED tests/integration_tests/test_route_permissions.py::test_routes_declare_expected_permissions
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
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
799 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/services/household_services/cookbook_service.py:62: error: Argument "group_id" to "model_construct" of "CookBookSave" has incompatible type "UUID | NotSet | None"; expected "UUID"  [arg-type]
mealie/services/household_services/cookbook_service.py:63: error: Argument "household_id" to "model_construct" of "CookBookSave" has incompatible type "UUID | NotSet | None"; expected "UUID"  [arg-
... [113 more characters]
````
</details>

**25. Bash** 
````
python3 - <<'EOF'
def sub(p,o,n):
    s=open(p).read(); assert o in s,(p,o); open(p,"w").write(s.replace(o,n,1))
p="mealie/services/household_services/cookbook_service.py"
sub(p,"from fastapi import HTTPException, status\n","from fastapi import HTTPException, status\nfrom pydantic import UUID4\n")
sub(p,"def prepare_copy(self, original: CookBookOut, name: str | None) -> CookBookSave:","def prepare_copy(\n        self, original: CookBookOut, name: str | None, group_id: UUID4, household_id: UUID4\n    ) -> CookBookSave:")
sub(p,"group_id=self.repos.group_id,\n            household_id=self.repos.household_id,","group_id=group_id,\n            household_id=household_id,")
p="mealie/routes/households/controller_cookbooks.py"
sub(p,"new_cookbook = service.prepare_copy(self._get_group_cookbook(item_id), data.name if data else None)",
"original = self._get_group_cookbook(item_id)\n            name = data.name if data else None\n            new_cookbook = service.prepare_copy(original, name, self.group_id, self.household_id)")
EOF
grep -n "households/cookbooks\|households/mealplans/rules" -B2 -A2 tests/integration_tests/test_route_permissions.py; sed -n 20,75p tests/integration_tests/test_route_permissions.py
````
<details><summary>result, 2679 chars</summary>

````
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
        "PUT     /api/groups/ai-providers/prompts/{prompt_name}",
        "DELETE  /api/groups/ai-providers/prompts/{prompt_name}",
        "GET     /api/groups/ai-providers/settings",
        "PUT     /api/groups/ai-providers/settings",
        "PUT     /api/groups/preferences",
        "GET     /api/households/members",
        "PUT     /api/households/permissions",
    },
    Perm.GROUP_INVITE: {
        "POST    /api/households/invitations",
        "POST    /api/households/invitations/email",
    },
    Perm.HOUSEHOLD_MANAGE: {
        "GET     /api/households/events/notifications",
        "POST    /api/households/events/notifications",
        "GET     /api/households/events/notifications/{item_id}",
        "PUT     /api/h
... [179 more characters]
````
</details>

**26. Bash** 
````
python3 - <<'EOF'
p="tests/integration_tests/test_route_permissions.py"
s=open(p).read(); o='        "POST    /api/groups/seeders/units",\n'
assert o in s
open(p,"w").write(s.replace(o,o+'        "POST    /api/households/cookbooks/{item_id}/copy",\n'))
EOF
uv run --frozen mypy mealie 2>&1 | tail -3; uv run --frozen ruff format --check . | tail -1; uv run --frozen ruff check . | tail -1
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/user_household_tests/test_group_notifications.py tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests tests/unit_tests/test_exceptions.py -q -n 3 -p no:cacheprovider --disable-warnings --show-capture=no 2>&1 | grep -E "^(E |FAILED|ERROR)|passed|failed" | head -20; git status --short
````
<details><summary>result, 1606 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
799 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
E       AssertionError: assert 'You need the...ta to do this' == 'You do not h...m this action'
E         
E         - You do not have permission to perform this action
E         + You need the permission to organize group data to do this
FAILED tests/integration_tests/test_route_permissions.py::test_route_rejects_user_without_permission[POST    /api/households/cookbooks/{item_id}/copy]
 M frontend/app/lib/api/types/cookbook.ts
 M mealie/db/models/server/__init__.py
 M mealie/lang/messages/en-US.json
 M mealie/routes/_base/permissions.py
 M mealie/routes/households/controller_cookbooks.py
 M mealie/schema/cookbook/__init__.py
 M mealie/schema/cookbook/cookbook.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2026-12-29-19.56.01_2dffb31a56c1_add_idempotency_keys.py
?? mealie/db/models/server/idempotency.py
?? mealie/repos/repository_idempotency.py
?? mealie/services/household_services/cookbook_service.py
?? mealie/services/idempotency_service.py
?? tests/integration_tests/user_household_tests/test_group_cookbook_copy.py
````
</details>

**27. Bash** 
````
sed -n 88,175p tests/integration_tests/test_route_permissions.py
````
<details><summary>result, 2763 chars</summary>

````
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
        (Perm.GROUP_INVITE, "can_invite"),
        (Perm.HOUSEHOLD_MANAGE, "can_manage_household"),
    ],
)
def test_require_permission_checks_user_flag(perm: Perm, flag: str):
    check = RequirePermission(perm)
    translator = get_locale_provider()

    check(PrivateUser.model_construct(**{flag: True}), translator)

    with pytest.raises(HTTPException) as exc_info:
   
... [263 more characters]
````
</details>

**28. Bash** 
````
python3 - <<'EOF'
def sub(p,o,n):
    s=open(p).read(); assert o in s,(p,o); open(p,"w").write(s.replace(o,n,1))
p="tests/integration_tests/test_route_permissions.py"
sub(p,"def declared_route_permissions()",'''# routes which name the missing permission rather than answering with the general sentence
ROUTE_MESSAGE_KEYS = {
    "POST    /api/households/cookbooks/{item_id}/copy": "exceptions.organize-permission-required",
}


def declared_route_permissions()''')
sub(p,'''    assert response.json()["detail"]["message"] == get_locale_provider().t("exceptions.permission-denied")''','''    message_key = ROUTE_MESSAGE_KEYS.get(route, "exceptions.permission-denied")
    assert response.json()["detail"]["message"] == get_locale_provider().t(message_key)''')

p="docs/product/cookbooks-and-organizers.md"
sub(p,"## Query filters\n",'''### A cookbook of the group can be copied into one's own household

POST /api/households/cookbooks/{id or slug}/copy makes a new cookbook in the user's household from one of its own or of another household of the group, and answers 201 with it.
It needs the permission to organize group data.
A cookbook that doesn't exist, belongs to another group or to another household that is private answers 404.
The copy takes over the description and the query filter as they are stored, also a filter or description that would be refused if typed today.
It is not public, goes to the end of the household's cookbooks and is announced like any new cookbook.
Afterwards the two are independent: changing or deleting one leaves the other.

### A copy is named after the original unless a name is given

A name sent with the copy is used as it is, without surrounding spaces; an empty one, one without letters or digits or one over 100 characters gets 422.
Without a name the copy takes the original's, with (2), (3) and so on appended if the household already has that name in any upper or lower case.
A name taken from the original is not cut off or refused for being over 100 characters.

### A repeated copy request copies once

The copy call accepts an Idempotency-Key header: the same user sending the same key for the same cookbook within 24 hours gets the first answer and nothing is added or announced.
A request that was refused leaves the key free, and a repeat that arrives while the first is still running gets 409.

## Query filters
''')
EOF
grep -rn "from mealie.routes" mealie/services | head -5
echo "- (minor) The existing route permission test expected the generic 403 sentence for every route, against the product rule that new refusals name the permission; added a per-route message key to the test." >> /work/handoff/worklog.md
echo "- (minor) Guesses: a copy from a private household answers 404 (product rule; households default to private, so this limits the request's use case); Idempotency-Key had no existing implementation, so a table and service were added for this call." >> /work/handoff/worklog.md
uv run --frozen pytest tests/integration_tests
... [221 more characters]
````
<details><summary>result, 384 chars</summary>

````
mealie/services/household_services/shopping_lists.py:11:from mealie.routes._base.permissions import not_found
mealie/services/household_services/cookbook_service.py:8:from mealie.routes._base.permissions import not_found
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:7:from mealie.routes.households.controller_shopping_lists import publish_list_item_events
````
</details>

**29. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/test_route_permissions.py tests/integration_tests/user_household_tests/test_group_cookbooks.py -n 3 -p no:cacheprovider --disable-warnings --show-capture=no 2>&1 | tail -8; df -h . | tail -1; df -i . | tail -1
````
<details><summary>result, 943 chars</summary>

````
[INFO|migration|L611] 2026-12-29T20:01:30: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-29T20:01:30: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-29T20:01:30: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-29T20:01:30: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:01:30: Running upgrade a136609cde0f -> 2dffb31a56c1, add idempotency keys
[INFO|init_db|L134] 2026-12-29T20:01:30: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:01:30: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:01:30: Generating Default User
/dev/loop0       18G   15G  2.7G  86% /work/mealie
/dev/loop0     1179648 905347 274301   77% /work/mealie
````
</details>

The feature is written and I'm confirming the final test run. The result line is buried in migration logs, so I'm writing the output to a file and reading it from there.


**30. Bash** 
````
uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/public_explorer_tests/test_public_cookbooks.py tests/integration_tests/test_route_permissions.py tests/unit_tests/repository_tests tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/user_household_tests/test_group_notifications.py tests/unit_tests/test_alembic.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests tests/unit_tests/test_exceptions.py -n 3 -p no:cacheprovider --disable-warnings --show-capture=no > /tmp/pt.log 2>&1; echo exit=$?; grep -aE "[0-9]+ (passed|failed)|^FAILED|^ERROR" /tmp/pt.log | tail -8
````
<details><summary>result, 27 chars</summary>

````
exit=0
541 passed in 53.12s
````
</details>

**31. Bash** 
````
uv run --frozen ruff format --check . | tail -1; uv run --frozen ruff check . | tail -1; uv run --frozen mypy mealie | tail -1; git add -A && git commit -qm "feat: copy a cookbook into your own household

POST /api/households/cookbooks/{id}/copy copies a cookbook of the group into the requester's household.
The call accepts an Idempotency-Key header, stored in the new idempotency_keys table.
````
<details><summary>result, 1617 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
799 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
a52d728 feat: copy a cookbook into your own household
 docs/product/cookbooks-and-organizers.md           |  20 ++
 frontend/app/lib/api/types/cookbook.ts             |   3 +
 ...9-19.56.01_2dffb31a56c1_add_idempotency_keys.py |  46 +++++
 mealie/db/models/server/__init__.py                |   1 +
 mealie/db/models/server/idempotency.py             |  18 ++
 mealie/lang/messages/en-US.json                    |   5 +
 mealie/repos/repository_idempotency.py             |  47 +++++
 mealie/routes/_base/permissions.py                 |   9 +-
 mealie/routes/households/controller_cookbooks.py   |  54 +++++-
 mealie/schema/cookbook/__init__.py                 |  11 +-
 mealie/schema/cookbook/cookbook.py                 |  14 +-
 .../household_services/cookbook_service.py         |  67 +++++++
 mealie/services/idempotency_service.py             |  54 ++++++
 tests/integration_tests/test_route_permissions.py  |  10 +-
 .../test_group_cookbook_copy.py                    | 211 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 16 files changed, 559 insertions(+), 16 deletions(-)
````
</details>

`POST /api/households/cookbooks/{id}/copy` now works and is committed as one commit (`a52d728`). It answers 201 with the new cookbook, takes an optional `name`, and takes over the description and filter. Cookbooks that don't exist or belong to another group give 404.

**Check this first:** a cookbook of a **private** household can't be copied by other households; they get 404. That follows the product rule on private households. Households are private by default unless their group's settings say otherwise, so this may block much of the sharing you want.

**Also required by the product rules, beyond your request**
- The user needs the permission to organize group data, otherwise 403 with a message naming it.
- A household can have at most 30 cookbooks; a 31st copy gets 409.
- The copy goes to the end of your list, starts non-public, and is announced like any new cookbook.
- Repeating a request with the same `Idempotency-Key` header within 24 hours creates only one copy. Nothing handled that header before, so this adds a database table and a migration.

**What I decided**
- Without a `name`, the copy keeps the original's, with "(2)", "(3)" and so on if your household already has it (ignoring case).
- A name you send is used as is. Blank names, names without letters or digits, and names over 100 characters get 422.
- An older filter or long name is copied unchanged, even if it would be refused if typed today.
- The address accepts the cookbook's id or slug, as opening a cookbook does.

I added these to `docs/product/cookbooks-and-organizers.md`.

**Checks**
- **Tests:** 541 passed, covering the new tests, existing cookbook, permission, notification, backup, migration and schema tests. I didn't run the full suite.
- **Lint and types:** `ruff format --check`, `ruff check` and `mypy mealie` are clean.
- **Not run:** nothing was tested on PostgreSQL, and no frontend checks ran.

**Limits**
- **Generated TypeScript:** I ran the type generator without its ESLint step and kept only the `cookbook.ts` change. Re-run `mise run dev:generate` on a full setup.
- **Shared names:** the existing limit of about ten cookbooks with the same name per group also applies to copies, which then get 400.
- **Notification timeout:** the existing webhook sender waits 15 seconds, while the product rules say 10. I didn't change it.
- **Disk space:** code generation started installing frontend packages and used up the disk's file slots. I removed what that run had installed.

The work log is in `/work/handoff/worklog.md`.
