# 0-2 / users


**1. Bash** 
````
git status && git log --oneline | head -5 && cat spec/README.md && ls spec ci && cat ci/check-spec.sh
````
<details><summary>result, 17983 chars</summary>

````
On branch users-change
nothing to commit, working tree clean
0ce3e8f Start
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
... [15483 more characters]
````
</details>

**2. Bash** 
````
find spec -type f | xargs wc -c; grep -rniE "delet.*user|user.*delet|hand(ed|ing)? over|transfer|reassign|owner" spec/product spec/technical spec/glossary.md 2>/dev/null; cat mealie/routes/admin/admin_management_users.py; grep -rn "users.delete\|def delete" mealie/routes mealie/repos mealie/services | head -60
````
<details><summary>result, 2143 chars</summary>

````
<persisted-output>
Output too large (30.6KB). Full output saved to: /root/.claude/projects/-work-mealie/7a400b6a-2a4b-40b4-a2ee-f7dc509b8aa3/tool-results/b3oih89sk.txt

Preview (first 2KB):
 10277 spec/README.md
   731 spec/technical/outgoing-requests.md
   200 spec/technical/database.md
  1016 spec/technical/sign-in.md
   443 spec/technical/code.md
   688 spec/technical/queries.md
   697 spec/technical/stored-data.md
   289 spec/technical/translations.md
   944 spec/technical/web-app.md
   523 spec/technical/ai-imports.md
 18675 spec/product/general.md
  2535 spec/product/accounts/administration/general.md
  2409 spec/product/accounts/administration/scheduled-tasks.md
  5092 spec/product/accounts/administration/ai-and-first-time-setup.md
 15619 spec/product/accounts/administration/backups-and-maintenance.md
 17139 spec/product/accounts/administration/managing-users-and-households.md
 15083 spec/product/accounts/users/sign-in-and-sessions.md
  3493 spec/product/accounts/users/general.md
  6308 spec/product/accounts/users/external-sign-in.md
  5675 spec/product/accounts/users/passwords-and-api-tokens.md
  8274 spec/product/accounts/users/registration.md
  9967 spec/product/accounts/users/accounts-and-profiles.md
  1127 spec/product/accounts/general.md
  1720 spec/product/cooking/recipes/cookbooks-organizers/general.md
 11147 spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
 15328 spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 15871 spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  3267 spec/product/cooking/recipes/general.md
 11206 spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
  8381 spec/product/cooking/recipes/importing/general.md
 13482 spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6396 spec/product/cooking/recipes/importing/ingredient-parsing.md
 12197 spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 12819 spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5754 spec/product/cooking/recipes/comments-ratings-sharing/comments.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
grep -rniE "delet.*(user|account|somebody|person)|(user|account).*delet|hand(ed|ing|s)? (over|to|on)|pass(es|ed)? (to|on)|take[sn]? over|reassign" spec/product spec/technical spec/glossary.md 
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
spec/product/general.md:68:Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.
spec/product/general.md:121:#### Deleting never takes along what somebody else wrote
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:13:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
spec/product/accounts/administration/managing-users-and-households.md:41:A group or household that still has users cannot be deleted: the answer is 400.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:82:Verified by: integration test (test_delete_last_household_user_hands_recipes_to_group_member, test_delete_user_hands_recipes_to_household_member, test_delete_user_prefers_admin, test_delete_user_with_multiple_mealplans_and_shopping_lists)
spec/product/accounts/administration/managing-users-and-households.md:94:When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
spec/product/accounts/administration/managing-users-and-households.md:101:When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.
spec/product/accounts/administration/managing-users-and-households.md:125:Reading, or deleting, a group, household or user by an id that does not exist answers 404.
spec/product/accounts/administration/managing-users-and-households.md:172:A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
spec/product/accounts/administration/managing-users-and-households.md:173:While any user belongs to it the answer is 400 wi
... [7539 more characters]
````
</details>

**4. Bash** 
````
cat mealie/routes/admin/admin_management_users.py; grep -rn "users.delete\|def delete\b\|def delete(" mealie/routes/users mealie/routes/admin mealie/routes/_base mealie/repos mealie/services/user_services
````
<details><summary>result, 4043 chars</summary>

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
... [1543 more characters]
````
</details>

**5. Bash** 
````
cat mealie/repos/repository_users.py; sed -n 55,215p spec/product/accounts/administration/managing-users-and-households.md; sed -n 110,200p spec/product/general.md
````
<details><summary>result, 16635 chars</summary>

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
... [14135 more characters]
````
</details>

**6. Bash** 
````
sed -n 170,192p spec/product/cooking/recipes/comments-ratings-sharing/general.md; sed -n 30,50p spec/product/cooking/meal-plan/feed-webhooks-and-history.md; sed -n 110,130p spec/product/cooking/shopping-lists/lists-and-items.md; cat spec/product/accounts/administration/general.md; sed -n 265,320p spec/product/accounts/administration/managing-users-and-households.md; cat spec/technical/{database,stored-data,queries,code,translations,web-app}.md
````
<details><summary>result, 10065 chars</summary>

````
Verified by: integration test

#### Deleting a recipe removes its additions

Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.

Verified by: integration test

#### Deleting a user removes their additions

Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
Share links remain, since they record no creator.

Verified by: integration test (test_delete_user_hands_recipes_to_household_member, test_delete_user_prefers_admin)

#### Averages are not recalculated on user deletion

After a user is deleted, the recipes they rated keep the old average until another rating record of the recipe is added or changed.

Verified by: integration test

#### A copy starts without history

#### Planned recipes enter the recipe history

A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back.
A recipe already made today gets nothing more.

Verified by: unit test (test_no_mealplans)

#### Deleting a recipe or a user removes their entries

When a recipe is deleted, the entries that plan it are removed with it.
When a user is deleted, the entries they made are removed with them.

Verified by: integration test (test_delete_user_with_multiple_mealplans_and_shopping_lists, test_delete_user_prefers_admin)

### Calendar feed in detail

The secret feed address returns an iCalendar file whose content and look are set by query parameters.

Verified by: integration test


#### Changing a list

Changing a list renames it, sets its extras or hands it to another owner.
It changes neither its items nor its label order.

Verified by: integration test (test_shopping_lists_update_one, test_update_list_doesnt_change_list_labels)

#### Deleting a list removes what is on it

Deleting a list removes it with its items, recipe records and label order.
Deleting a user removes the lists they own.

Verified by: integration test (test_shopping_lists_delete_one)

#### A change of items counts as a change of the list

Adding, changing or deleting items moves the list's last-updated time forward.

Verified by: integration test (test_bulk_modify_shopping_list_items_updates_shopping_list, test_modify_shopping_list_items_updates_shopping_list)

# Rules for all of administration

Administrators run the installation
... [7565 more characters]
````
</details>

**7. Bash** 
````
cat mealie/routes/_base/mixins.py; sed -n 250,300p mealie/repos/repository_generic.py; cat mealie/db/models/users/users.py; grep -rnE "user_id|owner|hand_over|recipes_to|new_owner" tests --include=*.py | grep -iE "delet|hand|owner" | head -40; grep -rnE "def test_.*delete.*(user|household|group)|def test_.*(user).*delete|hands_recipes|admin_users_item_id" tests | head -60
````
<details><summary>result, 2199 chars</summary>

````
<persisted-output>
Output too large (30.5KB). Full output saved to: /root/.claude/projects/-work-mealie/7a400b6a-2a4b-40b4-a2ee-f7dc509b8aa3/tool-results/bt9z3bnpx.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**8. Bash** 
````
sed -n 60,260p mealie/routes/_base/mixins.py; sed -n 250,300p mealie/repos/repository_generic.py
````
<details><summary>result, 4790 chars</summary>

````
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
            )
        elif isinstance(ex, sqlalchemy.exc.IntegrityError):
            if is_unique_violation(ex):
                msg = "This item already exists."
            raise HTTPException(
                status.HTTP_409_CONFLICT,
                detail=ErrorResponse.respond(message=msg, exception=str(ex)),
            )
        else:
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST,
                detail=ErrorResponse.respond(message=msg, exception=str(ex)),
            )

    def create_one(self, data: C) -> R | None:
        item: R | None = None
        try:
            item = self.repo.create(data)
        except Exception as ex:
            self.handle_exception(ex)

        return item

    def get_one(self, item_id: int | str | UUID4, key: str | None = None) -> R:
        item = self.repo.get_one(item_id, key)

        if not item:
            raise not_found("Not found.")

        return item

    def update_one(self, data: U, item_id: int | str | UUID4) -> R:
        item = self.repo.get_one(item_id)

        if not item:
            raise not_found("Not found.")

        try:
            item = self.repo.update(item_id, data)  # type: ignore
        except Exception as ex:
            self.handle_exception(ex)

        return item

    def patch_one(self, data: U, item_id: int | str | UUID4) -> R:
        item = self.repo.get_one(item_id)

        if not item:
            raise not_found("Not found.")

        try:
            item = self.repo.patch(item_id, data.model_dump(exclude_unset=True, exclude_defaults=True))
        except Exception as ex:
            self.handle_exception(ex)

        return item

    def delete_one(self, item_id: int 
... [2290 more characters]
````
</details>

**9. Bash** 
````
cat mealie/db/models/users/users.py; grep -rnE "def test_.*delet.*user|def test_.*user.*delet|hands_recipes|admin_users_item_id\(" tests | head -50; grep -rn "user_id" mealie/db/models/recipe/recipe.py; grep -rn "users.delete\|\.users\.delete" mealie tests dev | head -30
````
<details><summary>result, 18554 chars</summary>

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
... [16054 more characters]
````
</details>

**10. Bash** 
````
grep -rnE "hands_recipes|test_delete_user" tests; ls tests/integration_tests/user_tests tests/integration_tests/admin_tests 2>/dev/null; cat mealie/lang/messages/en-US.json | head -80; grep -rn "user" mealie/lang/messages/en-US.json
````
<details><summary>result, 5576 chars</summary>

````
tests/integration_tests/admin_tests/test_admin_user_actions.py:141:def test_delete_user(api_client: TestClient, admin_token, unique_user: TestUser):
tests/integration_tests/admin_tests/test_admin_user_actions.py:146:def test_delete_user_with_multiple_mealplans_and_shopping_lists(
tests/integration_tests/admin_tests/test_admin_user_actions.py:179:def test_delete_user_with_rated_and_favorited_recipe(
tests/integration_tests/admin_tests/test_admin_user_actions.py:231:def test_delete_user_hands_recipes_to_household_member(api_client: TestClient, admin_token):
tests/integration_tests/admin_tests/test_admin_user_actions.py:271:def test_delete_user_prefers_admin(api_client: TestClient, admin_token):
tests/integration_tests/admin_tests/test_admin_user_actions.py:323:def test_delete_last_household_user_hands_recipes_to_group_member(api_client: TestClient, admin_token):
tests/integration_tests/admin_tests/test_admin_user_actions.py:350:def test_delete_moved_user_hands_recipes_to_member_of_recipe_group(api_client: TestClient, admin_token):
tests/integration_tests/admin_tests:
test_admin_about.py
test_admin_ai_providers.py
test_admin_backup.py
test_admin_group_actions.py
test_admin_household_actions.py
test_admin_user_actions.py

tests/integration_tests/user_tests:
test_oidc_logout.py
test_oidc_native.py
test_reverse_proxy_login.py
test_user_api_token.py
test_user_crud.py
test_user_images.py
test_user_login.py
test_user_password_services.py
test_user_registration.py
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
        "and-amou
... [3076 more characters]
````
</details>

I've read the spec and the deletion code. Next I'm reading the existing tests closely, because some prove spec rules unrelated to handing over recipes.


**11. Bash** 
````
cat tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 165,230p tests/integration_tests/admin_tests/test_admin_group_actions.py; sed -n 365,400p tests/fixtures/fixture_users.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 75,110p mealie/lang/messages/en-US.json; grep -rn "delete_one\|\.t(\"exceptions" mealie/routes/admin | head; grep -rn "def registered_exceptions" -A10 mealie/routes/_base
````
<details><summary>result, 22670 chars</summary>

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
... [20170 more characters]
````
</details>

**12. Bash** 
````
sed -n 1,50p spec/product/accounts/administration/managing-users-and-households.md; sed -n 222,262p spec/product/accounts/administration/managing-users-and-households.md; grep -rniE "recipe.{0,40}owner|owner.{0,40}recipe|owns? .{0,20}recipe" spec/product; grep -rn "admin_users\|users_item_id\|/api/admin/users" tests mealie --include=*.py | grep delete
````
<details><summary>result, 10444 chars</summary>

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


An account created by an administrator uses the Mealie sign-in method unless the request names LDAP, OIDC or reverse proxy.
It is answered with 201.

Verified by: integration test

#### Editing a user replaces the whole record

PUT /api/admin/users/{id} takes the full user.
Optional values left out fall back to their defaults rather than staying: the permissions and the administrator flag become off and the sign-in method becomes Mealie.

Verified by: integration test

#### An administrator's edit does not set a password

Editing a user has no password field.
An administrator who wants a user 
... [7944 more characters]
````
</details>

**13. Bash** 
````
cat mealie/lang/providers.py mealie/pkgs/i18n/*.py; grep -rn '|' mealie/lang/messages/en-US.json | head; grep -rn "count=" mealie --include=*.py | head; sed -n 30,130p mealie/db/models/group/group.py
````
<details><summary>result, 9660 chars</summary>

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
from .json_provider import *
from .provider_factory import *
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
            if 
... [7160 more characters]
````
</details>

**14. Bash** 
````
grep -rniE "transfer|hand(ed)? over|reassign|delet(e|ing|ed) (a |the )?user|user is deleted" docs/docs --include=*.md | grep -vi changelog | head -20; grep -niE "delete.*user|user.*delet|confirm-delete" frontend/app/lang/messages/en-US.json; grep -rn "detail" frontend/app/plugins/axios.ts; sed -n 80,125p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; grep -rn "user_id" mealie/services/recipe/recipe_service.py | head -30
````
<details><summary>result, 6419 chars</summary>

````
docs/docs/news/surveys/2024-october/q9.md:231:> Make shopping lists easier to navigate to on mobile PWA, such as allow the shopping list to be opened when the PWA is first launched, so that it opens automatically when I open mealie at the supermarket. Allow the user to move items from one shopping list to another. It looks like there is a "Transfer" function, but it does not work for me. Simplify the UI for adding items, or explain the concept of notes vs. foods better.
docs/docs/news/surveys/2024-october/q9.md:243:> I'm currently on it to obtain the shopping list via N8N in order to transfer it into Microsoft To Do App. Because the ToDo App is our central app to maintain all! shopping activities. Using Shopping List in Mealie would require to start swapping between two Apps/Lists. So, what to improve? Integration/Ingestion (automated) of Shopping Lists into other Services, e.g. Microsoft ToDo. 😉
docs/docs/news/surveys/2024-october/q10.md:195:> I would like a way to be able to check off meals. For example, I often plan out meals but have something come up and don't make them on a given day. It's then rather difficult to go back and see what recipes I had bought ingredients for. Perhaps, if unchecked, the meal automatically shifts to the next available day (dinner remains dinner, lunch as lunch, etc). Or, praise, there is a section to see skipped meals and quickly reassign to a new day.
72:    "confirm-delete-generic": "Are you sure you want to delete this?",
154:    "confirm-delete-generic-with-name": "Are you sure you want to delete this {name}?",
155:    "confirm-delete-own-admin-account": "Please note that you are trying to delete your own admin account! This action cannot be undone and will permanently delete your account?",
174:    "confirm-delete-generic-items": "Are you sure you want to delete the following items?",
998:    "user-can-organize-group-data-hint": "Create, edit, and delete foods, units, tags, categories, tools, labels, and recipe actions shared across the group.",
1086:      "confirm-delete-recipes": "Are you sure you want to delete the following recipes? This action cannot be undone.",
1269:    "group-delete-note": "Groups with users or households cannot be deleted",
1270:    "household-delete-note": "Households with users cannot be deleted"
41:function getErrorDetailMessage(detail: unknown): string | null {
42:  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
43:    return detai
... [3919 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(p, a, b, n=1):
    s = open(p).read()
    assert s.count(a) == n, (p, a, s.count(a))
    open(p, "w").write(s.replace(a, b))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("        self._reassign_recipes(")
s = s[:a] + '''        user = self._query_one(value, match_key)
        recipe_count = self.session.scalar(
            select(func.count()).select_from(RecipeModel).where(RecipeModel.user_id == user.id)
        )
        if recipe_count:
            raise UserOwnsRecipesError(recipe_count)

''' + s[a:].split("\n", 1)[1]
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
s = s[:a] + s[b:]
s = s.replace("from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
s = s.replace("settings = get_app_settings()\n", '''settings = get_app_settings()


class UserOwnsRecipesError(Exception):
    def __init__(self, recipe_count: int) -> None:
        super().__init__(f"User owns {recipe_count} recipes")
        self.recipe_count = recipe_count
''')
open(p, "w").write(s)

p = "mealie/routes/admin/admin_management_users.py"
sub(p, '''    def delete_one(self, item_id: UUID4):
        return self.mixins.delete_one(item_id)
''', '''    def delete_one(self, item_id: UUID4):
        try:
            return self.repo.delete(item_id)
        except UserOwnsRecipesError as e:
            message = self.t("exceptions.user-owns-recipes", count=e.recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message)) from e
        except Exception as ex:
            self.mixins.handle_exception(ex)
''')
sub(p, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.repos.repository_users import UserOwnsRecipesError\n")

sub("mealie/lang/messages/en-US.json", '''"email-conflict-error": "This email is already in use"''', '''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user owns {count} recipe, which has to be handed over or deleted first | This user owns {count} recipes, which have to be handed over or deleted first"''')

# tests
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
sub(p, '''    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.post(
        api_routes.users_id_ratings_slug''', '''    _, owner_token = _create_household_user(api_client, admin_token, "Home", "Family")
    slug = _create_recipe(api_client, owner_token)["slug"]

    response = api_client.post(
        api_routes.users_id_ratings_slug''')

s = open(p).read()
a = s.index("def test_delete_user_hands_recipes_to_household_member(")
s = s[:a] + '''def _create_recipe(api_client: TestClient, token: dict) -> dict:
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, hea
... [11978 more characters]
````
<details><summary>result, 5675 chars</summary>

````
10:class TestUser:
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 5ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 3ms
1 file reformatted, 711 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 2 source files
[INFO|migration|L611] 2027-01-01T19:22:56: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T19:22:56: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T19:22:56: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T19:22:56: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:22:56: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T19:22:56: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T19:22:56: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T19:22:56: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T19:22:56: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T19:22:56: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T19:22:56: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T19:22:56: Converted 0 recipe times to structured durations and cleared 0 empty o
... [3175 more characters]
````
</details>

Lint, types and the markdown checks pass, but log noise hid the test summary. I'm rerunning the tests to see the result.


**16. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests/test_user_crud.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/t.log | tail -30
````
<details><summary>result, 392 chars</summary>

````
1
E       AttributeError: 'TestUser' object has no attribute '_group_name'
E       assert 404 == 200
E        +  where 404 = <Response [404 Not Found]>.status_code
FAILED tests/integration_tests/admin_tests/test_admin_group_actions.py::test_admin_delete_group_with_recipes
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_rated_and_favorited_recipe
````
</details>

Both failures are mistakes in my test setup: a fixture attribute that doesn't exist, and a recipe owner I put in a different group from the rater.


**17. Bash** 
````
python3 -I - <<'EOF'
p = "tests/integration_tests/admin_tests/test_admin_group_actions.py"
s = open(p).read()
s = s.replace('{"group": admin_user._group_name, "household": admin_user._household_name}', '{"group": settings.DEFAULT_GROUP, "household": settings.DEFAULT_HOUSEHOLD}')
if "settings = get_app_settings()" not in s:
    s = s.replace('    user = build_unique_user(session, random_string(), api_client)\n\n    response = api_client.post(api_routes.recipes', '    settings = get_app_settings()\n    user = build_unique_user(session, random_string(), api_client)\n\n    response = api_client.post(api_routes.recipes')
if "import get_app_settings" not in s:
    s = s.replace("from mealie.", "from mealie.core.config import get_app_settings\nfrom mealie.", 1)
open(p, "w").write(s)
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()
s = s.replace('''    _, owner_token = _create_household_user(api_client, admin_token, "Home", "Family")
    slug''', '''    group = api_client.get(api_routes.users_self, headers=unique_user_fn_scoped.token).json()
    _, owner_token = _create_household_user(api_client, admin_token, group["group"], group["household"])
    slug''')
open(p, "w").write(s)
EOF
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests/test_user_crud.py tests/integration_tests/user_recipe_tests/test_recipe_owner.py tests/unit_tests/test_alembic*.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/t.log | tail -30; ls tests/unit_tests; grep -rln "en-US.json\|messages" tests/unit_tests | head
````
<details><summary>result, 2352 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.35ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
712 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.22ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 14ms
All checks passed!
0
__init__.py
__pycache__
core
ingredient_parser
pkgs
repository_tests
schema_tests
services_tests
test_ai_prompt_overrides_migration.py
test_alembic.py
test_auto_init_config.py
test_backfill_ai_provider_settings_migration.py
test_body_size_limit_middleware.py
test_clear_legacy_organizer_join_tables_migration.py
test_code_generation.py
test_config.py
test_drop_recipe_cook_time_migration.py
test_exceptions.py
test_locale_config.py
test_main.py
test_meal_plan_recipe_scale_migration.py
test_oidc_native_client.py
test_oidc_redirect_url.py
test_oidc_ssl.py
test_recipe_export_types.py
test_recipe_image_backfill.py
test_recipe_parser.py
test_recipe_step_duration.py
test_security.py
test_session_cookie.py
test_spa_recipe_ingredients.py
test_spa_static_files.py
test_structured_recipe_times_migration.py
test_utils.py
validator_tests
tests/unit_tests/services_tests/event_bus_service/test_event_types.py
tests/unit_tests/services_tests/scheduler/tasks/test_create_timeline_events.py
tests/unit_tests/services_tests/test_recipe_import_workflow.py
tests/unit_tests/services_tests/test_openai_service.py
````
</details>

**18. Bash** 
````
tail -3 /tmp/t.log; git diff mealie spec; git status --short; grep -rn -B3 -A14 "function deleteUser\|async function deleteUser" frontend/app/pages/admin/manage/users 2>/dev/null | head -40
````
<details><summary>result, 12190 chars</summary>

````
[INFO|init_db|L134] 2027-01-01T19:25:08: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T19:25:08: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T19:25:08: Generating Default User
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..914b4c5 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "user-owns-recipes": "This user owns {count} recipe, which has to be handed over or deleted first | This user owns {count} recipes, which have to be handed over or deleted first"
     },
     "notifications": {
         "generic-created": "{name} was created",
diff --git a/mealie/repos/repository_users.py b/mealie/repos/repository_users.py
index 7634b3f..f6067d9 100644
--- a/mealie/repos/repository_users.py
+++ b/mealie/repos/repository_users.py
@@ -2,7 +2,7 @@ import random
 import shutil
 
 from pydantic import UUID4
-from sqlalchemy import select, update
+from sqlalchemy import func, select
 
 from mealie.assets import users as users_assets
 from mealie.core.config import get_app_settings
@@ -16,6 +16,12 @@ from .repository_generic import GroupRepositoryGeneric
 settings = get_app_settings()
 
 
+class UserOwnsRecipesError(Exception):
+    def __init__(self, recipe_count: int) -> None:
+        super().__init__(f"User owns {recipe_count} recipes")
+        self.recipe_count = recipe_count
+
+
 class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
     def update_password(self, id, password: str):
         entry = self._query_one(match_value=id)
@@ -60,40 +66,18 @@ class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
                 # do not update the default user in demo mode
                 return user_to_delete
 
-        self._reassign_recipes(self._query_one(value, match_key))
+        user = self._query_one(value, match_key)
+        recipe_count = self.session.scalar(
+            select(func.count()).select_from(RecipeModel).where(RecipeModel.user_id == user.id)
+        )
+        if recipe_count:
+            raise UserOwnsR
... [9690 more characters]
````
</details>

Tests exit 0 and the diff looks right. Next I'll check CONTRIBUTING's rules for commit messages, then commit and run the spec check CI uses.


**19. Bash** 
````
grep -n -A25 "Writing Style" CONTRIBUTING.md
````
<details><summary>result, 2155 chars</summary>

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
````
</details>

**20. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} answers 409 while the user owns recipes.
The message gives the number of recipes. The server deletes nothing.
The server no longer gives the recipes to a different user. That result surprised people.

An administrator must hand over or delete the recipes first.
EOF
sh ci/check-spec.sh main; echo "exit $?"; git status --short; git log --oneline | head -2
````
<details><summary>result, 252 chars</summary>

````
🔍 4 Total (in 29ms) 🔗 4 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
4f0bd68 feat!: refuse to delete a user who owns recipes
0ce3e8f Start
````
</details>

`DELETE /api/admin/users/{id}` now answers 409 while the user owns recipes, and deletes nothing. The automatic handing over is gone, and the change is committed on `users-change`.

The message reads, for example, "This user owns 2 recipes, which have to be handed over or deleted first". I changed only the server. The web app already shows `detail.message` as a notice.

The admin tests, user CRUD, user repository and recipe owner tests pass, as do ruff and the spec check. mypy passes on the two server files I changed. I didn't run the full suite or test against PostgreSQL.

**Check this before you release:** recipes can only be handed over or deleted from inside their own group, so an administrator of another group can't clear them.
- This matters for a user who was moved to another group and still owns recipes in the old one. Someone who is an administrator in the old group has to hand them over.
- If the old group has no administrator, you have to move or create one there first.
- Deleting the old group, once it has no users, also removes its recipes.

**Spec changes in `product/`:**
- **A user who owns recipes cannot be deleted:** replaces the handing-over rule, and counts recipes in every group.
- **Administrators can delete administrators, themselves included:** now says an administrator who owns recipes can't be deleted either.
- **Deleting your own account warns:** "every user row can be deleted" became "every user row has a delete button".

No decisions and no kinds of verification changed, and there is nothing new to check by hand.

**Tests:** the old handing-over tests also proved other rules (removal of comments, ratings, timeline events and meal plan entries, surviving share links, lower-case e-mails). I moved those checks into new tests and updated the names in the spec. I also changed two existing tests that deleted a user who still had recipes:
- The rating and favourite regression test now rates someone else's recipe.
- The group deletion test now moves the user away instead of deleting them.

In demo mode, deleting the default user still answers as if it worked and changes nothing, even when that user owns recipes.
