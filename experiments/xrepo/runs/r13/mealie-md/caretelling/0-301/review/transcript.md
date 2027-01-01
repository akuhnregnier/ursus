# 0-301 / review


**1. Bash** 
````
cat spec/README.md; ls -R spec | head -50; git status; git log --oneline main..HEAD; git diff main...HEAD --stat
````
<details><summary>result, 11642 chars</summary>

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
... [9142 more characters]
````
</details>

**2. Bash** 
````
git log -1 main..HEAD 2>/dev/null; git log -1 --format=%B; git diff main...HEAD
````
<details><summary>result, 27569 chars</summary>

````
commit 995020a759c49635a4df033e65b55c838b3fdc33
Author: Dev <dev@localhost>
Date:   Fri Jan 1 19:02:36 2027 +0000

    fix!: refuse to delete a user who still owns recipes
    
    DELETE /api/admin/users/{id} answers 409 while the user owns recipes, and
    says how many have to be handed over or deleted first. Deleting a user no
    longer gives their recipes to somebody else.
fix!: refuse to delete a user who still owns recipes

DELETE /api/admin/users/{id} answers 409 while the user owns recipes, and
says how many have to be handed over or deleted first. Deleting a user no
longer gives their recipes to somebody else.

diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..f0ccf7e 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -81,7 +81,8 @@
         "user-updated": "User updated",
         "password-updated": "Password updated",
         "invalid-current-password": "Invalid current password",
-        "ldap-update-password-unavailable": "Unable to update password, user is controlled by LDAP"
+        "ldap-update-password-unavailable": "Unable to update password, user is controlled by LDAP",
+        "cannot-delete-user-with-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
     },
     "group": {
         "report-deleted": "Report deleted."
diff --git a/mealie/repos/repository_users.py b/mealie/repos/repository_users.py
index 7634b3f..02992ee 100644
--- a/mealie/repos/repository_users.py
+++ b/mealie/repos/repository_users.py
@@ -2,7 +2,7 @@ import random
 import shutil
 
 from pydantic import UUID4
-from sqlalchemy import select, update
+from sqlalchemy import func, select
 
 from mealie.assets import users as users_assets
 from mealie.core.config import get_app_settings
@@ -53,47 +53,34 @@ class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
 
         return super().update(match_value, new_data)
 
+    def _is_protected_demo_user(self, value: str | UUID4, match_key: str | None = None) -> bool:
+        if not settings.IS_DEMO:
+            return False
+
+        user = self.get_one(value, match_key)
+        return bool(user and user.is_default_user)
+
+    def count_recipes_blocking_delete(self, user_id: U
... [25069 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_users.py; cat mealie/routes/admin/admin_management_users.py; grep -rnE "users\.delete|_reassign|delete_one\(|admin_users_item_id" mealie tests --include=*.py | grep -iE "user|reassign"; grep -rn "user_id\b.*ForeignKey\|ForeignKey(\"users" mealie/db/models
````
<details><summary>result, 15224 chars</summary>

````
import random
import shutil

from pydantic import UUID4
from sqlalchemy import func, select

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

    def _is_protected_demo_user(self, value: str | UUID4, match_key: str | None = None) -> bool:
        if not settings.IS_DEMO:
            return False

        user = self.get_one(value, match_key)
        return bool(user and user.is_default_user)

    def count_recipes_blocking_delete(self, user_id: UUID4) -> int:
        """
        Counts the recipes, in any group, which have to be handed over or deleted before the user can be deleted.
        The default user of a demo is never deleted, so nothing blocks that.
        """
        if self._is_protected_demo_user(user_id):
            return 0

     
... [12724 more characters]
````
</details>

**4. Bash** 
````
grep -rniE "delet[a-z]* (a |the |an )?(user|account)|(user|account)s? (is|are|was|be|can be|cannot be)? ?deleted|deleted (user|account)|pass(es)? to|handed over|hand(ing)? over|new owner|recipe'?s owner|owner of (a|the) recipe|without (an )?owner|ownerless" spec docs/docs/documentation frontend/app/lang/messages/en-US.json mealie/lang/messages/en-US.json | cut -c1-400
````
<details><summary>result, 5034 chars</summary>

````
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:41:A group or household that still has users cannot be deleted: the answer is 400.
spec/product/accounts/administration/managing-users-and-households.md:80:While a user owns recipes, in whatever group, deleting the account answers 409, detail.message says how many recipes have to be handed over or deleted first, and nothing is deleted.
spec/product/accounts/administration/managing-users-and-households.md:81:No recipe changes its owner because an account is deleted: people were surprised by recipes that were suddenly theirs.
spec/product/accounts/administration/managing-users-and-households.md:95:When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
spec/product/accounts/administration/managing-users-and-households.md:173:A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
spec/product/accounts/administration/managing-users-and-households.md:259:Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
spec/product/accounts/users/accounts-and-profiles.md:66:They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).
spec/product/accounts/users/accounts-and-profiles.md:70:#### A deleted account leaves no tokens and no picture
spec/product/accounts/users/accounts-and-profiles.md:72:When an account is deleted, its API tokens, reset tokens and picture are removed.
spec/product/accounts/users/accounts-and-profiles.md:79:Reading, replacing, creating and deleting accounts, and their pictures.
spec/product/accounts/users/accounts-and-profiles.md:216:Deleting an account from the table asks for confirmation, with an extra warning when the administrator is about to delete their own account.
spec/product/cooking/recipes/comments-ratings-sharing/general.md:163:Deleting a user removes their comments, timeline events, ratings and favourite marks.
spec/product/cooking/recipes/comments-ratings-sharing/general.md:169:What becomes of comments, events, ratings and share links when 
... [2534 more characters]
````
</details>

**5. Bash** 
````
cat mealie/pkgs/i18n/json_provider.py; cat mealie/routes/_base/mixins.py; cat mealie/schema/response/responses.py; git log --oneline -8; grep -rnE "UserOut|delete_one|deleteOne|deleteUser" frontend/app/pages/admin/manage/users/index.vue
````
<details><summary>result, 8281 chars</summary>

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

        if is_pos
... [5781 more characters]
````
</details>

**6. Bash** 
````
sed -n 180,240p tests/integration_tests/admin_tests/test_admin_group_actions.py; sed -n 640,700p mealie/services/recipe/recipe_service.py; grep -rnE "def (can_delete|can_update|_can_|_pre_update_check|delete_one|_delete_recipe|can_)" mealie/services/recipe mealie/repos/repository_recipes.py; cat mealie/services/household_services/*permission* mealie/services/recipe/*permission* 2>/dev/null; cat mealie/routes/admin/admin_management_groups.py | sed -n 40,120p
````
<details><summary>result, 7512 chars</summary>

````
    group = unfiltered_database.groups.create({"name": random_string()})
    response = api_client.delete(api_routes.admin_groups_item_id(group.id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.get(api_routes.admin_groups_item_id(group.id), headers=admin_user.token)
    assert response.status_code == 404


def test_admin_delete_group_with_recipes(session: Session, api_client: TestClient, admin_user: TestUser):
    """https://github.com/mealie-recipes/mealie/issues/5007"""
    user = build_unique_user(session, random_string(), api_client)

    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
    assert response.status_code == 201

    # the owner moves to another group, so the group is left without users but keeps the recipe
    response = api_client.get(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200
    moved_user = response.json() | {"group": "Home", "household": "Family"}
    response = api_client.put(api_routes.admin_users_item_id(user.user_id), json=moved_user, headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.get(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
    assert response.status_code == 404
        Args:
            slug_or_id (str | UUID): recipe slug or id
            new_data (RecipeDraft): the new recipe data

        Raises:
            exceptions.PermissionDenied (403)
        """

        recipe = self.get_one(slug_or_id)

        if not self.can_update([recipe.slug]):
            raise exceptions.PermissionDenied("You do not have permission to edit this recipe.")

        setting_lock = new_data.settings is not None and recipe.settings.locked != new_data.settings.locked
        if setting_lock and not self.can_lock_unlock(recipe):
            raise exceptions.PermissionDenied("You do not have permission to lock/unlock this recipe.")

        if self.has_recursive_recipe_link(new_data):
            raise exceptions.RecursiveRecipe("Recursive recipe link detected. Update aborted.")

        return recipe

    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
        """Validates an ownership change, keeping every other field as-
... [5012 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/spec && sed -n 60,100p product/cooking/recipes/recipe-basics/writing-and-deleting.md; grep -rniE "owner|ownerless" product/cooking/recipes product/cooking/households product/accounts/users product/general.md product/accounts/administration product/accounts/general.md technical | grep -E "#|admin|group|delet|without" | cut -c1-350; grep -rn -iE "demo" product | cut -c1-300; sed -n 35,50p product/accounts/administration/managing-users-and-households.md; sed -n 165,190p product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 9191 chars</summary>

````
A zip over 100 MiB unpacked or over 100 files is refused with 413.

Verified by: integration test

#### Saving changes to a recipe

An update, of one recipe or of a list of them, stores the new content and answers with it.
On PUT, references from steps to ingredients or notes that the recipe no longer has are dropped.

Verified by: integration test

#### Tags, categories and tools come from the recipe's group

A tag, category or tool sent with a recipe change is taken by its id if that belongs to the group, else matched by name or slug within the group, else created there.
One of another group is never linked.

Verified by: integration test

#### A recipe as an ingredient of another

An ingredient may refer to another recipe of the group.
A change that would make a recipe contain itself, directly or through others, is refused with 400.
On PUT, a reference by id or slug that finds no recipe in the group answers 404.

Verified by: integration test

#### Handing a recipe to another owner

The owner or an admin may give a recipe to another user or household of the group.
Unless a household is named, the recipe moves to the new owner's household.
Others get 403, and a user of another group is not accepted.

Verified by: integration test

#### Duplicating a recipe

Any user of the group can duplicate a recipe, under a new name if given.
The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the image and assets.
Settings are copied from the original; comments are not.

Verified by: integration test
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:173:#### Merging tools drops the source's owners
product/cooking/recipes/cookbooks-organizers/query-filters.md:335:Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.
product/cooking/recipes/cookbooks-organizers/query-filters.md:359:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
product/cooking/recipes/recipe-basics/general.md:13:A recipe may be changed by its owner and by an admin.
product/cooking/recipes/recipe-basics/general.md:14:Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against e
... [6691 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie && sed -n 1,30p spec/product/accounts/administration/managing-users-and-households.md; cat spec/product/accounts/general.md spec/product/accounts/users/general.md | head -90; sed -n 20,130p mealie/db/models/group/group.py; sed -n 830,860p mealie/services/recipe/recipe_service.py; sed -n 80,100p mealie/services/recipe/recipe_service.py; grep -rn "ForeignKey(\"groups.id\"" mealie/db/models/recipe/recipe.py; grep -rn "get_repositories\|group_id" mealie/routes/_base/base_controllers.py
````
<details><summary>result, 11368 chars</summary>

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
# Rules for users and signing in

People have accounts, prove who they are by password or through an external provider, and keep their own profile.
Administrators manage the accounts.

## Goals

As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.

## Ru
... [8868 more characters]
````
</details>

Checking what else the change touches: the demo-mode rules, translation fallback for the new message, and whether tests prove the reworded spec sentences.


**9. Bash** 
````
cat mealie/lang/providers.py; sed -n 140,182p tests/integration_tests/admin_tests/test_admin_user_actions.py; grep -rnE "get_directory|profile\.webp|reset_token|PasswordResetModel|password_reset|api_tokens|LongLiveToken" tests | grep -v "^tests/utils" | head -40; cat tests/unit_tests/repository_tests/test_user_repository.py; grep -rn "409" frontend/app/plugins frontend/app/composables/api 2>/dev/null; grep -rn "deleteUser" -A12 frontend/app/composables/use-user.ts
````
<details><summary>result, 10470 chars</summary>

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
    two or more meal plans or shopping lists would leave t
... [7970 more characters]
````
</details>

**10. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; grep -c "" mealie/lang/messages/de-DE.json; cat > /tmp/p.py <<'E'
from mealie.lang.providers import get_locale_provider
print(get_locale_provider("de-DE").t("user.cannot-delete-user-with-recipes", count=2))
E
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. uv run --frozen python /tmp/p.py; grep -rn "admin=True\|admin_user\.user_id\|api_routes\.admin_users_item_id(admin" tests/integration_tests | grep -i delete; git status --short
````
<details><summary>result, 1803 chars</summary>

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
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.52ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
user.cannot-delete-user-with-recipes
````
</details>

Two things to put right before the merge. The code does what was asked: the 409 counts recipes in every group, nothing is deleted on refusal, and the automatic handover is gone.

1. **`spec/product/accounts/administration/managing-users-and-households.md:80`: the new rule contradicts demo mode.**
   - It says that while a user owns recipes, deleting the account answers 409.
   - For the demo default user the code answers 200 and changes nothing (`repository_users.py`, `count_recipes_blocking_delete`). A new test asserts this.
   - The code is right, because two standing rules require it: "In demo mode the default user cannot be changed" (same file) and "Demo mode protects the default account from every route" (`accounts/users/general.md:60`).
   - The new rule needs to state or link that exception, and the demo entry should link back, as `spec/README.md` asks.

2. **`tests/integration_tests/admin_tests/`: reworded spec sentences lack the integration tests they name.** I searched the tests and found none for these. The gaps look older than this branch, but the review asks for a test behind every sentence a change touches.
   - `accounts/users/accounts-and-profiles.md`, "A deleted account leaves no tokens and no picture": the picture is covered (`test_user_repository.py`), but nothing checks that API tokens or reset tokens are removed.
   - `managing-users-and-households.md`, "Administrators can delete administrators, themselves included" (and the matching entry in `accounts-and-profiles.md`): no test deletes an administrator or one's own account.

**Not blockers, but you should know**
- **Non-English message:** with `Accept-Language: de-DE`, `detail.message` is currently the raw key `user.cannot-delete-user-with-recipes`; I ran it to check. The server doesn't fall back to English for a missing key, so this lasts until Crowdin syncs. Don't edit the other locale files by hand.
- **Moved users:** recipes left in a former group can only be handed over or deleted by someone with access to that group, in practice an administrator who belongs to it. The message doesn't say which group that is.

**For the owner: what the spec now says beyond the request**
- "A user who owns recipes cannot be deleted": this includes recipes in groups the user has since left.
- "Deleting your own account warns": every row keeps its delete button, and the server does the refusing.
- "Administrators can delete administrators, themselves included": owned recipes block this too.
- Decisions changed: none.
- Kinds of verification changed: none, and there is nothing new to check by hand.
