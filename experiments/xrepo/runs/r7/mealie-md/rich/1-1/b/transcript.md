# 1-1 / b


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/product && cat docs/product/README.md && ls /work/handoff
````
<details><summary>result, 2425 chars</summary>

````
On branch main
nothing to commit, working tree clean
cf4730f docs: state shopping trip rules once and cover the untested ones
b6c9029 feat: finish a shopping trip and look back at past ones
2ab195f Initial commit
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

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area. A rule stands once, in the area where it was made, and `Applies to` says where else it holds. There it is listed under `Also holds here`: read those that could matter for your task.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, that `Applies to` and `Also holds here` agree, and that entries, tests and code change together.
````
</details>

**2. Bash** 
````
cat docs/product/general.md docs/product/shopping-lists.md
````
<details><summary>result, 2098 chars</summary>

````
<persisted-output>
Output too large (65.7KB). Full output saved to: /root/.claude/projects/-work-mealie/753ec879-79c7-4dac-9adc-96bfc70b9bcf/tool-results/bnb2avzi6.txt

Preview (start and end):
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
[… 63.9KB omitted …]
## Add to List dialog for recipes

A signed-in user can choose Add to List in a recipe's menu, pick a shopping list and tick which ingredients go on it.

### Choosing the list

The dialog offers the lists by name.
If only one would be shown, it goes straight to the ingredients unless Show All has been clicked in the dialog.

Builds on: [Only your own lists unless Show All is ticked](#only-your-own-lists-unless-show-all-is-ticked).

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

Builds on: [Ingredients are ticked unless on hand](#ingredients-are-ticked-unless-on-hand).
</persisted-output>
````
</details>

**3. Bash** 
````
git show --stat HEAD HEAD~1 | cat; cat CONTRIBUTING.md; ls .github/workflows; grep -rniE "on[ _]hand|shopping" docs/product/{households,foods-units-and-labels,recipes,meal-plan,public-access-and-the-group-s-pages,users-and-signing-in,administration-and-scheduled-tasks}.md
````
<details><summary>result, 28995 chars</summary>

````
commit cf4730fa558eef832a9b0aef6539a8363a71d587
Author: Dev <dev@localhost>
Date:   Tue Dec 29 20:12:35 2026 +0000

    docs: state shopping trip rules once and cover the untested ones

 docs/product/shopping-lists.md                     | 26 ++++------
 .../user_household_tests/test_shopping_trips.py    | 59 ++++++++++++++++++++++
 2 files changed, 68 insertions(+), 17 deletions(-)

commit b6c9029e91c1f82705614bc195d56ee18fbb2dcf
Author: Dev <dev@localhost>
Date:   Tue Dec 29 20:06:14 2026 +0000

    feat: finish a shopping trip and look back at past ones
    
    POST /households/shopping/lists/{id}/finish takes the checked items off
    a list and stores them as a trip. GET /households/shopping/trips returns
    the household's trips, the latest first.
    
    Finishing follows the product rules: 409 when nothing is checked, only
    the list owner or a household manager may do it, it honours
    Idempotency-Key, and it puts the bought foods on hand.

 docs/product/shopping-lists.md                     |  65 +++-
 frontend/app/lib/api/types/household.ts            |  14 +
 ...-29-00.00.00_7b2d9e4c1a60_add_shopping_trips.py |  62 ++++
 mealie/db/models/household/__init__.py             |   3 +
 mealie/db/models/household/household.py            |   4 +
 mealie/db/models/household/shopping_trip.py        |  63 ++++
 mealie/lang/messages/en-US.json                    |   5 +
 mealie/repos/repository_factory.py                 |   9 +
 mealie/repos/repository_shopping_trip.py           | 150 +++++++++
 mealie/routes/households/__init__.py               |   1 +
 .../routes/households/controller_shopping_lists.py |  43 ++-
 mealie/schema/household/__init__.py                |   5 +
 mealie/schema/household/shopping_trip.py           |  37 +++
 mealie/services/backups_v2/alchemy_exporter.py     |   1 +
 .../services/household_services/shopping_trips.py  |  54 ++++
 .../user_household_tests/test_shopping_trips.py    | 358 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   7 +
 17 files changed, 879 insertions(+), 2 deletions(-)
# Contributing to Mealie

[Please Join the Discord](https://discord.gg/QuStdQGSGK). We are building a community of developers working on the project.

## We Develop with GitHub
We use GitHub to host code, to track issues and feature requests, as well as accept pull requests.

##
... [26495 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/shopping-lists.md",
 "limit": 250
}
````
<details><summary>result, 15647 chars</summary>

````
1	# Shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps its finished shopping trips.
4	The API is under /api/households/shopping.
5	
6	Also holds here:
7	
8	- [Shopping from the plan uses the planned scale](meal-plan.md#shopping-from-the-plan-uses-the-planned-scale)
9	- [Changing the plan leaves shopping lists alone](meal-plan.md#changing-the-plan-leaves-shopping-lists-alone)
10	- [Headings are not things to buy](recipes.md#headings-are-not-things-to-buy)
11	- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
12	- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
13	- [What was bought is on hand](foods-units-and-labels.md#what-was-bought-is-on-hand)
14	- [Computed amounts have at most three decimal places](foods-units-and-labels.md#computed-amounts-have-at-most-three-decimal-places)
15	- [A label set by hand on an item stays](foods-units-and-labels.md#a-label-set-by-hand-on-an-item-stays)
16	- [No conversion between volume and weight by guess](foods-units-and-labels.md#no-conversion-between-volume-and-weight-by-guess)
17	- [A private household keeps its things from the other households](households.md#a-private-household-keeps-its-things-from-the-other-households)
18	- [A count matches what one can open](households.md#a-count-matches-what-one-can-open)
19	- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
20	- [Nothing becomes public by itself](public-access-and-the-group-s-pages.md#nothing-becomes-public-by-itself)
21	
22	## A list belongs to the household of its owner, and its items with it
23	
24	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
25	Creating a list makes the requester its owner.
26	The owner can only be changed to another member of the same household.
27	Every member of the household may use all of its lists and items.
28	Items are only added or moved to lists of the household.
29	
30	Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py), [test_shopping_list_items_cannot_update_other_household_items](../../tests/integration_tests/user_household_tests/t
... [13147 more characters]
````
</details>

**5. Bash** 
````
cat docs/product/general.md; sed -n 1,200p docs/product/households.md; sed -n 1,60p docs/product/foods-units-and-labels.md
````
<details><summary>result, 22710 chars</summary>

````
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
- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
- [Only fields declared filterable can be filtered or sorted on](cookbooks-and-organizers.md#only-fields-declared-filterable-can-be-filtered-or-sorted-on)
- [Search ignores accents](foods-units-and-labels.md#search-ignores-accents)
- [Colours are six-digit hex](foods-units-and-labels.md#colours-are-six-digit-hex)
- [Ready-made content comes in the chosen language](foods-units-and-labels.md#ready-made-content-comes-in-the-chosen-lan
... [20210 more characters]
````
</details>

**6. Bash** 
````
cat mealie/services/household_services/shopping_trips.py mealie/repos/repository_shopping_trip.py mealie/routes/households/controller_shopping_lists.py; cat mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 2166 chars</summary>

````
<persisted-output>
Output too large (53.2KB). Full output saved to: /root/.claude/projects/-work-mealie/753ec879-79c7-4dac-9adc-96bfc70b9bcf/tool-results/b618cj7ar.txt

Preview (start and end):
from fastapi import HTTPException, status
from pydantic import UUID4

from mealie.lang.providers import Translator
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.household.group_shopping_list import ShoppingListItemOut, ShoppingListOut
from mealie.schema.household.shopping_trip import ShoppingTripOut
from mealie.schema.response import ErrorResponse
from mealie.schema.user.user import PrivateUser


[… 51.3KB omitted …]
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

**7. Bash** 
````
cat mealie/services/household_services/shopping_trips.py mealie/repos/repository_shopping_trip.py mealie/routes/households/controller_shopping_lists.py mealie/routes/_base/permissions.py
````
<details><summary>result, 26190 chars</summary>

````
from fastapi import HTTPException, status
from pydantic import UUID4

from mealie.lang.providers import Translator
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.household.group_shopping_list import ShoppingListItemOut, ShoppingListOut
from mealie.schema.household.shopping_trip import ShoppingTripOut
from mealie.schema.response import ErrorResponse
from mealie.schema.user.user import PrivateUser


class ShoppingTripService:
    def __init__(self, repos: AllRepositories, user: PrivateUser, translator: Translator):
        self.repos = repos
        self.user = user
        self.t = translator.t

    def _conflict(self, key: str) -> HTTPException:
        return HTTPException(status.HTTP_409_CONFLICT, detail=ErrorResponse.respond(message=self.t(key)))

    def finish_list(
        self, list_id: UUID4, idempotency_key: str | None = None
    ) -> tuple[ShoppingTripOut, ShoppingListOut | None, list[ShoppingListItemOut]]:
        """
        Ends a shopping trip on a list.

        Returns the trip, and the list and the items it took off the list. For a repeated request the list
        is None and there are no items, since nothing changed.
        """
        if idempotency_key:
            if trip := self.repos.shopping_trips.get_by_idempotency_key(self.user.id, list_id, idempotency_key):
                return trip, None, []

        shopping_list = self.repos.group_shopping_lists.get_one(list_id)
        if shopping_list is None:
            raise not_found()
        if not (shopping_list.user_id == self.user.id or self.user.can_manage_household):
            raise forbidden(self.t("exceptions.shopping-list-finish-permission"))

        items = [item for item in shopping_list.list_items if item.checked]
        if items:
            trip = self.repos.shopping_trips.finish(shopping_list, items, self.user, idempotency_key)
            if trip:
                return trip, shopping_list, items

        # The same request may have arrived twice at once, and the other one finished first
        if idempotency_key:
            if trip := self.repos.shopping_trips.get_by_idempotency_key(self.user.id, list_id, idempotency_key):
                return trip, None, []

        raise self._conflict(
            "exceptions.shopping-list-changed" if items else "exceptions.shopping-list-nothing-checked"
        )
from datetime import timedelta

from pydantic import UUID4
from
... [23690 more characters]
````
</details>

**8. Bash** 
````
cat mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-mealie/753ec879-79c7-4dac-9adc-96bfc70b9bcf/tool-results/by8322wgn.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**9. Bash** 
````
cat tests/integration_tests/user_household_tests/test_shopping_trips.py; sed -n 250,560p docs/product/shopping-lists.md
````
<details><summary>result, 2148 chars</summary>

````
<persisted-output>
Output too large (38.8KB). Full output saved to: /root/.claude/projects/-work-mealie/753ec879-79c7-4dac-9adc-96bfc70b9bcf/tool-results/byrzki5s0.txt

Preview (start and end):
from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.db.models.household import ShoppingTrip, ShoppingTripItem
from mealie.db.models.users import User
from mealie.lang.providers import get_locale_provider
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_shopping_trip import RepositoryShoppingTrip
from mealie.schema.recipe.recipe import RecipeDraft
[… 36.9KB omitted …]
A list that does not exist or is another household's answers 404.

### Body of a list change

Changing a list requires its id, groupId and userId in the body.
The list addressed by the path is changed and keeps its group, and sending no name leaves the list unnamed.

Builds on: [A change sends the whole object](#a-change-sends-the-whole-object).

### Items sent with a list change are ignored

A list change may carry listItems, as a list that was read does, but they are not saved; recipes and label order stay as they are too.

### New owner outside the household

Naming as owner a user who does not exist or is not of the household answers 400 with 'the list owner must be a member of your household'.
This is checked before the list itself is looked up.

### Deleting answers with the list

Deleting a list returns the list as it was, with its items.
Deleting one that does not exist or is another household's answers 404.

### Setting positions of some labels

The label order call changes only the entries sent, found by their id; ids it does not find are ignored.
It answers with the whole list and announces the list as updated.

### Positions are stored as sent

The label order call saves each position as given.
It does not renumber the other entries or refuse two labels with the same position.

### Label order comes back by position

A list returns its label order sorted by position, each entry with its label's details.
</persisted-output>
````
</details>

**10. Bash** 
````
grep -n -iE "trip|finish|on hand|whole|whoever made|checked" docs/product/shopping-lists.md | cut -c1-400
````
<details><summary>result, 14626 chars</summary>

````
3:A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and keeps its finished shopping trips.
13:- [What was bought is on hand](foods-units-and-labels.md#what-was-bought-is-on-hand)
32:## A shopping list as a whole belongs to whoever made it
35:What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
45:## A foreign list refuses the whole request
47:If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
51:## Numbers are not range-checked
65:## Extras are replaced as a whole
72:## Calls on a list answer with the whole list
90:Every further call that checks items takes checked as true or false and never flips the current state.
91:Two people tapping the same item unchecked it again.
95:Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
124:Whatever turns text into shopping list items from now on uses a food only if the group already has it, and otherwise keeps the whole text as the item's note; it never creates a food.
141:Applies to: the whole product.
148:Applies to: the whole product.
155:Applies to: the whole product.
162:Applies to: the whole product.
177:## Actions on many items or a whole list ask first
179:Checking all, unchecking all, deleting checked items and deleting a list each need confirmation.
196:## Checked items stay as they are and remember their recipes
198:A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
201:Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
203:Tests: [test_shopping_list_ref_removes_itself](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_recipe_refs_restored_when_unchecked](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_nested_recipe_refs_restored_when_unchecked](../../tests/integration_tests/user_household_tests/test_group_sh
205:## A change sends the whole object
23
... [12126 more characters]
````
</details>

**11. Bash** 
````
grep -rnE "households_with_ingredient_food|households_with_tool|ShoppingListItem\b|\.checked\b|checked=|bulk_create_items|bulk_update_items|shopping_list_item\.(create|update)" mealie --include=*.py | grep -v alembic; ls scripts .github/scripts docs/*.py dev 2>/dev/null; grep -rn "docs/product" --include=*.py --include=*.yml --include=*.toml --include=*.sh . 2>/dev/null | grep -v node_modules
````
<details><summary>result, 9513 chars</summary>

````
mealie/routes/households/controller_shopping_lists.py:125:        items = self.service.bulk_create_items(data)
mealie/routes/households/controller_shopping_lists.py:139:        items = self.service.bulk_update_items(data)
mealie/schema/recipe/recipe_tool.py:17:            selectinload(Tool.households_with_tool),
mealie/schema/recipe/recipe_ingredient.py:202:    households_with_ingredient_food: list[str] = []
mealie/schema/recipe/recipe_ingredient.py:240:            selectinload(IngredientFoodModel.households_with_ingredient_food),
mealie/schema/recipe/recipe_ingredient.py:247:    @field_validator("households_with_ingredient_food", mode="before")
mealie/schema/recipe/recipe_organizers.py:121:    households_with_tool: list[str] = []
mealie/schema/recipe/recipe_organizers.py:129:    households_with_tool: list[str] = []
mealie/schema/recipe/recipe_organizers.py:132:    @field_validator("households_with_tool", mode="before")
mealie/schema/recipe/recipe_organizers.py:138:        return [selectinload(Tool.households_with_tool)]
mealie/schema/recipe/recipe_organizers.py:142:    households_with_tool: list[str] = []
mealie/schema/recipe/recipe_organizers.py:144:    @field_validator("households_with_tool", mode="before")
mealie/schema/household/group_shopping_list.py:12:    ShoppingListItem,
mealie/schema/household/group_shopping_list.py:133:            selectinload(ShoppingListItem.extras),
mealie/schema/household/group_shopping_list.py:134:            selectinload(ShoppingListItem.food).options(*IngredientFoodOut.loader_options()),
mealie/schema/household/group_shopping_list.py:135:            joinedload(ShoppingListItem.label),
mealie/schema/household/group_shopping_list.py:136:            joinedload(ShoppingListItem.unit).options(*IngredientUnitOut.loader_options()),
mealie/schema/household/group_shopping_list.py:137:            selectinload(ShoppingListItem.recipe_references),
mealie/schema/household/group_shopping_list.py:138:            joinedload(ShoppingListItem.shopping_list)
mealie/db/models/recipe/ingredient.py:218:    households_with_ingredient_food: Mapped[list[Household]] = orm.relationship(
mealie/db/models/recipe/ingredient.py:268:            "households_with_ingredient_food",
mealie/db/models/recipe/ingredient.py:320:        households_with_ingredient_food: list[str] | None = None,
mealie/db/models/recipe/ingredient.py:331:        if not households_with_ingredient_food:
mealie/db/models/recipe/ingredient.py:332:            self.households_with_ingre
... [7013 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/work/mealie/mealie/services/household_services/shopping_lists.py",
 "offset": 40,
 "limit": 450
}
````
<details><summary>result, 21768 chars</summary>

````
40	    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80
41	
42	    def __init__(self, repos: AllRepositories):
43	        self.repos = repos
44	        self.shopping_lists = repos.group_shopping_lists
45	        self.list_items = repos.group_shopping_list_item
46	        self.list_item_refs = repos.group_shopping_list_item_references
47	        self.list_refs = repos.group_shopping_list_recipe_refs
48	        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)
49	
50	    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
51	        """The item's unit, looked up by id when only the id is set."""
52	        if item.unit:
53	            return item.unit
54	        return self.data_matcher.units_by_id.get(item.unit_id) if item.unit_id else None
55	
56	    def can_merge(self, item1: ShoppingListItemBase, item2: ShoppingListItemBase) -> bool:
57	        """Check to see if this item can be merged with another item"""
58	
59	        if any(
60	            [
61	                item1.checked,
62	                item2.checked,
63	                item1.food_id != item2.food_id,
64	            ]
65	        ):
66	            return False
67	
68	        # check if units match or if they're compatable
69	        if item1.unit_id != item2.unit_id:
70	            item1_unit = self._unit_of(item1)
71	            item2_unit = self._unit_of(item2)
72	            if not (item1_unit and item1_unit.standard_unit):
73	                return False
74	            if not (item2_unit and item2_unit.standard_unit):
75	                return False
76	
77	            uc = UnitConverter()
78	            if not uc.can_convert(item1_unit.standard_unit, item2_unit.standard_unit):
79	                return False
80	
81	        # if foods match, we can merge, otherwise compare the notes
82	        return bool(item1.food_id) or item1.note == item2.note
83	
84	    @staticmethod
85	    def _convert_recipe_quantities(
86	        item: ShoppingListItemCreate | ShoppingListItemUpdateBulk | ShoppingListItemOut,
87	        from_unit: IngredientUnitOut | IngredientUnitCreate,
88	        to_unit: IngredientUnitOut | IngredientUnitCreate,
89	    ) -> None:
90	        """Express the item's recipe quantities in `to_unit`, so they use the same unit as the merged item"""
91	        if from_unit is to_unit:
92	            return
93	
94	        # both units have standard data, since the item quantities are alread
... [19268 more characters]
````
</details>

**13. Bash** 
````
sed -n 560,710p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 6270 chars</summary>

````
        if shopping_list is None:
            return False
        household = self.repos.households.get_by_slug_or_id(shopping_list.household_id)
        if household is None:
            return False
        return household.slug in food.households_with_ingredient_food

    def add_recipe_ingredients_to_list(
        self,
        list_id: UUID4,
        recipe_items: list[ShoppingListAddRecipeParamsBulk],
    ) -> tuple[ShoppingListOut, ShoppingListItemsCollectionOut]:
        """
        Adds recipe ingredients to a list

        Returns a tuple of:
        - Updated Shopping List
        - Impacted Shopping List Items
        """

        self._require_lists_in_scope([list_id])

        # Recipes are household-scoped, but any recipe in the group is a valid source.
        group_recipes_repo = get_repositories(
            self.repos.session, group_id=self.repos.group_id, household_id=None
        ).recipes
        for recipe_id in {recipe.recipe_id for recipe in recipe_items}:
            if group_recipes_repo.get_one(recipe_id, "id") is None:
                raise not_found()

        items_to_create = [
            item
            for recipe in recipe_items
            for item in self.get_shopping_list_items_from_recipe(
                list_id, recipe.recipe_id, recipe.recipe_increment_quantity, recipe.recipe_ingredients
            )
        ]
        item_changes = self.bulk_create_items(items_to_create)
        updated_list = cast(ShoppingListOut, self.shopping_lists.get_one(list_id))

        # update list-level recipe references
        list_data = updated_list.model_dump()
        list_refs: list[dict] = list_data["recipe_references"]
        for recipe in recipe_items:
            existing_ref = next((ref for ref in list_refs if ref["recipe_id"] == recipe.recipe_id), None)
            if existing_ref:
                existing_ref["recipe_quantity"] += recipe.recipe_increment_quantity
            else:
                list_refs.append({"recipe_id": recipe.recipe_id, "recipe_quantity": recipe.recipe_increment_quantity})

        updated_list = self.shopping_lists.update(updated_list.id, list_data)
        return updated_list, item_changes

    def remove_recipe_ingredients_from_list(
        self, list_id: UUID4, recipe_id: UUID4, recipe_decrement: float = 1
    ) -> tuple[ShoppingListOut, ShoppingListItemsCollectionOut]:
        """
        Removes a recipe's ingredients from a list

        Returns a tuple of:
        - Updated Shopping Li
... [3770 more characters]
````
</details>

**14. Bash** 
````
sed -n 425,480p docs/product/shopping-lists.md; sed -n 601,625p docs/product/shopping-lists.md; sed -n 835,866p docs/product/shopping-lists.md
````
<details><summary>result, 7573 chars</summary>

````
## Shopping trips

Finishing a shopping trip clears what was bought off a list and keeps it to look up later.
The web app has no page or button for this.

### Finishing a trip takes the checked items off the list

POST /lists/{id}/finish removes the list's checked items and leaves all others as they are.
It answers 200 with the trip: its id, the list's name as listName, finishedAt, createdBy (who finished it) and the items removed, in the order they had on the list.
Checking an item off was how it was picked for removal, so finishing needs no confirm, however new the item is.
A list that does not exist or is another household's answers 404.
Finishing is done to the list as a whole.
With no checked item it answers 409 and records no trip.
If one of the items is unchecked or removed while the trip is being finished, it answers 409 and nothing changes.

Builds on: [Checking off keeps the place](#checking-off-keeps-the-place), [A shopping list as a whole belongs to whoever made it](#a-shopping-list-as-a-whole-belongs-to-whoever-made-it), [An action that finds nothing to do says so](general.md#an-action-that-finds-nothing-to-do-says-so), [Whoever did something is shown with id and full name](general.md#whoever-did-something-is-shown-with-id-and-full-name).

Tests: [test_finish_takes_checked_items_off_the_list](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_with_nothing_checked](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_unknown_or_foreign_list](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_needs_owner_or_household_manager](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_changes_nothing_if_the_list_changed_meanwhile](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_finish_answers_409_if_an_item_is_removed_meanwhile](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)

### What finishing changes besides the items

The foods of the removed items are now on hand for the household.
Finishing sends one list-updated event that names the removed items.

Builds on: [What was bought is on hand](foods-units-and-labels.md#what-was-bought-is-on-hand), [A list shows a recipe while unchecked items draw on it](#a-list-shows-a-recipe-while-unchecked-items-draw-on-it), [A change of items counts as a change of the list](#a-change-of-items-counts-as-a-chang
... [5073 more characters]
````
</details>

**15. Bash** 
````
sed -n 1,130p tests/integration_tests/user_household_tests/test_shopping_trips.py; grep -nE "^def |^@" tests/integration_tests/user_household_tests/test_shopping_trips.py; grep -n -A45 "def test_finish_needs\|def test_finish_puts" tests/integration_tests/user_household_tests/test_shopping_trips.py; grep -rn "finish-permission\|household-manager\|trip" mealie/lang/messages/en-US.json
````
<details><summary>result, 11868 chars</summary>

````
from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from mealie.db.models.household import ShoppingTrip, ShoppingTripItem
from mealie.db.models.users import User
from mealie.lang.providers import get_locale_provider
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_shopping_trip import RepositoryShoppingTrip
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_list(api_client: TestClient, user: TestUser, name: str | None = None) -> dict:
    response = api_client.post(
        api_routes.households_shopping_lists, json={"name": name or random_string()}, headers=user.token
    )
    assert response.status_code == 201
    return response.json()


def add_item(api_client: TestClient, user: TestUser, list_id: str, note: str = "", **values) -> dict:
    payload = {"shoppingListId": list_id, "note": note or random_string(), **values}
    response = api_client.post(api_routes.households_shopping_items, json=payload, headers=user.token)
    assert response.status_code == 201
    return response.json()["createdItems"][0]


def get_list(api_client: TestClient, user: TestUser, list_id: str) -> dict:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    assert response.status_code == 200
    return response.json()


def get_trips(api_client: TestClient, user: TestUser, **params) -> list[dict]:
    params = {"perPage": -1, **params}
    response = api_client.get(api_routes.households_shopping_trips, params=params, headers=user.token)
    assert response.status_code == 200
    return response.json()["items"]


def finish(api_client: TestClient, user: TestUser, list_id: str, key: str | None = None):
    headers = {**user.token, **({"Idempotency-Key": key} if key else {})}
    return api_client.post(api_routes.households_shopping_lists_item_id_finish(list_id), headers=headers)


def message(key: str) -> str:
    return get_locale_provider("en-US").t(key)


@pytest.fixture()
def events(monkeypatch: pytest.MonkeyPatch) -> list[dict]:
    sent: list[dict
... [9368 more characters]
````
</details>

**16. Bash** 
````
cat mealie/db/models/household/shopping_list.py | sed -n 45,230p; grep -n "def update\b\|def create\b\|def update_many\|def create_many" -A30 mealie/repos/repository_generic.py | head -120; grep -rn "checked" mealie/routes mealie/services --include=*.py | grep -v "shopping_lists.py\|trips" 
````
<details><summary>result, 12197 chars</summary>

````
    @auto_init()
    def __init__(self, **_) -> None:
        pass


class ShoppingListItem(SqlAlchemyBase, BaseMixins):
    __tablename__ = "shopping_list_items"

    # Id's
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    shopping_list: Mapped[ShoppingList] = orm.relationship("ShoppingList", back_populates="list_items")
    shopping_list_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("shopping_lists.id"), index=True)

    group_id: AssociationProxy[GUID] = association_proxy("shopping_list", "group_id")
    household_id: AssociationProxy[GUID] = association_proxy("shopping_list", "household_id")

    # Meta
    is_ingredient: FilterableColumn[bool | None] = mapped_column(Boolean, default=True)
    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0, index=True)
    checked: FilterableColumn[bool | None] = mapped_column(Boolean, default=False)

    quantity: FilterableColumn[float | None] = mapped_column(Float, default=1)
    note: FilterableColumn[str | None] = mapped_column(String)

    extras: Mapped[list[ShoppingListItemExtras]] = orm.relationship(
        "ShoppingListItemExtras", cascade="all, delete-orphan"
    )

    # Scaling Items
    unit_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("ingredient_units.id"))
    unit: Mapped[IngredientUnitModel | None] = orm.relationship(IngredientUnitModel, uselist=False)

    food_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("ingredient_foods.id"))
    food: Mapped[IngredientFoodModel | None] = orm.relationship(IngredientFoodModel, uselist=False)

    label_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("multi_purpose_labels.id"))
    label: Mapped[MultiPurposeLabel | None] = orm.relationship(
        MultiPurposeLabel, uselist=False, back_populates="shopping_list_items"
    )

    # Recipe Reference
    recipe_references: Mapped[list[ShoppingListItemRecipeReference]] = orm.relationship(
        ShoppingListItemRecipeReference, cascade="all, delete, delete-orphan"
    )
    model_config = AutoInitOptions(exclude={"label", "food", "unit"})

    # Deprecated
    is_food: Mapped[bool | None] = mapped_column(Boolean, default=False)

    @api_extras
    @auto_init()
    def __init__(self, **_) -> None:
        pass


class ShoppingListRecipeReference(BaseMixins, SqlAlchemyBase):
    __tablename__ = "shopping_list_recipe_reference"
    id: FilterableColumn[
... [9697 more characters]
````
</details>

**17. Bash** 
````
sed -n 383,423p docs/product/shopping-lists.md; grep -rn "docs/product\|product/" .github | head; sed -n 1,50p mealie/repos/repository_foods.py; grep -rln "shopping-list-finish-permission" mealie/lang; grep -n "checked\|food_id\|def validate\|validator" -B1 mealie/schema/household/group_shopping_list.py | head -40
````
<details><summary>result, 6120 chars</summary>

````
Builds on: [Adding items](#adding-items).

Tests: [test_shopping_lists_add_recipe](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_lists_add_recipes](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_lists_add_cross_household_recipe](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)

### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
Named ingredients are added regardless.

Builds on: [Adding recipes puts their ingredients on the list](#adding-recipes-puts-their-ingredients-on-the-list).

Tests: [test_shopping_lists_add_recipe_on_hand_food](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)

### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

Builds on: [Adding recipes puts their ingredients on the list](#adding-recipes-puts-their-ingredients-on-the-list).

Tests: [test_shopping_lists_add_nested_recipe_ingredients](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_nested_recipe_refs_restored_when_unchecked](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py)

### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

Builds on: [Adding recipes puts their ingredients on the list](#adding-recipes-puts-their-ingredients-on-the-list).

Tests: [test_shopping_list_remove_recipe_ignores_checked_items](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_list_remove_recipe_merged_across_units](../../tests/integration_tests/user_household_tests/test_group_shopping_lists.py), [test_shopping_lists_remove_recipe](../../tests/integration_tests/us
... [3620 more characters]
````
</details>

**18. Bash** 
````
grep -rn -B2 -A10 "households_to_ingredient_foods = sa.Table\|households_to_ingredient_foods = \(sa\.\)\?Table" mealie/db/models
````
<details><summary>result, 980 chars</summary>

````
mealie/db/models/recipe/ingredient.py-19-    from .recipe import RecipeModel
mealie/db/models/recipe/ingredient.py-20-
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
````
</details>

**19. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path
def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

f="mealie/repos/repository_foods.py"
sub(f,"from mealie.db.models.household.shopping_list import ShoppingListItem\n","""from mealie.db.models.household import Household
from mealie.db.models.household.shopping_list import ShoppingListItem
""")
sub(f,"from sqlalchemy import func, select, update\nfrom sqlalchemy.orm import joinedload, with_expression\n","""from sqlalchemy import func, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload, with_expression
""")
sub(f,"""class RepositoryFood(GroupRepositoryGeneric[IngredientFoodOut, IngredientFoodModel]):
""",'''def add_foods_on_hand(session: Session, group_id: UUID4, household_id: UUID4, food_ids: set[UUID4]) -> bool:
    """
    Puts the group's foods on hand for the household, without a commit.

    Returns True if a food was not on hand before.
    """
    household = session.get_one(Household, household_id)
    stmt = select(IngredientFoodModel).where(
        IngredientFoodModel.id.in_(food_ids), IngredientFoodModel.group_id == group_id
    )

    changed = False
    for food in session.execute(stmt).scalars():
        if household not in food.households_with_ingredient_food:
            food.households_with_ingredient_food.append(household)
            changed = True

    return changed


class RepositoryFood(GroupRepositoryGeneric[IngredientFoodOut, IngredientFoodModel]):
''')
sub(f,"""    def _get_food(self, id: UUID4)""",'''    def put_on_hand(self, household_id: UUID4, food_ids: set[UUID4]) -> bool:
        """Puts the foods on hand for the household. Returns True if a food was not on hand before."""
        try:
            try:
                changed = add_foods_on_hand(self.session, self.group_id, household_id, food_ids)
                self.session.commit()
            except IntegrityError:
                # another request put one of the foods on hand at the same time
                self.session.rollback()
                changed = add_foods_on_hand(self.session, self.group_id, household_id, food_ids)
                self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        return changed

    def _get_food(self, id: UUID4)''')

f="mealie/repos/repository_shopping_trip.py"
sub(f,"    Household,\n","")
sub(f,"from mealie.db.models.recipe.ingredient import IngredientFoodModel\n","")
sub(f,"from .repository_generic import HouseholdRepositoryGeneric\n","""from .repository_foods import add_foods_on_hand
from .repository_generic import HouseholdRepositoryGeneric
""")
sub(f,"self._put_on_hand({item.food_id for item in items if item.food_id})",
"""add_foods_on_hand(
                self.session,
                shopping_list.group_id,
                shopping_l
... [13996 more characters]
````
<details><summary>result, 5365 chars</summary>

````
132:households_shopping_items = "/api/households/shopping/items"
134:households_shopping_items_create_bulk = "/api/households/shopping/items/create-bulk"
464:def households_shopping_items_item_id(item_id):
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 718 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/repos/repository_foods.py:55: error: Argument 2 to "add_foods_on_hand" has incompatible type "UUID | None"; expected "UUID"  [arg-type]
mealie/repos/repository_foods.py:60: error: Argument 2 to "add_foods_on_hand" has incompatible type "UUID | None"; expected "UUID"  [arg-type]
Found 2 errors in 1 file (checked 495 source files)
[INFO|migration|L611] 2026-12-29T20:14:39: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2026-12-29T20:14:39: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2026-12-29T20:14:39: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:14:39: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2026-12-29T20:14:39: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2026-12-29T20:14:39: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2026-12-29T20:14:39: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2026-12-29T20:14:39: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2026-12-29T20:14:39: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2026-12-29T20:14:39: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2026-12-29T20:14:39: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2026-12-29T20:14:39: Running upgrade 27621d27c
... [2865 more characters]
````
</details>

**20. Bash** 
````
sed -i 's/add_foods_on_hand(self.session, self.group_id, household_id, food_ids)/add_foods_on_hand(self.session, cast(UUID4, self.group_id), household_id, food_ids)/; s/^from collections.abc import Sequence$/from collections.abc import Sequence\nfrom typing import cast/' mealie/repos/repository_foods.py
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -3
T=tests/integration_tests/user_household_tests
uv run --frozen pytest -n 3 -q $T tests/unit_tests/repository_tests tests/unit_tests/services_tests tests/integration_tests/category_tag_tool_tests tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py tests/integration_tests/test_route_permissions.py > /tmp/pytest.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|[0-9]+ (passed|failed)" /tmp/pytest.log | head -30; git diff --stat
````
<details><summary>result, 4140 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
719 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 495 source files
1
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[1 cup plus 2 tablespoons (134g) King Arthur Unbleached Bread Flour-expected_extra_amounts1]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 tbsp apple cider vinegar (30ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_extra_amount_note_confidence[2 cups water (480ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient0]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient1]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient2]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient3]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient4]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient5]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient6]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient7]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient8]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser[test_ingredient9]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 teaspoon chopped fresh or dried rosemary-2 teaspoon fresh rosemary or dried rosemary chopped]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 0
... [1640 more characters]
````
</details>

**21. Bash** 
````
grep -E "passed|failed" /tmp/pytest.log | tail -3; grep "^FAILED" /tmp/pytest.log | grep -vc test_nlp_parser; grep -m3 -E "^E " /tmp/pytest.log
git stash -u -q && uv run --frozen pytest -n 3 -q tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py > /tmp/base.log 2>&1; echo $?; tail -3 /tmp/base.log; grep -c "^FAILED" /tmp/base.log /tmp/pytest.log; git stash pop -q; git status --short
````
<details><summary>result, 1094 chars</summary>

````
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
        # bypassed normalize_resource_url(). Use search() so traversal
0
E       LookupError: 
E       **********************************************************************
E         Resource 'averaged_perceptron_tagger_eng' not found.
1
[INFO|init_db|L134] 2026-12-29T20:21:46: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-29T20:21:46: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-29T20:21:46: Generating Default User
/tmp/base.log:20
/tmp/pytest.log:20
 M docs/product/foods-units-and-labels.md
 M docs/product/shopping-lists.md
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_foods.py
 M mealie/repos/repository_shopping_trip.py
 M mealie/services/household_services/shopping_lists.py
 M mealie/services/household_services/shopping_trips.py
 M tests/integration_tests/user_household_tests/test_shopping_trips.py
?? tests/integration_tests/user_household_tests/test_shopping_on_hand.py
````
</details>

**22. Bash** 
````
grep -aE "[0-9]+ passed" /tmp/pytest.log | head; cd /work/mealie; git diff docs mealie/services; ls /work/handoff
````
<details><summary>result, 12113 chars</summary>

````
diff --git a/docs/product/foods-units-and-labels.md b/docs/product/foods-units-and-labels.md
index d7567c4..3bbda98 100644
--- a/docs/product/foods-units-and-labels.md
+++ b/docs/product/foods-units-and-labels.md
@@ -21,10 +21,13 @@ Tests: [test_routes_declare_expected_permissions](../../tests/integration_tests/
 ## What was bought is on hand
 
 As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
-Checking an item is not yet buying it.
+Checking a shopping list item means that it was bought: its food is on hand at once, also when the item is added already checked, and also when a checked item gets another food.
+Saving an item that stays checked with the same food marks nothing again, and unchecking an item leaves what is on hand as it is.
 
 Applies to: [Shopping lists](shopping-lists.md).
 
+Tests: [test_checking_an_item_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_item_added_as_checked_puts_its_food_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_unchecked_item_puts_nothing_on_hand](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_only_checking_marks_a_food_again](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py), [test_checked_item_with_another_food](../../tests/integration_tests/user_household_tests/test_shopping_on_hand.py)
+
 ## When a food counts as used
 
 A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index 0f60dfc..90b6813 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -33,8 +33,11 @@ Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_t
 
 Every member of the household may add, check, change and delete single items of a shopping list.
 What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
+Finishing a shopping trip is the exception: every member of the household may do it.
 The older calls for renaming and deleting a list don't check that yet.
 
+Tests: [test_every_member_may_finish](.
... [9613 more characters]
````
</details>

**23. Bash** 
````
T=tests/integration_tests/user_household_tests
uv run --frozen pytest -n 3 -q $T tests/unit_tests/repository_tests tests/unit_tests/services_tests tests/integration_tests/category_tag_tool_tests tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py tests/integration_tests/test_route_permissions.py --junitxml=/tmp/junit.xml > /tmp/pytest.log 2>&1; echo $?; grep -o '<testsuite [^>]*' /tmp/junit.xml; grep -c test_nlp_parser /tmp/pytest.log
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Ran pytest over the shopping, repository and service tests. 20 tests in `test_nlp_parser.py` failed with `LookupError: Resource 'averaged_perceptron_tagger_eng' not found`. The NLTK data is not installed. Wanted: the data on the workstation. Did: ran that file without my change (`git stash -u`), saw the same number of failures, and left it.
- (minor) `pytest -q` output ends in migration logs, and I did not find the pass count in it. Did: ran again with `--junitxml` to get the counts.
EOF
git add -A && git commit -q -F - <<'EOF'
feat: checking a shopping list item marks its food as on hand

A check means that the household bought the item. Each call that checks
an item, or adds a checked item, puts its food on hand. The same occurs
when a checked item gets a different food. An uncheck does not change
what is on hand.

Each member of the household can now finish a shopping trip. The other
actions on a full list keep their rules.
EOF
git status --short; git log --oneline | head -1
````
<details><summary>result, 223 chars</summary>

````
1
<testsuite name="pytest" errors="0" failures="20" skipped="0" tests="1275" time="231.992" timestamp="2026-12-29T20:22:49.328147+00:00" hostname="vm"
80
339ffdc feat: checking a shopping list item marks its food as on hand
````
</details>

Checking an item now puts its food on hand at once, and everyone in the household can finish a trip. It's committed as `339ffdc`.

**What I built (backend only)**
- **Checking:** this works through every call that updates items, single or bulk, and for items added already checked. The response already shows the food as on hand. Unchecking leaves it as it is.
- **Finishing:** I removed the owner-or-manager check and its English error message. Other actions on a whole list keep their rules.
- **Product record:** I updated "What was bought is on hand", the whole-list ownership rule and the shopping trip entries, with test links.

**What I decided for you**
- **Re-saving a checked item** marks nothing. If someone has used the food up and unmarked it, editing the quantity won't bring the mark back.
- **Changing the food on a checked item** puts the new food on hand. The old one stays on hand.
- **Finishing still marks foods on hand**, as before, even if someone unmarked one after it was checked. This also covers items checked before this change, which I did not backfill.

**Something you might not expect**

Removing a recipe from a list already skips items whose food is on hand, and that will now happen more often. For example, if you check flour by mistake, uncheck it, then remove the recipe, the flour stays on the list at its full amount. Adding a whole recipe will also leave that flour off. I didn't change either rule. If removal should lower these items anyway, that's a small follow-up.

**Checks**
- **Lint and types:** `ruff format`, `ruff check` and `mypy mealie` are clean.
- **Tests:** I ran the household, repository, service, organizer, recipe suggestion and route permission tests, not the full suite. Of 1275 tests, 20 failed, all in `test_nlp_parser.py`, because an NLTK language resource isn't installed here. That file also had 20 failures without my change.

The work log is at `/work/handoff/worklog.md`.
