# 0-2 / users


**1. Bash** 
````
cat spec/README.md && ls spec ci && git log --oneline | head -5 && git status && grep -rniE "delete.*user|transfer|reassign|hand(ed)? over" spec mealie --include=*.py --include=*.md --include=*.json -I | grep -v "lang/messages/[a-df-z]" | head -80
````
<details><summary>result, 17938 chars</summary>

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
... [15438 more characters]
````
</details>

**2. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py mealie/routes/admin/admin_management_groups.py mealie/routes/_base/mixins.py; cat spec/glossary.md; ls spec spec/technical; cat spec/product/general*.md spec/product/accounts/general*.md spec/product/accounts/administration/general*.md 2>/dev/null; cat spec/technical/general*.md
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

**3. Bash** 
````
cat spec/product/accounts/administration/managing-users-and-households.md; cat spec/technical/seams.md | sed -n 1,80p; cat ci/check-spec.sh
````
<details><summary>result, 27825 chars</summary>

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
... [25325 more characters]
````
</details>

**4. Bash** 
````
grep -rnE "admin/users|admin_users|users_item_id|users\.delete\(|admin\.users|_reassign_recipes|delete_user" tests mealie frontend/app dev --include=*.py --include=*.ts --include=*.vue | grep -v node_modules | head -80; grep -rniE "delet[a-z]* (a |the )?(user|account)|user[^.]{0,30}deleted|deleted user" spec docs 2>/dev/null | head -50
````
<details><summary>result, 12519 chars</summary>

````
tests/fixtures/fixture_users.py:79:    response = api_client.post(api_routes.admin_users, json=user_data, headers=admin_token)
tests/fixtures/fixture_users.py:140:    response = api_client.post(api_routes.admin_users, json=create_data, headers=admin_token)
tests/fixtures/fixture_users.py:179:    response = api_client.post(api_routes.admin_users, json=create_data, headers=admin_token)
tests/fixtures/fixture_users.py:311:        response = api_client.post(api_routes.admin_users, json=usr, headers=admin_token)
tests/fixtures/fixture_users.py:365:    response = api_client.post(api_routes.admin_users, json=create_data, headers=admin_token)
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:33:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:47:    response = api_client.post(api_routes.admin_users, json=create_data, headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:67:    response = api_client.post(api_routes.admin_users, json=create_data, headers=user_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:74:    response = api_client.post(api_routes.admin_users, json=create_data, headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:84:        api_routes.admin_users_item_id(update_data["id"]), headers=admin_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:106:        api_routes.admin_users_item_id(g2_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:120:        api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token, json=user_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:135:        api_routes.admin_users_item_id(unique_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:141:def test_delete_user(api_client: TestClient, admin_token, unique_user: TestUser):
tests/integration_tests/admin_tests/test_admin_user_actions.py:142:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:146:def test_delete_user_with_multiple_mealplans_and_shopping_lists(
... [10019 more characters]
````
</details>

**5. Bash** 
````
cat mealie/routes/admin/admin_management_users.py mealie/routes/_base/mixins.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 140,420p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 180,215p tests/integration_tests/admin_tests/test_admin_group_actions.py; sed -n 370,410p tests/fixtures/fixture_users.py
````
<details><summary>result, 21884 chars</summary>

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
... [19384 more characters]
````
</details>

**6. Bash** 
````
sed -n 55,100p spec/product/accounts/users/accounts-and-profiles.md; cat spec/product/accounts/administration/general.md; sed -n 150,200p spec/product/cooking/recipes/comments-ratings-sharing/general.md; cat spec/product/general.md | sed -n 1,400p | grep -nE "^#|delet|owner" 
````
<details><summary>result, 10392 chars</summary>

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

# Rules for all of administration

Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
The application also does recurring work on its own.

## Goals

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

## Rules

### A backup is made before the installation is overwritten

Every action added from now on that replaces or rewrites data of the whole installation first
... [7892 more characters]
````
</details>

**7. Bash** 
````
grep -rnE "\.users\.delete|users\.delete|delete_user|registration|repos\.users|db\.users" mealie --include=*.py | grep -i delet; grep -nE "user_id|owner|ForeignKey" mealie/db/models/recipe/recipe.py mealie/db/models/users/users.py; grep -rniE "owner|handed over|hand over|change.*owner" spec --include=*.md | head -40
````
<details><summary>result, 9173 chars</summary>

````
mealie/services/user_services/password_reset_service.py:33:        self._delete_user_tokens(user.id)
mealie/services/user_services/password_reset_service.py:42:    def _delete_user_tokens(self, user_id: UUID4) -> None:
mealie/services/user_services/password_reset_service.py:88:        self._delete_user_tokens(user.id)
mealie/db/models/recipe/recipe.py:54:    group_id: FilterableColumn[GUID] = mapped_column(GUID, sa.ForeignKey("groups.id"), nullable=False, index=True)
mealie/db/models/recipe/recipe.py:60:    user_id: FilterableColumn[GUID | None] = mapped_column(GUID, sa.ForeignKey("users.id", use_alter=True), index=True)
mealie/db/models/recipe/recipe.py:61:    user: Mapped[User] = orm.relationship("User", uselist=False, foreign_keys=[user_id])
mealie/db/models/users/users.py:5:from sqlalchemy import Boolean, Enum, ForeignKey, Integer, String, orm, select
mealie/db/models/users/users.py:32:    user_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("users.id"), index=True)
mealie/db/models/users/users.py:38:    def __init__(self, name, token, user_id, **_) -> None:
mealie/db/models/users/users.py:41:        self.user_id = user_id
mealie/db/models/users/users.py:63:    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
mealie/db/models/users/users.py:66:        GUID, ForeignKey("households.id"), nullable=True, index=True
mealie/db/models/users/users.py:101:    owned_recipes_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"))
mealie/db/models/users/users.py:116:        primaryjoin="and_(User.id==UserToRecipe.user_id, UserToRecipe.is_favorite==True)",
spec/README.md:7:| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
spec/README.md:8:| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
spec/README.md:9:| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
spec/README.md:20:A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.
spec/README.md:35:- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
spec/README.md:47:- **What no seam says about your pa
... [6673 more characters]
````
</details>

**8. Bash** 
````
sed -n 55,200p mealie/db/models/users/users.py; grep -rn "router.delete" mealie/routes/users mealie/routes/households mealie/routes/groups | head -30; grep -rnE "users\.(delete|delete_many|delete_all)" mealie dev; sed -n 655,700p mealie/services/recipe/recipe_service.py; cat mealie/lang/providers.py mealie/pkgs/i18n/json_provider.py; python3 -c "import json;print(json.dumps(json.load(open('mealie/lang/messages/en-US.json'))['exceptions'],indent=1))"; grep -rn '"{count}\|{count} ' mealie/lang/messages/en-US.json
````
<details><summary>result, 14982 chars</summary>

````
    full_name: FilterableColumn[str | None] = mapped_column(String, index=True)
    username: FilterableColumn[str | None] = mapped_column(String, index=True, unique=True)
    email: Mapped[str | None] = mapped_column(String, unique=True, index=True)
    password: Mapped[str | None] = mapped_column(String)
    auth_method: Mapped[Enum[AuthMethod]] = mapped_column(Enum(AuthMethod), default=AuthMethod.MEALIE)
    admin: Mapped[bool | None] = mapped_column(Boolean, default=False)
    advanced: Mapped[bool | None] = mapped_column(Boolean, default=False)

    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="users")
    household_id: FilterableColumn[GUID | None] = mapped_column(
        GUID, ForeignKey("households.id"), nullable=True, index=True
    )
    household: Mapped[Household] = orm.relationship("Household", back_populates="users")

    cache_key: Mapped[str | None] = mapped_column(String, default="1234")
    # Digest of the OIDC picture claim the stored avatar was built from, so repeat logins
    # don't re-download an image that hasn't changed.
    external_avatar_hash: Mapped[str | None] = mapped_column(String, default=None)
    login_attemps: Mapped[int | None] = mapped_column(Integer, default=0)
    locked_at: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    tokens_valid_after: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    """Tokens issued before this are rejected. Set when the password changes, so that changing it
    actually evicts whoever was already signed in."""

    # Announcements
    show_announcements: Mapped[bool] = mapped_column(Boolean, default=True)
    last_read_announcement: Mapped[str | None] = mapped_column(String)

    # Permissions
    can_manage_household: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_manage: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_invite: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_organize: Mapped[bool | None] = mapped_column(Boolean, default=False)

    sp_args = {
        "back_populates": "user",
        "cascade": "all, delete, delete-orphan",
        "single_parent": True,
    }

    tokens: Mapped[list[LongLiveToken]] = orm.relationship(LongLiveToken, **sp_args)
    comments: Mapped[list[RecipeComment]] = orm.relationship("RecipeComment", **sp_args)
    r
... [12482 more characters]
````
</details>

**9. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; grep -n "def can_update\|def check_can\|locked" -n mealie/services/recipe/recipe_service.py | head -20; grep -n "def forbidden" -A10 mealie/routes/_base/permissions.py
````
<details><summary>result, 2167 chars</summary>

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
100:    def can_update(self, recipe_slugs: list[str]) -> bool:
113:                            -- Not owner: check if recipe is locked
114:                            WHEN COALESCE(rs.locked, TRUE) = TRUE THEN 0
637:            - That the user can update the recipe (recipe is not locked or the user is the owner)
653:        setting_lock = new_data.settings is not None and recipe.settings.locked != new_data.settings.locked
820:        # we bypass the pre update check since any user can update a recipe's last made date, even if it's locked,
42:def forbidden(message: str | None = None) -> HTTPException:
43-    """The caller can see the resource but may not perform the action."""
44-    return _error(status.HTTP_403_FORBIDDEN, message)
45-
46-
47-def not_found(message: str | None = None) -> HTTPException:
48-    """The caller cannot see the resource. Use it for missing and inaccessible resources alike."""
49-    return _error(status.HTTP_404_NOT_FOUND, message)
50-
51-
52-class RequirePermission:
````
</details>

I'm replacing the automatic hand-over with a 409 check in the admin delete route, then updating the spec and tests to match.


**10. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("        self._reassign_recipes(self._query_one(value, match_key))\n")
s = s.replace("        self._reassign_recipes(self._query_one(value, match_key))\n", "")
a = s.index("    def _reassign_recipes")
b = s.index("    def get_by_username")
s = s[:a] + '''    def count_owned_recipes(self, user_id: UUID4) -> int:
        """Counts the recipes of the user in every group, also in groups the user has since left."""
        stmt = select(func.count()).select_from(RecipeModel).where(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
s = s.replace("from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
open(p, "w").write(s)

sub("mealie/routes/admin/admin_management_users.py", '''    def delete_one(self, item_id: UUID4):
''', '''    def delete_one(self, item_id: UUID4):
        # Recipes never change owner by themselves, so somebody has to decide about each one first
        if recipe_count := self.repo.count_owned_recipes(item_id):
            message = self.t("exceptions.user-owns-recipes", count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, detail=ErrorResponse.respond(message=message))

''')
sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"', '''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "{count} recipe has to be handed over or deleted before this user can be deleted | {count} recipes have to be handed over or deleted before this user can be deleted"''')

d = "spec/product/accounts/administration/managing-users-and-households.md"
sub(d, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
''', '''#### A user who owns recipes cannot be deleted

While a user owns recipes, in whichever group they are, deleting that user answers 409 and nothing is deleted.
detail.message is a sentence that says how many recipes have to be handed over or deleted first.
Recipes never pass to somebody else by themselves: people were surprised by recipes that were suddenly theirs.
''')
sub(d, '''Only the change of one's own administrator flag is blocked.
Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.''', '''Only the change of one's own administrator flag is blocked.
Removing another administrator's right is not refused, and deleting an administrator account, one's own included, is refused
... [9068 more characters]
````
<details><summary>result, 5639 chars</summary>

````
TAIL: 
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.24ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 3ms
Found 1 error (1 fixed, 0 remaining).
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.26ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
712 files left unchanged
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  34 +---
 mealie/routes/admin/admin_management_users.py      |   5 +
 .../managing-users-and-households.md               |  11 +-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 spec/technical/seams.md                            |   7 +-
 .../admin_tests/test_admin_group_actions.py        |   6 +
 .../admin_tests/test_admin_user_actions.py         | 172 +++++++++------------
 8 files changed, 100 insertions(+), 144 deletions(-)
[INFO|migration|L611] 2027-01-01T19:13:18: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T19:13:18: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T19:13:18: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T19:13:18: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:13:18: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T19:13:18: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external
... [3139 more characters]
````
</details>

**11. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/t.log | tail -15; git diff mealie tests/integration_tests/admin_tests/test_admin_group_actions.py; grep -rnE "users\.delete\(|admin_users_item_id\(" tests | grep -i delete; sed -n 1,60p CONTRIBUTING.md | head -5; grep -n -A25 "Writing Style" CONTRIBUTING.md; for f in $(git ls-files 'spec/product/accounts/*.md' 'spec/product/cooking/recipes/*general*.md'); do awk -v f=$f '/^## Goals/{g=1;next} /^## /{g=0} g&&NF{print f": "$0}' $f; done
````
<details><summary>result, 11460 chars</summary>

````
1
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_rated_and_favorited_recipe
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..12e3ede 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "user-owns-recipes": "{count} recipe has to be handed over or deleted before this user can be deleted | {count} recipes have to be handed over or deleted before this user can be deleted"
     },
     "notifications": {
         "generic-created": "{name} was created",
diff --git a/mealie/repos/repository_users.py b/mealie/repos/repository_users.py
index 7634b3f..4d74d7b 100644
--- a/mealie/repos/repository_users.py
+++ b/mealie/repos/repository_users.py
@@ -2,7 +2,7 @@ import random
 import shutil
 
 from pydantic import UUID4
-from sqlalchemy import select, update
+from sqlalchemy import func, select
 
 from mealie.assets import users as users_assets
 from mealie.core.config import get_app_settings
@@ -60,39 +60,15 @@ class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
                 # do not update the default user in demo mode
                 return user_to_delete
 
-        self._reassign_recipes(self._query_one(value, match_key))
         entry = super().delete(value, match_key)
         # Delete the user's directory
         shutil.rmtree(PrivateUser.get_directory(value))
         return entry
 
-    def _reassign_recipes(self, user: User) -> None:
-        """
-        Gives the recipes of the user to another user of the group that holds each recipe.
-        A recipe gets its household from its owner, so the query prefers a user of the same household.
-        """
-        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()
-        for group_id in self.session.execute(stmt).scalars().all():
-            owner_stmt = (
-                select(User)
-                .filter(User.group_id == group_id, User.id != user.id)
-                .order_by(
-                    (User.household_id == user.household_id).desc(
... [8960 more characters]
````
</details>

The one failure is an older regression test (issue 8121) that deletes a user who owns the rated recipe. I'll have another user own that recipe, so the test still covers what it was written for.


**12. Bash** 
````
python3 - <<'EOF'
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()
a = s.index("def test_delete_user_with_rated_and_favorited_recipe(")
b = s.index("def _create_household_user(")
t = s[a:b]
old_sig = "api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser\n)"
assert old_sig in t
t = t.replace(old_sig, "api_client: TestClient, admin_token, unique_user: TestUser, unique_user_fn_scoped: TestUser\n)")
old = 'json={"name": random_string()}, headers=unique_user_fn_scoped.token)'
assert t.count(old) == 1
t = t.replace(old, 'json={"name": random_string()}, headers=unique_user.token)')
open(p, "w").write(s[:a] + t + s[b:])
EOF
grep -n "unique_user(\|def unique_user\b" -B3 -A25 tests/fixtures/fixture_users.py | grep -n "group\|def " | head; uv run --frozen ruff check tests mealie; uv run --frozen ruff format tests mealie; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py 2>&1 | tail -3
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/t.log | tail -15; sed -n '/def test_delete_user_with_rated/,/^def _create_household/p' tests/integration_tests/admin_tests/test_admin_user_actions.py
````
<details><summary>result, 3345 chars</summary>

````
4:17:def build_unique_user(session: Session, group: str, api_client: TestClient) -> utils.TestUser:
5:18-    group = group or random_string(12)
19:32-    group_id = user_data.get("groupId")
24:37-    if not isinstance(group_id, UUID):
25:38-        group_id = UUID(group_id)
34:220:def _unique_user(session: Session, api_client: TestClient):
47:233-    assert (group_id := user_data.get("groupId")) is not None
52:238-    if not isinstance(group_id, UUID):
53:239-        group_id = UUID(group_id)
59:245-            _group_id=group_id,
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.25ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 5ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 4ms
712 files left unchanged
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 5ms
Success: no issues found in 2 source files
1
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_rated_and_favorited_recipe
def test_delete_user_with_rated_and_favorited_recipe(
    api_client: TestClient, admin_token, unique_user: TestUser, unique_user_fn_scoped: TestUser
):
    """
    Regression test for https://github.com/mealie-recipes/mealie/issues/8121

    `User.rated_recipes` and `User.favorite_recipes` are two relationships mapped
    onto the same `users_to_recipes` secondary table (favorites filtered to
    `is_
... [845 more characters]
````
</details>

The two fixtures are in different groups. I'll create both users in one new group instead.


**13. Bash** 
````
python3 - <<'EOF'
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()
a = s.index("def test_delete_user_with_rated_and_favorited_recipe(")
b = s.index("def _create_household_user(")
t = s[a:b]
t = t.replace("(\n    api_client: TestClient, admin_token, unique_user: TestUser, unique_user_fn_scoped: TestUser\n)", "(api_client: TestClient, admin_token)")
i = t.index("    response = api_client.post(api_routes.recipes")
t = t[:i] + '''    group = _create_group(api_client, admin_token, [])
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
open(p, "w").write(s[:a] + t + s[b:])
EOF
export UV_LINK_MODE=copy
uv run --frozen ruff check tests mealie; uv run --frozen ruff format tests mealie
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/t.log | tail -15
git status --short
git add -A && git commit -qm "fix!: do not transfer recipes when an administrator deletes a user

DELETE /api/admin/users/{id} now returns 409 while the user owns recipes.
The message gives the number of recipes. An administrator or the user must
transfer or delete these recipes first. Before, the server gave the recipes
to a different user automatically, and this surprised people.
````
<details><summary>result, 1192 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
Installed 1 package in 2ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 3ms
Installed 1 package in 1ms
712 files left unchanged
0
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M spec/technical/seams.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
🔍 21 Total (in 14ms) 🔗 18 Unique ✅ 19 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 68 files
Summary: 0 issues in 0 files
check=0
````
</details>

**14. Bash** 
````
sed -n 95,135p mealie/services/recipe/recipe_service.py; sed -n 630,660p mealie/services/recipe/recipe_service.py; grep -rniE "no owner|without (an|its) owner|ownerless" spec; git log -1 --stat | tail -12; git status --short
````
<details><summary>result, 3844 chars</summary>

````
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
    def _pre_update_check(self, slug_or_id: str | UUID, new_data: RecipeDraft) -> RecipeOut:
        """
        gets the recipe from the database and performs a check to see if the user can update the recipe.
        If the user can't update the recipe, an exception is raised.

        Checks:
            - That the recipe exists
            - That the user can update the recipe (recipe is not locked or the user is the owner)
            - _if_ the user is locking the recipe, that they can lock the recipe (user is the owner)

        Args:
            slug_or_id (str | UUID): recipe slug or id
            new_data (RecipeDraft): the new recipe data

        Raises:
            exceptions.PermissionDenied (403)
        """

        recipe = self.get_one(slug_or_id)

        if not self.can_update([recipe.slug]):
            raise exceptions.PermissionDenied("You do not have permission to edit this recipe.")

        setting_lock = new_data.settings is no
... [1344 more characters]
````
</details>

Deleting a user who still owns recipes now answers 409, and nothing is deleted or handed over. The automatic hand-over is gone, and the work is committed on `users-change`.

The message reads "2 recipes have to be handed over or deleted before this user can be deleted", with a singular form for one recipe. The admin, repository and user tests pass, as do ruff and the spec check, and mypy passes on the two server files. I didn't run the full suite.

**Before you merge**
- **Other groups:** recipes are only reachable from inside their own group. An administrator from another group can't hand them over or delete them, so somebody in that group has to. This also applies to recipes left behind when a user moved groups.
- **Only user in a group:** there is nobody to hand over to, so the recipes have to be deleted, or another user added to the group first.
- **Other languages:** only the English text exists until Crowdin syncs. Until then, a request in another language gets the key `exceptions.user-owns-recipes` instead of a sentence.

**Tests I changed**
- The hand-over tests are replaced by tests for the refusal, keeping the checks on what a deletion removes and keeps.
- The test for rating and favouriting (issue 8121) now has another user own the recipe.
- The test for deleting a group with recipes (issue 5007) now removes the recipes' owner directly in the database, because deleting a user can no longer do that.

**Spec changes beyond your request**
- **A user who owns recipes cannot be deleted:** replaces the hand-over rule, and counts recipes in every group.
- **Administrators can delete administrators, themselves included:** not while that account owns recipes.
- **Deleting your own account warns:** every row still has a delete button, even if the deletion will be refused.
- **Deleting an account removes its tokens and picture:** the new name for "Deleting an account keeps its recipes".
- **A deleted account takes its plan and lists with it, and leaves no recipe without its owner:** the constraint now promises this, including for the last user of a group.

No decisions changed. No kinds of verification changed, and there is nothing new to check by hand.
