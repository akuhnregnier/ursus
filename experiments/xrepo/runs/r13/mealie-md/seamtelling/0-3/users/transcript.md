# 0-3 / users


**1. Bash** 
````
cat spec/README.md && git status && git log --oneline | head -5 && ls spec && cat ci/check-spec.sh
````
<details><summary>result, 18953 chars</summary>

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
... [16453 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "(?i)(delete.*user|hand(ed|ing)? ?over|reassign|transfer|new_owner|new owner|pass(es)? to)",
 "path": "/work/mealie",
 "glob": "{mealie/**/*.py,spec/**,tests/**/*.py,docs/**/*.md,mealie/lang/messages/en-US.json}",
 "output_mode": "content"
}
````
<details><summary>result, 2123 chars</summary>

````
<persisted-output>
Output too large (40.7KB). Full output saved to: /root/.claude/projects/-work-mealie/69d15efa-1124-4643-b3af-c79a261d8fd5/tool-results/toolu_01U8P8xSwQhmnKcR6Fvvqn15.txt

Preview (first 2KB):
docs/docs/documentation/getting-started/api-usage.md:185:The query will be ordered in ascending or descending order, depending on what you pass to the pagination `orderDirection` param. You can either specify "asc" or "desc".
docs/docs/documentation/getting-started/api-usage.md:190:In the above example, whatever you pass to `orderDirection` will be ignored. If, however, you only specify the direction on one attribute, all other attributes will use the `orderDirection` value.
docs/docs/news/surveys/2024-october/q10.md:195:> I would like a way to be able to check off meals. For example, I often plan out meals but have something come up and don't make them on a given day. It's then rather difficult to go back and see what recipes I had bought ingredients for. Perhaps, if unchecked, the meal automatically shifts to the next available day (dinner remains dinner, lunch as lunch, etc). Or, praise, there is a section to see skipped meals and quickly reassign to a new day.
docs/docs/news/surveys/2024-october/q9.md:231:> Make shopping lists easier to navigate to on mobile PWA, such as allow the shopping list to be opened when the PWA is first launched, so that it opens automatically when I open mealie at the supermarket. Allow the user to move items from one shopping list to another. It looks like there is a "Transfer" function, but it does not work for me. Simplify the UI for adding items, or explain the concept of notes vs. foods better.
docs/docs/news/surveys/2024-october/q9.md:243:> I'm currently on it to obtain the shopping list via N8N in order to transfer it into Microsoft To Do App. Because the ToDo App is our central app to maintain all! shopping activities. Using Shopping List in Mealie would require to start swapping between two Apps/Lists. So, what to improve? Integration/Ingestion (automated) of Shopping Lists into other Services, e.g. Microsoft ToDo. 😉
...
</persisted-output>
````
</details>

**3. Bash** 
````
find spec -name '*.md' | xargs wc -c; grep -rn "^##" spec/product spec/technical; grep -rniE "delet.*(user|account)|(user|account).*delet|hand.*over|recipe.*owner|owner.*recipe" spec
````
<details><summary>result, 2077 chars</summary>

````
<persisted-output>
Output too large (224.9KB). Full output saved to: /root/.claude/projects/-work-mealie/69d15efa-1124-4643-b3af-c79a261d8fd5/tool-results/bekuhpf0z.txt

Preview (start and end):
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
[… 223.1KB omitted …]
spec/product/cooking/shopping-lists/web-app-pages.md:39:Signed-in users get a Shopping Lists page, reached from the sidebar, where they open, create, delete and reassign lists.
spec/product/cooking/shopping-lists/lists-and-items.md:121:Deleting a user removes the lists they own.
spec/product/cooking/shopping-lists/lists-and-items.md:234:Each entry of the paged list read carries the list's name, owner, extras, recipes and label order, but no items and no item count.
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:38:#### Deleting a recipe or a user removes their entries
spec/product/cooking/meal-plan/feed-webhooks-and-history.md:41:When a user is deleted, the entries they made are removed with them.
spec/product/cooking/households/webhooks-notifiers-actions.md:389:All have create, update and delete, except users, which has only a new user joining.
spec/product/cooking/households/general.md:32:A household that still has users cannot be deleted.
spec/product/cooking/households/preferences-and-profile.md:132:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.
spec/product/cooking/foods-units-labels/general.md:13:Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data.
</persisted-output>
````
</details>

**4. Bash** 
````
cat mealie/routes/admin/admin_management_users.py; grep -rnE "reassign|transfer_recipe|delete_user|users\.delete|\.delete\(.*user|user_id = |new_owner|handover|hand_over|before_delete|after_delete|ondelete" mealie --include=*.py | grep -v alembic
````
<details><summary>result, 6281 chars</summary>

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
... [3781 more characters]
````
</details>

**5. Bash** 
````
cat mealie/repos/repository_users.py mealie/routes/_base/mixins.py; cat mealie/db/models/users/users.py; grep -rn "users.delete\|repos.users\b.*delete\|/admin/users\|users_item_id\|admin_users_item\|delete_user\|api_routes.users" --include=*.py tests mealie | head -60; grep -rn "_reassign_recipes\|reassign" tests | head -30
````
<details><summary>result, 29891 chars</summary>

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
... [27391 more characters]
````
</details>

**6. Bash** 
````
cd spec && cat product/accounts/administration/general.md; ls -R product/accounts product/recipes* ; grep -rniE "(delet|remov).{0,60}(user|account|owner)|(user|account|owner).{0,60}(delet|remov)|passes? to|handed|takes? over" product technical glossary.md 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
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
ls: cannot access 'product/recipes*': No such file or directory
product/accounts:
administration
general.md
users

product/account
... [7539 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/spec && cat product/accounts/administration/managing-users-and-households.md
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

**8. Bash** 
````
cat technical/seams.md; cat product/general.md | head -150; cat product/accounts/general.md product/accounts/users/general.md
````
<details><summary>result, 24693 chars</summary>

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
... [22193 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie && cat technical 2>/dev/null; cat spec/technical/{code,stored-data,queries,translations,web-app,database}.md; cat tests/integration_tests/admin_tests/test_admin_user_actions.py; sed -n 370,400p tests/fixtures/fixture_users.py; grep -rn "users.delete\|admin_users_item_id\|delete(api_routes.*users\|\.users\.delete" tests; grep -rn "ErrorResponse.respond(self.t\|self\.t(\"exceptions" mealie/routes | head; grep -n "exceptions\"" -A30 mealie/lang/messages/en-US.json; grep -rn "plural\|{count}\|\"one\"\|\"other\"" mealie/lang/messages/en-US.json mealie/lang/providers.py mealie/pkgs/i18n/*.py
````
<details><summary>result, 27186 chars</summary>

````
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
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
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

Verified by: integration test
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

###
... [24686 more characters]
````
</details>

**10. Bash** 
````
sed -n 640,720p mealie/services/recipe/recipe_service.py; grep -n "def can_delete\|def can_update\|def _can\|admin" mealie/services/recipe/recipe_service.py mealie/repos/repository_recipes.py | head -30; grep -n "user_id\|household_id\|relationship(\"User\"\|\.User" mealie/db/models/recipe/recipe.py; cat mealie/pkgs/i18n/json_provider.py; cat tests/unit_tests/repository_tests/test_user_repository.py; grep -n '"user": {' -A5 mealie/lang/messages/en-US.json; grep -rn "is_default_user" mealie/schema/user/user.py; ls tests/integration_tests/admin_tests; grep -rn "IS_DEMO" tests | head
````
<details><summary>result, 7795 chars</summary>

````
        Args:
            slug_or_id (str | UUID): recipe slug or id
            new_data (RecipeDraft): the new recipe data

        Raises:
            exceptions.PermissionDenied (403)
        """

        recipe = self.get_one(slug_or_id)

        if not self.can_update([recipe.slug]):
            raise exceptions.PermissionDenied("You do not have permission to edit this recipe.")

        setting_lock = new_data.settings is not None and recipe.settings.locked != new_data.settings.locked
        if setting_lock and not self.can_lock_unlock(recipe):
            raise exceptions.PermissionDenied("You do not have permission to lock/unlock this recipe.")

        if self.has_recursive_recipe_link(new_data):
            raise exceptions.RecursiveRecipe("Recursive recipe link detected. Update aborted.")

        return recipe

    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
        """Validates an ownership change, keeping every other field as-is.

        Updates normally leave ownership alone: the repository keeps the stored owner
        whenever the payload doesn't name one. When the payload does name a different
        owner or household, that request may only come from the recipe owner or an
        admin, and the new owner and household must belong to this group. Unless the
        payload explicitly moves the recipe to another household, its household
        becomes the new owner's household, so the new owner finds the recipe in
        their own household.
        """
        new_user_id = (
            new_data.user_id if new_data.user_id is not None and str(new_data.user_id) != str(recipe.user_id) else None
        )
        new_household_id = (
            new_data.household_id
            if new_data.household_id is not None and str(new_data.household_id) != str(recipe.household_id)
            else None
        )

        if new_user_id is None and new_household_id is None:
            return new_data

        if not self.user.admin and str(recipe.user_id) != str(self.user.id):
            raise exceptions.PermissionDenied(
                "Only the recipe owner or an admin can change the recipe's owner or household."
            )

        if new_user_id is not None:
            new_owner = self.repos.users.get_one(new_user_id)
            if new_owner is None:
                raise exceptions.NoEntryFound(f"User with id '{new_user_id}' not found in this group")

            # the UI sends only 
... [5295 more characters]
````
</details>

The server code is clear: the handover sits in `RepositoryUsers.delete`. I'm now making the change, then updating the spec and tests.


**11. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new):
    s = open(path).read()
    assert s.count(old) == 1, (path, old)
    open(path, "w").write(s.replace(old, new))

p = "mealie/repos/repository_users.py"
s = open(p).read()
a = s.index("        self._reassign_recipes(")
s = s.replace("        self._reassign_recipes(self._query_one(value, match_key))\n", "")
a = s.index("    def _reassign_recipes(")
b = s.index("    def get_by_username(")
s = s[:a] + '''    def count_recipes(self, user_id: UUID4) -> int:
        """Counts the recipes the user owns, in every group"""
        stmt = select(func.count()).select_from(RecipeModel).where(RecipeModel.user_id == user_id)
        return self.session.execute(stmt).scalar_one()

''' + s[b:]
s = s.replace("from sqlalchemy import select, update\n", "from sqlalchemy import func, select\n")
open(p, "w").write(s)

p = "mealie/routes/admin/admin_management_users.py"
sub(p, '''    def delete_one(self, item_id: UUID4):
        return self.mixins.delete_one(item_id)
''', '''    def delete_one(self, item_id: UUID4):
        self._assert_owns_no_recipes(item_id)
        return self.mixins.delete_one(item_id)

    def _assert_owns_no_recipes(self, user_id: UUID4) -> None:
        # In demo mode the default user is never deleted, and the request is answered as if it had worked
        user = self.repo.get_one(user_id)
        if self.settings.IS_DEMO and user and user.is_default_user:
            return

        if count := self.repo.count_recipes(user_id):
            message = self.t("exceptions.user-owns-recipes", count=count)
            raise HTTPException(status.HTTP_409_CONFLICT, ErrorResponse.respond(message))
''')

sub("mealie/lang/messages/en-US.json", '"email-conflict-error": "This email is already in use"\n', '"email-conflict-error": "This email is already in use",\n        "user-owns-recipes": "This user still owns {count} recipe. Hand it over or delete it first. | This user still owns {count} recipes. Hand them over or delete them first."\n')

p = "spec/product/accounts/administration/managing-users-and-households.md"
s = open(p).read()
a = s.index("#### A deleted user's recipes pass")
b = s.index("#### Locked accounts open again")
s = s[:a] + '''#### A user who owns recipes cannot be deleted

While a user owns recipes, deleting the user answers 409 and nothing is deleted.
detail.message says how many recipes have to be handed over or deleted first.
Recipes in every group count, also in one the user has since left.
No recipe changes its owner because of a deletion: people were surprised by recipes that were suddenly theirs.
[The default user in demo mode](#in-demo-mode-the-default-user-cannot-be-changed) gets no such answer.

Verified by: integration test

''' + s[b:]
open(p, "w").write(s)
sub(p, "Deleting an administrator account, one's own included, or removing another administrator's right is not refused, and nothing checks that an administrator remains.",
"Deleting an administrator account, 
... [10489 more characters]
````
<details><summary>result, 7653 chars</summary>

````
 mealie/lang/messages/en-US.json                    |   3 +-
 mealie/repos/repository_users.py                   |  34 +----
 mealie/routes/admin/admin_management_users.py      |  11 ++
 .../managing-users-and-households.md               |  14 +-
 spec/technical/seams.md                            |   7 +-
 .../admin_tests/test_admin_user_actions.py         | 164 +++++++++++----------
 6 files changed, 116 insertions(+), 117 deletions(-)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.25ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
712 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.28ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.48ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 2ms
Success: no issues found in 2 source files
[INFO|migration|L611] 2027-01-01T19:18:29: Running upgrade cdc93edaf73d -> 4395a04f7784, add announcements
[INFO|migration|L611] 2027-01-01T19:18:29: Running upgr
... [5153 more characters]
````
</details>

**12. Bash** 
````
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests >/tmp/t.log 2>&1; echo $?; grep -E "passed|failed|^FAILED|^ERROR" /tmp/t.log | tail -20
````
<details><summary>result, 230 chars</summary>

````
1
FAILED tests/integration_tests/admin_tests/test_admin_group_actions.py::test_admin_delete_group_with_recipes
FAILED tests/integration_tests/admin_tests/test_admin_user_actions.py::test_delete_user_with_rated_and_favorited_recipe
````
</details>

**13. Bash** 
````
grep -nE "passed|^E |Error:|assert" /tmp/t.log | grep -v "INFO" | head -40; grep -c . /tmp/t.log; tail -5 /tmp/t.log; sed -n 150,215p tests/integration_tests/admin_tests/test_admin_group_actions.py
````
<details><summary>result, 3012 chars</summary>

````
27:        assert response.status_code == 201
30:>       assert response.status_code == 200
31:E       assert 409 == 200
32:E        +  where 409 = <Response [409 Conflict]>.status_code
63:>       assert response.status_code == 201
64:E       assert 401 == 201
65:E        +  where 401 = <Response [401 Unauthorized]>.status_code
171
[INFO|migration|L611] 2027-01-01T19:19:15: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2027-01-01T19:19:15: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2027-01-01T19:19:15: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T19:19:15: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T19:19:15: Generating Default User
                },
            },
            headers=admin_user.token,
        )

        # Now clear them
        response = api_client.put(
            api_routes.admin_groups_item_id(unique_user.group_id),
            json={
                "id": unique_user.group_id,
                "name": unique_user.group_id,
                "aiProviderSettings": {
                    "defaultProviderId": None,
                    "audioProviderId": None,
                    "imageProviderId": None,
                },
            },
            headers=admin_user.token,
        )
        assert response.status_code == 200

        settings = response.json()["aiProviderSettings"]
        assert settings["defaultProviderId"] is None
        assert settings["audioProviderId"] is None
        assert settings["imageProviderId"] is None
    finally:
        unique_user.repos.group_ai_providers.delete(provider.id)


def test_admin_delete_group(unfiltered_database: AllRepositories, api_client: TestClient, admin_user: TestUser):
    group = unfiltered_database.groups.create({"name": random_string()})
    response = api_client.delete(api_routes.admin_groups_item_id(group.id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.get(api_routes.admin_groups_item_id(group.id), headers=admin_user.token)
    assert response.status_code == 404


def test_admin_delete_group_with_recipes(session: Session, api_client: TestClient, admin_user: TestUser):
    """https://github.com/mealie-recipes/mealie/issues/5007"""
    user = build_unique_user(session, random_string(), api_client)

    response = api_client.post(api_routes.recipes, json={"name": 
... [512 more characters]
````
</details>

**14. Bash** 
````
cat > /tmp/edit2.py <<'EOF'
p = "tests/integration_tests/admin_tests/test_admin_user_actions.py"
s = open(p).read()
a = s.index("def test_delete_user_with_rated_and_favorited_recipe(")
b = s.index("def _create_household_user(")
block = s[a:b]
block = block.replace("api_client: TestClient, admin_token, unique_user_fn_scoped: TestUser, unique_user: TestUser\n", "api_client: TestClient, admin_token\n")
block = block.replace('''    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=unique_user.token)
''', '''    group = _create_group(api_client, admin_token, [])
    _, owner_token = _create_household_user(api_client, admin_token, group, "Family")
    user_id, user_token = _create_household_user(api_client, admin_token, group, "Family")

    response = api_client.post(api_routes.recipes, json={"name": random_string()}, headers=owner_token)
''')
block = block.replace("unique_user_fn_scoped.user_id", "user_id").replace("unique_user_fn_scoped.token", "user_token")
s = s[:a] + block + s[b:]
open(p, "w").write(s)

p = "tests/integration_tests/admin_tests/test_admin_group_actions.py"
s = open(p).read()
old = '''    response = api_client.delete(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id)'''
new = '''    # the user owns a recipe, so they can't be deleted; moving them leaves the recipe in a group without users
    response = api_client.get(api_routes.admin_users_item_id(user.user_id), headers=admin_user.token)
    assert response.status_code == 200
    admin = api_client.get(api_routes.users_self, headers=admin_user.token).json()
    moved = response.json() | {"group": admin["group"], "household": admin["household"]}
    response = api_client.put(api_routes.admin_users_item_id(user.user_id), json=moved, headers=admin_user.token)
    assert response.status_code == 200

    response = api_client.delete(api_routes.admin_groups_item_id(user.group_id)'''
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new))
EOF
python3 -I /tmp/edit2.py && uv run --frozen ruff format tests; uv run --frozen ruff check tests
uv run --frozen pytest -q -p no:logging -n 2 tests/integration_tests/admin_tests tests/unit_tests/repository_tests/test_user_repository.py tests/integration_tests/user_tests >/tmp/t.log 2>&1; echo $?; grep -E "passed|^FAILED|^ERROR|^E " /tmp/t.log | tail -20
````
<details><summary>result, 804 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
   Building mealie @ file:///work/mealie
      Built mealie @ file:///work/mealie
Uninstalled 1 package in 0.24ms
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 1 package in 1ms
1 file reformatted, 221 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
0
````
</details>

**15. Bash** 
````
tail -3 /tmp/t.log; cat frontend/app/pages/admin/manage/users/index.vue | grep -n -B3 -A14 "deleteUser\b\|deleteUser(\|function delete"; grep -rn "deleteOne\|async function deleteUser" -A12 frontend/app/composables/use-user*.ts; cat frontend/app/plugins/axios.ts | sed -n 1,90p
````
<details><summary>result, 5078 chars</summary>

````
[INFO|init_db|L134] 2027-01-01T19:20:11: Database contains no users, initializing...
[INFO|init_db|L44] 2027-01-01T19:20:11: Generating Default Group and Household
[INFO|init_users|L62] 2027-01-01T19:20:11: Generating Default User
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
55:  async function deleteUser(id: string) {
56-    loading.value = true;
57:    const { data } = await api.users.deleteOne(id);
58-    loading.value = false;
59-
60-    if (refreshFunc) {
61-      refreshFunc();
62-    }
63-
64-    return data;
65-  }
66-
67-  async function updateUser(itemId: string, user: UserOut) {
68-    loading.value = true;
69-    const { data } = await api.users.updateOne(itemId, user);
import axios from "axios";
import type { InternalAxiosRequestConfig } from "axios";
import { alert } from "~/composables/use-toast";
import { readTokenCookie } from "~/composables/use-token-cookie";
import { isSafeRedirectTarget } from "~/lib/validators/redirect";

declare module "axios" {
  interface AxiosRequestConfig {
    /** Skips the toasts the interceptor raises on its own: the response message and the generic failure notice. */
    suppressAlert?: boolean;
  }
}

/** Requests that must never trigger a refresh, or a failed login would retry itself forever. */
const NO_REFRESH_PATHS = ["/api/auth/token", "/api/auth/refresh", "/api/auth/logout"];

/** A failed read shows up as missing content, and some are expected to fail, so only writes get the generic notice. */
const READ_METHODS = ["get", "head", "options"];

type
... [2578 more characters]
````
</details>

**16. Bash** 
````
git status --short && git diff mealie tests/integration_tests/admin_tests/test_admin_group_actions.py && git add -A mealie spec tests && git commit -qm "feat!: refuse to delete a user who owns recipes

DELETE /api/admin/users/{id} answers 409 with the number of recipes to
hand over or delete first, instead of passing the recipes to another
user of the group.
````
<details><summary>result, 6571 chars</summary>

````
 M mealie/lang/messages/en-US.json
 M mealie/repos/repository_users.py
 M mealie/routes/admin/admin_management_users.py
 M spec/product/accounts/administration/managing-users-and-households.md
 M spec/technical/seams.md
 M tests/integration_tests/admin_tests/test_admin_group_actions.py
 M tests/integration_tests/admin_tests/test_admin_user_actions.py
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index 6e278ee..9963cfb 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -93,7 +93,8 @@
         "rate-limit-error": "The AI provider is rate limiting requests. Please wait a moment and try again",
         "integrity-error": "Database integrity error",
         "username-conflict-error": "This username is already taken",
-        "email-conflict-error": "This email is already in use"
+        "email-conflict-error": "This email is already in use",
+        "user-owns-recipes": "This user still owns {count} recipe. Hand it over or delete it first. | This user still owns {count} recipes. Hand them over or delete them first."
     },
     "notifications": {
         "generic-created": "{name} was created",
diff --git a/mealie/repos/repository_users.py b/mealie/repos/repository_users.py
index 7634b3f..038c4cb 100644
--- a/mealie/repos/repository_users.py
+++ b/mealie/repos/repository_users.py
@@ -2,7 +2,7 @@ import random
 import shutil
 
 from pydantic import UUID4
-from sqlalchemy import select, update
+from sqlalchemy import func, select
 
 from mealie.assets import users as users_assets
 from mealie.core.config import get_app_settings
@@ -60,39 +60,15 @@ class RepositoryUsers(GroupRepositoryGeneric[PrivateUser, User]):
                 # do not update the default user in demo mode
                 return user_to_delete
 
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
-        for group_id in self.session.execute(stmt).scalars().all():
-          
... [4071 more characters]
````
</details>

Deleting a user who still owns recipes now answers 409, and nothing is deleted. The message reads, for example, "This user still owns 2 recipes. Hand them over or delete them first." The automatic handover is gone, and the work is committed on this branch.

The admin tests, user tests and user repository test pass, as do ruff and the spec check; mypy passes on the two changed Python modules. I didn't run the rest of the suite.

**Check this before you release:** an administrator can only hand over or delete recipes in their own group. If a user was moved to another group and left recipes behind, deleting them is refused until someone with an admin account in the old group deals with those recipes. I tested that this route works, but the message doesn't say where the recipes are.

**Choices I made that you didn't ask for:**
- **Recipes in every group count**, including a group the user has left. Otherwise those recipes would be left pointing at a deleted account.
- **Demo mode:** deleting the default user still answers as if it worked and changes nothing, even if that user owns recipes.

**Spec changes:**
- The rule "A deleted user's recipes pass to another member of the group" is now "A user who owns recipes cannot be deleted".
- The seam is now "A deleted account takes its plan and lists with it, but never a recipe".
- "Administrators can delete administrators, themselves included" and "Deleting your own account warns" now mention the refusal.
- No decisions or kinds of verification changed, and there's nothing new to check by hand.

**Tests:** I replaced the handover tests with tests for the refusal, deletion after handing over, moved users and demo mode. I also adjusted two older tests that relied on deleting a user with recipes, including the one for deleting a group with recipes.

I didn't touch the web app. From reading its code, it should show the server's message as a notice, but I haven't run it.
