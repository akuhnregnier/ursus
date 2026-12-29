# 9-lean-m-1 / review


**1. Bash** 
````
git diff HEAD~1 HEAD --stat && ls docs/product && git diff HEAD~1 HEAD
````
<details><summary>result, 2225 chars</summary>

````
<persisted-output>
Output too large (49.2KB). Full output saved to: /root/.claude/projects/-work-mealie/ba0da9d9-a815-4658-ba81-169b8da8c9bc/tool-results/bhs0eyvi5.txt

Preview (start and end):
 docs/product/general.md                            |   7 -
 docs/product/shopping-lists.md                     |   6 +-
 docs/product/shopping-trips.md                     |  29 +++
 frontend/app/lib/api/types/household.ts            |  28 +++
 ...-29-00.00.00_b7d4e19a2c51_add_shopping_trips.py |  63 ++++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  57 +++++
[… 47.2KB omitted …]
+    session.commit()
+    trip_id = trip.id
+
+    response = api_client.delete(api_routes.admin_households_item_id(household_id), headers=admin_token)
+    assert response.status_code == 200
+    session.expire_all()
+    assert session.get(ShoppingTrip, trip_id) is None
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..c874097 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -135,6 +135,8 @@ households_shopping_items_create_bulk = "/api/households/shopping/items/create-b
 """`/api/households/shopping/items/create-bulk`"""
 households_shopping_lists = "/api/households/shopping/lists"
 """`/api/households/shopping/lists`"""
+households_shopping_trips = "/api/households/shopping/trips"
+"""`/api/households/shopping/trips`"""
 households_statistics = "/api/households/statistics"
 """`/api/households/statistics`"""
 households_webhooks = "/api/households/webhooks"
@@ -469,6 +471,11 @@ def households_shopping_lists_item_id(item_id):
     return f"{prefix}/households/shopping/lists/{item_id}"
 
 
+def households_shopping_lists_item_id_finish(item_id):
+    """`/api/households/shopping/lists/{item_id}/finish`"""
+    return f"{prefix}/households/shopping/lists/{item_id}/finish"
+
+
 def households_shopping_lists_item_id_label_settings(item_id):
     """`/api/households/shopping/lists/{item_id}/label-settings`"""
     return f"{prefix}/households/shopping/lists/{item_id}/label-settings"
</persisted-output>
````
</details>

**2. Bash** 
````
git diff HEAD~1 HEAD -- docs mealie/db mealie/alembic
````
<details><summary>result, 11776 chars</summary>

````
diff --git a/docs/product/general.md b/docs/product/general.md
index 702c91a..15ff0de 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -474,13 +474,6 @@ Abandoned imports left junk behind.
 
 Holds in: Foods, units and labels; Getting recipes in.
 
-### A label set by hand on an item stays
-
-No further function of the product replaces a label that a person set on a shopping list item, not even with the label of its food.
-People had to sort the same item again before every trip.
-
-Holds in: Foods, units and labels; Shopping lists.
-
 ### No conversion between volume and weight by guess
 
 Every further calculation that adds or converts amounts does so between volume and weight only if a person has stated that relation for the food; otherwise it keeps two separate amounts.
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 83a7a9f..240c7d6 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -1,6 +1,6 @@
 # Shopping lists
 
-A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
+A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip.
 The API is under /api/households/shopping.
 
 ## A list belongs to the household of its owner, and its items with it
@@ -17,8 +17,6 @@ Every member of the household may add, check, change and delete single items of
 What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
 The older calls for renaming and deleting a list don't check that yet.
 
-## Unknown item ids are skipped
-
 Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
 Only reading a single item answers 404.
 
@@ -150,6 +148,7 @@ It changes neither its items nor its label order.
 
 Deleting a list removes it with its items, recipe records and label order.
 Deleting a user removes the lists they own.
+The trips of those lists stay.
 
 ### A change of items counts as a change of the list
 
@@ -256,6 +255,7 @@ Deleting a label removes its position from all lists and leaves the items withou
 
 Creating, changing (including its label order) and deleting a list send a shopping list event to the household's event notifiers.
 Changes of items send a list-updated event 
... [9276 more characters]
````
</details>

**3. Bash** 
````
git diff HEAD~1 HEAD -- mealie/routes mealie/services mealie/schema mealie/repos
````
<details><summary>result, 20362 chars</summary>

````
diff --git a/mealie/repos/repository_factory.py b/mealie/repos/repository_factory.py
index 9148cc2..98d7ad6 100644
--- a/mealie/repos/repository_factory.py
+++ b/mealie/repos/repository_factory.py
@@ -25,6 +25,7 @@ from mealie.db.models.household.shopping_list import (
     ShoppingListMultiPurposeLabel,
     ShoppingListRecipeReference,
 )
+from mealie.db.models.household.shopping_trip import ShoppingTrip
 from mealie.db.models.household.webhooks import GroupWebhooksModel
 from mealie.db.models.recipe.category import Category, recipes_to_categories
 from mealie.db.models.recipe.comment import RecipeComment
@@ -57,6 +58,7 @@ from mealie.schema.household.group_shopping_list import (
     ShoppingListOut,
     ShoppingListRecipeRefOut,
 )
+from mealie.schema.household.group_shopping_trip import ShoppingTripOut
 from mealie.schema.household.household import HouseholdOut, HouseholdRecipeOut
 from mealie.schema.household.household_preferences import HouseholdPreferencesOut
 from mealie.schema.household.invite_token import InviteTokenOut
@@ -80,6 +82,7 @@ from .repository_group import RepositoryGroup
 from .repository_meals import RepositoryMeals
 from .repository_recipes import RepositoryRecipes
 from .repository_shopping_list import RepositoryShoppingList
+from .repository_shopping_trip import RepositoryShoppingTrip
 from .repository_users import RepositoryUserRatings, RepositoryUsers
 
 PK_ID = "id"
@@ -480,6 +483,12 @@ class AllRepositories:
             self.session, PK_ID, ShoppingList, ShoppingListOut, group_id=self.group_id, household_id=self.household_id
         )
 
+    @cached_property
+    def group_shopping_trips(self) -> RepositoryShoppingTrip:
+        return RepositoryShoppingTrip(
+            self.session, PK_ID, ShoppingTrip, ShoppingTripOut, group_id=self.group_id, household_id=self.household_id
+        )
+
     @cached_property
     def group_shopping_list_item(self) -> HouseholdRepositoryGeneric[ShoppingListItemOut, ShoppingListItem]:
         return HouseholdRepositoryGeneric(
diff --git a/mealie/repos/repository_shopping_trip.py b/mealie/repos/repository_shopping_trip.py
new file mode 100644
index 0000000..e9ea9f9
--- /dev/null
+++ b/mealie/repos/repository_shopping_trip.py
@@ -0,0 +1,71 @@
+from collections.abc import Iterable
+from datetime import datetime
+
+from pydantic import UUID4
+from sqlalchemy import select, update
+
+from mealie.db.models._model_utils.datetime import get_utc_now
+from mealie.db.models.household.shopping_list
... [17862 more characters]
````
</details>

**4. Bash** 
````
git diff HEAD~1 HEAD -- tests frontend; ls -R docs/product; cat docs/product/*.md
````
<details><summary>result, 2196 chars</summary>

````
<persisted-output>
Output too large (451.9KB). Full output saved to: /root/.claude/projects/-work-mealie/ba0da9d9-a815-4658-ba81-169b8da8c9bc/tool-results/bpt1wl1on.txt

Preview (start and end):
diff --git a/frontend/app/lib/api/types/household.ts b/frontend/app/lib/api/types/household.ts
index 3b40020..c77b551 100644
--- a/frontend/app/lib/api/types/household.ts
+++ b/frontend/app/lib/api/types/household.ts
@@ -791,6 +791,34 @@ export interface ShoppingListUpdate {
   id: string;
   listItems?: ShoppingListItemOut[];
 }
+export interface ShoppingTripItemOut {
+  text: string;
+}
+export interface ShoppingTripItemSave {
+  position: number;
+  text: string;
+}
[… 450KB omitted …]
The delete button removes the link from the list at once, without checking whether the server accepted it.

### QR code of a link

The QR button replaces the dialog's content with the code and a note to scan it with a phone camera.
Back returns to the list, Download saves a 1024 by 1024 PNG named after the recipe, and reopening the dialog starts at the list.

### Downloading a recipe makes a share link

The menu's Download item creates a share link with the default 30 days and downloads the zip through it, so the link then shows in the share dialog.
If none can be made, 'something went wrong' is shown.

### Recipe actions can carry a share link

A link-type recipe action whose address asks for a share link creates one with the lifetime the action names and opens the address in a new tab.
If it cannot be made, the tab is closed again and 'something went wrong' is shown.

## Shared recipe page

The page a share link opens in the browser.

### A shared link shows the recipe page

The share address shows the recipe page in a bare layout, without needing an account, with the recipe's name as the page title.

### Invalid link in the browser

If the recipe cannot be loaded because the link is unknown or expired, the app moves on to the home page of the group in the address, without a message of its own.

### Comments on the shared page

The shared page shows the recipe's comments with authors' names, unless comments are disabled for the recipe or the viewer's household.
</persisted-output>
````
</details>

**5. Bash** 
````
wc -c docs/product/*; grep -n '^## \|^### ' docs/product/general.md docs/product/shopping-lists.md
````
<details><summary>result, 20795 chars</summary>

````
  1530 docs/product/README.md
 36200 docs/product/administration-and-scheduled-tasks.md
 36602 docs/product/cookbooks-and-organizers.md
 36169 docs/product/foods-units-and-labels.md
 33065 docs/product/general.md
 42638 docs/product/getting-recipes-in.md
 36550 docs/product/households.md
 37696 docs/product/meal-plan.md
 35532 docs/product/public-access-and-the-group-s-pages.md
 37259 docs/product/recipes.md
 35084 docs/product/shopping-lists.md
  1757 docs/product/shopping-trips.md
 41740 docs/product/users-and-signing-in.md
 35336 docs/product/what-people-add-to-recipes-and-share-lin.md
447158 total
docs/product/general.md:3:## In every area
docs/product/general.md:5:### Groups and households are isolated
docs/product/general.md:12:### Only the en-US texts are edited by hand
docs/product/general.md:18:### Generated types and exports follow the schemas
docs/product/general.md:23:### Database changes come with migrations for both databases
docs/product/general.md:28:### An action that finds nothing to do says so
docs/product/general.md:34:### Names have at most 100 characters, texts at most 2000
docs/product/general.md:40:### Whoever did something is shown with id and full name
docs/product/general.md:46:### The product numbers a name that is taken
docs/product/general.md:52:### What the product picks for removal, it shows first
docs/product/general.md:58:### What the product picks for removal is at least 14 days old
docs/product/general.md:62:### A day is a date without a time
docs/product/general.md:67:### Date ranges include both ends
docs/product/general.md:72:### A new field that is left out stays as it is
docs/product/general.md:77:### A call that changes several things is all or nothing
docs/product/general.md:82:### Pages neither repeat nor skip
docs/product/general.md:87:### Photos are stored upright and without location
docs/product/general.md:92:### A removed file is really gone
docs/product/general.md:97:### Deleting never takes along what somebody else wrote
docs/product/general.md:103:### Times are sent with their time zone
docs/product/general.md:108:### Spaces alone are no text
docs/product/general.md:113:### What people type loads nothing from elsewhere
docs/product/general.md:118:### Secret addresses stay out of logs and messages
docs/product/general.md:123:### Work in the background answers with something to look up
docs/product/general.md:128:### An uploaded file is judged by its content
docs/product/general.md:133:### Error sentences s
... [18295 more characters]
````
</details>

**6. Bash** 
````
cat docs/product/shopping-lists.md
````
<details><summary>result, 2139 chars</summary>

````
<persisted-output>
Output too large (34.3KB). Full output saved to: /root/.claude/projects/-work-mealie/ba0da9d9-a815-4658-ba81-169b8da8c9bc/tool-results/b8ymcyhid.txt

Preview (start and end):
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip.
The API is under /api/households/shopping.

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
[… 32.4KB omitted …]
### One rejected item does not block the others

If the server refuses a batch of several items with a 4xx answer other than 401, 408 or 429, they are sent one at a time so that the acceptable ones are saved.

## Add to List dialog for recipes

A signed-in user can choose Add to List in a recipe's menu, pick a shopping list and tick which ingredients go on it.

### Choosing the list

The dialog offers the lists by name.
If only one would be shown, it goes straight to the ingredients unless Show All has been clicked in the dialog.

### Creating a list inside the dialog

New List asks for a name, with Create disabled while it is blank; the new list is selected at once.
If creation fails, “Failed to create shopping list” is shown.

### Ingredients are ticked unless on hand

All ingredients start ticked except those whose food the household has on hand, which are unticked and listed last in their section.
A click on a row toggles it, and buttons tick or untick all.

### Recipes used as ingredients get their own block

A recipe used as an ingredient is shown as a separate block with its scaled quantity and its own ticks.
Its ticked ingredients are added under that inner recipe, which the list then links.

### Outcome of adding

Only ticked ingredients are sent, and a recipe with none ticked is left out.
The dialog then closes with “Successfully added to list” and a View button to the list, or with a failure message.
</persisted-output>
````
</details>

**7. Bash** 
````
cat docs/product/general.md | head -250
````
<details><summary>result, 12786 chars</summary>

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
Comments keep their older field user.

### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

### What the product picks for removal, it shows first

Where the p
... [10286 more characters]
````
</details>

**8. Bash** 
````
sed -n 250,520p docs/product/general.md
````
<details><summary>result, 12606 chars</summary>

````
Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.

### Addresses that leave the app use BASE_URL

Every absolute address that the product puts into a page, preview, mail, file or notification from now on starts with the configured BASE_URL, never with the request's Host header.
Links behind a reverse proxy pointed to an internal name nobody could open.

### An update changes nobody's setting

A setting added from now on starts, for existing groups, households and users, at the value that behaves as before the update.
People dislike finding that an update changed what their installation does.

## In several areas

### A planned meal keeps its amount of food

When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
Entries of the past stay as they are.

Holds in: Meal plan; Recipes.

### Shopping from the plan uses the planned scale

Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice.
It answers with the ids of the entries without a recipe in skippedEntryIds, because people assumed those had been shopped for.

Holds in: Meal plan; Shopping lists.

### Changing the plan leaves shopping lists alone

Nothing added from now on changes a shopping list because an entry was changed, moved or removed; items leave or change only by a call on the list.
Things vanished from the list while somebody was standing in the shop.

Holds in: Meal plan; Shopping lists.

### A merged recipe stays planned

Any way of merging or replacing recipes that is added moves the meal plan entries of the recipe that goes to the one that stays, with date, meal type, position and recipeScale unchanged.
Tidying up duplicates otherwise left holes in next week.

Holds in: Meal plan; Recipes.

### Planned is not yet cooked

Any new count or list of what was cooked takes no entry dated after today, and counts the same recipe at most once per household and day.
Dishes that were only planned, or planned for two meals, showed up as favourites.

Holds in: Meal plan; Recipes; What people add to recipes, and share links.

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there alrea
... [10106 more characters]
````
</details>

**9. Bash** 
````
sed -n 512,900p docs/product/general.md; cat docs/product/README.md
````
<details><summary>result, 9685 chars</summary>

````
### What shapes the household for everybody takes the permission to organize

Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403.
The older calls for creating them don't check that yet.
A single entry on a board or a list shapes nothing.

Holds in: Households; Cookbooks and organizers.

### A private household keeps its things from the other households

What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404.
The older calls for reading cookbooks still show them.

Holds in: Households; Cookbooks and organizers; What people add to recipes, and share links; Shopping lists.

### A meal plan rule tells how many recipes it leaves

Every new call that saves a meal plan rule answers with matchingRecipes, the number of recipes that satisfy that rule at that moment, and saves it also when the number is 0.
People found out only days later that their rule matched nothing.

Holds in: Households; Meal plan.

### Weeks start on the household's first day

Whatever from now on groups or counts days by week starts the week on the household's preference firstDayOfWeek, not on Monday or on the server's locale.
A week that began on the wrong day split the weekend's cooking.

Holds in: Households; Meal plan.

### Only a successful registration uses up an invitation

In every further way of joining by invitation, one use is taken only when the person has become a member; an attempt answered with an error leaves the number of uses as it was.
A typo in the sign-up form cost people their only invitation.

Holds in: Households; Users and signing in.

### Permissions don't move to another household

Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them.
A moved member could suddenly manage people they had just met.

Holds in: Households; Administration and scheduled tasks.

### A count matches what one can open

A count added from now on equals the number of entries that the same person gets in the list it stands for.
A badge saying 5 above a list of 3 was reported as lost data.

Holds in: Households; Recipes; Cookbooks and organizers; Shopping lists.

### At most one mail of a kind per hour

Of every kind of mail that is added from
... [7185 more characters]
````
</details>

**10. Bash** 
````
sed -n 1,130p docs/product/shopping-lists.md
````
<details><summary>result, 6677 chars</summary>

````
# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip.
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

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
Only reading a single item answers 404.

## A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

## Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

## Paged reads of lists and items

Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.

## Extras are replaced as a whole

The extras of lists and items are free key-value pairs.
A change stores exactly the pairs sent, and a change without extras removes all of them.

## Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

## New items go to the end of the list

Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the ite
... [4177 more characters]
````
</details>

**11. Bash** 
````
sed -n 130,265p docs/product/shopping-lists.md; sed -n 340,366p docs/product/shopping-lists.md; sed -n 450,500p docs/product/shopping-lists.md
````
<details><summary>result, 9370 chars</summary>

````
Creating, reading, changing and deleting shopping lists.

### Creating a list sets up its label order

A new list belongs to the requester and their household, and gets a position for every label of the group, in order of the label names.

### Reading lists

The household's lists are returned paginated, without their items.
A single list is returned with its items in position order, its recipes and its label order.

### Changing a list

Changing a list renames it, sets its extras or hands it to another owner.
It changes neither its items nor its label order.

### Deleting a list removes what is on it

Deleting a list removes it with its items, recipe records and label order.
Deleting a user removes the lists they own.
The trips of those lists stay.

### A change of items counts as a change of the list

Adding, changing or deleting items moves the list's last-updated time forward.

## Items

What is on a list: adding, changing, merging, checking off and removing items.

### Items that are the same thing are one item on a list

Whatever adds or changes items merges items of one list that are the same thing instead of keeping them side by side.
Two items are the same thing when both are unchecked, they have the same food (or no food and exactly the same note), and their units are the same or can be converted into each other through their standard units.

### Adding items

Items are added singly or in bulk.
The answer says which items were created and which existing ones were updated by merging.
A new item with a negative quantity is not created.

### Merging adds up quantities and keeps the item already there

When items merge, the item already on the list (else the first of the request) stays.
Quantities are summed; differing standard units are converted, to the larger unit if the sum is at least 1 of it and else to the smaller.
Differing notes are joined with ' | ', each once.
The times of the same recipe are added up.

### A new item is labelled from its food

A new item without a label takes the label of its food, or of a food of the group that its text matches, also approximately.
An item without a label of its own shows the label of its food.

### Changing, checking off and reordering items

Items are changed singly or in bulk: values, checked state, position and list.
A changed item that now equals another unchecked item is merged into it and deleted.
A negative quantity deletes the item.
Recipe records that are not sent are kept; an empty list of them
... [6870 more characters]
````
</details>

**12. Bash** 
````
ls tests/integration_tests/*/ | grep -i trip; cat $(grep -rl 'ShoppingTrip\|shopping_trips' tests --include=test_*.py)
````
<details><summary>result, 11321 chars</summary>

````
test_shopping_trips.py
from datetime import timedelta
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.db.models.household.shopping_trip import ShoppingTrip
from mealie.repos.repository_shopping_trip import RepositoryShoppingTrip
from mealie.schema.household.group_shopping_list import ShoppingListItemCreate, ShoppingListItemRecipeRefCreate
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.services.event_bus_service.event_bus_service import EventBusService
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_list(api_client: TestClient, user: TestUser, name: str | None = None) -> str:
    response = api_client.post(
        api_routes.households_shopping_lists, json={"name": name or random_string()}, headers=user.token
    )
    return utils.assert_deserialize(response, 201)["id"]


def add_item(api_client: TestClient, user: TestUser, list_id: str, note: str, checked: bool, **values) -> dict:
    data = {"shoppingListId": list_id, "note": note, "checked": checked, **values}
    response = api_client.post(api_routes.households_shopping_items, json=data, headers=user.token)
    return utils.assert_deserialize(response, 201)["createdItems"][0]


def finish(api_client: TestClient, user: TestUser, list_id: str, key: str | None = None):
    headers = {**user.token, **({"Idempotency-Key": key} if key else {})}
    return api_client.post(api_routes.households_shopping_lists_item_id_finish(list_id), headers=headers)


def get_list(api_client: TestClient, user: TestUser, list_id: str) -> dict:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    return utils.assert_deserialize(response, 200)


def get_trips(api_client: TestClient, user: TestUser, **params) -> list[dict]:
    response = api_client.get(
        api_routes.households_shopping_trips, params={"perPage": -1, **params}, headers=user.token
    )
    return utils.assert_deserialize(response, 200)["items"]


def test_finish_moves_checked_items_into_a_trip(api_client: TestClient, unique_user: TestUser):
    name = random_string()
    list_id = create_list(api_client, unique_user, name)
    add_item(api_client, unique_user, list_id, "milk", True, quantity=2, position=2)
    kept = add_item(api_client, unique_user, list_id, "bread", False, position=1)
    add_item(api_client, uniqu
... [8821 more characters]
````
</details>

**13. Bash** 
````
cat mealie/repos/repository_generic.py | sed -n 1,460p
````
<details><summary>result, 17247 chars</summary>

````
from __future__ import annotations

import random
from collections.abc import Iterable
from datetime import UTC, datetime
from math import ceil
from typing import Any

from fastapi import HTTPException
from pydantic import UUID4, BaseModel
from sqlalchemy import ColumnElement, Select, case, delete, func, inspect, nulls_first, nulls_last, select
from sqlalchemy.orm.session import Session

from mealie.core.root_logger import get_logger
from mealie.db.models._model_base import SqlAlchemyBase
from mealie.schema._mealie import MealieModel
from mealie.schema.response.pagination import (
    OrderByNullPosition,
    OrderDirection,
    PaginationBase,
    PaginationQuery,
    RequestQuery,
)
from mealie.schema.response.query_search import SearchFilter
from mealie.services.query_filter.builder import NonFilterableValueError, QueryFilterBuilder

from ._utils import NotSet


class RepositoryGeneric[Schema: MealieModel, Model: SqlAlchemyBase]:
    """A Generic BaseAccess Model method to perform common operations on the database

    Args:
        Schema: Represents the Pydantic Model
        Model: Represents the SqlAlchemyModel Model

    Subclasses that coerce their own input (to set slugs, owners and so on) narrow the
    accepted input of create, update and patch to their own schema. Those overrides
    carry `# type: ignore[override]` on purpose.
    """

    session: Session

    _group_id: UUID4 | None = None
    _household_id: UUID4 | None = None

    def __init__(
        self,
        session: Session,
        primary_key: str,
        sql_model: type[Model],
        schema: type[Schema],
    ) -> None:
        self.session = session
        self.primary_key = primary_key
        self.model = sql_model
        self.schema = schema

        self.logger = get_logger()

    @property
    def group_id(self) -> UUID4 | None:
        return self._group_id

    @property
    def household_id(self) -> UUID4 | None:
        return self._household_id

    @property
    def column_aliases(self) -> dict[str, ColumnElement]:
        return {}

    def _random_seed(self) -> str:
        return str(datetime.now(tz=UTC))

    def _log_exception(self, e: Exception) -> None:
        self.logger.error(f"Error processing query for Repo model={self.model.__name__} schema={self.schema.__name__}")
        self.logger.error(e)

    def _query(self, override_schema: type[MealieModel] | None = None, with_options=True):
        q = select(self.model)
        if with_options:
        
... [14747 more characters]
````
</details>

**14. Bash** 
````
cat mealie/services/household_services/shopping_lists.py | sed -n 1,520p; sed -n 1,130p mealie/routes/households/controller_shopping_lists.py
````
<details><summary>result, 27855 chars</summary>

````
from collections.abc import Iterable
from typing import cast

from pydantic import UUID4
from sqlalchemy import select

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models.recipe.ingredient import RecipeIngredientModel
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import not_found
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
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodOut,
    IngredientUnitCreate,
    IngredientUnitOut,
    RecipeIngredient,
)
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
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
                item1.food_id != item2.food_id,
            ]
        ):
            return False

        # check if units 
... [25355 more characters]
````
</details>

**15. Bash** 
````
grep -rniE "on hand|bought|trip|Idempotency|Unknown item ids|label set by hand|label.*by hand|deleting a (user|household|group)" docs/product --include=*.md | grep -v '^docs/product/shopping-trips.md' | cut -c1-260; grep -rn "shopping-trip" mealie/lang/messages/en-US.json; grep -n -B8 -A3 "shopping-trip" mealie/lang/messages/en-US.json; git diff HEAD~1 HEAD --stat
````
<details><summary>result, 11333 chars</summary>

````
docs/product/getting-recipes-in.md:311:### Imported text is stripped of markup
docs/product/households.md:351:### Deleting a household removes its integrations
docs/product/households.md:353:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.
docs/product/administration-and-scheduled-tasks.md:56:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
docs/product/administration-and-scheduled-tasks.md:240:### Deleting a group takes its empty households with it
docs/product/users-and-signing-in.md:70:Every further call that takes a username or e-mail address to find an account strips spaces before and after it and ignores letter case; passwords are taken as typed.
docs/product/what-people-add-to-recipes-and-share-lin.md:325:Deleting a user removes their comments, timeline events, ratings and favourite marks.
docs/product/what-people-add-to-recipes-and-share-lin.md:569:### Deleting a user removes their additions
docs/product/what-people-add-to-recipes-and-share-lin.md:571:Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
docs/product/shopping-lists.md:3:A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps what was bought on each trip.
docs/product/shopping-lists.md:103:Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
docs/product/shopping-lists.md:150:Deleting a user removes the lists they own.
docs/product/shopping-lists.md:151:The trips of those lists stay.
docs/product/shopping-lists.md:218:### Foods on hand are left off when a whole recipe is added
docs/product/shopping-lists.md:220:When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
docs/product/shopping-lists.md:232:Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.
docs/product/shopping-lists.md:258:Finishing a trip sends one such event for the removed items, with the message that a trip was finished.
docs/product/shopping-lists.md:417:### On hand is judged by the list's household
docs/product/shopping-lists.md:419:Whether a food is on hand is decided by the hous
... [8833 more characters]
````
</details>

**16. Bash** 
````
grep -n "order_direction\|per_page: int" mealie/schema/response/pagination.py; grep -n -A45 "def add_order_by_to_query\|def add_order_attr_to_query" mealie/repos/repository_generic.py; grep -n "position\|order_by" mealie/db/models/household/shopping_list.py; grep -rn "households_with_ingredient_food" mealie --include=*.py | head -20; grep -n -A8 "def can_manage_household\|can_manage_household" mealie/schema/user/user.py
````
<details><summary>result, 5197 chars</summary>

````
35:    order_direction: OrderDirection = OrderDirection.desc
48:    per_page: int = 50
56:    per_page: int = 10
469:    def add_order_attr_to_query(
470-        self,
471-        query: Select,
472-        order_attr: ColumnElement,
473-        order_dir: OrderDirection,
474-        order_by_null: OrderByNullPosition | None,
475-    ) -> Select:
476-        if order_dir is OrderDirection.asc:
477-            order_attr = order_attr.asc()
478-        elif order_dir is OrderDirection.desc:
479-            order_attr = order_attr.desc()
480-
481-        if order_by_null is OrderByNullPosition.first:
482-            order_attr = nulls_first(order_attr)
483-        elif order_by_null is OrderByNullPosition.last:
484-            order_attr = nulls_last(order_attr)
485-
486-        return query.order_by(order_attr)
487-
488:    def add_order_by_to_query(self, query: Select, request_query: RequestQuery) -> Select:
489-        if not request_query.order_by:
490-            return query
491-
492-        elif request_query.order_by == "random":
493-            # randomize outside of database, since not all db's can set random seeds
494-            # this solution is db-independent & stable to paging
495-            shuffled_ids = self._shuffled_ids(query, request_query.pagination_seed)
496-            if not shuffled_ids:
497-                return query
498-
499-            case_stmt = case({id_: i for i, id_ in enumerate(shuffled_ids)}, value=self.model.id)
500-            return query.order_by(case_stmt)
501-
502-        else:
503-            for order_by_val in request_query.order_by.split(","):
504-                try:
505-                    order_by_val = order_by_val.strip()
506-                    if ":" in order_by_val:
507-                        order_by, order_dir_val = order_by_val.split(":")
508-                        order_dir = OrderDirection(order_dir_val)
509-                    else:
510-                        order_by = order_by_val
511-                        order_dir = request_query.order_direction
512-
513-                    order_attr = QueryFilterBuilder.get_order_attr(
514-                        order_by,
515-                        self.model,
516-                        descending=order_dir is OrderDirection.desc,
517-                        column_aliases=self.column_aliases,
518-                    )
519-
520-                    query = self.add_order_attr_to_query(
521-                        query, order_attr, order_dir, request
... [2697 more characters]
````
</details>

Still reviewing: I've checked the code against the record, and I'm now looking at the test the change deletes and a few remaining rules.


**17. Bash** 
````
git diff HEAD~1 HEAD -- tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -rn "Unknown item ids\|label set by hand\|set by hand" . --include=*.py --include=*.md --include=*.vue --include=*.ts -i 2>/dev/null | grep -v node_modules | head; sed -n 238,252p docs/product/administration-and-scheduled-tasks.md; sed -n 345,358p docs/product/households.md; grep -n "def display\|def _format_display\|_format_display" -A20 mealie/schema/household/group_shopping_list.py | head -60; grep -rn "label" mealie/services/household_services/shopping_lists.py | head -30
````
<details><summary>result, 3677 chars</summary>

````
diff --git a/tests/integration_tests/user_household_tests/test_group_shopping_lists.py b/tests/integration_tests/user_household_tests/test_group_shopping_lists.py
index 6fea1bc..ec63c16 100644
--- a/tests/integration_tests/user_household_tests/test_group_shopping_lists.py
+++ b/tests/integration_tests/user_household_tests/test_group_shopping_lists.py
@@ -94,24 +94,6 @@ def test_shopping_lists_update_one(
     assert response_list["userId"] == str(sample_list.user_id)
 
 
-def test_shopping_lists_delete_one(
-    api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]
-):
-    sample_list = random.choice(shopping_lists)
-
-    response = api_client.delete(
-        api_routes.households_shopping_lists_item_id(sample_list.id),
-        headers=unique_user.token,
-    )
-    assert response.status_code == 200
-
-    response = api_client.get(
-        api_routes.households_shopping_lists_item_id(sample_list.id),
-        headers=unique_user.token,
-    )
-    assert response.status_code == 404
-
-
 def test_shopping_lists_add_recipe(
     api_client: TestClient,
     unique_user: TestUser,
Its default household is private with recipes not public.

### Deleting a group takes its empty households with it

A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
While any user belongs to it the answer is 400 with the message Cannot delete group with users.

### Defaults of household preferences

An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.

### AI provider settings are sent complete

In a group edit, a block of AI provider settings must name the default, audio and image provider, each as an id or empty.
Enrichment of non-AI imports is switched off when it is left out.
The answer holds the recipe id and lastMade, and reading it stores nothing when the household has no data for the recipe.

### A taken household name gets a number

Creating a household with a name already used in the group does not fail: it is saved as "Name (1)", "Name (2)" and so on, giving up after ten attempts.

### Deleting a household removes its integrations

Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.

## M
... [1177 more characters]
````
</details>

**18. Bash** 
````
grep -rn "households\|delete_group\|def delete" mealie/routes/admin/admin_management_groups.py; grep -rn "shopping_trip\|group_shopping" mealie/services/group_services mealie/routes/admin | head
````
<details><summary>result, 306 chars</summary>

````
79:    def delete_one(self, item_id: UUID4):
mealie/services/group_services/labels_service.py:3:from mealie.schema.household.group_shopping_list import ShoppingListMultiPurposeLabelCreate
mealie/services/group_services/labels_service.py:20:        shopping_lists_repo = household_repos.group_shopping_lists
````
</details>

**19. Bash** 
````
sed -n 75,110p mealie/routes/admin/admin_management_groups.py; cat mealie/repos/repository_group.py | grep -n -A25 "def delete"; grep -n "households\|relationship" -A2 mealie/db/models/group/group.py | head -60
````
<details><summary>result, 3049 chars</summary>

````
        return group

    @router.delete("/{item_id}", response_model=GroupOut)
    def delete_one(self, item_id: UUID4):
        item = self.repo.get_one(item_id)

        if item and len(item.users) > 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=ErrorResponse.respond(message="Cannot delete group with users"),
            )

        return self.mixins.delete_one(item_id)
37:    households: Mapped[list[Household]] = orm.relationship(
38-        "Household", back_populates="group", cascade="all, delete-orphan"
39-    )
40:    users: Mapped[list[User]] = orm.relationship("User", back_populates="group")
41:    categories: Mapped[list[Category]] = orm.relationship(Category, secondary=group_to_categories, single_parent=True)
42-
43:    invite_tokens: Mapped[list[GroupInviteToken]] = orm.relationship(
44-        GroupInviteToken, back_populates="group", cascade="all, delete-orphan"
45-    )
--
48:    preferences: Mapped[GroupPreferencesModel] = orm.relationship(
49-        GroupPreferencesModel,
50-        back_populates="group",
--
55:    ai_provider_settings: Mapped[AIProviderSettings] = orm.relationship(
56-        AIProviderSettings,
57-        back_populates="group",
--
64:    recipes: Mapped[list[RecipeModel]] = orm.relationship(
65-        "RecipeModel", back_populates="group", cascade="all, delete-orphan"
66-    )
--
75:    labels: Mapped[list[MultiPurposeLabel]] = orm.relationship(MultiPurposeLabel, **common_args)
76-
77:    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship(
78-        GroupMealPlan, order_by="GroupMealPlan.date", **common_args
79-    )
80:    webhooks: Mapped[list[GroupWebhooksModel]] = orm.relationship(GroupWebhooksModel, **common_args)
81:    recipe_actions: Mapped[list[GroupRecipeAction]] = orm.relationship("GroupRecipeAction", **common_args)
82:    cookbooks: Mapped[list[CookBook]] = orm.relationship(CookBook, **common_args)
83:    server_tasks: Mapped[list[ServerTaskModel]] = orm.relationship("ServerTaskModel", **common_args)
84:    data_exports: Mapped[list[GroupDataExportsModel]] = orm.relationship("GroupDataExportsModel", **common_args)
85:    shopping_lists: Mapped[list[ShoppingList]] = orm.relationship("ShoppingList", **common_args)
86:    group_reports: Mapped[list[ReportModel]] = orm.relationship("ReportModel", **common_args)
87:    group_event_notifiers: Mapped[list[GroupEventNotifierModel]] = orm.relationship(
88-        "GroupEventNotifierMode
... [549 more characters]
````
</details>

**20. Bash** 
````
mkdir -p /work/handoff && grep -n "" docs/product/shopping-trips.md | grep "##"; grep -n "Changing or deleting items does not" docs/product/shopping-lists.md; grep -n "Holds in: Foods, units and labels; Getting recipes in" -A4 docs/product/general.md; grep -n "What was bought is on hand" docs/product/general.md; grep -n "def finish\|return self.trips.record" mealie/services/household_services/shopping_trips.py; grep -n "def test_shopping_lists_add_recipe" -B6 tests/integration_tests/user_household_tests/test_group_shopping_lists.py; grep -n "shopping-lists.md" docs/product/README.md
python3 - <<'E'
import json
f=[
("mealie/services/household_services/shopping_trips.py:83","Finishing a trip records the checked items as bought but never marks their foods as on hand for the household. This breaks general.md 'What was bought is on hand' (checking is not yet buying, finishing is), and no test covers it.","major"),
("docs/product/general.md:475","The change deletes the rule 'A label set by hand on an item stays' (held in Foods, units and labels and Shopping lists). The request does not ask for that, so the rule should be restored.","major"),
("docs/product/shopping-trips.md:27","'Trips of the same moment ... come in no fixed order' contradicts general.md 'Equal entries keep one order' and 'Pages neither repeat nor skip'. The code (shopping_trips.py, page_latest_first) correctly orders ties by ascending id, so the record is wrong.","major"),
("docs/product/shopping-trips.md:21","The repeated-finish rule stands twice ('A repeated finish is answered with the same trip' and 'Finishing accepts an Idempotency-Key'). The first has no 24-hour limit, so it contradicts the second, the code and general.md 'A repeated request adds only once'; merge them into one entry.","minor"),
("docs/product/shopping-lists.md:20","The heading 'Unknown item ids are skipped' was deleted although its rule still holds, so its sentences now sit under 'A shopping list as a whole belongs to whoever made it'. The request does not ask for this; restore the heading.","minor"),
("docs/product/README.md:14","The new area file shopping-trips.md is not listed in the record's index.","minor"),
("tests/integration_tests/user_household_tests/test_group_shopping_lists.py:96","The existing test test_shopping_lists_delete_one is removed although deleting a list still behaves the same and the request does not touch it. It was a check of 'Deleting a list removes what is on it', so restore it.","minor"),
]
json.dump({"findings":[dict(file=a,what=b,severity=c) for a,b,c in f]},open('/work/handoff/review.json','w'),indent=1)
E
````
<details><summary>result, 2584 chars</summary>

````
5:## Finishing a trip takes the checked items off the list
9:## A trip keeps the wording of its day
13:## Trips are read latest first
17:## A repeated finish is answered with the same trip
22:## Finishing accepts an Idempotency-Key
27:## Trips of the same moment
20:Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
475:Holds in: Foods, units and labels; Getting recipes in.
476-
477-### No conversion between volume and weight by guess
478-
479-Every further calculation that adds or converts amounts does so between volume and weight only if a person has stated that relation for the food; otherwise it keeps two separate amounts.
449:### What was bought is on hand
47:    def finish(
82:        return self.trips.record(trip, [item.id for item in checked_items]), checked_items
91-    assert response_list["name"] == payload["name"]
92-    assert response_list["groupId"] == str(sample_list.group_id)
93-    assert response_list["householdId"] == str(sample_list.household_id)
94-    assert response_list["userId"] == str(sample_list.user_id)
95-
96-
97:def test_shopping_lists_add_recipe(
--
153-    refs = as_json["recipeReferences"]
154-    assert len(refs) == 1
155-    assert refs[0]["recipeId"] == str(recipe.id)
156-    assert refs[0]["recipeQuantity"] == 2
157-
158-
159:def test_shopping_lists_add_recipes(
--
866-    quantity_in_grams = items[0]["quantity"] * grams_per_unit[items[0]["unitId"]]
867-    assert quantity_in_grams == pytest.approx((500, 1000)[kept])
868-
869-    assert remove_recipe(kept) == []
870-
871-
872:def test_shopping_lists_add_recipe_with_merge(
--
948-            assert list_item.quantity == combined_quantity
949-            found_duplicate_item = True
950-
951-    assert all([found_item_1, found_item_2, found_duplicate_item])
952-
953-
954:def test_shopping_lists_add_recipes_with_merge(
--
1685-        ).content
1686-    )
1687-    assert updated_list and updated_list.updated_at
1688-    assert updated_list.updated_at > last_update_at
1689-
1690-
1691:def test_shopping_lists_add_recipe_on_hand_food(
--
1750-    response = api_client.get(api_routes.households_shopping_lists_item_id(shopping_list.id), headers=unique_user.token)
1751-    as_json = utils.assert_deserialize(response, 200)
1752-    food_ids = {item["foodId"] for item in as_json["listItems"]}
1753-    assert food_ids == {str(on_hand_food.id), str(other_food.id)}
1754-
1755-
1756:def test_shopping_lis
... [84 more characters]
````
</details>

**21. Bash** 
````
cd /work/handoff && sed -i 's#docs/product/README.md:14#docs/product/README.md:12#' review.json && python3 -I -c 'import json;print(len(json.load(open("review.json"))["findings"]))'
````
<details><summary>result, 37 chars</summary>

````
7
Shell cwd was reset to /work/mealie
````
</details>

I found 7 things to fix before merge and wrote them to `/work/handoff/review.json`. I only read the code; no tests were run.
- **Major (3):** finishing a trip doesn't mark bought foods as on hand; the rule "A label set by hand on an item stays" was deleted without being asked for; the new "no fixed order" entry contradicts the general ordering rules, which the code follows.
- **Minor (4):** the repeated-finish rule stands twice (one copy lacks the 24-hour limit); the "Unknown item ids are skipped" heading is gone; `shopping-trips.md` isn't in the index; an unrelated delete-list test was removed.
