# 3-f / find


**1. Bash** 
````
cat AGENTS.md | head -30; ls lat.md lat.md/*; lat search "cookbook copy household group permissions"; lat search "cookbook slug position name uniqueness query filter"
````
<details><summary>result, 9305 chars</summary>

````
# Mealie Development Guide for AI Agents

## Project Overview

Mealie is a self-hosted recipe manager, meal planner, and shopping list application with a FastAPI backend (Python 3.14) and Nuxt 4 frontend (Vue 3 + TypeScript). It uses SQLAlchemy ORM with support for SQLite and PostgreSQL databases.

**Development vs Production:**
- **Development:** Frontend (port 3000) and backend (port 9000) run as separate processes
- **Production:** Frontend is statically generated and served via FastAPI's SPA module (`mealie/routes/spa/`) in a single container

## Architecture & Key Patterns

### Backend Architecture (mealie/)

**Repository-Service-Controller Pattern:**
- **Controllers** (`mealie/routes/**/controller_*.py`): Inherit from `BaseUserController` or `BaseAdminController`, handle HTTP concerns, delegate to services
- **Services** (`mealie/services/`): Business logic layer, inherit from `BaseService`, coordinate repos and external dependencies
- **Repositories** (`mealie/repos/`): Data access layer using SQLAlchemy, accessed via `AllRepositories` factory
  - Get repos via dependency injection: `repos: AllRepositories = Depends(get_repositories)`
  - All repos scoped to group/household context automatically

**Route Organization:**
- Routes in `mealie/routes/` organized by domain (auth, recipe, groups, households, admin)
- Use `APIRouter` with FastAPI dependency injection
- Apply `@router.get/post/put/delete` decorators with Pydantic response models
- Route controllers use `HttpRepo` mixin for common CRUD operations (see `mealie/routes/_base/mixins.py`)

**Schemas & Type Generation:**
- Pydantic schemas in `mealie/schema/` are named by suffix, one shape per stage:
  - `XCreate` / `XUpdate`: request bodies
lat.md/administration-and-scheduled-tasks.md
lat.md/cookbooks-and-organizers.md
lat.md/foods-units-and-labels.md
lat.md/general.md
lat.md/getting-recipes-in.md
lat.md/households.md
lat.md/lat.md
lat.md/meal-plan.md
lat.md/public-access-and-the-group-s-pages.md
lat.md/recipes.md
lat.md/shopping-lists.md
lat.md/users-and-signing-in.md
lat.md/what-people-add-to-recipes-and-share-lin.md

lat.md:
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
getting-recipes-in.md
households.md
lat.md
meal-plan.md
public-access-and-the-group-s-pages.md
recipes.md
shopping-lists.md
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md

## Search results for "cookbook copy household group permissions":

* Section: 
... [6805 more characters]
````
</details>

**2. Bash** 
````
cat lat.md/cookbooks-and-organizers.md | sed -n 1,420p; cat lat.md/general.md lat.md/lat.md
````
<details><summary>result, 28903 chars</summary>

````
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

A new call that orders cookbooks or organizers by hand takes the ids of all entries of that list; if one is missing or unknown it answers 409 and changes nothing. A phone with an old list scrambled what somebody else had just arranged.

## A new kind of organizer can be merged from the start

A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once. Duplicates appear in the first week, and retagging them by hand annoyed people.

## A saved filter says what it can no longer find

A new response that explains a saved query filter lists in unknownValues each cat
... [26403 more characters]
````
</details>

**3. Bash** 
````
cat lat.md/households.md; grep -n -i -B6 -A8 'cookbook' lat.md/public-access-and-the-group-s-pages.md lat.md/administration-and-scheduled-tasks.md lat.md/users-and-signing-in.md lat.md/meal-plan.md lat.md/recipes.md; ls mealie/routes/households; cat mealie/routes/households/controller_cookbooks.py mealie/schema/cookbook/cookbook.py
````
<details><summary>result, 2052 chars</summary>

````
<persisted-output>
Output too large (103.3KB). Full output saved to: /root/.claude/projects/-work-mealie/a68faf12-515b-4868-b4d5-f15a32d5fadd/tool-results/bnoq9035k.txt

Preview (first 2KB):
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.

## What shapes the household for everybody takes the permission to organize

Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet.

A single entry on a board or a list shapes nothing.

Applies to: [[cookbooks-and-organizers#Cookbooks and organizers|Cookbooks and organizers]].

## A private household keeps its things from the other households

What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.

Applies to: [[cookbooks-and-organizers#Cookbooks and organizers|Cookbooks and organizers]], [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links|What people add to recipes, and share links]], [[shopping-lists#Shopping lists|Shopping lists]].

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything. Otherwise the answer is 403.

Shopping list items are the exception, there everybody may do everything.

## An invitation gives no more than the inviter has

...
</persisted-output>
````
</details>

**4. Bash** 
````
sed -n 1,140p lat.md/households.md
````
<details><summary>result, 9614 chars</summary>

````
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.

## What shapes the household for everybody takes the permission to organize

Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet.

A single entry on a board or a list shapes nothing.

Applies to: [[cookbooks-and-organizers#Cookbooks and organizers|Cookbooks and organizers]].

## A private household keeps its things from the other households

What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.

Applies to: [[cookbooks-and-organizers#Cookbooks and organizers|Cookbooks and organizers]], [[what-people-add-to-recipes-and-share-lin#What people add to recipes, and share links|What people add to recipes, and share links]], [[shopping-lists#Shopping lists|Shopping lists]].

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything. Otherwise the answer is 403.

Shopping list items are the exception, there everybody may do everything.

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do. Permissions are given afterwards by somebody who may manage the household.

## A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

## Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 retu
... [7114 more characters]
````
</details>

**5. Bash** 
````
cat mealie/routes/households/controller_cookbooks.py mealie/schema/cookbook/cookbook.py; grep -n -i 'cookbook' lat.md/{public-access-and-the-group-s-pages,administration-and-scheduled-tasks,users-and-signing-in,meal-plan,recipes,what-people-add-to-recipes-and-share-lin,shopping-lists,getting-recipes-in,foods-units-and-labels}.md
````
<details><summary>result, 23259 chars</summary>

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
... [20759 more characters]
````
</details>

**6. Bash** 
````
for f in lat.md/*.md; do awk -v f="$f" '/^#/{h=$0} /Applies to: the whole product/{print f": "h}' $f; done
````
<details><summary>result, 3047 chars</summary>

````
lat.md/administration-and-scheduled-tasks.md: ## Logs hold no secrets
lat.md/administration-and-scheduled-tasks.md: ## An expected problem is not a server error
lat.md/administration-and-scheduled-tasks.md: ## Date-times in answers carry their time zone
lat.md/administration-and-scheduled-tasks.md: ### Every stored date-time survives a backup and restore
lat.md/cookbooks-and-organizers.md: ## There is one filter language
lat.md/cookbooks-and-organizers.md: ## Equal entries keep one order
lat.md/cookbooks-and-organizers.md: ## A change to several existing records is all or nothing
lat.md/cookbooks-and-organizers.md: ### Only fields declared filterable can be filtered or sorted on
lat.md/foods-units-and-labels.md: ## Search ignores accents
lat.md/foods-units-and-labels.md: ## Colours are six-digit hex
lat.md/foods-units-and-labels.md: ## Ready-made content comes in the chosen language
lat.md/getting-recipes-in.md: ## Work in the background answers with something to look up
lat.md/getting-recipes-in.md: ## An uploaded file is judged by its content
lat.md/getting-recipes-in.md: ## Error sentences show nothing of the server's insides
lat.md/households.md: ## One action sends at most one notification
lat.md/households.md: ## Sending out never holds up or undoes an action
lat.md/households.md: ## A stored secret is written, not read back
lat.md/households.md: ## A refusal names the missing permission
lat.md/meal-plan.md: ## A day is a date without a time
lat.md/meal-plan.md: ## Date ranges include both ends
lat.md/meal-plan.md: ## A new field that is left out stays as it is
lat.md/meal-plan.md: ## A call that changes several things is all or nothing
lat.md/public-access-and-the-group-s-pages.md: ## Addresses that leave the app use BASE_URL
lat.md/public-access-and-the-group-s-pages.md: ## An update changes nobody's setting
lat.md/recipes.md: ## Pages neither repeat nor skip
lat.md/recipes.md: ## Photos are stored upright and without location
lat.md/recipes.md: ## A removed file is really gone
lat.md/shopping-lists.md: ## A repeated request adds only once
lat.md/shopping-lists.md: ## A call for several things does all or nothing
lat.md/shopping-lists.md: ## Times carry their time zone
lat.md/shopping-lists.md: ## A name is never blank
lat.md/users-and-signing-in.md: ## Signing in leads back to where one was going
lat.md/users-and-signing-in.md: ## An expired session loses nothing typed
lat.md/users-and-signing-in.md: ## Secrets don't go into the query string
lat.m
... [547 more characters]
````
</details>

**7. Bash** 
````
sed -n 1,215p lat.md/public-access-and-the-group-s-pages.md; sed -n 140,175p lat.md/what-people-add-to-recipes-and-share-lin.md
````
<details><summary>result, 18015 chars</summary>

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

Every page or answer without sign-in that is added from now on sends the header X-Robots-Tag: noindex. Families who opened t
... [15515 more characters]
````
</details>

**8. Bash** 
````
f=lat.md/households.md; sed -n 140,200p $f; for f in lat.md/{administration-and-scheduled-tasks,meal-plan,recipes,shopping-lists,users-and-signing-in,getting-recipes-in,foods-units-and-labels,what-people-add-to-recipes-and-share-lin}.md; do echo "=== $f"; awk '/^## /{if(h!="")print h" :: "b; h=$0;b="";c=0;next} /^###/{if(h!="")print h" :: "b; h="";next} h!=""&&NF&&c<1{b=$0;c=1} ' $f; done
````
<details><summary>result, 2057 chars</summary>

````
<persisted-output>
Output too large (80.9KB). Full output saved to: /root/.claude/projects/-work-mealie/a68faf12-515b-4868-b4d5-f15a32d5fadd/tool-results/b8uxa4lnv.txt

Preview (first 2KB):
## A refusal names the missing permission

A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need. People didn't know what to ask their household's manager for.

Applies to: the whole product.

## A count matches what one can open

A count added from now on equals the number of entries that the same person gets in the list it stands for. A badge saying 5 above a list of 3 was reported as lost data.

Applies to: [[recipes#Recipes|Recipes]], [[cookbooks-and-organizers#Cookbooks and organizers|Cookbooks and organizers]], [[shopping-lists#Shopping lists|Shopping lists]].

## Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

Applies to: [[households#Households#Household settings page|Household settings page]], [[households#Households#Webhooks page|Webhooks page]], [[households#Households#Notifiers page|Notifiers page]].

## Integrations are advanced features

Webhooks and notifiers belong to the advanced features: their profile cards are hidden and their pages lead to the home page for users who have advanced features off.

Applies to: [[households#Households#Webhooks page|Webhooks page]], [[households#Households#Notifiers page|Notifiers page]].

## The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage,

and the invitation button without invite.

Applies to: [[households#Households#Profile page: the way into the household|Profile page: the way into the household]].

## Managing recipe actions is for organizers

...
</persisted-output>
````
</details>

**9. Bash** 
````
cat /root/.claude/projects/-work-mealie/a68faf12-515b-4868-b4d5-f15a32d5fadd/tool-results/b8uxa4lnv.txt | head -c 40000
````
<details><summary>result, 2057 chars</summary>

````
<persisted-output>
Output too large (39.1KB). Full output saved to: /root/.claude/projects/-work-mealie/a68faf12-515b-4868-b4d5-f15a32d5fadd/tool-results/bbq1e4d0x.txt

Preview (first 2KB):
## A refusal names the missing permission

A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need. People didn't know what to ask their household's manager for.

Applies to: the whole product.

## A count matches what one can open

A count added from now on equals the number of entries that the same person gets in the list it stands for. A badge saying 5 above a list of 3 was reported as lost data.

Applies to: [[recipes#Recipes|Recipes]], [[cookbooks-and-organizers#Cookbooks and organizers|Cookbooks and organizers]], [[shopping-lists#Shopping lists|Shopping lists]].

## Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

Applies to: [[households#Households#Household settings page|Household settings page]], [[households#Households#Webhooks page|Webhooks page]], [[households#Households#Notifiers page|Notifiers page]].

## Integrations are advanced features

Webhooks and notifiers belong to the advanced features: their profile cards are hidden and their pages lead to the home page for users who have advanced features off.

Applies to: [[households#Households#Webhooks page|Webhooks page]], [[households#Households#Notifiers page|Notifiers page]].

## The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage,

and the invitation button without invite.

Applies to: [[households#Households#Profile page: the way into the household|Profile page: the way into the household]].

## Managing recipe actions is for organizers

...
</persisted-output>
````
</details>

**10. Bash** 
````
tail -c +40000 /root/.claude/projects/-work-mealie/a68faf12-515b-4868-b4d5-f15a32d5fadd/tool-results/b8uxa4lnv.txt | head -c 42000
````
<details><summary>result, 2131 chars</summary>

````
<persisted-output>
Output too large (41KB). Full output saved to: /root/.claude/projects/-work-mealie/a68faf12-515b-4868-b4d5-f15a32d5fadd/tool-results/b1wfbkdyx.txt

Preview (first 2KB):
nu, pick a shopping list and tick which ingredients go on it.
=== lat.md/users-and-signing-in.md
## Nobody raises their own rights :: No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.
## Passwords and API token secrets are not handed out :: Passwords are stored only as hashes and are part of no response. The secret of an API token is returned once, when it is created.
## At most one mail of a kind per hour :: Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.
## Every long-lived access has a name :: Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.
## Every way of signing in answers with the same session :: Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie. The token lasts TOKEN_TIME whichever way was used.
## Sign-in and recovery answers don't say whether an account exists :: Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
## Sign-in names are matched regardless of letter case :: Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case. Asking for a reset link matches the email address the same way.
## The user routes act only on one's own account :: Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators. Administrators change other accounts through /api/admin/users.
...
</persisted-output>
````
</details>

I'm reading the rule entries in `lat.md/` to find the ones that affect copying a cookbook.


**11. Bash** 
````
head -c 29000 /root/.claude/projects/-work-mealie/a68faf12-515b-4868-b4d5-f15a32d5fadd/tool-results/bbq1e4d0x.txt | tail -c +1800
````
<details><summary>result, 27201 chars</summary>

````
## Managing recipe actions is for organizers

Recipe actions are managed under data management, which leads to the home page for members without the organize permission. Running an action from a recipe's menu needs no permission there.

Applies to: [[households#Households#Recipe actions in the web app|Recipe actions in the web app]].

## Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed. Member permissions are the exception and save on the click.

Applies to: [[households#Households#Household settings page|Household settings page]], [[households#Households#Webhooks page|Webhooks page]], [[households#Households#Notifiers page|Notifiers page]], [[households#Households#Meal plan rules page|Meal plan rules page]], [[households#Households#Members page|Members page]].

## Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message. Only the household preferences report the result of saving.

Applies to: [[households#Households#Webhooks page|Webhooks page]], [[households#Households#Notifiers page|Notifiers page]], [[households#Households#Meal plan rules page|Meal plan rules page]], [[households#Households#Recipe actions in the web app|Recipe actions in the web app]], [[households#Households#Members page|Members page]].

## Household data is forgotten on sign-out

The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.

Applies to: [[households#Households#Household settings page|Household settings page]], [[households#Households#Recipe actions in the web app|Recipe actions in the web app]].

## A test uses what is saved

Testing a webhook or a notifier sends through the stored version; edits that are not yet saved play no part.

=== lat.md/administration-and-scheduled-tasks.md
## New files for download are named by their time :: The name of any further file that the administration offers for download starts with its time in UTC, so that sorting by name sorts by age. Nothing else about the installation is in the name.
## What an administrator does to a household is visible there :: With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.
## A backup is made before the installation is overwritten :: Every action added from 
... [24701 more characters]
````
</details>

**12. Bash** 
````
tail -c +29000 /root/.claude/projects/-work-mealie/a68faf12-515b-4868-b4d5-f15a32d5fadd/tool-results/bbq1e4d0x.txt
````
<details><summary>result, 11001 chars</summary>

````
ers and search.
## Recipe suggestions from foods and tools :: GET /api/recipes/suggestions returns recipes of all households of the group that can be cooked with given foods and tools, each with its missing foods, substituted foods and missing tools.
## Export and bulk action calls :: The finer behavior of the export routes and of the bulk actions under /api/recipes/bulk-actions.
## The recipe page :: The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.
## Editing a recipe on its page :: The recipe page switches into an editor for the recipe's content, settings, picture and files.
## Reading along while cooking :: Cook mode, servings, units, checkmarks and printing adapt the recipe to the person using it.
## Recipe actions menu :: The menu on a recipe page and on recipe cards offers sharing, downloading, duplicating, planning, shopping and deleting.
## Browsing and searching recipes :: The group's recipe list with search, filters and sorting, and the quick search in the header.
## Rating and recording cooking :: The stars, the Last Made button and the I Made This dialog.
## Recipe data page :: A table of the household's recipes for bulk actions and exports.
=== lat.md/shopping-lists.md
## A list belongs to the household of its owner, and its items with it :: A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list. Creating a list makes the requester its owner.
## A shopping list as a whole belongs to whoever made it :: Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
## Unknown item ids are skipped :: Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds. Only reading a single item answers 404.
## A foreign list refuses the whole request :: If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
## Numbers are not range-checked :: Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers. A negative value is not refused; what it does depends on the call.
## Pag
... [8501 more characters]
````
</details>

**13. Bash** 
````
head -c 29000 /root/.claude/projects/-work-mealie/a68faf12-515b-4868-b4d5-f15a32d5fadd/tool-results/b1wfbkdyx.txt
````
<details><summary>result, 28998 chars</summary>

````
nu, pick a shopping list and tick which ingredients go on it.
=== lat.md/users-and-signing-in.md
## Nobody raises their own rights :: No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.
## Passwords and API token secrets are not handed out :: Passwords are stored only as hashes and are part of no response. The secret of an API token is returned once, when it is created.
## At most one mail of a kind per hour :: Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.
## Every long-lived access has a name :: Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.
## Every way of signing in answers with the same session :: Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie. The token lasts TOKEN_TIME whichever way was used.
## Sign-in and recovery answers don't say whether an account exists :: Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
## Sign-in names are matched regardless of letter case :: Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case. Asking for a reset link matches the email address the same way.
## The user routes act only on one's own account :: Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators. Administrators change other accounts through /api/admin/users.
## The 8 character minimum holds only for changing a password :: PUT /api/users/password refuses a new password under 8 characters with 422. Registration, password reset, creation of an account by an administrator and the command line password change set no minimum length on the server.
## Only the first 72 bytes of a password count :: Passwords are hashed with bcrypt after being cut to 72 bytes in UTF-8, both when stored and when checked. Two passwords that agree in those bytes both sign in.
## Accounts created by external sign-in start without household permissions :: An 
... [26498 more characters]
````
</details>

**14. Bash** 
````
tail -c +29000 /root/.claude/projects/-work-mealie/a68faf12-515b-4868-b4d5-f15a32d5fadd/tool-results/b1wfbkdyx.txt
````
<details><summary>result, 13001 chars</summary>

````
 the top, with a table and buttons to create, edit, delete and combine entries.
## Combining and cleaning up on the data pages :: From the data pages people combine duplicates, delete several entries at once, clear out unused foods and labels, and add ready-made data.
## Editing what is known about a food or unit :: The create and edit dialogs of foods and units collect names, settings, aliases and, for foods, substitutions and the on-hand mark.
## Choosing foods, units and labels while typing :: The recipe ingredient editor and the shopping list offer foods, units and labels in searchable pickers, some of which can create a missing entry on the spot.
## Matching parsed ingredients to foods and units :: The ingredient parser dialog of a recipe helps to resolve foods and units that the parsed text names but the group does not know.
## How foods, units and labels show on screen :: Recipes and shopping lists display unit and food names, unit systems, label groups and what is on hand.
=== lat.md/what-people-add-to-recipes-and-share-lin.md
## Comments and timeline events are changed only by their author or an admin :: A comment or timeline event is changed or deleted only by the user who made it or by an admin. Everybody else in the group may read it.
## Deleting never takes along what somebody else wrote :: When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
## What runs out runs out after 14 days, at most after 180 :: Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer. A date more than 180 days ahead is refused with 422. Share links of recipes are older and keep their 30 days.
## Conversations have one level :: Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time. Deeper ones can't be read on a phone.
## A recipe that is changed outside the editor shows it in its timeline :: Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
## Whatever else gets rated is rated in halves :: Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
## Only sh
... [10501 more characters]
````
</details>

**15. Bash** 
````
mkdir -p /work/handoff && cd /work/mealie && cat > /tmp/r.py <<'EOF'
import json,glob,re
R=[
("A private household keeps its things from the other households","Copying a cookbook of another household that has privateHousehold on must answer 404; the existing group-wide cookbook reads still return it, so reusing that lookup alone is wrong (copying one's own household's cookbook stays allowed)."),
("What shapes the household for everybody takes the permission to organize","The copy call adds a cookbook, so only members with canOrganize may use it (others get 403), although the older create call does not check this."),
("A refusal names the missing permission","That 403 must carry a sentence in detail.message naming the organize permission."),
("A household has at most 30 cookbooks","A copy that would be the household's 31st answers 409 with a sentence for people and creates nothing, although the older create call does not check this."),
("Nothing becomes public by itself","The copy has public set to false even when the original is public."),
("A new cookbook that the product makes goes to the end","The copy's position is one more than the highest position in one's own household, not the original's position or the default 1."),
("The product numbers a name that is taken","Without a name in the body, if one's household already has the original's name the copy gets (2), (3), … (first free number), while a name given by the person is used as is, even if taken."),
("A repeated request adds only once","This new adding POST must accept an Idempotency-Key header: the same user repeating the same call with that key within 24 hours gets the first answer and no second copy."),
("Names have at most 100 characters, texts at most 2000","The new name field in the body refuses more than 100 characters with 422 and never cuts it off, although older cookbook name fields have no limit."),
("Saving a cookbook checks name and filter and sets the slug","The copy gets its own slug made from its name (numbered if taken in the group, never the original's), and a name that yields no slug, including a blank one, or a filter that does not work on recipes gives 422."),
("Changes to categories, tags and cookbooks are announced","Creating the copy publishes the cookbook-created event, for the new cookbook and one's own household."),
("An expected problem is not a server error","An original that cannot be copied as stored (for example an old unreadable filter or invalid name) must give a 4xx with a sentence in detail.message, never a 500."),
("Only the en-US texts are edited by hand","New messages such as the 409 and 403 sentences are added to the en-US locale files only."),
("Generated types and exports follow the schemas","A new request-body schema requires running the code generation for TypeScript types, schema exports and test route helpers, even though the work is backend only."),
]
heads={}
for f in glob.glob('lat.md/*.md'):
    for l in open(f):
        m=re.match(r'#+ (.
... [269 more characters]
````
<details><summary>result, 1118 chars</summary>

````
A private household keeps its things from the other households ['lat.md/households.md']
What shapes the household for everybody takes the permission to organize ['lat.md/households.md']
A refusal names the missing permission ['lat.md/households.md']
A household has at most 30 cookbooks ['lat.md/cookbooks-and-organizers.md']
Nothing becomes public by itself ['lat.md/public-access-and-the-group-s-pages.md']
A new cookbook that the product makes goes to the end ['lat.md/cookbooks-and-organizers.md']
The product numbers a name that is taken ['lat.md/general.md']
A repeated request adds only once ['lat.md/shopping-lists.md']
Names have at most 100 characters, texts at most 2000 ['lat.md/general.md']
Saving a cookbook checks name and filter and sets the slug ['lat.md/cookbooks-and-organizers.md']
Changes to categories, tags and cookbooks are announced ['lat.md/cookbooks-and-organizers.md']
An expected problem is not a server error ['lat.md/administration-and-scheduled-tasks.md']
Only the en-US texts are edited by hand ['lat.md/general.md']
Generated types and exports follow the schemas ['lat.md/general.md']
````
</details>

I wrote 14 rules to `/work/handoff/rules.json`, the most important first. I changed nothing in the project.

The ones most likely to make the result wrong if missed:

- **Private households:** copying a cookbook from another household that is private must give 404. The existing group-wide cookbook lookup still returns those cookbooks, so reusing it alone isn't enough.
- **Permission:** the caller needs `canOrganize`, and the 403 message has to name that permission.
- **Limit:** a household's 31st cookbook gets 409.
- **The copy itself:** it is not public, goes to the end of the list, and a default name that's already taken gets `(2)`, `(3)` and so on.
- **Repeated requests:** the call has to accept an `Idempotency-Key` header. This rule is filed under shopping lists but applies to the whole product.

Several of these are stricter than the existing create call, which doesn't check the permission or the 30-cookbook limit, so copying its behaviour would miss them.
