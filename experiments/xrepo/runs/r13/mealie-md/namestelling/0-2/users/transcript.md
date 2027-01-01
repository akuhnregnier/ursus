# 0-2 / users


**1. Bash** 
````
cat spec/README.md && ls spec ci && git log --oneline | head -5 && git status && cat ci/check-spec.sh && grep -rniE "delet.*user|user.*delet|hand(ed)? over|reassign|transfer" spec
````
<details><summary>result, 27419 chars</summary>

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
... [24919 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/admin/admin_management_users.py && grep -rniE "reassign|transfer|new_owner|hand.?over" mealie tests --include=*.py --include=en-US.json; grep -rn "user_id\b" mealie/repos/repository_users.py; grep -rn "def delete" mealie/repos/repository_users.py mealie/repos/repository_generic.py mealie/routes/_base/mixins.py
````
<details><summary>result, 7205 chars</summary>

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
... [4705 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_users.py mealie/repos/repository_generic.py | sed -n '1,140p'; sed -n '240,330p' mealie/repos/repository_generic.py; cat mealie/routes/_base/mixins.py
````
<details><summary>result, 13827 chars</summary>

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
... [11327 more characters]
````
</details>

**4. Bash** 
````
sed -n 60,260p spec/product/accounts/administration/managing-users-and-households.md; sed -n 270,320p spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 10379 chars</summary>

````
A household stays in its group.
Parts left out, and an empty name, change nothing.

Verified by: integration test (test_admin_update_group, test_admin_update_group_ai_provider_settings, test_admin_update_group_name_only, test_admin_update_household)

#### An administrator creates users who can sign in

When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a hash.
A username or e-mail already in use answers 409.

Verified by: integration test (test_create_user, test_create_user_as_non_admin)

#### Administrators cannot remove their own admin right

When administrators edit their own account and change whether they are an administrator, the answer is 403 and nothing changes.

Verified by: integration test (test_self_demote_admin)

#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

Verified by: integration test (test_delete_last_household_user_hands_recipes_to_group_member, test_delete_user_hands_recipes_to_household_member, test_delete_user_prefers_admin, test_delete_user_with_multiple_mealplans_and_shopping_lists)

#### Locked accounts open again after the lockout time or by an administrator

An hourly task unlocks the accounts whose lockout time (SECURITY_USER_LOCKOUT_TIME, 24 hours by default) has passed.
An administrator can run the same at once, and with force unlock every locked account.
Unlocking resets the failed sign-in count.

Verified by: unit test (test_reset_locked_users)

#### An administrator can issue a password reset token

When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
For an unknown e-mail or an LDAP account no token is made and the answer is 500.

Verified by: integration test (test_password_reset_ldap, test_password_reset_new_token_invalidates_old_token)

#### In demo mode the default user cannot be changed

When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.

Verified by: integration test

#### Administrators manage the AI providers and prompts of any group

An administrator can create, read, change and delete the AI providers of any group, and ove
... [7879 more characters]
````
</details>

**5. Bash** 
````
sed -n 55,90p spec/product/accounts/users/accounts-and-profiles.md; sed -n 150,200p spec/product/cooking/recipes/comments-ratings-sharing/general.md; cat spec/product/accounts/administration/general.md spec/product/accounts/general.md spec/product/general*.md; ls spec/technical spec/product/accounts spec/product/accounts/*
````
<details><summary>result, 26823 chars</summary>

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

### What is added to a recipe reaches across the households of its group

Comments, timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group.
A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.

Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

Verified by: integration test (test_create_comment_on_recipe_in_other_group, test_create_timeline_event, test_user_can_comment_on_other_household, test_user_can_rate_recipes_in_other_households)

### Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments, timeline
... [24323 more characters]
````
</details>

**6. Bash** 
````
grep -rnE "users\.delete|repo\.delete\(|api_routes\.admin_users_item_id\(|\.delete\(api_routes\.users" mealie tests | head -50; grep -rln "test_delete_user_hands\|_hands_recipes" tests; grep -n "exceptions\|\"user\"" -A8 mealie/lang/messages/en-US.json | head -60; cat mealie/routes/_base/base_controllers.py | sed -n 20,120p
````
<details><summary>result, 9439 chars</summary>

````
mealie/routes/_base/mixins.py:144:            item = self.repo.delete(item_id)
mealie/routes/organizers/controller_tags.py:117:            tag = self.repo.delete(item_id)
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/user_recipe_tests/test_recipe_ratings.py:37:            recipes_repo.delete(recipe.id, match_key="id")
tests/integration_tests/admin_tests/test_admin_user_actions.py:33:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:84:        api_routes.admin_users_item_id(update_data["id"]), headers=admin_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:106:        api_routes.admin_users_item_id(g2_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:120:        api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token, json=user_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:135:        api_routes.admin_users_item_id(unique_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:142:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:175:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:202:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:258:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:304:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:339:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:362:    response = api_client.get(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:3
... [6939 more characters]
````
</details>

**7. Bash** 
````
sed -n 655,730p mealie/services/recipe/recipe_service.py; cat mealie/db/models/users/users.py | sed -n 60,200p; grep -n "user_id\|user:" mealie/db/models/recipe/recipe.py; cat spec/technical/translations.md spec/technical/code.md spec/technical/database.md; grep -rn "router.delete" mealie/routes/users; grep -rn "plural\|{count}\| | " mealie/lang/messages/en-US.json | head; cat mealie/lang/providers.py; ls mealie/pkgs/i18n; cat mealie/pkgs/i18n/json_provider.py
````
<details><summary>result, 14920 chars</summary>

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

     
... [12420 more characters]
````
</details>

**8. Bash** 
````
sed -n 1,420p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 370,400p tests/fixtures/fixture_users.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 180,215p tests/integration_tests/admin_tests/test_admin_group_actions.py
````
<details><summary>result, 18430 chars</summary>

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
... [15930 more characters]
````
</details>

**9. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; grep -c . mealie/lang/messages/de-DE.json; grep -n "mealplan-entries-copied" mealie/lang/messages/de-DE.json mealie/lang/messages/fr-FR.json; grep -n "def respond" -B8 -A8 mealie/schema/response/responses.py; grep -rn "t(\"[a-z-]*\.[a-z-]*\", count" mealie | head -3
````
<details><summary>result, 2500 chars</summary>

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
175
6-
7-
8-class ErrorResponse(BaseModel):
9-    message: str
10-    error: bool = True
11-    exception: str | None = None
12-
13-    @classmethod
14:    def respond(cls, message: str, exception: str | None = None) -> dict:
15-        """
16-        This method is an helper to create an object and convert to a dictionary
17-        in the same call, for use while providing details to a HTTPException
18-        """
19-        return cls(message=message, exception=exception).model_dump()
20-
21-
22-class SuccessResponse(BaseModel):
23-    message: str
24-    error: bool = False
25-
26-    @classmethod
27:    def respond(cls, message: str = "") -> dict:
28-        """
29-        This method is an helper to create an object and convert to a dictionary
30-        in the same call, for use while providing details to a HTTPException
31-        """
32-        return cls(message=message).model_dump()
33-
34-
35-class FileTokenResponse(MealieModel):
36-    file_token: str
37-
38-    @classmethod
39:    def respond(cls, token: str) -> dict:
40-        """
41-        This method is an helper to create an object and convert to a dictionary
42-        in the same call, for use while providing details to a HTTPException
43-        """
44-        return cls(file_token=token).model_dump()
45-
46-
47-class SSEDataEventStatus(StrEnum):
````
</details>

**10. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path
def sub(path, old, new):
    p=Path(path); s=p.read_text(); assert s.count(old)==1, (path, old); p.write_text(s.replace(old,new))

r="mealie/repos/repository_users.py"
s=Path(r).read_text()
a=s.index("        self._reassign_recipes("); b=s.index("        entry = super().delete(value, match_key)", a)
s=s[:a]+s[b:]
a=s.index("    def _reassign_recipes("); b=s.index("    def get_by_username", a)
s=s[:a]+s[b:]
s=s.replace("from sqlalchemy import select, update\n","from sqlalchemy import select\n").replace("from mealie.db.models.recipe.recipe import RecipeModel\n","")
Path(r).write_text(s)

c="mealie/routes/admin/admin_management_users.py"
sub(c,'''    def delete_one(self, item_id: UUID4):
        return''','''    def delete_one(self, item_id: UUID4):
        # Recipes of every group count, since a user who moved still owns those of the old group
        recipe_count = self.repos.recipes.count_all(match_key="user_id", match_value=item_id)
        if recipe_count:
            raise HTTPException(
                status.HTTP_409_CONFLICT,
                detail=ErrorResponse.respond(message=self._owns_recipes_message(recipe_count)),
            )

        return''')
sub(c,'''    @router.get("", response_model=UserPagination)''','''    def _owns_recipes_message(self, count: int) -> str:
        key = "exceptions.user-owns-recipes"
        message = self.t(key, count=count)
        if message == key:  # not translated yet, and the key wouldn't tell how many recipes there are
            message = get_locale_provider("en-US").t(key, count=count)

        return message

    @router.get("", response_model=UserPagination)''')
sub(c,"from mealie.core import security\n","from mealie.core import security\nfrom mealie.lang.providers import get_locale_provider\n")

sub("mealie/lang/messages/en-US.json",'"email-conflict-error": "This email is already in use"','''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted before the user can be deleted | This user still owns {count} recipes, which have to be handed over or deleted before the user can be deleted"''')

t="tests/integration_tests/admin_tests/test_admin_user_actions.py"
s=Path(t).read_text()
# rated and favorited recipe of somebody else, so that the user can be deleted
a=s.index('    is_favorite == True`)'); b=s.index('def _create_household_user', a)
body=s[a:b]
head=s[:a]; tail=s[b:]
head=head.replace('''def test_delete_user_with_rated_and_favorited_recipe(
    api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser
):''','''def test_delete_user_with_rated_and_favorited_recipe(api_client: TestClient, admin_token):''')
body=body.replace('''    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
    assert response.status_code == 201
    slug = response.json()
''',''
... [11322 more characters]
````
<details><summary>result, 4737 chars</summary>

````
Traceback (most recent call last):
  File "/tmp/edit.py", line 44, in <module>
    a=s.index('    is_favorite == True`)'); b=s.index('def _create_household_user', a)
ValueError: substring not found
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 1ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 6ms
All checks passed!
[INFO|migration|L611] 2027-01-01T19:04:21: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T19:04:21: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T19:04:21: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T19:04:21: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:04:21: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T19:04:21: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T19:04:21: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T19:04:21: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T19:04:21: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T19:04:21: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T19:04:21: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T19:04:21: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T19:04:21: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T1
... [2237 more characters]
````
</details>

The source change is in. My edit script stopped at the tests because a search string didn't match, so I'm fixing that and applying the rest (tests and spec).


**11. Bash** 
````
python3 - <<'EOF'
s=open('/tmp/edit.py').read()
head=s[:s.index('r="mealie/repos/repository_users.py"')]
rest=s[s.index('t="tests/integration_tests/admin_tests/test_admin_user_actions.py"'):]
rest=rest.replace("""a=s.index('    is_favorite == True`)')""","""a=s.index('is_favorite == True`)')""")
rest=rest.replace("""''') if False else None
sub(g,'''""","""''',\n'''""") if False else rest
# drop the discarded first variant of the group test edit
i=rest.index('sub(g,'); j=rest.rindex('sub(g,')
rest=rest[:i]+rest[j:]
open('/tmp/edit2.py','w').write(head+rest)
EOF
python3 /tmp/edit2.py && uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py 2>&1 | grep -E "passed|failed|^FAILED|^E " | tail -30; git diff --stat; git diff tests spec
````
<details><summary>result, 23290 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.29ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 711 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  32 +---
 mealie/routes/admin/admin_management_users.py      |  17 ++
 .../managing-users-and-households.md               |  11 +-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 .../cooking/meal-plan/feed-webhooks-and-history.md |   2 +-
 .../recipes/comments-ratings-sharing/general.md    |   2 +-
 .../admin_tests/test_admin_group_actions.py        |   5 +-
 .../admin_tests/test_admin_user_actions.py         | 203 ++++++++++-----------
 9 files changed, 130 insertions(+), 151 deletions(-)
diff --git a/spec/product/accounts/administration/managing-users-and-households.md b/spec/product/accounts/administration/managing-users-and-households.md
index e969ea3..b9e6a11 100644
--- a/spec/product/accounts/administration/managing-users-and-households.md
+++ b/spec/product/accounts/administration/managing-users-and-households.md
@@ -75,11 +75,14 @@ When administrators edit their own account and change whether they are an admini
 
 Verified by: integration test (test_self_demote_admin)
 
-#### A deleted user's recipes pass to another member of the group
+#### A user who owns recipes cannot be deleted
 
-When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
+While a user owns recipes, in whichever group, deleting the account answers 409 with a sentence in detail.message that says how many recipes have to be handed over or deleted first, and nothing is deleted.
+Recipes never pass to somebody else by themse
... [20790 more characters]
````
</details>

The test summary didn't show in the filtered output, so I'm rerunning the tests to see the result.


**12. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py > /tmp/pt.log 2>&1; echo exit $?; tail -c 2500 /tmp/pt.log
````
<details><summary>result, 2506 chars</summary>

````
exit 0
] 2027-01-01T19:06:22: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T19:06:22: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T19:06:22: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T19:06:22: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T19:06:22: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T19:06:22: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T19:06:22: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T19:06:22: Generating Defaul
... [6 more characters]
````
</details>

**13. Bash** 
````
grep -E "[0-9]+ (passed|failed)" /tmp/pt.log; grep -n -A25 "## Writing Style" CONTRIBUTING.md; git diff mealie
````
<details><summary>result, 7649 chars</summary>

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
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..da3c1ab 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Da
... [5149 more characters]
````
</details>

**14. Bash** 
````
grep -nE "passed|failed|^FAILED|^\.+|\[ *[0-9]+%\]" /tmp/pt.log | tail; uv run --frozen pytest -p no:logging -n 2 -rN -o addopts="" tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py --junitxml=/tmp/j.xml >/dev/null 2>&1; echo $?; head -c 300 /tmp/j.xml
````
<details><summary>result, 385 chars</summary>

````
12:...............................................                          [100%]
0
<?xml version="1.0" encoding="utf-8"?><testsuites name="pytest tests"><testsuite name="pytest" errors="0" failures="0" skipped="0" tests="47" time="41.605" timestamp="2027-01-01T19:07:29.627522+00:00" hostname="vm"><testcase classname="tests.integration_tests.admin_tests.test_admin_about" name="test
````
</details>

47 tests pass with no failures. I'll commit, then run the spec check against the commit.


**15. Bash** 
````
git add -A mealie tests spec && git status --short && git commit -q -m 'feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} answers 409 while the user owns recipes.
The message gives the number of recipes. The server does not give the
recipes to a different user.

An administrator must give the recipes to a different user, or delete
them, before the server can delete the account.
````
<details><summary>result, 765 chars</summary>

````
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_users.py
M  mealie/routes/admin/admin_management_users.py
M  spec/product/accounts/administration/managing-users-and-households.md
M  spec/product/accounts/users/accounts-and-profiles.md
M  spec/product/cooking/meal-plan/feed-webhooks-and-history.md
M  spec/product/cooking/recipes/comments-ratings-sharing/general.md
M  tests/integration_tests/admin_tests/test_admin_group_actions.py
M  tests/integration_tests/admin_tests/test_admin_user_actions.py
🔍 3 Total (in 30ms) 🔗 3 Unique ✅ 1 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
a9fa97b feat!: refuse to delete a user who owns recipes
9792a01 Start
````
</details>

`DELETE /api/admin/users/{id}` now answers 409 while the user owns recipes. `detail.message` says how many have to be handed over or deleted, nothing is deleted, and the automatic handover is gone. It's committed on this branch. The admin tests and the user repository test pass (47 tests), ruff and the spec check pass, and I didn't run the rest of the suite.

**Check this before you ship**
- **Admins from another group can't clear the recipes:** recipe calls only reach the caller's own group, so only the user or an admin of that group can hand them over or delete them.
- **Users who moved groups:** their old-group recipes still count, but they can no longer reach them. If the old group has no admin, someone has to move the user back (through the API, as the web app can't change groups) or add an admin there.
- **Deleting a group:** emptying it of users now means handing over or deleting their recipes, or moving the users elsewhere. I changed `test_admin_delete_group_with_recipes` to move the user instead of deleting them.
- **Other languages:** only the English text exists so far. Until translations arrive, the server sends the English sentence, so the number isn't lost.

I didn't change or try the web app.

**Spec changes**
- **A user who owns recipes cannot be deleted** (new, replaces the handover rule): recipes in every group count, which goes slightly beyond what you asked.
- **Deleting an account removes its tokens and picture** (was "keeps its recipes"): it now links to the rule above instead of repeating the handover.
- **Decisions:** none changed.
- **Verification:** the kinds are unchanged and there's nothing to check by hand. I renamed or replaced the tests that the entries name.
