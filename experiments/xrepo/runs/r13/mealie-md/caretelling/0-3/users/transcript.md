# 0-3 / users


**1. Bash** 
````
cat spec/README.md && ls spec spec/* ci && git status && git log --oneline -5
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
cat mealie/routes/admin/admin_management_users.py; grep -rniE "delete.*user|transfer|reassign|hand(ed)? over|new_owner|inherit" mealie spec tests docs/docs --include=*.py --include=*.md --include=*.json -l | grep -v "lang/messages/[a-df-z]" | head -60
````
<details><summary>result, 7123 chars</summary>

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
... [4623 more characters]
````
</details>

**3. Bash** 
````
cat spec/product/accounts/administration/managing-users-and-households.md spec/product/general.md spec/product/accounts/general*.md spec/product/accounts/administration/general*.md; ls -R spec/product; cat spec/technical/{stored-data,database,code,translations,queries,web-app}.md
````
<details><summary>result, 2204 chars</summary>

````
<persisted-output>
Output too large (42.2KB). Full output saved to: /root/.claude/projects/-work-mealie/ac330c41-281f-482f-8654-f457d8f481b2/tool-results/b3iokf89n.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/repos/repository_users.py mealie/services/user_services/user_service.py mealie/routes/_base/mixins.py; grep -rn "users\.delete\|users\.delete\|\.delete(.*user\|delete_one\b.*user\|def delete" mealie --include=*.py | grep -iv "test" ; grep -rn "user_id" mealie/db/models | grep -i "recipe\b\|recipe.py"; cat ci/check-spec.sh
````
<details><summary>result, 24688 chars</summary>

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
... [22188 more characters]
````
</details>

**5. Bash** 
````
grep -rniE "recipes? .*(pass|move|transfer|hand|go to|goes to|reassign)|(delet|remov)[a-z]* .*(user|account|member|household|group)" spec; cat tests/integration_tests/admin_tests/test_admin_user_actions.py; grep -rn "api_routes.admin_users_item_id\|repos.users.delete\|users\.delete(" tests mealie
````
<details><summary>result, 2175 chars</summary>

````
<persisted-output>
Output too large (39.8KB). Full output saved to: /root/.claude/projects/-work-mealie/ac330c41-281f-482f-8654-f457d8f481b2/tool-results/bz6dphlxs.txt

Preview (first 2KB):
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/scheduled-tasks.md:20:Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
spec/product/accounts/administration/managing-users-and-households.md:33:Administrators set up and remove the groups, households and users of the installation.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:101:When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.
spec/product/accounts/administration/managing-users-and-households.md:107:An administrator can create, read, change and delete the AI providers of any group, and override or reset that group's AI prompts.
spec/product/accounts/administration/managing-users-and-households.md:113:The calls under /api/admin/groups and /api/admin/households list, read, create, edit and delete the groups and households of the installation.
spec/product/accounts/administration/managing-users-and-households.md:170:#### Deleting a group takes its empty households with it
spec/product/accounts/administration/managing-users-and-households.md:172:A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
...
</persisted-output>
````
</details>

**6. Read** 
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

**7. Bash** 
````
cat spec/product/general.md spec/product/accounts/general*.md spec/product/accounts/administration/general*.md; ls -R spec/product
````
<details><summary>result, 23679 chars</summary>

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
... [21179 more characters]
````
</details>

**8. Bash** 
````
cat spec/technical/{stored-data,database,code,translations}.md
````
<details><summary>result, 1628 chars</summary>

````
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
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
````
</details>

**9. Bash** 
````
cat spec/technical/{queries,web-app}.md
````
<details><summary>result, 1631 chars</summary>

````
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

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
````
</details>

**10. Bash** 
````
cat tests/integration_tests/admin_tests/test_admin_user_actions.py; grep -rnE "admin_users_item_id|users\.delete\(|_reassign|reassign" tests mealie dev; grep -rniE "user_id" spec | head -20; grep -rniE "recipe.{0,40}owner|owner.{0,40}recipe" spec
````
<details><summary>result, 22720 chars</summary>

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
... [20220 more characters]
````
</details>

**11. Bash** 
````
grep -rniE "(delet|remov).{0,80}(user|account|person|member|owner|someone|somebody|their)|(user|account|member|owner).{0,80}(delet|remov)|lower case|share link.{0,60}(delet|stays|remain|keeps)" spec/product | grep -v "^spec/product/general.md"; sed -n 655,720p mealie/services/recipe/recipe_service.py; ls mealie/lang mealie/lang/messages | head -30; cat mealie/lang/messages/en-US.json | head -60; cat mealie/pkgs/i18n/json_provider.py; grep -rn "recipes_slug_comments\|\"rating\"\] ==" tests | head; grep -rn "409" mealie/routes/admin mealie/routes/groups | head; ls docs/docs/documentation/getting-started; grep -rniE "delet.{0,40}user" docs/docs --include=*.md | head
````
<details><summary>result, 26323 chars</summary>

````
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:13:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
spec/product/accounts/administration/managing-users-and-households.md:33:Administrators set up and remove the groups, households and users of the installation.
spec/product/accounts/administration/managing-users-and-households.md:41:A group or household that still has users cannot be deleted: the answer is 400.
spec/product/accounts/administration/managing-users-and-households.md:72:#### Administrators cannot remove their own admin right
spec/product/accounts/administration/managing-users-and-households.md:78:#### A deleted user's recipes pass to another member of the group
spec/product/accounts/administration/managing-users-and-households.md:80:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
spec/product/accounts/administration/managing-users-and-households.md:101:When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.
spec/product/accounts/administration/managing-users-and-households.md:125:Reading, or deleting, a group, household or user by an id that does not exist answers 404.
spec/product/accounts/administration/managing-users-and-households.md:172:A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
spec/product/accounts/administration/managing-users-and-households.md:173:While any user belongs to it the answer is 400 with the message Cannot delete group with users.
spec/product/accounts/administration/managing-users-and-households.md:196:#### E-mail addresses are stored in lower case
spec/product/accounts/administration/managing-users-and-households.md:198:An address given by an administrator for a new or edited user is trimmed and stored in lower case, so the same address in other capitals counts as taken on creation.
spec/product/accounts/administration/managing-users-and-households.md:245:Deleting an administrator account, one's o
... [23823 more characters]
````
</details>

**12. Bash** 
````
sed -n 150,195p spec/product/cooking/recipes/comments-ratings-sharing/general.md; sed -n 55,120p spec/product/accounts/users/accounts-and-profiles.md; cat spec/product/cooking/recipes/comments-ratings-sharing/general.md | sed -n 1,20p; grep -n '"exceptions"' -A30 mealie/lang/messages/en-US.json; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 360,400p tests/fixtures/fixture_users.py; sed -n 180,215p tests/integration_tests/admin_tests/test_admin_group_actions.py; grep -rniE "recipes.{0,40}(pass|transfer|reassign)|delet.{0,20}user" docs/docs/documentation
````
<details><summary>result, 9665 chars</summary>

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

#### Users have a profile picture

A new account gets one of the default pictures.
A user can upload a picture for their own account only; it is stored as WebP.
Profile pictures are served at /api/media/users/{id}/profile.webp to anyone, without signing in.

Verified by: integration test

#### Administrators manage the accounts of all groups

Only administrators use /api/admin/users.
They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).

Verified by: integration test

... [7165 more characters]
````
</details>

**13. Bash** 
````
cat mealie/core/exceptions.py mealie/lang/providers.py; sed -n 60,110p mealie/routes/admin/admin_management_groups.py; grep -n "recipes\|cascade" mealie/db/models/group/group.py; grep -rniE "recipes?.{0,50}transfer|transfer.{0,50}recipe|delete.{0,30}user" frontend/app/lang/messages/en-US.json
````
<details><summary>result, 5898 chars</summary>

````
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
from abc import abstractmethod
from contextvars import ContextVar
from functools import lru_cache
from pathlib import Path
from typing import Protocol

from fastapi import Header


... [3398 more characters]
````
</details>

**14. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; grep -n "self.t\b\|def t(\|translator\|accept" -i mealie/routes/_base/base_controllers.py | head
````
<details><summary>result, 1569 chars</summary>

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
22:from mealie.lang.providers import Translator
33:    translator: Translator = Depends(get_locale_provider)
42:    def t(self):
43:        return self.translator.t if self.translator else get_locale_provider().t
140:    translator: Translator = Depends(get_locale_provider)
144:            **mealie_registered_exceptions(self.translator),
146:        return registered.get(ex, self.t("generic.server-error"))
````
</details>

**15. Bash** 
````
cat > /tmp/edit.py <<'EOF'
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("    def _reassign_recipes")
b = s.index("    def get_by_username")
open(p, "w").write(s[:a] + s[b:])
sub(p, "        self._reassign_recipes(self._query_one(value, match_key))\n", """        user_id = self._query_one(value, match_key).id
        recipe_count = self.session.scalar(select(func.count(RecipeModel.id)).filter(RecipeModel.user_id == user_id))
        if recipe_count:
            raise UserOwnsRecipes(recipe_count)

""")
sub(p, "from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
sub(p, "from mealie.core.config import get_app_settings\n", "from mealie.core.config import get_app_settings\nfrom mealie.core.exceptions import UserOwnsRecipes\n")

sub("mealie/core/exceptions.py", "class MealPlanEntriesChanged(Exception):", '''class UserOwnsRecipes(Exception):
    """
    This exception is raised when a user who still owns recipes is to be deleted.
    """

    def __init__(self, recipe_count: int):
        self.recipe_count = recipe_count
        super().__init__(f"The user still owns {recipe_count} recipes")


class MealPlanEntriesChanged(Exception):''')

p = "mealie/routes/admin/admin_management_users.py"
sub(p, "        return self.mixins.delete_one(item_id)\n", """        try:
            return self.repo.delete(item_id)
        except UserOwnsRecipes as ex:
            message = self.t("exceptions.user-owns-recipes", count=ex.recipe_count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message)) from ex
        except Exception as ex:
            self.mixins.handle_exception(ex)
""")
sub(p, "from mealie.core import security\n", "from mealie.core import security\nfrom mealie.core.exceptions import UserOwnsRecipes\n")

sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"\n', '''"email-conflict-error": "This email is already in use",
        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
''')

p = "spec/product/accounts/administration/managing-users-and-households.md"
sub(p, """#### A deleted user's recipes pass to another member of the group

When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
""", """#### A user who owns recipes cannot be deleted

While a user owns recipes, deleting the account answers 409 with a sentence in detail.message that says how many recipes have to be handed over or deleted first, and nothing is deleted.
Recipes left in a group that the user was moved out of
... [10499 more characters]
````
<details><summary>result, 5169 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.71ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 711 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 2 source files
[INFO|migration|L611] 2027-01-01T19:10:26: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T19:10:26: Running upgrade 4395a04f7784 -> c7427796f7b6, more aggresive normalization
[INFO|migration|L611] 2027-01-01T19:10:26: Running upgrade c7427796f7b6 -> 2187537c52b8, add table for ai providers
[WARNING|settings|L110] 2027-01-01T19:10:26: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2027-01-01T19:10:26: Running upgrade 2187537c52b8 -> 69e942bab3aa, add tokens valid after column to users
[INFO|migration|L611] 2027-01-01T19:10:26: Running upgrade 69e942bab3aa -> b3f1c9a27d84, add external avatar hash to users
[INFO|migration|L611] 2027-01-01T19:10:26: Running upgrade b3f1c9a27d84 -> f2191b69db2e, add ingredient substitutions
[INFO|migration|L611] 2027-01-01T19:10:26: Running upgrade f2191b69db2e -> 4b91d3a7c0e2, backfill recipe image column from disk
[INFO|2026-09-03-16.12.44_4b91d3a7c0e2_backfill_recipe_image_column|L96] 2027-01-01T19:10:26: Recipe image backfill checked 0 recipes: 0 image references restored, 0 cleared
[INFO|migration|L611] 2027-01-01T19:10:26: Running upgrade 4b91d3a7c0e2 -> 3527efeeec34, 'add recipe_note_ref_link'
[INFO|migration|L611] 2027-01-01T19:10:26: Running upgrade 3527efeeec34 -> 27621d27c7e1, add structured recipe times
[INFO|2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times|L194] 2027-01-01T19:10:26: Converted 0 recipe times to structured durations and cleared 0 empty ones across 0 rec
... [2669 more characters]
````
</details>

**16. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests > /tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/t.log | tail -30; grep -rnE "users\.delete|admin_users_item_id|admin/users" tests --include=*.py --include=*.ts | grep -i delete | grep -v admin_tests/test_admin_user_actions; git diff --stat
````
<details><summary>result, 740 chars</summary>

````
0
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/unit_tests/repository_tests/test_user_repository.py:9:    database.users.delete(unique_user.user_id)
 mealie/core/exceptions.py                          |  10 ++
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  37 +---
 mealie/routes/admin/admin_management_users.py      |   9 +-
 .../managing-users-and-households.md               |  10 +-
 .../accounts/users/accounts-and-profiles.md        |   6 +-
 .../admin_tests/test_admin_group_actions.py        |   6 +-
 .../admin_tests/test_admin_user_actions.py         | 192 ++++++++++-----------
 8 files changed, 130 insertions(+), 143 deletions(-)
````
</details>

**17. Bash** 
````
grep -nE "[0-9]+ (passed|failed)|^[.FEsx]{5,}" /tmp/t.log | head; grep -c . /tmp/t.log; git diff mealie spec; git add -A && git status --short && git commit -q -m "fix!: refuse to delete a user who still owns recipes

Deleting a user handed their recipes to another user of the group, and
people were surprised by recipes that were suddenly theirs.
DELETE /api/admin/users/{id} now answers 409 while the user owns recipes,
in any group, and deletes nothing.
````
<details><summary>result, 9561 chars</summary>

````
12:........................................................................ [ 58%]
13:...........................sssss.sss.s.............                      [100%]
114
diff --git a/mealie/core/exceptions.py b/mealie/core/exceptions.py
index c03e7e2..2dba890 100644
--- a/mealie/core/exceptions.py
+++ b/mealie/core/exceptions.py
@@ -55,6 +55,16 @@ class NoEntryFound(Exception):
     pass
 
 
+class UserOwnsRecipes(Exception):
+    """
+    This exception is raised when a user who still owns recipes is to be deleted.
+    """
+
+    def __init__(self, recipe_count: int):
+        self.recipe_count = recipe_count
+        super().__init__(f"The user still owns {recipe_count} recipes")
+
+
 class MealPlanEntriesChanged(Exception):
     """
     This exception is raised when meal plan entries change during a reorder operation.
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..7478a0e 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
     },
     "notifications": {
         "generic-created": "{name} was created",
diff --git a/mealie/repos/repository_users.py b/mealie/repos/repository_users.py
index 7634b3f..970b384 100644
--- a/mealie/repos/repository_users.py
+++ b/mealie/repos/repository_users.py
@@ -2,10 +2,11 @@ import random
 import shutil
 
 from pydantic import UUID4
-from sqlalchemy import select, update
+from sqlalchemy import func, select
 
 from mealie.assets import users as users_assets
 from mealie.core.config import get_app_settings
+from mealie.core.exceptions import UserOwnsRecipes
 from mealie.db.models.recipe.recipe import RecipeModel
 from mealie.db.models.users.user_to_recipe import UserToRecipe
 from mealie.schema.user.user import PrivateUser, UserRatingOut
@@ -60,40 +61,16 @@ class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
                 # do not update the default user i
... [7061 more characters]
````
</details>

Deleting a user who still owns recipes now answers 409 and deletes nothing, and the automatic handover is gone. The work is committed on this branch. The admin, user and user-repository tests pass (some skipped), as do ruff, mypy on the two main files and the spec check. I didn't run the full suite.

The message reads: "This user still owns 2 recipes, which have to be handed over or deleted first" (singular for one).

**Before you merge**
- **Other languages:** until Crowdin translates the new text, a request in another language gets the key `exceptions.user-owns-recipes` instead of a sentence. This project has no per-text fallback to English, and I only edited `en-US`.
- **Users in another group:** recipe calls only reach your own group. An administrator therefore can't hand over or delete another group's recipes from their own account; the user or an admin in that group has to.
- **Moved users:** recipes left in their old group still count, but the user can no longer reach them. An admin of the old group can deal with them, or you can move the user back first.

**Spec changes beyond your request**
- *A user who owns recipes cannot be deleted* (replaces the handover rule): recipes in a former group count too.
- *Deleting an account removes its tokens and picture* (was *…keeps its recipes*): now links to the rule above instead of repeating it.
- *Administrators can delete administrators*: not refused "on that ground", since owning recipes can now block it.
- *Deleting your own account warns*: every row has a delete button, though deleting may be refused.

No decisions or kinds of verification changed.

**Tests:** I replaced the four handover tests with three. They cover the refusal, the removal of a deleted user's comments, timeline events and meal plan entries, and the moved-user case. Two other tests deleted a user who owned recipes, so I changed their setup; the group deletion test now moves the user out instead.

I changed nothing in the web app and didn't try it there.
