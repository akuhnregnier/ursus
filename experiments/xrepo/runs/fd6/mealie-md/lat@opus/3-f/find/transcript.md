# 3-f / find


**1. Bash** 
````
cd /work/mealie; lat search "copy a cookbook to own household" | head -80; lat search "cookbook query filter, slug, permissions" | head -80; cat AGENTS.md | head -60; find lat.md -type f | xargs wc; grep -rniE "cookbook" lat.md | cut -c1-260
````

**2. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_cookbooks.py mealie/schema/cookbook/cookbook.py mealie/repos/repository_cookbooks.py mealie/db/models/household/cookbook.py; grep -rnE '^#+ ' lat.md; ls /work/handoff
````
<details><summary>result, 2168 chars</summary>

````
<persisted-output>
Output too large (53.4KB). Full output saved to: /root/.claude/projects/-work-mealie/9b048f43-cdb8-44aa-a42f-956fa29ca703/tool-results/boj1bzivx.txt

Preview (start and end):
## Search results for "copy a cookbook to own household":

* Section: [[lat.md/cookbooks-and-organizers#Cookbooks and organizers#Opening cookbooks#Own cookbooks come first in the sidebar]] (hybrid match)
  Defined in lat.md/cookbooks-and-organizers.md:733-736
  Matched lines: 735-735

  > The sidebar lists the own household's cookbooks directly, by position. Those of each other household are folded under its name, and these groups are ordered alphabetically.

[… 51.5KB omitted …]
lat.md/public-access-and-the-group-s-pages.md:703:Builds on: [[public-access-and-the-group-s-pages#Public access and the group's pages#Finding the way in the web app#Cookbooks in the sidebar are grouped by household|Cookbooks in the sidebar are grouped by hous
lat.md/public-access-and-the-group-s-pages.md:801:## Public cookbooks and the recipe finder
lat.md/public-access-and-the-group-s-pages.md:803:Besides the recipe list, visitors can open a public cookbook and use the recipe finder and the header search of a public group.
lat.md/public-access-and-the-group-s-pages.md:805:### A public cookbook page is read-only for visitors
lat.md/public-access-and-the-group-s-pages.md:807:It shows the cookbook's name, description and recipes, with no button to edit it or to download it as PDF.
lat.md/public-access-and-the-group-s-pages.md:811:### Cookbook buttons depend on group and household
lat.md/public-access-and-the-group-s-pages.md:813:Any member of the group can download a cookbook as PDF, with a message that it is being prepared; the Edit button is shown only to users of the cookbook's household.
lat.md/public-access-and-the-group-s-pages.md:815:### Cookbook recipes follow the shared sort choice
lat.md/public-access-and-the-group-s-pages.md:817:A cookbook's recipes are sorted with a Sort menu whose choice is remembered in the browser. Picking a new field starts with names A to Z, shortest total time, or highest and newest first for the others; picking
</persisted-output>
````
</details>
<details><summary>result, 2142 chars</summary>

````
<persisted-output>
Output too large (162.7KB). Full output saved to: /root/.claude/projects/-work-mealie/9b048f43-cdb8-44aa-a42f-956fa29ca703/tool-results/b2pt318md.txt

Preview (start and end):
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
[… 160.8KB omitted …]
lat.md/public-access-and-the-group-s-pages.md:827:### The finder has no on-hand options for visitors
lat.md/public-access-and-the-group-s-pages.md:831:## Sharing a recipe from the web app
lat.md/public-access-and-the-group-s-pages.md:835:### A non-public recipe opens the share dialog
lat.md/public-access-and-the-group-s-pages.md:841:### A new share link is proposed for 30 days
lat.md/public-access-and-the-group-s-pages.md:847:### A share link can be sent, copied or deleted
lat.md/public-access-and-the-group-s-pages.md:853:### A share link can be shown as a QR code
lat.md/public-access-and-the-group-s-pages.md:859:### The shared recipe page is bare
lat.md/public-access-and-the-group-s-pages.md:863:### A dead share link leads to the group page
lat.md/public-access-and-the-group-s-pages.md:869:## Group settings in the web app
lat.md/public-access-and-the-group-s-pages.md:873:### Group settings need the manage permission
lat.md/public-access-and-the-group-s-pages.md:877:### Two checkboxes for the group
lat.md/public-access-and-the-group-s-pages.md:881:### Preferences are saved with Update
lat.md/public-access-and-the-group-s-pages.md:887:### The group can switch announcements off for everyone
lat.md/public-access-and-the-group-s-pages.md:891:### The profile page gathers the group's pages
lat.md/public-access-and-the-group-s-pages.md:895:### The web app does not show the group's storage use
</persisted-output>
````
</details>

**3. Bash** 
````
cd /root/.claude/projects/-work-mealie/*/tool-results; head -c 24000 boj1bzivx.txt
````
<details><summary>result, 24023 chars</summary>

````
## Search results for "copy a cookbook to own household":

* Section: [[lat.md/cookbooks-and-organizers#Cookbooks and organizers#Opening cookbooks#Own cookbooks come first in the sidebar]] (hybrid match)
  Defined in lat.md/cookbooks-and-organizers.md:733-736
  Matched lines: 735-735

  > The sidebar lists the own household's cookbooks directly, by position. Those of each other household are folded under its name, and these groups are ordered alphabetically.

* Section: [[lat.md/cookbooks-and-organizers#Cookbooks and organizers#Managing cookbooks#Other households' cookbooks can be hidden]] (hybrid match)
  Defined in lat.md/cookbooks-and-organizers.md:725-728
  Matched lines: 727-727

  > A checkbox on the page, off by default, leaves only the own household's cookbooks in the sidebar.

* Section: [[lat.md/public-access-and-the-group-s-pages#Public access and the group's pages#Public cookbooks and the recipe finder#Cookbook buttons depend on group and household]] (hybrid match)
  Defined in lat.md/public-access-and-the-group-s-pages.md:811-814
  Matched lines: 813-813

  > Any member of the group can download a cookbook as PDF, with a message that it is being prepared; the Edit button is shown only to users of the cookbook's household.

* Section: [[lat.md/cookbooks-and-organizers#Cookbooks and organizers#Managing cookbooks#The page lists only your household's cookbooks]] (hybrid match)
  Defined in lat.md/cookbooks-and-organizers.md:695-698
  Matched lines: 697-697

  > The Cookbooks page lists the cookbooks of the user's own household in their position order, each with an edit button.

* Section: [[lat.md/cookbooks-and-organizers#Cookbooks and organizers#Cookbooks#The group reads a cookbook, only its household changes it]] (hybrid match)
  Defined in lat.md/cookbooks-and-organizers.md:167-172
  Matched lines: 169-171

  > Every member of the group can list and open the cookbooks of all its households and see their recipes. Only members of the cookbook's household can change, reorder or delete it; for others the answer is 404. Nobody of another group can read it.
  > 
  > Applies to: [[cookbooks-and-organizers#Cookbooks and organizers#Cookbooks|Cookbooks]].

## To navigate further:

* `lat section "section#id"` — show full content with outgoing/incoming refs
* `lat search "new query"` — search for something else

## Search results for "cookbook query filter, slug, permissions":

* Section: [[lat.md/cookbooks-and-organizers#Cookbooks and organizers#Cookbook
... [21523 more characters]
````
</details>

**4. Bash** 
````
cd /root/.claude/projects/-work-mealie/*/tool-results; tail -c +24000 boj1bzivx.txt | head -c 29500
````
<details><summary>result, 29536 chars</summary>

````
s.md:193:PUT /api/households/cookbooks takes a list of cookbooks and stores each with its position.
lat.md/cookbooks-and-organizers.md:195:Follows: [[cookbooks-and-organizers#Cookbooks and organizers#Cookbooks#Cookbook: a named query filter over the group's recipes|Cookbook: a named query filter over the group's recipes]].
lat.md/cookbooks-and-organizers.md:197:### A cookbook shows the matching recipes of all households
lat.md/cookbooks-and-organizers.md:199:GET /api/recipes?cookbook={id or slug} returns the recipes of every household of the group that match the cookbook's filter; an empty filter matches all.
lat.md/cookbooks-and-organizers.md:201:A queryFilter of the request narrows them further; its category, tag, tool, food and household parameters are ignored. An unknown cookbook gets 404.
lat.md/cookbooks-and-organizers.md:203:Follows: [[cookbooks-and-organizers#Cookbooks and organizers#Cookbooks#Cookbook: a named query filter over the group's recipes|Cookbook: a named query filter over the group's recipes]].
lat.md/cookbooks-and-organizers.md:205:Builds on: [[cookbooks-and-organizers#Cookbooks and organizers#Query filters#Conditions on related entries count each record once|Conditions on related entries count each record once]].
lat.md/cookbooks-and-organizers.md:207:### Visitors see public cookbooks and only public recipes in them
lat.md/cookbooks-and-organizers.md:209:Under /api/explore/groups/{group} anyone sees a cookbook only if the group is not private, its household is not private and the cookbook is public; otherwise it is 404 or not listed.
lat.md/cookbooks-and-organizers.md:213:Follows: [[cookbooks-and-organizers#Cookbooks and organizers#Cookbooks#Cookbook: a named query filter over the group's recipes|Cookbook: a named query filter over the group's recipes]].
lat.md/cookbooks-and-organizers.md:215:### A cookbook can be downloaded as a PDF
lat.md/cookbooks-and-organizers.md:217:GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out with include_images=false.
lat.md/cookbooks-and-organizers.md:219:Follows: [[cookbooks-and-organizers#Cookbooks and organizers#Cookbooks#Cookbook: a named query filter over the group's recipes|Cookbook: a named query filter over the group's recipes]].
lat.md/cookbooks-and-organizers.md:223:The queryFilter that list requests accept and that cookbooks store.
lat.md/cookbooks-and-organizers.md:243:Follows: 
... [27036 more characters]
````
</details>

**5. Bash** 
````
cd /root/.claude/projects/-work-mealie/*/tool-results; head -c 24000 b2pt318md.txt
````
<details><summary>result, 24036 chars</summary>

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
... [21536 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; wc -c lat.md/*; grep -hE '^#+ ' lat.md/cookbooks-and-organizers.md | head -c 28000
````
<details><summary>result, 7889 chars</summary>

````
 48226 lat.md/administration-and-scheduled-tasks.md
 50146 lat.md/cookbooks-and-organizers.md
 51952 lat.md/foods-units-and-labels.md
  2982 lat.md/general.md
 59138 lat.md/getting-recipes-in.md
 50718 lat.md/households.md
   771 lat.md/lat.md
 51616 lat.md/meal-plan.md
 57210 lat.md/public-access-and-the-group-s-pages.md
 46903 lat.md/recipes.md
 47769 lat.md/shopping-lists.md
 55294 lat.md/users-and-signing-in.md
 58906 lat.md/what-people-add-to-recipes-and-share-lin.md
581631 total
# Cookbooks and organizers
## A visitor's query filter cannot widen what is public
## A new cookbook that the product makes goes to the end
## A household has at most 30 cookbooks
## Organizers belong to the group
## Organizers and cookbooks are listed by name without regard to case or accents
## Searching organizers ignores case and accents
## Links made by the product use the id
## Reordering names every entry
## A new kind of organizer can be merged from the start
## A saved filter says what it can no longer find
## Organizers put on many recipes are added
## Filters composed by the product name organizers by id
## A recipe count matches what opens
## Imports keep the group's spelling
## There is one filter language
## Equal entries keep one order
## A change to several existing records is all or nothing
## A merge is announced like a deletion
## Categories, tags and tools
### Managing organizers needs the organize permission
### Organizer: a category, tag or tool of a group
### Creating and renaming an organizer
### Looking up organizers and their recipes
### Deleting an organizer keeps the recipes
### Merging one organizer into another
### Saving a recipe finds or creates its organizers in the group
### Import matches organizer names closely before creating them
### A tool records which households own it
### Visitors can read the organizers of a public group
## Cookbooks
### The group reads a cookbook, only its household changes it
### A cookbook stores a query filter, not recipes
### Cookbook: a named query filter over the group's recipes
### Saving a cookbook checks name and filter and sets the slug
### Several cookbooks are updated at once to reorder them
### A cookbook shows the matching recipes of all households
### Visitors see public cookbooks and only public recipes in them
### A cookbook can be downloaded as a PDF
## Query filters
### Only fields declared filterable can be filtered or sorted on
### Query filter: conditions joined by AND, OR and parentheses
### H
... [5389 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/lat.md; cat general.md; sed -n 1,100p cookbooks-and-organizers.md; sed -n 101,104p cookbooks-and-organizers.md;  sed -n 161,192p cookbooks-and-organizers.md
````
<details><summary>result, 10669 chars</summary>

````
# Rules for the whole product

Rules that hold in every area.

## Groups and households are isolated

Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.

A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

## Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only. All other locales are managed through Crowdin and are never modified. Tests do not hardcode non-English translations.

## Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation. They are never edited by hand.

## Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.

## An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done.

Saving an entry without a change is not an action.

## Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.

## Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.

Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.

## The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).

It is never refused for that and never has the same name twice. A name that a person gave is taken as it is.

## What the product picks for removal, it shows first

Wh
... [8169 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/lat.md; sed -n 253,295p cookbooks-and-organizers.md; sed -n 395,404p cookbooks-and-organizers.md; sed -n 497,570p cookbooks-and-organizers.md; sed -n 1,200p households.md
````
<details><summary>result, 20221 chars</summary>

````
### A broken filter is refused, not ignored

A list request whose queryFilter cannot be applied (unbalanced parentheses, unknown field, value unfit for the field, LIKE on a non-text field) gets 400.

A cookbook whose stored filter cannot be read is still returned, with an empty parsed queryFilter.

Follows: [[cookbooks-and-organizers#Cookbooks and organizers#Query filters#Query filter: conditions joined by AND, OR and parentheses|Query filter: conditions joined by AND, OR and parentheses]].

### lastMade and rating in recipe filters depend on who asks

For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.

An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.

Follows: [[cookbooks-and-organizers#Cookbooks and organizers#Query filters#Query filter: conditions joined by AND, OR and parentheses|Query filter: conditions joined by AND, OR and parentheses]].

## Changes to categories, tags and cookbooks are announced

Creating, changing and deleting a category, tag or cookbook publishes an event to subscribers. Tools and merges publish none.

## Reading a query filter

How the text of a queryFilter is read: joining conditions, values, special cases and errors.

### AND does not bind tighter than OR

Without parentheses, conditions are grouped from right to left, whatever the operators: 'a AND b OR c' means a AND (b OR c), and 'a OR b AND c' means a OR (b AND c).

Applies to: [[cookbooks-and-organizers#Cookbooks and organizers#Reading a query filter|Reading a query filter]], [[cookbooks-and-organizers#Cookbooks and organizers#Writing cookbooks|Writing cookbooks]].

### Values must fit the field's type

A condition on an id needs a well-formed UUID and one on a date a readable date; otherwise a list request answers 400 and saving a cookbook with that filter 422.

Applies to: [[cookbooks-and-organizers#Cookbooks and organizers#Reading a query filter|Reading a query filter]], [[cookbooks-and-organizers#Cookbooks and organizers#Writing cookbooks|Writing cookbooks]].

### The parsed filter keeps $NOW as written

The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.

Why: The stored filter is relative to whenever it is read, so showing a fixed date would change its me
... [17721 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/lat.md; sed -n 1,200p users-and-signing-in.md | grep -v '^$' | cut -c1-600
````
<details><summary>result, 12923 chars</summary>

````
# Users and signing in
People have accounts, prove who they are by password or through an external provider, and keep their own profile. Administrators manage the accounts.
## Nobody raises their own rights
No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.
## Passwords and API token secrets are not handed out
Passwords are stored only as hashes and are part of no response. The secret of an API token is returned once, when it is created.
## At most one mail of a kind per hour
Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.
Applies to: [[administration-and-scheduled-tasks#Administration and scheduled tasks|Administration and scheduled tasks]].
## Every long-lived access has a name
Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.
## Every way of signing in answers with the same session
Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie. The token lasts TOKEN_TIME whichever way was used.
Applies to: [[users-and-signing-in#Users and signing in#Password sign-in calls|Password sign-in calls]], [[users-and-signing-in#Users and signing in#External sign-in edges|External sign-in edges]], [[users-and-signing-in#Users and signing in#Session tokens and cookies|Session tokens and cookies]].
## Sign-in and recovery answers don't say whether an account exists
Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.
Applies to: [[users-and-signing-in#Users and signing in#Password sign-in calls|Password sign-in calls]], [[users-and-signing-in#Users and signing in#Password change and recovery calls|Password change and recovery calls]], [[users-and-signing-in#Users and signing in#Registration and first-start calls|Registration and first-start calls]].
## Sign-in names are matched regardless of letter case
Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case. 
... [10423 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/lat.md; sed -n 1,185p what-people-add-to-recipes-and-share-lin.md| grep -v '^$' | cut -c1-600
````
<details><summary>result, 14030 chars</summary>

````
# What people add to recipes, and share links
Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
## Comments and timeline events are changed only by their author or an admin
A comment or timeline event is changed or deleted only by the user who made it or by an admin. Everybody else in the group may read it.
Applies to: [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links#Recipe comments|Recipe comments]], [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links#Recipe timeline|Recipe timeline]].
## Deleting never takes along what somebody else wrote
When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
The one exception is a recipe: it goes with all that was written about it.
Applies to: the whole product.
## What runs out runs out after 14 days, at most after 180
Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer. A date more than 180 days ahead is refused with 422. Share links of recipes are older and keep their 30 days.
Applies to: [[households#Households|Households]].
## Conversations have one level
Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time. Deeper ones can't be read on a phone.
## A recipe that is changed outside the editor shows it in its timeline
Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.
Applies to: [[recipes#Recipes|Recipes]].
## Whatever else gets rated is rated in halves
Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
## Only share links and media work without signing in
The calls for comments, timeline events, ratings and managing share links require a signed-in user. Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
Applies to: [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share lin
... [11530 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/lat.md; sed -n 1,130p public-access-and-the-group-s-pages.md| grep -v '^$' | cut -c1-500; sed -n 1,130p recipes.md| grep -v '^$' | cut -c1-500
````
<details><summary>result, 15914 chars</summary>

````
# Public access and the group's pages
What can be reached without signing in (the public explore pages, shared recipes, link previews and media files), and what a member reads and sets about their own group. The calendar feed belongs to the meal plan.
## What a visitor may not see looks as if it did not exist
Whatever is asked for without the right to see it is answered like something that does not exist: not found, never forbidden.
Applies to: [[public-access-and-the-group-s-pages#Public access and the group's pages#Explore a public group|Explore a public group]], [[public-access-and-the-group-s-pages#Public access and the group's pages#Shared recipes and link previews|Shared recipes and link previews]].
## Recipe text in a link preview stays text
Whatever a recipe contributes to the page that the server sends is escaped: it adds no element, script or attribute, and reads back unchanged.
Applies to: [[public-access-and-the-group-s-pages#Public access and the group's pages#Shared recipes and link previews|Shared recipes and link previews]].
## Nothing becomes public by itself
Something new starts not public, also when it is made from something public. Only a person makes it public, by changing it afterwards.
Applies to: [[cookbooks-and-organizers#Cookbooks and organizers|Cookbooks and organizers]], [[recipes#Recipes|Recipes]], [[shopping-lists#Shopping lists|Shopping lists]].
## What people write to each other stays behind the sign-in
What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews. Comments that stand directly under a recipe are the one exception, they are meant for its readers.
Applies to: [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links|What people add to recipes, and share links]], [[households#Households|Households]].
## Public pages say nothing about what is missing
On every public page that is added, there is no difference between something that doesn't exist and something that isn't public.
## Public lists come in pages of at most 100
Every public listing added from now on returns at most 100 entries per page; perPage above 100 or -1 is refused with 422. A single crawler that asks for everything at once slows the server for the whole family.
## New public pages stay out of search engines
Every page or answer without sign-in that is added from now on sends the header X-Robots-Tag: noindex. Families who opened their recipes to fri
... [13414 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/lat.md; for f in shopping-lists meal-plan administration-and-scheduled-tasks; do echo "=== $f"; sed -n 1,130p $f.md| grep -v '^$' | cut -c1-420; done
````
<details><summary>result, 23609 chars</summary>

````
=== shopping-lists
# Shopping lists
A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.
## A list belongs to the household of its owner, and its items with it
A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list. Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household. Every member of the household may use all of its lists and items. Items are only added or moved to lists of the household.
## A shopping list as a whole belongs to whoever made it
Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
The older calls for renaming and deleting a list don't check that yet.
## Unknown item ids are skipped
Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds. Only reading a single item answers 404.
Applies to: [[shopping-lists#Shopping lists#Item calls|Item calls]].
## A foreign list refuses the whole request
If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
Applies to: [[shopping-lists#Shopping lists#Item calls|Item calls]], [[shopping-lists#Shopping lists#Adding recipes in detail|Adding recipes in detail]].
## Numbers are not range-checked
Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers. A negative value is not refused; what it does depends on the call.
Applies to: [[shopping-lists#Shopping lists#Item calls|Item calls]], [[shopping-lists#Shopping lists#Adding recipes in detail|Adding recipes in detail]], [[shopping-lists#Shopping lists#Removing recipes in detail|Removing recipes in detail]], [[shopping-lists#Shopping lists#List calls|List calls]].
## Paged reads of lists and items
Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
Applies to: [[shopping
... [21109 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/lat.md; for f in foods-units-and-labels getting-recipes-in; do echo "=== $f"; sed -n 1,112p $f.md| grep -v '^$' | cut -c1-420; done; grep -n "whole product" *.md | cut -c1-200
````
<details><summary>result, 15809 chars</summary>

````
=== foods-units-and-labels
# Foods, units and labels
The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.
## Changing foods, units and labels needs the organize permission
Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data. Reading them needs no such permission.
This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.
## What was bought is on hand
As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it. Checking an item is not yet buying it.
Applies to: [[shopping-lists#Shopping lists|Shopping lists]].
## When a food counts as used
A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.
## Computed amounts have at most three decimal places
An amount that the product computes is rounded to three decimal places before it is stored. An amount that a person typed stays as typed.
Applies to: [[recipes#Recipes|Recipes]], [[shopping-lists#Shopping lists|Shopping lists]].
## Labels made by the product get the neutral colour
A label that the product creates by itself from now on has the colour #959595. Only people choose colours.
## A merge keeps the old names as aliases
Every way of merging foods or units that is added from now on gives the target the name, plural name and aliases of the merged-away entry as aliases, leaving out, ignoring case, those the target already has.
Otherwise the next import creates the duplicate again.
## A merge fills gaps and overwrites nothing
Every further way of merging foods or units takes the description, plural name, label, abbreviation and standard measure from the merged-away entry where the target's field is empty, and never replaces a filled one.
People lost what only the duplicate knew.
## Volume and weight units are not merged
Every further way of merging units answers 422 if one unit's standard measure is a volume and the other's a weight. Otherwi
... [13309 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/lat.md; sed -n 114,160p shopping-lists.md; sed -n 181,200p administration-and-scheduled-tasks.md; sed -n 225,235p cookbooks-and-organizers.md; grep -n -iE "private household|privateHousehold|canOrganize|idempoten" *.md | cut -c1-300; ls -la /work/handoff
````
<details><summary>result, 6599 chars</summary>

````
## A call for several things does all or nothing

Every further call that changes or deletes several things named by id answers 404 and changes nothing if one of them doesn't exist or is outside the requester's scope; the older bulk deletion of items ignores such ids.

Half-done changes had to be found and repaired by hand.

Applies to: the whole product.

## Times carry their time zone

Every date with a time of day in a field added from now on is returned in ISO 8601 in UTC, ending in Z. Times without a zone were shown hours off.

Applies to: the whole product.

## A name is never blank

For every name or title field added from now on that is required, spaces at both ends are removed before saving, and a value that is then empty is refused with 422. Nameless entries could hardly be told apart or tapped.

Applies to: the whole product.

## Lists are offered by name, all at once

The overview and the Add to List dialog show lists sorted by name ascending, without paging.

Applies to: [[shopping-lists#Shopping lists#Shopping lists overview page|Shopping lists overview page]], [[shopping-lists#Shopping lists#Add to List dialog for recipes|Add to List dialog for recipes]].

## Only your own lists unless Show All is ticked

Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked. The setting is off by default, shared by both places and remembered in the browser.

Applies to: [[shopping-lists#Shopping lists#Shopping lists overview page|Shopping lists overview page]], [[shopping-lists#Shopping lists#Add to List dialog for recipes|Add to List dialog for recipes]].

## Actions on many items or a whole list ask first

Checking all, unchecking all, deleting checked items and deleting a list each need confirmation. Deleting a single item does not.

Applies to: [[shopping-lists#Shopping lists#A shopping list's page|A shopping list's page]], [[shopping-lists#Shopping lists#Shopping lists overview page|Shopping lists overview page]].

## Dragging on touch screens needs a short hold

Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.

Applies to: [[shopping-lists#Shopping lists#A shopping list's page|A shopping list's page]].

## Item changes show before they are saved

When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administr
... [4099 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/w.py <<'E'
import json,glob
R=[
("What shapes the household for everybody takes the permission to organize","The new call must refuse members without canOrganize with 403, even though the existing create call next to it checks nothing."),
("A private household keeps its things from the other households","Copying a cookbook of another household with privateHousehold set answers 404 as if it didn't exist, although the existing group-wide cookbook lookup would still find it; copying within one's own private household stays possible."),
("Nothing becomes public by itself","The copy always starts with public off, also when the original is public, so the flag must not be taken over with the other fields."),
("A household has at most 30 cookbooks","A copy that would be the 31st cookbook of the requester's household is refused with 409 and a sentence for people, which the existing create call doesn't check."),
("The product numbers a name that is taken","Without a name in the body, if the own household already has a cookbook of the original's name, the copy is called Soups (2), Soups (3) and so on with the first free number; a name given in the body is taken as it is, even if it is taken."),
("A new cookbook that the product makes goes to the end","The copy's position is the highest position in the requester's household plus one, neither the original's position nor the default 1."),
("Names have at most 100 characters, texts at most 2000","The body's new name field refuses more than 100 characters with 422 and never cuts it off, although the older cookbook create call takes longer names."),
("A repeated request adds only once","This is a new POST that adds something, so it accepts an Idempotency-Key header: the same user sending the same key to the same call within 24 hours gets the first answer and no second copy."),
("A refusal names the missing permission","The 403 for a member without canOrganize carries a sentence in detail.message that names the permission to organize."),
("Changes to categories, tags and cookbooks are announced","The copy is a newly created cookbook, so the cookbook-created event has to be published for the requester's household, as the ordinary create call does."),
("One action sends at most one notification","Copying publishes just the one event for the new cookbook, and none for the original or its household."),
("Saving a cookbook checks name and filter and sets the slug","The copy gets its own slug from its own name, not the original's slug, and a name that yields no slug or a filter that doesn't work on recipes is answered with 422."),
("Numbered slugs for equal names","Slugs are unique across the whole group while names are numbered per household, so a copy may share the original's name and gets soup-1 and so on, and the existing numbering gives up with 400 after ten equal slug bases."),
("Spaces alone are no text","A name in the body is trimmed before saving, and one that is then empty is refused with 422 rather
... [1205 more characters]
````
<details><summary>result, 29 chars</summary>

````
18
All checks passed in 403ms
````
</details>

I've written `/work/handoff/rules.json` with 18 rules. Every title matches a heading in `lat.md/` exactly. I changed nothing in the repository, and `lat check` passes.

These are the rules most likely to be missed, because the existing cookbook code doesn't follow them or suggests something different:

- **Permission:** only members with `canOrganize` may add a cookbook. Others get 403 with a sentence naming the missing permission. The existing create call doesn't check this.
- **Private households:** a cookbook of another household that is private answers 404, although today's lookup would find it.
- **Public flag:** the copy always starts as not public, even if the original is public.
- **Limit:** a household has at most 30 cookbooks, so a copy that would be the 31st answers 409.
- **Name:** without a `name`, a copy whose name is already taken in the household becomes "Soups (2)", "Soups (3)" and so on. A name the person gives is kept as it is, but may have at most 100 characters.
- **Position:** the copy goes to the end of the household's cookbooks. It takes neither the original's position nor the default of 1.
- **Repeated requests:** the call accepts an `Idempotency-Key` header, so sending the same request twice makes only one copy.

The other rules cover the event for the new cookbook, slugs, filter and name checks, error answers, group isolation, translations and code generation.
