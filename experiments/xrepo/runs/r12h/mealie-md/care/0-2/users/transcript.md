# 0-2 / users


**1. Bash** 
````
cat spec/README.md && ls spec spec/* && git status && git log --oneline | head -5 && cat ci/check-spec.sh
````
<details><summary>result, 17549 chars</summary>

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
... [15049 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/admin/admin_management_users.py; grep -rniE "delete.*user|user.*delet|reassign|hand(ed)? ?over|transfer" mealie spec tests docs --include=*.py --include=*.md --include=*.json -l | grep -v "lang/messages/\|locales/" | head -50
````
<details><summary>result, 6597 chars</summary>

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
... [4097 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_users.py; cat mealie/routes/_base/mixins.py; cat spec/product/accounts/administration/managing-users-and-households.md spec/product/accounts/general.md spec/product/general.md spec/product/accounts/administration/general*.md; ls -R spec/product spec/glossary.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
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
grep -rniE "recipe" spec/product/accounts spec/technical | head -60; grep -rniE "(delet|remov).{0,60}(user|account|owner|member)|(user|account|owner|member).{0,60}(delet|remov)" spec; cat spec/technical/stored-data.md spec/technical/database.md spec/technical/code.md spec/technical/translations.md
````
<details><summary>result, 22294 chars</summary>

````
spec/product/accounts/administration/general.md:8:As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.
spec/product/accounts/administration/scheduled-tasks.md:13:While the application runs, meal plan webhooks are sent every 5 minutes, lockouts are checked hourly, and clean-ups and the recipe history run daily at DAILY_SCHEDULE_TIME (server local time, 23:45 by default and when not written as "Households":MM).
spec/product/accounts/administration/scheduled-tasks.md:20:Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
spec/product/accounts/administration/scheduled-tasks.md:64:#### Trimming lists also tidies recipe links
spec/product/accounts/administration/scheduled-tasks.md:66:When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
spec/product/accounts/administration/ai-and-first-time-setup.md:103:Two switches are offered: public access, off by default, which sets whether the group and household are private and their recipes public; and seed data, on by default, which adds foods and units in the chosen language.
spec/product/accounts/administration/ai-and-first-time-setup.md:121:The last step links to backup restore, recipe migration, creating or importing a recipe, user management and the own profile, and its Home button opens the group's page.
spec/product/accounts/administration/backups-and-maintenance.md:86:The administration shows the running and latest version and the main settings, says which of e-mail, LDAP, OIDC, reverse proxy sign-in and base URL are set up, and counts recipes (also uncategorized and untagged), users, households and groups of the whole installation.
spec/product/accounts/administration/backups-and-maintenance.md:101:On request an administrator removes recipe images that are not .webp, recipe folders whose name is not a UUID, or the content of the temp folder.
spec/product/accounts/administration/backups-and-maintenance.md:125:#### Zip files uploaded to recipes are not in backups
spec/product/accounts/administration/backups-and-maintenance.md:127:Every file ending in .zip is left out of a backup, also one stored as a recipe attachment.
spec/product/accounts/administration/backups-and-maintenance.md:128:Because a restore replaces the recipe folder as a who
... [19794 more characters]
````
</details>

**5. Bash** 
````
cat mealie/db/models/users/users.py; grep -rn "ForeignKey(\"users.id\|user_id\b.*ForeignKey\|owner" mealie/db/models | head -40; cat mealie/lang/messages/en-US.json; cat mealie/routes/_base/base_controllers.py; grep -rn "users.delete\|\.delete_one\b" mealie --include=*.py | grep -i user; grep -rn "admin_users\|/admin/users\|admin_users_item" tests | grep -i delete
````
<details><summary>result, 28416 chars</summary>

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
... [25916 more characters]
````
</details>

**6. Bash** 
````
cat spec/product/accounts/administration/managing-users-and-households.md
````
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
sed -n 55,130p spec/product/accounts/users/accounts-and-profiles.md; sed -n 200,240p spec/product/accounts/users/accounts-and-profiles.md; sed -n 150,240p spec/product/cooking/recipes/comments-ratings-sharing/general.md
````
<details><summary>result, 6444 chars</summary>

````
#### Users have a profile picture

A new account gets one of the default pictures.
A user can upload a picture for their own account only; it is stored as WebP.
Profile pictures are served at /api/media/users/{id}/profile.webp to anyone, without signing in.

Verified by: integration test

#### Administrators manage the accounts of all groups

Only administrators use /api/admin/users.
They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).

Verified by: integration test

#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
Its API tokens, reset tokens and picture are removed.

Verified by: integration test

### Profile and account calls

Reading, replacing, creating and deleting accounts, and their pictures.

Verified by: integration test

#### A profile update replaces the whole profile

PUT /api/users/{id} requires email, and omitted fields fall back to defaults, among them advanced off, announcements shown and sign-in method Mealie.
A non-administrator who omits a permission, group or household they have is refused with 403.

Verified by: end-to-end test

#### Users can change their own sign-in method

The profile update stores the sign-in method sent, so a user can move their own account for instance from OIDC to Mealie; it is not treated as a permission.

Verified by: integration test

#### A taken name in a profile update

Changing one's username or email to one already stored answers 400 Failed to update user, not the 409 that creating an account gives.
The email is lower-cased; the username is kept as typed.

Verified by: integration test

#### Creating an account as administrator

POST /api/admin/users answers 201, or 409 for a username or email that is taken.
The username keeps its letter case, the group and household are given by name, and no mail is sent.

Verified by: integration test

#### Administrators are not stopped from deleting themselves

The delete call for accounts has no check against the caller's own id or against removing the last administrator.

Verified by: integration test

#### Uploading a profile picture

POST /api/users/{id}/image takes a multipart file field profile, ignores its fil
... [3944 more characters]
````
</details>

**8. Bash** 
````
cat tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 170,220p tests/integration_tests/admin_tests/test_admin_group_actions.py; grep -rn "_reassign\|reassign\|users\.delete(" mealie tests; grep -rn "ErrorResponse.respond" mealie/routes | grep -i 409 | head; grep -rn "HTTP_409\|409" mealie/routes | head -20
````
<details><summary>result, 18293 chars</summary>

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
... [15793 more characters]
````
</details>

**9. Bash** 
````
cat mealie/schema/response/responses.py; grep -n "def t\b" -A30 mealie/pkgs/i18n/json_provider.py; sed -n 1,80p mealie/routes/admin/admin_management_households.py; grep -n "def delete" -A30 mealie/repos/repository_generic.py; sed -n 55,75p mealie/db/models/recipe/recipe.py
````
<details><summary>result, 9073 chars</summary>

````
from enum import StrEnum

from pydantic import BaseModel

from mealie.schema._mealie import MealieModel


class ErrorResponse(BaseModel):
    message: str
    error: bool = True
    exception: str | None = None

    @classmethod
    def respond(cls, message: str, exception: str | None = None) -> dict:
        """
        This method is an helper to create an object and convert to a dictionary
        in the same call, for use while providing details to a HTTPException
        """
        return cls(message=message, exception=exception).model_dump()


class SuccessResponse(BaseModel):
    message: str
    error: bool = False

    @classmethod
    def respond(cls, message: str = "") -> dict:
        """
        This method is an helper to create an object and convert to a dictionary
        in the same call, for use while providing details to a HTTPException
        """
        return cls(message=message).model_dump()


class FileTokenResponse(MealieModel):
    file_token: str

    @classmethod
    def respond(cls, token: str) -> dict:
        """
        This method is an helper to create an object and convert to a dictionary
        in the same call, for use while providing details to a HTTPException
        """
        return cls(file_token=token).model_dump()


class SSEDataEventStatus(StrEnum):
    PROGRESS = "progress"
    DONE = "done"
    ERROR = "error"


class SSEDataEventBase(BaseModel): ...


class SSEDataEventMessage(SSEDataEventBase):
    message: str


class SSEDataEventDone(SSEDataEventBase):
    slug: str
33:    def t(self, key: str, default=None, **kwargs) -> str:
34-        keys = key.split(".")
35-
36-        translation_value: dict | str = self.translations
37-        last = len(keys) - 1
38-
39-        for i, k in enumerate(keys):
40-            if k not in translation_value:
41-                break
42-
43-            try:
44-                translation_value = translation_value[k]  # type: ignore
45-            except Exception:
46-                break
47-
48-            if i == last:
49-                for key, value in kwargs.items():
50-                    translation_value = cast(str, translation_value)
51-                    if value is None:
52-                        value = ""
53-                    if key == "count":
54-                        translation_value = self._parse_plurals(translation_value, float(value))
55-                    translation_value = translation_value.replace("{" + key + "}", str(value))  # type: igno
... [6573 more characters]
````
</details>

**10. Bash** 
````
cat mealie/routes/_base/mixins.py; cat mealie/core/exceptions.py; sed -n 360,400p tests/fixtures/fixture_users.py; grep -rn "delete" mealie/routes/users/*.py; sed -n 655,690p mealie/services/recipe/recipe_service.py; grep -n "_parse_plurals" -A20 mealie/pkgs/i18n/json_provider.py; grep -rn "def can_delete\|def can_update\|def _pre_update_check\|def delete_one\|def bulk_delete\|def delete_recipes\|def assign\|def delete_many" -A22 mealie/services/recipe/recipe_service.py mealie/services/recipe/recipe_bulk_service.py 2>/dev/null | head -90
````
<details><summary>result, 18553 chars</summary>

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
       
... [16053 more characters]
````
</details>

**11. Bash** 
````
sed -n 100,400p spec/product/general.md | grep -n -B3 -A8 -iE "delet|remov|error|language|translat|number|409"; grep -rn -iE "owner|owns" spec/product | grep -iE "recipe|change|hand" 
````
<details><summary>result, 13057 chars</summary>

````
12-
13-Verified by: integration test
14-
15:#### A removed file is really gone
16-
17:When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404.
18-Files stayed reachable without sign-in after people thought they had taken them away.
19-
20-Verified by: integration test
21-
22:#### Deleting never takes along what somebody else wrote
23-
24:When a person deletes something, what other people wrote stays and can still be read in the same place.
25:If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
26-The one exception is a recipe: it goes with all that was written about it.
27-
28-Verified by: integration test
29-
30-#### Times are sent with their time zone
31-
32-Every time field added from now on is returned in ISO 8601 UTC ending in Z.
33-Times without a zone were shown hours off, and evening entries landed on the next day.
--
36-
37-#### Spaces alone are no text
38-
39:In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422.
40:Blank entries looked like a fault and could hardly be tapped to remove them.
41-
42-Verified by: integration test
43-
44-#### What people type loads nothing from elsewhere
45-
46-Every further place that shows text typed by people loads no image or other content from an outside address named in it, and shows such an address as a link to tap.
47-A remote picture tells its host who is reading, and breaks when it moves.
48-
--
65-#### An uploaded file is judged by its content
66-
67-Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
68:Renamed phone files failed with errors nobody understood.
69-
70-Verified by: integration test
71-
72:#### Error sentences show nothing of the server's insides
73-
74-In every answer and report message added from now on, the sentence for people contains no exception text, stack trace, server path or library name; those go to the server log.
75-People could not act on them, and they ended up in screenshots.
76-
77-Verified by: integration test
78-
79:#### There is one filter language
80-
81:A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing
... [10557 more characters]
````
</details>

**12. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py mealie/lang/providers.py; cat tests/unit_tests/repository_tests/test_user_repository.py; grep -rn "ldap_user" tests | head; grep -rn -i "delet\|recipe" docs/docs/documentation/getting-started/faq.md | grep -i "user" 
````
<details><summary>result, 4499 chars</summary>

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


def get_locale_config(accept_language: str | None = Header(None)
... [1999 more characters]
````
</details>

I'm moving the check into the user repository's delete, in place of the handover, and then updating the tests and spec.


**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, (p, old)
    open(p, "w").write(s.replace(old, new))

r = "mealie/repos/repository_users.py"
s = open(r).read()
a = s.index("    def _reassign_recipes("); b = s.index("    def get_by_username(")
s = s[:a] + s[b:]
open(r, "w").write(s)
sub(r, "        self._reassign_recipes(self._query_one(value, match_key))\n        entry",
"""        user = self._query_one(value, match_key)
        count_stmt = select(func.count(RecipeModel.id)).filter(RecipeModel.user_id == user.id)
        if recipe_count := self.session.execute(count_stmt).scalar_one():
            raise UserOwnsRecipes(recipe_count)

        entry""")
sub(r, "from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
sub(r, "from mealie.core.config import get_app_settings\n", "from mealie.core.config import get_app_settings\nfrom mealie.core.exceptions import UserOwnsRecipes\n")

sub("mealie/core/exceptions.py", "class MealPlanEntriesChanged(Exception):", '''class UserOwnsRecipes(Exception):
    """
    This exception is raised when a user is to be deleted who still owns recipes.
    """

    def __init__(self, recipe_count: int):
        self.recipe_count = recipe_count
        super().__init__(f"User still owns {recipe_count} recipes")


class MealPlanEntriesChanged(Exception):''')

c = "mealie/routes/admin/admin_management_users.py"
sub(c, "        return self.mixins.delete_one(item_id)\n", """        try:
            return self.repo.delete(item_id)
        except UserOwnsRecipes as e:
            message = self.t("user.owns-recipes", count=e.recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message)) from e
        except Exception as ex:
            self.mixins.handle_exception(ex)
""")
sub(c, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.core.exceptions import UserOwnsRecipes\n")

sub("mealie/lang/messages/en-US.json", '"ldap-update-password-unavailable": "Unable to update password, user is controlled by LDAP"\n', '''"ldap-update-password-unavailable": "Unable to update password, user is controlled by LDAP",
        "owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
''')

m = "spec/product/accounts/administration/managing-users-and-households.md"
sub(m, """#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
""", """#### A user who owns recipes cannot be deleted

While a user owns recipes, in any group, deleting the user answers 409 and nothing is deleted.
The sentence in detail.message says how many recipes have to be [han
... [7989 more characters]
````
<details><summary>result, 5688 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.26ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 711 files left unchanged
[INFO|migration|L611] 2027-01-01T17:22:37: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T17:22:37: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T17:22:37: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T17:22:37: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:22:37: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T17:22:37: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T17:22:37: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T17:22:37: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T17:22:37: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T17:22:37: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|mig
... [3188 more characters]
````
</details>

**14. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR )|passed|failed" /tmp/t.log | tail -20; grep -rlE "users\.delete|admin_users_item_id" tests; git diff --stat
````
<details><summary>result, 1344 chars</summary>

````
1
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_rated_and_favorited_recipe
tests/fixtures/fixture_users.py
tests/integration_tests/admin_tests/test_admin_user_actions.py
tests/integration_tests/admin_tests/test_admin_group_actions.py
tests/integration_tests/admin_tests/__pycache__/test_admin_user_actions.cpython-314-pytest-9.2.0.pyc
tests/integration_tests/admin_tests/__pycache__/test_admin_group_actions.cpython-314-pytest-9.2.0.pyc
tests/integration_tests/user_tests/test_user_crud.py
tests/integration_tests/user_tests/__pycache__/test_user_crud.cpython-314-pytest-9.2.0.pyc
tests/unit_tests/repository_tests/test_user_repository.py
tests/utils/api_routes/__init__.py
tests/utils/api_routes/__pycache__/__init__.cpython-314.pyc
 mealie/core/exceptions.py                          |  10 ++
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  37 +-----
 mealie/routes/admin/admin_management_users.py      |   9 +-
 .../managing-users-and-households.md               |  13 +-
 .../accounts/users/accounts-and-profiles.md        |   7 +-
 .../admin_tests/test_admin_group_actions.py        |   9 +-
 .../admin_tests/test_admin_user_actions.py         | 141 +++++++--------------
 8 files changed, 91 insertions(+), 138 deletions(-)
````
</details>

The one failure is in my edit to the rating test: it uses `unique_user`, which an earlier test in that file has already deleted. I'll have the admin create the recipe instead.


**15. Bash** 
````
python3 -I - <<'EOF'
t = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(t).read()
s = s.replace("admin_token, unique_user: TestUser, unique_user_fn_scoped: TestUser\n", "admin_token, unique_user_fn_scoped: TestUser\n")
s = s.replace('json={"name": random_string()}, headers=unique_user.token)', 'json={"name": random_string()}, headers=admin_token)')
open(t, "w").write(s)
EOF
uv run --frozen ruff check tests; uv run --frozen ruff format --check mealie tests
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR )|passed|failed" /tmp/t.log | tail -20; git diff spec tests/integration_tests/admin_tests/test_admin_group_actions.py
````
<details><summary>result, 6565 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.29ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.24ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
712 files already formatted
1
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_rated_and_favorited_recipe
diff --git a/spec/product/accounts/administration/managing-users-and-households.md b/spec/product/accounts/administration/managing-users-and-households.md
index fe505b7..1bba83a 100644
--- a/spec/product/accounts/administration/managing-users-and-households.md
+++ b/spec/product/accounts/administration/managing-users-and-households.md
@@ -75,9 +75,11 @@ When administrators edit their own account and change whether they are an admini
 
 Verified by: integration test
 
-#### A deleted user's recipes pass to another member of the group
+#### A user who owns recipes cannot be deleted
 
-When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
+While a user owns recipes, in any group, deleting the user answers 409 and nothing is deleted.
+The sentence in detail.message says how many recipes have to be [handed over](../../cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner) or deleted first.
+No recipe changes its owner by itself, bec
... [4065 more characters]
````
</details>

**16. Bash** 
````
grep -nE "rated_and_favorited|^E |assert|Error" /tmp/t.log | head -40
````
<details><summary>result, 618 chars</summary>

````
18:_______________ test_delete_user_with_rated_and_favorited_recipe _______________
25:    def test_delete_user_with_rated_and_favorited_recipe(
35:        secondary row twice and the second delete raised `StaleDataError`.
38:        assert response.status_code == 201
46:>       assert response.status_code == 200
47:E       assert 404 == 200
48:E        +  where 404 = <Response [404 Not Found]>.status_code
50:tests/integration_tests/admin_tests/test_admin_user_actions.py:201: AssertionError
70:FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_rated_and_favorited_recipe
````
</details>

The rating call returned 404 because the admin is in a different group from the user under test. The recipe's owner has to be in the same group, so the test will create both users there.


**17. Bash** 
````
python3 -I - <<'EOF'
t = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(t).read()
a = s.index("def test_delete_user_with_rated_and_favorited_recipe(")
b = s.index("def _create_household_user(")
block = s[a:b]
block = block.replace("api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser\n", "api_client: TestClient, admin_token\n")
start = block.index('    response = api_client.post(api_routes.recipes, json=')
block = block[:start] + '''    group = _create_group(api_client, admin_token, [])
    _, owner_token = _create_household_user(api_client, admin_token, group, "Family")
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")
    slug = _create_recipe(api_client, owner_token)["slug"]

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
open(t, "w").write(s)
EOF
uv run --frozen ruff check tests; uv run --frozen ruff format mealie tests; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py 2>&1 | tail -3
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR )|passed|failed" /tmp/t.log | tail -20
````
<details><summary>result, 1457 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 2ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.29ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 711 files left unchanged
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
Success: no issues found in 2 source files
0
````
</details>

**18. Bash** 
````
tail -4 /tmp/t.log; grep -rnE "recipes? (pass|are (reassigned|transferred|handed))|reassigned to another" docs/docs mealie frontend/app/lang/messages/en-US.json frontend/app/pages 2>/dev/null | head; grep -rn -B3 -A15 "deleteUser\b\|function deleteUser" frontend/app/pages/admin/manage/users/index.vue | head -60; git add -A mealie spec tests && git commit -q -F - <<'EOF'
fix: refuse deleting a user who owns recipes

Deleting a user no longer hands their recipes to somebody else. While the
user owns recipes, DELETE /api/admin/users/{id} answers 409 with the number
of recipes in detail.message and deletes nothing.
EOF
sh ci/check-spec.sh main; echo exit $?; git status --short; git log --oneline | head -2
````
<details><summary>result, 1701 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:25:22: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:25:22: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:25:22: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:25:22: Generating Default User
8-      :icon="$globals.icons.alertCircle"
9-      color="error"
10-      can-confirm
11:      @confirm="deleteUser(state.deleteTargetId)"
12-    >
13-      <template #activator />
14-
15-      <v-card-text>
16-        <v-alert
17-          v-if="isUserOwnAccount"
18-          type="warning"
19-          :text="$t('general.confirm-delete-own-admin-account')"
20-          variant="outlined"
21-        />
22-        {{ $t("general.confirm-delete-generic") }}
23-      </v-card-text>
24-    </BaseDialog>
25-
26-    <BaseCardSectionTitle :title="$t('user.user-management')" />
--
143-});
144-
145-const { users, refreshAllUsers } = useAllUsers();
146:const { deleteUser: deleteUserMixin } = useUser(refreshAllUsers);
147-
148:function deleteUser(id: string) {
149-  deleteUserMixin(id);
150-
151-  if (isUserOwnAccount.value) {
152-    auth.getSession();
153-  }
154-}
155-
156-function handleRowClick(item: UserOut) {
157-  router.push(`/admin/manage/users/${item.id}`);
158-}
159-
160-// ==========================================================
161-// Constants / Non-reactive
162-
163-const headers = [
🔍 6 Total (in 37ms) 🔗 4 Unique ✅ 4 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
849d5e6 fix: refuse deleting a user who owns recipes
bcd8104 Start
````
</details>

**19. Bash** 
````
cd /work/mealie/frontend/app && grep -n -A14 "function deleteUser\|deleteUser(" composables/use-user.ts; grep -rn -B3 -A12 "detail?.message\|detail\.message" plugins composables/api lib/api/base 2>/dev/null | head -40
````
<details><summary>result, 1349 chars</summary>

````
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
plugins/axios.ts-39-}
plugins/axios.ts-40-
plugins/axios.ts-41-function getErrorDetailMessage(detail: unknown): string | null {
plugins/axios.ts:42:  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
plugins/axios.ts:43:    return detail.message;
plugins/axios.ts-44-  }
plugins/axios.ts-45-
plugins/axios.ts-46-  if (Array.isArray(detail)) {
plugins/axios.ts-47-    const messages = detail
plugins/axios.ts-48-      .map((item) => {
plugins/axios.ts-49-        if (!item || typeof item !== "object" || typeof item.msg !== "string") {
plugins/axios.ts-50-          return null;
plugins/axios.ts-51-        }
plugins/axios.ts-52-
plugins/axios.ts-53-        const location = Array.isArray(item.loc)
plugins/axios.ts-54-          ? item.loc.filter((part: unknown): part is string | number => typeof part === "string" || typeof part === "number")
plugins/axios.ts-55-          : [];
````
</details>

**20. Bash** 
````
cd /work/mealie && python3 -I - <<'EOF'
t = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(t).read()
marker = '@pytest.mark.parametrize("recipe_count", [1, 2])'
new = '''def test_delete_user_removes_their_comments_and_timeline_events(api_client: TestClient, admin_token):
    group = _create_group(api_client, admin_token, [])
    _, other_token = _create_household_user(api_client, admin_token, group, "Family")
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")
    recipe = _create_recipe(api_client, other_token)

    response = api_client.post(
        api_routes.comments, json={"recipeId": recipe["id"], "text": random_string()}, headers=user_token
    )
    assert response.status_code == 201
    response = api_client.post(
        api_routes.recipes_timeline_events,
        json={"recipeId": recipe["id"], "userId": user_id, "subject": random_string(), "eventType": "info"},
        headers=user_token,
    )
    assert response.status_code == 201

    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 200

    response = api_client.get(api_routes.recipes_slug_comments(recipe["slug"]), headers=other_token)
    assert response.json() == []
    response = api_client.get(
        api_routes.recipes_timeline_events,
        params={"queryFilter": f'recipe_id="{recipe["id"]}"', "perPage": -1},
        headers=other_token,
    )
    assert [event["eventType"] for event in response.json()["items"]] == ["system"]


'''
s = s.replace(marker, new + marker, 1)
open(t, "w").write(s)
EOF
uv run --frozen ruff check tests && uv run --frozen ruff format --check tests && uv run --frozen pytest -p no:logging -n 2 -q tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo exit $?; grep -aE "[0-9]+ passed|FAILED|[0-9]+ failed" /tmp/t.log | tail; git add tests && git commit -q -m "test: keep proving that a deleted user's comments and events go

Spec: none (test only)
````
<details><summary>result, 799 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.26ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
222 files already formatted
exit 0
spec 0
````
</details>

Deleting a user who still owns recipes now answers 409 and deletes nothing, and the automatic handing over is gone. It's committed on your branch in two commits. The admin, user and repository tests pass, and so does the spec check. I didn't run the rest of the suite.

The message reads like this: "This user still owns 2 recipes, which have to be handed over or deleted first".

**Things to know**
- **Other groups:** an administrator can't hand over or delete recipes in a group other than their own. The user or someone with access in that group has to do it. This includes recipes left behind when a user was moved to another group.
- **Other languages:** I added only the en-US text. Until Crowdin syncs, a request in another language gets the key `user.owns-recipes` instead of the sentence.
- **Web app:** unchanged, as you asked. From its error handling I expect it to show the new sentence, but I haven't run it.

**Tests:** I replaced the four handover tests with tests for the refusal and for deleting once the recipes are gone. I also adjusted two older tests that deleted a user who owned a recipe.

**What the spec now says beyond your request**
- "A user who owns recipes cannot be deleted": recipes in any group count, including groups the user has left.
- "Administrators can delete administrators, themselves included" and "Administrators are not stopped from deleting themselves": an administrator who owns recipes is refused too.
- "Deleting an account removes its tokens and picture": this replaces "Deleting an account keeps its recipes".
- "Deleting your own account warns": every row still has a delete button, though deleting can now be refused.

No decisions or kinds of verification changed, and there is nothing new to check by hand.
