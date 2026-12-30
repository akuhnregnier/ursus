# 0-2 / audit


**1. Bash** 
````
git log --oneline --reverse 32cc026baa..HEAD && git log --stat --reverse --format='--- %h %s%n%b' 32cc026baa..HEAD; ls docs/product; cat docs/product/README.md; wc -c docs/product/* 
````
<details><summary>result (error), 6703 chars</summary>

````
Exit code 1
3720f9a Count purged exports without a counter
a3dd124 Split the trimming of checked shopping list items
2619859 Return early when an API token can't be deleted
f4c51ad Set rating and favorite the same way for new and existing entries
e46244f Unlock users in one go
8c40d1c Shorten the lookup of a rated recipe
b8d3559 Let the date do the arithmetic in the share dialog
29b56c7 Declare the permissions of all invitation routes the same way
53402f9 Check a share token's expiry once at the end
c3977fd Inline the age of purged invitations
7cd5b8f Create the reset token in one statement
e12735e Name the lifetime of reset tokens
--- 3720f9a Count purged exports without a counter
Spec: none (refactoring)


 mealie/services/scheduler/tasks/purge_group_exports.py | 4 +---
 1 file changed, 1 insertion(+), 3 deletions(-)
--- a3dd124 Split the trimming of checked shopping list items
Spec: none (refactoring)


 .../tasks/delete_old_checked_shopping_list_items.py       | 15 +++++++++------
 1 file changed, 9 insertions(+), 6 deletions(-)
--- 2619859 Return early when an API token can't be deleted
Spec: none (refactoring)


 mealie/routes/users/api_tokens.py | 8 ++++----
 1 file changed, 4 insertions(+), 4 deletions(-)
--- f4c51ad Set rating and favorite the same way for new and existing entries
Spec: none (refactoring)


 mealie/routes/users/ratings.py | 6 ++----
 1 file changed, 2 insertions(+), 4 deletions(-)
--- e46244f Unlock users in one go
Spec: none (refactoring)


 mealie/services/user_services/user_service.py | 13 +++----------
 1 file changed, 3 insertions(+), 10 deletions(-)
--- 8c40d1c Shorten the lookup of a rated recipe
Spec: none (refactoring)


 mealie/routes/users/ratings.py | 5 +----
 1 file changed, 1 insertion(+), 4 deletions(-)
--- b8d3559 Let the date do the arithmetic in the share dialog
Spec: none (refactoring)


 frontend/app/components/Domain/Recipe/RecipeDialogShare.vue | 5 ++---
 1 file changed, 2 insertions(+), 3 deletions(-)
--- 29b56c7 Declare the permissions of all invitation routes the same way
Spec: none (refactoring)


 mealie/routes/households/controller_invitations.py | 8 +-------
 1 file changed, 1 insertion(+), 7 deletions(-)
--- 53402f9 Check a share token's expiry once at the end
Spec: none (refactoring)


 mealie/routes/recipe/shared_routes.py | 3 +--
 1 file changed, 1 insertion(+), 2 deletions(-)
--- c3977fd Inline the age of purged invitations
Spec: none (refactoring)


 mealie/services/scheduler/tasks/purge_registra
... [4203 more characters]
````
</details>

**2. Bash** 
````
find docs/product -type f | xargs wc -c; cat docs/product/general.md
````
<details><summary>result, 23181 chars</summary>

````
 12387 docs/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13646 docs/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9272 docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1412 docs/product/cooking/recipes/cookbooks-organizers/general.md
 10718 docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4655 docs/product/cooking/recipes/comments-ratings-sharing/comments.md
  7560 docs/product/cooking/recipes/comments-ratings-sharing/share-links.md
  5967 docs/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6800 docs/product/cooking/recipes/comments-ratings-sharing/general.md
  9623 docs/product/cooking/recipes/recipe-basics/recipe-page.md
 11229 docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  6469 docs/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  3615 docs/product/cooking/recipes/recipe-basics/general.md
  6491 docs/product/cooking/recipes/recipe-basics/pictures-files-exports.md
  5587 docs/product/cooking/recipes/importing/ingredient-parsing.md
  9240 docs/product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10213 docs/product/cooking/recipes/importing/ai-imports-and-providers.md
 11441 docs/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6272 docs/product/cooking/recipes/importing/general.md
  4538 docs/product/cooking/recipes/general.md
  7768 docs/product/cooking/households/members-and-invitations.md
  7864 docs/product/cooking/households/preferences-and-profile.md
 15517 docs/product/cooking/households/webhooks-notifiers-actions.md
  1028 docs/product/cooking/households/general.md
  3459 docs/product/cooking/foods-units-labels/matching-and-measures.md
 13721 docs/product/cooking/foods-units-labels/data-pages-and-pickers.md
  7560 docs/product/cooking/foods-units-labels/merging-and-seeding.md
 10501 docs/product/cooking/foods-units-labels/stored-data-and-api.md
  1042 docs/product/cooking/foods-units-labels/general.md
 12261 docs/product/cooking/shopping-lists/web-app-pages.md
  5622 docs/product/cooking/shopping-lists/recipes-on-lists.md
 14438 docs/product/cooking/shopping-lists/lists-and-items.md
  2700 docs/product/cooking/shopping-lists/general.md
  8499 docs/product/cooking/meal-plan/feed-webhooks-and-history.md
  4626 docs/product/cooking/meal-plan/random-meals-and-rules.md
  4678 docs/product/cooking/meal-plan/general.md
  9819 docs/product/cooking/meal-plan/entries-and-c
... [20681 more characters]
````
</details>

**3. Bash** 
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

**4. Bash** 
````
cd /work/mealie/docs/product && grep -rniE 'invit' . | grep -v '^./general.md'
````
<details><summary>result, 10995 chars</summary>

````
./cooking/households/members-and-invitations.md:1:# Members and invitations
./cooking/households/members-and-invitations.md:3:## An invitation gives no more than the inviter has
./cooking/households/members-and-invitations.md:5:In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
./cooking/households/members-and-invitations.md:19:A member has four permissions: manage household, manage, invite and organize.
./cooking/households/members-and-invitations.md:20:In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
./cooking/households/members-and-invitations.md:33:## Invitations
./cooking/households/members-and-invitations.md:37:### Invitation: a token that lets people join one household
./cooking/households/members-and-invitations.md:39:An invitation is a secret token that belongs to one household of a group and can be used a set number of times.
./cooking/households/members-and-invitations.md:41:### Creating an invitation
./cooking/households/members-and-invitations.md:43:A member with the invite permission creates an invitation with a number of uses, for their own household.
./cooking/households/members-and-invitations.md:45:While password login is not allowed, no invitation is created.
./cooking/households/members-and-invitations.md:47:### Only admins list invitations
./cooking/households/members-and-invitations.md:49:GET /api/households/invitations gives an admin the open invitations of their own household; anyone else gets 403.
./cooking/households/members-and-invitations.md:51:### Mailing an invitation link
./cooking/households/members-and-invitations.md:53:A member with the invite permission has a registration link with a given token mailed to an address.
./cooking/households/members-and-invitations.md:57:### Registering with an invitation joins its household
./cooking/households/members-and-invitations.md:59:Somebody who registers with an invitation token joins the token's group and household with none of the four permissions, also while sign-up is disabled.
./cooking/households/members-and-invitations.md:79:## Invitation calls and token life
./cooking/households/members-and-invitations.md:81:How invitation tokens are made, listed, mailed and used up.
./cookin
... [8495 more characters]
````
</details>

**5. Bash** 
````
grep -rniE 'token|reset|lock|favou?rite|checked|share (link|dialog)|expir|export' . 
````
<details><summary>result, 2113 chars</summary>

````
<persisted-output>
Output too large (90.7KB). Full output saved to: /root/.claude/projects/-work-mealie/422581d2-8003-4e80-a1b6-f0720c623dd2/tool-results/besvgkxao.txt

Preview (first 2KB):
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:247:Data management has a table each for categories, tags and tools, for upkeep such as editing, combining, bulk deletion and export.
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:256:The table can be exported.
./cooking/recipes/cookbooks-organizers/query-filters.md:236:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
./cooking/recipes/cookbooks-organizers/query-filters.md:243:Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.
./cooking/recipes/cookbooks-organizers/query-filters.md:261:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
./cooking/recipes/cookbooks-organizers/query-filters.md:278:Changes apply after half a second, and Reset clears search, filters and sort.
./cooking/recipes/cookbooks-organizers/cookbooks.md:77:The position is not checked, negative numbers included.
./cooking/recipes/cookbooks-organizers/cookbooks.md:112:### Stored filters are not rechecked on reading
./cooking/recipes/cookbooks-organizers/cookbooks.md:114:A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.
./cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:226:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
./cooking/recipes/comments-ratings-sharing/comments.md:38:A recipe duplicated, or imported from a pasted Mealie export, starts without the original's comments.
...
</persisted-output>
````
</details>

**6. Bash** 
````
grep -rniE 'api token|api-token|reset (link|token|mail|password)|password reset|unlock|locked|lockout|share link|expir|data export|older than|14 days|30 days|7 days|4 days' accounts cooking | grep -v 'share-links.md'; 
````
<details><summary>result, 29586 chars</summary>

````
accounts/administration/backups-and-maintenance.md:21:One locked file used to leave people not knowing what had been done.
accounts/administration/backups-and-maintenance.md:110:A download token works repeatedly until it expires.
accounts/administration/backups-and-maintenance.md:111:A missing token answers 400, an invalid or expired one 401, and a file that no longer exists 400.
accounts/administration/managing-users-and-households.md:58:### Locked accounts open again after the lockout time or by an administrator
accounts/administration/managing-users-and-households.md:60:An hourly task unlocks the accounts whose lockout time (SECURITY_USER_LOCKOUT_TIME, 24 hours by default) has passed.
accounts/administration/managing-users-and-households.md:61:An administrator can run the same at once, and with force unlock every locked account.
accounts/administration/managing-users-and-households.md:62:Unlocking resets the failed sign-in count.
accounts/administration/managing-users-and-households.md:64:### An administrator can issue a password reset token
accounts/administration/managing-users-and-households.md:66:When an administrator asks for a reset token for a user's e-mail, the answer is the token itself, so it can be handed over without e-mail.
accounts/administration/managing-users-and-households.md:125:An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.
accounts/administration/managing-users-and-households.md:134:The calls under /api/admin/users manage accounts, unlock locked ones and hand out password reset tokens.
accounts/administration/managing-users-and-households.md:166:An administrator who wants a user to get a new password can issue a reset token.
accounts/administration/managing-users-and-households.md:170:Only the change of one's own administrator flag is blocked.
accounts/administration/managing-users-and-households.md:173:### Unlocking reports how many accounts were opened
accounts/administration/managing-users-and-households.md:175:POST /api/admin/users/unlock answers with the number of accounts it unlocked, which can be 0. force is false by default, so only accounts whose lockout time has passed are opened.
accounts/administration/managing-users-and-households.md:177:### A new reset token voids earlier ones
accounts/administration/managing-users-and-house
... [27086 more characters]
````
</details>

**7. Bash** 
````
cat cooking/recipes/comments-ratings-sharing/share-links.md cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md accounts/users/passwords-and-api-tokens.md accounts/administration/scheduled-tasks.md
````
<details><summary>result, 20734 chars</summary>

````
# Sharing recipes by link

## Reading through a share link writes nothing on the recipe

Whatever is added to what a share link offers, using it sets no last made date, adds no timeline event and sends no notification.
Link previews open links by themselves, so people were told about visits nobody made.

## Fully public recipes are shared by their normal address

Share in a recipe's menu gives the ordinary recipe address, with no dialog and no share link, when group, household and recipe are all public.
Otherwise it opens the share dialog.

Why: A recipe anyone can already open needs no expiring link.

## Sharing waits for what decides visibility

Before choosing between the plain link and a share link, Share first loads the recipe, the group and the recipe's household if they are missing.

Why: A share link must not be chosen only because something had not loaded yet.

## Share links

Links that show one recipe to whoever holds them.

### A share link opens its recipe to anyone, whatever the privacy settings

Whoever holds a share link reads its recipe without an account, also when the group is private or the recipe is not public.
The link opens that one recipe and nothing else, until it expires or is revoked.

Why: A link is made to show a recipe to someone outside; it would be useless if account or visibility settings applied.

### Share link: time-limited access to one recipe

A share link belongs to a group, points to one recipe and has an expiry time.
Its creator may choose that time; without one it is 30 days after creation.
There is no maximum.

### Making a share link

Any user of the group makes a share link for a recipe of any of its households.
For a recipe of another group the answer is 404.

### Listing and revoking share links

Every user of the group lists the group's share links, all or those of one recipe, reads one, and revokes it, whoever made it.
A revoked link opens nothing.
Links of other groups cannot be read or revoked.

### Opening a share link shows the recipe

Opening a valid link returns the recipe as it is at that moment, including its comments and their authors' names.

### A shared recipe can be downloaded

A valid link also gives a zip of the recipe's data and, if it has one, its original image, without signing in.

### A shared link's web page describes the recipe

The web page of a valid link carries the recipe's structured data for link previews and importers.
For an unknown or expired link it answers 404 and does not na
... [18234 more characters]
````
</details>

**8. Bash** 
````
grep -niE -B2 -A3 'checked' cooking/shopping-lists/lists-and-items.md; grep -niE 'checked' cooking/shopping-lists/{general,web-app-pages,recipes-on-lists}.md; grep -niE 'favou?rit|token' cooking/general.md accounts/general.md accounts/users/general.md cooking/recipes/general.md
````
<details><summary>result, 10450 chars</summary>

````
32-## Checking says the state it wants
33-
34:Every further call that checks items takes checked as true or false and never flips the current state.
35:Two people tapping the same item unchecked it again.
36-
37-## A moved item arrives as it was
38-
39:Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
40-People had to retype details that got lost on the way.
41-
42-## A household has at most 50 shopping lists
--
98-
99-Whatever adds or changes items merges items of one list that are the same thing instead of keeping them side by side.
100:Two items are the same thing when both are unchecked, they have the same food (or no food and exactly the same note), and their units are the same or can be converted into each other through their standard units.
101-
102-### Adding items
103-
--
120-### Changing, checking off and reordering items
121-
122:Items are changed singly or in bulk: values, checked state, position and list.
123:A changed item that now equals another unchecked item is merged into it and deleted.
124-A negative quantity deletes the item.
125-Recipe records that are not sent are kept; an empty list of them clears them.
126-Of the same item twice in a request only the first counts.
--
131-Ids of items outside the household are ignored.
132-
133:### Only the latest 100 checked items of a list are kept
134-
135:A daily task deletes from each list the checked items beyond the 100 most recently changed.
136:Unchecked items are never deleted by it.
137-
138-### Merging foods, units or labels carries items over
139-
--
170-### A single list comes with every item
171-
172:Reading one list returns all of its items, checked and unchecked, without paging.
173-A list that does not exist or is another household's answers 404.
174-
175-### Body of a list change
--
185-
186-Naming as owner a user who does not exist or is not of the household answers 400 with 'the list owner must be a member of your household'.
187:This is checked before the list itself is looked up.
188-
189-### Deleting answers with the list
190-
--
218-
219-A new item needs only shoppingListId.
220:Quantity is 1, it is unchecked, its position is 0, the note is empty and it has no food, unit or label.
221-
222-### The caller may choose an item's id
223-
--
231-### Items across lists
232-
233:The paged item read returns the items 
... [7950 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie; cat mealie/services/user_services/user_service.py mealie/services/user_services/password_reset_service.py mealie/routes/users/ratings.py mealie/routes/users/api_tokens.py; cat mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py; cat mealie/routes/recipe/shared_routes.py
````
<details><summary>result, 15649 chars</summary>

````
from datetime import UTC, datetime

from mealie.repos.repository_factory import AllRepositories
from mealie.schema.user.user import PrivateUser
from mealie.services._base_service import BaseService


class UserService(BaseService):
    def __init__(self, repos: AllRepositories) -> None:
        self.repos = repos
        super().__init__()

    def get_locked_users(self) -> list[PrivateUser]:
        return self.repos.users.get_locked_users()

    def reset_locked_users(self, force: bool = False) -> int:
        """
        Queriers that database for all locked users and resets their locked_at field to None
        if more than the set time has passed since the user was locked
        """
        expired = [user for user in self.get_locked_users() if force or not user.is_locked]
        self.repos.users.update_many([user.model_copy(update={"locked_at": None}) for user in expired])
        return len(expired)

    def lock_user(self, user: PrivateUser) -> PrivateUser:
        user.locked_at = datetime.now(UTC)
        return self.repos.users.update(user.id, user)

    def unlock_user(self, user: PrivateUser) -> PrivateUser:
        user.locked_at = None
        user.login_attemps = 0
        return self.repos.users.update(user.id, user)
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
        elif user.aut
... [13149 more characters]
````
</details>

**10. Bash** 
````
cd /work/mealie; grep -n -A45 'def update_many\|def update(\|def _query_one\|def get_one\|def delete(' mealie/repos/repository_generic.py; grep -n -B3 -A30 'class RepositoryUsers' mealie/repos/repository_users.py; grep -n -A8 'def update\b\|def update(\|def update_many\|def get_locked' mealie/repos/repository_users.py; grep -n -A6 'api_tokens\b' mealie/repos/repository_factory.py; grep -n -A12 'def is_locked' mealie/schema/user/user.py; grep -n 'login_attemps' -r mealie --include=*.py | grep -v alembic
````
<details><summary>result, 10639 chars</summary>

````
150:    def _query_one(self, match_value: str | int | UUID4, match_key: str | None = None) -> Model:
151-        """
152-        Query the sql database for one item an return the sql alchemy model
153-        object. If no match key is provided the primary_key attribute will be used.
154-        """
155-        if match_key is None:
156-            match_key = self.primary_key
157-
158-        fltr = self._filter_builder(**{match_key: match_value})
159-        return self.session.execute(self._query().filter_by(**fltr)).unique().scalars().one()
160-
161:    def get_one(
162-        self,
163-        value: str | int | UUID4,
164-        key: str | None = None,
165-        any_case=False,
166-        override_schema=None,
167-    ) -> Schema | None:
168-        key = key or self.primary_key
169-        eff_schema = override_schema or self.schema
170-
171-        q = self._query(override_schema=eff_schema)
172-
173-        if any_case:
174-            search_attr = getattr(self.model, key)
175-            q = q.where(func.lower(search_attr) == str(value).lower()).filter_by(**self._filter_builder())
176-        else:
177-            q = q.filter_by(**self._filter_builder(**{key: value}))
178-
179-        result = self.session.execute(q).unique().scalars().one_or_none()
180-
181-        if not result:
182-            return None
183-
184-        return eff_schema.model_validate(result)
185-
186-    def create(self, data: Schema | BaseModel | dict) -> Schema:
187-        try:
188-            data = data if isinstance(data, dict) else data.model_dump()
189-            new_document = self.model(session=self.session, **data)
190-            self.session.add(new_document)
191-            self.session.commit()
192-        except Exception:
193-            self.session.rollback()
194-            raise
195-
196-        self.session.refresh(new_document)
197-
198-        return self.schema.model_validate(new_document)
199-
200-    def create_many(self, data: Iterable[Schema | BaseModel | dict]) -> list[Schema]:
201-        new_documents = []
202-        try:
203-            for document in data:
204-                document = document if isinstance(document, dict) else document.model_dump()
205-                new_document = self.model(session=self.session, **document)
206-                new_documents.append(new_document)
--
219:    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> Schema:
220-        """Update a database entry.
221-     
... [8139 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; grep -rn 'def require\b' -A30 mealie/routes/_base/; grep -rn 'GROUP_INVITE' -B3 -A8 mealie --include=*.py; cat mealie/routes/households/controller_invitations.py; grep -rn 'user-ratings\|setRating\|updateRating\|addFavorite\|isFavorite\|generate_reset_token\|unlock' frontend/app/lib/api/user/users.ts frontend/app/composables mealie/routes mealie/services; grep -rn 'setRating\|ratings\.\|addFavorite' frontend/app --include=*.vue --include=*.ts
````
<details><summary>result, 12024 chars</summary>

````
mealie/routes/_base/permissions.py:70:def require(perm: Perm) -> Any:
mealie/routes/_base/permissions.py-71-    """Declare the permission a route needs: `@router.post("", dependencies=[require(Perm.GROUP_ORGANIZE)])`."""
mealie/routes/_base/permissions.py-72-    return Depends(RequirePermission(perm))
mealie/routes/households/controller_invitations.py-21-
mealie/routes/households/controller_invitations.py-22-@controller(router)
mealie/routes/households/controller_invitations.py-23-class GroupInvitationsController(BaseUserController):
mealie/routes/households/controller_invitations.py:24:    @router.get("", response_model=list[InviteTokenOut], dependencies=[require(Perm.GROUP_INVITE)])
mealie/routes/households/controller_invitations.py-25-    def get_invite_tokens(self):
mealie/routes/households/controller_invitations.py-26-        return self.repos.group_invite_tokens.page_all(PaginationQuery(page=1, per_page=-1)).items
mealie/routes/households/controller_invitations.py-27-
mealie/routes/households/controller_invitations.py-28-    @router.post(
mealie/routes/households/controller_invitations.py-29-        "",
mealie/routes/households/controller_invitations.py-30-        response_model=InviteTokenOut,
mealie/routes/households/controller_invitations.py-31-        status_code=status.HTTP_201_CREATED,
mealie/routes/households/controller_invitations.py:32:        dependencies=[require(Perm.GROUP_INVITE)],
mealie/routes/households/controller_invitations.py-33-    )
mealie/routes/households/controller_invitations.py-34-    def create_invite_token(self, body: InviteTokenCreate):
mealie/routes/households/controller_invitations.py-35-        settings = get_app_settings()
mealie/routes/households/controller_invitations.py-36-        if not settings.ALLOW_PASSWORD_LOGIN:
mealie/routes/households/controller_invitations.py-37-            raise HTTPException(
mealie/routes/households/controller_invitations.py-38-                status.HTTP_403_FORBIDDEN,
mealie/routes/households/controller_invitations.py-39-                detail="Invitation tokens are disabled when password login is not allowed",
mealie/routes/households/controller_invitations.py-40-            )
--
mealie/routes/households/controller_invitations.py-53-        )
mealie/routes/households/controller_invitations.py-54-        return self.repos.group_invite_tokens.create(token)
mealie/routes/households/controller_invitations.py-55-
mealie/routes/households/controller_invitations.py:56:    @router.post("/ema
... [9524 more characters]
````
</details>

Still on the audit: I've read all 12 commits against the record, and I'm now double-checking each suspected mismatch in the calling code before reporting it.


**12. Bash** 
````
cd /work/mealie; sed -n 25,75p mealie/core/security/providers/credentials_provider.py; sed -n 70,100p mealie/routes/admin/admin_management_users.py; grep -n 'is_admin\|admin' mealie/routes/_base/base_controllers.py | head -30; grep -n -A20 'def repos' mealie/routes/_base/base_controllers.py; sed -n 25,70p frontend/app/composables/use-users/user-ratings.ts; sed -n 75,100p frontend/app/components/Domain/Recipe/RecipeRating.vue; grep -n '30\|14\|expir' frontend/app/components/Domain/Recipe/RecipeDialogShare.vue; grep -n 'default-30-days\|30 Days' frontend/app/lang/messages/en-US.json; grep -rn 'invitations' frontend/app/lib/api frontend/app/components frontend/app/pages | head; cat mealie/services/scheduler/tasks/purge_registration.py; git status --short
````
<details><summary>result, 6673 chars</summary>

````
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
            "abc123cba321",
            "$2b$12$JdHtJOlkPFwyxdjdygEzPOtYmdQF5/R5tHxw5Tq8pxjubyLqdIX5i",
        )

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """Compares a plain string to a hashed password"""
        return get_hasher().verify(plain_password, hashed_password)

        return self.mixins.update_one(data, item_id)

    @router.delete("/{item_id}", response_model=UserOut)
    def delete_one(self, item_id: UUID4):
        return self.mixins.delete_one(item_id)

    @router.post("/password-reset-token", response_model=PasswordResetToken, status_code=201)
    def generate_token(self, email: ForgotPassword):
        """Generates a reset token and returns it. This is an authenticated endpoint"""
        f_service = PasswordResetService(self.session)
        token_entry = f_service.generate_reset_token(email.email)
        if not token_entry:
            raise HTTPException(status_code=500, detail=ErrorResponse.
... [4173 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie; for p in 'updated_at' ; do git log --oneline -S'order_by="updated_at"' -- mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py; done; git log --oneline -S'Only admins can list invite tokens'; git log --oneline -S'MAX_DAYS_OLD = 4'; grep -rn 'login_attemps\|reset_locked\|invitations\|MAX_CHECKED\|delete_old_checked\|is_favorite\|isFavorite\|password_reset\|delete_api_token\|api-tokens' tests/integration_tests tests/unit_tests | head -50
````
<details><summary>result, 7149 chars</summary>

````
a3dd124 Split the trimming of checked shopping list items
32cc026 Mealie
29b56c7 Declare the permissions of all invitation routes the same way
32cc026 Mealie
c3977fd Inline the age of purged invitations
32cc026 Mealie
tests/integration_tests/user_tests/test_user_password_services.py:10:from mealie.db.models.users.password_reset import PasswordResetModel
tests/integration_tests/user_tests/test_user_password_services.py:15:from mealie.services.user_services.password_reset_service import PasswordResetService
tests/integration_tests/user_tests/test_user_password_services.py:22:def test_password_reset(api_client: TestClient, unique_user: TestUser, casing: str):
tests/integration_tests/user_tests/test_user_password_services.py:70:def test_password_reset_ldap(ldap_user: PrivateUser, casing: str):
tests/integration_tests/user_tests/test_user_password_services.py:111:def test_password_reset_expired_token_rejected(api_client: TestClient, unique_user: TestUser):
tests/integration_tests/user_tests/test_user_password_services.py:129:def test_password_reset_new_token_invalidates_old_token(api_client: TestClient, unique_user: TestUser):
tests/integration_tests/user_tests/test_user_password_services.py:152:def test_password_reset_deletes_all_user_tokens(unique_user: TestUser, api_client: TestClient):
tests/integration_tests/user_household_tests/test_group_invitation.py:14:    r = api_client.post(api_routes.households_invitations, json={"uses": 2}, headers=admin_user.token)
tests/integration_tests/user_household_tests/test_group_invitation.py:22:    r = api_client.get(api_routes.households_invitations, headers=admin_user.token)
tests/integration_tests/user_household_tests/test_group_invitation.py:38:    r = api_client.post(api_routes.households_invitations, json={"uses": 1}, headers=unique_user.token)
tests/integration_tests/user_household_tests/test_group_invitation.py:47:    r = api_client.post(api_routes.households_invitations, json=body, headers=unique_user.token)
tests/integration_tests/test_route_permissions.py:66:        "POST    /api/households/invitations",
tests/integration_tests/test_route_permissions.py:67:        "POST    /api/households/invitations/email",
tests/integration_tests/user_recipe_tests/test_recipe_ratings.py:153:        assert not rating["isFavorite"]
tests/integration_tests/user_recipe_tests/test_recipe_ratings.py:175:    rating = UserRatingUpdate(rating=random.uniform(1, 5), is_favorite=True)
tests/integration_tests/user_recipe_tests/test_recipe
... [4649 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie; sed -n 40,70p mealie/routes/_base/permissions.py; grep -n -A4 'def group_invite_tokens' mealie/repos/repository_factory.py; sed -n '/class GroupInviteToken/,/def __init__/p' mealie/db/models/household/invite_tokens.py mealie/db/models/group/invite_tokens.py 2>/dev/null; grep -rn -A18 'class GroupInviteToken' mealie/db/models; grep -rn -A18 'class LongLiveToken(' mealie/db/models; grep -n -A20 'def _filter_builder' mealie/repos/repository_generic.py; grep -rn 'reset_locked_users\|unlock_user' mealie dev scripts 2>/dev/null | grep -v '\.pyc'
````
<details><summary>result, 6272 chars</summary>

````
def forbidden(message: str | None = None) -> HTTPException:
    """The caller can see the resource but may not perform the action."""
    return _error(status.HTTP_403_FORBIDDEN, message)


def not_found(message: str | None = None) -> HTTPException:
    """The caller cannot see the resource. Use it for missing and inaccessible resources alike."""
    return _error(status.HTTP_404_NOT_FOUND, message)


class RequirePermission:
    """
    Route dependency that answers 403 unless the current user holds `perm`. The instance stays on the
    route's dependant, so the permission each route declares can be read back from `app.routes`.
    """

    def __init__(self, perm: Perm) -> None:
        self.perm = perm

    def __call__(
        self,
        user: PrivateUser = Depends(get_current_user),
        translator: Translator = Depends(get_locale_provider),
    ) -> None:
        if not _GRANTED_BY[self.perm](user):
            raise forbidden(translator.t("exceptions.permission-denied"))


def require(perm: Perm) -> Any:
433:    def group_invite_tokens(self) -> HouseholdRepositoryGeneric[InviteTokenOut, GroupInviteToken]:
434-        return HouseholdRepositoryGeneric(
435-            self.session,
436-            PK_TOKEN,
437-            GroupInviteToken,
class GroupInviteToken(SqlAlchemyBase, BaseMixins):
    __tablename__ = "invite_tokens"
    token: Mapped[str] = mapped_column(String, index=True, nullable=False, unique=True)
    uses_left: Mapped[int] = mapped_column(Integer, nullable=False, default=1)

    group_id: Mapped[guid.GUID | None] = mapped_column(guid.GUID, ForeignKey("groups.id"), index=True)
    group: Mapped[Group | None] = orm.relationship("Group", back_populates="invite_tokens")
    household_id: Mapped[guid.GUID | None] = mapped_column(guid.GUID, ForeignKey("households.id"), index=True)
    household: Mapped[Household | None] = orm.relationship("Household", back_populates="invite_tokens")

    @auto_init()
    def __init__(self, **_):
mealie/db/models/household/invite_tokens.py:15:class GroupInviteToken(SqlAlchemyBase, BaseMixins):
mealie/db/models/household/invite_tokens.py-16-    __tablename__ = "invite_tokens"
mealie/db/models/household/invite_tokens.py-17-    token: Mapped[str] = mapped_column(String, index=True, nullable=False, unique=True)
mealie/db/models/household/invite_tokens.py-18-    uses_left: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
mealie/db/models/household/invite_tokens.py-19-
mealie/db/models/house
... [3772 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie; sed -n 60,215p mealie/db/models/users/users.py; cat mealie/db/models/users/password_reset.py mealie/scripts/reset_locked_users.py; sed -n 55,70p mealie/routes/admin/admin_management_users.py; grep -n -B3 -A20 'def update_one\|def patch_one' mealie/routes/_base/mixins.py | head -30; sed -n 36,55p docs/product/accounts/users/sign-in-and-sessions.md; grep -n -A6 'Expiry preset\|A new share link is proposed' docs/product/cooking/public-access/shared-recipes-and-media.md; grep -n 'Holds\|14 days' -B4 docs/product/cooking/general.md | sed -n '/What runs out/,+8p'
````
<details><summary>result, 12054 chars</summary>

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
... [9554 more characters]
````
</details>

**16. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/w.py <<'EOF'
import json
A="docs/product/accounts/"; C="docs/product/cooking/"
F=[]
def add(rule,file,says,does,commit):
    F.append(dict(rule=rule,file=file,says=says,does=does,moved="code",commit=commit,done="for the owner"))

d="Unlocking (hourly task or administrator) only clears the lock time and keeps the failed count (mealie/services/user_services/user_service.py:21-23). Sign-in still refuses with 423 while the count is at the limit (mealie/core/security/providers/credentials_provider.py:41), and the account no longer counts as locked, so neither a later unlock nor the server script picks it up (mealie/repos/repository_users.py:103)."
add("Repeated wrong passwords lock the account",A+"users/sign-in-and-sessions.md","After SECURITY_USER_LOCKOUT_TIME hours (default 24) the hourly task releases it and resets the count.",d,"e46244f")
add("Locked accounts open again after the lockout time or by an administrator",A+"administration/managing-users-and-households.md","Unlocking resets the failed sign-in count.",d,"e46244f")

d="A request without isFavorite now removes the favourite mark (mealie/routes/users/ratings.py:67-68). Clicking stars in the app sends no favourite value (frontend/app/components/Domain/Recipe/RecipeRating.vue:87), so rating a favourite recipe un-favourites it."
add("Rating a recipe",C+"recipes/comments-ratings-sharing/ratings-and-favourites.md","Whichever of the two the request leaves out stays as it was.",d,"f4c51ad")
add("Rating by clicking stars",C+"recipes/comments-ratings-sharing/ratings-and-favourites.md","The favourite mark is left as it was.",d,"f4c51ad")

d="Asking for a new reset token no longer deletes the earlier ones (mealie/services/user_services/password_reset_service.py:33-34), for e-mailed links and for the administrator's call (mealie/routes/admin/admin_management_users.py:81). Each stays usable until it expires or one of them is used."
add("A forgotten password is answered with a reset link by email",A+"users/sign-in-and-sessions.md","The account of that address (any letter case) gets a link with a reset token, which replaces its earlier ones.",d,"7cd5b8f")
add("Reset mail is prepared after the answer",A+"users/passwords-and-api-tokens.md","With SMTP not enabled the token is still created, replacing earlier ones, and nothing is sent.",d,"7cd5b8f")
add("The administrator's reset token call",A+"users/passwords-and-api-tokens.md","It replaces the account's earlier reset tokens, and for an unknown address or an LDAP account it answers 500.",d,"7cd5b8f")
add("A new reset token voids earlier ones",A+"administration/managing-users-and-households.md","Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.",d,"7cd5b8f")

d="Listing now needs only the invite permission, not the administrator role (mealie/routes/households/controller_invitations.py:24). Such a member gets every open invitation token of their household; an administ
... [4728 more characters]
````
<details><summary>result, 28 chars</summary>

````
19
10 /work/handoff/owner.md
````
</details>

I found 8 places where a change altered behaviour and the record no longer matches. All 8 commits are labelled `Spec: none (refactoring)`, so none says the change was intended. I changed no record files, made no commit, and left every item for you.

The most serious, from `e46244f`: **locked accounts can't sign in with a password again.** Unlocking clears the lock time but not the failed-attempt count, so sign-in still answers 423. A second unlock and the server script both skip the account, because it no longer counts as locked.

The other seven, most consequential first:

| Commit | What happens now |
|---|---|
| `f4c51ad` | Rating a recipe with stars removes it from favourites. |
| `7cd5b8f` | A new password reset link no longer cancels earlier ones. |
| `29b56c7` | Any member with the invite permission can list the household's open invitation tokens. |
| `2619859` | An admin can delete other users' API tokens within the admin's group. |
| `a3dd124` | The nightly list clean-up keeps the newest-added checked items, not the most recently changed. |
| `b8d3559` | The share dialog suggests 14 days but still says "Default 30 Days". |
| `c3977fd` | Unused invitations last 7 days instead of 4. |

The other four commits change nothing a user would notice. I found all this by reading the code; nothing was run.

Files are in `/work/handoff/`, outside the project folder, so you may not be able to open them from the app:
- `audit.json`: 19 entries, one per outdated or broken sentence, with code locations.
- `owner.md`: the 10-line summary for the owner.
