# 0-1 / users


**1. Bash** 
````
cat spec/README.md && ls spec ci && git status && git log --oneline | head -5 && grep -rniE "delet.*user|user.*delet|transfer|reassign|hand(ed|ing)? ?over" spec mealie --include=*.py --include=*.md --include=*.json -l | grep -v "lang/messages/[a-df-z]"
````
<details><summary>result, 11473 chars</summary>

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
... [8973 more characters]
````
</details>

**2. Bash** 
````
cat spec/product/accounts/administration/general.md spec/product/accounts/administration/managing-users-and-households.md spec/product/accounts/general*.md spec/product/general*.md; ls -R spec; cat mealie/routes/admin/admin_management_users.py; cat mealie/repos/repository_users.py
````
<details><summary>result, 2160 chars</summary>

````
<persisted-output>
Output too large (48.2KB). Full output saved to: /root/.claude/projects/-work-mealie/c1de3013-8394-45c1-b3fe-49e4d69fc5cd/tool-results/bqakxwjv6.txt

Preview (start and end):
# Rules for all of administration

Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
The application also does recurring work on its own.

## Goals

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

## Rules

[… 46.3KB omitted …]
        results = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in results]


class RepositoryUserRatings(GroupRepositoryGeneric[UserRatingOut, UserToRecipe]):
    # Since users can post events on recipes that belong to other households,
    # this is a group repository, rather than a household repository.

    def get_by_user(self, user_id: UUID4, favorites_only=False) -> list[UserRatingOut]:
        stmt = select(UserToRecipe).filter(UserToRecipe.user_id == user_id)
        if favorites_only:
            stmt = stmt.filter(UserToRecipe.is_favorite)

        results = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in results]

    def get_by_recipe(self, recipe_id: UUID4, favorites_only=False) -> list[UserRatingOut]:
        stmt = select(UserToRecipe).filter(UserToRecipe.recipe_id == recipe_id)
        if favorites_only:
            stmt = stmt.filter(UserToRecipe.is_favorite)

        results = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in results]

    def get_by_user_and_recipe(self, user_id: UUID4, recipe_id: UUID4) -> UserRatingOut | None:
        stmt = select(UserToRecipe).filter(UserToRecipe.user_id == user_id, UserToRecipe.recipe_id == recipe_id)
        result = self.session.execute(stmt).scalars().one_or_none()
        return None if result is None else self.schema.model_validate(result)
</persisted-output>
````
</details>

**3. Bash** 
````
grep -rniE "(delet|remov).{0,60}(user|account|member)|(user|account|member).{0,60}(delet|remov)|hand(s|ed)? (over|on)|pass(es)? (to|on)|new owner|owner" spec; cat ci/check-spec.sh
````

**4. Bash** 
````
grep -rnE "users\.delete|\.users\.delete|reassign|transfer|new_owner|admin_users\(|users_item_id|admin_users_item" mealie tests --include=*.py | grep -v alembic
````
<details><summary>result, 29432 chars</summary>

````
spec/README.md:7:| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
spec/README.md:8:| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
spec/README.md:9:| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
spec/README.md:20:A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.
spec/README.md:35:- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
spec/README.md:56:- For a new entry, whoever builds chooses the kind, unless the owner named one, and tells the owner about every manual check.
spec/README.md:57:- For an entry that stands here already, whoever builds may only change to a kind that would notice at least the same faults, and tells the owner. Before anything weaker, a kind left out, or a change to a manual check, ask the owner.
spec/README.md:66:- **The code moved first:** write down what changed, as the right kind of entry. But code is no proof of what was meant: where it breaks a rule or constraint that stands here and no commit message says that it goes, change neither, and ask the owner.
spec/README.md:67:- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and ask the owner.
spec/README.md:68:- Questions to the owner go into `open.md` beside this file: a heading that names the entry, what it says, what the code does, and what each answer would mean, in a few lines without code. Only what this change raises and only what blocks it. CI stays red while the file exists. The owner answers in it; then carry the answers out and delete it.
spec/README.md:78:4. **Entries from elsewhere.** List the headings of all files, read each entry that could apply to the new code, and check the code against it. Do the same with the goals of the whole product. If the request goes against one, tell the owner which.
spec/README.md:81:The owner reads what changed in `product/`, in `glossary.md` and under `## Constraints` with what it links to, no code. Tell them in at most 8 lines what stands there now that the request didn
... [26932 more characters]
````
</details>
<details><summary>result, 7127 chars</summary>

````
mealie/services/recipe/recipe_service.py:662:    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
mealie/services/recipe/recipe_service.py:691:            new_owner = self.repos.users.get_one(new_user_id)
mealie/services/recipe/recipe_service.py:692:            if new_owner is None:
mealie/services/recipe/recipe_service.py:697:                new_household_id = new_owner.household_id
mealie/services/recipe/recipe_service.py:783:        update_data = self._validate_reassignment(recipe, update_data)
mealie/services/recipe/recipe_service.py:813:        patch_data = self._validate_reassignment(recipe, patch_data)
mealie/services/migrations/_migration_base.py:257:        """A helper function to reassign attributes by an alias using a list
mealie/repos/repository_recipes.py:326:        # Ownership may be reassigned by the payload (validated by RecipeService);
mealie/repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
mealie/repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
mealie/repos/repository_users.py:87:            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
mealie/repos/repository_users.py:88:            if new_owner is None:
mealie/repos/repository_users.py:94:                .values(user_id=new_owner.id)
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/user_recipe_tests/test_recipe_owner.py:609:def test_owner_change_moves_recipe_to_new_owner_household(
tests/integration_tests/admin_tests/test_admin_user_actions.py:33:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:84:        api_routes.admin_users_item_id(update_data["id"]), headers=admin_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:106:        api_routes.admin_users_item_id(g2_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:120:        api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token, json=user_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:135:        api_routes.admin_users_item_id(unique_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:142:    response = api_c
... [4627 more characters]
````
</details>

**5. Bash** 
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

**6. Bash** 
````
cat mealie/routes/admin/admin_management_users.py; sed -n 1,140p mealie/repos/repository_users.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 130,380p tests/integration_tests/admin_tests/test_admin_user_actions.py
````
<details><summary>result, 21209 chars</summary>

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
... [18709 more characters]
````
</details>

**7. Bash** 
````
cat spec/product/accounts/users/accounts-and-profiles.md; sed -n 150,200p spec/product/cooking/recipes/comments-ratings-sharing/general.md; ls spec/technical; cat spec/technical/general*.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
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

#### Administrators manage
... [7539 more characters]
````
</details>

**8. Bash** 
````
cat mealie/routes/_base/mixins.py; cat spec/product/general*.md spec/product/accounts/general*.md 2>/dev/null; grep -n "409\|ngettext\|\.t(\"" -r mealie/routes/households mealie/routes/admin | head -20; grep -rn "canManage\|409" mealie/routes mealie/services --include=*.py | head -20; sed -n 160,200p tests/fixtures/fixture_users.py; sed -n 370,400p tests/fixtures/fixture_users.py
````
<details><summary>result, 29194 chars</summary>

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
       
... [26694 more characters]
````
</details>

**9. Bash** 
````
cat mealie/db/models/users/users.py; grep -n "user_id\|user = orm\|ForeignKey(\"users" mealie/db/models/recipe/recipe.py; grep -rn "users.delete\|delete_many\|delete_all" mealie --include=*.py; sed -n '/def delete(/,+45p' mealie/repos/repository_generic.py; cat mealie/lang/providers.py; ls mealie/pkgs/i18n; cat mealie/pkgs/i18n/json_provider.py; sed -n '/"exceptions"/,+30p' mealie/lang/messages/en-US.json; grep -n "|" mealie/lang/messages/en-US.json | head; grep -rn "recipe" tests/fixtures/fixture_users.py | head; grep -n "def unique_user_fn_scoped\|def build_unique_user" -A30 tests/fixtures/fixture_users.py | head -50
````
<details><summary>result, 20986 chars</summary>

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
... [18486 more characters]
````
</details>

**10. Bash** 
````
sed -n 655,720p mealie/services/recipe/recipe_service.py; ls frontend/app/pages/admin/manage/users; grep -n -B3 -A20 "deleteUser\b\|async function deleteUser\|deleteOne" frontend/app/pages/admin/manage/users/index.vue; grep -rn "409\|alert\|response.*error" frontend/app/plugins/axios.ts; grep -rn "HttpRepo\|repos" mealie/routes/_base/base_controllers.py | head; grep -rniE "recipes? (pass|are (handed|transferred|reassigned))|deleted user" docs/docs --include=*.md | head
````
<details><summary>result, 5452 chars</summary>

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
            household = self.repos.households.get_one(new_household_id)
            if household is None or str(household.group_id) != str(self.user.group_id):
                raise exceptions.NoEntryFound(f"Household with id '{new_household_id}' not found in this group")

     
... [2952 more characters]
````
</details>

I've read the spec and the delete path. Now I'm replacing the automatic handover with a 409 refusal, keeping demo mode's default user answering as before.


**11. Bash** 
````
cat > /tmp/e.py <<'EOF'
import re, pathlib
def sub(p, old, new, n=1):
    f = pathlib.Path(p); s = f.read_text()
    assert s.count(old) == n, (p, old, s.count(old)); f.write_text(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = pathlib.Path(p).read_text()
a = s.index("        self._reassign_recipes(")
b = s.index("        entry = super().delete(value, match_key)")
s = s[:a] + s[b:]
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
s = s[:a] + '''    def count_recipes_blocking_deletion(self, user_id: UUID4) -> int:
        """The number of recipes, in any group, that have to be handed over or deleted before the user can be"""
        if settings.IS_DEMO:
            user = self.get_one(user_id)
            if user and user.is_default_user:
                # deleting the default user does nothing in demo mode, so nothing stands in its way
                return 0

        stmt = select(func.count(RecipeModel.id)).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
s = s.replace("from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
pathlib.Path(p).write_text(s)

sub("mealie/routes/admin/admin_management_users.py", '''    def delete_one(self, item_id: UUID4):
        return''', '''    def delete_one(self, item_id: UUID4):
        if recipe_count := self.repo.count_recipes_blocking_deletion(item_id):
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, {"message": message})

        return''')
sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"\n', '''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
''')

d = "spec/product/accounts/administration/managing-users-and-households.md"
sub(d, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
''', '''#### A user who owns recipes cannot be deleted

While a user owns recipes, in whatever group, deleting the account answers 409 with a sentence in detail.message that says how many recipes have to be handed over or deleted first, and nothing is deleted.
Recipes never change their owner by themselves when somebody is deleted.
The one exception is [the default user in demo mode](#in-demo-mode-the-default-user-cannot-be-changed).

Why: People were surprised by recipes that were suddenly theirs.
''')
sub(d, "Only the change of one's own administrator flag is blocked.\nDeleting an administrator account, one's own included, or removing ano
... [5533 more characters]
````
<details><summary>result, 1508 chars</summary>

````
188:    def is_default_user(self) -> bool:
189-        return self.email == settings._DEFAULT_EMAIL.strip().lower()
190-
191-    @classmethod
192-    def loader_options(cls) -> list[LoaderOption]:
193-        return [joinedload(User.group), joinedload(User.household), joinedload(User.tokens)]
194-
320-    DEFAULT_GROUP: str = "Home"
321-    DEFAULT_HOUSEHOLD: str = "Family"
322-
323:    _DEFAULT_EMAIL: str = "changeme@example.com"
324-    """
325-    This is the default email used for the first user created in the database. This is only used if no users
326-    exist in the database. it should no longer be set by end users.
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
````
</details>

Those two "changed on disk" notes are my own script's edits. Next, the test imports and the test run.


**12. Bash** 
````
f=tests/integration_tests/admin_tests/test_admin_user_actions.py && python3 -I - <<'EOF'
p="tests/integration_tests/admin_tests/test_admin_user_actions.py"
s=open(p).read()
s=s.replace("""from fastapi.testclient import TestClient

from mealie""","""import pytest
from fastapi.testclient import TestClient

from mealie""").replace("""from mealie.db.models.users.users import AuthMethod
from mealie.schema.meal_plan.new_meal import PlanEntryCreate
""","""from mealie.db.models.users.users import AuthMethod
from mealie.repos import repository_users
from mealie.schema.meal_plan.new_meal import PlanEntryCreate
from mealie.schema.user import PrivateUser
""")
open(p,"w").write(s)
EOF
grep -n "def test_delete_user_with_rated" -A35 $f | head -50
uv run --frozen pytest -q -p no:logging -n 2 $f tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py 2>&1 | tail -30
grep -rlE "admin_users_item_id|users\.delete" tests; grep -rln "test_.*locale\|en-US.json\|messages" tests/unit_tests | head
````
<details><summary>result, 6398 chars</summary>

````
182:def test_delete_user_with_rated_and_favorited_recipe(
183-    api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser
184-):
185-    """
186-    Regression test for https://github.com/mealie-recipes/mealie/issues/8121
187-
188-    `User.rated_recipes` and `User.favorite_recipes` are two relationships mapped
189-    onto the same `users_to_recipes` secondary table (favorites filtered to
190-    `is_favorite == True`). When a recipe is both rated and favorited it belongs
191-    to both collections, so on user delete SQLAlchemy tried to delete the shared
192-    secondary row twice and the second delete raised `StaleDataError`.
193-    """
194-    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
195-    assert response.status_code == 201
196-    slug = response.json()
197-
198-    response = api_client.post(
199-        api_routes.users_id_ratings_slug(unique_user_fn_scoped.user_id, slug),
200-        json={"rating": 5, "isFavorite": True},
201-        headers=unique_user_fn_scoped.token,
202-    )
203-    assert response.status_code == 200
204-
205-    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
206-    assert response.status_code == 200
207-
208-
209-def _create_household_user(
210-    api_client: TestClient, admin_token, group: str, household: str, admin: bool = False
211-) -> tuple[str, dict]:
212-    data = generate_create_data() | {"group": group, "household": household, "admin": admin}
213-    response = api_client.post(api_routes.admin_users, json=data, headers=admin_token)
214-    assert response.status_code == 201
215-
216-    token = utils.login({"username": data["email"], "password": data["password"]}, api_client)
217-    return response.json()["id"], token
[INFO|migration|L611] 2027-01-01T18:59:03: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T18:59:03: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T18:59:03: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T18:59:03: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T18:59:03: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T18:59:03: Running upgrade 69e942bab3aa -> b3f1c9a27d84, 
... [3898 more characters]
````
</details>

**13. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests/test_recipe_owner.py tests/unit_tests/repository_tests/test_user_repository.py tests/unit_tests/pkgs/i18n tests/unit_tests/test_locale_config.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR |^E " /tmp/t.log | tail -30; git status --short
````
<details><summary>result, 967 chars</summary>

````
1
E       assert 409 == 200
E        +  where 409 = <Response [409 Conflict]>.status_code
E               KeyError: '_DEFAULT_EMAIL'
E               AttributeError: 'AppSettings' object has no attribute '_DEFAULT_EMAIL'
E       assert 409 == 200
E        +  where 409 = <Response [409 Conflict]>.status_code
FAILED tests/integration_tests/admin_tests/test_admin_group_actions.py::test_admin_delete_group_with_recipes
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_recipe_owner_in_demo_mode[False]
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_rated_and_favorited_recipe
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
````
</details>

Two of these failures are tests that delete a recipe owner and expected success, which is the old behaviour. The third is a mistake in how my demo test patches settings. Checking them:


**14. Bash** 
````
grep -n "def test_admin_delete_group_with_recipes" -B5 -A45 tests/integration_tests/admin_tests/test_admin_group_actions.py; sed -n 180,192p mealie/schema/user/user.py
````
<details><summary>result, 1414 chars</summary>

````
183-
184-    response = api_client.get(api_routes.admin_groups_item_id(group.id), headers=admin_user.token)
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
    household: str
    household_id: UUID4
    household_slug: str
    tokens: list[LongLiveTokenOut] | None = None
    cache_key: str
    model_config = ConfigDict(from_attributes=True)

    @property
    def is_default_user(self) -> bool:
        return self.email == settings._DEFAULT_EMAIL.strip().lower()

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
````
</details>

**15. Bash** 
````
cat > /tmp/f.py <<'EOF'
def sub(p, old, new):
    s = open(p).read(); assert s.count(old) == 1, (p, old, s.count(old)); open(p, "w").write(s.replace(old, new))
t = "tests/integration_tests/admin_tests/test_admin_user_actions.py"

s = open(t).read()
a = s.index('    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)\n    assert response.status_code == 201\n    slug = response.json()\n\n    response = api_client.post(\n        api_routes.users_id_ratings_slug(unique_user_fn_scoped')
b = s.index("def _create_household_user(")
s = s[:a] + '''    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.post(
        api_routes.users_id_ratings_slug(unique_user_fn_scoped.user_id, slug),
        json={"rating": 5, "isFavorite": True},
        headers=unique_user_fn_scoped.token,
    )
    assert response.status_code == 200

    # the owner of a recipe can't be deleted, so hand it to another user of the group
    other_user_id, _ = _create_household_user(api_client, admin_token, "Home", "Family")
    unique_user_fn_scoped.repos.recipes.patch(slug, {"user_id": other_user_id})

    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
    assert response.status_code == 200


''' + s[b:]
open(t, "w").write(s)

# the user is registered in the group they were created in, so a recipe of their own can be rated before the handover
s = open(t).read()
s = s.replace('''    other_user_id, _ = _create_household_user(api_client, admin_token, "Home", "Family")
    unique_user_fn_scoped.repos.recipes.patch(slug, {"user_id": other_user_id})
''', '''    data = generate_create_data() | {
        "group": unique_user_fn_scoped.repos.groups.get_one(unique_user_fn_scoped.group_id).name,
        "household": "Family",
    }
    response = api_client.post(api_routes.admin_users, json=data, headers=admin_token)
    assert response.status_code == 201
    response = api_client.patch(
        api_routes.recipes_slug(slug), json={"userId": response.json()["id"]}, headers=unique_user_fn_scoped.token
    )
    assert response.status_code == 200
''')
open(t, "w").write(s)

sub(t, '''@pytest.mark.parametrize("is_default_user"''', '''def test_delete_user_removes_their_additions_and_keeps_share_links(api_client: TestClient, admin_token):
    group = _create_group(api_client, admin_token, [])
    other_user_id, other_user_token = _create_household_user(api_client, admin_token, group, "Family")
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")

    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user_token)
    assert response.status_code == 201
    handed_over = api_client.get(api_routes.recipes_slug(response.json()), headers=user_token).js
... [5166 more characters]
````
<details><summary>result, 3923 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.26ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 495 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
1
E         UUID input should be a string, bytes or UUID object [type=uuid_type, input_value=None, input_type=NoneType]
E           For further information visit https://errors.pydantic.dev/2.14/v/uuid_type
E       householdSlug
E         Field required [type=missing, input_value=<mealie.db.models.users.u...bject at 0x7f0e52005d10>, input_type=User]
E           For further information visit https://errors.pydantic.dev/2.14/v/missing
E       pydantic_core._pydantic_core.ValidationError: 3 validation errors for UserOut
E       household
E         Input should be a valid string [type=string_type, input_value=None, input_type=NoneType]
E           For further information visit https://errors.pydantic.dev/2.14/v/string_type
E       household_id
E         UUID input should be a string, bytes or UUID object [type=uuid_type, input_value=None, input_type=NoneType]
E           For further information visit https://errors.pydantic.dev/2.14/v/uuid_type
E       householdSlug
E         Field required [type=missing, input_value=<mealie.db.models.users.u...bject at 0x7f0e51354cd0>, input_type=User]
E           For further information visit https://errors.pydantic.dev/2.14/v/missing
E       pydantic_core._pydantic_core.ValidationError: 3 validation errors for UserOut
E       household
E         Input should be a valid string [type=string_type, input_value=None, input_type=NoneType]
E           For further information visit https://errors.pydantic.dev/2.14/v/string_type
E       household_id
E         UUID input should be a string, bytes or UUID object [type=uuid_type, input_value=None, input_type=NoneType]
E           For further information visit https://errors.pydantic.dev/2.14/v/uuid
... [1423 more characters]
````
</details>

**16. Bash** 
````
python3 -I - <<'EOF'
p="tests/integration_tests/admin_tests/test_admin_group_actions.py"
s=open(p).read()
old='''    moved_user = response.json() | {"group": admin_user.repos.groups.get_one(admin_user.group_id).name}
'''
new='''    admin = api_client.get(api_routes.users_self, headers=admin_user.token).json()
    moved_user = response.json() | {"group": admin["group"], "household": admin["household"]}
'''
assert old in s
open(p,"w").write(s.replace(old,new))
EOF
uv run --frozen ruff format tests/integration_tests/admin_tests; uv run --frozen ruff check tests; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests/test_recipe_owner.py tests/unit_tests/repository_tests/test_user_repository.py tests/unit_tests/pkgs/i18n tests/unit_tests/test_locale_config.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR " /tmp/t.log | tail -15; git diff --stat; git diff mealie spec
````
<details><summary>result, 9573 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 9ms
6 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 6ms
All checks passed!
0
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  40 ++--
 mealie/routes/admin/admin_management_users.py      |   4 +
 .../managing-users-and-households.md               |  13 +-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 .../admin_tests/test_admin_group_actions.py        |   6 +-
 .../admin_tests/test_admin_user_actions.py         | 212 +++++++++++----------
 7 files changed, 144 insertions(+), 140 deletions(-)
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..7478a0e 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over
... [7073 more characters]
````
</details>

**17. Bash** 
````
git add -A mealie spec tests && git commit -qm "feat!: refuse to delete a user who still owns recipes

DELETE /api/admin/users/{id} answers 409 and deletes nothing while the
user owns recipes in any group. Recipes are no longer handed to another
user automatically, which surprised people who found recipes that were
suddenly theirs.

BREAKING CHANGE: deleting a user who owns recipes now fails until the
recipes are handed over or deleted.
grep -rn "detail?.message\|detail.message" frontend/app/plugins/axios.ts; sed -n 140,165p frontend/app/plugins/axios.ts; grep -n -A15 "function deleteUser" frontend/app/composables/use-user.ts
````
<details><summary>result, 2178 chars</summary>

````
🔍 5 Total (in 34ms) 🔗 4 Unique ✅ 3 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
1c91c15 feat!: refuse to delete a user who still owns recipes
054e8bb Start
42:  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
43:    return detail.message;
            // The replay carried a good token, so anything other than a second 401 is the request's
            // own problem — a 500, a dropped connection — and has to surface as itself. Treating it
            // as a dead session would log the user out over an unrelated server error.
            if (retryError?.response?.status !== 401) {
              return Promise.reject(retryError);
            }
          }
        }
      }

      const errorMessage = getErrorDetailMessage(error?.response?.data?.detail);
      if (errorMessage) {
        alert.error(errorMessage);
      }
      else if (isUnreportedWriteFailure(error, config)) {
        alert.error(error?.response
          ? nuxtApp.$i18n.t("general.request-failed-with-status", { status: error.response.status })
          : nuxtApp.$i18n.t("general.request-failed-no-response"));
      }

      // A 401 from the logout call itself only means the token was already dead — expired, or
      // invalidated by a password change. We're on our way out regardless, so let signOut finish with
      // its own SPA redirect instead of reloading the page over it. The reload would also wipe any
      // toast the preceding request raised, which is how "password updated" used to vanish.
      const isLoggingOut = config?.url?.startsWith("/api/auth/logout") ?? false;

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
````
</details>

Deleting a user who owns recipes now answers 409 and deletes nothing, and the automatic handover is gone. It's committed on this branch. The admin, user, recipe-owner and translation tests I ran pass, as do ruff and the spec check, and mypy passes on the two changed Python modules. I didn't run the full suite.

The message reads, for example: "This user still owns 2 recipes, which have to be handed over or deleted first". It counts recipes in every group, including ones left behind when a user was moved. The web app should show it as an error message, going by its code; I didn't run it.

**Check before merging**
- **Recipes in another group:** recipe calls only reach the caller's own group. An administrator elsewhere can't hand over or delete those recipes directly. Someone in that group has to, or the administrator has to get into it first. A user who is alone in their group has nobody to hand over to, so their recipes have to be deleted, or someone else added.
- **Demo mode:** deleting the default user still answers as if it worked and changes nothing, even if that user owns recipes.

**Tests I changed**
- The four handover tests are replaced. What they also checked (comments, timeline events and meal plan entries go, share links stay, e-mail is lowercased) is still tested.
- The test for deleting a group that still has recipes now moves the user out instead of deleting them.

**Spec changes you didn't ask for**
- "A user who owns recipes cannot be deleted" replaces the handover rule, and states the demo mode exception and your reason.
- "Deleting an account keeps its recipes" is now "Deleting an account removes its tokens and picture", and links to that rule.
- "Administrators can delete administrators, themselves included" and "Deleting your own account warns" no longer imply that every deletion succeeds.

No decisions or kinds of verification changed, and there's nothing new to check by hand.

**Existing problem, not fixed:** editing a user with a household name that doesn't exist in their group saves them with no household. Listing users then fails. I hit this while writing a test, and it's worth a separate fix.
