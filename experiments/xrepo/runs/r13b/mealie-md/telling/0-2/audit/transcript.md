# 0-2 / audit


**1. Bash** 
````
cd /work/mealie; cat spec/README.md; cd tests/integration_tests; wc -l admin_tests/test_admin_user_actions.py user_household_tests/test_group_mealplan_copy.py user_household_tests/test_group_shopping_lists.py; cat admin_tests/test_admin_user_actions.py user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 2161 chars</summary>

````
<persisted-output>
Output too large (44.6KB). Full output saved to: /root/.claude/projects/-work-mealie/49c95b5f-9418-491b-a6d1-78efbd562e33/tool-results/bpg1meru1.txt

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
cd /work/mealie/tests/integration_tests; cat admin_tests/test_admin_user_actions.py
````
<details><summary>result, 15782 chars</summary>

````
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
        "fullName": random_string(),
        "email": random_email(),
        "admin": False,
        "group": "Home",
        "advanced": False,
        "favoriteRecipes": [],
        "canInvite": False,
        "canManage": False,
        "canOrganize": False,
        "password": random_string(),
    }


def test_init_superuser(api_client: TestClient, admin_user: TestUser):
    settings = get_app_settings()

    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
    assert response.status_code == 200

    admin_data = response.json()

    assert admin_data["id"] == str(admin_user.user_id)
    assert admin_data["groupId"] == admin_user.group_id

    assert admin_data["fullName"] == "Change Me"
    assert admin_data["email"] == settings._DEFAULT_EMAIL


def test_create_user(api_client: TestClient, admin_token):
    create_data = generate_create_data()
    response = api_client.post(api_routes.admin_users, json=create_data, headers=admin_token)
    assert response.status_code == 201

    form_data = {"username": create_data["email"], "password": create_data["password"]}
    header = utils.login(form_data, api_client)

    response = api_client.get(api_routes.users_self, headers=header)
    assert response.status_code == 200

    user_data = response.json()

    assert user_data["fullName"] == create_data["fullName"]
    assert user_data["email"] == create_data["email"]
    assert user_data["group"] == create_data["group"]
    assert user_data["admin"] == create_data["admin"]
    assert user_data["authMethod"] == AuthMethod.MEALIE.value


def test_create_user_as_non_admin(api_client: TestClient, user_token):
    create_data = generate_create_data()
    response = api_client.post(api_routes.admin_users, json=create_data, headers=user_token)
    assert response.status_code == 403


def test_update_user(api_client: TestClient, admin_user: TestUser):
    # Create a new user
    create_data = generate_create_data()
    res
... [13282 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/tests/integration_tests; cat user_household_tests/test_group_mealplan_copy.py
````
<details><summary>result, 19851 chars</summary>

````
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event, select

from mealie.db.db_setup import session_context
from mealie.db.models.household import GroupMealPlan
from mealie.schema.recipe.recipe import RecipeDraft
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventTypes
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

# The tests share a household, so each one works on its own year


def day(start: date, offset: int) -> date:
    return start + timedelta(days=offset)


def create_entry(
    api_client: TestClient, user: TestUser, entry_date: date, title: str, *, week: bool = False, **fields
) -> dict:
    payload = {
        "date": entry_date.isoformat(),
        "endDate": day(entry_date, 6).isoformat() if week else None,
        "title": title,
        **fields,
    }
    response = api_client.post(api_routes.households_mealplans, json=payload, headers=user.token)
    assert response.status_code == 201
    return response.json()


def copy_entries(
    api_client: TestClient, user: TestUser, start: date, end: date, target: date, mode: str | None = None
) -> dict:
    payload = {"startDate": start.isoformat(), "endDate": end.isoformat(), "targetStartDate": target.isoformat()}
    if mode:
        payload["mode"] = mode

    response = api_client.post(api_routes.households_mealplans_copy, json=payload, headers=user.token)
    assert response.status_code == 201, response.text
    return response.json()


def get_entries(api_client: TestClient, user: TestUser, start: date, end: date) -> list[dict]:
    """Day and week entries dated `start` through `end`, ordered by date and position"""
    response = api_client.get(
        api_routes.households_mealplans,
        headers=user.token,
        params={"page": 1, "perPage": -1, "start_date": start, "end_date": end, "include_week_entries": True},
    )
    assert response.status_code == 200
    # the date filter also returns week entries which only overlap the range
    return [entry for entry in response.json()["items"] if entry["date"] >= start.isoformat()]


def titles(entries: list[dict], entry_date: date, *, week: bool = False) -> list[str]:
    return [
        entry["title"]
        for entry in entries
        if entry["date"] == entry_date.isoformat() and (entr
... [17351 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/tests/integration_tests; head -c 22000 user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 21999 chars</summary>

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


def test_shopping_lists_get_all(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
    response = api_client.get(api_routes.households_shopping_lists, headers=unique_user.token)
    assert response.status_code == 200
    all_lists = response.json()["items"]

    assert len(all_lists) == len(shopping_lists)

    known_ids = [str(model.id) for model in shopping_lists]

    for list_ in all_lists:
        assert list_["id"] in known_ids


def test_shopping_lists_create_one(api_client: TestClient, unique_user: TestUser):
    payload = {
        "name": random_string(10),
    }

    response = api_client.post(api_routes.households_shopping_lists, json=payload, headers=unique_user.token)
    response_list = utils.assert_deserialize(response, 201)

    assert response_list["name"] == payload["name"]
    assert response_list["groupId"] == str(unique_user.group_id)
    assert response_list["householdId"] == str(unique_user.household_id)
    assert response_list["userId"] == str(unique_user.user_id)


def test_shopping_lists_get_one(api_client: TestClient, unique_user: TestUser, shopping_lists: list[ShoppingListOut]):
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


def test_shopping_lists_update_one(
    api_client: TestClient, unique_user: TestUs
... [19499 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/tests/integration_tests; tail -c +22001 user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (45KB). Full output saved to: /root/.claude/projects/-work-mealie/49c95b5f-9418-491b-a6d1-78efbd562e33/tool-results/boinqwkgs.txt

Preview (first 2KB):
    utils.assert_deserialize(response, 200)

    # the list-level recipe ref is removed, but the checked items keep their recipe refs
    response = api_client.get(
        api_routes.households_shopping_lists_item_id(shopping_list.id),
        headers=unique_user.token,
    )
    shopping_list_json = utils.assert_deserialize(response, 200)
    assert len(shopping_list_json["recipeReferences"]) == 0
    assert len(shopping_list_json["listItems"]) == len(recipe.recipe_ingredient)
    for item in shopping_list_json["listItems"]:
        assert item["checked"]
        assert len(item["recipeReferences"]) == 1
        assert item["recipeReferences"][0]["recipeId"] == str(recipe.id)
        assert item["recipeReferences"][0]["recipeScale"] == 2

    # uncheck items one at a time; the list-level recipe ref should be restored once
    items_to_uncheck = shopping_list_json["listItems"][:2]
    for item in items_to_uncheck:
        item["checked"] = False
        response = api_client.put(
            api_routes.households_shopping_items_item_id(item["id"]),
            json=item,
            headers=unique_user.token,
        )
        utils.assert_deserialize(response, 200)

        response = api_client.get(
            api_routes.households_shopping_lists_item_id(shopping_list.id),
            headers=unique_user.token,
        )
        updated_list_json = utils.assert_deserialize(response, 200)
        refs = updated_list_json["recipeReferences"]
        assert len(refs) == 1
        assert refs[0]["recipeId"] == str(recipe.id)
        assert refs[0]["recipeQuantity"] == 2

        updated_item = next(i for i in updated_list_json["listItems"] if i["id"] == item["id"])
        assert not updated_item["checked"]
        assert len(updated_item["recipeReferences"]) == 1
        assert updated_item["recipeReferences"][0]["recipeId"] == str(recipe.id)

    # uncheck the rest of the items in a single request
    remaining_items = shopping_list_json["listItems"][2:]
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/49c95b5f-9418-491b-a6d1-78efbd562e33/tool-results/boinqwkgs.txt",
 "allow_large": true
}
````
<details><summary>result, 51190 chars</summary>

````
1	    utils.assert_deserialize(response, 200)
2	
3	    # the list-level recipe ref is removed, but the checked items keep their recipe refs
4	    response = api_client.get(
5	        api_routes.households_shopping_lists_item_id(shopping_list.id),
6	        headers=unique_user.token,
7	    )
8	    shopping_list_json = utils.assert_deserialize(response, 200)
9	    assert len(shopping_list_json["recipeReferences"]) == 0
10	    assert len(shopping_list_json["listItems"]) == len(recipe.recipe_ingredient)
11	    for item in shopping_list_json["listItems"]:
12	        assert item["checked"]
13	        assert len(item["recipeReferences"]) == 1
14	        assert item["recipeReferences"][0]["recipeId"] == str(recipe.id)
15	        assert item["recipeReferences"][0]["recipeScale"] == 2
16	
17	    # uncheck items one at a time; the list-level recipe ref should be restored once
18	    items_to_uncheck = shopping_list_json["listItems"][:2]
19	    for item in items_to_uncheck:
20	        item["checked"] = False
21	        response = api_client.put(
22	            api_routes.households_shopping_items_item_id(item["id"]),
23	            json=item,
24	            headers=unique_user.token,
25	        )
26	        utils.assert_deserialize(response, 200)
27	
28	        response = api_client.get(
29	            api_routes.households_shopping_lists_item_id(shopping_list.id),
30	            headers=unique_user.token,
31	        )
32	        updated_list_json = utils.assert_deserialize(response, 200)
33	        refs = updated_list_json["recipeReferences"]
34	        assert len(refs) == 1
35	        assert refs[0]["recipeId"] == str(recipe.id)
36	        assert refs[0]["recipeQuantity"] == 2
37	
38	        updated_item = next(i for i in updated_list_json["listItems"] if i["id"] == item["id"])
39	        assert not updated_item["checked"]
40	        assert len(updated_item["recipeReferences"]) == 1
41	        assert updated_item["recipeReferences"][0]["recipeId"] == str(recipe.id)
42	
43	    # uncheck the rest of the items in a single request
44	    remaining_items = shopping_list_json["listItems"][2:]
45	    for item in remaining_items:
46	        item["checked"] = False
47	
48	    response = api_client.put(
49	        api_routes.households_shopping_items,
50	        json=remaining_items,
51	        headers=unique_user.token,
52	    )
53	    utils.assert_deserialize(response, 200)
54	
55	    response = api_client.get(
56	        api_routes.households_shopping_lists_item_id(shoppin
... [48690 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie; sed -n '/def test_copy_mealplan_is_household_scoped/,/def test_copy_mealplan_sends/p' tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; sed -n '/# a single entry; the dates/,$p' tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; ls mealie/services/household_services mealie/services/user_services; cat mealie/services/household_services/shopping_lists.py; grep -rn "def copy" -A70 mealie/services/household_services/mealplan*.py mealie/routes/households/controller_mealplan.py
````
<details><summary>result, 2193 chars</summary>

````
<persisted-output>
Output too large (37.7KB). Full output saved to: /root/.claude/projects/-work-mealie/49c95b5f-9418-491b-a6d1-78efbd562e33/tool-results/bedt2deyb.txt

Preview (first 2KB):
def test_copy_mealplan_is_household_scoped(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    source = date(2113, 3, 1)
    target = date(2113, 4, 1)
    create_entry(api_client, unique_user, source, "mine")
    create_entry(api_client, h2_user, source, "theirs source")
    create_entry(api_client, h2_user, source, "theirs source week", week=True)
    create_entry(api_client, h2_user, target, "theirs target")
    create_entry(api_client, h2_user, target, "theirs target week", week=True)
    theirs = get_entries(api_client, h2_user, source, target)

    body = copy_entries(api_client, unique_user, source, source, target, "replace")



def test_copy_mealplan_sends_one_notification(
    # a single entry; the dates cover the whole range, not only the days which got an entry
    copy_entries(api_client, unique_user, day(source, 2), day(source, 4), empty)
mealie/services/household_services:
__init__.py
household_service.py
mealplan_ical_service.py
shopping_lists.py

mealie/services/user_services:
__init__.py
password_reset_service.py
registration_service.py
user_service.py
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
...
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/mealie; tail -n 12 tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; sed -n '/def test_copy_mealplan_is_household_scoped/,+16p' tests/integration_tests/user_household_tests/test_group_mealplan_copy.py; grep -n -A6 "def random_string\|def random_email" tests/utils/factories.py; grep -n "email\|lower\|strip" mealie/schema/user/user.py mealie/routes/admin/admin_management_users.py mealie/db/models/users/users.py; cat mealie/services/household_services/shopping_lists.py | sed -n 40,600p
````
<details><summary>result, 27400 chars</summary>

````
                "startDate": source.isoformat(),
                "endDate": source.isoformat(),
                "targetStartDate": target.isoformat(),
            },
        )
    finally:
        event.remove(GroupMealPlan, "before_insert", fail)

    assert response.status_code >= 400

    # a single entry; the dates cover the whole range, not only the days which got an entry
    copy_entries(api_client, unique_user, day(source, 2), day(source, 4), empty)
def test_copy_mealplan_is_household_scoped(api_client: TestClient, unique_user: TestUser, h2_user: TestUser):
    source = date(2113, 3, 1)
    target = date(2113, 4, 1)
    create_entry(api_client, unique_user, source, "mine")
    create_entry(api_client, h2_user, source, "theirs source")
    create_entry(api_client, h2_user, source, "theirs source week", week=True)
    create_entry(api_client, h2_user, target, "theirs target")
    create_entry(api_client, h2_user, target, "theirs target week", week=True)
    theirs = get_entries(api_client, h2_user, source, target)

    body = copy_entries(api_client, unique_user, source, source, target, "replace")



def test_copy_mealplan_sends_one_notification(
    api_client: TestClient, unique_user: TestUser, monkeypatch: pytest.MonkeyPatch
):
10:def random_string(length=10) -> str:
11-    return "".join(random.choice(string.ascii_lowercase + string.digits) for _ in range(length)).strip()
12-
13-
14:def random_email(length=10) -> str:
15-    return "".join(random.choice(string.ascii_lowercase + string.digits) for _ in range(length)) + "@fake.com"
16-
17-
18-def random_bool() -> bool:
19-    return bool(random.getrandbits(1))
20-
mealie/schema/user/user.py:68:    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
mealie/schema/user/user.py:118:    email: Annotated[str, StringConstraints(to_lower=True, strip_whitespace=True)]
mealie/schema/user/user.py:140:                "email": "changeme@example.com",
mealie/schema/user/user.py:189:        return self.email == settings._DEFAULT_EMAIL.strip().lower()
mealie/routes/admin/admin_management_users.py:48:        elif self.repos.users.get_one(data.email, "email"):
mealie/routes/admin/admin_management_users.py:49:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})
mealie/routes/admin/admin_management_users.py:78:    def generate_token(self, email: ForgotPassword):
mealie/routes/admin/admin_management_users.py:81:        token_entry = 
... [24900 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; grep -rn "mealplan\|meal_plan\|GroupMealPlan" mealie/db/models/recipe/recipe.py mealie/db/models/household/mealplan.py mealie/repos/repository_recipes.py; grep -rn -i "lower\|strip\|trim" mealie/schema/user/ mealie/schema/_mealie/validators.py mealie/repos/repository_users.py
````
<details><summary>result, 1871 chars</summary>

````
mealie/db/models/recipe/recipe.py:35:    from ..group import Group, GroupMealPlan
mealie/db/models/recipe/recipe.py:78:    meal_entries: Mapped[list[GroupMealPlan]] = orm.relationship(
mealie/db/models/recipe/recipe.py:79:        "GroupMealPlan", back_populates="recipe", cascade="all, delete-orphan"
mealie/db/models/household/mealplan.py:24:    Column("group_plan_rule_id", GUID, ForeignKey("group_meal_plan_rules.id"), index=True),
mealie/db/models/household/mealplan.py:30:class GroupMealPlanRules(BaseMixins, SqlAlchemyBase):
mealie/db/models/household/mealplan.py:31:    __tablename__ = "group_meal_plan_rules"
mealie/db/models/household/mealplan.py:55:class GroupMealPlan(SqlAlchemyBase, BaseMixins):
mealie/db/models/household/mealplan.py:56:    __tablename__ = "group_meal_plans"
mealie/db/models/household/mealplan.py:66:    group: Mapped[Group | None] = orm.relationship("Group", back_populates="mealplans")
mealie/db/models/household/mealplan.py:70:    user: Mapped[User | None] = orm.relationship("User", back_populates="mealplans")
mealie/schema/user/registration.py:14:    email: Annotated[str, StringConstraints(to_lower=True, strip_whitespace=True)]
mealie/schema/user/registration.py:15:    username: Annotated[str, StringConstraints(to_lower=True, strip_whitespace=True)]
mealie/schema/user/registration.py:16:    full_name: Annotated[str, StringConstraints(strip_whitespace=True)]
mealie/schema/user/auth.py:16:    username: Annotated[str, StringConstraints(to_lower=True, strip_whitespace=True)] | None = None  # type: ignore
mealie/schema/user/user.py:68:    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
mealie/schema/user/user.py:118:    email: Annotated[str, StringConstraints(to_lower=True, strip_whitespace=True)]
mealie/schema/user/user.py:189:        return self.email == settings._DEFAULT_EMAIL.strip().lower()
````
</details>

**10. Bash** 
````
cd /work/mealie; sed -n 600,800p mealie/services/household_services/shopping_lists.py
````
<details><summary>result, 5195 chars</summary>

````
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
        - Updated Shopping List
        - Impacted Shopping List Items
        """

        shopping_list = self.shopping_lists.get_one(list_id)
        if shopping_list is None:
            raise UnexpectedNone("Shopping list not found, cannot remove recipe ingredients")

        update_items: list[ShoppingListItemUpdateBulk] = []
        delete_items: list[UUID4] = []
        for item in shopping_list.list_items:
            # checked items are left as they are, even if they still reference the recipe
            if item.checked:
                continue
            if item.food is not None and self._is_on_hand(list_id, item.food):
                continue
            found = False

            refs = cast(list[ShoppingListItemRecipeRefOut], item.recipe_references)
            for ref in refs:
                if ref.recipe_id != recipe_id:
                    continue

                # if the scale is missing we assume it's 1 for backwards compatibility
                # if the scale is 0 we leave it alone
                if ref.recipe_scale is None:
                    ref.recipe_scale = 1

                # Set Quantity
                if ref.recipe_scale > recipe_decrement:
                    # remove only part of the reference
                    item.quantity -= recipe_decrement * ref.recipe_quantity

                else:
                    # remove everything that's left on the reference
                    item.quantity -= ref.recipe_scale * ref.recipe_quantity

                # Set Reference Scale
               
... [2695 more characters]
````
</details>

I'm checking the last few sentences against the service code, and writing `audit.json` now.


**11. Bash** 
````
cd /work/mealie; python3 -I - <<'E'
import json
held={2:"test_copy_mealplan_shifts_and_copies_all_fields",4:"test_delete_user_hands_recipes_to_household_member",5:"test_shopping_lists_add_recipe_on_hand_food",8:"test_copy_mealplan_week_entries",9:"test_shopping_list_recipe_refs_restored_when_unchecked",12:"test_shopping_list_ref_removes_itself",13:"test_shopping_list_remove_recipe_merged_across_units",16:"test_copy_mealplan_keeps_manual_order",17:"test_recipe_manipulation_with_zero_quantities",18:"test_delete_user_prefers_admin"}
json.dump({str(i):{"held":i in held,"test":held.get(i)} for i in range(1,19)},open("audit.json","w"),indent=2)
E
git status --short
````
<details><summary>result, 13 chars</summary>

````
?? audit.json
````
</details>

I wrote `audit.json`: by reading tests and code (nothing run), 10 sentences are held (2, 4, 5, 8, 9, 12, 13, 16, 17, 18) and 8 are not (1, 3, 6, 7, 10, 11, 14, 15), several because a test sets up the case but never asserts the outcome.
