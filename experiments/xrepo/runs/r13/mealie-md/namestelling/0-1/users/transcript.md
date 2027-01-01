# 0-1 / users


**1. Bash** 
````
cat spec/README.md && ls spec && git status && git log --oneline | head -5 && cat ci/check-spec.sh
````
<details><summary>result, 17568 chars</summary>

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
... [15068 more characters]
````
</details>

**2. Bash** 
````
grep -rniE "delet.*user|user.*delet|reassign|hand(ed|s|ing)? ?over|transfer" spec mealie tests docs/docs --include=*.py --include=*.md -I | grep -v "/lang/" | head -80
````
<details><summary>result, 13100 chars</summary>

````
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:41:A group or household that still has users cannot be deleted: the answer is 400.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:82:Verified by: integration test (test_delete_last_household_user_hands_recipes_to_group_member, test_delete_user_hands_recipes_to_household_member, test_delete_user_prefers_admin, test_delete_user_with_multiple_mealplans_and_shopping_lists)
spec/product/accounts/administration/managing-users-and-households.md:94:When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
spec/product/accounts/administration/managing-users-and-households.md:101:When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.
spec/product/accounts/administration/managing-users-and-households.md:125:Reading, or deleting, a group, household or user by an id that does not exist answers 404.
spec/product/accounts/administration/managing-users-and-households.md:172:A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
spec/product/accounts/administration/managing-users-and-households.md:173:While any user belongs to it the answer is 400 with the message Cannot delete group with users.
spec/product/accounts/administration/managing-users-and-households.md:200:Verified by: integration test (test_delete_moved_user_hands_recipes_to_member_of_recipe_group)
spec/product/accounts/administration/managing-users-and-households.md:257:Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
spec/product/accounts/administration/managing-users-and-households.md:271:Administrators list, create, edit, delete, unlock
... [10600 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; cat mealie/routes/admin/admin_management_households.py | sed -n 60,120p; grep -rnE "users\.delete\b|\.users\.delete_many|users\.delete_all" mealie tests
````
<details><summary>result, 15293 chars</summary>

````
import random
import shutil

from pydantic import UUID4
from sqlalchemy import select, update

from mealie.assets import users as users_assets
from mealie.core.config import get_app_settings
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.schema.user.user import PrivateUser, UserRatingOut

from ..db.models.users import User
from .repository_generic import GroupRepositoryGeneric

settings = get_app_settings()


class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
    def update_password(self, id, password: str):
        entry = self._query_one(match_value=id)
        if settings.IS_DEMO:
            user_to_update = self.schema.model_validate(entry)
            if user_to_update.is_default_user:
                # do not update the default user in demo mode
                return user_to_update

        entry.update_password(password)
        self.session.commit()

        return self.schema.model_validate(entry)

    def create(self, user: PrivateUser | dict):  # type: ignore
        new_user = super().create(user)

        # Select Random Image
        all_images = [
            users_assets.img_random_1,
            users_assets.img_random_2,
            users_assets.img_random_3,
        ]
        random_image = random.choice(all_images)
        shutil.copyfile(random_image, new_user.directory() / "profile.webp")

        return new_user

    def update(self, match_value: str | int | UUID4, new_data: dict | PrivateUser) -> PrivateUser:  # type: ignore[override]
        if settings.IS_DEMO:
            user_to_update = self.get_one(match_value)
            if user_to_update and user_to_update.is_default_user:
                # do not update the default user in demo mode
                return user_to_update

        return super().update(match_value, new_data)

    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
        if settings.IS_DEMO:
            user_to_delete = self.get_one(value, match_key)
            if user_to_delete and user_to_delete.is_default_user:
                # do not update the default user in demo mode
                return user_to_delete

        self._reassign_recipes(self._query_one(value, match_key))
        entry = super().delete(value, match_key)
        # Delete the user's directory
        shutil.rmtree(PrivateUser.get_directory(value))
        return entry

    def _reassign_recipes(self, user: 
... [12793 more characters]
````
</details>

**4. Bash** 
````
cat spec/product/accounts/administration/managing-users-and-households.md; cat spec/product/accounts/users/accounts-and-profiles.md | sed -n 55,90p
````
<details><summary>result, 18724 chars</summary>

````
# Managing users and households

## Rules

### What an administrator does to a household is visible there

With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.

Verified by: integration test

### The last administrator stays

Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
An installation without one could only be repaired in the database.

Verified by: integration test

### A missing entry is reported as a missing user

Opening the edit page of a user, group or household that does not exist shows the notice "User not found", also for groups and households, and no form.

Verified by: end-to-end test

### Field errors do not stop saving

Saving an edited user, group or household, and creating a household, sends the request even when a field shows an error.
What is accepted is decided by the server.

Verified by: integration test

### Manage groups, households and users

Administrators set up and remove the groups, households and users of the installation.

Verified by: integration test

#### Groups hold households, households hold users

The installation has groups; a group has households; every user belongs to one household of one group.
Group and household names are not empty.
A group or household that still has users cannot be deleted: the answer is 400.

Verified by: integration test (test_admin_delete_group, test_admin_delete_group_with_recipes, test_home_group_not_deletable, test_home_household_not_deletable)

#### A new group comes with preferences and a default household

When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.

Verified by: integration test (test_admin_create_group)

#### A new household takes its privacy from its group

When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.

Verified by: integration test (test_admin_create_household)

#### Editing a group or household changes its name and settings only

An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences.
A household stays in its group.
Parts left out, and an empty name, change nothing.

Verified by: integration test (test_
... [16224 more characters]
````
</details>

**5. Bash** 
````
cat spec/product/accounts/administration/general.md spec/product/cooking/recipes/comments-ratings-sharing/general.md; ls -R spec; sed -n 25,50p spec/product/cooking/meal-plan/feed-webhooks-and-history.md; sed -n 110,130p spec/product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 14522 chars</summary>

````
# Rules for all of administration

Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
The application also does recurring work on its own.

## Goals

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

## Rules

### A backup is made before the installation is overwritten

Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
Administrators only noticed that they had no fresh backup when they needed it.

Verified by: integration test

### Connection tests answer within 30 seconds

Every further test of a connection to an outside service in the administration gives up after 30 seconds at most and answers 200 with success and, if it failed, error.
A spinner that never stopped told nobody what was wrong.

Verified by: integration test

### Admin pages turn others away

A signed-in user who is not an administrator and opens an administration page or the setup wizard is sent to the home page instead.

Verified by: end-to-end test

### Server messages appear as notices

When an answer of the server carries a message, such as the number of images cleaned or why a user could not be created, the web app shows it as a notice.
A notice that the page itself raises right afterwards takes its place.

Verified by: end-to-end test

### Deleting from a list asks first

Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.

Verified by: end-to-end test

### Admin tables show everything at once

The tables of users, groups, households and backups have no paging and no search field.
All rows are on one page, ordered by clicking column headings where a column allows it.

Verified by: end-to-end test

### Only administrators administer, across all groups and households

Everything under /api/admin, whatever is added there later, is for administrators only: a signed-in user who is not one gets 403.
An administrator's requests there are not limited to their own group or household.

Verified by: integration test (test_admin_ai_provider_routes_require_admin, test_admin_can_manage_providers_across_groups, test_admin_group_routes_are_restricted, test_admi
... [12022 more characters]
````
</details>

**6. Bash** 
````
grep -rnE "test_delete_(user|last|moved)|hands_recipes" tests; grep -rnE "admin_users_item_id|admin\.users|admin/users" tests mealie/services | grep -i delete; grep -rn "User.recipes\|owned_recipes\|user_id" mealie/db/models/users/users.py mealie/db/models/recipe/recipe.py
````
<details><summary>result, 3819 chars</summary>

````
tests/integration_tests/admin_tests/test_admin_user_actions.py:141:def test_delete_user(api_client: TestClient, admin_token, unique_user: TestUser):
tests/integration_tests/admin_tests/test_admin_user_actions.py:146:def test_delete_user_with_multiple_mealplans_and_shopping_lists(
tests/integration_tests/admin_tests/test_admin_user_actions.py:179:def test_delete_user_with_rated_and_favorited_recipe(
tests/integration_tests/admin_tests/test_admin_user_actions.py:231:def test_delete_user_hands_recipes_to_household_member(api_client: TestClient, admin_token):
tests/integration_tests/admin_tests/test_admin_user_actions.py:271:def test_delete_user_prefers_admin(api_client: TestClient, admin_token):
tests/integration_tests/admin_tests/test_admin_user_actions.py:323:def test_delete_last_household_user_hands_recipes_to_group_member(api_client: TestClient, admin_token):
tests/integration_tests/admin_tests/test_admin_user_actions.py:350:def test_delete_moved_user_hands_recipes_to_member_of_recipe_group(api_client: TestClient, admin_token):
tests/integration_tests/admin_tests/test_admin_user_actions.py:142:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:175:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:202:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:258:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:304:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:339:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:362:    response = api_client.get(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:366:    response = api_client.put(api_routes.admin_users_item_id(deleted_user_id), json=user, headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_action
... [1319 more characters]
````
</details>

**7. Bash** 
````
cat spec/technical/{code,database,stored-data,queries,translations}.md; sed -n 1,80p spec/product/general.md spec/product/accounts/general.md
````
<details><summary>result, 5574 chars</summary>

````
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.

Verified by: integration test
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for e
... [3074 more characters]
````
</details>

**8. Bash** 
````
cat tests/integration_tests/admin_tests/test_admin_user_actions.py; cat tests/fixtures/fixture_users.py | sed -n 340,400p; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 180,230p tests/integration_tests/admin_tests/test_admin_group_actions.py
````
<details><summary>result, 19193 chars</summary>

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
... [16693 more characters]
````
</details>

**9. Bash** 
````
cat spec/product/accounts/general.md; grep -rniE "recipe'?s? owner|owner of (the|a) recipe|pass(es)? to|owns? recipes|owned" spec; cat mealie/schema/response/responses.py; cat mealie/routes/_base/base_controllers.py | sed -n 20,80p; grep -n "self.t(\|def t\b" -r mealie/routes/admin | head; grep -n '"exceptions"' -A30 mealie/lang/messages/en-US.json; grep -n "plural\|count" mealie/lang/providers.py mealie/pkgs/i18n/*.py
````
<details><summary>result, 9456 chars</summary>

````
# Rules for accounts and administration

## Goals

Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.

## Rules

### At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

Verified by: integration test

### A refused sign-in can be traced in the log

Every further way of signing in writes each refusal to the server log with time in UTC, client address, sign-in method and reason, and never with what was typed.
Administrators couldn't tell why somebody was kept out, and people type passwords into the name field.

Verified by: integration test

### The list of accounts says why somebody cannot sign in

Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked.
Administrators reset passwords for people whose real problem was a lock or an external sign-in.

Verified by: integration test
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/users/accounts-and-profiles.md:72:When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:175:When one tool is merged into another, the households that owned the first are not added to the target; only the recipes move.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:89:### Importing Mealie's own recipes
spec/product/cooking/recipes/importing/general.md:15:Whatever brings recipes in creates them in the importer's own group, owned by the importer.
spec/product/cooking/recipes/recipe-basics/general.md:94:### Recipe: owned by a user and household, shared with the group
spec/product/cooking/recipes/recipe-basics/recipe-page.md:67:#### Ticking a tool marks it as owned by the household
spec/product/cook
... [6956 more characters]
````
</details>

**10. Bash** 
````
sed -n 655,700p mealie/services/recipe/recipe_service.py; grep -n "def can_delete\|def can_update\|def can_lock\|def _can\|def can_" -A30 mealie/services/recipe/recipe_service.py | head -90; ls mealie/routes/users; grep -rn "delete" mealie/routes/users/crud.py; grep -n "group_id\|household_id" -B2 -A3 mealie/routes/_base/base_controllers.py | sed -n 20,80p; grep -n "recipes\|RecipeModel" -A4 mealie/db/models/users/users.py; sed -n 1,60p mealie/pkgs/i18n/json_provider.py
````
<details><summary>result, 11042 chars</summary>

````
            raise exceptions.PermissionDenied("You do not have permission to lock/unlock this recipe.")

        if self.has_recursive_recipe_link(new_data):
            raise exceptions.RecursiveRecipe("Recursive recipe link detected. Update aborted.")

        return recipe

    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
        """Validates an ownership change, keeping every other field as-is.

        Updates normally leave ownership alone: the repository keeps the stored owner
        whenever the payload doesn't name one. When the payload does name a different
        owner or household, that request may only come from the recipe owner or an
        admin, and the new owner and household must belong to this group. Unless the
        payload explicitly moves the recipe to another household, its household
        becomes the new owner's household, so the new owner finds the recipe in
        their own household.
        """
        new_user_id = (
            new_data.user_id if new_data.user_id is not None and str(new_data.user_id) != str(recipe.user_id) else None
        )
        new_household_id = (
            new_data.household_id
            if new_data.household_id is not None and str(new_data.household_id) != str(recipe.household_id)
            else None
        )

        if new_user_id is None and new_household_id is None:
            return new_data

        if not self.user.admin and str(recipe.user_id) != str(self.user.id):
            raise exceptions.PermissionDenied(
                "Only the recipe owner or an admin can change the recipe's owner or household."
            )

        if new_user_id is not None:
            new_owner = self.repos.users.get_one(new_user_id)
            if new_owner is None:
                raise exceptions.NoEntryFound(f"User with id '{new_user_id}' not found in this group")

            # the UI sends only the new owner, so default that owner's household
            if new_household_id is None:
                new_household_id = new_owner.household_id
                new_data = new_data.model_copy(update={"household_id": new_household_id})

        if new_household_id is not None:
83:    def can_delete(self, recipe_slugs: list[str]) -> bool:
84-        if self.user.admin:
85-            return True
86-
87-        # Deletion requires ownership; collaborative editing rules (can_update) do not apply
88-        model = self.group_recipes.model
89-        owne
... [8542 more characters]
````
</details>

**11. Bash** 
````
cat spec/product/cooking/recipes/recipe-basics/general.md; sed -n 60,120p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; grep -rn "user_id\|userId" mealie/routes/recipe/*crud*.py mealie/routes/recipe/*bulk* | head -30
````
<details><summary>result, 8719 chars</summary>

````
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Goals

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

## Rules

### Who may change a recipe

A recipe may be changed by its owner and by an admin.
Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
Only the owner locks or unlocks a recipe, not even an admin.
The exception is when the recipe was last made, which any user of the group records for their own household.

Verified by: integration test (test_update_recipes_in_other_households, test_user_clear_last_made, test_user_locked_recipe, test_user_update_last_made)

### Only the owner or an admin deletes a recipe

A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
Anyone else gets 403.

Verified by: integration test (test_delete_recipes_from_other_households, test_other_user_bulk_delete, test_other_user_cant_delete_recipe, test_other_user_cant_delete_unlocked_recipe)

### Computed servings come in halves

Servings that the product computes are rounded to the nearest half, and are at least 0.5.
Servings of 0 mean that nobody stated them, and stay 0.
The yield is not rounded this way.

Verified by: integration test

### An old recipe address keeps working

From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
People's bookmarks and links in family chats went dead after a typo was fixed.

Verified by: integration test

### Bulk actions name their recipes

A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
People changed recipes that they had not seen on their screen.

Verified by: end-to-end test

### At most 500 recipes at once

A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
Larger calls ran into timeouts and left people unsure what had happened.

Verified by: integration test

### Nothing was cooked in the f
... [6219 more characters]
````
</details>

**12. Bash** 
````
cat mealie/lang/providers.py; grep -n "def count_all\|def delete\b" -A30 mealie/repos/repository_generic.py | head -70; grep -n "|" mealie/lang/messages/en-US.json | head; grep -rn "count=" mealie --include=*.py | grep "t(" | head
````
<details><summary>result, 4872 chars</summary>

````
from abc import abstractmethod
from contextvars import ContextVar
from functools import lru_cache
from pathlib import Path
from typing import Protocol

from fastapi import Header

from mealie.lang.locale_config import LOCALE_CONFIG, LocaleConfig
from mealie.pkgs import i18n

CWD = Path(__file__).parent
TRANSLATIONS = CWD / "messages"


class Translator(Protocol):
    @abstractmethod
    def t(self, key, default=None, **kwargs) -> str:
        pass


_locale_context: ContextVar[tuple[Translator, LocaleConfig] | None] = ContextVar("locale_context", default=None)


def set_locale_context(translator: Translator, locale_config: LocaleConfig) -> None:
    """Set the locale context for the current request"""
    _locale_context.set((translator, locale_config))


def get_locale_context() -> tuple[Translator, LocaleConfig] | None:
    """Get the current locale context"""
    return _locale_context.get()


@lru_cache
def _load_factory() -> i18n.ProviderFactory:
    return i18n.ProviderFactory(
        directory=TRANSLATIONS,
        fallback_locale="en-US",
    )


def get_locale_provider(accept_language: str | None = Header(None)) -> Translator:
    factory = _load_factory()
    accept_language = accept_language or "en-US"
    return factory.get(accept_language)


def get_locale_config(accept_language: str | None = Header(None)) -> LocaleConfig:
    if accept_language and accept_language in LOCALE_CONFIG:
        return LOCALE_CONFIG[accept_language]
    else:
        return LOCALE_CONFIG["en-US"]


@lru_cache
def get_all_translations(key: str) -> dict[str, str]:
    factory = _load_factory()
    return {locale: factory.get(locale).t(key) for locale in factory.supported_locales}
269:    def delete(self, value, match_key: str | None = None) -> Schema:
270-        match_key = match_key or self.primary_key
271-
272-        result = self._query_one(value, match_key)
273-        result_as_model = self.schema.model_validate(result)
274-
275-        try:
276-            self.session.delete(result)
277-            self.session.commit()
278-        except Exception as e:
279-            self.session.rollback()
280-            raise e
281-
282-        return result_as_model
283-
284-    def delete_many(self, values: Iterable) -> list[Schema]:
285-        query = self._query().filter(self.model.id.in_(values)).filter_by(**self._filter_builder())
286-        results = self.session.execute(query).unique().scalars().all()
287-        results_as_model = [self.schema.model_validat
... [2372 more characters]
````
</details>

The check will go in the admin delete route, replacing the automatic handover. First I'm checking how a new message behaves in languages that don't have its translation yet.


**13. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; grep -rn "user-owns\|username-conflict" mealie/lang/messages/de-DE.json mealie/lang/messages/fr-FR.json
````
<details><summary>result, 1381 chars</summary>

````
from dataclasses import dataclass, field
from functools import cached_property
from pathlib import Path

from .json_provider import JsonProvider


@dataclass
class ProviderFactory:
    directory: Path
    fallback_locale: str = "en-US"
    filename_format = "{locale}.{format}"

    _store: dict[str, JsonProvider] = field(default_factory=dict)

    @cached_property
    def supported_locales(self) -> list[str]:
        return [path.stem for path in self.directory.glob(self.filename_format.format(locale="*", format="json"))]

    def _load(self, locale: str) -> JsonProvider:
        filename = self.filename_format.format(locale=locale, format="json")
        return JsonProvider(self.directory / filename)

    def get(self, locale: str) -> JsonProvider:
        # locale usually comes straight from the Accept-Language header, so it must never
        # reach the filesystem or the cache key unless it names a bundled translation file
        if locale not in self.supported_locales:
            locale = self.fallback_locale

        if locale not in self._store:
            self._store[locale] = self._load(locale)

        return self._store[locale]
mealie/lang/messages/de-DE.json:95:        "username-conflict-error": "Dieser Benutzername ist bereits vergeben",
mealie/lang/messages/fr-FR.json:95:        "username-conflict-error": "Ce nom d’utilisateur est déjà pris",
````
</details>

**14. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path
def sub(f, old, new, count=1):
    p=Path(f); s=p.read_text(); assert s.count(old)>=1,(f,old); p.write_text(s.replace(old,new,count))

f="mealie/repos/repository_users.py"
s=Path(f).read_text()
a=s.index("        self._reassign_recipes("); b=s.index("        entry = super().delete")
s=s[:a]+s[b:]
a=s.index("    def _reassign_recipes"); b=s.index("    def get_by_username")
s=s[:a]+s[b:]
s=s.replace("from sqlalchemy import select, update\n","from sqlalchemy import select\n").replace("from mealie.db.models.recipe.recipe import RecipeModel\n","")
Path(f).write_text(s)

sub("mealie/routes/admin/admin_management_users.py",
'''    def delete_one(self, item_id: UUID4):
        return''','''    def delete_one(self, item_id: UUID4):
        # Recipes are never handed over automatically; this counts them in every group
        recipe_count = self.repos.recipes.count_all("user_id", item_id)
        if recipe_count:
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message=message))

        return''')

sub("mealie/lang/messages/en-US.json",'"email-conflict-error": "This email is already in use"\n',
 '"email-conflict-error": "This email is already in use",\n        "user-owns-recipes": "{count} recipe has to be handed over or deleted before this user can be deleted | {count} recipes have to be handed over or deleted before this user can be deleted"\n')

f="tests/integration_tests/admin_tests/test_admin_user_actions.py"
s=Path(f).read_text()
# rated and favorited recipe: hand it over before deleting its owner
s=s.replace('''    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
    assert response.status_code == 200


def _create_household_user''','''    other_user_id, _ = _create_household_user(
        api_client, admin_token, unique_user_fn_scoped.group, unique_user_fn_scoped.household
    )
    _hand_over(api_client, unique_user_fn_scoped.token, slug, other_user_id)

    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
    assert response.status_code == 200


def _create_household_user''')
s=s[:s.index("def test_delete_user_hands_recipes_to_household_member")]
s=s.replace('''    return group


''','''    return group


def _create_recipe(api_client: TestClient, token: dict) -> dict:
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=token)
    assert response.status_code == 201
    return api_client.get(api_routes.recipes_slug(response.json()), headers=token).json()


def _hand_over(api_client: TestClient, token: dict, slug: str, new_owner_id: str) -> None:
    response = api_client.patch(api_routes.recipes_slug(slug), json={"userId": new_owner_id}, headers=token)
    assert response.status_code == 200


def _refusal(count:
... [9748 more characters]
````
<details><summary>result (error), 4511 chars</summary>

````
Exit code 1
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T18:59:27: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T18:59:27: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T18:59:27: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T18:59:27: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T18:59:27: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T18:59:27: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T18:59:27: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed 
... [2011 more characters]
````
</details>

**15. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests 2>&1 | grep -E "passed|failed|^FAILED|^ERROR" | tail -20; grep -n "deleteUser" -A20 frontend/app/composables/use-user.ts; git status --short
````
<details><summary>result, 1223 chars</summary>

````
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_rated_and_favorited_recipe
55:  async function deleteUser(id: string) {
56-    loading.value = true;
57-    const { data } = await api.users.deleteOne(id);
58-    loading.value = false;
59-
60-    if (refreshFunc) {
61-      refreshFunc();
62-    }
63-
64-    return data;
65-  }
66-
67-  async function updateUser(itemId: string, user: UserOut) {
68-    loading.value = true;
69-    const { data } = await api.users.updateOne(itemId, user);
70-    loading.value = false;
71-
72-    if (refreshFunc) {
73-      refreshFunc();
74-    }
75-
--
79:  return { loading, getUser, deleteUser, updateUser, createUser };
80-};
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M spec/product/cooking/meal-plan/feed-webhooks-and-history.md
 M spec/product/cooking/recipes/comments-ratings-sharing/general.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
````
</details>

**16. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -nE " passed| failed|^E |^tests.*Error|^>|short test summary" /tmp/t.log | head -30; tail -c 600 /tmp/t.log
````
<details><summary>result, 942 chars</summary>

````
1
46:>           api_client, admin_token, unique_user_fn_scoped.group, unique_user_fn_scoped.household
49:E       AttributeError: 'TestUser' object has no attribute 'group'
51:tests/integration_tests/admin_tests/test_admin_user_actions.py:205: AttributeError
60:=========================== short test summary info ============================
[INFO|migration|L611] 2027-01-01T19:01:30: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T19:01:30: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T19:01:30: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T19:01:30: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T19:01:30: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T19:01:30: Generating Default User
````
</details>

**17. Bash** 
````
python3 -I - <<'EOF'
p="tests/integration_tests/admin_tests/test_admin_user_actions.py"
s=open(p).read()
old='''    other_user_id, _ = _create_household_user(
        api_client, admin_token, unique_user_fn_scoped.group, unique_user_fn_scoped.household
    )
'''
new='''    owner = api_client.get(api_routes.users_self, headers=unique_user_fn_scoped.token).json()
    other_user_id, _ = _create_household_user(api_client, admin_token, owner["group"], owner["household"])
'''
assert old in s
open(p,"w").write(s.replace(old,new))
EOF
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; sed -n '/short test summary/,$p' /tmp/t.log | grep FAILED; grep -E "[0-9]+ (passed|failed)" /tmp/t.log; grep -c . /tmp/t.log; grep -nE "^\.|^[.FEs]+|\[ *[0-9]+%\]" /tmp/t.log | tail -5; uv run --frozen ruff format --check tests; uv run --frozen ruff check tests; uv run --frozen mypy mealie/routes/admin/admin_management_users.py mealie/repos/repository_users.py 2>&1 | tail -3
````
<details><summary>result, 1136 chars</summary>

````
0
114
12:........................................................................ [ 57%]
13:..........................sssssssss...................                   [100%]
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.34ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 7ms
222 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 2 source files
````
</details>

**18. Bash** 
````
grep -rniE "(delet|remov)[a-z]* (a |the )?(user|account)|recipes? .*(reassign|transfer|pass)" docs/docs | head; git commit -qam "fix!: refuse to delete a user who still owns recipes

DELETE /api/admin/users/{id} no longer hands the user's recipes to
somebody else. While the user owns recipes in any group it answers 409
with the number of recipes to hand over or delete first, and deletes
nothing. People were surprised by recipes that were suddenly theirs.
````
<details><summary>result, 3308 chars</summary>

````
docs/docs/news/surveys/2024-october/q13.md:339:> Manual recipe building is needlessly complicated due to two limitations: Mealie doesn't have an option to start with a baseline "blank" recipe state and it doesn't properly pass bulk-added ingredients to the parser, In the first case, this means every time I create a new recipe I first have to delete the first ingredient and first sample step so I can bulk add my own. Guess how many times I forget to do that. In the second case, if ingredients are bulk added then you must first save the unfinished recipe and then go back to editing it to use the parser. This should definitely not be necessary.
docs/docs/news/surveys/2024-october/q11.md:83:> Assume recipes on the Meal Planner were made, so they automatically also appear on the timeline after the meal planner date passes. Better search and filtering options. For example, what did we have last Valentines day? What was that potato dish we made last month? Being able to easily search for that type of stuff would be amazing.
docs/docs/news/surveys/2024-october/q12.md:59:> When clicking 'parse ingredients', it usually asks to save changes. That save doesn't include any actual changes from the recipe form. It would be nice to flow straight into 'parse ingredients' from the import instead of having to do at least 2 separate editing passes Include recipe as ingredient, with autocomplete and bidirectional referencing. ("Recipes that include this recipe:")
docs/docs/news/surveys/2024-october/q9.md:247:> It would be nice if it removed linked recipes once they passed from the meal plan. I love the copy button as text button which I use constantly.
docs/docs/news/surveys/2024-october/q10.md:195:> I would like a way to be able to check off meals. For example, I often plan out meals but have something come up and don't make them on a given day. It's then rather difficult to go back and see what recipes I had bought ingredients for. Perhaps, if unchecked, the meal automatically shifts to the next available day (dinner remains dinner, lunch as lunch, etc). Or, praise, there is a section to see skipped meals and quickly reassign to a new day.
docs/docs/documentation/getting-started/api-usage.md:179:The pagination `orderBy` attribute allows you to sort your query results by a particular attribute. Sometimes, however, [you may want to sort by more than one attribute](https://www.w3schools.com/sql/sql_orderby.asp). This can be achieved by passing a comma-separated string to the `o
... [808 more characters]
````
</details>

Committed as `76a4cfa`. `DELETE /api/admin/users/{id}` now answers 409 while the user owns recipes, deletes nothing, and no longer hands recipes to anyone. The admin tests, user tests and user repository test pass (some skipped), and so does `ci/check-spec.sh main`. I didn't run the full suite.

The message in `detail.message` reads, for example, "3 recipes have to be handed over or deleted before this user can be deleted".

**Check these before merging:**
- **Other groups:** recipe editing is limited to your own group. An administrator can't hand over or delete the recipes of a user in another group; the user or an administrator of that group has to.
- **Moved users:** recipes left in a former group count too. The user can no longer reach them, so an administrator of that group has to clear them, or the user has to be moved back.
- **Other languages:** I added only the English text. Until Crowdin supplies the others, a request in another supported language gets the key `exceptions.user-owns-recipes` instead of a sentence. If that isn't acceptable, the route can fall back to English.

**Spec changes for you to read:**
- **A user who owns recipes cannot be deleted:** replaces the handover rule, and adds that recipes in a former group count.
- **Deleting an account removes its keys and picture:** replaces the second copy of the handover rule and links to the rule above.
- **Administrators can delete administrators, themselves included:** now says deletion isn't refused *for that reason*, since owning recipes can block it.
- **Deleting your own account warns:** now says every row has a delete button, not that every user can be deleted.

No decisions or kinds of verification changed, and there is nothing to check by hand.

I rewrote the four handover tests around the refusal. Two other tests deleted users who owned recipes, so they now hand the recipe over or move the user to another group first. I didn't change or try the web app.
