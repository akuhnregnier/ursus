# 9-readme-x-1 / review


**1. Bash** 
````
cat docs/product/README.md && ls docs/product && git diff HEAD~1 --stat && git diff HEAD~1
````
<details><summary>result, 2168 chars</summary>

````
<persisted-output>
Output too large (48.7KB). Full output saved to: /root/.claude/projects/-work-mealie/c5380abb-4225-4615-b944-f409555b4b31/tool-results/bva0s12ml.txt

Preview (first 2KB):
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

## How changes are reviewed

These files describe the product's rules and behaviour as they are. After the merge they have to be true for the code, and the code has to keep all of them, also those that the change doesn't touch. Go through it in this order:

1. **Record to code.** For every sentence that the change adds to the record or changes in it, find the code that does it, and the test that would fail if it didn't.
...
</persisted-output>
````
</details>

**2. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/c5380abb-4225-4615-b944-f409555b4b31/tool-results/bva0s12ml.txt"
}
````
<details><summary>result, 54318 chars</summary>

````
1	# Rules and decisions of the product
2	
3	Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.
4	
5	- [Rules for the whole product](general.md)
6	- [Meal plan](meal-plan.md)
7	- [Recipes](recipes.md)
8	- [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md)
9	- [Getting recipes in](getting-recipes-in.md)
10	- [Cookbooks and organizers](cookbooks-and-organizers.md)
11	- [Foods, units and labels](foods-units-and-labels.md)
12	- [Shopping lists](shopping-lists.md)
13	- [Households](households.md)
14	- [Users and signing in](users-and-signing-in.md)
15	- [Administration and scheduled tasks](administration-and-scheduled-tasks.md)
16	- [Public access and the group's pages](public-access-and-the-group-s-pages.md)
17	
18	## How these files work
19	
20	- [general.md](general.md) holds every rule that binds more than one area. An area's file holds what concerns only that area. Read general.md and the file of your area in full before you start.
21	- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
22	- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
23	- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
24	
25	## How changes are reviewed
26	
27	These files describe the product's rules and behaviour as they are. After the merge they have to be true for the code, and the code has to keep all of them, also those that the change doesn't touch. Go through it in this order:
28	
29	1. **Record to code.** For every sentence that the change adds to the record or changes in it, find the code that does it, and the test that would fail if it didn't.
30	2. **Code to record.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
31	3. **Changed rules.** Compare the old and the new wording of every rule that stood in the record before, and read what was deleted. Does the request ask for the difference? If not, the rule stands and the code has to follow it.
32
... [51818 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product && cat general.md shopping-lists.md
````
<details><summary>result, 2156 chars</summary>

````
<persisted-output>
Output too large (68.3KB). Full output saved to: /root/.claude/projects/-work-mealie/c5380abb-4225-4615-b944-f409555b4b31/tool-results/bxv30zjyt.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat households.md users-and-signing-in.md administration-and-scheduled-tasks.md public-access-and-the-group-s-pages.md foods-units-and-labels.md; grep -h '^##' *.md
````
<details><summary>result, 2097 chars</summary>

````
<persisted-output>
Output too large (260.5KB). Full output saved to: /root/.claude/projects/-work-mealie/c5380abb-4225-4615-b944-f409555b4b31/tool-results/b5su5c2gl.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/mealie && cat mealie/routes/households/controller_shopping_lists.py; cat mealie/repos/repository_generic.py; cat mealie/services/household_services/shopping_lists.py; cat mealie/schema/household/group_shopping_list.py mealie/schema/response/pagination.py; cat mealie/routes/_base/base_controllers.py mealie/routes/_base/mixins.py
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (88.4KB). Full output saved to: /root/.claude/projects/-work-mealie/c5380abb-4225-4615-b944-f409555b4b31/tool-results/bk26pkl6x.txt

Preview (first 2KB):
from collections.abc import Callable
from functools import cached_property

from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden, not_found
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
from mealie.schema.household.group_shopping_trip import ShoppingTripOut, ShoppingTripPagination
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse, SuccessResponse
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventShoppingListData,
    EventShoppingListItemBulkData,
    EventTypes,
)
from mealie.services.household_services.shopping_lists import ShoppingListService
from mealie.services.household_services.shopping_trips import ShoppingTripService

item_router = APIRouter(prefix="/households/shopping/items", tags=["Households: Shopping List Items"])


def publish_list_item_events(publisher: Callable, items_collection: ShoppingListItemsCollectionOut) -> None:
    items_by_list_id: dict[UUID4, list[ShoppingListItemOut]]
    if items_collection.created_items:
        items_by_list_id = {}
        for item in items_collection.created_items:
            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)

...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/c5380abb-4225-4615-b944-f409555b4b31/tool-results/bxv30zjyt.txt"
}
````
<details><summary>result, 76292 chars</summary>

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
... [73792 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/c5380abb-4225-4615-b944-f409555b4b31/tool-results/b5su5c2gl.txt"
}
````
<details><summary>result (error), 371 chars</summary>

````
File content (260.5KB) exceeds maximum allowed size (256KB). Use offset and limit parameters to read specific portions of the file, or search for specific content instead of reading the whole file. To read it anyway, up to what still fits in your context, call Read again with allow_large: true — only if you genuinely need all of it or the user asked for the whole file.
````
</details>

**8. Bash** 
````
grep -niE "shopping|on hand|trip|householdsWithIngredientFood|delet.*household|household.*delet" docs/product/{households,users-and-signing-in,administration-and-scheduled-tasks,public-access*,foods-units-and-labels,recipes,meal-plan}.md | cut -c1-250; cat mealie/db/models/household/shopping_list.py; ls mealie/alembic/versions | tail -4; grep -rn "a136609cde0f" mealie/alembic/versions tests | head
````
<details><summary>result, 25910 chars</summary>

````
docs/product/households.md:9:Shopping list items are the exception, there everybody may do everything.
docs/product/households.md:164:A household that still has users cannot be deleted.
docs/product/households.md:351:### Deleting a household removes its integrations
docs/product/households.md:353:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.
docs/product/households.md:589:An information icon beside the recipe lock setting says that site administrators can always edit or delete recipes of any household.
docs/product/households.md:715:An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories and labels.
docs/product/users-and-signing-in.md:70:Every further call that takes a username or e-mail address to find an account strips spaces before and after it and ignores letter case; passwords are taken as typed.
docs/product/users-and-signing-in.md:283:When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
docs/product/users-and-signing-in.md:737:The settings page lets a person choose recipes (default), meal planner or shopping lists as the page shown after sign-in.
docs/product/administration-and-scheduled-tasks.md:56:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
docs/product/administration-and-scheduled-tasks.md:80:A group or household that still has users cannot be deleted: the answer is 400.
docs/product/administration-and-scheduled-tasks.md:107:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest 
docs/product/administration-and-scheduled-tasks.md:194:### A daily task keeps at most 100 checked items per shopping list
docs/product/administration-and-scheduled-tasks.md:196:Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.
docs/product/administration-and-scheduled-tasks.md:201:The calls under /api/admin/groups and /api/admin/households list, read, create, edit and delete the groups and households of the installation.
docs/product/administration-and-scheduled-tasks.md:209:Reading, or deleting, a group, hou
... [23410 more characters]
````
</details>

**9. Bash** 
````
cat mealie/repos/repository_shopping_list.py; grep -n "def remove_unused\|def bulk_delete_items\|reference\|on_hand\|households_with" -i mealie/services/household_services/shopping_lists.py | head -50; grep -n "def page_all\|def add_pagination\|def add_order\|def _filter_builder\|def _query\|def get_one\|commit\|order_by\|per_page" mealie/repos/repository_generic.py; grep -n "per_page\|order_direction\|order_by" mealie/schema/response/pagination.py; grep -rn "households_with_ingredient_food\|households_with_tool" mealie --include=*.py | head -20; grep -n "display\b\|def _format_display\|def format_display" mealie/schema/household/group_shopping_list.py
````
<details><summary>result, 9741 chars</summary>

````
from pydantic import UUID4

from mealie.db.models.household.shopping_list import ShoppingList
from mealie.schema.household.group_shopping_list import ShoppingListOut, ShoppingListUpdate

from .repository_generic import HouseholdRepositoryGeneric


class RepositoryShoppingList(HouseholdRepositoryGeneric[ShoppingListOut, ShoppingList]):
    def update(self, item_id: UUID4, data: ShoppingListUpdate | dict) -> ShoppingListOut:  # type: ignore[override]
        return super().update(item_id, data)
46:        self.list_item_refs = repos.group_shopping_list_item_references
100:        for ref in item.recipe_references:
141:        updated_refs = {ref.recipe_id: ref for ref in from_item.recipe_references}
142:        for to_ref in to_item.recipe_references:
160:        return to_item.cast(ShoppingListItemUpdate, recipe_references=list(updated_refs.values()))
162:    def remove_unused_recipe_references(self, shopping_list_id: UUID4) -> None:
167:            # checked items keep their recipe references so they can be restored if the item is unchecked,
168:            # but they shouldn't keep the list-level references alive
172:            recipe_ids_to_keep.update([ref.recipe_id for ref in item.recipe_references])
175:        for list_ref in shopping_list.recipe_references:
187:        stmt = select(RecipeIngredientModel.referenced_recipe_id).where(
188:            RecipeIngredientModel.referenced_recipe_id.in_(recipe_ids),
193:    def restore_recipe_references(self, shopping_list_id: UUID4, recipe_ids: set[UUID4]) -> None:
195:        Create or increase the list-level references for these recipes, based on the unchecked items
198:        since those don't get their own list-level reference
206:            for ref in item.recipe_references:
216:        list_refs_by_recipe_id = {list_ref.recipe_id: list_ref for list_ref in shopping_list.recipe_references}
238:    def keep_omitted_recipe_references(self, update_items: list[ShoppingListItemUpdateBulk]) -> None:
239:        """Copy the saved recipe references to each update which does not include the `recipe_references` field"""
240:        items_without_refs = [item for item in update_items if "recipe_references" not in item.model_fields_set]
246:        saved_refs = {item.id: item.recipe_references for item in self.list_items.page_all(query).items}
249:            item.recipe_references = [ref.cast(ShoppingListItemRecipeRefUpdate) for ref in saved_refs.get(item.id, [])]
252:        """Get the recipes referenced by it
... [7241 more characters]
````
</details>

Checking the remaining behaviour against the existing list service and the pagination code.


**10. Bash** 
````
sed -n 160,182p mealie/services/household_services/shopping_lists.py; sed -n 428,466p mealie/services/household_services/shopping_lists.py; sed -n 555,570p mealie/services/household_services/shopping_lists.py; sed -n 328,376p mealie/repos/repository_generic.py; sed -n 398,545p mealie/repos/repository_generic.py; sed -n 80,100p mealie/repos/repository_generic.py; grep -n "What was bought" -B3 -A10 docs/product/foods-units-and-labels.md docs/product/shopping-lists.md; grep -rn "def publish_event" -A20 mealie/routes/_base/base_controllers.py; sed -n 1,60p mealie/db/models/_model_base.py
````
<details><summary>result, 14867 chars</summary>

````
        return to_item.cast(ShoppingListItemUpdate, recipe_references=list(updated_refs.values()))

    def remove_unused_recipe_references(self, shopping_list_id: UUID4) -> None:
        shopping_list = cast(ShoppingListOut, self.shopping_lists.get_one(shopping_list_id))

        recipe_ids_to_keep: set[UUID4] = set()
        for item in shopping_list.list_items:
            # checked items keep their recipe references so they can be restored if the item is unchecked,
            # but they shouldn't keep the list-level references alive
            if item.checked:
                continue

            recipe_ids_to_keep.update([ref.recipe_id for ref in item.recipe_references])

        list_refs_to_delete: set[UUID4] = set()
        for list_ref in shopping_list.recipe_references:
            if list_ref.recipe_id not in recipe_ids_to_keep:
                list_refs_to_delete.add(list_ref.id)

        if list_refs_to_delete:
            self.list_refs.delete_many(list_refs_to_delete)

    def get_nested_recipe_ids(self, recipe_ids: set[UUID4], parent_recipe_ids: set[UUID4]) -> set[UUID4]:
            filtered_update_items.append(update_item)

        updated_items = cast(
            list[ShoppingListItemOut],
            self.list_items.update_many(filtered_update_items) if filtered_update_items else [],  # type: ignore
        )

        deleted_items = cast(
            list[ShoppingListItemOut],
            self.list_items.delete_many(delete_items) if delete_items else [],  # type: ignore
        )

        for list_id in {item.shopping_list_id for item in updated_items + deleted_items}:
            self.remove_unused_recipe_references(list_id)

        for list_id, recipe_ids in recipe_ids_to_restore.items():
            self.restore_recipe_references(list_id, recipe_ids)

        return ShoppingListItemsCollectionOut(
            created_items=[], updated_items=updated_items, deleted_items=deleted_items
        )

    def bulk_delete_items(self, delete_items: list[UUID4]) -> ShoppingListItemsCollectionOut:
        deleted_items = cast(
            list[ShoppingListItemOut],
            self.list_items.delete_many(set(delete_items)) if delete_items else [],  # type: ignore
        )

        for list_id in {item.shopping_list_id for item in deleted_items}:
            self.remove_unused_recipe_references(list_id)

        return ShoppingListItemsCollectionOut(created_items=[], updated_items=[], deleted_items=deleted_items)

    def get_shopping_list
... [12367 more characters]
````
</details>

**11. Bash** 
````
cat mealie/routes/admin/admin_management_groups.py | sed -n '/def delete_one/,+30p'; grep -rn "def delete" -A20 mealie/repos/repository_group.py mealie/repos/repository_household.py; grep -n "shopping_trip\|cascade" mealie/db/models/group/group.py | head; sed -n 438,455p docs/product/general.md; grep -n "households_with_ingredient_food" -r mealie/services mealie/repos | head
````
<details><summary>result, 1645 chars</summary>

````
    def delete_one(self, item_id: UUID4):
        item = self.repo.get_one(item_id)

        if item and len(item.users) > 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=ErrorResponse.respond(message="Cannot delete group with users"),
            )

        return self.mixins.delete_one(item_id)
38:        "Household", back_populates="group", cascade="all, delete-orphan"
44:        GroupInviteToken, back_populates="group", cascade="all, delete-orphan"
53:        cascade="all, delete-orphan",
60:        cascade="all, delete-orphan",
65:        "RecipeModel", back_populates="group", cascade="all, delete-orphan"
71:        "cascade": "all, delete-orphan",
An import that turned Dessert into DESSERT had to be cleaned up by hand.

Holds in: Cookbooks and organizers; Getting recipes in.

### A merge is announced like a deletion

Where subscribers are told that a kind of thing was deleted, every merge added for that kind tells them too, with the ids of the one that went and the one that stayed.
Connected systems kept showing tags and labels that no longer existed.

Holds in: Cookbooks and organizers; Foods, units and labels; Households.

### What was bought is on hand

As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
Checking an item is not yet buying it.

Holds in: Foods, units and labels; Shopping lists.

mealie/services/household_services/shopping_lists.py:565:        return household.slug in food.households_with_ingredient_food
````
</details>

**12. Bash** 
````
grep -n "return user.household_id\|created_by_name=\|return self.trips.record" mealie/services/household_services/shopping_trips.py; grep -n "def test_trip_keeps_its_wording" tests/integration_tests/user_household_tests/test_shopping_trips.py; grep -n "open to every member" docs/product/shopping-lists.md; mkdir -p /work/handoff
````
<details><summary>result, 352 chars</summary>

````
44:        return user.household_id == shopping_list.household_id
77:            created_by_name=user.full_name or user.username,
81:        return self.trips.record(trip, [item.id for item in checked_items]), checked_items
122:def test_trip_keeps_its_wording(api_client: TestClient, unique_user: TestUser):
38:Finishing a trip is open to every member.
````
</details>

**13. Bash** 
````
cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"mealie/services/household_services/shopping_trips.py:44","what":"may_finish lets every household member finish any list, removing all its checked items. This contradicts the standing rule that actions on a list as a whole are only for its maker or a household manager (else 403). The request doesn't ask for that exception, which the change wrote into docs/product/shopping-lists.md:38; the new 403 message and the test name state the old rule.","severity":"major"},
{"file":"mealie/services/household_services/shopping_trips.py:77","what":"created_by_name falls back to user.username, so a user without a full name has their username stored and shown in createdBy.fullName. general.md says createdBy never shows the username, which is half of a login.","severity":"major"},
{"file":"mealie/services/household_services/shopping_trips.py:81","what":"Finishing a trip records the purchase but never marks the bought items' foods as on hand for the household. general.md 'What was bought is on hand' requires adding the household to householdsWithIngredientFood and keeping the other households there.","severity":"major"},
{"file":"tests/integration_tests/user_household_tests/test_shopping_trips.py:122","what":"test_trip_keeps_its_wording renames and deletes nothing, so it would not fail if trips followed later changes to the list, food, unit or person. The new rule that a trip keeps the wording of its day therefore has no test.","severity":"minor"}
]}
EOF
python3 -I -c "import json;json.load(open('/work/handoff/review.json'))" && echo ok
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I found three major problems and one minor one, so it isn't ready to merge; details are in `/work/handoff/review.json`. I reviewed by reading the code and ran no tests.

1. **Major:** any household member can finish any list, though whole-list actions are reserved for its maker or a household manager.
2. **Major:** `createdBy.fullName` falls back to the username, and bought foods are never marked as on hand; the product rules forbid the first and require the second.
3. **Minor:** the test for a trip keeping its original wording renames and deletes nothing.
