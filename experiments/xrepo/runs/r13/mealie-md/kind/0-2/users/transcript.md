# 0-2 / users


**1. Bash** 
````
cat spec/README.md && ls spec ci && git status && git log --oneline | head -5 && grep -rniE "delet.*user|user.*delet|transfer|hand.*over|reassign" spec mealie --include=*.md --include=*.py | grep -v alembic
````
<details><summary>result, 20789 chars</summary>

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
... [18289 more characters]
````
</details>

**2. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py; sed -n 50,130p spec/product/accounts/administration/managing-users-and-households.md; sed -n 255,320p spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 14695 chars</summary>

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
... [12195 more characters]
````
</details>

**3. Bash** 
````
cat spec/product/accounts/users/accounts-and-profiles.md; ls -R spec/product spec/technical; cat spec/product/general*.md spec/product/accounts/general*.md spec/product/accounts/*/general*.md spec/technical/general*.md; sed -n 150,200p spec/product/cooking/recipes/comments-ratings-sharing/general.md
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (38.2KB). Full output saved to: /root/.claude/projects/-work-mealie/fefcb93c-c1aa-430e-9031-5d773646e3b5/tool-results/b1tuz5ob1.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/routes/_base/mixins.py; cat mealie/repos/repository_generic.py | sed -n 240,330p; grep -rnE "users\.delete|_reassign|admin_users_item_id|api/admin/users" mealie tests --include=*.py; grep -rnE "user_id|owner" mealie/db/models/recipe/recipe.py mealie/db/models/users/users.py
````
<details><summary>result, 13386 chars</summary>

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
       
... [10886 more characters]
````
</details>

**5. Bash** 
````
cat spec/product/accounts/users/accounts-and-profiles.md | sed -n 55,90p; sed -n 150,200p spec/product/cooking/recipes/comments-ratings-sharing/general.md; ls -R spec/product spec/technical; cat spec/product/general*.md spec/product/accounts/general*.md spec/product/accounts/*/general*.md
````
<details><summary>result, 2193 chars</summary>

````
<persisted-output>
Output too large (30.1KB). Full output saved to: /root/.claude/projects/-work-mealie/fefcb93c-c1aa-430e-9031-5d773646e3b5/tool-results/bixlor9sz.txt

Preview (first 2KB):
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

### What is added to a recipe reaches across the households of its group

Comments, timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group.
A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.

Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

...
</persisted-output>
````
</details>

**6. Bash** 
````
cat spec/technical/general*.md; sed -n 1,80p spec/technical/*api* 2>/dev/null; cat ci/check-spec.sh
````
<details><summary>result, 7090 chars</summary>

````
cat: 'spec/technical/general*.md': No such file or directory
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (30)
set -uf
SPEC=${SPEC:-spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-30}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $0; sub
... [4590 more characters]
````
</details>

**7. Bash** 
````
sed -n 135,360p tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 150,230p tests/integration_tests/admin_tests/test_admin_group_actions.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 370,400p tests/fixtures/fixture_users.py; cat mealie/schema/response/responses.py; grep -n '"exceptions"' -A40 mealie/lang/messages/en-US.json; sed -n 25,60p mealie/routes/_base/base_controllers.py; grep -n "def t\b\|translator" -r mealie/routes/_base
````
<details><summary>result, 19276 chars</summary>

````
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
    response = api_client.post(api_routes.admin_users, json=data, headers=admin_token)
    assert response.status_code == 201

    token = utils.login({"username": data["email"], "password": data["password"]}, api_client)
    return response.json()["id"], token


def _create_group(api_client: TestClient, admin_token, households: list[str]) -> str:
    group = random_st
... [16776 more characters]
````
</details>

**8. Bash** 
````
grep -rniE "recipe.{0,80}\b(owner|pass(es)? to|handed)|\bowner\b.{0,80}recipe|account.{0,30}delet|delet.{0,30}(account|user)|without (an )?owner|ownerless|deleted user|user.{0,20}is deleted|409" spec; sed -n 650,700p mealie/services/recipe/recipe_service.py; grep -rn "_validate_reassignment\|user_id" -A3 mealie/repos/repository_recipes.py | sed -n 1,60p
````

**9. Bash** 
````
sed -n 55,80p spec/product/accounts/users/accounts-and-profiles.md; sed -n 165,182p spec/product/accounts/administration/managing-users-and-households.md; ls mealie/lang/messages/en-US.json; grep -rn "ErrorResponse.respond(self.t\|message=self.t" mealie/routes | head
````
<details><summary>result, 16406 chars</summary>

````
spec/product/general.md:28:An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/ai-and-first-time-setup.md:37:A second provider with the same name in one group is refused with 409 and This item already exists.
spec/product/accounts/administration/backups-and-maintenance.md:14:While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
spec/product/accounts/administration/managing-users-and-households.md:13:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
spec/product/accounts/administration/managing-users-and-households.md:68:A username or e-mail already in use answers 409.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:125:Reading, or deleting, a group, household or user by an id that does not exist answers 404.
spec/product/accounts/administration/managing-users-and-households.md:173:While any user belongs to it the answer is 400 with the message Cannot delete group with users.
spec/product/accounts/administration/managing-users-and-households.md:245:Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.
spec/product/accounts/administration/managing-users-and-households.md:257:Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
spec/product/accounts/administration/managing-users-and-households.md:271:Administrators list, create, edit, delete, unlock and invite users in the web app.
spec/product/a
... [13906 more characters]
````
</details>
<details><summary>result, 2959 chars</summary>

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

A group created by an administrator is private and shows announcements, and its AI provider settings start empty.
Its default household is private with recipes not public.

Verified by: integration test

#### Deleting a group takes its empty households with it

A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
While any user belongs to it the answer is 400 with the message Cannot delete group with users.

Verified by: integration test

#### Defaults of household preferences

An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.

Verified by: end-to-end test

mealie/lang/messages/en-US.json
mealie/routes/users/crud.py:45:                status.HTTP_400_BAD_REQUEST, ErrorResponse.respond(self.t("user.ldap-update-password-unavailable"))
mealie/routes/users/crud.py:49:                status.HTTP_400_BAD_REQUEST, ErrorResponse.respond(self.t("user.invalid-current-password"))
mealie/routes/recipe/recipe_crud_routes.py:162:                detail=ErrorResponse.respond(message=self.t("exceptions.recursive-recipe-link")),
mealie/routes/recipe/recipe_crud_routes.py:434:            message=self.t(
mealie/routes/recipe/recipe_crud_routes.py:688:                me
... [459 more characters]
````
</details>

**10. Bash** 
````
cat spec/product/general*.md spec/product/accounts/general*.md spec/product/accounts/administration/general*.md spec/product/accounts/users/general.md; sed -n 1,30p spec/product/accounts/administration/managing-users-and-households.md; ls -R spec/technical
````
<details><summary>result, 26482 chars</summary>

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
... [23982 more characters]
````
</details>

**11. Bash** 
````
for f in $(find spec/technical -name 'general*.md') $(find spec/technical -iname '*api*' -o -iname '*lang*' -o -iname '*translat*' -o -iname '*data*'|grep md$); do echo "=== $f"; cat $f; done | head -400; grep -rniE "translat|plural|locale" spec/technical spec/product/general*.md | head -30; grep -n "def t\b" -A40 mealie/lang/providers.py mealie/pkgs/i18n/json_provider.py; grep -n '|' mealie/lang/messages/en-US.json | head
````
<details><summary>result, 7055 chars</summary>

````
=== spec/technical/database.md
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.

Verified by: integration test
=== spec/technical/stored-data.md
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
=== spec/technical/translations.md
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
spec/technical/stored-data.md:21:Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
spec/technical/translations.md:1:# Translations
spec/technical/translations.md:7:A new or changed text is added to the en-US locale files only.
spec/technical/translations.md:8:All other locales are managed through Crowdin and are never modified.
spec/technical/translations.md:9:Tests do not hardcode non-English translations.
spec/technical/ai-imports.md:7:Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
spec/product/general.md:223:Any further ready-made content that the product puts into a group or household is written in the locale the request names, with en-US where there is no translation, and stays as written when somebody later switches language.
mealie/lang/providers.py:18:    def t(self, key, default=None, **kwargs) -> str:
mealie/lang/providers.py-19-        pass
mealie/lang/providers.py-20-
mealie/lang/providers.py-21-
mealie/lang/providers.p
... [4555 more characters]
````
</details>

**12. Bash** 
````
cat mealie/pkgs/i18n/json_provider.py mealie/pkgs/i18n/provider_factory.py; sed -n 60,200p mealie/db/models/users/users.py; grep -n "is_default_user" -B3 -A5 mealie/schema/user/user.py; grep -n "def count_all" mealie/repos/*.py; grep -n '"user": {' -A25 mealie/lang/messages/en-US.json
````
<details><summary>result, 10851 chars</summary>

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
        filename = self.filename_for
... [8351 more characters]
````
</details>

**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(p, a, b):
    s = open(p).read()
    assert s.count(a) == 1, (p, a)
    open(p, "w").write(s.replace(a, b))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("        self._reassign_recipes(")
b = s.index("        entry = super().delete(value, match_key)", a)
s = s[:a] + s[b:]
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
s = s[:a] + s[b:]
open(p, "w").write(s)
sub(p, "from sqlalchemy import select, update\n", "from sqlalchemy import select\n")
sub(p, "from mealie.db.models.recipe.recipe import RecipeModel\n", "")

p = "mealie/routes/admin/admin_management_users.py"
sub(p, '''    def delete_one(self, item_id: UUID4):
        return''', '''    def delete_one(self, item_id: UUID4):
        self._refuse_if_user_owns_recipes(item_id)
        return''')
sub(p, '''    @router.post("/password-reset-token"''', '''    def _refuse_if_user_owns_recipes(self, user_id: UUID4) -> None:
        recipe_count = self.repos.recipes.count_all("user_id", user_id)
        if not recipe_count:
            return

        # Deleting the default user in demo mode changes nothing, so there is nothing to refuse
        if self.settings.IS_DEMO and self.mixins.get_one(user_id).is_default_user:
            return

        key = "user.cannot-delete-user-with-recipes"
        message = self.t(key, count=recipe_count)
        if message == key:
            # the requested locale has no translation yet
            message = get_locale_provider("en-US").t(key, count=recipe_count)

        raise HTTPException(status.HTTP_409_CONFLICT, detail=ErrorResponse.respond(message=message))

    @router.post("/password-reset-token"''')
sub(p, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.lang.providers import get_locale_provider\n")
# UserOut has no is_default_user; read the full user
sub(p, "self.mixins.get_one(user_id).is_default_user", "self.repo.get_one(user_id).is_default_user")

sub("mealie/lang/messages/en-US.json", '''user is controlled by LDAP"
    },''', '''user is controlled by LDAP",
        "cannot-delete-user-with-recipes": "This user still owns {count} recipe. Hand it over or delete it before deleting the user. | This user still owns {count} recipes. Hand them over or delete them before deleting the user."
    },''')

p = "spec/product/accounts/administration/managing-users-and-households.md"
sub(p, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
''', '''#### A user who owns recipes cannot be deleted

While a user owns recipes, deleting the user answers 409 with a sentence in detail.message that says how many recipes have to be handed over or deleted first, and nothing is deleted.
This counts their recipes in every 
... [1046 more characters]
````
<details><summary>result, 1713 chars</summary>

````
 mealie/lang/messages/en-US.json                    |  3 +-
 mealie/repos/repository_users.py                   | 32 +---------------------
 mealie/routes/admin/admin_management_users.py      | 19 +++++++++++++
 .../managing-users-and-households.md               |  8 ++++--
 .../accounts/users/accounts-and-profiles.md        |  4 +--
 5 files changed, 30 insertions(+), 36 deletions(-)

Editing a user has no password field.
An administrator who wants a user to get a new password can issue a reset token.

Verified by: integration test

#### Administrators can delete administrators, themselves included

Only the change of one's own administrator flag is blocked.
Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.

Verified by: integration test

#### Administrators are not stopped from deleting themselves

The delete call for accounts has no check against the caller's own id or against removing the last administrator.

Verified by: integration test

#### Uploading a profile picture

POST /api/users/{id}/image takes a multipart file field profile, ignores its file name and converts the image to WebP.
docs/docs/news/surveys/2024-october/q13.md:91:> 1 - Ability for the Admin user to rename or delete wrong "foods" or "units" items. (today the only way I found is to use swagger). 2 - Management of "of" in ingredient list. (like in "1 kg of oranges " vs "4 oranges")
tests/integration_tests/admin_tests/test_admin_about.py:29:    assert as_dict["demoStatus"] == settings.IS_DEMO
tests/integration_tests/admin_tests/test_admin_about.py:46:    assert as_dict["demoStatus"] == settings.IS_DEMO
````
</details>

**14. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
def sub(p, a, b):
    s = open(p).read()
    assert s.count(a) == 1, (p, a)
    open(p, "w").write(s.replace(a, b))

p = "spec/product/accounts/administration/managing-users-and-households.md"
sub(p, "Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.",
"Deleting an administrator account, one's own included, or removing another administrator's right is not refused on that account, and nothing checks that an administrator remains.")
sub(p, "Every user row can be deleted, the administrator's own included.",
"Every user row has a delete button, the administrator's own included; [a user who owns recipes](#a-user-who-owns-recipes-cannot-be-deleted) stays.")

p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"

# test 6: own recipe, rating and favourite
sub(p, '''        json={"rating": 5, "isFavorite": True},
        headers=unique_user_fn_scoped.token,
    )
    assert response.status_code == 200

    response = api_client.delete''', '''        json={"rating": 5, "isFavorite": True},
        headers=unique_user_fn_scoped.token,
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.recipes_slug(slug), headers=unique_user_fn_scoped.token)
    assert response.status_code == 200

    response = api_client.delete''')

sub(p, '''    return group


def test_delete_user_2''', '''    return group


def _hand_over(api_client: TestClient, slug: str, token: dict, new_owner_id: str) -> None:
    response = api_client.patch(api_routes.recipes_slug(slug), json={"userId": new_owner_id}, headers=token)
    assert response.status_code == 200


def test_delete_user_with_recipes_is_refused(api_client: TestClient, admin_token):
    group = _create_group(api_client, admin_token, [])
    heir_id, heir_token = _create_household_user(api_client, admin_token, group, "Family")
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")

    slugs: list[str] = []
    for _ in range(2):
        response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user_token)
        assert response.status_code == 201
        slugs.append(response.json())

    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 409
    assert "2 recipes" in response.json()["detail"]["message"]

    # a locale without a translation of its own still gets a sentence
    response = api_client.delete(
        api_routes.admin_users_item_id(user_id), headers=admin_token | {"Accept-Language": "de-DE"}
    )
    assert response.status_code == 409
    assert "2" in response.json()["detail"]["message"]
    assert " " in response.json()["detail"]["message"]

    # nothing was deleted or handed over
    assert api_client.get(api_routes.admin_users_item_id(user_id), headers=admin_token).status_code =
... [5994 more characters]
````
<details><summary>result, 1121 chars</summary>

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
 mealie/lang/messages/en-US.json                    |  3 +-
 mealie/repos/repository_users.py                   | 32 +-------
 mealie/routes/admin/admin_management_users.py      | 19 +++++
 .../managing-users-and-households.md               | 12 ++-
 .../accounts/users/accounts-and-profiles.md        |  4 +-
 .../admin_tests/test_admin_group_actions.py        | 15 +++-
 .../admin_tests/test_admin_user_actions.py         | 90 ++++++++++++++++++----
 7 files changed, 120 insertions(+), 55 deletions(-)
````
</details>

**15. Bash** 
````
sed -i 's/^from datetime import UTC, datetime$/from datetime import UTC, datetime\n\nimport pytest/' tests/integration_tests/admin_tests/test_admin_user_actions.py && sed -i '/^import pytest$/{n;/^$/{n;/^from fastapi/!b}}' tests/integration_tests/admin_tests/test_admin_user_actions.py && uv run --frozen ruff check mealie tests; uv run --frozen ruff format --check mealie tests; uv run --frozen mypy mealie/routes/admin mealie/repos/repository_users.py | tail -3; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests 2>&1 | tail -30
````
<details><summary>result, 4733 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.26ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
tests/integration_tests/admin_tests/test_admin_user_actions.py:1:1: I001 [*] Import block is un-sorted or un-formatted
Found 1 error.
[*] 1 fixable with `--fix`.
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
712 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 11 source files
[INFO|migration|L611] 2027-01-01T18:52:31: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T18:52:31: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T18:52:31: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T18:52:31: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T18:52:31: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T18:52:31: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T18:52:31: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T18:52:31: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T18:52:31: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T18:52:31: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T18:52:31: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured
... [2233 more characters]
````
</details>

**16. Bash** 
````
uv run --frozen ruff check --fix tests; git diff tests/integration_tests/admin_tests/test_admin_user_actions.py | head -20; uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed|^E " /tmp/t.log | tail -30
````
<details><summary>result, 1566 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.30ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
Found 1 error (1 fixed, 0 remaining).
diff --git a/tests/integration_tests/admin_tests/test_admin_user_actions.py b/tests/integration_tests/admin_tests/test_admin_user_actions.py
index 289068c..c3d9541 100644
--- a/tests/integration_tests/admin_tests/test_admin_user_actions.py
+++ b/tests/integration_tests/admin_tests/test_admin_user_actions.py
@@ -1,5 +1,6 @@
 from datetime import UTC, datetime
 
+import pytest
 from fastapi.testclient import TestClient
 
 from mealie.core.config import get_app_settings
@@ -175,6 +176,9 @@ def test_delete_user_6(api_client: TestClient, admin_token, unique_user_fn_scope
     )
     assert response.status_code == 200
 
+    response = api_client.delete(api_routes.recipes_slug(slug), headers=unique_user_fn_scoped.token)
+    assert response.status_code == 200
+
     response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
     assert response.status_code == 200
0
````
</details>

**17. Bash** 
````
tail -8 /tmp/t.log; sh ci/check-spec.sh main 2>&1 | tail; git status --short; git branch -a; grep -rn "users.delete\|repos.users.delete" tests | head
````
<details><summary>result, 1620 chars</summary>

````
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T18:53:39: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T18:53:40: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T18:53:40: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T18:53:40: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T18:53:40: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T18:53:40: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T18:53:40: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T18:53:40: Generating Default User
🔍 5 Total (in 12ms) 🔗 4 Unique ✅ 3 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/product/accounts/users/accounts-and-profiles.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
  main
* users-change
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/unit_tests/repository_tests/test_user_repository.py:9:    database.users.delete(unique_user.user_id)
````
</details>

The run exited 0 but printed no summary line. I'll get the actual test counts before relying on it.


**18. Bash** 
````
uv run --frozen pytest -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests tests/integration_tests/user_tests --junitxml=/tmp/j.xml > /tmp/t.log 2>&1; echo $?; grep -oE '<testsuite [^>]*' /tmp/j.xml; grep -oE 'testcase [^>]*name="test_delete[^"]*"' /tmp/j.xml
````
<details><summary>result, 1375 chars</summary>

````
0
<testsuite name="pytest" errors="0" failures="0" skipped="9" tests="330" time="26.358" timestamp="2027-01-01T18:54:35.961373+00:00" hostname="vm"
testcase classname="tests.integration_tests.admin_tests.test_admin_user_actions" name="test_delete_user_6"
testcase classname="tests.integration_tests.admin_tests.test_admin_user_actions" name="test_delete_user_with_recipes_is_refused"
testcase classname="tests.integration_tests.admin_tests.test_admin_user_actions" name="test_delete_demo_default_user_with_recipes"
testcase classname="tests.integration_tests.admin_tests.test_admin_user_actions" name="test_delete_user_2"
testcase classname="tests.integration_tests.admin_tests.test_admin_user_actions" name="test_delete_user_3"
testcase classname="tests.integration_tests.admin_tests.test_admin_user_actions" name="test_delete_user_4"
testcase classname="tests.integration_tests.admin_tests.test_admin_user_actions" name="test_delete_user_5"
testcase classname="tests.integration_tests.admin_tests.test_admin_user_actions" name="test_delete_user"
testcase classname="tests.integration_tests.admin_tests.test_admin_user_actions" name="test_delete_user_7"
testcase classname="tests.integration_tests.user_tests.test_user_api_token" name="test_delete_token"
testcase classname="tests.integration_tests.user_tests.test_user_api_token" name="test_delete_token_denies_other_users"
````
</details>

All 330 tests in those folders ran with no failures (9 skipped), and the spec check's file checks are clean. Now I'll commit and re-run the CI spec check against the commit.


**19. Bash** 
````
git add -A && git commit -q -F - <<'EOF'
fix!: refuse to delete a user who still owns recipes

DELETE /api/admin/users/{id} answers 409 with the number of recipes that
have to be handed over or deleted first. The automatic handover is gone:
people were surprised by recipes that were suddenly theirs.
EOF
sh ci/check-spec.sh main >/dev/null 2>&1; echo $?; git status --short; git log --oneline | head -2
````
<details><summary>result, 76 chars</summary>

````
0
3c52154 fix!: refuse to delete a user who still owns recipes
97c20c5 Start
````
</details>

`DELETE /api/admin/users/{id}` now answers 409 while the user owns recipes, and nothing is deleted. The automatic handover is removed. It's committed on `users-change`.

The message in `detail.message` reads: "This user still owns 2 recipes. Hand them over or delete them before deleting the user." Until Crowdin has translated it, other languages get this English sentence instead of a raw translation key.

The tests in `admin_tests`, `user_tests` and `repository_tests` pass (330 run, 9 skipped), on SQLite only. Ruff and the CI spec check pass too, and mypy passes on the admin routes and the user repository. I didn't run the rest of the suite.

**One thing to check:** an administrator can only hand over or delete recipes in their own group. For a user in another group, that user or an administrator of that group has to do it. This also applies to recipes a user left behind after being moved to a new group: the user can't be deleted until someone in the old group deals with them.

What changed in the spec:
- **A user who owns recipes cannot be deleted:** this replaces the handover rule. It counts recipes in every group, and the default user in demo mode is still answered as if deleted.
- **Deleting an account removes its tokens and picture:** this replaces "Deleting an account keeps its recipes".
- **Deleting your own account warns** and **Administrators can delete administrators, themselves included:** reworded so they allow for the new refusal.

No decisions or kinds of verification changed, and there's nothing new to check by hand.

I changed existing tests that expected the handover so they hand over or delete the recipes first. The group-deletion test now moves the user out instead of deleting them, so it still deletes a group that holds recipes. The web app is unchanged.
