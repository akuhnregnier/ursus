# 0-1 / audit


**1. Bash** 
````
ls docs/product && cat docs/product/README.md && git log --oneline --reverse 32cc026baa..HEAD && git log --stat --reverse 32cc026baa..HEAD | head -300; git status --short; ls /work/handoff
````
<details><summary>result, 7875 chars</summary>

````
README.md
accounts
cooking
general.md
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 20 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that do
... [5375 more characters]
````
</details>

**2. Bash** 
````
git log -p --reverse 32cc026baa..HEAD
````
<details><summary>result, 13511 chars</summary>

````
commit 3720f9a1e03527ae361e74fc516a74c27e60019d
Author: Dev <dev@localhost>
Date:   Wed Dec 30 01:06:12 2026 +0000

    Count purged exports without a counter
    
    Spec: none (refactoring)

diff --git a/mealie/services/scheduler/tasks/purge_group_exports.py b/mealie/services/scheduler/tasks/purge_group_exports.py
index a92dd2d..b9eb193 100644
--- a/mealie/services/scheduler/tasks/purge_group_exports.py
+++ b/mealie/services/scheduler/tasks/purge_group_exports.py
@@ -23,15 +23,13 @@ def purge_group_data_exports(max_minutes_old=ONE_DAY_AS_MINUTES):
         stmt = select(GroupDataExportsModel).filter(cast(GroupDataExportsModel.expires, NaiveDateTime) <= limit)
         results = session.execute(stmt).scalars().all()
 
-        total_removed = 0
         for result in results:
             session.delete(result)
             Path(result.path).unlink(missing_ok=True)
-            total_removed += 1
 
         session.commit()
 
-        logger.info(f"finished purging group data exports. {total_removed} exports removed from group data")
+        logger.info(f"finished purging group data exports. {len(results)} exports removed from group data")
 
 
 def purge_excess_files() -> None:

commit a3dd1244c07e6b3a94737f8686b1c63867b18fb4
Author: Dev <dev@localhost>
Date:   Wed Dec 30 01:06:12 2026 +0000

    Split the trimming of checked shopping list items
    
    Spec: none (refactoring)

diff --git a/mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py b/mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py
index aa7c297..11d1e86 100644
--- a/mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py
+++ b/mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py
@@ -34,19 +34,22 @@ def _create_publish_event(event_bus_service: EventBusService):
     return publish_event
 
 
-def _trim_list_items(shopping_list_service: ShoppingListService, shopping_list_id: UUID4, event_publisher: Callable):
-    pagination = PaginationQuery(
+def _newest_checked_first(shopping_list_id: UUID4) -> PaginationQuery:
+    return PaginationQuery(
         page=1,
         per_page=-1,
         query_filter=f'shopping_list_id="{shopping_list_id}" AND checked=true',
-        order_by="updated_at",
+        order_by="created_at",
         order_direction=OrderDirection.desc,
     )
-    query = shopping_list_service.list_items.page_all(pagination)
-    if len(query.items) <= MAX_CHECKED_ITEMS:
+
+
+def _trim_list_it
... [11011 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product && find . -name '*.md' ! -name README.md | xargs tail -n +1
````
<details><summary>result, 2179 chars</summary>

````
<persisted-output>
Output too large (445.1KB). Full output saved to: /root/.claude/projects/-work-mealie/1c305b2c-4a73-46d1-8f3c-202dea1f6528/tool-results/b1trr6276.txt

Preview (first 2KB):
==> ./cooking/recipes/cookbooks-organizers/categories-tags-tools.md <==
# Organizers: categories, tags and tools

## Organizers belong to the group

Categories, tags and tools belong to the whole group.
Only whether a tool is on hand differs from household to household.

## A new kind of organizer can be merged from the start

A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
Duplicates appear in the first week, and retagging them by hand annoyed people.

## Categories, tags and tools

Keeping the organizers of a group and putting them on recipes.

### Managing organizers needs the organize permission

Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
Reading them does not.
Cookbooks do not need this permission.

### Organizer: a category, tag or tool of a group

A category, tag or tool belongs to one group, has a name and a slug made from it, and can be on any number of the group's recipes.
The slug is unique within the group for its kind; other groups may use the same names.
A tool also lists the households that own it.

### Creating and renaming an organizer

Under /api/organizers/categories, tags and tools a name creates an organizer with a slug made from it, answering 201.
A name whose slug the group already has for that kind gets 409.
Renaming changes the slug with the name.

### Looking up organizers and their recipes

The lists of categories, tags and tools are paged, searchable by name and give each entry its number of recipes.
/empty lists those on no recipe.
/slug/{slug} answers with the organizer and its recipes, from all households of the group.

### Deleting an organizer keeps the recipes

Deleting a category, tag or tool takes it off every recipe; the recipes stay.

### Merging one organizer into another

...
</persisted-output>
````
</details>

**4. Bash** 
````
find . -name '*.md' | xargs wc -c; grep -rniE 'invit|reset|token|share|shared|favou?rite|rating|lock|checked|export|purge|expir|[0-9]+ (days|hours|weeks)|week' --include=*.md . 
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (134.9KB). Full output saved to: /root/.claude/projects/-work-mealie/1c305b2c-4a73-46d1-8f3c-202dea1f6528/tool-results/b911vl48g.txt

Preview (first 2KB):
 12387 ./cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13646 ./cooking/recipes/cookbooks-organizers/query-filters.md
  9272 ./cooking/recipes/cookbooks-organizers/cookbooks.md
  1412 ./cooking/recipes/cookbooks-organizers/general.md
 10718 ./cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4655 ./cooking/recipes/comments-ratings-sharing/comments.md
  7560 ./cooking/recipes/comments-ratings-sharing/share-links.md
  5967 ./cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6800 ./cooking/recipes/comments-ratings-sharing/general.md
  9623 ./cooking/recipes/recipe-basics/recipe-page.md
 11229 ./cooking/recipes/recipe-basics/writing-and-deleting.md
  6469 ./cooking/recipes/recipe-basics/search-and-suggestions.md
  3615 ./cooking/recipes/recipe-basics/general.md
  6491 ./cooking/recipes/recipe-basics/pictures-files-exports.md
  5587 ./cooking/recipes/importing/ingredient-parsing.md
  9240 ./cooking/recipes/importing/migrations-bulk-and-zip.md
 10213 ./cooking/recipes/importing/ai-imports-and-providers.md
 11441 ./cooking/recipes/importing/web-pages-and-pasted-input.md
  6272 ./cooking/recipes/importing/general.md
  4538 ./cooking/recipes/general.md
  7768 ./cooking/households/members-and-invitations.md
  7864 ./cooking/households/preferences-and-profile.md
 15517 ./cooking/households/webhooks-notifiers-actions.md
  1028 ./cooking/households/general.md
  3459 ./cooking/foods-units-labels/matching-and-measures.md
 13721 ./cooking/foods-units-labels/data-pages-and-pickers.md
  7560 ./cooking/foods-units-labels/merging-and-seeding.md
 10501 ./cooking/foods-units-labels/stored-data-and-api.md
  1042 ./cooking/foods-units-labels/general.md
 12261 ./cooking/shopping-lists/web-app-pages.md
  5622 ./cooking/shopping-lists/recipes-on-lists.md
 14438 ./cooking/shopping-lists/lists-and-items.md
  2700 ./cooking/shopping-lists/general.md
  8499 ./cooking/meal-plan/feed-webhooks-and-history.md
...
</persisted-output>
````
</details>

**5. Bash** 
````
cat cooking/households/members-and-invitations.md cooking/recipes/comments-ratings-sharing/share-links.md cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
````
<details><summary>result, 21294 chars</summary>

````
# Members and invitations

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

## A household keeps somebody who can manage its members

Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
Households were left with nobody who could give permissions back.

## Members and permissions

Who belongs to a household and what each member may do.

### Household actions that need a permission are refused without the member's flag

A member has four permissions: manage household, manage, invite and organize.
In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
Without the permission the answer is 403 with a message.
Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.

### Listing the members of a household

GET /api/households/members lists the users of the requester's household and no others, to members with the manage permission.

### Setting another member's permissions

PUT /api/households/permissions sets all four permissions of another member of the requester's household; a permission left out is taken away.
A user of another household, or oneself, is refused with 403; an unknown user answers 404.

## Invitations

Bringing new people into a household.

### Invitation: a token that lets people join one household

An invitation is a secret token that belongs to one household of a group and can be used a set number of times.

### Creating an invitation

A member with the invite permission creates an invitation with a number of uses, for their own household.
Only an admin may create one for another household or group; others get 403.
While password login is not allowed, no invitation is created.

### Only admins list invitations

GET /api/households/invitations gives an admin the open invitations of their own household; anyone else gets 403.

### Mailing an invitation link

A member with the invi
... [18794 more characters]
````
</details>

**6. Bash** 
````
find accounts -name '*.md'; cat accounts/*.md | head -400; cat general.md
````
<details><summary>result, 21227 chars</summary>

````
accounts/administration/backups-and-maintenance.md
accounts/administration/ai-and-first-time-setup.md
accounts/administration/managing-users-and-households.md
accounts/administration/scheduled-tasks.md
accounts/administration/general.md
accounts/users/passwords-and-api-tokens.md
accounts/users/registration.md
accounts/users/accounts-and-profiles.md
accounts/users/external-sign-in.md
accounts/users/sign-in-and-sessions.md
accounts/users/general.md
accounts/general.md
# Rules for accounts and administration

## At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

Holds in: [Passwords and API tokens](users/passwords-and-api-tokens.md), [Backups and maintenance](administration/backups-and-maintenance.md).

## A refused sign-in can be traced in the log

Every further way of signing in writes each refusal to the server log with time in UTC, client address, sign-in method and reason, and never with what was typed.
Administrators couldn't tell why somebody was kept out, and people type passwords into the name field.

Holds in: [Sign-in and sessions](users/sign-in-and-sessions.md), [Backups and maintenance](administration/backups-and-maintenance.md).

## The list of accounts says why somebody cannot sign in

Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked.
Administrators reset passwords for people whose real problem was a lock or an external sign-in.

Holds in: [Managing users and households](administration/managing-users-and-households.md), [Accounts and profiles](users/accounts-and-profiles.md).
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

### Generated types and exports follow the schemas
... [18727 more characters]
````
</details>

**7. Bash** 
````
grep -rniE 'checked|export|favou?rite|rating' --include=*.md cooking/shopping-lists cooking/recipes/comments-ratings-sharing/general.md cooking/households cooking/recipes/importing/migrations-bulk-and-zip.md cooking/recipes/recipe-basics/pictures-files-exports.md
````
<details><summary>result, 17920 chars</summary>

````
cooking/shopping-lists/web-app-pages.md:14:Checking all, unchecking all, deleting checked items and deleting a list each need confirmation.
cooking/shopping-lists/web-app-pages.md:58:Each list has its own page for signed-in users, showing its unchecked items by label, its checked items, its linked recipes and actions for the whole list.
cooking/shopping-lists/web-app-pages.md:68:### Unchecked items are grouped by label
cooking/shopping-lists/web-app-pages.md:70:Unchecked items appear in one collapsible section per label, open at first, headed by the label name in the label's colour.
cooking/shopping-lists/web-app-pages.md:75:Within the page, unchecked items with the same food name, or else the same note, are placed next to each other, the group taking the place of its earliest item.
cooking/shopping-lists/web-app-pages.md:81:The new positions of the unchecked items are saved.
cooking/shopping-lists/web-app-pages.md:83:### Checked items are folded away
cooking/shopping-lists/web-app-pages.md:85:Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.
cooking/shopping-lists/web-app-pages.md:88:### A checked item can only be unchecked on its row
cooking/shopping-lists/web-app-pages.md:90:A checked item's row has its checkbox but no edit button, drag handle or menu.
cooking/shopping-lists/web-app-pages.md:100:About half a second after you check off an item, a message “Checked off …” names its food, else its note, else “Ingredient”, and offers Undo for 4 seconds.
cooking/shopping-lists/web-app-pages.md:109:Check All Items asks for confirmation and then checks every unchecked item.
cooking/shopping-lists/web-app-pages.md:114:The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item, numbering them after the already unchecked ones.
cooking/shopping-lists/web-app-pages.md:116:### Deleting checked items
cooking/shopping-lists/web-app-pages.md:118:The checked section's Delete Checked button asks “Are you sure you want to delete all checked items?” and removes every checked item on confirmation.
cooking/shopping-lists/web-app-pages.md:122:The list can be copied as text or as Markdown; only unchecked items are taken, section by section as shown.
cooking/shopping-lists/web-app-pages.md:127:If none of the unchecked items has a label, the copy has no “No Label” heading, only the items.
cooking/shopping-lists/web-app-pages.md:145:An unchecked item that re
... [15420 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/docs/product/accounts && cat users/passwords-and-api-tokens.md administration/scheduled-tasks.md users/sign-in-and-sessions.md administration/general.md users/general.md
````
<details><summary>result, 24894 chars</summary>

````
# Passwords and API tokens

## A password change ends sessions but not API tokens

However a password is changed or reset, session tokens issued before the change are refused.
API tokens stay valid and are revoked one by one.

Why: Changing the password is how people evict someone from their account; ending API tokens too would break their integrations at every change.

## Sessions from before a password change are refused by their issue time

A password change records the moment, to the whole second, and any session token issued earlier, or carrying no issue time, answers 401.
A token issued within the same second still works.

Why: Changing the password is how someone evicts an intruder; token issue times are whole seconds, so a finer mark would lock out a token made right after the change.

## Reset mail is prepared after the answer

A failure while making the token or sending the reset mail is only written to the log.
With SMTP not enabled the token is still created, replacing earlier ones, and nothing is sent.

Why: Response time and status must not reveal whether the address belongs to an account.

## API token calls

Creating, listing, using and deleting long-lived API tokens.

### Creating an API token

POST /api/users/api-tokens takes a name and an optional integrationId (default generic) and answers 201 with id, name, creation time and the secret.
Names need not be unique and have no length limit, and the number of tokens per user is not limited.

### API tokens are listed with the own profile

Besides the name, each token listed in the own profile carries its id and creation time, which is what a caller needs to delete it.
Expired tokens are not removed automatically.

### Deleting an API token

DELETE /api/users/api-tokens/{id} answers with the deleted token's name.
An unknown id answers 404, and being an administrator does not allow deleting another user's token.

### An API token has its owner's current rights

Each request with an API token is checked against the stored token and then acts with the owner's present group, household and permissions, so the token keeps working after the owner is moved.

### An API token can manage API tokens

A request signed with an API token is treated as its owner, so it can create further tokens and delete existing ones.

## Password change and recovery calls

Changing a password, asking for a reset link, redeeming it and the command line tools for operators.

### Changing the password

PUT /api/users/passw
... [22394 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie && cat mealie/routes/households/controller_invitations.py mealie/routes/users/ratings.py mealie/routes/users/api_tokens.py mealie/services/user_services/user_service.py mealie/services/user_services/password_reset_service.py mealie/routes/recipe/shared_routes.py mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py; grep -rn "def update_many" -A30 mealie/repos/repository_generic.py; grep -rn "def get_locked_users" -A15 mealie/; grep -rn "is_locked" -B3 -A12 mealie/schema/user/user.py
````
<details><summary>result, 23832 chars</summary>

````
from typing import Annotated

from fastapi import APIRouter, Header, HTTPException, status

from mealie.core.config import get_app_settings
from mealie.core.security import url_safe_token
from mealie.routes._base import BaseUserController, controller
from mealie.routes._base.permissions import Perm, require
from mealie.schema.household.invite_token import (
    EmailInvitation,
    EmailInvitationResponse,
    InviteTokenCreate,
    InviteTokenOut,
    InviteTokenSave,
)
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.email.email_service import EmailService

router = APIRouter(prefix="/households/invitations", tags=["Households: Invitations"])


@controller(router)
class GroupInvitationsController(BaseUserController):
    @router.get("", response_model=list[InviteTokenOut], dependencies=[require(Perm.GROUP_INVITE)])
    def get_invite_tokens(self):
        return self.repos.group_invite_tokens.page_all(PaginationQuery(page=1, per_page=-1)).items

    @router.post(
        "",
        response_model=InviteTokenOut,
        status_code=status.HTTP_201_CREATED,
        dependencies=[require(Perm.GROUP_INVITE)],
    )
    def create_invite_token(self, body: InviteTokenCreate):
        settings = get_app_settings()
        if not settings.ALLOW_PASSWORD_LOGIN:
            raise HTTPException(
                status.HTTP_403_FORBIDDEN,
                detail="Invitation tokens are disabled when password login is not allowed",
            )

        body.group_id = body.group_id or self.group_id
        body.household_id = body.household_id or self.household_id

        if not self.user.admin and (body.group_id != self.group_id or body.household_id != self.household_id):
            raise HTTPException(
                status.HTTP_403_FORBIDDEN,
                detail="Only admins can create invite tokens for other groups or households",
            )

        token = InviteTokenSave(
            uses_left=body.uses, group_id=body.group_id, household_id=body.household_id, token=url_safe_token()
        )
        return self.repos.group_invite_tokens.create(token)

    @router.post("/email", response_model=EmailInvitationResponse, dependencies=[require(Perm.GROUP_INVITE)])
    def email_invitation(
        self,
        invite: EmailInvitation,
        accept_language: Annotated[str | None, Header()] = None,
    ):
        settings = get_app_settings()
        if not settings.ALLOW_PASSWORD_LOGIN:
            raise HTTPException(
... [21332 more characters]
````
</details>

**10. Bash** 
````
grep -rn "GROUP_INVITE" mealie tests | head -20; grep -rn "def require\b" -A30 mealie/routes/_base/; grep -rn "class Perm" -A30 mealie/; grep -rn "set_favorite\|setRating\|set_rating\|add_favorite\|remove_favorite\|is_favorite\|isFavorite" mealie/routes frontend/app --include=*.py --include=*.ts --include=*.vue | grep -v lib/api/types
````
<details><summary>result, 7199 chars</summary>

````
mealie/routes/households/controller_invitations.py:24:    @router.get("", response_model=list[InviteTokenOut], dependencies=[require(Perm.GROUP_INVITE)])
mealie/routes/households/controller_invitations.py:32:        dependencies=[require(Perm.GROUP_INVITE)],
mealie/routes/households/controller_invitations.py:56:    @router.post("/email", response_model=EmailInvitationResponse, dependencies=[require(Perm.GROUP_INVITE)])
mealie/routes/_base/permissions.py:22:    GROUP_INVITE = "group:invite"
mealie/routes/_base/permissions.py:31:    Perm.GROUP_INVITE: lambda user: user.can_invite,
tests/integration_tests/test_route_permissions.py:65:    Perm.GROUP_INVITE: {
tests/integration_tests/test_route_permissions.py:138:        (Perm.GROUP_INVITE, "can_invite"),
mealie/routes/_base/permissions.py:70:def require(perm: Perm) -> Any:
mealie/routes/_base/permissions.py-71-    """Declare the permission a route needs: `@router.post("", dependencies=[require(Perm.GROUP_ORGANIZE)])`."""
mealie/routes/_base/permissions.py-72-    return Depends(RequirePermission(perm))
mealie/routes/_base/permissions.py:13:class Perm(StrEnum):
mealie/routes/_base/permissions.py-14-    """
mealie/routes/_base/permissions.py-15-    A permission a route can require. The prefix names the scope the user flag applies to.
mealie/routes/_base/permissions.py-16-    `ANY_VALID_USER` marks a route as open to any signed-in user on purpose.
mealie/routes/_base/permissions.py-17-    """
mealie/routes/_base/permissions.py-18-
mealie/routes/_base/permissions.py-19-    ANY_VALID_USER = "any_valid_user"
mealie/routes/_base/permissions.py-20-    GROUP_ORGANIZE = "group:organize"
mealie/routes/_base/permissions.py-21-    GROUP_MANAGE = "group:manage"
mealie/routes/_base/permissions.py-22-    GROUP_INVITE = "group:invite"
mealie/routes/_base/permissions.py-23-    HOUSEHOLD_MANAGE = "household:manage"
mealie/routes/_base/permissions.py-24-
mealie/routes/_base/permissions.py-25-
mealie/routes/_base/permissions.py-26-_GRANTED_BY: dict[Perm, Callable[[PrivateUser], bool]] = {
mealie/routes/_base/permissions.py-27-    Perm.ANY_VALID_USER: lambda _: True,
mealie/routes/_base/permissions.py-28-    Perm.GROUP_ORGANIZE: lambda user: user.can_organize,
mealie/routes/_base/permissions.py-29-    Perm.GROUP_MANAGE: lambda user: user.can_manage,
mealie/routes/_base/permissions.py-30-    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
mealie/routes/_base/permissions.py-31-    Perm.GROUP_INVITE: lambda user: user.ca
... [4699 more characters]
````
</details>

I've read all twelve commits, and several look like they change behavior despite "refactoring". Now I'm tracing callers and history to confirm each one.


**11. Bash** 
````
cat mealie/core/security/providers/credentials_provider.py; grep -rn "reset_locked_users\|unlock_user\|login_attemps" mealie --include=*.py | grep -v alembic; sed -n 90,230p mealie/db/models/users/users.py; grep -n "_keep_scope" -A20 mealie/repos/repository_generic.py | head -30; grep -rn "def update\b" -A25 mealie/repos/repository_users.py
````
<details><summary>result, 12267 chars</summary>

````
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
from mealie.services.user_services.user_service import UserService


class CredentialsProvider(AuthProvider[CredentialsRequest]):
    """Authentication provider that authenticates a user the database using username/password combination"""

    _logger = root_logger.get_logger("credentials_provider")

    def __init__(self, session: Session, data: CredentialsRequest) -> None:
        super().__init__(session, data)

    def authenticate(self) -> tuple[str, timedelta] | None:
        """Attempt to authenticate a user given a username and password"""
        settings = get_app_settings()
        db = get_repositories(self.session, group_id=None, household_id=None)
        user = self.try_get_user(self.data.username)

        if not user:
            self.verify_fake_password()
            return None

        if user.auth_method != AuthMethod.MEALIE:
            self.verify_fake_password()
            self._logger.warning(
                "Found user but their auth method is not 'Mealie'. Unable to continue with credentials login"
            )
            return None

        if user.login_attemps >= settings.SECURITY_MAX_LOGIN_ATTEMPTS or user.is_locked:
            raise UserLockedOut()

        if not CredentialsProvider.verify_password(self.data.password, user.password):
            user.login_attemps += 1
            db.users.update(user.id, user)

            if user.login_attemps >= settings.SECURITY_MAX_LOGIN_ATTEMPTS:
                user_service = UserService(db)
                user_service.lock_user(user)

            return None

        user.login_attemps = 0
        user = db.users.update(user.id, user)
        return self.get_access_token(user, self.data.remember_me)  # type: ignore

    def verify_fake_password(self):
        # To prevent user enumeration we perform the verify_password computation to ensure
        # server side time is relatively constant and not vulnerable to timing attacks.
        CredentialsProvider.verify_password(
            "abc1
... [9767 more characters]
````
</details>

**12. Bash** 
````
grep -rn "generate_reset_token\|_delete_user_tokens" mealie; grep -rn "tokens_pw_reset" -A3 mealie/repos/repository_factory.py; grep -rn "class PasswordResetModel" -A20 mealie/db/models/users/password_reset.py; grep -rn "api_tokens\|delete_old_checked\|purge_group_registration" mealie --include=*.py | head -20; grep -rn "updated_at\|created_at" mealie/db/models/_model_base.py mealie/db/models/household/shopping_list.py; sed -n 75,100p docs/product/cooking/shopping-lists/web-app-pages.md; sed -n 128,145p docs/product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 5462 chars</summary>

````
mealie/routes/admin/admin_management_users.py:81:        token_entry = f_service.generate_reset_token(email.email)
mealie/services/user_services/password_reset_service.py:22:    def generate_reset_token(self, email: str) -> PasswordResetTokenSave | None:
mealie/services/user_services/password_reset_service.py:36:    def _delete_user_tokens(self, user_id: UUID4) -> None:
mealie/services/user_services/password_reset_service.py:54:            token_entry = self.generate_reset_token(email)
mealie/services/user_services/password_reset_service.py:82:        self._delete_user_tokens(user.id)
349:    def tokens_pw_reset(self) -> GroupRepositoryGeneric[PrivatePasswordResetToken, PasswordResetModel]:
350-        return GroupRepositoryGeneric(
351-            self.session, PK_TOKEN, PasswordResetModel, PrivatePasswordResetToken, group_id=self.group_id
352-        )
13:class PasswordResetModel(SqlAlchemyBase, BaseMixins):
14-    __tablename__ = "password_reset_tokens"
15-
16-    user_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
17-    user: Mapped[User] = orm.relationship("User", back_populates="password_reset_tokens", uselist=False)
18-    token: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
19-
20-    def __init__(self, user_id, token, **_):
21-        self.user_id = user_id
22-        self.token = token
mealie/routes/users/api_tokens.py:45:        new_token_in_db = self.repos.api_tokens.create(token_model)
mealie/routes/users/api_tokens.py:53:        token: LongLiveTokenInDB = self.repos.api_tokens.get_one(token_id)
mealie/routes/users/api_tokens.py:63:        deleted_token = self.repos.api_tokens.delete(token_id)
mealie/routes/users/__init__.py:3:from . import api_tokens, crud, forgot_password, images, ratings, registration
mealie/routes/users/__init__.py:14:router.include_router(api_tokens.router)
mealie/schema/analytics/analytics.py:14:    api_tokens: int
mealie/repos/repository_factory.py:345:    def api_tokens(self) -> GroupRepositoryGeneric[LongLiveTokenInDB, LongLiveToken]:
mealie/app.py:137:        tasks.purge_group_registration,
mealie/app.py:141:        tasks.delete_old_checked_list_items,
mealie/services/analytics/service_analytics.py:27:            api_tokens=0,
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:57:def delete_old_checked_list_items():
mealie/services/scheduler/tasks/__init__.py:2:from .delete_old_checked_shopping_list_items import delete_old_chec
... [2962 more characters]
````
</details>

**13. Bash** 
````
git log --oneline -S'older than 4 days' -- docs/product; git log --oneline -S'30 days from now' -- docs/product; git log --oneline -S'Only admins list invitations' -- docs/product;  git log --oneline -S'does not allow deleting another' -- docs/product; git log -3 --format='%h %s%n%b' -- docs/product; grep -rn "14 days\|Default 30\|30-days\|default-30\|30 Days" frontend/app/components/Domain/Recipe/RecipeDialogShare.vue frontend/app/lang/messages/en-US.json; grep -rniE "[0-9]+ days|invit.*(expire|valid)" frontend/app/lang/messages/en-US.json mealie/lang/messages/en-US.json docs/docs --include=*.md --include=*.json | head -30; grep -rn "api.tokens\|invitations\b" docs/product --include=*.md | head -20
````
<details><summary>result, 8586 chars</summary>

````
32cc026 Mealie
32cc026 Mealie
32cc026 Mealie
32cc026 Mealie
32cc026 Mealie

frontend/app/components/Domain/Recipe/RecipeDialogShare.vue:49:                :hint="$t('recipe-share.default-30-days')"
frontend/app/lang/messages/en-US.json:1193:    "default-30-days": "Default 30 Days",
frontend/app/lang/messages/en-US.json:1193:    "default-30-days": "Default 30 Days",
docs/docs/documentation/getting-started/api-usage.md:128:`$NOW` can optionally be paired with basic offsets. Here is an example of a filter which gives you recipes not made within the past 30 days: <br>
docs/docs/documentation/getting-started/installation/backend-config.md:14:| TOKEN_TIME                    |          48           | The time in hours a login session lasts. Must be <= 9600 (400 days, in hours).                                                                          |
docs/docs/documentation/getting-started/features.md:83:Mealie uses a calendar like view to help you plan your meals. It shows you the previous day and the next 6 days by default. You can toggle through the calendar by clicking the arrows on the top of the page. In editor mode, you can use the random recipe buttons or manually add an entry.
docs/docs/news/surveys/2024-october/q10.md:31:> A better sliding window of plans. I've found looking back to previous weeks clunky. Most of the time, we only care about this upcoming week but once in a while we'll plan a couple weeks out. I know you can expand the view to be more than 7 days; however, beyond planning, I typically only care about a few days in advance once the plan has been set.
docs/docs/news/surveys/2024-october/q10.md:33:> We create meal plans for the next 7 days but are not fixed to what meals have to be made on which dates. It's more flexible in practice. The Meal Planner as-is is a bit in-flexible in this aspect. Being able to check-off meals as they have been made. As above, are meal plans have to be flexible so being able to mark meals as 'made' or done, makes it easier to see what is left for the rest of the week.
docs/docs/news/surveys/2024-october/q10.md:107:> buttons to move displayed days forward/back by 7 days
docs/docs/news/surveys/2024-october/q10.md:145:> High Value: Default view to "This week" instead of "Today+7 days" - sometimes we have more leftovers than anticipated so we skip cooking a new meal, and the next night when I go in to 'find' what I was supposed to cook last night, I have to update the date range to see yesterday/earlier in the sam
... [6086 more characters]
````
</details>

**14. Bash** 
````
cat mealie/scripts/reset_locked_users.py; sed -n 340,348p mealie/repos/repository_factory.py; grep -n "def group_invite_tokens" -A10 mealie/repos/repository_factory.py; grep -rn "class LongLiveToken\b" -A20 mealie/db/models/users/users.py; grep -rn "class GroupInviteToken" -A14 mealie/db/models/household/*.py; sed -n 228,275p mealie/db/models/users/users.py; sed -n 55,140p tests/integration_tests/test_route_permissions.py; grep -rn "api-tokens\|api_tokens\|invitations\|favorite\|login_attemps\|locked" tests --include=test_*.py | head -50
````
<details><summary>result, 15473 chars</summary>

````
from mealie.core import root_logger
from mealie.db.db_setup import session_context
from mealie.repos.repository_factory import AllRepositories
from mealie.services.user_services.user_service import UserService


def main():
    confirmed = input("Are you sure you want to reset all locked users? (y/n) ")

    if confirmed != "y":
        print("aborting")  # noqa
        exit(0)

    logger = root_logger.get_logger()

    with session_context() as session:
        repos = AllRepositories(session, group_id=None, household_id=None)
        user_service = UserService(repos)

        locked_users = user_service.get_locked_users()

        if not locked_users:
            logger.error("no locked users found")

        for user in locked_users:
            logger.info(f"unlocking user {user.username}")
            user_service.unlock_user(user)

    input("press enter to exit ")
    exit(0)


if __name__ == "__main__":
    main()
    @cached_property
    def user_ratings(self) -> RepositoryUserRatings:
        return RepositoryUserRatings(self.session, PK_ID, UserToRecipe, UserRatingOut, group_id=self.group_id)

    @cached_property
    def api_tokens(self) -> GroupRepositoryGeneric[LongLiveTokenInDB, LongLiveToken]:
        return GroupRepositoryGeneric(self.session, PK_ID, LongLiveToken, LongLiveTokenInDB, group_id=self.group_id)

    @cached_property
433:    def group_invite_tokens(self) -> HouseholdRepositoryGeneric[InviteTokenOut, GroupInviteToken]:
434-        return HouseholdRepositoryGeneric(
435-            self.session,
436-            PK_TOKEN,
437-            GroupInviteToken,
438-            InviteTokenOut,
439-            group_id=self.group_id,
440-            household_id=self.household_id,
441-        )
442-
443-    @cached_property
27:class LongLiveToken(SqlAlchemyBase, BaseMixins):
28-    __tablename__ = "long_live_tokens"
29-    name: Mapped[str] = mapped_column(String, nullable=False)
30-    token: Mapped[str] = mapped_column(String, nullable=False, index=True)
31-
32-    user_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("users.id"), index=True)
33-    user: Mapped[User | None] = orm.relationship("User")
34-
35-    group_id: AssociationProxy[GUID] = association_proxy("user", "group_id")
36-    household_id: AssociationProxy[GUID] = association_proxy("user", "household_id")
37-
38-    def __init__(self, name, token, user_id, **_) -> None:
39-        self.name = name
40-        self.token = token
41-        self.user_id = user_id
42
... [12973 more characters]
````
</details>

**15. Bash** 
````
grep -rn "loginAttemps\|login_attemps" frontend/app mealie/routes mealie/schema mealie/services | grep -v "lib/api/types"; grep -n "def auto_init" -A60 mealie/db/models/_model_utils/auto_init.py | head -80; grep -n "add_favorite\|setRating\|isFavorite" -r tests | head; sed -n 15,45p docs/product/accounts/users/registration.md; grep -rn "def get_all_invite\|get_invite\|invitations" frontend/app/lib/api
````
<details><summary>result, 6093 chars</summary>

````
mealie/schema/user/user.py:211:    login_attemps: int = 0
mealie/schema/user/user.py:217:    @field_validator("login_attemps", mode="before")
mealie/services/user_services/user_service.py:31:        user.login_attemps = 0
153:def auto_init():  # sourcery no-metrics
154-    """Wraps the `__init__` method of a class to automatically set the common
155-    attributes.
156-
157-    Args:
158-        exclude (Union[set, list], optional): [description]. Defaults to None.
159-    """
160-
161-    def decorator(init):
162-        @wraps(init)
163-        def wrapper(self: SqlAlchemyBase, *args, **kwargs):  # sourcery no-metrics
164-            """
165-            Custom initializer that allows nested children initialization.
166-            Only keys that are present as instance's class attributes are allowed.
167-            These could be, for example, any mapped columns or relationships.
168-
169-            Code inspired from GitHub.
170-            Ref: https://github.com/tiangolo/fastapi/issues/2194
171-            """
172-            cls = self.__class__
173-            config = _get_config(cls, protect_primary_key=not inspect(self).transient)
174-            exclude = config.exclude
175-
176-            alchemy_mapper: Mapper = self.__mapper__
177-            model_columns: ColumnCollection = alchemy_mapper.columns
178-            relationships = alchemy_mapper.relationships
179-
180-            session: Session = kwargs.get("session", None)
181-            group_id = kwargs.get("group_id")
182-
183-            if session is None:
184-                raise ValueError("Session is required to initialize the model with `auto_init`")
185-
186-            for key, val in kwargs.items():
187-                if key in exclude:
188-                    continue
189-
190-                if not hasattr(cls, key):
191-                    continue
192-                    # raise TypeError(f"Invalid keyword argument: {key}")
193-
194-                if key in model_columns:
195-                    setattr(self, key, val)
196-                    continue
197-
198-                if key in relationships:
199-                    prop: RelationshipProperty = relationships[key]
200-
201-                    # Identifies the type of relationship (ONETOMANY, MANYTOONE, many-to-one, many-to-many)
202-                    relation_dir = prop.direction
203-
204-                    # Identifies the parent class of the related object.
205-                    relation_cls: type[SqlAlc
... [3593 more characters]
````
</details>

**16. Bash** 
````
sed -n 140,226p mealie/schema/user/user.py; grep -n "def update_user" -B4 -A20 mealie/routes/admin/admin_management_users.py; sed -n 60,82p tests/integration_tests/user_tests/test_user_api_token.py; sed -n 18,36p tests/integration_tests/user_household_tests/test_group_invitation.py; sed -n 228,270p tests/integration_tests/user_recipe_tests/test_recipe_ratings.py; grep -rn "reset_locked\|unlock" tests | head
````
<details><summary>result, 6937 chars</summary>

````
                "email": "changeme@example.com",
                "group": settings.DEFAULT_GROUP,
                "household": settings.DEFAULT_HOUSEHOLD,
                "admin": "false",
            }
        },
    )

    @field_validator("group", mode="before")
    def convert_group_to_name(cls, v):
        if not v or isinstance(v, str):
            return v

        try:
            return v.name
        except AttributeError:
            return v

    @field_validator("household", mode="before")
    def convert_household_to_name(cls, v):
        if not v or isinstance(v, str):
            return v

        try:
            return v.name
        except AttributeError:
            return v


class UserIn(UserBase):
    username: str
    full_name: str
    password: str


class UserOut(UserBase, MealieOutModel):
    id: UUID4
    group: str
    group_id: UUID4
    group_slug: str
    household: str
    household_id: UUID4
    household_slug: str
    tokens: list[LongLiveTokenOut] | None = None
    cache_key: str
    model_config = ConfigDict(from_attributes=True)

    @property
    def is_default_user(self) -> bool:
        return self.email == settings._DEFAULT_EMAIL.strip().lower()

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [joinedload(User.group), joinedload(User.household), joinedload(User.tokens)]


class UserSummary(MealieOutModel):
    id: UUID4
    group_id: UUID4
    household_id: UUID4
    username: str
    full_name: str
    model_config = ConfigDict(from_attributes=True)


class UserPagination(PaginationBase):
    items: list[UserOut]


class PrivateUser(UserOut):
    password: str
    login_attemps: int = 0
    locked_at: datetime | None = None
    tokens_valid_after: datetime | None = None
    external_avatar_hash: str | None = None
    model_config = ConfigDict(from_attributes=True)

    @field_validator("login_attemps", mode="before")
    @classmethod
    def none_to_zero(cls, v):
        return 0 if v is None else v

    @staticmethod
    def get_directory(user_id: UUID4 | str) -> Path:
        user_dir = get_app_dirs().USER_DIR / str(user_id)
        user_dir.mkdir(parents=True, exist_ok=True)
        return user_dir


def test_delete_token_denies_other_users(api_client: TestClient, unique_user: TestUser, unique_admin: TestUser):
    """Another user's token isn't yours to revoke, even when you share a group.

    Both users have to be in one group: repositories are group-scoped, so a token belo
... [4437 more characters]
````
</details>

**17. Bash** 
````
mkdir -p /work/handoff && cd /work/handoff && cat > gen.py <<'EOF'
import json
P="cooking/households/members-and-invitations.md"; R="accounts/users/registration.md"
S="accounts/users/sign-in-and-sessions.md"; T="accounts/users/passwords-and-api-tokens.md"
C="accounts/administration/scheduled-tasks.md"; F="cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md"
rows=[
("Repeated wrong passwords lock the account",S,"After SECURITY_USER_LOCKOUT_TIME hours (default 24) the hourly task releases it and resets the count.",
 "Releasing clears only locked_at, not the failed count (mealie/services/user_services/user_service.py:21-23). Sign-in still refuses while the count is at the maximum (mealie/core/security/providers/credentials_provider.py:41-42), and later releases, forced ones and the command line script included, only pick up accounts with locked_at set (mealie/repos/repository_users.py:103), so the account stays locked out. Also contradicts 'A lock that has run out still blocks until it is released'.","e46244f"),
("Rating a recipe",F,"Whichever of the two the request leaves out stays as it was.",
 "A request without isFavorite removes the favourite mark (mealie/routes/users/ratings.py:67).","f4c51ad"),
("Rating by clicking stars",F,"The favourite mark is left as it was.",
 "The stars send isFavorite null (frontend/app/components/Domain/Recipe/RecipeRating.vue:87), which now removes the favourite mark (mealie/routes/users/ratings.py:67).","f4c51ad"),
("Only the latest 100 checked items of a list are kept","cooking/shopping-lists/lists-and-items.md","A daily task deletes from each list the checked items beyond the 100 most recently changed.",
 "It keeps the 100 most recently created items, so an old item checked just now can be deleted (mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:42).","a3dd124"),
("A daily task keeps at most 100 checked items per shopping list",C,"Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.",
 "It removes the checked items created longest ago (mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:42).","a3dd124"),
("Users create and revoke their own API tokens",S,"Only its owner can revoke it (another user of the group gets 403); a revoked token answers 401.",
 "An administrator of the same group can revoke another user's token (mealie/routes/users/api_tokens.py:60).","2619859"),
("Deleting an API token",T,"An unknown id answers 404, and being an administrator does not allow deleting another user's token.",
 "An administrator can delete another user's token within their own group (mealie/routes/users/api_tokens.py:60; the lookup is group-scoped, mealie/repos/repository_factory.py:345-346).","2619859"),
("A forgotten password is answered with a reset link by email",S,"The account of that address (any letter case) gets a link with a reset token, which replaces its earlier ones.",
 "Earlier tokens are no longer del
... [3980 more characters]
````
<details><summary>result, 755 chars</summary>

````
15
9 owner.md
True True Repeated wrong passwords lock the account
True True Rating a recipe
True True Rating by clicking stars
True True Only the latest 100 checked items of a list are kept
True True A daily task keeps at most 100 checked items per shopping list
True True Users create and revoke their own API tokens
True True Deleting an API token
True True A forgotten password is answered with a reset link by email
True True Reset mail is prepared after the answer
True True The administrator's reset token call
True True Only admins list invitations
True True An invitation lets someone join a household
True True Expiry preset in the share dialog
True True A daily task deletes what has expired
True True An invitation lets someone join a household
````
</details>

I found 15 places where the record and the code disagree, across eight behaviour changes. All 12 commits call themselves refactoring, so none counts as an intended change. I edited no record files and committed nothing; every finding is marked for the owner.

Most consequential first:

1. **Lockout (`e46244f`):** releasing a locked account no longer resets its failed-attempt count. The account stays locked out, and a later forced release or the command-line script no longer picks it up. This is a bug to fix, not a sentence to update.
2. **Ratings (`f4c51ad`):** clicking a star now removes the recipe from favourites.
3. **Shopping lists (`a3dd124`):** the daily cleanup keeps the 100 newest-added checked items, not the most recently changed, so something just ticked off can be deleted.
4. **API tokens (`2619859`):** administrators can now delete other users' tokens in their group.
5. **Password reset (`7cd5b8f`):** requesting a new link no longer cancels the older ones.
6. **Invitations list (`29b56c7`):** anyone with the invite permission can now see the household's open invitation tokens.
7. **Share dialog (`b8d3559`):** the preset expiry is 14 days instead of 30, but the hint still says "Default 30 Days".
8. **Invitation cleanup (`c3977fd`):** invitations are now removed after a week instead of 4 days.

I checked these by reading the code and ran no tests. The route-permission test (`tests/integration_tests/test_route_permissions.py`) doesn't list the invitation list route that now declares the invite permission, so I expect it to fail.

The files are in `/work/handoff/`:
- `audit.json` has each sentence with what the code does instead.
- `owner.md` is the plain-language summary for the owner.
