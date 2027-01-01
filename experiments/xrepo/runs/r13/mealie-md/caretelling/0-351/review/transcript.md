# 0-351 / review


**1. Bash** 
````
cat spec/README.md && git status && git log --oneline -8 && git diff main...HEAD --stat && ls spec
````
<details><summary>result, 10881 chars</summary>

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
... [8381 more characters]
````
</details>

**2. Bash** 
````
git log -2 --format='%H%n%B' && git diff main...HEAD -- mealie spec
````
<details><summary>result, 9356 chars</summary>

````
995020a759c49635a4df033e65b55c838b3fdc33
fix!: refuse to delete a user who still owns recipes

DELETE /api/admin/users/{id} answers 409 while the user owns recipes, and
says how many have to be handed over or deleted first. Deleting a user no
longer gives their recipes to somebody else.

dea8ca4b7a324dae3fcc64581c292bb26b2058a1
Start

diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..f0ccf7e 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -81,7 +81,8 @@
         "user-updated": "User updated",
         "password-updated": "Password updated",
         "invalid-current-password": "Invalid current password",
-        "ldap-update-password-unavailable": "Unable to update password, user is controlled by LDAP"
+        "ldap-update-password-unavailable": "Unable to update password, user is controlled by LDAP",
+        "cannot-delete-user-with-recipes": "This user still owns {count} recipe, which has to be handed over or deleted first | This user still owns {count} recipes, which have to be handed over or deleted first"
     },
     "group": {
         "report-deleted": "Report deleted."
diff --git a/mealie/repos/repository_users.py b/mealie/repos/repository_users.py
index 7634b3f..02992ee 100644
--- a/mealie/repos/repository_users.py
+++ b/mealie/repos/repository_users.py
@@ -2,7 +2,7 @@ import random
 import shutil
 
 from pydantic import UUID4
-from sqlalchemy import select, update
+from sqlalchemy import func, select
 
 from mealie.assets import users as users_assets
 from mealie.core.config import get_app_settings
@@ -53,47 +53,34 @@ class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
 
         return super().update(match_value, new_data)
 
+    def _is_protected_demo_user(self, value: str | UUID4, match_key: str | None = None) -> bool:
+        if not settings.IS_DEMO:
+            return False
+
+        user = self.get_one(value, match_key)
+        return bool(user and user.is_default_user)
+
+    def count_recipes_blocking_delete(self, user_id: UUID4) -> int:
+        """
+        Counts the recipes, in any group, which have to be handed over or deleted before the user can be deleted.
+        The default user of a demo is never deleted, so nothing blocks that.
+        """
+        if self._is_protected_demo_user(user_id):
+            return 0
+
+        stmt = select(func.count()).select_from(Rec
... [6856 more characters]
````
</details>

**3. Bash** 
````
git diff main...HEAD -- tests; find spec -type f | xargs wc -c
````
<details><summary>result, 21868 chars</summary>

````
diff --git a/tests/integration_tests/admin_tests/test_admin_group_actions.py b/tests/integration_tests/admin_tests/test_admin_group_actions.py
index 2afee51..9041798 100644
--- a/tests/integration_tests/admin_tests/test_admin_group_actions.py
+++ b/tests/integration_tests/admin_tests/test_admin_group_actions.py
@@ -192,7 +192,11 @@ def test_admin_delete_group_with_recipes(session: Session, api_client: TestClien
     response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
     assert response.status_code == 201
 
-    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
+    # the owner moves to another group, so the group is left without users but keeps the recipe
+    response = api_client.get(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
+    assert response.status_code == 200
+    moved_user = response.json() | {"group": "Home", "household": "Family"}
+    response = api_client.put(api_routes.admin_users_item_id(user.user_id), json=moved_user, headers=admin_user.token)
     assert response.status_code == 200
 
     response = api_client.delete(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
diff --git a/tests/integration_tests/admin_tests/test_admin_user_actions.py b/tests/integration_tests/admin_tests/test_admin_user_actions.py
index f9eb604..8b2d619 100644
--- a/tests/integration_tests/admin_tests/test_admin_user_actions.py
+++ b/tests/integration_tests/admin_tests/test_admin_user_actions.py
@@ -1,10 +1,13 @@
 from datetime import UTC, datetime
 
+import pytest
 from fastapi.testclient import TestClient
 
 from mealie.core.config import get_app_settings
 from mealie.db.models.users.users import AuthMethod
+from mealie.repos import repository_users
 from mealie.schema.meal_plan.new_meal import PlanEntryCreate
+from mealie.schema.user.user import PrivateUser
 from tests import utils
 from tests.utils import api_routes
 from tests.utils.factories import random_email, random_string
@@ -176,33 +179,6 @@ def test_delete_user_with_multiple_mealplans_and_shopping_lists(
     assert response.status_code == 200
 
 
-def test_delete_user_with_rated_and_favorited_recipe(
-    api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser
-):
-    """
-    Regression test for https://github.com/mealie-recipes/mealie/issues/8121
-
-    `User.rated_recipes` and `User.favorite_recipes` are two relationships mapped
-    o
... [19368 more characters]
````
</details>

**4. Bash** 
````
cat spec/product/general.md; cat spec/technical/*.md; [ -f spec/glossary.md ] && cat spec/glossary.md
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

**5. Bash** 
````
grep -rniE "delet[a-z]* .{0,40}(user|account|member)|(user|account|member)s? .{0,30}(is|are|was|been|gets?) (deleted|removed)|deleted (user|account|member)|pass(es|ed)? to|owner.{0,20}(deleted|gone)|without (an )?owner|no owner|ownerless|reassign|hand(ed|s)? over" spec/
````
<details><summary>result, 6184 chars</summary>

````
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:80:While a user owns recipes, in whatever group, deleting the account answers 409, detail.message says how many recipes have to be handed over or deleted first, and nothing is deleted.
spec/product/accounts/administration/managing-users-and-households.md:81:No recipe changes its owner because an account is deleted: people were surprised by recipes that were suddenly theirs.
spec/product/accounts/administration/managing-users-and-households.md:95:When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
spec/product/accounts/administration/managing-users-and-households.md:102:When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.
spec/product/accounts/administration/managing-users-and-households.md:174:While any user belongs to it the answer is 400 with the message Cannot delete group with users.
spec/product/accounts/administration/managing-users-and-households.md:246:Deleting an administrator account, one's own included, is not refused for being an administrator's ([owned recipes refuse it](#a-user-who-owns-recipes-cannot-be-deleted) as for anybody).
spec/product/accounts/administration/managing-users-and-households.md:259:Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.
spec/product/accounts/administration/managing-users-and-households.md:298:#### Deleting your own account warns
spec/product/accounts/users/general.md:62:In demo mode, updates, password changes and deletion aimed at the account with the default email address change nothing, yet are answered as if they had worked.
spec/product/accounts/users/passwords-and-api-tokens.md:52:DELETE /api/users/api-tokens/{id} answers with the deleted token's name.
spec/product/accounts/users/passwords-and-api-tokens.md:53:An unknown id answers 404, and being an administrator does not allow deleting another user's token.
spec/product/accounts/users/accounts-and-profiles.md:66:They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to ha
... [3684 more characters]
````
</details>

**6. Bash** 
````
grep -rhE "^#### " spec/product spec/technical | head -700
````
<details><summary>result, 2184 chars</summary>

````
<persisted-output>
Output too large (29.6KB). Full output saved to: /root/.claude/projects/-work-mealie/cf2847a9-3de8-4ecb-b46a-72d7bca9390e/tool-results/boseu8ne7.txt

Preview (first 2KB):
#### Groups and households are isolated
#### The product runs on SQLite and on PostgreSQL
#### An action that finds nothing to do says so
#### Names have at most 100 characters, texts at most 2000
#### Whoever did something is shown with id and full name
#### The product numbers a name that is taken
#### What the product picks for removal, it shows first
#### What the product picks for removal is at least 14 days old
#### A day is a date without a time
#### Date ranges include both ends
#### A new field that is left out stays as it is
#### A call that changes several things is all or nothing
#### Pages neither repeat nor skip
#### Photos are stored upright and without location
#### A removed file is really gone
#### Deleting never takes along what somebody else wrote
#### Times are sent with their time zone
#### Spaces alone are no text
#### What people type loads nothing from elsewhere
#### Secret addresses stay out of logs and messages
#### Work in the background answers with something to look up
#### An uploaded file is judged by its content
#### Error sentences show nothing of the server's insides
#### There is one filter language
#### Equal entries keep one order
#### A change to several existing records is all or nothing
#### Only fields declared filterable can be filtered or sorted on
#### Search ignores accents
#### Colours are six-digit hex
#### Ready-made content comes in the chosen language
#### A repeated request adds only once
#### A call for several things does all or nothing
#### Times carry their time zone
#### A name is never blank
#### One action sends at most one notification
#### Sending out never holds up or undoes an action
#### A stored secret is written, not read back
#### A refusal names the missing permission
#### Signing in leads back to where one was going
#### An expired session loses nothing typed
#### Secrets don't go into the query string
#### A personal choice follows the person
#### Logs hold no secrets
...
</persisted-output>
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/spec/product/general.md"
}
````
<details><summary>result, 19968 chars</summary>

````
1	# Rules for the whole product
2	
3	## Goals
4	
5	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
6	
7	## Rules
8	
9	### In every area
10	
11	#### Groups and households are isolated
12	
13	Groups are completely isolated from each other.
14	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
15	A request never reads or changes what is outside the requester's scope.
16	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
17	
18	Verified by: integration test
19	
20	#### The product runs on SQLite and on PostgreSQL
21	
22	The product runs on SQLite and on PostgreSQL.
23	
24	Verified by: integration test
25	
26	#### An action that finds nothing to do says so
27	
28	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
29	People took a silent 200 for done.
30	Saving an entry without a change is not an action.
31	
32	Verified by: integration test
33	
34	#### Names have at most 100 characters, texts at most 2000
35	
36	Names and titles that people type have at most 100 characters, longer texts at most 2000.
37	More is refused with 422, never cut off.
38	This holds for every field added from now on, also where an older field of the same kind takes more.
39	
40	Verified by: integration test
41	
42	#### Whoever did something is shown with id and full name
43	
44	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
45	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
46	Comments keep their older field user.
47	
48	Verified by: end-to-end test
49	
50	#### The product numbers a name that is taken
51	
52	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
53	It is never refused for that and never has the same name twice.
54	A name that a person gave is taken as it is.
55	
56	Verified by: integration test
57	
58	#### What the product picks for removal, it shows first
59	
60	Where the pro
... [17468 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/spec/product && cat cooking/general.md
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

**9. Bash** 
````
cat accounts/general.md accounts/users/general.md accounts/administration/general.md; sed -n 55,125p accounts/users/accounts-and-profiles.md; sed -n 55,110p accounts/administration/managing-users-and-households.md; sed -n 165,300p accounts/administration/managing-users-and-households.md
````
<details><summary>result, 17473 chars</summary>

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
... [14973 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie/spec/product/cooking && sed -n 150,200p recipes/comments-ratings-sharing/general.md; cat households/general.md; sed -n 1,80p households/members-and-invitations.md; grep -rniE "recipe.{0,30}owner|owner.{0,30}recipe|userId|lock" --include=*.md . | cut -c1-220
````
<details><summary>result, 13580 chars</summary>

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

Verified by: integration test

#### Daily removal of expired links

Once a day every share link whose expiry has passed is deleted, in all groups, without notification.
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Goals

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

## Rules

### Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage t
... [11080 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie && cat mealie/routes/admin/admin_management_users.py; cat mealie/repos/repository_users.py; cat mealie/routes/_base/mixins.py; grep -rn "users.delete\|\.delete_one(\|users\.delete\|_reassign\|delete_user\|DELETE_USER" mealie --include=*.py | head -40
````
<details><summary>result, 16263 chars</summary>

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
... [13763 more characters]
````
</details>

**12. Bash** 
````
cat mealie/db/models/users/users.py | sed -n 60,260p; cat mealie/lang/providers.py; grep -rn "def t\b\|def t(" -A8 mealie/pkgs/i18n mealie/routes/_base; cat mealie/pkgs/i18n/json_provider.py
````
<details><summary>result, 12470 chars</summary>

````
    admin: Mapped[bool | None] = mapped_column(Boolean, default=False)
    advanced: Mapped[bool | None] = mapped_column(Boolean, default=False)

    group_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("groups.id"), nullable=False, index=True)
    group: Mapped[Group] = orm.relationship("Group", back_populates="users")
    household_id: FilterableColumn[GUID | None] = mapped_column(
        GUID, ForeignKey("households.id"), nullable=True, index=True
    )
    household: Mapped[Household] = orm.relationship("Household", back_populates="users")

    cache_key: Mapped[str | None] = mapped_column(String, default="1234")
    # Digest of the OIDC picture claim the stored avatar was built from, so repeat logins
    # don't re-download an image that hasn't changed.
    external_avatar_hash: Mapped[str | None] = mapped_column(String, default=None)
    login_attemps: Mapped[int | None] = mapped_column(Integer, default=0)
    locked_at: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    tokens_valid_after: Mapped[datetime | None] = mapped_column(NaiveDateTime, default=None)
    """Tokens issued before this are rejected. Set when the password changes, so that changing it
    actually evicts whoever was already signed in."""

    # Announcements
    show_announcements: Mapped[bool] = mapped_column(Boolean, default=True)
    last_read_announcement: Mapped[str | None] = mapped_column(String)

    # Permissions
    can_manage_household: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_manage: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_invite: Mapped[bool | None] = mapped_column(Boolean, default=False)
    can_organize: Mapped[bool | None] = mapped_column(Boolean, default=False)

    sp_args = {
        "back_populates": "user",
        "cascade": "all, delete, delete-orphan",
        "single_parent": True,
    }

    tokens: Mapped[list[LongLiveToken]] = orm.relationship(LongLiveToken, **sp_args)
    comments: Mapped[list[RecipeComment]] = orm.relationship("RecipeComment", **sp_args)
    recipe_timeline_events: Mapped[list[RecipeTimelineEvent]] = orm.relationship("RecipeTimelineEvent", **sp_args)
    password_reset_tokens: Mapped[list[PasswordResetModel]] = orm.relationship("PasswordResetModel", **sp_args)

    owned_recipes_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("recipes.id"))
    owned_recipes: Mapped[RecipeModel | None] = orm.relationship(
        "RecipeModel", single_pa
... [9970 more characters]
````
</details>

**13. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py mealie/schema/response/responses.py | head -90; sed -n 655,700p mealie/services/recipe/recipe_service.py; sed -n 150,240p tests/integration_tests/admin_tests/test_admin_group_actions.py; cat mealie/routes/admin/admin_management_groups.py | sed -n 60,100p; sed -n 80,105p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 10,30p spec/product/cooking/recipes/recipe-basics/general.md
````
<details><summary>result, 10782 chars</summary>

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
from enum import StrEnum

from pydantic import BaseModel

from mealie.schema._mealie import MealieModel


class ErrorResponse(BaseModel):
    message: str
    error: bool = True
    exception: str | None = None

    @classmethod
    def respond(cls, message: str, exception: str | None = None) -> dict:
        """
        This method is an helper to create an object and convert to a dictionary
        in the same call, for use while providing details to a HTTPException
        """
        return cls(message=message, exception=exception).model_dump()


class SuccessResponse(BaseModel):
    message: str
    error: bool = False

    @classmethod
    def respond(cls, message: str = "") -> dict:
        """
        This method is an helper to create an object and convert to a dictionary
        in the same call, for use while providing details to a HTTPException
        """
        return cls(message=message).model_dump()


class FileTokenResponse(MealieModel):
    file_token: str

    @classmethod
    def respond(cls, token: str) -> dict:
        """
        This method is an helper to create an object and convert to a dictionary
        in the same call, for use while providing details to a HTTPException
        """
        return cls(file_token=token).model_dump()


class SSEDataEventStatus(StrEnum):
    PROGRESS = "progr
... [8282 more characters]
````
</details>

**14. Bash** 
````
grep -rnE "api_routes.admin_users_item_id|users\.delete\(" tests | grep -E "delete" ; cat docs/docs/documentation/getting-started/faq.md 2>/dev/null | grep -niE "delet.*user|reassign|recipes.*pass" ; grep -rniE "(delet(e|ed|ing)).{0,30}user|reassign" docs/docs frontend/app/lang/messages/en-US.json README.md | head -30; grep -n "test_.*demo\|IS_DEMO" -r tests | head -20
````
<details><summary>result, 2715 chars</summary>

````
tests/fixtures/fixture_users.py:393:        db.users.delete(user.id)
tests/integration_tests/admin_tests/test_admin_user_actions.py:145:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:178:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:240:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:264:    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:328:    response = api_client.delete(api_routes.admin_users_item_id(deleted_user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:370:    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:389:    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
tests/unit_tests/repository_tests/test_user_repository.py:9:    database.users.delete(unique_user.user_id)
docs/docs/news/surveys/2024-october/q10.md:195:> I would like a way to be able to check off meals. For example, I often plan out meals but have something come up and don't make them on a given day. It's then rather difficult to go back and see what recipes I had bought ingredients for. Perhaps, if unchecked, the meal automatically shifts to the next available day (dinner remains dinner, lunch as lunch, etc). Or, praise, there is a section to see skipped meals and quickly reassign to a new day.
frontend/app/lang/messages/en-US.json:1269:    "group-delete-note": "Groups with users or households cannot be deleted",
frontend/app/lang/messages/en-US.json:1270:    "household-delete-note": "Households with users cannot be deleted"
tests/integration_tests/admin_tests/test_admin_user_actions.py:115:def test_self_demote_admin(api_client: TestClient, admin_user: TestUser):
tests/integration_tests/admin_tests/test_admin_user_actions.py:378:def test_demo_default_user_with_recipes_is_left_as_is(
tests/integration_tests/admin_tests/test_admin_user_actions.py:386:    monkeypatch.setattr(repository_users.settings, "IS_DEMO", True)
tests/in
... [215 more characters]
````
</details>

The spec, diff and surrounding code are read. Next I'm checking what the web app does with the new 409, then switching off behaviours in a throwaway copy to see which tests fail.


**15. Bash** 
````
cat frontend/app/pages/admin/manage/users/index.vue | sed -n 1,260p | grep -n -B3 -A14 -iE "delete"; cat frontend/app/plugins/axios.ts; grep -n -A25 "function deleteOne\|async deleteOne" frontend/app/composables/use-user.ts frontend/app/composables/use-users.ts 2>/dev/null; ls frontend/app/composables | grep -i user; grep -n "def delete\b" -A30 mealie/repos/repository_generic.py
````
<details><summary>result, 11695 chars</summary>

````
2-  <v-container fluid>
3-    <UserInviteDialog v-model="inviteDialog" />
4-    <BaseDialog
5:      v-model="state.deleteDialog"
6-      bottom-sheet
7-      :title="$t('general.confirm')"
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
19:          :text="$t('general.confirm-delete-own-admin-account')"
20-          variant="outlined"
21-        />
22:        {{ $t("general.confirm-delete-generic") }}
23-      </v-card-text>
24-    </BaseDialog>
25-
26-    <BaseCardSectionTitle :title="$t('user.user-management')" />
27-    <section>
28-      <v-toolbar
29-        color="transparent"
30-        flat
31-        class="justify-between"
32-      >
33-        <BaseButton
34-          to="/admin/manage/users/create"
35-          class="mr-2"
36-        >
--
80-            color="error"
81-            variant="text"
82-            @click.stop="
83:              state.deleteDialog = true;
84:              state.deleteTargetId = item.id;
85-            "
86-          >
87-            <v-icon>
88:              {{ $globals.icons.delete }}
89-            </v-icon>
90-          </v-btn>
91-        </template>
92-      </v-data-table>
93-      <v-divider />
94-    </section>
95-  </v-container>
96-</template>
97-
98-<script setup lang="ts">
99-import { useAdminApi } from "~/composables/api";
100-import { alert } from "~/composables/use-toast";
101-import { useUser, useAllUsers } from "~/composables/use-user";
102-import type { UserOut } from "~/lib/api/types/user";
--
122-const router = useRouter();
123-
124-const isUserOwnAccount = computed(() => {
125:  return state.deleteTargetId === user.value?.id;
126-});
127-
128-const ACTIONS_OPTIONS = [
129-  {
130-    text: i18n.t("user.reset-locked-users"),
131-    icon: $globals.icons.lock,
132-    event: "unlock-all-users",
133-  },
134-];
135-
136-const state = reactive({
137:  deleteDialog: false,
138:  deleteTargetId: "",
139-  search: "",
140-  groups: [],
141-  households: [],
142-  sendTo: "",
143-});
144-
145-const { users, refreshAllUsers } = useAllUsers();
146:const { deleteUser: deleteUserMixin } = useUser(refreshAllUsers);
147-
148:function deleteUser(id: string) {
149:  deleteUserMixin(id);
150-
151-  if (isUserOwnAccount.value) {
152-    auth.getSession();
153-  }
154-}
1
... [9195 more characters]
````
</details>

**16. Bash** 
````
grep -rnE "profile.webp|get_directory|password_reset|long_live|api_tokens" tests --include=*.py | grep -v "api_routes.media" | head -30; grep -rn "admin_user.user_id\|self.delet\|delete.*own" tests/integration_tests/admin_tests tests/integration_tests/user_tests | head -20; sed -n 130,160p tests/integration_tests/admin_tests/test_admin_user_actions.py; cat tests/unit_tests/repository_tests/test_user_repository.py; sed -n 375,400p tests/fixtures/fixture_users.py
````
<details><summary>result, 8158 chars</summary>

````
tests/integration_tests/admin_tests/test_admin_user_actions.py:270:    assert PrivateUser.get_directory(user_id).exists()
tests/integration_tests/user_tests/test_user_api_token.py:13:def long_live_token(api_client: TestClient, admin_token):
tests/integration_tests/user_tests/test_user_api_token.py:14:    response = api_client.post(api_routes.users_api_tokens, json={"name": "Test Fixture Token"}, headers=admin_token)
tests/integration_tests/user_tests/test_user_api_token.py:21:    response = api_client.post(api_routes.users_api_tokens, json={"name": "Test API Token"}, headers=admin_token)
tests/integration_tests/user_tests/test_user_api_token.py:27:    response = api_client.post(api_routes.users_api_tokens, json={"name": "Test API Token"}, headers=admin_token)
tests/integration_tests/user_tests/test_user_api_token.py:44:def test_use_token(api_client: TestClient, long_live_token):
tests/integration_tests/user_tests/test_user_api_token.py:45:    response = api_client.get(api_routes.admin_users, headers=long_live_token)
tests/integration_tests/user_tests/test_user_api_token.py:53:        response = api_client.post(api_routes.users_api_tokens, json={"name": "Test Delete Token"}, headers=admin_token)
tests/integration_tests/user_tests/test_user_api_token.py:58:        response = api_client.delete(api_routes.users_api_tokens_token_id(token_id), headers=admin_token)
tests/integration_tests/user_tests/test_user_api_token.py:68:    response = api_client.post(api_routes.users_api_tokens, json={"name": "Not Yours"}, headers=unique_admin.token)
tests/integration_tests/user_tests/test_user_api_token.py:72:    response = api_client.delete(api_routes.users_api_tokens_token_id(token_id), headers=unique_user.token)
tests/integration_tests/user_tests/test_user_api_token.py:76:    response = api_client.delete(api_routes.users_api_tokens_token_id(token_id), headers=unique_admin.token)
tests/integration_tests/user_tests/test_user_api_token.py:84:    response = api_client.post(api_routes.users_api_tokens, json={"name": "Moving Token"}, headers=user.token)
tests/integration_tests/user_tests/test_user_password_services.py:10:from mealie.db.models.users.password_reset import PasswordResetModel
tests/integration_tests/user_tests/test_user_password_services.py:15:from mealie.services.user_services.password_reset_service import PasswordResetService
tests/integration_tests/user_tests/test_user_password_services.py:22:def test_password_reset(api_client: TestClient, unique_user: TestUser
... [5658 more characters]
````
</details>

**17. Bash** 
````
cat frontend/app/composables/use-user.ts; grep -rn "teardown\|shutil.rmtree\|unique_user_fn_scoped\b" -A6 tests/fixtures/fixture_users.py | head -30; grep -n "api_tokens\|password_reset_tokens\|delete" tests/integration_tests/user_tests/test_user_password_services.py | head
````
<details><summary>result, 2398 chars</summary>

````
import { useAdminApi } from "~/composables/api";
import type { UserIn, UserOut } from "~/lib/api/types/user";

/*
TODO: Potentially combine useAllUsers and useUser by delaying the get all users functionality
Unsure how this could work but still be clear and functional. Perhaps by passing arguments to the useUsers function
to control whether the object is substantiated... but some of the others rely on it being substantiated...Will come back to this.
*/

export const useAllUsers = function () {
  const api = useAdminApi();
  const asyncKey = String(Date.now());
  const { data: users, refresh: refreshAllUsers } = useLazyAsyncData(asyncKey, async () => {
    const { data } = await api.users.getAll();
    if (data) {
      return data.items;
    }
    else {
      return null;
    }
  });

  return { users, refreshAllUsers };
};

export const useUser = function (refreshFunc: CallableFunction | null = null) {
  const api = useAdminApi();
  const loading = ref(false);

  function getUser(id: string) {
    loading.value = true;
    const user = useAsyncData(id, async () => {
      const { data } = await api.users.getOne(id);
      return data;
    });

    loading.value = false;
    return user;
  }

  async function createUser(payload: UserIn) {
    loading.value = true;
    const { data } = await api.users.createOne(payload);

    console.log(payload, data);

    if (refreshFunc) {
      refreshFunc();
    }

    loading.value = false;
    return data;
  }

  async function deleteUser(id: string) {
    loading.value = true;
    const { data } = await api.users.deleteOne(id);
    loading.value = false;

    if (refreshFunc) {
      refreshFunc();
    }

    return data;
  }

  async function updateUser(itemId: string, user: UserOut) {
    loading.value = true;
    const { data } = await api.users.updateOne(itemId, user);
    loading.value = false;

    if (refreshFunc) {
      refreshFunc();
    }

    return data;
  }

  return { loading, getUser, deleteUser, updateUser, createUser };
};
261:def unique_user_fn_scoped(session: Session, api_client: TestClient):
262-    yield from _unique_user(session, api_client)
263-
264-
265-@fixture(scope="module")
266-def unique_user(session: Session, api_client: TestClient):
267-    yield from _unique_user(session, api_client)
152:def test_password_reset_deletes_all_user_tokens(unique_user: TestUser, api_client: TestClient):
````
</details>

**18. Bash** 
````
mkdir -p /tmp/mutwork && cd /work/mealie && rm -rf /tmp/mut && mkdir /tmp/mut && git archive HEAD | tar -x -C /tmp/mut && cd /tmp/mut && /work/mealie/.venv/bin/python -c "import mealie;print(mealie.__file__)"; timeout 500 /work/mealie/.venv/bin/python -m pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/admin_tests/test_admin_group_actions.py tests/unit_tests/repository_tests/test_user_repository.py 2>&1 | tail -5
grep -n "recipes\b.*relationship\|RecipeModel" -A2 mealie/db/models/group/group.py; grep -n "user_id\|class " mealie/db/models/household/mealplan.py mealie/db/models/recipe/shared.py mealie/db/models/recipe/comment.py mealie/db/models/recipe/recipe_timeline.py mealie/db/models/users/user_to_recipe.py mealie/db/models/users/users.py | head -50; grep -n "def update_recipe_rating\|def update_rating\|rating" mealie/db/models/users/user_to_recipe.py
````
<details><summary>result, 3546 chars</summary>

````
/tmp/mut/mealie/__init__.py
[INFO|migration|L611] 2027-01-01T19:47:39: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T19:47:39: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T19:47:39: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T19:47:39: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T19:47:39: Generating Default User
26:    from ..recipe import IngredientFoodModel, IngredientUnitModel, RecipeModel, Tag, Tool
27-    from ..users import User
28-    from .exports import GroupDataExportsModel
--
64:    recipes: Mapped[list[RecipeModel]] = orm.relationship(
65:        "RecipeModel", back_populates="group", cascade="all, delete-orphan"
66-    )
67-
mealie/db/models/household/mealplan.py:30:class GroupMealPlanRules(BaseMixins, SqlAlchemyBase):
mealie/db/models/household/mealplan.py:55:class GroupMealPlan(SqlAlchemyBase, BaseMixins):
mealie/db/models/household/mealplan.py:69:    user_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("users.id"), index=True)
mealie/db/models/recipe/shared.py:21:class RecipeShareTokenModel(SqlAlchemyBase, BaseMixins):
mealie/db/models/recipe/comment.py:16:class RecipeComment(SqlAlchemyBase, BaseMixins):
mealie/db/models/recipe/comment.py:29:    user_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
mealie/db/models/recipe/comment.py:30:    user: Mapped[User] = orm.relationship("User", back_populates="comments", single_parent=True, foreign_keys=[user_id])
mealie/db/models/recipe/recipe_timeline.py:19:class RecipeTimelineEvent(SqlAlchemyBase, BaseMixins):
mealie/db/models/recipe/recipe_timeline.py:31:    user_id: FilterableColumn[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
mealie/db/models/recipe/recipe_timeline.py:33:        "User", back_populates="recipe_timeline_events", single_parent=True, foreign_keys=[user_id]
mealie/db/models/users/user_to_recipe.py:17:class UserToRecipe(SqlAlchemyBase, BaseMixins):
mealie/db/models/users/user_to_recipe.py:19:    __table_args__ = (UniqueConstraint("user_id", "recipe_id", name="user_id_recipe_id_rating_key"),)
mealie/db/models/users/user_to_recipe.py:22:    user_id = Column(GUID, ForeignKey("users.id"), index=True, primary_key=True)
mealie/db/models/users/users.py:27:class LongLiveToken(SqlAlchemyBase, BaseMixins):

... [1046 more characters]
````
</details>

**19. Bash** 
````
cd /tmp/mut && timeout 500 /work/mealie/.venv/bin/python -m pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/admin_tests/test_admin_group_actions.py tests/unit_tests/repository_tests/test_user_repository.py 2>&1 | grep -E "passed|failed|^FAILED" | tail -8
````
<details><summary>result, 35 chars</summary>

````
Shell cwd was reset to /work/mealie
````
</details>

**20. Bash** 
````
cd /tmp/mut && timeout 500 /work/mealie/.venv/bin/python -m pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests/test_admin_user_actions.py tests/integration_tests/admin_tests/test_admin_group_actions.py tests/unit_tests/repository_tests/test_user_repository.py > /tmp/mutwork/base.log 2>&1; echo rc=$?; grep -vE "^\[INFO" /tmp/mutwork/base.log | tail -15
````
<details><summary>result, 442 chars</summary>

````
rc=0
bringing up nodes...
bringing up nodes...

.........................                                                [100%]
[WARNING|settings|L110] 2027-01-01T19:48:09: Secrets directory '/run/secrets' does not exist
[WARNING|settings|L110] 2027-01-01T19:48:12: Secrets directory '/run/secrets' does not exist
[WARNING|settings|L110] 2027-01-01T19:48:12: Secrets directory '/run/secrets' does not exist
Shell cwd was reset to /work/mealie
````
</details>

**21. Bash** 
````
cat > /tmp/mutwork/mutate.py <<'EOF'
import subprocess, sys, pathlib, re
R = pathlib.Path("/tmp/mut")
repo = "mealie/repos/repository_users.py"
route = "mealie/routes/admin/admin_management_users.py"
users = "mealie/db/models/users/users.py"
group = "mealie/db/models/group/group.py"
ANCHOR = "        entry = super().delete(value, match_key)\n"

def heir(code):
    """before the delete: run code with u (the user) and h (housemate, else group member)"""
    return (repo, ANCHOR,
        "        from sqlalchemy import update, delete\n"
        "        from mealie.db.models.household.mealplan import GroupMealPlan\n"
        "        from mealie.db.models.recipe.comment import RecipeComment\n"
        "        from mealie.db.models.recipe.recipe_timeline import RecipeTimelineEvent\n"
        "        from mealie.db.models.recipe.shared import RecipeShareTokenModel\n"
        "        u = self._query_one(value, match_key)\n"
        "        h = self.session.execute(select(User).filter(User.group_id == u.group_id, User.id != u.id)"
        ".order_by((User.household_id == u.household_id).desc())).scalars().first()\n"
        + code + ANCHOR)

def keep(model):
    return heir(f"        if h: self.session.execute(update({model}).where({model}.user_id == u.id).values(user_id=h.id))\n")

def nocascade(rel):
    # the relationship no longer deletes: rows are left without their user
    return (users, rel, rel.replace("**sp_args)", 'cascade="save-update")').replace(', order_by="GroupMealPlan.date"', ''))

M = {
 "no_409": [(route, "if recipe_count := self.repo.count_recipes_blocking_delete(item_id):", "if recipe_count := 0:")],
 "count_current_group_only": [(repo, "filter(RecipeModel.user_id == user_id)", "filter(RecipeModel.user_id == user_id, RecipeModel.group_id == select(User.group_id).filter(User.id == user_id).scalar_subquery())")],
 "picture_removed_before_refusal": [(route, "            message = self.t(", "            import shutil\n            from mealie.schema.user.user import PrivateUser\n            shutil.rmtree(PrivateUser.get_directory(item_id))\n            message = self.t(")],
 "mealplans_removed_before_refusal": [(route, "            message = self.t(", "            from mealie.db.models.household.mealplan import GroupMealPlan\n            self.session.query(GroupMealPlan).filter(GroupMealPlan.user_id == item_id).delete()\n            self.session.commit()\n            message = self.t(")],
 "demo_counts": [(repo, "        if self._is_protected_demo_user(user_id):\n            return 0\n", "")],
 "favorites_not_viewonly": [(users, "        viewonly=True,\n        overlaps=\"recipe,rated_by,rated_recipes\",", "        overlaps=\"recipe,rated_by,rated_recipes\",")],
 "comments_kept": [keep("RecipeComment")],
 "events_kept": [keep("RecipeTimelineEvent")],
 "mealplans_kept_handed_on": [keep("GroupMealPlan")],
 "mealplans_kept_by_housemate_only": [heir("        if h and h.household_id == u.household_id: self.session.execute(update(GroupMeal
... [2708 more characters]
````
<details><summary>result, 1609 chars</summary>

````
no_409 1 ['test_delete_moved_user_with_recipes_in_former_group_is_refused', 'test_delete_user_with_recipes_is_refused[1-This user still owns 1 recipe, which has to be handed over or deleted first]', 'test_delete_user_with_recipes_is_refused[2-This user still owns 2 recipes, which have to be handed over or deleted first]']
count_current_group_only 1 ['test_delete_moved_user_with_recipes_in_former_group_is_refused']
picture_removed_before_refusal 0 []
mealplans_removed_before_refusal 1 ['test_delete_user_with_recipes_is_refused[1-This user still owns 1 recipe, which has to be handed over or deleted first]', 'test_delete_user_with_recipes_is_refused[2-This user still owns 2 recipes, which have to be handed over or deleted first]']
demo_counts 1 ['test_demo_default_user_with_recipes_is_left_as_is']
favorites_not_viewonly 1 ['test_delete_user_with_rated_and_favorited_recipe']
comments_kept 1 ['test_delete_user_after_handing_over_and_deleting_recipes']
events_kept 1 ['test_delete_user_after_handing_over_and_deleting_recipes']
mealplans_kept_handed_on 1 ['test_delete_user_after_handing_over_and_deleting_recipes']
mealplans_kept_by_housemate_only 0 []
mealplans_not_cascaded 0 []
share_links_removed 1 ['test_delete_user_after_handing_over_and_deleting_recipes']
average_recalculated 1 ['test_delete_user_after_handing_over_and_deleting_recipes', 'test_delete_user_with_rated_and_favorited_recipe']
api_tokens_kept 0 []
reset_tokens_kept 0 []
self_delete_refused 0 []
admin_delete_refused 0 []
group_recipes_not_cascaded 1 ['test_admin_delete_group_with_recipes']
Shell cwd was reset to /work/mealie
````
</details>

Most switched-off behaviours do make a test fail, but a few don't. I'm now comparing those against the old tests on `main`, and checking why the picture assertion didn't catch anything.


**22. Bash** 
````
grep -n "def get_directory" -A8 mealie/schema/user/user.py; rm -rf /tmp/mutmain && mkdir /tmp/mutmain && git archive main | tar -x -C /tmp/mutmain
cd /tmp/mutwork && sed -e 's#"/tmp/mut"#"/tmp/mutmain"#' mutate.py > mutate_main.py && timeout 400 /work/mealie/.venv/bin/python -I mutate_main.py mealplans_kept_by_housemate_only mealplans_kept_handed_on mealplans_not_cascaded
````
<details><summary>result, 921 chars</summary>

````
223:    def get_directory(user_id: UUID4 | str) -> Path:
224-        user_dir = get_app_dirs().USER_DIR / str(user_id)
225-        user_dir.mkdir(parents=True, exist_ok=True)
226-        return user_dir
227-
228-    @property
229-    def is_locked(self) -> bool:
230-        if self.locked_at is None:
231-            return False
--
269:    def get_directory(id: UUID4) -> Path:
270-        group_dir = get_app_dirs().GROUPS_DIR / str(id)
271-        group_dir.mkdir(parents=True, exist_ok=True)
272-        return group_dir
273-
274-    @staticmethod
275-    def get_export_directory(id: UUID) -> Path:
276-        export_dir = GroupOut.get_directory(id) / "export"
277-        export_dir.mkdir(parents=True, exist_ok=True)
mealplans_kept_by_housemate_only 1 ['test_delete_user_prefers_admin']
mealplans_kept_handed_on 1 ['test_delete_user_prefers_admin']
mealplans_not_cascaded 0 []
Shell cwd was reset to /work/mealie
````
</details>

**Four things to put right before the merge.** The code does what you asked. The problems are in the tests and in one spec rule. I changed nothing in the repository; I switched behaviours off in throwaway copies. The 25 tests in the three affected files pass unchanged.

1. **A meal plan check got weaker** (`tests/integration_tests/admin_tests/test_admin_user_actions.py`, `test_delete_user_after_handing_over_and_deleting_recipes`).
   - I made a deleted user's meal plan entries pass to someone in the same household instead of being removed. The old test on `main` failed; no test on the branch does.
   - The deleted user is now the only member of their household, and the meal plan is read from another household.
   - Add a second member to that household and read the meal plan as them. This protects "Deleting a recipe or a user removes their entries".

2. **The "picture is not deleted" check can't fail** (same file, `test_delete_user_with_recipes_is_refused`).
   - `PrivateUser.get_directory()` creates the folder before `.exists()` looks for it.
   - I deleted the folder before the 409 was raised, and every test still passed.
   - Check that `profile.webp` exists, using a path that doesn't create the folder. This is the "nothing is deleted" part of the new rule.

3. **The new rule contradicts demo mode** (`spec/product/accounts/administration/managing-users-and-households.md`, "A user who owns recipes cannot be deleted").
   - It says any user who owns recipes gets 409.
   - The demo's default user gets 200 and is left as it was, which the code does on purpose and a new test checks.
   - Name that exception in the rule, linked both ways with "In demo mode the default user cannot be changed".

4. **Some changed spec sentences have no test.** These gaps were there before this branch, but `spec/README.md` asks for a test for every sentence a change touches. Each of these changes left the tests green:

   | Change I made | Entry that should have caught it |
   |---|---|
   | API tokens passed to another user instead of removed | "A deleted account leaves no tokens and no picture" (`accounts-and-profiles.md`) |
   | Reset tokens passed on the same way | same entry |
   | Deleting your own account refused | "Administrators are not stopped from deleting themselves" (same file) |
   | Deleting any administrator refused | "Administrators can delete administrators, themselves included" (`managing-users-and-households.md`) |

**For the owner**
- **New in `product/` beyond your wording:** under "A user who owns recipes cannot be deleted", recipes in any group count, including a group the user has since left. Administrators can't delete themselves either while they own recipes.
- **Decisions changed:** none.
- **Kinds of verification changed:** none, and there is nothing new to check by hand.

**Not blocking, but worth knowing:** for recipes left in a former group, the 409 message doesn't say which group they are in. The administrator may have to move the user back (the web app can't do that) or have an administrator of that group deal with them.
