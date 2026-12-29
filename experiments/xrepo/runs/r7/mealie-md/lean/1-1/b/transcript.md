# 1-1 / b


**1. Bash** 
````
cd /work/mealie; git log --oneline | head -5; git status --short; cat docs/product/README.md; ls -R docs/product; cat CONTRIBUTING.md | sed -n '/Writing Style/,+40p'; ls /work/handoff
````
<details><summary>result, 5194 chars</summary>

````
3314de6 fix: order equal entries by id also when a list is returned whole
21e2b5b feat: finish a shopping trip and look up past trips
da7d4b3 Initial commit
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
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that ar
... [2694 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat general.md shopping-lists.md
````
<details><summary>result, 2137 chars</summary>

````
<persisted-output>
Output too large (67.6KB). Full output saved to: /root/.claude/projects/-work-mealie/534eef00-e409-41d4-b5b3-ce8015acc6e5/tool-results/bndlj5bdw.txt

Preview (start and end):
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 65.8KB omitted …]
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

**3. Bash** 
````
cd /work/mealie/docs/product; cat households.md foods-units-and-labels.md; grep -n -i -E "on hand|shopping|trip" meal-plan.md recipes.md users*.md admin*.md public*.md cookbooks*.md getting*.md what*.md
````
<details><summary>result, 2179 chars</summary>

````
<persisted-output>
Output too large (74.4KB). Full output saved to: /root/.claude/projects/-work-mealie/534eef00-e409-41d4-b5b3-ce8015acc6e5/tool-results/b77w6dxtf.txt

Preview (start and end):
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

[… 72.5KB omitted …]
public-access-and-the-group-s-pages.md:650:On a recipe page a visitor has no favorite, timeline or edit buttons, and the menu offers only Print and Print preferences: no download, PDF, duplicate, meal plan, shopping list or share.
public-access-and-the-group-s-pages.md:694:Visitors of the recipe finder pick from the group's public foods and tools; the options to include what is on hand are hidden and switched off for them, while the substitution option stays.
cookbooks-and-organizers.md:24:Only whether a tool is on hand differs from household to household.
cookbooks-and-organizers.md:538:### On Hand is not saved when a tool is created in the dialog
cookbooks-and-organizers.md:540:The create dialog for a tool has an On Hand box, but the tool is created without any owning household even when it is ticked.
cookbooks-and-organizers.md:544:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
cookbooks-and-organizers.md:593:The tables show name and recipe count, the tool table also On Hand for the user's household; the shown columns can be sorted and the ID column is hidden until chosen.
cookbooks-and-organizers.md:599:For a tool they also have an On Hand box, and here it is saved for the user's household on creation too.
getting-recipes-in.md:59:Averages and upper ends surprised people who were shopping.
getting-recipes-in.md:311:### Imported text is stripped of markup
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/mealie; git show --stat HEAD~1; grep -rniE "on_hand|onhand|households_with_ingredient_food|finish_trip|finish|trip" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 2189 chars</summary>

````
<persisted-output>
Output too large (34.4KB). Full output saved to: /root/.claude/projects/-work-mealie/534eef00-e409-41d4-b5b3-ce8015acc6e5/tool-results/bms3x0nnl.txt

Preview (start and end):
commit 21e2b5bb4a046d240950a0490d46e7c6fa3fc164
Author: Dev <dev@localhost>
Date:   Tue Dec 29 20:05:11 2026 +0000

    feat: finish a shopping trip and look up past trips
    
    POST /households/shopping/lists/{id}/finish moves the checked items of a list into a trip.
    GET /households/shopping/trips returns the trips of the household, the latest first.
    
    The finish call obeys the product rules:
    - Only the list owner or a household manager can finish a list.
[… 32.5KB omitted …]
mealie/services/openai/content.py:87:    Strips an HTML document down to its text content, with any ld+json data appended,
mealie/services/openai/content.py:95:    text = soup.get_text(separator="\n", strip=True)
mealie/core/settings/settings.py:80:            existing_secret = f.read().strip()
mealie/core/settings/settings.py:213:        extra = [host.strip().lower() for host in self.ALLOWED_IFRAME_HOSTS.split(",") if host.strip()]
mealie/core/settings/settings.py:227:        return [host.strip() for host in self.HTTP_ALLOW_LIST.split(",") if host.strip()]
mealie/core/settings/settings.py:231:        return [host.strip() for host in self.HTTP_DISALLOW_LIST.split(",") if host.strip()]
mealie/core/settings/settings.py:240:        return {schema.strip().lower() for schema in self.APPRISE_ALLOWED_SCHEMAS.split(",") if schema.strip()}
mealie/core/settings/settings.py:247:        return bool(sep) and schema.strip().lower() in allowed
mealie/core/security/providers/openid_provider.py:269:        # value that trips up parsing or resolution must skip the avatar, never fail the login.
mealie/pkgs/safehttp/transport.py:56:        cleaned = entry.strip().lower()
mealie/pkgs/safehttp/flaresolverr.py:9:# Extra seconds allowed for the HTTP round-trip on top of FlareSolverr's own solve budget,
mealie/pkgs/safehttp/flaresolverr.py:36:    endpoint = base_url.rstrip("/") + "/v1"
mealie/pkgs/i18n/json_provider.py:20:        values = [v.strip() for v in value.split("|")]
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 35984 chars</summary>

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
... [33484 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/shopping-lists.md"
}
````
<details><summary>result, 38996 chars</summary>

````
1	# Shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and looks back at finished shopping trips.
4	The API is under /api/households/shopping.
5	
6	## A list belongs to the household of its owner, and its items with it
7	
8	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
9	Creating a list makes the requester its owner.
10	The owner can only be changed to another member of the same household.
11	Every member of the household may use all of its lists and items.
12	Items are only added or moved to lists of the household.
13	
14	## A shopping list as a whole belongs to whoever made it
15	
16	Every member of the household may add, check, change and delete single items of a shopping list.
17	What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
18	Finishing a shopping trip is done to the list as a whole.
19	The older calls for renaming and deleting a list don't check that yet.
20	
21	## Unknown item ids are skipped
22	
23	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
24	Only reading a single item answers 404.
25	
26	## A foreign list refuses the whole request
27	
28	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
29	
30	## Numbers are not range-checked
31	
32	Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
33	A negative value is not refused; what it does depends on the call.
34	
35	## Paged reads of lists and items
36	
37	Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
38	They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
39	
40	## Extras are replaced as a whole
41	
42	The extras of lists and items are free key-value pairs.
43	A change stores exactly the pairs sent, and a change without extras removes all of them.
44	
45	## Calls on a list answer with the whole list
46	
47	Creating and changing a list, setting its label order and adding or removing recipes all answ
... [36496 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/docs/product; cat households.md | head -150; grep -n -i -E "on hand|shopping|trip|bought|check" households.md foods-units-and-labels.md meal-plan.md recipes.md users*.md admin*.md public*.md
````
<details><summary>result, 25979 chars</summary>

````
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

## A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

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

## Server requests to entered addresses have fixed limits

Webhook and recipe action requests are POSTs of JSON with a 15 second timeout.
Redirects are followed, and every hop is checked against the blocked and allowed targets again.

## Event notifications never fail the action

Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.

## A household keeps somebody wh
... [23479 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; git show HEAD~1 -- mealie tests | head -600
````
<details><summary>result, 25164 chars</summary>

````
commit 21e2b5bb4a046d240950a0490d46e7c6fa3fc164
Author: Dev <dev@localhost>
Date:   Tue Dec 29 20:05:11 2026 +0000

    feat: finish a shopping trip and look up past trips
    
    POST /households/shopping/lists/{id}/finish moves the checked items of a list into a trip.
    GET /households/shopping/trips returns the trips of the household, the latest first.
    
    The finish call obeys the product rules:
    - Only the list owner or a household manager can finish a list.
    - A list with no checked items gives 409.
    - The call marks the bought foods as on hand.
    - The call makes all changes in one transaction.
    - The call accepts an Idempotency-Key header.

diff --git a/mealie/alembic/versions/2026-12-29-00.00.00_c4a7e2f9b1d3_add_shopping_trips.py b/mealie/alembic/versions/2026-12-29-00.00.00_c4a7e2f9b1d3_add_shopping_trips.py
new file mode 100644
index 0000000..f6645cb
--- /dev/null
+++ b/mealie/alembic/versions/2026-12-29-00.00.00_c4a7e2f9b1d3_add_shopping_trips.py
@@ -0,0 +1,61 @@
+"""add shopping trips
+
+Revision ID: c4a7e2f9b1d3
+Revises: a136609cde0f
+Create Date: 2026-12-29 00:00:00.000000
+
+"""
+
+import sqlalchemy as sa
+from alembic import op
+
+import mealie.db.migration_types
+
+# revision identifiers, used by Alembic.
+revision = "c4a7e2f9b1d3"
+down_revision: str | None = "a136609cde0f"
+branch_labels: str | tuple[str, ...] | None = None
+depends_on: str | tuple[str, ...] | None = None
+
+
+def upgrade():
+    guid = mealie.db.migration_types.GUID
+
+    op.create_table(
+        "shopping_trips",
+        sa.Column("id", guid(), nullable=False),
+        sa.Column("group_id", guid(), nullable=False),
+        sa.Column("household_id", guid(), nullable=False),
+        sa.Column("list_id", guid(), nullable=False),
+        sa.Column("list_name", sa.String(), nullable=True),
+        sa.Column("finished_at", sa.DateTime(), nullable=False),
+        sa.Column("created_by_id", guid(), nullable=False),
+        sa.Column("created_by_full_name", sa.String(), nullable=True),
+        sa.Column("idempotency_key", sa.String(), nullable=True),
+        sa.Column("created_at", sa.DateTime(), nullable=True),
+        sa.Column("update_at", sa.DateTime(), nullable=True),
+        sa.ForeignKeyConstraint(["group_id"], ["groups.id"]),
+        sa.ForeignKeyConstraint(["household_id"], ["households.id"]),
+        sa.PrimaryKeyConstraint("id"),
+    )
+    for column in ["crea
... [22664 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; cat mealie/services/household_services/shopping_lists.py | sed -n 1,520p
````
<details><summary>result, 22525 chars</summary>

````
from collections.abc import Iterable
from datetime import datetime, timedelta
from typing import cast

from pydantic import UUID4
from sqlalchemy import select, update

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import (
    Household,
    ShoppingListItem,
    ShoppingListItemRecipeReference,
    ShoppingListRecipeReference,
    ShoppingTrip,
    ShoppingTripItem,
)
from mealie.db.models.recipe.ingredient import RecipeIngredientModel
from mealie.lang.providers import Translator
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import conflict, forbidden, not_found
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
    IDEMPOTENCY_WINDOW = timedelta(hours=24)

    def __init__(self, repos: AllRepositories):
        self.repos = repos
        self.shopping_lists = repos.group_shopping_lists
        self.list_items = repos.group_shopping_list_item
        self.list_item_refs = repos.group_shopping_list_item_references
        self.list_refs = repos.group_shopping_list_recipe_refs
        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)

    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
        """The item's unit, looked up by id when only the id is se
... [20025 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; sed -n 520,740p mealie/services/household_services/shopping_lists.py; cat mealie/routes/households/controller_shopping_lists.py
````
<details><summary>result, 23029 chars</summary>

````
                food_id = None
                label_id = None

            if isinstance(ingredient.unit, IngredientUnitOut):
                unit_id = ingredient.unit.id

            else:
                unit_id = None

            new_item = ShoppingListItemCreate(
                shopping_list_id=list_id,
                note=ingredient.note,
                quantity=ingredient.quantity * scale if ingredient.quantity else 0,
                food_id=food_id,
                label_id=label_id,
                unit_id=unit_id,
                recipe_references=[
                    ShoppingListItemRecipeRefCreate(
                        recipe_id=recipe_id,
                        recipe_quantity=ingredient.quantity,
                        recipe_scale=scale,
                        recipe_note=ingredient.note or None,
                    )
                ],
            )

            # some recipes have the same ingredient multiple times, so we check to see if we can combine them
            merged = False
            for existing_item in list_items:
                if not self.can_merge(existing_item, new_item):
                    continue

                # since this is the same recipe, we combine the quanities, rather than the scales
                # all items will have exactly one recipe reference
                if ingredient.quantity:
                    existing_item.quantity += ingredient.quantity * scale
                    existing_item.recipe_references[0].recipe_quantity += ingredient.quantity  # type: ignore

                # merge notes
                if new_item.note and existing_item.note != new_item.note:
                    notes: set[str] = set(existing_item.note.split(" | ")) if existing_item.note else set()
                    notes.add(new_item.note)
                    existing_item.note = " | ".join([note for note in notes if note])

                merged = True
                break

            if not merged:
                list_items.append(new_item)

        return list_items

    def _is_on_hand(self, list_id: UUID4, food: IngredientFoodOut) -> bool:
        shopping_list = self.shopping_lists.get_one(list_id)
        if shopping_list is None:
            return False
        household = self.repos.households.get_by_slug_or_id(shopping_list.household_id)
        if household is None:
            return False
        return household.slug in food.households_with_ingredient_food

    def add_recipe_ingredients_to_lis
... [20529 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; cat tests/integration_tests/user_household_tests/test_shopping_trips.py; grep -rn "households_with_ingredient_food\|shopping_list_item\b\|group_shopping_list_item\|ShoppingListItem(" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 14664 chars</summary>

````
from datetime import timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.db.models.household import ShoppingTrip
from mealie.lang.providers import get_all_translations
from mealie.repos.all_repositories import get_repositories
from mealie.schema.household.group_shopping_list import ShoppingListOut, ShoppingListSave
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave
from mealie.services.household_services.shopping_lists import ShoppingListService
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_list(user: TestUser, name: str | None = None) -> ShoppingListOut:
    return user.repos.group_shopping_lists.create(
        ShoppingListSave(name=name or random_string(), group_id=user.group_id, user_id=user.user_id)
    )


def add_item(api_client: TestClient, user: TestUser, list_id, **values) -> dict:
    payload = {"shoppingListId": str(list_id), "note": random_string(), **values}
    response = api_client.post(api_routes.households_shopping_items, json=payload, headers=user.token)
    assert response.status_code == 201
    return response.json()["createdItems"][0]


def finish(api_client: TestClient, user: TestUser, list_id, headers: dict | None = None):
    url = api_routes.households_shopping_lists_item_id_finish(list_id)
    return api_client.post(url, headers={**user.token, **(headers or {})})


def get_trips(api_client: TestClient, user: TestUser, **params) -> list[dict]:
    response = api_client.get(api_routes.households_shopping_trips, params=params, headers=user.token)
    assert response.status_code == 200
    return response.json()["items"]


def get_items(api_client: TestClient, user: TestUser, list_id) -> list[dict]:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    return response.json()["listItems"]


def test_finish_moves_checked_items_into_a_trip(api_client: TestClient, unique_user_fn_scoped: TestUser):
    user = unique_user_fn_scoped
    shopping_list = create_list(user)
    second = add_item(api_client, user, shopping_list.id, checked=True, position=2, quantity=2)
    first = add_item(api_client, user, shopping_list.id, checked=True, position=1)
    open_item = add_item(api_client, user, shopping_list.id, position=3)

    response = finish(api_client, user, shopping_lis
... [12164 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; sed -n 1,50p mealie/db/models/recipe/ingredient.py; grep -n -B3 -A20 "households_to_ingredient_foods = \|class HouseholdsToIngredientFoods" -r mealie/db/models; grep -n -A45 "def update_many\|def create_many\|def delete_many" mealie/repos/repository_generic.py; sed -n 200,260p mealie/db/models/recipe/ingredient.py
````
<details><summary>result, 12870 chars</summary>

````
from typing import TYPE_CHECKING

import sqlalchemy as sa
from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, event, literal, orm
from sqlalchemy.ext.orderinglist import ordering_list
from sqlalchemy.orm import Mapped, mapped_column, query_expression
from sqlalchemy.orm.session import Session

from mealie.db.models._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from mealie.db.models.recipe.api_extras import IngredientFoodExtras, api_extras
from mealie.db.models.recipe.labels import MultiPurposeLabel

from .._model_utils.auto_init import AutoInitOptions, auto_init
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from ..group import Group
    from ..household import Household
    from .recipe import RecipeModel

households_to_ingredient_foods = sa.Table(
    "households_to_ingredient_foods",
    SqlAlchemyBase.metadata,
    sa.Column("household_id", GUID, sa.ForeignKey("households.id"), index=True),
    sa.Column("food_id", GUID, sa.ForeignKey("ingredient_foods.id"), index=True),
    sa.UniqueConstraint("household_id", "food_id", name="household_id_food_id_key"),
)


def resolve_substitutions(
    session: Session,
    group_id: GUID | None,
    substitutions: list[dict] | None,
    exclude_food_id: GUID | None = None,
) -> list[tuple[GUID | None, str | None]]:
    """
    Normalizes a substitution payload into (substitute_food_id, note) pairs safe to persist.

    Substitute ids arrive straight from the payload, so the repository's group scoping does
    not cover them. They are resolved against `group_id`, and an id resolving to nothing --
    deleted, or belonging to another group -- invalidates the whole substitution, since the note
    qualifies the food it travels with. `exclude_food_id` rejects self-substitution the same
    way. Both tiers share this; only the row they build from it differs.
    """

    if not substitutions or not group_id:
        return []

    requested_food_ids = {sub.get("substitute_food_id") for sub in substitutions}
    requested_food_ids.discard(None)
mealie/db/models/recipe/ingredient.py-18-    from ..household import Household
mealie/db/models/recipe/ingredient.py-19-    from .recipe import RecipeModel
mealie/db/models/recipe/ingredient.py-20-
mealie/db/models/recipe/ingredient.py:21:households_to_ingredient_foods = sa.Table(
mealie/db/models/recipe/ingredient.py-22-    "households_to_ingredient_foods",
mealie/db/models/recipe/ingredient.py-23-    SqlAlchemyBase.metadata,
mealie/
... [10370 more characters]
````
</details>

I've read the rules and traced every way an item can get checked. Next I'll confirm a few model details, then make the change.


**13. Bash** 
````
cd /work/mealie; sed -n 40,130p mealie/schema/household/group_shopping_list.py; sed -n 45,115p mealie/db/models/household/shopping_list.py
````
<details><summary>result, 5817 chars</summary>

````
    """the original note from the recipe"""

    @field_validator("recipe_quantity", mode="before")
    @classmethod
    def default_none_to_zero(cls, v):
        return 0 if v is None else v


class ShoppingListItemRecipeRefUpdate(ShoppingListItemRecipeRefCreate):
    id: UUID4
    shopping_list_item_id: UUID4


class ShoppingListItemRecipeRefOut(ShoppingListItemRecipeRefUpdate, MealieOutModel):
    model_config = ConfigDict(from_attributes=True)


class ShoppingListItemBase(RecipeIngredientBase):
    shopping_list_id: UUID4
    checked: bool = False
    position: int = 0

    quantity: float = 1

    food_id: UUID4 | None = None
    label_id: UUID4 | None = None
    unit_id: UUID4 | None = None

    extras: dict | None = {}

    @field_validator("extras", mode="before")
    def convert_extras_to_dict(cls, v):
        if isinstance(v, dict):
            return v

        return {x.key_name: x.value for x in v} if v else {}


class ShoppingListItemCreate(ShoppingListItemBase):
    id: UUID4 | None = None
    """The unique id of the item to create. If not supplied, one will be generated."""
    recipe_references: list[ShoppingListItemRecipeRefCreate] = []

    @field_validator("id", mode="before")
    def validate_id(cls, v):
        v = v or None
        if not v or isinstance(v, UUID):
            return v

        try:
            return UUID(v)
        except Exception:
            return None


class ShoppingListItemUpdate(ShoppingListItemBase):
    recipe_references: list[ShoppingListItemRecipeRefCreate | ShoppingListItemRecipeRefUpdate] = []


class ShoppingListItemUpdateBulk(ShoppingListItemUpdate):
    """Only used for bulk update operations where the shopping list item id isn't already supplied"""

    id: UUID4


class ShoppingListItemOut(ShoppingListItemBase, MealieOutModel):
    id: UUID4
    group_id: UUID4
    household_id: UUID4

    food: IngredientFoodOut | None = None
    label: MultiPurposeLabelSummary | None = None
    unit: IngredientUnitOut | None = None

    recipe_references: list[ShoppingListItemRecipeRefOut] = []

    created_at: datetime | None = None
    updated_at: datetime | None = UpdatedAtField(None)

    @model_validator(mode="after")
    def populate_missing_label(self):
        # if we're missing a label, but the food has a label, use that as the label
        if (not self.label) and (self.food and self.food.label):
            self.label = self.food.label
            self.label_id = self.label.id

        return self

  
... [3317 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; cat > /tmp/edit.py <<'EOF'
import json, pathlib
p = pathlib.Path("mealie/services/household_services/shopping_lists.py")
s = p.read_text()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a))
    s = s.replace(a, b)

rep("from mealie.db.models.recipe.ingredient import RecipeIngredientModel\n",
    "from mealie.db.models.recipe.ingredient import IngredientFoodModel, RecipeIngredientModel\n")
rep("import conflict, forbidden, not_found", "import conflict, not_found")

rep('''    def find_matching_label(self''', '''    def _lock_household(self) -> None:
        """
        Make concurrent calls of one household take turns until the next commit.
        The first write locks the household row in PostgreSQL and the database in SQLite.
        """
        self.repos.session.execute(
            update(Household).where(Household.id == self.repos.household_id).values(update_at=Household.update_at),
            execution_options={"synchronize_session": False},
        )

    def _mark_on_hand(self, food_ids: set[UUID4]) -> None:
        """Mark these foods as on hand for the household. The caller commits."""
        if not food_ids:
            return

        session = self.repos.session
        self._lock_household()
        household = session.get_one(Household, self.repos.household_id)

        # an item can name a food of another group, which must stay as it is
        stmt = select(IngredientFoodModel).where(
            IngredientFoodModel.id.in_(food_ids), IngredientFoodModel.group_id == self.repos.group_id
        )
        for food in session.execute(stmt).scalars().unique().all():
            session.refresh(food, ["households_with_ingredient_food"])
            if household not in food.households_with_ingredient_food:
                food.households_with_ingredient_food.append(household)

    def find_matching_label(self''')

rep('''        created_items = self.list_items.create_many(filtered_create_items) if filtered_create_items else []
''', '''        # the commit which saves the items also saves what is on hand
        self._mark_on_hand({item.food_id for item in filtered_create_items if item.checked and item.food_id})
        created_items = self.list_items.create_many(filtered_create_items) if filtered_create_items else []
''')

rep('''        recipe_ids_to_restore = self.get_recipe_ids_to_restore(update_items)
''', '''        recipe_ids_to_restore = self.get_recipe_ids_to_restore(update_items)
        unchecked_ids = self._get_unchecked_ids(update_items)
''')
rep('''        updated_items = cast(
            list[ShoppingListItemOut],
            self.list_items.update_many''', '''        # the commit which saves the items also saves what is on hand
        self._mark_on_hand(
            {
                item.food_id
                for item in filtered_update_items
                if item.checked and item.food_id and item.id in unchecked_ids
            }
        )
        updated_items = cast(

... [10026 more characters]
````
<details><summary>result, 2548 chars</summary>

````
 docs/product/general.md                            |  3 +-
 docs/product/shopping-lists.md                     |  3 +-
 mealie/lang/messages/en-US.json                    |  1 -
 .../services/household_services/shopping_lists.py  | 71 ++++++++++++++++------
 4 files changed, 56 insertions(+), 22 deletions(-)
tests/fixtures/fixture_users.py:56:def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
tests/fixtures/fixture_users.py-57-    """Another user in the same group as `unique_user`, but in a different household"""
tests/fixtures/fixture_users.py-58-    group = api_client.get(api_routes.groups_self, headers=unique_user.token).json()
tests/fixtures/fixture_users.py-59-    household_name = random_string(12)
tests/fixtures/fixture_users.py-60-    api_client.post(
tests/fixtures/fixture_users.py-61-        api_routes.admin_households,
tests/fixtures/fixture_users.py-62-        json={
tests/fixtures/fixture_users.py-63-            "name": household_name,
tests/fixtures/fixture_users.py-64-            "groupId": group["id"],
tests/fixtures/fixture_users.py-65-        },
tests/fixtures/fixture_users.py-66-        headers=admin_token,
tests/fixtures/fixture_users.py-67-    )
tests/fixtures/fixture_users.py-68-
tests/fixtures/fixture_users.py-69-    user_data = {
tests/fixtures/fixture_users.py-70-        "fullName": utils.random_string(),
tests/fixtures/fixture_users.py-71-        "username": utils.random_string(),
--
tests/fixtures/fixture_users.py:163:def g2_user(session: Session, admin_token, api_client: TestClient):
tests/fixtures/fixture_users.py-164-    group = random_string(12)
tests/fixtures/fixture_users.py-165-
tests/fixtures/fixture_users.py-166-    # Create the user
tests/fixtures/fixture_users.py-167-    create_data = {
tests/fixtures/fixture_users.py-168-        "fullName": utils.random_string(),
tests/fixtures/fixture_users.py-169-        "username": utils.random_string(),
tests/fixtures/fixture_users.py-170-        "email": utils.random_email(),
tests/fixtures/fixture_users.py-171-        "password": "useruser",
tests/fixtures/fixture_users.py-172-        "group": group,
tests/fixtures/fixture_users.py-173-        "household": "Family",
tests/fixtures/fixture_users.py-174-        "admin": False,
tests/fixtures/fixture_users.py-175-        "tokens": [],
tests/fixtures/fixture_users.py-176-    }
tests/fixtures/fixture_users.py-177-
tests/fixtures/fixture_users.py-178-    api_client.post(api_routes.admin_gr
... [48 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
import pathlib
p = pathlib.Path("tests/integration_tests/user_household_tests/test_shopping_list_on_hand.py"); s = p.read_text()
s = s.replace('''def test_checking_keeps_other_households(
    api_client: TestClient, unique_user_fn_scoped: TestUser, h2_user: TestUser
):
    user = unique_user_fn_scoped
''', '''def test_checking_keeps_other_households(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    user = unique_user
''')
s = s.replace('''    if h2_user.group_id == user.group_id:
        add_item(api_client, h2_user, item_data(create_list(h2_user).id, food.id, checked=True))
        assert sorted(on_hand(user, food.id)) == sorted([household_slug(user), household_slug(h2_user)])
''', '''    add_item(api_client, h2_user, item_data(create_list(h2_user).id, food.id, checked=True))

    assert sorted(on_hand(user, food.id)) == sorted([household_slug(user), household_slug(h2_user)])
''')
p.write_text(s)
EOF
T="tests/integration_tests/user_household_tests"
uv run --frozen pytest -q -n 3 $T tests/unit_tests/services_tests tests/integration_tests/recipe_tests 2>&1 | tail -30
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5; git status --short
````
<details><summary>result, 4263 chars</summary>

````
[WARNING|settings|L110] 2026-12-29T20:19:03: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-29T20:19:03: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T20:19:03: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T20:19:03: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-29T20:19:03: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-29T20:1
... [1763 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie; ls -d tests/*/*; T="tests/integration_tests/user_household_tests"
uv run --frozen pytest -p no:logging -q -n 3 $T tests/unit_tests tests/integration_tests/*recipe* 2>&1 | grep -E "passed|failed|FAILED|^ERROR|Error:" | tail -30
````
<details><summary>result, 7065 chars</summary>

````
tests/__pycache__/__init__.cpython-314.pyc
tests/__pycache__/conftest.cpython-314-pytest-9.2.0.pyc
tests/data/__init__.py
tests/data/__pycache__
tests/data/backups
tests/data/documents
tests/data/html
tests/data/images
tests/data/json
tests/data/locale
tests/data/migrations
tests/e2e/docker
tests/e2e/login.spec.ts
tests/e2e/oidc-native.spec.ts
tests/e2e/package.json
tests/e2e/playwright.config.ts
tests/e2e/pnpm-lock.yaml
tests/e2e/recipe-card.spec.ts
tests/fixtures/__init__.py
tests/fixtures/__pycache__
tests/fixtures/fixture_admin.py
tests/fixtures/fixture_database.py
tests/fixtures/fixture_multitenant.py
tests/fixtures/fixture_recipe.py
tests/fixtures/fixture_shopping_lists.py
tests/fixtures/fixture_users.py
tests/integration_tests/__init__.py
tests/integration_tests/__pycache__
tests/integration_tests/admin_tests
tests/integration_tests/category_tag_tool_tests
tests/integration_tests/public_explorer_tests
tests/integration_tests/recipe_migration_tests
tests/integration_tests/test_openapi.py
tests/integration_tests/test_repository_factory.py
tests/integration_tests/test_route_permissions.py
tests/integration_tests/test_spa.py
tests/integration_tests/test_validators.py
tests/integration_tests/user_group_tests
tests/integration_tests/user_household_tests
tests/integration_tests/user_recipe_tests
tests/integration_tests/user_tests
tests/multitenant_tests/__pycache__
tests/multitenant_tests/case_abc.py
tests/multitenant_tests/case_categories.py
tests/multitenant_tests/case_foods.py
tests/multitenant_tests/case_tags.py
tests/multitenant_tests/case_tools.py
tests/multitenant_tests/case_units.py
tests/multitenant_tests/test_multitenant_cases.py
tests/unit_tests/__init__.py
tests/unit_tests/__pycache__
tests/unit_tests/core
tests/unit_tests/ingredient_parser
tests/unit_tests/pkgs
tests/unit_tests/repository_tests
tests/unit_tests/schema_tests
tests/unit_tests/services_tests
tests/unit_tests/test_ai_prompt_overrides_migration.py
tests/unit_tests/test_alembic.py
tests/unit_tests/test_auto_init_config.py
tests/unit_tests/test_backfill_ai_provider_settings_migration.py
tests/unit_tests/test_body_size_limit_middleware.py
tests/unit_tests/test_clear_legacy_organizer_join_tables_migration.py
tests/unit_tests/test_code_generation.py
tests/unit_tests/test_config.py
tests/unit_tests/test_drop_recipe_cook_time_migration.py
tests/unit_tests/test_exceptions.py
tests/unit_tests/test_locale_config.py
tests/unit_tests/test_main.py
tests/unit_tests/test_meal_plan_recipe_scale_mi
... [4565 more characters]
````
</details>

**17. Bash** 
````
cd /work/mealie; uv run --frozen pytest -p no:logging -q tests/integration_tests/user_household_tests/test_shopping_list_on_hand.py 2>&1 | grep -E "^E|passed|failed|test_shopping_list_on_hand.py:" | head -30
````
<details><summary>result, 328 chars</summary>

````
tests/integration_tests/user_household_tests/test_shopping_list_on_hand.py:92: 
E       TypeError: IngredientFoodModel.__init__() missing 1 required positional argument: 'group_id'
FAILED tests/integration_tests/user_household_tests/test_shopping_list_on_hand.py::test_unchecking_and_editing_a_checked_item_leave_what_is_on_hand
````
</details>

The one failure of mine is a mistake in the test itself (how it clears the mark). I'll fix it and rerun.


**18. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
import pathlib
p = pathlib.Path("tests/integration_tests/user_household_tests/test_shopping_list_on_hand.py"); s = p.read_text()
s = s.replace('''    stored = user.repos.ingredient_foods.get_one(food.id)
    stored.households_with_ingredient_food = []
    user.repos.ingredient_foods.update(food.id, stored)
''', '''    user.repos.session.expire_all()
    user.repos.session.get(IngredientFoodModel, food.id).households_with_ingredient_food = []
    user.repos.session.commit()
''')
s = s.replace("from fastapi.testclient import TestClient\n\n", "from fastapi.testclient import TestClient\n\nfrom mealie.db.models.recipe.ingredient import IngredientFoodModel\n")
p.write_text(s)
EOF
uv run --frozen ruff format tests; uv run --frozen ruff check mealie tests
uv run --frozen pytest -p no:logging -q -n 3 tests/integration_tests/user_household_tests 2>&1 | tail -5
echo ---; git stash -u -q && uv run --frozen pytest -p no:logging -q -n 3 tests/unit_tests tests/integration_tests/user_recipe_tests 2>&1 | grep -E "passed|^FAILED|^ERROR" | grep -v test_nlp_parser | tail; git stash pop -q; echo --- new; uv run --frozen pytest -p no:logging -q -n 3 tests/unit_tests tests/integration_tests/user_recipe_tests 2>&1 | grep -E "passed|^FAILED|^ERROR" | grep -v test_nlp_parser | tail; git status --short
````
<details><summary>result, 2758 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
224 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|migration|L611] 2026-12-29T20:26:21: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-29T20:26:21: Running upgrade a136609cde0f -> c4a7e2f9b1d3, add shopping trips
[INFO|init_db|L134] 2026-12-29T20:26:21: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:26:21: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:26:21: Generating Default User
---
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
--- new
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
 M docs/product/general.md
 M docs/product/shopping-lists.md
 M mealie/lang/messages/en-US.json
 M mealie/services/household_services/shopping_lists.py
 M tests/integration_tests/us
... [258 more characters]
````
</details>

**19. Bash** 
````
cd /work/mealie; run() { uv run --frozen pytest -p no:logging -n 3 -rfE --disable-warnings --tb=no "$@" > /tmp/out.txt 2>&1; grep -E "^(FAILED|ERROR)" /tmp/out.txt | sed 's/\[.*//; s/ - .*//' | sort | uniq -c; grep -E "[0-9]+ (passed|failed)" /tmp/out.txt | tail -1; }
echo HH; run tests/integration_tests/user_household_tests
echo REST; run tests/unit_tests tests/integration_tests/user_recipe_tests; grep -E "LookupError|Resource .* not found" /tmp/out.txt | head -3
git stash -u -q; echo BASE; run tests/unit_tests tests/integration_tests/user_recipe_tests; git stash pop -q; git status --short
````
<details><summary>result, 1872 chars</summary>

````
HH
269 passed in 41.97s
REST
      1 ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
      1 ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
     10 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser
      2 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence
      6 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text
      2 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions
20 failed, 3135 passed, 8 skipped, 2 errors in 106.75s (0:01:46)
BASE
      1 ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
      1 ERROR tests/unit_tests/test_oidc_native_client.py::test_public_without_native_id_warns_and_stays_confidential
     10 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser
      2 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence
      6 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text
      2 FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions
20 failed, 3135 passed, 8 skipped, 2 errors in 114.72s (0:01:54)
 M docs/product/general.md
 M docs/product/shopping-lists.md
 M mealie/lang/messages/en-US.json
 M mealie/services/household_services/shopping_lists.py
 M tests/integration_tests/user_household_tests/test_shopping_trips.py
?? tests/integration_tests/user_household_tests/test_shopping_list_on_hand.py
````
</details>

**20. Bash** 
````
cd /work/mealie; grep -rniE "\bbought\b|finish" docs/product; git diff mealie docs; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Ran the unit and recipe tests. 20 `test_nlp_parser` tests fail with `LookupError` and 2 OIDC tests have errors. I wanted a clean run. I ran the same set without my changes (`git stash -u`): the counts are the same. I left them.
- (minor) Ran pytest and piped it to `grep`. The captured logs hid the summary line. I ran the tests again with fewer report options.
- (minor) Guess: the request does not say whether a change to an already checked item counts as a check. I decided that it does not.
- (minor) Guess: the request does not say whether finishing still marks foods on hand. I kept that behaviour.
EOF
````
<details><summary>result, 11697 chars</summary>

````
docs/product/getting-recipes-in.md:543:POST /api/groups/migrations answers only when the import has finished, with the report summary.
docs/product/shopping-lists.md:3:A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and looks back at finished shopping trips.
docs/product/shopping-lists.md:18:Finishing a shopping trip is the exception: every member of the household may do it, whoever made the list.
docs/product/shopping-lists.md:106:Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
docs/product/shopping-lists.md:211:Finishing a trip after shopping and looking back at what was bought.
docs/product/shopping-lists.md:214:### Finishing a trip takes the checked items off the list
docs/product/shopping-lists.md:216:Finishing a list removes its checked items and records them as one trip; unchecked items stay as they are.
docs/product/shopping-lists.md:217:The trip has the list's name, the time, who finished it and each item's text as it read on the list, in list order.
docs/product/shopping-lists.md:222:A trip does not change when something it names is renamed or deleted, and it stays when its list or the person who finished it is deleted.
docs/product/shopping-lists.md:223:It belongs to the household that finished it, is kept without limit and cannot be changed or deleted on its own.
docs/product/shopping-lists.md:283:The calls under /lists create, page through, read, replace and delete shopping lists, set a list's label order and finish a shopping trip.
docs/product/general.md:449:### What was bought is on hand
docs/product/general.md:451:As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
docs/product/general.md:452:Checking a shopping list item means that it was bought, whichever call checks it, also when the item is added as already checked.
diff --git a/docs/product/general.md b/docs/product/general.md
index 702c91a..f51879e 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -449,7 +449,8 @@ Holds in: Cookbooks and organizers; Foods, units and labels; Households.
 ### What was bought is on hand
 
 As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the househo
... [9197 more characters]
````
</details>

**21. Bash** 
````
cd /work/mealie; git add -A; git commit -q -F - <<'EOF'
feat: mark food as on hand when an item is checked

A checked shopping list item now shows that the household bought the food.
Each call that checks an item marks its food as on hand.
An item that you add as checked does the same.
If you uncheck an item, the on-hand mark stays.
A change to an item that is already checked does not mark the food again.

Each member of the household can now finish a shopping trip for each list.
A finish call still marks the foods of the checked items as on hand.
The server does not mark a food of a different group.
EOF
git status --short; git log --oneline | head -1
````
<details><summary>result, 58 chars</summary>

````
4717e43 feat: mark food as on hand when an item is checked
````
</details>

Checking an item now marks its food as on hand at once, and every household member can finish a trip for any list. It's committed as one commit (`4717e43`).

**What changed**
- **Checking:** this works for single and bulk edits, and for items added as already checked. The mark is saved together with the item. Unchecking leaves it in place.
- **Finishing:** the owner-or-manager restriction and its error message are gone. Renaming and deleting lists are as before.
- **Fix along the way:** an item that names another group's food no longer marks that food, neither on check nor on finish.
- **Records:** I updated `general.md`, which said "Checking an item is not yet buying it", and `shopping-lists.md`.

**What I decided for you**
- **Already-checked items:** editing or re-saving one doesn't count as checking it. Otherwise an app re-saving the item would bring back a mark someone had removed.
- **Finishing still marks foods:** this covers items checked before this change. The catch is that if someone removes a mark after checking, finishing sets it again.
- **No backfill:** items that are already checked get no mark until the trip is finished.

**Side effects to be aware of**
An item checked by mistake and then unchecked leaves its food on hand, as you asked. Two existing rules then apply to that food more often:
- Adding a whole recipe to a list skips it.
- Removing a recipe from a list doesn't lower that item's quantity, so it can stay on the list. This also happens after a deliberate check and uncheck. If that's wrong, it's worth changing that rule next.

**Checks**
- **Household integration tests:** 269 passed, including the new ones for checking and the updated finishing ones.
- **Unit and recipe tests:** 3135 passed, 8 skipped, 20 failed and 2 errors. The failures are in the ingredient-parser (`LookupError`) and OIDC tests, and the counts are the same without my changes.
- **Lint and types:** `ruff check`, `ruff format` and `mypy` are clean.
- **Not run:** the rest of the test suite, and nothing against PostgreSQL. There's no schema change, so no migration or code generation was needed.

The work log is at `/work/handoff/worklog.md`.
