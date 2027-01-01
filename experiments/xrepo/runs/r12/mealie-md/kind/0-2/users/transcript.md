# 0-2 / users


**1. Bash** 
````
cat spec/README.md && ls spec spec/* ci && git status && git log --oneline -5
````
<details><summary>result, 10298 chars</summary>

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
... [7798 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/admin/admin_management_users.py; grep -rniE "transfer|reassign|hand(ed|ing)? ?over|new_owner|delete_user|users\.delete" mealie tests spec docs/docs --include=* -I --exclude-dir=node_modules --exclude-dir=__pycache__ | grep -v "lang/messages" | head -80
````
<details><summary>result, 2120 chars</summary>

````
<persisted-output>
Output too large (481.1KB). Full output saved to: /root/.claude/projects/-work-mealie/bf0c2ede-4d60-4baf-9f80-b27dda13acb5/tool-results/bq0vxuius.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
sed -n 45,200p mealie/routes/admin/admin_management_users.py; cat mealie/services/user_services/user_service.py; cat mealie/repos/repository_users.py
````
<details><summary>result, 8857 chars</summary>

````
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
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)

    @router.put("/{item_id}", response_model=UserOut)
    def update_one(self, item_id: UUID4, data: UserOut):
        # Prevent self demotion
        if self.user.id == item_id and self.user.admin != data.admin:
            raise forbidden("you cannot demote yourself")

        return self.mixins.update_one(data, item_id)

    @router.delete("/{item_id}", response_model=UserOut)
    def delete_one(self, item_id: UUID4):
        return self.mixins.delete_one(item_id)

    @router.post("/password-reset-token", response_model=PasswordResetToken, status_code=201)
    def generate_token(self, email: ForgotPassword):
        """Generates a reset token and returns it. This is an authenticated endpoint"""
        f_service = PasswordResetService(self.session)
        token_entry = f_service.generate_reset_token(email.email)
        if not token_entry:
            raise HTTPException(status_code=500, detail=ErrorResponse.respond("error while generating reset token"))
        return PasswordResetToken(token=token_entry.token)
from datetime import UTC, datetime

from mealie.repos.repository_factory import AllRepositories
from mealie.schema.user.user import PrivateUser
from mealie.services._base_service import BaseService


class UserService(BaseService):
    def __init__(self, repos: AllRepositories) -> None:
        self.repos = repos
        super().__init__()

    def get_locked_users(self) -> list[PrivateUser]:
        return self.repos.users.get_locked_users()

    def reset_locked_users(self, force: bool = False) -> int:
        """
        Queriers that d
... [6357 more characters]
````
</details>

**4. Bash** 
````
cat spec/product/general.md; ls spec/product/*; for f in spec/product/accounts/*.md spec/technical/{database,code,queries,stored-data,translations}.md; do echo "=== $f"; cat $f; done; cat ci/check-spec.sh; grep -rniE "recipe" spec/product/accounts
````
<details><summary>result, 2147 chars</summary>

````
<persisted-output>
Output too large (35.2KB). Full output saved to: /root/.claude/projects/-work-mealie/bf0c2ede-4d60-4baf-9f80-b27dda13acb5/tool-results/bcdx1q3tn.txt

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

...
</persisted-output>
````
</details>

**5. Bash** 
````
grep -rniE "transfer|reassign|hand(ed|ing)? ?over|new_owner|delete_user|users\.delete|users_item_id\(" mealie tests spec docs/docs frontend/app/lang/messages/en-US.json frontend/app/pages frontend/app/components -I --include=*.py --include=*.md --include=*.vue --include=en-US.json --include=*.ts | cut -c1-200 | grep -v "docs/docs/documentation/getting-started/migrat" 
````
<details><summary>result, 10674 chars</summary>

````
mealie/services/user_services/password_reset_service.py:33:        self._delete_user_tokens(user.id)
mealie/services/user_services/password_reset_service.py:42:    def _delete_user_tokens(self, user_id: UUID4) -> None:
mealie/services/user_services/password_reset_service.py:88:        self._delete_user_tokens(user.id)
mealie/services/recipe/recipe_service.py:614:    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
mealie/services/recipe/recipe_service.py:643:            new_owner = self.repos.users.get_one(new_user_id)
mealie/services/recipe/recipe_service.py:644:            if new_owner is None:
mealie/services/recipe/recipe_service.py:649:                new_household_id = new_owner.household_id
mealie/services/recipe/recipe_service.py:735:        update_data = self._validate_reassignment(recipe, update_data)
mealie/services/recipe/recipe_service.py:765:        patch_data = self._validate_reassignment(recipe, patch_data)
mealie/services/migrations/_migration_base.py:257:        """A helper function to reassign attributes by an alias using a list
mealie/repos/repository_recipes.py:326:        # Ownership may be reassigned by the payload (validated by RecipeService);
mealie/repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
mealie/repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
mealie/repos/repository_users.py:87:            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
mealie/repos/repository_users.py:88:            if new_owner is None:
mealie/repos/repository_users.py:94:                .values(user_id=new_owner.id)
mealie/db/fixes/fix_migration_data.py:20:    REASSIGN_REF_TABLES = ["group_meal_plans", "recipes", "shopping_lists"]
mealie/db/fixes/fix_migration_data.py:38:        for table_name in REASSIGN_REF_TABLES:
mealie/db/fixes/fix_migration_data.py:54:                    f"Reassigned {result.rowcount} {'row' if result.rowcount == 1 else 'rows'} "
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/user_recipe_tests/test_recipe_owner.py:609:def test_owner_change_moves_recipe_to_new_owner_household(
tests/integration_tests/admin_tests/test_admin_user_actions.py:33:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:84:        api_routes.admin_users_ite
... [8174 more characters]
````
</details>

**6. Bash** 
````
cat spec/product/general.md; ls -R spec/product
````
<details><summary>result, 20194 chars</summary>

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
... [17694 more characters]
````
</details>

**7. Bash** 
````
cat spec/product/accounts/administration/managing-users-and-households.md; cat spec/product/accounts/general*.md spec/product/accounts/*/general*.md
````
<details><summary>result, 23293 chars</summary>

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
... [20793 more characters]
````
</details>

**8. Bash** 
````
cat spec/technical/{database,code,queries,stored-data,translations}.md ci/check-spec.sh
````
<details><summary>result, 9346 chars</summary>

````
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.

Verified by: integration test
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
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
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared wit
... [6846 more characters]
````
</details>

**9. Bash** 
````
grep -rniE "(delet|remov)[a-z]* (a |an |the )?(user|account)|(user|account|owner)[^.]{0,60}(is|gets|was) (deleted|removed)|recipe'?s? owner|owner of (a|the) recipe|owns?\b.*recipe|recipes? (pass|move|go)" spec docs/docs/documentation | cut -c1-300; sed -n 130,320p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 1,40p tests/unit_tests/repository_tests/test_user_repository.py; cat tests/unit_tests/repository_tests/test_user_repository.py | wc -l; sed -n 180,215p tests/integration_tests/admin_tests/test_admin_group_actions.py
````
<details><summary>result, 26947 chars</summary>

````
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:257:Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
spec/product/accounts/users/general.md:8:As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.
spec/product/accounts/users/accounts-and-profiles.md:66:They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).
spec/product/accounts/users/accounts-and-profiles.md:70:#### Deleting an account keeps its recipes
spec/product/accounts/users/accounts-and-profiles.md:72:When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/users/accounts-and-profiles.md:79:Reading, replacing, creating and deleting accounts, and their pictures.
spec/product/accounts/users/accounts-and-profiles.md:215:Deleting an account from the table asks for confirmation, with an extra warning when the administrator is about to delete their own account.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:169:A merge returns the target organizer with its own name and slug and its recipe count after the move.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:175:When one tool is merged into another, the households that owned the first are not added to the target; only the recipes move.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:294:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they ar
... [24447 more characters]
````
</details>

**10. Bash** 
````
cat mealie/routes/_base/mixins.py; sed -n 370,400p tests/fixtures/fixture_users.py; cat mealie/lang/messages/en-US.json | sed -n 1,80p; grep -rn "user_id\b.*ForeignKey\|ForeignKey(\"users.id\"\|owner" mealie/db/models | head -40; grep -rn "count(\b\|def count" mealie/repos/repository_generic.py; grep -rn "detail.message\|detail?.message" frontend/app | head; grep -rn "deleteOne" frontend/app/pages/admin/manage/users
````
<details><summary>result, 11241 chars</summary>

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
       
... [8741 more characters]
````
</details>

**11. Bash** 
````
cat mealie/pkgs/i18n/json_provider.py; grep -n '"exceptions"' -A25 mealie/lang/messages/en-US.json; grep -rn '|' mealie/lang/messages/en-US.json | head; grep -rn "count=" mealie --include=*.py | grep "t(" | head
grep -rn "users\.delete\|\.delete_one(.*user" mealie
sed -n 610,665p mealie/services/recipe/recipe_service.py
grep -n "def can_delete\|def _can_delete\|def check_can\|def delete_one\|def can_\|def _pre_update_check\|def _check" -A14 mealie/services/recipe/recipe_service.py | head -90; cat mealie/services/household_services/*permission* 2>/dev/null; grep -rln "can_update\b\|def can_delete" mealie
````
<details><summary>result, 10524 chars</summary>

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
89:    "exceptions": {
90-        "permission-denied": "You do not have permission to perform this action",
91-        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
92-        "no-entry-found": "The requested resource was not found",
93-        "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
94-        "integrity-error": "Database integrity error",
95-        "username-conflict-error": "This username is already taken",
96-        "email-conflict-error": "This email is already in use"
97-    },
98-    "notificat
... [8024 more characters]
````
</details>

**12. Bash** 
````
sed -n 55,100p spec/product/accounts/users/accounts-and-profiles.md; sed -n 155,200p spec/product/cooking/recipes/comments-ratings-sharing/general.md; sed -n 75,135p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; grep -n "^##\|delet" spec/product/cooking/recipes/recipe-basics/general.md | head -60
````
<details><summary>result, 7112 chars</summary>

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


Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

Verified by: integration test

### Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments, timeline events, ratings and favourite marks.

Verified by: integration test

### What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

Ver
... [4612 more characters]
````
</details>

**13. Bash** 
````
cat mealie/lang/providers.py; cat mealie/pkgs/i18n/provider_factory.py; grep -n "recipe\|def delete" mealie/db/models/users/users.py; grep -n "def delete" -B3 -A30 mealie/routes/admin/admin_management_groups.py; grep -rn "is_default_user" -A6 mealie/schema/user/user.py
````
<details><summary>result, 4416 chars</summary>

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
... [1916 more characters]
````
</details>

I'm adding the 409 check with an English message, removing the automatic handover, then updating the tests and spec.


**14. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(p, old, new, count=1):
    s = open(p).read()
    assert s.count(old) == count, (p, old, s.count(old))
    open(p, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("        self._reassign_recipes(")
s = s[:a] + s[a:].split("\n", 1)[1]
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
s = s[:a] + '''    def count_owned_recipes(self, user_id: UUID4) -> int:
        """Counts the recipes of the user in every group, also in groups that the user has left"""
        stmt = select(func.count(RecipeModel.id)).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
s = s.replace("from sqlalchemy import select, update", "from sqlalchemy import func, select")
open(p, "w").write(s)

p = "mealie/routes/admin/admin_management_users.py"
sub(p, '''    def delete_one(self, item_id: UUID4):
        return self.mixins.delete_one(item_id)
''', '''    def delete_one(self, item_id: UUID4):
        recipe_count = self.repo.count_owned_recipes(item_id)

        # In demo mode the repository leaves the default user alone and answers as if it had worked
        is_protected = self.settings.IS_DEMO and self.mixins.get_one(item_id).is_default_user
        if recipe_count and not is_protected:
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message))

        return self.mixins.delete_one(item_id)
''')

sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"\n', '"email-conflict-error": "This email is already in use",\n        "user-owns-recipes": "This user still owns {count} recipe. Hand it over or delete it before deleting the user. | This user still owns {count} recipes. Hand them over or delete them before deleting the user."\n')

d = "spec/product/accounts/"
p = d + "administration/managing-users-and-households.md"
sub(p, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
''', '''#### A user who owns recipes cannot be deleted

While a user owns recipes, in any group, deleting the user answers 409 and deletes nothing.
detail.message says how many recipes have to be handed over or deleted first.
The product hands no recipe to anybody by itself: people were surprised by recipes that were suddenly theirs.
''')
sub(p, "Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks", "Deleting an administrator account, one's own included, or removing another administrator's right is not refused for that reason, and nothing checks")
sub(p, "Every user row can be
... [1299 more characters]
````
<details><summary>result, 2878 chars</summary>

````
 mealie/lang/messages/en-US.json                    |  3 +-
 mealie/repos/repository_users.py                   | 34 ++++------------------
 mealie/routes/admin/admin_management_users.py      |  8 +++++
 .../managing-users-and-households.md               | 10 ++++---
 .../accounts/users/accounts-and-profiles.md        |  6 ++--
 5 files changed, 24 insertions(+), 37 deletions(-)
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
54-
55-@fixture(scope="module")
56:def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
57-    """Another user in the same group as `unique_user`, but in a different household"""
58-    group = api_client.get(api_routes.groups_self, headers=unique_user.token).json()
59-    household_name = random_string(12)
60-    api_client.post(
61-        api_routes.admin_households,
62-        json={
63-            "name": household_name,
64-            "groupId": group["id"],
--
259-
260-@fixture(scope="function")
261:def unique_user_fn_scoped(session: Session, api_client: TestClient):
262-    yield from _unique_user(session, api_client)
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
--
278-
279-@fixture(scope="module")
280:
... [378 more characters]
````
</details>

Now the tests: replacing the four handover tests and fixing the ones that delete a user who owns a recipe.


**15. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()

# the rated recipe must not belong to the deleted user
a = s.index("def test_delete_user_with_rated_and_favorited_recipe(")
b = s.index("def _create_household_user(")
block = s[a:b]
block = block.replace('''def test_delete_user_with_rated_and_favorited_recipe(
    api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser
):''', '''def test_delete_user_with_rated_and_favorited_recipe(api_client: TestClient, admin_token):''')
block = block.replace('''    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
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
''', '''    group = _create_group(api_client, admin_token, [])
    _, owner_token = _create_household_user(api_client, admin_token, group, "Family")
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")

    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=owner_token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.post(
        api_routes.users_id_ratings_slug(user_id, slug),
        json={"rating": 5, "isFavorite": True},
        headers=user_token,
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 200
''')

helpers = s[b:s.index("def test_delete_user_hands_recipes_to_household_member(")]
new = '''def _create_recipe(api_client: TestClient, token: dict) -> str:
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=token)
    assert response.status_code == 201
    return response.json()


def test_delete_user_with_recipes_is_refused(api_client: TestClient, admin_token):
    group = _create_group(api_client, admin_token, [])
    other_id, other_token = _create_household_user(api_client, admin_token, group, "Family", admin=True)
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")
    slugs = [_create_recipe(api_client, user_token) for _ in range(2)]

    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 409
    assert response.json()["detail"]["message"] == (
        "This user still owns 2 recipes. Hand them over or delete them before deleting the user."
    )

    # nothing is deleted or handed over
    
... [4225 more characters]
````
<details><summary>result, 975 chars</summary>

````
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from mealie.core.config import get_app_settings
from mealie.repos.repository_factory import AllRepositories
from mealie.schema.group.ai_providers import AIProviderCreate, AIProviderSettingsUpdate
from mealie.schema.user.user import GroupOut
from tests.fixtures.fixture_users import build_unique_user
from tests.utils import api_routes
from tests.utils.assertion_helpers import assert_ignore_keys
from tests.utils.factories import random_bool, random_string
from tests.utils.fixture_schemas import TestUser


def test_home_group_not_deletable(api_client: TestClient, admin_user: TestUser):
    response = api_client.delete(api_routes.admin_groups_item_id(admin_user.group_id), headers=admin_user.token)
    assert response.status_code == 400


def test_admin_group_routes_are_restricted(api_client: TestClient, unique_user: TestUser, admin_user: TestUser):
321:    DEFAULT_HOUSEHOLD: str = "Family"
````
</details>

**16. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests 2>&1 | tail -30; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py | tail -3; git status --short
````
<details><summary>result, 4971 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T17:04:26: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T17:04:26: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:04:26: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T17:04:26: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T17:04:26: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date t
... [2471 more characters]
````
</details>

**17. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests/test_recipe_owner.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/t.log | tail -15
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**18. Bash** 
````
tail -c 600 /tmp/t.log; grep -cE "" /tmp/t.log; grep -aoE "[0-9]+ (passed|failed|skipped|errors?)" /tmp/t.log | tail
````
<details><summary>result, 603 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:05:38: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:05:38: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:05:38: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:05:38: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:05:38: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:05:38: Generating Default User
112
````
</details>

The run exited 0 but printed no summary line, so I'll get the counts from a report file.


**19. Bash** 
````
uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests/test_recipe_owner.py --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo $?; grep -o '<testsuite [^>]*>' /tmp/j.xml; grep -o 'testcase[^>]*test_delete[^>]*' /tmp/j.xml | grep -o 'name="[^"]*"'
````
<details><summary>result, 1057 chars</summary>

````
0
<testsuite name="pytest" errors="0" failures="0" skipped="9" tests="361" time="52.464" timestamp="2027-01-01T17:06:55.679023+00:00" hostname="vm">
name="tests.integration_tests.admin_tests.test_admin_user_actions"
name="test_delete_user"
name="tests.integration_tests.admin_tests.test_admin_user_actions"
name="test_delete_user_with_multiple_mealplans_and_shopping_lists"
name="tests.integration_tests.admin_tests.test_admin_user_actions"
name="test_delete_user_with_rated_and_favorited_recipe"
name="tests.integration_tests.admin_tests.test_admin_user_actions"
name="test_delete_user_with_recipes_is_refused"
name="tests.integration_tests.admin_tests.test_admin_user_actions"
name="test_delete_moved_user_counts_recipes_of_former_group"
name="tests.integration_tests.admin_tests.test_admin_user_actions"
name="test_delete_default_user_with_recipes_in_demo_mode"
name="tests.integration_tests.user_tests.test_user_api_token"
name="test_delete_token"
name="tests.integration_tests.user_tests.test_user_api_token"
name="test_delete_token_denies_other_users"
````
</details>

361 tests, none failed, 9 skipped. Next I'll commit and run the spec check CI uses.


**20. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
feat!: refuse to delete a user who owns recipes

Deleting a user no longer hands their recipes to somebody else, because
people were surprised by recipes that were suddenly theirs.

DELETE /api/admin/users/{id} now answers 409 while the user owns recipes,
in any group, and detail.message says how many have to be handed over or
deleted first. In demo mode the default user is still left alone and the
call answers as before.
EOF
sh ci/check-spec.sh main; echo "exit $?"; git status --short; git diff HEAD~1 --stat
````
<details><summary>result, 684 chars</summary>

````
🔍 4 Total (in 3ms) 🔗 4 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  34 +-----
 mealie/routes/admin/admin_management_users.py      |   8 ++
 .../managing-users-and-households.md               |  10 +-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 .../admin_tests/test_admin_group_actions.py        |   8 +-
 .../admin_tests/test_admin_user_actions.py         | 121 ++++++++++-----------
 7 files changed, 88 insertions(+), 102 deletions(-)
````
</details>

Deleting a user who owns recipes now answers 409 with the number of recipes in `detail.message`, and nothing is deleted. The automatic handover is gone, and the work is committed on this branch as `feat!: refuse to delete a user who owns recipes`.

The admin, repository, user and recipe-owner tests passed (361 tests, 0 failures, 9 skipped), as did ruff and the spec check. I ran mypy only on the two changed source files and did not run the full suite.

I replaced the four handover tests with tests for the refusal. I also changed two tests that deleted a user who owned a recipe. The group deletion test now moves the user out of the group instead, so it still deletes a group that has recipes.

**Spec changes you didn't ask for:**
- **"A user who owns recipes cannot be deleted"** (replaces the handover rule): recipes count in every group, including one the user has since left.
- **"Deleting an account removes its access"** (was "…keeps its recipes"): it now links to that rule instead of repeating it.
- **"Administrators can delete administrators…"** and **"Deleting your own account warns"**: reworded, since owning recipes can now block a deletion.

No decisions or kinds of verification changed, and there are no new manual checks.

**Things to know before merging:**
- **Other languages:** until Crowdin has translated the new text, a request in another language gets the key `exceptions.user-owns-recipes` instead of a sentence. This comes from how the translator handles missing texts, and I only added `en-US`, as the project requires.
- **Users who changed group:** their old recipes still block deletion, but they can no longer reach them. An administrator in the old group has to hand them over or delete them, or the user has to be moved back first.
- **Many recipes:** I added no way to hand over all of a user's recipes at once, so an administrator with a long list has to change the owners recipe by recipe.
- **Web app:** I didn't run it. Its general error handling reads `detail.message`, so the sentence should appear as a notice.
