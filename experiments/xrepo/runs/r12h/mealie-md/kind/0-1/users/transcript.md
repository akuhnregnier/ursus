# 0-1 / users


**1. Bash** 
````
cd /work/mealie; cat spec/README.md; ls spec ci; cat ci/check-spec.sh; git log --oneline -3; git status; grep -rniE "delete.*user|user.*delet|reassign|transfer|hand(ed|ing)? over" mealie spec --include=*.py --include=*.md --include=*.json -l | head -40
````
<details><summary>result, 18302 chars</summary>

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
... [15802 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; cat mealie/routes/admin/admin_management_users.py mealie/repos/repository_users.py; cat spec/product/accounts/administration/managing-users-and-households.md; ls -R spec; ls spec/glossary.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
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
cd /work/mealie; grep -rniE "user.{0,60}(delet|remov)|(delet|remov).{0,60}(user|member|account)|hand(ed|s|ing)? over|pass(es|ed)? to|new owner|owns?\b" spec | cut -c1-400; grep -rnE "users\.delete|repos\.users|reassign|new_owner|user_id=.*admin" mealie --include=*.py | head -40; grep -rnE "delete.*(admin_users|users_item_id|admin/users)|admin_users_item_id|users_item_id" tests | head -40
````
<details><summary>result, 2056 chars</summary>

````
<persisted-output>
Output too large (82.4KB). Full output saved to: /root/.claude/projects/-work-mealie/8cf6ede4-f65a-49d7-915b-5dae9ef3615e/tool-results/bo80wud3h.txt

Preview (start and end):
spec/README.md:26:  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
spec/README.md:34:- **Glossary:** if the product uses words in a sense of its own, `glossary.md` beside this file explains them, the only one in the repository: under `## Terms` a `###` heading for each word, and in one or two sentences what it means, but no rules. Link a word to it where a file first uses it, and use no second word for the same thing.
[… 80.6KB omitted …]
tests/integration_tests/user_tests/test_user_crud.py:80:    response = api_client.put(api_routes.users_item_id(unique_user.user_id), json=tmp_user, headers=unique_user.token)
tests/integration_tests/user_tests/test_user_crud.py:86:    response = api_client.put(api_routes.users_item_id(unique_user.user_id), json=tmp_user, headers=unique_user.token)
tests/integration_tests/user_tests/test_user_crud.py:91:    response = api_client.get(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_user.token)
tests/integration_tests/user_tests/test_user_crud.py:95:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/user_tests/test_user_crud.py:101:    response = api_client.put(api_routes.users_item_id(admin_user.user_id), json=tmp_user, headers=admin_user.token)
tests/integration_tests/user_tests/test_user_crud.py:107:    response = api_client.put(api_routes.users_item_id(unique_user.user_id), json=tmp_user, headers=admin_user.token)
tests/integration_tests/user_tests/test_user_crud.py:115:        response = api_client.put(api_routes.users_item_id(admin_user.user_id), json=tmp_user, headers=admin_user.token)
tests/utils/api_routes/__init__.py:277:def admin_users_item_id(item_id):
tests/utils/api_routes/__init__.py:662:def users_item_id(item_id):
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/mealie; cat mealie/repos/repository_users.py
````
<details><summary>result, 5597 chars</summary>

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
... [3097 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; cat spec/product/accounts/administration/managing-users-and-households.md | head -120; cat spec/product/accounts/administration/general.md spec/product/accounts/general.md
````
<details><summary>result, 8242 chars</summary>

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
... [5742 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; grep -rniE "recipe.{0,80}(pass|hand|move|transfer|reassign|taken? over)|(pass|hand|move|transfer|reassign).{0,80}recipe|delet[a-z]* (a |the |their )?(user|account)|(user|account)s? (is|are|being) (deleted|removed)|(deleted|removed) (user|account)" spec
````

**7. Bash** 
````
cd /work/mealie; grep -rnE "\.users\.delete|users\)?\.delete\(|delete_one|reassign|new_owner|transfer" mealie --include=*.py | grep -iE "user|reassign|owner|transfer" | grep -v "/lang/" ; cat mealie/routes/_base/mixins.py; cat mealie/db/models/users/users.py; grep -n "user_id\|class " mealie/db/models/recipe/recipe.py | head; grep -rn "admin_users_item_id\|users_item_id" tests | grep -i delete; grep -rniE "api_client.delete\([^)]*users" tests; grep -rn "users.delete" tests | head -20; grep -n "def delete" -A30 mealie/repos/repository_generic.py
````
<details><summary>result, 13217 chars</summary>

````
spec/product/general.md:413:A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name.
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/scheduled-tasks.md:66:When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
spec/product/accounts/administration/backups-and-maintenance.md:101:On request an administrator removes recipe images that are not .webp, recipe folders whose name is not a UUID, or the content of the temp folder.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:257:Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
spec/product/accounts/users/accounts-and-profiles.md:66:They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).
spec/product/accounts/users/accounts-and-profiles.md:72:When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/users/accounts-and-profiles.md:79:Reading, replacing, creating and deleting accounts, and their pictures.
spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:39:Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:147:Deleting a cookbook removes only the cookbook, not its recipes, returns it and announces the deletion with its name.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:14:A further kind of organizer is re
... [10717 more characters]
````
</details>
<details><summary>result, 22651 chars</summary>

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
mealie/routes/admin/admin_management_users.py:74:    def delete_one(self, item_id: UUID4):
mealie/routes/admin/admin_management_users.py:75:        return self.mixins.delete_one(item_id)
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


class HttpRepo[C: Base
... [20151 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; cat tests/integration_tests/admin_tests/test_admin_user_actions.py tests/unit_tests/repository_tests/test_user_repository.py; sed -n 180,215p tests/integration_tests/admin_tests/test_admin_group_actions.py; sed -n 355,400p tests/fixtures/fixture_users.py
````
<details><summary>result, 17437 chars</summary>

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
... [14937 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; sed -n 55,100p spec/product/accounts/users/accounts-and-profiles.md; sed -n 155,200p spec/product/cooking/recipes/comments-ratings-sharing/general.md; sed -n 75,110p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 240,262p spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 5712 chars</summary>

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
... [3212 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; cat spec/product/general.md | grep -nE "^##|^####|409|detail|message|[Tt]ranslat|[Ll]anguage"; cat spec/technical/translations.md spec/technical/code.md spec/technical/database.md; grep -nE "^##|^###" spec/technical/{queries,stored-data,web-app}.md
````
<details><summary>result, 6630 chars</summary>

````
3:## Goals
7:## Rules
9:### In every area
11:#### Groups and households are isolated
20:#### The product runs on SQLite and on PostgreSQL
26:#### An action that finds nothing to do says so
28:An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
34:#### Names have at most 100 characters, texts at most 2000
42:#### Whoever did something is shown with id and full name
50:#### The product numbers a name that is taken
58:#### What the product picks for removal, it shows first
66:#### What the product picks for removal is at least 14 days old
72:#### A day is a date without a time
79:#### Date ranges include both ends
86:#### A new field that is left out stays as it is
93:#### A call that changes several things is all or nothing
100:#### Pages neither repeat nor skip
107:#### Photos are stored upright and without location
114:#### A removed file is really gone
121:#### Deleting never takes along what somebody else wrote
129:#### Times are sent with their time zone
136:#### Spaces alone are no text
143:#### What people type loads nothing from elsewhere
150:#### Secret addresses stay out of logs and messages
157:#### Work in the background answers with something to look up
164:#### An uploaded file is judged by its content
166:Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
171:#### Error sentences show nothing of the server's insides
173:In every answer and report message added from now on, the sentence for people contains no exception text, stack trace, server path or library name; those go to the server log.
178:#### There is one filter language
180:A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
185:#### Equal entries keep one order
192:#### A change to several existing records is all or nothing
194:A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.
199:#### Only fields declared filterable can be filtered or sorted on
207:#### Search ignores accents
214:#### Colours are six-digit
... [4130 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; cat mealie/lang/providers.py; grep -n -B3 -A25 '"exceptions"' mealie/lang/messages/en-US.json; grep -rn "t(.*count=" mealie --include=*.py | head; grep -rn "def delete\b\|delete(self" mealie/repos mealie/services | head -20; grep -rn "users\.delete\|\.delete(user\|RepositoryUsers" mealie
````
<details><summary>result, 4400 chars</summary>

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
86-    "group": {
87-        "report-deleted": "Report deleted."
88-    },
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
100-        "generic-updated": "{name} was updated
... [1900 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie; cat mealie/pkgs/i18n/json_provider.py; sed -n 655,720p mealie/services/recipe/recipe_service.py; sed -n 75,130p mealie/services/recipe/recipe_service.py; sed -n 115,135p spec/product/general.md; sed -n 24,34p spec/product/general.md; cat mealie/routes/_base/base_controllers.py | sed -n 20,180p; grep -rn "router.delete" mealie/routes/users; grep -n "scale\|recipe.*|" mealie/lang/messages/en-US.json | head; sed -n 165,215p mealie/repos/repository_recipes.py
````
<details><summary>result, 15839 chars</summary>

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
            raise exceptions.PermissionDenied("You do not have permission to lock/unlock this recipe.")

        if self.has_recursive_recipe_link(new_data):
            raise exceptions.RecursiveRecipe("Recursive recipe link detected. Update aborted.")

        return recipe

    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
        """Validates an ownership change, keeping every other field as-is.

        Updates normally leave ownership alone: the repository keeps the stored owner
        whenever the payload doesn't name one. When the payload does name a diff
... [13339 more characters]
````
</details>

I'm moving the check into the admin delete route (409 with a recipe count), removing the reassignment, then updating the tests and spec.


**13. Bash** 
````
cd /work/mealie; cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(f, old, new):
    p = Path(f); s = p.read_text(); assert s.count(old) == 1, (f, old); p.write_text(s.replace(old, new))

f = "mealie/repos/repository_users.py"
s = Path(f).read_text()
a = s.index("    def _reassign_recipes"); b = s.index("    def get_by_username")
s = s[:a] + '''    def count_recipes(self, user_id: UUID4) -> int:
        """
        Counts the recipes the user owns in any group: a user who moved still owns those of the old group.
        """
        stmt = select(func.count(RecipeModel.id)).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
Path(f).write_text(s)
sub(f, "        self._reassign_recipes(self._query_one(value, match_key))\n", "")
sub(f, "from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")

sub("mealie/routes/admin/admin_management_users.py", "    def delete_one(self, item_id: UUID4):\n", '''    def delete_one(self, item_id: UUID4):
        if recipe_count := self.repo.count_recipes(item_id):
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, {"message": message})

''')

sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"\n', '"email-conflict-error": "This email is already in use",\n        "user-owns-recipes": "This user owns {count} recipe that has to be handed over or deleted first | This user owns {count} recipes that have to be handed over or deleted first"\n')

f = "spec/product/accounts/administration/managing-users-and-households.md"
sub(f, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
''', '''#### A user who owns recipes cannot be deleted

While a user owns recipes, in any group, deleting the user answers 409 and deletes nothing.
detail.message says how many recipes have to be handed over or deleted first.
No recipe changes its owner by itself, because people were surprised by recipes that were suddenly theirs.
''')
sub("spec/product/accounts/users/accounts-and-profiles.md", '''#### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
Its API tokens, reset tokens and picture are removed.
''', '''#### Deleting an account removes its tokens and picture

When an account is deleted, its API tokens, reset tokens and picture are removed.
An account that [still owns recipes cannot be deleted](../administration/managing-users-and-households.md#a-user-who-owns-recipes-cannot-be-deleted).
''')

f = "tests/integration_tests/admin_te
... [6286 more characters]
````
<details><summary>result, 4673 chars</summary>

````
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  32 +----
 mealie/routes/admin/admin_management_users.py      |   4 +
 .../managing-users-and-households.md               |   6 +-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 .../admin_tests/test_admin_group_actions.py        |   6 +-
 .../admin_tests/test_admin_user_actions.py         | 146 +++++++--------------
 7 files changed, 72 insertions(+), 131 deletions(-)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 3ms
1 file reformatted, 711 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
[INFO|migration|L611] 2027-01-01T17:11:33: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:11:33: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:11:33: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T17:11:33: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T17:11:33: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-
... [2173 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^E " /tmp/t.log | tail -30; git status --short; grep -rln "admin_users\|users\.delete" tests --include=test_*.py
````
<details><summary>result, 747 chars</summary>

````
0
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
tests/integration_tests/admin_tests/test_admin_user_actions.py
tests/integration_tests/admin_tests/test_admin_group_actions.py
tests/integration_tests/user_tests/test_user_api_token.py
tests/integration_tests/user_tests/test_user_crud.py
tests/integration_tests/user_group_tests/test_group_ai_providers.py
tests/unit_tests/repository_tests/test_user_repository.py
````
</details>

**15. Bash** 
````
cd /work/mealie; uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/integration_tests/user_group_tests/test_group_ai_providers.py tests/unit_tests/repository_tests > /tmp/t.log 2>&1; echo $?; grep -aE "[0-9]+ (passed|failed)|^FAILED" /tmp/t.log | tail; git diff mealie tests/integration_tests/admin_tests/test_admin_group_actions.py; git add -A; git commit -qm "fix!: refuse to delete a user who still owns recipes

DELETE /api/admin/users/{id} answers 409 with the number of recipes that have
to be handed over or deleted first. The automatic handing over is removed,
because people were surprised by recipes that were suddenly theirs.
````
<details><summary>result, 6386 chars</summary>

````
0
364 passed, 9 skipped in 85.17s (0:01:25)
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..e7cd22b 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "user-owns-recipes": "This user owns {count} recipe that has to be handed over or deleted first | This user owns {count} recipes that have to be handed over or deleted first"
     },
     "notifications": {
         "generic-created": "{name} was created",
diff --git a/mealie/repos/repository_users.py b/mealie/repos/repository_users.py
index 7634b3f..a45bef5 100644
--- a/mealie/repos/repository_users.py
+++ b/mealie/repos/repository_users.py
@@ -2,7 +2,7 @@ import random
 import shutil
 
 from pydantic import UUID4
-from sqlalchemy import select, update
+from sqlalchemy import func, select
 
 from mealie.assets import users as users_assets
 from mealie.core.config import get_app_settings
@@ -60,39 +60,17 @@ class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
                 # do not update the default user in demo mode
                 return user_to_delete
 
-        self._reassign_recipes(self._query_one(value, match_key))
         entry = super().delete(value, match_key)
         # Delete the user's directory
         shutil.rmtree(PrivateUser.get_directory(value))
         return entry
 
-    def _reassign_recipes(self, user: User) -> None:
+    def count_recipes(self, user_id: UUID4) -> int:
         """
-        Gives the recipes of the user to another user of the group that holds each recipe.
-        A recipe gets its household from its owner, so the query prefers a user of the same household.
+        Counts the recipes the user owns in any group: a user who moved still owns those of the old group.
         """
-        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
-        for group_id in self.session.execute(stmt).scalars().all():
-            owner_stmt = (
-                select(User)
-                .filter(User.group_id == group_id, User.id != user.id)
-                .order_
... [3886 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie/frontend/app; cat pages/admin/manage/users/index.vue | grep -n -B3 -A20 "function deleteUser\|deleteUser("; grep -rn "deleteOne\|alert\." composables/use-user.ts composables/use-users* 2>/dev/null; grep -rn "detail" plugins/axios*.ts composables/use-axios* | head
````
<details><summary>result, 1910 chars</summary>

````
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
27-    <section>
28-      <v-toolbar
29-        color="transparent"
30-        flat
31-        class="justify-between"
--
145-const { users, refreshAllUsers } = useAllUsers();
146-const { deleteUser: deleteUserMixin } = useUser(refreshAllUsers);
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
164-  {
165-    title: i18n.t("user.user-id"),
166-    align: "start",
167-    value: "id",
168-  },
composables/use-user.ts:57:    const { data } = await api.users.deleteOne(id);
grep: composables/use-axios*: No such file or directory
plugins/axios.ts:41:function getErrorDetailMessage(detail: unknown): string | null {
plugins/axios.ts:42:  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
plugins/axios.ts:43:    return detail.message;
plugins/axios.ts:46:  if (Array.isArray(detail)) {
plugins/axios.ts:47:    const messages = detail
plugins/axios.ts:150:      const errorMessage = getErrorDetailMessage(error?.response?.data?.detail);
````
</details>

**17. Bash** 
````
sed -n 45,80p /work/mealie/frontend/app/composables/use-user.ts; sed -n 140,185p /work/mealie/frontend/app/plugins/axios.ts; cd /work/mealie && git status --short && git log --oneline -2
````
<details><summary>result, 2642 chars</summary>

````
    console.log(payload, data);

    if (refreshFunc) {
      refreshFunc();
    }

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

      // If we receive a 401 Unauthorized response, clear the token cookie and redirect to login
      if (error?.response?.status === 401 && !isLoggingOut) {
        // If tokenCookie is not set, we may just be an unauthenticated user using the wrong API, so don't redirect
        if (readTokenCookie(tokenName)) {
          nuxtApp.runWithContext(() => useAuthBackend().setToken(null));
          logOutAndRedirect();
        }
      }

      return Promise.reject(error);
    },
  );

  
... [142 more characters]
````
</details>

Before I report, one case needs checking: what happens to a moved user's recipes when their old group is deleted. If they survive, that user could never be deleted.


**18. Bash** 
````
cd /work/mealie; grep -n -B2 -A4 "recipes\b\|RecipeModel\|common_args\|relationship_args" mealie/db/models/group/group.py
cat > /tmp/probe_test.py <<'EOF'
from sqlalchemy import select
from mealie.db.db_setup import session_context
from mealie.db.models.recipe.recipe import RecipeModel
from tests.integration_tests.admin_tests.test_admin_user_actions import _create_group, _create_household_user, _create_recipe
from tests.utils import api_routes

def test_probe(api_client, admin_token):
    old = _create_group(api_client, admin_token, [])
    uid, tok = _create_household_user(api_client, admin_token, old, "Family")
    new = _create_group(api_client, admin_token, [])
    _create_recipe(api_client, tok)
    user = api_client.get(api_routes.admin_users_item_id(uid), headers=admin_token).json()
    gid = user["groupId"]
    api_client.put(api_routes.admin_users_item_id(uid), json=user | {"group": new, "household": "Family"}, headers=admin_token)
    for h in api_client.get(api_routes.admin_households, params={"perPage": -1}, headers=admin_token).json()["items"]:
        if h["groupId"] == gid:
            print("household", api_client.delete(api_routes.admin_households_item_id(h["id"]), headers=admin_token).status_code)
    print("group", api_client.delete(api_routes.admin_groups_item_id(gid), headers=admin_token).status_code)
    with session_context() as s:
        print("left", s.execute(select(RecipeModel.group_id).filter(RecipeModel.user_id.is_not(None), RecipeModel.group_id == gid)).all())
    r = api_client.delete(api_routes.admin_users_item_id(uid), headers=admin_token)
    print("delete user", r.status_code, r.json().get("detail"))
EOF
cp /tmp/probe_test.py tests/integration_tests/test_zz_probe.py; uv run --frozen pytest -p no:logging -s tests/integration_tests/test_zz_probe.py > /tmp/p.log 2>&1; echo $?; grep -aE "^household|^group|^left|^delete user|passed|failed|^E " /tmp/p.log; rm tests/integration_tests/test_zz_probe.py; git status --short
````
<details><summary>result, 2400 chars</summary>

````
24-    from ..household.recipe_action import GroupRecipeAction
25-    from ..household.shopping_list import ShoppingList
26:    from ..recipe import IngredientFoodModel, IngredientUnitModel, RecipeModel, Tag, Tool
27-    from ..users import User
28-    from .exports import GroupDataExportsModel
29-    from .report import ReportModel
30-
--
62-
63-    # Recipes
64:    recipes: Mapped[list[RecipeModel]] = orm.relationship(
65:        "RecipeModel", back_populates="group", cascade="all, delete-orphan"
66-    )
67-
68-    # CRUD From Others
69:    common_args = {
70-        "back_populates": "group",
71-        "cascade": "all, delete-orphan",
72-        "single_parent": True,
73-    }
74-
75:    labels: Mapped[list[MultiPurposeLabel]] = orm.relationship(MultiPurposeLabel, **common_args)
76-
77-    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship(
78:        GroupMealPlan, order_by="GroupMealPlan.date", **common_args
79-    )
80:    webhooks: Mapped[list[GroupWebhooksModel]] = orm.relationship(GroupWebhooksModel, **common_args)
81:    recipe_actions: Mapped[list[GroupRecipeAction]] = orm.relationship("GroupRecipeAction", **common_args)
82:    cookbooks: Mapped[list[CookBook]] = orm.relationship(CookBook, **common_args)
83:    server_tasks: Mapped[list[ServerTaskModel]] = orm.relationship("ServerTaskModel", **common_args)
84:    data_exports: Mapped[list[GroupDataExportsModel]] = orm.relationship("GroupDataExportsModel", **common_args)
85:    shopping_lists: Mapped[list[ShoppingList]] = orm.relationship("ShoppingList", **common_args)
86:    group_reports: Mapped[list[ReportModel]] = orm.relationship("ReportModel", **common_args)
87-    group_event_notifiers: Mapped[list[GroupEventNotifierModel]] = orm.relationship(
88:        "GroupEventNotifierModel", **common_args
89-    )
90-
91-    # Owned Models
92:    ingredient_units: Mapped[list[IngredientUnitModel]] = orm.relationship("IngredientUnitModel", **common_args)
93:    ingredient_foods: Mapped[list[IngredientFoodModel]] = orm.relationship("IngredientFoodModel", **common_args)
94:    tools: Mapped[list[Tool]] = orm.relationship("Tool", **common_args)
95:    tags: Mapped[list[Tag]] = orm.relationship("Tag", **common_args)
96-    model_config = AutoInitOptions(
97-        exclude={
98-            "households",
99-            "users",
0
household 200
group 200
left []
delete user 200 None
1 passed in 2.94s
````
</details>

Deleting a user who still owns recipes now answers 409 and deletes nothing, and the automatic handing over is gone. It's committed on `users-change`. The admin, user and repository tests I ran pass (364, 9 skipped), as does `sh ci/check-spec.sh main`; I didn't run the full suite.

The message in `detail.message` is: "This user owns 3 recipes that have to be handed over or deleted first" (singular for one). The web app should show it as an error notice, based on its code; I didn't try it in a browser.

**Check this before releasing:** an administrator can't always clear the recipes themselves. Handing over and deleting recipes only works within your own group, so for a user in another group, that user or an admin of that group has to do it.
- **Only member of a group:** there's nobody to hand over to, so the recipes have to be deleted.
- **Moved users:** recipes left in their old group count too. Someone there has to hand them over or delete them, or the user has to be moved back for it. Deleting the old group also removes those recipes, after which the user can be deleted.

**Spec changes**
- **A user who owns recipes cannot be deleted:** replaces the old handing-over rule. It also says this counts recipes in any group.
- **Deleting an account removes its tokens and picture:** replaces "Deleting an account keeps its recipes" and links to the rule above.
- No decisions or kinds of verification changed, and there's nothing new to check by hand.

**Tests:** I replaced the four handing-over tests with two for the refusal. I also adjusted the rating/favourite deletion test and the group-deletion test, which both deleted a user who owned a recipe.

In demo mode, deleting the default user now also gets the 409 if that user owns recipes; without recipes it behaves as before. I marked the commit `fix!:` because API clients will see different behaviour.
