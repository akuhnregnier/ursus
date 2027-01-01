# 0-302 / review


**1. Bash** 
````
cat spec/README.md && git status --short && git log --oneline -8 && git diff --stat main...HEAD
````
<details><summary>result, 10623 chars</summary>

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
... [8123 more characters]
````
</details>

**2. Bash** 
````
git log -1 --format=%B && git diff main...HEAD
````
<details><summary>result, 27472 chars</summary>

````
feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} answers 409 while the user owns recipes.
The message gives the number of recipes. The server does not give the
recipes to a different user.

An administrator must give the recipes to a different user, or delete
them, before the server can delete the account.

diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..da3c1ab 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "user-owns-recipes": "This user still owns {count} recipe, which has to be handed over or deleted before the user can be deleted | This user still owns {count} recipes, which have to be handed over or deleted before the user can be deleted"
     },
     "notifications": {
         "generic-created": "{name} was created",
diff --git a/mealie/repos/repository_users.py b/mealie/repos/repository_users.py
index 7634b3f..27ff0d7 100644
--- a/mealie/repos/repository_users.py
+++ b/mealie/repos/repository_users.py
@@ -2,11 +2,10 @@ import random
 import shutil
 
 from pydantic import UUID4
-from sqlalchemy import select, update
+from sqlalchemy import select
 
 from mealie.assets import users as users_assets
 from mealie.core.config import get_app_settings
-from mealie.db.models.recipe.recipe import RecipeModel
 from mealie.db.models.users.user_to_recipe import UserToRecipe
 from mealie.schema.user.user import PrivateUser, UserRatingOut
 
@@ -60,40 +59,11 @@ class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
                 # do not update the default user in demo mode
                 return user_to_delete
 
-        self._reassign_recipes(self._query_one(value, match_key))
         entry = super().delete(value, match_key)
         # Delete the user's directory
         shutil.rmtree(PrivateUser.get_directory(value))
         return entry
 
-    def _reassign_recipes(self, user: User) -> None:
-        """
-        Gives the recipes of the user to another user of the group that holds each rec
... [24972 more characters]
````
</details>

**3. Bash** 
````
find spec -type f | sort && grep -rnE '^#{1,3} ' spec/ | cut -c1-200
````
<details><summary>result, 2175 chars</summary>

````
<persisted-output>
Output too large (63.6KB). Full output saved to: /root/.claude/projects/-work-mealie/c251aa55-8f51-4caa-9e97-ff99b107f3c3/tool-results/bxszx5t6c.txt

Preview (first 2KB):
spec/README.md
spec/product/accounts/administration/ai-and-first-time-setup.md
spec/product/accounts/administration/backups-and-maintenance.md
spec/product/accounts/administration/general.md
spec/product/accounts/administration/managing-users-and-households.md
spec/product/accounts/administration/scheduled-tasks.md
spec/product/accounts/general.md
spec/product/accounts/users/accounts-and-profiles.md
spec/product/accounts/users/external-sign-in.md
spec/product/accounts/users/general.md
spec/product/accounts/users/passwords-and-api-tokens.md
spec/product/accounts/users/registration.md
spec/product/accounts/users/sign-in-and-sessions.md
spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
spec/product/cooking/foods-units-labels/general.md
spec/product/cooking/foods-units-labels/matching-and-measures.md
spec/product/cooking/foods-units-labels/merging-and-seeding.md
spec/product/cooking/foods-units-labels/stored-data-and-api.md
spec/product/cooking/general.md
spec/product/cooking/households/general.md
spec/product/cooking/households/members-and-invitations.md
spec/product/cooking/households/preferences-and-profile.md
spec/product/cooking/households/webhooks-notifiers-actions.md
spec/product/cooking/meal-plan/entries-and-copies.md
spec/product/cooking/meal-plan/feed-webhooks-and-history.md
spec/product/cooking/meal-plan/general.md
spec/product/cooking/meal-plan/planner-pages.md
spec/product/cooking/meal-plan/random-meals-and-rules.md
spec/product/cooking/public-access/exploring-public-groups.md
spec/product/cooking/public-access/general.md
spec/product/cooking/public-access/group-settings.md
spec/product/cooking/public-access/shared-recipes-and-media.md
spec/product/cooking/public-access/visitors-in-the-web-app.md
spec/product/cooking/recipes/comments-ratings-sharing/comments.md
spec/product/cooking/recipes/comments-ratings-sharing/general.md
spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat spec/product/accounts/administration/managing-users-and-households.md; cat spec/product/accounts/users/accounts-and-profiles.md
````
<details><summary>result, 27131 chars</summary>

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

Verified by: integration test (test_admin_delete_group, test_admin_delete_group_with_recipes, test_home_group_not_deletable, test_home_household_not_deletable)

#### A new group comes with preferences and a default household

When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.

Verified by: integration test (test_admin_create_group)

#### A new household takes its privacy from its group

When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.

Verified by: integration test (test_admin_create_household)

#### Editing a group or household changes its name and settings only

An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences.
A household stays in its group.
Parts left out, and an empty name, change nothing.

Verified by: integration test (test_
... [24631 more characters]
````
</details>

**5. Bash** 
````
grep -rniE 'delet[a-z]* .*(user|account|member)|(user|account|member)[^.]*(delet|remov)|owner|pass(es)? to|hand(ed|s)? over|own(s|ed)? ' spec/ | grep -v 'managing-users-and-households\|accounts-and-profiles' | cut -c1-300; cat spec/product/accounts/administration/general.md spec/product/accounts/general.md spec/product/accounts/users/general.md; ls spec/technical; cat spec/technical/general*.md; cat spec/glossary.md | head -80
````
<details><summary>result, 2089 chars</summary>

````
<persisted-output>
Output too large (76.7KB). Full output saved to: /root/.claude/projects/-work-mealie/c251aa55-8f51-4caa-9e97-ff99b107f3c3/tool-results/bcr220ra6.txt

Preview (first 2KB):
spec/README.md:7:| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
spec/README.md:8:| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
spec/README.md:9:| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
spec/README.md:20:A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.
spec/README.md:26:  - in `product/`, every `general*.md` on the way down to your subject, and the files of your subject;
spec/README.md:35:- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
spec/README.md:37:- A file has at most 30 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries, changes no sentence and says `Spec: moved` and `Code: none (moved)`. What a `general.md` can't hold goes to a `general-<subject>.md` beside it, so that nobody mis
spec/README.md:56:- For a new entry, whoever builds chooses the kind, unless the owner named one, and tells the owner about every manual check.
spec/README.md:57:- For an entry that stands here already, whoever builds may only change to a kind that would notice at least the same faults, and tells the owner. Before anything weaker, a kind left out, or a change to a manual check, ask the owner.
spec/README.md:66:- **The code moved first:** write down what changed, as the right kind of entry. But code is no proof of what was meant: where it breaks a rule or constraint that stands here and no commit message says that it goes, change neither, and ask the owner.
...
</persisted-output>
````
</details>

**6. Bash** 
````
cat mealie/routes/admin/admin_management_users.py mealie/repos/repository_users.py; cat mealie/lang/providers.py; cat mealie/pkgs/i18n/*provider*.py mealie/pkgs/i18n/*local*.py 2>/dev/null; cat mealie/schema/response/responses.py; grep -rnE 'repos\.users\.delete|users\.delete\(|\.delete_one\(|delete_all\(' mealie --include=*.py | grep -i user; grep -rn 'def count_all' -A20 mealie/repos/repository_generic.py; grep -n 'user_id\|ForeignKey' mealie/db/models/recipe/recipe.py mealie/db/models/users/users.py
````
<details><summary>result, 17292 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import UUID4

from mealie.core import security
from mealie.lang.providers import get_locale_provider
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

    def _owns_recipes_message(self, count: int) -> str:
        key = "exceptions.user-owns-recipes"
        message = self.t(key, count=count)
        if message == key:  # not translated yet, and the key wouldn't tell how many recipes there are
            message = get_locale_provider("en-US").t(key, count=count)

        return message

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
        return self.
... [14792 more characters]
````
</details>

**7. Bash** 
````
cat mealie/services/recipe/recipe_service.py | grep -n 'user_id\|userId\|def _pre_update_check\|def can_\|can_delete\|can_update\|def delete_one\|def update_one\|def patch_one' ; grep -rn 'user_id\|def ' mealie/services/household_services/*perm* mealie/services/recipe/*perm* 2>/dev/null | head -60; grep -rniE 'owner|hand(ed|s)? ?over|recipes? of (a|the) (deleted )?user|userId' spec/product spec/technical | cut -c1-260 | grep -vi 'reset token'
````
<details><summary>result, 11942 chars</summary>

````
83:    def can_delete(self, recipe_slugs: list[str]) -> bool:
87:        # Deletion requires ownership; collaborative editing rules (can_update) do not apply
95:                model.user_id == self.user.id,
100:    def can_update(self, recipe_slugs: list[str]) -> bool:
111:                            WHEN r.user_id = :user_id THEN 1
127:                END AS all_can_update
130:            LEFT JOIN users u ON u.id = r.user_id
140:                "user_id": self.repos.uuid_to_str(self.user.id),
149:    def can_lock_unlock(self, recipe: RecipeOut) -> bool:
150:        return recipe.user_id == self.user.id
183:        additional_attrs["user_id"] = self.user.id
231:                    user_id=self.user.id,
240:            user_id=new_recipe.user_id,
250:    def _transform_user_id(self, user_id: str) -> str:
251:        query = self.repos.users.get_one(user_id)
253:            return user_id
405:            if key == "user_id":
406:                return self._transform_user_id(str(data))
630:    def _pre_update_check(self, slug_or_id: str | UUID, new_data: RecipeDraft) -> RecipeOut:
650:        if not self.can_update([recipe.slug]):
673:        new_user_id = (
674:            new_data.user_id if new_data.user_id is not None and str(new_data.user_id) != str(recipe.user_id) else None
682:        if new_user_id is None and new_household_id is None:
685:        if not self.user.admin and str(recipe.user_id) != str(self.user.id):
690:        if new_user_id is not None:
691:            new_owner = self.repos.users.get_one(new_user_id)
693:                raise exceptions.NoEntryFound(f"User with id '{new_user_id}' not found in this group")
769:    def update_one(self, slug_or_id: str | UUID, update_data: RecipeDraft) -> RecipeOut:
791:        if not self.can_update([recipe.slug]):
801:        if not self.can_update([recipe.slug]):
810:    def patch_one(self, slug_or_id: str | UUID, patch_data: RecipeDraft) -> RecipeOut:
828:    def delete_one(self, slug_or_id: str | UUID) -> RecipeOut:
834:        if not self.can_delete(recipe_slugs):
spec/product/accounts/administration/managing-users-and-households.md:80:While a user owns recipes, in whichever group, deleting the account answers 409 with a sentence in detail.message that says how many recipes have to be handed over or deleted first, and n
spec/product/accounts/users/sign-in-and-sessions.md:64:Only its owner can revoke it (another user of the group gets 403); a revoked token answers 401.
spec/product/accounts/use
... [9442 more characters]
````
</details>

**8. Bash** 
````
grep -rniE 'delet[^.]{0,60}(user|account|member)|(user|account|member)s?\b[^.]{0,40}(delet|is gone|leaves|removed)|pass(es|ed)? to|409|detail\.message|language|translat' spec/product spec/technical spec/glossary.md | grep -v 'managing-users-and-households.md\|accounts-and-profiles.md' | cut -c1-250; git ls-files spec | head -0; ls spec/technical
````
<details><summary>result, 27299 chars</summary>

````
spec/product/general.md:28:An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
spec/product/general.md:166:Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
spec/product/general.md:178:#### There is one filter language
spec/product/general.md:180:A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
spec/product/general.md:194:A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.
spec/product/general.md:221:#### Ready-made content comes in the chosen language
spec/product/general.md:223:Any further ready-made content that the product puts into a group or household is written in the locale the request names, with en-US where there is no translation, and stays as written when somebody later switches languag
spec/product/general.md:279:A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need.
spec/product/general.md:321:A call added from now on answers a problem that the caller can fix, such as a wrong input or a missing setting, with a 4xx code and a sentence in detail.message, never with 500.
spec/product/general.md:357:Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
spec/product/general.md:371:In every further way of joining by invitation, one use is taken only when the person has become a member; an attempt answered with an error leaves the number of uses as it was.
spec/product/general.md:385:Every further way of joining by invitation checks the token before it asks for any personal detail, and answers 400 with a sentence in detail.message if it can't be used.
spec/product/accounts/administration/general.md:16:Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and cha
... [24799 more characters]
````
</details>

**9. Bash** 
````
sed -n 1,40p spec/product/general.md; sed -n 185,215p spec/product/general.md; sed -n 260,365p spec/product/general.md; cat spec/technical/translations.md spec/technical/code.md spec/technical/queries.md spec/technical/database.md spec/technical/web-app.md; sed -n 55,75p spec/product/accounts/users/general.md
````
<details><summary>result, 10958 chars</summary>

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
#### Equal entries keep one order

Every list added from now on puts entries that compare equal in its sort field in ascending order of id.
Without that, an entry showed up on two pages and another on none.

Verified by: integration test

#### A change to several existing records is all or nothing

A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.
Half-done changes left people checking entry by entry.

Verified by: integration test

#### Only fields declared filterable can be filtered or sorted on

A query filter or orderBy reaches only fields that are declared filterable, also through relations.
Every field, including any added later, is closed until declared; secrets such as passwords, e-mail addresses and tokens of users are never declared.
A reque
... [8458 more characters]
````
</details>

**10. Bash** 
````
sed -n 155,195p spec/product/cooking/recipes/comments-ratings-sharing/general.md; sed -n 80,95p spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 625,705p mealie/services/recipe/recipe_service.py; sed -n 80,148p mealie/services/recipe/recipe_service.py; sed -n 110,125p spec/product/cooking/shopping-lists/lists-and-items.md; sed -n 35,45p spec/product/accounts/administration/general.md; grep -rn 'detail.message\|detail?.message\|\.detail' frontend/app/pages/admin/manage/users frontend/app/plugins/axios.ts | head; grep -rn 'get_repositories' -A5 mealie/routes/_base/base_controllers.py | head -40
````
<details><summary>result, 10861 chars</summary>

````
Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

Verified by: integration test (test_create_comment_on_recipe_in_other_group, test_create_timeline_event, test_user_can_comment_on_other_household, test_user_can_rate_recipes_in_other_households)

### Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments, timeline events, ratings and favourite marks.

Verified by: integration test (test_delete_recipe_deletes_ratings, test_delete_user_with_rated_and_favorited_recipe)

### What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

Verified by: integration test

#### Deleting a recipe removes its additions

Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.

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

An ingredient may refer to another recipe of the group.
A change that would make a recipe contain itself, directly or through others, is refused with 400.
On PUT, a reference by id or slug that finds no recipe in the group answers 404.

Verified by: integration test (test_recipe_recursion_cycle_three_level, test_recipe_recursion_cycle_two_level, test_recipe_recursion_valid_linear_chain)

#### Handing a recipe to another owner

The owner or an admin may give a recipe to another user or household of the group.
Unless a household is named, the recipe moves to the new owner's household.
Others get 403, and a user of another group is not accepted.

Verified by: integration test (test_owner_change_moves_recipe_to_new_owner_
... [8361 more characters]
````
</details>

I've read the diff and the main spec entries. Now checking the remaining paths: demo mode, other handovers, tests behind changed sentences and the goals.


**11. Bash** 
````
sed -n 248,262p mealie/services/recipe/recipe_service.py; sed -n 400,408p mealie/services/recipe/recipe_service.py; echo ---; grep -rnE '\.user_id *=|values\(user_id|_reassign' mealie --include=*.py | grep -v alembic; echo ---; grep -rnE 'get_directory|api_tokens|long_live' tests/integration_tests/admin_tests tests/integration_tests/user_tests | grep -iE 'delete|exists' | head; echo ---; grep -rniE 'delet[a-z]+ (a |the )?user|(transfer|reassign)' docs/docs frontend/app/lang/messages/en-US.json | grep -v changelog | head -15; echo ---; for f in $(grep -rl '## Goals' spec/product/accounts spec/product/cooking/households spec/product/cooking/general.md spec/product/cooking/recipes/recipe-basics); do echo "== $f"; awk '/^## Goals/{g=1;next}/^## /{g=0}g&&NF' $f; done; sed -n 185,215p tests/integration_tests/admin_tests/test_admin_group_actions.py
````
<details><summary>result, 7316 chars</summary>

````
        return new_recipe

    def _transform_user_id(self, user_id: str) -> str:
        query = self.repos.users.get_one(user_id)
        if query:
            return user_id
        else:
            # default to the current user
            return str(self.user.id)

    def _transform_category_or_tag(self, data: dict, repo: RepositoryGeneric) -> dict | None:
        slug = data.get("slug")
        if not slug:
            # nothing to resolve by, and passing the incoming id through would let the recipe model
            # link, and overwrite, an organizer from another group
                items = [item for item in items if item is not None]
            return items

        elif isinstance(data, str):
            # make sure the user is valid
            if key == "user_id":
                return self._transform_user_id(str(data))

            return data
---
mealie/services/user_services/password_reset_service.py:43:        self.db.session.execute(delete(PasswordResetModel).where(PasswordResetModel.user_id == user_id))
mealie/services/recipe/recipe_service.py:95:                model.user_id == self.user.id,
mealie/services/recipe/recipe_service.py:111:                            WHEN r.user_id = :user_id THEN 1
mealie/services/recipe/recipe_service.py:150:        return recipe.user_id == self.user.id
mealie/services/recipe/recipe_service.py:662:    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
mealie/services/recipe/recipe_service.py:783:        update_data = self._validate_reassignment(recipe, update_data)
mealie/services/recipe/recipe_service.py:813:        patch_data = self._validate_reassignment(recipe, patch_data)
mealie/services/migrations/_migration_base.py:203:            recipe.user_id = self.user.id
mealie/repos/repository_recipes.py:53:        self.user_id = user_id
mealie/repos/repository_recipes.py:85:                    UserToRecipe.user_id == self.user_id,
mealie/repos/repository_recipes.py:90:                .where(UserToRecipe.recipe_id == self.model.id, UserToRecipe.user_id == self.user_id)
mealie/repos/repository_users.py:83:        stmt = select(UserToRecipe).filter(UserToRecipe.user_id == user_id)
mealie/repos/repository_users.py:99:        stmt = select(UserToRecipe).filter(UserToRecipe.user_id == user_id, UserToRecipe.recipe_id == recipe_id)
mealie/db/fixes/fix_migration_data.py:48:                .values(user_id=default_user.id)
mealie/db/models/users/users.py:41:        self.user
... [4816 more characters]
````
</details>

**12. Bash** 
````
grep -rn 'admin_users_item_id' tests | grep delete; grep -rnE '\["rating"\] ==|\.rating ==' tests/integration_tests | head -20; git show main:tests/integration_tests/admin_tests/test_admin_user_actions.py | grep -n 'rating\|profile\|get_directory'; grep -rn 'IS_DEMO' tests | head
````
<details><summary>result, 3453 chars</summary>

````
tests/integration_tests/admin_tests/test_admin_user_actions.py:144:    response = api_client.delete(api_routes.admin_users_item_id(unique_user.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:177:    response = api_client.delete(api_routes.admin_users_item_id(unique_user_fn_scoped.user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:203:    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:251:    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:283:    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:289:    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:326:    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
tests/integration_tests/admin_tests/test_admin_user_actions.py:360:    response = api_client.delete(api_routes.admin_users_item_id(user_id), headers=admin_token)
tests/integration_tests/user_recipe_tests/test_recipe_ratings.py:152:        assert rating["rating"] == expected_ratings_by_recipe_id.pop(recipe_id).rating
tests/integration_tests/user_recipe_tests/test_recipe_ratings.py:186:    assert data["rating"] == rating.rating
tests/integration_tests/user_recipe_tests/test_recipe_ratings.py:210:    assert data["rating"] == initial_rating_value
tests/integration_tests/user_recipe_tests/test_recipe_ratings.py:225:    assert data["rating"] == updated_rating_value
tests/integration_tests/user_recipe_tests/test_recipe_ratings.py:248:    assert data["rating"] == rating_value
tests/integration_tests/user_recipe_tests/test_recipe_ratings.py:263:    assert data["rating"] == rating_value
tests/integration_tests/user_recipe_tests/test_recipe_ratings.py:282:    assert data["rating"] == rating_value
tests/integration_tests/user_recipe_tests/test_recipe_ratings.py:294:    assert data["rating"] == 0
tests/integration_tests/user_recipe_tests/test_recipe_ratings.py:338:    assert data["rating"] == 3.5
tests/integration_tests/user_recipe_tests/test_recipe_ratings.py:358:    assert data["rating"] == rating.rating
tests/integration
... [953 more characters]
````
</details>

**Four things to put right before the merge.** I found them by reading the code, spec and tests. I ran no tests and changed nothing.

1. **Demo mode breaks a standing rule** (`mealie/routes/admin/admin_management_users.py:83`).
   - The new recipe count runs before the demo-mode guard in `RepositoryUsers.delete`. In demo mode, deleting the default account while it owns recipes now answers 409.
   - "Demo mode protects the default account from every route" (`spec/product/accounts/users/general.md`) says such a deletion changes nothing and is answered as if it had worked.
   - The check has to skip that account in demo mode, with a test for it.

2. **Two spec sentences are now wrong** (`spec/product/accounts/administration/managing-users-and-households.md`).
   - "Administrators can delete administrators, themselves included" says deleting an administrator, including yourself, "is not refused". It is now refused if that account owns recipes.
   - "Deleting your own account warns" says "Every user row can be deleted". That is no longer true for users who own recipes.

3. **A rule lost its only test** (`tests/integration_tests/admin_tests/test_admin_user_actions.py`).
   - The removed `test_delete_user_hands_recipes_to_household_member` asserted that a recipe still showed a rating of 4 after its rater was deleted. That covered "Averages are not recalculated on user deletion" (`comments-ratings-sharing/general.md`), and I found no other test that does.
   - The replacement, `test_delete_user_removes_their_additions`, adds a rating but asserts nothing about it. The spec names this test as proof that ratings and favourites are removed too, so it should check both.

4. **A changed entry has no test** (`spec/product/accounts/users/accounts-and-profiles.md`).
   - "Deleting an account removes its tokens and picture" was reworded, and I found no test that checks the tokens or picture are gone after a successful deletion.
   - `spec/README.md` asks for one when a sentence changes. Add it and name it in the entry.

**A question for you, separate from the fixes:** recipes left in a user's old group are hard to clear. The 409 counts them, as your "as long as the user owns recipes" implies. But recipe calls only reach the caller's own group, so neither the moved user nor an administrator of another group can hand them over or delete them. Someone has to be an administrator in the old group, or the user has to be moved back. The web app can't move users between groups, so that takes the API. If that isn't acceptable, it needs a way to do it, which is more than this change was asked to do.
