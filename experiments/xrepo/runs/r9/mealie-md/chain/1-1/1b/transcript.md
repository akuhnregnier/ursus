# 1-1 / 1b


**1. Bash** 
````
cat docs/spec/README.md && ls docs/spec docs/spec/* && git log --oneline | head -5 && git status
````
<details><summary>result, 6209 chars</summary>

````
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [3709 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/spec && ls -R product; cat product/general.md product/cooking/general*.md product/accounts/general*.md; cat technical/code.md technical/database.md technical/queries.md technical/stored-data.md technical/translations.md
````
<details><summary>result, 2207 chars</summary>

````
<persisted-output>
Output too large (33.2KB). Full output saved to: /root/.claude/projects/-work-mealie/658cac63-f87d-42c3-b3c1-b8777ca01d31/tool-results/b89b900a2.txt

Preview (start and end):
product:
accounts
cooking
general.md

product/accounts:
administration
general.md
users

product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

[… 31.3KB omitted …]
Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.

### A shopping trip is a copy

A trip stores the list's name, the item texts and the full name of who finished as text, without reference to the list, the items or the user.

Why: All of them can be renamed or deleted, and the trip has to read as on its day.

### An Idempotency-Key is remembered with what it did

The Idempotency-Key of a shopping trip finish or a cookbook copy is stored, hashed, in the database, in the same transaction as what the request made.
For a copy, the answer is stored with it.

Why: A repetition has to be recognised after a restart and while the first request still runs, and a copy can be changed or deleted before it is repeated.
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.
</persisted-output>
````
</details>

**3. Bash** 
````
ls -R product/cooking technical; cat product/general.md product/cooking/general*.md
````
<details><summary>result, 29790 chars</summary>

````
product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
trips.md
web-app-pages.md

technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leav
... [27290 more characters]
````
</details>

**4. Bash** 
````
cat product/cooking/shopping-lists/* product/cooking/households/general*.md
````
<details><summary>result, 2070 chars</summary>

````
<persisted-output>
Output too large (36.8KB). Full output saved to: /root/.claude/projects/-work-mealie/658cac63-f87d-42c3-b3c1-b8777ca01d31/tool-results/bw0bu12j3.txt

Preview (start and end):
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## Goals

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

## Rules

### A list belongs to the household of its owner, and its items with it

[… 35KB omitted …]
#### One rejected item does not block the others

If the server refuses a batch of several items with a 4xx answer other than 401, 408 or 429, they are sent one at a time so that the acceptable ones are saved.
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Goals

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

## Rules

### Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

### The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.

### Household data is forgotten on sign-out

The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.

### Household: a part of a group with its own members and preferences

A household belongs to one group and has a name, preferences and members; every user belongs to one household.
A household that still has users cannot be deleted.
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/spec/product/cooking/shopping-lists/general.md"
}
````
<details><summary>result, 3015 chars</summary>

````
1	# Rules for all of shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
4	The API is under /api/households/shopping.
5	
6	## Goals
7	
8	As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.
9	
10	## Rules
11	
12	### A list belongs to the household of its owner, and its items with it
13	
14	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
15	Creating a list makes the requester its owner.
16	The owner can only be changed to another member of the same household.
17	Every member of the household may use all of its lists and items.
18	Items are only added or moved to lists of the household.
19	
20	### A shopping list as a whole belongs to whoever made it
21	
22	Every member of the household may add, check, change and delete single items of a shopping list.
23	What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
24	The older calls for renaming and deleting a list don't check that yet.
25	
26	### Numbers are not range-checked
27	
28	Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
29	A negative value is not refused; what it does depends on the call.
30	
31	### Calls on a list answer with the whole list
32	
33	Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.
34	
35	### Checked items stay as they are and remember their recipes
36	
37	A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
38	Unchecking it counts it again.
39	
40	Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
41	
42	### Shopping list: a household's named list of items
43	
44	A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.
45	
46	### Shopping list item: one thing to buy
47	
48	An item is on one list.
49	It has a quantity, option
... [515 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/spec/product/cooking/shopping-lists/trips.md"
}
````
<details><summary>result, 1182 chars</summary>

````
1	# Shopping trips
2	
3	## Goals
4	
5	As a shopper I want to look up what my household bought, after the checked items are gone from the list.
6	
7	## Rules
8	
9	### Finishing a trip takes the checked items off the list
10	
11	POST /lists/{id}/finish removes all checked items of the list and keeps them as one trip of the household.
12	The other items stay as they are.
13	It answers 200 with the trip, and 404 for a list that does not exist or is another household's.
14	
15	### A trip says what was bought, when and by whom
16	
17	A trip has an id, listName, finishedAt, createdBy (who finished it) and items.
18	items holds one entry per item with its text as it was shown on the list, in the list's order.
19	
20	### A trip keeps the wording of its day
21	
22	Renaming or deleting the list, a food, a unit or the person who finished changes nothing in a trip.
23	A trip stays with its household, also when that person moves to another one, and is deleted only with the household.
24	
25	### Past trips are listed latest first
26	
27	GET /trips returns the household's trips in items, the latest first.
28	It is paged, filtered and ordered like the reads of lists and items.
29	
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/spec/product/cooking/shopping-lists/lists-and-items.md"
}
````
<details><summary>result, 15752 chars</summary>

````
1	# Lists and items
2	
3	## Rules
4	
5	### Unknown item ids are skipped
6	
7	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
8	Only reading a single item answers 404.
9	
10	### A foreign list refuses the whole request
11	
12	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
13	
14	### Paged reads of lists and items
15	
16	Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
17	They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
18	
19	### Extras are replaced as a whole
20	
21	The extras of lists and items are free key-value pairs.
22	A change stores exactly the pairs sent, and a change without extras removes all of them.
23	
24	### New items go to the end of the list
25	
26	Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
27	People lost new entries in the middle of a list they had sorted.
28	
29	### One call takes at most 100 items
30	
31	Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
32	A very large paste once left the app hanging in the shop.
33	
34	### Checking says the state it wants
35	
36	Every further call that checks items takes checked as true or false and never flips the current state.
37	Two people tapping the same item unchecked it again.
38	
39	### A moved item arrives as it was
40	
41	Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
42	People had to retype details that got lost on the way.
43	
44	### A household has at most 50 shopping lists
45	
46	Whatever is added from now on that would give a household its 51st shopping list answers 409 with a sentence for people in detail.message; the older call for creating a list doesn't check it yet.
47	Forgotten lists made the right one hard to find.
48	
49	### A label order is sent complete
50	
51	Every further way of setting a list's label order takes the ids of all l
... [13252 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie && grep -rniE "on.?hand|householdsWithIngredientFood|households_with_ingredient_food|households_with_tool|finish|trip" mealie --include=*.py | grep -v "alembic/versions" | head -80; grep -rniE "on hand|finish|trip" docs/spec --include=*.md | grep -v "shopping-lists/trips.md" | cut -c1-220
````
<details><summary>result, 16250 chars</summary>

````
mealie/routes/recipe/recipe_crud_routes.py:377:            return self._finish_recipe_from_web(req, recipe, extras)
mealie/routes/recipe/recipe_crud_routes.py:406:    def _finish_recipe_from_web(
mealie/routes/recipe/recipe_crud_routes.py:895:        normalized = extension.strip().lower().lstrip(".")
mealie/routes/recipe/recipe_crud_routes.py:897:            supported = ", ".join(sorted(ext.lstrip(".") for ext in img.IMAGE_EXTENSIONS))
mealie/routes/households/controller_shopping_lists.py:28:from mealie.schema.household.group_shopping_trip import ShoppingTripOut, ShoppingTripPagination
mealie/routes/households/controller_shopping_lists.py:267:    @router.post("/{item_id}/finish", response_model=ShoppingTripOut)
mealie/routes/households/controller_shopping_lists.py:268:    def finish(self, item_id: UUID4, idempotency_key: str | None = Header(None)):
mealie/routes/households/controller_shopping_lists.py:269:        trip, items = self.service.finish_list(item_id, self.user, self.translator, idempotency_key)
mealie/routes/households/controller_shopping_lists.py:272:        return trip
mealie/routes/households/controller_shopping_lists.py:304:trip_router = APIRouter(prefix="/households/shopping/trips", tags=["Households: Shopping Trips"])
mealie/routes/households/controller_shopping_lists.py:307:@controller(trip_router)
mealie/routes/households/controller_shopping_lists.py:308:class ShoppingTripController(BaseUserController):
mealie/routes/households/controller_shopping_lists.py:309:    @trip_router.get("", response_model=ShoppingTripPagination)
mealie/routes/households/controller_shopping_lists.py:311:        # the id is the last key of every order, so trips that compare equal keep one order
mealie/routes/households/controller_shopping_lists.py:312:        order_by = q.order_by or "finished_at:desc"
mealie/routes/households/controller_shopping_lists.py:316:        response = self.repos.shopping_trips.page_all(pagination=q.model_copy(update={"order_by": order_by}))
mealie/routes/households/controller_shopping_lists.py:317:        response.set_pagination_guides(trip_router.url_path_for("get_all"), q.model_dump())
mealie/routes/households/__init__.py:25:router.include_router(controller_shopping_lists.trip_router)
mealie/routes/auth/auth.py:99:    client_args: dict[str, Any] = {"scope": scope.rstrip()}
mealie/routes/auth/auth.py:137:    return forwarded_proto.split(",")[0].strip().lower() == "https"
mealie/routes/spa/__init__.py:48:            response.headers["lo
... [13750 more characters]
````
</details>

**9. Bash** 
````
cat mealie/routes/households/controller_shopping_lists.py mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 2167 chars</summary>

````
<persisted-output>
Output too large (50.1KB). Full output saved to: /root/.claude/projects/-work-mealie/658cac63-f87d-42c3-b3c1-b8777ca01d31/tool-results/b1ks144kr.txt

Preview (start and end):
from collections.abc import Callable
from functools import cached_property

from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseCrudController, BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParams,
    ShoppingListAddRecipeParamsBulk,
[… 48.2KB omitted …]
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

**10. Bash** 
````
ls mealie/repos; cat mealie/repos/repository_foods.py mealie/repos/repository_shopping_list.py 2>/dev/null; sed -n 200,300p mealie/db/models/recipe/ingredient.py; sed -n 190,260p mealie/schema/recipe/recipe_ingredient.py; cat mealie/repos/repository_household.py | head -60; grep -rn "ShoppingListItem\b\|shopping_list_item\b\|multiple_shopping_list_items\|ShoppingListItemModel\|shopping_lists\.\(add\|bulk\|remove\)\|ShoppingListService" mealie --include=*.py | grep -v "schema/\|alembic\|controller_shopping_lists.py\|services/household_services/shopping_lists.py"; ls tests/integration_tests/user_household_tests/
````
<details><summary>result, 22407 chars</summary>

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
repository_recipes.py
repository_shopping_list.py
repository_units.py
repository_users.py
seed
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

    def _get_food(self, id: UUID4) -> IngredientFoodModel:
        stmt = select(self.model).filter_by(**self._filter_builder(**{"id": id}))
        return self.session.execute(stmt).scalars().one()

    def get_empty(self) -> Sequence[IngredientFoodModel]:
        # a food is only "unused" if it's absent from both recipe ingredients and
        # shopping list items; IngredientFoodModel has no ORM relationship to
        # ShoppingListItem, so we check the latter via an EXISTS subquery
        used_in_shopping_lists = (
            select(ShoppingListItem.id)
            .where(ShoppingListItem.food_id == IngredientFoodModel.id)
            .correlate(IngredientFoodModel)
            .exists()
        )
        stmt = (
            select(IngredientFoodModel)
            .filter(~IngredientFoodModel.ingredients.any(), ~used_in_shopping_lists)
            .filter_by(**self._filter_builder())
        )
        return self.session.execute(stmt).scalars().all()

    def _merge_substitutions(self, fr
... [19907 more characters]
````
</details>

I'm reading the shopping list service and controller to find every path that can check an item.


**11. Bash** 
````
cat mealie/routes/households/controller_shopping_lists.py
````
<details><summary>result, 13750 chars</summary>

````
from collections.abc import Callable
from functools import cached_property

from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseCrudController, BaseUserController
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
from mealie.schema.household.group_shopping_trip import ShoppingTripOut, ShoppingTripPagination
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import SuccessResponse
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
        i
... [11250 more characters]
````
</details>

**12. Bash** 
````
sed -n 1,330p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 14308 chars</summary>

````
import hashlib
from collections.abc import Iterable
from datetime import timedelta
from typing import cast

from fastapi import HTTPException, status
from pydantic import UUID4
from sqlalchemy import delete, select, update
from sqlalchemy.exc import IntegrityError

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import (
    Household,
    ShoppingList,
    ShoppingListItem,
    ShoppingListItemRecipeReference,
    ShoppingTrip,
    ShoppingTripFinishKey,
    ShoppingTripItem,
)
from mealie.db.models.recipe.ingredient import RecipeIngredientModel
from mealie.lang.providers import Translator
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
from mealie.schema.household.group_shopping_trip import ShoppingTripOut
from mealie.schema.recipe.recipe_ingredient import (
    IngredientFoodOut,
    IngredientUnitCreate,
    IngredientUnitOut,
    RecipeIngredient,
)
from mealie.schema.response import ErrorResponse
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

    def _unit_of(self, item: ShoppingListItemBase) -> Ingred
... [11808 more characters]
````
</details>

**13. Bash** 
````
sed -n 330,720p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 16972 chars</summary>

````
        create_items = consolidated_create_items
        filtered_create_items: list[ShoppingListItemCreate] = []

        # check to see if we can merge into any existing items
        update_items: list[ShoppingListItemUpdateBulk] = []
        existing_items_map: dict[UUID4, list[ShoppingListItemOut]] = {}
        for create_item in create_items:
            if create_item.shopping_list_id not in existing_items_map:
                query = PaginationQuery(
                    per_page=-1, query_filter=f"shopping_list_id={create_item.shopping_list_id} AND checked=false"
                )
                items_data = self.list_items.page_all(query)
                existing_items_map[create_item.shopping_list_id] = items_data.items

            merged = False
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
... [14472 more characters]
````
</details>

**14. Bash** 
````
cat tests/integration_tests/user_household_tests/test_shopping_trips.py; grep -rn "checked" mealie --include=*.py | grep -v "alembic\|services/household_services/shopping_lists.py"
````
<details><summary>result, 14882 chars</summary>

````
from datetime import timedelta
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select, update
from sqlalchemy.orm import Session

from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.household import ShoppingListItem, ShoppingTripFinishKey
from mealie.lang.providers import get_locale_provider
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, RecipeIngredient
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventOperation
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


def create_list(api_client: TestClient, user: TestUser, name: str | None = None) -> dict:
    payload = {"name": name or random_string()}
    response = api_client.post(api_routes.households_shopping_lists, json=payload, headers=user.token)
    return utils.assert_deserialize(response, 201)


def add_item(api_client: TestClient, user: TestUser, list_id: str, **data) -> dict:
    payload = {"shoppingListId": list_id, **data}
    response = api_client.post(api_routes.households_shopping_items, json=payload, headers=user.token)
    return utils.assert_deserialize(response, 201)["createdItems"][0]


def finish(api_client: TestClient, user: TestUser, list_id: str, key: str | None = None):
    headers = {**user.token, **({"Idempotency-Key": key} if key else {})}
    return api_client.post(api_routes.households_shopping_lists_item_id_finish(list_id), headers=headers)


def get_list(api_client: TestClient, user: TestUser, list_id: str) -> dict:
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user.token)
    return utils.assert_deserialize(response, 200)


def get_trips(api_client: TestClient, user: TestUser, **params) -> list[dict]:
    params = {"perPage": -1, **params}
    response = api_client.get(api_routes.households_shopping_trips, params=params, headers=user.token)
    return utils.assert_deserialize(response, 200)["items"]


def test_finish_moves_checked_items_into_a_trip(api_client: TestClient, unique_user: TestUser):
    shopping_list = create_list(api_client, unique_user)
    list_id = shopping_list["id"]
    second = add_item(api_client, unique_user, list_id, note="bread", position=2, checked
... [12382 more characters]
````
</details>

**15. Bash** 
````
sed -n 50,215p mealie/db/models/household/shopping_list.py; sed -n 40,200p mealie/schema/household/group_shopping_list.py; grep -n "def update_many\|def update\b\|def update(\|def create_many\|def delete_many" -A28 mealie/repos/repository_generic.py; grep -n "finish-permission" -r mealie/lang/messages/en-US.json
````
<details><summary>result, 16587 chars</summary>

````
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
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)

... [14087 more characters]
````
</details>

**16. Bash** 
````
python3 - <<'EOF'
import json,re
p='mealie/services/household_services/shopping_lists.py'
s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)

sub('''    def bulk_create_items(''','''    def _add_foods_on_hand(self, food_ids: set[UUID4]) -> None:
        """Marks the foods as on hand for the household, without committing"""
        if not food_ids:
            return

        session = self.repos.session
        household = session.get_one(Household, self.repos.household_id)
        # an item can name any food id, so foods of other groups are left out here
        stmt = select(IngredientFoodModel).where(
            IngredientFoodModel.id.in_(food_ids), IngredientFoodModel.group_id == self.repos.group_id
        )
        for food in session.execute(stmt).scalars():
            if household not in food.households_with_ingredient_food:
                food.households_with_ingredient_food.append(household)

    def _mark_bought(self, items: list[ShoppingListItemOut]) -> None:
        """What was bought is on hand: marks the foods of these newly bought items"""
        food_ids = {item.food_id for item in items if item.food_id}
        try:
            self._add_foods_on_hand(food_ids)
            self.repos.session.commit()
        except IntegrityError:
            # A concurrent request marked one of these foods first
            self.repos.session.rollback()
            self._add_foods_on_hand(food_ids)
            self.repos.session.commit()

    def _get_bought_foods(self, item_ids: list[UUID4]) -> set[tuple[UUID4, UUID4 | None]]:
        """The (item id, food id) pairs of those items which are saved as checked"""
        stmt = select(ShoppingListItem.id, ShoppingListItem.food_id).where(
            ShoppingListItem.id.in_(item_ids), ShoppingListItem.checked.is_(True)
        )
        return {(item_id, food_id) for item_id, food_id in self.repos.session.execute(stmt)}

    def bulk_create_items(''')

sub('''        updated_items = self.list_items.update_many(update_items) if update_items else []

        for list_id''','''        updated_items = self.list_items.update_many(update_items) if update_items else []
        self._mark_bought([item for item in created_items if item.checked])

        for list_id''')

sub('''        self.keep_omitted_recipe_references(update_items)
''','''        bought_before = self._get_bought_foods([item.id for item in update_items])
        self.keep_omitted_recipe_references(update_items)
''')
sub('''            self.list_items.update_many(filtered_update_items) if filtered_update_items else [],  # type: ignore
        )
''','''            self.list_items.update_many(filtered_update_items) if filtered_update_items else [],  # type: ignore
        )
        # an item which stays checked is not bought again, since the household may have used its food up since
        self._mark_bought(
            [item for item in updated_items if item.checked and (item.id, item.food_id) 
... [8966 more characters]
````
<details><summary>result, 4400 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 514 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 1 source file
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-30T16:48:00: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-30T16:48:00: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|migration|L611] 2026-12-30T16:48:00: Running upgrade a136609cde0f -> d01fac502ef0, add shopping trips
[INFO|m
... [1900 more characters]
````
</details>

The tail only caught migration logs, so I'm rerunning to get the test summary.


**17. Bash** 
````
uv run --frozen pytest -q -n 3 -p no:logging tests/integration_tests/user_household_tests tests/unit_tests/services_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/t.log | tail -20; git diff --stat
````
<details><summary>result, 3422 chars</summary>

````
1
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
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams 00 flour (1 cup plus 1 tablespoon)-153 gram 00 flour (1 cup, 1 tablespoon)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[153 grams all-purpose flour (1 cup plus 1 tablespoon and 2 teaspoons)-153 gram all-purpose flour or 1 cup plus 1 tablespoon and 2 teaspoons]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 cups chicken broth or beef broth-2 cup chicken broth or beef broth]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[2 tablespoons (30ml) vegetable oil-2 tablespoon vegetable oil (30 ml)]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_keeps_all_text[1 cup fresh basil or 2 tablespoons dried basil-1 cup fresh basil or 2 tablespoons dried basil]
FAILED tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py::test_nlp_parser_unnamed_amounts_are_not_substitutions[3 tablespoons (42g) water, at room temperature-exp
... [922 more characters]
````
</details>

**18. Bash** 
````
grep -E "^FAILED|^ERROR" /tmp/t.log | grep -v test_nlp_parser; grep -E "[0-9]+ passed" /tmp/t.log | tail -3
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**19. Bash** 
````
tail -5 /tmp/t.log | cut -c1-300; grep -c "^FAILED" /tmp/t.log; grep -nE "(passed|failed) in|[0-9]+ (passed|failed)" /tmp/t.log | tail
````
<details><summary>result, 453 chars</summary>

````
[INFO|migration|L611] 2026-12-30T16:48:45: Running upgrade a136609cde0f -> d01fac502ef0, add shopping trips
[INFO|migration|L611] 2026-12-30T16:48:45: Running upgrade d01fac502ef0 -> 7c1e4b9a2f35, add cookbook copy keys
[INFO|init_db|L134] 2026-12-30T16:48:45: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-30T16:48:45: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-30T16:48:45: Generating Default User
20
````
</details>

**20. Bash** 
````
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/unit_tests/services_tests --deselect tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo $?; grep -o 'tests="[0-9]*"\|failures="[0-9]*"\|errors="[0-9]*"\|skipped="[0-9]*"' /tmp/j.xml | head -4; grep -E "^FAILED" /tmp/t.log
````
<details><summary>result, 49 chars</summary>

````
0
errors="0"
failures="0"
skipped="0"
tests="854"
````
</details>

854 tests pass with the NLP parser file left out. Next I'm checking why that file fails, and that the new tests fail without the service change.


**21. Bash** 
````
uv run --frozen pytest tests/unit_tests/services_tests/ingredient_parser/test_nlp_parser.py -k "test_nlp_parser and test_ingredient0" 2>&1 | grep -E "^E " | head -8
git stash push -q mealie/services/household_services/shopping_lists.py && uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests/test_shopping_checked_on_hand.py tests/integration_tests/user_household_tests/test_shopping_trips.py --junitxml=/tmp/j2.xml >/tmp/t2.log 2>&1; git stash pop -q; grep -o 'tests="[0-9]*"\|failures="[0-9]*"' /tmp/j2.xml | head; git diff mealie/services
````
<details><summary>result, 5988 chars</summary>

````
E       LookupError: 
E       **********************************************************************
E         Resource 'averaged_perceptron_tagger_eng' not found.
E         Please use the NLTK Downloader to obtain the resource:
E       
E         >>> import nltk
E         >>> nltk.download('averaged_perceptron_tagger_eng')
E       
failures="6"
tests="19"
diff --git a/mealie/services/household_services/shopping_lists.py b/mealie/services/household_services/shopping_lists.py
index bdd736a..eefc926 100644
--- a/mealie/services/household_services/shopping_lists.py
+++ b/mealie/services/household_services/shopping_lists.py
@@ -19,11 +19,11 @@ from mealie.db.models.household import (
     ShoppingTripFinishKey,
     ShoppingTripItem,
 )
-from mealie.db.models.recipe.ingredient import RecipeIngredientModel
+from mealie.db.models.recipe.ingredient import IngredientFoodModel, RecipeIngredientModel
 from mealie.lang.providers import Translator
 from mealie.repos.all_repositories import get_repositories
 from mealie.repos.repository_factory import AllRepositories
-from mealie.routes._base.permissions import forbidden, not_found
+from mealie.routes._base.permissions import not_found
 from mealie.schema.household.group_shopping_list import (
     ShoppingListAddRecipeParamsBulk,
     ShoppingListCreate,
@@ -303,6 +303,40 @@ class ShoppingListService:
             if self.shopping_lists.get_one(list_id) is None:
                 raise not_found()
 
+    def _add_foods_on_hand(self, food_ids: set[UUID4]) -> None:
+        """Marks the foods as on hand for the household, without committing"""
+        if not food_ids:
+            return
+
+        session = self.repos.session
+        household = session.get_one(Household, self.repos.household_id)
+        # an item can name any food id, so foods of other groups are left out here
+        stmt = select(IngredientFoodModel).where(
+            IngredientFoodModel.id.in_(food_ids), IngredientFoodModel.group_id == self.repos.group_id
+        )
+        for food in session.execute(stmt).scalars():
+            if household not in food.households_with_ingredient_food:
+                food.households_with_ingredient_food.append(household)
+
+    def _mark_bought(self, items: list[ShoppingListItemOut]) -> None:
+        """What was bought is on hand: marks the foods of these newly bought items"""
+        food_ids = {item.food_id for item in items if item.food_id}
+        try:
+            self._add_foods_on_hand(food_ids)
... [3488 more characters]
````
</details>

**22. Bash** 
````
git add -A && git commit -q -m "feat: checking a shopping list item marks its food as on hand

Checking an item, or adding it as checked, puts its food on hand for the household.
An item that stays checked marks nothing unless it gets another food.
Every household member may now finish a shopping trip.
Foods of other groups are no longer marked, which finishing did not prevent before.
````
<details><summary>result, 69 chars</summary>

````
13cc614 feat: checking a shopping list item marks its food as on hand
````
</details>

Checking an item now puts its food on hand at once, and everybody in the household can finish a trip. It's committed on this branch (`13cc614`).

**What changed**
- A food goes on hand when an item is checked or added as already checked, through single or bulk calls. Unchecking changes nothing.
- The "only the maker or a household manager" refusal on finishing is gone, along with its en-US message.
- Items can name a food from another group, and finishing would then mark that food for your household. Both checking and finishing now skip such foods.

**In the spec, beyond what you asked (please confirm)**
- *What was bought is on hand:* an item that stays checked doesn't mark its food again on later edits, such as reordering. Otherwise a food you had since used up and unticked would come back.
- *What was bought is on hand:* if a checked item is given another food, that food goes on hand.
- *What was bought is on hand:* finishing still marks the foods of its items, as before. This can bring back a food you unticked between checking and finishing.
- No technical decisions changed.

**Tests:** the household and service tests pass (854), leaving out `test_nlp_parser.py`. I ran that file in the first full attempt and it failed; the one error I inspected was a missing NLTK download on this workstation. The new and updated shopping tests fail without the service change. I tested on SQLite only, not PostgreSQL.

**Worth knowing**
- Items already checked before this update aren't marked retroactively. They get marked when the trip is finished.
- Renaming, deleting and reordering labels on a list still don't check who made it, though the spec says such actions belong to the maker or a household manager. The spec already notes this for renaming and deleting, but not for label order. I left all three as they were.
