# 0-1 / users


**1. Bash** 
````
cat spec/README.md && ls spec ci && git log --oneline | head -5 && git status && grep -rniE "delet.*user|user.*delet|transfer|reassign|hand.*over" spec mealie --include=*.py --include=*.md | grep -v "lang/messages" | head -60
````
<details><summary>result, 21241 chars</summary>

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
... [18741 more characters]
````
</details>

**2. Bash** 
````
sed -n 1,140p spec/product/accounts/administration/managing-users-and-households.md; sed -n 240,420p spec/product/accounts/administration/managing-users-and-households.md; cat spec/product/accounts/administration/general.md; cat spec/product/accounts/users/accounts-and-profiles.md; ls -R spec; cat ci/check-spec.sh ci/spec.markdownlint.json
````
<details><summary>result, 2167 chars</summary>

````
<persisted-output>
Output too large (33.8KB). Full output saved to: /root/.claude/projects/-work-mealie/2d8c4874-1f93-4a04-8363-ad0fd8bfa728/tool-results/b51sifpju.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**3. Bash** 
````
cat mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; cat mealie/repos/repository_users.py; cat mealie/db/models/users/users.py; git grep -nE "test_delete_last_household_user|test_delete_user|hands_recipes|transfer_recipes|reassign_recipes" -- tests mealie spec; git grep -nE "users\.delete|/api/admin/users|admin_users_item_id" -- mealie tests dev docs | head -60
````
<details><summary>result, 29453 chars</summary>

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
... [26953 more characters]
````
</details>

**4. Bash** 
````
cat tests/integration_tests/admin_tests/test_admin_user_actions.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 370,410p tests/fixtures/fixture_users.py
````
<details><summary>result, 14340 chars</summary>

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
... [11840 more characters]
````
</details>

**5. Bash** 
````
sed -n 1,140p spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 6212 chars</summary>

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
... [3712 more characters]
````
</details>

**6. Bash** 
````
sed -n 240,400p spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 5531 chars</summary>

````
Verified by: integration test

#### Administrators can delete administrators, themselves included

Only the change of one's own administrator flag is blocked.
Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.

Verified by: integration test

#### Unlocking reports how many accounts were opened

POST /api/admin/users/unlock answers with the number of accounts it unlocked, which can be 0. force is false by default, so only accounts whose lockout time has passed are opened.

Verified by: integration test

#### A new reset token voids earlier ones

Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
The address is matched regardless of capitals and the answer is 201.

Verified by: integration test

#### A handed-over reset token is short-lived

A reset token from an administrator works for PASSWORD_RESET_TOKEN_TIME hours, 1 by default and never less than 1.
No e-mail is sent for it.

Verified by: integration test

### User management pages

Administrators list, create, edit, delete, unlock and invite users in the web app.

Verified by: end-to-end test

#### Switching a user to administrator grants everything

In the create and edit forms, switching on Administrator also switches on invite, manage, manage household, organize and advanced features, and locks those switches.
Switching it off turns all of them off, not back to their earlier values.

Verified by: integration test

#### No moving users between groups in the web app

The group of an existing user is shown but cannot be chosen.

Why: Changing a user's group cannot be handled properly in most scenarios.

Verified by: end-to-end test

#### Columns of the user table

The user table shows ID, username, full name, e-mail, group, household, sign-in method, whether the user is an administrator, and a delete button.

Verified by: end-to-end test

#### Deleting your own account warns

Every user row can be deleted, the administrator's own included.
For the own account the confirmation adds a warning that this permanently deletes it.

Verified by: integration test

#### Reset locked users

A menu action on the user list unlocks every locked account at once, without asking, also those whose lockout time has not passed.
A notice says how many were unlocked.

Verified by: end-to-end test

#### Invite is offered only with password login

The user list
... [3031 more characters]
````
</details>

**7. Bash** 
````
cat spec/product/accounts/users/accounts-and-profiles.md | sed -n 55,100p; sed -n 150,200p spec/product/cooking/recipes/comments-ratings-sharing/general.md; sed -n 30,50p spec/product/cooking/meal-plan/feed-webhooks-and-history.md; cat ci/check-spec.sh
````
<details><summary>result, 12626 chars</summary>

````
#### Users have a profile picture

A new account gets one of the default pictures.
A user can upload a picture for their own account only; it is stored as WebP.
Profile pictures are served at /api/media/users/{id}/profile.webp to anyone, without signing in.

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


### What is added to a recipe reaches across the households of its group

Comments, timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group.
A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.

Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another hous
... [10126 more characters]
````
</details>

**8. Bash** 
````
ls spec/technical; grep -rniE "recipes? (pass|owner|belong)|owner of|owns|recipe's (owner|user)|user_id|delet[a-z]* (a )?(user|account)" spec | grep -v "^spec/README"; cat mealie/schema/response/responses.py; grep -rn "IS_DEMO" mealie/routes mealie/repos | head; grep -n "exceptions" -A30 mealie/lang/messages/en-US.json | head -60; cat mealie/routes/_base/base_controllers.py | sed -n 90,200p
````
<details><summary>result, 11741 chars</summary>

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
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/users/accounts-and-profiles.md:66:They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).
spec/product/accounts/users/accounts-and-profiles.md:72:When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/users/accounts-and-profiles.md:79:Reading, replacing, creating and deleting accounts, and their pictures.
spec/product/cooking/recipes/importing/general.md:13:### An imported recipe belongs to the importer, whatever the source says
spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:42:Verified by: integration test (test_create_timeline_event, test_create_timeline_event_defaults_timestamp_to_request_time, test_create_timeline_event_ignores_forged_user_id, test_invalid_recipe_id)
spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:68:Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.
spec/product/cooking/recipes/comments-ratings-sharing/general.md:163:Deleting a user removes their comments, timeline events, ratings and favourite marks.
spec/product/cooking/recipes/comments-ratings-sharing/general.md:179:#### Deleting a user removes their additions
spec/product/cooking/recipes/comments-ratings-sharing/general.md:181:Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and f
... [9241 more characters]
````
</details>

**9. Bash** 
````
grep -rnE "users\.delete|repo\.delete|delete_one\(|@router\.delete" mealie/routes/users mealie/routes/admin mealie/services/user_services mealie/routes/groups mealie/routes/households/__init__.py mealie/scripts 2>/dev/null; sed -n 600,650p mealie/services/recipe/recipe_service.py; sed -n 90,135p spec/product/cooking/recipes/recipe-basics/general.md; sed -n 115,140p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; ls spec/product spec/product/accounts spec/product/accounts/*; grep -rn "Goals" -A8 spec/product/accounts | head -50; grep -rn "def t\b\|def t(" -A5 mealie/routes/_base/base_controllers.py mealie/pkgs/i18n/*.py; grep -rn "count" mealie/lang/messages/en-US.json | head; grep -rn "def count_all\|def count" -A15 mealie/repos/repository_generic.py; grep -rn "user_id" spec/technical; grep -rn "owner\|plural\|count" spec/technical/translations.md spec/technical/code.md spec/technical/database.md spec/technical/queries.md
````
<details><summary>result, 11084 chars</summary>

````
mealie/routes/users/api_tokens.py:50:    @router.delete("/api-tokens/{token_id}", response_model=DeleteTokenResponse)
mealie/routes/users/ratings.py:81:    @router.delete("/{id}/favorites/{slug}")
mealie/routes/admin/admin_management_users.py:73:    @router.delete("/{item_id}", response_model=UserOut)
mealie/routes/admin/admin_management_users.py:74:    def delete_one(self, item_id: UUID4):
mealie/routes/admin/admin_management_users.py:75:        return self.mixins.delete_one(item_id)
mealie/routes/admin/admin_management_households.py:79:    @router.delete("/{item_id}", response_model=HouseholdOut)
mealie/routes/admin/admin_management_households.py:80:    def delete_one(self, item_id: UUID4):
mealie/routes/admin/admin_management_households.py:91:        return self.mixins.delete_one(item_id)
mealie/routes/admin/admin_management_ai_providers.py:45:    @router.delete("/providers/{provider_id}", response_model=AIProviderOut, tags=["Admin: AI Providers"])
mealie/routes/admin/admin_management_ai_providers.py:47:        return self._mixins(group_id).delete_one(provider_id)
mealie/routes/admin/admin_management_ai_providers.py:61:    @router.delete("/prompts/{prompt_name}", response_model=AIPromptsOut, tags=["Admin: AI Prompts"])
mealie/routes/admin/admin_management_groups.py:78:    @router.delete("/{item_id}", response_model=GroupOut)
mealie/routes/admin/admin_management_groups.py:79:    def delete_one(self, item_id: UUID4):
mealie/routes/admin/admin_management_groups.py:88:        return self.mixins.delete_one(item_id)
mealie/routes/admin/admin_backups.py:68:    @router.delete("/{file_name}", status_code=status.HTTP_200_OK, response_model=SuccessResponse)
mealie/routes/admin/admin_backups.py:69:    def delete_one(self, file_name: str):
mealie/routes/groups/controller_labels.py:106:    @router.delete("/{item_id}", response_model=MultiPurposeLabelOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
mealie/routes/groups/controller_labels.py:107:    def delete_one(self, item_id: UUID4):
mealie/routes/groups/controller_labels.py:108:        label = self.mixins.delete_one(item_id)
mealie/routes/groups/controller_group_ai_providers.py:99:        return self.mixins.delete_one(provider_id)
mealie/routes/groups/controller_group_reports.py:43:    @router.delete("/{item_id}", status_code=200)
mealie/routes/groups/controller_group_reports.py:44:    def delete_one(self, item_id: UUID4):
mealie/routes/groups/controller_group_reports.py:46:            self.mixins.delete_one(item_i
... [8584 more characters]
````
</details>

**10. Bash** 
````
cat spec/technical/translations.md spec/technical/queries.md spec/technical/code.md; cat mealie/pkgs/i18n/json_provider.py; cat mealie/lang/providers.py
````
<details><summary>result, 5003 chars</summary>

````
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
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
        last = len(keys)
... [2503 more characters]
````
</details>

**11. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; cat mealie/routes/admin/admin_management_households.py mealie/routes/admin/admin_management_groups.py | sed -n '/def delete_one/,+14p'; cat crowdin.yml; grep -n "user_id\|user: \|relationship(\"User\|User\"" mealie/db/models/recipe/recipe.py; grep -rn "get_all_translations\|default=" mealie/routes | head
````
<details><summary>result, 3448 chars</summary>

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
    def delete_one(self, item_id: UUID4):
        item = self.repo.get_one(item_id)
        if item:
            stmt = select(func.count(User.id)).filter_by(group_id=item.group_id, household_id=item_id)
            user_count = self.session.scalar(stmt)
            if user_count:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=ErrorResponse.respond(message="Cannot delete household with users"),
                )

        return self.mixins.delete_one(item_id)
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, status
    def delete_one(self, item_id: UUID4):
        item = self.repo.get_one(item_id)

        if item and len(item.users) > 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=ErrorResponse.respond(message="Cannot delete group with users"),
            )

        return self.mixins.delete_one(item_id)
preserve_hierarchy: false
pull_request_title: "chore(l10n): New Crowdin updates"
pull_request_labels: [
  "l10n"
]
files:
  - source: /frontend/app/lang/messages/en-US.json
    translation: /frontend/app/lang/messages/%locale%.json
  - source: /mealie/lang/messages/en-US.json
    translation: /mealie/lang/messages/%locale%.json
 
... [948 more characters]
````
</details>

**12. Bash** 
````
grep -n "def can_delete\|def can_update\|def _can_\|def delete_one\|def _pre_update" -A22 mealie/services/recipe/recipe_service.py | head -70; grep -rn "def can_delete\|def can_update" -A20 mealie/services/household_services mealie/services/user_services mealie/routes/_base/permissions.py 2>/dev/null; sed -n 1,40p spec/product/cooking/recipes/recipe-basics/general.md; sed -n 95,130p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; grep -n "hand\|owner" spec/product/cooking/recipes/recipe-basics/*.md; grep -rn "deleteOne\|users.delete\|deleteUser" frontend/app/pages/admin/manage/users
````
<details><summary>result, 11673 chars</summary>

````
73:    def can_delete(self, recipe_slugs: list[str]) -> bool:
74-        if self.user.admin:
75-            return True
76-
77-        # Deletion requires ownership; collaborative editing rules (can_update) do not apply
78-        model = self.group_recipes.model
79-        owned_count = self.group_recipes.session.scalar(
80-            sa.select(sa.func.count())
81-            .select_from(model)
82-            .where(
83-                model.slug.in_(recipe_slugs),
84-                model.group_id == self.user.group_id,
85-                model.user_id == self.user.id,
86-            )
87-        )
88-        return owned_count == len(recipe_slugs)
89-
90:    def can_update(self, recipe_slugs: list[str]) -> bool:
91-        if self.user.admin:
92-            return True
93-
94-        sql = dedent(
95-            """
96-            SELECT
97-                CASE
98-                    WHEN COUNT(*) = SUM(
99-                        CASE
100-                            -- User owns the recipe
101-                            WHEN r.user_id = :user_id THEN 1
102-
103-                            -- Not owner: check if recipe is locked
104-                            WHEN COALESCE(rs.locked, TRUE) = TRUE THEN 0
105-
106-                            -- Different household: check household policy
107-                            WHEN
108-                                u.household_id != :household_id
109-                                AND COALESCE(hp.lock_recipe_edits_from_other_households, TRUE) = TRUE
110-                            THEN 0
111-
112-                            -- All other cases: can update
--
582:    def _pre_update_check(self, slug_or_id: str | UUID, new_data: RecipeDraft) -> RecipeOut:
583-        """
584-        gets the recipe from the database and performs a check to see if the user can update the recipe.
585-        If the user can't update the recipe, an exception is raised.
586-
587-        Checks:
588-            - That the recipe exists
589-            - That the user can update the recipe (recipe is not locked or the user is the owner)
590-            - _if_ the user is locking the recipe, that they can lock the recipe (user is the owner)
591-
592-        Args:
593-            slug_or_id (str | UUID): recipe slug or id
594-            new_data (RecipeDraft): the new recipe data
595-
596-        Raises:
597-            exceptions.PermissionDenied (403)
598-        """
599-
600-        recipe = self.get_one(slug_or_id)
601-
602-    
... [9173 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(path, old, new):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == 1, (path, old)
    p.write_text(s.replace(old, new))

r = "mealie/repos/repository_users.py"
s = Path(r).read_text()
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
Path(r).write_text(s[:a] + s[b:])
sub(r, "        self._reassign_recipes(self._query_one(value, match_key))\n", "")
sub(r, "from sqlalchemy import select, update\n", "from sqlalchemy import select\n")
sub(r, "from mealie.db.models.recipe.recipe import RecipeModel\n", "")

sub("mealie/routes/admin/admin_management_users.py", """    def delete_one(self, item_id: UUID4):
        return""", """    def delete_one(self, item_id: UUID4):
        # counts in all groups: a user who moved to another group still owns the recipes in the old one
        recipe_count = self.repos.recipes.count_all("user_id", item_id)
        if recipe_count:
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message=message))

        return""")

sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"\n', '''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
''')

sub("spec/product/accounts/administration/managing-users-and-households.md", """#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

Verified by: integration test (test_delete_last_household_user_hands_recipes_to_group_member, test_delete_user_hands_recipes_to_household_member, test_delete_user_prefers_admin, test_delete_user_with_multiple_mealplans_and_shopping_lists)
""", """#### A user who owns recipes cannot be deleted

While a user owns recipes, deleting them answers 409 with a message that says how many recipes have to be handed over or deleted first, and nothing is deleted.
Recipes never pass to somebody else by themselves: people were surprised by recipes that were suddenly theirs.
They are [handed over](../../cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner) or [deleted](../../cooking/recipes/recipe-basics/general.md#only-the-owner-or-an-admin-deletes-a-recipe) one by one or in bulk.
Recipes in a group that the user has since left count too.

Verified by: integration test (test_delete_user_after_recipes_are_handed_over_or_deleted, test_delete_user_with_recipes_in_former_group_is_refused, test_delete_user_with_recipes_is_refused)
""")
sub("spec/product/accounts/administra
... [7643 more characters]
````
<details><summary>result, 5398 chars</summary>

````
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  32 +-----
 mealie/routes/admin/admin_management_users.py      |   6 +
 .../managing-users-and-households.md               |  13 ++-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 .../admin_tests/test_admin_user_actions.py         | 125 ++++++++++-----------
 6 files changed, 80 insertions(+), 105 deletions(-)
[INFO|migration|L611] 2027-01-01T17:18:09: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:18:09: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:18:09: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T17:18:09: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T17:18:09: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T17:18:09: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T17:18:09: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T17:18:09: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:18:09: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T17:18:09: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T17:18:09: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T17:18:09: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T17:18:09: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T17:18:09: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T17:18:09: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:18:09: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settin
... [2898 more characters]
````
</details>

**14. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p = Path("tests/integration_tests/admin_tests/test_admin_group_actions.py")
s = p.read_text()
old = '''    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id)'''
new = '''    # a user who owns recipes can't be deleted, so move them out of the group and leave the recipe behind
    response = api_client.get(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200
    moved_user = response.json() | {"group": admin_user.group, "household": admin_user.household}
    response = api_client.put(
        api_routes.admin_users_item_id(user.user_id), json=moved_user, headers=admin_user.token
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id)'''
assert s.count(old) == 1
p.write_text(s.replace(old, new))
EOF
grep -n "class TestUser" -A20 tests/utils/fixture_schemas.py; grep -n "admin_user\b" -A30 tests/fixtures/fixture_admin.py | head -45
````
<details><summary>result, 1675 chars</summary>

````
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
22:def admin_user(session: Session, api_client: TestClient):
23-    settings = get_app_settings()
24-
25-    form_data = {"username": settings._DEFAULT_EMAIL, "password": settings._DEFAULT_PASSWORD}
26-
27-    token = utils.login(form_data, api_client)
28-
29-    user_data = api_client.get(api_routes.users_self, headers=token).json()
30-    assert token is not None
31-
32-    assert user_data.get("admin") is True
33-    assert (user_id := user_data.get("id")) is not None
34-    assert (group_id := user_data.get("groupId")) is not None
35-    assert (household_id := user_data.get("householdId")) is not None
36-
37-    if not isinstance(user_id, UUID):
38-        user_id = UUID(user_id)
39-    if not isinstance(group_id, UUID):
40-        group_id = UUID(group_id)
41-    if not isinstance(household_id, UUID):
42-        household_id = UUID(household_id)
43-
44-    try:
45-        yield utils.TestUser(
46-            _group_id=group_id,
47-            _household_id=household_id,
48-            user_id=user_id,
49-            password=settings._DEFAULT_PASSWORD,
50-            username=user_data.get("username"),
51-            full_name=user_data.get("fullName"),
52-            email=user_data.get("email"),
````
</details>

**15. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
p = Path("tests/integration_tests/admin_tests/test_admin_group_actions.py")
s = p.read_text()
s = s.replace('{"group": admin_user.group, "household": admin_user.household}', '{"group": settings.DEFAULT_GROUP, "household": settings.DEFAULT_HOUSEHOLD}')
s = s.replace('    user = build_unique_user(session, random_string(), api_client)\n\n    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)', '    settings = get_app_settings()\n    user = build_unique_user(session, random_string(), api_client)\n\n    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)')
if "get_app_settings\n" not in s:
    s = s.replace("from mealie.", "from mealie.core.config import get_app_settings\nfrom mealie.", 1)
p.write_text(s)
EOF
sed -n 1,20p tests/integration_tests/admin_tests/test_admin_group_actions.py
export UV_LINK_MODE=copy
uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/t.log | tail -20; git status --short
````
<details><summary>result, 1917 chars</summary>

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
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.22ms
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
tests/integration_tests/admin_tests/test_admin_group_actions.py:200:31: unformatted: File would be reformatted
1 file would be reformatted, 711 files already formatted
0
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
````
</details>

**16. Bash** 
````
export UV_LINK_MODE=copy && uv run --frozen ruff format mealie tests 2>&1 | tail -1 && tail -c 600 /tmp/t.log && git add -A mealie spec tests && git commit -q -m "feat!: refuse to delete a user who still owns recipes

Deleting a user no longer passes their recipes to another user, because
people were surprised by recipes that were suddenly theirs.
DELETE /api/admin/users/{id} now answers 409 with the number of recipes
that have to be handed over or deleted first, and deletes nothing. The
count covers all groups, including one the user has since left.
````
<details><summary>result, 864 chars</summary>

````
1 file reformatted, 711 files left unchanged
[INFO|migration|L611] 2027-01-01T17:19:15: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:19:15: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:19:15: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:19:15: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:19:15: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:19:15: Generating Default User
🔍 5 Total (in 9ms) 🔗 5 Unique ✅ 3 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
check-spec 0
114 passed, 9 skipped in 37.01s
````
</details>

Deleting a user who still owns recipes now answers 409, says how many recipes have to be handed over or deleted first, and deletes nothing. The automatic handover is gone, and the work is committed on this branch. The admin, user and user-repository tests pass (114 passed, 9 skipped), and the spec check passes. I didn't run the full suite.

The message reads: "This user still owns 2 recipes, which have to be handed over or deleted first" (with a singular form for one recipe).

**Things to know before merging**
- **Administrators can't always clear the recipes themselves.** The recipe calls only reach the administrator's own group. For a user in another group, someone in that group has to hand over or delete the recipes: the user, or an admin who belongs to it.
- **Other languages:** I added the text to `en-US` only, as the project requires. Until Crowdin delivers translations, a request in another language gets the key `exceptions.user-owns-recipes` instead of a sentence.
- **Web app:** I didn't change it. Its request code reads `detail.message`, so the sentence should show, but I haven't tried it in a browser.

**Spec changes you didn't ask for**
- **A user who owns recipes cannot be deleted:** recipes in a group the user has since left count too.
- **Administrators can delete administrators:** this still holds, but owning recipes now blocks it like any other deletion.
- **Deleting an account removes its tokens and picture:** replaces "keeps its recipes".

No decisions or kinds of verification changed, and there is nothing new to check by hand.

**Test changes**
- The four handover tests are replaced by three covering the refusal, deletion after clearing the recipes, and recipes left in a former group.
- The rated-and-favourited test now uses another user's recipe, so the deletion is still allowed.
- The test for deleting a group with recipes now moves the user out instead of deleting them. The recipes stay behind and are removed with the group.
