# 0-1 / users


**1. Bash** 
````
cat spec/README.md && git status && git log --oneline | head -5 && ls spec spec/* ci && cat ci/check-spec.sh
````
<details><summary>result, 17611 chars</summary>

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
... [15111 more characters]
````
</details>

**2. Bash** 
````
cat mealie/routes/admin/admin_management_users.py; grep -rniE "delete.*user|user.*delet|reassign|transfer|hand(ed|ing)? over" mealie --include=*.py | grep -v alembic/versions | head -60; grep -rniE "delet.*user|user.*delet|hand(ed|s)? over|reassign|passes? to" spec docs/docs tests --include=*.md --include=*.py | head -60
````
<details><summary>result, 17225 chars</summary>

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
... [14725 more characters]
````
</details>

**3. Bash** 
````
cat mealie/repos/repository_users.py mealie/repos/repository_generic.py | head -220; cat mealie/routes/_base/mixins.py; cat mealie/schema/response/responses.py; cat spec/product/general.md spec/technical/code.md spec/technical/translations.md spec/technical/database.md spec/technical/queries.md spec/technical/stored-data.md; ls spec/product/accounts spec/product/accounts/*
````
<details><summary>result, 2135 chars</summary>

````
<persisted-output>
Output too large (34.6KB). Full output saved to: /root/.claude/projects/-work-mealie/21f06818-ef2b-4dfa-bbf8-88dfa8df9f4a/tool-results/bgzeiaxav.txt

Preview (start and end):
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


[… 32.7KB omitted …]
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
spec/product/accounts/general.md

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
</persisted-output>
````
</details>

**4. Bash** 
````
cat spec/product/accounts/administration/general.md spec/product/accounts/administration/managing-users-and-households.md; cat spec/product/accounts/general*.md; sed -n 55,100p spec/product/accounts/users/accounts-and-profiles.md
````
<details><summary>result, 21690 chars</summary>

````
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

When an answer of the server carries a message, such as the number of images cleaned or why a user could not be created, the web app shows it as a notice.
A notice that the page itself raises right afterwards takes its place.

Verified by: end-to-end test

### Deleting from a list asks first

Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.

Verified by: end-to-end test

### Admin tables show everything at once

The tables of users, groups, households and backups have no paging and no search field.
All rows are on one page, ordered by clicking column headings where a column allows it.

Verified by: end-to-end test

### Only administrators administer, across all groups and households

Everything under /api/admin, whatever is added there later, is for administrators only: a signed-in user who is not one gets 403.
An administrator's requests there are not limited to their own group or household.

Verified by: integration test
# Managing users and households

## Rules

### What an administrator does to a household is visible there

With every new call by which an adm
... [19190 more characters]
````
</details>

**5. Bash** 
````
grep -rnE "users\.delete|admin_users_item_id|users_item_id|_reassign_recipes" tests mealie dev --include=*.py; grep -rniE "recipe.*(owner|user_id)|owner.*recipe" spec --include=*.md | head -60; ls mealie/lang/messages/en-US.json; cat mealie/lang/messages/en-US.json; grep -n "class User\b" -A90 mealie/db/models/users/users.py
````
<details><summary>result, 21971 chars</summary>

````
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:33:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:82:        api_routes.admin_users_item_id(update_data["id"]), headers=admin_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:104:        api_routes.admin_users_item_id(g2_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:118:        api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token, json=user_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:133:        api_routes.admin_users_item_id(unique_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:140:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:162:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:178:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:233:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:278:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:312:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:334:    response = api_client.get(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:338:    response = api_client.put(api_routes.admin_users_item_id(deleted_user_id), json=user, headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:344:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integrat
... [19471 more characters]
````
</details>

**6. Bash** 
````
cat mealie/repos/repository_users.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 135,360p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 180,215p tests/integration_tests/admin_tests/test_admin_group_actions.py; sed -n 370,400p tests/fixtures/fixture_users.py
````
<details><summary>result, 18007 chars</summary>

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
... [15507 more characters]
````
</details>

**7. Bash** 
````
cat mealie/routes/_base/mixins.py; cat mealie/schema/response/responses.py; grep -n "def delete\b" -A45 mealie/repos/repository_generic.py; cat spec/product/general.md spec/technical/code.md spec/technical/translations.md spec/technical/database.md
````
<details><summary>result, 27072 chars</summary>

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
       
... [24572 more characters]
````
</details>

**8. Bash** 
````
cat spec/product/cooking/recipes/comments-ratings-sharing/general.md | sed -n 150,200p; sed -n 80,135p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; grep -rn "def t(\|local_provider\|self\.t(\|translator" mealie/repos mealie/routes/_base | head; grep -rnE "\.users\.delete|delete_one\(" mealie/routes mealie/services | grep -i user
````
<details><summary>result, 5415 chars</summary>

````
### What is added to a recipe reaches across the households of its group

Comments, timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group.
A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.

Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

Verified by: integration test

### Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments, timeline events, ratings and favourite marks.

Verified by: integration test

### What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

Verified by: integration test

#### Deleting a recipe removes its additions

Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.

Verified by: integration test

#### Deleting a user removes their additions

Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
Share links remain, since they record no creator.

Verified by: integration test

#### Averages are not recalculated on user deletion

After a user is deleted, the recipes they rated keep the old average until another rating record of the recipe is added or changed.

Verified by: integration test

#### A copy starts without history

Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.

Verified by: integration test

#### Daily removal of expired links

Once a day every share link whose expiry has passed is deleted, in all groups, without notification.
An ingredient may refer to another recipe of the group.
A change that would make a recipe contain itself, directly or through others, is refused with 400.
On PUT, a reference by id or slug that finds no recipe in the group answers 404.

Verified by: integration test

#### Handing a recipe to another owner

The owner or an admin may give a recipe to another user or household of the group.
Unless a household is named, the recipe moves to the new owner's household.
Othe
... [2915 more characters]
````
</details>

**9. Bash** 
````
cat mealie/pkgs/i18n/json_provider.py; sed -n 25,60p mealie/routes/_base/base_controllers.py; sed -n 135,165p mealie/routes/_base/base_controllers.py; grep -n "def count_all" mealie/repos/*.py; grep -rn "mealplan-entries-copied" mealie; grep -rn "detail?*\.message\|detail\.message" frontend/app --include=*.ts | head
````
<details><summary>result, 4760 chars</summary>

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
    _settings: AppSettings | None = N
... [2260 more characters]
````
</details>

**10. Bash** 
````
cat mealie/lang/providers.py mealie/pkgs/i18n/provider_factory.py 2>/dev/null; ls mealie/pkgs/i18n; sed -n 25,60p frontend/app/plugins/axios.ts
````
<details><summary>result, 4339 chars</summary>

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
... [1839 more characters]
````
</details>

**11. Bash** 
````
cat > /tmp/edit.py <<'EOF'
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, (p, old)
    open(p, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
s = s[:a] + '''    def count_owned_recipes(self, user_id: UUID4) -> int:
        """Counts the recipes the user owns in any group, as a user who changed groups keeps the old ones"""
        stmt = select(func.count(RecipeModel.id)).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
open(p, "w").write(s)
sub(p, "        self._reassign_recipes(self._query_one(value, match_key))\n", "")
sub(p, "from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")

p = "mealie/routes/admin/admin_management_users.py"
sub(p, '''    def delete_one(self, item_id: UUID4):
''', '''    def delete_one(self, item_id: UUID4):
        if recipe_count := self.repo.count_owned_recipes(item_id):
            key = "exceptions.user-owns-recipes"
            message = self.t(key, count=recipe_count)
            if message == key:  # not translated yet
                message = get_locale_provider("en-US").t(key, count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message=message))

''')
sub(p, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.lang.providers import get_locale_provider\n")

sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"', '''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe. Hand it over to another user or delete it before deleting the user. | This user still owns {count} recipes. Hand them over to another user or delete them before deleting the user."''')

d = "spec/product/accounts/administration/managing-users-and-households.md"
sub(d, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
''', '''#### A user who owns recipes cannot be deleted

While a user owns recipes, in any group, deleting that user is answered with 409, and nothing is deleted or handed over.
detail.message says how many recipes have to be [handed over](../../cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner) or deleted first, in English where the requested language has no such text yet.
''')
sub(d, "Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.",
"Deleting an administrator account, one's own included, or removing another administrator's right is not refu
... [8942 more characters]
````
<details><summary>result, 5642 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
2 files reformatted, 710 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.29ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
[INFO|migration|L611] 2027-01-01T18:48:39: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T18:48:39: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T18:48:39: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T18:48:39: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T18:48:39: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T18:48:39: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T18:48:39: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T18:48:39: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T18:48:39: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T18:48:39: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|mi
... [3142 more characters]
````
</details>

**12. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/admin_tests/test_admin_group_actions.py tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests/test_user_crud.py > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^E |^ERROR" /tmp/t.log | tail -30; git status --short; git diff tests/integration_tests/admin_tests/test_admin_group_actions.py
````
<details><summary>result, 1693 chars</summary>

````
0
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
diff --git a/tests/integration_tests/admin_tests/test_admin_group_actions.py b/tests/integration_tests/admin_tests/test_admin_group_actions.py
index 2afee51..ec8417c 100644
--- a/tests/integration_tests/admin_tests/test_admin_group_actions.py
+++ b/tests/integration_tests/admin_tests/test_admin_group_actions.py
@@ -192,7 +192,11 @@ def test_admin_delete_group_with_recipes(session: Session, api_client: TestClien
     response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
     assert response.status_code == 201
 
-    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
+    # the user moves to another group, their recipe stays behind in a group without users
+    response = api_client.get(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
+    admin = api_client.get(api_routes.users_self, headers=admin_user.token).json()
+    moved_user = response.json() | {"group": admin["group"], "household": admin["household"]}
+    response = api_client.put(api_routes.admin_users_item_id(user.user_id), json=moved_user, headers=admin_user.token)
     assert response.status_code == 200
 
     response = api_client.delete(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
````
</details>

**13. Bash** 
````
tail -4 /tmp/t.log; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py 2>&1 | tail -5; git add -A && git commit -qm "fix!: refuse to delete a user who owns recipes

Deleting a user no longer hands their recipes to somebody else; people
were surprised by recipes that were suddenly theirs. The admin call now
answers 409 with the number of recipes to hand over or delete first.
````
<details><summary>result, 926 chars</summary>

````
[INFO|migration|L611] 2027-01-01T18:49:13: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T18:49:13: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T18:49:13: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T18:49:13: Generating Default User
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
Success: no issues found in 2 source files
🔍 6 Total (in 8ms) 🔗 4 Unique ✅ 4 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
spec check 0
````
</details>

Checking one edge case before I report: a user whose old group, with their recipes still in it, has since been deleted.


**14. Bash** 
````
cat mealie/db/models/group/group.py | sed -n 35,130p; grep -n "def delete_one" -B3 -A25 mealie/routes/admin/admin_management_groups.py
cat > tests/integration_tests/admin_tests/test_tmp_probe.py <<'EOF'
from sqlalchemy import text

from mealie.db.db_setup import session_context
from tests.utils import api_routes, random_string
from tests.utils.fixture_schemas import TestUser


def test_probe(api_client, admin_user: TestUser, unique_user_fn_scoped: TestUser):
    user = unique_user_fn_scoped
    assert api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token).status_code == 201
    url = api_routes.admin_users_item_id(user.user_id)
    admin = api_client.get(api_routes.users_self, headers=admin_user.token).json()
    moved = api_client.get(url, headers=admin_user.token).json() | {"group": admin["group"], "household": admin["household"]}
    assert api_client.put(url, json=moved, headers=admin_user.token).status_code == 200
    r = api_client.delete(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
    print("GROUP", r.status_code)
    with session_context() as s:
        print("LEFT", s.execute(text("select count(*) from recipes where user_id=:u"), {"u": user.user_id.replace("-", "") if isinstance(user.user_id, str) else user.user_id.hex}).scalar())
    r = api_client.delete(url, headers=admin_user.token)
    print("USER", r.status_code, r.json().get("detail"))
EOF
uv run --frozen pytest -q -s -p no:logging tests/integration_tests/admin_tests/test_tmp_probe.py 2>&1 | grep -E "^(GROUP|LEFT|USER)|Error|passed|failed"; rm tests/integration_tests/admin_tests/test_tmp_probe.py; git status --short
````
<details><summary>result, 3879 chars</summary>

````
    name: FilterableColumn[str] = mapped_column(sa.String, index=True, nullable=False, unique=True)
    slug: FilterableColumn[str | None] = mapped_column(sa.String, index=True, unique=True)
    households: Mapped[list[Household]] = orm.relationship(
        "Household", back_populates="group", cascade="all, delete-orphan"
    )
    users: Mapped[list[User]] = orm.relationship("User", back_populates="group")
    categories: Mapped[list[Category]] = orm.relationship(Category, secondary=group_to_categories, single_parent=True)

    invite_tokens: Mapped[list[GroupInviteToken]] = orm.relationship(
        GroupInviteToken, back_populates="group", cascade="all, delete-orphan"
    )

    # Config
    preferences: Mapped[GroupPreferencesModel] = orm.relationship(
        GroupPreferencesModel,
        back_populates="group",
        uselist=False,
        single_parent=True,
        cascade="all, delete-orphan",
    )
    ai_provider_settings: Mapped[AIProviderSettings] = orm.relationship(
        AIProviderSettings,
        back_populates="group",
        uselist=False,
        single_parent=True,
        cascade="all, delete-orphan",
    )

    # Recipes
    recipes: Mapped[list[RecipeModel]] = orm.relationship(
        "RecipeModel", back_populates="group", cascade="all, delete-orphan"
    )

    # CRUD From Others
    common_args = {
        "back_populates": "group",
        "cascade": "all, delete-orphan",
        "single_parent": True,
    }

    labels: Mapped[list[MultiPurposeLabel]] = orm.relationship(MultiPurposeLabel, **common_args)

    mealplans: Mapped[list[GroupMealPlan]] = orm.relationship(
        GroupMealPlan, order_by="GroupMealPlan.date", **common_args
    )
    webhooks: Mapped[list[GroupWebhooksModel]] = orm.relationship(GroupWebhooksModel, **common_args)
    recipe_actions: Mapped[list[GroupRecipeAction]] = orm.relationship("GroupRecipeAction", **common_args)
    cookbooks: Mapped[list[CookBook]] = orm.relationship(CookBook, **common_args)
    server_tasks: Mapped[list[ServerTaskModel]] = orm.relationship("ServerTaskModel", **common_args)
    data_exports: Mapped[list[GroupDataExportsModel]] = orm.relationship("GroupDataExportsModel", **common_args)
    shopping_lists: Mapped[list[ShoppingList]] = orm.relationship("ShoppingList", **common_args)
    group_reports: Mapped[list[ReportModel]] = orm.relationship("ReportModel", **common_args)
    group_event_notifiers: Mapped[list[GroupEventNotifierModel]] = orm.relationship(
        "GroupEve
... [1379 more characters]
````
</details>

Deleting a user who owns recipes now answers 409 and deletes nothing, and the automatic handing over is gone. It's committed on `users-change`. The four test files covering user and group administration pass, as do ruff, the spec check and mypy on the two changed source files; I didn't run the full suite.

The message reads, for example: "This user still owns 2 recipes. Hand them over to another user or delete them before deleting the user." The web app's existing error handling should show it as a notice, though I only read that code and didn't run it.

**Worth knowing**
- **Users who changed groups:** recipes left in their old group still count. The user can't reach them from the new group, so an admin who belongs to the old group has to hand them over or delete them. If there is none, move the user back first.
- **Only user in a group:** there is nobody to hand over to, so the recipes have to be deleted, or another user created in that group.

**Spec changes you didn't ask for**
- *A user who owns recipes cannot be deleted* (replaces the handing-over rule): the message is in English where a language has no translation yet, so nobody sees a raw text key.
- *Deleting an account removes its tokens and picture* (was *Deleting an account keeps its recipes*): now points to the new rule.
- *Administrators can delete administrators* and *Deleting your own account warns*: both now note that owning recipes blocks deletion.

No decisions or kinds of verification changed, and there is nothing new to check by hand.

**Test changes**
- The tests that checked who received the recipes now hand them over first, and still check what happens to comments, ratings, meal plans and share links.
- The test for deleting a group that still has recipes now moves the user out of the group instead of deleting them.
