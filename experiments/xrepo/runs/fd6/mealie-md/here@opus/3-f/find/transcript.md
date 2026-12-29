# 3-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; find . -type f | xargs wc; grep -rn '^#' . | wc -l; ls -la /work/handoff
````
<details><summary>result, 2603 chars</summary>

````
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
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, that `Applies to` and `Also holds here` agree, and that entries, tests and code change together.
   945   8838  63601 ./getting-recipes-in.md
   930   7555  55079 ./households.md
   872   7094  48501 ./administration-and-scheduled-tasks.md
   927   8250  56611 ./meal-plan.md
   899   8088  57735 ./users-and-signing-in.md
  1023   7824  55970 ./what-people-add-to-recipes-and-share-lin.md
   933   7542  54610 ./shopping-lists.md
   901   7577  52972 ./foods-units-and-labels.md
   902   7759  57495 ./recipes.md
   907   7633  54702 ./cookbooks-and-organizers.md
    86    846   7494 ./general.md
   936   7592  55562 ./public-access-and-the-group-s-pages.md
    25    282   1880 ./README.md
 10286  86880 622212 to
... [103 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_cookbooks.py mealie/schema/cookbook/cookbook.py mealie/db/models/household/cookbook.py mealie/repos/repository_cookbooks.py; git log --oneline | head -5
````
<details><summary>result, 15375 chars</summary>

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
... [12875 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product; cat general.md; grep -n '^#' cookbooks-and-organizers.md households.md
````
<details><summary>result, 2135 chars</summary>

````
<persisted-output>
Output too large (30.7KB). Full output saved to: /root/.claude/projects/-work-mealie/b79b8892-1309-4552-9162-42660ccc55f4/tool-results/buh4vcyv1.txt

Preview (first 2KB):
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product; awk '/^#/{h=$0} tolower($0)~/cookbook/ && FILENAME!="cookbooks-and-organizers.md"{print FILENAME": "h" :: "$0}' *.md | cut -c1-700
````
<details><summary>result, 18778 chars</summary>

````
README.md: # Rules and decisions of the product :: - [Cookbooks and organizers](cookbooks-and-organizers.md)
foods-units-and-labels.md: # Foods, units and labels :: - [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
general.md: # Rules for the whole product :: - [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
general.md: # Rules for the whole product :: - [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
general.md: # Rules for the whole product :: - [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
general.md: # Rules for the whole product :: - [Only fields declared filterable can be filtered or sorted on](cookbooks-and-organizers.md#only-fields-declared-filterable-can-be-filtered-or-sorted-on)
getting-recipes-in.md: # Getting recipes in :: - [Imports keep the group's spelling](cookbooks-and-organizers.md#imports-keep-the-groups-spelling)
getting-recipes-in.md: ## Folders of another app become tags :: A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook. People found their menu full of cookbooks they never set up.
getting-recipes-in.md: ## Folders of another app become tags :: Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).
getting-recipes-in.md: ### Cook'n also brings units and foods :: Cook'n units and foods that the group lacks are created, ingredients are linked to them, and each recipe's category is 'cookbook - chapter'. A recipe without its own picture takes the chapter's or else the cookbook's.
households.md: # Households :: - [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
households.md: ## What shapes the household for everybody takes the permission to organize :: Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.
households.md: ## What shapes the household for everybody takes the permission to organize :: Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).
households.md: ## A private household keeps its things
... [16278 more characters]
````
</details>

**5. Bash** 
````
sed -n 20,60p general.md
````
<details><summary>result, 3769 chars</summary>

````
- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
- [Only fields declared filterable can be filtered or sorted on](cookbooks-and-organizers.md#only-fields-declared-filterable-can-be-filtered-or-sorted-on)
- [Search ignores accents](foods-units-and-labels.md#search-ignores-accents)
- [Colours are six-digit hex](foods-units-and-labels.md#colours-are-six-digit-hex)
- [Ready-made content comes in the chosen language](foods-units-and-labels.md#ready-made-content-comes-in-the-chosen-language)
- [A repeated request adds only once](shopping-lists.md#a-repeated-request-adds-only-once)
- [A call for several things does all or nothing](shopping-lists.md#a-call-for-several-things-does-all-or-nothing)
- [Times carry their time zone](shopping-lists.md#times-carry-their-time-zone)
- [A name is never blank](shopping-lists.md#a-name-is-never-blank)
- [One action sends at most one notification](households.md#one-action-sends-at-most-one-notification)
- [Sending out never holds up or undoes an action](households.md#sending-out-never-holds-up-or-undoes-an-action)
- [A stored secret is written, not read back](households.md#a-stored-secret-is-written-not-read-back)
- [A refusal names the missing permission](households.md#a-refusal-names-the-missing-permission)
- [Signing in leads back to where one was going](users-and-signing-in.md#signing-in-leads-back-to-where-one-was-going)
- [An expired session loses nothing typed](users-and-signing-in.md#an-expired-session-loses-nothing-typed)
- [Secrets don't go into the query string](users-and-signing-in.md#secrets-dont-go-into-the-query-string)
- [A personal choice follows the person](users-and-signing-in.md#a-personal-choice-follows-the-person)
- [Logs hold no secrets](administration-and-scheduled-tasks.md#logs-hold-no-secrets)
- [An expected problem is not a server error](administration-and-scheduled-tasks.md#an-expected-problem-is-not-a-server-error)
- [Date-times in answers carry their time zone](administration-and-scheduled-tasks.md#date-times-in-answers-carry-their-time-zone)
- [Every stored date-time survives a backup and restore](administration-and-scheduled-tasks.md#every-stored-date-time-survives-a-backup-and-restore)
- [Addresses that leave the app use BAS
... [1269 more characters]
````
</details>

**6. Bash** 
````
sed -n 60,90p general.md; head -60 cookbooks-and-organizers.md; grep -n '^#' cookbooks-and-organizers.md | cut -c1-120
````
<details><summary>result, 14017 chars</summary>

````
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

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body. Without it, it answers the same as it would with it, and deletes nothing. A person who names one thing and deletes it needs no confirm.

## What the product picks for removal is at least 14 days old

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.
# Cookbooks and organizers

Categories, tags and tools sort a group's recipes; cookbooks are saved views of them. Both rest on the query filter, the language that lists are filtered with.

Also holds here:

- [What narrows recipes can be saved as a cookbook](recipes.md#what-narrows-recipes-can-be-saved-as-a-cookbook)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [Folders of another app become tags]
... [11517 more characters]
````
</details>

**7. Bash** 
````
head -40 households.md; grep '^## ' *.md | grep -v '^cookbooks'
````
<details><summary>result, 2061 chars</summary>

````
<persisted-output>
Output too large (36.5KB). Full output saved to: /root/.claude/projects/-work-mealie/b79b8892-1309-4552-9162-42660ccc55f4/tool-results/bqbi7zjwz.txt

Preview (first 2KB):
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

Also holds here:

- [A new recipe setting changes no existing recipe](recipes.md#a-new-recipe-setting-changes-no-existing-recipe)
- [What runs out runs out after 14 days, at most after 180](what-people-add-to-recipes-and-share-lin.md#what-runs-out-runs-out-after-14-days-at-most-after-180)
- [Moving to another household takes nothing away](what-people-add-to-recipes-and-share-lin.md#moving-to-another-household-takes-nothing-away)
- [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
- [A dead invitation says so before the form](users-and-signing-in.md#a-dead-invitation-says-so-before-the-form)
- [Access uses the rights of the moment](users-and-signing-in.md#access-uses-the-rights-of-the-moment)
- [Scheduled messages are not sent late in a heap](administration-and-scheduled-tasks.md#scheduled-messages-are-not-sent-late-in-a-heap)
- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
- [What people write to each other stays behind the sign-in](public-access-and-the-group-s-pages.md#what-people-write-to-each-other-stays-behind-the-sign-in)
- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)

## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.

## What shapes the household for everybody takes the permission to organize

...
</persisted-output>
````
</details>

**8. Bash** 
````
sed -n 16,110p households.md | cut -c1-900
````
<details><summary>result, 6918 chars</summary>

````
- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)

## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.

## What shapes the household for everybody takes the permission to organize

Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.

Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).

## A private household keeps its things from the other households

What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.

Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything. Otherwise the answer is 403. Shopping list items are the exception, there everybody may do everything.

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do. Permissions are given afterwards by somebody who may manage the household.

## A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

## Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

Applies to: [Webhook calls and delivery](#webhook-calls-and-delivery), [Notifier calls and notifi
... [4418 more characters]
````
</details>

**9. Bash** 
````
sed -n 59,106p cookbooks-and-organizers.md; sed -n 189,260p cookbooks-and-organizers.md;  sed -n 293,312p cookbooks-and-organizers.md
````
<details><summary>result, 10351 chars</summary>

````
## Organizers put on many recipes are added

A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them only when the body says mode replace. People lost years of tagging with one click.

Applies to: [Recipes](recipes.md).

## Filters composed by the product name organizers by id

A query filter that the product composes itself, for a cookbook or a meal plan rule, names categories, tags and tools by their id (tags.id), never by name. Renaming a tag silently emptied what relied on it.

Applies to: [Meal plan](meal-plan.md).

## A recipe count matches what opens

A number of recipes newly shown beside a cookbook or organizer counts exactly the recipes that the same requester gets on opening it, so a visitor's count holds public recipes only. A tile saying 12 that opened 3 looked like lost recipes.

Applies to: [Public access and the group's pages](public-access-and-the-group-s-pages.md).

## Imports keep the group's spelling

When a new way of importing matches a category, tag or tool that the group already has, the stored name stays as it is, whatever case the source uses. An import that turned Dessert into DESSERT had to be cleaned up by hand.

Applies to: [Getting recipes in](getting-recipes-in.md).

## There is one filter language

A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators. People had to learn each one and their saved filters could not be reused.

Applies to: the whole product.

## Equal entries keep one order

Every list added from now on puts entries that compare equal in its sort field in ascending order of id. Without that, an entry showed up on two pages and another on none.

Applies to: the whole product.

## A change to several existing records is all or nothing

A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed. Half-done changes left people checking entry by entry.

Applies to: the whole product.

## A merge is announced like a deletion

Where subscribers are told that a kind of thing was deleted, every merge added for that kind tells them too, with the ids of the one that went and the one that stayed. Connected systems kept showing tags and labels that no longer existed.

Applies to: [Foods, units and labels](foods-uni
... [7851 more characters]
````
</details>

**10. Bash** 
````
sed -n 431,464p cookbooks-and-organizers.md; sed -n 533,616p cookbooks-and-organizers.md
````
<details><summary>result, 5379 chars</summary>

````
## Writing and removing organizers

What the single calls that create, rename, merge and delete categories, tags and tools accept, refuse and leave behind.

### Organizer and cookbook names have no length limit

The names of categories, tags, tools and cookbooks, and cookbook descriptions, are not limited in length by these calls: names of 300 characters are accepted.

Applies to: [Writing and removing organizers](#writing-and-removing-organizers), [Writing cookbooks](#writing-cookbooks).

### Names that differ only in case or accents collide

Whether two organizer names are the same is decided by their slug, so names that differ only in case, accents or punctuation cannot both exist for one kind in a group.

Applies to: [Writing and removing organizers](#writing-and-removing-organizers).

### Saved filters keep a deleted id

Deleting a category, tag or tool leaves cookbook filters as they are. A condition that names the deleted id stays in the filter and no recipe has it any more.

Applies to: [Writing and removing organizers](#writing-and-removing-organizers), [Reading cookbooks and their recipes](#reading-cookbooks-and-their-recipes).

### Empty names differ by kind

An empty category or tag name is refused with 400. A tool with an empty name is accepted and saved.

### Spaces around names

Spaces around the name of a category or tag are removed when it is saved. A tool's name is stored exactly as sent.

### Names without letters or digits

A name such as !!! is accepted and gets an empty slug. The next such name of the same kind in the group is refused as already existing, with 409.

## Writing cookbooks

What the calls that create, change, reorder and delete cookbooks accept, store and announce.

### A cookbook update replaces all fields

Changing a cookbook with PUT, alone or in a list, replaces it: a field left out goes back to its default, so the description and filter are emptied, position becomes 1 and public off.

Applies to: [Writing cookbooks](#writing-cookbooks).

### An update cannot move a cookbook

Group or household ids sent when changing a cookbook do not move it; it stays where it was.

Applies to: [Writing cookbooks](#writing-cookbooks).

### Cookbook defaults

A new cookbook needs only a name. Description and query filter are empty, position is 1 and public is off; public sent as null counts as off. The position is not checked, negative numbers included.

### Numbered slugs for equal names

Cookbooks of a group may share a name, also 
... [2879 more characters]
````
</details>

**11. Bash** 
````
for f in meal-plan recipes what-people-add-to-recipes-and-share-lin getting-recipes-in shopping-lists users-and-signing-in; do echo "=== $f"; awk '/^## /{p=1;h=$0;b="";next} /^### /{p=0} p&&!/^$/&&!/^Tests/{ if(/^Applies/){ print h"\n"b"\n"$0"\n"} else b=b $0}' $f.md; done | cut -c1-600
````
<details><summary>result, 2184 chars</summary>

````
<persisted-output>
Output too large (49.7KB). Full output saved to: /root/.claude/projects/-work-mealie/b79b8892-1309-4552-9162-42660ccc55f4/tool-results/bvld8ztqg.txt

Preview (first 2KB):
=== meal-plan
## A planned meal keeps its amount of food
When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.
Applies to: [Recipes](recipes.md).

## Another household's plan items do not exist
Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.
Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules).

## Changes replace the whole item
Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value. An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.
Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules).

## Malformed plan data is refused before anything changes
A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing. This holds for adding and changing entries, random picks and reordering.
Applies to: [Single entries through the API](#single-entries-through-the-api), [Random picks and their rules](#random-picks-and-their-rules), [Order and copies of entries](#order-and-copies-of-entries).

## Plan dates are calendar days without a time zone
An entry stores only a date. Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.
Applies to: [Reading the plan](#reading-the-plan), [Scheduled work on the plan](#scheduled-work-on-the-plan), [Calendar feed in detail](#calendar-feed-in-detail).

...
</persisted-output>
````
</details>

**12. Bash** 
````
for f in administration-and-scheduled-tasks public-access-and-the-group-s-pages; do echo "=== $f"; awk '/^## /{p=1;h=$0;b="";next} /^### /{p=0} p&&!/^$/&&!/^Tests/{ if(/^Applies/){ print h"\n"b"\n"$0"\n"} else b=b $0}' $f.md; done | cut -c1-600; grep -n '^##* .*\(notif\|event\|announce\|copy\|copied\|duplicat\|private\|permission\)' -i *.md
````
<details><summary>result, 25176 chars</summary>

````
=== administration-and-scheduled-tasks
## The list of accounts says why somebody cannot sign in
Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked. Administrators reset passwords for people whose real problem was a lock or an external sign-in.
Applies to: [Users and signing in](users-and-signing-in.md).

## Scheduled messages are not sent late in a heap
A scheduled task added from now on that sends something to people or to their addresses drops what was due more than 60 minutes ago, for instance while the server was down. A burst of old reminders after a restart annoyed households.
Applies to: [Households](households.md).

## Running a scheduled task twice adds nothing twice
A scheduled task added from now on that creates entries, run again for the same day, for instance after a restart, creates none a second time. Duplicates in the meal plan had to be removed by hand.
Applies to: [Meal plan](meal-plan.md).

## Maintenance leaves the files of existing recipes
A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name. A clean-up that leaves broken pictures costs more than the space it frees.
Applies to: [Recipes](recipes.md).

## A failure in one household does not stop a task for the others
A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error. One broken record used to mean that nobody after it was served.
Applies to: [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md), [Households](households.md).

## Logs hold no secrets
Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id. People attach their logs to public bug reports.
Applies to: the whole product.

## An expected problem is not a server error
A call added from now on answers a problem that the caller can fix, such as a wrong input or a missing setting, with a 4xx code and a sentence in detail.message, never with 500. A bare server error sent people searching the logs for their own typo.
Applies to: the whole product.

## Date-times in answers carry their time zone
Every date-time field added to an answer from now on is in UTC and says so with Z or +00:00. Times without a zone were shown hours off.
Applies to: the whole product.

## Admin pages turn others
... [22676 more characters]
````
</details>

**13. Bash** 
````
pr(){ awk -v t="$2" '/^##/{p=0} $0 ~ "^##+ " && index($0,t){p=1; print FILENAME} p&&NF' $1.md; }
for t in "A repeated request adds only once" "A name is never blank" "A call for several"; do pr shopping-lists "$t"; done
pr households "A refusal names"; pr households "Permissions don't move"; pr households "Sending out never"; pr households "An event notifies"; pr households "Household actions that need"
pr recipes "A copy starts without"; pr recipes "What narrows"
pr recipes "Permission is checked before"; pr recipes "Duplicating under"
pr meal-plan "A copied entry"; pr meal-plan "A new field that"; pr meal-plan "Notification texts"
pr what-people-add-to-recipes-and-share-lin "Spaces alone"; pr administration-and-scheduled-tasks "Administrators hold every"; pr users-and-signing-in "Access uses the rights"
pr households "A count matches"; pr households "Private household explained"; pr public-access-and-the-group-s-pages "Making something private"; pr households "Events say which"
grep -n 'whole product\|household' -i /dev/null
awk '/^##/{h=$0} /^Applies to:.*(whole product|Cookbooks and org)/{print FILENAME": "h}' *.md
grep -n '' ../../CONTRIBUTING.md | grep -i 'docs/product\|release' | head
````
<details><summary>result, 11070 chars</summary>

````
shopping-lists.md
## A repeated request adds only once
Every further POST that adds something or raises an amount accepts an Idempotency-Key header; the same user sending the same key to the same call again within 24 hours gets the first answer and nothing is added. Bad reception in shops doubled amounts.
Applies to: the whole product.
shopping-lists.md
## A name is never blank
For every name or title field added from now on that is required, spaces at both ends are removed before saving, and a value that is then empty is refused with 422. Nameless entries could hardly be told apart or tapped.
Applies to: the whole product.
shopping-lists.md
## A call for several things does all or nothing
Every further call that changes or deletes several things named by id answers 404 and changes nothing if one of them doesn't exist or is outside the requester's scope; the older bulk deletion of items ignores such ids. Half-done changes had to be found and repaired by hand.
Applies to: the whole product.
households.md
## A refusal names the missing permission
A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need. People didn't know what to ask their household's manager for.
Applies to: the whole product.
households.md
## Permissions don't move to another household
Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them. A moved member could suddenly manage people they had just met.
Applies to: [Administration and scheduled tasks](administration-and-scheduled-tasks.md).
households.md
## Sending out never holds up or undoes an action
Where an action of a person makes the product send something to another service, other than a test, it sends after the answer and gives up after 10 seconds; a failure is logged and the action stays done. A dead address made saving hang.
Applies to: the whole product.
households.md
### An event notifies the household's subscribed notifiers
When something happens, each enabled notifier of the household concerned that chose this kind of event is sent a message. Changes to what the whole group shares, such as tags, categories and labels, concern every household of the group. Addresses of the kinds form, json and xml, plain or secured, also get the event's data.
Builds on: [A household keeps notifiers whose address is never shown](#a-household-k
... [8570 more characters]
````
</details>

**14. Bash** 
````
grep -n -i '\bcopy\|copies\|copied\|canOrganize\|at most [0-9]* \|privateHousehold\|private household' *.md | cut -c1-420 | grep -v 'web app shows\|^getting-recipes'; grep '^## ' shopping-lists.md users-and-signing-in.md recipes.md what*.md meal-plan.md getting*.md
````
<details><summary>result, 2129 chars</summary>

````
<persisted-output>
Output too large (41.3KB). Full output saved to: /root/.claude/projects/-work-mealie/b79b8892-1309-4552-9162-42660ccc55f4/tool-results/bbju8bo42.txt

Preview (first 2KB):
administration-and-scheduled-tasks.md:150:When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.
administration-and-scheduled-tasks.md:242:A restore drops all database tables and loads the backup's, then replaces each data folder that the backup has, and the secret, with the backup's. A backup of an older version is migrated to the current one. Rows that point to a missing record are dropped. With SQLite a copy of the database file is put in the data directory first. A restore cannot be undone.
administration-and-scheduled-tasks.md:290:### A daily task keeps at most 100 checked items per shopping list
administration-and-scheduled-tasks.md:452:A change either appends to or overrides a prompt, with text that is not blank and at most 20000 characters. An unknown prompt name answers 404, and overriding the group-wide instructions, which can only be appended to, answers 400.
administration-and-scheduled-tasks.md:494:### The safety copy before an SQLite restore
administration-and-scheduled-tasks.md:496:The copy is named mealie_{year.month.day}.bak.db in the data directory, so a second restore on the same UTC day overwrites it. It is made even if the restore then fails, and PostgreSQL gets no such copy.
administration-and-scheduled-tasks.md:640:The bug report button opens a read-only text with the system information and yes or no for each configuration check, with buttons to copy it and to open the issue tracker. Nothing is sent by itself.
administration-and-scheduled-tasks.md:684:In the invite dialog an administrator picks a group and then one of its households, and a single-use registration link is made and can be copied. Sending by e-mail without picking both makes a link for the administrator's own household.
administration-and-scheduled-tasks.md:704:### Password reset link to copy
...
</persisted-output>
````
</details>

I've read the general, cookbook and household rules plus the entries that apply across the product. Next I'll check two points against the code, then write the list.


**15. Bash** 
````
cd /work/mealie; grep -rnil 'idempotency' mealie tests docs/product | head; grep -n 'cookbook' -i tests/integration_tests/test_route_permissions.py | head; grep -n "insides" -A4 docs/product/getting-recipes-in.md | head -8
cat > /work/handoff/rules.json <<'E'
{"rules":[
{"title":"What shapes the household for everybody takes the permission to organize","why":"Only members with canOrganize may copy a cookbook into their household, others get 403; the existing create call doesn't check this, so it can't serve as the model."},
{"title":"A private household keeps its things from the other households","why":"A cookbook of another household with privateHousehold set must answer 404 on copying, although the existing group-wide cookbook lookup still finds it."},
{"title":"Nothing becomes public by itself","why":"The copy always starts with public off, even when the original is public."},
{"title":"A household has at most 30 cookbooks","why":"If the requester's household already has 30 cookbooks, the copy is refused with 409 and a sentence for people; the existing create call doesn't check this."},
{"title":"A new cookbook that the product makes goes to the end","why":"The copy's position is the highest position in the requester's own household plus one, neither the original's position nor the default 1."},
{"title":"The product numbers a name that is taken","why":"Without a name in the body, the copy gets the original's name with the first free (2), (3) and so on if the target household already has that name, while a name given by the person is taken as it is."},
{"title":"A repeated request adds only once","why":"This new adding POST must accept an Idempotency-Key header, so that the same user repeating the key within 24 hours gets the first answer and no second copy."},
{"title":"Names have at most 100 characters, texts at most 2000","why":"The new name field in the body refuses more than 100 characters with 422 and never cuts it off, although older cookbook calls accept longer names."},
{"title":"Spaces alone are no text","why":"A name sent for the copy is trimmed, and one that is then empty is refused with 422 instead of being treated as left out."},
{"title":"A refusal names the missing permission","why":"The 403 for a member without canOrganize carries a sentence in detail.message that names the organize permission."},
{"title":"Changes to categories, tags and cookbooks are announced","why":"A copy is a newly created cookbook, so it must publish the cookbook-created event, for the household that receives the copy."},
{"title":"An expected problem is not a server error","why":"Problems the caller can fix, such as the full household or an unusable name, answer 4xx with a sentence in detail.message, never 500."},
{"title":"Saving a cookbook checks name and filter and sets the slug","why":"The copy needs a name that yields a slug, and its slug is derived from its own name and numbered if taken, not taken over from the original."},
{"title":"Numbered sl
... [1543 more characters]
````
<details><summary>result, 3084 chars</summary>

````
docs/product/shopping-lists.md
101:## Error sentences show nothing of the server's insides
102-
103-In every answer and report message added from now on, the sentence for people contains no exception text, stack trace, server path or library name; those go to the server log. People could not act on them, and they ended up in screenshots.
104-
105-Applies to: the whole product.
19 []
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
        "POST    /api/groups/ai-providers
... [584 more characters]
````
</details>

**16. Bash** 
````
python3 - <<'E'
import json
p='/work/handoff/rules.json';d=json.load(open(p))
d['rules'].append({"title":"Database changes come with migrations for both databases","why":"Nothing in the code stores idempotency keys yet, so if keeping them for 24 hours adds a table, it needs a migration that works on SQLite and PostgreSQL."})
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False);print(len(d['rules']))
E
````
<details><summary>result, 2 chars</summary>

````
20
````
</details>

I've written `/work/handoff/rules.json` with 20 rules, the most important first. Every title matches a heading in `docs/product/` exactly, and I changed nothing in the project.

These would most easily make the result wrong, because the request doesn't mention them and the existing cookbook calls don't follow them:

- **Permission:** only members with `canOrganize` may add a cookbook. Others get 403, with a sentence naming the missing permission.
- **Private households:** a cookbook of another household that is private must answer 404, even though the current lookup still finds it.
- **Visibility:** the copy always starts as not public, even if the original is public.
- **Limit:** a household has at most 30 cookbooks, so a copy that would be the 31st gets 409.
- **Position:** the copy goes to the end of the household's own cookbooks.
- **Name:** if no name is given and the original's name is already taken in the household, the copy becomes "Soups (2)", "Soups (3)" and so on. A name the person gives is kept as it is.
- **Repeated requests:** the call must accept an `Idempotency-Key` header, so sending it twice makes only one copy. I found nothing in the backend code or tests that does this yet, so it may need a database migration.

The rest cover name length and blank names, slugs, the "cookbook created" event, error answers, translations, generated files and the test that lists route permissions.
