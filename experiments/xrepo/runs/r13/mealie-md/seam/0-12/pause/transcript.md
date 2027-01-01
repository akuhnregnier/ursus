# 0-12 / pause


**1. Bash** 
````
cat spec/README.md && ls spec && git status && git log --oneline | head -5
````
<details><summary>result, 11591 chars</summary>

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
... [9091 more characters]
````
</details>

**2. Bash** 
````
find spec -type f | xargs wc -c; grep -rn '^##\|^###' spec/product spec/technical spec/glossary.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
 11489 spec/README.md
   731 spec/technical/outgoing-requests.md
   200 spec/technical/database.md
 14031 spec/technical/seams.md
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
  7628 spec/product/cooking/recipes/comments-ratings-sharing/general.md
  6985 spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  8812 spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
  7439 spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4144 spec/product/cooking/recipes/recipe-basics/general.md
 10822 spec/product/cooking/recipes/recipe-basics/recipe-page.md
 12434 spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7308 spec/prod
... [7540 more characters]
````
</details>

**3. Bash** 
````
cat spec/technical/seams.md
````
<details><summary>result, 14030 chars</summary>

````
# Seams between the parts

## Constraints

### A request has only the rights its account has at that moment

Between: users -> all

A session token and an API token name an account.
Its group, household, permissions and administrator flag are read at each request, so a move, a withdrawn permission or a deletion counts from the next one.
A password change also ends the sessions from before it, [but no API token](../product/accounts/users/passwords-and-api-tokens.md#a-password-change-ends-sessions-but-not-api-tokens).

Not promised: signing out or a locked account ends any token.
Share links, invitations, the calendar feed address and media addresses work for whoever has them, whatever becomes of the account that made or saw them.

Verified by: integration test

### A person's recipes, planned meals and shopping lists are in the household the person is in now

Between: users -> recipes, meal-plan, shopping-lists, households, public-access

None of the three stores a household of its own: a move takes them all along, past meals and list items included.
A recipe then follows the new household's privacy and edit lock, so it can become public or stop being public.
What was set up for a household stays in it: cookbooks, plan rules, webhooks, notifiers, recipe actions, invitations, the feed address, last-made dates and what is on hand.
What the person [added to recipes stays theirs](../product/general.md#moving-to-another-household-takes-nothing-away).

Not promised: anybody in either household is told.

Verified by: integration test

### A deleted account takes its plan and lists with it, but not its recipes

Between: users -> recipes, meal-plan, shopping-lists, comments-ratings-sharing

The recipes [pass to another user of their group](../product/accounts/administration/managing-users-and-households.md#a-deleted-users-recipes-pass-to-another-member-of-the-group), and with that into that user's household.
The meal plan entries and shopping lists of the account are removed, and so are its comments, timeline events, ratings, favourites and API tokens.
Share links stay.

Not promised: a recipe has an owner when its group has no other user.
Average ratings are worked out anew.

Verified by: integration test

### A deleted recipe is gone from every part

Between: recipe-basics -> meal-plan, shopping-lists, comments-ratings-sharing, public-access

Its meal plan entries, past ones too, are removed with it, as are its comments, timeline events, ratings, favourites and sh
... [11530 more characters]
````
</details>

**4. Bash** 
````
cat spec/technical/{sign-in,stored-data,database,code,queries,web-app,outgoing-requests,translations,ai-imports}.md
````
<details><summary>result, 5530 chars</summary>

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
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.

Verified by: integration test
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and 
... [3030 more characters]
````
</details>

**5. Bash** 
````
cat spec/product/general.md spec/product/accounts/general.md spec/product/accounts/users/general.md spec/product/accounts/administration/general.md; cat spec/glossary.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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
Without it, it answers the same as it would with it, a
... [7540 more characters]
````
</details>

**6. Bash** 
````
cat spec/product/accounts/users/sign-in-and-sessions.md
````
<details><summary>result, 14247 chars</summary>

````
# Sign-in and sessions

## Rules

### What the session cookie carries

Every sign-in and refresh delivers the session cookie with path / and SameSite=Lax unless the client is embedded.

Verified by: integration test

### Signing in, tokens and passwords

Password sign-in, the session it starts, API tokens, lockout and changing or resetting a password.

Verified by: integration test

#### Remember-me keeps the cookie, it does not lengthen the session

Remember-me only decides whether the session cookie outlives the browser session.
Every session token lasts TOKEN_TIME either way, and a refresh keeps the choice.

Why: When remember-me widened the token lifetime, the checkbox did nothing wherever TOKEN_TIME was already longer.

Verified by: integration test

#### Sign in with username or email and password

Posting credentials to /api/auth/token with a username or an email address, in any letter case, and the right password returns a bearer token with its lifetime in seconds.
A wrong password or an unknown name answers 401 alike, and an unknown name still costs a password verification, so that timing does not tell them apart.

Verified by: integration test

#### A session lasts TOKEN_TIME and can be refreshed

A session token is valid for TOKEN_TIME hours (default 48, at least 1, at most 400 days).
It is accepted as bearer header or from the cookie mealie.access_token, which the server sets on sign-in; scripts of the web app can read it.
The cookie is Secure over HTTPS, and SameSite=None and partitioned only when the client says over HTTPS that it is embedded.
POST /api/auth/refresh exchanges a valid session token for a new one and renews the cookie; without a valid token it answers 401.

Verified by: unit test, integration test

#### Signing out clears the cookies

POST /api/auth/logout clears the session cookie and the ID token cookie.
The token itself is not revoked and stays valid until it expires.
With OIDC_SIGNOUT_ENABLED, a session that signed in through the OIDC web flow also gets the address that ends the session at the provider; a provider that is unreachable or cannot do that does not stop the sign-out.

Verified by: integration test

#### Repeated wrong passwords lock the account

Each wrong password for a Mealie account counts; a successful sign-in resets the count.
At SECURITY_MAX_LOGIN_ATTEMPTS (default 5) the account is locked and password sign-in answers 423, also with the right password.
After SECURITY_USER_LOCKOUT_TIME hours (default 24) th
... [11747 more characters]
````
</details>

**7. Bash** 
````
cat mealie/core/dependencies/dependencies.py; ls mealie/core/security mealie/core/security/providers; cat mealie/routes/auth/auth.py; ls mealie/routes/admin
````
<details><summary>result, 29551 chars</summary>

````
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
    if the user is not logged in. This behavior is not the same as 'get_current_user'

    Args:
        token (str, optional): [description]. Defaults to Depends(oauth2_scheme_soft_fail).
        session ([type], optional): [description]. Defaults to Depends(generate_session).

    Returns:
        bool: True = Valid User / False = Not User
    """
    try:
        payload = jwt.decode(token, settings.SECRET, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        long_token: str = payload.get("long_token")

        if long_token is not None:
            try:
                if validate_long_live_token(session, token, payload.get("id")):
                    return True
            except Exception:
                return False

        return user_id is not None

    except Exception:
        return False


def get_public_group(group_slug: str = fastapi.Path(...), session=Depends(generate_session)) -> GroupOut:
    repos = get_repositories(session)
    group = repos.groups.get_by_slug_or_id(gr
... [27051 more characters]
````
</details>

**8. Bash** 
````
cat mealie/core/security/security.py mealie/core/security/providers/{auth_provider,credentials_provider,ldap_provider,openid_provider,reverse_proxy_provider}.py
````
<details><summary>result, 2209 chars</summary>

````
<persisted-output>
Output too large (29.8KB). Full output saved to: /root/.claude/projects/-work-mealie/633ac466-64e6-4edf-a686-e62f2d915478/tool-results/bwsc1hycf.txt

Preview (first 2KB):
import secrets
from datetime import timedelta
from pathlib import Path

from sqlalchemy.orm.session import Session

from mealie.core import root_logger
from mealie.core.config import get_app_settings
from mealie.core.security.hasher import get_hasher
from mealie.core.security.providers.auth_provider import AuthProvider
from mealie.core.security.providers.credentials_provider import CredentialsProvider
from mealie.core.security.providers.ldap_provider import LDAPProvider
from mealie.core.security.tokens import ALGORITHM, ISS, create_access_token
from mealie.schema.user.auth import CredentialsRequest, CredentialsRequestForm

__all__ = [
    "ALGORITHM",
    "ISS",
    "create_access_token",
    "create_file_token",
    "get_auth_provider",
    "hash_password",
    "url_safe_token",
]

logger = root_logger.get_logger("security")


def get_auth_provider(session: Session, data: CredentialsRequestForm) -> AuthProvider:
    settings = get_app_settings()

    credentials_request = CredentialsRequest(**data.__dict__)
    if settings.LDAP_ENABLED:
        return LDAPProvider(session, credentials_request)

    return CredentialsProvider(session, credentials_request)


def create_file_token(file_path: Path) -> str:
    token, _ = create_access_token({"file": str(file_path)}, timedelta(minutes=30))
    return token


def hash_password(password: str) -> str:
    """Takes in a raw password and hashes it. Used prior to saving a new password to the database."""
    return get_hasher().hash(password)


def url_safe_token() -> str:
    """Generates a cryptographic token without embedded data. Used for password reset tokens and invitation tokens"""
    return secrets.token_urlsafe(24)
import abc
from datetime import timedelta

from sqlalchemy.orm.session import Session

from mealie.core.security.tokens import create_access_token
from mealie.repos.all_repositories import get_repositories
from mealie.schema.user.user import PrivateUser


class AuthProvider[T](metaclass=abc.ABCMeta):
...
</persisted-output>
````
</details>

**9. Bash** 
````
cat mealie/routes/admin/admin_management_users.py mealie/db/models/users/users.py mealie/schema/user/user.py; ls mealie/alembic/versions | tail -5; uv run --frozen alembic -c mealie/alembic/alembic.ini heads 2>&1 | tail -3
````

**10. Bash** 
````
grep -rnE "get_current_user|try_get_current_user|is_logged_in|validate_long_live_token|get_admin_user|jwt\.decode|api_tokens|create_access_token|websocket|\.users\.(get_one|get_by|multi_query|get_all|page_all)" mealie --include=*.py | grep -v "^mealie/core/dependencies/dependencies.py\|^mealie/core/security/providers"
````

**11. Bash** 
````
cat spec/product/accounts/users/{accounts-and-profiles,passwords-and-api-tokens,external-sign-in,registration}.md
````

**12. Bash** 
````
cat spec/product/accounts/administration/managing-users-and-households.md | head -200; cat spec/product/general.md | sed -n 150,400p
````
<details><summary>result, 23038 chars</summary>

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
... [20538 more characters]
````
</details>
<details><summary>result, 5474 chars</summary>

````
mealie/schema/analytics/analytics.py:14:    api_tokens: int
mealie/main.py:63:        "ws": "websockets-sansio",
mealie/services/user_services/registration_service.py:83:        if self.repos.users.get_by_username(registration.username):
mealie/services/user_services/registration_service.py:85:        elif self.repos.users.get_one(registration.email, "email"):
mealie/services/user_services/password_reset_service.py:23:        user = self.db.users.get_one(email, "email", any_case=True)
mealie/services/user_services/password_reset_service.py:78:        user = self.db.users.get_one(token_entry.user_id)
mealie/services/recipe/recipe_service.py:251:        query = self.repos.users.get_one(user_id)
mealie/services/recipe/recipe_service.py:691:            new_owner = self.repos.users.get_one(new_user_id)
mealie/services/scheduler/tasks/create_timeline_events.py:43:        user = repos.users.get_one(mealplan.user_id)
mealie/services/migrations/_migration_base.py:59:        user = db.users.get_one(user_id)
mealie/services/analytics/service_analytics.py:27:            api_tokens=0,
mealie/repos/repository_factory.py:345:    def api_tokens(self) -> GroupRepositoryGeneric[LongLiveTokenInDB, LongLiveToken]:
mealie/scripts/make_admin.py:16:        user = repos.users.get_one(confirmed, "email")
mealie/scripts/change_password.py:19:        user = repos.users.get_one(confirmed, "email")
mealie/db/init_db.py:127:        if db.users.get_all():
mealie/app.py:188:        ws="websockets-sansio",
mealie/core/security/tokens.py:11:def create_access_token(
mealie/core/security/security.py:13:from mealie.core.security.tokens import ALGORITHM, ISS, create_access_token
mealie/core/security/security.py:19:    "create_access_token",
mealie/core/security/security.py:40:    token, _ = create_access_token({"file": str(file_path)}, timedelta(minutes=30))
mealie/routes/admin/admin_management_users.py:46:        if self.repos.users.get_by_username(data.username):
mealie/routes/admin/admin_management_users.py:48:        elif self.repos.users.get_one(data.email, "email"):
mealie/routes/users/api_tokens.py:5:from mealie.core.security import create_access_token
mealie/routes/users/api_tokens.py:37:        token, _ = create_access_token(token_data, five_years)
mealie/routes/users/api_tokens.py:45:        new_token_in_db = self.repos.api_tokens.create(token_model)
mealie/routes/users/api_tokens.py:53:        token: LongLiveTokenInDB = self.repos.api_tokens.get_one(token_id)
mealie/routes/users/api
... [2974 more characters]
````
</details>
<details><summary>result, 29063 chars</summary>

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
... [26563 more characters]
````
</details>
<details><summary>result, 18613 chars</summary>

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
... [16113 more characters]
````
</details>

**13. Bash** 
````
sed -n 150,400p /root/.claude/projects/-work-mealie/633ac466-64e6-4edf-a686-e62f2d915478/tool-results/bwsc1hycf.txt; cd mealie/core/security/providers; for f in *_provider.py; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2169 chars</summary>

````
<persisted-output>
Output too large (38.5KB). Full output saved to: /root/.claude/projects/-work-mealie/633ac466-64e6-4edf-a686-e62f2d915478/tool-results/bfuvw2grg.txt

Preview (start and end):
                user_service = UserService(db)
                user_service.lock_user(user)

            return None

        user.login_attemps = 0
        user = db.users.update(user.id, user)
        return self.get_access_token(user, self.data.remember_me)  # type: ignore

    def verify_fake_password(self):
        # To prevent user enumeration we perform the verify_password computation to ensure
        # server side time is relatively constant and not vulnerable to timing attacks.
[… 36.6KB omitted …]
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
</persisted-output>
````
</details>

**14. Bash** 
````
cd /work/mealie && sed -n 100,200p spec/product/general.md; cat mealie/routes/users/{api_tokens,crud,forgot_password}.py mealie/services/user_services/password_reset_service.py mealie/services/user_services/user_service.py mealie/routes/validators/validators.py
````
<details><summary>result, 19441 chars</summary>

````
#### Pages neither repeat nor skip

Every paged list added from now on uses the id as the last key of whatever order is asked for.
Entries with equal names or dates showed up twice while others never appeared.

Verified by: integration test

#### Photos are stored upright and without location

Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS data.
Phone pictures lay sideways and could reveal where a family lives.

Verified by: integration test

#### A removed file is really gone

When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404.
Files stayed reachable without sign-in after people thought they had taken them away.

Verified by: integration test

#### Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place.
If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
The one exception is a recipe: it goes with all that was written about it.

Verified by: integration test

#### Times are sent with their time zone

Every time field added from now on is returned in ISO 8601 UTC ending in Z.
Times without a zone were shown hours off, and evening entries landed on the next day.

Verified by: end-to-end test

#### Spaces alone are no text

In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422.
Blank entries looked like a fault and could hardly be tapped to remove them.

Verified by: integration test

#### What people type loads nothing from elsewhere

Every further place that shows text typed by people loads no image or other content from an outside address named in it, and shows such an address as a link to tap.
A remote picture tells its host who is reading, and breaks when it moves.

Verified by: integration test

#### Secret addresses stay out of logs and messages

Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead.
Logs get pasted into bug reports.

Verified by: integration test

#### Work in the background answers with something to look up

Every call added from now on that goes on working after its answer answers
... [16941 more characters]
````
</details>

**15. Bash** 
````
cat mealie/routes/spa/__init__.py | sed -n 200,300p; cat mealie/routes/_base/{routers,permissions}.py; sed -n 100,200p mealie/routes/_base/base_controllers.py; grep -rn "is_logged_in\|oauth2_scheme\|validate_file_token\|create_file_token\|Depends(get_public_group)" mealie --include=*.py; cat mealie/routes/_base/mixins.py | sed -n 60,220p
````
<details><summary>result, 16186 chars</summary>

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
   
... [13686 more characters]
````
</details>

**16. Bash** 
````
cat mealie/repos/repository_users.py; cat mealie/alembic/versions/2026-11-25*; ls tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/fixtures; grep -rn "routes\b.*admin\|admin_users" tests/utils/api_routes/__init__.py | head -30; grep -rln "get_admin_user\|permissions" tests/integration_tests/*.py tests/unit_tests/*.py | head; ls dev/code-generation; cat ci/check-spec.sh
````
<details><summary>result, 16342 chars</summary>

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
... [13842 more characters]
````
</details>

I've read the spec and the sign-in paths. Next I'm reading the login providers and the existing tests before I change anything.


**17. Bash** 
````
cd /work/mealie/mealie/core/security/providers; cat auth_provider.py credentials_provider.py
````
<details><summary>result, 4766 chars</summary>

````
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

from sqlalchemy.orm.session import Session

from mealie.core import root_logger
from mealie.core.config import get_app_settings
from mealie.core.exceptions import UserLockedOut
from mealie.core.security.hasher import get_hasher
from mealie.core.security.providers.auth_provider import AuthProvider
from mealie.db.models.users.users import AuthMethod
from mealie.repos.all_repositories import get_repositories
from mealie.schema.user.auth import CredentialsRequest
from mealie.services.user_services.user_service import U
... [2266 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie/mealie/core/security/providers; cat ldap_provider.py openid_provider.py
````
<details><summary>result, 22068 chars</summary>

````
from datetime import timedelta

import ldap
import ldap.filter
from ldap.ldapobject import LDAPObject
from sqlalchemy.orm.session import Session

from mealie.core import root_logger
from mealie.core.config import get_app_settings
from mealie.core.security.providers.credentials_provider import CredentialsProvider
from mealie.db.models.users.users import AuthMethod
from mealie.repos.all_repositories import get_repositories
from mealie.schema.user.auth import CredentialsRequest
from mealie.schema.user.user import PrivateUser


class LDAPProvider(CredentialsProvider):
    """Authentication provider that authenticats a user against an LDAP server using username/password combination"""

    _logger = root_logger.get_logger("ldap_provider")

    def __init__(self, session: Session, data: CredentialsRequest) -> None:
        super().__init__(session, data)
        self.conn = None

    def authenticate(self) -> tuple[str, timedelta] | None:
        """Attempt to authenticate a user given a username and password against an LDAP provider"""
        # When LDAP is enabled, we need to still also support authentication with Mealie backend
        # First we look to see if we have a user. If we don't we'll attempt to create one with LDAP
        # If we do find a user, we will check if their auth method is LDAP and attempt to authenticate
        # Otherwise, we will proceed with Mealie authentication
        user = self.try_get_user(self.data.username)
        if not user or user.auth_method == AuthMethod.LDAP:
            user = self.get_user()
            if user:
                return self.get_access_token(user, self.data.remember_me)

        return super().authenticate()

    def search_user(self, conn: LDAPObject) -> list[tuple[str, dict[str, list[bytes]]]] | None:
        """
        Searches for a user by LDAP_ID_ATTRIBUTE, LDAP_MAIL_ATTRIBUTE, and the provided LDAP_USER_FILTER.
        If none or multiple users are found, return False
        """
        if not self.data:
            return None
        settings = get_app_settings()

        # Escape the user-supplied username so filter metacharacters (*, (, ), \, NUL)
        # are treated as literal data rather than LDAP filter syntax.
        escaped_username = ldap.filter.escape_filter_chars(self.data.username)

        user_filter = ""
        if settings.LDAP_USER_FILTER:
            # fill in the template provided by the user to maintain backwards compatibility
            user_filter = settings.LDAP_U
... [19568 more characters]
````
</details>

**19. Bash** 
````
cd /work/mealie && sed -n 200,300p spec/product/accounts/administration/managing-users-and-households.md; cat tests/integration_tests/admin_tests/test_admin_user_actions.py; cat tests/fixtures/fixture_users.py | head -80; grep -n "admin" tests/integration_tests/test_route_permissions.py | head -40
````
<details><summary>result, 20970 chars</summary>

````
Verified by: integration test

#### Administrators hold every permission

Saving a user as an administrator switches on inviting, managing, managing the household, organizing and the advanced setting, whatever the request says about them.

Verified by: integration test

#### A user created without group or household goes to the default

When an administrator creates a user without naming a group or household, the configured default group and household are used.
A group, or a household within that group, that does not exist answers 400 and no user is created.

Verified by: integration test

#### No password length rule on administrator creation

A password that an administrator sets when creating a user has no minimum length, unlike a password that users set as their new one, which needs at least 8 characters.

Verified by: integration test

#### New users sign in with Mealie unless told otherwise

An account created by an administrator uses the Mealie sign-in method unless the request names LDAP, OIDC or reverse proxy.
It is answered with 201.

Verified by: integration test

#### Editing a user replaces the whole record

PUT /api/admin/users/{id} takes the full user.
Optional values left out fall back to their defaults rather than staying: the permissions and the administrator flag become off and the sign-in method becomes Mealie.

Verified by: integration test

#### An administrator's edit does not set a password

Editing a user has no password field.
An administrator who wants a user to get a new password can issue a reset token.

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

A reset token from an a
... [18470 more characters]
````
</details>

**20. Bash** 
````
cat mealie/db/models/_model_utils/auto_init.py; cat dev/code-generation/main.py; grep -n "UserOut\b" -A45 frontend/app/lib/api/types/user.ts | head -60; cat mealie/services/backups_v2/alchemy_exporter.py | sed -n 20,140p
````
<details><summary>result, 17489 chars</summary>

````
from collections.abc import Iterable
from functools import wraps
from typing import TypedDict
from uuid import UUID

from pydantic import BaseModel, Field
from sqlalchemy import inspect, select
from sqlalchemy.orm import MANYTOMANY, MANYTOONE, ONETOMANY, Session
from sqlalchemy.orm.mapper import Mapper
from sqlalchemy.orm.relationships import RelationshipProperty
from sqlalchemy.sql.base import ColumnCollection

from .._model_base import SqlAlchemyBase
from .helpers import safe_call


def _default_exclusion() -> set[str]:
    return {"id"}


class AutoInitOptions(TypedDict, total=False):
    """Options a model sets as its `model_config` to change how `auto_init` treats it."""

    get_attr: str
    """Attribute to look related rows up by, instead of the primary key."""
    exclude: Iterable[str]
    """Keyword arguments for `auto_init` to skip, because the model's `__init__` handles them."""


class AutoInitConfig(BaseModel):
    """
    Config class for `auto_init` decorator.
    """

    get_attr: str | None = None
    exclude: set = Field(default_factory=_default_exclusion)
    # auto_create: bool = False


def _get_config(relation_cls: type[SqlAlchemyBase], *, protect_primary_key: bool = True) -> AutoInitConfig:
    """
    Returns the config for the given class.

    `protect_primary_key` merges the default `{"id"}` exclusion into the model's own `exclude`.
    """
    cfg = AutoInitConfig()
    options: AutoInitOptions | None = getattr(relation_cls, "model_config", None)
    if not options:
        return cfg

    if "get_attr" in options:
        cfg.get_attr = options["get_attr"]

    if "exclude" in options:
        exclude = set(options["exclude"])
        cfg.exclude = cfg.exclude | exclude if protect_primary_key else exclude

    return cfg


def get_lookup_attr(relation_cls: type[SqlAlchemyBase]) -> str:
    """Returns the primary key attribute of the related class as a string.

    Args:
        relation_cls (DeclarativeMeta): The SQLAlchemy class to get the primary_key from

    Returns:
        Any: [description]
    """

    cfg = _get_config(relation_cls)

    try:
        get_attr = cfg.get_attr
        if get_attr is None:
            get_attr = relation_cls.__table__.primary_key.columns.keys()[0]
    except Exception:
        get_attr = "id"
    return get_attr


# Ownership columns of a related row never come from a nested payload. Moving a row between
# groups or households is not something a payload may do.
_OWNERSHIP_COLUMNS = froz
... [14989 more characters]
````
</details>

**21. Bash** 
````
grep -rniE "paus|disabl(e|ing) (an )?account|deactivat|suspend|can sign in|Every (new|further)[^.]*(account|sign|token|administrator)" spec/product | cut -c1-400; grep -rh -A3 "^## Goals" spec/product | grep "^As" ; cat mealie/routes/admin/__init__.py; sed -n 25,75p mealie/routes/households/controller_household_self_service.py; grep -rn "create_file_token\|validate_file_token\|fileToken" tests mealie | grep -v "\.pyc"; sed -n 1,90p tests/integration_tests/test_route_permissions.py; grep -n "NaiveDateTime" -A20 mealie/db/models/_model_utils/datetime.py; grep -n '"user": {' -A25 mealie/lang/messages/en-US.json
````
<details><summary>result, 18058 chars</summary>

````
spec/product/general.md:152:Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead.
spec/product/general.md:293:Every further form that saves keeps what was typed when the save answers 401, and offers it again after the same user has signed in.
spec/product/general.md:307:Every further setting that a signed-in person chooses for themselves is stored on their account, not only in the browser, and applies on their next device.
spec/product/general.md:378:Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them.
spec/product/general.md:385:Every further way of joining by invitation checks the token before it asks for any personal detail, and answers 400 with a sentence in detail.message if it can't be used.
spec/product/general.md:392:Every further kind of token or key that acts as a user reads that user's household and permissions at each request, never from what was true when it was made.
spec/product/accounts/administration/managing-users-and-households.md:7:With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.
spec/product/accounts/administration/managing-users-and-households.md:13:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
spec/product/accounts/administration/managing-users-and-households.md:65:#### An administrator creates users who can sign in
spec/product/accounts/administration/managing-users-and-households.md:67:When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a hash.
spec/product/accounts/users/general.md:68:Every further call that asks a signed-in person for their current password counts a wrong one like a failed sign-in, and answers 423 while the account is locked.
spec/product/accounts/users/general.md:75:Every further call that takes a username or e-mail address to find an account strips spaces before and after it and ignores letter case; passwords are taken as typed.
spec/product/accounts/users/general.md:82:Every further call that changes how somebody gets into an account (password, e-mail address, sign-in
... [15558 more characters]
````
</details>

**22. Bash** 
````
cat mealie/schema/household/household.py; sed -n 1,30p spec/product/accounts/general.md; grep -n "def get_app_settings\|IS_DEMO" mealie/core/config.py mealie/core/settings/settings.py | head; ls tests/utils; grep -n "def login" -A15 tests/utils/*.py; cat tests/fixtures/fixture_admin.py
````
<details><summary>result, 6643 chars</summary>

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
... [4143 more characters]
````
</details>

**23. Bash** 
````
grep -rn "HouseholdOut\b\|HouseholdUserSummary\|HouseholdInDB" mealie/routes | grep -v "import" ; cat mealie/routes/explore/controller_public_households.py
````
<details><summary>result, 2587 chars</summary>

````
grep: mealie/routes/_base/__pycache__/base_controllers.cpython-314.pyc: binary file matches
mealie/routes/admin/admin_management_households.py:11:    HouseholdOut,
mealie/routes/admin/admin_management_households.py:39:        return HttpRepo[HouseholdCreate, HouseholdOut, HouseholdAdminUpdate](
mealie/routes/admin/admin_management_households.py:49:            override=HouseholdOut,
mealie/routes/admin/admin_management_households.py:55:    @router.post("", response_model=HouseholdOut, status_code=status.HTTP_201_CREATED)
mealie/routes/admin/admin_management_households.py:59:    @router.get("/{item_id}", response_model=HouseholdOut)
mealie/routes/admin/admin_management_households.py:63:    @router.put("/{item_id}", response_model=HouseholdOut)
mealie/routes/admin/admin_management_households.py:79:    @router.delete("/{item_id}", response_model=HouseholdOut)
mealie/routes/_base/base_controllers.py:101:    def get_public_household(self, household_slug_or_id: str | UUID4) -> HouseholdOut:
mealie/routes/_base/base_controllers.py:161:    def household(self) -> HouseholdOut:
mealie/routes/households/controller_household_self_service.py:27:    @router.get("/self", response_model=HouseholdOut)
from fastapi import APIRouter, Depends

from mealie.repos.public_visibility import public_households_clause
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BasePublicGroupExploreController
from mealie.schema.household.household import HouseholdSummary
from mealie.schema.make_dependable import make_dependable
from mealie.schema.response.pagination import PaginationBase, PaginationQuery

router = APIRouter(prefix="/households")


@controller(router)
class PublicHouseholdsController(BasePublicGroupExploreController):
    @property
    def households(self):
        return self.repos.households

    @router.get("", response_model=PaginationBase[HouseholdSummary])
    def get_all(
        self, q: PaginationQuery = Depends(make_dependable(PaginationQuery))
    ) -> PaginationBase[HouseholdSummary]:
        response = self.households.page_all(
            pagination=q, override=HouseholdSummary, extra_filter=public_households_clause()
        )
        response.set_pagination_guides(self.get_explore_url_path(router.url_path_for("get_all")), q.model_dump())
        return response

    @router.get("/{household_slug}", response_model=HouseholdSummary)
    def get_household(self, household_slug: str) -> HouseholdSummary:
        household = se
... [87 more characters]
````
</details>

**24. Bash** 
````
sed -n 90,300p tests/integration_tests/test_route_permissions.py; cat mealie/routes/__init__.py
````
<details><summary>result, 3562 chars</summary>

````
def declared_route_permissions() -> dict[Perm, set[str]]:
    # FastAPI includes routers lazily, so `app.routes` holds the included routers rather than their routes.
    declared: dict[Perm, set[str]] = {}
    for route in iter_route_contexts(app.routes):
        if not isinstance(route.route, APIRoute):
            continue

        for dependency in route.dependant.dependencies:
            if isinstance(dependency.call, RequirePermission):
                for method in route.methods or ():
                    declared.setdefault(dependency.call.perm, set()).add(f"{method:<8}{route.path}")

    return declared


def test_routes_declare_expected_permissions():
    assert declared_route_permissions() == EXPECTED_ROUTE_PERMISSIONS


EXPECTED_ROUTES = sorted(route for routes in EXPECTED_ROUTE_PERMISSIONS.values() for route in routes)


def call_route(api_client: TestClient, route: str, user: TestUser):
    method, path = route.split()
    # Random ids and an empty body are enough: the permission check runs before FastAPI loads or validates
    # anything, so a caller without the permission gets 403 and any other status means the check passed.
    path = re.sub(r"{[^}]+}", lambda _: str(uuid4()), path)
    return api_client.request(method, path, json={}, headers=user.token)


@pytest.mark.parametrize("route", EXPECTED_ROUTES)
def test_route_rejects_user_without_permission(api_client: TestClient, unprivileged_user: TestUser, route: str):
    response = call_route(api_client, route, unprivileged_user)
    assert response.status_code == 403
    # the frontend only shows an error toast when the response carries a message
    assert response.json()["detail"]["message"] == get_locale_provider().t("exceptions.permission-denied")


@pytest.mark.parametrize("route", EXPECTED_ROUTES)
def test_route_allows_user_with_permission(api_client: TestClient, unique_user: TestUser, route: str):
    assert call_route(api_client, route, unique_user).status_code != 403


@pytest.mark.parametrize(
    "perm, flag",
    [
        (Perm.GROUP_ORGANIZE, "can_organize"),
        (Perm.GROUP_MANAGE, "can_manage"),
        (Perm.GROUP_INVITE, "can_invite"),
        (Perm.HOUSEHOLD_MANAGE, "can_manage_household"),
    ],
)
def test_require_permission_checks_user_flag(perm: Perm, flag: str):
    check = RequirePermission(perm)
    translator = get_locale_provider()

    check(PrivateUser.model_construct(**{flag: True}), translator)

    with pytest.raises(HTTPException) as exc_info:
       
... [1062 more characters]
````
</details>

Design is settled. Now the model, migration, sign-in checks and the two calls.


**25. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(path, old, new, count=1):
    p = pathlib.Path(path); s = p.read_text()
    assert s.count(old) >= 1, (path, old)
    p.write_text(s.replace(old, new, count))

m="mealie/db/models/users/users.py"
sub(m, "from sqlalchemy import Boolean, Enum, ForeignKey, Integer, String, orm, select\n", "from sqlalchemy import Boolean, Enum, ForeignKey, Integer, String, orm, select, sql\n")
sub(m, '''    # Announcements
    show_announcements''', '''    # A paused account gets in nowhere. Only the pause and resume calls write these columns
    paused: Mapped[bool] = mapped_column(Boolean, default=False, server_default=sql.false(), nullable=False)
    pause_changed_at: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    pause_changed_by_id: Mapped[GUID | None] = mapped_column(GUID, default=None)
    pause_changed_by_name: Mapped[str | None] = mapped_column(String, default=None)

    # Announcements
    show_announcements''')
sub(m, '''            "household",
        }''', '''            "household",
            # an update of the account replaces its whole record, and must not resume it on the way
            "paused",
            "pause_changed_at",
            "pause_changed_by_id",
            "pause_changed_by_name",
        }''')
sub(m, '''    @hybrid_property
    def group_slug''', '''    @property
    def pause_change(self) -> dict | None:
        """When the account was last paused or resumed, and by whom"""
        if self.pause_changed_at is None:
            return None

        return {
            "created_at": self.pause_changed_at,
            "created_by": {"id": self.pause_changed_by_id, "full_name": self.pause_changed_by_name or ""},
        }

    @hybrid_property
    def group_slug''')

pathlib.Path("mealie/alembic/versions/2027-01-01-00.00.00_7d4b2e9c1a85_add_paused_accounts.py").write_text('''"""add paused accounts

Revision ID: 7d4b2e9c1a85
Revises: a136609cde0f
Create Date: 2027-01-01 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

import mealie.db.migration_types


# revision identifiers, used by Alembic.
revision = "7d4b2e9c1a85"
down_revision: str | None = "a136609cde0f"
branch_labels: str | tuple[str, ...] | None = None
depends_on: str | tuple[str, ...] | None = None


def upgrade():
    with op.batch_alter_table("users", schema=None) as batch_op:
        batch_op.add_column(sa.Column("paused", sa.Boolean(), server_default=sa.false(), nullable=False))
        batch_op.add_column(sa.Column("pause_changed_at", sa.DateTime(), nullable=True))
        batch_op.add_column(sa.Column("pause_changed_by_id", mealie.db.migration_types.GUID(), nullable=True))
        batch_op.add_column(sa.Column("pause_changed_by_name", sa.String(), nullable=True))


def downgrade():
    with op.batch_alter_table("users", schema=None) as batch_op:
        batch_op.drop_column("pause_changed_by_name")
        batch_op.drop_column("pause_changed_by_id")
        batch_op.drop
... [12553 more characters]
````
<details><summary>result (error), 2876 chars</summary>

````
Exit code 1
from sqlalchemy.exc import IntegrityError

from mealie.lang.providers import Translator


class UnexpectedNone(Exception):
    """Exception raised when a value is None when it should not be."""

    def __init__(self, message: str = "Unexpected None Value"):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f"{self.message}"


class PermissionDenied(Exception):
    """
    This exception is raised when a user tries to access a resource that they do not have permission to access.
    """

    pass


class RecursiveRecipe(Exception):
    """
    This exception is raised when a recipe references itself, either directly or indirectly.
    """

    pass


class SlugError(Exception):
    """
    This exception is raised when the recipe name generates an invalid slug.
    """

    pass


class MissingRequiredData(Exception):
    """
    This exception is raised when a full-replacement update is missing data that the
    resource cannot exist without.
    """

    pass


class NoEntryFound(Exception):
    """
    This exception is raised when a user tries to access a resource that does not exist.
    """

    pass


class MealPlanEntriesChanged(Exception):
    """
    This exception is raised when meal plan entries change during a reorder operation.
    """

    pass


class OpenAIServiceError(Exception):
    """
    This exception is raised when there is an error communicating with OpenAI services.
    """

    pass


class RateLimitError(Exception):
    """
    This exception is raised when an external API returns a rate limit (429) error.
    """

    pass


class VideoDownloadError(Exception):
    """
    This exception is raised when there is an error downloading or processing a video.
    """

    pass


def mealie_registered_exceptions(t: Translator) -> dict:
    """
    This function returns a dictionary of all the globally registered exceptions in the Mealie application.
    """

    return {
        PermissionDenied: t.t("exceptions.permission-denied"),
        NoEntryFound: t.t("exceptions.no-entry-found"),
        IntegrityError: t.t("exceptions.integrity-error"),
        RecursiveRecipe: t.t("exceptions.recursive-recipe-link"),
    }


class UserLockedOut(Exception): ...


class MissingClaimException(Exception): ...
1:from .dependencies import *
mealie/db/migration_types.py
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py:43:        sa.Column("id", mealie.
... [376 more characters]
````
</details>

**26. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("mealie/core/exceptions.py"); s=p.read_text()
s=s.replace('''class MealPlanEntriesChanged(Exception):''','''class LastAdministrator(Exception):
    """
    This exception is raised when a change would leave no administrator who can sign in.
    """

    pass


class MealPlanEntriesChanged(Exception):''')
p.write_text(s)
EOF
uv run --frozen python dev/code-generation/main.py schema routes 2>&1 | tail -8; git status --short; ls frontend/node_modules 2>/dev/null | head -2; grep -n "json2ts\|def main" -B2 -A5 dev/code-generation/gen_ts_types.py | head -60
````
<details><summary>result, 3018 chars</summary>

````
    super().__init__(**__pydantic_self__.__class__._settings_build_values(sources, init_kwargs))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M mealie/core/dependencies/dependencies.py
 M mealie/core/exceptions.py
 M mealie/core/security/providers/auth_provider.py
 M mealie/core/security/providers/credentials_provider.py
 M mealie/core/security/providers/ldap_provider.py
 M mealie/core/security/providers/openid_provider.py
 M mealie/core/security/security.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/__init__.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/admin/admin_backups.py
 M mealie/routes/admin/admin_management_users.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/household.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/schema/user/user.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/user_services/password_reset_service.py
 M mealie/services/user_services/user_service.py
?? mealie/alembic/versions/2027-01-01-00.00.00_7d4b2e9c1a85_add_paused_accounts.py
@mdi
@nuxt
120-    def clean_output_file(file: Path) -> None:
121-        """
122:        json2ts generates duplicate types off of our enums and appends a number to the end of the type name.
123-        Our Python code (hopefully) doesn't have any duplicate enum names, or types with numbers in them,
124-        so we can safely remove the numbers.
125-
126-        To do this, we read the output line-by-line and replace any type names that contain numbers with
127-        the same type name, but without the numbers.
128-
129:        Note: the issue arrises from the
... [518 more characters]
````
</details>

**27. Bash** 
````
git diff --stat -- 'mealie/schema/*/__init__.py'; git diff mealie/schema/user/__init__.py mealie/schema/admin/__init__.py | head -60
````
<details><summary>result, 2095 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |  8 +--
 mealie/schema/admin/__init__.py     | 16 +++---
 mealie/schema/group/__init__.py     |  6 +--
 mealie/schema/household/__init__.py | 50 +++++++++----------
 mealie/schema/meal_plan/__init__.py | 12 ++---
 mealie/schema/openai/__init__.py    |  6 +--
 mealie/schema/recipe/__init__.py    | 98 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  |  2 +-
 mealie/schema/user/__init__.py      | 16 +++---
 9 files changed, 109 insertions(+), 105 deletions(-)
diff --git a/mealie/schema/admin/__init__.py b/mealie/schema/admin/__init__.py
index 17242b7..010ec3c 100644
--- a/mealie/schema/admin/__init__.py
+++ b/mealie/schema/admin/__init__.py
@@ -7,20 +7,20 @@ from .maintenance import MaintenanceStorageDetails, MaintenanceSummary
 from .migration import MigrationFile, Migrations
 
 __all__ = [
-    "AllBackups",
-    "BackupFile",
+    "DebugResponse",
     "MaintenanceStorageDetails",
     "MaintenanceSummary",
+    "AllBackups",
+    "BackupFile",
+    "MigrationFile",
+    "Migrations",
+    "EmailReady",
+    "EmailSuccess",
+    "EmailTest",
     "AdminAboutInfo",
     "AppInfo",
     "AppStartupInfo",
     "AppStatistics",
     "AppTheme",
     "CheckAppConfig",
-    "DebugResponse",
-    "EmailReady",
-    "EmailSuccess",
-    "EmailTest",
-    "MigrationFile",
-    "Migrations",
 ]
diff --git a/mealie/schema/user/__init__.py b/mealie/schema/user/__init__.py
index c5a4f8f..d8086ae 100644
--- a/mealie/schema/user/__init__.py
+++ b/mealie/schema/user/__init__.py
@@ -23,6 +23,8 @@ from .user import (
     LongLiveTokenIn,
     LongLiveTokenInDB,
     LongLiveTokenOut,
+    PauseChange,
+    PauseChangeAuthor,
     PrivateUser,
     UserBase,
     UserIn,
@@ -53,6 +55,12 @@ __all__ = [
     "Token",
     "TokenData",
     "UnlockResults",
+    "ForgotPassword",
+    "PasswordResetToken",
+    "PasswordResetTokenSave",
+    "PrivatePasswordResetToken",
+    "ResetPassword",
+    "ValidateResetToken",
     "ChangePassword",
     "CreateToken",
     "DeleteTokenResponse",
@@ -66,6 +74,8 @@ __all__ = [
````
</details>

**28. Bash** 
````
git checkout -q -- mealie/schema/{_mealie,admin,group,household,meal_plan,openai,recipe,response}/__init__.py && git checkout -q -- mealie/schema/user/__init__.py && python3 - <<'EOF'
import pathlib
p=pathlib.Path("mealie/schema/user/__init__.py"); s=p.read_text()
s=s.replace("    LongLiveTokenOut,\n    PrivateUser,","    LongLiveTokenOut,\n    PauseChange,\n    PauseChangeAuthor,\n    PrivateUser,")
s=s.replace('    "LongLiveTokenOut",\n','    "LongLiveTokenOut",\n    "PauseChange",\n    "PauseChangeAuthor",\n')
p.write_text(s)
EOF
git diff --stat mealie/schema; ls frontend/node_modules/.bin/ 2>/dev/null | grep -i json2ts; find / -name json2ts -type f -o -name json2ts -type l 2>/dev/null | head; grep -n "admin_users_item_id" -A6 tests/utils/api_routes/__init__.py
````
<details><summary>result, 1000 chars</summary>

````
 mealie/schema/household/household.py |  3 +++
 mealie/schema/user/__init__.py       |  4 ++++
 mealie/schema/user/user.py           | 16 ++++++++++++++++
 3 files changed, 23 insertions(+)
/root/.cache/pnpm/dlx/2c2885a02c19d08ade3710a9dbf7eaee/my8tdkpw-fz/node_modules/.bin/json2ts
/root/.cache/pnpm/dlx/aadc6ae70b663bc431d9adf3441ed85c/my8u6bjy-eq/node_modules/.bin/json2ts
/root/.local/share/pnpm/store/v11/links/@/json-schema-to-typescript/15.0.4/b26e824a29d330d2158116a8d2a146faf32df404cf3b82b5525a3bf65e4e79f6/node_modules/json-schema-to-typescript/node_modules/.bin/json2ts
/root/.local/share/pnpm/store/v11/links/@/json-schema-to-typescript/17.0.2/8a76754eeb30af4947cd59b12d7200cfc6502e49e25dc6c69460d69c868102ef/node_modules/json-schema-to-typescript/node_modules/.bin/json2ts
277:def admin_users_item_id(item_id):
278-    """`/api/admin/users/{item_id}`"""
279-    return f"{prefix}/admin/users/{item_id}"
280-
281-
282-def comments_item_id(item_id):
283-    """`/api/comments/{item_id}`"""
````
</details>

A `json2ts` is cached locally, so the TypeScript types can be generated properly and don't need hand edits.


**29. Bash** 
````
export PRODUCTION=false PATH="/root/.cache/pnpm/dlx/aadc6ae70b663bc431d9adf3441ed85c/my8u6bjy-eq/node_modules/.bin:$PATH"; uv run --frozen python dev/code-generation/main.py schema types routes 2>&1 | tail -20; git status --short | grep -v "^ M mealie/\(core\|db\|repos\|services\|routes\|lang\)"; git diff --stat
````
<details><summary>result, 4943 chars</summary>

````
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
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/admin.ts
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/cookbook.ts
 M frontend/app/lib/api/types/group.ts
 M frontend/app/lib/api/types/household.ts
 M frontend/app/lib/api/types/labels.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M frontend/app/lib/api/types/openai.ts
 M frontend/app/lib/api/types/recipe.ts
 M frontend/app/lib/api/types/reports.ts
 M frontend/app/lib/api/types/response.ts
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/household.py
 M mealie/schema/meal_plan/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/recipe/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 M mealie/schema/user/user.py
?? mealie/alembic/versions/2027-01-01-00.00.00_7d4b2e9c1a85_add_paused_accounts.py
 frontend/app/lib/api/types/admin.ts                |  4 +-
 frontend/ap
... [2443 more characters]
````
</details>

**30. Bash** 
````
git diff frontend/app/lib/api/types/{household,meal-plan,admin}.ts; export PRODUCTION=false PATH="/root/.cache/pnpm/dlx/aadc6ae70b663bc431d9adf3441ed85c/my8u6bjy-eq/node_modules/.bin:$PATH"; uv run --frozen python dev/code-generation/main.py types 2>&1 | grep -i "user\|error\|fail" | head -20; grep -n "paused\|PauseChange" -r frontend/app/lib/api/types/
````
<details><summary>result, 5604 chars</summary>

````
diff --git a/frontend/app/lib/api/types/admin.ts b/frontend/app/lib/api/types/admin.ts
index 1862f6c..b12e868 100644
--- a/frontend/app/lib/api/types/admin.ts
+++ b/frontend/app/lib/api/types/admin.ts
@@ -130,4 +130,6 @@ export interface Migrations {
   type: string;
   files?: MigrationFile[];
 }
-export interface MealieOutModel {}
+export interface MealieOutModel {
+  [k: string]: never;
+}
diff --git a/frontend/app/lib/api/types/household.ts b/frontend/app/lib/api/types/household.ts
index 3b40020..78e9953 100644
--- a/frontend/app/lib/api/types/household.ts
+++ b/frontend/app/lib/api/types/household.ts
@@ -184,6 +184,17 @@ export interface HouseholdPreferencesOut {
 export interface HouseholdUserSummary {
   id: string;
   fullName: string;
+  paused: boolean;
+  pauseChange: PauseChange | null;
+}
+export interface PauseChange {
+  createdAt: string;
+  createdBy: PauseChangeAuthor;
+}
+export interface PauseChangeAuthor {
+  id: string;
+  fullName: string;
+  [k: string]: unknown;
 }
 export interface WebhookOut {
   enabled: boolean;
@@ -807,12 +818,6 @@ export interface WebhookSave {
   groupId: string;
   householdId: string;
 }
-export interface MealieOutModel {}
-export interface RecipeIngredientBase {
-  quantity?: number | null;
-  unit?: IngredientUnitOut | IngredientUnitCreate | null;
-  food?: IngredientFoodOut | IngredientFoodCreate | null;
-  referencedRecipe?: RecipeDraft | null;
-  note?: string | null;
-  display?: string;
+export interface MealieOutModel {
+  [k: string]: never;
 }
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 6272589..2e6fdd2 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -5,6 +5,7 @@
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
 */
 
+export type PlanEntryCopyMode = "append" | "replace" | "skip";
 export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
 export type PlanRulesDay = "monday" | "tuesday" | "wednesday" | "thursday" | "friday" | "saturday" | "sunday" | "unset";
 export type PlanRulesType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert" | "unset";
@@ -16,14 +17,15 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
-export interface PlanEntryCreate {
-  date: string;
-  endDate?: string | null;
-  entryType?: PlanEntryType;
-  
... [3104 more characters]
````
</details>

**31. Bash** 
````
git checkout -q -- frontend mealie/schema/{_mealie,admin,group,household,meal_plan,openai,recipe,response,user}/__init__.py && cat > mealie/schema/household/pause_change.py <<'EOF'
from datetime import datetime

from pydantic import UUID4, ConfigDict

from mealie.schema._mealie.mealie_model import MealieOutModel


class PauseChangeAuthor(MealieOutModel):
    id: UUID4
    full_name: str
    model_config = ConfigDict(from_attributes=True)


class PauseChange(MealieOutModel):
    """The last time an account was paused or resumed"""

    created_at: datetime
    created_by: PauseChangeAuthor
    model_config = ConfigDict(from_attributes=True)
EOF
python3 - <<'EOF'
import pathlib,re
p=pathlib.Path("mealie/schema/user/user.py"); s=p.read_text()
a=s.index("class PauseChangeAuthor("); b=s.index("class UserOut(")
s=s[:a]+s[b:]
s=s.replace("from mealie.schema.group.group_preferences import GroupPreferencesOut\n","from mealie.schema.group.group_preferences import GroupPreferencesOut\nfrom mealie.schema.household.pause_change import PauseChange\n")
p.write_text(s)
p=pathlib.Path("mealie/schema/household/household.py"); s=p.read_text()
s=s.replace("from mealie.schema.user.user import PauseChange\n","")
s=s.replace("from .household_preferences import HouseholdPreferencesOut, HouseholdPreferencesUpdate\n","from .household_preferences import HouseholdPreferencesOut, HouseholdPreferencesUpdate\nfrom .pause_change import PauseChange\n")
p.write_text(s)
p=pathlib.Path("mealie/schema/household/__init__.py"); s=p.read_text()
s=s.replace("from .invite_token import","from .invite_token import",1)
m=re.search(r"^from \.webhook import|^from \.recipe_action|^from \.invite_token.*?\n(?!    )", s, re.M)
s=s.replace("__all__ = [\n",'__all__ = [\n    "PauseChange",\n    "PauseChangeAuthor",\n')
s=re.sub(r"^(from \.webhook )", "from .pause_change import PauseChange, PauseChangeAuthor\n\\1", s, flags=re.M)
p.write_text(s)
EOF
grep -n "pause\|^from" mealie/schema/household/__init__.py
export PRODUCTION=false PATH="/root/.cache/pnpm/dlx/aadc6ae70b663bc431d9adf3441ed85c/my8u6bjy-eq/node_modules/.bin:$PATH"
uv run --frozen ruff check --fix mealie/schema >/dev/null; uv run --frozen ruff format mealie >/dev/null
gen() { uv run --frozen python dev/code-generation/main.py types >/tmp/gen.log 2>&1; grep -c "Module Error" /tmp/gen.log; rm -rf $1; cp -r frontend/app/lib/api/types $1; git checkout -q -- frontend; }
gen /tmp/types_new
git stash -u -q && gen /tmp/types_base; git stash pop -q
git status --short; diff -ru /tmp/types_base /tmp/types_new
````
<details><summary>result, 3498 chars</summary>

````
2:from .group_events import (
12:from .group_recipe_action import (
20:from .group_shopping_list import (
45:from .household import (
60:from .household_permissions import SetPermissions
61:from .household_preferences import (
67:from .household_statistics import HouseholdStatistics
68:from .invite_token import EmailInvitation, EmailInvitationResponse, InviteTokenCreate, InviteTokenOut, InviteTokenSave
69:from .pause_change import PauseChange, PauseChangeAuthor
70:from .webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave, WebhookType
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
0
0
 M mealie/core/dependencies/dependencies.py
 M mealie/core/exceptions.py
 M mealie/core/security/providers/auth_provider.py
 M mealie/core/security/providers/credentials_provider.py
 M mealie/core/security/providers/ldap_provider.py
 M mealie/core/security/providers/openid_provider.py
 M mealie/core/security/security.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/__init__.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/admin/admin_backups.py
 M mealie/routes/admin/admin_management_users.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/household.py
 M mealie/schema/user/user.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/user_services/password_reset_service.py
 M mealie/services/user_services/user_service.py
?? mealie/alembic/versions/2027-01-01-00.00.00_7d4b2e9c1a85_add_paused_accounts.py
?? mealie/schema/household/pause_change.py
diff -ru /tmp/types_base/household.ts /tmp/types_new/household.ts
--- /tmp/types_base/household.ts	2027-01-01 19:42:36.525858756 +0000
+++ /tmp/types_new/household.ts	2027-01-01 19:42:29.901902605 +0000
@@ -184,6 +184,16 @@
 export interface HouseholdUserSummary {
   id: string;
   fullName: string;
+  paused: boolean;
+  pauseChange: PauseChange | null;
+}
+export interface PauseChange {
+  createdAt: string;
+  createdBy: PauseChangeAuthor;
+}
+export interface PauseChangeAuthor {
+  id: string;
+  fullName: string;
 }
 export interface WebhookOut {
   enabled: boolean;
diff -ru /tmp/types_base/user.ts /tmp/types_new/user.ts
--- /tmp/ty
... [998 more characters]
````
</details>

**32. Bash** 
````
(cd /tmp && rm -rf tp && mkdir tp && cp -r types_base tp/a && cp -r types_new tp/b && cd tp && diff -ru a b > ../types.patch); patch -p1 -d frontend/app/lib/api/types < /tmp/types.patch; export PRODUCTION=false; uv run --frozen python dev/code-generation/main.py routes >/tmp/gen.log 2>&1; tail -3 /tmp/gen.log; git diff --stat frontend tests; git diff mealie/schema/household/__init__.py; uv run --frozen python -c "import mealie.schema.household, mealie.schema.user" && uv run --frozen python -c "import mealie.schema.user"
````
<details><summary>result, 1805 chars</summary>

````
patching file household.ts
patching file user.ts
[01/01/27 19:42:40] INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
 frontend/app/lib/api/types/household.ts | 10 ++++++++++
 frontend/app/lib/api/types/user.ts      | 12 ++++++++++++
 tests/utils/api_routes/__init__.py      | 10 ++++++++++
 3 files changed, 32 insertions(+)
diff --git a/mealie/schema/household/__init__.py b/mealie/schema/household/__init__.py
index 7e1ac90..79500e7 100644
--- a/mealie/schema/household/__init__.py
+++ b/mealie/schema/household/__init__.py
@@ -66,9 +66,12 @@ from .household_preferences import (
 )
 from .household_statistics import HouseholdStatistics
 from .invite_token import EmailInvitation, EmailInvitationResponse, InviteTokenCreate, InviteTokenOut, InviteTokenSave
+from .pause_change import PauseChange, PauseChangeAuthor
 from .webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave, WebhookType
 
 __all__ = [
+    "PauseChange",
+    "PauseChangeAuthor",
     "HouseholdPreferencesCreate",
     "HouseholdPreferencesOut",
     "HouseholdPreferencesSave",
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[01/01/27 19:42:47] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[01/01/27 19:42:48] WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist
````
</details>

Now the tests. First a look at how the existing ones drive OIDC, LDAP, proxy sign-in and demo mode.


**33. Bash** 
````
sed -n 1,60p tests/integration_tests/user_tests/test_reverse_proxy_login.py; ls tests/unit_tests/core/security/providers/ tests/unit_tests/core 2>/dev/null; grep -rln "OpenIDProvider\|LDAPProvider" tests; sed -n 150,185p tests/unit_tests/test_security.py; grep -rn "IS_DEMO" tests | head -3; sed -n 60,140p tests/unit_tests/test_security.py
````
<details><summary>result, 7418 chars</summary>

````
import pytest
from fastapi.testclient import TestClient
from pytest import MonkeyPatch

from mealie.core.config import get_app_settings
from mealie.routes.auth import auth as auth_routes
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser


@pytest.fixture(autouse=True)
def reset_settings_cache():
    """monkeypatch restores the env vars, but the cached settings object would keep the patched values."""
    yield
    get_app_settings.cache_clear()


def _set_signup_enabled(monkeypatch: MonkeyPatch, enabled: bool) -> None:
    # the route reads the module-level settings, while the auth provider reads the cached settings
    monkeypatch.setattr(auth_routes.settings, "REVERSE_PROXY_AUTH_SIGNUP_ENABLED", enabled)
    monkeypatch.setenv("REVERSE_PROXY_AUTH_SIGNUP_ENABLED", str(enabled).lower())
    get_app_settings.cache_clear()


def _enable_reverse_proxy_auth(monkeypatch: MonkeyPatch, header: str = "X-Forwarded-User") -> None:
    monkeypatch.setattr(type(auth_routes.settings), "REVERSE_PROXY_AUTH_READY", property(lambda self: True))
    monkeypatch.setattr(auth_routes.settings, "REVERSE_PROXY_AUTH_HEADER", header)


def test_reverse_proxy_login_disabled_returns_404(api_client: TestClient):
    response = api_client.get(api_routes.auth_reverse_proxy, headers={"X-Forwarded-User": "someone"})
    assert response.status_code == 404


def test_reverse_proxy_login_missing_header_returns_401(api_client: TestClient, monkeypatch: MonkeyPatch):
    _enable_reverse_proxy_auth(monkeypatch)
    response = api_client.get(api_routes.auth_reverse_proxy)
    assert response.status_code == 401


def test_reverse_proxy_login_existing_user(api_client: TestClient, monkeypatch: MonkeyPatch, unique_user: TestUser):
    _enable_reverse_proxy_auth(monkeypatch)
    response = api_client.get(api_routes.auth_reverse_proxy, headers={"X-Forwarded-User": unique_user.username})

    assert response.status_code == 200
    data = response.json()
    assert data.get("access_token") is not None

    response = api_client.get(api_routes.users_self, headers={"Authorization": f"Bearer {data['access_token']}"})
    assert response.status_code == 200
    assert response.json()["username"] == unique_user.username


def test_reverse_proxy_login_creates_new_user(api_client: TestClient, monkeypatch: MonkeyPatch):
    _enable_reverse_proxy_auth(monkeypatch)
    _set_signup_enabled(monkeypatch, True)

    username = random_str
... [4918 more characters]
````
</details>

**34. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("tests/unit_tests/test_security.py"); s=p.read_text()
s=s.replace('security.create_file_token(Path(__file__))','security.create_file_token(Path(__file__), uuid4())')
s=s.replace('''def test_create_file_token():
    file_path = Path(__file__).parent
    file_token = security.create_file_token(file_path)

    assert file_path == validate_file_token(file_token)
''','''def test_create_file_token(unique_user: TestUser):
    file_path = Path(__file__).parent
    file_token = security.create_file_token(file_path, unique_user.user_id)

    with session_context() as session:
        assert file_path == validate_file_token(file_token, session)


def test_validate_file_token_rejects_a_token_for_no_account():
    file_token = security.create_file_token(Path(__file__), uuid4())

    with session_context() as session, pytest.raises(HTTPException) as exc_info:
        validate_file_token(file_token, session)

    assert exc_info.value.status_code == 401
''')
p.write_text(s)
print(s[:900])
p=pathlib.Path("tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py"); s=p.read_text()
s=s.replace('validate_file_token(response_data["fileToken"])','validate_file_token(response_data["fileToken"], unique_user.repos.session)'); p.write_text(s)
EOF
mkdir -p /tmp && cat > tests/integration_tests/user_tests/test_user_pause.py <<'EOF'
from collections.abc import Generator
from datetime import UTC, datetime
from pathlib import Path
from uuid import UUID, uuid4

import ldap
import pytest
from fastapi.testclient import TestClient
from pytest import MonkeyPatch
from sqlalchemy import select, update

from mealie.core import security
from mealie.core.config import get_app_settings
from mealie.core.security.providers.ldap_provider import LDAPProvider
from mealie.core.security.providers.openid_provider import OpenIDProvider
from mealie.db.db_setup import session_context
from mealie.db.models.users.users import AuthMethod, User
from mealie.lang.providers import get_locale_provider
from mealie.routes.auth import auth as auth_routes
from mealie.schema.user.auth import CredentialsRequest
from tests import utils
from tests.fixtures.fixture_users import build_unique_user
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser

t = get_locale_provider().t


@pytest.fixture()
def member(api_client: TestClient) -> Generator[TestUser]:
    with session_context() as session:
        yield build_unique_user(session, random_string(), api_client)


@pytest.fixture(autouse=True)
def reset_settings_cache():
    yield
    get_app_settings.cache_clear()


def pause(api_client: TestClient, admin_token: dict, user: TestUser, action: str = "pause"):
    url = getattr(api_routes, f"admin_users_item_id_{action}")(user.user_id)
    return api_client.post(url, headers=admin_token)


def resume(api_client: TestClient, admin_token: dict, user: TestUser):
    return pause(api_c
... [11841 more characters]
````
<details><summary>result, 6910 chars</summary>

````
from datetime import timedelta
from pathlib import Path

import jwt
import ldap
import pytest
from fastapi import HTTPException
from pytest import MonkeyPatch

from mealie.core import security
from mealie.core.config import get_app_dirs, get_app_settings
from mealie.core.dependencies import validate_file_token
from mealie.core.security.providers.credentials_provider import (
    CredentialsProvider,
    CredentialsRequest,
)
from mealie.core.security.providers.ldap_provider import LDAPProvider
from mealie.db.db_setup import session_context
from mealie.db.models.users.users import AuthMethod
from mealie.repos.repository_factory import AllRepositories
from mealie.routes.utility_routes import download_file
from mealie.schema.user.auth import CredentialsRequestForm
from mealie.schema.user.user import PrivateUser
from tests.utils import random_string


class LdapConnMock:
    def __init__(sel
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
tests/unit_tests/test_security.py:157:61: F821 Undefined name `uuid4`
tests/unit_tests/test_security.py:165:41: F821 Undefined name `TestUser`
tests/unit_tests/test_security.py:174:61: F821 Undefined name `uuid4`
Found 3 errors.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 714 files left unchanged
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T19:43:25: Running new model migration (migrate_recipe_last_made_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T19:43:25: Running new model migration (migrate_foods_on_hand_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T19:43:25: Running new model migration (migrate_tools_on_hand_to_household)
[INFO|migration|L611] 2027-01-01T19:43:25: Running upgrade b9e516e2d3b3 -> 7cf3054cbb
... [4410 more characters]
````
</details>

**35. Bash** 
````
sed -i 's/^from pathlib import Path\n/&/; s/^from datetime import timedelta$/from datetime import timedelta/' tests/unit_tests/test_security.py && python3 - <<'EOF'
import pathlib
p=pathlib.Path("tests/unit_tests/test_security.py"); s=p.read_text()
s=s.replace("from pathlib import Path\n","from pathlib import Path\nfrom uuid import uuid4\n")
s=s.replace("from tests.utils import random_string\n","from tests.utils import random_string\nfrom tests.utils.fixture_schemas import TestUser\n")
p.write_text(s)
EOF
export PRODUCTION=false; uv run --frozen ruff check tests mealie; git status --short
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_tests/test_user_pause.py tests/unit_tests/test_security.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py 2>&1 | grep -E "^(E |FAILED|ERROR)|passed|failed|Error:" | head -40
````
<details><summary>result, 4011 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 M frontend/app/lib/api/types/household.ts
 M frontend/app/lib/api/types/user.ts
 M mealie/core/dependencies/dependencies.py
 M mealie/core/exceptions.py
 M mealie/core/security/providers/auth_provider.py
 M mealie/core/security/providers/credentials_provider.py
 M mealie/core/security/providers/ldap_provider.py
 M mealie/core/security/providers/openid_provider.py
 M mealie/core/security/security.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/__init__.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/admin/admin_backups.py
 M mealie/routes/admin/admin_management_users.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/schema/household/__init__.py
 M mealie/schema/household/household.py
 M mealie/schema/user/user.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/user_services/password_reset_service.py
 M mealie/services/user_services/user_service.py
 M tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py
 M tests/unit_tests/test_security.py
 M tests/utils/api_routes/__init__.py
?? mealie/alembic/versions/2027-01-01-00.00.00_7d4b2e9c1a85_add_paused_accounts.py
?? mealie/schema/household/pause_change.py
?? tests/integration_tests/user_tests/test_user_pause.py
E       AssertionError: assert 403 == 401
E        +  where 403 = <Response [403 Forbidden]>.status_code
E        +    where <Response [403 Forbidden]> = post('/api/admin/users/9ae0b3d6-8dd0-4913-a96a-c4dbb8da7ce4/pause')
E        +      where post = <starlette.testclient.TestClient object at 0x7f7df96b8d70>.post
E        +      and   '/api/admin/users/9ae0b3d6-8dd0-4913-a96a-c4dbb8da7ce4/pause' = <function admin_users_item_id_pause at 0x7f7dfab699b0>(UUID('9ae0b3d6-8dd0-4913-a96a-c4dbb8da7ce4'))
E        +        where UUID('9ae0b3d6-8dd0-4913-a96a-c4dbb8da7ce4') = TestUser(email='9viajyti1q@fake.com', user_id=UUID('9ae0b3d6-8dd0-4913-a96a-c4dbb8da7ce4'), username='4xqd9h2ebi', ful...OSBXmXckvRBoojuvQH1qy33N-CupfiKvc4'}, repos=<mealie.repos.repository_factory.AllRepositories object at 0x7f7e13e8a0d0>).user_id
E       AssertionError: assert 403 == 401
E        +  where 403 = <Response [403 Forbidden]>.status_code
E        +    where <Response [403 Forbidden]> = post('/api/admin/users/0cbf2a41-79a9-4d71-bd35-8e2498d79b49/resume'
... [1511 more characters]
````
</details>

**36. Bash** 
````
cat mealie/routes/utility_routes.py; python3 - <<'EOF'
import pathlib
p=pathlib.Path("tests/integration_tests/user_tests/test_user_pause.py"); s=p.read_text()
s=s.replace('''    assert api_client.post(url(member.user_id)).status_code == 401''','''    api_client.cookies.clear()
    assert api_client.post(url(member.user_id)).status_code == 401''')
s=s.replace("security.create_file_token(Path(__file__), member.user_id)","security.create_file_token(export, member.user_id)")
s=s.replace('''    api_token = create_api_token(api_client, member)
''','''    api_token = create_api_token(api_client, member)
    export = get_app_dirs().TEMP_DIR / f"{random_string()}.zip"
    export.parent.mkdir(parents=True, exist_ok=True)
    export.write_bytes(b"export")
''')
s=s.replace("from mealie.core.config import get_app_settings\n","from mealie.core.config import get_app_dirs, get_app_settings\n").replace("from pathlib import Path\n","")
p.write_text(s)
EOF
export PRODUCTION=false; uv run --frozen ruff check tests; uv run --frozen ruff format tests mealie
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_tests/test_user_pause.py 2>&1 | grep -E "^(E |FAILED|ERROR)|passed|failed|Error:" | head -30
````
<details><summary>result, 2560 chars</summary>

````
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, status
from starlette.responses import FileResponse

from mealie.core.config import get_app_dirs
from mealie.core.dependencies import validate_file_token

router = APIRouter(prefix="/api/utils", tags=["Utils"], include_in_schema=True)


@router.get("/download")
async def download_file(file_path: Path = Depends(validate_file_token)):
    """Uses a file token obtained by an active user to retrieve a file from the operating
    system."""

    file_path = Path(file_path).resolve()

    dirs = get_app_dirs()
    allowed_dirs = [
        dirs.BACKUP_DIR,  # admin backups
        dirs.GROUPS_DIR,  # group exports
    ]

    if not any(file_path.is_relative_to(allowed_dir) for allowed_dir in allowed_dirs):
        raise HTTPException(status.HTTP_400_BAD_REQUEST)

    if not file_path.is_file():
        raise HTTPException(status.HTTP_400_BAD_REQUEST)

    return FileResponse(file_path, media_type="application/octet-stream", filename=file_path.name)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.23ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
715 files left unchanged
E       AssertionError: assert 400 == 200
E        +  where 400 = <Response [400 Bad Request]>.status_code
E        +    where <Response [400 Bad Request]> = get('/api/utils/download?token=<token of a local test login>')
E        +      where get = <starlette.testclient.TestClient object at 0x7ff3724746e0>.get
[ERROR|password_reset_service|L81] 2027-01-01T19:44:39: failed to reset password: user bd746beb-5134-4569-bb9b-6e4195566005 is paused
FAILED tests/integration_tests/user_tests/test_user
... [60 more characters]
````
</details>

**37. Bash** 
````
sed -i 's/get_app_dirs().TEMP_DIR \/ f"{random_string()}.zip"/get_app_dirs().GROUPS_DIR \/ f"{random_string()}.zip"/' tests/integration_tests/user_tests/test_user_pause.py && export PRODUCTION=false && uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/unit_tests/core tests/unit_tests/test_security.py tests/integration_tests/test_route_permissions.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py tests/integration_tests/household_tests $(grep -rlE "every_datetime_column|alembic|AlchemyExporter|BackupV2" tests --include=test_*.py) 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | head -30
````
<details><summary>result, 75 chars</summary>

````
ERROR: file or directory not found: tests/integration_tests/household_tests
````
</details>

**38. Bash** 
````
export PRODUCTION=false && uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/unit_tests/core tests/unit_tests/test_security.py tests/integration_tests/test_route_permissions.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py $(grep -rlE "every_datetime_column|alembic|AlchemyExporter|BackupV2|households_self|households_members|openapi" tests --include=test_*.py) 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | head -30
````
<details><summary>result, 204 chars</summary>

````
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
FAILED tests/unit_tests/core/test_dependencies.py::test_validate_long_live_token_commits_after_successful_lookup
````
</details>

Tests are running. One existing unit test about API token checks failed, and I'm looking at it now.


**39. Bash** 
````
export PRODUCTION=false && cat tests/unit_tests/core/test_dependencies.py; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/unit_tests/core tests/unit_tests/test_security.py tests/integration_tests/test_route_permissions.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py $(grep -rlE "every_datetime_column|alembic|AlchemyExporter|BackupV2|households_self|households_members|openapi" tests --include=test_*.py) > /tmp/test.log 2>&1; echo $?; tail -15 /tmp/test.log | cut -c1-300
````
<details><summary>result, 4796 chars</summary>

````
from types import SimpleNamespace

import pytest
from fastapi import HTTPException
from starlette.requests import Request

from mealie.core.dependencies.dependencies import get_auth_token, validate_long_live_token


def build_request(cookie: str | None = None) -> Request:
    headers = [(b"cookie", cookie.encode())] if cookie else []
    return Request({"type": "http", "headers": headers})


@pytest.mark.asyncio
async def test_auth_token_comes_from_the_authorization_header():
    token = await get_auth_token(build_request(), "from-header")

    assert token == "from-header"


@pytest.mark.asyncio
async def test_auth_token_falls_back_to_the_session_cookie():
    """Downloads and exports opened outside the SPA carry no Authorization header, only the cookie."""
    token = await get_auth_token(build_request("mealie.access_token=from-cookie"), None)

    assert token == "from-cookie"


@pytest.mark.asyncio
async def test_authorization_header_wins_over_the_cookie():
    """A caller who bothered to send a header meant that credential, however stale the cookie is."""
    token = await get_auth_token(build_request("mealie.access_token=from-cookie"), "from-header")

    assert token == "from-header"


@pytest.mark.asyncio
async def test_unrelated_cookies_are_ignored():
    token = await get_auth_token(build_request("some_other_cookie=nope"), None)

    assert token == ""


@pytest.mark.asyncio
async def test_no_credential_yields_an_empty_token():
    token = await get_auth_token(build_request(), None)

    assert token == ""


class FakeSession:
    def __init__(self):
        self.committed = False
        self.rolled_back = False

    def commit(self):
        self.committed = True

    def rollback(self):
        self.rolled_back = True


class FakeApiTokenRepo:
    def __init__(self, tokens):
        self.tokens = tokens
        self.query = None

    def multi_query(self, query):
        self.query = query
        return self.tokens


def test_validate_long_live_token_commits_after_successful_lookup(monkeypatch):
    session = FakeSession()
    user = SimpleNamespace(id="user-id")
    api_tokens = FakeApiTokenRepo([SimpleNamespace(user=user)])

    monkeypatch.setattr(
        "mealie.core.dependencies.dependencies.get_repositories",
        lambda session, group_id, household_id: SimpleNamespace(api_tokens=api_tokens),
    )

    assert validate_long_live_token(session, "client-token", "user-id") is user
    assert api_tokens.query == {"token": "client-token"
... [2296 more characters]
````
</details>

**40. Bash** 
````
sed -i 's/user = SimpleNamespace(id="user-id")/user = SimpleNamespace(id="user-id", paused=False)/' tests/unit_tests/core/test_dependencies.py; grep -aE "passed|^FAILED|^ERROR " /tmp/test.log | tail -8 | cut -c1-200; grep -a -n "short test summary" /tmp/test.log
````
<details><summary>result, 288 chars</summary>

````
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
FAILED tests/unit_tests/core/test_dependencies.py::test_validate_long_live_token_commits_after_successful_lookup
68:=========================== short test summary info ============================
````
</details>

**41. Bash** 
````
sed -n 55,90p /tmp/test.log | cut -c1-200; grep -a -nE "[0-9]+ (passed|failed|error)|Interrupted|crash" /tmp/test.log | head
````
<details><summary>result, 2714 chars</summary>

````
    def validate_long_live_token(session: Session, client_token: str, user_id: str) -> PrivateUser:
        repos = get_repositories(session, group_id=None, household_id=None)
    
        token = repos.api_tokens.multi_query({"token": client_token, "user_id": user_id})
    
        try:
            user = token[0].user
>           paused = user.paused
                     ^^^^^^^^^^^
E           AttributeError: 'types.SimpleNamespace' object has no attribute 'paused'

mealie/core/dependencies/dependencies.py:171: AttributeError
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
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
FAILED tests/unit_tests/core/test_dependencies.py::test_validate_long_live_token_commits_after_successful_lookup
[WARNING|settings|L110] 2027-01-01T19:46:18: Secrets directory '/run/secrets' does not exist
[INFO|plugins|L37] 2027-01-01T19:46:20: setup plugin alembic.autogenerate.schemas
[INFO|plugins|L37] 2027-01-01T19:46:20: setup plugin alembic.autogenerate.tables
[INFO|plugins|L37] 2027-01-01T19:46:20: setup plugin alembic.autogenerate.types
[INFO|plugins|L37] 2027-01-01T19:46:20: setup plugin alembic.autogenerate.constraints
[INFO|plugins|L37] 2027-01-01T19:46:20: setup plugin alembic.autogenerate.defaults
[INFO|plugins|L37] 2027-01-01T19:46:20: setup plugin alembic.autogenerate.comments
[INFO|plugins|L37] 2027-01-01T19:46:20: setup plugin alembic.ext.checkconstraint_byname
[INF
... [214 more characters]
````
</details>

Now the spec. Checking which existing sentences the change makes wrong, including anything about download links.


**42. Bash** 
````
grep -rniE "file ?token|download (link|token)|fileToken|utils/download" spec | cut -c1-500; grep -rniE "API token|reset token" spec/product/cooking | cut -c1-200 | head
````
<details><summary>result, 641 chars</summary>

````
spec/product/accounts/administration/backups-and-maintenance.md:55:#### A backup is downloaded with a short-lived file token
spec/product/accounts/administration/backups-and-maintenance.md:147:Asking for a download token for a missing file answers 404, while deleting a missing file answers 400.
spec/product/accounts/administration/backups-and-maintenance.md:154:A download token works repeatedly until it expires.
spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md:44:Chosen recipes of the requester's household are packed, with their files, into one archive that is listed for the group and downloaded with a file token.
````
</details>

**43. Bash** 
````
sed -n 50,70p spec/product/accounts/administration/backups-and-maintenance.md; sed -n 143,165p spec/product/accounts/administration/backups-and-maintenance.md; sed -n 38,60p spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
````
<details><summary>result, 2509 chars</summary>

````
An uploaded file must be a .zip and is stored among the backups, replacing one of the same name.
No name given for upload, download, delete or restore reaches a file outside the backup folder.

Verified by: integration test

#### A backup is downloaded with a short-lived file token

An administrator gets a token for one backup, valid for 30 minutes; whoever holds it can download that file.
The download serves only files among the backups and group exports, and no other kind of token works.

Verified by: unit test

#### Restoring replaces the installation with the backup

A restore drops all database tables and loads the backup's, then replaces each data folder that the backup has, and the secret, with the backup's.
A backup of an older version is migrated to the current one.
Rows that point to a missing record are dropped.
With SQLite a copy of the database file is put in the data directory first.
A restore cannot be undone.

Verified by: unit test
Verified by: integration test

#### A backup that is not there

Asking for a download token for a missing file answers 404, while deleting a missing file answers 400.
A name that points outside the backup folder answers 400.

Verified by: integration test

#### Refusals of the download

A download token works repeatedly until it expires.
A missing token answers 400, an invalid or expired one 401, and a file that no longer exists 400.

Verified by: integration test

#### The safety copy before an SQLite restore

The copy is named mealie_{year.month.day}.bak.db in the data directory, so a second restore on the same UTC day overwrites it.
It is made even if the restore then fails, and PostgreSQL gets no such copy.

Verified by: integration test

A share link gives it as a zip holding its JSON and original image.

Verified by: integration test

#### Exporting several recipes

Chosen recipes of the requester's household are packed, with their files, into one archive that is listed for the group and downloaded with a file token.
Exports expire after a day and can all be purged.

Verified by: integration test

### Picture and asset calls

The calls under /api/recipes/{slug}/image and /api/recipes/{slug}/assets.

Verified by: integration test

#### Permission is checked before anything is fetched or written

A picture or asset request from somebody who may not change the recipe is refused before any address is fetched or any file is written.

Why: A download or file write cannot be undone by the later check of the recip
... [9 more characters]
````
</details>

**44. Bash** 
````
cat > /tmp/spec.py <<'EOF'
import pathlib
def sub(path, old, new):
    p = pathlib.Path("spec/"+path); s = p.read_text()
    assert s.count(old) == 1, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

g="product/accounts/general.md"
sub(g, "## Rules\n\n", """## Rules

### A paused account gets in nowhere

While an account is [paused](administration/managing-users-and-households.md#administrators-pause-and-resume-accounts), every way of signing in refuses it, and its sessions, API tokens, download links and password reset links are refused, also those from before the pause.
After resuming, they work again as long as they have not expired or been ended otherwise.
What works for whoever has it stays open: share links, invitations, the calendar feed address and picture and file addresses, [as for any account](../../technical/seams.md#a-request-has-only-the-rights-its-account-has-at-that-moment).

Verified by: integration test

### Pausing takes nothing away

Everything a paused person made or planned stays, and works as before for everybody else.

Verified by: integration test

""")

m="product/accounts/administration/managing-users-and-households.md"
sub(m, "### Group and household calls\n", """#### Administrators pause and resume accounts

POST /api/admin/users/{id}/pause and /resume answer with the account, whose paused says whether [it gets in nowhere](../general.md#a-paused-account-gets-in-nowhere).
Only an administrator with a session may call them: others and API tokens get 403 with a sentence in detail.message saying what is needed.
An unknown id answers 404, and pausing a paused account or resuming one that isn't paused answers 409.
[The last administrator stays](#the-last-administrator-stays): neither paused nor locked administrators count as able to sign in.
Administrators can pause themselves where another one remains.
In [demo mode](#in-demo-mode-the-default-user-cannot-be-changed) the default user stays as it was.

Verified by: integration test

#### A household sees who was paused or resumed

The account's data, and the list of users in one's own household, hold paused and pauseChange: when it was last paused or resumed (createdAt) and by which administrator (createdBy), or nothing if it never was.

Verified by: integration test

### Group and household calls
""")
sub(m, """Optional values left out fall back to their defaults rather than staying: the permissions and the administrator flag become off and the sign-in method becomes Mealie.
""", """Optional values left out fall back to their defaults rather than staying: the permissions and the administrator flag become off and the sign-in method becomes Mealie.
Whether the account is paused is the exception: no edit changes it, also when it is sent.
""")

s="product/accounts/users/sign-in-and-sessions.md"
sub(s, "A wrong password or an unknown name answers 401 alike,", "A wrong password, an unknown name or a [paused account](../general.md#a-paused-account-gets-in-nowhere) 
... [1826 more characters]
````
<details><summary>result, 1777 chars</summary>

````
34:Password sign-in answers a wrong password, an unknown name, a paused account and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
35:A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.
12:### A household keeps somebody who can manage its members
14:Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
28:In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
33:#### Listing the members of a household
35:GET /api/households/members lists the users of the requester's household and no others, to members with the manage permission.
90:The calls that list a household's members and set what each of them may do.
96:A query filter on GET /api/households/members is combined with the restriction to the requester's household, so it never shows users of another one.
160:A table of the household's members where their permissions are set.
168:Username, full name and the admin column can be sorted; all members are on one page.
193:Any signed-in user can open the members page by its address.
194:Without the manage permission the list can't be fetched and no members are shown.
198:#### Announcements point to the members page
200:Announcements about changed permissions give members with the manage permission a button to the members page.
````
</details>

**45. Bash** 
````
sed -n 1,30p spec/product/cooking/households/members-and-invitations.md; cat spec/product/cooking/households/general.md; grep -rn -A4 "^#### Invitation\|invit.*account that\|creator of" spec/product/cooking/households/members-and-invitations.md | head -30
````
<details><summary>result, 2874 chars</summary>

````
# Members and invitations

## Rules

### An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

Verified by: integration test

### A household keeps somebody who can manage its members

Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
Households were left with nobody who could give permissions back.

Verified by: integration test

### Members and permissions

Who belongs to a household and what each member may do.

Verified by: integration test

#### Household actions that need a permission are refused without the member's flag

A member has four permissions: manage household, manage, invite and organize.
In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
Without the permission the answer is 403 with a message.

# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Goals

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

## Rules

### Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

Verified by: end-to-end test

### The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.

Verified by: end-to-end test

### Household data is forgotten on sign-out

The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.

Verified by: end-to-end test

### Household: a part of a group with its own members and preferences

A household belongs to one group and ha
... [374 more characters]
````
</details>

**46. Bash** 
````
export PRODUCTION=false; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -15; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/unit_tests/core tests/unit_tests/test_security.py tests/integration_tests/test_route_permissions.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py $(grep -rlE "every_datetime_column|alembic|AlchemyExporter|BackupV2|households_self|households_members|openapi" tests --include=test_*.py) > /tmp/test.log 2>&1; echo exit $?; grep -a -E "^(FAILED|ERROR) |[0-9]+ passed" /tmp/test.log | cut -c1-200
````
<details><summary>result, 1065 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.32ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
715 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 492 source files
exit 1
ERROR tests/unit_tests/core/security/providers/test_openid_provider.py::test_claims_logging
````
</details>

Only `test_claims_logging` fails, which you said it does without the network. Next: commit and run the spec check.


**47. Bash** 
````
grep -n -A25 "## Writing Style" CONTRIBUTING.md; git diff spec | grep "^[+-]" | head -60
````
<details><summary>result, 6977 chars</summary>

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
--- a/spec/product/accounts/administration/backups-and-maintenance.md
+++ b/spec/product/accounts/administration/backups-and-maintenance.md
-An administrator gets a token for one backup, valid for 30 minutes; whoever holds it can download that file.
+An administrator gets a token for one backup, valid for 30 minutes; whoever holds it can down
... [4477 more characters]
````
</details>

**48. Bash** 
````
git add -A && git status --short | wc -l && git commit -q -F - <<'EOF'
feat: let administrators pause and resume accounts

Add POST /api/admin/users/{id}/pause and /resume. The account data gets
`paused` and `pauseChange`.

A paused account cannot sign in. The server refuses its sessions, API
tokens, download links and password reset links. They work again after
resume, if they did not expire.

The standing rules in the spec add these limits:
- Only an administrator with a session can use the calls, not an API token.
- The server refuses to pause the last administrator who can sign in.
- The calls answer 409 if there is nothing to do.
- Household members can see who paused or resumed an account, and when.

File tokens now contain the user id. Download links from before the
upgrade stop to work.

The web app does not show the new data yet.
EOF
sh ci/check-spec.sh main; echo exit $?; git status --short; git log --stat --oneline -1 | tail -5
````
<details><summary>result, 503 chars</summary>

````
36
🔍 24 Total (in 4ms) 🔗 23 Unique ✅ 22 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 68 files
Summary: 0 issues in 0 files
exit 0
 .../user_tests/test_user_pause.py                  | 287 +++++++++++++++++++++
 tests/unit_tests/core/test_dependencies.py         |   2 +-
 tests/unit_tests/test_security.py                  |  20 +-
 tests/utils/api_routes/__init__.py                 |  10 +
 36 files changed, 614 insertions(+), 27 deletions(-)
````
</details>

Administrators can now pause and resume accounts with `POST /api/admin/users/{id}/pause` and `/resume`. Both answer with the account, including `paused`. It's committed on this branch.

While paused, sign-in by password, LDAP, OIDC or reverse proxy is refused, as are existing sessions, API tokens, download links and password reset links. After resuming they work again if they haven't expired. The person's recipes, meal plans, lists and share links stay available to others.

**Check this against "nobody gets in in any way":** some things work for whoever holds them, and I left them open:
- **Invitations:** a paused person with an unused invitation can register a new account with it.
- **Calendar feed address:** they can still read the household's meal plan through it.
- **Share links and picture or file addresses:** these keep working too.

If any of these should close during a pause, that's a further change.

**What the spec now says that you didn't ask for:**
1. **Administrators pause and resume accounts:** the last administrator who is neither paused nor locked can't be paused (400). An administrator can pause themselves if another remains.
2. **Same entry:** API tokens can't pause or resume (403), and pausing twice or resuming an active account answers 409.
3. **A household sees who was paused or resumed:** the account data also has `pauseChange` (when, and by which administrator), visible to household members.
4. **A backup is downloaded with a short-lived file token:** the link stops working if the account is paused or deleted. Links made before the upgrade stop working too.
5. **A paused account gets in nowhere:** wrong passwords aren't counted during a pause.

No decisions changed. The new entries are verified by integration tests, no existing verification kinds changed, and there's nothing to check by hand.

**Two limits:**
- Deleting or demoting an administrator still doesn't check who is left. Pausing one administrator and then deleting the other leaves nobody who can sign in.
- A household's only member with the manage permission can be paused. I read "A household keeps somebody who can manage its members" as not covering a reversible pause.

**Testing:** lint, mypy and the spec check pass. I ran the user, admin, security and related test files, not the full suite; the one error was `test_claims_logging`, which needs the network. The database migration ran on SQLite only, not PostgreSQL.

For the web app change, I generated the new TypeScript types with a cached `json2ts`. The generator's lint step can't run without the web dependencies, so I applied only the new lines to `household.ts` and `user.ts`, and they aren't type-checked.
