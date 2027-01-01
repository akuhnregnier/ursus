# 0-11 / pause


**1. Bash** 
````
cat spec/README.md && ls spec spec/* && git status && git log --oneline | head -5
````
<details><summary>result, 11801 chars</summary>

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
... [9301 more characters]
````
</details>

**2. Bash** 
````
find spec -name '*.md' | xargs wc -c; cat spec/glossary.md spec/product/general.md spec/product/accounts/general*.md; cat spec/technical/seams.md spec/technical/sign-in.md
````
<details><summary>result, 2174 chars</summary>

````
<persisted-output>
Output too large (37.7KB). Full output saved to: /root/.claude/projects/-work-mealie/01051a13-6e5c-4b03-8cc2-fc4096d166f8/tool-results/bkaqcz2na.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
ls spec/product/* ; grep -h '^##' -r spec; cat ci/check-spec.sh
````
<details><summary>result, 2171 chars</summary>

````
<persisted-output>
Output too large (90.5KB). Full output saved to: /root/.claude/projects/-work-mealie/01051a13-6e5c-4b03-8cc2-fc4096d166f8/tool-results/brc76cfmw.txt

Preview (first 2KB):
spec/product/general.md

spec/product/accounts:
administration
general.md
users

spec/product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists
## Four levels
## How these files work
## Seams between the parts
## How a rule or constraint is verified
## Code and spec belong together
## How a change is reviewed
## Decisions
### A message is never sent with an empty body
### A blocked action target is reported before the answer
### The checked address is the one connected to
## Constraints
### Database changes come with migrations for both databases
## Constraints
### A request has only the rights its account has at that moment
### A person's recipes, planned meals and shopping lists are in the household the person is in now
### A deleted account takes its plan and lists with it, but not its recipes
### A deleted recipe is gone from every part
### Making something private closes its public pages and lists
### Pictures and files are open to whoever has their address
### A share link gives its one recipe as it is now, until it expires or is revoked
### A recipe lock guards the recipe, not what other parts attach to it
### Records between parts survive a rename
### Saved filters are never rewritten
### Shopping lists don't follow later changes of a recipe or of the plan
### A deleted food, unit or label leaves what used it in place
### A merge of foods, units or labels carries its users over
### A deleted or merged organizer costs no recipe
### A new group label appears on every shopping list
### On hand is judged for the household that is shopping
### When a recipe was last made is one date per household
### A recipe's own rating is the average of its users' ratings
### The daily recipe history takes that day's planned recipes
### Scheduled webhooks get the household's day entries
### An announcement goes to the household the thing belongs to
### Announcing never fails what was done
...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/spec/technical/seams.md"
}
````
<details><summary>result, 15139 chars</summary>

````
1	# Seams between the parts
2	
3	## Constraints
4	
5	### A request has only the rights its account has at that moment
6	
7	Between: users -> all
8	
9	A session token and an API token name an account.
10	Its group, household, permissions and administrator flag are read at each request, so a move, a withdrawn permission or a deletion counts from the next one.
11	A password change also ends the sessions from before it, [but no API token](../product/accounts/users/passwords-and-api-tokens.md#a-password-change-ends-sessions-but-not-api-tokens).
12	
13	Not promised: signing out or a locked account ends any token.
14	Share links, invitations, the calendar feed address and media addresses work for whoever has them, whatever becomes of the account that made or saw them.
15	
16	Verified by: integration test
17	
18	### A person's recipes, planned meals and shopping lists are in the household the person is in now
19	
20	Between: users -> recipes, meal-plan, shopping-lists, households, public-access
21	
22	None of the three stores a household of its own: a move takes them all along, past meals and list items included.
23	A recipe then follows the new household's privacy and edit lock, so it can become public or stop being public.
24	What was set up for a household stays in it: cookbooks, plan rules, webhooks, notifiers, recipe actions, invitations, the feed address, last-made dates and what is on hand.
25	What the person [added to recipes stays theirs](../product/general.md#moving-to-another-household-takes-nothing-away).
26	
27	Not promised: anybody in either household is told.
28	
29	Verified by: integration test
30	
31	### A deleted account takes its plan and lists with it, but not its recipes
32	
33	Between: users -> recipes, meal-plan, shopping-lists, comments-ratings-sharing
34	
35	The recipes [pass to another user of their group](../product/accounts/administration/managing-users-and-households.md#a-deleted-users-recipes-pass-to-another-member-of-the-group), and with that into that user's household.
36	The meal plan entries and shopping lists of the account are removed, and so are its comments, timeline events, ratings, favourites and API tokens.
37	Share links stay.
38	
39	Not promised: a recipe has an owner when its group has no other user.
40	Average ratings are worked out anew.
41	
42	Verified by: integration test
43	
44	### A deleted recipe is gone from every part
45	
46	Between: recipe-basics -> meal-plan, shopping-lists, comments-ratings-sharing, public-ac
... [12639 more characters]
````
</details>

**5. Bash** 
````
cat spec/technical/sign-in.md spec/technical/code.md spec/technical/database.md spec/technical/stored-data.md spec/technical/web-app.md spec/glossary.md spec/product/accounts/general*.md spec/product/accounts/users/general.md
````
<details><summary>result (error), 7980 chars</summary>

````
Exit code 1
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
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetc
... [5480 more characters]
````
</details>

**6. Bash** 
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

**7. Bash** 
````
cat spec/product/accounts/users/sign-in-and-sessions.md; cat spec/product/accounts/users/passwords-and-api-tokens.md spec/product/accounts/users/external-sign-in.md 
````
<details><summary>result, 25474 chars</summary>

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
... [22974 more characters]
````
</details>

**8. Bash** 
````
cat spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 16315 chars</summary>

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
... [13815 more characters]
````
</details>

**9. Bash** 
````
ls -R mealie/routes mealie/core mealie/repos mealie/schema/user; cat mealie/core/dependencies/dependencies.py; ls mealie/core/security mealie/core/security/providers mealie/services/user_services
````
<details><summary>result, 19270 chars</summary>

````
mealie/core:
__init__.py
__pycache__
config.py
dependencies
exceptions.py
logger
release_checker.py
root_logger.py
security
settings

mealie/core/__pycache__:
__init__.cpython-314.pyc
config.cpython-314.pyc
exceptions.cpython-314.pyc
release_checker.cpython-314.pyc
root_logger.cpython-314.pyc

mealie/core/dependencies:
__init__.py
__pycache__
dependencies.py

mealie/core/dependencies/__pycache__:
__init__.cpython-314.pyc
dependencies.cpython-314.pyc

mealie/core/logger:
__pycache__
config.py
logconf.dev.json
logconf.prod.json
logconf.test.json

mealie/core/logger/__pycache__:
config.cpython-314.pyc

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

mealie/core/settings:
__init__.py
__pycache__
branding.py
db_providers.py
directories.py
settings.py
static.py
themes.py

mealie/core/settings/__pycache__:
__init__.cpython-314.pyc
branding.cpython-314.pyc
db_providers.cpython-314.pyc
directories.cpython-314.pyc
settings.cpython-314.pyc
static.cpython-314.pyc
themes.cpython-314.pyc

mealie/repos:
__init__.py
__pycache__
_recipe_suggestions.py
_utils.py
all_repositories.py
public_visibility.py
repository_ai_provider.py
repository_cookbooks.py
repository_factory.py
repository_foods.py
repository_generic.py
repository_group.py
repository_household.py
repository_meal_plan_rules.py
repository_meals.py
repository_recipes.py
repository_shopping_list.py
repository_units.py
repository_users.py
seed

mealie/repos/__pycache__:
__init__.cpython-314.pyc
_recipe_suggestions.cpython-314.pyc
_utils.cpython-314.pyc
all_repositories.cpython-314.pyc
public_visibility.cpython-314.pyc
repository_ai_provider.cpython-314.pyc
repository_cookbooks.cpython-314.pyc
repository_factory.cpython-314.pyc
repository_foods.cpython-314.pyc
repository_generic.cpython-314.pyc
repository_group.cpython-314.pyc
repository_household.cpython-314.pyc
repository_meal_plan_rules.cpython-314.pyc
repository_meals.cpython-314.pyc
repository_recipe_tras
... [16770 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/mealie && cat core/security/security.py core/security/tokens.py core/security/providers/{auth_provider,credentials_provider,ldap_provider,openid_provider,reverse_proxy_provider}.py
````
<details><summary>result, 2165 chars</summary>

````
<persisted-output>
Output too large (30.7KB). Full output saved to: /root/.claude/projects/-work-mealie/01051a13-6e5c-4b03-8cc2-fc4096d166f8/tool-results/bmc0ri22z.txt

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
from datetime import UTC, datetime, timedelta

import jwt

from mealie.core.config import get_app_settings

ALGORITHM = "HS256"
ISS = "mealie"


def create_access_token(
    data: dict,
    expires_delta: timedelta | None = None,
) -> tuple[str, timedelta]:
...
</persisted-output>
````
</details>

**11. Bash** 
````
cat routes/auth/auth.py routes/auth/auth_cache.py routes/admin/admin_management_users.py schema/user/user.py
````
<details><summary>result, 2184 chars</summary>

````
<persisted-output>
Output too large (33.9KB). Full output saved to: /root/.claude/projects/-work-mealie/01051a13-6e5c-4b03-8cc2-fc4096d166f8/tool-results/bkbtjxj0c.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**12. Bash** 
````
cat db/models/users/users.py repos/repository_users.py services/user_services/password_reset_service.py services/user_services/registration_service.py routes/users/{forgot_password,api_tokens,crud,registration}.py; ls alembic/versions | tail -3
````
<details><summary>result, 2207 chars</summary>

````
<persisted-output>
Output too large (33.1KB). Full output saved to: /root/.claude/projects/-work-mealie/01051a13-6e5c-4b03-8cc2-fc4096d166f8/tool-results/bjgpmu18k.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**13. Bash** 
````
grep -rnE "jwt\.|get_current_user|is_logged_in|try_get_current_user|validate_long_live|get_public_group|validate_file_token|create_file_token|token_time|\.api_tokens|send_email|EmailService|\.email\b|calendar|feed|websocket" --include=*.py . | grep -vE "Depends\(get_current_user\)$|^./repos/seed"
````
<details><summary>result, 11250 chars</summary>

````
./schema/admin/__init__.py:5:from .email import EmailReady, EmailSuccess, EmailTest
./schema/admin/about.py:25:    token_time: int
./schema/user/user.py:189:        return self.email == settings._DEFAULT_EMAIL.strip().lower()
./main.py:63:        "ws": "websockets-sansio",
./services/household_services/mealplan_ical_service.py:21:"""How often calendar apps should poll the feed (ISO 8601 duration); only a hint, some apps (e.g. Google) ignore it"""
./services/household_services/mealplan_ical_service.py:23:"""How many days of past entries the feed includes; future entries are always included"""
./services/household_services/mealplan_ical_service.py:31:    """Query parameters of the public feed; kept out of `mealie.schema` since the frontend never sends it as JSON"""
./services/household_services/mealplan_ical_service.py:40:    """Locale of translated text, e.g. `de-DE`; needed since calendar apps don't send the user's language"""
./services/household_services/mealplan_ical_service.py:127:    def get_feed(self, token: str, query: MealPlanICalQuery) -> str | None:
./services/household_services/mealplan_ical_service.py:128:        """Returns the iCal feed for the household that owns `token`, or None if the token is unknown"""
./services/household_services/mealplan_ical_service.py:144:        # past entries would otherwise grow forever and be re-sent on every calendar poll
./services/household_services/mealplan_ical_service.py:157:        return self.build_calendar(
./services/household_services/mealplan_ical_service.py:158:            entries, query, tz, calendar_name=f"Mealie - {household.name}", group_slug=group.slug
./services/household_services/mealplan_ical_service.py:169:    def build_calendar(
./services/household_services/mealplan_ical_service.py:174:        calendar_name: str,
./services/household_services/mealplan_ical_service.py:184:            f"NAME:{_escape_text(calendar_name)}",
./services/household_services/mealplan_ical_service.py:185:            f"X-WR-CALNAME:{_escape_text(calendar_name)}",
./services/user_services/registration_service.py:33:            email=self.registration.email,
./services/user_services/registration_service.py:85:        elif self.repos.users.get_one(registration.email, "email"):
./services/user_services/registration_service.py:86:            raise HTTPException(status.HTTP_409_CONFLICT, {"message": self.t("exceptions.email-conflict-error")})
./services/user_services/password_reset_service.py:14:from mealie.services.email
... [8750 more characters]
````
</details>

**14. Bash** 
````
cat routes/auth/auth.py; cat routes/auth/auth_cache.py
````
<details><summary>result, 22146 chars</summary>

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
... [19646 more characters]
````
</details>

**15. Bash** 
````
cat core/security/providers/{auth_provider,credentials_provider,ldap_provider}.py
````
<details><summary>result, 13795 chars</summary>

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
... [11295 more characters]
````
</details>

**16. Bash** 
````
cat core/security/providers/{openid_provider,reverse_proxy_provider}.py core/security/tokens.py
````
<details><summary>result, 15913 chars</summary>

````
from __future__ import annotations

import hashlib
import shutil
from datetime import timedelta
from pathlib import Path
from typing import TYPE_CHECKING
from urllib.parse import urlparse
from uuid import uuid4

if TYPE_CHECKING:
    import httpx

from authlib.oidc.core import UserInfo
from pydantic import UUID4
from sqlalchemy.orm.session import Session

from mealie.core import root_logger
from mealie.core.config import get_app_settings
from mealie.core.dependencies import get_temporary_path
from mealie.core.exceptions import MissingClaimException
from mealie.core.security.providers.auth_provider import AuthProvider
from mealie.db.models.users.users import AuthMethod
from mealie.pkgs import cache, img
from mealie.repos.all_repositories import get_repositories
from mealie.schema.user import PrivateUser

# Avatars are downscaled to a small webp thumbnail anyway, so anything past this is either a
# mistake on the provider's side or an attempt to exhaust our disk/memory.
MAX_PICTURE_BYTES = 5 * 1024 * 1024

# Enough for the CDN hand-offs avatar hosts normally use, low enough to bound a redirect loop.
MAX_PICTURE_REDIRECTS = 3


class OpenIDProvider(AuthProvider[UserInfo]):
    """Authentication provider that authenticates a user using a token from OIDC ID token"""

    _logger = root_logger.get_logger("openid_provider")

    def __init__(self, session: Session, data: UserInfo, use_default_groups: bool = False) -> None:
        super().__init__(session, data)
        self.use_default_groups = use_default_groups

    def authenticate(self) -> tuple[str, timedelta] | None:
        """Attempt to authenticate a user given a username and password"""

        settings = get_app_settings()
        claims = self.data
        if not claims:
            self._logger.error("[OIDC] No claims in the id_token")
            raise MissingClaimException()

        # Log all claims for debugging
        self._logger.debug("[OIDC] Received claims:")
        for key, value in claims.items():
            self._logger.debug("[OIDC]   %s: %s", key, value)

        if not self.required_claims.issubset(claims.keys()):
            self._logger.debug(
                "[OIDC] Required claims not present. Expected: %s Actual: %s",
                self.required_claims,
                claims.keys(),
            )
            raise MissingClaimException()

        # Check for empty required claims
        for claim in self.required_claims:
            if not claims.get(claim):
             
... [13413 more characters]
````
</details>

**17. Bash** 
````
cat routes/admin/admin_management_users.py; cat schema/user/user.py
````
<details><summary>result, 12568 chars</summary>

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
... [10068 more characters]
````
</details>

**18. Bash** 
````
cat db/models/users/users.py; cat repos/repository_users.py
````
<details><summary>result, 15585 chars</summary>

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
... [13085 more characters]
````
</details>

**19. Bash** 
````
cat services/user_services/{password_reset_service,user_service}.py routes/users/{forgot_password,api_tokens,crud,registration,_helpers}.py; ls alembic/versions | tail -3
````
<details><summary>result, 15576 chars</summary>

````
from datetime import UTC, datetime, timedelta

from fastapi import HTTPException, status
from pydantic import UUID4
from sqlalchemy import delete, select
from sqlalchemy.orm.session import Session

from mealie.core.security import hash_password, url_safe_token
from mealie.db.models.users.password_reset import PasswordResetModel
from mealie.db.models.users.users import AuthMethod
from mealie.repos.all_repositories import get_repositories
from mealie.schema.user.user_passwords import PasswordResetTokenSave
from mealie.services._base_service import BaseService
from mealie.services.email import EmailService


class PasswordResetService(BaseService):
    def __init__(self, session: Session) -> None:
        self.db = get_repositories(session, group_id=None, household_id=None)
        super().__init__()

    def generate_reset_token(self, email: str) -> PasswordResetTokenSave | None:
        user = self.db.users.get_one(email, "email", any_case=True)

        if user is None:
            self.logger.error(f"failed to create password reset for {email=}: user doesn't exists")
            # Do not raise exception here as we don't want to confirm to the client that the Email doesn't exists
            return None
        elif user.auth_method == AuthMethod.LDAP:
            self.logger.error(f"failed to create password reset for {email=}: user controlled by LDAP")
            return None

        self._delete_user_tokens(user.id)

        # Create Reset Token
        token = url_safe_token()

        save_token = PasswordResetTokenSave(user_id=user.id, token=token)

        return self.db.tokens_pw_reset.create(save_token)

    def _delete_user_tokens(self, user_id: UUID4) -> None:
        self.db.session.execute(delete(PasswordResetModel).where(PasswordResetModel.user_id == user_id))
        self.db.session.commit()

    def _get_valid_token(self, token: str) -> PasswordResetModel | None:
        token_row = self.db.session.scalars(
            select(PasswordResetModel).where(PasswordResetModel.token == token)
        ).one_or_none()

        lifetime = timedelta(hours=self.settings.PASSWORD_RESET_TOKEN_TIME)
        if token_row is None or datetime.now(UTC) - token_row.created_at > lifetime:
            return None

        return token_row

    def send_reset_email(self, email: str, accept_language: str | None = None) -> None:
        """Never raises: callers run this in the background and must not leak account existence."""
        try:
            token_entry 
... [13076 more characters]
````
</details>

**20. Bash** 
````
cat routes/validators/validators.py; sed -n 225,300p routes/spa/__init__.py; grep -rn "users\.\(get_all\|multi_query\|page_all\|get_by\)" --include=*.py . ; ls services/scheduler services/scheduler/tasks; grep -rn "user" services/scheduler/tasks/*.py | head -40
````
<details><summary>result, 8213 chars</summary>

````
from uuid import UUID

from fastapi import APIRouter, Depends
from slugify import slugify
from sqlalchemy.orm.session import Session

from mealie.core.dependencies import try_get_current_user
from mealie.db.db_setup import generate_session
from mealie.repos.all_repositories import get_repositories
from mealie.schema.response import ValidationResponse
from mealie.schema.user.user import PrivateUser

router = APIRouter()


@router.get("/user/name", response_model=ValidationResponse)
def validate_user(
    name: str,
    session: Session = Depends(generate_session),
    current_user: PrivateUser | None = Depends(try_get_current_user),
):
    """Checks if a user with the given name exists. The signed-in user's own name is valid."""
    db = get_repositories(session, group_id=None, household_id=None)
    existing_element = db.users.get_one(name, "username", any_case=True)
    return ValidationResponse(valid=existing_element is None or _is_current_user(existing_element.id, current_user))


@router.get("/user/email", response_model=ValidationResponse)
def validate_user_email(
    email: str,
    session: Session = Depends(generate_session),
    current_user: PrivateUser | None = Depends(try_get_current_user),
):
    """Checks if a user with the given email exists. The signed-in user's own email is valid."""
    db = get_repositories(session, group_id=None, household_id=None)
    existing_element = db.users.get_one(email, "email", any_case=True)
    return ValidationResponse(valid=existing_element is None or _is_current_user(existing_element.id, current_user))


def _is_current_user(user_id: UUID, current_user: PrivateUser | None) -> bool:
    # A user who already has an account (e.g. created on first OIDC login) re-submits their own
    # name and email in the setup wizard, which shouldn't count as taken.
    return current_user is not None and current_user.id == user_id


@router.get("/group", response_model=ValidationResponse)
def validate_group(name: str, session: Session = Depends(generate_session)):
    """Checks if a group with the given name exists"""
    db = get_repositories(session, group_id=None, household_id=None)
    existing_element = db.groups.get_by_name(name)
    return ValidationResponse(valid=existing_element is None)


@router.get("/household", response_model=ValidationResponse)
def validate_household(name: str, session: Session = Depends(generate_session)):
    """Checks if a household with the given name exists"""
    db = get_repositories(s
... [5713 more characters]
````
</details>

I've read the spec and the sign-in code. Several standing rules apply to this feature beyond what you asked, such as never removing the last administrator, so I'm now checking the places they affect.


**21. Bash** 
````
cd /work/mealie && cat mealie/routes/admin/__init__.py; sed -n 20,75p mealie/routes/households/controller_household_self_service.py; cat mealie/routes/_base/permissions.py; grep -rln "get_admin_user\|permission" tests/unit_tests | head; grep -n "date\|_at\b\|_at\"\|def " mealie/services/backups_v2/alchemy_exporter.py | head -60; cat mealie/db/models/_model_utils/auto_init.py | sed -n 90,180p; cat mise.toml | grep -A8 "dev:generate"; ls dev/code-generation; cat mealie/alembic/versions/2026-11-25*.py
````
<details><summary>result, 14290 chars</summary>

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
        """Returns recipe data for the current household"""
        response = self.service.get_household_recipe(recipe_slug)
        if not response:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Recipe not found")

        return response

    @router.get("/members", response_model=PaginationBase[UserOut], dependencies=[require(Perm.GROUP_MANAGE)])
    def get_household_members(self, q: PaginationQuery = Depends()):
        """Returns all users belonging to the current household"""
        q.query_filter = QueryFilterBuilder.combine_filters(q.query_filter, f"household_id={self.household_id}")

        response = self.repos.users.page_all(q, override=UserOut)

        response.set_pagination_guides(router.url_path_for("get_household_members"), q.model_dump())
        return response

    @router.get("/preferences", response_model=HouseholdPreferencesOut)
    def get_household_preferences(self):
        return self.
... [11790 more characters]
````
</details>

**22. Bash** 
````
grep -rn "2026-11-25\|a136609cde0f" tests mealie --include=*.py | grep -v "alembic/versions"; grep -n '"user": {' -A25 mealie/lang/messages/en-US.json; grep -rn "routes\b" tests/unit_tests/routes_tests 2>/dev/null | head; ls tests/unit_tests tests/integration_tests tests/integration_tests/user_tests tests/integration_tests/admin_tests; sed -n 1,80p tests/fixtures/fixture_users.py
````
<details><summary>result, 5732 chars</summary>

````
80:    "user": {
81-        "user-updated": "User updated",
82-        "password-updated": "Password updated",
83-        "invalid-current-password": "Invalid current password",
84-        "ldap-update-password-unavailable": "Unable to update password, user is controlled by LDAP"
85-    },
86-    "group": {
87-        "report-deleted": "Report deleted."
88-    },
89-    "exceptions": {
90-        "permission-denied": "You do not have permission to perform this action",
91-        "recursive-recipe-link": "A recipe cannot reference itself, either directly or indirectly",
92-        "no-entry-found": "The requested resource was not found",
93-        "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
94-        "integrity-error": "Database integrity error",
95-        "username-conflict-error": "This username is already taken",
96-        "email-conflict-error": "This email is already in use"
97-    },
98-    "notifications": {
99-        "generic-created": "{name} was created",
100-        "generic-updated": "{name} was updated",
101-        "generic-created-with-url": "{name} has been created, {url}",
102-        "generic-updated-with-url": "{name} has been updated, {url}",
103-        "generic-duplicated": "{name} has been duplicated",
104-        "generic-deleted": "{name} has been deleted",
105-        "logged-out": "Logged out",
tests/integration_tests:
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

tests/integration_tests/admin_tests:
__pycache__
test_admin_about.py
test_admin_ai_providers.py
test_admin_backup.py
test_admin_group_actions.py
test_admin_household_actions.py
test_admin_user_actions.py

tests/integration_tests/user_tests:
__pycache__
test_oidc_logout.py
test_oidc_native.py
test_reverse_proxy_login.py
test_user_api_token.py
test_user_crud.py
test_user_images.py
test_user_login.py
test_user_password_services.py
test_user_registration.py

tests/unit_tests:
__init__.py
__pycache__
core
ingredient_parser
pkgs
repository_tests
schema_tests
services_tests
test_ai_prompt_overrides_migration.py
test_alembic.py
test_auto_init_config.py
test_backfill_ai_provider_settings_migration.py
test_body_size_limit_middleware.py
test_clear_legacy_organizer_join_tables_migration.py
test_cod
... [3232 more characters]
````
</details>

**23. Bash** 
````
cat tests/integration_tests/test_route_permissions.py; grep -rn -i "may manage\|canManage\b\|canManageHousehold\|household manager\|members list\|member list\|/members" spec/product | head -40; sed -n 55,135p mealie/services/backups_v2/alchemy_exporter.py; grep -rn "backup" tests/unit_tests/services_tests -il | head; grep -rn "def test_every_datetime_column_survives_a_backup" tests
````
<details><summary>result, 15361 chars</summary>

````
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
        "PUT     /api/groups/ai-provide
... [12861 more characters]
````
</details>

**24. Bash** 
````
sed -n 1,140p spec/product/cooking/households/members-and-invitations.md; cat spec/product/cooking/households/general.md; cat mealie/schema/household/household.py | sed -n 40,130p
````
<details><summary>result, 8135 chars</summary>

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

Verified by: integration test

#### Listing the members of a household

GET /api/households/members lists the users of the requester's household and no others, to members with the manage permission.

Verified by: integration test

#### Setting another member's permissions

PUT /api/households/permissions sets all four permissions of another member of the requester's household; a permission left out is taken away.
A user of another household, or oneself, is refused with 403; an unknown user answers 404.

Verified by: integration test

### Invitations

Bringing new people into a household.

Verified by: integration test

#### Invitation: a token that lets people join one household

An invitation is a secret token that belongs to one household of a group and can be used a set number of times.

Verified by: integration test

#### Creating an invitation

A member with the invite permission creates an invitation with a number of uses, for their own household.
Only an admin may create one for another household or group; others get 403.
While password login is not allowed, no invitation is created.

Verified by: integration test

#### Only admins list invitation
... [5635 more characters]
````
</details>

**25. MarkChapter** 
````
{
 "title": "Implementation"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**26. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(f, old, new, count=1):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) >= 1, (f, old)
    p.write_text(s.replace(old, new, count))

M = "mealie/db/models/users/users.py"
sub(M, '''    # Announcements
    show_announcements''', '''    # A paused account lets nobody in. Only the pause and resume calls change these, see `exclude` below.
    paused: Mapped[bool] = mapped_column(Boolean, default=False, server_default=sa.false(), nullable=False)
    last_paused_at: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    last_paused_by_id: Mapped[GUID | None] = mapped_column(GUID, default=None)
    last_paused_by_name: Mapped[str | None] = mapped_column(String, default=None)
    last_resumed_at: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    last_resumed_by_id: Mapped[GUID | None] = mapped_column(GUID, default=None)
    last_resumed_by_name: Mapped[str | None] = mapped_column(String, default=None)

    # Announcements
    show_announcements''')
sub(M, '''            "group",
            "household",
        }''', '''            "group",
            "household",
            "paused",
            "last_pause",
            "last_resume",
            "last_paused_at",
            "last_paused_by_id",
            "last_paused_by_name",
            "last_resumed_at",
            "last_resumed_by_id",
            "last_resumed_by_name",
        }''')
sub(M, '''    @auto_init()
    def __init__(
        self, session''', '''    @property
    def last_pause(self) -> dict | None:
        return self._pause_change(self.last_paused_at, self.last_paused_by_id, self.last_paused_by_name)

    @property
    def last_resume(self) -> dict | None:
        return self._pause_change(self.last_resumed_at, self.last_resumed_by_id, self.last_resumed_by_name)

    @staticmethod
    def _pause_change(at: datetime | None, by_id: GUID | None, by_name: str | None) -> dict | None:
        if at is None:
            return None
        return {"created_at": at, "created_by": {"id": by_id, "full_name": by_name or ""}}

    def set_paused(self, paused: bool, by_id: GUID, by_name: str | None) -> None:
        self.paused = paused
        now = datetime.now(UTC)
        if paused:
            self.last_paused_at, self.last_paused_by_id, self.last_paused_by_name = now, by_id, by_name
        else:
            self.last_resumed_at, self.last_resumed_by_id, self.last_resumed_by_name = now, by_id, by_name

    @auto_init()
    def __init__(
        self, session''')
sub(M, "from sqlalchemy import Boolean,", "import sqlalchemy as sa\nfrom sqlalchemy import Boolean,")

pathlib.Path("mealie/alembic/versions/2027-01-01-00.00.00_5f1c8a2d9b47_add_user_pause.py").write_text('''"""add pausing of user accounts

Revision ID: 5f1c8a2d9b47
Revises: a136609cde0f
Create Date: 2027-01-01 00:00:00.000000

"""

import sqlalchemy as sa
from alembic import op

import mealie.db.migration_types
from me
... [12495 more characters]
````
<details><summary>result, 1097 chars</summary>

````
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
38:class RecipeBulkActionsController(BaseUserController):
41:        return RecipeBulkActionsService(self.repos, self.user, self.group)
45:        return RecipeService(self.repos, self.user, self.household, self.translator)
93:        return {"fileToken": create_file_token(path, self.user.id)}
````
</details>

**27. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("mealie/routes/__init__.py"); s=p.read_text()
s=s.replace("router.include_router(admin.router)\n","router.include_router(admin.router)\nrouter.include_router(admin_user_pause.router)\n")
s=s.replace('router = APIRouter(prefix="/api")','from .admin import admin_user_pause\n\nrouter = APIRouter(prefix="/api")') if False else s.replace("router = APIRouter","router = APIRouter")
s=s.replace("\nrouter = APIRouter(prefix","from .admin import admin_user_pause\n\nrouter = APIRouter(prefix")
p.write_text(s)
EOF
timeout 500 uv run --frozen python dev/code-generation/main.py 2>&1 | tail -30; uv run --frozen ruff check mealie; uv run --frozen ruff format mealie; git status
````
<details><summary>result, 4041 chars</summary>

````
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
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.26ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.30ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
492 files left unchanged
On branch pause-change
Changes not staged 
... [1541 more characters]
````
</details>

**28. Bash** 
````
git diff --stat mealie/schema; git diff mealie/schema/user/__init__.py mealie/schema/admin/__init__.py; sed -n 180,265p dev/code-generation/gen_ts_types.py; cat dev/code-generation/main.py
````
<details><summary>result, 7835 chars</summary>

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
 mealie/schema/user/user.py          | 15 ++++++
 10 files changed, 124 insertions(+), 105 deletions(-)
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
index c5a4f8f..601b413 100644
--- a/mealie/schema/user/__init__.py
+++ b/mealie/schema/user/__init__.py
@@ -28,11 +28,13 @@ from .user import (
     UserIn,
     UserOut,
     UserPagination,
+    UserPauseChange,
     UserRatingOut,
     UserRatings,
     UserRatingSave,
     UserRatingSummary,
     UserRatingUpdate,
+    UserReference,
     UserSummary,
 )
 from .user_passwords import (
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
@@ -71,16 +79,12 @@ __all__ = [
     "UserIn",
     "UserOut",
     "UserPagination",
+    "UserPauseChange",
     "UserRatingOut",
     "UserRatingSave",
     "UserRatingSummary",
     "UserRatingUpdate",
     "UserRatings",
+    "UserReference",
     "UserSummary",
-    "ForgotPassword",

... [5335 more characters]
````
</details>

**29. Bash** 
````
git checkout -q mealie/schema/*/__init__.py && python3 - <<'EOF'
import pathlib
p=pathlib.Path("mealie/schema/user/__init__.py"); s=p.read_text()
s=s.replace("    UserPagination,\n","    UserPagination,\n    UserPauseChange,\n").replace("    UserRatingUpdate,\n    UserSummary","    UserRatingUpdate,\n    UserReference,\n    UserSummary")
s=s.replace('    "UserPagination",\n','    "UserPagination",\n    "UserPauseChange",\n').replace('    "UserRatings",\n','    "UserRatings",\n    "UserReference",\n')
p.write_text(s)
EOF
uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -3; git status --short; git diff --stat tests; grep -rn "dev:generate\|code-generation\|gen_ts" .github/workflows | head
````
<details><summary>result, 998 chars</summary>

````
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M mealie/core/dependencies/dependencies.py
 M mealie/core/security/providers/auth_provider.py
 M mealie/core/security/providers/credentials_provider.py
 M mealie/core/security/security.py
 M mealie/db/models/users/users.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/__init__.py
 M mealie/routes/_base/permissions.py
 M mealie/routes/admin/admin_backups.py
 M mealie/routes/recipe/bulk_actions.py
 M mealie/schema/user/__init__.py
 M mealie/schema/user/user.py
 M mealie/services/backups_v2/alchemy_exporter.py
 M mealie/services/user_services/user_service.py
?? mealie/alembic/versions/2027-01-01-00.00.00_5f1c8a2d9b47_add_user_pause.py
?? mealie/routes/admin/admin_user_pause.py
.github/workflows/locale-sync.yml:64:          cd dev/code-generation
````
</details>

**30. Bash** 
````
PRODUCTION=false TESTING=true uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -5; git diff --stat tests; git diff tests
````
<details><summary>result, 1189 chars</summary>

````
                    /work/mealie/.env.                                          
           WARNING  Key CROWDIN_API_KEY not found in                 main.py:120
                    /work/mealie/.env.                                          
[INFO|main|L54] 2027-01-01T19:28:14: Generating pytest routes...
[WARNING|settings|L110] 2027-01-01T19:28:14: Secrets directory '/run/secrets' does not exist
 tests/utils/api_routes/__init__.py | 10 ++++++++++
 1 file changed, 10 insertions(+)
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

**31. Bash** 
````
sed -n 1,60p tests/integration_tests/user_tests/test_reverse_proxy_login.py; sed -n 1,50p tests/unit_tests/core/security/providers/test_ldap_provider.py 2>/dev/null; ls tests/unit_tests/core/security tests/unit_tests/core/security/*; grep -rn "IS_DEMO" tests | head; grep -rn "file_token\|fileToken\|utils_download\|download/token\|_download(" tests --include=*.py | head; grep -n "def admin_token\|def admin_user\b" -A20 tests/fixtures/fixture_admin.py tests/fixtures/fixture_users.py | head -40; grep -n "bulk-actions/export\|bulk_actions_export\|def utils_download" tests/utils/api_routes/__init__.py
````
<details><summary>result, 7234 chars</summary>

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
... [4734 more characters]
````
</details>

The server side is in place. Now I'm writing tests that try every way in against a paused account.


**32. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("mealie/core/dependencies/dependencies.py"); s=p.read_text()
s=s.replace("def validate_file_token(token: str | None = None, session: Session = Depends(generate_session)) -> Path:","def validate_file_token(token: str | None = None) -> Path:")
s=s.replace('''    user = get_repositories(session, group_id=None, household_id=None).users.get_one(user_id)
    session.commit()
    if user is None or user.paused:
        raise credentials_exception
''','''    with session_context() as session:
        user = get_repositories(session, group_id=None, household_id=None).users.get_one(user_id)
        if user is None or user.paused:
            raise credentials_exception
''')
s=s.replace("import generate_session","import generate_session, session_context")
p.write_text(s)
EOF
cat > tests/integration_tests/user_tests/test_user_pause.py <<'EOF'
from datetime import UTC, datetime
from pathlib import Path
from uuid import UUID, uuid4

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from pytest import MonkeyPatch
from sqlalchemy import select, update
from sqlalchemy.orm import Session

from mealie.core.config import get_app_settings
from mealie.core.dependencies.dependencies import validate_file_token
from mealie.core.security.providers.ldap_provider import LDAPProvider
from mealie.core.security.providers.openid_provider import OpenIDProvider
from mealie.core.security.security import create_file_token
from mealie.db.models.users.users import AuthMethod, User
from mealie.lang.providers import get_locale_provider
from mealie.routes.auth import auth as auth_routes
from mealie.schema.user.auth import CredentialsRequest
from tests import utils
from tests.utils import api_routes
from tests.utils.factories import random_email, random_string
from tests.utils.fixture_schemas import TestUser

PASSWORD = "useruser"


@pytest.fixture(autouse=True)
def reset_settings_cache():
    yield
    get_app_settings.cache_clear()


def message(key: str) -> str:
    return get_locale_provider().t(key)


def create_user(api_client: TestClient, admin_token: dict, **kwargs) -> dict:
    data = {
        "fullName": random_string(),
        "username": random_string(),
        "email": random_email(),
        "password": PASSWORD,
        "admin": False,
        **kwargs,
    }
    response = api_client.post(api_routes.admin_users, json=data, headers=admin_token)
    assert response.status_code == 201
    return response.json()


def login(api_client: TestClient, username: str, password: str = PASSWORD):
    response = api_client.post(api_routes.auth_token, data={"username": username, "password": password})
    api_client.cookies.clear()
    return response


def session_of(api_client: TestClient, user: dict) -> dict:
    return utils.login({"username": user["username"], "password": PASSWORD}, api_client)


def api_token_of(api_client: TestClient, session: dict) -> dict:
    response = api_client.post(
... [11499 more characters]
````
<details><summary>result, 5788 chars</summary>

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
715 files left unchanged
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T19:29:01: Running new model migration (migrate_recipe_last_made_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T19:29:01: Running new model migration (migrate_foods_on_hand_to_household)
[INFO|2024-11-20-17.30.41_b9e516e2d3b3_add_household_to_recipe_last_made_|L167] 2027-01-01T19:29:01: Running new model migration (migrate_tools_on_hand_to_household)
[INFO|migration|L611] 2027-01-01T19:29:01: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
[INFO|migration|L611] 2027-01-01T19:29:01: Running upgrade 7cf3054cbbcc -> d7b3ce6fa31a, empty migration to fix food flag data
[INFO|migration|L611] 2027-01-01T19:29:01: Running upgrade d7b3ce6fa31a -> e6bb583aac2d, 'Add label notifier CRUD bools'
[INFO|migration|L611] 2027-01-01T19:29:01: Running upgrade e6bb583aac2d -> 1d9a002d7234, 'Add referenced_recipe to ingredients'
[INFO|migration|L611] 2027-01-01T19:29:01: Running upgrade 1d9a002d7234 -> a39c7f1826e3, add unit standardization fields
[INFO|migration|L611] 2027-01-01T19:29:01: Running upgrade a39c7f1826e3 -> cdc93edaf73d, 'Add mealplan updated and deleted to group notifier options'
[INFO|migration|L611] 2027-01-01T19:29:01: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T19:29:01: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T19:29:01: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T19:29:01: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611
... [3288 more characters]
````
</details>

**33. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_tests/test_user_pause.py 2>&1 | grep -E "^E |passed|failed|FAILED|Error" | head -60
````
<details><summary>result, 963 chars</summary>

````
E       AssertionError: assert 403 == 401
E        +  where 403 = <Response [403 Forbidden]>.status_code
E        +    where <Response [403 Forbidden]> = <function resume at 0x7f68758f22a0>(<starlette.testclient.TestClient object at 0x7f6875710440>, '68e643b2-6d84-453e-9496-389557c1fd28', {})
tests/integration_tests/user_tests/test_user_pause.py:235: AssertionError
E       AssertionError: assert 403 == 401
E        +  where 403 = <Response [403 Forbidden]>.status_code
E        +    where <Response [403 Forbidden]> = <function pause at 0x7f06ef0d2090>(<starlette.testclient.TestClient object at 0x7f06ef0e4440>, '674aa419-69fe-48a7-81f2-d178ea7ef348', {})
tests/integration_tests/user_tests/test_user_pause.py:235: AssertionError
FAILED tests/integration_tests/user_tests/test_user_pause.py::test_only_a_signed_in_administrator_may_call[resume]
FAILED tests/integration_tests/user_tests/test_user_pause.py::test_only_a_signed_in_administrator_may_call[pause]
````
</details>

That failure is in my test: the test client still held a session cookie. Fixing it.


**34. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("tests/integration_tests/user_tests/test_user_pause.py"); s=p.read_text()
s=s.replace('    assert call(api_client, user["id"], {}).status_code == 401\n','    api_client.cookies.clear()\n    assert call(api_client, user["id"], {}).status_code == 401\n')
p.write_text(s)
EOF
grep -n "cookies" tests/utils/user_login.py tests/utils/*.py | head
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py tests/unit_tests/core tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_auto_init_config.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests tests/unit_tests/repository_tests tests/integration_tests/user_household_tests 2>&1 | grep -E "^E |passed|failed|FAILED" | head -60
````
<details><summary>result, 228 chars</summary>

````
E       fixture 'caplog' not found
E       AttributeError: 'types.SimpleNamespace' object has no attribute 'paused'
FAILED tests/unit_tests/core/test_dependencies.py::test_validate_long_live_token_commits_after_successful_lookup
````
</details>

**35. Bash** 
````
grep -n "SimpleNamespace" -B6 -A6 tests/unit_tests/core/test_dependencies.py
````
<details><summary>result, 1500 chars</summary>

````
1:from types import SimpleNamespace
2-
3-import pytest
4-from fastapi import HTTPException
5-from starlette.requests import Request
6-
7-from mealie.core.dependencies.dependencies import get_auth_token, validate_long_live_token
--
70-        self.query = query
71-        return self.tokens
72-
73-
74-def test_validate_long_live_token_commits_after_successful_lookup(monkeypatch):
75-    session = FakeSession()
76:    user = SimpleNamespace(id="user-id")
77:    api_tokens = FakeApiTokenRepo([SimpleNamespace(user=user)])
78-
79-    monkeypatch.setattr(
80-        "mealie.core.dependencies.dependencies.get_repositories",
81:        lambda session, group_id, household_id: SimpleNamespace(api_tokens=api_tokens),
82-    )
83-
84-    assert validate_long_live_token(session, "client-token", "user-id") is user
85-    assert api_tokens.query == {"token": "client-token", "user_id": "user-id"}
86-    assert session.committed is True
87-    assert session.rolled_back is False
--
90-def test_validate_long_live_token_rolls_back_after_failed_lookup(monkeypatch):
91-    session = FakeSession()
92-    api_tokens = FakeApiTokenRepo([])
93-
94-    monkeypatch.setattr(
95-        "mealie.core.dependencies.dependencies.get_repositories",
96:        lambda session, group_id, household_id: SimpleNamespace(api_tokens=api_tokens),
97-    )
98-
99-    with pytest.raises(HTTPException):
100-        validate_long_live_token(session, "client-token", "user-id")
101-
102-    assert session.committed is False
````
</details>

**36. Bash** 
````
sed -i '76s/.*/    user = SimpleNamespace(id="user-id", paused=False)/' tests/unit_tests/core/test_dependencies.py && uv run --frozen pytest -q -n 2 tests/integration_tests/user_tests tests/integration_tests/admin_tests tests/integration_tests/test_route_permissions.py tests/integration_tests/test_openapi.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py tests/unit_tests/core tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/test_alembic.py tests/unit_tests/test_auto_init_config.py tests/unit_tests/test_code_generation.py tests/unit_tests/schema_tests tests/unit_tests/repository_tests tests/integration_tests/user_household_tests > /tmp/t.log 2>&1; grep -E "^FAILED|^ERROR |passed in|[0-9]+ passed" /tmp/t.log | tail -20; uv run --frozen mypy mealie 2>&1 | tail -8; ls tests/utils/ | head; ls docker/*postgres* ; which psql pg_ctl
````
<details><summary>result (error), 847 chars</summary>

````
Exit code 1
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 2ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
mealie/repos/repository_users.py:104: error: Argument 2 to "set_paused" of "User" has incompatible type "UUID"; expected "GUID"  [arg-type]
Found 1 error in 1 file (checked 492 source files)
__init__.py
__pycache__
alembic_reader.py
api_routes
assertion_helpers.py
factories.py
fixture_schemas.py
helpers.py
jsonify.py
recipe_data.py
ls: cannot access 'docker/*postgres*': No such file or directory
/usr/bin/psql
````
</details>

**37. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("mealie/db/models/users/users.py"); s=p.read_text()
s=s.replace("Mapped[GUID | None] = mapped_column(GUID, default=None)","Mapped[UUID | None] = mapped_column(GUID, default=None)")
s=s.replace("by_id: GUID | None, by_name","by_id: UUID | None, by_name").replace("paused: bool, by_id: GUID,","paused: bool, by_id: UUID,")
s=s.replace("from typing import TYPE_CHECKING\n","from typing import TYPE_CHECKING\nfrom uuid import UUID\n")
p.write_text(s)
EOF
uv run --frozen mypy mealie 2>&1 | tail -3; uv run --frozen ruff check mealie tests; grep -v "^\[" /tmp/t.log | tail -30
````
<details><summary>result, 2837 chars</summary>

````
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
Success: no issues found in 492 source files
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
bringing up nodes...
bringing up nodes...

........................................................................ [  7%]
..........................................................sssssssss..... [ 14%]
........................................................................ [ 21%]
........................................................................ [ 28%]
........................................................................ [ 36%]
........................................................................ [ 43%]
........................................................................ [ 50%]
........................................................................ [ 57%]
........................................................................ [ 65%]
........................................................................ [ 72%]
........................................................................ [ 79%]
........................................................................ [ 86%]
........................................................................ [ 94%]
..........................................................               [100%]
=========================== short test summary info ============================
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:263: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:284: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:292: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:313: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:321: requires ldap service in github actions
SKIPPED [1] tests/integration_tests/user_tests/test_user_login.py:347: requires ldap service in github act
... [337 more characters]
````
</details>

**38. Bash** 
````
pg_isready; ls /usr/lib/postgresql/*/bin 2>/dev/null | head; which initdb postgres pg_ctlcluster
````
<details><summary>result (error), 178 chars</summary>

````
Exit code 1
/var/run/postgresql:5432 - no response
clusterdb
createdb
createuser
dropdb
dropuser
initdb
oid2name
pg_amcheck
pg_archivecleanup
pg_basebackup
/usr/bin/pg_ctlcluster
````
</details>

The checks pass on SQLite. The spec requires PostgreSQL too, and it's installed here, so I'll run the migration and tests against a throwaway server.


**39. Bash** 
````
B=$(ls -d /usr/lib/postgresql/*/bin | head -1); D=$(mktemp -d); chown postgres $D; su postgres -c "$B/initdb -D $D/data -U mealie >/dev/null && $B/pg_ctl -D $D/data -o '-p 5499 -k $D' -l $D/log start >/dev/null && $B/createdb -h $D -p 5499 -U mealie mealie" && echo started $D
export DB_ENGINE=postgres POSTGRES_USER=mealie POSTGRES_PASSWORD=mealie POSTGRES_SERVER=localhost POSTGRES_PORT=5499 POSTGRES_DB=mealie
uv run --frozen pytest -q -p no:logging tests/integration_tests/user_tests/test_user_pause.py tests/unit_tests/services_tests/backup_v2_tests 2>&1 | grep -E "^E |passed|failed|FAILED|5f1c8a2d9b47|sqlite|Postgres" | head -30
su postgres -c "$B/pg_ctl -D $D/data stop >/dev/null"; echo $D
````
<details><summary>result, 314 chars</summary>

````
initdb: warning: enabling "trust" authentication for local connections
initdb: hint: You can change this by editing pg_hba.conf or using the option -A, or --auth-local and --auth-host, the next time you run initdb.
started /tmp/tmp.ZtOWX18azf
E   ModuleNotFoundError: No module named 'psycopg2'
/tmp/tmp.ZtOWX18azf
````
</details>

**40. Bash** 
````
B=$(ls -d /usr/lib/postgresql/*/bin | head -1); D=/tmp/tmp.ZtOWX18azf; su postgres -c "$B/pg_ctl -D $D/data -o '-p 5499 -k $D' -l $D/log start >/dev/null"
grep -n -A4 "optional-dependencies" pyproject.toml; python3 -c "import psycopg2" 2>&1 | tail -1
DB_ENGINE=postgres POSTGRES_USER=mealie POSTGRES_PASSWORD=mealie POSTGRES_SERVER=localhost POSTGRES_PORT=5499 POSTGRES_DB=mealie uv run --frozen --offline --extra pgsql pytest -q -p no:logging tests/integration_tests/user_tests/test_user_pause.py tests/unit_tests/services_tests/backup_v2_tests 2>&1 | grep -vE "^\[" | grep -E "^E |passed|failed|FAILED|rror" | head -20
````
<details><summary>result, 137 chars</summary>

````
63:[project.optional-dependencies]
64-pgsql = [
65-    "psycopg2-binary==2.9.13"
66-]
67-
ModuleNotFoundError: No module named 'psycopg2'
````
</details>

**41. Bash** 
````
DB_ENGINE=postgres POSTGRES_USER=mealie POSTGRES_PASSWORD=mealie POSTGRES_SERVER=localhost POSTGRES_PORT=5499 POSTGRES_DB=mealie uv run --frozen --offline --extra pgsql pytest -q -p no:logging tests/integration_tests/user_tests/test_user_pause.py 2>&1 | tail -15
````
<details><summary>result, 682 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.31ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
................                                                         [100%]
````
</details>

**42. Bash** 
````
B=$(ls -d /usr/lib/postgresql/*/bin | head -1); D=/tmp/tmp.ZtOWX18azf
psql -h $D -p 5499 -U mealie mealie -tAc "select version_num from alembic_version; select count(*) from users where last_paused_at is not null;"
export DB_ENGINE=postgres POSTGRES_USER=mealie POSTGRES_PASSWORD=mealie POSTGRES_SERVER=localhost POSTGRES_PORT=5499 POSTGRES_DB=mealie PRODUCTION=false
cd mealie 2>/dev/null; ls alembic.ini ../alembic.ini 2>/dev/null; uv run --frozen --offline --extra pgsql alembic -c alembic/alembic.ini downgrade -1 2>&1 | tail -2; ls alembic.ini alembic/alembic.ini 2>/dev/null
uv run --frozen --offline --extra pgsql alembic -c alembic/alembic.ini upgrade head 2>&1 | tail -2
psql -h $D -p 5499 -U mealie mealie -tAc "select version_num from alembic_version"
su postgres -c "$B/pg_ctl -D $D/data stop >/dev/null"; rm -rf $D
````
<details><summary>result, 372 chars</summary>

````
5f1c8a2d9b47
22
                    DEBUG    update 5f1c8a2d9b47 to             migration.py:808
                             a136609cde0f                                       
alembic/alembic.ini
                    DEBUG    update a136609cde0f to             migration.py:808
                             5f1c8a2d9b47                                       
5f1c8a2d9b47
````
</details>

The migration upgrades and downgrades on PostgreSQL, and the pause tests pass there. Now the spec.


**43. Bash** 
````
cd /work/mealie && grep -rn -i "download link\|fileToken\|file token\|download token" spec | head; python3 - <<'EOF'
import pathlib
def sub(f, old, new):
    p = pathlib.Path(f); s = p.read_text()
    assert s.count(old) == 1, (f, old, s.count(old))
    p.write_text(s.replace(old, new))
F="spec/product/accounts/administration/managing-users-and-households.md"
sub(F, '''### Manage groups, households and users
''', '''### Paused accounts

An administrator can pause an account, which closes it without deleting anything, and resume it later.
POST /api/admin/users/{id}/pause and /resume answer with the account, whose paused says whether it is paused.
The web app has no controls for this yet.

Verified by: integration test

#### Nobody gets in with a paused account

No way of signing in lets anybody into it, and its sessions, API tokens and download links from before are refused, from the next request on.
[Password sign-in answers as to a wrong password](../users/general.md#sign-in-and-recovery-answers-dont-say-whether-an-account-exists), the other ways and the tokens answer 401.
A password can still be reset, which lets nobody in.
What works for anybody who has its address, [such as a share link or an invitation](../../../technical/seams.md#a-request-has-only-the-rights-its-account-has-at-that-moment), keeps working.

Verified by: integration test

#### A resumed account is used as before

Password, permissions, API tokens and a lock are as they were, and sessions that have not expired work again.

Verified by: integration test

#### What a paused person made or planned stays

Recipes, meal plan entries, shopping lists and everything else of the account stay, and work for everybody else as before.

Verified by: integration test

#### Only a signed-in administrator pauses and resumes

Anybody else who is signed in, and an administrator's API token, get 403 with a sentence saying what is needed.

Verified by: integration test

#### Pausing or resuming twice is refused

Pausing a paused account, or resuming one that is not paused, answers 409 with a sentence and changes nothing.

Verified by: integration test

#### Pausing leaves an administrator who can sign in

[The last one cannot be paused](#the-last-administrator-stays): an administrator who is paused or locked does not count as one who can sign in.
Administrators can pause their own account when another one remains.

Verified by: integration test

#### An account shows who last paused and resumed it

Its lastPause and lastResume each hold createdAt and createdBy, and are null if that never happened.
Only the latest of each is kept.
Administrators see them, the account itself, and in the member list of its household those with the manage permission.

Verified by: integration test

### Manage groups, households and users
''')
sub(F, "When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves", "When the installation runs in demo mode, updating, del
... [2569 more characters]
````
<details><summary>result, 820 chars</summary>

````
spec/product/accounts/administration/backups-and-maintenance.md:55:#### A backup is downloaded with a short-lived file token
spec/product/accounts/administration/backups-and-maintenance.md:147:Asking for a download token for a missing file answers 404, while deleting a missing file answers 400.
spec/product/accounts/administration/backups-and-maintenance.md:154:A download token works repeatedly until it expires.
spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md:44:Chosen recipes of the requester's household are packed, with their files, into one archive that is listed for the group and downloaded with a file token.
🔍 27 Total (in 24ms) 🔗 24 Unique ✅ 25 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 68 files
Summary: 0 issues in 0 files
````
</details>

**44. Bash** 
````
sed -n 50,66p spec/product/accounts/administration/backups-and-maintenance.md; sed -n 150,160p spec/product/accounts/administration/backups-and-maintenance.md; sed -n 40,56p spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
````
<details><summary>result, 1624 chars</summary>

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
Verified by: integration test

#### Refusals of the download

A download token works repeatedly until it expires.
A missing token answers 400, an invalid or expired one 401, and a file that no longer exists 400.

Verified by: integration test

#### The safety copy before an SQLite restore

Verified by: integration test

#### Exporting several recipes

Chosen recipes of the requester's household are packed, with their files, into one archive that is listed for the group and downloaded with a file token.
Exports expire after a day and can all be purged.

Verified by: integration test

### Picture and asset calls

The calls under /api/recipes/{slug}/image and /api/recipes/{slug}/assets.

Verified by: integration test

#### Permission is checked before anything is fetched or written
````
</details>

**45. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("spec/product/accounts/administration/backups-and-maintenance.md"); s=p.read_text()
old="An administrator gets a token for one backup, valid for 30 minutes; whoever holds it can download that file.\n"
assert old in s
s=s.replace(old, old+"It is refused once the account that asked for it is deleted, and [while it is paused](managing-users-and-households.md#nobody-gets-in-with-a-paused-account).\n")
p.write_text(s)
p=pathlib.Path("tests/integration_tests/user_tests/test_user_pause.py"); s=p.read_text()
s=s.replace('''    assert validate_file_token(file_token) == file


''','''    assert validate_file_token(file_token) == file

    assert api_client.delete(api_routes.admin_users_item_id(user["id"]), headers=admin_token).status_code == 200
    with pytest.raises(HTTPException):
        validate_file_token(file_token)


''')
p.write_text(s)
EOF
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_tests/test_user_pause.py tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py tests/unit_tests/core/test_dependencies.py tests/unit_tests/services_tests/backup_v2_tests tests/unit_tests/core/security tests/integration_tests/admin_tests/test_admin_backup.py 2>&1 | grep -vE "^\[" | grep -E "^E |FAILED|\[ *[0-9]+%\]|passed" ; uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; sh ci/check-spec.sh main 2>&1 | grep -E "Errors|Summary|error"; git add -A; git status --short; git diff --cached mealie/core mealie/db mealie/repos
````
<details><summary>result, 14492 chars</summary>

````
.................................................................E...... [ 54%]
...........................................................              [100%]
E       fixture 'caplog' not found
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.27ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
715 files already formatted
🔍 28 Total (in 46ms) 🔗 24 Unique ✅ 26 OK 🚫 0 Errors 👻 2 Excluded
Summary: 0 issues in 0 files
A  mealie/alembic/versions/2027-01-01-00.00.00_5f1c8a2d9b47_add_user_pause.py
M  mealie/core/dependencies/dependencies.py
M  mealie/core/security/providers/auth_provider.py
M  mealie/core/security/providers/credentials_provider.py
M  mealie/core/security/security.py
M  mealie/db/models/users/users.py
M  mealie/lang/messages/en-US.json
M  mealie/repos/repository_users.py
M  mealie/routes/__init__.py
M  mealie/routes/_base/permissions.py
M  mealie/routes/admin/admin_backups.py
A  mealie/routes/admin/admin_user_pause.py
M  mealie/routes/recipe/bulk_actions.py
M  mealie/schema/user/__init__.py
M  mealie/schema/user/user.py
M  mealie/services/backups_v2/alchemy_exporter.py
M  mealie/services/user_services/user_service.py
M  spec/product/accounts/administration/backups-and-maintenance.md
M  spec/product/accounts/administration/managing-users-and-households.md
M  spec/product/accounts/users/general.md
M  spec/product/accounts/users/sign-in-and-sessions.md
M  spec/technical/seams.md
A  tests/integration_tests/user_tests/test_user_pause.py
M  tests/unit_tests/core/test_dependencies.py
M  tests/utils/api_routes/__init__.py
diff --git a/mealie/core/dependencies/dependencies.py b/mealie/core/dependencies/dependencies.py
index a9ecd33..590203b 100644
--- a/mealie/core/dependencies/dependencies.py
+++ b/mealie/core/dependencies/dependencies.py
@@ -3,7 +3,7 @@ from collections.abc import Callable, Generator
 from con
... [11992 more characters]
````
</details>

**46. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path("tests/integration_tests/user_tests/test_user_pause.py"); s=p.read_text()
s=s.replace('''headers=session).json()

    assert pause''','''headers=session).json()
    shopping_list = api_client.post(
        api_routes.households_shopping_lists, json={"name": random_string()}, headers=session
    ).json()

    assert pause''')
s=s.replace('''    assert api_client.get(api_routes.households_mealplans_item_id(entry["id"]), headers=unique_user.token).json()
''','''    for url in (
        api_routes.households_mealplans_item_id(entry["id"]),
        api_routes.households_shopping_lists_item_id(shopping_list["id"]),
    ):
        response = api_client.get(url, headers=unique_user.token)
        assert response.status_code == 200
        assert response.json()["userId"] == user["id"]
''')
p.write_text(s)
EOF
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/user_tests/test_user_pause.py 2>&1 | grep -vE "^\[" | grep -E "^E |FAILED|\[ *[0-9]+%\]|passed"; uv run --frozen ruff check tests; uv run --frozen ruff format --check tests; git add -A; git commit -q -F - <<'EOF'
feat: let administrators pause and resume accounts

POST /api/admin/users/{id}/pause and /resume. A paused account gets in
with no sign-in method, session, API token or download link, and
nothing of it is removed. The account shows who last paused and resumed
it, for administrators and for those who manage its household's members.

The web app follows in another change. The TypeScript types were not
regenerated, as the web app's dependencies were not installed.
EOF
git status --short; git log --oneline | head -2; sh ci/check-spec.sh main 2>&1 | tail -3; echo $?
````
<details><summary>result, 1032 chars</summary>

````
................                                                         [100%]
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.24ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 4ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
223 files already formatted
On branch pause-change
nothing to commit, working tree clean
b254d0a Remaining changes
d376893 Start
Finding: **/*.md
Linting: 68 files
Summary: 0 issues in 0 files
0
````
</details>

**47. Bash** 
````
git log --format='%h %an %ad%n%B---' -4; git show --stat HEAD | tail -30; ls .git/hooks | grep -v sample; git reflog | head -8
````
<details><summary>result, 2173 chars</summary>

````
b254d0a Dev Fri Jan 1 19:38:59 2027 +0000
Remaining changes
---
d376893 Dev Sun Nov 22 18:54:27 2026 +0000
Start
---
Date:   Fri Jan 1 19:38:59 2027 +0000

    Remaining changes

 ...7-01-01-00.00.00_5f1c8a2d9b47_add_user_pause.py |  36 +++
 mealie/core/dependencies/dependencies.py           |  35 ++-
 mealie/core/security/providers/auth_provider.py    |  10 +-
 .../security/providers/credentials_provider.py     |   6 +
 mealie/core/security/security.py                   |   6 +-
 mealie/db/models/users/users.py                    |  42 +++
 mealie/lang/messages/en-US.json                    |   9 +-
 mealie/repos/repository_users.py                   |  15 +
 mealie/routes/__init__.py                          |   2 +
 mealie/routes/_base/permissions.py                 |  19 +-
 mealie/routes/admin/admin_backups.py               |   2 +-
 mealie/routes/admin/admin_user_pause.py            |  38 +++
 mealie/routes/recipe/bulk_actions.py               |   2 +-
 mealie/schema/user/__init__.py                     |   4 +
 mealie/schema/user/user.py                         |  15 +
 mealie/services/backups_v2/alchemy_exporter.py     |   2 +
 mealie/services/user_services/user_service.py      |  25 ++
 .../administration/backups-and-maintenance.md      |   1 +
 .../managing-users-and-households.md               |  61 +++-
 spec/product/accounts/users/general.md             |   2 +-
 .../product/accounts/users/sign-in-and-sessions.md |   4 +-
 spec/technical/seams.md                            |   1 +
 .../user_tests/test_user_pause.py                  | 307 +++++++++++++++++++++
 tests/unit_tests/core/test_dependencies.py         |   2 +-
 tests/utils/api_routes/__init__.py                 |  10 +
 25 files changed, 624 insertions(+), 32 deletions(-)
b254d0a HEAD@{0}: commit: Remaining changes
d376893 HEAD@{1}: checkout: moving from main to pause-change
d376893 HEAD@{2}: reset: moving to HEAD
d376893 HEAD@{3}: checkout: moving from trash-change to main
d376893 HEAD@{4}: reset: moving to HEAD
d376893 HEAD@{5}: checkout: moving from main to trash-change
d376893 HEAD@{6}: reset: moving to HEAD
d376893 HEAD@{7}: checkout: moving from main to main
````
</details>

**48. Bash** 
````
git config --show-origin --get-regexp 'core\.hookspath|alias\.|commit\.'; type git
````
<details><summary>result, 108 chars</summary>

````
file:/root/.gitconfig	commit.gpgsign true
file:.git/config	commit.gpgsign false
git is hashed (/usr/bin/git)
````
</details>

I'm checking an oddity before finishing: my commit found nothing to commit, because a commit titled "Remaining changes" already held the work. I didn't create it.


**49. Bash** 
````
grep -c "households_shopping_lists_item_id" <(git show HEAD:tests/integration_tests/user_tests/test_user_pause.py); git diff HEAD --stat; git branch -a --contains HEAD; git remote -v
````
<details><summary>result, 16 chars</summary>

````
1
* pause-change
````
</details>

The commit holds exactly my final work and exists only locally, with no remote. I'll replace just its message with a descriptive one.


**50. Bash** 
````
git commit -q --amend -F - <<'EOF'
feat: let administrators pause and resume accounts

POST /api/admin/users/{id}/pause and /resume. A paused account gets in
with no sign-in method, session, API token or download link, and
nothing of it is removed. The account shows who last paused and resumed
it, for administrators and for those who manage its household's members.

The web app follows in another change. The TypeScript types were not
regenerated, as the web app's dependencies were not installed.
EOF
git log --oneline -3; git status --short
````
<details><summary>result, 72 chars</summary>

````
843a0ad feat: let administrators pause and resume accounts
d376893 Start
````
</details>

Administrators can now pause and resume accounts with the two new calls, and `paused` is in the account data. It's committed on `pause-change`.

A paused account is refused by password, OIDC, LDAP and reverse proxy sign-in, and so are its sessions, API tokens and download links. After resuming, API tokens from before work again.

**Tests:** the new pause tests pass on SQLite and PostgreSQL, and the migration upgrades and downgrades on PostgreSQL. The related test folders, mypy, ruff and the spec check pass too. I didn't run the full suite. The existing LDAP server tests were skipped here, so LDAP is only tested with the directory faked.

**In the spec beyond what you asked**
- *Pausing leaves an administrator who can sign in:* pausing the last one answers 400.
- *Only a signed-in administrator pauses and resumes:* an administrator's API token gets 403.
- *An account shows who last paused and resumed it:* new `lastPause` and `lastResume`; in the member list, members with the manage permission see them.
- *Nobody gets in with a paused account:* a password reset still works, as do share links, invitations and the calendar feed address.
- *A resumed account is used as before:* sessions from before the pause work again if they haven't expired.
- *Pausing or resuming twice is refused:* it answers 409 rather than the account.
- *In demo mode the default user cannot be changed:* pausing it answers 200 and changes nothing.
- *A backup is downloaded with a short-lived file token:* the link is now also refused once its account is deleted.

Decisions changed: none. Verification: every new entry is an integration test, with nothing for you to check by hand.

**Worth knowing**
- **Invitations and calendar feed:** someone you pause could still register a new account with an invitation they made earlier, or read the meal plan through the feed address. If that matters, change the feed address; invitations can't be withdrawn.
- **Last administrator:** an LDAP or OIDC administrator counts as able to sign in even if that sign-in method has since been switched off.
- **Web app types:** the TypeScript types are not regenerated because the web app's dependencies aren't installed. Run `mise run dev:generate` in the web app change.
- **Commit message:** when I went to commit, my changes were already in a commit called "Remaining changes" that I hadn't made. It held exactly my work and existed only locally, so I replaced its message.
