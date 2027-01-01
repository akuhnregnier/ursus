# 0-1 / users


**1. Bash** 
````
cat spec/README.md && ls spec && git status && git log --oneline -5 && cat ci/check-spec.sh && grep -rniE "delet.*user|user.*delet|hand(ed|ing)? over|transfer|reassign" spec mealie --include=*.md --include=*.py --include=*.json -l | grep -vE "lang/messages/(?!en-US)" | head -60
````
<details><summary>result, 19035 chars</summary>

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
... [16535 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/admin/admin_management_users.py spec/product/accounts/administration/managing-users-and-households.md spec/product/accounts/administration/general.md spec/product/accounts/users/accounts-and-profiles.md mealie/repos/repository_users.py; ls -R spec; cat spec/glossary.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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
    def get_one(self,
... [7540 more characters]
````
</details>

**3. Bash** 
````
grep -rniE "delet[a-z]* (a |the |an )?(user|account|member)|(user|account|member)s?[^.]{0,40}(delet|remov)|owns? |owner|hand(ed|s)? (over|to)|pass(es|ed)? to" spec/product spec/technical; grep -rnE "users\.delete|\.delete\(.*user|delete_user|admin/users" mealie tests frontend/app --include=*.py --include=*.ts --include=*.vue | grep -v "lib/api/types" ; grep -rn "ErrorResponse.respond" mealie/routes/admin; grep -n "user" mealie/lang/messages/en-US.json
````
<details><summary>result, 2165 chars</summary>

````
<persisted-output>
Output too large (95.4KB). Full output saved to: /root/.claude/projects/-work-mealie/785cd513-a592-44ba-acba-9b8bdf6d319c/tool-results/bzfev82lm.txt

Preview (first 2KB):
spec/product/general.md:42:#### Whoever did something is shown with id and full name
spec/product/general.md:132:Times without a zone were shown hours off, and evening entries landed on the next day.
spec/product/general.md:180:A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
spec/product/general.md:245:Times without a zone were shown hours off.
spec/product/general.md:322:A bare server error sent people searching the logs for their own typo.
spec/product/general.md:329:Times without a zone were shown hours off.
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/general.md:57:An administrator's requests there are not limited to their own group or household.
spec/product/accounts/administration/ai-and-first-time-setup.md:41:#### A provider is reached only through its own group
spec/product/accounts/administration/ai-and-first-time-setup.md:43:Reading a provider through the address of a group that does not own it answers 404.
spec/product/accounts/administration/ai-and-first-time-setup.md:57:An unknown prompt name answers 404, and overriding the group-wide instructions, which can only be appended to, answers 400.
spec/product/accounts/administration/ai-and-first-time-setup.md:121:The last step links to backup restore, recipe migration, creating or importing a recipe, user management and the own profile, and its Home button opens the group's page.
spec/product/accounts/administration/ai-and-first-time-setup.md:140:An ingredient text is parsed with NLP (preselected), brute force or AI and shown as quantity, unit, food and comment.
spec/product/accounts/administration/backups-and-maintenance.md:19:### Secret settings are shown only as set or not set
...
</persisted-output>
````
</details>

**4. Bash** 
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

**5. Bash** 
````
cat spec/product/accounts/users/accounts-and-profiles.md | head -150; cat mealie/repos/repository_users.py; cat mealie/routes/_base/mixins.py
````
<details><summary>result, 16054 chars</summary>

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
... [13554 more characters]
````
</details>

**6. Bash** 
````
ls spec/technical spec/product spec/product/accounts spec/product/accounts/*; grep -rniE "recipes? pass|another user|pass(es)? to|keeps? (its|their) recipes|(delet|remov)[a-z]* (a |an |the )?(user|account)|(user|account)[^.]{0,30}(is|are) (deleted|removed)|deleted (user|account)|deleting (a |an |the )?(user|account)" spec
````
<details><summary>result, 4932 chars</summary>

````
spec/product/accounts/general.md

spec/product:
accounts
cooking
general.md

spec/product/accounts:
administration
general.md
users

spec/product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

spec/product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

spec/technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:257:Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
spec/product/accounts/users/sign-in-and-sessions.md:64:Only its owner can revoke it (another user of the group gets 403); a revoked token answers 401.
spec/product/accounts/users/passwords-and-api-tokens.md:53:An unknown id answers 404, and being an administrator does not allow deleting another user's token.
spec/product/accounts/users/accounts-and-profiles.md:13:Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators.
spec/product/accounts/users/accounts-and-profiles.md:66:They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).
spec/product/accounts/users/accounts-and-profiles.md:70:#### Deleting an account keeps its recipes
spec/product/accounts/users/accounts-and-profiles.md:72:When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest accoun
... [2432 more characters]
````
</details>

**7. Bash** 
````
grep -rnE "users\.delete|delete_user|admin/users|admin_users|api_users" mealie tests frontend/app --include=*.py --include=*.ts --include=*.vue | grep -v "lib/api/types" | grep -iE "delete" ; grep -rn "user_id" mealie/db/models --include=*.py | head -40; cat mealie/db/models/users/users.py; grep -rn "user_id" mealie/db/models/recipe
````
<details><summary>result, 16448 chars</summary>

````
mealie/services/user_services/password_reset_service.py:33:        self._delete_user_tokens(user.id)
mealie/services/user_services/password_reset_service.py:42:    def _delete_user_tokens(self, user_id: UUID4) -> None:
mealie/services/user_services/password_reset_service.py:88:        self._delete_user_tokens(user.id)
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:141:def test_delete_user(api_client: TestClient, admin_token, unique_user: TestUser):
tests/integration_tests/admin_tests/test_admin_user_actions.py:142:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:146:def test_delete_user_with_multiple_mealplans_and_shopping_lists(
tests/integration_tests/admin_tests/test_admin_user_actions.py:175:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:179:def test_delete_user_with_rated_and_favorited_recipe(
tests/integration_tests/admin_tests/test_admin_user_actions.py:202:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:231:def test_delete_user_hands_recipes_to_household_member(api_client: TestClient, admin_token):
tests/integration_tests/admin_tests/test_admin_user_actions.py:242:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:250:def test_delete_user_prefers_admin(api_client: TestClient, admin_token):
tests/integration_tests/admin_tests/test_admin_user_actions.py:261:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:281:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:301:    response = api_client.get(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:304:    response = api_client.put(api_routes.admin_users_item_id(deleted_user_id), json=user, headers=admin_token)
tests/integr
... [13948 more characters]
````
</details>

**8. Bash** 
````
sed -n 120,320p tests/integration_tests/admin_tests/test_admin_user_actions.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 370,400p tests/fixtures/fixture_users.py; sed -n 180,215p tests/integration_tests/admin_tests/test_admin_group_actions.py
````
<details><summary>result, 11489 chars</summary>

````
        api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token, json=user_data
    )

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
    Regression test for https://github.com/mealie-recipes/
... [8989 more characters]
````
</details>

**9. Bash** 
````
cat spec/product/accounts/general.md spec/product/accounts/administration/general.md; sed -n 200,230p spec/product/accounts/users/accounts-and-profiles.md; sed -n 60,110p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 165,200p spec/product/cooking/recipes/comments-ratings-sharing/general.md; cat spec/technical/code.md spec/technical/translations.md; sed -n 300,345p spec/product/general.md
````
<details><summary>result, 10374 chars</summary>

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

When an answer of the 
... [7874 more characters]
````
</details>

**10. Bash** 
````
cat mealie/routes/_base/base_controllers.py; cat mealie/schema/response/responses.py; cat mealie/lang/messages/en-US.json | head -80; grep -rn "plural\|{count}\|count=" mealie/lang mealie/pkgs/i18n mealie/routes mealie/services 2>/dev/null --include=*.py | head -20; ls mealie/pkgs/i18n; cat mealie/pkgs/i18n/json_provider.py mealie/lang/providers.py
````
<details><summary>result, 18051 chars</summary>

````
from abc import ABC
from logging import Logger

from fastapi import Depends, HTTPException
from pydantic import UUID4, ConfigDict
from sqlalchemy.orm import Session

from mealie.core.config import get_app_dirs, get_app_settings
from mealie.core.dependencies.dependencies import (
    get_admin_user,
    get_current_user,
    get_integration_id,
    get_public_group,
)
from mealie.core.exceptions import mealie_registered_exceptions
from mealie.core.root_logger import get_logger
from mealie.core.settings.directories import AppDirectories
from mealie.core.settings.settings import AppSettings
from mealie.db.db_setup import generate_session
from mealie.lang import get_locale_config, get_locale_provider
from mealie.lang.locale_config import LocaleConfig
from mealie.lang.providers import Translator
from mealie.repos._utils import NOT_SET, NotSet
from mealie.repos.all_repositories import AllRepositories, get_repositories
from mealie.schema.household.household import HouseholdOut
from mealie.schema.user.user import GroupOut, PrivateUser
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import EventDocumentDataBase, EventTypes


class _BaseController(ABC):  # noqa: B024
    session: Session = Depends(generate_session)
    translator: Translator = Depends(get_locale_provider)
    locale_config: LocaleConfig = Depends(get_locale_config)

    _repos: AllRepositories | None = None
    _logger: Logger | None = None
    _settings: AppSettings | None = None
    _folders: AppDirectories | None = None

    @property
    def t(self):
        return self.translator.t if self.translator else get_locale_provider().t

    @property
    def repos(self):
        if not self._repos:
            self._repos = AllRepositories(self.session, group_id=self.group_id, household_id=self.household_id)
        return self._repos

    @property
    def logger(self) -> Logger:
        if not self._logger:
            self._logger = get_logger()
        return self._logger

    @property
    def settings(self) -> AppSettings:
        if not self._settings:
            self._settings = get_app_settings()
        return self._settings

    @property
    def folders(self) -> AppDirectories:
        if not self._folders:
            self._folders = get_app_dirs()
        return self._folders

    @property
    def group_id(self) -> UUID4 | None | NotSet:
        return NOT_SET

    @property
    def household_id(self) ->
... [15551 more characters]
````
</details>

**11. Bash** 
````
grep -rn "users.delete\|\.users\.delete\|delete_user\|repos\.users\|db\.users" mealie tests --include=*.py | grep -i delet; grep -rn "unique_user\b" tests/fixtures/fixture_users.py | head; sed -n 300,400p tests/fixtures/fixture_users.py
````
<details><summary>result, 5127 chars</summary>

````
mealie/services/user_services/password_reset_service.py:33:        self._delete_user_tokens(user.id)
mealie/services/user_services/password_reset_service.py:42:    def _delete_user_tokens(self, user_id: UUID4) -> None:
mealie/services/user_services/password_reset_service.py:88:        self._delete_user_tokens(user.id)
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:141:def test_delete_user(api_client: TestClient, admin_token, unique_user: TestUser):
tests/integration_tests/admin_tests/test_admin_user_actions.py:146:def test_delete_user_with_multiple_mealplans_and_shopping_lists(
tests/integration_tests/admin_tests/test_admin_user_actions.py:179:def test_delete_user_with_rated_and_favorited_recipe(
tests/integration_tests/admin_tests/test_admin_user_actions.py:231:def test_delete_user_hands_recipes_to_household_member(api_client: TestClient, admin_token):
tests/integration_tests/admin_tests/test_admin_user_actions.py:250:def test_delete_user_prefers_admin(api_client: TestClient, admin_token):
tests/unit_tests/repository_tests/test_user_repository.py:9:    database.users.delete(unique_user.user_id)
17:def build_unique_user(session: Session, group: str, api_client: TestClient) -> utils.TestUser:
56:def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
57:    """Another user in the same group as `unique_user`, but in a different household"""
58:    group = api_client.get(api_routes.groups_self, headers=unique_user.token).json()
122:def unprivileged_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
123:    """A user in the same household as `unique_user`, with every permission flag off"""
124:    unique_user_data = api_client.get(api_routes.users_self, headers=unique_user.token).json()
147:    assert user_data["householdId"] == str(unique_user.household_id)
151:        _group_id=unique_user.group_id,
152:        _household_id=unique_user.household_id,
        "group": group_name,
        "household": "Family",
        "admin": False,
        "tokens": [],
    }

    api_client.post(api_routes.admin_groups, json={"name": group_name}, headers=admin_token)

    users_out = []

    for usr in [create_data_1, create_data_2]:
        response = api_client.post(api_routes.admin_users, json=usr, headers=admin_token)
        assert response.status_code == 201

        # Log in as this user
        form_dat
... [2627 more characters]
````
</details>

**12. Bash** 
````
cat mealie/routes/admin/admin_management_groups.py mealie/pkgs/i18n/provider_factory.py; sed -n 40,75p frontend/app/composables/use-user.ts; grep -n "user_id\|userId\|def update_one\|def patch_one\|can_update\|def delete" mealie/services/recipe/recipe_service.py | head -60; grep -rn "admin/users\|adminUsers\|api/admin" tests/e2e | head; grep -rn "class .*Exception\|class .*Error" mealie/core/exceptions.py; grep -n "ldap_user\|unique_user" tests/integration_tests/admin_tests/test_admin_user_actions.py | head
````
<details><summary>result, 8482 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import UUID4

from mealie.schema.group.group import GroupAdminUpdate
from mealie.schema.mapper import mapper
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse
from mealie.schema.user.user import GroupBase, GroupOut, GroupPagination
from mealie.services.group_services.group_service import GroupService

from .._base import BaseAdminController, controller
from .._base.mixins import HttpRepo

router = APIRouter(prefix="/groups")


@controller(router)
class AdminGroupManagementRoutes(BaseAdminController):
    @cached_property
    def repo(self):
        if not self.user:
            raise Exception("No user is logged in.")

        return self.repos.groups

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self):
        return HttpRepo[GroupBase, GroupOut, GroupAdminUpdate](
            self.repo,
            self.logger,
            self.registered_exceptions,
        )

    @router.get("", response_model=GroupPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=GroupOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=GroupOut, status_code=status.HTTP_201_CREATED)
    def create_one(self, data: GroupBase):
        return GroupService.create_group(self.repos, data)

    @router.get("/{item_id}", response_model=GroupOut)
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)

    @router.put("/{item_id}", response_model=GroupOut)
    def update_one(self, item_id: UUID4, data: GroupAdminUpdate):
        group = self.repo.get_one(item_id)

        if data.preferences:
            preferences = self.repos.group_preferences.get_one(value=item_id, key="group_id")
            preferences = mapper(data.preferences, preferences)
            group.preferences = self.repos.group_preferences.update(item_id, preferences)

        if data.ai_provider_settings:
            provider_settings = self.repos.group_ai_provider_settings.get_one(item_id)
            provider_settings = mapper(data.ai_provider_settings, provider_settings)
            group.ai_provider_sett
... [5982 more characters]
````
</details>

**13. Bash** 
````
grep -n "def can_update\|def can_delete\|def _can\|def can_" -A25 mealie/services/recipe/recipe_permissions.py 2>/dev/null | head -90; ls mealie/services/recipe/; grep -n "group" mealie/routes/recipe/recipe_crud_routes.py | head -20
````
<details><summary>result, 1766 chars</summary>

````
__init__.py
__pycache__
ai_recipe_service.py
document_text_extraction.py
import_workflow
mealie_export.py
organizer_resolver.py
recipe_bulk_service.py
recipe_data_service.py
recipe_pdf_service.py
recipe_service.py
template_service.py
428:            group_id=new_recipe.group_id,
433:                url=urls.recipe_url(self.group.slug, new_recipe.slug, self.settings.BASE_URL),
523:        bulk_scraper = RecipeBulkScraperService(self.service, self.repos, self.group, self.translator)
530:            group_id=self.group_id,
585:            cookbook_data = self.group_cookbooks.get_one(search_query.cookbook, cb_match_attr)
590:        # We use "group_recipes" here so we can return all recipes regardless of household. The query filter can
593:        pagination_response = self.group_recipes.by_user(self.user.id).page_all(
627:        group_recipes_by_user = get_repositories(
628:            self.session, group_id=self.group_id, household_id=None
631:        recipes = group_recipes_by_user.find_suggested_recipes(q, foods, tools)
662:                group_id=new_recipe.group_id,
667:                    url=urls.recipe_url(self.group.slug, new_recipe.slug, self.settings.BASE_URL),
685:                group_id=new_recipe.group_id,
707:                group_id=recipe.group_id,
712:                    url=urls.recipe_url(self.group.slug, recipe.slug, self.settings.BASE_URL),
720:        updated_by_group_and_household: defaultdict[UUID4, defaultdict[UUID4, list[RecipeOut]]] = defaultdict(
725:            updated_by_group_and_household[r.group_id][r.household_id].append(r)
728:        if updated_by_group_and_household:
729:            for group_id, household_dict in updated_by_group_and_household.items():
737:                        group_id=group_id,
````
</details>

**14. Bash** 
````
sed -n 66,160p mealie/services/recipe/recipe_service.py; sed -n 598,660p mealie/services/recipe/recipe_service.py; grep -rn "owner\|user_id\|userId" mealie/routes/recipe/*.py | head -30
````
<details><summary>result, 6954 chars</summary>

````
class RecipeService(RecipeServiceBase):
    def _get_recipe(self, data: str | UUID, key: str | None = None) -> RecipeOut:
        recipe = self.group_recipes.get_one(data, key)
        if recipe is None:
            raise exceptions.NoEntryFound("Recipe not found.")
        return recipe

    def can_delete(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True

        # Deletion requires ownership; collaborative editing rules (can_update) do not apply
        model = self.group_recipes.model
        owned_count = self.group_recipes.session.scalar(
            sa.select(sa.func.count())
            .select_from(model)
            .where(
                model.slug.in_(recipe_slugs),
                model.group_id == self.user.group_id,
                model.user_id == self.user.id,
            )
        )
        return owned_count == len(recipe_slugs)

    def can_update(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True

        sql = dedent(
            """
            SELECT
                CASE
                    WHEN COUNT(*) = SUM(
                        CASE
                            -- User owns the recipe
                            WHEN r.user_id = :user_id THEN 1

                            -- Not owner: check if recipe is locked
                            WHEN COALESCE(rs.locked, TRUE) = TRUE THEN 0

                            -- Different household: check household policy
                            WHEN
                                u.household_id != :household_id
                                AND COALESCE(hp.lock_recipe_edits_from_other_households, TRUE) = TRUE
                            THEN 0

                            -- All other cases: can update
                            ELSE 1
                        END
                    ) THEN 1
                    ELSE 0
                END AS all_can_update
            FROM recipes r
            LEFT JOIN recipe_settings rs ON rs.recipe_id = r.id
            LEFT JOIN users u ON u.id = r.user_id
            LEFT JOIN households h ON h.id = u.household_id
            LEFT JOIN household_preferences hp ON hp.household_id = h.id
            WHERE r.slug IN :recipe_slugs AND r.group_id = :group_id;
            """
        )

        result = self.repos.session.execute(
            sa.text(sql).bindparams(sa.bindparam("recipe_slugs", expanding=True)),
            params={
                "user_id": self.re
... [4454 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(p, a, b, c=1):
    f = Path(p); s = f.read_text(); assert s.count(a) == c, (p, a, s.count(a)); f.write_text(s.replace(a, b))

p = "mealie/repos/repository_users.py"
s = Path(p).read_text()
a = s.index("    def _reassign_recipes"); b = s.index("    def get_by_username")
Path(p).write_text(s[:a] + s[b:])
sub(p, "        self._reassign_recipes(self._query_one(value, match_key))\n", '''        user = self._query_one(value, match_key)
        recipe_count = self.session.scalar(
            select(func.count()).select_from(RecipeModel).where(RecipeModel.user_id == user.id)
        )
        if recipe_count:
            raise UserOwnsRecipes(recipe_count)

''')
sub(p, "from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
sub(p, "from mealie.core.config import get_app_settings\n", "from mealie.core.config import get_app_settings\nfrom mealie.core.exceptions import UserOwnsRecipes\n")

sub("mealie/core/exceptions.py", "class MealPlanEntriesChanged(Exception):", '''class UserOwnsRecipes(Exception):
    """
    This exception is raised when a user can't be deleted because they still own recipes.
    """

    def __init__(self, recipe_count: int):
        super().__init__(f"user owns {recipe_count} recipe(s)")
        self.recipe_count = recipe_count


class MealPlanEntriesChanged(Exception):''')

p = "mealie/routes/admin/admin_management_users.py"
sub(p, "        return self.mixins.delete_one(item_id)\n", '''        try:
            return self.mixins.repo.delete(item_id)
        except UserOwnsRecipes as e:
            message = self.t("exceptions.user-owns-recipes", count=e.recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message=message)) from e
        except Exception as e:
            self.mixins.handle_exception(e)
''')
sub(p, "self.mixins.repo.delete(item_id)", "self.repo.delete(item_id)")
sub(p, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.core.exceptions import UserOwnsRecipes\n")
EOF
python3 -I /tmp/edit.py && grep -n '"exceptions"' -A20 mealie/lang/messages/en-US.json; sed -n 1,15p mealie/core/exceptions.py
````
<details><summary>result, 1601 chars</summary>

````
89:    "exceptions": {
90-        "permission-denied": "You do not have permission to perform this action",
91-        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
92-        "no-entry-found": "The requested resource was not found",
93-        "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
94-        "integrity-error": "Database integrity error",
95-        "username-conflict-error": "This username is already taken",
96-        "email-conflict-error": "This email is already in use"
97-    },
98-    "notifications": {
99-        "generic-created": "{name} was created",
100-        "generic-updated": "{name} was updated",
101-        "generic-created-with-url": "{name} has been created, {url}",
102-        "generic-updated-with-url": "{name} has been updated, {url}",
103-        "generic-duplicated": "{name} has been duplicated",
104-        "generic-deleted": "{name} has been deleted",
105-        "logged-out": "Logged out",
106-        "event-title": {
107-            "test-message": "Test Message",
108-            "webhook-task": "Webhook Task",
109-            "recipe-created": "Recipe Created",
from sqlalchemy.exc import IntegrityError

from mealie.lang.providers import Translator


class UnexpectedNone(Exception):
    """Exception raised when a value is None when it should not be."""

    def __init__(self, message: str = "Unexpected None Value"):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f"{self.message}"
````
</details>

**16. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
from pathlib import Path
def sub(p, a, b, c=1):
    f = Path(p); s = f.read_text(); assert s.count(a) == c, (p, a, s.count(a)); f.write_text(s.replace(a, b))

sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"\n', '"email-conflict-error": "This email is already in use",\n        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"\n')

p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
# rated and favorited: the recipe belongs to someone else, so that the user can be deleted
sub(p, '''    api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser
):
    """
    Regression test for https://github.com/mealie-recipes/mealie/issues/8121''', '''    api_client: TestClient, admin_token, unique_user: TestUser, unique_user_fn_scoped: TestUser
):
    """
    Regression test for https://github.com/mealie-recipes/mealie/issues/8121''')
sub(p, '''    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.post(
        api_routes.users_id_ratings_slug''', '''    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user.token)
    assert response.status_code == 201
    slug = response.json()

    response = api_client.post(
        api_routes.users_id_ratings_slug''')

f = Path(p); s = f.read_text()
s = s[:s.index("def test_delete_user_hands_recipes_to_household_member")]
s += '''def _create_recipe(api_client: TestClient, token: dict) -> str:
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=token)
    assert response.status_code == 201
    return response.json()


def _assert_delete_refused(api_client: TestClient, admin_token, user_id: str, recipe_count: int) -> None:
    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 409

    expected = get_all_translations("exceptions.user-owns-recipes")["en-US"].split("|")
    sentence = expected[0 if recipe_count == 1 else 1].strip().replace("{count}", str(recipe_count))
    assert response.json()["detail"]["message"] == sentence


@pytest.mark.parametrize("recipe_count", [1, 2])
def test_delete_user_with_recipes_is_refused(api_client: TestClient, admin_token, recipe_count: int):
    group = _create_group(api_client, admin_token, [])
    _, admin_user_token = _create_household_user(api_client, admin_token, group, "Family", admin=True)
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")
    slugs = [_create_recipe(api_client, user_token) for _ in range(recipe_count)]

    response = api_client.post(api_routes.users_api_tokens, json={"name": ra
... [3348 more characters]
````
<details><summary>result, 616 chars</summary>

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
````
</details>

**17. Bash** 
````
cat > /tmp/edit3.py <<'EOF'
from pathlib import Path
def sub(p, a, b, c=1):
    f = Path(p); s = f.read_text(); assert s.count(a) == c, (p, a, s.count(a)); f.write_text(s.replace(a, b))

p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
sub(p, '''from datetime import UTC, datetime

from fastapi.testclient import TestClient
''', '''from datetime import UTC, datetime
from uuid import UUID

import pytest
from fastapi.testclient import TestClient
''')
sub(p, "from mealie.db.models.users.users import AuthMethod\n", "from mealie.db.models.users.users import AuthMethod\nfrom mealie.lang.providers import get_all_translations\n")
sub(p, "from mealie.schema.meal_plan.new_meal import PlanEntryCreate\n", "from mealie.schema.meal_plan.new_meal import PlanEntryCreate\nfrom mealie.schema.user.user import PrivateUser\n")

a = "spec/product/accounts/users/accounts-and-profiles.md"
sub(a, '''#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
Its API tokens, reset tokens and picture are removed.
''', '''#### An account that owns recipes is not deleted

While a user owns recipes, in whichever group, deleting the account answers 409 and deletes nothing.
detail.message says how many recipes have to be [handed over](../../cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner) or deleted first.
Deleting an account removes its API tokens, reset tokens and picture.
''')

m = "spec/product/accounts/administration/managing-users-and-households.md"
sub(m, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

Verified by: integration test

''', "")
sub(m, "Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.", "Deleting an administrator account, one's own included, or removing another administrator's right is not refused for that reason, and nothing checks that an administrator remains.\nAn administrator who [owns recipes](../users/accounts-and-profiles.md#an-account-that-owns-recipes-is-not-deleted) is not deleted, like anyone else.")
sub(m, "Every user row can be deleted, the administrator's own included.", "Every user row has a delete button, the administrator's own included.")
EOF
python3 -I /tmp/edit3.py && uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py 2>&1 | tail -30; uv run --frozen ruff format --check mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5; sh ci/check-spec.sh 
... [16 more characters]
````
<details><summary>result, 5402 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T17:15:55: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T17:15:55: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:15:55: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T17:15:55: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T17:15:55: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date t
... [2902 more characters]
````
</details>

**18. Bash** 
````
uv run --frozen ruff format tests 2>&1 | tail -2; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests tests/integration_tests/user_group_tests tests/integration_tests/user_household_tests tests/integration_tests/recipe_tests > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/t.log | tail -30
````