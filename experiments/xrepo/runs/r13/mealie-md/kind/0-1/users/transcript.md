# 0-1 / users


**1. Bash** 
````
cat spec/README.md && ls spec ci && git status && git log --oneline -5 && cat ci/check-spec.sh
````
<details><summary>result, 17016 chars</summary>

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
... [14516 more characters]
````
</details>

**2. Bash** 
````
grep -rniE "transfer|reassign|hand(ed|ing)? ?over|delete.{0,15}user|user.{0,15}delet" mealie spec tests docs/docs frontend/app/lang/messages/en-US.json --include=* -I | grep -v node_modules | head -80
````
<details><summary>result, 10619 chars</summary>

````
mealie/services/user_services/password_reset_service.py:33:        self._delete_user_tokens(user.id)
mealie/services/user_services/password_reset_service.py:42:    def _delete_user_tokens(self, user_id: UUID4) -> None:
mealie/services/user_services/password_reset_service.py:88:        self._delete_user_tokens(user.id)
mealie/services/recipe/recipe_service.py:662:    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
mealie/services/recipe/recipe_service.py:783:        update_data = self._validate_reassignment(recipe, update_data)
mealie/services/recipe/recipe_service.py:813:        patch_data = self._validate_reassignment(recipe, patch_data)
mealie/services/migrations/_migration_base.py:257:        """A helper function to reassign attributes by an alias using a list
mealie/repos/repository_recipes.py:164:            user_to_recipe_delete_query = sa.delete(UserToRecipe).where(UserToRecipe.recipe_id == recipe.id)
mealie/repos/repository_recipes.py:165:            self.session.execute(user_to_recipe_delete_query)
mealie/repos/repository_recipes.py:326:        # Ownership may be reassigned by the payload (validated by RecipeService);
mealie/repos/repository_users.py:58:            user_to_delete = self.get_one(value, match_key)
mealie/repos/repository_users.py:59:            if user_to_delete and user_to_delete.is_default_user:
mealie/repos/repository_users.py:61:                return user_to_delete
mealie/repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
mealie/repos/repository_users.py:65:        # Delete the user's directory
mealie/repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
mealie/db/fixes/fix_migration_data.py:20:    REASSIGN_REF_TABLES = ["group_meal_plans", "recipes", "shopping_lists"]
mealie/db/fixes/fix_migration_data.py:38:        for table_name in REASSIGN_REF_TABLES:
mealie/db/fixes/fix_migration_data.py:54:                    f"Reassigned {result.rowcount} {'row' if result.rowcount == 1 else 'rows'} "
mealie/lang/messages/pt-PT.json:56:            "downloading-image": "A transferir imagem...",
mealie/lang/messages/pt-PT.json:57:            "downloading-video": "A transferir vídeo...",
mealie/routes/admin/admin_management_groups.py:85:                detail=ErrorResponse.respond(message="Cannot delete group with users"),
spec/product/accounts/administration/managing-users-and-households.md:41:A group or household that still ha
... [8119 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_users.py; cat spec/product/accounts/administration/managing-users-and-households.md; ls -R spec/product spec/technical; cat mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; cat mealie/db/fixes/fix_migration_data.py
````
<details><summary>result, 2217 chars</summary>

````
<persisted-output>
Output too large (38.7KB). Full output saved to: /root/.claude/projects/-work-mealie/6c5424a8-a731-4f09-a845-bf98e29eb1ab/tool-results/b52oorh2r.txt

Preview (start and end):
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


[… 36.8KB omitted …]
    units = session.query(IngredientUnitModel).all()
    units_fixed = False

    for unit in units:
        add_to_session = False
        if unit.name and not unit.name_normalized:
            unit.name_normalized = IngredientUnitModel.normalize(unit.name)
            add_to_session = True
        if unit.abbreviation and not unit.abbreviation_normalized:
            unit.abbreviation_normalized = IngredientUnitModel.normalize(unit.abbreviation)
            add_to_session = True

        if add_to_session:
            units_fixed = True
            session.add(unit)

    if units_fixed:
        logger.info("Updating unit normalized search properties")
        session.commit()

    foods = session.query(IngredientFoodModel).all()
    foods_fixed = False

    for food in foods:
        add_to_session = False
        if food.name and not food.name_normalized:
            food.name_normalized = IngredientFoodModel.normalize(food.name)
            add_to_session = True

        if add_to_session:
            foods_fixed = True
            session.add(food)

    if foods_fixed:
        logger.info("Updating food normalized search properties")
        session.commit()


def fix_migration_data(session: Session):
    logger.info("Checking for migration data fixes")

    fix_dangling_refs(session)
    fix_recipe_normalized_search_properties(session)
    fix_shopping_list_label_settings(session)
    fix_group_slugs(session)
    fix_normalized_unit_and_food_names(session)
</persisted-output>
````
</details>

**4. Bash** 
````
grep -rnE "users\.delete|users\.delete_many|users\.delete_all|_reassign_recipes|admin/users|admin_users_item_id|users_item_id" mealie tests dev; grep -rniE "recipes? (pass|move|are handed)|owner(ship)?\b.*delet|delet.*\bowner|delet(ed|ing|es?) (a |the )?users?\b" spec docs/docs/documentation; grep -rn "user_id\b" mealie/db/models/recipe/recipe.py; grep -n "user\|class\|owned\|recipes" mealie/db/models/users/users.py
````
<details><summary>result, 11823 chars</summary>

````
mealie/repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
mealie/repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:33:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:82:        api_routes.admin_users_item_id(update_data["id"]), headers=admin_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:104:        api_routes.admin_users_item_id(g2_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:118:        api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token, json=user_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:133:        api_routes.admin_users_item_id(unique_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:140:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:162:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:178:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:233:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:278:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:312:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:334:    response = api_client.get(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:338:    response = api_client.put(api_routes.admin_users_item_id(deleted_user_id), json=user, headers=admin_
... [9323 more characters]
````
</details>

**5. Bash** 
````
cat mealie/repos/repository_users.py; cat mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py
````

**6. Bash** 
````
cat spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 13667 chars</summary>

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
... [11167 more characters]
````
</details>
<details><summary>result, 16315 chars</summary>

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

When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a has
... [13815 more characters]
````
</details>

**7. Bash** 
````
cat spec/product/accounts/users/accounts-and-profiles.md; sed -n 150,240p spec/product/cooking/recipes/comments-ratings-sharing/general.md; cat spec/product/accounts/administration/general.md
````
<details><summary>result, 14116 chars</summary>

````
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
People lost accounts through a tablet left signed in in the kitchen.

Verified by: integration test

### An uploaded picture is upright and carries no metadata

Every further way of uploading a picture of a person turns it as its EXIF orientation says and then removes all metadata before storing it.
Portraits lay on their side, and phone photos told where the family lives.

Verified by: integration test

### User account: who someone is and what they may do

An account belongs to one group and one household of that group.
Its username and its email address are unique in the installation.
It has one sign-in method (Mealie, LDAP, OIDC or reverse proxy); the Mealie password form accepts the password stored in Mealie only for accounts of method Mealie.
Its permissions are: administrator, manage household, manage group, invite, organize.
An administrator always has all of them.

Verified by: unit test

### Profiles and account management

A user's own profile and picture, and what administrators do with all accounts.

Verified by: integration test

#### Users read and edit their own profile

/api/users/self returns the signed-in user with the names of their API tokens.
PUT /api/users/{id} changes only one's own account, also for administrators; changing one's permissions, or as a non-administrator one's group or household, answers 403.

Verified by: integration test

#### Users have a profile picture

A new account gets one of the default pictures.
A user can upload a picture for their own account only; it is stored as WebP.
Profile pictures are served at /api/media/users/{id}/profile.webp to anyone, without signing in.

Verified by: integration test

#### Administrators manage the account
... [11616 more characters]
````
</details>

**8. Bash** 
````
sed -n 120,360p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 180,215p tests/integration_tests/admin_tests/test_admin_group_actions.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 370,400p tests/fixtures/fixture_users.py
````
<details><summary>result, 12855 chars</summary>

````
    assert response.status_code == 403


def test_self_promote_admin(api_client: TestClient, unique_user: TestUser):
    update_data = {
        "id": str(unique_user.user_id),
        "fullName": "Updated Name",
        "email": "user@example.com",
        "group": "Home",
        "admin": True,
    }
    response = api_client.put(
        api_routes.admin_users_item_id(unique_user.user_id), headers=unique_user.token, json=update_data
    )

    assert response.status_code == 403


def test_delete_user(api_client: TestClient, admin_token, unique_user: TestUser):
    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
    assert response.status_code == 200


def test_delete_user_7(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):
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

    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
    assert response.status_code == 200


def test_delete_user_6(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.post(
        api_routes.users_id_ratings_slug(unique_user_fn_scoped.user_id, slug),
        json={"rating": 5, "isFavorite": True},
        headers=unique_user_fn_scoped.token,
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
    assert response.status_code == 200


def _create_household_user(
    api_client: TestClient, admin_token, group: str, household: str, admin: bool = False
) -> tuple[str, dict]:
    data = genera
... [10355 more characters]
````
</details>

**9. Bash** 
````
find spec -name '*.md' | xargs wc -c | sort -n | tail -50; cat spec/technical/general*.md; grep -h '^##' spec/technical/*.md
````
<details><summary>result, 4447 chars</summary>

````
  3493 spec/product/accounts/users/general.md
  3981 spec/product/cooking/foods-units-labels/matching-and-measures.md
  4144 spec/product/cooking/recipes/recipe-basics/general.md
  5092 spec/product/accounts/administration/ai-and-first-time-setup.md
  5258 spec/product/cooking/meal-plan/general.md
  5401 spec/product/cooking/meal-plan/random-meals-and-rules.md
  5521 spec/product/cooking/recipes/comments-ratings-sharing/comments.md
  5557 spec/product/accounts/users/passwords-and-api-tokens.md
  5672 spec/product/accounts/users/external-sign-in.md
  5985 spec/product/cooking/public-access/group-settings.md
  6308 spec/product/cooking/recipes/importing/ingredient-parsing.md
  6490 spec/product/cooking/shopping-lists/recipes-on-lists.md
  6985 spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  7147 spec/product/cooking/recipes/importing/general.md
  7308 spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
  7439 spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  7628 spec/product/cooking/recipes/comments-ratings-sharing/general.md
  8139 spec/product/accounts/users/registration.md
  8567 spec/product/cooking/households/preferences-and-profile.md
  8591 spec/product/cooking/foods-units-labels/merging-and-seeding.md
  8812 spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
  8825 spec/product/cooking/households/members-and-invitations.md
  9549 spec/product/cooking/meal-plan/feed-webhooks-and-history.md
  9698 spec/product/accounts/users/accounts-and-profiles.md
  9816 spec/README.md
 10279 spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
 10521 spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10558 spec/product/cooking/public-access/exploring-public-groups.md
 10750 spec/product/cooking/public-access/shared-recipes-and-media.md
 10759 spec/product/cooking/meal-plan/entries-and-copies.md
 10822 spec/product/cooking/recipes/recipe-basics/recipe-page.md
 11064 spec/product/cooking/public-access/visitors-in-the-web-app.md
 11109 spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 12008 spec/product/cooking/foods-units-labels/stored-data-and-api.md
 12245 spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
 12434 spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
 12955 spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
 13148 spec/product/cooking/general.md
 14004 spec/p
... [1947 more characters]
````
</details>

**10. Bash** 
````
cat spec/product/general.md; ls spec/product/accounts spec/product/accounts/users spec/technical
````
<details><summary>result, 18668 chars</summary>

````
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

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

Verified by: integration test

#### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes n
... [16168 more characters]
````
</details>

**11. Bash** 
````
cat spec/technical/*.md
````
<details><summary>result, 5530 chars</summary>

````
# AI imports

## Decisions

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
The workflow never saves: its caller does.
Video addresses that are scraped outside the AI import have their own path.

Why: One job per request keeps small models usable.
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
# Requests and messages sent out

## Decisions

### A message is never sent with an empty body

An empty message body is replaced before sending with the word generic.

Why: The notification library does not send a message without a body.

### A blocked action target is reported before the answer

The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.

Why: A target blocked in the background would be dropped without the person ever seeing it.

### The checked address is the one connected to

The request goes only to the addresses that were checked.

Why: Resolving a second time could let a host switch to an internal address after it passed the check.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quo
... [3030 more characters]
````
</details>

**12. Bash** 
````
cat spec/product/accounts/users/general.md spec/product/cooking/recipes/recipe-basics/general.md spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; grep -h "^As \|^As an" -r spec/product
````
<details><summary>result, 22227 chars</summary>

````
# Rules for users and signing in

People have accounts, prove who they are by password or through an external provider, and keep their own profile.
Administrators manage the accounts.

## Goals

As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.

## Rules

### Passwords and API token secrets are not handed out

Passwords are stored only as hashes and are part of no response.
The secret of an API token is returned once, when it is created.

Verified by: integration test

### Every long-lived access has a name

Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.

Verified by: integration test

### Every way of signing in answers with the same session

Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie.
The token lasts TOKEN_TIME whichever way was used.

Verified by: integration test

### Sign-in and recovery answers don't say whether an account exists

Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.

Verified by: integration test

### Sign-in names are matched regardless of letter case

Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case.
Asking for a reset link matches the email address the same way.

Verified by: integration test

### The 8 character minimum holds only for changing a password

PUT /api/users/password refuses a new password under 8 characters with 422.
Registration, password reset, creation of an account by an administrator and the command line password change set no minimum length on the server.

Verified by: integration test

### Only the first 72 bytes of a password count

Passwords are hashed with bcrypt after being cut to 72 bytes in UTF-8, both when stored and when checked.
Two passwords that agree in those bytes both sign in.

Verified by: integration test

### Demo mode protects the default account from every route

In demo mode, updates, password changes and deletion aimed at the account with the default email address change nothing, yet are a
... [19727 more characters]
````
</details>

**13. Bash** 
````
cat spec/product/cooking/general.md; cat mealie/routes/_base/base_controllers.py; cat mealie/schema/response/responses.py; grep -n '"exceptions"' -A30 mealie/lang/messages/en-US.json; grep -rn "user_id\|def update_many\|bulk" mealie/routes/recipe/bulk_actions.py mealie/services/recipe/recipe_bulk_service.py | head -30; cat mealie/db/models/users/users.py | sed -n 70,130p; grep -rn 'ForeignKey("users.id"' mealie/db/models
````
<details><summary>result, 28138 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

## Rules

### Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

Verified by: integration test

### Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

Verified by: end-to-end test

### A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

Verified by: integration test

### Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

Verified by: integration test

### A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

Verified by: integration test

### Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

Verified by: integration test

### Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

Verified by: end-to-end test

### Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

Verified by: end-to-end test

### Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetc
... [25638 more characters]
````
</details>

**14. Bash** 
````
cat mealie/pkgs/i18n/json_provider.py 2>/dev/null | sed -n 20,100p; cat mealie/lang/providers.py | head -60; sed -n 640,720p mealie/services/recipe/recipe_service.py; grep -n '" | \| | ' mealie/lang/messages/en-US.json | head; cat mealie/db/fixes/fix_migration_data.py | sed -n 18,65p
````
<details><summary>result, 9101 chars</summary>

````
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


def get_locale_provider(accept_language
... [6601 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re, pathlib
def sub(path, old, new):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) == 1, (path, old)
    p.write_text(s.replace(old, new))

repo = "mealie/repos/repository_users.py"
s = pathlib.Path(repo).read_text()
start, end = s.index("    def _reassign_recipes"), s.index("    def get_by_username")
s = s[:start] + s[end:]
pathlib.Path(repo).write_text(s)
sub(repo, "from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
sub(repo, "        self._reassign_recipes(self._query_one(value, match_key))\n", "")
sub(repo, "    def delete(self, value: str | UUID4,", '''    def count_recipes_blocking_deletion(self, user_id: UUID4) -> int:
        """
        The number of recipes, in any group, that have to be handed over or deleted before the user can be deleted.
        It is 0 for the default user in demo mode, whose deletion changes nothing anyway.
        """
        if settings.IS_DEMO:
            user = self.get_one(user_id)
            if user and user.is_default_user:
                return 0

        stmt = select(func.count()).select_from(RecipeModel).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

    def delete(self, value: str | UUID4,''')

sub("mealie/routes/admin/admin_management_users.py", '''    def delete_one(self, item_id: UUID4):
''', '''    def delete_one(self, item_id: UUID4):
        if recipe_count := self.repo.count_recipes_blocking_deletion(item_id):
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, detail=ErrorResponse.respond(message=message))

''')

sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"\n', '''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
''')

m = "spec/product/accounts/administration/managing-users-and-households.md"
sub(m, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
''', '''#### A user who owns recipes is not deleted

While a user owns recipes, in any group, deleting the user answers 409 and nothing is deleted.
A sentence in detail.message says how many recipes have to be handed over or deleted first.

Why: Recipes that passed to somebody else by themselves surprised the people who suddenly owned them.
''')
sub(m, "Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.",
 "Deleting an administrator account, one'
... [4206 more characters]
````
<details><summary>result, 9182 chars</summary>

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
def test_delete_user_3(api_client: TestClient, admin_token):
    group = _create_group(api_client, admin_token, [])
    _create_household_user(api_client, admin_token, group, "Family")
    admin_id, admin_user_token = _create_household_user(api_client, admin_token, group, "Family", admin=True)
    deleted_user_id, deleted_user_token = _create_household_user(api_client, admin_token, group, "Family")

    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=deleted_user_token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=admin_user_token)
    assert response.status_code == 201
    other_recipe = api_client.get(api_routes.recipes_slug(response.json()), headers=admin_user_token).json()
    response = api_client.post(
        api_routes.recipes_timeline_events,
        json={
            "recipeId": other_recipe["id"],
            "userId": deleted_user_id,
            "subject": random_string(),
            "eventType": "info",
        },
        headers=deleted_user_token,
    )
    assert response.status_code == 201
    today = datetime.now(UTC).date().isoformat()
    response = api_client.post(
        api_routes.households_mealplans,
        json={"date": today, "entryType": "dinner", "title": random_string(), "text": random_string()},
        headers=deleted_user_token,
    )
    assert response.status_code == 201

    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
    assert response.status_code == 
... [6682 more characters]
````
</details>

The remaining older tests still expect the reassignment. I'm changing them to hand the recipe over first, and adding a demo mode case.


**16. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
import pathlib
p = pathlib.Path("tests/integration_tests/admin_tests/test_admin_user_actions.py"); s = p.read_text()
def sub_in(func, old, new):
    global s
    i = s.index(f"def {func}(")
    j = s.find("\ndef ", i + 4); j = len(s) if j < 0 else j
    body = s[i:j]; assert body.count(old) == 1, (func, old)
    s = s[:i] + body.replace(old, new) + s[j:]
def delete_line(uid="deleted_user_id"):
    return f"    response = api_client.delete(api_routes.admin_users_item_id({uid}), headers=admin_token)\n"
def hand_over(new_owner):
    return (f'    response = api_client.patch(\n        api_routes.recipes_slug(slug), json={{"userId": {new_owner}}}, headers=deleted_user_token\n    )\n'
            "    assert response.status_code == 200\n")

sub_in("test_delete_user_3", delete_line(), hand_over("admin_id") + delete_line())
sub_in("test_delete_user_4", delete_line(), hand_over("other_household_user_id") + delete_line())
sub_in("test_delete_user_5", '_create_household_user(api_client, admin_token, old_group, "Family")\n    deleted_user_id',
       '_create_household_user(\n        api_client, admin_token, old_group, "Family", admin=True\n    )\n    deleted_user_id')
sub_in("test_delete_user_5", delete_line() + "    assert response.status_code == 200\n\n    response = api_client.get(api_routes.recipes_slug(slug)",
    delete_line() + '''    assert response.status_code == 409

    response = api_client.patch(
        api_routes.recipes_slug(slug), json={"userId": old_group_user_id}, headers=old_group_user_token
    )
    assert response.status_code == 200
''' + delete_line() + "    assert response.status_code == 200\n\n    response = api_client.get(api_routes.recipes_slug(slug)")

s = s.replace('''def _create_household_user(''', '''def test_delete_default_user_with_recipes_in_demo_mode(
    api_client: TestClient, admin_token, monkeypatch: pytest.MonkeyPatch
):
    default_user = api_client.get(api_routes.users_self, headers=admin_token).json()
    assert default_user["email"] == get_app_settings()._DEFAULT_EMAIL
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=admin_token)
    assert response.status_code == 201

    monkeypatch.setattr(get_app_settings(), "IS_DEMO", True)
    response = api_client.delete(api_routes.admin_users_item_id(default_user["id"]), headers=admin_token)
    assert response.status_code == 200
    response = api_client.get(api_routes.admin_users_item_id(default_user["id"]), headers=admin_token)
    assert response.status_code == 200


def _create_household_user(''')
s = s.replace("from fastapi.testclient import TestClient\n", "import pytest\nfrom fastapi.testclient import TestClient\n")
s = s.replace("from mealie.schema.meal_plan.new_meal import PlanEntryCreate\n", "from mealie.schema.meal_plan.new_meal import PlanEntryCreate\nfrom mealie.schema.user import PrivateUser\n")
p.write_text(s)

g = pathlib.Path("tests/integration_tests/admin_tests/test_admin_group_actions
... [633 more characters]
````
<details><summary>result, 843 chars</summary>

````
diff --git a/tests/integration_tests/admin_tests/test_admin_group_actions.py b/tests/integration_tests/admin_tests/test_admin_group_actions.py
index 2afee51..5463664 100644
--- a/tests/integration_tests/admin_tests/test_admin_group_actions.py
+++ b/tests/integration_tests/admin_tests/test_admin_group_actions.py
@@ -192,6 +192,9 @@ def test_admin_delete_group_with_recipes(session: Session, api_client: TestClien
     response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
     assert response.status_code == 201
 
+    response = api_client.delete(api_routes.recipes_slug(response.json()), headers=user.token)
+    assert response.status_code == 200
+
     response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
     assert response.status_code == 200
````
</details>

**17. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/admin_tests/test_admin_group_actions.py tests/unit_tests/repository_tests tests/integration_tests/user_tests 2>&1 | tail -30; grep -rln "users.delete\|admin_users_item_id\|user-owns" tests; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py | tail -3; git status
````
<details><summary>result, 6093 chars</summary>

````
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T18:48:34: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T18:48:34: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T18:48:34: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T18:48:34: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T18:48:34: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date t
... [3593 more characters]
````
</details>

**18. Bash** 
````
uv run --frozen ruff format tests 2>&1 | tail -1; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/admin_tests/test_admin_group_actions.py tests/unit_tests/repository_tests tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed|^E " /tmp/t.log | tail -30; git diff --stat; git status --short
````
<details><summary>result, 1077 chars</summary>

````
1 file reformatted, 221 files left unchanged
0
 mealie/lang/messages/en-US.json                    |  3 +-
 mealie/repos/repository_users.py                   | 44 +++++--------
 mealie/routes/admin/admin_management_users.py      |  4 ++
 .../managing-users-and-households.md               | 11 ++--
 .../accounts/users/accounts-and-profiles.md        |  6 +-
 .../admin_tests/test_admin_group_actions.py        |  3 +
 .../admin_tests/test_admin_user_actions.py         | 73 +++++++++++++++++++---
 7 files changed, 97 insertions(+), 47 deletions(-)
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

**19. Bash** 
````
tail -5 /tmp/t.log; grep -rn "fix_migration_data" mealie --include=*.py; grep -n -B6 "fix_migration_data(" mealie/db/init_db.py; sh ci/check-spec.sh main 2>&1 | tail -12; git diff spec
````
<details><summary>result, 4440 chars</summary>

````
[INFO|migration|L611] 2027-01-01T18:49:25: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T18:49:25: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T18:49:25: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T18:49:25: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T18:49:25: Generating Default User
mealie/services/backups_v2/alchemy_exporter.py:18:from mealie.db.fixes.fix_migration_data import fix_migration_data
mealie/services/backups_v2/alchemy_exporter.py:188:                fix_migration_data(session)
mealie/db/init_db.py:15:from mealie.db.fixes.fix_migration_data import fix_migration_data
mealie/db/init_db.py:130:                safe_try(lambda: fix_migration_data(session))
mealie/db/fixes/fix_migration_data.py:202:def fix_migration_data(session: Session):
124-
125-        db = get_repositories(session, group_id=None, household_id=None)
126-
127-        if db.users.get_all():
128-            logger.debug("Database exists")
129-            if run_fixes:
130:                safe_try(lambda: fix_migration_data(session))
🔍 3 Total (in 10ms) 🔗 3 Unique ✅ 1 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
diff --git a/spec/product/accounts/administration/managing-users-and-households.md b/spec/product/accounts/administration/managing-users-and-households.md
index fe505b7..10a53a7 100644
--- a/spec/product/accounts/administration/managing-users-and-households.md
+++ b/spec/product/accounts/administration/managing-users-and-households.md
@@ -75,9 +75,12 @@ When administrators edit their own account and change whether they are an admini
 
 Verified by: integration test
 
-#### A deleted user's recipes pass to another member of the group
+#### A user who owns recipes is not deleted
 
-When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
+While a user owns recipes, in any group, deleting the user answers 409 and nothing is deleted.
+A sentence in detail.message says how many recipes have to be handed over or deleted first.
+
+Why: Recipes that passed to somebody else by themselves surprised the people who suddenly owned them.
 
 Verified by: int
... [1940 more characters]
````
</details>

**20. Bash** 
````
grep -nE "[0-9]+ (passed|failed)|[0-9]+ error|\[ *[0-9]+%\]" /tmp/t.log | head; uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/admin_tests/test_admin_group_actions.py tests/unit_tests/repository_tests tests/integration_tests/user_tests -o addopts= -rfE --junitxml=/tmp/j.xml >/dev/null 2>&1; echo exit $?; grep -o '<testsuite [^>]*>' /tmp/j.xml; git log -1 --format=%an; grep -n run_fixes mealie/db/init_db.py
````
<details><summary>result, 660 chars</summary>

````
5:........................................................................ [ 23%]
6:........................................................................ [ 46%]
7:........................................................................ [ 70%]
8:.................................................................sssssss [ 93%]
9:ss.................                                                      [100%]
exit 0
<testsuite name="pytest" errors="0" failures="0" skipped="9" tests="307" time="20.589" timestamp="2027-01-01T18:50:15.831775+00:00" hostname="vm">
Dev
113:        run_fixes = False
120:            run_fixes = True
129:            if run_fixes:
````
</details>

All 307 tests in the affected files pass (9 skipped) and the spec check's tools are clean. Committing, then running the CI spec check against the commit.


**21. Bash** 
````
git add mealie spec tests && git commit -q -m "fix!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} answers 409 while the user owns recipes in any
group. detail.message gives the number of recipes. The server deletes nothing.
The server no longer gives the recipes to a different user. Users did not
expect the recipes that they got.
````
<details><summary>result, 183 chars</summary>

````
0
markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
f610710 fix!: refuse to delete a user who owns recipes
7973b45 Start
````
</details>

Deleting a user who owns recipes now answers 409 and deletes nothing, and the automatic handing over is gone. It's committed on `users-change`. The tests for admin users and groups, the user repository and the user routes pass (307 run, 9 skipped), and `sh ci/check-spec.sh main` passes.

The message reads: "This user still owns 2 recipes, which have to be handed over or deleted first". In demo mode, deleting the default user still answers 200 and changes nothing.

**Check these before you merge:**
- **Admins from another group can't clear the 409.** Recipes can only be handed over or deleted from inside their own group. The owner, or an admin of that group, has to do it. This includes recipes a user left behind after moving to another group.
- **The last user of a group** has nobody there to hand over to. Their recipes have to be deleted before the user, and then the group, can be removed.
- **Recipes can still change owner by themselves in one case.** A repair step at server start and after a backup restore (`mealie/db/fixes/fix_migration_data.py`) gives recipes whose owner is no longer in the recipe's group to an admin there, or to another member. That includes moved users. I left it alone because it isn't part of deleting; it's worth changing if the surprise is what you want gone altogether.
- **Web app:** I didn't run it. The spec says it shows server messages as notices, so the sentence should appear there. Other languages get English until Crowdin translates it.

**Spec changes:**
- **A user who owns recipes is not deleted** replaces the old hand-over rule. It counts recipes in any group, which was my reading of your request.
- **Deleting an account removes its tokens and picture** no longer says recipes pass on, and links to the rule above.
- **Deleting your own account warns** and **Administrators can delete administrators, themselves included** are reworded so they don't promise that every delete succeeds.
- No decisions or kinds of verification changed, and there are no new manual checks.

I rewrote the older tests that expected the reassignment so they hand over or delete the recipes first.
