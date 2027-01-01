# 0-1 / users


**1. Bash** 
````
cat spec/README.md && ls spec spec/* ci && git status && git log --oneline | head -5
````
<details><summary>result, 10581 chars</summary>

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
... [8081 more characters]
````
</details>

**2. Bash** 
````
grep -rniE "delete.{0,20}user|reassign|transfer|hand(ed|ing)? ?over|new_owner|owns? recipes" mealie spec tests docs/docs --include=*.py --include=*.md --include=*.json -I --exclude-dir=lang | head -80; cat mealie/routes/admin/admin_management_users.py
````
<details><summary>result, 14839 chars</summary>

````
mealie/services/user_services/password_reset_service.py:33:        self._delete_user_tokens(user.id)
mealie/services/user_services/password_reset_service.py:42:    def _delete_user_tokens(self, user_id: UUID4) -> None:
mealie/services/user_services/password_reset_service.py:88:        self._delete_user_tokens(user.id)
mealie/services/recipe/recipe_service.py:662:    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
mealie/services/recipe/recipe_service.py:691:            new_owner = self.repos.users.get_one(new_user_id)
mealie/services/recipe/recipe_service.py:692:            if new_owner is None:
mealie/services/recipe/recipe_service.py:697:                new_household_id = new_owner.household_id
mealie/services/recipe/recipe_service.py:783:        update_data = self._validate_reassignment(recipe, update_data)
mealie/services/recipe/recipe_service.py:813:        patch_data = self._validate_reassignment(recipe, patch_data)
mealie/services/migrations/_migration_base.py:257:        """A helper function to reassign attributes by an alias using a list
mealie/repos/repository_recipes.py:164:            user_to_recipe_delete_query = sa.delete(UserToRecipe).where(UserToRecipe.recipe_id == recipe.id)
mealie/repos/repository_recipes.py:326:        # Ownership may be reassigned by the payload (validated by RecipeService);
mealie/repos/repository_users.py:59:            if user_to_delete and user_to_delete.is_default_user:
mealie/repos/repository_users.py:63:        self._reassign_recipes(self._query_one(value, match_key))
mealie/repos/repository_users.py:65:        # Delete the user's directory
mealie/repos/repository_users.py:69:    def _reassign_recipes(self, user: User) -> None:
mealie/repos/repository_users.py:87:            new_owner = self.session.execute(owner_stmt).scalars().one_or_none()
mealie/repos/repository_users.py:88:            if new_owner is None:
mealie/repos/repository_users.py:94:                .values(user_id=new_owner.id)
mealie/db/fixes/fix_migration_data.py:20:    REASSIGN_REF_TABLES = ["group_meal_plans", "recipes", "shopping_lists"]
mealie/db/fixes/fix_migration_data.py:38:        for table_name in REASSIGN_REF_TABLES:
mealie/db/fixes/fix_migration_data.py:54:                    f"Reassigned {result.rowcount} {'row' if result.rowcount == 1 else 'rows'} "
mealie/db/fixes/fix_migration_data.py:61:        delete_stmt = table.delete().where(table.c.user_id.notin_(valid_user_ids_all_groups))
mealie/rou
... [12339 more characters]
````
</details>

**3. Bash** 
````
cat spec/product/general.md spec/product/accounts/general*.md spec/product/accounts/administration/general*.md; cat spec/product/accounts/administration/managing-users-and-households.md; cat spec/technical/{database,stored-data,translations,code,queries,web-app}.md
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (40.4KB). Full output saved to: /root/.claude/projects/-work-mealie/0d8e3e47-5d78-45f3-869c-9b6e4faeddca/tool-results/b6dnd1s13.txt

Preview (start and end):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
[… 38.6KB omitted …]
Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

### Randomize adds the new meal before it removes the old one

The new random entry is created first, so a failure does not lose the current entry.

### Recipe filtering has one list of fields

Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
Why: A field added once shows up everywhere.
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/_base/mixins.py; sed -n 120,420p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 170,230p tests/integration_tests/admin_tests/test_admin_group_actions.py; cat ci/check-spec.sh
````
<details><summary>result, 29257 chars</summary>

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
... [26757 more characters]
````
</details>

**5. Bash** 
````
cat mealie/lang/providers.py; ls mealie/lang/messages | head; cat mealie/lang/messages/en-US.json; grep -rn "users.delete\|repo.delete(\|\.delete_all\|admin_users_item_id" mealie tests | grep -i user | head -30; grep -rniE "recipe" spec/product/accounts spec/technical/database.md spec/technical/stored-data.md | grep -iE "delet|owner|owns|belongs"
````
<details><summary>result, 15474 chars</summary>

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
af-ZA.json
ar-SA.json
bg-BG.json
ca-ES.json
cs-CZ.json
da-DK.json
de-DE.json
el-GR.json
en-GB.json
en-US.json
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
        "recipe-image-deleted": "Recipe image d
... [12974 more characters]
````
</details>

**6. Bash** 
````
sed -n 1,200p spec/product/general.md
````
<details><summary>result, 8278 chars</summary>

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
... [5778 more characters]
````
</details>

**7. Bash** 
````
sed -n 1,200p spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 7782 chars</summary>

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
... [5282 more characters]
````
</details>

**8. Bash** 
````
sed -n 1,140p spec/product/accounts/users/accounts-and-profiles.md; ls spec/product spec/product/accounts spec/product/accounts/*; cat spec/product/accounts/general*.md spec/product/accounts/*/general*.md
````
<details><summary>result, 13002 chars</summary>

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
... [10502 more characters]
````
</details>

**9. Bash** 
````
sed -n 400,460p spec/product/accounts/administration/managing-users-and-households.md; cat spec/technical/{database,stored-data,translations,code}.md; grep -rnE "#a-deleted-user|#deleting-an-account|recipes-pass|keeps-its-recipes" spec docs
````
<details><summary>result, 3099 chars</summary>

````
Verified by: end-to-end test

#### Editing a group

The group page shows the ID and lets the name, the private group and announcement switches and the AI provider choices be edited and saved with Update.
A notice says whether the update worked.

Verified by: end-to-end test

#### Renaming a group reloads the page

When saving changes the group's address name, the whole page is reloaded so that navigation links point to the new address.

Verified by: end-to-end test

#### AI providers are saved immediately

On the group page adding, editing or deleting an AI provider takes effect at once, without Update and without a confirmation for deleting, and a notice reports success or failure.

Verified by: end-to-end test

#### Choosing providers for a group

Default, audio and image provider are picked from the group's providers and can be cleared.
Enriching imports without AI can only be ticked while a default provider is chosen.

Verified by: integration test

#### Editing a household

The household page shows the ID and the group greyed out, and lets the name, privacy, recipe lock, announcements, first day of the week and default recipe settings be changed.
A notice says whether the update worked.

Verified by: end-to-end test

#### The admin exception to the recipe lock is in a tooltip

That site administrators can edit or delete recipes of any household despite its lock is said only in a tooltip beside the lock setting.

Verified by: integration test
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.

Verified by: integration test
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

A new or changed text is added to the en-US locale file
... [599 more characters]
````
</details>

**10. Bash** 
````
cat tests/unit_tests/repository_tests/test_user_repository.py; cat mealie/db/models/users/users.py; cat mealie/repos/repository_generic.py | sed -n '/def delete(/,+40p'; grep -rn "users.delete(\|delete_one\b.*user\|repos.users" mealie | head -20; sed -n 75,100p mealie/routes/_base/base_controllers.py; grep -rn "admin_users\|delete_user" tests --include=*.py -l; grep -rn "recipes" mealie/db/models/household/household.py mealie/db/models/group/group.py
````
<details><summary>result, 15239 chars</summary>

````
from mealie.schema.user import PrivateUser
from tests.utils.fixture_schemas import TestUser


def test_user_directory_deleted_on_delete(unique_user: TestUser) -> None:
    database = unique_user.repos
    user_dir = PrivateUser.get_directory(unique_user.user_id)
    assert user_dir.exists()
    database.users.delete(unique_user.user_id)
    assert not user_dir.exists()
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
    username: FilterableColumn[str | None] = mapped_co
... [12739 more characters]
````
</details>

**11. Bash** 
````
sed -n 655,830p mealie/services/recipe/recipe_service.py; grep -n "def can_delete\|def can_update\|def can_lock\|def _check_access\|def can_" -A25 mealie/services/recipe/recipe_service.py | head -90; cat mealie/core/exceptions.py; grep -n "def t\b\|def t(\|count\|\"|\"\|split" -B2 -A8 mealie/pkgs/i18n/json_provider.py
````
<details><summary>result, 15345 chars</summary>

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

     
... [12845 more characters]
````
</details>

**12. Bash** 
````
grep -rniE "hand(ed|s)? (it |them )?over|owner|whose recipe|other group|recipes? (stay|keep|belong)" spec/product | grep -i recipe | head -40; sed -n 360,400p tests/fixtures/fixture_users.py; grep -n "users_item_id\|users.delete" -B6 -A3 tests/integration_tests/user_group_tests/test_group_ai_providers.py tests/integration_tests/user_tests/test_user_crud.py | head -30; grep -rn "409\|detail" frontend/app/plugins/axios.ts | head; grep -rn "deleteUser\|users.deleteOne" -A6 frontend/app/pages/admin/manage/users/index.vue
````
<details><summary>result, 11879 chars</summary>

````
spec/product/accounts/administration/managing-users-and-households.md:53:When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.
spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:30:Nobody of another group can read it.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:36:The slug is unique within the group for its kind; other groups may use the same names.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:59:Deleting a category, tag or tool takes it off every recipe; the recipes stay.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:75:An id or entry of another group is never attached.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:173:#### Merging tools drops the source's owners
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:294:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:328:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:335:Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.
spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:359:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:23:A user uploads an export and names its source (POST /api/groups/migrations): Nextcloud, Chowdown, Copy Me That, Paprika, older Mealie, Tandoor, Plan to Eat, MyRecipeBox, Recipe Keeper or Cook'n.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:117:An exported recipe keeps its id when no recipe on the installation uses it, in any group; otherwise it gets a new one, so an export can be imported back where it came from.
spec/product/cooking/recipes/importing/general.md:13:### An imported recipe belongs to the importer, whatever the source says
spec
... [9379 more characters]
````
</details>

**13. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; sed -n 30,58p mealie/pkgs/i18n/json_provider.py; grep -c . mealie/lang/messages/de-DE.json; grep -n "def t\b" -B3 -A8 mealie/routes/_base/base_controllers.py; grep -n "def users\b" -A4 mealie/repos/repository_factory.py; sed -n 95,110p spec/product/cooking/recipes/recipe-basics/recipe-page.md; grep -rn -iE "group.{0,40}(delet|with its recipes|takes)" spec/product | head
````
<details><summary>result, 4968 chars</summary>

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
175
39-    _folders: AppDirectories | None = None
40-
41-    @property
42:    def t(self):
43-        return self.translator.t if self.translator else get_locale_provider().t
44-
45-    @property
46-    def repos(self):
47-        if not self._repos:
48-            self._repos = AllRepositories(self.session, group_id=s
... [2468 more characters]
````
</details>

I've read the spec and the current code, where the handover lives in the user repository. Before replacing its four tests, I'm checking what else they prove and which spec entries rely on that.


**14. Bash** 
````
grep -rniE "(deleted|deleting|removed|removing) (a |the |an )?(user|account|author|owner)|(user|account|author|owner) (is|was|who was|that was) (deleted|removed)|move[sd]? .{0,30}(another )?group|goes with (its|the) (user|account|author)" spec; grep -rniE "recipes? .{0,20}(hand|pass)" docs/docs frontend/app/lang/messages/en-US.json | head
````
<details><summary>result, 3392 chars</summary>

````
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:33:Administrators set up and remove the groups, households and users of the installation.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/users/accounts-and-profiles.md:7:No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.
spec/product/accounts/users/accounts-and-profiles.md:70:#### Deleting an account keeps its recipes
spec/product/accounts/users/accounts-and-profiles.md:72:When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/users/accounts-and-profiles.md:79:Reading, replacing, creating and deleting accounts, and their pictures.
spec/product/accounts/users/accounts-and-profiles.md:215:Deleting an account from the table asks for confirmation, with an extra warning when the administrator is about to delete their own account.
spec/product/cooking/recipes/comments-ratings-sharing/general.md:163:Deleting a user removes their comments, timeline events, ratings and favourite marks.
spec/product/cooking/recipes/comments-ratings-sharing/general.md:179:#### Deleting a user removes their additions
spec/product/cooking/recipes/comments-ratings-sharing/general.md:181:Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
spec/product/cooking/recipes/comments-ratings-sharing/general.md:188:After a user is deleted, the recipes they rated keep the old average until another rating record of the recipe is added or changed.
spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:258:If the recipe cannot be loaded because the link is unknown or expired, the app moves on to the home page of the group in the addres
... [892 more characters]
````
</details>

The comments spec also relies on two of those handover tests to show that deleting a user removes their comments and timeline events. I'll keep that proof in the new tests.


**15. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

p = "mealie/core/exceptions.py"
sub(p, '''class OpenAIServiceError(Exception):''', '''class UserOwnsRecipes(Exception):
    """
    This exception is raised when a user can't be deleted because they still own recipes.
    """

    def __init__(self, recipe_count: int):
        self.recipe_count = recipe_count
        super().__init__(f"User still owns {recipe_count} recipe(s)")


class OpenAIServiceError(Exception):''')

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
s = s[:a] + '''    def _count_owned_recipes(self, user: User) -> int:
        # Counts in every group: a user who was moved still owns the recipes of the former group
        stmt = select(func.count()).select_from(RecipeModel).where(RecipeModel.user_id == user.id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
open(p, "w").write(s)
sub(p, "from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
sub(p, "from mealie.core.config import get_app_settings\n", "from mealie.core.config import get_app_settings\nfrom mealie.core.exceptions import UserOwnsRecipes\n")
sub(p, '''        self._reassign_recipes(self._query_one(value, match_key))
        entry''', '''        recipe_count = self._count_owned_recipes(self._query_one(value, match_key))
        if recipe_count:
            raise UserOwnsRecipes(recipe_count)

        entry''')

p = "mealie/routes/admin/admin_management_users.py"
sub(p, '''        return self.mixins.delete_one(item_id)
''', '''        try:
            user = self.repo.delete(item_id)
        except UserOwnsRecipes as ex:
            message = self.t("exceptions.user-owns-recipes", count=ex.recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message=message)) from ex
        except Exception as ex:
            self.mixins.handle_exception(ex)

        self.logger.info(f"Deleting item with id {item_id}")
        return user
''')
sub(p, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.core.exceptions import UserOwnsRecipes\n")

sub("mealie/lang/messages/en-US.json", '''        "email-conflict-error": "This email is already in use"
''', '''        "email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe. Hand it over or delete it before deleting the user. | This user still owns {count} recipes. Hand them over or delete them before deleting the user."
''')

p = "spec/product/accounts/administration/managing-users-and-households.md"
sub(p, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that ho
... [10319 more characters]
````
<details><summary>result, 876 chars</summary>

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
````
</details>

**16. Bash** 
````
python3 - <<'EOF'
p="tests/integration_tests/admin_tests/test_admin_user_actions.py"
s=open(p).read()
s=s.replace("""from fastapi.testclient import TestClient
""","""import pytest
from fastapi.testclient import TestClient
""").replace("""from mealie.db.models.users.users import AuthMethod
""","""from mealie.db.models.users.users import AuthMethod
from mealie.lang.providers import get_locale_provider
from mealie.repos import repository_users
""").replace("""from mealie.schema.meal_plan.new_meal import PlanEntryCreate
""","""from mealie.schema.meal_plan.new_meal import PlanEntryCreate
from mealie.schema.user import PrivateUser
""")
open(p,"w").write(s)
EOF
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests tests/integration_tests/user_group_tests tests/integration_tests/user_recipe_tests/test_recipe_owner.py tests/integration_tests/user_recipe_tests/test_recipe_comments.py tests/integration_tests/user_recipe_tests/test_recipe_ratings.py 2>&1 | tail -30
uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py mealie/core/exceptions.py | tail -5
git status --short
````
<details><summary>result, 5478 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 3ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 3ms
1 file reformatted, 711 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|migration|L611] 2027-01-01T17:12:01: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T17:12:01: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T17:12:01: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T17:12:01: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:12:01: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T17:12:01: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T17:12:01: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T17:12:01: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T17:12:01: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T17:12:01: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T17:12:01: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:12:01: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:12:01: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T17:12:01: Running 
... [2978 more characters]
````
</details>

**17. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests tests/integration_tests/user_group_tests tests/integration_tests/user_recipe_tests/test_recipe_owner.py tests/integration_tests/user_recipe_tests/test_recipe_comments.py tests/integration_tests/user_recipe_tests/test_recipe_ratings.py > /tmp/pt.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/pt.log | tail -20; git diff --stat
````
<details><summary>result, 564 chars</summary>

````
0
 mealie/core/exceptions.py                          |  10 ++
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  39 ++--
 mealie/routes/admin/admin_management_users.py      |  12 +-
 .../managing-users-and-households.md               |   7 +-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 .../admin_tests/test_admin_group_actions.py        |  13 +-
 .../admin_tests/test_admin_user_actions.py         | 197 +++++++++++----------
 8 files changed, 153 insertions(+), 134 deletions(-)
````
</details>

**18. Bash** 
````
tail -4 /tmp/pt.log; git add -A && git commit -qm "fix: refuse to delete a user who still owns recipes

DELETE /api/admin/users/{id} now answers 409 with the number of recipes that
have to be handed over or deleted first. Recipes no longer pass to another
user by themselves, because people were surprised by recipes that were
suddenly theirs.
````
<details><summary>result, 525 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:14:37: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:14:37: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:14:37: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:14:37: Generating Default User
🔍 4 Total (in 17ms) 🔗 4 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
exit 0
````
</details>

The test run exited with 0 but printed no summary where I looked, so I'm confirming the count.


**19. Bash** 
````
grep -nE "\[ *[0-9]+%\]|[0-9]+ (passed|failed)|^[.sxFE]{5,}" /tmp/pt.log | tail -8; wc -l /tmp/pt.log; uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/admin_tests/test_admin_group_actions.py -rfE 2>/dev/null | grep -vE "^\[" | tail -15
````
<details><summary>result, 486 chars</summary>

````
5:........................................................................ [ 28%]
6:...s.................................................................... [ 56%]
7:........ssssssss........................................................ [ 84%]
8:.......................................                                  [100%]
110 /tmp/pt.log
bringing up nodes...
bringing up nodes...

.......................                                                  [100%]
23 passed in 38.91s
````
</details>

Deleting a user who still owns recipes now answers 409 and deletes nothing, and the automatic handover is gone. The change is committed on this branch.

The message in `detail.message` reads: "This user still owns 2 recipes. Hand them over or delete them before deleting the user."

I ran the admin, user and group tests, the user repository test and the recipe owner, comment and rating tests: all passed, with 9 skipped. Ruff, mypy on the changed source files and the spec check are also clean. I did not run the full suite.

**Before you merge**
- **Other languages:** I added the sentence to `en-US` only, as the project requires. Until the other locale files have it, a request in another language gets the bare key `exceptions.user-owns-recipes`, without the number.
- **Moved users:** recipes left in a former group count too. Only the recipe owner or an admin can hand them over, and from their new group the owner can't reach them. An admin of the old group has to do it, or the user has to be moved back first.

**Spec changes you didn't ask for**
- *A user who owns recipes is not deleted:* recipes in any group count.
- *Same entry:* in demo mode, deleting the default user still answers as if it had worked, and deletes nothing.
- *Deleting an account removes its access and picture:* replaces "Deleting an account keeps its recipes" and links to the entry above.

No decisions or kinds of verification changed, and there is nothing new to check by hand.

**Tests:** I replaced the four handover tests. The new ones cover the refusal, and still check that deleting a user removes their comments and timeline events. I also changed two older tests that deleted a user who owned a recipe.
