# 0-1 / users


**1. Bash** 
````
cat spec/README.md && ls spec spec/* && git status && git log --oneline | head -5
````
<details><summary>result, 10324 chars</summary>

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
- Before you start, read every file of this folder in full, also those on other parts of the product. Above all you need:
  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
  - in `technical/`, every `general*.md`, and every other file that your change could touch. Its subjects are others than those of `product/`: a new list on a page may touch the files on stored data, on queries and on the web app. Constraints bind you even if the request doesn't mention them;
  - the goals of the other parts of the product too, since a change
... [7824 more characters]
````
</details>

**2. Bash** 
````
cat spec/product/general*.md spec/product/accounts/*.md; ls spec/product/*
````
<details><summary>result, 19641 chars</summary>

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
... [17141 more characters]
````
</details>

**3. Bash** 
````
cat spec/product/cooking/*.md
````
<details><summary>result, 13146 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

## Rules

### Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

Verified by: integration test

### Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

Verified by: end-to-end test

### A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

Verified by: integration test

### Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

Verified by: integration test

### A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

Verified by: integration test

### Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

Verified by: integration test

### Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

Verified by: end-to-end test

### Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

Verified by: end-to-end test

### Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetc
... [10646 more characters]
````
</details>

**4. Bash** 
````
cat spec/technical/*.md; ls spec/*.md; cat ci/check-spec.sh
````
<details><summary>result, 12575 chars</summary>

````
# AI imports

## Decisions

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
The workflow never saves: its caller does.
Video addresses that are scraped outside the AI import have their own path.

Why: One job per request keeps small models usable.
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
# Requests and messages sent out

## Decisions

### A message is never sent with an empty body

An empty message body is replaced before sending with the word generic.

Why: The notification library does not send a message without a body.

### A blocked action target is reported before the answer

The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.

Why: A target blocked in the background would be dropped without the person ever seeing it.

### The checked address is the one connected to

The request goes only to the addresses that were checked.

Why: Resolving a second time could let a host switch to an internal address after it passed the check.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quo
... [10075 more characters]
````
</details>

**5. Bash** 
````
cat spec/product/accounts/users/*.md spec/product/accounts/administration/*.md
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (86.1KB). Full output saved to: /root/.claude/projects/-work-mealie/8a4fed4c-ceb3-45a6-8509-8a8af27b5bc5/tool-results/bwcgzvvni.txt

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

**6. Bash** 
````
cat spec/product/cooking/recipes/*.md spec/product/cooking/households/*.md spec/product/cooking/meal-plan/*.md spec/product/cooking/shopping-lists/*.md spec/product/cooking/public-access/*.md spec/product/cooking/foods-units-labels/*.md | head -700
````
<details><summary>result, 26616 chars</summary>

````
# Rules for everything about recipes

## Goals

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

## Rules

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

Verified by: integration test

### An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

Verified by: integration test

### What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

Verified by: integration test

### A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

Verified by: integration test

### A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

Verified by: integration test

### Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their menu full of cookbooks they never set up.

Verified by: end-to-end test

### Remarks from the source become notes, not comments

A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments.
Strangers' words appeared under the importer's name.

Verified by: integration test

### Section headings stay headings

A way of importing added from now on keeps ingredients and steps in the source's order and puts each sec
... [24116 more characters]
````
</details>

**7. Bash** 
````
cat mealie/routes/admin/admin_management_users.py; grep -rniE "delete.*user|user.*delet|transfer|reassign|hand(ed|ing)? ?over|new_owner|inherit.*recipe" mealie --include=*.py | grep -v "lang/messages\|alembic" ; grep -rniE "admin/users|delete_user|admin_users" tests --include=*.py | head -40
````
<details><summary>result, 13289 chars</summary>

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
... [10789 more characters]
````
</details>

**8. Bash** 
````
grep -rn -iE "delet|hand|reassign|pass(es|ed)? (to|on)|owner" spec/product spec/technical glossary.md spec/glossary.md 2>/dev/null | grep -iE "user|account|recipe|owner|hand over|person" 
````
<details><summary>result, 2153 chars</summary>

````
<persisted-output>
Output too large (50KB). Full output saved to: /root/.claude/projects/-work-mealie/8a4fed4c-ceb3-45a6-8509-8a8af27b5bc5/tool-results/bcpwxm5n7.txt

Preview (first 2KB):
spec/product/general.md:60:Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
spec/product/general.md:62:A person who names one thing and deletes it needs no confirm.
spec/product/general.md:68:Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.
spec/product/general.md:116:When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404.
spec/product/general.md:123:When a person deletes something, what other people wrote stays and can still be read in the same place.
spec/product/general.md:194:A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.
spec/product/accounts/administration/general.md:41:### Deleting from a list asks first
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/scheduled-tasks.md:18:#### A daily task deletes what has expired
spec/product/accounts/administration/scheduled-tasks.md:20:Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
spec/product/accounts/administration/backups-and-maintenance.md:28:A maintenance action added from now on that cannot handle a file carries on with the rest and names each such file, as a path relative to the data directory, in failed.
spec/product/accounts/administration/backups-and-maintenance.md:47:#### Administrators list, upload and delete backups
...
</persisted-output>
````
</details>

**9. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/_base/mixins.py; cat tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 150,230p tests/integration_tests/admin_tests/test_admin_group_actions.py
````
<details><summary>result, 25358 chars</summary>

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
... [22858 more characters]
````
</details>

**10. Bash** 
````
cat mealie/db/models/users/users.py; grep -rn "ForeignKey(\"users.id\"\|ForeignKey('users.id'" mealie/db/models; grep -rn "users\.delete\|\.users\.delete\|delete_one" mealie --include=*.py | grep -i user; grep -rn '"exceptions"' -A30 mealie/lang/messages/en-US.json; grep -rn "user_id" mealie/db/models/recipe/recipe.py; grep -rn "def _validate_reassignment" -A50 mealie/services/recipe/recipe_service.py
````
<details><summary>result, 16136 chars</summary>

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
... [13636 more characters]
````
</details>

**11. Bash** 
````
ls spec/product/accounts/*/ ; grep -rn -iE "delet(e|es|ed|ing|ion)[^.]*(user|account)|(user|account)[^.]*delet|hand(s|ed)? (over|on)|owner|recipes (pass|go)|creator" spec/
````
<details><summary>result, 20863 chars</summary>

````
spec/product/accounts/administration/:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

spec/product/accounts/users/:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md
spec/README.md:7:| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
spec/README.md:8:| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
spec/README.md:9:| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
spec/README.md:20:A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.
spec/README.md:35:- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
spec/README.md:56:- For a new entry, whoever builds chooses the kind, unless the owner named one, and tells the owner about every manual check.
spec/README.md:57:- For an entry that stands here already, whoever builds may only change to a kind that would notice at least the same faults, and tells the owner. Before anything weaker, a kind left out, or a change to a manual check, ask the owner.
spec/README.md:66:- **The code moved first:** write down what changed, as the right kind of entry. But code is no proof of what was meant: where it breaks a rule or constraint that stands here and no commit message says that it goes, change neither, and ask the owner.
spec/README.md:67:- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and ask the owner.
spec/README.md:68:- Questions to the owner go into `open.md` beside this file: a heading that names the entry, what it says, what the code does, and what each answer would mean, in a few lines without code. Only what this change raises and only what blocks it. CI stays red while the file exists. The owner answers in it; then carry the answers out and delete it.
spec/README.md:78:4. **Entries from elsewhere.** List the headings of all files, read each entry that could apply to the new code, and check the code against it. Do 
... [18363 more characters]
````
</details>

**12. Bash** 
````
cat spec/product/accounts/administration/general.md; cat mealie/routes/_base/base_controllers.py; grep -n "DEMO" -r mealie/repos/repository_users.py; cat mealie/lang/providers.py | head -40; grep -rn "ErrorResponse.respond(message=self.t\|self.t(\"exceptions\|\.t(\"[a-z-]*\", count" mealie | head; grep -rn "count" mealie/pkgs/i18n/*.py | head -20; grep -n "{count}" mealie/lang/messages/en-US.json
````
<details><summary>result, 11713 chars</summary>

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
from abc import ABC
from logging import Logger

from fastapi import Depends, HTTPException
from pydantic import UUID4, ConfigDict
from sqlalch
... [9213 more characters]
````
</details>

I'm reading the spec and the deletion code. Two spec entries describe the automatic handing over. Next I'll check the plural handling and who can hand over a recipe, then make the change.


**13. Bash** 
````
cat mealie/pkgs/i18n/json_provider.py mealie/core/exceptions.py; grep -n "def can_update\|def can_delete\|def _can\|def can_lock" -B2 -A30 mealie/services/recipe/recipe_service.py | head -90; sed -n 720,800p mealie/services/recipe/recipe_service.py; cat spec/product/accounts/users/accounts-and-profiles.md | sed -n 55,130p; sed -n 70,92p spec/product/accounts/administration/managing-users-and-households.md; sed -n 155,200p spec/product/cooking/recipes/comments-ratings-sharing/general.md
````
<details><summary>result, 17050 chars</summary>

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
    This e
... [14550 more characters]
````
</details>

**14. Bash** 
````
sed -n 40,140p mealie/lang/providers.py; cat mealie/pkgs/i18n/provider_factory.py; grep -c mealplan-entries-copied mealie/lang/messages/de-DE.json mealie/lang/messages/fr-FR.json
````
<details><summary>result, 1862 chars</summary>

````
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
        # locale usually comes straight from the Accept-Language header, so it must never
        # reach the filesystem or the cache key unless it names a bundled translation file
        if locale not in self.supported_locales:
            locale = self.fallback_locale

        if locale not in self._store:
            self._store[locale] = self._load(locale)

        return self._store[locale]
mealie/lang/messages/de-DE.json:0
mealie/lang/messages/fr-FR.json:0
````
</details>

**15. Bash** 
````
python3 - <<'EOF'
import re
def sub(p, old, new, n=1):
    s = open(p).read()
    assert s.count(old) == n, (p, old, s.count(old))
    open(p, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("        self._reassign_recipes(")
b = s.index("        entry = super().delete(value, match_key)")
s = s[:a] + '''        recipe_count = self._count_recipes(self._query_one(value, match_key).id)
        if recipe_count:
            raise UserOwnsRecipes(recipe_count)

''' + s[b:]
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
s = s[:a] + '''    def _count_recipes(self, user_id: UUID4) -> int:
        """Counts the recipes of the user in every group, including groups the user has since left"""
        stmt = select(func.count()).select_from(RecipeModel).where(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
s = s.replace("from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
s = s.replace("from mealie.core.config import get_app_settings\n", "from mealie.core.config import get_app_settings\nfrom mealie.core.exceptions import UserOwnsRecipes\n")
open(p, "w").write(s)

sub("mealie/core/exceptions.py", '''class OpenAIServiceError(Exception):''', '''class UserOwnsRecipes(Exception):
    """
    This exception is raised when a user can't be deleted because they still own recipes.
    """

    def __init__(self, recipe_count: int):
        self.recipe_count = recipe_count
        super().__init__(f"User still owns {recipe_count} recipe(s)")


class OpenAIServiceError(Exception):''')

p = "mealie/routes/admin/admin_management_users.py"
sub(p, '''        return self.mixins.delete_one(item_id)''', '''        try:
            return self.repo.delete(item_id)
        except UserOwnsRecipes as e:
            message = self.t("exceptions.user-owns-recipes", count=e.recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message)) from e
        except Exception as ex:
            self.mixins.handle_exception(ex)''')
sub(p, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.core.exceptions import UserOwnsRecipes\n")

sub("mealie/lang/messages/en-US.json", '''"email-conflict-error": "This email is already in use"
''', '''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe. Hand it over or delete it before deleting the user. | This user still owns {count} recipes. Hand them over or delete them before deleting the user."
''')

p = "spec/product/accounts/administration/managing-users-and-households.md"
sub(p, '''#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest acc
... [1305 more characters]
````
<details><summary>result, 3306 chars</summary>

````
238-Editing a user has no password field.
239-An administrator who wants a user to get a new password can issue a reset token.
240-
241-Verified by: integration test
242-
243-#### Administrators can delete administrators, themselves included
244-
245-Only the change of one's own administrator flag is blocked.
246:Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.
247-
248-Verified by: integration test
249-
250-#### Unlocking reports how many accounts were opened
251-
252-POST /api/admin/users/unlock answers with the number of accounts it unlocked, which can be 0. force is false by default, so only accounts whose lockout time has passed are opened.
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/unit_tests/repository_tests/test_user_repository.py:9:    database.users.delete(unique_user.user_id)
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
- Put one instruction in each sentence.
- Do not use idioms, metaphors, or hedging.
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
- Write comments that document what the code does only when the code is not self-documenting.

The goal is text that each reviewer can understand in one read.

### UI Text
New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.

- Write what a person wo
... [806 more characters]
````
</details>

Two places in the test code call the repository delete directly, so I'm checking them. I'm also rewording the admin-deletion entry, which now says more than is true.


**16. Bash** 
````
sed -i '246s/.*/Deleting an administrator account, one'"'"'s own included, or removing another administrator'"'"'s right is not refused for the sake of keeping one: nothing checks that an administrator remains./' spec/product/accounts/administration/managing-users-and-households.md && sed -n 370,400p tests/fixtures/fixture_users.py; cat tests/unit_tests/repository_tests/test_user_repository.py; grep -rn "isolated_user\b\|def unfiltered" tests/fixtures/*.py | head; grep -rln "fixture_users\|delete" tests/e2e 2>/dev/null | head
python3 - <<'EOF'
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()
s = s[:s.index("def test_delete_user_hands_recipes_to_household_member(")]
s += '''def _create_recipe(api_client: TestClient, token: dict) -> str:
    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=token)
    assert response.status_code == 201
    return response.json()


def _refusal(count: int) -> str:
    noun, pronoun = ("recipe", "it") if count == 1 else ("recipes", "them")
    return (
        f"This user still owns {count} {noun}. Hand {pronoun} over or delete {pronoun} before deleting the user."
    )


@pytest.mark.parametrize("recipe_count", [1, 2])
def test_delete_user_with_recipes_is_refused(api_client: TestClient, admin_token, recipe_count: int):
    group = _create_group(api_client, admin_token, [])
    _, other_token = _create_household_user(api_client, admin_token, group, "Family", admin=True)
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")
    slugs = [_create_recipe(api_client, user_token) for _ in range(recipe_count)]
    response = api_client.post(
        api_routes.households_shopping_lists, json={"name": random_string()}, headers=user_token
    )
    assert response.status_code == 201
    list_id = response.json()["id"]

    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 409
    assert response.json()["detail"]["message"] == _refusal(recipe_count)

    # nothing is deleted or handed over
    assert api_client.get(api_routes.users_self, headers=user_token).status_code == 200
    response = api_client.get(api_routes.households_shopping_lists_item_id(list_id), headers=user_token)
    assert response.status_code == 200
    assert PrivateUser.get_directory(user_id).joinpath("profile.webp").exists()
    for slug in slugs:
        response = api_client.get(api_routes.recipes_slug(slug), headers=other_token)
        assert response.status_code == 200
        assert response.json()["userId"] == user_id


def test_delete_user_after_handing_over_and_deleting_recipes(api_client: TestClient, admin_token):
    group = _create_group(api_client, admin_token, [])
    other_id, other_token = _create_household_user(api_client, admin_token, group, "Family", admin=True)
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")

... [3613 more characters]
````
<details><summary>result, 1403 chars</summary>

````
    form_data = {"username": create_data["email"], "password": "useruser"}
    return utils.login(form_data, api_client)


@fixture(scope="module")
def ldap_user():
    # Create an LDAP user directly instead of using TestClient since we don't have
    # a LDAP service set up
    with session_context() as session:
        db = get_repositories(session, group_id=None, household_id=None)
        user = db.users.create(
            {
                "username": utils.random_string(10),
                "password": "LDAP",
                "full_name": utils.random_string(10),
                "email": utils.random_string(10),
                "admin": False,
                "auth_method": AuthMethod.LDAP,
            }
        )
    yield user
    with session_context() as session:
        db = get_repositories(session, group_id=None, household_id=None)
        db.users.delete(user.id)
from mealie.schema.user import PrivateUser
from tests.utils.fixture_schemas import TestUser


def test_user_directory_deleted_on_delete(unique_user: TestUser) -> None:
    database = unique_user.repos
    user_dir = PrivateUser.get_directory(unique_user.user_id)
    assert user_dir.exists()
    database.users.delete(unique_user.user_id)
    assert not user_dir.exists()
tests/fixtures/fixture_database.py:20:def unfiltered_database(session: Session) -> Generator[AllRepositories]:
tests/e2e/recipe-card.spec.ts
````
</details>

**17. Bash** 
````
python3 - <<'EOF'
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()
a = s.index("def test_delete_user_with_rated_and_favorited_recipe(")
b = s.index("def _create_household_user(")
body = s[a:b]
doc = body[body.index('    """'):body.index('    response = api_client.post(api_routes.recipes,')]
s = s[:a] + '''def test_delete_user_with_rated_and_favorited_recipe(api_client: TestClient, admin_token):
''' + doc + '''    group = _create_group(api_client, admin_token, [])
    _, other_token = _create_household_user(api_client, admin_token, group, "Family")
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")
    slug = _create_recipe(api_client, other_token)

    response = api_client.post(
        api_routes.users_id_ratings_slug(user_id, slug),
        json={"rating": 5, "isFavorite": True},
        headers=user_token,
    )
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
    assert response.status_code == 200


''' + s[b:]
open(p, "w").write(s)

p = "tests/integration_tests/admin_tests/test_admin_group_actions.py"
s = open(p).read()
old = '''    assert response.status_code == 201

    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)'''
assert s.count(old) == 1
s = s.replace(old, '''    assert response.status_code == 201

    # a user who owns recipes can't be deleted
    response = api_client.delete(api_routes.recipes_slug(response.json()), headers=user.token)
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)''')
open(p, "w").write(s)
EOF
grep -n -iE "delete|admin/users" tests/e2e/recipe-card.spec.ts; grep -rn "ldap_user" tests --include=*.py | head
uv run --frozen ruff format mealie tests/integration_tests/admin_tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie/repos/repository_users.py mealie/routes/admin/admin_management_users.py mealie/core/exceptions.py
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests/repository_tests tests/integration_tests/user_group_tests 2>&1 | tail -20; sh ci/check-spec.sh main; git status
````
<details><summary>result, 4182 chars</summary>

````
41:            await page.request.delete(`/api/recipes/${await untagged.json()}`);
42:            await page.request.delete(`/api/recipes/${taggedSlug}`);
tests/fixtures/fixture_users.py:375:def ldap_user():
tests/integration_tests/user_tests/test_user_password_services.py:70:def test_password_reset_ldap(ldap_user: PrivateUser, casing: str):
tests/integration_tests/user_tests/test_user_password_services.py:73:        cased_email = ldap_user.email.lower()
tests/integration_tests/user_tests/test_user_password_services.py:75:        cased_email = ldap_user.email.upper()
tests/integration_tests/user_tests/test_user_password_services.py:77:        for i, letter in enumerate(ldap_user.email):
tests/integration_tests/user_tests/test_user_login.py:264:def test_ldap_user_login(api_client: TestClient):
tests/integration_tests/user_tests/test_user_login.py:285:def test_ldap_user_login_bad_password(api_client: TestClient):
tests/integration_tests/user_tests/test_user_login.py:314:def test_ldap_user_not_in_filter(api_client: TestClient):
tests/integration_tests/user_tests/test_user_login.py:322:def test_ldap_user_login_starttls(api_client: TestClient):
tests/integration_tests/user_tests/test_user_login.py:348:def test_ldap_user_login_anonymous_bind(api_client: TestClient):
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.22ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 495 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 3 source files
mealie/db/models/recipe/__init__.py:3: in <module>
    from .category import *
mealie/db/models/recipe/category.py:17: in <module>
    logger = root_logger.get_logger()
             ^^^^^^^^^^^^^^^^^^^^^^^^
mealie/core/root_logger.py:30:
... [1682 more characters]
````
</details>

The test run stopped while setting up its temp directory, so I'm checking what's at that path.


**18. Bash** 
````
ls -la tests/ | head; git check-ignore -v tests/.temp
````
<details><summary>result, 508 chars</summary>

````
total 44
drwxrwxr-x 10 root root 4096 Jan  1 16:44 .
drwxr-xr-x 21 root root 4096 Jan  1 17:04 ..
lrwxrwxrwx  1 root root   21 Jan  1 16:44 .temp -> /tmp/mealie-test-data
-rw-rw-r--  1 root root    0 Dec 30 16:28 __init__.py
drwxr-xr-x  2 root root 4096 Jan  1 16:39 __pycache__
-rw-rw-r--  1 root root 3297 Dec 30 16:28 conftest.py
drwxrwxr-x 10 root root 4096 Jan  1 16:39 data
drwxrwxr-x  3 root root 4096 Dec 30 16:28 e2e
drwxrwxr-x  3 root root 4096 Jan  1 16:39 fixtures
.gitignore:6:*.temp	tests/.temp
````
</details>

`tests/.temp` is a symlink to `/tmp/mealie-test-data`, which doesn't exist. I'll create that directory and run the tests again.


**19. Bash** 
````
mkdir -p /tmp/mealie-test-data && uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests/repository_tests tests/integration_tests/user_group_tests tests/integration_tests/user_household_tests 2>&1 | tail -20; git status --short
````
<details><summary>result, 2814 chars</summary>

````
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T17:08:38: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 recipes
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade 27621d27c7e1 -> a8f3b2c1d4e5, add recipe_scale to group_meal_plans
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade a8f3b2c1d4e5 -> 3697d65c5f92, clear legacy cookbook and meal plan rule organizer join tables
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade 3697d65c5f92 -> f3a8b6c1d2e4, add reverse proxy auth method
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2027-01-01T17:08:38: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2027-01-01T17:08:38: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T17:08:38: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T17:08:38: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T17:08:38: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T17:08:38: Generating Default User
 M mealie/core/exceptions.py
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users
... [314 more characters]
````
</details>

**20. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/integration_tests/user_tests tests/unit_tests/repository_tests tests/integration_tests/user_group_tests tests/integration_tests/user_household_tests > /tmp/pt.log 2>&1; echo $?; grep -E "^(FAILED|ERROR)|passed|failed in" /tmp/pt.log | tail -30
````
<details><summary>result, 1 chars</summary>

````
0
````
</details>

**21. Bash** 
````
wc -l /tmp/pt.log; grep -nE "passed|failed|[0-9]+%\]|short test summary" /tmp/pt.log | tail; grep -n -A8 "addopts\|pytest.ini" pyproject.toml
````
<details><summary>result, 1190 chars</summary>

````
41 /tmp/pt.log
12:...............................................sssssssss................ [ 11%]
13:........................................................................ [ 22%]
14:........................................................................ [ 33%]
15:........................................................................ [ 44%]
16:........................................................................ [ 55%]
17:........................................................................ [ 66%]
18:........................................................................ [ 78%]
19:........................................................................ [ 89%]
20:.....................................................................    [100%]
21:=========================== short test summary info ============================
107:[tool.pytest.ini_options]
108:addopts = "-ra -q"
109-asyncio_default_fixture_loop_scope = "function"
110-minversion = "6.0"
111-python_classes = '*Tests'
112-python_files = 'test_*'
113-python_functions = 'test_*'
114-testpaths = ["tests"]
115-filterwarnings = [
116-    # Treat every warning not explicitly ignored below as a test failure.
````
</details>

Those test folders pass (exit code 0). Before committing, I'll check what the web app does with the 409, review the diff and commit.


**22. Bash** 
````
cat frontend/app/pages/admin/manage/users/index.vue | grep -n -B3 -A15 "deleteUser\b\|function deleteUser\|async function deleteUser"; grep -rn "detail?.message\|detail.message" frontend/app/plugins frontend/app/composables/api 2>/dev/null | head; git diff mealie spec
````
<details><summary>result, 9867 chars</summary>

````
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
26-    <BaseCardSectionTitle :title="$t('user.user-management')" />
--
143-});
144-
145-const { users, refreshAllUsers } = useAllUsers();
146:const { deleteUser: deleteUserMixin } = useUser(refreshAllUsers);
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
163-const headers = [
frontend/app/plugins/axios.ts:42:  if (detail && typeof detail === "object" && "message" in detail && typeof detail.message === "string") {
frontend/app/plugins/axios.ts:43:    return detail.message;
diff --git a/mealie/core/exceptions.py b/mealie/core/exceptions.py
index c03e7e2..75d9652 100644
--- a/mealie/core/exceptions.py
+++ b/mealie/core/exceptions.py
@@ -63,6 +63,16 @@ class MealPlanEntriesChanged(Exception):
     pass
 
 
+class UserOwnsRecipes(Exception):
+    """
+    This exception is raised when a user can't be deleted because they still own recipes.
+    """
+
+    def __init__(self, recipe_count: int):
+        self.recipe_count = recipe_count
+        super().__init__(f"User still owns {recipe_count} recipe(s)")
+
+
 class OpenAIServiceError(Exception):
     """
     This exception is raised when there is an error communicating with OpenAI services.
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..bdf54bd 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "
... [7367 more characters]
````
</details>

**23. Bash** 
````
git commit -qam 'feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} no longer gives the recipes of the user to
another user. It answers 409 while the user owns recipes in a group, and
it deletes nothing. People did not expect the recipes that they received.

BREAKING CHANGE: An administrator cannot delete a user who owns recipes.
Hand over or delete the recipes first.
````
<details><summary>result, 244 chars</summary>

````
🔍 3 Total (in 60ms) 🔗 3 Unique ✅ 1 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 67 files
Summary: 0 issues in 0 files
check exit 0
a58dba8 feat!: refuse to delete a user who owns recipes
````
</details>

Deleting a user who still owns recipes now answers 409 and deletes nothing, and the automatic handing over is gone. The change is committed on this branch.

The message reads, for example: "This user still owns 2 recipes. Hand them over or delete them before deleting the user."

The tests for admin, users, user groups, households and repositories pass, as does the spec check. I didn't run the full suite. To run tests, I had to create `/tmp/mealie-test-data`, because `tests/.temp` links to it and it was missing.

**Worth knowing**
- **Non-English interface:** until Crowdin adds the new text, other languages will probably show the key `exceptions.user-owns-recipes` instead of the sentence. There's no per-text fallback to English. I only edited `en-US`.
- **Users in another group:** an administrator can only hand over or delete recipes in their own group. For a user elsewhere, that user or an administrator of the group holding the recipes has to do it.
- **Users who changed groups:** recipes left in their former group count too. An administrator of that group can still hand them over, and a test covers this.
- **Last member of a group:** there is nobody to hand over to, so the recipes have to be deleted, or another user added first.
- **Web app:** I didn't change or run it. From the code, it should show the message as a notice.

**Spec changes beyond your request**
- "A user who owns recipes cannot be deleted" says the count covers every group.
- "Administrators can delete administrators, themselves included" now says that deletion isn't refused just to keep an administrator, since owning recipes can now block it.
- "Deleting an account keeps its recipes" is now "Deleting an account removes its tokens and picture" and links to the new rule.

No decisions or kinds of verification changed, and there's nothing you need to check by hand.

**Tests changed:** I replaced the four handing-over tests with tests for the refusal. I also adjusted two older tests that deleted a user who still owned a recipe.
