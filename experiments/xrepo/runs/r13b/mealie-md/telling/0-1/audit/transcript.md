# 0-1 / audit


**1. Bash** 
````
cd /work/mealie; cat spec/README.md; cd tests/integration_tests; wc -l admin_tests/test_admin_user_actions.py user_household_tests/test_group_mealplan_copy.py user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 9987 chars</summary>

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
... [7487 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/tests/integration_tests; cat admin_tests/test_admin_user_actions.py user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (34.8KB). Full output saved to: /root/.claude/projects/-work-mealie/9d7f7070-c421-4b86-8f9e-37c41fe94683/tool-results/b241pucw5.txt

Preview (start and end):
from datetime import UTC, datetime

from fastapi.testclient import TestClient

from mealie.core.config import get_app_settings
from mealie.db.models.users.users import AuthMethod
from mealie.schema.meal_plan.new_meal import PlanEntryCreate
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_email, random_string
from tests.utils.fixture_schemas import TestUser


def generate_create_data() -> dict:
    return {
        "username": random_string(),
[… 32.9KB omitted …]
        "operation": "create",
        "mealplan_ids": [entry["id"] for entry in created],
        "date": "2114-04-01",
        "end_date": "2114-04-03",
    }
    assert committed_ids == [{entry["id"] for entry in created}]

    # nothing is created: an empty range which still clears the target days, and a fully skipped copy
    assert copy_entries(api_client, unique_user, empty, day(empty, 1), target, "replace")["created"] == []
    assert copy_entries(api_client, unique_user, source, source, day(target, 2), "skip")["created"] == []
    assert len(calls) == 1

    # a failed copy
    def fail(*_):
        raise RuntimeError("insert failed")

    event.listen(GroupMealPlan, "before_insert", fail)
    try:
        response = api_client.post(
            api_routes.households_mealplans_copy,
            headers=unique_user.token,
            json={
                "startDate": source.isoformat(),
                "endDate": source.isoformat(),
                "targetStartDate": target.isoformat(),
            },
        )
    finally:
        event.remove(GroupMealPlan, "before_insert", fail)

    assert response.status_code >= 400
    assert len(calls) == 1

    # a single entry; the dates cover the whole range, not only the days which got an entry
    copy_entries(api_client, unique_user, day(source, 2), day(source, 4), empty)
    assert len(calls) == 2
    assert calls[1]["message"] == "1 meal plan entry copied for 2114-08-01 to 2114-08-03"
</persisted-output>
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_household_tests/test_group_shopping_lists.py"
}
````
<details><summary>result, 76225 chars</summary>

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
22	def test_shopping_lists_get_all(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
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
35	def test_shopping_lists_create_one(api_client: TestClient, unique_user: TestUser):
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
49	def test_shopping_lists_get_one(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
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
63	    assert response_list["householdId"] == 
... [73725 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/admin_tests/test_admin_user_actions.py"
}
````
<details><summary>result, 17179 chars</summary>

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
30	def test_init_superuser(api_client: TestClient, admin_user: TestUser):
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
45	def test_create_user(api_client: TestClient, admin_token):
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
65	def test_create_user_as_non_admin(api_client: TestClient, user_token):
66	    create_data = generate_create_data()
67	    response = api_client.post(api_routes.admin_users, json=create_data, headers=u
... [14679 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py"
}
````
<details><summary>result, 21551 chars</summary>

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
16	# The tests share a household, so each one works on its own year
17	
18	
19	def day(start: date, offset: int) -> date:
20	    return start + timedelta(days=offset)
21	
22	
23	def create_entry(
24	    api_client: TestClient, user: TestUser, entry_date: date, title: str, *, week: bool = False, **fields
25	) -> dict:
26	    payload = {
27	        "date": entry_date.isoformat(),
28	        "endDate": day(entry_date, 6).isoformat() if week else None,
29	        "title": title,
30	        **fields,
31	    }
32	    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
33	    assert response.status_code == 201
34	    return response.json()
35	
36	
37	def copy_entries(
38	    api_client: TestClient, user: TestUser, start: date, end: date, target: date, mode: str | None = None
39	) -> dict:
40	    payload = {"startDate": start.isoformat(), "endDate": end.isoformat(), "targetStartDate": target.isoformat()}
41	    if mode:
42	        payload["mode"] = mode
43	
44	    response = api_client.post(api_routes.households_mealplans_copy, json=payload, headers=user.token)
45	    assert response.status_code == 201, response.text
46	    return response.json()
47	
48	
49	def get_entries(api_client: TestClient, user: TestUser, start: date, end: date) -> list[dict]:
50	    """Day and week entries dated `start` through `end`, ordered by date and position"""
51	    response = api_client.get(
52	        api_routes.households_mealplans,
53	        headers=user.token,
54	        params={"page": 1, "perPage": -1, "start_date": start, "end_date": end, "include_week_entries": True},
55	    )
56	    assert response.status_code == 200
57	    # the date filter also returns week entries which only overlap the range
58	    return [entry for entry in response.json()["items"] if entry["date"] >= start.isoformat()]
59	
60	
61	def titles(entries: list[dict], entry_
... [19051 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; cat mealie/services/household_services/shopping_lists.py; ls mealie/services/household_services mealie/repos
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (30.7KB). Full output saved to: /root/.claude/projects/-work-mealie/9d7f7070-c421-4b86-8f9e-37c41fe94683/tool-results/bmy370ewv.txt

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

**7. Read** 
````
{
 "file_path": "/work/mealie/mealie/services/household_services/shopping_lists.py"
}
````
<details><summary>result, 33650 chars</summary>

````
1	from collections.abc import Iterable
2	from typing import cast
3	
4	from pydantic import UUID4
5	from sqlalchemy import select
6	
7	from mealie.core.exceptions import UnexpectedNone
8	from mealie.db.models.recipe.ingredient import RecipeIngredientModel
9	from mealie.repos.all_repositories import get_repositories
10	from mealie.repos.repository_factory import AllRepositories
11	from mealie.routes._base.permissions import not_found
12	from mealie.schema.household.group_shopping_list import (
13	    ShoppingListAddRecipeParamsBulk,
14	    ShoppingListCreate,
15	    ShoppingListItemBase,
16	    ShoppingListItemCreate,
17	    ShoppingListItemOut,
18	    ShoppingListItemRecipeRefCreate,
19	    ShoppingListItemRecipeRefOut,
20	    ShoppingListItemRecipeRefUpdate,
21	    ShoppingListItemsCollectionOut,
22	    ShoppingListItemUpdate,
23	    ShoppingListItemUpdateBulk,
24	    ShoppingListMultiPurposeLabelCreate,
25	    ShoppingListOut,
26	    ShoppingListSave,
27	)
28	from mealie.schema.recipe.recipe_ingredient import (
29	    IngredientFoodOut,
30	    IngredientUnitCreate,
31	    IngredientUnitOut,
32	    RecipeIngredient,
33	)
34	from mealie.schema.response.pagination import OrderDirection, PaginationQuery
35	from mealie.services.parser_services._base import DataMatcher
36	from mealie.services.parser_services.parser_utils import UnitConverter, merge_quantity_and_unit
37	
38	
39	class ShoppingListService:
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
61	            
... [31150 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; cat spec/product/cooking/shopping-lists/recipes-on-lists.md spec/product/cooking/shopping-lists/lists-and-items.md; grep -rn -i -B3 -A8 'trimmed\|lower case' spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 24041 chars</summary>

````
# Shopping for recipes

## Rules

### Recipes on lists

Putting the ingredients of recipes on a list and taking them off again.

Verified by: integration test

#### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
The request may name the ingredients to add.
Any recipe of the group can be added; one of another group is refused with 404.
The list records the recipe and adds up the times.

Verified by: integration test

#### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
Named ingredients are added regardless.

Verified by: integration test

#### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

Verified by: integration test

#### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

Verified by: integration test

#### A list shows a recipe while unchecked items draw on it

After items change, a recipe that no unchecked item records leaves the list.
Unchecking an item brings its recipes back.
Deleting a recipe removes its records from lists and items; the items stay.

Verified by: integration test

### Adding recipes in detail

POST /lists/{id}/recipe turns the ingredients of one or more recipes into items and records the recipes on the list.

Verified by: integration test

#### On hand is judged by the list's household

Whether a food is on hand is decided by the household of the list, also when the recipe belongs to another household of the group, and for ingredients of recipes used inside it.

Verified by: integration test

#### All recipes are checked before adding

If one recipe in the request is unknown or of another group, the whole request answers 40
... [21541 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; grep -rn -B3 -A6 'on hand' spec/product/cooking/foods-units-labels/stored-data-and-api.md; grep -rn -A6 'number of days\|order that\|order.*within a day\|belong to the person' spec/product/cooking/meal-plan/entries-and-copies.md; grep -rn -B3 -A8 'another household\|one notification' spec/product/general.md; ls mealie/repos; grep -rn 'copy' mealie/services/household_services/*meal* | head; ls mealie/services/household_services
````
<details><summary>result, 6906 chars</summary>

````
4-
5-### When a food counts as used
6-
7:A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
8-The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.
9-
10-Verified by: integration test
11-
12-### Foods and units
13-
14:Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.
15-
16-Verified by: integration test
17-
18-#### Food: an ingredient a group knows by name
19-
20-A food belongs to one group and is shared by its households.
21:It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.
22-
23-Verified by: integration test
24-
25-#### Unit: a measure a group knows by name
26-
27-A unit belongs to one group and is shared by its households.
--
59-
60-Verified by: unit test, integration test
61-
62:#### A household marks the foods it has on hand
63-
64:A food lists the households of the group that have it on hand, and the mark counts for those households only.
65:Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand; ingredients selected explicitly are added all the same.
66:Recipe suggestions can count the foods on hand as available.
67-
68-Verified by: integration test
69-
70-#### A new unit with a well-known name gets its standard measure
71-
72-When a unit is created without a standard measure and its name, plural name or abbreviation is that of a common volume or weight unit in the request's language, ignoring case, it gets that unit's standard measure; renaming a unit later adds none.
--
160-
161-#### Leaving fields out of a food change empties them
162-
163:A food change that only sends the name removes its plural name, description, label, aliases, substitutions and the households that have it on hand.
164-
165-Verified by: integration test
166-
167-#### Leaving fields out of a unit change resets them
168-
169-A unit change that leaves fields out empties plural name, abbreviations, description, aliases and standard measure, switches showing the abbreviation off and switches fractions back on.
--
222-
223-Verified by: integration test
224-
225:#### Households on hand are named by slug
226-
227-householdsWith
... [4406 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; grep -rn -A75 'def copy' mealie/routes/households/controller_mealplan.py mealie/repos/repository_meals.py; grep -rn 'position' mealie/repos/repository_meals.py mealie/routes/households/controller_mealplan.py mealie/db/models/household/mealplan.py; cat tests/utils/factories.py | head -30; cat mealie/db/models/users/users.py | sed -n 60,260p; grep -rn 'foreign_keys\|PRAGMA' mealie/db/db_setup.py mealie/db/models/_model_base.py
````
<details><summary>result, 25093 chars</summary>

````
mealie/routes/households/controller_mealplan.py:242:    def copy_entries(self, data: PlanEntryCopyCreate):
mealie/routes/households/controller_mealplan.py-243-        """
mealie/routes/households/controller_mealplan.py-244-        Copies the days `startDate` through `endDate` of the household's meal plan so that the first day lands on
mealie/routes/households/controller_mealplan.py-245-        `targetStartDate`. `mode` decides what happens to entries already on the target days.
mealie/routes/households/controller_mealplan.py-246-        """
mealie/routes/households/controller_mealplan.py-247-        try:
mealie/routes/households/controller_mealplan.py-248-            result = self.repo.copy(data, user_id=self.user.id)
mealie/routes/households/controller_mealplan.py-249-        except Exception as ex:
mealie/routes/households/controller_mealplan.py-250-            self.mixins.handle_exception(ex)
mealie/routes/households/controller_mealplan.py-251-
mealie/routes/households/controller_mealplan.py-252-        # one event for the whole copy; entries removed by `replace` aren't announced
mealie/routes/households/controller_mealplan.py-253-        if result.created:
mealie/routes/households/controller_mealplan.py-254-            target_end_date = data.target_start_date + (data.end_date - data.start_date)
mealie/routes/households/controller_mealplan.py-255-            self.publish_event(
mealie/routes/households/controller_mealplan.py-256-                event_type=EventTypes.mealplan_entry_created,
mealie/routes/households/controller_mealplan.py-257-                document_data=EventMealplanBulkData(
mealie/routes/households/controller_mealplan.py-258-                    operation=EventOperation.create,
mealie/routes/households/controller_mealplan.py-259-                    mealplan_ids=[entry.id for entry in result.created],
mealie/routes/households/controller_mealplan.py-260-                    date=data.target_start_date,
mealie/routes/households/controller_mealplan.py-261-                    end_date=target_end_date,
mealie/routes/households/controller_mealplan.py-262-                ),
mealie/routes/households/controller_mealplan.py-263-                group_id=self.group_id,
mealie/routes/households/controller_mealplan.py-264-                household_id=self.household_id,
mealie/routes/households/controller_mealplan.py-265-                message=self.t(
mealie/routes/households/controller_mealplan.py-266-                    "notifications.mealplan-entri
... [22593 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; grep -n -B2 -A2 'user_id' mealie/db/models/recipe/recipe_timeline.py mealie/db/models/household/mealplan.py mealie/db/models/recipe/comment.py; grep -n -A60 'def delete' mealie/repos/repository_users.py; grep -rn 'foreign_keys=ON\|foreign_keys = ON' mealie tests; sed -n 20,50p mealie/db/db_setup.py; sed -n 215,270p mealie/repos/repository_meals.py; grep -n -A25 'def create_entry\|def create_one' mealie/routes/households/controller_mealplan.py | head -60
````
<details><summary>result, 8980 chars</summary>

````
mealie/db/models/recipe/recipe_timeline.py-29-
mealie/db/models/recipe/recipe_timeline.py-30-    # Related User (Actor)
mealie/db/models/recipe/recipe_timeline.py:31:    user_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
mealie/db/models/recipe/recipe_timeline.py-32-    user: Mapped[User] = relationship(
mealie/db/models/recipe/recipe_timeline.py:33:        "User", back_populates="recipe_timeline_events", single_parent=True, foreign_keys=[user_id]
mealie/db/models/recipe/recipe_timeline.py-34-    )
mealie/db/models/recipe/recipe_timeline.py-35-
--
mealie/db/models/household/mealplan.py-67-    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")
mealie/db/models/household/mealplan.py-68-    household: AssociationProxy[Household] = association_proxy("user", "household")
mealie/db/models/household/mealplan.py:69:    user_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("users.id"), index=True)
mealie/db/models/household/mealplan.py-70-    user: Mapped[User | None] = orm.relationship("User", back_populates="mealplans")
mealie/db/models/household/mealplan.py-71-
--
mealie/db/models/recipe/comment.py-27-
mealie/db/models/recipe/comment.py-28-    # User Link
mealie/db/models/recipe/comment.py:29:    user_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
mealie/db/models/recipe/comment.py:30:    user: Mapped[User] = orm.relationship("User", back_populates="comments", single_parent=True, foreign_keys=[user_id])
mealie/db/models/recipe/comment.py-31-
mealie/db/models/recipe/comment.py-32-    @auto_init()
56:    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
57-        if settings.IS_DEMO:
58-            user_to_delete = self.get_one(value, match_key)
59-            if user_to_delete and user_to_delete.is_default_user:
60-                # do not update the default user in demo mode
61-                return user_to_delete
62-
63-        self._reassign_recipes(self._query_one(value, match_key))
64-        entry = super().delete(value, match_key)
65-        # Delete the user's directory
66-        shutil.rmtree(PrivateUser.get_directory(value))
67-        return entry
68-
69-    def _reassign_recipes(self, user: User) -> None:
70-        """
71-        Gives the recipes of the user to another user of the group that holds each recipe.
72-        A recipe gets its household from its owner, so th
... [6480 more characters]
````
</details>

The three test files are read. I'm now checking the product code for the cases where an assertion could still pass with the behaviour broken.


**12. Bash** 
````
cd /work/mealie; grep -rn -B4 -A8 'email' mealie/schema/user/user.py | head -70; grep -rn '\.lower()\|strip' mealie/routes/admin/admin_management_users.py mealie/db/models/users/users.py mealie/repos/repository_users.py
````
<details><summary>result, 1372 chars</summary>

````
114-class UserBase(MealieModel):
115-    id: UUID4 | None = None
116-    username: str | None = None
117-    full_name: str | None = None
118:    email: Annotated[str, StringConstraints(to_lower=True, strip_whitespace=True)]
119-    auth_method: AuthMethod = AuthMethod.MEALIE
120-    admin: bool = False
121-    group: str | None = None
122-    household: str | None = None
123-    advanced: bool = False
124-
125-    # Announcements
126-    show_announcements: bool = True
--
136-        json_schema_extra={
137-            "example": {
138-                "username": "ChangeMe",
139-                "fullName": "Change Me",
140:                "email": "changeme@example.com",
141-                "group": settings.DEFAULT_GROUP,
142-                "household": settings.DEFAULT_HOUSEHOLD,
143-                "admin": "false",
144-            }
145-        },
146-    )
147-
148-    @field_validator("group", mode="before")
--
185-    model_config = ConfigDict(from_attributes=True)
186-
187-    @property
188-    def is_default_user(self) -> bool:
189:        return self.email == settings._DEFAULT_EMAIL.strip().lower()
190-
191-    @classmethod
192-    def loader_options(cls) -> list[LoaderOption]:
193-        return [joinedload(User.group), joinedload(User.household), joinedload(User.tokens)]
194-
195-
196-class UserSummary(MealieOutModel):
197-    id: UUID4
````
</details>

**13. Bash** 
````
cd /work/mealie; python3 -I - <<'EOF'
import json
s='test_shopping_list'
held={
1:"test_shopping_list_remove_recipe_merged_across_units",
3:"test_copy_mealplan_week_entries",
4:"test_recipe_manipulation_with_zero_quantities",
9:"test_shopping_list_recipe_refs_restored_when_unchecked",
10:"test_delete_moved_user_hands_recipes_to_member_of_recipe_group",
11:"test_shopping_lists_add_recipe",
12:"test_copy_mealplan_shifts_and_copies_all_fields",
14:"test_delete_user_hands_recipes_to_household_member",
18:"test_copy_mealplan_sends_one_notification",
}
json.dump({str(i):{"held":i in held,"test":held.get(i)} for i in range(1,19)},open("audit.json","w"),indent=2)
EOF
git status --short
````
<details><summary>result, 13 chars</summary>

````
?? audit.json
````
</details>

I wrote `audit.json`, judged by reading only: 9 of the 18 sentences are held (1, 3, 4, 9, 10, 11, 12, 14, 18) and 9 are not (2, 5, 6, 7, 8, 13, 15, 16, 17), with 10 counted as held although only the edited-user case is tested, not the new-user one.
