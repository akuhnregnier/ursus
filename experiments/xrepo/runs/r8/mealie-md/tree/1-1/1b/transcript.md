# 1-1 / 1b


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/product && cat docs/product/README.md && ls /work/handoff
````
<details><summary>result, 3820 chars</summary>

````
On branch main
nothing to commit, working tree clean
fa830d6 fix: close gaps found in the review of comment answers
48af83b feat: answer recipe comments
4f7a48d fix: answer bad trip requests with a clear 4xx
0fa5d87 feat: finish a shopping trip and list past trips
d2e4465 Initial commit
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

After the merge these files have to be true for the cod
... [1320 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product && find . -type f | xargs wc -c && cat general.md cooking/*.md; ls accounts
````
<details><summary>result, 2107 chars</summary>

````
<persisted-output>
Output too large (39.3KB). Full output saved to: /root/.claude/projects/-work-mealie/25140ef1-ecf2-4da2-a318-f920ea91adf0/tool-results/b50xybyvw.txt

Preview (start and end):
 12387 ./cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13646 ./cooking/recipes/cookbooks-organizers/query-filters.md
  9272 ./cooking/recipes/cookbooks-organizers/cookbooks.md
  1412 ./cooking/recipes/cookbooks-organizers/general.md
 10718 ./cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  6068 ./cooking/recipes/comments-ratings-sharing/comments.md
  7611 ./cooking/recipes/comments-ratings-sharing/share-links.md
[… 37.5KB omitted …]
A category that promised 40 recipes and showed 3 looked broken.

Holds in: [Public groups](public-access/exploring-public-groups.md), [Categories, tags and tools](recipes/cookbooks-organizers/categories-tags-tools.md), [Cookbooks](recipes/cookbooks-organizers/cookbooks.md).

## Opening up says how much becomes visible

A new control that makes a group or household public first shows the number of recipes that anyone will then be able to read, and changes nothing until the person confirms.
People flipped the switch without knowing how much it opened.

Holds in: [Group settings](public-access/group-settings.md), [Writing and deleting recipes](recipes/recipe-basics/writing-and-deleting.md).

## Lists by name ignore case and accents

A new list that is ordered by name ignores upper and lower case and accents, so that apple, Éclair and Zucchini come in this order.
Entries at the very end because of a small letter or an accent were taken for missing.

Holds in: [Public groups](public-access/exploring-public-groups.md), [Recipe search and suggestions](recipes/recipe-basics/search-and-suggestions.md), [Categories, tags and tools](recipes/cookbooks-organizers/categories-tags-tools.md), [Cookbooks](recipes/cookbooks-organizers/cookbooks.md), [Foods, units and labels](foods-units-labels/stored-data-and-api.md), [Members and invitations](households/members-and-invitations.md).
administration
general.md
users
</persisted-output>
````
</details>

**3. Bash** 
````
cat general.md; find . -type f | sort
````
<details><summary>result, 22182 chars</summary>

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
... [19682 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product/cooking && cat general.md shopping-lists/general.md shopping-lists/trips.md shopping-lists/lists-and-items.md
````
<details><summary>result, 2158 chars</summary>

````
<persisted-output>
Output too large (36.3KB). Full output saved to: /root/.claude/projects/-work-mealie/25140ef1-ecf2-4da2-a318-f920ea91adf0/tool-results/b5360oqs9.txt

Preview (start and end):
# Rules for cooking: recipes, meals and households

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

## Integration and rule lists are paged, newest first

[… 34.4KB omitted …]
When both merged items record the same recipe, the times are summed and the quantity for one time of the recipe is taken from the incoming item.

### Food and unit merges do not combine items

Merging two foods or two units reassigns the items but does not combine those that have become the same thing; they stay side by side until a later item change merges them.

## What is stored and derived

Which values of lists and items are saved as sent, and which the server works out when answering.

### The label is guessed only at creation

Only a newly created item gets a label looked up for it; changing an item's food or note later picks no new one.

### Matching a label by the item's text

The approximate match compares the item as displayed, quantity and unit included, with the names, plural names and aliases of the group's foods, and needs a similarity of 80 out of 100.

### Items come with a display text

Each returned item has a display text built from quantity, unit, food and note.
A quantity of 0 is left out together with the unit, and the unit's abbreviation and plural forms are used as the unit is set up.

### Fractions in the display text

The quantity is shown as a fraction, such as 2 ¾, unless the item's unit is set not to use fractions, in which case it is a rounded decimal number.

### Recent activity does not reorder lists

A list's last-updated time moves with its items, but the list overview is ordered by creation unless the caller asks for another order.
</persisted-output>
````
</details>

**5. Bash** 
````
cat shopping-lists/recipes-on-lists.md shopping-lists/web-app-pages.md households/general.md households/members-and-invitations.md
````
<details><summary>result, 26614 chars</summary>

````
# Shopping for recipes

## Recipes on lists

Putting the ingredients of recipes on a list and taking them off again.

### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
The request may name the ingredients to add.
Any recipe of the group can be added; one of another group is refused with 404.
The list records the recipe and adds up the times.

### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
Named ingredients are added regardless.

### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

### A list shows a recipe while unchecked items draw on it

After items change, a recipe that no unchecked item records leaves the list.
Unchecking an item brings its recipes back.
Deleting a recipe removes its records from lists and items; the items stay.

## Adding recipes in detail

POST /lists/{id}/recipe turns the ingredients of one or more recipes into items and records the recipes on the list.

### On hand is judged by the list's household

Whether a food is on hand is decided by the household of the list, also when the recipe belongs to another household of the group, and for ingredients of recipes used inside it.

### All recipes are checked before adding

If one recipe in the request is unknown or of another group, the whole request answers 404 and none of the recipes is added.

### Adding a recipe answers with the list

The add call answers 200 with the updated list, not with the created and updated items; those are only announced to the household's notifiers.

### Named ingredients are taken as sent

In
... [24114 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product && grep -rniE "on hand|onhand|in the cupboard|trip|checked|bought|whoever made|who made" --include=*.md . | grep -v "shopping-lists/trips.md\|shopping-lists/lists-and-items.md"
````
<details><summary>result, 18852 chars</summary>

````
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:6:Only whether a tool is on hand differs from household to household.
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:127:### onHand is ignored
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:129:The older onHand flag sent with a tool has no effect; which households own a tool is set through householdsWithTool.
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:200:### On Hand is not saved when a tool is created in the dialog
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:202:The create dialog for a tool has an On Hand box, but the tool is created without any owning household even when it is ticked.
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:206:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:255:The tables show name and recipe count, the tool table also On Hand for the user's household; the shown columns can be sorted and the ID column is hidden until chosen.
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:261:For a tool they also have an On Hand box, and here it is saved for the user's household on creation too.
./cooking/recipes/cookbooks-organizers/cookbooks.md:77:The position is not checked, negative numbers included.
./cooking/recipes/cookbooks-organizers/cookbooks.md:112:### Stored filters are not rechecked on reading
./cooking/recipes/cookbooks-organizers/cookbooks.md:114:A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.
./cooking/recipes/comments-ratings-sharing/share-links.md:45:Every user of the group lists the group's share links, all or those of one recipe, reads one, and revokes it, whoever made it.
./cooking/recipes/comments-ratings-sharing/share-links.md:122:### The group in a shared page address is not checked
./cooking/recipes/comments-ratings-sharing/share-links.md:146:The dialog lists the recipe's links, whoever made them, each shown by its expiry date with buttons to revoke, copy and show a QR code.
./cooking/recipes/comments-ratings-sharing/general.md:7:A comment or timeline event is changed or deleted only by the user who made it or by an admin.
./cooking/recipes/recipe-basics/search-and-suggestions.md:92:### Without foods or tools, what is on hand is used
./coo
... [16352 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie && git show --stat HEAD~3..HEAD && grep -rniE "on_hand|onhand|households_with_ingredient_food|\.checked\b|trip" mealie --include=*.py | grep -v "alembic/versions" | head -80
````
<details><summary>result, 12531 chars</summary>

````
commit fa830d6628b3ae9b57fea194b90b7e2ff7e066c8
Author: Dev <dev@localhost>
Date:   Wed Dec 30 01:34:08 2026 +0000

    fix: close gaps found in the review of comment answers
    
    A repeated answer request adds nothing even after the answer or what it
    answered was deleted. The new call gives a sentence in detail.message for a
    text it refuses, and 404 for a missing comment with any UUID. Two headings of
    the record now agree with their entries.

 .../recipes/comments-ratings-sharing/comments.md   |  4 +-
 .../recipes/comments-ratings-sharing/general.md    |  2 +-
 frontend/app/lib/api/types/recipe.ts               |  2 +-
 ...31-00.00.00_8b2d5f0c7a41_add_comment_answers.py | 17 +++++++-
 mealie/db/models/recipe/comment.py                 | 18 +++++++-
 mealie/lang/messages/en-US.json                    |  4 ++
 mealie/repos/repository_recipe_comments.py         | 38 +++++++++++------
 mealie/routes/comments/__init__.py                 | 26 ++++++++----
 mealie/schema/recipe/recipe_comments.py            | 15 +++----
 .../test_recipe_comment_answers.py                 | 48 ++++++++++++++++++----
 10 files changed, 129 insertions(+), 45 deletions(-)

commit 48af83bc3ea81b12a5b3302e4de070f029651ab9
Author: Dev <dev@localhost>
Date:   Wed Dec 30 01:30:00 2026 +0000

    feat: answer recipe comments
    
    POST /api/comments/{id}/replies answers a comment, and the comment list of a
    recipe returns each comment with its replies. Answers move up when the comment
    above them is deleted, are left out of everything read without sign-in, and
    accept an Idempotency-Key.

 .../public-access/exploring-public-groups.md       |   2 +-
 .../recipes/comments-ratings-sharing/comments.md   |  30 +-
 .../recipes/comments-ratings-sharing/general.md    |   3 +-
 .../comments-ratings-sharing/share-links.md        |   4 +-
 docs/product/general.md                            |   2 +-
 frontend/app/lib/api/types/household.ts            |   2 +
 frontend/app/lib/api/types/recipe.ts               |  17 ++
 ...31-00.00.00_8b2d5f0c7a41_add_comment_answers.py |  40 +++
 mealie/db/fixes/fix_migration_data.py              |   8 +-
 mealie/db/models/recipe/comment.py                 |  21 +-
 mealie/repos/repository_factory.py                 |   5 +-
 mealie/repos/repository_recipe_comments.py         |  62 +++++
 mealie/routes/comme
... [10031 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/docs/product/cooking && sed -n 1,200p general.md
````
<details><summary>result, 11602 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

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

Why: An update must not be able to move a stored item out of the scope of the household that is changing it.

## A planned meal keeps its amount
... [9102 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/docs/product/cooking/shopping-lists && cat general.md trips.md
````
<details><summary>result, 5099 chars</summary>

````
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what each shopping trip bought.
The API is under /api/households/shopping.

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

## A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list.
What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
The older calls for renaming and deleting a list don't check that yet.

## Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

## Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

## Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

## Shopping list: a household's named list of items

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.

## Shopping list item: one thing to buy

An item is on one list.
It has a quantity, optionally a unit, a food, a note, a label, free-form extras, a checked state and a position.
For each recipe it came from it records the quantity the recipe needs once and how many times it was added.

## Changes to lists and items are announced

Creating, cha
... [2599 more characters]
````
</details>

**10. Bash** 
````
cat lists-and-items.md
````
<details><summary>result, 14436 chars</summary>

````
# Lists and items

## Unknown item ids are skipped

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
Only reading a single item answers 404.

## A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

## Paged reads of lists and items

Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.

## Extras are replaced as a whole

The extras of lists and items are free key-value pairs.
A change stores exactly the pairs sent, and a change without extras removes all of them.

## New items go to the end of the list

Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
People lost new entries in the middle of a list they had sorted.

## One call takes at most 100 items

Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
A very large paste once left the app hanging in the shop.

## Checking says the state it wants

Every further call that checks items takes checked as true or false and never flips the current state.
Two people tapping the same item unchecked it again.

## A moved item arrives as it was

Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
People had to retype details that got lost on the way.

## A household has at most 50 shopping lists

Whatever is added from now on that would give a household its 51st shopping list answers 409 with a sentence for people in detail.message; the older call for creating a list doesn't check it yet.
Forgotten lists made the right one hard to find.

## A label order is sent complete

Every further way of setting a list's label order takes the ids of all labels of the list, each exactly once; a missing, repeated or unknown one is refused with 422 and the order stays.
Partial updates left two labels on the same positi
... [11936 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie && cat mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 2149 chars</summary>

````
<persisted-output>
Output too large (31.2KB). Full output saved to: /root/.claude/projects/-work-mealie/25140ef1-ecf2-4da2-a318-f920ea91adf0/tool-results/bwqtuhoff.txt

Preview (start and end):
from collections.abc import Iterable
from typing import cast

from pydantic import UUID4
from sqlalchemy import select

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models.recipe.ingredient import RecipeIngredientModel
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.household.group_shopping_list import (
[… 29.3KB omitted …]
        )

        # Decrement the list recipe reference count
        updated_list = self.shopping_lists.get_one(shopping_list.id)
        for recipe_ref in updated_list.recipe_references:  # type: ignore
            if recipe_ref.recipe_id != recipe_id or recipe_ref.recipe_quantity is None:
                continue

            recipe_ref.recipe_quantity -= recipe_decrement

            if recipe_ref.recipe_quantity <= 0.0:
                self.list_refs.delete(recipe_ref.id)

            else:
                self.list_refs.update(recipe_ref.id, recipe_ref)

            break

        return self.shopping_lists.get_one(shopping_list.id), items  # type: ignore

    def create_one_list(self, data: ShoppingListCreate, owner_id: UUID4):
        create_data = data.cast(ShoppingListSave, group_id=self.repos.group_id, user_id=owner_id)
        new_list = self.shopping_lists.create(create_data)  # type: ignore

        labels = self.repos.group_multi_purpose_labels.page_all(
            PaginationQuery(page=1, per_page=-1, order_by="name", order_direction=OrderDirection.asc)
        )
        label_settings = [
            ShoppingListMultiPurposeLabelCreate(shopping_list_id=new_list.id, label_id=label.id, position=i)
            for i, label in enumerate(labels.items)
        ]

        self.repos.shopping_list_multi_purpose_labels.create_many(label_settings)
        return self.shopping_lists.get_one(new_list.id)
</persisted-output>
````
</details>

**12. Bash** 
````
cat mealie/routes/households/controller_shopping_lists.py; cat mealie/repos/repository_shopping_trips.py mealie/db/models/household/shopping_trip.py 2>/dev/null; ls mealie/db/models/household/
````
<details><summary>result, 22815 chars</summary>

````
from collections.abc import Callable
from functools import cached_property

from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
from pydantic import UUID4, field_validator

from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParams,
    ShoppingListAddRecipeParamsBulk,
    ShoppingListCreate,
    ShoppingListItemCreate,
    ShoppingListItemOut,
    ShoppingListItemPagination,
    ShoppingListItemsCollectionOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListMultiPurposeLabelUpdate,
    ShoppingListOut,
    ShoppingListPagination,
    ShoppingListRemoveRecipeParams,
    ShoppingListSave,
    ShoppingListSummary,
    ShoppingListUpdate,
)
from mealie.schema.household.shopping_trip import ShoppingTripOut, ShoppingTripPagination
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse, SuccessResponse
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventShoppingListData,
    EventShoppingListItemBulkData,
    EventTypes,
)
from mealie.services.household_services.shopping_lists import ShoppingListService

item_router = APIRouter(prefix="/households/shopping/items", tags=["Households: Shopping List Items"])


def publish_list_item_events(publisher: Callable, items_collection: ShoppingListItemsCollectionOut) -> None:
    items_by_list_id: dict[UUID4, list[ShoppingListItemOut]]
    if items_collection.created_items:
        items_by_list_id = {}
        for item in items_collection.created_items:
            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)

        for shopping_list_id, items in items_by_list_id.items():
            publisher(
                EventTypes.shopping_list_updated,
                document_data=EventShoppingListItemBulkData(
                    operation=EventOperation.create,
                    shopping_list_id=shopping_list_id,
                    shopping_list_item_ids=[item.id for item in items],
                ),
                # since these are all the same shopping list, they share a group_id and household_id
                group_id=items[0].group_id,
                household_id=items[0].household_id,
            )

    if items_collection.updated_items:
   
... [20315 more characters]
````
</details>

**13. Bash** 
````
grep -rn "ShoppingListItem(\|shopping_list_item\|ShoppingListService\|households_with_ingredient_food\|ingredient_foods_on_hand" mealie --include=*.py | grep -v "alembic\|^mealie/schema/.*__init__\|services/household_services/shopping_lists.py\|controller_shopping_lists" ; sed -n 200,360p mealie/db/models/recipe/ingredient.py; cat mealie/db/models/household/shopping_list.py | sed -n 1,140p
````
<details><summary>result, 19079 chars</summary>

````
mealie/schema/recipe/recipe_ingredient.py:202:    households_with_ingredient_food: list[str] = []
mealie/schema/recipe/recipe_ingredient.py:240:            selectinload(IngredientFoodModel.households_with_ingredient_food),
mealie/schema/recipe/recipe_ingredient.py:247:    @field_validator("households_with_ingredient_food", mode="before")
mealie/schema/household/group_shopping_list.py:50:    shopping_list_item_id: UUID4
mealie/db/models/recipe/ingredient.py:218:    households_with_ingredient_food: Mapped[list[Household]] = orm.relationship(
mealie/db/models/recipe/ingredient.py:219:        "Household", secondary=households_to_ingredient_foods, back_populates="ingredient_foods_on_hand"
mealie/db/models/recipe/ingredient.py:268:            "households_with_ingredient_food",
mealie/db/models/recipe/ingredient.py:320:        households_with_ingredient_food: list[str] | None = None,
mealie/db/models/recipe/ingredient.py:331:        if not households_with_ingredient_food:
mealie/db/models/recipe/ingredient.py:332:            self.households_with_ingredient_food = []
mealie/db/models/recipe/ingredient.py:334:            self.households_with_ingredient_food = (
mealie/db/models/recipe/ingredient.py:336:                .filter(Household.group_id == group_id, Household.slug.in_(households_with_ingredient_food))
mealie/db/models/recipe/api_extras.py:61:    __tablename__ = "shopping_list_item_extras"
mealie/db/models/recipe/api_extras.py:62:    shopping_list_item_id: FilterableColumn[GUID | None] = mapped_column(
mealie/db/models/recipe/api_extras.py:63:        GUID, sa.ForeignKey("shopping_list_items.id"), index=True
mealie/db/models/recipe/labels.py:28:    shopping_list_items: Mapped[list[ShoppingListItem]] = orm.relationship("ShoppingListItem", back_populates="label")
mealie/db/models/recipe/recipe.py:161:    shopping_list_item_refs: Mapped[list[ShoppingListItemRecipeReference]] = orm.relationship(
mealie/db/models/household/shopping_list.py:26:    __tablename__ = "shopping_list_item_recipe_reference"
mealie/db/models/household/shopping_list.py:29:    shopping_list_item: Mapped[ShoppingListItem] = orm.relationship(
mealie/db/models/household/shopping_list.py:32:    shopping_list_item_id: FilterableColumn[GUID] = mapped_column(
mealie/db/models/household/shopping_list.py:33:        GUID, ForeignKey("shopping_list_items.id"), primary_key=True, index=True
mealie/db/models/household/shopping_list.py:37:    recipe: Mapped[RecipeModel | None] = orm.relationship("RecipeMod
... [16579 more characters]
````
</details>

I've read the shopping and cooking rules. Next I'm reading the list service to find every path that can check an item.


**14. Bash** 
````
sed -n 1,330p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 14650 chars</summary>

````
from collections.abc import Iterable
from typing import cast

from pydantic import UUID4
from sqlalchemy import select

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models.recipe.ingredient import RecipeIngredientModel
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParamsBulk,
    ShoppingListCreate,
    ShoppingListItemBase,
    ShoppingListItemCreate,
    ShoppingListItemOut,
    ShoppingListItemRecipeRefCreate,
    ShoppingListItemRecipeRefOut,
    ShoppingListItemRecipeRefUpdate,
    ShoppingListItemsCollectionOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListMultiPurposeLabelCreate,
    ShoppingListOut,
    ShoppingListSave,
)
from mealie.schema.household.shopping_trip import ShoppingTripOut
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodOut,
    IngredientUnitCreate,
    IngredientUnitOut,
    RecipeIngredient,
)
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.schema.user.user import PrivateUser
from mealie.services.parser_services._base import DataMatcher
from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit


class ShoppingListService:
    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80

    def __init__(self, repos: AllRepositories):
        self.repos = repos
        self.shopping_lists = repos.group_shopping_lists
        self.list_items = repos.group_shopping_list_item
        self.list_item_refs = repos.group_shopping_list_item_references
        self.list_refs = repos.group_shopping_list_recipe_refs
        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)

    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
        """The item's unit, looked up by id when only the id is set."""
        if item.unit:
            return item.unit
        return self.data_matcher.units_by_id.get(item.unit_id) if item.unit_id else None

    def can_merge(self, item1: ShoppingListItemBase, item2: ShoppingListItemBase) -> bool:
        """Check to see if this item can be merged with another item"""

        if any(
            [
                item1.checked,
                item2.checked,
... [12150 more characters]
````
</details>

**15. Bash** 
````
sed -n 330,720p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 16274 chars</summary>

````
            for existing_item in existing_items_map[create_item.shopping_list_id]:
                if not self.can_merge(existing_item, create_item):
                    continue

                updated_existing_item = self.merge_items(create_item, existing_item).cast(
                    ShoppingListItemUpdateBulk, id=existing_item.id
                )
                update_items.append(updated_existing_item.cast(ShoppingListItemUpdateBulk, id=existing_item.id))
                merged = True
                break

            if merged or create_item.quantity < 0:
                continue

            # create the item
            if auto_find_labels:
                create_item.label_id = self.find_matching_label(create_item)

            filtered_create_items.append(create_item)

        created_items = self.list_items.create_many(filtered_create_items) if filtered_create_items else []
        updated_items = self.list_items.update_many(update_items) if update_items else []

        for list_id in {item.shopping_list_id for item in created_items + updated_items}:
            self.remove_unused_recipe_references(list_id)

        return ShoppingListItemsCollectionOut(
            created_items=created_items, updated_items=updated_items, deleted_items=[]
        )

    def bulk_update_items(self, update_items: list[ShoppingListItemUpdateBulk]) -> ShoppingListItemsCollectionOut:
        # Items are household-scoped, but the target list in the body is not, so it is checked separately.
        self._require_lists_in_scope(item.shopping_list_id for item in update_items)

        self.keep_omitted_recipe_references(update_items)
        recipe_ids_to_restore = self.get_recipe_ids_to_restore(update_items)

        # consolidate items to be created
        consolidated_update_items: list[ShoppingListItemUpdateBulk] = []
        delete_items: set[UUID4] = set()
        seen_update_ids: set[UUID4] = set()
        for update_item in update_items:
            # if the same item appears multiple times in one request, ignore all but the first instance
            if update_item.id in seen_update_ids:
                continue

            seen_update_ids.add(update_item.id)

            merged = False
            for i, filtered_item in enumerate(consolidated_update_items):
                if not self.can_merge(update_item, filtered_item):
                    continue

                consolidated_update_items[i] = self.merge_items(update_item, filtered_item).cast(
 
... [13774 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie/docs/product/cooking && sed -n 200,330p general.md; grep -n -B2 -A22 "A food change sets\|### A household marks\|Households on hand\|in use as soon\|### A food change that\|onHand\|on hand" foods-units-labels/stored-data-and-api.md | head -90
````
<details><summary>result, 10831 chars</summary>

````
Every further way of putting a recipe on a list takes a number of times above 0 and at most 20; anything else is refused with 422.
A typo once filled a list with flour for a bakery.

Holds in: [Recipes on lists](shopping-lists/recipes-on-lists.md), [The recipe page](recipes/recipe-basics/recipe-page.md).

## Shopping text creates no food

Whatever turns text into shopping list items from now on uses a food only if the group already has it, and otherwise keeps the whole text as the item's note; it never creates a food.
Every typo became another food in the search.

Holds in: [Lists and items](shopping-lists/lists-and-items.md), [Shopping pages](shopping-lists/web-app-pages.md), [Matching and measures](foods-units-labels/matching-and-measures.md).

## Items without a label come last

Every further view, export or print of a list grouped by label follows that list's label order and puts items without a label after all the others.
Unsorted items at the top sent people back and forth through the shop.

Holds in: [Shopping pages](shopping-lists/web-app-pages.md), [Foods, units and labels](foods-units-labels/stored-data-and-api.md).

## What shapes the household for everybody takes the permission to organize

Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403.
The older calls for creating them don't check that yet.
A single entry on a board or a list shapes nothing.

Holds in: [Webhooks and notifiers](households/webhooks-notifiers-actions.md), [Meal plan rules](meal-plan/random-meals-and-rules.md), [Cookbooks](recipes/cookbooks-organizers/cookbooks.md).

## A private household keeps its things from the other households

What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404.
The older calls for reading cookbooks still show them.

Holds in: [Household preferences](households/preferences-and-profile.md), [Cookbooks](recipes/cookbooks-organizers/cookbooks.md), [Share links](recipes/comments-ratings-sharing/share-links.md), [Lists and items](shopping-lists/lists-and-items.md).

## Weeks start on the household's first day

Whatever from now on groups or counts days by week starts the week on the household's preference firstDayOfWeek, not on Monday or on the server's locale.
A week that began on the wrong day split the weekend's coo
... [8331 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie && cat tests/integration_tests/user_household_tests/test_shopping_trips.py | sed -n 1,140p; grep -n "def test\|finish-not\|403" tests/integration_tests/user_household_tests/test_shopping_trips.py; grep -n "finish\|shopping" mealie/lang/messages/en-US.json; grep -rn "finish" tests --include=*.py -il; grep -rn "def forbidden\|def not_found" -A8 mealie/routes/_base/permissions.py
````
<details><summary>result, 9906 chars</summary>

````
from datetime import timedelta
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import ShoppingTrip, ShoppingTripItem
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, IngredientUnitSave, RecipeIngredient
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventOperation
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_list(api_client: TestClient, user: TestUser, name: str | None = None) -> str:
    response = api_client.post(
        api_routes.households_shopping_lists, json={"name": name or random_string()}, headers=user.token
    )
    assert response.status_code == 201
    return response.json()["id"]


def add_item(api_client: TestClient, user: TestUser, list_id: str, **data) -> dict:
    data = {"shoppingListId": list_id, "note": random_string(), **data}
    response = api_client.post(api_routes.households_shopping_items, json=data, headers=user.token)
    assert response.status_code == 201
    return response.json()["createdItems"][0]


def get_list(api_client: TestClient, user: TestUser, list_id: str) -> dict:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    assert response.status_code == 200
    return response.json()


def finish(api_client: TestClient, user: TestUser, list_id: str, key: str | None = None):
    headers = {**user.token, "Idempotency-Key": key} if key else user.token
    return api_client.post(api_routes.households_shopping_lists_item_id_finish(list_id), headers=headers)


def get_trips(api_client: TestClient, user: TestUser, **params) -> list[dict]:
    params = {"perPage": -1, **params}
    response = api_client.get(api_routes.households_shopping_trips, params=params, headers=user.token)
    assert response.status_code == 200
    return response.json()["items"]


def test_finish_moves_checked_items_into_a_trip(api_client: TestClient, unique_user: TestUser):
    unit = unique_user.repos.ingredient_units.create(
        IngredientUnitSave(name=random_string(), group_id=unique_user.group_id)
    )
... [7406 more characters]
````
</details>

**18. Bash** 
````
grep -rn -A14 "households_to_ingredient_foods = " mealie/db/models; grep -n -A32 "def update_many\|def delete_many\|def create_many" mealie/repos/repository_generic.py; grep -n -B3 -A20 "class ShoppingListItemBase\|class ShoppingListUpdate\b\|class ShoppingListUpdate(" mealie/schema/household/group_shopping_list.py; grep -rn "list_items\|class ShoppingList(" -A2 mealie/db/models/household/shopping_list.py | head -30
````
<details><summary>result, 8205 chars</summary>

````
mealie/db/models/recipe/ingredient.py:21:households_to_ingredient_foods = sa.Table(
mealie/db/models/recipe/ingredient.py-22-    "households_to_ingredient_foods",
mealie/db/models/recipe/ingredient.py-23-    SqlAlchemyBase.metadata,
mealie/db/models/recipe/ingredient.py-24-    sa.Column("household_id", GUID, sa.ForeignKey("households.id"), index=True),
mealie/db/models/recipe/ingredient.py-25-    sa.Column("food_id", GUID, sa.ForeignKey("ingredient_foods.id"), index=True),
mealie/db/models/recipe/ingredient.py-26-    sa.UniqueConstraint("household_id", "food_id", name="household_id_food_id_key"),
mealie/db/models/recipe/ingredient.py-27-)
mealie/db/models/recipe/ingredient.py-28-
mealie/db/models/recipe/ingredient.py-29-
mealie/db/models/recipe/ingredient.py-30-def resolve_substitutions(
mealie/db/models/recipe/ingredient.py-31-    session: Session,
mealie/db/models/recipe/ingredient.py-32-    group_id: GUID | None,
mealie/db/models/recipe/ingredient.py-33-    substitutions: list[dict] | None,
mealie/db/models/recipe/ingredient.py-34-    exclude_food_id: GUID | None = None,
mealie/db/models/recipe/ingredient.py-35-) -> list[tuple[GUID | None, str | None]]:
200:    def create_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
201-        new_documents = []
202-        try:
203-            for document in data:
204-                document = document if isinstance(document, dict) else document.model_dump()
205-                new_document = self.model(session=self.session, **document)
206-                new_documents.append(new_document)
207-
208-            self.session.add_all(new_documents)
209-            self.session.commit()
210-        except Exception:
211-            self.session.rollback()
212-            raise
213-
214-        for created_document in new_documents:
215-            self.session.refresh(created_document)
216-
217-        return [self.schema.model_validate(x) for x in new_documents]
218-
219-    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> Schema:
220-        """Update a database entry.
221-        Args:
222-            session (Session): Database Session
223-            match_value (str): Match "key"
224-            new_data (str): Match "value"
225-
226-        Returns:
227-            dict: Returns a dictionary representation of the database entry
228-        """
229-        new_data = new_data if isinstance(new_data, dict) else new_data.model_dump()
230-
231-        entry = 
... [5705 more characters]
````
</details>

**19. Bash** 
````
sed -n 140,212p tests/integration_tests/user_household_tests/test_shopping_trips.py; sed -n 381,402p tests/integration_tests/user_household_tests/test_shopping_trips.py; grep -rn "def user_tuple\|def h2_user" -A50 tests/fixtures/fixture_users.py | head -90
````
<details><summary>result, 7480 chars</summary>

````
    assert response.status_code == 404
    assert response.json()["detail"]["message"]
    assert len(get_list(api_client, unique_user, list_id)["listItems"]) == 1

    trip_id = finish(api_client, unique_user, list_id).json()["id"]
    assert trip_id not in [trip["id"] for trip in get_trips(api_client, h2_user)]


@pytest.mark.parametrize("add_unchecked", [False, True])
def test_finish_with_nothing_checked(api_client: TestClient, unique_user: TestUser, add_unchecked: bool):
    list_id = create_list(api_client, unique_user)
    if add_unchecked:
        add_item(api_client, unique_user, list_id)
    before = get_trips(api_client, unique_user)

    response = finish(api_client, unique_user, list_id)

    assert response.status_code == 409
    assert response.json()["detail"]["message"]
    assert get_trips(api_client, unique_user) == before


def test_finish_takes_the_owner_or_a_household_manager(api_client: TestClient, user_tuple: list[TestUser]):
    owner, housemate = user_tuple
    list_id = create_list(api_client, owner)
    add_item(api_client, owner, list_id, checked=True)

    response = finish(api_client, housemate, list_id)
    assert response.status_code == 403
    assert "manage the household" in response.json()["detail"]["message"]
    assert len(get_list(api_client, owner, list_id)["listItems"]) == 1

    housemate.repos.users.patch(housemate.user_id, {"can_manage_household": True})
    try:
        response = finish(api_client, housemate, list_id)
        assert response.status_code == 200
        assert response.json()["createdBy"]["id"] == str(housemate.user_id)
    finally:
        housemate.repos.users.patch(housemate.user_id, {"can_manage_household": False})


def test_bought_foods_are_on_hand(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    other = h2_user.repos.households.get_one(h2_user.household_id)
    own = unique_user.repos.households.get_one(unique_user.household_id)
    assert own and other

    def create_food(households: list[str]):
        return unique_user.repos.ingredient_foods.create(
            IngredientFoodSave(
                name=random_string(), group_id=unique_user.group_id, households_with_ingredient_food=households
            )
        )

    bought = create_food([other.slug])
    already_on_hand = create_food([own.slug])
    not_bought = create_food([])

    list_id = create_list(api_client, unique_user)
    add_item(api_client, unique_user, list_id, checked=True, foodId=str(bought.id))
... [4980 more characters]
````
</details>

**20. Bash** 
````
ls mealie/repos; grep -n -A8 "def ingredient_foods\b\|def shopping_trips" mealie/repos/repository_factory.py; sed -n 1,60p mealie/repos/repository_foods.py
````
<details><summary>result, 3952 chars</summary>

````
__init__.py
__pycache__
_recipe_suggestions.py
_utils.py
all_repositories.py
public_visibility.py
repository_ai_provider.py
repository_cookbooks.py
repository_factory.py
repository_foods.py
repository_generic.py
repository_group.py
repository_household.py
repository_meal_plan_rules.py
repository_meals.py
repository_recipe_comments.py
repository_recipes.py
repository_shopping_list.py
repository_shopping_trips.py
repository_units.py
repository_users.py
seed
298:    def ingredient_foods(self) -> RepositoryFood:
299-        return RepositoryFood(self.session, PK_ID, IngredientFoodModel, IngredientFoodOut, group_id=self.group_id)
300-
301-    @cached_property
302-    def ingredient_units(self) -> RepositoryUnit:
303-        return RepositoryUnit(self.session, PK_ID, IngredientUnitModel, IngredientUnitOut, group_id=self.group_id)
304-
305-    @cached_property
306-    def tools(self) -> RepositoryTools:
--
488:    def shopping_trips(self) -> RepositoryShoppingTrips:
489-        return RepositoryShoppingTrips(
490-            self.session, PK_ID, ShoppingTrip, ShoppingTripOut, group_id=self.group_id, household_id=self.household_id
491-        )
492-
493-    @cached_property
494-    def group_shopping_list_item(self) -> HouseholdRepositoryGeneric[ShoppingListItemOut, ShoppingListItem]:
495-        return HouseholdRepositoryGeneric(
496-            self.session,
from collections.abc import Sequence

from pydantic import UUID4
from sqlalchemy import func, select, update
from sqlalchemy.orm import joinedload, with_expression

from mealie.db.models.household.shopping_list import ShoppingListItem
from mealie.db.models.recipe.ingredient import (
    IngredientFoodModel,
    RecipeIngredientModel,
    RecipeIngredientSubstitutionModel,
)
from mealie.schema.recipe.recipe_ingredient import IngredientFoodOut

from .repository_generic import GroupRepositoryGeneric


class RepositoryFood(GroupRepositoryGeneric[IngredientFoodOut, IngredientFoodModel]):
    def _query(self, override_schema=None, with_options=True):
        q = super()._query(override_schema=override_schema, with_options=with_options)
        count_sq = (
            select(func.count(func.distinct(RecipeIngredientModel.recipe_id)))
            .where(RecipeIngredientModel.food_id == IngredientFoodModel.id)
            .correlate(IngredientFoodModel)
            .scalar_subquery()
        )
        return q.options(with_expression(IngredientFoodModel.recipe_count, count_sq))

    def _get_food(self, id: UUID4) ->
... [1452 more characters]
````
</details>

Design is settled: every check goes through the item create and update service methods, so the marking belongs there. Writing the code now.


**21. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) >= 1, (path, old)
    open(path, "w").write(s.replace(old, new, count))

f = "mealie/repos/repository_foods.py"
sub(f, "from sqlalchemy import func, select, update\nfrom sqlalchemy.orm import joinedload, with_expression\n",
"from sqlalchemy import func, select, update\nfrom sqlalchemy.exc import IntegrityError\nfrom sqlalchemy.orm import Session, joinedload, with_expression\n")
sub(f, "from mealie.db.models.household.shopping_list import ShoppingListItem\n",
"from mealie.db.models.household import Household, ShoppingListItem\n")
sub(f, "class RepositoryFood(", '''def add_on_hand(session: Session, group_id: UUID4, household_id: UUID4, food_ids: set[UUID4]) -> str:
    """
    Mark foods of the group as on hand for the household, next to the households which already have them.
    Foods of other groups are ignored. Does not commit. Returns the slug of the household.
    """
    household = session.get_one(Household, household_id)
    stmt = select(IngredientFoodModel).where(
        IngredientFoodModel.id.in_(food_ids), IngredientFoodModel.group_id == group_id
    )
    for food in session.execute(stmt).scalars().unique().all():
        if household not in food.households_with_ingredient_food:
            food.households_with_ingredient_food.append(household)

    return household.slug


class RepositoryFood(''')
sub(f, "    def _get_food(self, id: UUID4)", '''    def put_on_hand(self, household_id: UUID4, food_ids: set[UUID4]) -> str:
        """Mark foods as on hand for the household and commit. Returns the slug of the household."""

        def attempt() -> str:
            slug = add_on_hand(self.session, self.group_id, household_id, food_ids)
            self.session.commit()
            return slug

        try:
            try:
                return attempt()
            except IntegrityError:
                # another request marked one of these foods in the meantime
                self.session.rollback()
                return attempt()
        except Exception:
            self.session.rollback()
            raise

    def _get_food(self, id: UUID4)''')

f = "mealie/repos/repository_shopping_trips.py"
sub(f, "from mealie.db.models.household import (\n    Household,\n", "from mealie.db.models.household import (\n")
sub(f, "from .repository_generic import", "from .repository_foods import add_on_hand\nfrom .repository_generic import")
s = open(f).read()
a = s.index("            # What was bought is on hand\n")
b = s.index("            # A recipe stays on the list")
s = s[:a] + '''            # What was bought is on hand
            food_ids = {item.food_id for item in bought if item.food_id}
            add_on_hand(self.session, self.group_id, self.household_id, food_ids)

''' + s[b:]
open(f, "w").write(s)

f = "mealie/services/household_services/shopping_lists.py"
sub(f, "from mealie.routes._base.permissions import forb
... [7447 more characters]
````
<details><summary>result, 5668 chars</summary>

````
 docs/product/cooking/general.md                    |  2 +-
 docs/product/cooking/shopping-lists/general.md     |  1 +
 .../cooking/shopping-lists/lists-and-items.md      |  7 ++++
 docs/product/cooking/shopping-lists/trips.md       |  6 +--
 mealie/lang/messages/en-US.json                    |  1 -
 mealie/repos/repository_foods.py                   | 40 +++++++++++++++++++-
 mealie/repos/repository_shopping_trips.py          |  8 ++--
 .../routes/households/controller_shopping_lists.py |  1 -
 .../services/household_services/shopping_lists.py  | 43 ++++++++++++++++++----
 9 files changed, 89 insertions(+), 20 deletions(-)
        )

    bought = create_food([other.slug])
    already_on_hand = create_food([own.slug])
    not_bought = create_food([])

    list_id = create_list(api_client, unique_user)
    add_item(api_client, unique_user, list_id, checked=True, foodId=str(bought.id))
    add_item(api_client, unique_user, list_id, checked=True, foodId=str(already_on_hand.id))
    add_item(api_client, unique_user, list_id, foodId=str(not_bought.id))
    unique_user.repos.ingredient_foods.update(
        bought.id,
        IngredientFoodSave(
            name=bought.name, group_id=unique_user.group_id, households_with_ingredient_food=[other.slug]
        ),
    )
    assert finish(api_client, unique_user, list_id).status_code == 200

    def households_of(food) -> set[str]:
        response = api_client.get(api_routes.foods_item_id(food.id), headers=unique_user.token)
        return set(response.json()["householdsWithIngredientFood"])

    assert households_of(bought) == {own.slug, other.slug}
    assert households_of(already_on_hand) == {own.slug}
    assert households_of(not_bought) == set()


def test_finish_drops_recipes_without_unchecked_items(api_client: TestClient, unique_user: TestUser):
    recipes = [
        unique_user.repos.recipes.create(
            RecipeDraft(
284-    assert {str(item_id) for item_id in data.shopping_list_item_ids} == {item["id"] for item in items}
285-
286-
287:def test_a_failed_finish_changes_nothing(api_client: TestClient, unique_user: TestUser, monkeypatch):
288-    food = unique_user.repos.ingredient_foods.create(
289-        IngredientFoodSave(name=random_string(), group_id=unique_user.group_id)
290-    )
291-    list_id = create_list(api_client, unique_user)
292-    add_item(api_client, unique_user, list_id, checked=True, foodId=str(food.id))
293-    before = get_trips(api_client, unique_user)
294-
295-    def fail(*_)
... [3168 more characters]
````
</details>

**22. Bash** 
````
git diff docs/ && cat > /tmp/test_patch2.py <<'EOF'
p = "tests/integration_tests/user_household_tests/test_shopping_trips.py"
s = open(p).read()
s = s.replace('''    add_item(api_client, unique_user, list_id, checked=True, foodId=str(food.id))
    before = get_trips(api_client, unique_user)

    def fail''', '''    add_item(api_client, unique_user, list_id, checked=True, foodId=str(food.id))
    # take back the mark from checking, so that only finishing could set it
    unique_user.repos.ingredient_foods.update(food.id, IngredientFoodSave(name=food.name, group_id=unique_user.group_id))
    before = get_trips(api_client, unique_user)

    def fail''')
open(p, "w").write(s)
EOF
python3 -I /tmp/test_patch2.py
cat > tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py <<'EOF'
import pytest
from fastapi.testclient import TestClient

from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_food(user: TestUser, households: list[str] | None = None, group_id=None):
    return user.repos.ingredient_foods.create(
        IngredientFoodSave(
            name=random_string(),
            group_id=group_id or user.group_id,
            households_with_ingredient_food=households or [],
        )
    )


def create_list(api_client: TestClient, user: TestUser) -> str:
    response = api_client.post(api_routes.households_shopping_lists, json={"name": random_string()}, headers=user.token)
    assert response.status_code == 201
    return response.json()["id"]


def new_item(list_id: str, food=None, **data) -> dict:
    data = {"shoppingListId": list_id, "note": random_string(), **data}
    if food:
        data["foodId"] = str(food.id)
    return data


def add_item(api_client: TestClient, user: TestUser, list_id: str, food=None, **data) -> dict:
    response = api_client.post(
        api_routes.households_shopping_items, json=new_item(list_id, food, **data), headers=user.token
    )
    assert response.status_code == 201
    return response.json()["createdItems"][0]


def change_item(api_client: TestClient, user: TestUser, item: dict, **changes) -> dict:
    response = api_client.put(
        api_routes.households_shopping_items_item_id(item["id"]), json={**item, **changes}, headers=user.token
    )
    assert response.status_code == 200
    return response.json()


def households_of(api_client: TestClient, user: TestUser, food) -> set[str]:
    response = api_client.get(api_routes.foods_item_id(food.id), headers=user.token)
    assert response.status_code == 200
    return set(response.json()["householdsWithIngredientFood"])


def slug_of(user: TestUser) -> str:
    household = user.repos.households.get_one(user.household_id)
    assert household
    return household.slug


def take_off_hand(user: TestUser, food) -> None:
    user.repos.ingredient_foods.update(food.id, IngredientF
... [5524 more characters]
````
<details><summary>result, 9160 chars</summary>

````
diff --git a/docs/product/cooking/general.md b/docs/product/cooking/general.md
index eff81ed..fc4fa6c 100644
--- a/docs/product/cooking/general.md
+++ b/docs/product/cooking/general.md
@@ -150,7 +150,7 @@ Holds in: [Categories, tags and tools](recipes/cookbooks-organizers/categories-t
 ## What was bought is on hand
 
 As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
-Checking an item is not yet buying it.
+Checking a shopping list item says that it was bought.
 
 Holds in: [Foods, units and labels](foods-units-labels/stored-data-and-api.md), [Lists and items](shopping-lists/lists-and-items.md), [Shopping trips](shopping-lists/trips.md).
 
diff --git a/docs/product/cooking/shopping-lists/general.md b/docs/product/cooking/shopping-lists/general.md
index e8d9197..ad9f4fe 100644
--- a/docs/product/cooking/shopping-lists/general.md
+++ b/docs/product/cooking/shopping-lists/general.md
@@ -15,6 +15,7 @@ Items are only added or moved to lists of the household.
 
 Every member of the household may add, check, change and delete single items of a shopping list.
 What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
+Finishing a shopping trip is the exception, every member of the household may do that.
 The older calls for renaming and deleting a list don't check that yet.
 
 ## Numbers are not range-checked
diff --git a/docs/product/cooking/shopping-lists/lists-and-items.md b/docs/product/cooking/shopping-lists/lists-and-items.md
index 965288b..c37f465 100644
--- a/docs/product/cooking/shopping-lists/lists-and-items.md
+++ b/docs/product/cooking/shopping-lists/lists-and-items.md
@@ -130,6 +130,13 @@ Of the same item twice in a request only the first counts.
 Items are deleted singly or in bulk.
 Ids of items outside the household are ignored.
 
+### Checking an item puts its food on hand
+
+A checked item was bought: its food is on hand for the household at once, whichever call checked the item, also when it is added as already checked.
+Items that are only text mark nothing.
+Saving an item that was already checked brings back no mark that was removed; only another food given to it is marked.
+Unchecking or deleting an item leaves what is on hand as it is.
+
 ### Only the latest 100 checked items of a list are kept
 
 A daily task deletes from each list the checked
... [6660 more characters]
````
</details>

**23. Bash** 
````
uv run --frozen pytest -q -n 3 tests/integration_tests/user_household_tests/ tests/unit_tests/services_tests tests/unit_tests/repository_tests tests/unit_tests/schema_tests tests/integration_tests/category_tag_tool_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR )|passed|failed" /tmp/t.log | tail -30; ls mealie/routes; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5; git status --short
````
<details><summary>result, 5698 chars</summary>

````
1
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient4]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient5]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopped]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1 tablespoon and 2 teaspoons]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tablespoon vegetable oil (30 ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fres
... [3198 more characters]
````
</details>

**24. Bash** 
````
python3 -I - <<'EOF'
def sub(p, o, n):
    s = open(p).read(); assert o in s, o; open(p,"w").write(s.replace(o,n,1))
f="mealie/repos/repository_foods.py"
sub(f, "add_on_hand(self.session, self.group_id, household_id, food_ids)\n            self.session.commit", "add_on_hand(self.session, cast(UUID4, self.group_id), household_id, food_ids)\n            self.session.commit")
sub(f, "from collections.abc import Sequence\n", "from collections.abc import Sequence\nfrom typing import cast\n")
f="mealie/repos/repository_shopping_trips.py"
sub(f, "add_on_hand(self.session, self.group_id, self.household_id, food_ids)", "add_on_hand(self.session, cast(UUID4, self.group_id), cast(UUID4, self.household_id), food_ids)")
sub(f, "from datetime import timedelta\n", "from datetime import timedelta\nfrom typing import cast\n")
EOF
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -3
grep -E "^FAILED|^ERROR " /tmp/t.log | grep -v test_nlp_parser; grep -E "[0-9]+ passed" /tmp/t.log | tail -2; grep -m3 -E "^E  " /tmp/t.log
````
<details><summary>result, 680 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 721 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 497 source files
E       LookupError: 
E       **********************************************************************
E         Resource 'averaged_perceptron_tagger_eng' not found.
````
</details>

**25. Bash** 
````
grep -aE " (passed|failed)[ ,].*in [0-9]|^=+ |xdist|INTERNALERROR|Interrupted" /tmp/t.log | tail -10; tail -c 600 /tmp/t.log
````
<details><summary>result, 761 chars</summary>

````
=================================== FAILURES ===================================
=========================== short test summary info ============================
orts to ai_provider_settings
[INFO|migration|L611] 2026-12-30T01:37:16: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-30T01:37:16: Running upgrade a136609cde0f -> c4e7a1b9d2f6, add shopping trips
[INFO|migration|L611] 2026-12-30T01:37:16: Running upgrade c4e7a1b9d2f6 -> 8b2d5f0c7a41, add answers to recipe comments
[INFO|init_db|L134] 2026-12-30T01:37:16: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-30T01:37:16: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-30T01:37:16: Generating Default User
````
</details>

**26. Bash** 
````
uv run --frozen pytest -q -n 3 tests/integration_tests/user_household_tests/ tests/unit_tests/services_tests tests/unit_tests/repository_tests tests/unit_tests/schema_tests tests/integration_tests/category_tag_tool_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py tests/integration_tests/public_explorer_tests/test_public_foods.py --deselect tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo exit $?; python3 -I -c "
import xml.etree.ElementTree as E
r=E.parse('/tmp/j.xml').getroot()
s=r.find('testsuite') if r.tag=='testsuites' else r
print(s.attrib)
for c in s.iter('testcase'):
    for f in list(c):
        if f.tag in('failure','error'): print(c.attrib['classname'],c.attrib['name'],f.attrib.get('message','')[:200])
"
````
<details><summary>result, 175 chars</summary>

````
exit 0
{'name': 'pytest', 'errors': '0', 'failures': '0', 'skipped': '0', 'tests': '1411', 'time': '41.573', 'timestamp': '2026-12-30T01:38:17.152431+00:00', 'hostname': 'vm'}
````
</details>

Checks pass. Now doing the repository's own review pass, comparing the rule headings against the change.


**27. Bash** 
````
cd /work/mealie/docs/product && grep -h "^## " general.md cooking/general.md | tr '\n' ';'; echo; grep -rniE "finish|manage the household" --include=*.md . | grep -v "shopping-lists/trips.md"
````
<details><summary>result, 3771 chars</summary>

````
## In every area;## In several areas;## Members change and remove what they entered themselves;## Integration and rule lists are paged, newest first;## A bad list query is refused;## Another household's item does not exist;## A change replaces the whole object;## Some household reads need no permission;## Editors save on a button;## Most changes are confirmed only by the screen;## Lists follow the server after a change;## A change never moves an item to another household;## A planned meal keeps its amount of food;## Shopping from the plan uses the planned scale;## Changing the plan leaves shopping lists alone;## A merged recipe stays planned;## Planned is not yet cooked;## Headings are not things to buy;## A new recipe setting changes no existing recipe;## What runs out runs out after 14 days, at most after 180;## A revoked link closes everything it opened;## Cooking a dish once is recorded once;## An import creates no food or unit unasked;## Filters composed by the product name organizers by id;## A recipe count matches what opens;## A merge is announced like a deletion;## What was bought is on hand;## Computed amounts have at most three decimal places;## Vocabulary changes leave ingredient wording alone;## A preview creates no foods or units;## A label set by hand on an item stays;## No conversion between volume and weight by guess;## Ingredients left off are named;## A recipe goes on a list at most 20 times at once;## Shopping text creates no food;## Items without a label come last;## What shapes the household for everybody takes the permission to organize;## A private household keeps its things from the other households;## Weeks start on the household's first day;## A count matches what one can open;## Nothing becomes public by itself;## What people write to each other stays behind the sign-in;## A secret link does not travel on;## Visitors count only what they can open;## Opening up says how much becomes visible;## Lists by name ignore case and accents;
./cooking/recipes/importing/migrations-bulk-and-zip.md:105:POST /api/groups/migrations answers only when the import has finished, with the report summary.
./cooking/households/members-and-invitations.md:6:Permissions are given afterwards by somebody who may manage the household.
./cooking/households/preferences-and-profile.md:34:A member with the permission to manage the household replaces its preferences with PUT /api/households/preferences.
./cooking/households/general.md:7:The household settings, we
... [1271 more characters]
````
</details>

**28. Bash** 
````
cd /work/mealie && python3 -I - <<'EOF'
p="docs/product/cooking/general.md"
s=open(p).read()
o="Shopping list items are the exception, there everybody may do everything.\n"
assert o in s
open(p,"w").write(s.replace(o,"Shopping list items are the exception, there everybody may do everything, and so is finishing a shopping trip.\n",1))
EOF
cat >> /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Ran the service unit tests: the NLP parser tests fail with LookupError, the NLTK resource `averaged_perceptron_tagger_eng` is not installed. Wanted it present. Deselected `test_nlp_parser.py`; it does not touch this change.
- (minor) The pytest summary line was lost among the migration log lines in the captured output. Read the result from a `--junitxml` report instead.
- (minor, guess) "Unchecking leaves what is on hand" plus the standing rule "removing a recipe does not lower items whose food is on hand" means a check that is undone now keeps that item from being lowered. Kept both rules and told the owner.
EOF
git add -A && git commit -q -F - <<'EOF'
feat: treat checked shopping items as bought

Checking a shopping list item, or adding it as already checked, now marks its
food as on hand for the household. Unchecking leaves the mark. Saving an item
that was already checked marks nothing unless it gets another food.

Every member of the household may now finish a shopping trip on any of its
lists. Neither marking nor finishing touches a food of another group.
EOF
git status --short; git log --stat -1 | cat
````
<details><summary>result, 1380 chars</summary>

````
commit 28a589400230fd89e472ab68cfa221a8ba6339a2
Author: Dev <dev@localhost>
Date:   Wed Dec 30 01:39:15 2026 +0000

    feat: treat checked shopping items as bought
    
    Checking a shopping list item, or adding it as already checked, now marks its
    food as on hand for the household. Unchecking leaves the mark. Saving an item
    that was already checked marks nothing unless it gets another food.
    
    Every member of the household may now finish a shopping trip on any of its
    lists. Neither marking nor finishing touches a food of another group.

 docs/product/cooking/general.md                    |   4 +-
 docs/product/cooking/shopping-lists/general.md     |   1 +
 .../cooking/shopping-lists/lists-and-items.md      |   7 +
 docs/product/cooking/shopping-lists/trips.md       |   6 +-
 mealie/lang/messages/en-US.json                    |   1 -
 mealie/repos/repository_foods.py                   |  41 ++++-
 mealie/repos/repository_shopping_trips.py          |   9 +-
 .../routes/households/controller_shopping_lists.py |   1 -
 .../services/household_services/shopping_lists.py  |  43 +++++-
 .../test_shopping_checked_is_bought.py             | 171 +++++++++++++++++++++
 .../user_household_tests/test_shopping_trips.py    |  32 ++--
 11 files changed, 279 insertions(+), 37 deletions(-)
````
</details>

Both changes are built and committed as one commit, code and record together (backend only). Checking an item now puts its food on hand at once, including items added as already checked, and unchecking leaves it. Every household member can now finish a trip on any list; renaming and deleting are unchanged.

**For the owner** (decisions the request didn't ask for, most consequential first):
1. *Recipes on lists* (rule unchanged, new effect): check then undo leaves the food on hand, so removing that recipe no longer lowers the item, and adding the whole recipe skips it. **Decide whether removal should still lower such items.**
2. *Finishing puts the bought foods on hand*: finishing marks a food again even if someone removed the mark after it was checked.
3. *Checking an item puts its food on hand*: saving an already checked item doesn't restore a removed mark, but giving it a different food marks that food.
4. Items checked before this update aren't marked until their trip is finished; I added no backfill.
5. *Members change and remove what they entered themselves*: finishing is now named there as an exception.

**Also changed:**
- Marking and finishing never touch a food belonging to another group; before, finishing could.
- Item create and update responses already show the new on-hand mark.
- I removed the now-unused English "not allowed to finish" message. Other languages are left to Crowdin.

**Checks:**
- **Tests:** 1411 passed, 0 failed, on SQLite. This covered the household, service, repository and schema tests, plus the organizer, route permission, recipe suggestion and public food tests. I did not run the full suite or PostgreSQL.
- **Left out:** `test_nlp_parser.py`, which fails here because an NLTK language resource isn't installed.
- **Lint and types:** `ruff check`, `ruff format` and `mypy mealie` are clean.
- **Code generation:** not needed, since no schemas changed.

The work log is in `/work/handoff/worklog.md`.
