# 0-2 / users


**1. Bash** 
````
git status && git log --oneline | head -5 && cat spec/README.md && ls spec ci && cat ci/check-spec.sh
````
<details><summary>result, 17939 chars</summary>

````
On branch users-change
nothing to commit, working tree clean
6aee20a Start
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
  - the goals of the other parts of the product too, since a change can go again
... [15439 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/admin/admin_management_users.py && grep -rniE "delet.*user|user.*delet|hand(ed|ing)? ?over|reassign|transfer" mealie tests spec docs/docs --include=*.py --include=*.md --include=*.json -I --exclude-dir=node_modules | grep -vE "lang/messages/(?!en)" | cut -c1-220 | head -80
````
<details><summary>result, 13946 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import UUID4

from mealie.core import security
from mealie.routes._base import BaseAdminController, controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse
from mealie.schema.user.auth import UnlockResults
from mealie.schema.user.user import UserIn, UserOut, UserPagination
from mealie.schema.user.user_passwords import ForgotPassword, PasswordResetToken
from mealie.services.user_services.password_reset_service import PasswordResetService
from mealie.services.user_services.user_service import UserService

router = APIRouter(prefix="/users")


@controller(router)
class AdminUserManagementRoutes(BaseAdminController):
    @cached_property
    def repo(self):
        return self.repos.users

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self):
        return HttpRepo[UserIn, UserOut, UserOut](self.repo, self.logger, self.registered_exceptions)

    @router.get("", response_model=UserPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=UserOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=UserOut, status_code=201)
    def create_one(self, data: UserIn):
        if self.repos.users.get_by_username(data.username):
            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.username-conflict-error")})
        elif self.repos.users.get_one(data.email, "email"):
            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})

        data.password = security.hash_password(data.password)
        return self.mixins.create_one(data)

    @router.post("/unlock", response_model=UnlockResults)
    def unlock_users(self, force: bool = False) -> UnlockResults:
        user_service = UserService(self.repos)
        unlocked = user_service.reset_locked_users(force=force)

        return UnlockResults(unlocked=unlocked)

    @router.get("/{item_id}", response_model=UserOut)
    def get_one(self, item_id: UU
... [11446 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/_base/mixins.py; ls -R spec/product spec/technical; grep -rniE "user|recipe.*owner|owner" spec/product spec/technical | cut -c1-260 | head -150; cat spec/glossary.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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

    def _reassign_recipes(
... [7540 more characters]
````
</details>

**4. Bash** 
````
grep -rnE "users\.delete|admin_users_item_id|_reassign_recipes|RepositoryUsers" mealie tests dev; grep -nE "def (delete|_query_one)\b" -A30 mealie/repos/repository_generic.py; cat mealie/db/models/users/users.py; ls mealie/lang/messages/en-US.json; cat mealie/lang/messages/en-US.json; grep -rnE "user_id|owner" mealie/db/models/recipe/recipe.py
````
<details><summary>result, 25364 chars</summary>

````
mealie/repos/repository_users.py:19:class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
mealie/repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
mealie/repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
mealie/repos/repository_factory.py:83:from .repository_users import RepositoryUserRatings, RepositoryUsers
mealie/repos/repository_factory.py:337:    def users(self) -> RepositoryUsers:
mealie/repos/repository_factory.py:338:        return RepositoryUsers(self.session, PK_ID, User, PrivateUser, group_id=self.group_id)
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:33:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:84:        api_routes.admin_users_item_id(update_data["id"]), headers=admin_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:106:        api_routes.admin_users_item_id(g2_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:120:        api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token, json=user_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:135:        api_routes.admin_users_item_id(unique_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:142:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:175:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:202:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:252:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:289:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:316:    response = api_
... [22864 more characters]
````
</details>

**5. Bash** 
````
grep -rniE "(delet|remov).{0,80}(user|account)|(user|account).{0,80}(delet|remov)|hand(s|ed)? .{0,30}over|owns?\b.{0,30}recipe|recipe.{0,30}own|new owner|_reassign" spec/product spec/technical | cut -c1-400
````

**6. Bash** 
````
cat mealie/routes/_base/mixins.py; sed -n 25,110p mealie/routes/_base/base_controllers.py; cat mealie/schema/response/responses.py
````

**7. Bash** 
````
cat tests/integration_tests/admin_tests/test_admin_user_actions.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 180,215p tests/integration_tests/admin_tests/test_admin_group_actions.py; sed -n 370,400p tests/fixtures/fixture_users.py
````
<details><summary>result, 22875 chars</summary>

````
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/ai-and-first-time-setup.md:121:The last step links to backup restore, recipe migration, creating or importing a recipe, user management and the own profile, and its Home button opens the group's page.
spec/product/accounts/administration/managing-users-and-households.md:13:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
spec/product/accounts/administration/managing-users-and-households.md:33:Administrators set up and remove the groups, households and users of the installation.
spec/product/accounts/administration/managing-users-and-households.md:41:A group or household that still has users cannot be deleted: the answer is 400.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:82:Verified by: integration test (test_delete_last_household_user_hands_recipes_to_group_member, test_delete_user_hands_recipes_to_household_member, test_delete_user_prefers_admin, test_delete_user_with_multiple_mealplans_and_shopping_lists)
spec/product/accounts/administration/managing-users-and-households.md:94:When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
spec/product/accounts/administration/managing-users-and-households.md:101:When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.
spec/product/accounts/administration/managing-users-and-households.md:125:Reading, or deleting, a group, household or user by an id that does not exist answers 404.
spec/product/accounts/administration/managing-users-and-households.md:172:A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
spec/product/a
... [20375 more characters]
````
</details>
<details><summary>result, 17021 chars</summary>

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
... [14521 more characters]
````
</details>
<details><summary>result, 8781 chars</summary>

````
import sqlite3
from collections.abc import Callable
from logging import Logger

import sqlalchemy.exc
from fastapi import HTTPException, status
from pydantic import UUID4, BaseModel

from mealie.core.config import get_app_settings
from mealie.repos.repository_generic import RepositoryGeneric
from mealie.routes._base.permissions import not_found
from mealie.schema.response import ErrorResponse


def is_postgres() -> bool:
    return get_app_settings().DB_ENGINE == "postgres"


def is_unique_violation(ex: sqlalchemy.exc.IntegrityError) -> bool:

    try:
        import psycopg2  # noqa: I001

        if is_postgres() and isinstance(ex.orig, psycopg2.Error):
            return getattr(ex.orig, "pgcode", None) == "23505"

    except ImportError:
        pass

    if isinstance(ex.orig, sqlite3.Error):
        return getattr(ex.orig, "sqlite_errorcode", None) == sqlite3.SQLITE_CONSTRAINT_UNIQUE

    return False


class HttpRepo[C: BaseModel, R: BaseModel, U: BaseModel]:
    """
    The HttpRepo[C, R, U] class is a mixin class that provides a common set of methods for CRUD operations.
    This class is intended to be used in a composition pattern where a class has a mixin property. For example:

    ```
    class MyClass:
        def __init__(self, repo, logger):
            self.mixins = HttpRepo(repo, logger)
    ```

    """

    repo: RepositoryGeneric
    exception_msgs: Callable[[type[Exception]], str] | None
    default_message: str = "An unexpected error occurred."

    def __init__(
        self,
        repo: RepositoryGeneric,
        logger: Logger,
        exception_msgs: Callable[[type[Exception]], str] | None = None,
        default_message: str | None = None,
    ) -> None:
        self.repo = repo
        self.logger = logger
        self.exception_msgs = exception_msgs

        if default_message:
            self.default_message = default_message

    def get_exception_message(self, ext: Exception) -> str:
        if self.exception_msgs:
            return self.exception_msgs(type(ext))
        return self.default_message

    def handle_exception(self, ex: Exception) -> None:
        # Cleanup
        self.logger.exception(ex)
        self.repo.session.rollback()

        # Respond
        msg = self.get_exception_message(ex)

        if isinstance(ex, sqlalchemy.exc.NoResultFound):
            raise HTTPException(
                status.HTTP_404_NOT_FOUND,
                detail=ErrorResponse.respond(message=msg, exception=str(ex)),
       
... [6281 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/spec && cat product/accounts/administration/managing-users-and-households.md | sed -n 1,135p; sed -n 240,250p product/accounts/administration/managing-users-and-households.md; sed -n 55,120p product/accounts/users/accounts-and-profiles.md
````
<details><summary>result, 9177 chars</summary>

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
... [6677 more characters]
````
</details>

**9. Bash** 
````
sed -n 150,200p product/cooking/recipes/comments-ratings-sharing/general.md; sed -n 30,60p product/cooking/meal-plan/feed-webhooks-and-history.md; sed -n 80,140p product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 90,110p product/cooking/recipes/recipe-basics/general.md; sed -n 290,302p product/accounts/administration/managing-users-and-households.md; ls technical; cat technical/general*.md; cat product/general.md product/accounts/general.md product/accounts/administration/general.md | head -150
````
<details><summary>result, 14283 chars</summary>

````
### What is added to a recipe reaches across the households of its group

Comments, timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group.
A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.

Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

Verified by: integration test (test_create_comment_on_recipe_in_other_group, test_create_timeline_event, test_user_can_comment_on_other_household, test_user_can_rate_recipes_in_other_households)

### Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments, timeline events, ratings and favourite marks.

Verified by: integration test (test_delete_user_hands_recipes_to_household_member, test_delete_user_prefers_admin, test_delete_user_with_rated_and_favorited_recipe)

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

#### Planned recipes enter the recipe history

A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and 
... [11783 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie && grep -rn "user_id" mealie/db/fixes/fix_migration_data.py | head; grep -rn "ForeignKey(\"users.id\"\|ForeignKey(\"recipes.id\"" mealie/db/models; grep -rn "def owner\|recipes\.page_all\|userId\|user_id" mealie/routes/recipe/recipe_crud_routes.py | head; grep -rniE "delete.*(user|account)" docs/docs | head; grep -rn "exceptions\.\|t(\"" mealie/routes/admin | head; grep -n "def t\b" -A30 mealie/lang/providers.py mealie/pkgs/i18n/json_provider.py | head -60
````
<details><summary>result, 9243 chars</summary>

````
36:        valid_group_user_ids = {user.id for user in all_users if user.group_id == group.id}
44:                        table.c.user_id.notin_(valid_group_user_ids),
48:                .values(user_id=default_user.id)
58:    valid_user_ids_all_groups = {user.id for user in all_users}
61:        delete_stmt = table.delete().where(table.c.user_id.notin_(valid_user_ids_all_groups))
mealie/db/models/users/users.py:32:    user_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("users.id"), index=True)
mealie/db/models/users/users.py:101:    owned_recipes_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"))
mealie/db/models/users/user_to_recipe.py:22:    user_id = Column(GUID, ForeignKey("users.id"), index=True, primary_key=True)
mealie/db/models/users/user_to_recipe.py:24:    recipe_id = Column(GUID, ForeignKey("recipes.id"), index=True, primary_key=True)
mealie/db/models/users/password_reset.py:16:    user_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
mealie/db/models/recipe/api_extras.py:43:    recipee_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("recipes.id"), index=True)
mealie/db/models/recipe/recipe.py:60:    user_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("users.id", use_alter=True), index=True)
mealie/db/models/recipe/recipe_timeline.py:24:    recipe_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("recipes.id"), nullable=False, index=True)
mealie/db/models/recipe/recipe_timeline.py:31:    user_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
mealie/db/models/recipe/assets.py:11:    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("recipes.id"), index=True)
mealie/db/models/recipe/settings.py:11:    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("recipes.id"), index=True)
mealie/db/models/recipe/shared.py:27:    recipe_id: FilterableColumn[GUID] = mapped_column(GUID, sa.ForeignKey("recipes.id"), nullable=False, index=True)
mealie/db/models/recipe/ingredient.py:512:    recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
mealie/db/models/recipe/ingredient.py:530:    referenced_recipe_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"), index=True)
mealie/db/models/recipe/comment.py:22:    recipe_id: Mapped[GUID] = mapped_column(GUID, Fore
... [6743 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie/spec && cat technical/translations.md technical/code.md technical/database.md technical/stored-data.md; awk '/^## /{g=/Goals/} g && /^[A-Z]/' $(find product -name '*.md') | head -60
````
<details><summary>result, 3921 chars</summary>

````
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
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
A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.
As an administrator I want to back up and restore the whole installation, so that no data is lost.
As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.
Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.
As a cook I want to sort recipes by categories, tags, tools and saved searches, so that I find the ones that fit the occasion.
As a home cook I want the recipes my family cooks in one pla
... [1421 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie && grep -n "_parse_plurals" -A20 mealie/pkgs/i18n/json_provider.py | tail -22; ls mealie/core/exceptions.py && cat mealie/core/exceptions.py; grep -rn "users\b.*delete\|delete.*users" mealie/routes mealie/services; grep -rn "deleteOne\|deleteUser" -B3 -A8 frontend/app/pages/admin/manage/users/index.vue; grep -n "response\|error\|alert" frontend/app/composables/api/api-client.ts frontend/app/plugins/axios.ts | head -30; grep -rn "ldap_user" tests --include=test_*.py | head
````
<details><summary>result, 8166 chars</summary>

````
22-            return value
23-        elif len(values) == 2:
24-            return values[0] if count == 1 else values[1]
25-        elif len(values) == 3:
26-            if count == 0:
27-                return values[0]
28-            else:
29-                return values[1] if count == 1 else values[2]
30-        else:
31-            return values[0]
32-
33-    def t(self, key: str, default=None, **kwargs) -> str:
34-        keys = key.split(".")
35-
36-        translation_value: dict | str = self.translations
37-        last = len(keys) - 1
--
54:                        translation_value = self._parse_plurals(translation_value, float(value))
55-                    translation_value = translation_value.replace("{" + key + "}", str(value))  # type: ignore
56-                return translation_value  # type: ignore
57-
58-        return default or key
mealie/core/exceptions.py
from sqlalchemy.exc import IntegrityError

from mealie.lang.providers import Translator


class UnexpectedNone(Exception):
    """Exception raised when a value is None when it should not be."""

    def __init__(self, message: str = "Unexpected None Value"):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f"{self.message}"


class PermissionDenied(Exception):
    """
    This exception is raised when a user tries to access a resource that they do not have permission to access.
    """

    pass


class RecursiveRecipe(Exception):
    """
    This exception is raised when a recipe references itself, either directly or indirectly.
    """

    pass


class SlugError(Exception):
    """
    This exception is raised when the recipe name generates an invalid slug.
    """

    pass


class MissingRequiredData(Exception):
    """
    This exception is raised when a full-replacement update is missing data that the
    resource cannot exist without.
    """

    pass


class NoEntryFound(Exception):
    """
    This exception is raised when a user tries to access a resource that does not exist.
    """

    pass


class MealPlanEntriesChanged(Exception):
    """
    This exception is raised when meal plan entries change during a reorder operation.
    """

    pass


class OpenAIServiceError(Exception):
    """
    This exception is raised when there is an error communicating with OpenAI services.
    """

    pass


class RateLimitError(Exception):
    """
    This exception is raised when an external API returns a rate limit (
... [5666 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, (p, old)
    open(p, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("    def _reassign_recipes"); b = s.index("    def get_by_username")
s = s[:a] + s[b:]
s = s.replace('''        self._reassign_recipes(self._query_one(value, match_key))
        entry''', '''        user = self._query_one(value, match_key)
        # Recipes of every group count: a user who moved to another group still owns those of the old one
        stmt = select(func.count()).select_from(RecipeModel).where(RecipeModel.user_id == user.id)
        if recipe_count := self.session.execute(stmt).scalar_one():
            raise UserOwnsRecipes(recipe_count)

        entry''')
s = s.replace("from sqlalchemy import select, update", "from sqlalchemy import func, select")
s = s.replace("from mealie.core.config import get_app_settings\n", "from mealie.core.config import get_app_settings\nfrom mealie.core.exceptions import UserOwnsRecipes\n")
open(p, "w").write(s)

sub("mealie/core/exceptions.py", '''class MealPlanEntriesChanged(Exception):''', '''class UserOwnsRecipes(Exception):
    """
    This exception is raised when a user who still owns recipes is to be deleted.
    """

    def __init__(self, recipe_count: int):
        self.recipe_count = recipe_count
        super().__init__(f"User still owns {recipe_count} recipes")


class MealPlanEntriesChanged(Exception):''')

p = "mealie/routes/admin/admin_management_users.py"
sub(p, '''        return self.mixins.delete_one(item_id)''', '''        try:
            return self.repo.delete(item_id)
        except UserOwnsRecipes as e:
            message = self.t("exceptions.user-owns-recipes", count=e.recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message)) from e
        except Exception as ex:
            self.mixins.handle_exception(ex)''')
sub(p, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.core.exceptions import UserOwnsRecipes\n")

sub("mealie/lang/messages/en-US.json", '''"email-conflict-error": "This email is already in use"''', '''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe. Hand it over or delete it before deleting the user. | This user still owns {count} recipes. Hand them over or delete them before deleting the user."''')

# tests
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()
s = s[:s.index("def test_delete_user_hands_recipes_to_household_member")]

old_rated = s[s.index("def test_delete_user_with_rated_and_favorited_recipe"):s.index("def _create_household_user")]
new_rated = old_rated.replace('''    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
    assert''', '''    response = api_client.post
... [6565 more characters]
````
<details><summary>result, 3055 chars</summary>

````
185-    assert response.status_code == 404
186-
187-
188:def test_admin_delete_group_with_recipes(session: Session, api_client: TestClient, admin_user: TestUser):
189-    """https://github.com/mealie-recipes/mealie/issues/5007"""
190-    user = build_unique_user(session, random_string(), api_client)
191-
192-    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
193-    assert response.status_code == 201
194-
195-    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
196-    assert response.status_code == 200
197-
198-    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
199-    assert response.status_code == 200
200-
201-    response = api_client.get(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
202-    assert response.status_code == 404
10:class TestUser:
11-    email: str
12-    user_id: UUID
13-    username: str
14-    full_name: str
15-    password: str
16-    _group_id: UUID
17-    _household_id: UUID
18-    token: Any
19-    auth_method = AuthMethod.MEALIE
20-    repos: AllRepositories
21-
22-    @property
23-    def group_id(self) -> str:
24-        return str(self._group_id)
25-
26-    @property
27-    def household_id(self) -> str:
28-        return str(self._household_id)

        if data.preferences:
            preferences = self.repos.group_preferences.get_one(value=item_id, key="group_id")
            preferences = mapper(data.preferences, preferences)
            group.preferences = self.repos.group_preferences.update(item_id, preferences)

        if data.ai_provider_settings:
            provider_settings = self.repos.group_ai_provider_settings.get_one(item_id)
            provider_settings = mapper(data.ai_provider_settings, provider_settings)
            group.ai_provider_settings = self.repos.group_ai_provider_settings.update(item_id, provider_settings)

        if data.name not in ["", group.name]:
            # only update the group if the name changed, since the name is the only field that can be updated
            group.name = data.name
            group = self.repo.update(item_id, group)

        return group

    @router.delete("/{item_id}", response_model=GroupOut)
    def delete_one(self, item_id: UUID4):
        item = self.repo.get_one(item_id)

        if item and len(item.users) > 0:
            raise HTTPException(
                status_code=sta
... [555 more characters]
````
</details>

**14. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
p = "tests/integration_tests/admin_tests/test_admin_group_actions.py"
s = open(p).read()
a = s.index("def test_admin_delete_group_with_recipes")
head, tail = s[:a], s[a:]
old = '''    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200
'''
assert old in tail
new = '''    # a user who owns recipes can't be deleted, so move them to another group: the recipe stays in the old one
    new_home = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token).json()
    response = api_client.get(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    moved = response.json() | {"group": new_home["group"], "household": new_home["household"]}
    response = api_client.put(api_routes.admin_users_item_id(user.user_id), json=moved, headers=admin_user.token)
    assert response.status_code == 200
'''
open(p, "w").write(head + tail.replace(old, new, 1))
EOF
python3 /tmp/edit2.py; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests/test_user_password_services.py 2>&1 | tail -40
````
<details><summary>result, 5054 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade b1020f328e98 -> b9e516e2d3b3, add household to recipe last made, household to foods, and household to tools
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T17:11:51: Running new model migration (migrate_recipe_last_made_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T17:11:51: Running new model migration (migrate_foods_on_hand_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T17:11:51: Running new model migration (migrate_tools_on_hand_to_household)
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T17:11:51: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T17:11:51: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T17:11:51: Recipe image backfill checked 0 recipes: 0 im
... [2554 more characters]
````
</details>

**15. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests/test_user_password_services.py > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/t.log | tail -20
````
<details><summary>result, 121 chars</summary>

````
1
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_rated_and_favorited_recipe
````
</details>

The one failure is my own edit: the recipe's author was in another group. I'll give that test two users in the same group.


**16. Bash** 
````
cat > /tmp/edit3.py <<'EOF'
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()
a = s.index("def test_delete_user_with_rated_and_favorited_recipe"); b = s.index("def _create_household_user")
test = s[a:b]
s = s[:a] + s[b:]
doc = test[test.index('    """'):test.index("    response = api_client.post(api_routes.recipes")]
new = '''def test_delete_user_with_rated_and_favorited_recipe(api_client: TestClient, admin_token):
''' + doc + '''    group = _create_group(api_client, admin_token, [])
    _, other_user_token = _create_household_user(api_client, admin_token, group, "Family")
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")
    recipe = _create_recipe(api_client, other_user_token)

    response = api_client.post(
        api_routes.users_id_ratings_slug(user_id, recipe["slug"]),
        json={"rating": 5, "isFavorite": True},
        headers=user_token,
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 200


'''
c = s.index("@pytest.mark.parametrize")
s = s[:c] + new + s[c:]
open(p, "w").write(s)
EOF
python3 /tmp/edit3.py; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests/test_user_password_services.py > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/t.log | tail -20; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py mealie/core/exceptions.py | tail -5
````
<details><summary>result, 2042 chars</summary>

````
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 9ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 3ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
712 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 8ms
Success: no issues found in 3 source files
[This command modified 1 file you've previously read: tests/integration_tests/admin_tests/test_admin_user_actions.py. Call Read before editing.]
````
</details>

Tests, lint and types pass. Now the spec: one rule is replaced, and the entries that repeat the old behaviour or name removed tests get updated.


**17. Bash** 
````
cat > /tmp/spec.py <<'EOF'
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, (p, old)
    open(p, "w").write(s.replace(old, new))
m = "spec/product/accounts/administration/managing-users-and-households.md"
sub(m, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

Verified by: integration test (test_delete_last_household_user_hands_recipes_to_group_member, test_delete_user_hands_recipes_to_household_member, test_delete_user_prefers_admin, test_delete_user_with_multiple_mealplans_and_shopping_lists)
''', '''#### A user who owns recipes cannot be deleted

As long as a user owns recipes, in whatever group, deleting the user answers 409 and nothing is deleted.
A sentence in detail.message says how many recipes have to be [handed over](../../cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner) or deleted first.
Recipes never pass to somebody else because their owner is deleted.

Why: People were surprised by recipes that were suddenly theirs.

Verified by: integration test (test_delete_moved_user_with_recipes_in_old_group_is_refused, test_delete_user_with_recipes_is_refused)
''')
sub(m, "Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.",
"Deleting an administrator account, one's own included, or removing another administrator's right is not refused on that ground, and nothing checks that an administrator remains.")
sub(m, "Every user row can be deleted, the administrator's own included.", "Every user row has a delete button, the administrator's own included.")
sub("spec/product/accounts/users/accounts-and-profiles.md", '''#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
Its API tokens, reset tokens and picture are removed.''', '''#### Deleting an account removes its tokens and picture

When an account is deleted, its API tokens, reset tokens and picture are removed.
An account that [owns recipes](../administration/managing-users-and-households.md#a-user-who-owns-recipes-cannot-be-deleted) is not deleted.''')
sub("spec/product/cooking/recipes/comments-ratings-sharing/general.md", "(test_delete_user_hands_recipes_to_household_member, test_delete_user_prefers_admin, test_delete_user_with_rated_and_favorited_recipe)", "(test_delete_user_removes_their_comments_and_timeline_events, test_delete_user_with_rated_and_favorited_recipe)")
EOF
python3 /tmp/spec.py && git status --short && git add -A mealie tests spec && git commit -qm "feat!: refuse to delete a user who owns recipes

DELETE
... [416 more characters]
````
<details><summary>result, 724 chars</summary>

````
 M mealie/core/exceptions.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M spec/product/cooking/recipes/comments-ratings-sharing/general.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
🔍 4 Total (in 47ms) 🔗 4 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
93c650f feat!: refuse to delete a user who owns recipes
6aee20a Start
````
</details>

**18. Bash** 
````
grep -n -A30 "Writing Style" CONTRIBUTING.md; git diff main --stat | tail -1; git diff main -- mealie
````
<details><summary>result, 8350 chars</summary>

````
20:## Writing Style
21-This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.
22-
23-**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.
24-
25-**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:
26-
27-- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
28-- Use one word for one meaning. Do not vary synonyms for style.
29-- Use active voice only. Do not use passive constructions.
30-- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
31-- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
32-- Put one instruction in each sentence.
33-- Do not use idioms, metaphors, or hedging.
34-- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
35-- Write comments that document what the code does only when the code is not self-documenting.
36-
37-The goal is text that each reviewer can understand in one read.
38-
39-### UI Text
40-New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.
41-
42-- Write what a person would naturally say on that screen. Read the string out loud in context.
43-- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
44-- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
45-- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
46-- Only edit `en-US.json`. All other locales are managed through Crowdin.
47-
48-### Tooltips and Hover
49-Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.
50-
 9 files changed, 135 insertions(+), 160 de
... [5850 more characters]
````
</details>

I'll restore the delete log line that the route lost, and rewrite the commit message to follow the repo's writing rules.


**19. Bash** 
````
python3 - <<'EOF'
p="mealie/routes/admin/admin_management_users.py"
s=open(p).read()
old='''        try:
            return self.repo.delete(item_id)
        except UserOwnsRecipes'''
assert old in s
s=s.replace(old,'''        try:
            user = self.repo.delete(item_id)
            self.logger.info(f"Deleting item with id {item_id}")
            return user
        except UserOwnsRecipes''')
open(p,"w").write(s)
EOF
uv run --frozen ruff check mealie 2>&1 | tail -1; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py > /tmp/t.log 2>&1; echo tests $?
git add -A mealie && git commit -q --amend -m "feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} answers 409 while the user owns recipes in
any group. The message gives the number of recipes. The administrator
must make sure that someone hands over or deletes them first.

Mealie does not give the recipes to a different user now. People did
not expect to get these recipes.
````
<details><summary>result, 103 chars</summary>

````
All checks passed!
tests 0
spec 0
d6cb86a feat!: refuse to delete a user who owns recipes
6aee20a Start
````
</details>

Deleting a user who still owns recipes now answers 409 and deletes nothing, and the automatic handing over is gone. It's committed on this branch.

The message in `detail.message` reads: "This user still owns 2 recipes. Hand them over or delete them before deleting the user." It has a singular form for one recipe. From reading the web app's code, it should show this as an error notice; I didn't run the web app.

The admin tests, the user repository test and the password service tests passed, as did lint and the spec check. After that run I only restored a log line, then re-ran lint, the user deletion tests and the spec check. I didn't run the full suite.

**Check before merging**
- **Who can clear the recipes:** only the owner or an admin of the recipe's group can hand them over or delete them. An administrator from another group can't do it directly.
- **Users who changed group:** recipes left in their old group also block deletion. The user can't reach them from the new group, so an admin of the old group has to act.
- **Deleting a group:** its users have to be removed first, so their recipes must now be handed over or deleted, or the users moved to another group.

**Tests:** I replaced the four tests for handing over with tests for the refusal. Two older tests needed a new setup: the one for rated and favourited recipes, and the one for deleting a group that has recipes.

**Spec changes you didn't ask for**
- "A user who owns recipes cannot be deleted" (new): recipes in every group count, including a former one.
- "Deleting an account removes its tokens and picture": replaces "Deleting an account keeps its recipes".
- "Administrators can delete administrators, themselves included": being an administrator still doesn't block deletion, though owning recipes now does.
- "Deleting your own account warns": every row has a delete button, which no longer means every user can be deleted.

No decisions changed. No kinds of verification changed, and there is nothing new to check by hand.
