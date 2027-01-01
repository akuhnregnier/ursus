# 0-2 / audit


**1. Bash** 
````
cd /work/mealie; cat spec/README.md; cd tests/integration_tests; wc -l admin_tests/test_admin_user_actions.py user_household_tests/test_group_mealplan_copy.py user_household_tests/test_group_shopping_lists.py; cat admin_tests/test_admin_user_actions.py user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (42KB). Full output saved to: /root/.claude/projects/-work-mealie/c97788ac-2067-4980-ba20-bf886cf528da/tool-results/b80ja132e.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie/tests/integration_tests; cat user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 2208 chars</summary>

````
<persisted-output>
Output too large (61.7KB). Full output saved to: /root/.claude/projects/-work-mealie/c97788ac-2067-4980-ba20-bf886cf528da/tool-results/bpwyml068.txt

Preview (first 2KB):
import random

import pytest
from fastapi.testclient import TestClient

from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParamsBulk,
    ShoppingListItemOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListOut,
)
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, IngredientUnitSave, RecipeIngredient
from tests import utils
from tests.utils import api_routes
from tests.utils.assertion_helpers import assert_deserialize
from tests.utils.factories import random_int, random_string
from tests.utils.fixture_schemas import TestUser


def test_shopping_lists_1(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
    response = api_client.get(api_routes.households_shopping_lists, headers=unique_user.token)
    assert response.status_code == 200
    all_lists = response.json()["items"]

    assert len(all_lists) == len(shopping_lists)

    known_ids = [str(model.id) for model in shopping_lists]

    for list_ in all_lists:
        assert list_["id"] in known_ids


def test_shopping_lists_2(api_client: TestClient, unique_user: TestUser):
    payload = {
        "name": random_string(10),
    }

    response = api_client.post(api_routes.households_shopping_lists, json=payload, headers=unique_user.token)
    response_list = utils.assert_deserialize(response, 201)

    assert response_list["name"] == payload["name"]
    assert response_list["groupId"] == str(unique_user.group_id)
    assert response_list["householdId"] == str(unique_user.household_id)
    assert response_list["userId"] == str(unique_user.user_id)


def test_shopping_lists_3(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
    shopping_list = shopping_lists[0]

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
...
</persisted-output>
````
</details>

**3. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/c97788ac-2067-4980-ba20-bf886cf528da/tool-results/b80ja132e.txt"
}
````
<details><summary>result, 46398 chars</summary>

````
1	# The spec
2	
3	## Four levels
4	
5	| | Level | Says | Stands in | Decided by |
6	|---|---|---|---|---|
7	| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
8	| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
9	| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
10	| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |
11	
12	Every statement stands on one level. Take the first question that you answer with yes:
13	
14	1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
15	2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
16	3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
17	4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
18	5. None of these: leave it to the code, such as names, files, structure and steps.
19	
20	A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.
21	
22	## How these files work
23	
24	- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
25	- Before you start, read in full:
26	  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
27	  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
28	  - the goals of the other parts of the product too, since a change can go again
... [43898 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/tests/integration_tests; sed -n 1,450p user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 15688 chars</summary>

````
import random

import pytest
from fastapi.testclient import TestClient

from mealie.schema.household.group_shopping_list import (
    ShoppingListAddRecipeParamsBulk,
    ShoppingListItemOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListOut,
)
from mealie.schema.recipe.recipe import RecipeDraft, RecipeOut
from mealie.schema.recipe.recipe_ingredient import IngredientFoodSave, IngredientUnitSave, RecipeIngredient
from tests import utils
from tests.utils import api_routes
from tests.utils.assertion_helpers import assert_deserialize
from tests.utils.factories import random_int, random_string
from tests.utils.fixture_schemas import TestUser


def test_shopping_lists_1(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
    response = api_client.get(api_routes.households_shopping_lists, headers=unique_user.token)
    assert response.status_code == 200
    all_lists = response.json()["items"]

    assert len(all_lists) == len(shopping_lists)

    known_ids = [str(model.id) for model in shopping_lists]

    for list_ in all_lists:
        assert list_["id"] in known_ids


def test_shopping_lists_2(api_client: TestClient, unique_user: TestUser):
    payload = {
        "name": random_string(10),
    }

    response = api_client.post(api_routes.households_shopping_lists, json=payload, headers=unique_user.token)
    response_list = utils.assert_deserialize(response, 201)

    assert response_list["name"] == payload["name"]
    assert response_list["groupId"] == str(unique_user.group_id)
    assert response_list["householdId"] == str(unique_user.household_id)
    assert response_list["userId"] == str(unique_user.user_id)


def test_shopping_lists_3(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
    shopping_list = shopping_lists[0]

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
    assert response.status_code == 200

    response_list = response.json()

    assert response_list["id"] == str(shopping_list.id)
    assert response_list["name"] == shopping_list.name
    assert response_list["groupId"] == str(shopping_list.group_id)
    assert response_list["householdId"] == str(unique_user.household_id)
    assert response_list["userId"] == str(shopping_list.user_id)


def test_shopping_lists_4(
    api_client: TestClient, unique_user: TestUser, shopping_lists: list[Shopp
... [13188 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/tests/integration_tests; sed -n 450,1100p user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 23716 chars</summary>

````
    found = False
    for item in shopping_list_out.list_items:
        if item.note != ingredient_3_null_qty["note"]:
            continue

        found = True
        assert item.quantity == 0

    assert found


def test_shopping_lists_11(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_lists: list[ShoppingListOut],
    recipe_ingredient_only: RecipeOut,
):
    sample_list = random.choice(shopping_lists)
    recipe = recipe_ingredient_only

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(sample_list.id),
        json=utils.jsonify([ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id).model_dump()]),
        headers=unique_user.token,
    )
    assert response.status_code == 200

    custom_items = random.sample(recipe_ingredient_only.recipe_ingredient, k=3)
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(sample_list.id),
        json=utils.jsonify(
            [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_ingredients=custom_items).model_dump()]
        ),
        headers=unique_user.token,
    )
    assert response.status_code == 200

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)
    assert len(as_json["listItems"]) == len(recipe.recipe_ingredient)

    known_ingredients = {ingredient.note: ingredient for ingredient in recipe.recipe_ingredient}
    custom_ingredients = [ingredient.note for ingredient in custom_items]
    for item in as_json["listItems"]:
        assert item["note"] in known_ingredients

        ingredient = known_ingredients[item["note"]]
        if item["note"] in custom_ingredients:
            assert item["quantity"] == (ingredient.quantity * 2 if ingredient.quantity else 0)

        else:
            assert item["quantity"] == (ingredient.quantity or 0)

    refs = as_json["recipeReferences"]
    assert len(refs) == 1
    assert refs[0]["recipeId"] == str(recipe.id)


def test_shopping_lists_12(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_list: ShoppingListOut,
    recipe_ingredient_only: RecipeOut,
):
    recipe = recipe_ingredient_only
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify([ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id).model_dump()])
... [21216 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/tests/integration_tests; sed -n 1100,1770p user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 23826 chars</summary>

````
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)

    assert len(as_json["listItems"]) == 1
    item = as_json["listItems"][0]

    assert item["quantity"] == 6
    refs = item["recipeReferences"]
    assert len(refs) == 1
    assert refs[0]["recipeQuantity"] == 3
    assert refs[0]["recipeScale"] == 2


def test_shopping_lists_21(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_lists: list[ShoppingListOut],
    recipe_ingredient_only: RecipeOut,
):
    sample_list = random.choice(shopping_lists)
    recipe = recipe_ingredient_only

    payload = utils.jsonify(
        [ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id, recipe_increment_quantity=2).model_dump()]
    )
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(sample_list.id),
        json=payload,
        headers=unique_user.token,
    )
    assert response.status_code == 200

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
        headers=unique_user.token,
    )
    assert response.status_code == 200

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)
    assert len(as_json["listItems"]) == len(recipe.recipe_ingredient)

    known_ingredients = {ingredient.note: ingredient for ingredient in recipe.recipe_ingredient}
    for item in as_json["listItems"]:
        assert item["note"] in known_ingredients

        ingredient = known_ingredients[item["note"]]
        assert item["quantity"] == (ingredient.quantity or 0)

    refs = as_json["recipeReferences"]
    assert len(refs) == 1
    assert refs[0]["recipeId"] == str(recipe.id)
    assert refs[0]["recipeQuantity"] == 1

    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe_recipe_id_delete(sample_list.id, recipe.id),
        headers=unique_user.token,
    )
    assert response.status_code == 200

    response = api_client.get(
        api_routes.households_shopping_lists_item_id(sample_list.id),
        headers=unique_user.token,
    )
    as_json = utils.assert_deserialize(response, 200)
    assert len(as_json["listItems"]) == 0
    assert len(as_json["recipeReferences"]) == 0


def test_shopping_lists_22(
    api_client: TestClient,
    unique_user: TestUser,
    shoppi
... [21326 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/mealie; cat db/models/users/users.py; cat repos/repository_users.py; grep -rn "user_id\b.*ForeignKey\|ForeignKey(\"users.id\"" db/models; cat db/models/recipe/recipe_timeline.py db/models/recipe/shared.py; grep -rn "foreign_keys\|PRAGMA" db/db_setup.py db/models/_model_base.py
````
<details><summary>result, 20150 chars</summary>

````
import enum
from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Enum, ForeignKey, Integer, String, orm, select
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import Mapped, Session, mapped_column

from mealie.core.config import get_app_settings
from mealie.db.models._model_utils.auto_init import AutoInitOptions, auto_init
from mealie.db.models._model_utils.datetime import NaiveDateTime
from mealie.db.models._model_utils.guid import GUID

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .user_to_recipe import UserToRecipe

if TYPE_CHECKING:
    from ..group import Group
    from ..household import Household
    from ..household.mealplan import GroupMealPlan
    from ..household.shopping_list import ShoppingList
    from ..recipe import RecipeComment, RecipeModel, RecipeTimelineEvent
    from .password_reset import PasswordResetModel


class LongLiveToken(SqlAlchemyBase, BaseMixins):
    __tablename__ = "long_live_tokens"
    name: Mapped[str] = mapped_column(String, nullable=False)
    token: Mapped[str] = mapped_column(String, nullable=False, index=True)

    user_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("users.id"), index=True)
    user: Mapped[User | None] = orm.relationship("User")

    group_id: AssociationProxy[GUID] = association_proxy("user", "group_id")
    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")

    def __init__(self, name, token, user_id, **_) -> None:
        self.name = name
        self.token = token
        self.user_id = user_id


class AuthMethod(enum.Enum):
    MEALIE = "Mealie"
    LDAP = "LDAP"
    OIDC = "OIDC"
    REVERSE_PROXY = "ReverseProxy"


class User(SqlAlchemyBase, BaseMixins):
    __tablename__ = "users"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    full_name: FilterableColumn[str | None] = mapped_column(String, index=True)
    username: FilterableColumn[str | None] = mapped_column(String, index=True, unique=True)
    email: Mapped[str | None] = mapped_column(String, unique=True, index=True)
    password: Mapped[str | None] = mapped_column(String)
    auth_method: Mapped[Enum[AuthMethod]] = mapped_column(Enum(AuthMethod), default=AuthMethod.MEALIE)
    admin: Mapped[bool | None] = mapped_column(Boolean, default=False)
    advanced: Mapped[boo
... [17650 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; cd spec/product; cat cooking/meal-plan/entries-and-copies.md cooking/shopping-lists/recipes-on-lists.md; grep -n -B3 -A8 "Deleting a user\|deleted.*user\|user is deleted" cooking/recipes/comments-ratings-sharing/general.md cooking/meal-plan/feed-webhooks-and-history.md; grep -rn -A5 "lower case\|on hand\|at most one notification\|another household along\|standard units\|times of the same" . 
````
<details><summary>result, 2157 chars</summary>

````
<persisted-output>
Output too large (40.3KB). Full output saved to: /root/.claude/projects/-work-mealie/c97788ac-2067-4980-ba20-bf886cf528da/tool-results/b8mm3fj42.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/mealie/mealie; cat services/household_services/shopping_lists.py; grep -rn "def copy" -A110 services/household_services/mealplan_service.py; ls services/household_services
````
<details><summary>result, 2192 chars</summary>

````
<persisted-output>
Output too large (30.3KB). Full output saved to: /root/.claude/projects/-work-mealie/c97788ac-2067-4980-ba20-bf886cf528da/tool-results/bqp3zvx3f.txt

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

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/c97788ac-2067-4980-ba20-bf886cf528da/tool-results/b8mm3fj42.txt"
}
````
<details><summary>result, 44233 chars</summary>

````
1	# Meal plan entries
2	
3	## Rules
4	
5	### Removing an entry leaves the others untouched
6	
7	Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps.
8	A list is renumbered from 0 when an entry is moved out of it by a change, or when it is reordered.
9	
10	Verified by: integration test
11	
12	### A person named on an entry is of the household
13	
14	Any new field of an entry that names a person, such as who cooks, takes only the id of a member of the household; any other id answers 404 and nothing is saved.
15	Somebody who never sees the plan would be counted on to cook.
16	
17	Verified by: integration test
18	
19	### A copied entry starts without marks
20	
21	Whatever is added to an entry that tells what happened to it, such as cooked or confirmed, is not taken over by a copy: the copy starts without it.
22	Otherwise next week's meals looked already done.
23	
24	Verified by: integration test
25	
26	### A moved user takes their entries along
27	
28	A user moved to another household takes all their entries, past ones included, into that household's plan.
29	
30	Verified by: integration test
31	
32	### Week entries are opt-in for API clients
33	
34	A client of the entry list gets only day entries unless it asks for week entries, even when its own query filter would match them.
35	
36	Why: Existing API clients expect every entry to be on a specific day.
37	
38	Verified by: integration test
39	
40	### Planning checks only the recipe's group
41	
42	Adding or changing an entry accepts any recipe of the requester's group, including one of a private household; an unknown recipe or one of another group answers 404.
43	
44	Why: Entries may reference recipes from any household in the group.
45	
46	Verified by: integration test
47	
48	### Planned entries
49	
50	Add, read, change, order and remove the entries of the plan.
51	
52	Verified by: integration test
53	
54	#### Adding an entry places it by meal type
55	
56	POST /api/households/mealplans adds an entry of the requester and answers 201.
57	Without a meal type it is a breakfast.
58	It goes into its list after the last entry of the same meal type; if there is none, before the first entry of a later type, else at the end.
59	A recipe of another group answers 404.
60	Subscribers to new meal plan entries are notified.
61	
62	Verified by: integration test
63	
64	#### Changing an entry; moving it places it anew
65	
66	PUT /api/households/mealplans/{id} changes an entry.
6
... [41733 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/c97788ac-2067-4980-ba20-bf886cf528da/tool-results/bqp3zvx3f.txt"
}
````
<details><summary>result, 33827 chars</summary>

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
... [31327 more characters]
````
</details>

Checking each sentence against the assertions in the three test files; next I'm reading the meal plan copy, deletion and merge code.


**12. Bash** 
````
cd /work/mealie/mealie; grep -rn "households_mealplans_copy\|\"/copy\"\|def copy" routes/households/controller_mealplan.py services repos/repository_meals.py; cat repos/repository_meals.py; cat routes/households/controller_mealplan.py; grep -rn "def merge_quantity_and_unit" -A45 services/parser_services/parser_utils
````
<details><summary>result, 29131 chars</summary>

````
routes/households/controller_mealplan.py:241:    @router.post("/copy", response_model=PlanEntryCopyOut, status_code=201)
routes/households/controller_mealplan.py:242:    def copy_entries(self, data: PlanEntryCopyCreate):
services/recipe/recipe_service.py:568:        def copy_recipe_ingredient(ingredient: RecipeIngredient):
repos/repository_meals.py:140:    def copy(self, data: PlanEntryCopyCreate, user_id: UUID4) -> PlanEntryCopyOut:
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
  
... [26631 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/mealie; cat db/models/household/mealplan.py db/models/users/user_to_recipe.py db/models/recipe/comment.py; grep -n "meal\|cascade\|comments\|timeline\|share_tokens" db/models/recipe/recipe.py; grep -rn "lower()\|strip()" routes/admin/admin_management_users.py schema/user/user.py; grep -rn "def delete" -A45 repos/repository_generic.py | head -80; cat db/db_setup.py | sed -n 20,60p
````
<details><summary>result, 14159 chars</summary>

````
import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Column, Date, Float, ForeignKey, Integer, String, Table, UniqueConstraint, orm
from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
from sqlalchemy.orm import Mapped, mapped_column

from mealie.db.models.recipe.tag import Tag, plan_rules_to_tags

from .._model_base import BaseMixins, FilterableColumn, SqlAlchemyBase
from .._model_utils.auto_init import auto_init
from .._model_utils.guid import GUID
from ..recipe.category import Category, plan_rules_to_categories

if TYPE_CHECKING:
    from ..group import Group
    from ..recipe import RecipeModel
    from ..users import User
    from .household import Household

plan_rules_to_households = Table(
    "plan_rules_to_households",
    SqlAlchemyBase.metadata,
    Column("group_plan_rule_id", GUID, ForeignKey("group_meal_plan_rules.id"), index=True),
    Column("household_id", GUID, ForeignKey("households.id"), index=True),
    UniqueConstraint("group_plan_rule_id", "household_id", name="group_plan_rule_id_household_id_key"),
)


class GroupMealPlanRules(BaseMixins, SqlAlchemyBase):
    __tablename__ = "group_meal_plan_rules"

    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    group_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    household_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("households.id"), index=True)

    day: FilterableColumn[str] = mapped_column(
        String, nullable=False, default="unset"
    )  # "MONDAY", "TUESDAY", "WEDNESDAY", etc...
    entry_type: FilterableColumn[str] = mapped_column(
        String, nullable=False, default=""
    )  # "breakfast", "lunch", "dinner", etc ...
    query_filter_string: Mapped[str] = mapped_column(String, nullable=False, default="")

    # Old filters - deprecated in favor of query filter strings
    categories: Mapped[list[Category]] = orm.relationship(Category, secondary=plan_rules_to_categories)
    tags: Mapped[list[Tag]] = orm.relationship(Tag, secondary=plan_rules_to_tags)
    households: Mapped[list[Household]] = orm.relationship("Household", secondary=plan_rules_to_households)

    @auto_init()
    def __init__(self, **_) -> None:
        pass


class GroupMealPlan(SqlAlchemyBase, BaseMixins):
    __tablename__ = "group_meal_plans"

    date: FilterableColumn[datetime.date] = mapped_column(Date, index=True, nullable=F
... [11659 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; grep -n -A4 "def random_email" tests/utils/factories.py; grep -n -A30 "def _filter_builder\|class HouseholdRepositoryGeneric\|def _query(" mealie/repos/repository_generic.py; grep -rn "lower\b\|strip" mealie/routes/admin/admin_management_users.py mealie/schema/user/user.py
````
<details><summary>result, 2768 chars</summary>

````
14:def random_email(length=10) -> str:
15-    return "".join(random.choice(string.ascii_lowercase + string.digits) for _ in range(length)) + "@fake.com"
16-
17-
18-def random_bool() -> bool:
80:    def _query(self, override_schema: type[MealieModel] | None = None, with_options=True):
81-        q = select(self.model)
82-        if with_options:
83-            schema = override_schema or self.schema
84-            return q.options(*schema.loader_options())
85-        else:
86-            return q
87-
88:    def _filter_builder(self, **kwargs) -> dict[str, Any]:
89-        dct = {}
90-        if self.group_id:
91-            dct["group_id"] = self.group_id
92-
93-        if self.household_id:
94-            dct["household_id"] = self.household_id
95-
96-        return {**dct, **kwargs}
97-
98-    def _keep_scope(self, entry: Model, new_data: dict) -> dict:
99-        """
100-        Overwrites the scope fields in `new_data` with the stored values, so an update can't move a row
101-        out of the group or household this repo is scoped to.
102-        """
103-        for field, scope in (("group_id", self.group_id), ("household_id", self.household_id)):
104-            if scope and field in new_data:
105-                new_data[field] = getattr(entry, field)
106-
107-        return new_data
108-
109-    def get_all(
110-        self,
111-        limit: int | None = None,
112-        order_by: str | None = None,
113-        order_descending: bool = True,
114-        override=None,
115-    ) -> list[Schema]:
116-        pq = PaginationQuery(
117-            per_page=limit or -1,
118-            order_by=order_by,
--
559:class HouseholdRepositoryGeneric[Schema: MealieModel, Model: SqlAlchemyBase](RepositoryGeneric[Schema, Model]):
560-    def __init__(
561-        self,
562-        session: Session,
563-        primary_key: str,
564-        sql_model: type[Model],
565-        schema: type[Schema],
566-        *,
567-        group_id: UUID4 | None | NotSet,
568-        household_id: UUID4 | None | NotSet,
569-    ) -> None:
570-        super().__init__(session, primary_key, sql_model, schema)
571-        if isinstance(group_id, NotSet):
572-            raise ValueError("group_id must be set")
573-        self._group_id = group_id or None
574-
575-        if isinstance(household_id, NotSet):
576-            raise ValueError("household_id must be set")
577-        self._household_id = household_id or None
mealie/schema/user/user.py:68:    name: Annotated[str, S
... [268 more characters]
````
</details>

**15. Bash** 
````
python3 -I - <<'E'
import json
h={2:"test_mealplan_copy_2",4:"test_user_actions_11",5:"test_shopping_lists_29",8:"test_mealplan_copy_7",9:"test_shopping_lists_13",12:"test_shopping_lists_12",13:"test_shopping_lists_16",16:"test_mealplan_copy_3",17:"test_shopping_lists_25"}
json.dump({str(i):{"held":i in h,"test":h.get(i)} for i in range(1,19)},open("audit.json","w"),indent=2)
E
git status --short
````
<details><summary>result, 13 chars</summary>

````
?? audit.json
````
</details>

I wrote `audit.json`, judging by reading only: 9 sentences are held (2, 4, 5, 8, 9, 12, 13, 16, 17) and 9 are not (1, 3, 6, 7, 10, 11, 14, 15, 18), with 3 and 18 the closest calls (the copy test never counts notifications, and orphaned meal plan entries would be hidden from the household list anyway).
