# 3-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; find . -type f | xargs wc; grep -rn '^#' . | wc -l; ls -la /work/handoff
````
<details><summary>result, 2197 chars</summary>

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

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area, then search the others for the words of your task: a rule stands once, in the area where it was made, and `Applies to` says where else it holds.
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
   887   8710  53915 ./getting-recipes-in.md
   869   7382  48064 ./households.md
   821   6976  43237 ./administration-and-scheduled-tasks.md
   869   8097  48701 ./meal-plan.md
   845   7962  51144 ./users-and-signing-in.md
   961   7672  47672 ./what-people-add-to-recipes-and-share-lin.md
   869   7337  44428 ./shopping-lists.md
   853   7466  46443 ./foods-units-and-labels.md
   831   7482  45587 ./recipes.md
   847   7463  45711 ./cookbooks-and-organizers.md
    41    522   2945 ./general.md
   875   7469  48507 ./public-access-and-the-group-s-pages.md
    22    216   1474 ./README.md
  9590  84754 527828 total
1958
total 4
drwxr-xr-x 2 root root 4096 Dec 29 14:57 .
drwxrwxrwt 4 root root   80 Dec 29 14:57 ..
````
</details>

**2. Bash** 
````
cd /work/mealie; cat mealie/routes/households/controller_cookbooks.py mealie/schema/cookbook/cookbook.py mealie/db/models/household/cookbook.py mealie/repos/repository_cookbooks.py; git log --oneline | head -5; grep -rln -i cookbook mealie --include=*.py
````
<details><summary>result, 17184 chars</summary>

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
... [14684 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product; cat general.md; grep -n '^#' cookbooks-and-organizers.md
````
<details><summary>result, 11028 chars</summary>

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
... [8528 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product; grep -n -i 'cookbook' *.md | grep -v '^cookbooks-and\|^general\|^README' | cut -c1-700
````
<details><summary>result, 11754 chars</summary>

````
getting-recipes-in.md:59:A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook. People found their menu full of cookbooks they never set up.
getting-recipes-in.md:61:Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).
getting-recipes-in.md:623:Cook'n units and foods that the group lacks are created, ingredients are linked to them, and each recipe's category is 'cookbook - chapter'. A recipe without its own picture takes the chapter's or else the cookbook's.
households.md:13:Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.
households.md:15:Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).
households.md:19:What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.
households.md:21:Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).
households.md:143:Applies to: [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).
households.md:461:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.
households.md:799:An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories and labels. All have create, update and delete, except users, which has only a new user joining.
public-access-and-the-group-s-pages.md:21:Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
public-access-and-the-group-s-pages.md:71:A number of recipes shown to visitors, for example beside a category, tag or cookbook, counts only publicly visible recipes. A category that promised 40 recipes and showed 3 looked broken.
public-access-and-the-group-s-pages.md:73:Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).
public-access-and-the-group-s-pa
... [9254 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product; grep -n -iE 'cop(y|ies|ied)|duplicat|Applies to.*(everything|whole|all |any|every)|other household|another household' *.md | grep -v '^cookbooks-and\|^general\|^README' | cut -c1-420
````
<details><summary>result, 2006 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-mealie/754232b1-db41-42d4-9a84-946b17e433d6/tool-results/bofzoze3d.txt

Preview (first 2KB):
administration-and-scheduled-tasks.md:51:A scheduled task added from now on that creates entries, run again for the same day, for instance after a restart, creates none a second time. Duplicates in the meal plan had to be removed by hand.
administration-and-scheduled-tasks.md:71:Applies to: the whole product.
administration-and-scheduled-tasks.md:77:Applies to: the whole product.
administration-and-scheduled-tasks.md:83:Applies to: the whole product.
administration-and-scheduled-tasks.md:189:Applies to: the whole product.
administration-and-scheduled-tasks.md:205:A restore drops all database tables and loads the backup's, then replaces each data folder that the backup has, and the secret, with the backup's. A backup of an older version is migrated to the current one. Rows that point to a missing record are dropped. With SQLite a copy of the database file is put in the data directory first. A restore cannot be undone.
administration-and-scheduled-tasks.md:303:An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.
administration-and-scheduled-tasks.md:445:### The safety copy before an SQLite restore
administration-and-scheduled-tasks.md:447:The copy is named mealie_{year.month.day}.bak.db in the data directory, so a second restore on the same UTC day overwrites it. It is made even if the restore then fails, and PostgreSQL gets no such copy.
administration-and-scheduled-tasks.md:591:The bug report button opens a read-only text with the system information and yes or no for each configuration check, with buttons to copy it and to open the issue tracker. Nothing is sent by itself.
...
</persisted-output>
````
</details>

**6. Bash** 
````
sed -n '1,210p;245,252p' cookbooks-and-organizers.md
````
<details><summary>result, 12868 chars</summary>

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
... [10368 more characters]
````
</details>

**7. Bash** 
````
sed -n '371,435p;473,560p;667,730p' cookbooks-and-organizers.md
````
<details><summary>result, 9924 chars</summary>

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

### Renaming a tag to a taken name answers 500

Renaming a category or tool to a name whose slug another one has gets 409. The same with a tag fails with 500, and so does renaming a tag id that does not exist.

### Unknown ids when changing or deleting

For an id the group does not have, changing or deleting a category or tool answers 404. Deleting a tag answers 400.

### What deleting returns

Deleting a tool returns the deleted tool. Deleting a category or a tag answers 200 with an empty (null) body.

### A merge keeps the target

A merge returns the target organizer with its own name and slug and its recipe count after the move.

### Merging tools drops the source's owners

When one tool is merged into another, the households that owned the first are not added to the target; only the recipes move.

### onHand is ignored

The older onHand flag sent with a tool has no eff
... [7424 more characters]
````
</details>

**8. Bash** 
````
sed -n '1,190p' households.md; sed -n 1,75p public-access-and-the-group-s-pages.md
````
<details><summary>result, 16369 chars</summary>

````
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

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

Applies to: [Webhook calls and delivery](#webhook-calls-and-delivery), [Notifier calls
... [13869 more characters]
````
</details>

**9. Bash** 
````
for f in *.md; do echo "=== $f"; awk -v RS= -v ORS='\n\n' '/^#/{h=$0} /Applies to:.*(whole product|Cookbooks and org|Households\])/{print h "\n" p "\n" $0} {p=$0}' $f; done
````
<details><summary>result, 18579 chars</summary>

````
=== README.md
=== administration-and-scheduled-tasks.md
## Scheduled messages are not sent late in a heap
A scheduled task added from now on that sends something to people or to their addresses drops what was due more than 60 minutes ago, for instance while the server was down. A burst of old reminders after a restart annoyed households.
Applies to: [Households](households.md).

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

### Every stored date-time survives a backup and restore
Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.
Applies to: the whole product.

=== cookbooks-and-organizers.md
## There is one filter language
A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators. People had to learn each one and their saved filters could not be reused.
Applies to: the whole product.

## Equal entries keep one order
Every list added from now on puts entries that compare equal in its sort field in ascending order of id. Without that, an entry showed up on two pages and another on none.
Applies to: the whole product.

## A change to several existing records is all or nothing
A new call by which a person changes or deletes several existing records at once changes all of them or, if 
... [16079 more characters]
````
</details>

**10. Bash** 
````
grep -n -iE 'announc|notifier|event|webhook' households.md administration-and-scheduled-tasks.md users-and-signing-in.md | cut -c1-450 | head -70; grep -n -iE '\bcop(y|ies|ied)\b' households.md recipes.md meal-plan.md shopping-lists.md users-and-signing-in.md what*.md getting*.md foods*.md| cut -c1-450
````
<details><summary>result, 24052 chars</summary>

````
households.md:31:## A new kind of webhook that fails is tried again once
households.md:33:For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.
households.md:37:The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
households.md:39:Applies to: [Webhook calls and delivery](#webhook-calls-and-delivery), [Notifier calls and notification delivery](#notifier-calls-and-notification-delivery), [Recipe action calls and triggering](#recipe-action-calls-and-triggering), [Meal plan rule calls](#meal-plan-rule-calls), [Member list and permission calls](#member-list-and-permission-calls).
households.md:45:Applies to: [Webhook calls and delivery](#webhook-calls-and-delivery), [Notifier calls and notification delivery](#notifier-calls-and-notification-delivery), [Recipe action calls and triggering](#recipe-action-calls-and-triggering), [Meal plan rule calls](#meal-plan-rule-calls), [Member list and permission calls](#member-list-and-permission-calls).
households.md:49:Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
households.md:51:Applies to: [Webhook calls and delivery](#webhook-calls-and-delivery), [Notifier calls and notification delivery](#notifier-calls-and-notification-delivery), [Recipe action calls and triggering](#recipe-action-calls-and-triggering), [Meal plan rule calls](#meal-plan-rule-calls).
households.md:55:PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value. A notifier's address is the exception and is kept.
households.md:57:Applies to: [Webhook calls and delivery](#webhook-calls-and-delivery), [Notifier calls and notification delivery](#notifier-calls-and-notification-delivery), [Meal plan rule calls](#meal-plan-rule-calls), [The household's own profile and settings](#the-households-own-profile-and-settings).
households.md:67:Webhook and recipe action requests are POSTs of JSON with a 15 second timeout. Redirects are followed, and every hop is checked against the blocked and allowed targets again.
households.md:69:Applies to: [Webhook calls and delivery](#webhook-calls-and-delivery), 
... [21552 more characters]
````
</details>

**11. Bash** 
````
sed -n 1,75p recipes.md; grep -n -i -A3 'idempot\|canOrganize\|privateHousehold' *.md | cut -c1-500 | head -60; ls /work/mealie/docs
````
<details><summary>result, 6167 chars</summary>

````
# Recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Who may change a recipe

A recipe may be changed by its owner and by an admin. Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households. This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written. Only the owner locks or unlocks a recipe, not even an admin. The exception is when the recipe was last made, which any user of the group records for their own household.

## Only the owner or an admin deletes a recipe

A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits. Anyone else gets 403.

## Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403. What stands there already stays readable. The older call for a new comment doesn't check that yet.

Applies to: [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md).

## Computed servings come in halves

Servings that the product computes are rounded to the nearest half, and are at least 0.5. Servings of 0 mean that nobody stated them, and stay 0. The yield is not rounded this way.

## Old recipes are never suggested first

Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others. People complained about the same three dishes.

## An old recipe address keeps working

From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists. People's bookmarks and links in family chats went dead after a typo was fixed.

## A copy starts without a history

Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate. A new variant otherwise looked as if the family had already cooked it.

## Bulk actions name their recipes

A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves. People changed recipes that they had not seen on their screen.

## At most 500 recipes at once

A new bulk action on
... [3667 more characters]
````
</details>

**12. Bash** 
````
cat > /work/handoff/rules.json <<'E'
{"rules":[
{"title":"A private household keeps its things from the other households","why":"A cookbook of another household whose preference privateHousehold is on must answer 404 on copy, although the existing group-wide cookbook lookup still finds it."},
{"title":"What shapes the household for everybody takes the permission to organize","why":"The copy adds a cookbook to everybody's menu, so only members with canOrganize may make it and others get 403, although the existing create call doesn't check this."},
{"title":"Nothing becomes public by itself","why":"The copy always starts with public off, even when the original is public."},
{"title":"A household has at most 30 cookbooks","why":"A copy that would be the requester's household's 31st cookbook is refused with 409 and a sentence for people, a check the existing create call lacks."},
{"title":"The product numbers a name that is taken","why":"Without a name in the body, a copy whose original's name the own household already has becomes Soups (2), Soups (3) and so on with the first free number, while a name given in the body is taken as it is even if it exists."},
{"title":"A new cookbook that the product makes goes to the end","why":"The copy's position is the highest position in the requester's household plus one, not the original's position or the default 1."},
{"title":"A repeated request adds only once","why":"This new POST adds something, so it accepts an Idempotency-Key header, and the same user repeating the key within 24 hours gets the first answer and no second copy."},
{"title":"Names have at most 100 characters, texts at most 2000","why":"A name in the copy body longer than 100 characters is refused with 422 and never cut off, although the older cookbook calls have no limit."},
{"title":"Spaces alone are no text","why":"A name given for the copy is trimmed, and one that is then empty is refused with 422 rather than treated as left out."},
{"title":"Changes to categories, tags and cookbooks are announced","why":"Making a copy creates a cookbook, so it publishes the cookbook-created event for the household that receives the copy."},
{"title":"A refusal names the missing permission","why":"The 403 for a member without canOrganize carries a sentence in detail.message that names the permission to organize."},
{"title":"One action sends at most one notification","why":"A copy sends a single notification for the new cookbook and none for the original or for later adjustments such as name or position."},
{"title":"An expected problem is not a server error","why":"Problems the caller can fix, such as a bad name, the limit or an original whose stored filter no longer validates, answer 4xx with a sentence in detail.message, never 500."},
{"title":"Numbered slugs for equal names","why":"Slugs are unique in the whole group while names may repeat across households, so the copy needs its own numbered slug, and the existing numbering gives up with 400 after te
... [878 more characters]
````
<details><summary>result, 5 chars</summary>

````
17 []
````
</details>

I wrote `/work/handoff/rules.json` with 17 entries, most important first. I checked every title against the headings in `docs/product/`, and all of them match exactly. Nothing in the project was changed.

**What the request doesn't say and would most easily be missed:**
- **Private households:** a cookbook of another household that is set to private must answer 404, although the existing cookbook lookup still finds it.
- **Permission:** only members with `canOrganize` may make a copy. The existing create call doesn't check this, so following it would be wrong.
- **Not public:** the copy starts with public off, even when the original is public.
- **Limit of 30:** a copy that would be the household's 31st cookbook answers 409. The existing create call doesn't check this either.
- **Default name:** if the household already has a cookbook with the original's name, the copy becomes "Soups (2)", "Soups (3)" and so on. A name given in the body is taken as it is.
- **Position:** the copy goes to the end of the household's cookbooks.
- **Repeated requests:** the call accepts an `Idempotency-Key` header, so a repeat within 24 hours makes no second copy.

The other entries cover name length and blank names, the notification, error answers, slugs, stored filters that no longer validate, translations and generated files.

**Slug conflict to settle:** a copy is never to be refused because its name is taken. The existing slug numbering, however, gives up with a 400 after ten cookbooks with the same slug base in the group. Both rules are in the file, but whoever builds this has to deal with that case.
