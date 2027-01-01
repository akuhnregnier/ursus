# 0-303 / review


**1. Bash** 
````
cat spec/README.md && ls spec && git status --short | head && git log --oneline main..HEAD && git diff main...HEAD --stat
````
<details><summary>result, 10669 chars</summary>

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
... [8169 more characters]
````
</details>

**2. Bash** 
````
git diff main...HEAD -- . ':!tests'; git log main..HEAD --format=%B
````
<details><summary>result, 11579 chars</summary>

````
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
index 7634b3f..19e45df 100644
--- a/mealie/repos/repository_users.py
+++ b/mealie/repos/repository_users.py
@@ -2,7 +2,7 @@ import random
 import shutil
 
 from pydantic import UUID4
-from sqlalchemy import select, update
+from sqlalchemy import func, select
 
 from mealie.assets import users as users_assets
 from mealie.core.config import get_app_settings
@@ -54,45 +54,30 @@ class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
         return super().update(match_value, new_data)
 
     def delete(self, value: str | UUID4, match_key: str | None = None) -> PrivateUser:
-        if settings.IS_DEMO:
-            user_to_delete = self.get_one(value, match_key)
-            if user_to_delete and user_to_delete.is_default_user:
-                # do not update the default user in demo mode
-                return user_to_delete
+        if user_to_keep := self._get_protected_demo_user(value, match_key):
+            return user_to_keep
 
-        self._reassign_recipes(self._query_one(value, match_key))
         entry = super().delete(value, match_key)
         # Delete the user's directory
         shutil.rmtree(PrivateUser.get_directory(value))
         return entry
 
-    def _reassign_recipes(self, user: User) -> None:
-        """
-        Gives the recipes of the user to another user of the group that holds each recipe.
-        A recipe gets its household from its owner, so the query prefers a user of the same household.
-        """
-        stmt = select(RecipeModel.group_id).filter(RecipeModel.user_id == user.id).distinct()

... [9079 more characters]
````
</details>

**3. Bash** 
````
git diff main...HEAD -- tests; find spec -type f | xargs wc -c; grep -rnE '^#{1,3} ' spec
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (79.8KB). Full output saved to: /root/.claude/projects/-work-mealie/c02836c5-8a09-4f35-94c3-bb3f716e56f1/tool-results/bf2n5kprs.txt

Preview (first 2KB):
diff --git a/tests/integration_tests/admin_tests/test_admin_group_actions.py b/tests/integration_tests/admin_tests/test_admin_group_actions.py
index 2afee51..5463664 100644
--- a/tests/integration_tests/admin_tests/test_admin_group_actions.py
+++ b/tests/integration_tests/admin_tests/test_admin_group_actions.py
@@ -192,6 +192,9 @@ def test_admin_delete_group_with_recipes(session: Session, api_client: TestClien
     response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
     assert response.status_code == 201
 
+    response = api_client.delete(api_routes.recipes_slug(response.json()), headers=user.token)
+    assert response.status_code == 200
+
     response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
     assert response.status_code == 200
 
diff --git a/tests/integration_tests/admin_tests/test_admin_user_actions.py b/tests/integration_tests/admin_tests/test_admin_user_actions.py
index f9eb604..8ebdd8e 100644
--- a/tests/integration_tests/admin_tests/test_admin_user_actions.py
+++ b/tests/integration_tests/admin_tests/test_admin_user_actions.py
@@ -1,5 +1,6 @@
 from datetime import UTC, datetime
 
+import pytest
 from fastapi.testclient import TestClient
 
 from mealie.core.config import get_app_settings
@@ -138,8 +139,8 @@ def test_self_promote_admin(api_client: TestClient, unique_user: TestUser):
     assert response.status_code == 403
 
 
-def test_delete_user(api_client: TestClient, admin_token, unique_user: TestUser):
-    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
+def test_delete_user(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):
+    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
     assert response.status_code == 200
 
 
@@ -176,9 +177,7 @@ def test_delete_user_with_multiple_mealplans_and_shopping_lists(
...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/c02836c5-8a09-4f35-94c3-bb3f716e56f1/tool-results/bf2n5kprs.txt",
 "limit": 330
}
````
<details><summary>result, 18927 chars</summary>

````
1	diff --git a/tests/integration_tests/admin_tests/test_admin_group_actions.py b/tests/integration_tests/admin_tests/test_admin_group_actions.py
2	index 2afee51..5463664 100644
3	--- a/tests/integration_tests/admin_tests/test_admin_group_actions.py
4	+++ b/tests/integration_tests/admin_tests/test_admin_group_actions.py
5	@@ -192,6 +192,9 @@ def test_admin_delete_group_with_recipes(session: Session, api_client: TestClien
6	     response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
7	     assert response.status_code == 201
8	 
9	+    response = api_client.delete(api_routes.recipes_slug(response.json()), headers=user.token)
10	+    assert response.status_code == 200
11	+
12	     response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
13	     assert response.status_code == 200
14	 
15	diff --git a/tests/integration_tests/admin_tests/test_admin_user_actions.py b/tests/integration_tests/admin_tests/test_admin_user_actions.py
16	index f9eb604..8ebdd8e 100644
17	--- a/tests/integration_tests/admin_tests/test_admin_user_actions.py
18	+++ b/tests/integration_tests/admin_tests/test_admin_user_actions.py
19	@@ -1,5 +1,6 @@
20	 from datetime import UTC, datetime
21	 
22	+import pytest
23	 from fastapi.testclient import TestClient
24	 
25	 from mealie.core.config import get_app_settings
26	@@ -138,8 +139,8 @@ def test_self_promote_admin(api_client: TestClient, unique_user: TestUser):
27	     assert response.status_code == 403
28	 
29	 
30	-def test_delete_user(api_client: TestClient, admin_token, unique_user: TestUser):
31	-    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
32	+def test_delete_user(api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser):
33	+    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
34	     assert response.status_code == 200
35	 
36	 
37	@@ -176,9 +177,7 @@ def test_delete_user_with_multiple_mealplans_and_shopping_lists(
38	     assert response.status_code == 200
39	 
40	 
41	-def test_delete_user_with_rated_and_favorited_recipe(
42	-    api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser
43	-):
44	+def test_delete_user_with_rated_and_favorited_recipe(api_client: TestClient, admin_token):
45	     """
46	     Regression test for https://github.com/mealie-recipes/mealie/issues/8121
47	 
48	@@ -188,18 +187,18
... [16427 more characters]
````
</details>

**5. Bash** 
````
grep -rniE 'delet(e|es|ed|ing|ion)[^.]*\b(user|account|member|household|group)|\b(user|account|owner)s?\b[^.]*delet|recipes? pass|reassign|hand(s|ed)? ?over|new owner|without (an )?owner|owner (is )?gone' spec | cut -c1-400
````
<details><summary>result, 16312 chars</summary>

````
spec/README.md:68:- Questions to the owner go into `open.md` beside this file: a heading that names the entry, what it says, what the code does, and what each answer would mean, in a few lines without code. Only what this change raises and only what blocks it. CI stays red while the file exists. The owner answers in it; then carry the answers out and delete it.
spec/product/accounts/administration/general.md:43:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
spec/product/accounts/administration/managing-users-and-households.md:13:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
spec/product/accounts/administration/managing-users-and-households.md:41:A group or household that still has users cannot be deleted: the answer is 400.
spec/product/accounts/administration/managing-users-and-households.md:78:#### A user who owns recipes cannot be deleted
spec/product/accounts/administration/managing-users-and-households.md:80:While a user owns recipes, in whatever group, DELETE /api/admin/users/{id} answers 409 and nothing is deleted.
spec/product/accounts/administration/managing-users-and-households.md:81:detail.message says how many recipes have to be handed over or deleted first.
spec/product/accounts/administration/managing-users-and-households.md:99:When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
spec/product/accounts/administration/managing-users-and-households.md:106:When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.
spec/product/accounts/administration/managing-users-and-households.md:112:An administrator can create, read, change and delete the AI providers of any group, and override or reset that group's AI prompts.
spec/product/accounts/administration/managing-users-and-households.md:118:The calls under /api/admin/groups and /api/admin/households list, read, create, edit and delete the groups and households of the installation.
spec/product/accounts/administration/managing-users-and-households.md:130:Reading, or deleting, a group, household or user by an id that does not exist answers 404.
spec/product/accounts/administration/managing-users-and-households.md:175:#### Deleting a group 
... [13812 more characters]
````
</details>

**6. Bash** 
````
grep -rnE 'users\.delete\(|_reassign|count_recipes|delete_one\(|repos\.users|admin_users_item_id' mealie docs frontend/app --include=*.py --include=*.md --include=*.vue --include=*.ts | grep -iE 'user' | head -50; cat mealie/routes/admin/admin_management_users.py mealie/repos/repository_users.py; sed -n 1,80p mealie/lang/providers.py; ls mealie/lang; cat mealie/pkgs/i18n/json_provider.py
````
<details><summary>result, 16410 chars</summary>

````
mealie/services/user_services/registration_service.py:47:        return self.repos.users.create(new_user)  # type: ignore
mealie/services/user_services/registration_service.py:83:        if self.repos.users.get_by_username(registration.username):
mealie/services/user_services/registration_service.py:85:        elif self.repos.users.get_one(registration.email, "email"):
mealie/services/user_services/user_service.py:14:        return self.repos.users.get_locked_users()
mealie/services/user_services/user_service.py:34:        return self.repos.users.update(user.id, user)
mealie/services/user_services/user_service.py:39:        return self.repos.users.update(user.id, user)
mealie/services/recipe/recipe_service.py:251:        query = self.repos.users.get_one(user_id)
mealie/services/recipe/recipe_service.py:691:            new_owner = self.repos.users.get_one(new_user_id)
mealie/services/scheduler/tasks/create_timeline_events.py:43:        user = repos.users.get_one(mealplan.user_id)
mealie/repos/repository_users.py:65:    def count_recipes_blocking_delete(self, user_id: UUID4) -> int:
mealie/scripts/make_admin.py:16:        user = repos.users.get_one(confirmed, "email")
mealie/scripts/make_admin.py:22:        repos.users.update(user.id, user)
mealie/scripts/change_password.py:19:        user = repos.users.get_one(confirmed, "email")
mealie/scripts/change_password.py:41:        repos.users.update_password(user.id, hashed_password)
mealie/scripts/change_password.py:44:            repos.users.update(user.id, user)
mealie/core/dependencies/dependencies.py:123:    user = repos.users.get_one(token_data.user_id, "id", any_case=False)
mealie/core/security/providers/openid_provider.py:122:                user = repos.users.create(
mealie/core/security/providers/openid_provider.py:147:            repos.users.update(user.id, user)
mealie/core/security/providers/openid_provider.py:275:            user = repos.users.get_one(user_id)
mealie/core/security/providers/openid_provider.py:293:            repos.users.patch(user_id, {"cache_key": cache.new_key(), "external_avatar_hash": picture_hash})
mealie/core/security/providers/reverse_proxy_provider.py:35:            user = repos.users.create(
mealie/routes/admin/admin_management_users.py:25:        return self.repos.users
mealie/routes/admin/admin_management_users.py:46:        if self.repos.users.get_by_username(data.username):
mealie/routes/admin/admin_management_users.py:48:        elif self.repos.users.get_one(data.email,
... [13910 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/spec && cat technical/*.md; cat product/accounts/administration/general.md product/accounts/general.md product/accounts/users/general.md; sed -n 1,75p product/accounts/administration/managing-users-and-households.md; sed -n 100,200p product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 19840 chars</summary>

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
... [17340 more characters]
````
</details>

**8. Bash** 
````
cat product/general.md product/cooking/recipes/general.md
````
<details><summary>result, 21940 chars</summary>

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

Verified by: integration test (test_copy_mealplan_is_household_scoped, test_notifier_update_cannot_move_household)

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

Where the product and not a person picks what is deleted, the call deletes only with confirm set to
... [19440 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie && cat spec/product/cooking/recipes/recipe-basics/general.md; sed -n 80,110p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 670,720p mealie/services/recipe/recipe_service.py; sed -n 240,270p mealie/services/recipe/recipe_service.py; grep -n "def can_update\|def can_delete\|def _can\|def can_" -A18 mealie/services/recipe/recipe_service.py | head -90; grep -rn "user_id" mealie/db/models/recipe/recipe.py; sed -n 175,215p tests/integration_tests/admin_tests/test_admin_group_actions.py; grep -rn "test_admin_delete_group_with_recipes" -B8 spec
````
<details><summary>result, 14956 chars</summary>

````
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Goals

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

## Rules

### Who may change a recipe

A recipe may be changed by its owner and by an admin.
Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
Only the owner locks or unlocks a recipe, not even an admin.
The exception is when the recipe was last made, which any user of the group records for their own household.

Verified by: integration test (test_update_recipes_in_other_households, test_user_clear_last_made, test_user_locked_recipe, test_user_update_last_made)

### Only the owner or an admin deletes a recipe

A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
Anyone else gets 403.

Verified by: integration test (test_delete_recipes_from_other_households, test_other_user_bulk_delete, test_other_user_cant_delete_recipe, test_other_user_cant_delete_unlocked_recipe)

### Computed servings come in halves

Servings that the product computes are rounded to the nearest half, and are at least 0.5.
Servings of 0 mean that nobody stated them, and stay 0.
The yield is not rounded this way.

Verified by: integration test

### An old recipe address keeps working

From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
People's bookmarks and links in family chats went dead after a typo was fixed.

Verified by: integration test

### Bulk actions name their recipes

A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
People changed recipes that they had not seen on their screen.

Verified by: end-to-end test

### At most 500 recipes at once

A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
Larger calls ran into timeouts and left people unsure what had happened.

Verified by: integration test

### Nothing was cooked in the f
... [12456 more characters]
````
</details>

**10. Bash** 
````
cat mealie/pkgs/i18n/provider_factory.py; sed -n 176,200p spec/product/cooking/recipes/comments-ratings-sharing/general.md; grep -rnE "RecipeModel|recipes.*user_id|SET user_id" mealie/db/fixes mealie/db/init_db.py mealie/services/backups_v2 2>/dev/null | head; grep -rn "deleteOne\|delete-one\|deleteUser" -A6 frontend/app/pages/admin/manage/users/index.vue | head -40; grep -rn "detail?.message\|detail\.message" frontend/app/plugins frontend/app/composables/api | head
````
<details><summary>result, 3346 chars</summary>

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

Verified by: integration test

#### Deleting a user removes their additions

Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
Share links remain, since they record no creator.

Verified by: integration test (test_delete_user_removes_their_additions)

#### Averages are not recalculated on user deletion

After a user is deleted, the recipes they rated keep the old average until another rating record of the recipe is added or changed.

Verified by: integration test

#### A copy starts without history

Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.

Verified by: integration test

#### Daily removal of expired links

Once a day every share link whose expiry has passed is deleted, in all groups, without notification.
mealie/db/fixes/fix_migration_data.py:13:from mealie.db.models.recipe.recipe import RecipeModel
mealie/db/fixes/fix_migration_data.py:74:    recipes = session.query(RecipeModel).all()
mealie/db/fixes/fix_migration_data.py:80:            recipe.name_normalized = RecipeModel.normalize(recipe.name)
mealie/db/fixes/fix_migration_data.py:83:            recipe.description_normalized = RecipeModel.normalize(recipe.description)
mealie/db/fixes/fix_migration_
... [846 more characters]
````
</details>

**11. Bash** 
````
mkdir -p /tmp/rev && cat > /tmp/rev/test_zz_probe.py <<'EOF'
from tests.utils import api_routes
from tests.utils.factories import random_string
from tests.utils.fixture_schemas import TestUser
from mealie.lang.providers import get_all_translations


def test_probe(session, api_client, admin_user: TestUser):
    from tests.integration_tests.admin_tests.test_admin_group_actions import build_unique_user

    user = build_unique_user(session, random_string(), api_client)
    r = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=user.token)
    assert r.status_code == 201
    h = {**admin_user.token, "Accept-Language": "de-DE"}
    r = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=h)
    print("DE", r.status_code, r.json())
    u = api_client.get(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token).json()
    home = api_client.get(api_routes.admin_users_item_id(admin_user.user_id), headers=admin_user.token).json()
    u["group"], u["household"] = home["group"], home["household"]
    r = api_client.put(api_routes.admin_users_item_id(user.user_id), json=u, headers=admin_user.token)
    print("move", r.status_code)
    r = api_client.delete(api_routes.admin_groups_item_id(user.group_id), headers=admin_user.token)
    print("group delete with recipes", r.status_code, r.text[:200])
EOF
cp /tmp/rev/test_zz_probe.py tests/integration_tests/admin_tests/ && uv run --frozen pytest -q -s -p no:logging tests/integration_tests/admin_tests/test_zz_probe.py 2>&1 | grep -E "DE |move|group delete|passed|failed|Error" | head -20; rm tests/integration_tests/admin_tests/test_zz_probe.py; git status --short
````
<details><summary>result, 720 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
[INFO|migration|L611] 2027-01-01T19:45:35: Running upgrade 1825b5225403 -> bcfdad6b7355, remove tool name and slug unique contraints
[INFO|migration|L611] 2027-01-01T19:45:35: Running upgrade b9e516e2d3b3 -> 7cf3054cbbcc, remove instructions index
DE 409 {'detail': {'message': 'exceptions.user-owns-recipes', 'error': True, 'exception': None}}
move 200
group delete with recipes 200 {"name":"grx2740vml","id":"9fd5f701-ace7-427c-a261-de878c80e127","slug":"grx2740vml","categories":[],"webhooks":[],"households":[{"id":"2f406ad1-16b1-435b-b9fe-e37452a6389a","name":"Family"},{"id":"67
````
</details>

I'm reviewing the branch; a probe showed two things worth noting, and I'm doing one last check of the docs.


**12. Bash** 
````
grep -rniE "delet[a-z]* .{0,30}user|user.{0,30}delet|reassign|new owner" docs/docs --include=*.md | grep -vi "changelog\|release" | head; grep -rn "rating" tests/integration_tests/admin_tests/test_admin_user_actions.py; grep -rniE "average|recalculat" tests --include=*.py | grep -i delet | head; git status --short
````
<details><summary>result, 994 chars</summary>

````
docs/docs/news/surveys/2024-october/q13.md:91:> 1 - Ability for the Admin user to rename or delete wrong "foods" or "units" items. (today the only way I found is to use swagger). 2 - Management of "of" in ingredient list. (like in "1 kg of oranges " vs "4 oranges")
docs/docs/news/surveys/2024-october/q10.md:195:> I would like a way to be able to check off meals. For example, I often plan out meals but have something come up and don't make them on a given day. It's then rather difficult to go back and see what recipes I had bought ingredients for. Perhaps, if unchecked, the meal automatically shifts to the next available day (dinner remains dinner, lunch as lunch, etc). Or, praise, there is a section to see skipped meals and quickly reassign to a new day.
197:        api_routes.users_id_ratings_slug(user_id, slug), json={"rating": 5, "isFavorite": True}, headers=user_token
297:        api_routes.users_id_ratings_slug(user_id, recipe["slug"]), json={"rating": 4}, headers=user_token
````
</details>

Three things to put right before the merge, most important first.

1. **Non-English requests get a raw key instead of the sentence** (`mealie/routes/admin/admin_management_users.py:76`, `mealie/pkgs/i18n/json_provider.py`). With `Accept-Language: de-DE`, the 409 answers `detail.message: "exceptions.user-owns-recipes"`, with no count. I ran this to confirm it.
   - This breaks the request and the new rule "detail.message says how many recipes have to be handed over or deleted first".
   - The translator falls back to en-US only for unknown locales, not for keys a locale lacks. Other new keys behave the same until Crowdin fills them in, but here the sentence is the feature.
   - Fall back to en-US for a missing key, and test it with a non-English header. Don't edit the other locale files.

2. **The regression test for deleting a group with recipes no longer has any recipes** (`tests/integration_tests/admin_tests/test_admin_group_actions.py:189`).
   - The change deletes the recipe before deleting the user, so `test_admin_delete_group_with_recipes` no longer covers issue 5007, although the spec still names it as proof.
   - The case can still happen: move the owner to another group instead of deleting them, and the old group keeps the recipe. I ran that, and deleting the group answers 200, so the test can be restored that way.

3. **Two spec statements lost or lack their check** (`tests/integration_tests/admin_tests/test_admin_user_actions.py`, `test_delete_user_removes_their_additions`).
   - The old test asserted that the recipe still showed `rating == 4` after the user was deleted. That checked "Averages are not recalculated on user deletion". The assertion is gone, and I found no other test for it.
   - `spec/product/cooking/recipes/comments-ratings-sharing/general.md` names the new test as proof that ratings and favourites are deleted. It sets them but never checks that they are gone, so it would pass if they stayed.

**For the owner** (not a merge blocker): recipe calls only reach the caller's own group. An administrator from another group therefore can't hand over or delete the user's recipes without first getting into that group, for example by moving there or moving the user. This also applies to a moved user whose recipes stayed in the old group.

**What the spec now says beyond the request**
- "A user who owns recipes cannot be deleted": recipes in any group count, including ones left behind by a move.
- Same entry: the default user in demo mode is still answered as before, even if they own recipes.
- "Administrators can delete administrators, themselves included": an administrator who owns recipes is refused too.

No decisions changed. No kinds of verification changed, and there is nothing new to check by hand.
