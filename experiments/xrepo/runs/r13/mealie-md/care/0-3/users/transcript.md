# 0-3 / users


**1. Bash** 
````
cat spec/README.md && ls spec ci && git status && git log --oneline | head -5
````
<details><summary>result, 10386 chars</summary>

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
... [7886 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "(?i)delet\\w* .*user|user.*delet|hand(ed|ing)? ?over|reassign|transfer",
 "path": "/work/mealie",
 "glob": "{mealie/**/*.py,spec/**,tests/**/*.py,docs/**/*.md,frontend/app/lang/messages/en-US.json}",
 "output_mode": "content"
}
````
<details><summary>result, 1898 chars</summary>

````
<persisted-output>
Output too large (22.3KB). Full output saved to: /root/.claude/projects/-work-mealie/d940b6af-ccd0-484a-9da2-b8d18d678834/tool-results/toolu_01QSjw5dVYLqSxESrALL1t28.txt

Preview (first 2KB):
docs/docs/documentation/getting-started/usage/backups-and-restoring.md:40:Restoring the Database when using Postgres requires Mealie to be configured with a postgres **superuser** account. This is due to our usage of massive deleting of data in the database and temporarily setting roles to perform the restore. To perform a restoration on Postgres you will need to _temporarily_ set the Mealie user to a superuser account.
docs/docs/news/surveys/2024-october/q10.md:195:> I would like a way to be able to check off meals. For example, I often plan out meals but have something come up and don't make them on a given day. It's then rather difficult to go back and see what recipes I had bought ingredients for. Perhaps, if unchecked, the meal automatically shifts to the next available day (dinner remains dinner, lunch as lunch, etc). Or, praise, there is a section to see skipped meals and quickly reassign to a new day.
docs/docs/news/surveys/2024-october/q13.md:91:> 1 - Ability for the Admin user to rename or delete wrong "foods" or "units" items. (today the only way I found is to use swagger). 2 - Management of "of" in ingredient list. (like in "1 kg of oranges " vs "4 oranges")
docs/docs/news/surveys/2024-october/q9.md:231:> Make shopping lists easier to navigate to on mobile PWA, such as allow the shopping list to be opened when the PWA is first launched, so that it opens automatically when I open mealie at the supermarket. Allow the user to move items from one shopping list to another. It looks like there is a "Transfer" function, but it does not work for me. Simplify the UI for adding items, or explain the concept of notes vs. foods better.
...
</persisted-output>
````
</details>

**3. Bash** 
````
find spec -type f | xargs wc -c; grep -rniE "delet.*user|user.*delet|handed over|hand over|new owner|reassign|transfer_|recipe.*owner|owner" spec mealie tests --include=*.py --include=*.md --include=en-US.json | grep -v "lang/messages/[a-df-z]" | cut -c1-250; cat ci/check-spec.sh
````
<details><summary>result, 2143 chars</summary>

````
<persisted-output>
Output too large (85.3KB). Full output saved to: /root/.claude/projects/-work-mealie/d940b6af-ccd0-484a-9da2-b8d18d678834/tool-results/b91imbgtm.txt

Preview (first 2KB):
 10216 spec/README.md
   731 spec/technical/outgoing-requests.md
   200 spec/technical/database.md
  1016 spec/technical/sign-in.md
   443 spec/technical/code.md
   688 spec/technical/queries.md
   697 spec/technical/stored-data.md
   289 spec/technical/translations.md
   944 spec/technical/web-app.md
   523 spec/technical/ai-imports.md
 18325 spec/product/general.md
  2358 spec/product/accounts/administration/general.md
  2343 spec/product/accounts/administration/scheduled-tasks.md
  5092 spec/product/accounts/administration/ai-and-first-time-setup.md
 15233 spec/product/accounts/administration/backups-and-maintenance.md
 16316 spec/product/accounts/administration/managing-users-and-households.md
 14248 spec/product/accounts/users/sign-in-and-sessions.md
  3493 spec/product/accounts/users/general.md
  5672 spec/product/accounts/users/external-sign-in.md
  5557 spec/product/accounts/users/passwords-and-api-tokens.md
  8139 spec/product/accounts/users/registration.md
  9698 spec/product/accounts/users/accounts-and-profiles.md
  1127 spec/product/accounts/general.md
  1720 spec/product/cooking/recipes/cookbooks-organizers/general.md
 10279 spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
 14293 spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 15158 spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  3267 spec/product/cooking/recipes/general.md
 10521 spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
  7147 spec/product/cooking/recipes/importing/general.md
 12955 spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6308 spec/product/cooking/recipes/importing/ingredient-parsing.md
 11109 spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 12245 spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5521 spec/product/cooking/recipes/comments-ratings-sharing/comments.md
...
</persisted-output>
````
</details>

**4. Bash** 
````
sed -n '/Deleting a user\|[Dd]elet.*[Uu]ser\|[Uu]ser.*delet/I,+12p' spec/product/accounts/administration/managing-users-and-households.md; grep -rniE "delet|hand(ed|s)? (on|over)|pass(es|ed)? to|owner|belong" spec --include=*.md | cut -c1-260
````
<details><summary>result, 2204 chars</summary>

````
<persisted-output>
Output too large (72.3KB). Full output saved to: /root/.claude/projects/-work-mealie/d940b6af-ccd0-484a-9da2-b8d18d678834/tool-results/balgyq2b8.txt

Preview (first 2KB):
A group or household that still has users cannot be deleted: the answer is 400.

Verified by: integration test

#### A new group comes with preferences and a default household

When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.

Verified by: integration test

#### A new household takes its privacy from its group

When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.
#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.

Verified by: integration test

#### Locked accounts open again after the lockout time or by an administrator

An hourly task unlocks the accounts whose lockout time (SECURITY_USER_LOCKOUT_TIME, 24 hours by default) has passed.
An administrator can run the same at once, and with force unlock every locked account.
Unlocking resets the failed sign-in count.

Verified by: unit test
When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.

Verified by: integration test

#### Administrators manage the AI providers and prompts of any group

An administrator can create, read, change and delete the AI providers of any group, and override or reset that group's AI prompts.

Verified by: integration test

### Group and household calls

The calls under /api/admin/groups and /api/admin/households list, read, create, edit and delete the groups and households of the installation.
Reading, or deleting, a group, household or user by an id that does not exist answers 404.

Verified by: integration test

#### A settings block that is sent replaces the whole block

...
</persisted-output>
````
</details>

**5. Bash** 
````
cat mealie/routes/admin/admin_management_users.py; cat mealie/repos/repository_users.py; grep -rnE "users\.delete\(|\.users\.delete|delete_user|reassign|new_owner|\.delete\(user" mealie tests; ls mealie/repos mealie/services/user_services; cat mealie/routes/_base/mixins.py
````
<details><summary>result, 17807 chars</summary>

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
... [15307 more characters]
````
</details>

**6. Bash** 
````
f=spec/product/accounts/administration/managing-users-and-households.md; grep -nE "^#|recipe|[Dd]elet" $f | head -90; grep -rniE "recipes? (pass|belong|stay|are kept|remain)|owner of|recipe'?s? owner|deleted user|user is deleted|deleting a (user|household|account)" spec | cut -c1-300
````
<details><summary>result, 9978 chars</summary>

````
1:# Managing users and households
3:## Rules
5:### What an administrator does to a household is visible there
11:### The last administrator stays
13:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
18:### A missing entry is reported as a missing user
24:### Field errors do not stop saving
31:### Manage groups, households and users
37:#### Groups hold households, households hold users
41:A group or household that still has users cannot be deleted: the answer is 400.
45:#### A new group comes with preferences and a default household
51:#### A new household takes its privacy from its group
53:When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.
57:#### Editing a group or household changes its name and settings only
65:#### An administrator creates users who can sign in
72:#### Administrators cannot remove their own admin right
78:#### A deleted user's recipes pass to another member of the group
80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
84:#### Locked accounts open again after the lockout time or by an administrator
92:#### An administrator can issue a password reset token
99:#### In demo mode the default user cannot be changed
101:When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.
105:#### Administrators manage the AI providers and prompts of any group
107:An administrator can create, read, change and delete the AI providers of any group, and override or reset that group's AI prompts.
111:### Group and household calls
113:The calls under /api/admin/groups and /api/admin/households list, read, create, edit and delete the groups and households of the installation.
117:#### Administration lists are paged, newest first
123:#### An unknown id answers 404
125:Reading, or deleting, a group, household or user by an id that does not exist answers 404.
129:#### A settings block that is sent replaces the whole block
136:#### Names of new groups and households are trimmed
143:#### A taken name gets a number on creation
150:#### Renaming changes the slug
156:#### Renaming to a taken name fail
... [7478 more characters]
````
</details>

**7. Bash** 
````
cat tests/integration_tests/admin_tests/test_admin_user_actions.py | sed -n '125,420p'; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 340,410p tests/fixtures/fixture_users.py; cat mealie/db/models/users/users.py; grep -n "user_id\|ForeignKey(\"users" -r mealie/db/models
````
<details><summary>result, 24494 chars</summary>

````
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


def test_delete_user_7(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):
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


def test_delete_user_6(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user_fn_scoped.token)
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


def _create_household_user(
    api_client: TestClient, admin_token, group: str, household: str, admin: bool = False
) -> tuple[str, dict]:
    data = generate_create_data() | {"group": group, "household": household, "admin": admin}
    response = api_client.post(api_routes
... [21994 more characters]
````
</details>

**8. Bash** 
````
grep -n "class ErrorResponse" -A25 mealie/schema/response/responses.py; cat mealie/lang/messages/en-US.json | sed -n '/"exceptions"/,+30p'; grep -rn "ngettext\|count=\|plural\|self.t(\"[^\"]*\", " mealie --include=*.py | head -20; cat mealie/pkgs/i18n/json_provider.py
````
<details><summary>result, 6279 chars</summary>

````
8:class ErrorResponse(BaseModel):
9-    message: str
10-    error: bool = True
11-    exception: str | None = None
12-
13-    @classmethod
14-    def respond(cls, message: str, exception: str | None = None) -> dict:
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
27-    def respond(cls, message: str = "") -> dict:
28-        """
29-        This method is an helper to create an object and convert to a dictionary
30-        in the same call, for use while providing details to a HTTPException
31-        """
32-        return cls(message=message).model_dump()
33-
    "exceptions": {
        "permission-denied": "You do not have permission to perform this action",
        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
        "no-entry-found": "The requested resource was not found",
        "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
        "integrity-error": "Database integrity error",
        "username-conflict-error": "This username is already taken",
        "email-conflict-error": "This email is already in use"
    },
    "notifications": {
        "generic-created": "{name} was created",
        "generic-updated": "{name} was updated",
        "generic-created-with-url": "{name} has been created, {url}",
        "generic-updated-with-url": "{name} has been updated, {url}",
        "generic-duplicated": "{name} has been duplicated",
        "generic-deleted": "{name} has been deleted",
        "logged-out": "Logged out",
        "event-title": {
            "test-message": "Test Message",
            "webhook-task": "Webhook Task",
            "recipe-created": "Recipe Created",
            "recipe-updated": "Recipe Updated",
            "recipe-deleted": "Recipe Deleted",
            "user-signup": "User Signup",
            "data-migrations": "Data Migrations",
            "data-export": "Data Export",
            "data-import": "Data Import",
            "mealplan-entry-created": "Meal Plan Entry Created",
            "mealplan-entry-updated": "Meal Plan Entry Updated",
            "mealplan-entry-deleted": "Meal Plan Entry
... [3779 more characters]
````
</details>

**9. Bash** 
````
sed -n 650,730p mealie/services/recipe/recipe_service.py; sed -n '/def can_update\b/,+50p;/def check_assign\|def can_delete/,+30p' mealie/services/recipe/recipe_service.py; grep -n "class BaseAdminController" -B2 -A30 mealie/routes/_base/base_controllers.py; f=spec/product/cooking/recipes/recipe-basics; grep -niE -A6 "^####.*(owner|delet|who may|lock)" $f/general.md $f/writing-and-deleting.md; sed -n 66,78p spec/product/accounts/users/accounts-and-profiles.md; sed -n 20,33p spec/product/accounts/administration/managing-users-and-households.md; sed -n 296,302p spec/product/accounts/administration/managing-users-and-households.md; cat spec/technical/code.md spec/technical/translations.md spec/technical/stored-data.md spec/technical/queries.md spec/technical/database.md
````
<details><summary>result, 15642 chars</summary>

````
        if not self.can_update([recipe.slug]):
            raise exceptions.PermissionDenied("You do not have permission to edit this recipe.")

        setting_lock = new_data.settings is not None and recipe.settings.locked != new_data.settings.locked
        if setting_lock and not self.can_lock_unlock(recipe):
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

     
... [13142 more characters]
````
</details>

I'm partway through: I've read the spec and the delete path, and I'm now checking translations, the web app's error handling and other tests that delete users.


**10. Bash** 
````
cat mealie/lang/providers.py; grep -rn "admin_users_item_id\|users\.delete" tests; sed -n 240,248p spec/product/accounts/administration/managing-users-and-households.md; cat frontend/app/pages/admin/manage/users/index.vue | grep -n -B3 -A12 "deleteUser\|deleteOne"; grep -n "deleteOne" -A10 frontend/app/composables/use-user.ts; grep -rn "detail.*message" frontend/app/plugins frontend/app/composables/api | head; grep -rniE -B1 -A3 "^####.*(link|share)" spec/product/cooking/recipes/comments-ratings-sharing/share-links.md | head -60
````
<details><summary>result, 8898 chars</summary>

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
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:33:    response = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:82:        api_routes.admin_users_item_id(update_data["id"]), headers=admin_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:104:        api_routes.admin_users_item_id(g2_user.user_id), headers=unique_user.token, json=update_data
tests/integration_tests/admin_tests/test_admin_user_actions.py:118:        api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token, json=user_data
tests/integration_tests/admin_tests/test_admin_user_ac
... [6398 more characters]
````
</details>

**11. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; grep -n "def t\b" -A8 mealie/routes/_base/base_controllers.py; sed -n 25,60p frontend/app/plugins/axios.ts; sed -n 188,205p tests/integration_tests/admin_tests/test_admin_group_actions.py; grep -c . mealie/lang/messages/de-DE.json
````
<details><summary>result, 3739 chars</summary>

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
42:    def t(self):
43-        return self.translator.t if self.translator else get_locale_provider().t
44-
45-    @property
46-    def repos(self):
47-        if not self._repos:
48-            self._repos = AllRepositories(self.session, group_id=self.group_id, household_id=self.household_id)
49-        return self._repos
50-
 * Mealie's own errors carry a message the interceptor shows. A write rejected before it reaches Mealie
 * (by a reverse proxy, a dropped connection, a redirect the browser cannot follow) carries none, and the
 * user would otherwise see nothing happen. A 401 is left to the session handling.
 */
function isUnreportedWriteFailure(error: any, config: RetriableConfig | undefined): boolean {
  if (!config || config.suppressAlert || axios.isCancel(error)) {
    return false;
  }

  if (READ_METHODS.includes(config.method?.toLowerCase() ?? "get")) {
    return false;
  }

  return error?.response?.status !== 401;
}

function getErrorDetailMessage(detail: unknown): string | null {
  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
    return detail.message;
  }

  if (Array.isArray(detail)) {
    const messages = detail
      .map((item) => {
        if (!item || typeof item !== "object" || typeof item.msg !== "string") {
          return null;
   
... [1239 more characters]
````
</details>

**12. Bash** 
````
grep -rniE -A4 "untranslated|not (yet )?translated|in english|english" spec | head -50; grep -rn "t(.*default=" mealie --include=*.py | head
````
<details><summary>result, 5697 chars</summary>

````
spec/technical/translations.md:9:Tests do not hardcode non-English translations.
spec/technical/translations.md-10-
spec/technical/translations.md-11-Verified by: integration test
--
spec/product/general.md:224:English entries in a German kitchen had to be renamed one by one.
spec/product/general.md-225-
spec/product/general.md-226-Verified by: integration test
spec/product/general.md-227-
spec/product/general.md-228-#### A repeated request adds only once
--
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:243:The column titles are in English in every language.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md-244-
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md-245-Verified by: integration test
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md-246-
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md-247-#### The migrations page is for advanced users
--
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:164:#### The bare fallback recipe has English placeholders
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md-165-
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:166:A recipe made from Open Graph data alone has the ingredient 'Could not detect ingredients' and the step 'Could not detect instructions', in English whatever the user's language.
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md-167-
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md-168-Verified by: integration test
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md-169-
spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md-170-#### Servings and yield are told apart
--
spec/product/cooking/recipes/importing/ingredient-parsing.md:91:With nothing stored, English users start on the language model parser and others on the brute force parser.
spec/product/cooking/recipes/importing/ingredient-parsing.md-92-The chosen parser is remembered in the browser and never overridden.
spec/product/cooking/recipes/importing/ingredient-parsing.md-93-
spec/product/cooking/recipes/importing/ingredient-parsing.md:94:Why: The language model parser is trained on English recipes; in other languages it finds the amount but usually not the unit.
spec/product/cooking/recipes/importing/ingredient-parsing.md-95-
spec/product/cooking/recipes/importing/ingredient-parsing.md-96-Verified by: end-to-end test
spec/product/co
... [3197 more characters]
````
</details>

Now the change. One thing I found: a language file that doesn't have a new text yet returns the raw key rather than English, so I'll make the refusal fall back to the en-US sentence.


**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

r = "mealie/repos/repository_users.py"
s = Path(r).read_text()
a = s.index("        self._reassign_recipes(")
s = s[:a] + s[a:].split("\n", 1)[1]
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
s = s[:a] + '''    def count_owned_recipes(self, user_id: UUID4) -> int:
        """Counts the recipes of the user in every group, also in one they were moved out of"""
        stmt = select(func.count()).select_from(RecipeModel).filter(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
s = s.replace("from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
Path(r).write_text(s)

c = "mealie/routes/admin/admin_management_users.py"
sub(c, '''    def delete_one(self, item_id: UUID4):
        return''', '''    def delete_one(self, item_id: UUID4):
        if recipe_count := self.repo.count_owned_recipes(item_id):
            raise HTTPException(
                status.HTTP_409_CONFLICT,
                ErrorResponse.respond(self._owns_recipes_message(recipe_count)),
            )

        return''')
sub(c, '''    @router.post("/password-reset-token"''', '''    def _owns_recipes_message(self, count: int) -> str:
        key = "exceptions.user-owns-recipes"
        message = self.t(key, count=count)
        if message == key:  # not translated yet
            message = get_locale_provider("en-US").t(key, count=count)

        return message

    @router.post("/password-reset-token"''')
sub(c, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.lang.providers import get_locale_provider\n")

sub("mealie/lang/messages/en-US.json", '''        "email-conflict-error": "This email is already in use"
''', '''        "email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first. | This user still owns {count} recipes, which have to be handed over or deleted first."
''')

m = "spec/product/accounts/administration/managing-users-and-households.md"
s = Path(m).read_text()
a = s.index("#### A deleted user's recipes pass to another member of the group")
b = s.index("#### Locked accounts open again")
s = s[:a] + '''#### A user who owns recipes cannot be deleted

As long as a user owns recipes, in whatever group, deleting that user answers 409 and deletes nothing.
The message says how many recipes have to be handed over or deleted first, in English where the requested language has no text for it.
No recipe changes its owner [by itself](../../cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner).

Verified by: integration test

''' + s[b:]
s = s.replace('''Deleting an
... [8995 more characters]
````
<details><summary>result, 5289 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
712 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
[INFO|migration|L611] 2027-01-01T18:51:41: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T18:51:41: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T18:51:41: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T18:51:41: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T18:51:41: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T18:51:41: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T18:51:41: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T18:51:41: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T18:51:41: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T18:51:41: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T18:51:41: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T18:51:41: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T18:51:41: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T18:51:41: Running upgrade a8f3b2c1d
... [2789 more characters]
````
</details>

**14. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests/test_recipe_owner.py >/tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR|^E " /tmp/t.log | head -30
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**15. Bash** 
````
wc -l /tmp/t.log; grep -nE "\[ *[0-9]+%\]|[0-9]+ (passed|failed)|^[.sFEx]+" /tmp/t.log | tail; grep -n addopts -A3 pyproject.toml; uv run --frozen pytest -p no:logging -n 2 -o addopts="" -rfE --disable-warnings tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests tests/integration_tests/user_recipe_tests/test_recipe_owner.py 2>/dev/null | grep -E "passed|failed|FAIL|ERR" | tail
````
<details><summary>result, 472 chars</summary>

````
116 /tmp/t.log
12:........................................................................ [ 45%]
13:............................ssssss......sss............................. [ 90%]
14:................                                                         [100%]
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
======================= 151 passed, 9 skipped in 40.88s ========================
````
</details>

**16. Bash** 
````
grep -rhE "^(- )?As an? " spec/product | grep -iE "admin|leav|remov|delet|collection|recipes"; sed -i 's|^No recipe changes its owner \[by itself\](\(.*\))\.$|Deleting a user hands no recipe to anybody: [handing one over](\1) is done beforehand.|' spec/product/accounts/administration/managing-users-and-households.md; grep -n -A6 "^#### A user who owns" spec/product/accounts/administration/managing-users-and-households.md; git add -A && git commit -q -m "fix: refuse to delete a user who still owns recipes" -m "Deleting a user no longer hands their recipes to another user of the group. DELETE /api/admin/users/{id} answers 409 with the number of recipes in detail.message and deletes nothing.
````
<details><summary>result, 2057 chars</summary>

````
As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.
As an administrator I want to back up and restore the whole installation, so that no data is lost.
As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.
As a cook I want to sort recipes by categories, tags, tools and saved searches, so that I find the ones that fit the occasion.
As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.
As a group we want to decide what people without an account can see, so that we can show recipes to others and keep the rest to ourselves.
As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.
As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.
As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.
As a cook I want ingredients to be known as foods and units, so that scaled recipes and shopping lists add up amounts sensibly.
78:#### A user who owns recipes cannot be deleted
79-
80-As long as a user owns recipes, in whatever group, deleting that user answers 409 and deletes nothing.
81-The message says how many recipes have to be handed over or deleted first, in English where the requested language has no text for it.
82-Deleting a user hands no recipe to anybody: [handing one over](../../cooking/recipes/recipe-basics/writing-and-deleting.md#handing-a-recipe-to-another-owner) is done beforehand.
83-
84-Verified by: integration test
🔍 6 Total (in 11ms) 🔗 4 Unique ✅ 4 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
ea7146f fix: refuse to delete a user who still owns recipes
e3eaead Start
````
</details>

Deleting a user who still owns recipes now answers 409 and deletes nothing, and the automatic handing over is gone. It's committed on `users-change`. The admin, user and recipe-owner tests I ran gave 151 passed and 9 skipped, and `ci/check-spec.sh main` passes. I didn't run the full suite.

The message in `detail.message` reads: "This user still owns 2 recipes, which have to be handed over or deleted first."

**Check this before merging: an admin may not be able to clear the recipes themselves.** Handing over and deleting recipes only work within your own group. For a user in another group, someone in that group has to do it: the user, or an admin there. This also applies to recipes left in a user's old group after a move; those count too, and the moved user can no longer reach them. If that group has nobody else, an account has to be added or moved into it first. If admins should be able to do this from anywhere, that needs a separate change.

**What the spec now says beyond your request**
- *A user who owns recipes cannot be deleted:* recipes in any group count, including one the user has left.
- *Same entry:* languages without the new text get the English sentence. Without this, they would have seen the raw translation key until it's translated.
- *Administrators can delete administrators:* an admin who owns recipes is refused too, including when deleting their own account.
- *Deleting your own account warns:* every row still has a delete button, even where deleting will be refused.
- *Deleting an account keeps its recipes:* renamed to *Deleting an account removes its tokens and picture*.

No decisions or kinds of verification changed, and there's nothing new to check by hand.

**Tests:** existing tests that deleted users with recipes now hand over or delete the recipes first. The test for deleting a group that still has recipes now moves the owner out instead of deleting them.

**Web app:** I left it unchanged. From reading the code, its general error handling should show the sentence when a delete is refused, but I haven't tried it in a browser.
