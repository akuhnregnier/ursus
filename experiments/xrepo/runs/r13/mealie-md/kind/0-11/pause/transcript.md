# 0-11 / pause


**1. Bash** 
````
cat spec/README.md && ls spec spec/* && git log --oneline | head -5 && git status && cat ci/check-spec.sh
````
<details><summary>result, 17149 chars</summary>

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
... [14649 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/spec && cat product/general.md; ls product/*; cat product/accounts/*.md
````
<details><summary>result, 19626 chars</summary>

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
... [17126 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/spec/technical && cat sign-in.md database.md stored-data.md code.md; grep '^##' *.md
````
<details><summary>result, 3913 chars</summary>

````
# Sign-in and sessions

## Decisions

### The password is changed before everything else

On Submit the wizard first changes the password, signs in again with it, and saves the account details; only then does it apply the other settings.

Why: Changing the password ends the session, and requests made in that moment would be refused and throw the administrator out of setup.

### The server sets the session cookie

Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, instead of leaving the client to write it.

Why: Safari limits cookies written by scripts to seven days, which cut sessions shorter than TOKEN_TIME.

### Sessions from before a password change are refused by their issue time

A password change records the moment, to the whole second, and session tokens are judged against it by their issue time.
Why: Changing the password is how someone evicts an intruder; token issue times are whole seconds, so a finer mark would lock out a token made right after the change.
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
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
ai-imports.md:## Decisions
ai-imports.md:### AI recipes are built by one step-wise workflow that only drafts
code.md:## Decisions
code.md:### Ge
... [1413 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie && ls mealie/core/security mealie/core/security/* mealie/core/dependencies mealie/routes/auth mealie/routes/admin mealie/routes/users; cat mealie/core/dependencies/dependencies.py mealie/routes/admin/admin_management_users.py
````
<details><summary>result, 13233 chars</summary>

````
mealie/core/security/__init__.py
mealie/core/security/hasher.py
mealie/core/security/security.py
mealie/core/security/tokens.py

mealie/core/dependencies:
__init__.py
__pycache__
dependencies.py

mealie/core/security:
__init__.py
__pycache__
hasher.py
providers
security.py
tokens.py

mealie/core/security/__pycache__:
__init__.cpython-314.pyc
hasher.cpython-314.pyc
security.cpython-314.pyc
tokens.cpython-314.pyc

mealie/core/security/providers:
__init__.py
__pycache__
auth_provider.py
credentials_provider.py
ldap_provider.py
openid_provider.py
reverse_proxy_provider.py

mealie/routes/admin:
__init__.py
__pycache__
admin_about.py
admin_backups.py
admin_debug.py
admin_email.py
admin_maintenance.py
admin_management_ai_providers.py
admin_management_groups.py
admin_management_households.py
admin_management_users.py

mealie/routes/auth:
__init__.py
__pycache__
auth.py
auth_cache.py

mealie/routes/users:
__init__.py
__pycache__
_helpers.py
api_tokens.py
crud.py
forgot_password.py
images.py
ratings.py
registration.py
import tempfile
from collections.abc import Callable, Generator
from contextlib import contextmanager
from pathlib import Path
from shutil import rmtree
from uuid import uuid4

import fastapi
import jwt
from fastapi import Depends, HTTPException, Request, status
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import PyJWTError
from sqlalchemy.orm.session import Session

from mealie.core import root_logger
from mealie.core.config import get_app_dirs, get_app_settings
from mealie.core.security.tokens import ALGORITHM
from mealie.db.db_setup import generate_session
from mealie.repos.all_repositories import get_repositories
from mealie.schema.user import PrivateUser, TokenData
from mealie.schema.user.user import DEFAULT_INTEGRATION_ID, GroupOut

oauth2_scheme_soft_fail = OAuth2PasswordBearer(tokenUrl="/api/auth/token", auto_error=False)
app_dirs = get_app_dirs()
settings = get_app_settings()
logger = root_logger.get_logger("dependencies")

credentials_exception = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"},
)


def is_logged_in(token: str = Depends(oauth2_scheme_soft_fail), session=Depends(generate_session)) -> bool:
    """
    When you need to determine if the user is logged in, but don't need the user, you can use this
    function to return a boolean value to represent if the user is logged in. No Auth exceptions are raised
   
... [10733 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/mealie && cat core/security/providers/*.py core/security/security.py routes/auth/auth.py routes/auth/auth_cache.py
````
<details><summary>result, 2162 chars</summary>

````
<persisted-output>
Output too large (51.5KB). Full output saved to: /root/.claude/projects/-work-mealie/d1f63769-0000-4a2e-880e-88cbe2e0d5d3/tool-results/boujaabla.txt

Preview (start and end):
import abc
from datetime import timedelta

from sqlalchemy.orm.session import Session

from mealie.core.security.tokens import create_access_token
from mealie.repos.all_repositories import get_repositories
from mealie.schema.user.user import PrivateUser


class AuthProvider[T](metaclass=abc.ABCMeta):
    """Base Authentication Provider interface"""

    def __init__(self, session: Session, data: T) -> None:
        self.session = session
        self.data = data
[… 49.6KB omitted …]
        self.clear = self._cache.clear
        self._threshold = threshold

    def _prune(self):
        if len(self._cache) > self._threshold:
            now = time.time()
            toremove = []
            for idx, (key, (expires, _)) in enumerate(self._cache.items()):
                if (expires != 0 and expires <= now) or idx % 3 == 0:
                    toremove.append(key)
            for key in toremove:
                self._cache.pop(key, None)

    def _normalize_timeout(self, timeout: float | None) -> float:
        if timeout is None:
            timeout = self.default_timeout
        if timeout > 0:
            timeout = time.time() + timeout
        return timeout

    async def get(self, key: str) -> Any:
        try:
            expires, value = self._cache[key]
            if expires == 0 or expires > time.time():
                return value
        except KeyError:
            return None

    async def set(self, key: str, value: Any, timeout: float | None = None) -> bool:
        expires = self._normalize_timeout(timeout)
        self._prune()
        self._cache[key] = (expires, value)
        return True

    async def delete(self, key: str) -> bool:
        return self._cache.pop(key, None) is not None

    async def has(self, key: str) -> bool:
        try:
            expires, value = self._cache[key]
            return expires == 0 or expires > time.time()
        except KeyError:
            return False
</persisted-output>
````
</details>

**6. Bash** 
````
cat schema/user/user.py db/models/users/users.py; cat routes/users/forgot_password.py services/user_services/password_reset_service.py services/user_services/user_service.py
````
<details><summary>result, 25434 chars</summary>

````
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Annotated, Any
from uuid import UUID

from pydantic import UUID4, BaseModel, ConfigDict, Field, StringConstraints, field_validator
from sqlalchemy.orm import joinedload, selectinload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.core.config import get_app_dirs, get_app_settings
from mealie.db.models.recipe.recipe import RecipeModel
from mealie.db.models.users import User
from mealie.db.models.users.user_to_recipe import UserToRecipe
from mealie.db.models.users.users import AuthMethod, LongLiveToken
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel
from mealie.schema.group.ai_providers import AIProviderSettingsOut
from mealie.schema.group.group_preferences import GroupPreferencesOut
from mealie.schema.household.webhook import WebhookCreate, WebhookOut
from mealie.schema.response.pagination import PaginationBase

from ...db.models.group import Group
from ..recipe import CategoryOut

DEFAULT_INTEGRATION_ID = "generic"
settings = get_app_settings()


class LongLiveTokenIn(MealieModel):
    name: str
    integration_id: str = DEFAULT_INTEGRATION_ID


class LongLiveTokenOut(MealieOutModel):
    name: str
    id: int
    created_at: datetime | None = None
    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [joinedload(LongLiveToken.user)]


class LongLiveTokenCreateResponse(LongLiveTokenOut):
    """Should ONLY be used when creating a new token, as the token field is sensitive"""

    token: str


class CreateToken(LongLiveTokenIn):
    user_id: UUID4
    token: str
    model_config = ConfigDict(from_attributes=True)


class DeleteTokenResponse(MealieModel):
    token_delete: str
    model_config = ConfigDict(from_attributes=True)


class ChangePassword(MealieModel):
    current_password: str = ""
    new_password: str = Field(..., min_length=8)


class GroupBase(MealieModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    model_config = ConfigDict(from_attributes=True)


class UserRatingSummary(MealieOutModel):
    recipe_id: UUID4
    rating: float | None = None
    is_favorite: Annotated[bool, Field(validate_default=True)] = False

    model_config = ConfigDict(from_attributes=True)

    @field_validator("is_favorite", mode="before")
    def convert_is_favorite(cls, v: Any) -> 
... [22934 more characters]
````
</details>

**7. Bash** 
````
grep -rnE "get_current_user|try_get_current_user|is_logged_in|validate_long_live_token|validate_file_token|create_file_token|jwt\.(decode|encode)|create_access_token|get_public_group|api_tokens|share_token|recipe_share|secret_key|calendar|websocket|webhook_time|\.users\.(get_all|page_all|multi_query)|get_by_username|repos\.users" --include=*.py . | grep -v "^./alembic" | grep -v "core/dependencies/dependencies.py\|core/security/providers"
````
<details><summary>result, 9238 chars</summary>

````
./schema/recipe/__init__.py:87:from .recipe_share_token import (
./schema/analytics/analytics.py:14:    api_tokens: int
./main.py:63:        "ws": "websockets-sansio",
./services/household_services/mealplan_ical_service.py:21:"""How often calendar apps should poll the feed (ISO 8601 duration); only a hint, some apps (e.g. Google) ignore it"""
./services/household_services/mealplan_ical_service.py:40:    """Locale of translated text, e.g. `de-DE`; needed since calendar apps don't send the user's language"""
./services/household_services/mealplan_ical_service.py:144:        # past entries would otherwise grow forever and be re-sent on every calendar poll
./services/household_services/mealplan_ical_service.py:157:        return self.build_calendar(
./services/household_services/mealplan_ical_service.py:158:            entries, query, tz, calendar_name=f"Mealie - {household.name}", group_slug=group.slug
./services/household_services/mealplan_ical_service.py:169:    def build_calendar(
./services/household_services/mealplan_ical_service.py:174:        calendar_name: str,
./services/household_services/mealplan_ical_service.py:184:            f"NAME:{_escape_text(calendar_name)}",
./services/household_services/mealplan_ical_service.py:185:            f"X-WR-CALNAME:{_escape_text(calendar_name)}",
./services/user_services/registration_service.py:47:        return self.repos.users.create(new_user)  # type: ignore
./services/user_services/registration_service.py:83:        if self.repos.users.get_by_username(registration.username):
./services/user_services/registration_service.py:85:        elif self.repos.users.get_one(registration.email, "email"):
./services/user_services/user_service.py:14:        return self.repos.users.get_locked_users()
./services/user_services/user_service.py:34:        return self.repos.users.update(user.id, user)
./services/user_services/user_service.py:39:        return self.repos.users.update(user.id, user)
./services/recipe/recipe_service.py:251:        query = self.repos.users.get_one(user_id)
./services/recipe/recipe_service.py:691:            new_owner = self.repos.users.get_one(new_user_id)
./services/scheduler/tasks/__init__.py:4:from .purge_expired_share_tokens import purge_expired_tokens
./services/scheduler/tasks/create_timeline_events.py:43:        user = repos.users.get_one(mealplan.user_id)
./services/analytics/service_analytics.py:27:            api_tokens=0,
./repos/repository_users.py:97:    def get_by_username(self, userna
... [6738 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/spec/product && cat accounts/administration/*.md accounts/users/*.md | head -400; ls accounts/administration accounts/users
````
<details><summary>result, 15089 chars</summary>

````
# AI and first-time setup

## Rules

### AI setup calls for a group

The calls under /api/admin manage a group's AI providers and prompt changes and check that a provider answers.

Verified by: integration test

#### Secrets of a provider are write-only

Answers never contain a provider's API key, and show each request header and parameter value as ********.
In an edit, an empty key or a value sent back as ******** keeps what is stored.

Why: Headers and parameters routinely carry credentials, just as the API key does.

Verified by: integration test

#### A changed base URL needs the secrets again

An edit that changes a provider's base URL is refused with 400 unless it brings a new API key and new values for any masked header or parameter.

Why: A stored secret must never be sent to a host it was not saved for.

Verified by: integration test

#### What an AI provider needs

A provider needs a non-empty name, API key and model; the base URL is optional.
The timeout is 300 by default and may not be negative.

Verified by: integration test

#### Provider names are unique within a group

A second provider with the same name in one group is refused with 409 and This item already exists.

Verified by: integration test

#### A provider is reached only through its own group

Reading a provider through the address of a group that does not own it answers 404.

Verified by: integration test

#### The prompt list shows built-in text and changes

Reading a group's prompts lists every built-in prompt with its default text, user prompts before system prompts and each by name, plus the group's change if there is one and the group-wide instructions.
An overridden prompt is flagged when the built-in text has changed since the override.

Verified by: integration test

#### Limits of a prompt change

A change either appends to or overrides a prompt, with text that is not blank and at most 20000 characters.
An unknown prompt name answers 404, and overriding the group-wide instructions, which can only be appended to, answers 400.

Verified by: integration test

#### One change per prompt, and reset is harmless

Saving a change again replaces the previous one for that prompt.
Resetting a prompt that has no change succeeds and returns the unchanged list.

Verified by: integration test

#### Testing an AI provider

POST /api/admin/debug/openai/{provider id} sends a greeting, with an optional image, to a provider of any group.
It answers 200 either way, with success and the reply,
... [12589 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/spec/product/accounts && cat administration/general.md administration/managing-users-and-households.md
````
<details><summary>result, 18673 chars</summary>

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
... [16173 more characters]
````
</details>

**10. Bash** 
````
cat users/general.md users/sign-in-and-sessions.md users/passwords-and-api-tokens.md
````
<details><summary>result, 23295 chars</summary>

````
# Rules for users and signing in

People have accounts, prove who they are by password or through an external provider, and keep their own profile.
Administrators manage the accounts.

## Goals

As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.

## Rules

### Passwords and API token secrets are not handed out

Passwords are stored only as hashes and are part of no response.
The secret of an API token is returned once, when it is created.

Verified by: integration test

### Every long-lived access has a name

Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.

Verified by: integration test

### Every way of signing in answers with the same session

Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie.
The token lasts TOKEN_TIME whichever way was used.

Verified by: integration test

### Sign-in and recovery answers don't say whether an account exists

Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.

Verified by: integration test

### Sign-in names are matched regardless of letter case

Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case.
Asking for a reset link matches the email address the same way.

Verified by: integration test

### The 8 character minimum holds only for changing a password

PUT /api/users/password refuses a new password under 8 characters with 422.
Registration, password reset, creation of an account by an administrator and the command line password change set no minimum length on the server.

Verified by: integration test

### Only the first 72 bytes of a password count

Passwords are hashed with bcrypt after being cut to 72 bytes in UTF-8, both when stored and when checked.
Two passwords that agree in those bytes both sign in.

Verified by: integration test

### Demo mode protects the default account from every route

In demo mode, updates, password changes and deletion aimed at the account with the default email address change nothing, yet are a
... [20795 more characters]
````
</details>

**11. Bash** 
````
cat users/external-sign-in.md users/accounts-and-profiles.md users/registration.md; cat administration/scheduled-tasks.md
````
<details><summary>result, 25851 chars</summary>

````
# Signing in through other services

## Rules

### Accounts created by external sign-in start without household permissions

An account created at a first LDAP, OIDC or reverse proxy sign-in lands in the default group and household without the invite, manage or organize permissions.
Only an LDAP admin filter or an OIDC admin group makes it an administrator, which brings all permissions.

Verified by: integration test

### What the provider overwrites cannot be edited

A field that each LDAP or OIDC sign-in takes from the provider is refused with 403 by every further call that would change it for such an account, with a sentence in detail.message saying where to change it.
Edits that vanished at the next sign-in looked like a bug.

Verified by: integration test

### A provider picture never stops a sign-in

Whatever goes wrong while fetching, reading or storing the OIDC picture, including a malformed value, a refused address or an undecodable image, the sign-in succeeds and the previous picture stays.

Why: The claim may be edited by the users themselves at some providers.

Verified by: integration test

### External sign-in

Signing in through a directory, an OIDC provider or a trusted reverse proxy, each only when configured.

Verified by: integration test

#### An OIDC sign-in adopts an existing account only by a verified email

OIDC sign-in takes over a matching existing account whatever its sign-in method.
It is refused unless the provider marks the email as verified, except where the administrator turned OIDC_REQUIRES_EMAIL_VERIFICATION off.

Why: A provider that lets people assert any address would otherwise let them sign in as somebody else.

Verified by: unit test

#### Signing in against an LDAP directory

With LDAP configured, the password form checks unknown names and LDAP accounts against the directory; Mealie accounts keep their own password.
The name is taken literally in the search, which must find exactly one entry within the user filter, and an empty password is refused.
A first sign-in creates an account in the default group and household from the directory's id, name and mail.
With an admin filter set, each sign-in grants or removes administrator accordingly.

Verified by: unit test

#### Signing in through an OIDC provider

/api/auth/oauth sends the browser to the provider, with PKCE, and the callback signs in.
Name, email and the user claim (default email) are required, taken from the ID token or else from the userinfo endpoint.
The us
... [23351 more characters]
````
</details>

**12. Bash** 
````
cd /work/mealie/mealie && cat core/security/providers/*.py core/security/security.py core/security/tokens.py 
````
<details><summary>result, 2193 chars</summary>

````
<persisted-output>
Output too large (30.7KB). Full output saved to: /root/.claude/projects/-work-mealie/d1f63769-0000-4a2e-880e-88cbe2e0d5d3/tool-results/bwmoxj73f.txt

Preview (first 2KB):
import abc
from datetime import timedelta

from sqlalchemy.orm.session import Session

from mealie.core.security.tokens import create_access_token
from mealie.repos.all_repositories import get_repositories
from mealie.schema.user.user import PrivateUser


class AuthProvider[T](metaclass=abc.ABCMeta):
    """Base Authentication Provider interface"""

    def __init__(self, session: Session, data: T) -> None:
        self.session = session
        self.data = data
        self.user: PrivateUser | None = None
        self.__has_tried_user = False

    @classmethod
    def __subclasshook__(cls, __subclass: type) -> bool:
        return hasattr(__subclass, "authenticate") and callable(__subclass.authenticate)

    def get_access_token(self, user: PrivateUser, remember_me: bool = False) -> tuple[str, timedelta]:
        """Mints a session token for a user who has just been authenticated.

        Every session lasts `TOKEN_TIME`. Remember-me decides whether the client keeps the token past
        the end of the browser session, not how long it is valid for, so it travels on the token as
        the `rme` claim for the client to act on — and survives refreshes intact.
        """
        return create_access_token({"sub": str(user.id), "rme": remember_me})

    def try_get_user(self, username: str) -> PrivateUser | None:
        """Try to get a user from the database, first trying username, then trying email"""
        if self.__has_tried_user:
            return self.user

        db = get_repositories(self.session, group_id=None, household_id=None)

        user = user = db.users.get_one(username, "username", any_case=True)
        if not user:
            user = db.users.get_one(username, "email", any_case=True)

        self.user = user
        return user

    @abc.abstractmethod
    def authenticate(self) -> tuple[str, timedelta] | None:
        """Attempt to authenticate a user"""
        raise NotImplementedError
from datetime import timedelta

...
</persisted-output>
````
</details>

**13. Bash** 
````
cat routes/auth/auth.py; cat routes/users/api_tokens.py routes/users/crud.py repos/repository_users.py
````
<details><summary>result, 2191 chars</summary>

````
<persisted-output>
Output too large (30.9KB). Full output saved to: /root/.claude/projects/-work-mealie/d1f63769-0000-4a2e-880e-88cbe2e0d5d3/tool-results/b06mka8bt.txt

Preview (start and end):
import hmac
import ssl
from datetime import timedelta
from typing import Annotated, Any

import httpx
import jwt
from fastapi import APIRouter, Depends, Header, Request, Response, status
from fastapi.exceptions import HTTPException
from fastapi.responses import RedirectResponse
from jwt.exceptions import PyJWTError
from pydantic import BaseModel
from sqlalchemy.orm.session import Session
from starlette.datastructures import URL, URLPath

from mealie.core import root_logger, security
[… 29KB omitted …]
        results = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in results]


class RepositoryUserRatings(GroupRepositoryGeneric[UserRatingOut, UserToRecipe]):
    # Since users can post events on recipes that belong to other households,
    # this is a group repository, rather than a household repository.

    def get_by_user(self, user_id: UUID4, favorites_only=False) -> list[UserRatingOut]:
        stmt = select(UserToRecipe).filter(UserToRecipe.user_id == user_id)
        if favorites_only:
            stmt = stmt.filter(UserToRecipe.is_favorite)

        results = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in results]

    def get_by_recipe(self, recipe_id: UUID4, favorites_only=False) -> list[UserRatingOut]:
        stmt = select(UserToRecipe).filter(UserToRecipe.recipe_id == recipe_id)
        if favorites_only:
            stmt = stmt.filter(UserToRecipe.is_favorite)

        results = self.session.execute(stmt).scalars().all()
        return [self.schema.model_validate(x) for x in results]

    def get_by_user_and_recipe(self, user_id: UUID4, recipe_id: UUID4) -> UserRatingOut | None:
        stmt = select(UserToRecipe).filter(UserToRecipe.user_id == user_id, UserToRecipe.recipe_id == recipe_id)
        result = self.session.execute(stmt).scalars().one_or_none()
        return None if result is None else self.schema.model_validate(result)
</persisted-output>
````
</details>

**14. Bash** 
````
cat core/security/providers/credentials_provider.py core/security/providers/ldap_provider.py core/security/providers/openid_provider.py 
````
<details><summary>result, 24887 chars</summary>

````
from datetime import timedelta

from sqlalchemy.orm.session import Session

from mealie.core import root_logger
from mealie.core.config import get_app_settings
from mealie.core.exceptions import UserLockedOut
from mealie.core.security.hasher import get_hasher
from mealie.core.security.providers.auth_provider import AuthProvider
from mealie.db.models.users.users import AuthMethod
from mealie.repos.all_repositories import get_repositories
from mealie.schema.user.auth import CredentialsRequest
from mealie.services.user_services.user_service import UserService


class CredentialsProvider(AuthProvider[CredentialsRequest]):
    """Authentication provider that authenticates a user the database using username/password combination"""

    _logger = root_logger.get_logger("credentials_provider")

    def __init__(self, session: Session, data: CredentialsRequest) -> None:
        super().__init__(session, data)

    def authenticate(self) -> tuple[str, timedelta] | None:
        """Attempt to authenticate a user given a username and password"""
        settings = get_app_settings()
        db = get_repositories(self.session, group_id=None, household_id=None)
        user = self.try_get_user(self.data.username)

        if not user:
            self.verify_fake_password()
            return None

        if user.auth_method != AuthMethod.MEALIE:
            self.verify_fake_password()
            self._logger.warning(
                "Found user but their auth method is not 'Mealie'. Unable to continue with credentials login"
            )
            return None

        if user.login_attemps >= settings.SECURITY_MAX_LOGIN_ATTEMPTS or user.is_locked:
            raise UserLockedOut()

        if not CredentialsProvider.verify_password(self.data.password, user.password):
            user.login_attemps += 1
            db.users.update(user.id, user)

            if user.login_attemps >= settings.SECURITY_MAX_LOGIN_ATTEMPTS:
                user_service = UserService(db)
                user_service.lock_user(user)

            return None

        user.login_attemps = 0
        user = db.users.update(user.id, user)
        return self.get_access_token(user, self.data.remember_me)  # type: ignore

    def verify_fake_password(self):
        # To prevent user enumeration we perform the verify_password computation to ensure
        # server side time is relatively constant and not vulnerable to timing attacks.
        CredentialsProvider.verify_password(
            "abc1
... [22387 more characters]
````
</details>

**15. Bash** 
````
cat core/security/providers/reverse_proxy_provider.py core/security/providers/auth_provider.py core/security/security.py 
````
<details><summary>result, 5647 chars</summary>

````
from datetime import timedelta

from mealie.core import root_logger
from mealie.core.config import get_app_settings
from mealie.core.security.providers.auth_provider import AuthProvider
from mealie.db.models.users.users import AuthMethod
from mealie.repos.all_repositories import get_repositories


class ReverseProxyProvider(AuthProvider[str]):
    """Authentication provider that trusts a username forwarded by a reverse proxy header"""

    _logger = root_logger.get_logger("reverse_proxy_provider")

    def authenticate(self) -> tuple[str, timedelta] | None:
        """Attempt to authenticate a user given a username sourced from a trusted proxy header"""
        settings = get_app_settings()
        username = self.data
        if not username:
            self._logger.debug("[ReverseProxy] No username provided in header")
            return None

        user = self.try_get_user(username)
        if user:
            return self.get_access_token(user)

        if not settings.REVERSE_PROXY_AUTH_SIGNUP_ENABLED:
            self._logger.debug("[ReverseProxy] No user found. Not creating a new user - signup is disabled.")
            return None

        self._logger.debug("[ReverseProxy] No user found. Creating new reverse proxy user.")
        repos = get_repositories(self.session, group_id=None, household_id=None)
        email = username if "@" in username else f"{username}@reverse-proxy.local"
        try:
            user = repos.users.create(
                {
                    "username": username,
                    "password": "REVERSE_PROXY",
                    "full_name": username,
                    "email": email,
                    "admin": False,
                    "auth_method": AuthMethod.REVERSE_PROXY,
                }
            )
            self.session.commit()
        except Exception as e:
            self._logger.error("[ReverseProxy] Exception while creating user: %s", e)
            return None

        return self.get_access_token(user)
import abc
from datetime import timedelta

from sqlalchemy.orm.session import Session

from mealie.core.security.tokens import create_access_token
from mealie.repos.all_repositories import get_repositories
from mealie.schema.user.user import PrivateUser


class AuthProvider[T](metaclass=abc.ABCMeta):
    """Base Authentication Provider interface"""

    def __init__(self, session: Session, data: T) -> None:
        self.session = session
        self.data = data
        self.user: PrivateU
... [3147 more characters]
````
</details>

**16. Bash** 
````
cat routes/auth/auth.py
````
<details><summary>result, 20453 chars</summary>

````
import hmac
import ssl
from datetime import timedelta
from typing import Annotated, Any

import httpx
import jwt
from fastapi import APIRouter, Depends, Header, Request, Response, status
from fastapi.exceptions import HTTPException
from fastapi.responses import RedirectResponse
from jwt.exceptions import PyJWTError
from pydantic import BaseModel
from sqlalchemy.orm.session import Session
from starlette.datastructures import URL, URLPath

from mealie.core import root_logger, security
from mealie.core.config import get_app_settings
from mealie.core.dependencies import get_auth_token, get_current_user
from mealie.core.exceptions import MissingClaimException, UserLockedOut
from mealie.core.security.providers.reverse_proxy_provider import ReverseProxyProvider
from mealie.core.security.security import get_auth_provider
from mealie.db.db_setup import generate_session
from mealie.lang import get_locale_provider
from mealie.routes._base.permissions import not_found
from mealie.routes._base.routers import UserAPIRouter
from mealie.schema.user import PrivateUser
from mealie.schema.user.auth import CredentialsRequestForm, NativeOIDCTokenRequest, OIDCNativeConfig

from .auth_cache import AuthCache

public_router = APIRouter(tags=["Users: Authentication"])
user_router = UserAPIRouter(tags=["Users: Authentication"])
logger = root_logger.get_logger("auth")


settings = get_app_settings()


def _register_native_oidc_client(oauth_registry, client_args: dict[str, Any]) -> None:
    """Register the "oidc_native" client used by the native endpoints.

    It is the web client unless OIDC_NATIVE_CLIENT_ID is set. The secretless (public) mode only applies
    when that id is set and OIDC_NATIVE_CONFIDENTIAL is false; the web client is never affected.
    """
    client_id = settings.OIDC_NATIVE_CLIENT_ID or settings.OIDC_CLIENT_ID
    client_secret = settings.OIDC_CLIENT_SECRET
    native_client_args = client_args

    if not settings.OIDC_NATIVE_CONFIDENTIAL:
        if settings.OIDC_NATIVE_CLIENT_ID:
            client_secret = None
            native_client_args = {**client_args, "token_endpoint_auth_method": "none"}
        else:
            logger.warning(
                "[OIDC] OIDC_NATIVE_CONFIDENTIAL=false has no effect without OIDC_NATIVE_CLIENT_ID; "
                "the native endpoints will use the confidential client"
            )

    oauth_registry.register(
        "oidc_native",
        client_id=client_id,
        client_secret=client_secret,
        server_me
... [17953 more characters]
````
</details>

**17. Bash** 
````
cat routes/users/api_tokens.py routes/users/crud.py repos/repository_users.py
````
<details><summary>result, 11153 chars</summary>

````
from datetime import timedelta

from fastapi import HTTPException, status

from mealie.core.security import create_access_token
from mealie.routes._base import BaseUserController, controller
from mealie.routes._base.permissions import forbidden
from mealie.routes._base.routers import UserAPIRouter
from mealie.schema.user import (
    CreateToken,
    DeleteTokenResponse,
    LongLiveTokenCreateResponse,
    LongLiveTokenIn,
    LongLiveTokenInDB,
)

router = UserAPIRouter(prefix="/users", tags=["Users: Tokens"])


@controller(router)
class UserApiTokensController(BaseUserController):
    @router.post("/api-tokens", status_code=status.HTTP_201_CREATED, response_model=LongLiveTokenCreateResponse)
    def create_api_token(
        self,
        token_params: LongLiveTokenIn,
    ):
        """Create api_token in the Database"""

        token_data = {
            "long_token": True,
            "id": str(self.user.id),
            "name": token_params.name,
            "integration_id": token_params.integration_id,
        }

        five_years = timedelta(1825)
        token, _ = create_access_token(token_data, five_years)

        token_model = CreateToken(
            name=token_params.name,
            token=token,
            user_id=self.user.id,
        )

        new_token_in_db = self.repos.api_tokens.create(token_model)

        if new_token_in_db:
            return new_token_in_db

    @router.delete("/api-tokens/{token_id}", response_model=DeleteTokenResponse)
    def delete_api_token(self, token_id: int):
        """Delete api_token from the Database"""
        token: LongLiveTokenInDB = self.repos.api_tokens.get_one(token_id)

        if not token:
            raise HTTPException(status.HTTP_404_NOT_FOUND, f"Could not locate token with id '{token_id}' in database")

        # Ownership is by user id. Comparing emails happened to work since they're unique, but it
        # keys authorization on a mutable field and loads the user relationship to do it.
        if token.user_id == self.user.id:
            deleted_token = self.repos.api_tokens.delete(token_id)
            return DeleteTokenResponse(token_delete=deleted_token.name)
        else:
            raise forbidden()
from fastapi import HTTPException, status
from pydantic import UUID4

from mealie.core.security import hash_password
from mealie.core.security.providers.credentials_provider import CredentialsProvider
from mealie.db.models.users.users import AuthMethod
from mealie.routes._base 
... [8653 more characters]
````
</details>

**18. Bash** 
````
cat routes/spa/__init__.py | sed -n 200,340p; cat routes/recipe/shared_routes.py routes/households/controller_mealplan_ical.py routes/_base/permissions.py; sed -n 90,170p routes/_base/base_controllers.py; cat routes/validators/validators.py
````
<details><summary>result, 16797 chars</summary>

````
    ]

    global __contents
    contents = __contents  # make a local copy so we don't modify the global contents
    contents = inject_recipe_json(contents, as_schema_org)
    contents = inject_meta(contents, meta_tags)

    return contents


def response_404():
    return Response(__contents, media_type="text/html", status_code=404)


def serve_recipe_with_meta_public(
    group_slug: str,
    recipe_slug: str,
    session: Session = Depends(generate_session),
):
    try:
        public_repos = AllRepositories(session)
        group = public_repos.groups.get_by_slug_or_id(group_slug)

        if not (group and group.preferences) or group.preferences.private_group:
            return response_404()

        group_repos = AllRepositories(session, group_id=group.id, household_id=None)
        recipe = group_repos.recipes.get_one(recipe_slug)

        household = group_repos.households.get_one(recipe.household_id) if recipe else None
        if not is_recipe_publicly_visible(recipe, household):
            return response_404()

        # Inject meta tags
        return Response(content_with_meta(group_slug, recipe), media_type="text/html")
    except Exception:
        return response_404()


async def serve_recipe_with_meta(
    group_slug: str,
    recipe_slug: str,
    user: PrivateUser | None = Depends(try_get_current_user),
    session: Session = Depends(generate_session),
):
    if not user or user.group_slug != group_slug:
        return serve_recipe_with_meta_public(group_slug, recipe_slug, session)

    try:
        group_repos = AllRepositories(session, group_id=user.group_id, household_id=None)

        recipe = group_repos.recipes.get_one(recipe_slug, "slug")
        if recipe is None:
            return response_404()

        # Serve contents as HTML
        return Response(content_with_meta(group_slug, recipe), media_type="text/html")
    except Exception:
        return response_404()


async def serve_shared_recipe_with_meta(group_slug: str, token_id: str, session: Session = Depends(generate_session)):
    try:
        public_repos = AllRepositories(session, group_id=None)
        token_summary = public_repos.recipe_share_tokens.get_one(token_id)
        if token_summary is None or token_summary.is_expired:
            raise Exception("Token Not Found")

        return Response(content_with_meta(group_slug, token_summary.recipe), media_type="text/html")

    except Exception:
        return response_404()


def mount_spa(app: FastAPI):
   
... [14297 more characters]
````
</details>

**19. Bash** 
````
ls services/scheduler/tasks services/event_bus_service; grep -rn "\.email\b\|send_\w*(" --include=*.py services routes | grep -v "^services/email" | head -40; ls alembic/versions | tail -3; cd .. && ls tests tests/* tests/integration_tests/user_tests tests/integration_tests/admin_tests; grep -rln "mealie/paused\|api_routes.admin_users" tests | head
````
<details><summary>result, 5533 chars</summary>

````
services/event_bus_service:
__init__.py
__pycache__
event_bus_listeners.py
event_bus_service.py
event_types.py
publisher.py

services/scheduler/tasks:
__init__.py
__pycache__
create_timeline_events.py
delete_old_checked_shopping_list_items.py
post_webhooks.py
purge_expired_share_tokens.py
purge_group_exports.py
purge_password_reset.py
purge_registration.py
reset_locked_users.py
services/user_services/registration_service.py:33:            email=self.registration.email,
services/user_services/registration_service.py:85:        elif self.repos.users.get_one(registration.email, "email"):
services/user_services/registration_service.py:86:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})
services/user_services/password_reset_service.py:14:from mealie.services.email import EmailService
services/user_services/password_reset_service.py:57:    def send_reset_email(self, email: str, accept_language: str | None = None) -> None:
services/user_services/password_reset_service.py:66:            email_service.send_forgot_password(email, reset_url)
routes/admin/admin_management_users.py:48:        elif self.repos.users.get_one(data.email, "email"):
routes/admin/admin_management_users.py:49:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})
routes/admin/admin_management_users.py:81:        token_entry = f_service.generate_reset_token(email.email)
routes/admin/admin_email.py:6:from mealie.schema.admin.email import EmailReady, EmailSuccess, EmailTest
routes/admin/admin_email.py:7:from mealie.services.email import EmailService
routes/admin/admin_email.py:20:    async def send_test_email(
routes/admin/admin_email.py:30:            status = service.send_test_email(data.email)
routes/users/registration.py:40:            document_data=EventUserSignupData(username=result.username, email=result.email),
routes/users/forgot_password.py:13:def _send_reset_email(email: str, accept_language: str | None) -> None:
routes/users/forgot_password.py:16:        PasswordResetService(session).send_reset_email(email, accept_language)
routes/users/forgot_password.py:28:    bg_tasks.add_task(_send_reset_email, email.email, accept_language)
routes/households/controller_invitations.py:17:from mealie.services.email.email_service import EmailService
routes/households/controller_invitations.py:81:            success = email_service.send_invitation(address=invite.email, invitation
... [3033 more characters]
````
</details>

**20. Bash** 
````
grep -rn "is_logged_in\|long_token\|created_by\|createdBy\|CreatedBy" mealie --include=*.py | grep -v alembic; cat mealie/routes/households/controller_household_self_service.py mealie/routes/_base/routers.py; sed -n 170,200p mealie/routes/_base/base_controllers.py; cat mealie/db/models/group/invite_tokens.py mealie/db/models/household/invite*.py 2>/dev/null; cat mealie/routes/households/controller_invitations.py; cat mealie/db/models/_model_utils/auto_init.py mealie/db/models/_model_utils/datetime.py; cat tests/integration_tests/test_route_permissions.py | head -80; grep -n "admin/users\|unlock" -B2 -A2 tests/integration_tests/test_route_permissions.py; cat mealie/alembic/versions/2026-11-25*
````
<details><summary>result, 29747 chars</summary>

````
mealie/repos/repository_meals.py:208:            created_by_id = {entry.id: entry for entry in self.session.scalars(stmt)}
mealie/repos/repository_meals.py:210:                created=[self.schema.model_validate(created_by_id[entry.id]) for entry in copies],
mealie/core/dependencies/dependencies.py:35:def is_logged_in(token: str = Depends(oauth2_scheme_soft_fail), session=Depends(generate_session)) -> bool:
mealie/core/dependencies/dependencies.py:51:        long_token: str = payload.get("long_token")
mealie/core/dependencies/dependencies.py:53:        if long_token is not None:
mealie/core/dependencies/dependencies.py:109:        long_token: str | None = payload.get("long_token")
mealie/core/dependencies/dependencies.py:111:        if long_token is not None:
mealie/routes/users/api_tokens.py:30:            "long_token": True,
mealie/routes/auth/auth.py:466:    if payload.get("long_token"):
from functools import cached_property

from fastapi import Depends, HTTPException, status

from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.permissions import Perm, require
from mealie.routes._base.routers import UserAPIRouter
from mealie.schema.household import HouseholdOut, HouseholdRecipeSummary
from mealie.schema.household.household_permissions import SetPermissions
from mealie.schema.household.household_preferences import HouseholdPreferencesOut, HouseholdPreferencesUpdate
from mealie.schema.household.household_statistics import HouseholdStatistics
from mealie.schema.response.pagination import PaginationBase, PaginationQuery
from mealie.schema.user.user import UserOut
from mealie.services.household_services.household_service import HouseholdService
from mealie.services.query_filter.builder import QueryFilterBuilder

router = UserAPIRouter(prefix="/households", tags=["Households: Self Service"])


@controller(router)
class HouseholdSelfServiceController(BaseUserController):
    @cached_property
    def service(self) -> HouseholdService:
        return HouseholdService(self.group_id, self.household_id, self.repos)

    @router.get("/self", response_model=HouseholdOut)
    def get_logged_in_user_household(self):
        """Returns the Household Data for the Current User"""
        return self.household

    @router.get("/self/recipes/{recipe_slug}", response_model=HouseholdRecipeSummary)
    def get_household_recipe(self, recipe_slug: str):
        """Returns recipe data 
... [27247 more characters]
````
</details>

**21. Bash** 
````
cat tests/fixtures/fixture_users.py | head -120; sed -n 1,60p tests/integration_tests/admin_tests/test_admin_user_actions.py; grep -n "exceptions\|permission" -A8 mealie/lang/messages/en-US.json | head -60; grep -rn "user_dict\|class TestUser" tests/utils/fixture_schemas.py; grep -rn "paused\|create_file_token" mealie tests | head; grep -n "version_num\|revision\|a136609cde0f" tests/unit_tests/test_alembic.py mealie/services/backups_v2/alchemy_exporter.py | head
````
<details><summary>result, 8537 chars</summary>

````
import json
from collections.abc import Generator
from uuid import UUID

from pytest import fixture
from sqlalchemy.orm import Session
from starlette.testclient import TestClient

from mealie.db.db_setup import session_context
from mealie.db.models.users.users import AuthMethod
from mealie.repos.all_repositories import get_repositories
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_string


def build_unique_user(session: Session, group: str, api_client: TestClient) -> utils.TestUser:
    group = group or random_string(12)

    registration = utils.user_registration_factory()
    response = api_client.post("/api/users/register", json=registration.model_dump(by_alias=True))
    assert response.status_code == 201

    form_data = {"username": registration.username, "password": registration.password}

    token = utils.login(form_data, api_client)

    user_data = api_client.get(api_routes.users_self, headers=token).json()
    assert token is not None

    user_id = user_data.get("id")
    group_id = user_data.get("groupId")
    household_id = user_data.get("householdId")

    if not isinstance(user_id, UUID):
        user_id = UUID(user_id)
    if not isinstance(group_id, UUID):
        group_id = UUID(group_id)
    if not isinstance(household_id, UUID):
        household_id = UUID(household_id)

    return utils.TestUser(
        _group_id=group_id,
        _household_id=household_id,
        user_id=user_id,
        email=user_data.get("email"),
        username=user_data.get("username"),
        full_name=user_data.get("fullName"),
        password=registration.password,
        token=token,
        repos=get_repositories(session, group_id=group_id, household_id=household_id),
    )


@fixture(scope="module")
def h2_user(session: Session, admin_token, api_client: TestClient, unique_user: utils.TestUser):
    """Another user in the same group as `unique_user`, but in a different household"""
    group = api_client.get(api_routes.groups_self, headers=unique_user.token).json()
    household_name = random_string(12)
    api_client.post(
        api_routes.admin_households,
        json={
            "name": household_name,
            "groupId": group["id"],
        },
        headers=admin_token,
    )

    user_data = {
        "fullName": utils.random_string(),
        "username": utils.random_string(),
        "email": utils.random_email(),
        "password": "useruser",
        "group": group["name"],

... [6037 more characters]
````
</details>

**22. Bash** 
````
cat mealie/schema/household/household.py; grep -rn "administrator\|What an administrator does" spec/product --include=*.md | head; ls mealie/db/models/household; grep -n "household" mealie/routes/households/__init__.py | head -30
````
<details><summary>result, 4868 chars</summary>

````
from datetime import datetime
from typing import Annotated

from pydantic import UUID4, ConfigDict, StringConstraints, field_validator
from sqlalchemy.orm import joinedload, selectinload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.household import Household, HouseholdToRecipe
from mealie.db.models.users.users import User
from mealie.schema._mealie.mealie_model import MealieModel, MealieOutModel
from mealie.schema.household.webhook import WebhookOut
from mealie.schema.response.pagination import PaginationBase

from .household_preferences import HouseholdPreferencesOut, HouseholdPreferencesUpdate


class HouseholdRecipeBase(MealieModel):
    last_made: datetime | None = None


class HouseholdRecipeSummary(HouseholdRecipeBase, MealieOutModel):
    recipe_id: UUID4
    model_config = ConfigDict(from_attributes=True)


class HouseholdRecipeCreate(HouseholdRecipeBase):
    household_id: UUID4
    recipe_id: UUID4


class HouseholdRecipeUpdate(HouseholdRecipeBase): ...


class HouseholdRecipeOut(HouseholdRecipeCreate, MealieOutModel):
    id: UUID4
    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [
            joinedload(HouseholdToRecipe.household),
        ]


class HouseholdCreate(MealieModel):
    group_id: UUID4 | None = None
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    model_config = ConfigDict(from_attributes=True)


class HouseholdSave(HouseholdCreate):
    group_id: UUID4


class HouseholdUpdate(HouseholdSave):
    id: UUID4
    slug: str


class HouseholdAdminUpdate(HouseholdSave):
    id: UUID4
    preferences: HouseholdPreferencesUpdate | None = None


class HouseholdSummary(HouseholdUpdate, MealieOutModel):
    preferences: HouseholdPreferencesOut | None = None
    model_config = ConfigDict(from_attributes=True)


class HouseholdUserSummary(MealieOutModel):
    id: UUID4
    full_name: str
    model_config = ConfigDict(from_attributes=True)


class HouseholdOut(HouseholdSummary, MealieOutModel):
    group: str
    users: list[HouseholdUserSummary] | None = None
    webhooks: list[WebhookOut] = []
    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [
            joinedload(Household.group),
            joinedload(Household.webhooks),
            joinedload(Household.preferences),
            selectinload(Household.
... [2368 more characters]
````
</details>

**23. Bash** 
````
cat mealie/routes/admin/__init__.py mealie/routes/__init__.py; sed -n 80,400p tests/integration_tests/test_route_permissions.py; sed -n 140,200p tests/unit_tests/test_security.py; cat mealie/db/models/users/__init__.py; sed -n 1,80p mealie/db/models/_model_base.py; cat mealie/schema/_mealie/mealie_model.py | sed -n 1,90p; ls dev/code-generation; grep -rn "validate_file_token" tests
````
<details><summary>result, 13320 chars</summary>

````
from mealie.routes._base.routers import AdminAPIRouter

from . import (
    admin_about,
    admin_backups,
    admin_debug,
    admin_email,
    admin_maintenance,
    admin_management_ai_providers,
    admin_management_groups,
    admin_management_households,
    admin_management_users,
)

router = AdminAPIRouter(prefix="/admin")

router.include_router(admin_about.router, tags=["Admin: About"])
router.include_router(admin_management_users.router, tags=["Admin: Manage Users"])
router.include_router(admin_management_households.router, tags=["Admin: Manage Households"])
router.include_router(admin_management_groups.router, tags=["Admin: Manage Groups"])
router.include_router(admin_management_ai_providers.router)
router.include_router(admin_email.router, tags=["Admin: Email"])
router.include_router(admin_backups.router, tags=["Admin: Backups"])
router.include_router(admin_maintenance.router, tags=["Admin: Maintenance"])
router.include_router(admin_debug.router, tags=["Admin: Debug"])
from fastapi import APIRouter

from . import (
    admin,
    app,
    auth,
    comments,
    explore,
    groups,
    households,
    organizers,
    parser,
    recipe,
    shared,
    unit_and_foods,
    users,
    validators,
)

router = APIRouter(prefix="/api")

router.include_router(app.router)
router.include_router(auth.router)
router.include_router(users.router)
router.include_router(households.router)
router.include_router(groups.router)
router.include_router(recipe.router)
router.include_router(organizers.router)
router.include_router(shared.router)
router.include_router(comments.router)
router.include_router(parser.router)
router.include_router(unit_and_foods.router)
router.include_router(admin.router)
router.include_router(validators.router)
router.include_router(explore.router)
        "POST    /api/households/webhooks",
        "POST    /api/households/webhooks/rerun",
        "GET     /api/households/webhooks/{item_id}",
        "PUT     /api/households/webhooks/{item_id}",
        "DELETE  /api/households/webhooks/{item_id}",
        "POST    /api/households/webhooks/{item_id}/test",
    },
}


def declared_route_permissions() -> dict[Perm, set[str]]:
    # FastAPI includes routers lazily, so `app.routes` holds the included routers rather than their routes.
    declared: dict[Perm, set[str]] = {}
    for route in iter_route_contexts(app.routes):
        if not isinstance(route.route, APIRoute):
            continue

        for dependency in route.dependant.depe
... [10820 more characters]
````
</details>

**24. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re, json, pathlib
def sub(path, old, new, count=1):
    p=pathlib.Path(path); s=p.read_text()
    assert s.count(old)==count, (path, old, s.count(old))
    p.write_text(s.replace(old,new))

m='mealie/db/models/users/users.py'
sub(m,'''    from .password_reset import PasswordResetModel
''','''    from .password_reset import PasswordResetModel
    from .pause_change import UserPauseChange
''')
sub(m,'''    # Announcements
    show_announcements''','''    paused: Mapped[bool] = mapped_column(Boolean, default=False, server_default=false(), nullable=False)
    """A paused account can't be used in any way. Only `RepositoryUsers.set_paused` changes this."""

    # Announcements
    show_announcements''')
sub(m,'''    owned_recipes_id: Mapped''','''    pause_changes: Mapped[list[UserPauseChange]] = orm.relationship("UserPauseChange", **sp_args)

    owned_recipes_id: Mapped''')
sub(m,'''            "household",
        }''','''            "household",
            "paused",
        }''')
sub(m,'String, orm, select\n','String, false, orm, select\n')
sub('mealie/db/models/users/__init__.py','from .password_reset import *\n','from .password_reset import *\nfrom .pause_change import *\n')
pathlib.Path('mealie/db/models/users/pause_change.py').write_text('''from typing import TYPE_CHECKING

from sqlalchemy import Boolean, ForeignKey, String, orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, SqlAlchemyBase
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from .users import User


class UserPauseChange(SqlAlchemyBase, BaseMixins):
    """One pause or resume of an account, kept for the people who manage its household"""

    __tablename__ = "user_pause_changes"
    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)

    user_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
    user: Mapped[User] = orm.relationship("User", back_populates="pause_changes")
    paused: Mapped[bool] = mapped_column(Boolean, nullable=False)

    # the administrator, deliberately not a foreign key: the record outlives their account
    created_by_id: Mapped[GUID] = mapped_column(GUID, nullable=False)
    created_by_name: Mapped[str | None] = mapped_column(String)

    def __init__(self, user_id, paused: bool, created_by_id, created_by_name: str | None) -> None:
        self.user_id = user_id
        self.paused = paused
        self.created_by_id = created_by_id
        self.created_by_name = created_by_name
''')

pathlib.Path('mealie/alembic/versions/2027-01-01-00.00.00_5b1f0c7d9a42_add_user_pause.py').write_text('''"""add user pause

Revision ID: 5b1f0c7d9a42
Revises: a136609cde0f
Create Date: 2027-01-01 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

import mealie.db.migration_types

# revision identifiers, used by Alembic.
revision = "5b1f0c7d9a42"
down_revision: str | None = "a136609cde0f"
branch_labels: 
... [14506 more characters]
````
<details><summary>result, 2969 chars</summary>

````
mealie/db/migration_types.py
}

Node.js v22.23.5
[ELIFECYCLE] Command failed with exit code 1.
[ELIFECYCLE] Command failed with exit code 1.
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/main.py", line 59, in <module>
    main()
    ~~~~^^
  File "/work/mealie/dev/code-generation/main.py", line 55, in main
    func()
    ~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 265, in main
    generate_typescript_types()
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 240, in generate_typescript_types
    subprocess.run(
    ~~~~~~~~~~~~~~^
        ["pnpm", "lint", "--fix", *(str(path) for path in out_paths)],
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        check=True,
        ^^^^^^^^^^^
        cwd=PROJECT_DIR / "frontend",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix']' returned non-zero exit status 1.
On branch pause-change
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   mealie/core/dependencies/dependencies.py
	modified:   mealie/core/security/providers/auth_provider.py
	modified:   mealie/core/security/security.py
	modified:   mealie/db/models/users/__init__.py
	modified:   mealie/db/models/users/users.py
	modified:   mealie/lang/messages/en-US.json
	modified:   mealie/repos/repository_users.py
	modified:   mealie/routes/__init__.py
	modified:   mealie/routes/_base/permissions.py
	modified:   mealie/routes/admin/admin_backups.py
	modified:   mealie/routes/households/controller_household_self_service.py
	modified:   mealie/routes/recipe/bulk_actions.py
	modified:   mealie/schema/_mealie/__init__.py
	modified:   mealie/schema/admin/__init__.py
	modified:   mealie/schema/group/__init__.py
	modified:   mealie/schema/household/__init__.py
	modified:   mealie/schema/meal_plan/__init__.py
	modified:   mealie/schema/openai/__init__.py
	modified:   mealie/schema/recipe/__init__.py
	modified:   mealie/schema/response/__init__.py
	modified:   mealie/schema/user/__init__.py
	modified:   mealie/schema/user/user.py
	modified:
... [469 more characters]
````
</details>

**25. Bash** 
````
git diff --stat mealie/schema/*/__init__.py; git diff mealie/schema/household/__init__.py mealie/schema/user/__init__.py | head -60; grep -n "def generate\|funcs\|gen_\w*" dev/code-generation/main.py | head -20; ls tests/utils/api_routes
````
<details><summary>result, 3233 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |  8 +--
 mealie/schema/admin/__init__.py     | 16 +++---
 mealie/schema/group/__init__.py     |  6 +--
 mealie/schema/household/__init__.py | 53 ++++++++++----------
 mealie/schema/meal_plan/__init__.py | 12 ++---
 mealie/schema/openai/__init__.py    |  6 +--
 mealie/schema/recipe/__init__.py    | 98 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  |  2 +-
 mealie/schema/user/__init__.py      | 12 ++---
 9 files changed, 108 insertions(+), 105 deletions(-)
diff --git a/mealie/schema/household/__init__.py b/mealie/schema/household/__init__.py
index 7e1ac90..bb0b97f 100644
--- a/mealie/schema/household/__init__.py
+++ b/mealie/schema/household/__init__.py
@@ -66,18 +66,37 @@ from .household_preferences import (
 )
 from .household_statistics import HouseholdStatistics
 from .invite_token import EmailInvitation, EmailInvitationResponse, InviteTokenCreate, InviteTokenOut, InviteTokenSave
+from .pause_change import PauseChangeAuthor, PauseChangeOut
 from .webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave, WebhookType
 
 __all__ = [
-    "HouseholdPreferencesCreate",
-    "HouseholdPreferencesOut",
-    "HouseholdPreferencesSave",
-    "HouseholdPreferencesUpdate",
+    "HouseholdAdminUpdate",
+    "HouseholdCreate",
+    "HouseholdOut",
+    "HouseholdPagination",
+    "HouseholdRecipeBase",
+    "HouseholdRecipeCreate",
+    "HouseholdRecipeOut",
+    "HouseholdRecipeSummary",
+    "HouseholdRecipeUpdate",
+    "HouseholdSave",
+    "HouseholdSummary",
+    "HouseholdUpdate",
+    "HouseholdUserSummary",
     "WebhookCreate",
     "WebhookOut",
     "WebhookPagination",
     "WebhookSave",
     "WebhookType",
+    "HouseholdStatistics",
+    "PauseChangeAuthor",
+    "PauseChangeOut",
+    "GroupRecipeActionCreate",
+    "GroupRecipeActionOut",
+    "GroupRecipeActionPagination",
+    "GroupRecipeActionPayload",
+    "GroupRecipeActionSave",
+    "GroupRecipeActionType",
     "GroupEventNotifierCreate",
     "GroupEventNotifierOptions",
     "GroupEventNotifierOptionsOut",
@@ -86,7 +105,11 @@ __all__ = [
     "GroupEventNotifierSave",
     "GroupEventNotifierUpdate",
     "GroupEventPagination",
-    "HouseholdStatistics",
+    "HouseholdPreferencesCreate",
+    "HouseholdPreferencesOut",
+    "HouseholdPreferencesSave",
+    "HouseholdPreferencesUpdate",
+    "SetPermissions",
     "ShoppingListAddRecipeParams",
     "ShoppingListAddRecipeParamsBulk",
     "ShoppingListCrea
... [733 more characters]
````
</details>

**26. Bash** 
````
git checkout -q mealie/schema/*/__init__.py && python3 - <<'EOF'
import pathlib
p=pathlib.Path('mealie/schema/household/__init__.py'); s=p.read_text()
s=s.replace('InviteTokenOut, InviteTokenSave\n','InviteTokenOut, InviteTokenSave\nfrom .pause_change import PauseChangeAuthor, PauseChangeOut\n')
s=s.replace('    "HouseholdStatistics",\n','    "HouseholdStatistics",\n    "PauseChangeAuthor",\n    "PauseChangeOut",\n')
p.write_text(s)
EOF
sed -n 15,60p dev/code-generation/main.py; uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | tail -5; git status --short
cat > tests/integration_tests/admin_tests/test_admin_user_pause.py <<'EOF'
from pathlib import Path
from uuid import uuid4

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient

from mealie.core.config import get_app_settings
from mealie.core.dependencies.dependencies import validate_file_token
from mealie.core.security import create_file_token
from mealie.core.security.providers.openid_provider import OpenIDProvider
from mealie.core.security.providers.reverse_proxy_provider import ReverseProxyProvider
from mealie.db.db_setup import session_context
from mealie.lang.providers import get_locale_provider
from mealie.repos.all_repositories import get_repositories
from tests import utils
from tests.fixtures.fixture_users import build_unique_user
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


@pytest.fixture()
def user(api_client: TestClient):
    with session_context() as session:
        yield build_unique_user(session, random_string(), api_client)


def pause_url(user_id) -> str:
    return f"/api/admin/users/{user_id}/pause"


def resume_url(user_id) -> str:
    return f"/api/admin/users/{user_id}/resume"


def message(key: str) -> str:
    return get_locale_provider().t(f"exceptions.{key}")


def sign_in(api_client: TestClient, user: TestUser):
    return api_client.post(api_routes.auth_token, data={"username": user.username, "password": user.password})


def create_api_token(api_client: TestClient, headers: dict) -> dict:
    response = api_client.post(api_routes.users_api_tokens, json={"name": random_string()}, headers=headers)
    assert response.status_code == 201
    return {"Authorization": f"Bearer {response.json()['token']}"}


def test_paused_account_is_shut_out_until_resumed(api_client: TestClient, admin_user: TestUser, user: TestUser):
    session_headers = user.token
    api_token = create_api_token(api_client, session_headers)
    cookie = {"Cookie": f"mealie.access_token={session_headers['Authorization'].removeprefix('Bearer ')}"}
    file_token = create_file_token(Path(__file__), user.user_id)

    response = api_client.post(pause_url(user.user_id), headers=admin_user.token)
    assert response.status_code == 200
    assert response.json()["id"] == str(user.user_id)
    assert response.json()["paused"] is True
    api_client.cookies.c
... [8137 more characters]
````
<details><summary>result, 4029 chars</summary>

````
def main():
    parser = argparse.ArgumentParser(description="Run code generators")
    parser.add_argument(
        "generators",
        nargs="*",
        help="Specific generators to run (schema, types, locales, unit-systems, data-paths, routes, crowdin-approvals). If none specified, all except crowdin-approvals will run.",  # noqa: E501 - long line
    )
    args = parser.parse_args()

    # Define all available generators
    all_generators = {
        "schema": (gen_py_schema_exports.main, "schema exports"),
        "types": (gen_ts_types.main, "frontend types"),
        "locales": (gen_ts_locales.main, "locales"),
        "unit-systems": (gen_ts_unit_systems.main, "unit systems"),
        "data-paths": (gen_py_pytest_data_paths.main, "test data paths"),
        "routes": (gen_py_pytest_routes.main, "pytest routes"),
        "crowdin-approvals": (gen_ts_locales.remove_crowdin_approvals, "Crowdin approval removal"),
    }

    # Changes Crowdin rather than local files, so it only runs when requested
    opt_in_generators = {"crowdin-approvals"}

    # Determine which generators to run
    if args.generators:
        # Validate requested generators
        invalid_generators = [g for g in args.generators if g not in all_generators]
        if invalid_generators:
            log.error(f"Invalid generator(s): {', '.join(invalid_generators)}")
            log.info(f"Available generators: {', '.join(all_generators.keys())}")
            return

        generators_to_run = [(all_generators[g][0], all_generators[g][1]) for g in args.generators]
    else:
        # Run all generators (default behavior)
        generators_to_run = [value for key, value in all_generators.items() if key not in opt_in_generators]

    # Run the selected generators
    for func, name in generators_to_run:
        log.info(f"Generating {name}...")
        func()


if __name__ == "__main__":
    main()
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M mealie/core/dependencies/dependencies.py
 M mealie/core/security/providers/auth_provider.py
 M mealie/core/security/security.py
 M mealie/db/models/users/__init__.py
 M mealie/db/models/users/users.py
 M mealie/l
... [1529 more characters]
````
</details>

**27. Bash** 
````
sed -i 's/^router = UserAPIRouter(/router = APIRouter(/; s/^from mealie.routes._base.routers import UserAPIRouter\n//' mealie/routes/admin/admin_user_pause.py && sed -i '/^from mealie.routes._base.routers import UserAPIRouter$/d; s/^from fastapi import Depends, HTTPException, status$/from fastapi import APIRouter, Depends, HTTPException, status/' mealie/routes/admin/admin_user_pause.py && uv run --frozen ruff format mealie tests/integration_tests; uv run --frozen ruff check mealie tests; PRODUCTION=false uv run --frozen python dev/code-generation/main.py data-paths routes 2>&1 | tail -5; git status --short; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_pause.py tests/integration_tests/test_route_permissions.py 2>&1 | grep -v Warn | tail -30
````
<details><summary>result, 5798 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.26ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 578 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted
[01/01/27 19:23:04] INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
 M mealie/core/dependencies/dependencies.py
 M mealie/core/security/providers/auth_provider.py
 M mealie/core/security/security.py
 M mealie/db/models/users/__init__.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/__init__.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/admin/admin_backups.py
 M mealie/routes/households/controller_household_self_service.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/schema/household/__init__.py
 M mealie/schema/user/user.py
 M mealie/services/user_services/password_reset_service.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2027-01-01-00.00.00_5b1f0c7d9a42_add_user_pause.py
?? mealie/db/models/users/pause_change.py
?? mealie/routes/admin/admin_user_pause.py
?? mealie/schema/household/pause_change.py
?? tests/integration_tests/admin_tests/test_admin_user_pause.py
[INFO|migration|L611] 2027-01-01T19:23:23: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T19:23:23: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T19:23:23: Secrets directory '/run/secrets' does not ex
... [3298 more characters]
````
</details>

**28. Bash** 
````
git diff --stat tests/utils; git diff tests/utils | head -60; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_pause.py tests/integration_tests/test_route_permissions.py >/tmp/t.log 2>&1; grep -E "passed|failed|^FAILED|^E |Error" /tmp/t.log | head -40
````
<details><summary>result, 2032 chars</summary>

````
 tests/utils/api_routes/__init__.py | 12 ++++++++++++
 1 file changed, 12 insertions(+)
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..cd02629 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -121,6 +121,8 @@ households_mealplans_today = "/api/households/mealplans/today"
 """`/api/households/mealplans/today`"""
 households_members = "/api/households/members"
 """`/api/households/members`"""
+households_pause_changes = "/api/households/pause-changes"
+"""`/api/households/pause-changes`"""
 households_permissions = "/api/households/permissions"
 """`/api/households/permissions`"""
 households_preferences = "/api/households/preferences"
@@ -279,6 +281,16 @@ def admin_users_item_id(item_id):
     return f"{prefix}/admin/users/{item_id}"
 
 
+def admin_users_item_id_pause(item_id):
+    """`/api/admin/users/{item_id}/pause`"""
+    return f"{prefix}/admin/users/{item_id}/pause"
+
+
+def admin_users_item_id_resume(item_id):
+    """`/api/admin/users/{item_id}/resume`"""
+    return f"{prefix}/admin/users/{item_id}/resume"
+
+
 def comments_item_id(item_id):
     """`/api/comments/{item_id}`"""
     return f"{prefix}/comments/{item_id}"
E   AttributeError: property 'OIDC_REQUIRES_GROUP_CLAIM' of 'AppSettings' object has no setter
.venv/lib/python3.14/site-packages/pydantic/main.py:1157: AttributeError
E           AssertionError: assert 403 == 401
E            +  where 403 = <Response [403 Forbidden]>.status_code
E            +    where <Response [403 Forbidden]> = post('/api/admin/users/99ddbcef-2013-4273-a308-c0723104345a/pause')
E            +      where post = <starlette.testclient.TestClient object at 0x7f25c5298980>.post
tests/integration_tests/admin_tests/test_admin_user_pause.py:125: AssertionError
FAILED tests/integration_tests/admin_tests/test_admin_user_pause.py::test_paused_account_is_refused_by_external_sign_in
FAILED tests/integration_tests/admin_tests/test_admin_user_pause.py::test_pause_refusals
````
</details>

**29. Bash** 
````
python3 - <<'EOF'
import pathlib,re
p=pathlib.Path('tests/integration_tests/admin_tests/test_admin_user_pause.py'); s=p.read_text()
a=s.index('def pause_url'); b=s.index('def message(')
s=s[:a]+s[b:]
s=s.replace('pause_url(','api_routes.admin_users_item_id_pause(').replace('resume_url(','api_routes.admin_users_item_id_resume(')
s=s.replace('url = "/api/households/pause-changes"','url = api_routes.households_pause_changes')
s=s.replace('    monkeypatch.setattr(get_app_settings(), "OIDC_REQUIRES_GROUP_CLAIM", False)\n','')
s=s.replace('''        assert api_client.post(url).status_code == 401
''','''        api_client.cookies.clear()
        assert api_client.post(url).status_code == 401
''')
p.write_text(s)
EOF
uv run --frozen ruff format tests/integration_tests >/dev/null 2>&1; uv run --frozen ruff check tests/integration_tests/admin_tests; uv run --frozen mypy mealie 2>&1 | tail -15
F="tests/integration_tests/admin_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/user_tests tests/integration_tests/test_openapi.py tests/unit_tests/test_security.py tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests tests/integration_tests/user_household_tests tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py tests/integration_tests/test_validators.py"
ls -d $F; uv run --frozen pytest -q -p no:logging -n 2 $F >/tmp/t.log 2>&1; grep -E "passed|^FAILED|^ERROR" /tmp/t.log | tail -40; git status --short
````
<details><summary>result, 2245 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.25ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 494 source files
tests/integration_tests/admin_tests
tests/integration_tests/test_openapi.py
tests/integration_tests/test_route_permissions.py
tests/integration_tests/test_validators.py
tests/integration_tests/user_household_tests
tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py
tests/integration_tests/user_tests
tests/unit_tests/repository_tests
tests/unit_tests/services_tests/backup_v2_tests
tests/unit_tests/test_alembic.py
tests/unit_tests/test_security.py
 M mealie/core/dependencies/dependencies.py
 M mealie/core/security/providers/auth_provider.py
 M mealie/core/security/security.py
 M mealie/db/models/users/__init__.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/__init__.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/admin/admin_backups.py
 M mealie/routes/households/controller_household_self_service.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/schema/household/__init__.py
 M mealie/schema/user/user.py
 M mealie/services/user_services/password_reset_service.py
 M tests/integration_tests/test_route_permissions.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2027-01-01-00.00.00_5b1f0c7d9a42_add_user_pause.py
?? mealie/db/models/users/pause_change.py
?? mealie/routes/admin/admin_user_pause.py
?? mealie/schema/household/pause_change.py
?? tests/integration_tests/admin_tests/test_admin_user_pause.py
````
</details>

The code type-checks and lints clean. The wider test run ended without a summary line, so I'm reading its log.


**30. Bash** 
````
wc -l /tmp/t.log; grep -vE "^\[(INFO|WARNING|DEBUG)" /tmp/t.log | tail -30
````
<details><summary>result, 2153 chars</summary>

````
118 /tmp/t.log
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
bringing up nodes...
bringing up nodes...

........................................................................ [  9%]
........................................................................ [ 19%]
..................................................sssssssss............. [ 28%]
........................................................................ [ 38%]
........................................................................ [ 47%]
........................................................................ [ 57%]
........................................................................ [ 66%]
........................................................................ [ 76%]
........................................................................ [ 85%]
........................................................................ [ 95%]
.....................................                                    [100%]
=========================== short test summary info ============================
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:263: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:284: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:292: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:313: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:321: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:347: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:374: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:400: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:426: requires ldap service in github actions
````
</details>

All of those tests pass; the only skips need an LDAP server. Now the spec: a new section for pausing, plus fixes to existing sentences that pausing makes wrong.


**31. Bash** 
````
cat > /tmp/spec.py <<'EOF'
import pathlib
def sub(path, old, new):
    p=pathlib.Path('spec/product/accounts/'+path); s=p.read_text()
    assert s.count(old)==1,(path,old,s.count(old)); p.write_text(s.replace(old,new))
m='administration/managing-users-and-households.md'
sub(m,'''### Group and household calls''','''### Pausing an account

An administrator pauses an account to keep its owner out without deleting it, and resumes it later.

Verified by: integration test

#### Nobody gets in with a paused account

Every way of signing in refuses it, and what was handed out before does not work either: sessions, API tokens, download links and password reset links.
A refused sign-in or download answers 401 and a reset link 400, as if the password, token or link were wrong.

Verified by: integration test

#### What a paused account made stays

Its recipes, plans, lists and everything else stay and work for everybody else as before.
Share links and the household's calendar feed keep working, and so does an invitation link the account had made.

Verified by: integration test

#### Resuming gives the account back as it was

After resuming, the password, API tokens and external sign-in work again.
So do sessions, download links and reset links from before the pause that have not expired in the meantime.

Verified by: integration test

#### How an account is paused and resumed

POST /api/admin/users/{id}/pause and /resume answer with the account, whose paused says which it is; editing an account does not change it.
Pausing a paused account or resuming one that is not paused answers 409, and an unknown id 404.
Administrators may pause themselves.
In demo mode the default user stays as it is.

Verified by: integration test

#### Pausing takes a signed-in administrator

An API token gets 403, also an administrator's.
Anybody else gets 403 with a sentence naming the administrator permission.

Verified by: integration test

#### The last administrator cannot be paused

Pausing answers 400 if no other administrator would be left who can sign in: one who is not paused and, with the Mealie sign-in method, not locked.

Verified by: integration test

#### Household managers see who was paused

Those who may manage a household can read, newest first, every pause and resume of the accounts now in it: whose, which of the two, when, and createdBy.
Others get 403 with a sentence naming that permission.
The record goes when the account is deleted.

Verified by: integration test

### Group and household calls''')
sub(m,'''PUT /api/admin/users/{id} takes the full user.
Optional values left out fall back''','''PUT /api/admin/users/{id} takes the full user.
Optional values left out, except [paused](#how-an-account-is-paused-and-resumed), fall back''')

p='users/passwords-and-api-tokens.md'
sub(p,'''API tokens stay valid and are revoked one by one.
''','''API tokens stay valid and are revoked one by one, or [shut out with the whole account](../administration/managing-users-and-ho
... [1970 more characters]
````
<details><summary>result, 3594 chars</summary>

````
spec/product/accounts/administration/scheduled-tasks.md:20:Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
spec/product/accounts/administration/backups-and-maintenance.md:55:#### A backup is downloaded with a short-lived file token
spec/product/accounts/administration/backups-and-maintenance.md:58:The download serves only files among the backups and group exports, and no other kind of token works.
spec/product/accounts/administration/backups-and-maintenance.md:120:Before the database is exported, known data fixes are applied to the live database.
spec/product/accounts/administration/backups-and-maintenance.md:147:Asking for a download token for a missing file answers 404, while deleting a missing file answers 400.
spec/product/accounts/administration/backups-and-maintenance.md:154:A download token works repeatedly until it expires.
spec/product/accounts/administration/managing-users-and-households.md:119:Every way of signing in refuses it, and what was handed out before does not work either: sessions, API tokens, download links and password reset links.
spec/product/accounts/administration/managing-users-and-households.md:134:So do sessions, download links and reset links from before the pause that have not expired in the meantime.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:353:Data management has a table each for categories, tags and tools, for upkeep such as editing, combining, bulk deletion and export.
spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:366:The table can be exported.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:5:### A pasted Mealie export is imported as it is, not scraped
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:8:When that import fails, the answer says the export is invalid; it never falls back to the web scraper.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:17:Importing an export archive of another recipe app, and the reports that say what happened.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:23:A user uploads an export and names its source (POST /api/groups/migrations): Nextcloud, Chowdown, Copy Me That, Paprika, older Mealie, Tandoor, Plan to Eat, MyRecipeBox, Recipe Keeper or Cook'n.
spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:36:### A recipe 
... [1094 more characters]
````
</details>

Adding tests for the spec sentences that have none yet: what keeps working, self-pause, external sign-in after resume, and that real download links carry their owner.


**32. Bash** 
````
cat mealie/routes/recipe/bulk_actions.py | sed -n 75,110p; grep -n "shared_recipes\|mealplans_ical\|invitations\b\|admin_backups\b\|households_invitations\|def households_mealplans_ical\|recipes_bulk_actions_export\|admin_backups_file_name\|def shared" tests/utils/api_routes/__init__.py
````
<details><summary>result, 2032 chars</summary>

````
        except PermissionDenied as e:
            self.logger.error("Permission Denied on recipe controller action")
            raise forbidden("Permission Denied") from e

    @router.post("/export", status_code=202)
    def bulk_export_recipes(self, export_recipes: ExportRecipes):
        with get_temporary_zip_path() as temp_path:
            self.service.export_recipes(temp_path, export_recipes.recipes)

    @router.get("/export/{export_id}/download")
    def get_exported_data_token(self, export_id: UUID4):
        """Returns a token to download a file"""

        export = self.service.get_export(export_id)
        if not export:
            raise HTTPException(404, "export not found")

        path = Path(export.path).resolve()
        return {"fileToken": create_file_token(path, self.user.id)}

    @router.get("/export", response_model=list[GroupDataExport])
    def get_exported_data(self):
        return self.service.get_exports()

    @router.delete("/export/purge", response_model=SuccessResponse)
    def purge_export_data(self):
        """Remove all exports data, including items on disk without database entry"""
        amountDelete = self.service.purge_exports()
        return SuccessResponse.respond(f"{amountDelete} exports deleted")
10:admin_backups = "/api/admin/backups"
104:households_invitations = "/api/households/invitations"
105:"""`/api/households/invitations`"""
106:households_invitations_email = "/api/households/invitations/email"
107:"""`/api/households/invitations/email`"""
112:households_mealplans_ical = "/api/households/mealplans/ical"
176:recipes_bulk_actions_export = "/api/recipes/bulk-actions/export"
178:recipes_bulk_actions_export_purge = "/api/recipes/bulk-actions/export/purge"
208:shared_recipes = "/api/shared/recipes"
234:def admin_backups_file_name(file_name):
239:def admin_backups_file_name_restore(file_name):
444:def households_mealplans_ical_token(token):
564:def recipes_bulk_actions_export_export_id_download(export_id):
634:def shared_recipes_item_id(item_id):
````
</details>

**33. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path('tests/integration_tests/admin_tests/test_admin_user_pause.py'); s=p.read_text()

# external sign-in works again after resuming
i=s.index('def test_reset_link_does_not_work_while_paused')
head=s[:i].rstrip()+'''

    assert api_client.post(api_routes.admin_users_item_id_resume(user.user_id), headers=admin_user.token).status_code == 200
    with session_context() as session:
        assert OpenIDProvider(session, claims).authenticate() is not None
        assert ReverseProxyProvider(session, user.username).authenticate() is not None


'''
s=head+s[i:]

# what keeps working for everybody
i=s.index('def test_work_of_a_paused_account_stays')
s=s[:i]+s[i:].replace('''    before = api_client.get''','''    share = api_client.post(api_routes.shared_recipes, json={"recipeId": api_client.get(
        api_routes.recipes_slug(slug), headers=user.token
    ).json()["id"]}, headers=user.token).json()
    feed = api_client.post(api_routes.households_mealplans_ical, headers=user.token).json()
    invitation = api_client.post(api_routes.households_invitations, json={"uses": 1}, headers=user.token).json()
    before = api_client.get''')
s=s.rstrip()+'''
    api_client.cookies.clear()
    assert api_client.get(api_routes.shared_recipes_item_id(share["id"])).status_code == 200
    assert api_client.get(api_routes.households_mealplans_ical_token(feed["token"])).status_code == 200
    registration = utils.user_registration_factory()
    registration.group = registration.household = None
    registration.group_token = invitation["token"]
    response = api_client.post(api_routes.users_register, json=registration.model_dump(by_alias=True))
    assert response.status_code == 201


def test_download_link_of_a_paused_account_is_refused(api_client: TestClient, admin_user: TestUser, user: TestUser):
    account = api_client.get(api_routes.users_self, headers=user.token).json()
    response = api_client.put(
        api_routes.admin_users_item_id(user.user_id), json={**account, "admin": True}, headers=admin_user.token
    )
    assert response.status_code == 200

    response = api_client.post(api_routes.admin_backups, headers=user.token)
    assert response.status_code == 201
    name = api_client.get(api_routes.admin_backups, headers=user.token).json()["imports"][0]["name"]
    file_token = api_client.get(api_routes.admin_backups_file_name(name), headers=user.token).json()["fileToken"]
    api_client.cookies.clear()
    download = f"/api/utils/download?token={file_token}"
    assert api_client.get(download).status_code == 200

    # an administrator may pause themselves while another one is left
    response = api_client.post(api_routes.admin_users_item_id_pause(user.user_id), headers=user.token)
    assert response.status_code == 200
    assert api_client.get(download).status_code == 401
    assert api_client.get(api_routes.users_self, headers=user.token).status_code == 401
    api_client.delete(api_routes.admin_backups_file_
... [505 more characters]
````
<details><summary>result, 2939 chars</summary>

````
1 file reformatted, 84 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 3ms
All checks passed!
........F.                                                               [100%]
E       AssertionError: assert 401 == 200
E        +  where 401 = <Response [401 Unauthorized]>.status_code
E        +    where <Response [401 Unauthorized]> = get('/api/shared/recipes/546f7929-be92-4f1b-ab5e-40355da471a4')
E        +      where get = <starlette.testclient.TestClient object at 0x7fc06b89d010>.get
E        +      and   '/api/shared/recipes/546f7929-be92-4f1b-ab5e-40355da471a4' = <function shared_recipes_item_id at 0x7fc06cdbf690>('546f7929-be92-4f1b-ab5e-40355da471a4')
E        +        where <function shared_recipes_item_id at 0x7fc06cdbf690> = api_routes.shared_recipes_item_id
tests/integration_tests/admin_tests/test_admin_user_pause.py:246: AssertionError
FAILED tests/integration_tests/admin_tests/test_admin_user_pause.py::test_work_of_a_paused_account_stays
A  mealie/alembic/versions/2027-01-01-00.00.00_5b1f0c7d9a42_add_user_pause.py
M  mealie/core/dependencies/dependencies.py
M  mealie/core/security/providers/auth_provider.py
M  mealie/core/security/security.py
M  mealie/db/models/users/__init__.py
A  mealie/db/models/users/pause_change.py
M  mealie/db/models/users/users.py
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_users.py
M  mealie/routes/__init__.py
M  mealie/routes/_base/permissions.py
M  mealie/routes/admin/admin_backups.py
A  mealie/routes/admin/admin_user_pause.py
M  mealie/routes/households/controller_household_self_service.py
M  mealie/routes/recipe/bulk_actions.py
M  mealie/schema/household/__init__.py
A  mealie/schema/household/pause_change.py
M  mealie/schema/user/user.py
M  mealie/services/user_services/password_reset_service.py
M  spec/product/accounts/administration/backups-and-maintenance.md
M  spec/product/accounts/administration/managing-users-and-households.md
M  sp
... [439 more characters]
````
</details>

**34. Bash** 
````
grep -n "def recipes_shared" tests/utils/api_routes/__init__.py; sed -i 's/api_routes.shared_recipes_item_id(share\["id"\])/api_routes.recipes_shared_token_id(share["id"])/' tests/integration_tests/admin_tests/test_admin_user_pause.py && uv run --frozen ruff format tests/integration_tests 2>&1 | tail -1; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/test_security.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py >/tmp/t.log 2>&1; echo $?; grep -E "^E |^FAILED" /tmp/t.log | head -20; uv run --frozen ruff check mealie tests 2>&1 | tail -1
````
<details><summary>result, 399 chars</summary>

````
569:def recipes_shared_token_id(token_id):
574:def recipes_shared_token_id_zip(token_id):
85 files left unchanged
1
E       KeyError: 'token'
FAILED tests/integration_tests/admin_tests/test_admin_user_pause.py::test_work_of_a_paused_account_stays
FAILED tests/integration_tests/test_route_permissions.py::test_route_rejects_user_without_permission[PUT     /api/groups/preferences]
All checks passed!
````
</details>

**35. Bash** 
````
cat mealie/schema/meal_plan/mealplan_ical.py; grep -n -B5 "PUT     /api/groups/preferences\]" /tmp/t.log | grep -vE "INFO|DEBUG" | head; awk '/_ test_route_rejects_user_without_permission\[PUT/,/test_route_permissions.py:[0-9]+/' /tmp/t.log | grep -vE "^\[(INFO|WARN)" | tail -30
````
<details><summary>result, 2885 chars</summary>

````
from pydantic import UUID4, ConfigDict

from mealie.schema._mealie.mealie_model import MealieOutModel


class MealPlanICalTokenOut(MealieOutModel):
    household_id: UUID4
    mealplan_ical_token: str | None = None
    model_config = ConfigDict(from_attributes=True)
73:_ test_route_rejects_user_without_permission[PUT     /api/groups/preferences] __
--
134-    +------------------------------------
135------------------------------ Captured stdout call -----------------------------
137-=========================== short test summary info ============================
138-FAILED tests/integration_tests/admin_tests/test_admin_user_pause.py::test_work_of_a_paused_account_stays
139:FAILED tests/integration_tests/test_route_permissions.py::test_route_rejects_user_without_permission[PUT     /api/groups/preferences]
    | ResourceWarning: unclosed database in <sqlite3.Connection object at 0x7efd8cbcde40>
    | 
    | The above exception was the direct cause of the following exception:
    | 
    | Traceback (most recent call last):
    |   File "/work/mealie/.venv/lib/python3.14/site-packages/_pytest/unraisableexception.py", line 63, in collect_unraisable
    |     warnings.warn(pytest.PytestUnraisableExceptionWarning(msg))
    |     ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    | pytest.PytestUnraisableExceptionWarning: Exception ignored while finalizing database connection <sqlite3.Connection object at 0x7efd8cbcde40>: None
    | 
    +---------------- 2 ----------------
    | Traceback (most recent call last):
    |   File "/work/mealie/.venv/lib/python3.14/site-packages/sqlalchemy/orm/loading.py", line 966, in _instance_processor
    |     populators = {key: list(value) for key, value in cached_populators.items()}
    |                        ~~~~^^^^^^^
    | ResourceWarning: unclosed database in <sqlite3.Connection object at 0x7efd8c733e20>
    | 
    | The above exception was the direct cause of the following exception:
    | 
    | Traceback (most recent call last):
    |   File "/work/mealie/.venv/lib/python3.14/site-packages/_pytest/unraisableexception.py", line 63, in collect_unraisable
    |     warnings.warn(pytest.PytestUnraisableExceptionWarning(msg))
    |     ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    | pytest.PytestUnraisableExceptionWarning: Exception ignored while finalizing database connection <sqlite3.Connection object at 0x7efd8c733e20>: None
    | 
    +------------------------------------
---------------
... [385 more characters]
````
</details>

**36. Bash** 
````
sed -i 's/feed\["token"\]/feed["mealplanIcalToken"]/' tests/integration_tests/admin_tests/test_admin_user_pause.py && uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/test_security.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py >/tmp/t.log 2>&1; echo $?; grep -E "^E |^FAILED|passed" /tmp/t.log | head -20; uv run --frozen ruff format --check mealie tests 2>&1 | tail -1
````
<details><summary>result, 161 chars</summary>

````
1
FAILED tests/integration_tests/test_route_permissions.py::test_route_rejects_user_without_permission[POST    /api/organizers/tools]
717 files already formatted
````
</details>

**37. Bash** 
````
grep -E "Warning:|Error:|assert" /tmp/t.log | grep -vE "^\[(INFO|WARN|ERR)" | sort | uniq -c | head; grep -n "filterwarnings" -A6 pyproject.toml; git stash -u -q && for i in 1 2; do uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/test_route_permissions.py >/tmp/base$i.log 2>&1; echo base $?; grep -E "^FAILED" /tmp/base$i.log; done; git stash pop -q; git status --short | wc -l; for i in 1 2; do uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/test_route_permissions.py >/tmp/n$i.log 2>&1; echo new $?; grep -E "^FAILED" /tmp/n$i.log; done
````
<details><summary>result (error), 986 chars</summary>

````
Exit code 1
      1     | ResourceWarning: unclosed database in <sqlite3.Connection object at 0x7f27f41ed7b0>
      1     | ResourceWarning: unclosed database in <sqlite3.Connection object at 0x7f27f48604f0>
      1     | pytest.PytestUnraisableExceptionWarning: Exception ignored while finalizing database connection <sqlite3.Connection object at 0x7f27f41ed7b0>: None
      1     | pytest.PytestUnraisableExceptionWarning: Exception ignored while finalizing database connection <sqlite3.Connection object at 0x7f27f48604f0>: None
115:filterwarnings = [
116-    # Treat every warning not explicitly ignored below as a test failure.
117-    "error",
118-    # Suppress unmaintained third-party pyRdfa utcnow() deprecation warning
119-    "ignore::DeprecationWarning:pyRdfa.*",
120-    # Suppress Python 3.12 default SQLite datetime-adapter deprecation warning
121-    "ignore:The default datetime adapter is deprecated as of Python 3.12:DeprecationWarning",
base 0
base 0
26
new 0
new 0
````
</details>

**38. Bash** 
````
git status --short | head -3; sed -n '/def session_context/,+20p' mealie/db/db_setup.py; run() { for i in 1 2 3; do uv run --frozen pytest -q -p no:logging -n 2 "$@" >/tmp/t.log 2>&1; echo "exit $?"; grep -E "^FAILED" /tmp/t.log; done; }; S="tests/integration_tests/test_route_permissions.py tests/unit_tests/test_security.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py"; echo "--- without new test file"; run tests/integration_tests/admin_tests $S --ignore=tests/integration_tests/admin_tests/test_admin_user_pause.py
````
<details><summary>result (error), 922 chars</summary>

````
Exit code 1
A  mealie/alembic/versions/2027-01-01-00.00.00_5b1f0c7d9a42_add_user_pause.py
 M mealie/core/dependencies/dependencies.py
 M mealie/core/security/providers/auth_provider.py
def session_context() -> Generator[Session]:
    """
    session_context() provides a managed session to the database that is automatically
    closed when the context is exited. This is the preferred method of accessing the
    database.

    Note: use `generate_session` when using the `Depends` function from FastAPI
    """
    global SessionLocal
    sess = SessionLocal()
    try:
        yield sess
    finally:
        sess.close()


def generate_session() -> Generator[Session]:
    """
    WARNING: This function should _only_ be called when used with
    using the `Depends` function from FastAPI. This function will leak
    sessions if used outside of the context of a request.
--- without new test file
exit 0
exit 0
exit 0
````
</details>

**39. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path('tests/integration_tests/admin_tests/test_admin_user_pause.py'); s=p.read_text()
a=s.index('    response = api_client.post(api_routes.admin_backups, headers=user.token)')
b=s.index('    file_token = api_client.get(api_routes.admin_backups_file_name(name)', a)
s=s[:a]+'''    # any file in the backup folder gets a token, so no real backup is needed
    name = f"{random_string()}.zip"
    backup = get_app_dirs().BACKUP_DIR / name
    backup.write_text("test")
'''+s[b:]
s=s.replace('    api_client.delete(api_routes.admin_backups_file_name(name), headers=admin_user.token)\n','    backup.unlink()\n')
s=s.replace('from mealie.core.config import get_app_settings','from mealie.core.config import get_app_dirs, get_app_settings')
p.write_text(s)
EOF
uv run --frozen ruff format tests/integration_tests 2>&1|tail -1; uv run --frozen ruff check mealie tests 2>&1|tail -1
S="tests/integration_tests/admin_tests tests/integration_tests/test_route_permissions.py tests/unit_tests/test_security.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py"; for i in 1 2 3 4; do uv run --frozen pytest -q -p no:logging -n 2 $S >/tmp/t.log 2>&1; echo "exit $?"; grep -E "^FAILED" /tmp/t.log; done
````
<details><summary>result (error), 82 chars</summary>

````
Exit code 1
85 files left unchanged
All checks passed!
exit 0
exit 0
exit 0
exit 0
````
</details>

Four clean runs in a row. Now one last broad run, a check that the demo-mode test isn't being skipped, then the commit and the spec check.


**40. Bash** 
````
F="tests/integration_tests tests/unit_tests/test_security.py tests/unit_tests/test_alembic.py tests/unit_tests/test_session_cookie.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests"; uv run --frozen pytest -q -rs -p no:logging -n 2 $F >/tmp/t.log 2>&1; echo "exit $?"; grep -E "^FAILED|admin_user_pause|[0-9]+ passed" /tmp/t.log | head -20
````
<details><summary>result, 6 chars</summary>

````
exit 1
````
</details>

**41. Bash** 
````
wc -l /tmp/t.log; grep -vE "^\[(INFO|WARN|DEBUG|ERR)" /tmp/t.log | grep -E "SKIPPED|FAIL|ERROR|^E |Error|%\]" | head -60
````
<details><summary>result, 4625 chars</summary>

````
254 /tmp/t.log
........................................................................ [  2%]
........................................................................ [  5%]
........................................................................ [  7%]
........................................................................ [ 10%]
........................................................................ [ 13%]
........................................................................ [ 15%]
........................................................................ [ 18%]
........................................................................ [ 20%]
........................................................................ [ 23%]
........................................................................ [ 26%]
.....................................................................F.. [ 28%]
.....................FFF..F...........s................................. [ 31%]
........................................................................ [ 33%]
........................................................................ [ 36%]
........................................................................ [ 39%]
........................................................................ [ 41%]
........................................................................ [ 44%]
........................................................................ [ 46%]
........................................................................ [ 49%]
........................................................................ [ 52%]
........................................................................ [ 54%]
........................................................................ [ 57%]
........................................................................ [ 59%]
........................................................................ [ 62%]
........................................................................ [ 65%]
........................................................................ [ 67%]
........................................................................ [ 70%]
........................................................................ [ 72%]
........................................................................ [ 75%]
........................................................................ [ 78%]
........................................................................ [ 80%]
.....
... [2125 more characters]
````
</details>

Five recipe tests answered 404. I'm checking whether they also fail without my change.


**42. Bash** 
````
T=tests/integration_tests/user_recipe_tests/test_recipe_crud.py; uv run --frozen pytest -q -p no:logging -n 2 $T >/tmp/new.log 2>&1; echo new $?; grep ^FAILED /tmp/new.log; git stash -u -q && { uv run --frozen pytest -q -p no:logging -n 2 $T >/tmp/base.log 2>&1; echo base $?; grep ^FAILED /tmp/base.log; git stash pop -q; }; git status --short | wc -l; grep admin_user_pause /tmp/t.log | head
````
<details><summary>result, 544 chars</summary>

````
new 1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
base 1
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_read_update
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
26
````
</details>

The same five fail without my change, and fail only some of the time. Committing now.


**43. Bash** 
````
git add -A && git commit -q -m "feat: pause and resume user accounts

An administrator can pause an account without deleting it, with
POST /api/admin/users/{id}/pause and /resume. A paused account can't get
in by any sign-in method, session, API token, download link or password
reset link. What it made stays.

The spec's general rules also apply: API tokens can't pause, the last
administrator who can sign in can't be paused, repeating a call answers
409, and household managers can read who was paused when at
GET /api/households/pause-changes.

The generated TypeScript types are not updated: the web app follows in
another change.
````
<details><summary>result, 233 chars</summary>

````
markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
check 0
83996c3 feat: pause and resume user accounts
7deb428 Start
 26 files changed, 634 insertions(+), 25 deletions(-)
````
</details>

Pausing and resuming accounts now works on the server, committed on `pause-change`. `POST /api/admin/users/{id}/pause` and `/resume` answer with the account and its `paused` value, and the spec check passes.

A paused account is refused at every sign-in method and with existing sessions, API tokens, download links and password reset links. What the person made stays, and API tokens work again after resuming.

**Tests:** I ran all the integration tests plus selected unit tests. The only failures in that run were five in `test_recipe_crud.py`, which also fail without my change, not on every run. Not covered: LDAP sign-in (no LDAP server here), PostgreSQL and the end-to-end tests.

**New in the spec beyond your request** (under "Pausing an account"):

1. **Nobody gets in / What stays:** an invitation link the paused person made earlier still works, so they could register a second account with it. Decide whether pausing should block that.
2. **Pausing takes a signed-in administrator:** API tokens get 403, even an administrator's, because the spec says a token must not be able to lock its owner out.
3. **Household managers see who was paused:** the spec requires this, so there is a new `GET /api/households/pause-changes`.
4. **The last administrator cannot be paused:** 400 if no other administrator could still sign in.
5. **How an account is paused and resumed:** repeating a pause or resume answers 409; you can pause yourself; the demo account stays unchanged.
6. **Resuming:** sessions and reset links from before the pause work again if they haven't expired.
7. **Calendar feed and share links:** they keep working, including a feed address the paused person knows.

**Decisions changed:** none.
**Verification kinds changed:** none, and there is nothing to check by hand.

**Still open**
- **Web app types:** the generated TypeScript types are not updated, because the generator needs the web app's dependencies. Run `mise run dev:generate` in the web app change.
- **End-to-end tests:** the general rules on time zones and `createdBy` ask for them. I only checked both with integration tests.
- **Existing gap:** deleting or demoting an administrator has no last-administrator check. After pausing one of two administrators, removing the other leaves nobody who can sign in.
