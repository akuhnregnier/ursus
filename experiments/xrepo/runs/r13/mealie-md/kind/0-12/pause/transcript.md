# 0-12 / pause


**1. Bash** 
````
cat spec/README.md && ls spec spec/* && git status && git log --oneline | head -5 && cat ci/check-spec.sh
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
find spec/product spec/technical -type f | xargs wc -c; cat spec/product/general.md spec/product/accounts/*.md spec/technical/{sign-in,code,database,stored-data,translations,web-app,queries}.md; grep -h '^##' spec/technical/{ai-imports,outgoing-requests}.md spec/product/cooking/*
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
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
  7308 spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
  2188 spec/product/cooking/public-access/general.md
  5985 spec/product/cooking/public-access/group-settings.md
 10750 spec/product/cooking/public-access/shared-recipes-and-media.md
 11064 spec/product/cooking/public-access/visitors-in-the-web-app.md
 10558 spec/product/cooking/public-access/exploring-public
... [7540 more characters]
````
</details>

**3. Bash** 
````
cat spec/product/general.md
````
<details><summary>result, 18323 chars</summary>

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
... [15823 more characters]
````
</details>

**4. Bash** 
````
cat spec/product/accounts/general.md spec/product/accounts/users/{general,sign-in-and-sessions}.md
````
<details><summary>result, 18867 chars</summary>

````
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
A locked account is the exception: it answers 423, and registration
... [16367 more characters]
````
</details>

**5. Bash** 
````
cat spec/product/accounts/users/{external-sign-in,passwords-and-api-tokens}.md spec/technical/{sign-in,code,database,web-app}.md
````
<details><summary>result, 13829 chars</summary>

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
... [11329 more characters]
````
</details>

**6. Bash** 
````
cat spec/product/accounts/administration/{general,managing-users-and-households}.md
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

**7. Bash** 
````
ls -R mealie/routes mealie/core/security mealie/services/user_services; cat mealie/core/dependencies/dependencies.py mealie/core/security/security.py; grep -rnE "create_access_token|get_current_user|get_public_group|decode\(|api_tokens|\.tokens\b|secret|locked_at|is_locked" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 29966 chars</summary>

````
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

mealie/core/security/providers/__pycache__:
__init__.cpython-314.pyc
auth_provider.cpython-314.pyc
credentials_provider.cpython-314.pyc
ldap_provider.cpython-314.pyc
openid_provider.cpython-314.pyc
reverse_proxy_provider.cpython-314.pyc

mealie/routes:
__init__.py
__pycache__
_base
admin
app
auth
comments
explore
groups
handlers.py
households
media
organizers
parser
recipe
shared
spa
unit_and_foods
users
utility_routes.py
validators

mealie/routes/__pycache__:
__init__.cpython-314.pyc
handlers.cpython-314.pyc
utility_routes.cpython-314.pyc

mealie/routes/_base:
__init__.py
__pycache__
base_controllers.py
controller.py
mixins.py
pdf.py
permissions.py
routers.py

mealie/routes/_base/__pycache__:
__init__.cpython-314.pyc
base_controllers.cpython-314.pyc
controller.cpython-314.pyc
mixins.cpython-314.pyc
pdf.cpython-314.pyc
permissions.cpython-314.pyc
routers.cpython-314.pyc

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

mealie/routes/admin/__pycache__:
__init__.cpython-314.pyc
admin_about.cpython-314.pyc
admin_backups.cpython-314.pyc
admin_debug.cpython-314.pyc
admin_email.cpython-314.pyc
admin_maintenance.cpython-314.pyc
admin_management_ai_providers.cpython-314.pyc
admin_management_groups.cpython-314.pyc
admin_management_households.cpython-314.pyc
admin_management_users.cpython-314.pyc

mealie/routes/app:
__init__.py
__pycache__
app_about.py

mealie/routes/app/__pycache__:
__init__.cpython-314.pyc
app_about.cpython-314.pyc

mealie/routes/auth:
__init__.py
__pycache__
auth.py
auth_cache.py

mealie/routes/auth/__pycache__:
__init__.cpython-314.pyc
auth.cpython-314.pyc
auth_cache.cpython-314.pyc

mealie/routes/comments:
__init__.py
__pycache__

mealie/routes/comments/__pycache__:
__init__.cpython-314.pyc

mealie/routes/explore:
__init__.py
__pycache__
controller_public_cookbooks.py
controller_public_foods.py
controller_public_households.py
controller_public_labels.py
controller_public_organiz
... [27466 more characters]
````
</details>

**8. Bash** 
````
cat mealie/core/security/providers/{auth,credentials,openid,reverse_proxy}_provider.py; grep -n "def authenticate" -A0 -n mealie/core/security/providers/ldap_provider.py; sed -n 90,300p mealie/core/security/providers/ldap_provider.py
````
<details><summary>result, 25029 chars</summary>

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
... [22529 more characters]
````
</details>

**9. Bash** 
````
cat mealie/routes/auth/auth.py; cat mealie/routes/admin/admin_management_users.py mealie/repos/repository_users.py
````
<details><summary>result, 29635 chars</summary>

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
... [27135 more characters]
````
</details>

**10. Bash** 
````
cat mealie/db/models/users/users.py mealie/routes/users/forgot_password.py mealie/services/user_services/password_reset_service.py mealie/routes/users/_helpers.py; sed -n 60,300p mealie/schema/user/user.py
````
<details><summary>result, 23408 chars</summary>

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
... [20908 more characters]
````
</details>

**11. Bash** 
````
grep -rnE "is_logged_in|validate_file_token|create_file_token|websocket|get_current_user\(|validate_long_live_token\(|get_access_token\(|repos\.users\.(get|multi|page|by)" mealie --include=*.py; cat mealie/services/backups_v2/alchemy_exporter.py | sed -n 40,200p; ls mealie/alembic/versions | tail -3; uv run --frozen alembic -c mealie/alembic.ini heads 2>&1 | tail -3; ls tests/integration_tests/user_tests tests/integration_tests/admin_tests; grep -rln "get_admin_user\|/api/admin/users/unlock\|admin_users_unlock" tests | head
````
<details><summary>result, 11725 chars</summary>

````
mealie/main.py:63:        "ws": "websockets-sansio",
mealie/services/user_services/registration_service.py:83:        if self.repos.users.get_by_username(registration.username):
mealie/services/user_services/registration_service.py:85:        elif self.repos.users.get_one(registration.email, "email"):
mealie/services/user_services/user_service.py:14:        return self.repos.users.get_locked_users()
mealie/services/recipe/recipe_service.py:251:        query = self.repos.users.get_one(user_id)
mealie/services/recipe/recipe_service.py:691:            new_owner = self.repos.users.get_one(new_user_id)
mealie/services/scheduler/tasks/create_timeline_events.py:43:        user = repos.users.get_one(mealplan.user_id)
mealie/scripts/make_admin.py:16:        user = repos.users.get_one(confirmed, "email")
mealie/scripts/change_password.py:19:        user = repos.users.get_one(confirmed, "email")
mealie/app.py:188:        ws="websockets-sansio",
mealie/core/dependencies/dependencies.py:35:def is_logged_in(token: str = Depends(oauth2_scheme_soft_fail), session=Depends(generate_session)) -> bool:
mealie/core/dependencies/dependencies.py:55:                if validate_long_live_token(session, token, payload.get("id")):
mealie/core/dependencies/dependencies.py:92:def try_get_current_user(
mealie/core/dependencies/dependencies.py:97:        return get_current_user(token, session)
mealie/core/dependencies/dependencies.py:102:def get_current_user(
mealie/core/dependencies/dependencies.py:112:            return validate_long_live_token(session, token, payload.get("id"))
mealie/core/dependencies/dependencies.py:123:    user = repos.users.get_one(token_data.user_id, "id", any_case=False)
mealie/core/dependencies/dependencies.py:159:def validate_long_live_token(session: Session, client_token: str, user_id: str) -> PrivateUser:
mealie/core/dependencies/dependencies.py:166:        # Match get_current_user(): end the read transaction opened during auth
mealie/core/dependencies/dependencies.py:178:def validate_file_token(token: str | None = None) -> Path:
mealie/core/dependencies/dependencies.py:193:        # secret and decode fine here. Only tokens from create_file_token carry a path, so a missing
mealie/core/security/providers/openid_provider.py:139:            return self.get_access_token(user, settings.OIDC_REMEMBER_ME)  # type: ignore
mealie/core/security/providers/openid_provider.py:149:        return self.get_access_token(user, settings.OIDC_REMEMBER_ME)
mealie/core/security/
... [9225 more characters]
````
</details>

**12. Bash** 
````
cat mealie/db/models/_model_utils/auto_init.py | sed -n 150,260p; cat mealie/db/models/_model_utils/datetime.py; sed -n 20,60p mealie/core/security/providers/ldap_provider.py; sed -n 35,90p mealie/routes/households/controller_household_self_service.py; cat mealie/routes/_base/base_controllers.py | sed -n 130,200p; cat mealie/alembic/versions/2026-11-25*; grep -rln "get_admin_user\|AdminUserManagement\|admin/users" tests mealie/routes | head; ls tests/unit_tests tests/fixtures; grep -n "migrate" -A8 mise.toml | head -40; grep -n '"exceptions"' -A12 mealie/lang/messages/en-US.json; grep -rn "paused" mealie --include=*.py | head
````
<details><summary>result, 17378 chars</summary>

````
    return new_elems + updated_elems


def auto_init():  # sourcery no-metrics
    """Wraps the `__init__` method of a class to automatically set the common
    attributes.

    Args:
        exclude (Union[set, list], optional): [description]. Defaults to None.
    """

    def decorator(init):
        @wraps(init)
        def wrapper(self: SqlAlchemyBase, *args, **kwargs):  # sourcery no-metrics
            """
            Custom initializer that allows nested children initialization.
            Only keys that are present as instance's class attributes are allowed.
            These could be, for example, any mapped columns or relationships.

            Code inspired from GitHub.
            Ref: https://github.com/tiangolo/fastapi/issues/2194
            """
            cls = self.__class__
            config = _get_config(cls, protect_primary_key=not inspect(self).transient)
            exclude = config.exclude

            alchemy_mapper: Mapper = self.__mapper__
            model_columns: ColumnCollection = alchemy_mapper.columns
            relationships = alchemy_mapper.relationships

            session: Session = kwargs.get("session", None)
            group_id = kwargs.get("group_id")

            if session is None:
                raise ValueError("Session is required to initialize the model with `auto_init`")

            for key, val in kwargs.items():
                if key in exclude:
                    continue

                if not hasattr(cls, key):
                    continue
                    # raise TypeError(f"Invalid keyword argument: {key}")

                if key in model_columns:
                    setattr(self, key, val)
                    continue

                if key in relationships:
                    prop: RelationshipProperty = relationships[key]

                    # Identifies the type of relationship (ONETOMANY, MANYTOONE, many-to-one, many-to-many)
                    relation_dir = prop.direction

                    # Identifies the parent class of the related object.
                    relation_cls: type[SqlAlchemyBase] = prop.mapper.entity

                    # Identifies if the relationship was declared with use_list=True
                    use_list: bool = prop.uselist

                    get_attr = get_lookup_attr(relation_cls)

                    if relation_dir == ONETOMANY and use_list:
                        instances = handle_one_to_many_list(session, get_attr, relation_cls, val, grou
... [14878 more characters]
````
</details>

**13. Bash** 
````
grep -rhiE -B3 -A6 "manage (the|their|its) household|canManageHousehold|HOUSEHOLD_MANAGE|permission to manage" spec/product/cooking/households/*.md spec/product/general.md | head -60; cat mealie/routes/_base/permissions.py; grep -n "class HouseholdInDB\|class HouseholdOut\|class HouseholdSummary\|users:" -A4 mealie/schema/household/household.py; grep -rn "admin_users_unlock\|/api/admin/users" tests/unit_tests/core tests/integration_tests/*perm* tests/integration_tests/*route* 2>/dev/null | head; grep -rln "Perm\.\|get_admin_user" tests; grep -n "def _get_config" -A25 mealie/db/models/_model_utils/auto_init.py
````
<details><summary>result, 6087 chars</summary>

````
### Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

Verified by: end-to-end test

### The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.

Verified by: end-to-end test

### Household data is forgotten on sign-out

The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.
--
### An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

Verified by: integration test

### A household keeps somebody who can manage its members

Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
--

#### A household manager changes the preferences

A member with the permission to manage the household replaces its preferences with PUT /api/households/preferences.

Verified by: integration test

#### A new household starts from the privacy of its group or registration

A household created without preferences is private, and its recipes are not public, when its group is private.
--

#### Permissions don't move to another household

Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them.
A moved member could suddenly manage people they had just met.

Verified by: integration test

#### A dead invitation says so before the form

from collections.abc import Callable
from enum import StrEnum
from typing import Any

from fastapi import Depends, HTTPException, status

from mealie.core.dependencies import get_current_user
from mealie.lang.providers import Translator, get_locale_provider
from mealie.schema.response import ErrorResponse
from mealie.schema.user.user import PrivateUser


class Perm(StrEnum):
    """
    A permission a route can require. The prefix names the scope the user flag
... [3587 more characters]
````
</details>

**14. Bash** 
````
cat tests/integration_tests/test_route_permissions.py; sed -n 1,80p tests/fixtures/fixture_users.py; cat tests/fixtures/fixture_admin.py; head -60 tests/integration_tests/user_tests/test_reverse_proxy_login.py; ls dev/code-generation; which node json2ts npx
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
import re
from uuid import uuid4

import pytest
from fastapi import HTTPException
from fastapi.routing import APIRoute, iter_route_contexts
from fastapi.testclient import TestClient

from mealie.app import app
from mealie.lang.providers import get_locale_provider
from mealie.routes._base.permissions import Perm, RequirePermission
from mealie.schema.user.user import PrivateUser
from tests.utils.fixture_schemas import TestUser

# Every route that declares a permission, grouped by permission. A change here changes who can call a
# route, so it should be deliberate and visible in review.
EXPECTED_ROUTE_PERMISSIONS: dict[Perm, set[str]] = {
    Perm.GROUP_ORGANIZE: {
        "POST    /api/foods",
        "PUT     /api/foods/merge",
        "PUT     /api/foods/{item_id}",
        "DELETE  /api/foods/{item_id}",
        "POST    /api/groups/labels",
        "POST    /api/groups/labels/merge",
        "PUT     /api/groups/labels/{item_id}",
        "DELETE  /api/groups/labels/{item_id}",
        "POST    /api/groups/seeders/foods",
        "POST    /api/groups/seeders/units",
        "POST    /api/households/recipe-actions",
        "PUT     /api/households/recipe-actions/{item_id}",
        "DELETE  /api/households/recipe-actions/{item_id}",
        "POST    /api/organizers/categories",
        "POST    /api/organizers/categories/merge",
        "PUT     /api/organizers/categories/{item_id}",
        "DELETE  /api/organizers/categories/{item_id}",
        "POST    /api/organizers/tags",
        "POST    /api/organizers/tags/merge",
        "PUT     /api/organizers/tags/{item_id}",
        "DELETE  /api/organizers/tags/{item_id}",
        "POST    /api/organizers/tools",
        "POST    /api/organizers/tools/merge",
        "PUT     /api/organizers/tools/{item_id}",
        "DELETE  /api/organizers/tools/{item_id}",
        "POST    /api/units",
        "PUT     /api/units/merge",
        "PUT     /api/units/{item_id}",
        "DELETE  /api/units/{item_id}",
    },
    Perm.GROUP_MANAGE: {
        "POST    /api/groups/ai-providers/providers",
        "POST    /api/groups/ai-providers/providers/test",
        "GET     /api/groups/ai-providers/providers/{provider_id}",
        "PUT     /api/groups/ai-providers/providers/{provider_id}",
        "DELETE  /api/groups/ai-providers/providers/{provider_id}",
        "POST    /api/groups/ai-providers/providers/{provider_id}/test",
        "GET     /api/groups/ai-providers/prompts",
        "PUT     /api/group
... [7539 more characters]
````
</details>

**15. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(p, old, new, count=1):
    f = pathlib.Path(p); s = f.read_text()
    assert s.count(old) == count, (p, old, s.count(old))
    f.write_text(s.replace(old, new))

m = "mealie/db/models/users/users.py"
sub(m, '''    # Announcements
    show_announcements''', '''    paused: Mapped[bool] = mapped_column(Boolean, default=False, server_default=sql.false(), nullable=False)
    """Set by an administrator. Nobody gets into a paused account."""
    paused_changed_at: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)

    # Announcements
    show_announcements''')
sub(m, '''            "household",
        }''', '''            "household",
            # only changed by pausing and resuming, never by an edit of the account
            "paused",
            "paused_changed_at",
        }''')
sub(m, "ForeignKey, Integer, String, orm, select\n", "ForeignKey, Integer, String, orm, select, sql\n")

s = "mealie/schema/user/user.py"
sub(s, '''    cache_key: str
    model_config = ConfigDict(from_attributes=True)
''', '''    cache_key: str
    paused: bool = False
    paused_changed_at: datetime | None = None
    """When the account was last paused or resumed"""
    model_config = ConfigDict(from_attributes=True)
''')

sub("mealie/services/backups_v2/alchemy_exporter.py", '''        "tokens_valid_after",
''', '''        "tokens_valid_after",
        "paused_changed_at",
''')

d = "mealie/core/dependencies/dependencies.py"
sub(d, '''    session.commit()
    if user is None:
        raise credentials_exception
''', '''    session.commit()
    if user is None or user.paused:
        raise credentials_exception
''')
sub(d, '''        session.commit()
        return user
    except IndexError''', '''        session.commit()
    except IndexError''')
sub(d, '''        raise HTTPException(status.HTTP_401_UNAUTHORIZED) from e


def validate_file_token''', '''        raise HTTPException(status.HTTP_401_UNAUTHORIZED) from e

    # every request checks, so the API tokens of a paused account work again once it is resumed
    if user.paused:
        raise credentials_exception

    return user


async def require_session(
    token: str = Depends(get_auth_token),
    current_user: PrivateUser = Depends(get_current_user),
    translator: Translator = Depends(get_locale_provider),
) -> None:
    """Refuses API tokens, for calls that change how somebody gets into an account."""
    # get_current_user has already verified the token
    if jwt.decode(token, settings.SECRET, algorithms=[ALGORITHM]).get("long_token") is not None:
        raise HTTPException(
            status.HTTP_403_FORBIDDEN,
            detail=ErrorResponse.respond(translator.t("exceptions.session-required")),
        )


def validate_file_token''')
sub(d, '''def validate_file_token(token: str | None = None) -> Path:''', '''def validate_file_token(token: str | None = None, session: Session = Depends(generate_session)) -> Path:''')
sub(d, '''     
... [9691 more characters]
````
<details><summary>result, 6059 chars</summary>

````
mealie/db/migration_types.py
7:14-    def respond(cls, message: str, exception: str | None = None) -> dict:
mealie/services/backups_v2/alchemy_exporter.py:18:from mealie.db.fixes.fix_migration_data import fix_migration_data
mealie/services/backups_v2/alchemy_exporter.py:189:                fix_migration_data(session)
mealie/alembic/versions/2026-12-31-00.00.00_5f0c2b9d7a41_add_user_paused.py:4:Revises: a136609cde0f
mealie/alembic/versions/2026-12-31-00.00.00_5f0c2b9d7a41_add_user_paused.py:16:down_revision: str | None = "a136609cde0f"
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:3:Revision ID: a136609cde0f
mealie/alembic/versions/2026-11-25-00.00.00_a136609cde0f_add_meal_plan_position.py:14:revision = "a136609cde0f"
mealie/db/init_db.py:15:from mealie.db.fixes.fix_migration_data import fix_migration_data
mealie/db/init_db.py:53:# Adapted from https://alembic.sqlalchemy.org/en/latest/cookbook.html#test-current-database-revision-is-at-head-s
mealie/db/init_db.py:130:                safe_try(lambda: fix_migration_data(session))
mealie/db/fixes/fix_migration_data.py:202:def fix_migration_data(session: Session):
import argparse
from pathlib import Path

import gen_py_pytest_data_paths
import gen_py_pytest_routes
import gen_py_schema_exports
import gen_ts_locales
import gen_ts_types
import gen_ts_unit_systems
from utils import log

CWD = Path(__file__).parent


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

    # Determine 
... [3559 more characters]
````
</details>

**16. Bash** 
````
git diff --stat mealie/schema; git diff mealie/schema/user/__init__.py | head -40; sed -n 150,265p dev/code-generation/gen_ts_types.py; grep -n "cacheKey" frontend/app/lib/api/types/user.ts | head
````
<details><summary>result, 5636 chars</summary>

````
 mealie/schema/_mealie/__init__.py   |  8 +--
 mealie/schema/admin/__init__.py     | 16 +++---
 mealie/schema/group/__init__.py     |  6 +--
 mealie/schema/household/__init__.py | 50 +++++++++----------
 mealie/schema/meal_plan/__init__.py | 12 ++---
 mealie/schema/openai/__init__.py    |  6 +--
 mealie/schema/recipe/__init__.py    | 98 ++++++++++++++++++-------------------
 mealie/schema/response/__init__.py  |  2 +-
 mealie/schema/user/__init__.py      | 12 ++---
 mealie/schema/user/user.py          |  3 ++
 10 files changed, 108 insertions(+), 105 deletions(-)
diff --git a/mealie/schema/user/__init__.py b/mealie/schema/user/__init__.py
index c5a4f8f..c946419 100644
--- a/mealie/schema/user/__init__.py
+++ b/mealie/schema/user/__init__.py
@@ -53,6 +53,12 @@ __all__ = [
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
@@ -77,10 +83,4 @@ __all__ = [
     "UserRatingUpdate",
     "UserRatings",
     "UserSummary",
-    "ForgotPassword",
-    "PasswordResetToken",
-    "PasswordResetTokenSave",
-    "PrivatePasswordResetToken",
-    "ResetPassword",
-    "ValidateResetToken",
 ]
                    continue

                if type_name := extract_type_name(line):
                    if not contains_number(type_name):
                        continue

                    replacement_map[type_name] = remove_numbers(type_name)
                    if ";" not in line:
                        wait_for_semicolon = True
                    lines_to_skip.add(i)

                elif type_name := extract_interface_name(line):
                    if not contains_number(type_name):
                        continue

                    replacement_map[type_name] = remove_numbers(type_name)
                    if "}" not in line:
                        wait_for_close_bracket = True
                    lines_to_skip.add(i)

                elif skip_comments and is_comment_line(line):
                    lines_to_skip.add(i)

                # we've passed the opening comments and empty line at the header
                elif not skip_comments and not line.strip():
                    skip_comments = True

        # Second pass: rewrite or remove lines as needed.
        # We have to do two passes here because definitions don't always 
... [3136 more characters]
````
</details>

**17. Bash** 
````
git checkout mealie/schema/{_mealie,admin,group,household,meal_plan,openai,recipe,response,user}/__init__.py && uv run --frozen python dev/code-generation/main.py routes >/dev/null 2>&1; uv run --frozen ruff format tests/utils mealie; uv run --frozen ruff check mealie; git status --short; git diff tests; grep -n "session" mealie/routes/utility_routes.py; grep -rn "create_file_token\|validate_file_token" tests
````
<details><summary>result, 2617 chars</summary>

````
Updated 9 paths from the index
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.30ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
510 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
 M mealie/core/dependencies/dependencies.py
 M mealie/core/security/providers/auth_provider.py
 M mealie/core/security/providers/credentials_provider.py
 M mealie/core/security/security.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_backups.py
 M mealie/routes/admin/admin_management_users.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/schema/user/user.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/user_services/password_reset_service.py
?? mealie/alembic/versions/2026-12-31-00.00.00_5f0c2b9d7a41_add_user_paused.py
tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py:8:from mealie.core.dependencies.dependencies import validate_file_token
tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py:137:    assert validate_file_token(response_data["fileToken"]) == Path(export_path)
grep: tests/integration_tests/user_recipe_tests/__pycache__/test_recipe_bulk_action.cpython-314-pytest-9.2.0.pyc: binary file matches
tests/unit_tests/test_security.py:12:from mealie.core.dependencies import validate_file_token
tests/unit_tests/test_security.py:157:    file_token = security.create_file_token(Path(__file__))
tests/unit_tests/test_security.py:165:def test_create_file_token():
tests/unit_tests/test_security.py:167:    file_token = security.create_file_token(file_path)
tests/unit_tests/test_security.py:169:    assert file_path == validate_file_token(file_token)
tests/unit_tests/test_security.py:172:def test_validate_file_token_rejects_a_token_without_a_file_claim():
tests/unit_tests/test_security.py:181:        validate_file_to
... [117 more characters]
````
</details>

**18. Bash** 
````
python3 - <<'EOF'
import pathlib
f = pathlib.Path("mealie/core/dependencies/dependencies.py"); s = f.read_text()
s = s.replace("def validate_file_token(token: str | None = None, session: Session = Depends(generate_session)) -> Path:", "def validate_file_token(token: str | None = None) -> Path:")
s = s.replace('''    user = get_repositories(session, group_id=None, household_id=None).users.get_one(user_id)
    session.commit()
    if user is None or user.paused:
        raise credentials_exception
''', '''    with session_context() as session:
        user = get_repositories(session, group_id=None, household_id=None).users.get_one(user_id)
    if user is None or user.paused:
        raise credentials_exception
''')
s = s.replace("import generate_session\n", "import generate_session, session_context\n")
f.write_text(s)
EOF
sed -n 150,190p tests/unit_tests/test_security.py; sed -n 100,140p tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py; sed -n 1,50p dev/code-generation/gen_py_pytest_routes.py; git log -1 --format= -- dev/code-generation/openapi.json; git check-ignore -v dev/code-generation/openapi.json; grep -c . dev/code-generation/openapi.json; grep -rn "openapi.json" dev/code-generation/*.py Taskfile* mise.toml
````
<details><summary>result (error), 4374 chars</summary>

````
Exit code 2
    payload = decode_token(token)
    assert payload["exp"] - payload["iat"] == 5 * 60


def test_every_token_is_stamped_with_issuer_and_issued_at():
    """One factory signs session, API and file tokens, so all three carry the same base claims."""
    session_token, _ = security.create_access_token({"sub": "abc"})
    file_token = security.create_file_token(Path(__file__))

    for token in (session_token, file_token):
        payload = decode_token(token)
        assert payload["iss"] == security.ISS
        assert payload["iat"]


def test_create_file_token():
    file_path = Path(__file__).parent
    file_token = security.create_file_token(file_path)

    assert file_path == validate_file_token(file_token)


def test_validate_file_token_rejects_a_token_without_a_file_claim():
    """Session and API tokens share the signing secret, so they decode here — the claim is the check.

    Previously these raised TypeError on `Path(None)`, surfacing as a 500 instead of the documented
    401.
    """
    session_token, _ = security.create_access_token({"sub": "abc"})

    with pytest.raises(HTTPException) as exc_info:
        validate_file_token(session_token)

    assert exc_info.value.status_code == 401


@pytest.mark.asyncio
async def test_download_file_security_restrictions():
    dirs = get_app_dirs()

    # Test 1: File in DATA_DIR but outside allowed dirs should be blocked

    response = api_client.post(api_routes.recipes_bulk_actions_delete, json=payload, headers=unique_user.token)
    assert response.status_code == 200

    # Validate Recipes are Tagged
    for slug in ten_slugs:
        recipe = database.recipes.get_one(slug)
        assert recipe is None


def test_bulk_export_recipes(api_client: TestClient, unique_user: TestUser, ten_slugs: list[str]):
    payload = {
        "recipes": ten_slugs,
        "export_type": ExportTypes.JSON.value,
    }

    response = api_client.post(api_routes.recipes_bulk_actions_export, json=payload, headers=unique_user.token)
    assert response.status_code == 202

    # Get All Exports Available
    response = api_client.get(api_routes.recipes_bulk_actions_export, headers=unique_user.token)
    assert response.status_code == 200

    response_data = response.json()
    assert len(response_data) == 1

    export_id = response_data[0]["id"]
    export_path = response_data[0]["path"]

    # Get Export Token
    response = api_client.get(
        f"{api_routes.recipes_bulk_actions_export_export_id_downloa
... [1874 more characters]
````
</details>

Core enforcement is written and lint passes. Now I'm adjusting the download-token tests, generating the test route helpers, and then writing the pause tests.


**19. Bash** 
````
uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -15; git status --short tests; grep -n "admin_users" -A1 tests/utils/api_routes/__init__.py
python3 - <<'EOF'
import pathlib
f = pathlib.Path("tests/unit_tests/test_security.py"); s = f.read_text()
s = s.replace('''    file_token = security.create_file_token(Path(__file__))

    for''', '''    file_token = security.create_file_token(Path(__file__), uuid4())

    for''')
s = s.replace('''def test_create_file_token():
    file_path = Path(__file__).parent
    file_token = security.create_file_token(file_path)
''', '''def test_create_file_token(unique_user: TestUser):
    file_path = Path(__file__).parent
    file_token = security.create_file_token(file_path, unique_user.user_id)
''')
f.write_text(s)
EOF
sed -n 1,30p tests/unit_tests/test_security.py
````
<details><summary>result, 2448 chars</summary>

````
  File "/work/mealie/mealie/core/settings/settings.py", line 609, in app_settings_constructor
    app_settings = AppSettings(
        _env_file=env_file,  # type: ignore
    ...<4 lines>...
        **secret_settings,
    )
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic_settings/main.py", line 292, in __init__
    super().__init__(**__pydantic_self__.__class__._settings_build_values(sources, init_kwargs))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/work/mealie/.venv/lib/python3.14/site-packages/pydantic/main.py", line 280, in __init__
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
30:admin_users = "/api/admin/users"
31-"""`/api/admin/users`"""
32:admin_users_password_reset_token = "/api/admin/users/password-reset-token"
33-"""`/api/admin/users/password-reset-token`"""
34:admin_users_unlock = "/api/admin/users/unlock"
35-"""`/api/admin/users/unlock`"""
--
277:def admin_users_item_id(item_id):
278-    """`/api/admin/users/{item_id}`"""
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
    def __init__(self, user, password, admin, query_bind, query_password, mail, name, users_can_search=True) -> None:
        self.app_settings = get_app_settings()
        self.users_can_search = users_can_search
````
</details>

**20. Bash** 
````
sed -i 's/^import pytest$/import pytest/' tests/unit_tests/test_security.py && python3 - <<'EOF'
import pathlib
f = pathlib.Path("tests/unit_tests/test_security.py"); s = f.read_text()
s = s.replace("from datetime import timedelta\nfrom pathlib import Path\n", "from datetime import timedelta\nfrom pathlib import Path\nfrom uuid import uuid4\n")
s = s.replace("from tests.utils import random_string\n", "from tests.utils import random_string\nfrom tests.utils.fixture_schemas import TestUser\n")
f.write_text(s)
EOF
PRODUCTION=false TESTING=true uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -5; git status --short tests; git diff tests/utils | head -40
````
<details><summary>result, 1178 chars</summary>

````
                    /work/mealie/.env.                                          
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
[INFO|main|L54] 2027-01-01T19:29:57: Generating pytest routes...
[WARNING|settings|L110] 2027-01-01T19:29:57: Secrets directory '/run/secrets' does not exist
 M tests/unit_tests/test_security.py
 M tests/utils/api_routes/__init__.py
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..7bc20cd 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -279,6 +279,16 @@ def admin_users_item_id(item_id):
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
````
</details>

**21. Bash** 
````
cat > tests/integration_tests/admin_tests/test_admin_pause.py <<'EOF'
from contextlib import contextmanager
from datetime import UTC, datetime

import pytest
from fastapi.testclient import TestClient
from pytest import MonkeyPatch
from sqlalchemy import select
from sqlalchemy.orm import Session

from mealie.core.config import get_app_settings
from mealie.core.security.providers.openid_provider import OpenIDProvider
from mealie.db.db_setup import session_context
from mealie.db.models.users.users import User
from mealie.repos import repository_users
from mealie.routes.auth import auth as auth_routes
from mealie.services.user_services.password_reset_service import PasswordResetService
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_email, random_string
from tests.utils.fixture_schemas import TestUser

PASSWORD = "a-long-password"


class Account:
    def __init__(self, api_client: TestClient, admin_token: dict, neighbour: TestUser, admin: bool = False) -> None:
        household = api_client.get(api_routes.users_self, headers=neighbour.token).json()
        self.username = random_string(12)
        self.email = random_email()
        response = api_client.post(
            api_routes.admin_users,
            json={
                "username": self.username,
                "fullName": random_string(),
                "email": self.email,
                "password": PASSWORD,
                "group": household["group"],
                "household": household["household"],
                "admin": admin,
            },
            headers=admin_token,
        )
        assert response.status_code == 201
        self.id = response.json()["id"]
        self.token = self.login(api_client)

    def login(self, api_client: TestClient) -> dict:
        return utils.login({"username": self.username, "password": PASSWORD}, api_client)

    def sign_in(self, api_client: TestClient, password: str = PASSWORD):
        response = api_client.post(api_routes.auth_token, data={"username": self.username, "password": password})
        api_client.cookies.clear()
        return response

    def api_token(self, api_client: TestClient) -> dict:
        response = api_client.post(api_routes.users_api_tokens, json={"name": random_string()}, headers=self.token)
        assert response.status_code == 201
        return {"Authorization": f"Bearer {response.json()['token']}"}


@pytest.fixture
def account(api_client: TestClient, admin_token: dict, unique_user: TestUser) -> Account:
    return Account(api_client, admin_token, unique_user)


def pause(api_client: TestClient, user_id, token: dict):
    return api_client.post(api_routes.admin_users_item_id_pause(user_id), headers=token)


def resume(api_client: TestClient, user_id, token: dict):
    return api_client.post(api_routes.admin_users_item_id_resume(user_id), headers=token)


def status_of(api_client: TestClient, token: dict) -> int:
    return api_client.get(api_route
... [11602 more characters]
````
<details><summary>result, 7043 chars</summary>

````
110:def setup_env(monkeypatch: MonkeyPatch, **kwargs):
111-    user = random_string(10)
112-    mail = random_string(10)
113-    name = random_string(10)
114-    password = random_string(10)
115-    query_bind = random_string(10)
116-    query_password = random_string(10)
117-    base_dn = "(dc=example,dc=com)"
118-    monkeypatch.setenv("LDAP_AUTH_ENABLED", "true")
119-    monkeypatch.setenv("LDAP_SERVER_URL", "")  # Not needed due to mocking
120-    monkeypatch.setenv("LDAP_BASE_DN", base_dn)
121-    monkeypatch.setenv("LDAP_QUERY_BIND", query_bind)
122-    monkeypatch.setenv("LDAP_QUERY_PASSWORD", query_password)
123-    monkeypatch.setenv(
124-        "LDAP_USER_FILTER",
125-        "(&(objectClass=user)(|({id_attribute}={input})({mail_attribute}={input})))",
126-    )
127-
128-    return user, mail, name, password, query_bind, query_password
129-
130-
131-def decode_token(token: str) -> dict:
132-    return jwt.decode(token, get_app_settings().SECRET, algorithms=[security.ALGORITHM])
--
233:def test_ldap_user_creation(monkeypatch: MonkeyPatch):
234-    user, mail, name, password, query_bind, query_password = setup_env(monkeypatch)
235-
236-    def ldap_initialize_mock(url):
237-        assert url == ""
238-        return LdapConnMock(user, password, False, query_bind, query_password, mail, name)
239-
240-    monkeypatch.setattr(ldap, "initialize", ldap_initialize_mock)
241-
242-    get_app_settings.cache_clear()
243-
244-    with session_context() as session:
245-        provider = get_provider(session, user, password)
246-        result = provider.get_user()
247-
248-    app_settings = get_app_settings()
249-
250-    assert result
251-    assert result.username == user
252-    assert result.email == mail
253-    assert result.full_name == name
254-    assert result.admin is False
255-    assert result.group == app_settings.DEFAULT_GROUP
--
262:def test_ldap_user_creation_invalid_group_or_household(
263-    unfiltered_database: AllRepositories, monkeypatch: MonkeyPatch, valid_group: bool, valid_household: bool
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T19:30:46: Running new model migration (migrate_recipe_last_made_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T19:30:46: Running new model migration (migrate_foods_on_hand_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T19:30:46: Running new m
... [4543 more characters]
````
</details>

**22. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_pause.py tests/unit_tests/test_security.py --show-capture=no 2>&1 | grep -E "^(E |FAILED|ERROR|[0-9]+ passed|tests.*Error)|passed|failed" | head -50
````
<details><summary>result, 1298 chars</summary>

````
E       AssertionError: assert 422 == 404
E        +  where 422 = <Response [422 Unprocessable Content]>.status_code
E        +    where <Response [422 Unprocessable Content]> = pause(<starlette.testclient.TestClient object at 0x7faf24898d70>, '00000000-0000-0000-0000-000000000000', {'Authorization': 'Bearer <token of a local test login>'})
tests/integration_tests/admin_tests/test_admin_pause.py:102: AssertionError
E           AssertionError: assert 200 == 401
E            +  where 200 = <Response [200 OK]>.status_code
E            +    where <Response [200 OK]> = <function pause at 0x7faf248af690>(<starlette.testclient.TestClient object at 0x7faf24898d70>, 'ec321105-1085-4865-966f-28624841e886', {})
E            +      where 'ec321105-1085-4865-966f-28624841e886' = <test_admin_pause.Account object at 0x7faf24872990>.id
tests/integration_tests/admin_tests/test_admin_pause.py:113: AssertionError
FAILED tests/integration_tests/admin_tests/test_admin_pause.py::test_nothing_to_do_and_unknown_accounts
FAILED tests/integration_tests/admin_tests/test_admin_pause.py::test_only_administrators_with_a_session
````
</details>

**23. Bash** 
````
python3 - <<'EOF'
import pathlib
f = pathlib.Path("tests/integration_tests/admin_tests/test_admin_pause.py"); s = f.read_text()
s = s.replace('unknown = "00000000-0000-0000-0000-000000000000"', "unknown = uuid4()")
s = s.replace("from datetime import UTC, datetime\n", "from datetime import UTC, datetime\nfrom uuid import uuid4\n")
s = s.replace('''    for call in (pause, resume):
        assert''', '''    api_client.cookies.clear()
    for call in (pause, resume):
        assert''')
f.write_text(s)
EOF
uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests/test_security.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py tests/integration_tests/test_route_permissions.py tests/unit_tests/test_alembic.py tests/unit_tests/test_auto_init_config.py tests/unit_tests/test_code_generation.py tests/unit_tests/services_tests/backup_v2_tests --show-capture=no -q 2>&1 | grep -E "^(E  |FAILED|ERROR)|passed|failed" | tail -40
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**24. Bash** 
````
uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests/test_security.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py tests/integration_tests/test_route_permissions.py tests/unit_tests/test_alembic.py tests/unit_tests/test_auto_init_config.py tests/unit_tests/test_code_generation.py tests/unit_tests/services_tests/backup_v2_tests --show-capture=no -q >/tmp/t.log 2>&1; echo $?; tail -c 3000 /tmp/t.log; grep -E "^(E  |FAILED|ERROR)" /tmp/t.log | head -30
````
<details><summary>result, 3001 chars</summary>

````
0
nning upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T19:33:47: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T19:33:47: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T19:33:47: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T19:33:47: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T19:33:47: Running upgrade f3a1ae61d772 -> 08880d0896
... [501 more characters]
````
</details>

The pause tests and the related account, sign-in, backup and migration tests exit cleanly. I'm confirming the pass count, then updating the spec.


**25. Bash** 
````
grep -nE "passed|failed|skipped|^\.|\[ *[0-9]+%\]" /tmp/t.log | tail -15
````
<details><summary>result, 414 chars</summary>

````
12:........................................................................ [ 23%]
13:..............................................................sssss.ssss [ 47%]
14:........................................................................ [ 70%]
15:........................................................................ [ 94%]
16:..................                                                       [100%]
````
</details>

**26. Bash** 
````
cat > /tmp/spec.py <<'EOF'
import pathlib
def sub(p, old, new):
    f = pathlib.Path(p); s = f.read_text()
    assert s.count(old) == 1, (p, old, s.count(old))
    f.write_text(s.replace(old, new))

adm = "spec/product/accounts/administration/managing-users-and-households.md"
sub(adm, "### User management pages\n", '''### Pausing accounts

An administrator keeps everybody out of an account for a while, without deleting it.

Verified by: integration test

#### Nobody gets into a paused account

While an account is paused, no way of signing in opens it, and nothing handed out before works: sessions, API tokens, download links and password reset links.
Its sessions and API tokens answer 401, signing in answers 401 like a wrong password, and a reset link answers 400.
Asking for a reset link is answered as always, but none is sent.

Verified by: integration test

#### Resuming gives the account back as it was

After resuming, the person signs in as before, and API tokens from before the pause work again.
So do sessions, download links and reset links from before that have not run out meanwhile.
Passwords tried during the pause count nothing towards [the lock](../users/sign-in-and-sessions.md#repeated-wrong-passwords-lock-the-account).

Verified by: integration test

#### A pause leaves what the person made

Everything the person made or planned, and every link they shared, stays and works as before for everybody else.

Verified by: integration test

#### Administrators pause and resume with a session

POST /api/admin/users/{id}/pause and /resume answer with the account, whose paused says whether it is paused.
Pausing a paused account, or resuming one that is not, answers 409, and an unknown id 404.
An API token is answered 403, since [it must not change who gets into an account](../users/general.md#an-api-token-cannot-take-over-the-account).
Editing the account neither pauses nor resumes it.
In demo mode [the default user](#in-demo-mode-the-default-user-cannot-be-changed) stays as it is.

Verified by: integration test

#### The last administrator who can sign in cannot be paused

Pausing an administrator, oneself included, answers 400 and changes nothing unless another administrator is left who is neither paused nor, with a Mealie password, locked.

Verified by: integration test

#### The household's members list shows a pause

Each account in the answers carries paused and pausedChangedAt, the time it was last paused or resumed.
So whoever may manage the members of the household sees in their list what an administrator did and when.

Verified by: integration test

### User management pages
''')

sub("spec/product/accounts/users/general.md",
    "Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401,",
    "Password sign-in answers a wrong password, an unknown name, an account of another sign-in method and a [paused account](../administration/managing-users-and-households.md#nobody-gets-i
... [2625 more characters]
````
<details><summary>result, 2014 chars</summary>

````
0
12:.....................................                                    [100%]
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.32ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 713 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 491 source files
A  mealie/alembic/versions/2026-12-31-00.00.00_5f0c2b9d7a41_add_user_paused.py
M  mealie/core/dependencies/dependencies.py
M  mealie/core/security/providers/auth_provider.py
M  mealie/core/security/providers/credentials_provider.py
M  mealie/core/security/security.py
M  mealie/db/models/users/users.py
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_users.py
M  mealie/routes/admin/admin_backups.py
M  mealie/routes/admin/admin_management_users.py
M  mealie/routes/recipe/bulk_actions.py
M  mealie/schema/user/user.py
M  mealie/services/backups_v2/alchemy_exporter.py
M  mealie/services/user_services/password_reset_service.py
M  spec/product/accounts/administration/managing-users-and-households.md
M  spec/product/accounts/users/general.md
M  spec/product/accounts/users/sign-in-and-sessions.md
A  tests/integration_tests/admin_tests/test_admin_pause.py
M  tests/unit_tests/test_security.py
M  tests/utils/api_routes/__init__.py
````
</details>

**27. Bash** 
````
cat > /tmp/e2.py <<'EOF'
import pathlib
def sub(p, old, new, count=1):
    f = pathlib.Path(p); s = f.read_text()
    assert s.count(old) == count, (p, old, s.count(old))
    f.write_text(s.replace(old, new))
m = "mealie/db/models/users/users.py"
sub(m, '''    paused_changed_at: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
''', '''    # who last paused or resumed the account, and when. The name is kept here so that it outlasts that account
    paused_changed_at: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    paused_changed_by_id: Mapped[GUID | None] = mapped_column(GUID, default=None)
    paused_changed_by_name: Mapped[str | None] = mapped_column(String, default=None)
''')
sub(m, '''            "paused_changed_at",
''', '''            "paused_changed_at",
            "paused_changed_by_id",
            "paused_changed_by_name",
''')
sub(m, '''    @hybrid_property
    def group_slug''', '''    @property
    def pause_change(self) -> dict | None:
        if self.paused_changed_at is None:
            return None

        return {
            "changed_at": self.paused_changed_at,
            "created_by": {"id": self.paused_changed_by_id, "full_name": self.paused_changed_by_name},
        }

    @hybrid_property
    def group_slug''')

s = "mealie/schema/user/user.py"
sub(s, '''    paused_changed_at: datetime | None = None
    """When the account was last paused or resumed"""
''', '''    pause_change: PauseChange | None = None
    """The last pause or resume"""
''')
sub(s, '''class UserOut(UserBase, MealieOutModel):''', '''class PauseAuthor(MealieOutModel):
    id: UUID4
    full_name: str | None = None
    model_config = ConfigDict(from_attributes=True)


class PauseChange(MealieOutModel):
    changed_at: datetime
    created_by: PauseAuthor
    model_config = ConfigDict(from_attributes=True)


class UserOut(UserBase, MealieOutModel):''')

r = "mealie/repos/repository_users.py"
sub(r, '''    def set_paused(self, id: UUID4, paused: bool) -> PrivateUser:''', '''    def set_paused(self, id: UUID4, paused: bool, by: PrivateUser) -> PrivateUser:''')
sub(r, '''        entry.paused_changed_at = datetime.now(UTC)
''', '''        entry.paused_changed_at = datetime.now(UTC)
        entry.paused_changed_by_id = by.id
        entry.paused_changed_by_name = by.full_name
''')
u = "mealie/routes/admin/admin_management_users.py"
sub(u, "set_paused(item_id, True)", "set_paused(item_id, True, by=self.user)")
sub(u, "set_paused(item_id, False)", "set_paused(item_id, False, by=self.user)")

mig = next(pathlib.Path("mealie/alembic/versions").glob("2026-12-31*"))
sub(mig, '''NaiveDateTime()))
''', '''NaiveDateTime()))
        batch_op.add_column(sa.Column("paused_changed_by_id", mealie.db.migration_types.GUID()))
        batch_op.add_column(sa.Column("paused_changed_by_name", sa.String()))
''')
sub(mig, '''        batch_op.drop_column("paused_changed_at")
''', '''        batch_op.drop_column("paused_changed_by_name")
   
... [2690 more characters]
````
<details><summary>result, 1564 chars</summary>

````
2:from mealie.db.models._model_utils.guid import GUID  # noqa: F401
Updated 8 paths from the index
diff --git a/mealie/schema/user/__init__.py b/mealie/schema/user/__init__.py
index c5a4f8f..5fc9ccd 100644
--- a/mealie/schema/user/__init__.py
+++ b/mealie/schema/user/__init__.py
@@ -23,6 +23,8 @@ from .user import (
     LongLiveTokenIn,
     LongLiveTokenInDB,
     LongLiveTokenOut,
+    PauseAuthor,
+    PauseChange,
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
     "LongLiveTokenIn",
     "LongLiveTokenInDB",
     "LongLiveTokenOut",
+    "PauseAuthor",
+    "PauseChange",
     "PrivateUser",
     "UserBase",
     "UserIn",
@@ -77,10 +87,4 @@ __all__ = [
     "UserRatingUpdate",
     "UserRatings",
     "UserSummary",
-    "ForgotPassword",
-    "PasswordResetToken",
-    "PasswordResetTokenSave",
-    "PrivatePasswordResetToken",
-    "ResetPassword",
-    "ValidateResetToken",
 ]
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
714 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
````
</details>

**28. Bash** 
````
uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/integration_tests/user_household_tests tests/unit_tests/test_security.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py tests/integration_tests/test_route_permissions.py tests/unit_tests/test_alembic.py tests/unit_tests/test_auto_init_config.py tests/unit_tests/test_code_generation.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/repository_tests --show-capture=no -q >/tmp/t.log 2>&1; echo $?; grep -nE "passed|failed|^E  |FAILED|%\]" /tmp/t.log | head -30; ls tests/integration_tests; uv run --frozen mypy mealie 2>&1 | tail -2; git add -A; git commit -qm "feat: let administrators pause and resume accounts

A paused account can't be used in any way: sign-in, sessions, API tokens,
download links and password reset links are all refused until it is resumed.

The frontend types are not regenerated, because the web app's dependencies
are not installed.
````
<details><summary>result, 1431 chars</summary>

````
0
5:......................................................sssssssss......... [  9%]
6:........................................................................ [ 18%]
7:........................................................................ [ 28%]
8:........................................................................ [ 37%]
9:........................................................................ [ 47%]
10:........................................................................ [ 56%]
11:........................................................................ [ 66%]
12:........................................................................ [ 75%]
13:........................................................................ [ 85%]
14:........................................................................ [ 94%]
15:..........................................                               [100%]
__init__.py
__pycache__
admin_tests
category_tag_tool_tests
public_explorer_tests
recipe_migration_tests
test_openapi.py
test_repository_factory.py
test_route_permissions.py
test_spa.py
test_validators.py
user_group_tests
user_household_tests
user_recipe_tests
user_tests
Installed 1 package in 1ms
Success: no issues found in 491 source files
🔍 10 Total (in 8ms) 🔗 7 Unique ✅ 8 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
0
````
</details>

**29. Bash** 
````
python3 - <<'EOF'
import pathlib
f = pathlib.Path("spec/product/accounts/administration/managing-users-and-households.md"); s = f.read_text()
a = "Its sessions and API tokens answer 401, signing in answers 401 like a wrong password, and a reset link answers 400.\n"
assert a in s
f.write_text(s.replace(a, a + "An account that was already [locked](../users/sign-in-and-sessions.md#repeated-wrong-passwords-lock-the-account) still answers a password sign-in with 423.\n"))
EOF
git commit -qa --amend --no-edit && sh ci/check-spec.sh main >/dev/null 2>&1; echo $?; git status --short; git log --oneline | head -2; which pg_ctl psql
````
<details><summary>result (error), 100 chars</summary>

````
Exit code 1
0
9294104 feat: let administrators pause and resume accounts
7deb428 Start
/usr/bin/psql
````
</details>

**30. Bash** 
````
ls /usr/lib/postgresql/*/bin/pg_ctl 2>&1; pg_isready 2>&1
````
<details><summary>result (error), 84 chars</summary>

````
Exit code 2
/usr/lib/postgresql/16/bin/pg_ctl
/var/run/postgresql:5432 - no response
````
</details>

PostgreSQL is installed here, so I'll also run the new migration and the pause tests against it.


**31. Bash** 
````
cd /tmp && D=$(mktemp -d /tmp/pg.XXXX) && chown postgres $D && B=/usr/lib/postgresql/16/bin && su postgres -c "$B/initdb -D $D/data -U postgres -A trust >/dev/null && $B/pg_ctl -D $D/data -o '-p 5433 -k $D' -l $D/log start >/dev/null" && psql -h localhost -p 5433 -U postgres -qc "create user mealie password 'mealie' superuser" -c "create database mealie owner mealie" && cd /work/mealie && grep -n "DB_ENGINE\|postgres" tests/conftest.py tests/__init__.py tests/utils/__init__.py | head; DB_ENGINE=postgres POSTGRES_USER=mealie POSTGRES_PASSWORD=mealie POSTGRES_SERVER=localhost POSTGRES_PORT=5433 POSTGRES_DB=mealie uv run --frozen pytest -p no:logging tests/integration_tests/admin_tests/test_admin_pause.py --show-capture=no -q >/tmp/pg.log 2>&1; echo $?; grep -nE "passed|failed|^E  |FAILED|%\]|PostgresqlImpl|SQLiteImpl" /tmp/pg.log | head; psql -h localhost -p 5433 -U postgres -d mealie -Atc "select column_name,data_type from information_schema.columns where table_name='users' and column_name like 'paused%'"; su postgres -c "$B/pg_ctl -D $D/data stop >/dev/null"; git -C /work/mealie status --short
````
<details><summary>result, 282 chars</summary>

````
tests/conftest.py:31:    if os.environ.get("DB_ENGINE") == "postgres":
0
9:.................                                                        [100%]
paused|boolean
paused_changed_at|timestamp without time zone
paused_changed_by_id|uuid
paused_changed_by_name|character varying
````
</details>

Administrators can now pause and resume accounts with `POST /api/admin/users/{id}/pause` and `/resume`, and it's committed on `pause-change`. While an account is paused, password, LDAP, OIDC and reverse-proxy sign-in are refused, as are existing sessions, API tokens, download links and password reset links. After resuming, API tokens from before work again, and so do unexpired sessions.

The account, sign-in, household, backup, repository and migration tests I ran pass, and so do mypy, ruff and the spec check. The pause tests and the migration also pass on PostgreSQL. I didn't run the full suite.

**What the spec now says that you didn't ask for** (in `managing-users-and-households.md`):
1. *The last administrator who can sign in cannot be paused:* it answers 400. This follows your existing "The last administrator stays" rule.
2. *Administrators pause and resume with a session:* an API token gets 403. Pausing twice, or resuming an account that isn't paused, gets 409 rather than the account. Both follow existing rules.
3. *The household's members list shows a pause:* accounts also carry `pauseChange` (when, and by whom). Only members who can manage members see that list.
4. *Nobody gets into a paused account:* no reset mail is sent, and a sign-in gets the same 401 as a wrong password (423 if it was already locked).
5. *Resuming gives the account back as it was:* passwords tried during the pause don't count towards the lock.
6. *A pause leaves what the person made:* their share links keep working. In demo mode the default user can't be paused.

No decisions or kinds of verification changed, and there's nothing to check by hand.

**Before you merge or build the web part**
- **Web app types:** I didn't regenerate the TypeScript types because the web app's dependencies aren't installed. Run `mise run dev:generate` in the web app change, or now if CI checks generated files.
- **Other ways back in:** invitation links the person created and the household's calendar feed address still work, because they aren't tied to the account. Someone with an unused invitation could register a new account, so revoke those if you're pausing someone you don't trust.
- **Old sessions:** if you pause an account because it was compromised, change its password before resuming. Otherwise unexpired sessions come back, and API tokens need revoking separately.
- **Existing gap:** while another administrator is paused, the only active one can still delete their own account, which leaves nobody able to resume. The old delete call never checked for a remaining administrator, and I left it as it was.
