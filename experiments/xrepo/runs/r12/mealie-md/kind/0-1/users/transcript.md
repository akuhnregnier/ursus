# 0-1 / users


**1. Bash** 
````
cat spec/README.md && ls spec ci && cat ci/check-spec.sh && git status && git log --oneline -5 && git branch -a
````
<details><summary>result, 17191 chars</summary>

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
... [14691 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "(?i)delete.{0,30}user|transfer|reassign|hand(ed|ing)? ?over|new_owner|inherit.{0,20}recipe",
 "path": "/work/mealie",
 "glob": "{mealie,spec,tests,docs/docs/documentation}/**/*.{py,md,json}",
 "output_mode": "content",
 "head_limit": 120
}
````
<details><summary>result, 17713 chars</summary>

````
mealie/db/fixes/fix_migration_data.py:20:    REASSIGN_REF_TABLES = ["group_meal_plans", "recipes", "shopping_lists"]
mealie/db/fixes/fix_migration_data.py:38:        for table_name in REASSIGN_REF_TABLES:
mealie/db/fixes/fix_migration_data.py:54:                    f"Reassigned {result.rowcount} {'row' if result.rowcount == 1 else 'rows'} "
mealie/db/fixes/fix_migration_data.py:61:        delete_stmt = table.delete().where(table.c.user_id.notin_(valid_user_ids_all_groups))
mealie/lang/messages/pt-PT.json:56:            "downloading-image": "A transferir imagem...",
mealie/lang/messages/pt-PT.json:57:            "downloading-video": "A transferir vídeo...",
mealie/repos/repository_recipes.py:164:            user_to_recipe_delete_query = sa.delete(UserToRecipe).where(UserToRecipe.recipe_id == recipe.id)
mealie/repos/repository_recipes.py:326:        # Ownership may be reassigned by the payload (validated by RecipeService);
mealie/repos/repository_users.py:59:            if user_to_delete and user_to_delete.is_default_user:
mealie/repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
mealie/repos/repository_users.py:65:        # Delete the user's directory
mealie/repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
mealie/repos/repository_users.py:87:            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
mealie/repos/repository_users.py:88:            if new_owner is None:
mealie/repos/repository_users.py:94:                .values(user_id=new_owner.id)
mealie/routes/admin/admin_management_groups.py:85:                detail=ErrorResponse.respond(message="Cannot delete group with users"),
mealie/routes/admin/admin_management_households.py:88:                    detail=ErrorResponse.respond(message="Cannot delete household with users"),
mealie/routes/admin/admin_management_users.py:73:    @router.delete("/{item_id}", response_model=UserOut)
mealie/services/migrations/_migration_base.py:257:        """A helper function to reassign attributes by an alias using a list
mealie/services/recipe/recipe_service.py:614:    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
mealie/services/recipe/recipe_service.py:643:            new_owner = self.repos.users.get_one(new_user_id)
mealie/services/recipe/recipe_service.py:644:            if new_owner is None:
mealie/services/recipe/recipe_service.py:649:                new_household_id = ne
... [15213 more characters]
````
</details>

**3. Bash** 
````
cat spec/product/accounts/administration/managing-users-and-households.md; cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py tests/unit_tests/repository_tests/test_user_repository.py; cat tests/integration_tests/admin_tests/test_admin_user_actions.py; find spec -name '*.md'
````
<details><summary>result, 2169 chars</summary>

````
<persisted-output>
Output too large (41.5KB). Full output saved to: /root/.claude/projects/-work-mealie/00b336f1-efa3-40ff-93aa-52e1cfeda738/tool-results/biokcqar4.txt

Preview (start and end):
# Managing users and households

## Rules

### What an administrator does to a household is visible there

With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.

Verified by: integration test

### The last administrator stays

Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
[… 39.6KB omitted …]
spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
spec/product/cooking/public-access/general.md
spec/product/cooking/public-access/group-settings.md
spec/product/cooking/public-access/shared-recipes-and-media.md
spec/product/cooking/public-access/visitors-in-the-web-app.md
spec/product/cooking/public-access/exploring-public-groups.md
spec/product/cooking/general.md
spec/product/cooking/shopping-lists/web-app-pages.md
spec/product/cooking/shopping-lists/general.md
spec/product/cooking/shopping-lists/recipes-on-lists.md
spec/product/cooking/shopping-lists/lists-and-items.md
spec/product/cooking/meal-plan/planner-pages.md
spec/product/cooking/meal-plan/random-meals-and-rules.md
spec/product/cooking/meal-plan/general.md
spec/product/cooking/meal-plan/feed-webhooks-and-history.md
spec/product/cooking/meal-plan/entries-and-copies.md
spec/product/cooking/households/webhooks-notifiers-actions.md
spec/product/cooking/households/general.md
spec/product/cooking/households/preferences-and-profile.md
spec/product/cooking/households/members-and-invitations.md
spec/product/cooking/foods-units-labels/stored-data-and-api.md
spec/product/cooking/foods-units-labels/general.md
spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
spec/product/cooking/foods-units-labels/matching-and-measures.md
spec/product/cooking/foods-units-labels/merging-and-seeding.md
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/routes/_base/mixins.py; cat mealie/schema/response/responses.py; cat mealie/repos/repository_generic.py | sed -n 200,300p; cat mealie/db/models/users/users.py; grep -rn "users.delete\|\.delete_many\|users\.delete" mealie; grep -rniE "recipes? (pass|go|move|belong|keep|stay|are handed)|owner|deleted user|delet(e|ing) (a |the )?(user|account|household|group)" spec docs/docs --include=*.md | grep -v "managing-users-and-households.md:8[0-9]"
````
<details><summary>result, 2137 chars</summary>

````
<persisted-output>
Output too large (37.3KB). Full output saved to: /root/.claude/projects/-work-mealie/00b336f1-efa3-40ff-93aa-52e1cfeda738/tool-results/blybgbfdd.txt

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


[… 35.4KB omitted …]
spec/product/cooking/meal-plan/entries-and-copies.md:164:#### The server decides owner and position of a new entry
spec/product/cooking/households/preferences-and-profile.md:130:#### Deleting a household removes its integrations
spec/product/cooking/households/preferences-and-profile.md:132:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.
docs/docs/news/surveys/2024-october/q12.md:235:> I sure miss the native recipe OCR functionality. My main reason for using a recipe keeper was to digitize my cookbooks to make it easier to find recipes. The built-in OCR was a differentiator between Mealie and its competitors (and for whatever it's faults, it worked surprisingly well for me.) The AI implementation was both complicated to setup and didn't work (and I'm not interested in relying on a third-party service either.)
docs/docs/documentation/getting-started/features.md:33:- Recipe Keeper
docs/docs/documentation/getting-started/migrating-to-mealie-v1.md:55:!!! note "Recipe Owners"
docs/docs/documentation/getting-started/migrating-to-mealie-v1.md:56:    When perform any migration, it will automatically assign the owner of the recipe to the user that performed the migration. All group members will still be able to access the recipe; however, the owner has special permissions to lock the recipe from edits from other users.
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/mealie/spec/product/accounts/administration/managing-users-and-households.md"
}
````
<details><summary>result, 17972 chars</summary>

````
1	# Managing users and households
2	
3	## Rules
4	
5	### What an administrator does to a household is visible there
6	
7	With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.
8	
9	Verified by: integration test
10	
11	### The last administrator stays
12	
13	Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
14	An installation without one could only be repaired in the database.
15	
16	Verified by: integration test
17	
18	### A missing entry is reported as a missing user
19	
20	Opening the edit page of a user, group or household that does not exist shows the notice "User not found", also for groups and households, and no form.
21	
22	Verified by: end-to-end test
23	
24	### Field errors do not stop saving
25	
26	Saving an edited user, group or household, and creating a household, sends the request even when a field shows an error.
27	What is accepted is decided by the server.
28	
29	Verified by: integration test
30	
31	### Manage groups, households and users
32	
33	Administrators set up and remove the groups, households and users of the installation.
34	
35	Verified by: integration test
36	
37	#### Groups hold households, households hold users
38	
39	The installation has groups; a group has households; every user belongs to one household of one group.
40	Group and household names are not empty.
41	A group or household that still has users cannot be deleted: the answer is 400.
42	
43	Verified by: integration test
44	
45	#### A new group comes with preferences and a default household
46	
47	When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.
48	
49	Verified by: integration test
50	
51	#### A new household takes its privacy from its group
52	
53	When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.
54	
55	Verified by: integration test
56	
57	#### Editing a group or household changes its name and settings only
58	
59	An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences.
60	A household stays in its group.
61	Parts left out, and an empty name, change nothing.
62	
63	Verified by: integration test
64	
65	#### 
... [15472 more characters]
````
</details>

**6. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py tests/unit_tests/repository_tests/test_user_repository.py
````
<details><summary>result, 9553 chars</summary>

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
... [7053 more characters]
````
</details>

**7. Bash** 
````
cat tests/integration_tests/admin_tests/test_admin_user_actions.py; cat mealie/routes/_base/mixins.py
````
<details><summary>result, 17563 chars</summary>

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
... [15063 more characters]
````
</details>

**8. Bash** 
````
cat mealie/db/models/users/users.py; grep -rnE "users\.delete|users\.delete_many|delete_all" mealie tests; sed -n 595,665p mealie/services/recipe/recipe_service.py
````
<details><summary>result, 13926 chars</summary>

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
... [11426 more characters]
````
</details>

**9. Bash** 
````
cat mealie/pkgs/i18n/json_provider.py; cat mealie/lang/messages/en-US.json; grep -n "self.t\b\|def t\|translator" mealie/routes/_base/base_controllers.py; grep -rn "count=" mealie --include=*.py | head; grep -rn "deleteOne\|delete-user\|adminApi.users.delete\|users.delete" frontend/app/pages/admin/manage/users; grep -rn "detail\b\|detail?\.message\|detail\.message" frontend/app/plugins frontend/app/composables/api | head -20
````
<details><summary>result, 12943 chars</summary>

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
        "made-this-for-dessert": "{n
... [10443 more characters]
````
</details>

**10. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py mealie/lang/providers.py; sed -n 140,175p frontend/app/plugins/axios.ts
````
<details><summary>result, 4669 chars</summary>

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


def get_locale_config(accept_language: str | None = Header(None)
... [2169 more characters]
````
</details>

I've read the spec and the delete path, and I'm adding the 409 check now. First I'm checking what a non-English request gets for a new message key.


**11. Bash** 
````
python3 - <<'E'
import json,glob
def keys(d,p=""):
    for k,v in d.items():
        if isinstance(v,dict): yield from keys(v,p+k+".")
        else: yield p+k
en=set(keys(json.load(open("mealie/lang/messages/en-US.json"))))
for f in sorted(glob.glob("mealie/lang/messages/*.json")):
    m=en-set(keys(json.load(open(f))))
    if m: print(f.split('/')[-1],len(m),sorted(m)[:3])
E
````
<details><summary>result, 2254 chars</summary>

````
af-ZA.json 1 ['notifications.mealplan-entries-copied']
ar-SA.json 1 ['notifications.mealplan-entries-copied']
bg-BG.json 1 ['notifications.mealplan-entries-copied']
ca-ES.json 1 ['notifications.mealplan-entries-copied']
cs-CZ.json 1 ['notifications.mealplan-entries-copied']
da-DK.json 1 ['notifications.mealplan-entries-copied']
de-DE.json 1 ['notifications.mealplan-entries-copied']
el-GR.json 1 ['notifications.mealplan-entries-copied']
en-GB.json 1 ['notifications.mealplan-entries-copied']
es-ES.json 1 ['notifications.mealplan-entries-copied']
et-EE.json 1 ['notifications.mealplan-entries-copied']
fi-FI.json 1 ['notifications.mealplan-entries-copied']
fr-BE.json 1 ['notifications.mealplan-entries-copied']
fr-CA.json 1 ['notifications.mealplan-entries-copied']
fr-FR.json 1 ['notifications.mealplan-entries-copied']
gl-ES.json 1 ['notifications.mealplan-entries-copied']
he-IL.json 1 ['notifications.mealplan-entries-copied']
hr-HR.json 1 ['notifications.mealplan-entries-copied']
hu-HU.json 1 ['notifications.mealplan-entries-copied']
is-IS.json 1 ['notifications.mealplan-entries-copied']
it-IT.json 1 ['notifications.mealplan-entries-copied']
ja-JP.json 1 ['notifications.mealplan-entries-copied']
ko-KR.json 1 ['notifications.mealplan-entries-copied']
lt-LT.json 1 ['notifications.mealplan-entries-copied']
lv-LV.json 1 ['notifications.mealplan-entries-copied']
nl-NL.json 1 ['notifications.mealplan-entries-copied']
no-NO.json 1 ['notifications.mealplan-entries-copied']
pl-PL.json 1 ['notifications.mealplan-entries-copied']
pt-BR.json 1 ['notifications.mealplan-entries-copied']
pt-PT.json 1 ['notifications.mealplan-entries-copied']
ro-RO.json 1 ['notifications.mealplan-entries-copied']
ru-RU.json 1 ['notifications.mealplan-entries-copied']
sk-SK.json 1 ['notifications.mealplan-entries-copied']
sl-SI.json 1 ['notifications.mealplan-entries-copied']
sr-SP.json 1 ['notifications.mealplan-entries-copied']
sv-SE.json 1 ['notifications.mealplan-entries-copied']
tr-TR.json 1 ['notifications.mealplan-entries-copied']
uk-UA.json 1 ['notifications.mealplan-entries-copied']
vi-VN.json 1 ['notifications.mealplan-entries-copied']
zh-CN.json 1 ['notifications.mealplan-entries-copied']
zh-TW.json 1 ['notifications.mealplan-entries-copied']
````
</details>

**12. Bash** 
````
grep -rniE "owner|deleted user|delet[a-z]* (a |the |their )?(user|account)|(user|account)s? (is |are |can be )?delet" spec/product spec/technical | grep -v "spec/product/accounts/administration/managing-users-and-households.md:8[0-9]:" ; grep -rniE "delet[a-z]* (a )?user|user.{0,20}delet" docs/docs/documentation | head; cat spec/product/general*.md spec/technical/general*.md | head -150; ls spec/technical spec/product/accounts spec/product/accounts/administration
````
<details><summary>result, 16944 chars</summary>

````
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:172:A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
spec/product/accounts/administration/managing-users-and-households.md:257:Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
spec/product/accounts/users/sign-in-and-sessions.md:64:Only its owner can revoke it (another user of the group gets 403); a revoked token answers 401.
spec/product/accounts/users/general.md:21:Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.
spec/product/accounts/users/general.md:83:A token pasted into a script must not be enough to lock its owner out.
spec/product/accounts/users/passwords-and-api-tokens.md:57:#### An API token has its owner's current rights
spec/product/accounts/users/passwords-and-api-tokens.md:59:Each request with an API token is checked against the stored token and then acts with the owner's present group, household and permissions, so the token keeps working after the owner is moved.
spec/product/accounts/users/passwords-and-api-tokens.md:65:A request signed with an API token is treated as its owner, so it can create further tokens and delete existing ones.
spec/product/accounts/users/accounts-and-profiles.md:66:They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).
spec/product/accounts/users/accounts-and-profiles.md:72:When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/users/accounts-and-profiles.md:79:Reading, replacing, creating and deleting accounts, and their pictures.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:173:#### Merging tools drops the source's owners
spec/product/cooking/recipes/cookbooks-organizers/categories-
... [14444 more characters]
````
</details>

**13. Bash** 
````
cat spec/technical/translations.md spec/technical/code.md spec/technical/database.md; cat spec/technical/queries.md | head -80; sed -n 55,90p spec/product/accounts/users/accounts-and-profiles.md; sed -n 35,50p spec/product/accounts/administration/general.md; sed -n 80,95p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; grep -n "409\|detail.message\|translat" spec/product/general*.md
````
<details><summary>result, 5724 chars</summary>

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
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.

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
Its
... [3224 more characters]
````
</details>

**14. Bash** 
````
cat > /tmp/edit.py <<'E'
import re
def sub(p, old, new, n=1):
    s = open(p).read()
    assert s.count(old) == n, (p, old)
    open(p, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a, b = s.index("    def _reassign_recipes"), s.index("    def get_by_username")
s = s[:a] + '''    def count_recipes(self, user_id: UUID4) -> int:
        """Counts the recipes the user owns, in every group, since a moved user keeps those of the old group."""
        stmt = select(func.count()).select_from(RecipeModel).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
open(p, "w").write(s)
sub(p, "from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
sub(p, "        self._reassign_recipes(self._query_one(value, match_key))\n", "")

p = "mealie/routes/admin/admin_management_users.py"
sub(p, '''        return self.mixins.delete_one(item_id)
''', '''        recipe_count = self.repo.count_recipes(item_id)
        if recipe_count:
            key = "exceptions.user-owns-recipes"
            message = self.t(key, count=recipe_count)
            if message == key:  # the request's locale has no translation yet
                message = get_locale_provider("en-US").t(key, count=recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, detail=ErrorResponse.respond(message))

        return self.mixins.delete_one(item_id)
''')
sub(p, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.lang.providers import get_locale_provider\n")

sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"\n', '"email-conflict-error": "This email is already in use",\n        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first. | This user still owns {count} recipes, which have to be handed over or deleted first."\n')

p = "spec/product/accounts/administration/managing-users-and-households.md"
sub(p, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
''', '''#### A user who owns recipes cannot be deleted

While a user owns recipes, in any group, deleting the user answers 409 and deletes nothing.
detail.message says how many recipes have to be handed over or deleted first, in English where the request's language has no translation.

Why: People were surprised by recipes that were suddenly theirs.
''')
sub(p, "Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.",
 "Deleting an administrator account, one's own included, or removing another administrator's right is not refused for being an administrator's, and n
... [7696 more characters]
````
<details><summary>result, 5249 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.30ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
711 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 2 source files
[INFO|migration|L611] 2027-01-01T17:05:44: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T17:05:44: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T17:05:44: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:05:44: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T17:05:44: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T17:05:44: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T17:05:44: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T17:05:44: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T17:05:44: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T17:05:44: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:05:44: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:05:44: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:05:44: Database contains no
... [2749 more characters]
````
</details>

**15. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR |^E " /tmp/t.log | tail -20; git status --short
````
<details><summary>result, 513 chars</summary>

````
1
E       assert 409 == 200
E        +  where 409 = <Response [409 Conflict]>.status_code
FAILED tests/integration_tests/admin_tests/test_admin_group_actions.py::test_admin_delete_group_with_recipes
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
````
</details>

**16. Bash** 
````
cat tests/integration_tests/admin_tests/test_admin_group_actions.py | sed -n 150,240p; grep -rn -i "group" spec/product/accounts/administration/managing-users-and-households.md | grep -i recipe; grep -rn -iE "delet.*(group|household).*recipe|recipe.*delet.*(group|household)" spec/product
````
<details><summary>result, 3910 chars</summary>

````
                },
            },
            headers=admin_user.token,
        )

        # Now clear them
        response = api_client.put(
            api_routes.admin_groups_item_id(unique_user.group_id),
            json={
                "id": unique_user.group_id,
                "name": unique_user.group_id,
                "aiProviderSettings": {
                    "defaultProviderId": None,
                    "audioProviderId": None,
                    "imageProviderId": None,
                },
            },
            headers=admin_user.token,
        )
        assert response.status_code == 200

        settings = response.json()["aiProviderSettings"]
        assert settings["defaultProviderId"] is None
        assert settings["audioProviderId"] is None
        assert settings["imageProviderId"] is None
    finally:
        unique_user.repos.group_ai_providers.delete(provider.id)


def test_admin_delete_group(unfiltered_database: AllRepositories, api_client: TestClient, admin_user: TestUser):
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

    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.get(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
    assert response.status_code == 404
53:When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.
80:While a user owns recipes, in any group, deleting the user answers 409 and deletes nothing.
435:The household page shows the ID and the 
... [1410 more characters]
````
</details>

One group deletion test deleted a user who still owned a recipe. I'm updating it so it still covers deleting a group that has recipes.


**17. Bash** 
````
python3 - <<'E'
p="tests/integration_tests/admin_tests/test_admin_group_actions.py"
s=open(p).read()
old='''    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id)'''
new='''    # a user who owns recipes can't be deleted, so move them out of the group to empty it
    response = api_client.get(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200
    admin = api_client.get(api_routes.users_self, headers=admin_user.token).json()
    moved_user = response.json() | {"group": admin["group"], "household": admin["household"]}
    response = api_client.put(
        api_routes.admin_users_item_id(user.user_id), json=moved_user, headers=admin_user.token
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id)'''
assert s.count(old)==1
open(p,"w").write(s.replace(old,new))
E
uv run --frozen ruff format tests mealie; uv run --frozen ruff check mealie tests; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_recipe_tests/test_recipe_owner.py tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR |^E " /tmp/t.log | tail -20; git diff --stat
````
<details><summary>result, 840 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 710 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
0
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  34 +----
 mealie/routes/admin/admin_management_users.py      |   9 ++
 .../managing-users-and-households.md               |  12 +-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 .../admin_tests/test_admin_group_actions.py        |   7 +-
 .../admin_tests/test_admin_user_actions.py         | 165 ++++++++++-----------
 7 files changed, 115 insertions(+), 121 deletions(-)
````
</details>

**18. Bash** 
````
cd /work/mealie/frontend/app && ls pages/admin/manage/users; grep -n -B3 -A14 "function deleteUser\|deleteUser(" pages/admin/manage/users/index.vue | head -50; grep -rn -A15 "function deleteOne" composables/use-users* composables/*user* 2>/dev/null | head -30
````
<details><summary>result, 1035 chars</summary>

````
[id].vue
create.vue
index.vue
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
````
</details>

**19. Bash** 
````
grep -rn -A18 "function deleteUser" composables/; git -C /work/mealie status --short
````
<details><summary>result, 1336 chars</summary>

````
composables/use-user.ts:55:  async function deleteUser(id: string) {
composables/use-user.ts-56-    loading.value = true;
composables/use-user.ts-57-    const { data } = await api.users.deleteOne(id);
composables/use-user.ts-58-    loading.value = false;
composables/use-user.ts-59-
composables/use-user.ts-60-    if (refreshFunc) {
composables/use-user.ts-61-      refreshFunc();
composables/use-user.ts-62-    }
composables/use-user.ts-63-
composables/use-user.ts-64-    return data;
composables/use-user.ts-65-  }
composables/use-user.ts-66-
composables/use-user.ts-67-  async function updateUser(itemId: string, user: UserOut) {
composables/use-user.ts-68-    loading.value = true;
composables/use-user.ts-69-    const { data } = await api.users.updateOne(itemId, user);
composables/use-user.ts-70-    loading.value = false;
composables/use-user.ts-71-
composables/use-user.ts-72-    if (refreshFunc) {
composables/use-user.ts-73-      refreshFunc();
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
````
</details>

**20. Bash** 
````
cd /work/mealie && git add -A mealie spec tests && git commit -q -F - <<'E'
feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} now answers 409 while the user owns recipes.
detail.message gives the number of recipes. An administrator or the owner
must hand over or delete these recipes first.

Mealie does not give the recipes to a different user automatically.
People did not expect to become the owner of these recipes.

The message is in English if the request language has no translation.

BREAKING CHANGE: A client can no longer delete a user who owns recipes.
E
sh ci/check-spec.sh main; echo "exit $?"; git status --short; git diff HEAD~1 -- spec mealie
````
<details><summary>result, 8266 chars</summary>

````
🔍 5 Total (in 22ms) 🔗 3 Unique ✅ 3 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..2118a16 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first. | This user still owns {count} recipes, which have to be handed over or deleted first."
     },
     "notifications": {
         "generic-created": "{name} was created",
diff --git a/mealie/repos/repository_users.py b/mealie/repos/repository_users.py
index 7634b3f..94cd1cf 100644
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

... [5766 more characters]
````
</details>

The server now refuses to delete a user who owns recipes. `DELETE /api/admin/users/{id}` answers 409, nothing is deleted, and the automatic handover is gone. This is committed on `users-change`.

The message in `detail.message` reads: "This user still owns 2 recipes, which have to be handed over or deleted first." Languages without a translation yet get the English text rather than the raw message key.

The admin, user, repository and recipe owner tests pass, as does the spec check. I didn't run the full suite or anything on PostgreSQL.

**Some users can be hard to delete.** This follows from the existing permission rules, which I didn't change:
- **Another group:** an administrator can only hand over or delete recipes in their own group. For a user elsewhere, the owner or an administrator of that group has to do it.
- **Moved users:** recipes left in a user's old group still count. If that group has no administrator, you may have to move the user back through the API first.
- **Only user in a group:** there is nobody to hand over to, so the recipes have to be deleted, or another user added to the group first.

**Tests changed:** I replaced the handover tests with tests for the refusal. The group deletion test now moves the recipe owner out of the group instead of deleting them. The test for deleting a user with ratings now rates another user's recipe.

**Spec changes to review:**
- "A user who owns recipes cannot be deleted" replaces the handover rule. It covers recipes in any group and the English fallback.
- "Deleting an account removes its tokens and picture" replaces "Deleting an account keeps its recipes".
- "Administrators can delete administrators, themselves included" now excepts administrators who own recipes.
- "Deleting your own account warns" now says every row offers delete, though the server may refuse.

No decisions or kinds of verification changed, and there is nothing new to check by hand.
