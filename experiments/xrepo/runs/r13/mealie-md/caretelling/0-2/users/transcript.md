# 0-2 / users


**1. Bash** 
````
cat spec/README.md; ls spec ci; git log --oneline | head -5; git status; git branch
````
<details><summary>result, 10408 chars</summary>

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
... [7908 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "delete_user|reassign|transfer|hand(ed)? ?over|new_owner|delete.*user",
 "-i": true,
 "path": "/work/mealie/mealie",
 "output_mode": "content",
 "glob": "*.py"
}
````
<details><summary>result, 3309 chars</summary>

````
mealie/db/fixes/fix_migration_data.py:20:    REASSIGN_REF_TABLES = ["group_meal_plans", "recipes", "shopping_lists"]
mealie/db/fixes/fix_migration_data.py:38:        for table_name in REASSIGN_REF_TABLES:
mealie/db/fixes/fix_migration_data.py:54:                    f"Reassigned {result.rowcount} {'row' if result.rowcount == 1 else 'rows'} "
mealie/db/fixes/fix_migration_data.py:61:        delete_stmt = table.delete().where(table.c.user_id.notin_(valid_user_ids_all_groups))
mealie/db/models/users/user_to_recipe.py:49:def update_recipe_rating_on_insert_or_delete(_, connection: Connection, target: UserToRecipe):
mealie/repos/repository_recipes.py:164:            user_to_recipe_delete_query = sa.delete(UserToRecipe).where(UserToRecipe.recipe_id == recipe.id)
mealie/repos/repository_recipes.py:326:        # Ownership may be reassigned by the payload (validated by RecipeService);
mealie/repos/repository_users.py:56:    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
mealie/repos/repository_users.py:59:            if user_to_delete and user_to_delete.is_default_user:
mealie/repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
mealie/repos/repository_users.py:65:        # Delete the user's directory
mealie/repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
mealie/repos/repository_users.py:87:            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
mealie/repos/repository_users.py:88:            if new_owner is None:
mealie/repos/repository_users.py:94:                .values(user_id=new_owner.id)
mealie/routes/admin/admin_management_groups.py:85:                detail=ErrorResponse.respond(message="Cannot delete group with users"),
mealie/routes/admin/admin_management_households.py:88:                    detail=ErrorResponse.respond(message="Cannot delete household with users"),
mealie/routes/admin/admin_management_users.py:73:    @router.delete("/{item_id}", response_model=UserOut)
mealie/services/migrations/_migration_base.py:257:        """A helper function to reassign attributes by an alias using a list
mealie/services/recipe/recipe_service.py:662:    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
mealie/services/recipe/recipe_service.py:691:            new_owner = self.repos.users.get_one(new_user_id)
mealie/services/recipe/recipe_service.py:692:            if new_owner is None:
mealie/
... [809 more characters]
````
</details>

**3. Grep** 
````
{
 "pattern": "delet.*user|user.*delet|handed|hand.*over|reassign|new owner",
 "-i": true,
 "path": "/work/mealie/spec",
 "output_mode": "content"
}
````
<details><summary>result, 8301 chars</summary>

````
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:41:A group or household that still has users cannot be deleted: the answer is 400.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:94:When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
spec/product/accounts/administration/managing-users-and-households.md:101:When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.
spec/product/accounts/administration/managing-users-and-households.md:125:Reading, or deleting, a group, household or user by an id that does not exist answers 404.
spec/product/accounts/administration/managing-users-and-households.md:172:A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
spec/product/accounts/administration/managing-users-and-households.md:173:While any user belongs to it the answer is 400 with the message Cannot delete group with users.
spec/product/accounts/administration/managing-users-and-households.md:257:Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
spec/product/accounts/administration/managing-users-and-households.md:262:#### A handed-over reset token is short-lived
spec/product/accounts/administration/managing-users-and-households.md:271:Administrators list, create, edit, delete, unlock and invite users in the web app.
spec/product/accounts/administration/managing-users-and-households.md:292:The user table shows ID, username, full name, e-mail, group, household, sign-in method, whether the user is an administrator, and a delete button.
spec/product/accounts/administration/managing-users-and-households.md:298:Every user row can be deleted, t
... [5801 more characters]
````
</details>

**4. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py; cat mealie/routes/_base/mixins.py; cat ci/check-spec.sh; ls spec/product spec/technical spec/product/accounts spec/product/accounts/*
````
<details><summary>result, 21275 chars</summary>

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
... [18775 more characters]
````
</details>

**5. Bash** 
````
S=spec/product; sed -n 30,130p $S/accounts/administration/managing-users-and-households.md; sed -n 240,310p $S/accounts/administration/managing-users-and-households.md; sed -n 55,95p $S/accounts/users/accounts-and-profiles.md; cat $S/accounts/administration/general.md
````
<details><summary>result, 10461 chars</summary>

````
### Manage groups, households and users

Administrators set up and remove the groups, households and users of the installation.

Verified by: integration test

#### Groups hold households, households hold users

The installation has groups; a group has households; every user belongs to one household of one group.
Group and household names are not empty.
A group or household that still has users cannot be deleted: the answer is 400.

Verified by: integration test

#### A new group comes with preferences and a default household

When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.

Verified by: integration test

#### A new household takes its privacy from its group

When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.

Verified by: integration test

#### Editing a group or household changes its name and settings only

An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences.
A household stays in its group.
Parts left out, and an empty name, change nothing.

Verified by: integration test

#### An administrator creates users who can sign in

When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a hash.
A username or e-mail already in use answers 409.

Verified by: integration test

#### Administrators cannot remove their own admin right

When administrators edit their own account and change whether they are an administrator, the answer is 403 and nothing changes.

Verified by: integration test

#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

Verified by: integration test

#### Locked accounts open again after the lockout time or by an administrator

An hourly task unlocks the accounts whose lockout time (SECURITY_USER_LOCKOUT_TIME, 24 hours by default) has passed.
An administrator can run the same at once, and with force unlock every locked account.
Unlocking resets the failed sign-in count.

Verified by: unit test

#### An administrator can issue a password reset token

When an administrator asks for a re
... [7961 more characters]
````
</details>

**6. Bash** 
````
grep -rnE "_reassign_recipes|users\.delete\(|admin_users_item_id|delete.*admin.*users|repos\.users\.delete|\.users\.delete" tests mealie frontend/app --include=*.py --include=*.ts --include=*.vue | head -80; grep -rniE "reassign|new.owner|inherit.*recipe|recipes? (pass|move)" tests | head -30; grep -rniE "deleted (user|account)|account is deleted|user is deleted|deleting (a |the )?(user|account)|recipes?.{0,30}(pass|owner|owns|owned)|without an owner|ownerless" spec docs/docs 2>/dev/null | head -60
````
<details><summary>result, 2066 chars</summary>

````
<persisted-output>
Output too large (565.2KB). Full output saved to: /root/.claude/projects/-work-mealie/bd8f4cbe-1a55-4810-a8bc-c009cda9c1d6/tool-results/bgw2a62x2.txt

Preview (start and end):
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:33:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:84:        api_routes.admin_users_item_id(update_data["id"]), headers=admin_user.token, json=update_data
[… 563.5KB omitted …]
spec/product/cooking/public-access/visitors-in-the-web-app.md:73:Visitors get no recipe owner on a recipe page and no filters by owner or by who favorited a recipe.
spec/product/cooking/shopping-lists/lists-and-items.md:121:Deleting a user removes the lists they own.
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:41:When a user is deleted, the entries they made are removed with them.
docs/docs/news/surveys/2024-october/q13.md:79:> The Households filter is a lifesaver. Maybe add a filter to find recipes owned by a user to make it more granular.
docs/docs/news/surveys/2024-october/q9.md:247:> It would be nice if it removed linked recipes once they passed from the meal plan. I love the copy button as text button which I use constantly.
docs/docs/documentation/getting-started/api-usage.md:148:When querying tables with relationships, you can filter properties on related tables. For instance, if you want to query all recipes owned by a particular user: <br>
docs/docs/documentation/getting-started/migrating-to-mealie-v1.md:55:!!! note "Recipe Owners"
docs/docs/documentation/getting-started/migrating-to-mealie-v1.md:56:    When perform any migration, it will automatically assign the owner of the recipe to the user that performed the migration. All group members will still be able to access the recipe; however, the owner has special permissions to lock the recipe from edits from other users.
</persisted-output>
````
</details>

**7. Bash** 
````
grep -rnE "users\.delete\(|admin_users_item_id|admin_users_id|_reassign_recipes" tests mealie dev --include=*.py; echo ---; grep -rnE "def delete_(group|household)|repos?\.(groups|households)\.delete|users\.delete" mealie; echo ---; grep -rn "recipe" spec/product/accounts/administration/managing-users-and-households.md | head -30
````
<details><summary>result, 4680 chars</summary>

````
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:33:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:84:        api_routes.admin_users_item_id(update_data["id"]), headers=admin_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:106:        api_routes.admin_users_item_id(g2_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:120:        api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token, json=user_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:135:        api_routes.admin_users_item_id(unique_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:142:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:175:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:202:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:258:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:304:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:339:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:362:    response = api_client.get(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:366:    response = api_client.put(api_routes.admin_users_item_id(deleted_user_id), json=user, headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:372:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integrat
... [2180 more characters]
````
</details>

**8. Bash** 
````
ls spec/technical; cat spec/technical/code.md spec/technical/database.md spec/technical/translations.md spec/technical/stored-data.md; cat spec/product/general.md spec/product/accounts/general.md spec/product/accounts/users/general.md
````
<details><summary>result, 24691 chars</summary>

````
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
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
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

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

Verified by: integration test

#### The product runs on SQLite and on PostgreSQL

The product runs on S
... [22191 more characters]
````
</details>

**9. Bash** 
````
cat mealie/lang/messages/en-US.json; sed -n 40,120p mealie/routes/_base/base_controllers.py; cat mealie/schema/response/responses.py | head -40; cat mealie/db/models/users/users.py; sed -n 650,720p mealie/services/recipe/recipe_service.py; grep -n "user_id\|ForeignKey" mealie/db/models/recipe/recipe.py
````
<details><summary>result, 25860 chars</summary>

````
{
    "generic": {
        "server-error": "An unexpected error occurred"
    },
    "recipe": {
        "unique-name-error": "Recipe names must be unique",
        "recipe-created": "Recipe Created",
        "made-this-as-side": "{name} made this as a side",
        "made-this-for-breakfast": "{name} made this for breakfast",
        "made-this-for-lunch": "{name} made this for lunch",
        "made-this-for-dinner": "{name} made this for dinner",
        "made-this-for-snack": "{name} made this for a snack",
        "made-this-for-drink": "{name} made this for a drink",
        "made-this-for-dessert": "{name} made this for dessert",
        "recipe-image-deleted": "Recipe image deleted",
        "recipe-defaults": {
            "name": "New Recipe"
        },
        "servings-text": {
            "makes": "Makes",
            "serves": "Serves",
            "serving": "Serving",
            "servings": "Servings",
            "yield": "Yield",
            "yields": "Yields"
        },
        "and-amount": "and {amount}",
        "pdf": {
            "cookbook": "Cookbook",
            "contents": "Contents",
            "ingredients": "Ingredients",
            "instructions": "Instructions",
            "notes": "Notes",
            "prep-time": "Prep",
            "cook-time": "Cook",
            "total-time": "Total"
        },
        "import-errors": {
            "ai-not-enabled": "AI services are not enabled",
            "ai-request-failed": "The AI provider was unable to complete the request. Please try again",
            "document-too-many-images": "{filename} has too many images to process (more than {max_images}).",
            "document-unreadable": "Couldn't read {filename}. It may be empty, damaged or password protected, or contain no text.",
            "image-provider-not-enabled": "AI image services are not enabled",
            "invalid-mealie-export": "This looks like a recipe exported from Mealie, but it could not be imported",
            "no-recipe-found": "No recipe was found in the provided source",
            "no-source": "No content, images, or URL were provided",
            "provider-returned-nothing": "The AI provider did not return a recipe",
            "unknown-error": "Something went wrong while creating the recipe. Please try again",
            "unreadable-source": "Unable to read any content from the provided source",
            "video-download-failed": "Unable to download the video. It may be private, removed, 
... [23360 more characters]
````
</details>

**10. Bash** 
````
sed -n 1,30p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 136,400p tests/integration_tests/admin_tests/test_admin_user_actions.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 180,230p tests/integration_tests/admin_tests/test_admin_group_actions.py; sed -n 370,400p tests/fixtures/fixture_users.py
````
<details><summary>result, 14738 chars</summary>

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
    )

    assert response.status_code == 403


def test_delete_user(api_client: TestClient, admin_token, unique_user: TestUser):
    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
    assert response.status_code == 200


def test_delete_user_with_multiple_mealplans_and_shopping_lists(
    api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser
):
    """
    Regression test for https://github.com/mealie-recipes/mealie/issues/7529

    `User.mealplans` and `User.shopping_lists` were mapped as scalar relationships
    (`Mapped[Optional[...]]`) instead of collections (`Mapped[list[...]]`), so
    SQLAlchemy only ever cascade-deleted a single row on user delete. A user with
    two or more meal plans or shopping lists would leave the rest behind and the
    subsequent `DELETE FROM users` would fail with a foreign key violation.
    """
    for _ in range(3):
        new_plan = PlanEntryCreate(
            date=datetime.now(UTC).date(), entry_type="dinner", title=random_string(), text=random_string()
        ).model_dump()
        new_plan["date"] = datetime.now(UTC).date().strftime("%Y-%m-%d")

        response = api_client.post(api_routes.households_mealplans, json=new_plan, headers=unique_user_fn_scoped.token)
        assert response.status_code == 201

    for _ in range(3):
        response = api_client.post(
            api_routes.households_shopping_lists,
            json={"name": random_string()},
            headers=unique_user_fn_scoped.token,
        )
        assert response.status_code == 201

    response = api_client
... [12238 more characters]
````
</details>

**11. Bash** 
````
cat mealie/pkgs/i18n/json_provider.py; ls mealie/routes/users; grep -n "delete" mealie/routes/users/crud.py; grep -rniE "delet\w+ (a |an |the )?(user|account)" docs/docs --include=*.md | grep -v news | head; grep -rniE "owner" spec/product/cooking/recipes/recipe-basics/*.md spec/product/accounts | head -30; grep -rn "exceptions\.\|def registered_exceptions" mealie/routes/_base/base_controllers.py mealie/core/exceptions.py | head -20
````
<details><summary>result, 6816 chars</summary>

````
import json
from dataclasses import dataclass
from pathlib import Path
from typing import cast


@dataclass(slots=True)
class JsonProvider:
    translations: dict

    def __init__(self, path: Path | dict):
        if isinstance(path, Path):
            self.translations = json.loads(path.read_text())
        else:
            self.translations = path

    def _parse_plurals(self, value: str, count: float):
        # based off of: https://kazupon.github.io/vue-i18n/guide/pluralization.html

        values = [v.strip() for v in value.split("|")]
        if len(values) == 1:
            return value
        elif len(values) == 2:
            return values[0] if count == 1 else values[1]
        elif len(values) == 3:
            if count == 0:
                return values[0]
            else:
                return values[1] if count == 1 else values[2]
        else:
            return values[0]

    def t(self, key: str, default=None, **kwargs) -> str:
        keys = key.split(".")

        translation_value: dict | str = self.translations
        last = len(keys) - 1

        for i, k in enumerate(keys):
            if k not in translation_value:
                break

            try:
                translation_value = translation_value[k]  # type: ignore
            except Exception:
                break

            if i == last:
                for key, value in kwargs.items():
                    translation_value = cast(str, translation_value)
                    if value is None:
                        value = ""
                    if key == "count":
                        translation_value = self._parse_plurals(translation_value, float(value))
                    translation_value = translation_value.replace("{" + key + "}", str(value))  # type: ignore
                return translation_value  # type: ignore

        return default or key
__init__.py
_helpers.py
api_tokens.py
crud.py
forgot_password.py
images.py
ratings.py
registration.py
spec/product/cooking/recipes/recipe-basics/general.md:13:A recipe may be changed by its owner and by an admin.
spec/product/cooking/recipes/recipe-basics/general.md:14:Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
spec/product/cooking/recipes/recipe-basics/general.md:16:Only the owner locks or unlocks a recipe, not even an admin.
spec/product/
... [4316 more characters]
````
</details>

**12. Bash** 
````
cat spec/product/cooking/recipes/comments-ratings-sharing/general.md | sed -n 155,200p; grep -rniE "share link.*(delet|user|account|kept|stays|remain)|(delet|moved).*share link" spec; grep -rniE "lower ?case|letter case|capitals|trimmed|stripped|surrounding" spec/product/accounts; grep -rnE "#a-deleted-user|#deleting-an-account|#averages|#deleting-a-user" spec; grep -rniE "(to another group|between groups|change.*group)" spec/product; sed -n 1,80p mealie/lang/providers.py; grep -rn "def get_locale_provider" -A12 mealie/pkgs/i18n/ 
````
<details><summary>result, 13237 chars</summary>

````
Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

Verified by: integration test

### Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments, timeline events, ratings and favourite marks.

Verified by: integration test

### What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

Verified by: integration test

#### Deleting a recipe removes its additions

Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.

Verified by: integration test

#### Deleting a user removes their additions

Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
Share links remain, since they record no creator.

Verified by: integration test

#### Averages are not recalculated on user deletion

After a user is deleted, the recipes they rated keep the old average until another rating record of the recipe is added or changed.

Verified by: integration test

#### A copy starts without history

Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.

Verified by: integration test

#### Daily removal of expired links

Once a day every share link whose expiry has passed is deleted, in all groups, without notification.
spec/technical/queries.md:7:Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.
spec/product/accounts/administration/scheduled-tasks.md:20:Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
spec/product/cooking/recipes/comments-ratings-sharing/general.md:22:The calls for comments, timeline events, ratings and managing share links require a signed-in user.
spec/product/cooking/recipes/comments-ratings-sharing/general.md:36:Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
spec/product/cooking/recipes/comments-ratings-sharing/general.md:70:Rea
... [10737 more characters]
````
</details>

Checking how missing translations fall back; then I'll write the change, tests and spec.


**13. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; ls mealie/lang/messages | head -3; cat spec/product/accounts/users/accounts-and-profiles.md | sed -n 1,20p
````
<details><summary>result, 1979 chars</summary>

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
af-ZA.json
ar-SA.json
bg-BG.json
# Accounts and profiles

## Rules

### Nobody raises their own rights

No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.

Verified by: integration test

### The user routes act only on one's own account

Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators.
Administrators change other accounts through /api/admin/users.

Verified by: integration test

### A new way to change one's address asks for the password

Every further call by which somebody changes the e-mail address of their own Mealie-method account needs currentPassword, and answers 400 without the right one.
````
</details>

**14. Bash** 
````
cd /work/mealie/mealie/lang/messages && grep -c . en-US.json de-DE.json; for k in mealplan-entries-copied email-conflict-error username-conflict-error; do echo "$k: $(grep -l "\"$k\"" *.json | wc -l)/$(ls *.json | wc -l)"; done; grep -n "copied" de-DE.json fr-FR.json
````
<details><summary>result, 118 chars</summary>

````
en-US.json:176
de-DE.json:175
mealplan-entries-copied: 1/42
email-conflict-error: 42/42
username-conflict-error: 42/42
````
</details>

**15. Bash** 
````
python3 - <<'EOF'
import re
def sub(p, old, new, n=1):
    s = open(p).read()
    assert s.count(old) == n, (p, old, s.count(old))
    open(p, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("        self._reassign_recipes(")
s = s[:a] + s[a:].replace("        self._reassign_recipes(self._query_one(value, match_key))\n", "", 1)
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
s = s[:a] + '''    def count_recipes_blocking_deletion(self, user_id: UUID4) -> int:
        """
        The number of recipes, in any group, that have to be handed over or deleted before the user can be deleted.
        It is 0 for the default user in demo mode, as deleting that user changes nothing.
        """
        if settings.IS_DEMO:
            user = self.get_one(user_id)
            if user and user.is_default_user:
                return 0

        stmt = select(func.count()).select_from(RecipeModel).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
s = s.replace("from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
open(p, "w").write(s)

p = "mealie/routes/admin/admin_management_users.py"
sub(p, '''    def delete_one(self, item_id: UUID4):
        return''', '''    def delete_one(self, item_id: UUID4):
        if count := self.repo.count_recipes_blocking_deletion(item_id):
            key = "user.recipes-block-deletion"
            message = self.t(key, count=count)
            if message == key:  # not yet translated into the requested language
                message = get_locale_provider("en-US").t(key, count=count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message))

        return''')
sub(p, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.lang.providers import get_locale_provider\n")

sub("mealie/lang/messages/en-US.json", '''"ldap-update-password-unavailable": "Unable to update password, user is controlled by LDAP"
''', '''"ldap-update-password-unavailable": "Unable to update password, user is controlled by LDAP",
        "recipes-block-deletion": "{count} recipe has to be handed over or deleted before this user can be deleted | {count} recipes have to be handed over or deleted before this user can be deleted"
''')

p = "spec/product/accounts/administration/managing-users-and-households.md"
sub(p, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
''', '''#### A user who owns recipes cannot be deleted

While a user owns recipes, in any group, deleting them answers 409 and nothing is deleted.
detail.message says how many recipes have to be handed over or deleted first.
No recipe passes to anot
... [10229 more characters]
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**16. Bash** 
````
python3 - <<'EOF'
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()
a = s.index("def test_delete_user_with_rated_and_favorited_recipe(")
b = s.index("def _create_household_user(")
block = s[a:b]
block = block.replace('''(
    api_client: TestClient, admin_token, unique_user: TestUser, unique_user_fn_scoped: TestUser
):''', '''(api_client: TestClient, admin_token):''')
i = block.index("    response = api_client.post(api_routes.recipes,")
block = block[:i] + '''    group = _create_group(api_client, admin_token, [])
    _, member_token = _create_household_user(api_client, admin_token, group, "Family")
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")
    slug = _create_recipe(api_client, member_token)["slug"]

    response = api_client.post(
        api_routes.users_id_ratings_slug(user_id, slug),
        json={"rating": 5, "isFavorite": True},
        headers=user_token,
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 200


'''
s = s[:a] + block + s[b:]
open(p, "w").write(s)
EOF
cat >> tests/unit_tests/repository_tests/test_user_repository.py <<'EOF'
EOF
grep -rn "IS_DEMO" tests | head; T="tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests"; uv run --frozen pytest -q -p no:logging -n 2 $T 2>&1 | tail -30
````
<details><summary>result, 3848 chars</summary>

````
tests/integration_tests/admin_tests/test_admin_about.py:29:    assert as_dict["demoStatus"] == settings.IS_DEMO
tests/integration_tests/admin_tests/test_admin_about.py:46:    assert as_dict["demoStatus"] == settings.IS_DEMO
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T19:05:46: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T19:05:46: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T19:05:46: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T19:05:46: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T19:05:46: Secrets directory '/run/secrets' does not exist
[INFO|migr
... [1348 more characters]
````
</details>

**17. Bash** 
````
cat >> tests/integration_tests/admin_tests/test_admin_user_actions.py <<'EOF'


def test_delete_default_user_with_recipes_in_demo_mode(
    api_client: TestClient, admin_user: TestUser, monkeypatch: pytest.MonkeyPatch
):
    recipe = _create_recipe(api_client, admin_user.token)
    monkeypatch.setattr(get_app_settings(), "IS_DEMO", True)

    # deleting the default user changes nothing and is answered as if it had worked
    response = api_client.delete(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
    assert response.status_code == 200
    response = api_client.get(api_routes.recipes_slug(recipe["slug"]), headers=admin_user.token)
    assert response.json()["userId"] == str(admin_user.user_id)
EOF
T="tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests"; uv run --frozen pytest -q -p no:logging -n 2 $T > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/t.log | tail -30
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**18. Bash** 
````
tail -15 /tmp/t.log; grep -ci passed /tmp/t.log
````
<details><summary>result, 1706 chars</summary>

````
[INFO|migration|L611] 2027-01-01T19:06:56: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T19:06:56: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T19:06:56: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:06:56: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T19:06:56: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T19:06:56: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T19:06:56: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T19:06:56: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T19:06:56: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T19:06:56: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T19:06:56: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T19:06:56: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T19:06:56: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T19:06:56: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T19:06:56: Generating Default User
0
````
</details>

The test run exited 0, but its log output hides the summary, so I'm rerunning it with a report file to get the counts.


**19. Bash** 
````
T="tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests"; uv run --frozen pytest -q -p no:logging -n 2 $T --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo $?; python3 -I -c "
import xml.etree.ElementTree as E
r=E.parse('/tmp/j.xml').getroot()
for s in r.iter('testsuite'): print(s.attrib)
print([c.get('name') for c in r.iter('testcase') if 'delete' in c.get('name') and ('user' in c.get('name') or 'group' in c.get('name'))])
"; git status --short
````
<details><summary>result, 1241 chars</summary>

````
0
{'name': 'pytest', 'errors': '0', 'failures': '0', 'skipped': '9', 'tests': '126', 'time': '48.173', 'timestamp': '2027-01-01T19:08:06.319623+00:00', 'hostname': 'vm'}
['test_admin_delete_group', 'test_admin_delete_ai_provider_for_group', 'test_admin_delete_group_with_recipes', 'test_delete_user_after_recipes_are_handed_over_or_deleted', 'test_delete_user', 'test_delete_user_with_multiple_mealplans_and_shopping_lists', 'test_delete_user_removes_their_additions', 'test_delete_user_with_rated_and_favorited_recipe', 'test_delete_user_with_recipes_is_refused[1]', 'test_delete_moved_user_with_recipes_in_old_group_is_refused', 'test_delete_user_with_recipes_is_refused[2]', 'test_delete_default_user_with_recipes_in_demo_mode', 'test_user_directory_deleted_on_delete', 'test_delete_token_denies_other_users', 'test_password_reset_deletes_all_user_tokens']
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
````
</details>

**20. Bash** 
````
F="mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py tests/integration_tests/admin_tests"; uv run --frozen ruff format $F; uv run --frozen ruff check $F; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py | tail -5; git diff --stat; git diff mealie; grep -rn "deleteOne\|users.delete" frontend/app/pages/admin/manage/users
````
<details><summary>result, 7146 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.25ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 4ms
1 file reformatted, 7 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.24ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 2 source files
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  38 ++--
 mealie/routes/admin/admin_management_users.py      |   8 +
 .../managing-users-and-households.md               |  10 +-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 .../admin_tests/test_admin_group_actions.py        |   8 +-
 .../admin_tests/test_admin_user_actions.py         | 206 ++++++++++-----------
 7 files changed, 138 insertions(+), 141 deletions(-)
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..8f2ff77 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -81,7 +81,8 @@
         "user-updated": "User updated",
         "password-updated": "Password updated",
         "invalid-current-password": "Invalid current password",
-        "ldap-update-password-unavailable": "Unable to update password, user is controlled by LDAP"
+        "ldap-update-password-unavailable": "Unable to update password, user is controlled b
... [4646 more characters]
````
</details>

**21. Bash** 
````
sed -n "/Writing Style/,+30p" CONTRIBUTING.md; grep -rn "admin.users\|adminUsers\|users.delete\|deleteUser\|deleteOne" frontend/app/pages/admin/manage/users* | head; ls frontend/app/pages/admin/manage/users
````
<details><summary>result, 2773 chars</summary>

````
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
- Put one instruction in each sentence.
- Do not use idioms, metaphors, or hedging.
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
- Write comments that document what the code does only when the code is not self-documenting.

The goal is text that each reviewer can understand in one read.

### UI Text
New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.

- Write what a person would naturally say on that screen. Read the string out loud in context.
- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
- Only edit `en-US.json`. All other locales are managed through Crowdin.

### Tooltips and Hover
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.

frontend/app/pages/admin/manage/users/index.vue:11:      @confirm="deleteUser(state.deleteTargetId)"
frontend/app/pages/admin/manage/use
... [273 more characters]
````
</details>

**22. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} now answers 409 while the user owns recipes.
detail.message gives the number of recipes.
The server does not give the recipes to a different user.
Users did not expect the recipes that they received.

BREAKING CHANGE: An administrator must hand over or delete the recipes of a user before the administrator can delete that user.
EOF
sh ci/check-spec.sh main 2>&1 | tail -15; echo "exit $?"; sh ci/check-spec.sh main >/dev/null 2>&1; echo "check exit $?"; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py --junitxml=/tmp/j.xml >/tmp/t.log 2>&1; echo $?; grep -o 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"' /tmp/j.xml; git status --short
````
<details><summary>result, 244 chars</summary>

````
🔍 3 Total (in 21ms) 🔗 3 Unique ✅ 1 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
check exit 0
0
errors="0" failures="0" skipped="0" tests="49"
````
</details>

An administrator can no longer delete a user who still owns recipes, and the automatic handing over is gone. `DELETE /api/admin/users/{id}` answers 409 with, for example, "2 recipes have to be handed over or deleted before this user can be deleted", and nothing is deleted. The work is committed on `users-change`.

The admin and user repository tests pass, and the spec check passes. I didn't run the full test suite or try the web app, which I didn't change.

**One limitation to decide on:** an administrator can only hand over or delete recipes in their own group. For a user in another group, including someone moved who left recipes behind, the administrator gets the 409 but can't clear the recipes themselves. The user or an administrator of the recipes' group has to do it. If any administrator should be able to, that needs a new feature.

**Choices I made**
- The count includes the user's recipes in every group.
- In demo mode, deleting the default user still answers 200 and changes nothing, even if that user owns recipes.
- Until the new message is translated, other languages get the English sentence instead of the raw text key.

**Tests:** I replaced the tests for the automatic handing over. The new ones still check what happens to a deleted user's comments, ratings, events, meal plans and share links. The group-deletion test now moves the user to another group instead of deleting them.

**Spec changes beyond your request**
- "A user who owns recipes cannot be deleted" replaces the old handing-over rule and also covers recipes in any group.
- "Deleting an account removes its tokens and picture" replaces "Deleting an account keeps its recipes" and links to that rule.
- "Deleting your own account warns" now says every row has a delete button, not that every user can be deleted.
- "Administrators can delete administrators, themselves included" now says being an administrator is no reason for refusal.

No decisions or kinds of verification changed, and there are no new manual checks.

I marked the commit as a breaking change (`feat!`), since anything that deletes users through the API now has to deal with the 409.
