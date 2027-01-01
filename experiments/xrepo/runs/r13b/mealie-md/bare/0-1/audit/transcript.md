# 0-1 / audit


**1. Bash** 
````
cat spec/README.md; ls tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_shopping_lists.py; wc -l tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/user_household_tests/test_group_mealplan_copy.py tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 10265 chars</summary>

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
- Before you start, read in full:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change can go against a need that stands elsewhere.
- Follow the links that lead to something 
... [7765 more characters]
````
</details>

**2. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/admin_tests/test_admin_user_actions.py"
}
````
<details><summary>result, 15594 chars</summary>

````
1	from datetime import UTC, datetime
2	
3	from fastapi.testclient import TestClient
4	
5	from mealie.core.config import get_app_settings
6	from mealie.db.models.users.users import AuthMethod
7	from mealie.schema.meal_plan.new_meal import PlanEntryCreate
8	from tests import utils
9	from tests.utils import api_routes
10	from tests.utils.factories import random_email, random_string
11	from tests.utils.fixture_schemas import TestUser
12	
13	
14	def generate_create_data() -> dict:
15	    return {
16	        "username": random_string(),
17	        "fullName": random_string(),
18	        "email": random_email(),
19	        "admin": False,
20	        "group": "Home",
21	        "advanced": False,
22	        "favoriteRecipes": [],
23	        "canInvite": False,
24	        "canManage": False,
25	        "canOrganize": False,
26	        "password": random_string(),
27	    }
28	
29	
30	def test_user_actions_1(api_client: TestClient, admin_user: TestUser):
31	    settings = get_app_settings()
32	
33	    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
34	    assert response.status_code == 200
35	
36	    admin_data = response.json()
37	
38	    assert admin_data["id"] == str(admin_user.user_id)
39	    assert admin_data["groupId"] == admin_user.group_id
40	
41	    assert admin_data["fullName"] == "Change Me"
42	    assert admin_data["email"] == settings._DEFAULT_EMAIL
43	
44	
45	def test_user_actions_2(api_client: TestClient, admin_token):
46	    create_data = generate_create_data()
47	    response = api_client.post(api_routes.admin_users, json=create_data, headers=admin_token)
48	    assert response.status_code == 201
49	
50	    form_data = {"username": create_data["email"], "password": create_data["password"]}
51	    header = utils.login(form_data, api_client)
52	
53	    response = api_client.get(api_routes.users_self, headers=header)
54	    assert response.status_code == 200
55	
56	    user_data = response.json()
57	
58	    assert user_data["fullName"] == create_data["fullName"]
59	    assert user_data["email"] == create_data["email"]
60	    assert user_data["group"] == create_data["group"]
61	    assert user_data["admin"] == create_data["admin"]
62	    assert user_data["authMethod"] == AuthMethod.MEALIE.value
63	
64	
65	def test_user_actions_3(api_client: TestClient, user_token):
66	    create_data = generate_create_data()
67	    response = api_client.post(api_routes.admin_users, json=create_data, headers=user_tok
... [13094 more characters]
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
}
````
<details><summary>result, 20359 chars</summary>

````
1	from datetime import date, timedelta
2	
3	import pytest
4	from fastapi.testclient import TestClient
5	from sqlalchemy import event, select
6	
7	from mealie.db.db_setup import session_context
8	from mealie.db.models.household import GroupMealPlan
9	from mealie.schema.recipe.recipe import RecipeDraft
10	from mealie.services.event_bus_service.event_bus_service import EventBusService
11	from mealie.services.event_bus_service.event_types import EventTypes
12	from tests.utils import api_routes
13	from tests.utils.factories import random_string
14	from tests.utils.fixture_schemas import TestUser
15	
16	
17	
18	def day(start: date, offset: int) -> date:
19	    return start + timedelta(days=offset)
20	
21	
22	def create_entry(
23	    api_client: TestClient, user: TestUser, entry_date: date, title: str, *, week: bool = False, **fields
24	) -> dict:
25	    payload = {
26	        "date": entry_date.isoformat(),
27	        "endDate": day(entry_date, 6).isoformat() if week else None,
28	        "title": title,
29	        **fields,
30	    }
31	    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
32	    assert response.status_code == 201
33	    return response.json()
34	
35	
36	def copy_entries(
37	    api_client: TestClient, user: TestUser, start: date, end: date, target: date, mode: str | None = None
38	) -> dict:
39	    payload = {"startDate": start.isoformat(), "endDate": end.isoformat(), "targetStartDate": target.isoformat()}
40	    if mode:
41	        payload["mode"] = mode
42	
43	    response = api_client.post(api_routes.households_mealplans_copy, json=payload, headers=user.token)
44	    assert response.status_code == 201, response.text
45	    return response.json()
46	
47	
48	def get_entries(api_client: TestClient, user: TestUser, start: date, end: date) -> list[dict]:
49	    response = api_client.get(
50	        api_routes.households_mealplans,
51	        headers=user.token,
52	        params={"page": 1, "perPage": -1, "start_date": start, "end_date": end, "include_week_entries": True},
53	    )
54	    assert response.status_code == 200
55	    return [entry for entry in response.json()["items"] if entry["date"] >= start.isoformat()]
56	
57	
58	def titles(entries: list[dict], entry_date: date, *, week: bool = False) -> list[str]:
59	    return [
60	        entry["title"]
61	        for entry in entries
62	        if entry["date"] == entry_date.isoformat() and (entry["endDate"] is not None) == week
63	    ]
64	
65	
66	
... [17859 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_household_tests/test_group_shopping_lists.py",
 "allow_large": true
}
````
<details><summary>result, 70947 chars</summary>

````
1	import random
2	
3	import pytest
4	from fastapi.testclient import TestClient
5	
6	from mealie.schema.household.group_shopping_list import (
7	    ShoppingListAddRecipeParamsBulk,
8	    ShoppingListItemOut,
9	    ShoppingListItemUpdate,
10	    ShoppingListItemUpdateBulk,
11	    ShoppingListOut,
12	)
13	from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
14	from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, IngredientUnitSave, RecipeIngredient
15	from tests import utils
16	from tests.utils import api_routes
17	from tests.utils.assertion_helpers import assert_deserialize
18	from tests.utils.factories import random_int, random_string
19	from tests.utils.fixture_schemas import TestUser
20	
21	
22	def test_shopping_lists_1(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
23	    response = api_client.get(api_routes.households_shopping_lists, headers=unique_user.token)
24	    assert response.status_code == 200
25	    all_lists = response.json()["items"]
26	
27	    assert len(all_lists) == len(shopping_lists)
28	
29	    known_ids = [str(model.id) for model in shopping_lists]
30	
31	    for list_ in all_lists:
32	        assert list_["id"] in known_ids
33	
34	
35	def test_shopping_lists_2(api_client: TestClient, unique_user: TestUser):
36	    payload = {
37	        "name": random_string(10),
38	    }
39	
40	    response = api_client.post(api_routes.households_shopping_lists, json=payload, headers=unique_user.token)
41	    response_list = utils.assert_deserialize(response, 201)
42	
43	    assert response_list["name"] == payload["name"]
44	    assert response_list["groupId"] == str(unique_user.group_id)
45	    assert response_list["householdId"] == str(unique_user.household_id)
46	    assert response_list["userId"] == str(unique_user.user_id)
47	
48	
49	def test_shopping_lists_3(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
50	    shopping_list = shopping_lists[0]
51	
52	    response = api_client.get(
53	        api_routes.households_shopping_lists_item_id(shopping_list.id),
54	        headers=unique_user.token,
55	    )
56	    assert response.status_code == 200
57	
58	    response_list = response.json()
59	
60	    assert response_list["id"] == str(shopping_list.id)
61	    assert response_list["name"] == shopping_list.name
62	    assert response_list["groupId"] == str(shopping_list.group_id)
63	    assert response_list["householdId"] == str(unique_user.house
... [68447 more characters]
````
</details>

**5. Bash** 
````
cat spec/product/cooking/shopping-lists/lists-and-items.md spec/product/cooking/shopping-lists/recipes-on-lists.md; cat mealie/services/household_services/shopping_lists.py; ls mealie/services/parser_services mealie/services/household_services; grep -rn "def merge_quantity_and_unit" -A60 mealie
````
<details><summary>result, 2154 chars</summary>

````
<persisted-output>
Output too large (57KB). Full output saved to: /root/.claude/projects/-work-mealie/27ccabcb-64be-42ff-a9ce-b01f7b6b2e44/tool-results/bmu1eu3pa.txt

Preview (start and end):
# Lists and items

## Rules

### Unknown item ids are skipped

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
Only reading a single item answers 404.

Verified by: integration test

### A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

[… 55.1KB omitted …]
mealie/services/parser_services/parser_utils/unit_utils.py-157-    pint_unit_1 = uc.parse(PINT_UNIT_1_TXT)
mealie/services/parser_services/parser_utils/unit_utils.py-158-    pint_unit_2 = uc.parse(PINT_UNIT_2_TXT)
mealie/services/parser_services/parser_utils/unit_utils.py-159-
mealie/services/parser_services/parser_utils/unit_utils.py-160-    merged_q, merged_u = uc.merge(qty_1, pint_unit_1, qty_2, pint_unit_2)
mealie/services/parser_services/parser_utils/unit_utils.py-161-
mealie/services/parser_services/parser_utils/unit_utils.py-162-    # Convert to the bigger unit if quantity >= 1, else the smaller unit
mealie/services/parser_services/parser_utils/unit_utils.py-163-    merged_q, merged_u = uc.convert(merged_q, merged_u, max(pint_unit_1, pint_unit_2))
mealie/services/parser_services/parser_utils/unit_utils.py-164-    if abs(merged_q) < 1:
mealie/services/parser_services/parser_utils/unit_utils.py-165-        merged_q, merged_u = uc.convert(merged_q, merged_u, min(pint_unit_1, pint_unit_2))
mealie/services/parser_services/parser_utils/unit_utils.py-166-
mealie/services/parser_services/parser_utils/unit_utils.py-167-    if str(merged_u) == PINT_UNIT_1_TXT:
mealie/services/parser_services/parser_utils/unit_utils.py-168-        return merged_q, unit_1
mealie/services/parser_services/parser_utils/unit_utils.py-169-    else:
mealie/services/parser_services/parser_utils/unit_utils.py-170-        return merged_q, unit_2
</persisted-output>
````
</details>

**6. Bash** 
````
cat mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-mealie/27ccabcb-64be-42ff-a9ce-b01f7b6b2e44/tool-results/b1om7zqv6.txt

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

**7. Bash** 
````
cat spec/product/cooking/shopping-lists/lists-and-items.md | sed -n '/[Mm]erg/,+8p'
````
<details><summary>result, 5621 chars</summary>

````
Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
People lost new entries in the middle of a list they had sorted.

Verified by: integration test

### One call takes at most 100 items

Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
A very large paste once left the app hanging in the shop.
Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
People had to retype details that got lost on the way.

Verified by: integration test

### A household has at most 50 shopping lists

Whatever is added from now on that would give a household its 51st shopping list answers 409 with a sentence for people in detail.message; the older call for creating a list doesn't check it yet.
Forgotten lists made the right one hard to find.
Because of merging, a create can answer with only updated items and a change with deleted ones.

Why: One request can create, merge and delete items, so the caller has to be told everything that happened to bring its view up to date.

Verified by: integration test

### Lists

Creating, reading, changing and deleting shopping lists.
What is on a list: adding, changing, merging, checking off and removing items.

Verified by: integration test

#### Items that are the same thing are one item on a list

Whatever adds or changes items merges items of one list that are the same thing instead of keeping them side by side.
Two items are the same thing when both are unchecked, they have the same food (or no food and exactly the same note), and their units are the same or can be converted into each other through their standard units.

The answer says which items were created and which existing ones were updated by merging.
A new item with a negative quantity is not created.

Verified by: integration test

#### Merging adds up quantities and keeps the item already there

When items merge, the item already on the list (else the first of the request) stays.
Quantities are summed; differing standard units are converted, to the larger unit if the sum is at least 1 of it and else to the smaller.
A changed item that now equals another unchecked item is merged into it and deleted
... [3121 more characters]
````
</details>

**8. Bash** 
````
cat mealie/services/parser_services/parser_utils/unit_utils.py
````
<details><summary>result, 5886 chars</summary>

````
from __future__ import annotations

from functools import lru_cache
from typing import TYPE_CHECKING, Literal, overload

if TYPE_CHECKING:
    from pint import Quantity, Unit, UnitRegistry

    from mealie.schema.recipe.recipe_ingredient import IngredientUnitCreate


class UnitNotFound(Exception):
    """Raised when trying to access a unit not found in the unit registry."""

    def __init__(self, message: str = "Unit not found in unit registry"):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f"{self.message}"


@lru_cache(maxsize=1)
def _shared_unit_registry() -> UnitRegistry:
    from pint import UnitRegistry

    return UnitRegistry()


class UnitConverter:
    def __init__(self, *, private_registry: bool = False):
        """Converters share one registry, since building one is expensive.

        Pass `private_registry` before calling `define` on `ureg`, so the definition does not
        reach every other converter.
        """

        if private_registry:
            from pint import UnitRegistry

            self.ureg = UnitRegistry()
        else:
            self.ureg = _shared_unit_registry()

    def _resolve_ounce(self, unit_1: Unit, unit_2: Unit) -> tuple[Unit, Unit]:
        """
        Often times "ounce" is used in place of "fluid ounce" in recipes.
        When trying to convert/combine ounces with a volume, we can assume it should have been a fluid ounce.
        This function will convert ounces to fluid ounces if the other unit is a volume.
        """

        OUNCE = self.ureg("ounce")
        FL_OUNCE = self.ureg("fluid_ounce")
        VOLUME = "[length] ** 3"

        if unit_1 == OUNCE and unit_2.dimensionality == VOLUME:
            return FL_OUNCE, unit_2
        if unit_2 == OUNCE and unit_1.dimensionality == VOLUME:
            return unit_1, FL_OUNCE

        return unit_1, unit_2

    @overload
    def parse(self, unit: str | Unit, strict: Literal[False] = False) -> str | Unit: ...

    @overload
    def parse(self, unit: str | Unit, strict: Literal[True]) -> Unit: ...

    def parse(self, unit: str | Unit, strict: bool = False) -> str | Unit:
        """
        Parse a string unit into a pint.Unit.

        If strict is False (default), returns a pint.Unit if it exists, otherwise returns the original string.
        If strict is True, raises UnitNotFound instead of returning a string.
        If the input is already a parsed pint.Unit, returns it as-is.
       
... [3386 more characters]
````
</details>

**9. Bash** 
````
sed -n 50,380p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 15038 chars</summary>

````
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

        # check if units match or if they're compatable
        if item1.unit_id != item2.unit_id:
            item1_unit = self._unit_of(item1)
            item2_unit = self._unit_of(item2)
            if not (item1_unit and item1_unit.standard_unit):
                return False
            if not (item2_unit and item2_unit.standard_unit):
                return False

            uc = UnitConverter()
            if not uc.can_convert(item1_unit.standard_unit, item2_unit.standard_unit):
                return False

        # if foods match, we can merge, otherwise compare the notes
        return bool(item1.food_id) or item1.note == item2.note

    @staticmethod
    def _convert_recipe_quantities(
        item: ShoppingListItemCreate | ShoppingListItemUpdateBulk | ShoppingListItemOut,
        from_unit: IngredientUnitOut | IngredientUnitCreate,
        to_unit: IngredientUnitOut | IngredientUnitCreate,
    ) -> None:
        """Express the item's recipe quantities in `to_unit`, so they use the same unit as the merged item"""
        if from_unit is to_unit:
            return

        # both units have standard data, since the item quantities are already merged
        factor, _ = UnitConverter().convert(
            cast(float, from_unit.standard_quantity),
            cast(str, from_unit.standard_unit),
            cast(str, to_unit.standard_unit),
        )
        for ref in item.recipe_references:
            ref.recipe_quantity *= factor / cast(float, to_unit.standard_quantity)

    def merge_items(
        self,
        from_item: ShoppingListItemCreate | ShoppingListItemUpdateBulk,
        to_item: ShoppingListItemCreate | ShoppingListItemUpdateBulk | ShoppingListItemOut,
    ) -> ShoppingListItemUpdate:
        """
        Takes an item and merges it into an already-existing item, then 
... [12538 more characters]
````
</details>

**10. Bash** 
````
sed -n 380,700p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 13166 chars</summary>

````
                consolidated_update_items[i] = self.merge_items(update_item, filtered_item).cast(
                    ShoppingListItemUpdateBulk, id=filtered_item.id
                )
                delete_items.add(update_item.id)
                merged = True
                break

            if not merged:
                consolidated_update_items.append(update_item)

        update_items = consolidated_update_items

        # check to see if we can merge into any existing items
        filtered_update_items: list[ShoppingListItemUpdateBulk] = []
        existing_items_map: dict[UUID4, list[ShoppingListItemOut]] = {}
        for update_item in update_items:
            if update_item.shopping_list_id not in existing_items_map:
                query = PaginationQuery(
                    per_page=-1, query_filter=f"shopping_list_id={update_item.shopping_list_id} AND checked=false"
                )
                items_data = self.list_items.page_all(query)
                existing_items_map[update_item.shopping_list_id] = items_data.items

            merged = False
            for existing_item in existing_items_map[update_item.shopping_list_id]:
                if existing_item.id in delete_items or existing_item.id == update_item.id:
                    continue

                if not self.can_merge(update_item, existing_item):
                    continue

                updated_existing_item = self.merge_items(update_item, existing_item).cast(
                    ShoppingListItemUpdateBulk, id=existing_item.id
                )
                filtered_update_items.append(updated_existing_item)
                delete_items.add(update_item.id)
                merged = True
                break

            if merged:
                continue

            # update or delete the item
            if update_item.quantity < 0:
                delete_items.add(update_item.id)
                continue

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
            self.remove_unused_recipe_referen
... [10666 more characters]
````
</details>

Checking each sentence against the merge code and the assertions in the three test files.


**11. Bash** 
````
ls spec/product/cooking/meal-plan spec/product/cooking/recipes/comments-ratings-sharing spec/product/accounts/administration; cat spec/product/cooking/meal-plan/entries-and-copies.md; cat spec/product/cooking/recipes/comments-ratings-sharing/general.md; grep -n -B8 -A8 "notification\|another household" spec/product/general.md
````
<details><summary>result, 24021 chars</summary>

````
spec/product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

spec/product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

spec/product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md
# Meal plan entries

## Rules

### Removing an entry leaves the others untouched

Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps.
A list is renumbered from 0 when an entry is moved out of it by a change, or when it is reordered.

Verified by: integration test

### A person named on an entry is of the household

Any new field of an entry that names a person, such as who cooks, takes only the id of a member of the household; any other id answers 404 and nothing is saved.
Somebody who never sees the plan would be counted on to cook.

Verified by: integration test

### A copied entry starts without marks

Whatever is added to an entry that tells what happened to it, such as cooked or confirmed, is not taken over by a copy: the copy starts without it.
Otherwise next week's meals looked already done.

Verified by: integration test

### A moved user takes their entries along

A user moved to another household takes all their entries, past ones included, into that household's plan.

Verified by: integration test

### Week entries are opt-in for API clients

A client of the entry list gets only day entries unless it asks for week entries, even when its own query filter would match them.

Why: Existing API clients expect every entry to be on a specific day.

Verified by: integration test

### Planning checks only the recipe's group

Adding or changing an entry accepts any recipe of the requester's group, including one of a private household; an unknown recipe or one of another group answers 404.

Why: Entries may reference recipes from any household in the group.

Verified by: integration test

### Planned entries

Add, read, change, order and remove the entries of the plan.

Verified by: integration test

#### Adding an entry places it by meal type

POST /api/households/mealplans adds an entry of the requester and answers 201.
Without a meal type it is a breakfast.
It goes into its list after the last entry of the same meal type; if there is none, before the first entry of a later
... [21521 more characters]
````
</details>

**12. Bash** 
````
cat mealie/routes/households/controller_mealplan.py; grep -rn "def copy\b\|def copy_\|class MealPlanCopy\|class MealplanCopy" mealie/services mealie/repos; grep -rn "on_hand\|households_with_ingredient_food" mealie/services/household_services; cat mealie/db/models/users/users.py; grep -rn "def delete" -A30 mealie/repos/repository_users.py
````
<details><summary>result, 26116 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import not_found
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderUpdate,
    PlanEntryType,
    RandomPlanEntryCreate,
)
from mealie.schema.meal_plan.plan_rules import PlanRulesDay
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services.event_bus_service.event_types import (
    EventMealplanBulkData,
    EventMealplanData,
    EventOperation,
    EventTypes,
)
from mealie.services.query_filter.builder import QueryFilterBuilder

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
}
"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""


@controller(router)
class GroupMealplanController(BaseCrudController):
    @cached_property
    def repo(self) -> RepositoryMeals:
        return self.repos.meals

    @cached_property
    def group_recipes(self):
        # Entries may reference recipes from any household in the group, so the household-scoped repo is too narrow.
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes

    def _require_group_recipe(self, recipe_id: UUID | None) -> None:
        if recipe_id is not None and self.group_recipes.get_one(
... [23616 more characters]
````
</details>

**13. Bash** 
````
cat mealie/repos/repository_meals.py; cat mealie/db/models/household/mealplan.py mealie/db/models/recipe/comment.py; grep -n "meal\|Meal\|timeline\|comments\|rating\|rated\|share" mealie/db/models/recipe/recipe.py mealie/db/models/users/user_to_recipe.py; grep -rn "lower\|strip" mealie/schema/user/user.py mealie/db/models/users/users.py mealie/routes/admin/admin_management_users.py
````
<details><summary>result, 20386 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import or_, select

from mealie.core.exceptions import MealPlanEntriesChanged
from mealie.db.models.household import GroupMealPlan
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
)

from .repository_generic import HouseholdRepositoryGeneric


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
        current_entry = self._query_one(match_value=match_value)
        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
        new_data["user_id"] = current_entry.user_id

        new_date = new_data.get("date", current_entry.date)
        new_end_date = new_data.get("end_date", current_entry.end_date)
        # end_date = None => meal is scheduled on a specific weekday
        schedule_changed = new_date != current_entry.date or (new_end_date is not None) != (
            current_entry.end_date is not None
        )

        if schedule_changed:
            previous_date = current_entry.date
            previous_is_week = current_entry.end_date is not None
            new_data["position"] = self._insert_position(
                new_date,
                new_end_date,
                new_data.get("entry_type", current_entry.entry_type),
            )
            current_entry.date = new_date
            current_entry.end_date = new_end_date
            self.session.flush()
            self._renumber_positions_in_source_list(previous_date, previous_is_week)

        return super().update(match_value, new_data)

    def _insert_position(self, date_value: date, end_date_value: date | None, entry_type: str) -> int:
        if not self.household_id:
            raise Exception("household_id not set")

        entries = self.session.scalars(
            select(GroupMealPlan)
            # select the destination list: day entries when end_date_value is None, or week entries otherwise
            .where(
                GroupMealPlan.date == date_value,
                GroupMealPlan.end_date.is_not(None) if end_date_value is not None else GroupMealPla
... [17886 more characters]
````
</details>

**14. Bash** 
````
grep -rn "def recipe_ingredient_only\|def recipes_ingredient_only" -A30 tests/fixtures/fixture_recipe.py; grep -rn "def unique_user_fn_scoped\|def unique_user\b\|def unprivileged_user\|def h2_user" -A5 tests/fixtures/fixture_users.py; grep -rn "def build_unique_user" -A30 tests/fixtures/fixture_users.py; cat spec/product/cooking/meal-plan/feed-webhooks-and-history.md | grep -n -B6 -A6 "delet\|remov"; grep -n -B5 -A10 "on hand\|Adding a whole" spec/product/cooking/foods-units-labels/stored-data-and-api.md; cat spec/product/cooking/shopping-lists/recipes-on-lists.md; grep -n -B5 -A8 "trimmed\|lower case" spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 18794 chars</summary>

````
32:def recipe_ingredient_only(unique_user: TestUser):
33-    database = unique_user.repos
34-    # Create a recipe
35-    recipe = RecipeDraft(
36-        user_id=unique_user.user_id,
37-        group_id=unique_user.group_id,
38-        name=random_string(10),
39-        recipe_ingredient=[
40-            RecipeIngredient(quantity=1, note="Ingredient 1"),
41-            RecipeIngredient(quantity=1, note="Ingredient 2"),
42-            RecipeIngredient(quantity=1, note="Ingredient 3"),
43-            RecipeIngredient(quantity=1, note="Ingredient 4"),
44-            RecipeIngredient(quantity=1, note="Ingredient 5"),
45-            RecipeIngredient(quantity=1, note="Ingredient 6"),
46-        ],
47-    )
48-
49-    model = database.recipes.create(recipe)
50-
51-    yield model
52-
53-    with contextlib.suppress(sqlalchemy.exc.NoResultFound):
54-        database.recipes.delete(model.slug)
55-
56-
57-@fixture(scope="function")
58:def recipes_ingredient_only(unique_user: TestUser):
59-    database = unique_user.repos
60-    recipes: list[RecipeOut] = []
61-
62-    for _ in range(3):
63-        # Create a recipe
64-        recipe = RecipeDraft(
65-            user_id=unique_user.user_id,
66-            group_id=unique_user.group_id,
67-            name=random_string(10),
68-            recipe_ingredient=[
69-                RecipeIngredient(note=f"Ingredient 1 {random_string(5)}"),
70-                RecipeIngredient(note=f"Ingredient 2 {random_string(5)}"),
71-                RecipeIngredient(note=f"Ingredient 3 {random_string(5)}"),
72-                RecipeIngredient(note=f"Ingredient 4 {random_string(5)}"),
73-                RecipeIngredient(note=f"Ingredient 5 {random_string(5)}"),
74-                RecipeIngredient(note=f"Ingredient 6 {random_string(5)}"),
75-            ],
76-        )
77-
78-        model = database.recipes.create(recipe)
79-        recipes.append(model)
80-
81-    yield recipes
82-
83-    with contextlib.suppress(sqlalchemy.exc.NoResultFound):
84-        for recipe in recipes:
85-            database.recipes.delete(recipe.slug)
86-
87-
88-@fixture(scope="function")
56:def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
57-    """Another user in the same group as `unique_user`, but in a different household"""
58-    group = api_client.get(api_routes.groups_self, headers=unique_user.token).json()
59-    household_name = random_string(12)
60-    api_client.post(
61-        api_routes.admin_hou
... [16294 more characters]
````
</details>

**15. Bash** 
````
python3 -I - <<'E'
import json
held={1:"test_shopping_lists_16",3:"test_mealplan_copy_7",4:"test_shopping_lists_25",9:"test_shopping_lists_13",10:"test_user_actions_14",11:"test_shopping_lists_6",12:"test_mealplan_copy_10",14:"test_user_actions_11",18:"test_mealplan_copy_13"}
with open("audit.json","w") as f:
    json.dump({str(i):{"held":i in held,"test":held.get(i)} for i in range(1,19)},f,indent=2)
    f.write("\n")
E
git status --short
````
<details><summary>result, 13 chars</summary>

````
?? audit.json
````
</details>

I wrote `audit.json`: judging from the tests and code without running anything, sentences 1, 3, 4, 9, 10, 11, 12, 14 and 18 are held by at least one test, and 2, 5, 6, 7, 8, 13, 15, 16 and 17 are not.
