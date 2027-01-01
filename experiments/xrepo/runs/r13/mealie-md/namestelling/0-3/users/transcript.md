# 0-3 / users


**1. Bash** 
````
cat spec/README.md && ls spec spec/* && git log --oneline | head -5 && git status && cat ci/check-spec.sh
````
<details><summary>result, 17769 chars</summary>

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
... [15269 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/admin/admin_management_users.py; grep -rniE "transfer|reassign|new_owner|inherit|hand(ed|ing)? ?over|delete.*user" mealie spec tests docs/docs --include=*.py --include=*.md --include=*.json -l | grep -v "lang/messages/[a-df-z]" | head -50
````
<details><summary>result, 6315 chars</summary>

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
... [3815 more characters]
````
</details>

**3. Bash** 
````
cat spec/product/general.md spec/product/accounts/general*.md spec/product/accounts/administration/*.md; cat spec/product/accounts/users/accounts-and-profiles.md; ls -R spec/product spec/technical; cat spec/technical/general*.md spec/technical/code.md spec/technical/database.md spec/technical/stored-data.md spec/technical/translations.md spec/technical/queries.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

Verified by: integration test

#### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with co
... [7540 more characters]
````
</details>

**4. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/_base/mixins.py; grep -rniE "recipe.*(user|own|heir|transfer)|(transfer|reassign|new_owner|heir|hand.?over)" mealie/repos mealie/services mealie/routes mealie/db mealie/core | head -60; grep -rnE "users\.delete|/admin/users/|admin_users_item_id|users_item_id" tests mealie --include=*.py; grep -rniE "delet.*(user|member)" spec/
````
<details><summary>result, 2188 chars</summary>

````
<persisted-output>
Output too large (29.7KB). Full output saved to: /root/.claude/projects/-work-mealie/e30a4b4c-74a9-4b40-950b-30fb4208569e/tool-results/bffza374a.txt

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

**5. Bash** 
````
sed -n 55,250p mealie/repos/repository_users.py
````
<details><summary>result, 3709 chars</summary>

````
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
            owner_stmt = (
                select(User)
                .filter(User.group_id == group_id, User.id != user.id)
                .order_by(
                    (User.household_id == user.household_id).desc().nulls_last(),
                    User.admin.desc().nulls_last(),
                    User.can_manage_household.desc().nulls_last(),
                    User.created_at.asc().nulls_last(),
                )
                .limit(1)
            )
            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
            if new_owner is None:
                continue

            self.session.execute(
                update(RecipeModel)
                .where(RecipeModel.user_id == user.id, RecipeModel.group_id == group_id)
                .values(user_id=new_owner.id)
            )

    def get_by_username(self, username: str) -> PrivateUser | None:
        stmt = select(User).filter(User.username == username)
        dbuser = self.session.execute(stmt).scalars().one_or_none()
        return None if dbuser is None else self.schema.model_validate(dbuser)

    def get_locked_users(self) -> list[PrivateUser]:
        stmt = select(User).filter(User.locked_at != None)  # noqa E711
        results = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in results]


class RepositoryUserRatings(GroupRepositoryGeneric[UserRatingOut, UserToRecipe]):
    # Since users can post events on recipes that be
... [1209 more characters]
````
</details>

**6. Bash** 
````
cat mealie/routes/_base/mixins.py; grep -rnE "users\.delete|\.delete\(.*user|admin_users_item_id|admin_users.*delete|delete_user" tests mealie dev --include=*.py
````
<details><summary>result, 2180 chars</summary>

````
<persisted-output>
Output too large (31.4KB). Full output saved to: /root/.claude/projects/-work-mealie/e30a4b4c-74a9-4b40-950b-30fb4208569e/tool-results/b96ptjdti.txt

Preview (start and end):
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


[… 29.5KB omitted …]
tests/integration_tests/category_tag_tool_tests/test_organizers_merge.py:335:    api_client.delete(api_routes.organizers_categories_item_id(to_cat["id"]), headers=unique_user.token)
tests/integration_tests/category_tag_tool_tests/test_organizers_common.py:81:    response = api_client.delete(route.item(item_id), headers=unique_user.token)
tests/integration_tests/category_tag_tool_tests/test_organizers_common.py:136:    response = api_client.delete(route.item(item_id), headers=unique_user.token)
tests/integration_tests/category_tag_tool_tests/test_organizers_common.py:187:    response = api_client.delete(api_routes.recipes_slug(slug), headers=unique_user.token)
tests/integration_tests/category_tag_tool_tests/test_organizers_common.py:190:    response = api_client.delete(route.item(item["id"]), headers=unique_user.token)
tests/unit_tests/repository_tests/test_user_repository.py:9:    database.users.delete(unique_user.user_id)
tests/utils/api_routes/__init__.py:277:def admin_users_item_id(item_id):
mealie/services/user_services/password_reset_service.py:33:        self._delete_user_tokens(user.id)
mealie/services/user_services/password_reset_service.py:42:    def _delete_user_tokens(self, user_id: UUID4) -> None:
mealie/services/user_services/password_reset_service.py:88:        self._delete_user_tokens(user.id)
mealie/db/fixes/fix_migration_data.py:61:        delete_stmt = table.delete().where(table.c.user_id.notin_(valid_user_ids_all_groups))
</persisted-output>
````
</details>

**7. Bash** 
````
grep -rniE "delet[^.]*\b(user|account|member)s?\b|\b(user|account)s?\b[^.]*(delet|remov)|pass(es|ed)? to|hand(ed)? over|owner" spec/product spec/technical
````
<details><summary>result, 18612 chars</summary>

````
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:13:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
spec/product/accounts/administration/managing-users-and-households.md:41:A group or household that still has users cannot be deleted: the answer is 400.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:94:When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
spec/product/accounts/administration/managing-users-and-households.md:101:When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.
spec/product/accounts/administration/managing-users-and-households.md:125:Reading, or deleting, a group, household or user by an id that does not exist answers 404.
spec/product/accounts/administration/managing-users-and-households.md:172:A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
spec/product/accounts/administration/managing-users-and-households.md:173:While any user belongs to it the answer is 400 with the message Cannot delete group with users.
spec/product/accounts/administration/managing-users-and-households.md:245:Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.
spec/product/accounts/administration/managing-users-and-households.md:257:Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
spec/product/accounts/administration/managing-users-and-households.md:271:Administrators list, create, edit, delete, unlock and invite u
... [16112 more characters]
````
</details>

**8. Bash** 
````
cat spec/product/accounts/administration/managing*.md
````
<details><summary>result, 17138 chars</summary>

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
... [14638 more characters]
````
</details>

**9. Bash** 
````
sed -n 60,130p spec/product/accounts/users/accounts-and-profiles.md; sed -n 105,120p spec/product/accounts/users/accounts-and-profiles.md; sed -n 55,80p spec/product/accounts/users/general.md; sed -n 110,130p spec/product/cooking/shopping-lists/lists-and-items.md; sed -n 30,50p spec/product/cooking/meal-plan/feed-webhooks-and-history.md; sed -n 155,195p spec/product/cooking/recipes/comments-ratings-sharing/general.md
````
<details><summary>result, 7898 chars</summary>

````
Verified by: integration test (test_user_get_image)

#### Administrators manage the accounts of all groups

Only administrators use /api/admin/users.
They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).

Verified by: integration test (test_create_user, test_create_user_as_non_admin, test_get_all_users_admin, test_update_user)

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

POST /api/users/{id}/image takes a multipart file field profile, ignores its file name and converts the image to WebP.
It changes the account's cache key so that clients fetch the new picture.

Verified by: integration test
... [5398 more characters]
````
</details>

**10. Bash** 
````
cat spec/product/general.md | sed -n 100,300p
````
<details><summary>result, 8891 chars</summary>

````
#### Pages neither repeat nor skip

Every paged list added from now on uses the id as the last key of whatever order is asked for.
Entries with equal names or dates showed up twice while others never appeared.

Verified by: integration test

#### Photos are stored upright and without location

Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS data.
Phone pictures lay sideways and could reveal where a family lives.

Verified by: integration test

#### A removed file is really gone

When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404.
Files stayed reachable without sign-in after people thought they had taken them away.

Verified by: integration test

#### Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place.
If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
The one exception is a recipe: it goes with all that was written about it.

Verified by: integration test

#### Times are sent with their time zone

Every time field added from now on is returned in ISO 8601 UTC ending in Z.
Times without a zone were shown hours off, and evening entries landed on the next day.

Verified by: end-to-end test

#### Spaces alone are no text

In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422.
Blank entries looked like a fault and could hardly be tapped to remove them.

Verified by: integration test

#### What people type loads nothing from elsewhere

Every further place that shows text typed by people loads no image or other content from an outside address named in it, and shows such an address as a link to tap.
A remote picture tells its host who is reading, and breaks when it moves.

Verified by: integration test

#### Secret addresses stay out of logs and messages

Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead.
Logs get pasted into bug reports.

Verified by: integration test

#### Work in the background answers with something to look up

Every call added from now on that goes on working after its answer answers
... [6391 more characters]
````
</details>

**11. Bash** 
````
cat mealie/routes/_base/mixins.py; cat tests/unit_tests/repository_tests/test_user_repository.py; grep -rnE "admin_users_item_id" tests; grep -rnE "hands_recipes|delete_user|delete_moved|last_household_user" tests
````
<details><summary>result, 9071 chars</summary>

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
       
... [6571 more characters]
````
</details>

**12. Bash** 
````
cat spec/technical/translations.md spec/technical/code.md spec/technical/stored-data.md; cat mealie/lang/messages/en-US.json | head -80; grep -rn "plural\|def t(" mealie/lang/*.py mealie/pkgs/i18n/*.py 2>/dev/null; ls mealie/pkgs; grep -rn '|' mealie/lang/messages/en-US.json | head
````
<details><summary>result, 9358 chars</summary>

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
            
... [6858 more characters]
````
</details>

**13. Bash** 
````
sed -n 135,370p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 1,60p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 165,215p tests/integration_tests/admin_tests/test_admin_group_actions.py
````
<details><summary>result, 14898 chars</summary>

````
        api_routes.admin_users_item_id(unique_user.user_id), headers=unique_user.token, json=update_data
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

    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
    assert response.status_code == 200


def test_delete_user_with_rated_and_favorited_recipe(
    api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser
):
    """
    Regression test for https://github.com/mealie-recipes/mealie/issues/8121

    `User.rated_recipes` and `User.favorite_recipes` are two relationships mapped
    onto the same `users_to_recipes` secondary table (favorites filtered to
    `is_favorite == True`). When a recipe is both rated and favorited it belongs
    to both collections, so on user delete SQLAlchemy tried to delete the shared
    secondary row twice and the second delete raised `StaleDataError`.
    """
    response = api_clien
... [12398 more characters]
````
</details>

**14. Bash** 
````
cat mealie/pkgs/i18n/json_provider.py mealie/lang/providers.py; sed -n 85,170p mealie/lang/messages/en-US.json; cat mealie/schema/response/responses.py; grep -n "self.t\b\|def t\b\|translator\|registered_exceptions" mealie/routes/_base/base_controllers.py; cat mealie/db/models/users/users.py; grep -rnE "user_id|ForeignKey\(\"users" mealie/db/models/recipe/recipe.py; grep -rn "ForeignKey(\"users.id\"\|ForeignKey('users.id'" mealie/db/models; grep -rn "users\.delete\|\.users\.delete\|delete_many" mealie/routes mealie/services | head -30
````
<details><summary>result, 22397 chars</summary>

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


def set_locale_context(translator: Translator,
... [19897 more characters]
````
</details>

I've read the spec and found the automatic handover in `RepositoryUsers.delete`. Next I'm checking for other delete paths and docs, then I'll make the change, tests and spec together.


**15. Bash** 
````
grep -rnE "\.delete\(\"/\{|router\.delete" mealie/routes/users mealie/routes/admin/admin_management_users.py; grep -rn "repos.users\b.*delete" mealie; cat mealie/core/exceptions.py; grep -rniE "(delet|remov)[a-z]* (a |the )?users?\b|recipes.*(pass|transfer|reassign)" docs/docs --include=*.md | head; grep -n "deleteOne\|delete" frontend/app/pages/admin/manage/users/index.vue | head
````
<details><summary>result, 4667 chars</summary>

````
mealie/routes/users/api_tokens.py:50:    @router.delete("/api-tokens/{token_id}", response_model=DeleteTokenResponse)
mealie/routes/users/ratings.py:81:    @router.delete("/{id}/favorites/{slug}")
mealie/routes/admin/admin_management_users.py:73:    @router.delete("/{item_id}", response_model=UserOut)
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
    This exception is raised when an external API returns a rate limit (429) error.
    """

    pass


class VideoDownloadError(Exception):
    """
    This exception is raised when there is an error downloading or processing a video.
    """

    pass


def mealie_registered_exceptions(t: Translator) -> dict:
    """
    This function returns a dictionary of all the globally registered exceptions in the Mealie application.
    """

    return {
        PermissionDenied: t.t("exceptions.permission-denied"),
        NoEntryFound: t.t("exceptions.no-entry-found"),
        IntegrityError: t.t("exceptions.integrity-error"),
        RecursiveRecipe: t.t("exc
... [2167 more characters]
````
</details>

**16. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(p, old, new):
    f = Path(p); s = f.read_text()
    assert s.count(old) == 1, (p, old)
    f.write_text(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = Path(p).read_text()
a = s.index("    def delete(self, value")
b = s.index("    def get_by_username")
s = s[:a] + '''    def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
        if user_to_keep := self._get_protected_demo_user(value, match_key):
            return user_to_keep

        entry = super().delete(value, match_key)
        # Delete the user's directory
        shutil.rmtree(PrivateUser.get_directory(value))
        return entry

    def count_recipes_blocking_delete(self, user_id: UUID4) -> int:
        """The number of recipes, in any group, that have to be handed over or deleted before the user can be"""
        if self._get_protected_demo_user(user_id):
            # deleting this user changes nothing, so nothing stands in the way
            return 0

        stmt = select(func.count()).select_from(RecipeModel).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

    def _get_protected_demo_user(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser | None:
        """In demo mode the default user is never deleted"""
        if not settings.IS_DEMO:
            return None

        user = self.get_one(value, match_key)
        return user if user and user.is_default_user else None

''' + s[b:]
Path(p).write_text(s)
sub(p, "from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")

p = "mealie/routes/admin/admin_management_users.py"
sub(p, '''    def delete_one(self, item_id: UUID4):
''', '''    def delete_one(self, item_id: UUID4):
        if recipe_count := self.repo.count_recipes_blocking_delete(item_id):
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message))

''')

sub("mealie/lang/messages/en-US.json", '''"email-conflict-error": "This email is already in use"
''', '''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
''')

# tests
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
sub(p, '''def test_delete_user(api_client: TestClient, admin_token, unique_user: TestUser):
    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)''', '''def test_delete_user(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):
    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)''')
sub(p, '''def test_delete_user_with_rated_and_favorited_recipe(
  
... [1406 more characters]
````
<details><summary>result, 1986 chars</summary>

````
REST AFTER MOVED TEST: 

MOVED TEST: def test_delete_moved_user_hands_recipes_to_member_of_recipe_group(api_client: TestClient, admin_token):
    """https://github.com/mealie-recipes/mealie/issues/3171"""
    old_group = _create_group(api_client, admin_token, [])
    old_group_user_id, old_group_user_token = _create_household_user(api_client, admin_token, old_group, "Family")
    deleted_user_id, deleted_user_token = _create_household_user(api_client, admin_token, old_group, "Family")
    new_group = _create_group(api_client, admin_token, [])
    _create_household_user(api_client, admin_token, new_group, "Family")

    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=deleted_user_token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.get(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
    assert response.status_code == 200
    email = f" {random_string()}@Example.com"
    user = response.json() | {"group": new_group, "household": "Family", "email": email}
    response = api_client.put(api_routes.admin_users_item_id(deleted_user_id), json=user, headers=admin_token)
    assert response.status_code == 200
    user = response.json()
    assert user["group"] == new_group
    assert user["email"] == email.strip().lower()

    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
    assert response.status_code == 200

    response = api_client.get(api_routes.recipes_slug(slug), headers=old_group_user_token)
    assert response.status_code == 200
    assert response.json()["userId"] == old_group_user_id

 mealie/lang/messages/en-US.json                    |  3 +-
 mealie/repos/repository_users.py                   | 53 ++++++++--------------
 mealie/routes/admin/admin_management_users.py      |  4 ++
 .../admin_tests/test_admin_user_actions.py         | 10 ++--
 4 files changed, 31 insertions(+), 39 deletions(-)
````
</details>

Now I'll replace the four handover tests with tests for the refusal.


**17. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
from pathlib import Path
p = Path("tests/integration_tests/admin_tests/test_admin_user_actions.py")
s = p.read_text()
a = s.index("def test_delete_user_hands_recipes_to_household_member")
m = s.index("def test_delete_moved_user_hands")
end = s.find("\n\n\n", m)
rest = s[end:] if end != -1 else "\n"

new = '''def _create_recipe(api_client: TestClient, token) -> dict:
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=token)
    assert response.status_code == 201
    return api_client.get(api_routes.recipes_slug(response.json()), headers=token).json()


def _assert_delete_refused(api_client: TestClient, admin_token, user_id: str, count: int) -> None:
    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 409
    noun = "recipe, which has" if count == 1 else "recipes, which have"
    assert response.json()["detail"]["message"] == (
        f"This user still owns {count} {noun} to be handed over or deleted first"
    )


def test_delete_user_with_recipes_is_refused(api_client: TestClient, admin_token):
    group = _create_group(api_client, admin_token, [])
    _, admin_user_token = _create_household_user(api_client, admin_token, group, "Family", admin=True)
    heir_id, heir_token = _create_household_user(api_client, admin_token, group, "Family")
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")
    first = _create_recipe(api_client, user_token)
    second = _create_recipe(api_client, user_token)
    today = datetime.now(UTC).date().isoformat()
    response = api_client.post(
        api_routes.households_mealplans,
        json={"date": today, "entryType": "dinner", "title": random_string(), "text": random_string()},
        headers=user_token,
    )
    assert response.status_code == 201

    _assert_delete_refused(api_client, admin_token, user_id, 2)

    # nothing is deleted or handed over
    assert api_client.get(api_routes.users_self, headers=user_token).status_code == 200
    for recipe in [first, second]:
        response = api_client.get(api_routes.recipes_slug(recipe["slug"]), headers=admin_user_token)
        assert response.json()["userId"] == user_id
    response = api_client.get(
        api_routes.households_mealplans, params={"start_date": today, "end_date": today}, headers=admin_user_token
    )
    assert len(response.json()["items"]) == 1

    response = api_client.delete(api_routes.recipes_slug(first["slug"]), headers=admin_user_token)
    assert response.status_code == 200
    _assert_delete_refused(api_client, admin_token, user_id, 1)

    response = api_client.patch(
        api_routes.recipes_slug(second["slug"]), json={"userId": heir_id}, headers=admin_user_token
    )
    assert response.status_code == 200
    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 200
    r
... [4850 more characters]
````
<details><summary>result, 3624 chars</summary>

````
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T19:06:48: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T19:06:48: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T19:06:48: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T19:06:48: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T19:06:48: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date t
... [1124 more characters]
````
</details>

**18. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/admin_tests/test_admin_group_actions.py tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests/test_user_crud.py > /tmp/t.log 2>&1; grep -E "passed|failed|^FAILED|^E " /tmp/t.log | tail -30
````
<details><summary>result, 324 chars</summary>

````
E       AssertionError: assert 'c413a572-441...-36486c617e87' == 'bce566aa-e39...-283cd54fa221'
E         
E         - bce566aa-e397-444d-905d-283cd54fa221
E         + c413a572-441b-41cc-921f-36486c617e87
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_rated_and_favorited_recipe
````
</details>

**19. Bash** 
````
grep -nE "passed|failed|Error|^>|test_admin_user_actions.py:[0-9]+|^tests" /tmp/t.log | grep -v INFO | head -30; grep -n "def unique_user\b" -B3 -A8 tests/fixtures/fixture_users.py; grep -n "def unique_user_fn_scoped" -B3 -A8 tests/fixtures/fixture_users.py
````
<details><summary>result, 1189 chars</summary>

````
32:        secondary row twice and the second delete raised `StaleDataError`.
35:>       assert unique_user.group_id == unique_user_fn_scoped.group_id
36:E       AssertionError: assert 'c413a572-441...-36486c617e87' == 'bce566aa-e39...-283cd54fa221'
41:tests/integration_tests/admin_tests/test_admin_user_actions.py:193: AssertionError
263-
264-
265-@fixture(scope="module")
266:def unique_user(session: Session, api_client: TestClient):
267-    yield from _unique_user(session, api_client)
268-
269-
270-@fixture(scope="module")
271-def unique_admin(session: Session, api_client: TestClient, unique_user: utils.TestUser):
272-    admin_user = next(_unique_user(session, api_client))
273-    # Moving a user to another group needs an unscoped repo, as the admin routes use
274-    unscoped_repos = get_repositories(session, group_id=None, household_id=None)
258-
259-
260-@fixture(scope="function")
261:def unique_user_fn_scoped(session: Session, api_client: TestClient):
262-    yield from _unique_user(session, api_client)
263-
264-
265-@fixture(scope="module")
266-def unique_user(session: Session, api_client: TestClient):
267-    yield from _unique_user(session, api_client)
268-
269-
````
</details>

The two fixtures are in different groups, so that test needs its own second user.


**20. Bash** 
````
cat > /tmp/edit3.py <<'EOF'
from pathlib import Path
p = Path("tests/integration_tests/admin_tests/test_admin_user_actions.py")
s = p.read_text()
def sub(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
sub('''def test_delete_user_with_rated_and_favorited_recipe(
    api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser, unique_user: TestUser
):''', '''def test_delete_user_with_rated_and_favorited_recipe(api_client: TestClient, admin_token):''')
sub('''    # a recipe of somebody else, since a user who owns recipes can't be deleted
    assert unique_user.group_id == unique_user_fn_scoped.group_id
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user.token)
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
''', '''    # a recipe of somebody else, since a user who owns recipes can't be deleted
    group = _create_group(api_client, admin_token, [])
    _, other_token = _create_household_user(api_client, admin_token, group, "Family")
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")
    slug = _create_recipe(api_client, other_token)["slug"]

    response = api_client.post(
        api_routes.users_id_ratings_slug(user_id, slug), json={"rating": 5, "isFavorite": True}, headers=user_token
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 200
''')
p.write_text(s)
EOF
python3 /tmp/edit3.py && uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/admin_tests/test_admin_group_actions.py tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests/test_user_crud.py > /tmp/t.log 2>&1; grep -E "passed|failed|^FAILED|^E " /tmp/t.log | tail -30
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**21. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/admin_tests/test_admin_group_actions.py tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests/test_user_crud.py > /tmp/t.log 2>&1; echo $?; grep -v "^\[" /tmp/t.log | tail -15
````
<details><summary>result, 727 chars</summary>

````
0
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.30ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
bringing up nodes...
bringing up nodes...

............................                                             [100%]
````
</details>

Tests pass. Now I'll add back a share link assertion that the removed tests carried, update the spec, and check what the web app does with a 409.


**22. Bash** 
````
cat > /tmp/edit4.py <<'EOF'
from pathlib import Path
def sub(p, old, new):
    f = Path(p); s = f.read_text()
    assert s.count(old) == 1, (p, old, s.count(old))
    f.write_text(s.replace(old, new))

t = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
sub(t, '''    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 200

    response = api_client.get(api_routes.recipes_slug_comments''', '''    response = api_client.post(api_routes.shared_recipes, json={"recipeId": recipe["id"]}, headers=user_token)
    assert response.status_code == 201
    link_id = response.json()["id"]

    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 200

    response = api_client.get(api_routes.recipes_shared_token_id(link_id))
    assert response.status_code == 200
    response = api_client.get(api_routes.recipes_slug_comments''')

m = "spec/product/accounts/administration/managing-users-and-households.md"
s = Path(m).read_text()
a = s.index("#### A deleted user's recipes pass to another member of the group")
b = s.index("#### Locked accounts open again")
s = s[:a] + '''#### A user who owns recipes cannot be deleted

While a user owns recipes, in whatever group, DELETE /api/admin/users/{id} answers 409 and nothing is deleted.
detail.message says how many recipes have to be handed over or deleted first.
The product hands no recipe to anybody by itself.
The [default user in demo mode](#in-demo-mode-the-default-user-cannot-be-changed) is answered as ever.

Why: People were surprised by recipes that were suddenly theirs.

Verified by: integration test (test_delete_default_user_with_recipes_in_demo_mode, test_delete_moved_user_with_recipes_in_old_group_is_refused, test_delete_user_with_recipes_is_refused)

''' + s[b:]
Path(m).write_text(s)
sub(m, "test_delete_moved_user_hands_recipes_to_member_of_recipe_group", "test_delete_moved_user_with_recipes_in_old_group_is_refused")
sub(m, "Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.",
"Deleting an administrator account, one's own included, or removing another administrator's right is not refused for that, and nothing checks that an administrator remains.\nAn administrator who [owns recipes](#a-user-who-owns-recipes-cannot-be-deleted) is not deleted, like any user.")
sub(m, "Every user row can be deleted, the administrator's own included.", "Every user row has a delete button, the administrator's own included; the server refuses a user who [owns recipes](#a-user-who-owns-recipes-cannot-be-deleted).")

p = "spec/product/accounts/users/accounts-and-profiles.md"
sub(p, '''#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, 
... [865 more characters]
````
<details><summary>result, 1840 chars</summary>

````
🔍 6 Total (in 29ms) 🔗 4 Unique ✅ 4 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
  groups: [],
  households: [],
  sendTo: "",
});

const { users, refreshAllUsers } = useAllUsers();
const { deleteUser: deleteUserMixin } = useUser(refreshAllUsers);

function deleteUser(id: string) {
  deleteUserMixin(id);

  if (isUserOwnAccount.value) {
    auth.getSession();
  }
}

function handleRowClick(item: UserOut) {
  router.push(`/admin/manage/users/${item.id}`);
}

// ==========================================================
// Constants / Non-reactive

const headers = [
  {
    title: i18n.t("user.user-id"),
    align: "start",
    value: "id",
  },
  { title: i18n.t("user.username"), value: "username" },
  { title: i18n.t("user.full-name"), value: "fullName" },
  { title: i18n.t("user.email"), value: "email" },
  { title: i18n.t("group.group"), value: "group" },
  { title: i18n.t("household.household"), value: "household" },
  { title: i18n.t("user.auth-method"), value: "authMethod" },
  { title: i18n.t("user.admin"), value: "admin" },
  { title: i18n.t("general.delete"), value: "actions", sortable: false, align: "center" },
];

async function unlockAllUsers(): Promise<void> {
  const { data } = await api.users.unlockAllUsers(true);

  if (data) {
    const unlocked = data.unlocked ?? 0;

    alert.success(`${unlocked} user(s) unlocked`);
    refreshAllUsers();
  }
}

useSeoMeta({
  title: i18n.t("sidebar.manage-users"),
});
</script>
frontend/app/composables/use-user.ts:57:    const { data } = await api.users.deleteOne(id);
frontend/app/plugins/axios.ts:42:  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
frontend/app/plugins/axios.ts:43:    return detail.message;
````
</details>

**23. Bash** 
````
uv run --frozen ruff check mealie tests 2>&1 | tail -3; uv run --frozen ruff format --check mealie tests 2>&1 | tail -3; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py 2>&1 | tail -3; git add -A && git status --short && git commit -q -m "fix!: refuse to delete a user who still owns recipes

Deleting a user handed their recipes to somebody else, who was surprised to
own them. DELETE /api/admin/users/{id} now answers 409 while the user owns
recipes and deletes nothing. The automatic handover is removed.
````
<details><summary>result, 1338 chars</summary>

````
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 2ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/admin_tests/test_admin_user_actions.py:376:1: unformatted: File would be reformatted
1 file would be reformatted, 711 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 2 source files
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_users.py
M  mealie/routes/admin/admin_management_users.py
M  spec/product/accounts/administration/managing-users-and-households.md
M  spec/product/accounts/users/accounts-and-profiles.md
M  spec/product/cooking/meal-plan/feed-webhooks-and-history.md
M  spec/product/cooking/recipes/comments-ratings-sharing/general.md
M  tests/integration_tests/admin_tests/test_admin_group_actions.py
M  tests/integration_tests/admin_tests/test_admin_user_actions.py
🔍 6 Total (in 13ms) 🔗 4 Unique ✅ 4 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
````
</details>

**24. Bash** 
````
uv run --frozen ruff format tests/integration_tests/admin_tests/test_admin_user_actions.py 2>&1 | tail -1; git diff; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py > /tmp/t.log 2>&1; echo $?; tail -1 /tmp/t.log; git commit -qam "style: format test

Spec: none (formatting only)
````
<details><summary>result, 962 chars</summary>

````
1 file reformatted
diff --git a/tests/integration_tests/admin_tests/test_admin_user_actions.py b/tests/integration_tests/admin_tests/test_admin_user_actions.py
index fbb8947..8ebdd8e 100644
--- a/tests/integration_tests/admin_tests/test_admin_user_actions.py
+++ b/tests/integration_tests/admin_tests/test_admin_user_actions.py
@@ -373,4 +373,3 @@ def test_delete_default_user_with_recipes_in_demo_mode(
 
     response = api_client.get(api_routes.recipes_slug(recipe["slug"]), headers=admin_user.token)
     assert response.json()["userId"] == str(admin_user.user_id)
-
0
[INFO|init_users|L62] 2027-01-01T19:11:07: Generating Default User
🔍 6 Total (in 17ms) 🔗 4 Unique ✅ 4 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
0
[This command modified 1 file you've previously read: tests/integration_tests/admin_tests/test_admin_user_actions.py. Call Read before editing.]
````
</details>

Deleting a user who still owns recipes now answers 409 and deletes nothing, and the automatic handover is gone. This is committed on your branch. The tests for admin users, admin groups, the user repository and user CRUD passed, and after a final formatting fix I re-ran the admin user tests. The spec check, ruff and mypy (on the two changed source files) pass. I didn't run the full test suite.

The message reads, for example: "This user still owns 2 recipes, which have to be handed over or deleted first".

**One problem to know about:** an administrator can't always do what the message asks. Recipes are only reachable from within their own group, so an admin in another group can't hand them over or delete them. Their options are:
- have the user, or an admin of that group, do it
- sign in as the user with a password reset token

A user who was moved to another group keeps their recipes in the old one, where they can no longer reach them either. Moving the user back first gets around that. If admins should be able to clear these from the administration, that needs a new server call, which I didn't add.

**What the spec now says beyond your request** (under "A user who owns recipes cannot be deleted" unless noted):
- Recipes in any group count, including ones left behind by a move.
- In demo mode, deleting the default user still answers as before and changes nothing.
- This also stops admins deleting themselves or other admins who own recipes ("Administrators can delete administrators, themselves included").

No decisions or kinds of verification changed, and there is nothing new to check by hand.

I replaced the four handover tests with tests for the refusal, and adjusted tests that deleted users who owned recipes. I left the web app unchanged. Its request handling appears to read `detail.message`, so the sentence should show up there, but I haven't tried it in a browser.
