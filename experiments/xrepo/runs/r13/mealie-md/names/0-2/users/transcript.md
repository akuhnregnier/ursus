# 0-2 / users


**1. Bash** 
````
cat spec/README.md && ls spec spec/* ci && git status && git log --oneline | head -5
````
<details><summary>result, 10295 chars</summary>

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
... [7795 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "(?i)delet\\w*.{0,60}user|transfer|reassign|new_owner|hand(ed|ing)? ?over",
 "path": "/work/mealie/mealie",
 "glob": "*.py",
 "output_mode": "content"
}
````
<details><summary>result, 3186 chars</summary>

````
mealie/db/fixes/fix_migration_data.py:20:    REASSIGN_REF_TABLES = ["group_meal_plans", "recipes", "shopping_lists"]
mealie/db/fixes/fix_migration_data.py:38:        for table_name in REASSIGN_REF_TABLES:
mealie/db/fixes/fix_migration_data.py:54:                    f"Reassigned {result.rowcount} {'row' if result.rowcount == 1 else 'rows'} "
mealie/db/fixes/fix_migration_data.py:61:        delete_stmt = table.delete().where(table.c.user_id.notin_(valid_user_ids_all_groups))
mealie/db/models/users/user_to_recipe.py:49:def update_recipe_rating_on_insert_or_delete(_, connection: Connection, target: UserToRecipe):
mealie/repos/repository_recipes.py:164:            user_to_recipe_delete_query = sa.delete(UserToRecipe).where(UserToRecipe.recipe_id == recipe.id)
mealie/repos/repository_recipes.py:326:        # Ownership may be reassigned by the payload (validated by RecipeService);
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
mealie/services/recipe/recipe_service.py:697:                new_household_id = new_owner.household_id
mealie/services/recipe/reci
... [686 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; cat ci/check-spec.sh; ls -R spec/product; cat spec/product/general.md spec/product/accounts/*.md spec/technical/{code,database,stored-data,queries,translations,web-app}.md
````
<details><summary>result, 2188 chars</summary>

````
<persisted-output>
Output too large (45.1KB). Full output saved to: /root/.claude/projects/-work-mealie/245fa2f9-7dfa-4012-bbe1-20bcc80e9643/tool-results/b606m45hk.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
grep -rniE "reassign|delet\w* (a |the )?user|users?\.delete|admin/users|admin_users_item|_owner" tests docs/docs mealie/lang/messages/en-US.json spec frontend/app/lang/messages/en-US.json | grep -v "api.html\|release-notes" | head -60; grep -rn "ForeignKey(\"users\|users.id" mealie/db/models
````
<details><summary>result, 9984 chars</summary>

````
tests/fixtures/fixture_users.py:117:        # TODO: Delete User after test
tests/fixtures/fixture_users.py:216:        # TODO: Delete User after test
tests/fixtures/fixture_users.py:256:        # TODO: Delete User after test
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/fixtures/fixture_admin.py:57:        # TODO: Delete User after test
tests/integration_tests/user_recipe_tests/test_recipe_owner.py:17:def test_ownership_on_new_with_admin(api_client: TestClient, admin_user: TestUser):
tests/integration_tests/user_recipe_tests/test_recipe_owner.py:28:def test_ownership_on_new_with_user(api_client: TestClient, g2_user: TestUser):
tests/integration_tests/user_recipe_tests/test_recipe_owner.py:487:def test_bulk_actions_succeed_for_owner(api_client: TestClient, unique_user: TestUser):
tests/integration_tests/user_recipe_tests/test_recipe_owner.py:574:def test_owner_change_via_patch(api_client: TestClient, user_tuple: list[TestUser]):
tests/integration_tests/user_recipe_tests/test_recipe_owner.py:590:def test_owner_change_via_put(api_client: TestClient, user_tuple: list[TestUser]):
tests/integration_tests/user_recipe_tests/test_recipe_owner.py:609:def test_owner_change_moves_recipe_to_new_owner_household(
tests/integration_tests/user_recipe_tests/test_recipe_owner.py:627:def test_non_owner_cannot_change_owner(api_client: TestClient, user_tuple: list[TestUser]):
tests/integration_tests/user_recipe_tests/test_recipe_owner.py:642:def test_owner_change_rejects_user_of_other_group(api_client: TestClient, unique_user: TestUser, g2_user: TestUser):
tests/integration_tests/user_recipe_tests/test_recipe_owner.py:655:def test_admin_can_change_owner(
tests/integration_tests/user_recipe_tests/test_recipe_owner.py:670:def test_patch_with_null_user_id_keeps_owner(api_client: TestClient, user_tuple: list[TestUser]):
tests/integration_tests/admin_tests/test_admin_user_actions.py:33:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:82:        api_routes.admin_users_item_id(update_data["id"]), headers=admin_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:104:        api_routes.admin_users_item_id(g2_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:118:        api_routes.admin_users_item_id(admin_user.user_id), headers=
... [7484 more characters]
````
</details>

**5. Bash** 
````
cat mealie/repos/repository_users.py; cat mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; cat ci/check-spec.sh
````
<details><summary>result, 21203 chars</summary>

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
... [18703 more characters]
````
</details>

**6. Bash** 
````
cat spec/product/general.md spec/product/accounts/general.md spec/product/accounts/administration/{general,managing-users-and-households}.md; ls -R spec/product spec/technical
````
<details><summary>result, 2185 chars</summary>

````
<persisted-output>
Output too large (40.3KB). Full output saved to: /root/.claude/projects/-work-mealie/245fa2f9-7dfa-4012-bbe1-20bcc80e9643/tool-results/bhaz3cf2y.txt

Preview (first 2KB):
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

Verified by: integration test (test_copy_mealplan_is_household_scoped, test_notifier_update_cannot_move_household)

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

Verified by: integration test

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

Verified by: integration test

#### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

Verified by: integration test

#### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

Verified by: end-to-end test

...
</persisted-output>
````
</details>

**7. Bash** 
````
cat spec/technical/{code,database,stored-data,queries,translations}.md; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 130,350p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 170,215p tests/integration_tests/admin_tests/test_admin_group_actions.py
````
<details><summary>result, 14412 chars</summary>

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
from mealie.schema.user import PrivateUser
from tests.utils.fixture_schemas import TestUser


def test_user_directory_deleted_on_delete(unique_user: TestUser) -> None:
    database = 
... [11912 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/245fa2f9-7dfa-4012-bbe1-20bcc80e9643/tool-results/bhaz3cf2y.txt"
}
````
<details><summary>result, 45578 chars</summary>

````
1	# Rules for the whole product
2	
3	## Goals
4	
5	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
6	
7	## Rules
8	
9	### In every area
10	
11	#### Groups and households are isolated
12	
13	Groups are completely isolated from each other.
14	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
15	A request never reads or changes what is outside the requester's scope.
16	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
17	
18	Verified by: integration test (test_copy_mealplan_is_household_scoped, test_notifier_update_cannot_move_household)
19	
20	#### The product runs on SQLite and on PostgreSQL
21	
22	The product runs on SQLite and on PostgreSQL.
23	
24	Verified by: integration test
25	
26	#### An action that finds nothing to do says so
27	
28	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
29	People took a silent 200 for done.
30	Saving an entry without a change is not an action.
31	
32	Verified by: integration test
33	
34	#### Names have at most 100 characters, texts at most 2000
35	
36	Names and titles that people type have at most 100 characters, longer texts at most 2000.
37	More is refused with 422, never cut off.
38	This holds for every field added from now on, also where an older field of the same kind takes more.
39	
40	Verified by: integration test
41	
42	#### Whoever did something is shown with id and full name
43	
44	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
45	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
46	Comments keep their older field user.
47	
48	Verified by: end-to-end test
49	
50	#### The product numbers a name that is taken
51	
52	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
53	It is never refused for that and never has the same name twice.
54	A name that a person gave is taken as it is.
55	
56	Verified by: integration tes
... [43078 more characters]
````
</details>

**9. Bash** 
````
grep -rnE "users\.delete|\.delete_one\(.*user|delete\(User\b" mealie; sed -n 40,75p mealie/repos/repository_users.py; sed -n 150,330p mealie/repos/repository_generic.py | grep -n -A30 "def delete"; sed -n 640,720p mealie/services/recipe/recipe_service.py; cat mealie/db/models/users/users.py; sed -n 40,80p mealie/db/models/recipe/recipe.py; grep -n "def t\b\|def t(" -A5 mealie/routes/_base/base_controllers.py
````
<details><summary>result, 20133 chars</summary>

````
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

    def _reassign_recipes(self, user: User) -> None:
        """
        Gives the recipes of the user to another user of the group that holds each recipe.
        A recipe gets its household from its owner, so the query prefers a user of the same household.
        """
        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
        for group_id in self.session.execute(stmt).scalars().all():
120:    def delete(self, value, match_key: str | None = None) -> Schema:
121-        match_key = match_key or self.primary_key
122-
123-        result = self._query_one(value, match_key)
124-        result_as_model = self.schema.model_validate(result)
125-
126-        try:
127-            self.session.delete(result)
128-            self.session.commit()
129-        except Exception as e:
130-            self.session.rollback()
131-            raise e
132-
133-        return result_as_model
134-
135:    def delete_many(self, values: Iterable) -> list[Schema]:
136-        query = self._query().filter(self.model.id.in_(values)).filter_by(**self._filter_builder())
137-        results = self.session.execute(query).unique().scalars().all()
138-        results_as_model = [self.schema.model_validate(result) for result in results]
139-
140-        try:
141-  
... [17633 more characters]
````
</details>

**10. Bash** 
````
cat mealie/lang/messages/en-US.json | head -60; cat mealie/pkgs/i18n/json_provider.py; sed -n 70,90p mealie/routes/admin/admin_management_households.py; grep -rn "recipe" spec/product/accounts/administration/*.md spec/product/accounts/users/accounts-and-profiles.md; grep -rn "#a-deleted\|deleted user\|user is deleted\|deleting a user\|Deleting a user" spec docs/docs/documentation frontend/app/lang/messages/en-US.json
````
<details><summary>result, 13821 chars</summary>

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
... [11321 more characters]
````
</details>

I've read the spec and found the automatic handover in the users repository. Next I'm checking how translated messages fall back and whether recipes can still be handed over or deleted in every case.


**11. Bash** 
````
cat mealie/lang/providers.py mealie/pkgs/i18n/provider_factory.py; grep -n -B3 -A25 '"exceptions"' mealie/lang/messages/en-US.json; sed -n 370,400p tests/fixtures/fixture_users.py; grep -rn "count=" mealie/routes mealie/services | head; sed -n 1,75p spec/product/accounts/users/accounts-and-profiles.md | sed -n 55,80p; sed -n 155,195p spec/product/cooking/recipes/comments-ratings-sharing/general.md; grep -rniE "owner|owns|hand(ed)? over" spec/product/cooking/recipes | head -30
````
<details><summary>result, 13654 chars</summary>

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
        # locale usually comes straight f
... [11154 more characters]
````
</details>

**12. Bash** 
````
python3 - <<'EOF'
import re
from pathlib import Path
def sub(p, old, new):
    f=Path(p); s=f.read_text(); assert s.count(old)==1,(p,old,s.count(old)); f.write_text(s.replace(old,new))

p='mealie/repos/repository_users.py'
s=Path(p).read_text()
a=s.index('        self._reassign_recipes(')
s=s.replace('        self._reassign_recipes(self._query_one(value, match_key))\n','')
a=s.index('    def _reassign_recipes('); b=s.index('    def get_by_username(')
s=s[:a]+'''    def count_owned_recipes(self, user_id: UUID4) -> int:
        """Counts the recipes the user owns, in every group"""
        stmt = select(func.count(RecipeModel.id)).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

'''+s[b:]
s=s.replace('from sqlalchemy import select, update','from sqlalchemy import func, select')
Path(p).write_text(s)

sub('mealie/routes/admin/admin_management_users.py','''    def delete_one(self, item_id: UUID4):
        return''','''    def delete_one(self, item_id: UUID4):
        recipe_count = self.repo.count_owned_recipes(item_id)
        if recipe_count:
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message))

        return''')
sub('mealie/lang/messages/en-US.json','"email-conflict-error": "This email is already in use"\n','''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe. Hand it over or delete it before deleting the user. | This user still owns {count} recipes. Hand them over or delete them before deleting the user."
''')

sub('spec/product/accounts/administration/managing-users-and-households.md','''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

Verified by: integration test (test_delete_user_4, test_delete_user_2, test_delete_user_3, test_delete_user_7)''','''#### A user who owns recipes cannot be deleted

While a user owns recipes, in whatever group, deleting the user answers 409 and deletes nothing.
detail.message says how many recipes have to be [handed over](../../cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner) or deleted first.
Nothing is handed over by itself: people were surprised by recipes that were suddenly theirs.

Verified by: integration test (test_delete_user_with_recipes_is_refused, test_delete_user_after_recipes_are_gone)''')

sub('spec/product/accounts/users/accounts-and-profiles.md','''#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
Its API tokens''','''#### De
... [8250 more characters]
````
<details><summary>result, 16708 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.22ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
tests/integration_tests/admin_tests/test_admin_user_actions.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 1 error.
[*] 1 fixable with `--fix`.
[INFO|migration|L611] 2027-01-01T18:48:38: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T18:48:38: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T18:48:38: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T18:48:38: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T18:48:38: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T18:48:38: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T18:48:38: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T18:48:38: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T18:48:38: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T18:48:38: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T18:48:38: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T18:48:38: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T18:48:38: Running upgrade 27621d27c7e1 -> a
... [14208 more characters]
````
</details>

**13. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p=Path('tests/integration_tests/admin_tests/test_admin_user_actions.py'); s=p.read_text()
a=s.index('def test_delete_user_6('); b=s.index('def _create_household_user(')
s=s[:a]+'''def test_delete_user_6(api_client: TestClient, admin_token):
    group = _create_group(api_client, admin_token, [])
    _, owner_token = _create_household_user(api_client, admin_token, group, "Family")
    deleted_user_id, deleted_user_token = _create_household_user(api_client, admin_token, group, "Family")

    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=owner_token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.post(
        api_routes.users_id_ratings_slug(deleted_user_id, slug),
        json={"rating": 5, "isFavorite": True},
        headers=deleted_user_token,
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
    assert response.status_code == 200


'''+s[b:]
a=s.index('def test_delete_user_5(')
s=s[:a]+s[a:].replace('deleted_user_id, deleted_user_token = _create','deleted_user_id, _ = _create',1)
p.write_text(s)
EOF
uv run --frozen ruff check --fix tests mealie; uv run --frozen ruff format tests mealie; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py | tail -3
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests/test_recipe_owner.py tests/integration_tests/recipe_tests/test_recipe_ratings.py > /tmp/t.log 2>&1; grep -E "passed|failed|^FAILED|^ERROR" /tmp/t.log | tail -20
sh ci/check-spec.sh main; git status --short
````
<details><summary>result, 1312 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Found 1 error (1 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
712 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 2 source files
ERROR: file or directory not found: tests/integration_tests/recipe_tests/test_recipe_ratings.py
🔍 4 Total (in 14ms) 🔗 4 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
[This command modified 1 file you've previously read: tests/integration_tests/admin_tests/test_admin_user_actions.py. Call Read before editing.]
````
</details>

**14. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests > /tmp/t.log 2>&1; grep -E "[0-9]+ (passed|failed)|^FAILED|^ERROR" /tmp/t.log | tail -20; git status --short
grep -rniE "admin.*users.*delete|users\.deleteOne|deleteUser" frontend/app --include=*.vue --include=*.ts | head; 
````
<details><summary>result, 1042 chars</summary>

````
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
frontend/app/composables/use-user.ts:55:  async function deleteUser(id: string) {
frontend/app/composables/use-user.ts:57:    const { data } = await api.users.deleteOne(id);
frontend/app/composables/use-user.ts:79:  return { loading, getUser, deleteUser, updateUser, createUser };
frontend/app/pages/admin/manage/users/index.vue:11:      @confirm="deleteUser(state.deleteTargetId)"
frontend/app/pages/admin/manage/users/index.vue:146:const { deleteUser: deleteUserMixin } = useUser(refreshAllUsers);
frontend/app/pages/admin/manage/users/index.vue:148:function deleteUser(id: string) {
frontend/app/pages/admin/manage/users/index.vue:149:  deleteUserMixin(id);
````
</details>

**15. Bash** 
````
grep -nE "passed|failed|[Ee]rror:|FAILED|\[100%\]" /tmp/t.log | tail -10; tail -5 /tmp/t.log | cut -c1-300; sed -n 50,80p frontend/app/composables/use-user.ts
````
<details><summary>result, 1155 chars</summary>

````
39:............................................................             [100%]
[INFO|migration|L611] 2027-01-01T18:49:56: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T18:49:56: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T18:49:56: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T18:49:56: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T18:49:56: Generating Default User

    loading.value = false;
    return data;
  }

  async function deleteUser(id: string) {
    loading.value = true;
    const { data } = await api.users.deleteOne(id);
    loading.value = false;

    if (refreshFunc) {
      refreshFunc();
    }

    return data;
  }

  async function updateUser(itemId: string, user: UserOut) {
    loading.value = true;
    const { data } = await api.users.updateOne(itemId, user);
    loading.value = false;

    if (refreshFunc) {
      refreshFunc();
    }

    return data;
  }

  return { loading, getUser, deleteUser, updateUser, createUser };
};
````
</details>

**16. Bash** 
````
uv run --frozen pytest -p no:logging -n 2 -o addopts="" -rfE tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests > /tmp/t.log 2>&1; echo exit=$?; grep -nE "=====|^FAILED|^ERROR" /tmp/t.log | tail -10
````
<details><summary>result, 173 chars</summary>

````
exit=0
9:============================= test session starts ==============================
46:================= 1994 passed, 10 skipped in 134.34s (0:02:14) =================
````
</details>

All 1994 tests in the admin, repository, user and recipe-owner folders pass. Now I'm checking that the web app will show the new message, then committing.


**17. Bash** 
````
grep -rn -B3 -A10 "detail?.message\|detail.message" frontend/app/plugins | head -50; git diff spec
````
<details><summary>result, 3559 chars</summary>

````
frontend/app/plugins/axios.ts-39-}
frontend/app/plugins/axios.ts-40-
frontend/app/plugins/axios.ts-41-function getErrorDetailMessage(detail: unknown): string | null {
frontend/app/plugins/axios.ts:42:  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
frontend/app/plugins/axios.ts:43:    return detail.message;
frontend/app/plugins/axios.ts-44-  }
frontend/app/plugins/axios.ts-45-
frontend/app/plugins/axios.ts-46-  if (Array.isArray(detail)) {
frontend/app/plugins/axios.ts-47-    const messages = detail
frontend/app/plugins/axios.ts-48-      .map((item) => {
frontend/app/plugins/axios.ts-49-        if (!item || typeof item !== "object" || typeof item.msg !== "string") {
frontend/app/plugins/axios.ts-50-          return null;
frontend/app/plugins/axios.ts-51-        }
frontend/app/plugins/axios.ts-52-
frontend/app/plugins/axios.ts-53-        const location = Array.isArray(item.loc)
diff --git a/spec/product/accounts/administration/managing-users-and-households.md b/spec/product/accounts/administration/managing-users-and-households.md
index 83f45f4..2886c60 100644
--- a/spec/product/accounts/administration/managing-users-and-households.md
+++ b/spec/product/accounts/administration/managing-users-and-households.md
@@ -75,11 +75,13 @@ When administrators edit their own account and change whether they are an admini
 
 Verified by: integration test (test_self_demote_admin)
 
-#### A deleted user's recipes pass to another member of the group
+#### A user who owns recipes cannot be deleted
 
-When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
+While a user owns recipes, in whatever group, deleting the user answers 409 and deletes nothing.
+detail.message says how many recipes have to be [handed over](../../cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner) or deleted first.
+Nothing is handed over by itself: people were surprised by recipes that were suddenly theirs.
 
-Verified by: integration test (test_delete_user_4, test_delete_user_2, test_delete_user_3, test_delete_user_7)
+Verified by: integration test (test_delete_user_with_recipes_is_refused, test_delete_user_after_recipes_are_gone)
 
 #### Locked accounts open again after the lockout time or by an administrator
 
diff --git a/spec/product/accounts/users/accounts-a
... [1059 more characters]
````
</details>

**18. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
fix!: refuse to delete a user who owns recipes

Deleting a user no longer hands their recipes to another user, because people were surprised by recipes that were suddenly theirs. DELETE /api/admin/users/{id} now answers 409 while the user owns recipes in any group, says how many in detail.message, and deletes nothing.
EOF
sh ci/check-spec.sh main; echo exit=$?; git status --short; git log --stat --oneline | head -12
````
<details><summary>result, 877 chars</summary>

````
🔍 4 Total (in 12ms) 🔗 4 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit=0
6ff0b91 fix!: refuse to delete a user who owns recipes
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  34 +------
 mealie/routes/admin/admin_management_users.py      |   5 +
 .../managing-users-and-households.md               |   8 +-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 .../admin_tests/test_admin_group_actions.py        |   6 +-
 .../admin_tests/test_admin_user_actions.py         | 105 ++++++++++++++-------
 7 files changed, 98 insertions(+), 69 deletions(-)
02ee0e2 Start
 .claude/skills/frontend-e2e/SKILL.md               |   151 +
 .claude/skills/ursus-adopt/SKILL.md                |    48 +
````
</details>

Deleting a user who still owns recipes now answers 409 and deletes nothing, and the automatic handover is gone. It's committed on this branch. The 1994 tests in the admin, repository, user and recipe-owner folders passed (10 skipped), and the spec check passes. I didn't run the rest of the suite.

The message in `detail.message` reads: "This user still owns 2 recipes. Hand them over or delete them before deleting the user."

**Before you merge**
- **Users in another group:** an administrator can only hand over or delete recipes in their own group. For a user elsewhere, such as the only member of their group, the administrator first needs an account in that group, for example a new admin user created there. This also applies to recipes left in an old group after a user was moved.
- **Other languages:** only the English text exists. Until Crowdin adds the new string, requests in another supported language will probably get the key `exceptions.user-owns-recipes` instead of a sentence.

**Tests I changed**
- The old deletion tests expected the handover, so they now hand over first or no longer create a recipe.
- The test for deleting a group that has recipes now moves the owner to another group first, because the owner can't be deleted.

**Spec changes**
- **A user who owns recipes cannot be deleted** replaces the handover rule. It counts recipes in every group, which goes slightly beyond what you wrote.
- **Deleting an account removes its tokens and picture** replaces "Deleting an account keeps its recipes" and links to the new rule.
- No decisions or kinds of verification changed, and there's nothing new to check by hand.
