# 0-1 / audit


**1. Bash** 
````
git status --short | head; git log --oneline | head -20; ls docs/product docs/product/accounts; cat docs/product/README.md; wc -l docs/product/accounts/*
````
<details><summary>result (error), 4498 chars</summary>

````
Exit code 1
e12735e Name the lifetime of reset tokens
7cd5b8f Create the reset token in one statement
c3977fd Inline the age of purged invitations
53402f9 Check a share token's expiry once at the end
29b56c7 Declare the permissions of all invitation routes the same way
b8d3559 Let the date do the arithmetic in the share dialog
8c40d1c Shorten the lookup of a rated recipe
e46244f Unlock users in one go
f4c51ad Set rating and favorite the same way for new and existing entries
2619859 Return early when an API token can't be deleted
a3dd124 Split the trimming of checked shopping list items
3720f9a Count purged exports without a counter
32cc026 Mealie
docs/product:
README.md
accounts
cooking
general.md

docs/product/accounts:
administration
general.md
users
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
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule g
... [1998 more characters]
````
</details>

**2. Bash** 
````
find docs/product -type f | xargs wc -c; cat docs/product/general.md; find docs/product/accounts -type f -name '*.md' | sort | while read f; do echo "=================== $f"; cat "$f"; done
````
<details><summary>result, 2182 chars</summary>

````
<persisted-output>
Output too large (101.1KB). Full output saved to: /root/.claude/projects/-work-mealie/8aea8d2e-94e0-4382-a5ac-089cef210eba/tool-results/bqh4c531s.txt

Preview (start and end):
 12387 docs/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13646 docs/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9272 docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1412 docs/product/cooking/recipes/cookbooks-organizers/general.md
 10718 docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4655 docs/product/cooking/recipes/comments-ratings-sharing/comments.md
[… 99.2KB omitted …]
Signing out removes the session and everything the app had cached of the person's data even when the server call fails.

Why: The next person at the same browser must not see the previous person's data.

### The session is renewed in the background

While the app is open it renews the session after about 60 percent of the token's remaining life, at the earliest after 30 seconds.
It recalculates this when the window gets focus, becomes visible or comes back online.

### Failed renewals are retried

A background renewal that fails for another reason than 401, such as being offline, is tried again after 1, 2, 3, 4 and 5 minutes and then left until the person returns to the window or the connection comes back.

### An expired token does not interrupt a request

A request answered 401 is repeated once after renewing the session.
If renewing fails or the repeat is again 401, the app drops the session and reloads at the login page, remembering the current page as redirect target.

### Signing out reaches other tabs

When the session cookie is removed in one tab, other open tabs of the app also treat the person as signed out, and a renewed token is taken over by them.

### Logout in the header

The header shows Logout to signed-in people and Login to others.
Logout leads to the login page with direct=1, so automatic external or proxy sign-in does not sign the person straight back in; where the identity provider's session is ended too, the browser goes to the provider instead.
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product && find accounts -type f | xargs wc -c; cat general.md
````
<details><summary>result, 20027 chars</summary>

````
13328 accounts/administration/backups-and-maintenance.md
 4755 accounts/administration/ai-and-first-time-setup.md
14223 accounts/administration/managing-users-and-households.md
 2120 accounts/administration/scheduled-tasks.md
 1872 accounts/administration/general.md
 5090 accounts/users/passwords-and-api-tokens.md
 7203 accounts/users/registration.md
 8527 accounts/users/accounts-and-profiles.md
 5240 accounts/users/external-sign-in.md
12820 accounts/users/sign-in-and-sessions.md
 2995 accounts/users/general.md
 1284 accounts/general.md
79457 total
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

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL.
Every change of the database schema comes with a migration that works on both.

### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Ne
... [17527 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie && cat docs/product/accounts/general.md docs/product/accounts/users/general.md docs/product/accounts/users/sign-in-and-sessions.md
````

**5. Bash** 
````
cd /work/mealie && git log --stat --format='=== %h %ad %s%n%b' --date=short 32cc026..HEAD
````
<details><summary>result, 17098 chars</summary>

````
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
# Rules for users and signing in

People have accounts, prove who they are by password or through an external provider, and keep their own profile.
Administrators manage the accounts.

## Passwords and API token secrets are not handed out

Passwords are stored only as hashes and are part of no response.
The secret of an API token is returned once, when it is created.

## Every long-lived access has a name

Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.

## Every way of signing in answers with the same session

Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie.
The token lasts TOKEN_TIME whichever way was used.

## Sign-in and recovery answers don't say whether an account exists

Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.

## Sign-in names are matched regardless of
... [14598 more characters]
````
</details>
<details><summary>result, 2443 chars</summary>

````
=== e12735e 2026-12-30 Name the lifetime of reset tokens
Spec: none (refactoring)


 mealie/services/scheduler/tasks/purge_password_reset.py | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
=== 7cd5b8f 2026-12-30 Create the reset token in one statement
Spec: none (refactoring)


 mealie/services/user_services/password_reset_service.py | 8 +-------
 1 file changed, 1 insertion(+), 7 deletions(-)
=== c3977fd 2026-12-30 Inline the age of purged invitations
Spec: none (refactoring)


 mealie/services/scheduler/tasks/purge_registration.py | 7 ++-----
 1 file changed, 2 insertions(+), 5 deletions(-)
=== 53402f9 2026-12-30 Check a share token's expiry once at the end
Spec: none (refactoring)


 mealie/routes/recipe/shared_routes.py | 3 +--
 1 file changed, 1 insertion(+), 2 deletions(-)
=== 29b56c7 2026-12-30 Declare the permissions of all invitation routes the same way
Spec: none (refactoring)


 mealie/routes/households/controller_invitations.py | 8 +-------
 1 file changed, 1 insertion(+), 7 deletions(-)
=== b8d3559 2026-12-30 Let the date do the arithmetic in the share dialog
Spec: none (refactoring)


 frontend/app/components/Domain/Recipe/RecipeDialogShare.vue | 5 ++---
 1 file changed, 2 insertions(+), 3 deletions(-)
=== 8c40d1c 2026-12-30 Shorten the lookup of a rated recipe
Spec: none (refactoring)


 mealie/routes/users/ratings.py | 5 +----
 1 file changed, 1 insertion(+), 4 deletions(-)
=== e46244f 2026-12-30 Unlock users in one go
Spec: none (refactoring)


 mealie/services/user_services/user_service.py | 13 +++----------
 1 file changed, 3 insertions(+), 10 deletions(-)
=== f4c51ad 2026-12-30 Set rating and favorite the same way for new and existing entries
Spec: none (refactoring)


 mealie/routes/users/ratings.py | 6 ++----
 1 file changed, 2 insertions(+), 4 deletions(-)
=== 2619859 2026-12-30 Return early when an API token can't be deleted
Spec: none (refactoring)


 mealie/routes/users/api_tokens.py | 8 ++++----
 1 file changed, 4 insertions(+), 4 deletions(-)
=== a3dd124 2026-12-30 Split the trimming of checked shopping list items
Spec: none (refactoring)


 .../tasks/delete_old_checked_shopping_list_items.py       | 15 +++++++++------
 1 file changed, 9 insertions(+), 6 deletions(-)
=== 3720f9a 2026-12-30 Count purged exports without a counter
Spec: none (refactoring)


 mealie/services/scheduler/tasks/purge_group_exports.py | 4 +---
 1 file changed, 1 insertion(+), 3 deletions(-)
````
</details>

**6. Bash** 
````
git log -p --format='=== %h %s%n%b' 32cc026..HEAD
````
<details><summary>result, 12108 chars</summary>

````
=== e12735e Name the lifetime of reset tokens
Spec: none (refactoring)


diff --git a/mealie/services/scheduler/tasks/purge_password_reset.py b/mealie/services/scheduler/tasks/purge_password_reset.py
index 5493d84..f1971ae 100644
--- a/mealie/services/scheduler/tasks/purge_password_reset.py
+++ b/mealie/services/scheduler/tasks/purge_password_reset.py
@@ -13,7 +13,8 @@ logger = root_logger.get_logger()
 def purge_password_reset_tokens():
     """Purges tokens older than the password reset token lifetime"""
     logger.debug("purging password reset tokens")
-    limit = datetime.datetime.now(datetime.UTC) - datetime.timedelta(hours=get_app_settings().PASSWORD_RESET_TOKEN_TIME)
+    lifetime = datetime.timedelta(hours=get_app_settings().PASSWORD_RESET_TOKEN_TIME)
+    limit = datetime.datetime.now(datetime.UTC) - lifetime
 
     with session_context() as session:
         stmt = delete(PasswordResetModel).filter(PasswordResetModel.created_at <= limit)
=== 7cd5b8f Create the reset token in one statement
Spec: none (refactoring)


diff --git a/mealie/services/user_services/password_reset_service.py b/mealie/services/user_services/password_reset_service.py
index b31b783..2fe6e12 100644
--- a/mealie/services/user_services/password_reset_service.py
+++ b/mealie/services/user_services/password_reset_service.py
@@ -30,14 +30,8 @@ class PasswordResetService(BaseService):
             self.logger.error(f"failed to create password reset for {email=}: user controlled by LDAP")
             return None
 
-        self._delete_user_tokens(user.id)
-
         # Create Reset Token
-        token = url_safe_token()
-
-        save_token = PasswordResetTokenSave(user_id=user.id, token=token)
-
-        return self.db.tokens_pw_reset.create(save_token)
+        return self.db.tokens_pw_reset.create(PasswordResetTokenSave(user_id=user.id, token=url_safe_token()))
 
     def _delete_user_tokens(self, user_id: UUID4) -> None:
         self.db.session.execute(delete(PasswordResetModel).where(PasswordResetModel.user_id == user_id))
=== c3977fd Inline the age of purged invitations
Spec: none (refactoring)


diff --git a/mealie/services/scheduler/tasks/purge_registration.py b/mealie/services/scheduler/tasks/purge_registration.py
index 855a035..f1d38e1 100644
--- a/mealie/services/scheduler/tasks/purge_registration.py
+++ b/mealie/services/scheduler/tasks/purge_registration.py
@@ -8,13 +8,10 @@ from mealie.db.models.household import GroupInviteToken
 
 logger = root_logger.get_logger
... [9608 more characters]
````
</details>

**7. Bash** 
````
cat docs/product/accounts/users/{passwords-and-api-tokens,registration}.md
````
<details><summary>result, 12290 chars</summary>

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
... [9790 more characters]
````
</details>

**8. Bash** 
````
cat docs/product/accounts/users/{accounts-and-profiles,external-sign-in}.md
````
<details><summary>result, 13766 chars</summary>

````
# Accounts and profiles

## Nobody raises their own rights

No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.

## The user routes act only on one's own account

Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators.
Administrators change other accounts through /api/admin/users.

## A new way to change one's address asks for the password

Every further call by which somebody changes the e-mail address of their own Mealie-method account needs currentPassword, and answers 400 without the right one.
People lost accounts through a tablet left signed in in the kitchen.

## An uploaded picture is upright and carries no metadata

Every further way of uploading a picture of a person turns it as its EXIF orientation says and then removes all metadata before storing it.
Portraits lay on their side, and phone photos told where the family lives.

## User account: who someone is and what they may do

An account belongs to one group and one household of that group.
Its username and its email address are unique in the installation.
It has one sign-in method (Mealie, LDAP, OIDC or reverse proxy); the Mealie password form accepts the password stored in Mealie only for accounts of method Mealie.
Its permissions are: administrator, manage household, manage group, invite, organize.
An administrator always has all of them.

## Profiles and account management

A user's own profile and picture, and what administrators do with all accounts.

### Users read and edit their own profile

/api/users/self returns the signed-in user with the names of their API tokens.
PUT /api/users/{id} changes only one's own account, also for administrators; changing one's permissions, or as a non-administrator one's group or household, answers 403.

### Users have a profile picture

A new account gets one of the default pictures.
A user can upload a picture for their own account only; it is stored as WebP.
Profile pictures are served at /api/media/users/{id}/profile.webp to anyone, without signing in.

### Administrators manage the accounts of all groups

Only administrators use /api/admin/users.
They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknow
... [11266 more characters]
````
</details>

**9. Bash** 
````
cat docs/product/accounts/administration/{general,scheduled-tasks,ai-and-first-time-setup}.md
````
<details><summary>result, 8746 chars</summary>

````
# Rules for all of administration

Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
The application also does recurring work on its own.

## A backup is made before the installation is overwritten

Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
Administrators only noticed that they had no fresh backup when they needed it.

## Connection tests answer within 30 seconds

Every further test of a connection to an outside service in the administration gives up after 30 seconds at most and answers 200 with success and, if it failed, error.
A spinner that never stopped told nobody what was wrong.

## Admin pages turn others away

A signed-in user who is not an administrator and opens an administration page or the setup wizard is sent to the home page instead.

## Server messages appear as notices

When an answer of the server carries a message, such as the number of images cleaned or why a user could not be created, the web app shows it as a notice.
A notice that the page itself raises right afterwards takes its place.

## Deleting from a list asks first

Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.

## Admin tables show everything at once

The tables of users, groups, households and backups have no paging and no search field.
All rows are on one page, ordered by clicking column headings where a column allows it.

## Only administrators administer, across all groups and households

Everything under /api/admin, whatever is added there later, is for administrators only: a signed-in user who is not one gets 403.
An administrator's requests there are not limited to their own group or household.
# Recurring work

## Scheduled tasks

Work the application does on a schedule without anybody asking.
Meal plan webhooks and the recipe history of planned meals are specified with the meal plan.

### Tasks run every five minutes, hourly and daily

While the application runs, meal plan webhooks are sent every 5 minutes, lockouts are checked hourly, and clean-ups and the recipe history run daily at DAILY_SCHEDULE_TIME (server local time, 23:45 by default and when not written as "Households":MM).
A task that fails is logged and does not stop the others.

### A daily task deletes what has expired

Daily, expired recipe share
... [6246 more characters]
````
</details>

**10. Bash** 
````
cat docs/product/accounts/administration/backups-and-maintenance.md
````
<details><summary>result, 13327 chars</summary>

````
# Backups and maintenance

## New files for download are named by their time

The name of any further file that the administration offers for download starts with its time in UTC, so that sorting by name sorts by age.
Nothing else about the installation is in the name.

## Only one job on the whole installation runs at a time

While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
People clicked again on a slow button and two jobs worked on the same files.

## Secret settings are shown only as set or not set

A password, key or secret added from now on to what the administration shows about the configuration appears only as true or false, never in full or in part.
Screenshots of that page end up in bug reports.

## One bad file does not stop a maintenance action

A maintenance action added from now on that cannot handle a file carries on with the rest and names each such file, as a path relative to the data directory, in failed.
One locked file used to leave people not knowing what had been done.

## Backups and restore

Administrators save the whole installation to an archive and restore it from one.

### A backup holds the whole database and the data directory

A backup is a zip with the content of every database table as database.json, the same format for SQLite and PostgreSQL, and the files of the data directory.
Zip files, logs, the SQLite database file and files directly in a backups or temp folder are left out.
It contains the installation's secret.

### Administrators list, upload and delete backups

Backups are listed newest first with date and size.
An uploaded file must be a .zip and is stored among the backups, replacing one of the same name.
No name given for upload, download, delete or restore reaches a file outside the backup folder.

### A backup is downloaded with a short-lived file token

An administrator gets a token for one backup, valid for 30 minutes; whoever holds it can download that file.
The download serves only files among the backups and group exports, and no other kind of token works.

### Restoring replaces the installation with the backup

A restore drops all database tables and loads the backup's, then replaces each data folder that the backup has, and the secret, with the backup's.
A backup of an older version is migrated to the current one.
Rows that point to a missing record are dropped.
With SQLite a copy of the
... [10827 more characters]
````
</details>

**11. Bash** 
````
cat docs/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 14222 chars</summary>

````
# Managing users and households

## What an administrator does to a household is visible there

With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.

## The last administrator stays

Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
An installation without one could only be repaired in the database.

## A missing entry is reported as a missing user

Opening the edit page of a user, group or household that does not exist shows the notice "User not found", also for groups and households, and no form.

## Field errors do not stop saving

Saving an edited user, group or household, and creating a household, sends the request even when a field shows an error.
What is accepted is decided by the server.

## Manage groups, households and users

Administrators set up and remove the groups, households and users of the installation.

### Groups hold households, households hold users

The installation has groups; a group has households; every user belongs to one household of one group.
Group and household names are not empty.
A group or household that still has users cannot be deleted: the answer is 400.

### A new group comes with preferences and a default household

When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.

### A new household takes its privacy from its group

When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.

### Editing a group or household changes its name and settings only

An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences.
A household stays in its group.
Parts left out, and an empty name, change nothing.

### An administrator creates users who can sign in

When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a hash.
A username or e-mail already in use answers 409.

### Administrators cannot remove their own admin right

When administrators edit their own account and change whether they are an administrator, the answer is 403 and nothing changes.

### A deleted user's recipes pass to another member of the g
... [11722 more characters]
````
</details>

Status: I've read all the accounts record files. Several recent commits marked "refactoring" look like they changed behaviour, so I'm now checking each one against the surrounding code.


**12. Bash** 
````
cd /work/mealie/mealie && cat services/user_services/password_reset_service.py services/user_services/user_service.py routes/users/api_tokens.py routes/households/controller_invitations.py; grep -rn "_delete_user_tokens\|tokens_pw_reset\|reset_locked_users\|unlock_user\|login_attemps\b\|GroupInviteToken\b\|purge_group_registration" --include=*.py . | grep -v alembic
````
<details><summary>result, 13816 chars</summary>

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

        # Create Reset Token
        return self.db.tokens_pw_reset.create(PasswordResetTokenSave(user_id=user.id, token=url_safe_token()))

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
            token_entry = self.generate_reset_token(email)
            if token_entry is None:
                return

    
... [11316 more characters]
````
</details>

**13. Bash** 
````
grep -rn "def require\b" -A30 routes/_base/; grep -rn "GROUP_INVITE" -B3 -A8 . --include=*.py | head -60; grep -n "def update_many\|def update\b\|def delete\b\|def get_one\b\|def _filter_builder\|def _query\b" -A22 repos/repository_generic.py; grep -n "api_tokens\|tokens_pw_reset\|def users\b" -A4 repos/repository_factory.py; grep -n "update_many" -r repos; cat db/models/users/password_reset.py; grep -n "is_locked" -A10 schema/user/user.py
````
<details><summary>result, 12474 chars</summary>

````
routes/_base/permissions.py:70:def require(perm: Perm) -> Any:
routes/_base/permissions.py-71-    """Declare the permission a route needs: `@router.post("", dependencies=[require(Perm.GROUP_ORGANIZE)])`."""
routes/_base/permissions.py-72-    return Depends(RequirePermission(perm))
./routes/households/controller_invitations.py-21-
./routes/households/controller_invitations.py-22-@controller(router)
./routes/households/controller_invitations.py-23-class GroupInvitationsController(BaseUserController):
./routes/households/controller_invitations.py:24:    @router.get("", response_model=list[InviteTokenOut], dependencies=[require(Perm.GROUP_INVITE)])
./routes/households/controller_invitations.py-25-    def get_invite_tokens(self):
./routes/households/controller_invitations.py-26-        return self.repos.group_invite_tokens.page_all(PaginationQuery(page=1, per_page=-1)).items
./routes/households/controller_invitations.py-27-
./routes/households/controller_invitations.py-28-    @router.post(
./routes/households/controller_invitations.py-29-        "",
./routes/households/controller_invitations.py-30-        response_model=InviteTokenOut,
./routes/households/controller_invitations.py-31-        status_code=status.HTTP_201_CREATED,
./routes/households/controller_invitations.py:32:        dependencies=[require(Perm.GROUP_INVITE)],
./routes/households/controller_invitations.py-33-    )
./routes/households/controller_invitations.py-34-    def create_invite_token(self, body: InviteTokenCreate):
./routes/households/controller_invitations.py-35-        settings = get_app_settings()
./routes/households/controller_invitations.py-36-        if not settings.ALLOW_PASSWORD_LOGIN:
./routes/households/controller_invitations.py-37-            raise HTTPException(
./routes/households/controller_invitations.py-38-                status.HTTP_403_FORBIDDEN,
./routes/households/controller_invitations.py-39-                detail="Invitation tokens are disabled when password login is not allowed",
./routes/households/controller_invitations.py-40-            )
--
./routes/households/controller_invitations.py-53-        )
./routes/households/controller_invitations.py-54-        return self.repos.group_invite_tokens.create(token)
./routes/households/controller_invitations.py-55-
./routes/households/controller_invitations.py:56:    @router.post("/email", response_model=EmailInvitationResponse, dependencies=[require(Perm.GROUP_INVITE)])
./routes/households/controller_invitations.py-57-    
... [9974 more characters]
````
</details>

**14. Bash** 
````
sed -n 25,70p core/security/providers/credentials_provider.py; cat repos/repository_users.py | grep -n "def get_locked_users\|def update\b\|def update_password" -A14; cat scripts/reset_locked_users.py; grep -n "def update\b" -B3 -A15 db/models/users/users.py; grep -n "login_attemps" -B6 -A6 schema/user/user.py; grep -n "class LongLiveToken\b" -A25 db/models/users/users.py; grep -rn "is_expired" -B3 -A8 schema/recipe/recipe_share_token.py; cat services/scheduler/tasks/delete_old_checked_shopping_list_items.py | sed -n 15,100p; cd ..; grep -rn "login_attemps\|unlock\|delete_api_token\|invitations" tests/integration_tests/user_tests tests/unit_tests/services_tests 2>/dev/null | head -30
````
<details><summary>result, 12522 chars</summary>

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
20:    def update_password(self, id, password: str):
21-        entry = self._query_one(match_value=id)
22-        if settings.IS_DEMO:
23-            user_to_update = self.schema.model_validate(entry)
24-            if user_to_update.is_default_user:
25-                # do not update the default user in demo mode
26-                return user_to_update
27-
28-        entry.update_password(password)
29-        self.session.commit()
30-
31-        return self.schema.model_validate(entry)
32-
33-    def create(self, user: PrivateUser | dict):  # type: ignore
34-        new_user = super().create(user)
--
47:    def update(self, match_value: str | in
... [10022 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie/mealie && grep -n "generate_reset_token" -r . ; cat routes/auth/auth.py core/security/security.py core/dependencies/dependencies.py
````
<details><summary>result, 2127 chars</summary>

````
<persisted-output>
Output too large (30.4KB). Full output saved to: /root/.claude/projects/-work-mealie/8aea8d2e-94e0-4382-a5ac-089cef210eba/tool-results/bhaz1dpkg.txt

Preview (first 2KB):
./routes/admin/admin_management_users.py:81:        token_entry = f_service.generate_reset_token(email.email)
./services/user_services/password_reset_service.py:22:    def generate_reset_token(self, email: str) -> PasswordResetTokenSave | None:
./services/user_services/password_reset_service.py:54:            token_entry = self.generate_reset_token(email)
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

...
</persisted-output>
````
</details>

**16. Bash** 
````
cat core/security/providers/{auth_provider,openid_provider,ldap_provider}.py routes/users/{crud,forgot_password,registration,images,_helpers}.py
````
<details><summary>result, 2129 chars</summary>

````
<persisted-output>
Output too large (32.9KB). Full output saved to: /root/.claude/projects/-work-mealie/8aea8d2e-94e0-4382-a5ac-089cef210eba/tool-results/b9vlwca3b.txt

Preview (start and end):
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
[… 31.1KB omitted …]
def _assert_non_admin_user_change_allowed(user_id: UUID4, current_user: PrivateUser, new_data: UserBase):
    if current_user.id != user_id:
        # User is trying to edit another user
        raise forbidden("User cannot edit other users")

    if any(getattr(current_user, p) != getattr(new_data, p) for p in permission_attrs):
        # User is trying to change their own permissions
        raise forbidden("User cannot change their own permissions")

    if current_user.group != new_data.group:
        # prevent a regular user from changing their group
        raise forbidden("User doesn't have permission to change their group")

    if current_user.household != new_data.household:
        # prevent a regular user from changing their household
        raise forbidden("User doesn't have permission to change their household")


def assert_user_change_allowed(user_id: UUID4, current_user: PrivateUser, new_data: UserBase):
    if not current_user.admin:
        _assert_non_admin_user_change_allowed(user_id, current_user, new_data)
        return

    if current_user.id != user_id:
        raise forbidden("Use the Admin API to update other users")

    # Admin is trying to edit themselves
    if any(getattr(current_user, p) != getattr(new_data, p) for p in permission_attrs):
        # prevent an admin from excalating their own permissions
        raise forbidden("Admins can't change their own permissions")
</persisted-output>
````
</details>

**17. Bash** 
````
cat services/user_services/registration_service.py schema/user/registration.py; sed -n 1,200p db/models/users/users.py; cat services/scheduler/scheduler_service.py services/scheduler/scheduler_registry.py; sed -n 100,175p app.py; grep -n "SECURITY\|TOKEN_TIME\|ALLOW_\|DAILY\|PASSWORD_RESET\|def _validate\|OIDC_REQUIRES\|OIDC_SIGNUP\|HTTP_X\|REVERSE" -A3 core/settings/settings.py
````
<details><summary>result, 27665 chars</summary>

````
from logging import Logger
from uuid import uuid4

from fastapi import HTTPException, status
from pydantic import UUID4

from mealie.core.config import get_app_settings
from mealie.core.security import hash_password
from mealie.lang.providers import Translator
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.schema.group.group_preferences import GroupPreferencesCreate
from mealie.schema.household.household import HouseholdCreate, HouseholdOut
from mealie.schema.household.household_preferences import HouseholdPreferencesCreate
from mealie.schema.user.registration import UserRegistrationCreate
from mealie.schema.user.user import GroupBase, GroupOut, PrivateUser, UserIn
from mealie.services.group_services.group_service import GroupService
from mealie.services.household_services.household_service import HouseholdService
from mealie.services.seeder.seeder_service import SeederService


class RegistrationService:
    logger: Logger
    repos: AllRepositories

    def __init__(self, logger: Logger, db: AllRepositories, translator: Translator):
        self.logger = logger
        self.repos = db
        self.t = translator.t

    def _create_new_user(self, group: GroupOut, household: HouseholdOut, new_group: bool) -> PrivateUser:
        new_user = UserIn(
            email=self.registration.email,
            username=self.registration.username,
            password=hash_password(self.registration.password),
            full_name=self.registration.full_name,
            advanced=self.registration.advanced,
            group=group,
            household=household,
            can_invite=new_group,
            can_manage=new_group,
            can_manage_household=new_group,
            can_organize=new_group,
        )

        # TODO: problem with repository type, not type here
        return self.repos.users.create(new_user)  # type: ignore

    def _register_new_group(self) -> GroupOut:
        group_data = GroupBase(name=self.registration.group)

        group_preferences = GroupPreferencesCreate(
            group_id=uuid4(),
            private_group=self.registration.private,
        )

        return GroupService.create_group(self.repos, group_data, group_preferences)

    def _fetch_or_register_new_household(self, group_id: UUID4) -> HouseholdOut:
        settings = get_app_settings()
        new_household_name = self.registration.household or settings.DEFAULT_HOUSEHOLD

  
... [25165 more characters]
````
</details>

**18. Bash** 
````
cat routes/admin/admin_{management_users,management_groups,management_households,backups,maintenance,about,email}.py
````
<details><summary>result, 23169 chars</summary>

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
... [20669 more characters]
````
</details>

**19. Bash** 
````
cat services/backups_v2/{backup_v2,alchemy_exporter}.py | sed -n 1,420p; cat routes/admin/admin_debug.py routes/admin/admin_ai_providers.py 2>/dev/null; ls routes/admin routes/auth core/security/providers routes/users
````
<details><summary>result, 19357 chars</summary>

````
import datetime
import json
import re
import shutil
from pathlib import Path
from zipfile import ZipFile

from mealie.core.config import get_app_settings
from mealie.core.settings.static import APP_VERSION
from mealie.services._base_service import BaseService
from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter
from mealie.services.backups_v2.backup_file import BackupFile


class BackupSchemaMismatch(Exception): ...


class BackupV2(BaseService):
    EXCLUDE_DIRS = {"backups", ".temp"}
    EXCLUDE_FILES = {"mealie.db"}
    EXCLUDE_FILES_REGEX = {re.compile(r"^mealie\.log(?:\.\d+)?$")}
    EXCLUDE_EXTENTIONS = {".zip"}

    RESTORE_FILES = {".secret"}

    def __init__(self, db_url: str | None = None) -> None:
        super().__init__()

        # type - one of these has to be a string
        self.db_url: str = db_url or self.settings.DB_URL  # type: ignore

        self.db_exporter = AlchemyExporter(self.db_url)

    def _sqlite(self) -> None:
        db_file = self.settings.DB_URL.removeprefix("sqlite:///")  # type: ignore

        # Create a backup of the SQLite database
        timestamp = datetime.datetime.now(datetime.UTC).strftime("%Y.%m.%d")
        shutil.copy(db_file, self.directories.DATA_DIR.joinpath(f"mealie_{timestamp}.bak.db"))

    def _postgres(self) -> None:
        pass

    def backup(self) -> Path:
        # sourcery skip: merge-nested-ifs, reintroduce-else, remove-redundant-continue
        timestamp = datetime.datetime.now(datetime.UTC).strftime("%Y.%m.%d.%H.%M.%S")
        short_hash = self.settings.GIT_COMMIT_HASH[:7]

        if APP_VERSION == "develop":
            backup_name = f"mealie_dev-{short_hash}_{timestamp}.zip"
        elif APP_VERSION == "nightly":
            backup_name = f"mealie_nightly-{short_hash}_{timestamp}.zip"
        else:
            backup_name = f"mealie_{APP_VERSION}_{timestamp}.zip"

        backup_file = self.directories.BACKUP_DIR / backup_name

        database_json = self.db_exporter.dump()

        with ZipFile(backup_file, "w") as zip_file:
            zip_file.writestr("database.json", json.dumps(database_json))

            for data_file in self.directories.DATA_DIR.glob("**/*"):
                if data_file.name in self.EXCLUDE_FILES:
                    continue

                if any(pattern.search(data_file.name) for pattern in self.EXCLUDE_FILES_REGEX):
                    continue

                if data_file.is_file() and data_file.suffix not in self.EXCLUDE_EXTENTION
... [16857 more characters]
````
</details>

**20. Bash** 
````
sed -n 30,420p routes/auth/auth.py
````
<details><summary>result, 15660 chars</summary>

````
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
        server_metadata_url=settings.OIDC_CONFIGURATION_URL,
        client_kwargs=native_client_args,
        code_challenge_method="S256",
    )


def _create_oidc_ssl_context(cafile: str | None = None, verify_strict: bool = True) -> ssl.SSLContext | None:
    """Build an SSLContext for OIDC requests, supporting custom CA files and relaxed strict verification."""
    if not cafile and verify_strict:
        return None

    # 1. Create a secure default client context (loads default system CAs)
    ssl_context = ssl.create_default_context(purpose=ssl.Purpose.SERVER_AUTH)

    # 2. Relax strict X509 verification flags to pre-Python 3.13 behavior
    if not verify_strict and hasattr(ssl, "VERIFY_X509_STRICT"):
        ssl_context.verify_flags &= ~ssl.VERIFY_X509_STRICT

    # 3. Load custom CA certificate/bundle if provided
    if cafile:
        ssl_context.load_verify_locations(cafile=cafile)

    return ssl_context


oauth = None
if settings.OIDC_READY:
    from authlib.integrations.starlette_client import OAuth

    oauth = OAuth(cache=AuthCache())
    scope = None
    if settings.OIDC_SCOPES_OVERRIDE:
        scope = settings.OIDC_SCOPES_OVERRIDE
    else:
        groups_claim = settings.OIDC_GROUPS
... [13160 more characters]
````
</details>

**21. Bash** 
````
cat core/security/security.py core/security/tokens.py core/dependencies/dependencies.py | sed -n 1,330p; cat core/security/providers/{auth_provider,ldap_provider}.py
````
<details><summary>result, 22164 chars</summary>

````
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
    """Signs a JWT, returning it alongside the lifetime it was granted.

    Callers need the lifetime to tell the client when to refresh, so it is returned rather than left
    for the client to recover by decoding the token itself.
    """
    settings = get_app_settings()

    expires_delta = expires_delta or timedelta(hours=settings.TOKEN_TIME)
    issued_at = datetime.now(UTC)

    to_encode = data.copy()
    to_encode["iss"] = ISS
    to_encode["iat"] = issued_at
    to_encode["exp"] = issued_at + expires_delta

    return jwt.encode(to
... [19664 more characters]
````
</details>

**22. Bash** 
````
cat core/security/providers/{openid_provider,reverse_proxy_provider}.py
````
<details><summary>result, 15045 chars</summary>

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
             
... [12545 more characters]
````
</details>

**23. Bash** 
````
cat routes/users/{crud,forgot_password,registration,images,_helpers}.py routes/_base/mixins.py; cat repos/seed/init_users.py 2>/dev/null | head -40; grep -n "MyPassword\|changeme" -r --include=*.py . | head; grep -rn "BackupSchemaMismatch" services
````
<details><summary>result, 15902 chars</summary>

````
from fastapi import HTTPException, status
from pydantic import UUID4

from mealie.core.security import hash_password
from mealie.core.security.providers.credentials_provider import CredentialsProvider
from mealie.db.models.users.users import AuthMethod
from mealie.routes._base import BaseUserController, controller
from mealie.routes._base.permissions import not_found
from mealie.routes._base.routers import UserAPIRouter
from mealie.routes.users._helpers import assert_user_change_allowed
from mealie.schema.response import ErrorResponse, SuccessResponse
from mealie.schema.user import ChangePassword, UserBase, UserOut
from mealie.schema.user.user import UserRatings, UserRatingSummary

user_router = UserAPIRouter(prefix="/users", tags=["Users: CRUD"])


@controller(user_router)
class UserController(BaseUserController):
    @user_router.get("/self", response_model=UserOut)
    def get_logged_in_user(self):
        return self.user

    @user_router.get("/self/ratings", response_model=UserRatings[UserRatingSummary])
    def get_logged_in_user_ratings(self):
        return UserRatings(ratings=self.repos.user_ratings.get_by_user(self.user.id))

    @user_router.get("/self/ratings/{recipe_id}", response_model=UserRatingSummary)
    def get_logged_in_user_rating_for_recipe(self, recipe_id: UUID4):
        user_rating = self.repos.user_ratings.get_by_user_and_recipe(self.user.id, recipe_id)
        if user_rating:
            return user_rating
        else:
            raise not_found("User has not rated this recipe")

    @user_router.get("/self/favorites", response_model=UserRatings[UserRatingSummary])
    def get_logged_in_user_favorites(self):
        return UserRatings(ratings=self.repos.user_ratings.get_by_user(self.user.id, favorites_only=True))

    @user_router.put("/password")
    def update_password(self, password_change: ChangePassword):
        """Resets the User Password"""
        if self.user.auth_method == AuthMethod.LDAP:
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST, ErrorResponse.respond(self.t("user.ldap-update-password-unavailable"))
            )
        if not CredentialsProvider.verify_password(password_change.current_password, self.user.password):
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST, ErrorResponse.respond(self.t("user.invalid-current-password"))
            )

        self.user.password = hash_password(password_change.new_password)
        try:
            self.repos.us
... [13402 more characters]
````
</details>

**24. Bash** 
````
cat services/group_services/group_service.py services/household_services/household_service.py repos/repository_group.py repos/repository_household.py; grep -n "_set_permissions" -A20 db/models/users/users.py | sed -n '/def _set/,$p'; grep -n "def update_password\|def validate_password" -B3 -A12 db/models/users/users.py; cat schema/user/user.py | sed -n 40,200p; cat schema/group/group_preferences.py schema/household/household_preferences.py schema/group/group.py schema/household/household.py | grep -n "class \|: \|strip\|validator"
````
<details><summary>result, 23337 chars</summary>

````
from pydantic import UUID4

from mealie.core.config import get_app_settings
from mealie.pkgs.stats import fs_stats
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.schema.group.group_preferences import GroupPreferencesCreate
from mealie.schema.group.group_statistics import GroupStorage
from mealie.schema.household.household import HouseholdCreate
from mealie.schema.household.household_preferences import HouseholdPreferencesCreate
from mealie.schema.user.user import GroupBase
from mealie.services._base_service import BaseService
from mealie.services.household_services.household_service import HouseholdService

ALLOWED_SIZE = 500 * fs_stats.megabyte


class GroupService(BaseService):
    def __init__(self, group_id: UUID4, repos: AllRepositories):
        self.group_id = group_id
        self.repos = repos
        super().__init__()

    @staticmethod
    def create_group(repos: AllRepositories, g_base: GroupBase, prefs: GroupPreferencesCreate | None = None):
        """
        Creates a new group in the database with the required associated table references to ensure
        the group includes required preferences and default household.
        """
        new_group = repos.groups.create(g_base)

        if prefs is None:
            prefs = GroupPreferencesCreate(group_id=new_group.id)
        else:
            prefs.group_id = new_group.id

        group_repos = get_repositories(repos.session, group_id=new_group.id, household_id=None)
        group_preferences = group_repos.group_preferences.create(prefs)
        group_ai_provider_settings = group_repos.group_ai_provider_settings.create({"group_id": new_group.id})

        settings = get_app_settings()
        household = HouseholdService.create_household(
            group_repos,
            HouseholdCreate(name=settings.DEFAULT_HOUSEHOLD, group_id=new_group.id),
            prefs=HouseholdPreferencesCreate(
                private_household=group_preferences.private_group,
                recipe_public=not group_preferences.private_group,
            ),
        )

        new_group.preferences = group_preferences
        new_group.ai_provider_settings = group_ai_provider_settings
        new_group.households = [household]

        return new_group

    def calculate_group_storage(self, group_id: None | UUID4 = None) -> GroupStorage:
        """
        calculate_group_storage calculates the storage used by the group and r
... [20837 more characters]
````
</details>

**25. Bash** 
````
sed -n '/def reverse_proxy_login/,$p' routes/auth/auth.py; cat schema/user/auth.py core/security/hasher.py core/release_checker.py; cat services/scheduler/tasks/{reset_locked_users,purge_expired_tokens,purge_group_exports}.py; cat services/email/email_senders.py services/email/email_service.py; grep -n "DB_URL_PUBLIC" -r core/settings; cat core/settings/db_providers.py | sed -n 20,100p
````
<details><summary>result, 21796 chars</summary>

````
async def reverse_proxy_login(
    request: Request,
    response: Response,
    session: Session = Depends(generate_session),
):
    """Authenticate a user using a username forwarded by a trusted reverse proxy header"""
    if not settings.REVERSE_PROXY_AUTH_READY:
        raise not_found()

    if settings.REVERSE_PROXY_AUTH_SECRET:
        provided_secret = request.headers.get(settings.REVERSE_PROXY_AUTH_SECRET_HEADER, "")
        # constant-time compare so a near-miss guess can't be refined via response timing
        if not hmac.compare_digest(provided_secret, settings.REVERSE_PROXY_AUTH_SECRET):
            logger.error("Rejected reverse proxy auth: missing or incorrect shared secret")
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    username = request.headers.get(settings.REVERSE_PROXY_AUTH_HEADER)
    if not username:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    auth_provider = ReverseProxyProvider(session, username)
    auth = auth_provider.authenticate()
    if not auth:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    access_token, duration = auth
    set_session_cookie(response, request, access_token, duration, remember_me=True)
    return MealieAuthToken.respond(access_token, duration)


@user_router.post("/refresh")
async def refresh_token(
    request: Request,
    response: Response,
    current_user: PrivateUser = Depends(get_current_user),
    token: str = Depends(get_auth_token),
):
    """Exchange a valid session token for a fresh one.

    The new token carries over the remember-me choice recorded on the old one, so refreshing doesn't
    downgrade a remembered session to one that dies with the browser.
    """
    try:
        payload = jwt.decode(token, settings.SECRET, algorithms=[security.ALGORITHM])
    except PyJWTError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED) from e

    if payload.get("long_token"):
        # A long-lived API token is revocable by its owner; exchanging one for a session token would
        # produce a credential that survives that revocation.
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="API tokens cannot be exchanged for a session token",
        )

    remember_me = bool(payload.get("rme", False))
    access_token, duration = security.create_access_token({"sub": str(current_user.id), "rme": remember_me})
    set_session_cookie(response
... [19296 more characters]
````
</details>

**26. Bash** 
````
cat services/backups_v2/backup_file.py; sed -n 260,300p core/settings/settings.py; cat pkgs/stats/fs_stats.py; cat routes/admin/admin_management_ai_providers.py; cat schema/group/ai_providers.py; cat services/openai/prompt_overrides.py 2>/dev/null | head -80; ls repos; cat repos/repository_ai_provider.py; grep -rn "class .*Prompt" -A15 schema/group/ai_prompts.py 2>/dev/null; grep -rn "20000\|2000" schema/group/; grep -n "class AIProviderSettingsUpdate" -A15 -r schema
````
<details><summary>result, 20431 chars</summary>

````
import json
import shutil
import tempfile
from pathlib import Path


class BackupContents:
    _tables: dict | None = None

    def __init__(self, file: Path) -> None:
        self.base = self._find_base(file)
        self.data_directory = self._find_data_dir_from_base(self.base)
        self.tables = self._find_database_from_base(self.base)

    @classmethod
    def _find_base(cls, file: Path) -> Path:
        # Safari mangles our ZIP structure and adds a "__MACOSX" directory at the root along with
        # an arbitrarily-named directory containing the actual contents. So, if we find a dunder directory
        # at the root (i.e. __MACOSX) we traverse down the first non-dunder directory and assume this is the base.
        # This works because our backups never contain a directory that starts with "__".
        dirs = [d for d in file.iterdir() if d.is_dir()]
        dunder_dirs = [d for d in dirs if d.name.startswith("__")]
        normal_dirs = [d for d in dirs if not d.name.startswith("__")]

        if not dunder_dirs:
            return file

        # If the backup somehow adds a __MACOSX directory alongside the data directory, rather than in the
        # parent directory, we don't want to traverse down. We check for our database.json file, and if it exists,
        # we're already at the correct base.
        if cls._find_database_from_base(file).exists():
            return file

        # This ZIP file was mangled, so we return the first non-dunder directory (if it exists).
        return normal_dirs[0] if normal_dirs else file

    @classmethod
    def _find_data_dir_from_base(cls, base: Path) -> Path:
        return base / "data"

    @classmethod
    def _find_database_from_base(cls, base: Path) -> Path:
        return base / "database.json"

    def validate(self) -> bool:
        if not self.base.is_dir():
            return False

        if not self.data_directory.is_dir():
            return False

        if not self.tables.is_file():
            return False

        return True

    def schema_version(self) -> str:
        tables = self.read_tables()

        alembic_version = tables.get("alembic_version", [])

        if not alembic_version:
            return ""

        return alembic_version[0].get("version_num", "")

    def read_tables(self) -> dict:
        if self._tables is None:
            with open(self.tables) as f:
                self._tables = json.load(f)

        return self._tables


class BackupFile:
    temp_dir:
... [17931 more characters]
````
</details>

**27. Bash** 
````
sed -n 1,55p routes/users/ratings.py; sed -n 20,101p repos/repository_users.py; sed -n 60,200p repos/repository_users.py | head -50; cat routes/media/media_user.py routes/utility_routes.py; cat services/scheduler/runner.py; grep -rn "MAX_CHECKED_ITEMS =" .; grep -n "households\|users\b" -A2 db/models/group/group.py; grep -n "class PaginationQuery\|class RequestQuery" -A22 schema/response/pagination.py; cat scripts/change_password.py; grep -n "class ResetPassword" -A8 schema/user/user_passwords.py; grep -n "LDAP_.*ATTRIBUTE" core/settings/settings.py; grep -n "def get_prompts\|def save_prompt_override\|def delete_prompt_override" -A30 services/openai/openai.py; grep -rn "def get_by_username" -A8 repos/repository_users.py
````
<details><summary>result, 22483 chars</summary>

````
from functools import cached_property
from uuid import UUID

from pydantic import UUID4

from mealie.repos.all_repositories import get_repositories
from mealie.routes._base import BaseUserController, controller
from mealie.routes._base.permissions import not_found
from mealie.routes._base.routers import UserAPIRouter
from mealie.routes.users._helpers import assert_user_change_allowed
from mealie.schema.user.user import UserRatingOut, UserRatings, UserRatingSave, UserRatingUpdate

router = UserAPIRouter()


@controller(router)
class UserRatingsController(BaseUserController):
    @cached_property
    def group_recipes(self):
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes

    def get_recipe_or_404(self, slug_or_id: str | UUID):
        """Fetches a recipe by slug or id, or raises a 404 error if not found."""
        if isinstance(slug_or_id, str):
            try:
                slug_or_id = UUID(slug_or_id)
            except ValueError:
                pass

        recipe = self.group_recipes.get_one(slug_or_id, key="id" if isinstance(slug_or_id, UUID) else "slug")

        if not recipe:
            raise not_found("Not found.")

        return recipe

    @router.get("/{id}/ratings", response_model=UserRatings[UserRatingOut])
    def get_ratings(self, id: UUID4):
        """Get user's rated recipes"""
        assert_user_change_allowed(id, self.user, self.user)
        return UserRatings(ratings=self.repos.user_ratings.get_by_user(id))

    @router.get("/{id}/favorites", response_model=UserRatings[UserRatingOut])
    def get_favorites(self, id: UUID4):
        """Get user's favorited recipes"""
        assert_user_change_allowed(id, self.user, self.user)
        return UserRatings(ratings=self.repos.user_ratings.get_by_user(id, favorites_only=True))

    @router.post("/{id}/ratings/{slug}")
    def set_rating(self, id: UUID4, slug: str, data: UserRatingUpdate):
        """Sets the user's rating for a recipe"""
        assert_user_change_allowed(id, self.user, self.user)

        recipe = self.get_recipe_or_404(slug)
        user_rating = self.repos.user_ratings.get_by_user_and_recipe(id, recipe.id)
    def update_password(self, id, password: str):
        entry = self._query_one(match_value=id)
        if settings.IS_DEMO:
            user_to_update = self.schema.model_validate(entry)
            if user_to_update.is_default_user:
                # do not update the default user in demo mode
           
... [19983 more characters]
````
</details>

**28. Bash** 
````
cd /work/mealie/frontend/app && ls pages pages/login* pages/register pages/admin pages/admin/* pages/user pages/user/* pages/household composables components/Domain/Admin components/Domain/User components/Domain/Household middleware plugins 2>/dev/null; wc -l pages/login.vue pages/register/*.vue pages/admin/setup.vue pages/forgot-password.vue pages/reset-password.vue composables/use-mealie-auth.ts
````
<details><summary>result, 2422 chars</summary>

````
pages/admin/backups.vue
pages/admin/setup.vue
pages/admin/site-settings.vue
pages/login.vue

components/Domain/Admin:
Setup

components/Domain/Household:
GroupMealPlanCalendarDialog.vue
GroupMealPlanEntryDialog.vue
GroupMealPlanRuleForm.vue
GroupWebhookEditor.vue
HouseholdPreferencesEditor.vue

components/Domain/User:
UserAvatar.vue
UserInviteDialog.vue
UserPasswordStrength.vue
UserProfileLinkCard.vue
UserRegistrationForm.vue

composables:
__tests__
api
forms
partials
recipe-page
recipes
shopping-list-page
store
use-ai-providers.ts
use-announcements.ts
use-auth-backend.ts
use-clear-composable-caches.ts
use-context-presents.ts
use-copy.ts
use-default-activity.ts
use-edit-dialog-recipes.ts
use-global-i18n.ts
use-group-cookbooks.ts
use-group-mealplan.ts
use-group-recipe-actions.ts
use-group-webhooks.ts
use-groups.ts
use-households.ts
use-locales
use-logged-in-state.ts
use-mealie-auth.ts
use-mealplan-rules.ts
use-mealplan-scale.ts
use-navigation-warning.ts
use-new-recipe-options.ts
use-passwords.ts
use-paste-image.ts
use-query-filter-builder.ts
use-recipe-explorer-search.ts
use-recipe-filter-fields.ts
use-router.ts
use-scroll-position.ts
use-search.test.ts
use-search.ts
use-setup
use-sidebar-state.test.ts
use-sidebar-state.ts
use-toast.ts
use-token-cookie.ts
use-user.ts
use-users
use-utils.ts
use-validators.ts

middleware:
__tests__
admin-only.ts
advanced-only.ts
auth.ts
can-manage-household-only.ts
can-manage-only.ts
can-organize-only.ts
group-only.ts
pwa-share-target-redirect.global.ts

pages:
admin
admin.vue
forgot-password.vue
g
group
household
index.vue
login.vue
register
reset-password.vue
shopping-lists
user

pages/admin:
backups.vue
debug
maintenance
manage
setup.vue
site-settings.vue

pages/admin/debug:
ai-providers.vue
parser.vue

pages/admin/maintenance:
index.vue

pages/admin/manage:
groups
households
users

pages/household:
index.vue
mealplan
members.vue
notifiers.vue
webhooks.vue

pages/register:
index.test.ts
index.vue
states.ts

pages/user:
[id]
profile

pages/user/[id]:
favorites.vue

pages/user/profile:
api-tokens.vue
edit.test.ts
edit.vue
index.vue

plugins:
__tests__
app-info.client.ts
axios.ts
dark-mode.client.ts
globals.ts
init-auth.client.ts
no-autofill.client.ts
theme.ts
  507 pages/login.vue
  545 pages/register/index.vue
  688 pages/admin/setup.vue
  123 pages/forgot-password.vue
  170 pages/reset-password.vue
   69 composables/use-mealie-auth.ts
 2102 total
````
</details>

Status: the backend is checked. I've confirmed several real mismatches, and I'm now checking the web app pages against the record.


**29. Bash** 
````
strip(){ echo "=== $1"; sed '/<style/,$d' "$1" | grep -v '^import\|^\s*$\|^\s*</[a-zA-Z-]*>\s*$'; }; strip pages/login.vue; strip composables/use-mealie-auth.ts; strip composables/use-auth-backend.ts; strip composables/use-token-cookie.ts; strip plugins/axios.ts; strip middleware/auth.ts; strip middleware/admin-only.ts; strip composables/use-default-activity.ts; grep -rn "Logout\|direct=1\|logout()\|signOut" --include=*.vue components/Layout layouts | head -20; grep -n "apiTokenRefresh\|refresh" plugins/init-auth.client.ts
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (38.1KB). Full output saved to: /root/.claude/projects/-work-mealie/8aea8d2e-94e0-4382-a5ac-089cef210eba/tool-results/bt4zbhlib.txt

Preview (start and end):
=== pages/login.vue
<template>
  <v-container
    fluid
    class="d-flex justify-center align-center flex-column fill-height"
    :class="{
      'bg-off-white': !$vuetify.theme.current.dark && !isDark,
    }"
  >
    <v-progress-circular
      v-if="reverseProxyLoggingIn"
      indeterminate
      color="primary"
      size="64"
    />
    <template v-else>
      <v-alert
        v-if="isFirstLogin"
        class="my-4"
        type="info"
        :icon="$globals.icons.information"
[… 36.2KB omitted …]
    label: i18n => i18n.t("meal-plan.meal-planner"),
  },
  shopping_list: {
    key: ActivityKey.SHOPPING_LIST,
    route: () => "/shopping-lists",
    label: i18n => i18n.t("shopping-list.shopping-lists"),
  },
};
function getDefaultActivityRoute(activityKey?: ActivityKey, groupSlug?: string): string {
  if (!activityKey) {
    return DEFAULT_ACTIVITY;
  }
  const route = selectableActivities[activityKey]?.route ?? (() => DEFAULT_ACTIVITY);
  return route(groupSlug);
}
function getDefaultActivityLabels(i18n: I18n): TranslationResult[] {
  return Object.values(selectableActivities).map(
    ({ label }) => label(i18n),
  );
}
function getActivityKey(i18n: I18n, target: TranslationResult = ""): ActivityKey | undefined {
  return Object.values(selectableActivities)
    .find(({ label }) => label(i18n) === target)?.key;
}
function getActivityLabel(i18n: I18n, target?: ActivityKey): TranslationResult {
  return Object.values(selectableActivities)
    .find(({ key }) => key === target)
    ?.label(i18n) ?? "";
}
export default function useDefaultActivity() {
  return {
    selectableActivities,
    getDefaultActivityRoute,
    getDefaultActivityLabels,
    getActivityKey,
    getActivityLabel,
  };
}
components/Layout/LayoutParts/AppHeader.vue:76:        @click="logout()"
components/Layout/LayoutParts/AppHeader.vue:137:async function logout() {
components/Layout/LayoutParts/AppHeader.vue:139:    await auth.signOut("/login?direct=1");
</persisted-output>
````
</details>

**30. Bash** 
````
strip(){ echo "=== $1"; sed '/<style/,$d' "$1" | grep -v '^import\|^\s*$\|^\s*</[a-zA-Z-]*>\s*$'; }; strip pages/login.vue | grep -v 'class=\|^\s*/\?>$'
````
<details><summary>result, 11865 chars</summary>

````
=== pages/login.vue
<template>
  <v-container
    fluid
      'bg-off-white': !$vuetify.theme.current.dark && !isDark,
    }"
    <v-progress-circular
      v-if="reverseProxyLoggingIn"
      indeterminate
      color="primary"
      size="64"
    <template v-else>
      <v-alert
        v-if="isFirstLogin"
        type="info"
        :icon="$globals.icons.information"
        :style="{ flex: 'none' }"
        <div>
            {{ $t('user.it-looks-like-this-is-your-first-time-logging-in') }}
            <strong>{{ $t('user.username') }}: </strong>changeme@example.com
            <AppButtonCopy
              copy-text="changeme@example.com"
              color="info"
            <strong>{{ $t('user.password') }}: </strong>MyPassword
            <AppButtonCopy
              copy-text="MyPassword"
              color="info"
          <p>
            {{ $t('user.dont-want-to-see-this-anymore-be-sure-to-change-your-email') }}
      <v-card
        tag="section"
        max-width="600"
        <v-toolbar
          color="primary"
          dark
            Mealie
        <AppLogo :size="100" />
          {{ $t('user.sign-in') }}
          <v-form @submit.prevent="authenticate">
            <v-text-field
              v-if="$appInfo.allowPasswordLogin"
              id="username"
              v-model="form.email"
              :prepend-inner-icon="$globals.icons.email"
              variant="solo-filled"
              flat
              width="100%"
              autofocus
              autocomplete="username"
              name="username"
              :label="$t('user.email-or-username')"
              type="text"
            <v-text-field
              v-if="$appInfo.allowPasswordLogin"
              id="password"
              v-model="form.password"
              :prepend-inner-icon="$globals.icons.lock"
              :append-inner-icon="passwordIcon"
              variant="solo-filled"
              flat
              autocomplete="current-password"
              name="password"
              :label="$t('user.password')"
              :type="inputType"
              @click:append-inner="togglePasswordShow"
            <v-checkbox
              v-if="$appInfo.allowPasswordLogin"
              v-model="form.remember"
              :label="$t('user.remember-me')"
                <v-btn
                  :loading="loggingIn"
                  :disabled="oidcLoggingIn"
                  variant="elevated"
                  color="primary"
                  typ
... [9365 more characters]
````
</details>

**31. Bash** 
````
strip(){ echo "=== $1"; sed '/<style/,$d' "$1" | grep -v '^import\|^\s*$\|^\s*</[a-zA-Z-]*>\s*$'; }; for f in composables/use-mealie-auth.ts composables/use-auth-backend.ts composables/use-token-cookie.ts plugins/axios.ts middleware/auth.ts middleware/admin-only.ts; do strip $f; done; sed -n 130,150p components/Layout/LayoutParts/AppHeader.vue; grep -n "isFirstLogin\|loggedIn\|Logout\|login" components/Layout/LayoutParts/AppHeader.vue | head
````
<details><summary>result, 24180 chars</summary>

````
=== composables/use-mealie-auth.ts
export const useMealieAuth = function () {
  const auth = useAuthBackend();
  const { $axios } = useNuxtApp();
  // User Management
  const lastUser = ref<UserOut | null>(null);
  const user = computed(() => lastUser.value);
  watch(
    () => auth.data.value,
    (val) => {
      if (val) {
        lastUser.value = val as UserOut;
      }
      else {
        lastUser.value = null;
      }
    },
    { immediate: true },
  );
  // Auth Status Management
  const lastAuthStatus = ref<string>(auth.status.value);
  const loggedIn = computed(() => lastAuthStatus.value === "authenticated");
  watch(
    () => auth.status.value,
    (val) => {
      if (val !== "loading") {
        lastAuthStatus.value = val;
      }
    },
    { immediate: true },
  );
  async function oauthSignIn() {
    const params = new URLSearchParams(window.location.search);
    const { data: token } = await $axios.get<{ access_token: string; token_type: "bearer" }>("/api/auth/oauth/callback", { params });
    auth.setToken(token.access_token);
    await auth.getSession();
    if (auth.status.value !== "authenticated") {
      throw new Error("OIDC sign-in succeeded but the session could not be established");
    }
  }
  /** Returns whether the session was established; getSession swallows its own errors, so this can be false */
  async function reverseProxySignIn(): Promise<boolean> {
    const { data: token } = await $axios.get<{ access_token: string; token_type: "bearer" }>("/api/auth/reverse-proxy");
    auth.setToken(token.access_token);
    await auth.getSession();
    return auth.status.value === "authenticated";
  }
  return {
    user,
    loggedIn,
    token: auth.token,
    signIn: auth.signIn,
    signOut: auth.signOut,
    getSession: auth.getSession,
    oauthSignIn,
    reverseProxySignIn,
  };
};
=== composables/use-auth-backend.ts
interface AuthData {
  value: UserOut | null;
}
interface AuthStatus {
  value: "loading" | "authenticated" | "unauthenticated";
}
interface AuthState {
  data: AuthData;
  status: AuthStatus;
  token: { readonly value: string | null | undefined };
  signIn: (credentials: FormData, options?: { redirect?: boolean }) => Promise<void>;
  signOut: (callbackUrl?: string) => Promise<void>;
  refresh: () => Promise<void>;
  getSession: () => Promise<void>;
  setToken: (token: string | null) => void;
  /** Hydrates the token from the cookie and starts the refresh loop. Called once, by the auth plugin. */
  initTokenRefr
... [21680 more characters]
````
</details>

**32. Bash** 
````
strip(){ echo "=== $1"; sed '/<style/,$d' "$1" | grep -v '^import\|^\s*$\|^\s*</[a-zA-Z-]*>\s*$\|class=\|^\s*/\?>$\|variant=\|color=\|prepend-inner\|density='; }; strip components/Domain/User/UserInviteDialog.vue; strip pages/forgot-password.vue; strip pages/reset-password.vue; cat components/Domain/User/UserPasswordStrength.vue composables/use-passwords.ts | grep -v '^import\|^\s*$'; cat pages/register/states.ts | head -50; grep -rn "isSafeRedirectTarget" -A8 utils lib/*.ts composables/use-utils.ts 2>/dev/null | head -20
````
<details><summary>result, 11496 chars</summary>

````
=== components/Domain/User/UserInviteDialog.vue
<template>
  <BaseDialog
    v-model="inviteDialog"
    :title="$t('profile.get-invite-link')"
    :icon="$globals.icons.accountPlusOutline"
    <v-container>
        <v-select
          v-if="groups && groups.length"
          v-model="selectedGroup"
          :items="groups"
          item-title="name"
          item-value="id"
          :return-object="false"
          :label="$t('group.user-group')"
          :rules="[validators.required]"
        <v-select
          v-if="households && households.length"
          v-model="selectedHousehold"
          :items="filteredHouseholds"
          item-title="name"
          item-value="id"
          :return-object="false"
          :label="$t('household.user-household')"
          :rules="[validators.required]"
        <v-row>
          <v-col cols="9">
            <v-text-field
              v-model="generatedSignupLink"
              :label="$t('profile.invite-link')"
              type="text"
              readonly
          <v-col
            cols="3"
            <AppButtonCopy
              :icon="false"
              :copy-text="generatedSignupLink"
        <v-text-field
          v-model="sendTo"
          :label="$t('user.email')"
          :rules="[validators.email]"
          @keydown.enter="sendInvite"
    <template #custom-card-action>
      <BaseButton
        :disabled="!validEmail"
        :loading="loading"
        :icon="$globals.icons.email"
        @click="sendInvite"
        {{ $t("group.invite") }}
<script setup lang="ts">
const inviteDialog = defineModel<boolean>("modelValue", { type: Boolean, default: false });
const i18n = useI18n();
const auth = useMealieAuth();
const isAdmin = computed(() => auth.user.value?.admin);
const token = ref("");
const selectedGroup = ref<string | null>(null);
const selectedHousehold = ref<string | null>(null);
const groups = ref<GroupOut[]>([]);
const households = ref<HouseholdOut[]>([]);
const api = useUserApi();
const fetchGroupsAndHouseholds = () => {
  if (isAdmin.value) {
    const groupsResponse = useGroups();
    const householdsResponse = useAdminHouseholds();
    watchEffect(() => {
      groups.value = groupsResponse.groups.value || [];
      households.value = householdsResponse.households.value || [];
    });
  }
};
async function getSignupLink(group: string | null = null, household: string | null = null) {
  const payload = (group && household) ? { uses: 1, group_id: group, household_id: household
... [8996 more characters]
````
</details>

**33. Bash** 
````
strip(){ echo "=== $1"; sed '/<style/,$d' "$1" | grep -v '^import\|^\s*$\|^\s*</[a-zA-Z-]*>\s*$\|class=\|^\s*/\?>$\|variant=\|color=\|prepend-inner\|density=\|<v-col\|<v-row'; }; strip pages/register/index.vue; strip components/Domain/User/UserRegistrationForm.vue; grep -v '^import\|^\s*$' composables/use-users/user-registration-form.ts
````
<details><summary>result, 16905 chars</summary>

````
=== pages/register/index.vue
<template>
  <v-container
    fill-height
    fluid
      'bg-off-white': !$vuetify.theme.current.dark && !isDark,
    }"
    <v-card
      max-width="1200px"
      min-height="700px"
      <div>
        <v-toolbar
          width="100%"
          style="margin-bottom: 4rem"
          dark
            Mealie
        <AppLogo />
      <!-- Form Container -->
        <template v-if="state.ctx.state === States.Initial">
          <v-container>
              {{ $t("user-registration.user-registration") }}
            <div
              style="gap: 1em"
              <v-card
                dark
                hover
                width="320px"
                @click="initial.joinGroup"
                  <v-icon
                    size="large"
                    start
                    {{ $globals.icons.group }}
                  {{ $t("user-registration.join-a-group") }}
              <v-card
                dark
                hover
                width="320px"
                @click="initial.createGroup"
                  <v-icon
                    size="large"
                    start
                    {{ $globals.icons.user }}
                  {{ $t("user-registration.create-a-new-group") }}
        <template v-else-if="state.ctx.state === States.ProvideToken">
          <div>
            <v-card-title>
              <v-icon
                size="large"
                {{ $globals.icons.group }}
              <span> {{ $t("user-registration.join-a-group") }} </span>
            <v-divider />
            <v-card-text>
              {{ $t("user-registration.provide-registration-token-description") }}
              <v-form
                ref="domTokenForm"
                @submit.prevent
                <v-text-field
                  v-model="token"
                  v-bind="inputAttrs"
                  :label="$t('group.group-token')"
                  :rules="[validators.required]"
            <v-divider />
              <BaseButton
                cancel
                @click="state.back"
                <template #icon>
                  {{ $globals.icons.back }}
                {{ $t("general.back") }}
              <BaseButton
                icon-right
                :disabled="!isTokenValid"
                @click="provideToken.next"
                <template #icon>
                  {{ $globals.icons.forward }}
                {{ $t("general.next") }}
        <template v-else-if="state.ctx.state === Stat
... [14405 more characters]
````
</details>

**34. Bash** 
````
strip(){ echo "=== $1"; sed '/<style/,$d' "$1" | grep -v '^import\|^\s*$\|^\s*</[a-zA-Z-]*>\s*$\|class=\|^\s*/\?>$\|variant=\|color=\|prepend-inner\|density=\|<v-col\|<v-row'; }; strip pages/admin/setup.vue; ls components/Domain/Admin/Setup composables/use-setup
````
<details><summary>result, 15781 chars</summary>

````
=== pages/admin/setup.vue
<template>
  <v-container
    fluid
      'bg-off-white': !$vuetify.theme.current.dark && !isDark,
    }"
    <!-- Header Toolbar -->
      <v-toolbar
        dark
          Mealie
      <!-- Stepper Wizard -->
      <v-stepper v-model="currentPage" mobile-breakpoint="sm" alt-labels>
        <v-stepper-header>
          <v-stepper-item
            :value="Pages.LANDING"
            :icon="$globals.icons.wave"
            :complete="currentPage > Pages.LANDING"
            :title="$t('general.start')"
          <v-divider />
          <v-stepper-item
            :value="Pages.USER_INFO"
            :icon="$globals.icons.user"
            :complete="currentPage > Pages.USER_INFO"
            :title="$t('user-registration.account-details')"
          <v-divider />
          <v-stepper-item
            :value="Pages.PAGE_2"
            :icon="$globals.icons.cog"
            :complete="currentPage > Pages.PAGE_2"
            :title="$t('settings.site-settings')"
          <v-divider />
          <v-stepper-item
            :value="Pages.AI_PROVIDERS"
            :icon="$globals.icons.robot"
            :complete="currentPage > Pages.AI_PROVIDERS"
            :title="$t('group.ai-provider-settings.ai-providers')"
          <v-divider />
          <v-stepper-item
            :value="Pages.CONFIRM"
            :icon="$globals.icons.chefHat"
            :complete="currentPage > Pages.CONFIRM"
            :title="$t('admin.maintenance.summary-title')"
          <v-divider />
          <v-stepper-item
            :value="Pages.END"
            :icon="$globals.icons.check"
            :complete="currentPage > Pages.END"
            :title="$t('admin.setup.setup-complete')"
        <v-progress-linear
          v-if="isSubmitting && currentPage === Pages.CONFIRM"
          indeterminate
          <!-- LANDING -->
          <v-stepper-window-item :value="Pages.LANDING">
              <AppLogo />
                {{ $t('admin.setup.welcome-to-mealie-get-started') }}
                {{ $t('admin.setup.previous-mealie-instance') }}
              <v-btn
                to="backups"
                rounded
                style="width: fit-content;"
                {{ $t('settings.backup.restore-backup') }}
              <v-btn
                :to="groupSlug ? `/g/${groupSlug}` : '/login'"
                rounded
                style="width: fit-content;"
                {{ $t('admin.setup.already-set-up-bring-to-homepage') }}
              <BaseButt
... [13281 more characters]
````
</details>

**35. Bash** 
````
strip(){ echo "=== $1"; sed '/<style/,$d' "$1" | grep -v '^import\|^\s*$\|^\s*</[a-zA-Z-]*>\s*$\|class=\|^\s*/\?>$\|variant=\|color=\|prepend-inner\|density=\|<v-col\|<v-row\|icon'; }; strip pages/user/profile/index.vue; strip pages/user/profile/edit.vue; strip pages/user/profile/api-tokens.vue; strip pages/household/members.vue
````
<details><summary>result, 22612 chars</summary>

````
=== pages/user/profile/index.vue
<template>
      <UserAvatar
        :tooltip="false"
        size="96"
        :user-id="user.id"
        {{ $t('profile.welcome-user', [user.fullName]) }}
      </h2>
        {{ $t('profile.description') }}
      <v-card
        flat
        width="100%"
        max-width="600px"
          <v-btn
            v-if="user.canInvite"
            rounded
            :text="$t('profile.get-invite-link')"
            @click="inviteDialog = true"
        <UserInviteDialog v-model="inviteDialog" />
      <div>
          {{ $t('profile.account-summary') }}
        </h3>
        <p>{{ $t('profile.account-summary-description') }}</p>
          cols="12"
          sm="12"
          md="12"
              {{ $t('profile.household-statistics') }}
              {{ $t('profile.household-statistics-description') }}
            <v-card-text
              style="gap: 0.8rem"
              <StatsCards
                v-for="(value, key) in filteredStats"
                :key="`${key}-${value}`"
                :min-width="$vuetify.display.xs ? '100%' : '158'"
                :to="getStatsTo(key)"
                <template #title>
                  {{ getStatsTitle(key) }}
                <template #value>
                  {{ value }}
    <section>
      <div>
          {{ $t('profile.personal') }}
        </h3>
        <p>{{ $t('profile.personal-description') }}</p>
          cols="12"
          sm="12"
          md="6"
          <UserProfileLinkCard
            :link="{ text: $t('profile.manage-user-profile'), to: `/user/profile/edit` }"
            image="/svgs/manage-profile.svg"
            <template #title>
              {{ $t('profile.user-settings') }}
            {{ $t('profile.user-settings-description') }}
        <AdvancedOnly>
            cols="12"
            sm="12"
            md="6"
            <UserProfileLinkCard
              :link="{ text: $t('profile.manage-your-api-tokens'), to: `/user/profile/api-tokens` }"
              image="/svgs/manage-api-tokens.svg"
              <template #title>
                {{ $t('settings.token.api-tokens') }}
              {{ $t('profile.api-tokens-description') }}
    <section>
      <div>
          {{ $t('household.household') }}
        </h3>
        <p>{{ $t('profile.household-description') }}</p>
          v-if="user.canManageHousehold"
          cols="12"
          sm="12"
          md="6"
          <UserProfileLinkCard
            :link="{ text: $t('profile.household-settings'), to
... [20112 more characters]
````
</details>

**36. Bash** 
````
strip(){ echo "=== $1"; sed '/<style/,$d' "$1" | grep -v '^import\|^\s*$\|^\s*</[a-zA-Z-]*>\s*$\|class=\|^\s*/\?>$\|variant=\|color=\|prepend-inner\|density=\|<v-col\|<v-row\|icon'; }; for f in $(find pages/admin/manage -name '*.vue'); do strip $f; done
````
<details><summary>result, 25715 chars</summary>

````
=== pages/admin/manage/households/index.vue
<template>
  <v-container fluid>
    <BaseDialog
      v-model="createDialog"
      bottom-sheet
      :title="$t('household.create-household')"
      <template #activator />
      <v-card-text>
        <v-form ref="refNewHouseholdForm" @keydown.enter.prevent="handleCreateSubmit">
          <v-select
            v-if="groups"
            v-model="createHouseholdForm.data.groupId"
            :items="groups"
            item-title="name"
            item-value="id"
            :label="$t('household.household-group')"
            :rules="[validators.required]"
          <AutoForm
            v-model="createHouseholdForm.data"
            :update-mode="updateMode"
            :items="createHouseholdForm.items"
      <template #custom-card-action>
        <BaseButton
          type="submit"
          @click="handleCreateSubmit"
          {{ $t("general.create") }}
    <BaseDialog
      v-model="confirmDialog"
      bottom-sheet
      :title="$t('general.confirm')"
      can-confirm
      @confirm="deleteHousehold(deleteTarget)"
      <template #activator />
      <v-card-text>
        {{ $t("general.confirm-delete-generic") }}
    <BaseCardSectionTitle :title="$t('household.household-management')" />
    <section>
      <v-toolbar
        flat
        <BaseButton @click="openDialog">
          {{ $t("general.create") }}
      <v-data-table
        v-if="headers && households"
        :headers="headers"
        :items="households"
        item-key="id"
        :items-per-page="-1"
        hide-default-footer
        disable-pagination
        :search="search"
        @click:row="($event, { item }) => handleRowClick(item)"
        <template #[`item.users`]="{ item }">
          {{ item.users?.length }}
        <template #[`item.group`]="{ item }">
          {{ item.group }}
        <template #[`item.webhookEnable`]="{ item }">
          {{ item.webhooks!.length > 0 ? $t("general.yes") : $t("general.no") }}
        <template #[`item.actions`]="{ item }">
          <v-tooltip
            location="bottom"
            :disabled="!(item && item.users!.length > 0)"
            <template #activator="{ props }">
              <div v-bind="props">
                <v-btn
                  :disabled="item && item.users!.length > 0"
                  @click.stop="confirmDialog = true; deleteTarget = item.id"
            <span>{{ $t("admin.household-delete-note") }}</span>
      <v-divider />
<script setup lang="ts">
definePageMet
... [23215 more characters]
````
</details>

**37. Bash** 
````
strip(){ echo "=== $1"; sed '/<style/,$d' "$1" | grep -v '^import\|^\s*$\|^\s*</[a-zA-Z-]*>\s*$\|class=\|^\s*/\?>$\|variant=\|color=\|prepend-inner\|density=\|<v-col\|<v-row'; }; strip pages/admin/backups.vue; strip pages/admin/maintenance/index.vue; strip pages/admin/site-settings.vue; strip pages/admin/debug/parser.vue | head -90; strip pages/admin/debug/ai-providers.vue; strip pages/admin.vue
````
<details><summary>result, 2181 chars</summary>

````
<persisted-output>
Output too large (33KB). Full output saved to: /root/.claude/projects/-work-mealie/8aea8d2e-94e0-4382-a5ac-089cef210eba/tool-results/br63bpki6.txt

Preview (start and end):
=== pages/admin/backups.vue
<template>
  <v-container fluid>
    <section>
      <!-- Delete Dialog -->
      <BaseDialog
        v-model="state.deleteDialog"
        bottom-sheet
        :title="$t('settings.backup.delete-backup')"
        :icon="$globals.icons.alertCircle"
        can-confirm
        @confirm="deleteBackup()"
        <v-card-text>
          {{ $t("general.confirm-delete-generic") }}
      <!-- Import Dialog -->
      <BaseDialog
        v-model="state.importDialog"
[… 31.1KB omitted …]
const uploadedImagePreviewUrl = ref<string>();
// Group + provider selection
const { groups } = useGroups();
const selectedGroupId = ref<string | null>(null);
const groupProviders = ref<AIProviderSummary[]>([]);
const selectedProviderId = ref<string | null>(null);
watch(selectedGroupId, (id) => {
  groupProviders.value = [];
  selectedProviderId.value = null;
  if (!id) return;
  const group = groups.value?.find(g => g.id === id);
  groupProviders.value = group?.aiProviderSettings?.providers ?? [];
});
function uploadImage(fileObject: unknown) {
  uploadedImage.value = fileObject as File;
  uploadedImageName.value = (fileObject as File).name;
  uploadedImagePreviewUrl.value = URL.createObjectURL(fileObject as File);
}
function clearImage() {
  uploadedImage.value = undefined;
  uploadedImageName.value = "";
  uploadedImagePreviewUrl.value = undefined;
}
async function testOpenAI() {
  if (!selectedProviderId.value) {
    alert.error("Please select a provider");
    return;
  }
  response.value = "";
  loading.value = true;
  const { data } = await api.debug.debugOpenAI(selectedProviderId.value, uploadedImage.value);
  loading.value = false;
  if (!data) {
    alert.error("Unable to test AI services");
  }
  else {
    response.value = data.response || (data.success ? "Test Successful" : "Test Failed");
  }
}
=== pages/admin.vue
<template>
  <NuxtPage />
<script setup lang="ts">
definePageMeta({
  middleware: ["auth", "admin-only"],
});
</persisted-output>
````
</details>

**38. Bash** 
````
strip(){ echo "=== $1"; sed -n '/<script/,/<\/script>/p' "$1" | grep -v '^import\|^\s*$\|icon'; }; strip pages/admin/backups.vue
````
<details><summary>result, 2205 chars</summary>

````
=== pages/admin/backups.vue
<script setup lang="ts">
definePageMeta({
  layout: "admin",
});
const i18n = useI18n();
const adminApi = useAdminApi();
const selected = ref("");
const backups = ref<AllBackups>({
  imports: [],
  templates: [],
});
async function refreshBackups() {
  const { data } = await adminApi.backups.getAll();
  if (data) {
    backups.value = data;
  }
}
async function createBackup() {
  state.runningBackup = true;
  const { data } = await adminApi.backups.create();
  if (data?.error === false) {
    refreshBackups();
    alert.success(i18n.t("settings.backup.backup-created"));
  }
  else {
    alert.error(i18n.t("settings.backup.error-creating-backup-see-log-file"));
  }
  state.runningBackup = false;
}
async function restoreBackup(fileName: string) {
  state.runningRestore = true;
  const { error } = await adminApi.backups.restore(fileName);
  if (error) {
    console.log(error);
    state.importDialog = false;
    state.runningRestore = false;
    alert.error(i18n.t("settings.backup.restore-fail"));
  }
  else {
    alert.success(i18n.t("settings.backup.restore-success"));
    setTimeout(() => {
      window.location.reload();
    }, 500);
  }
}
const deleteTarget = ref("");
async function deleteBackup() {
  const { data } = await adminApi.backups.delete(deleteTarget.value);
  if (!data?.error) {
    alert.success(i18n.t("settings.backup.backup-deleted"));
    refreshBackups();
  }
}
const state = reactive({
  confirmImport: false,
  deleteDialog: false,
  createDialog: false,
  importDialog: false,
  runningBackup: false,
  runningRestore: false,
  search: "",
  headers: [
    { title: i18n.t("general.name"), value: "name" },
    { title: i18n.t("general.created"), value: "date" },
    { title: i18n.t("export.size"), value: "size" },
    { title: "", value: "actions", align: "right" },
  ],
});
function setSelected(data: { name: string; date: string }) {
  if (!data.name) {
    return;
  }
  selected.value = data.name;
}
const backupsFileNameDownload = (fileName: string) => `api/admin/backups/${fileName}`;
useSeoMeta({
  title: i18n.t("sidebar.backups"),
});
onMounted(refreshBackups);
useHead({
  title: i18n.t("sidebar.backups"),
});
</script>
````
</details>

**39. Bash** 
````
f(){ echo "=== $1"; grep -v '^import\|^\s*$\|class=\|^\s*/\?>$\|variant=\|color=\|icon\|^\s*</' "$1" | sed '/<style/,$d'; }; sed '/<script/,$d' pages/admin/backups.vue | grep -n 'Btn\|Button\|disabled\|\$t\|accept\|to=\|@' ; f pages/admin/maintenance/index.vue
````
<details><summary>result, 6390 chars</summary>

````
8:        :title="$t('settings.backup.delete-backup')"
12:        @confirm="deleteBackup()"
15:          {{ $t("general.confirm-delete-generic") }}
24:        :title="$t('settings.backup.backup-restore')"
31:              <b> {{ $t('settings.backup.cannot-be-undone') }} </b>
39:                  $t('settings.backup.backup-restore-process-in-the-documentation') }}</a>
49:            :label="$t('settings.backup.irreversible-acknowledgment')"
53:          <BaseButton
55:            :disabled="!state.confirmImport || state.runningRestore"
56:            @click="restoreBackup(selected)"
61:            {{ $t('settings.backup.restore-backup') }}
62:          </BaseButton>
74:        <BaseCardSectionTitle :title="$t('settings.backup-and-exports')">
84:          <BaseButton
87:            @click="createBackup"
89:            {{ $t("settings.backup.create-heading") }}
90:          </BaseButton>
91:          <AppButtonUpload
94:            accept=".zip"
96:            @uploaded="refreshBackups()"
108:          @click:row="setSelected"
119:              @click.stop="
126:            <BaseButton
131:              @click.stop="() => { }"
133:            <BaseButton
135:              @click.stop="setSelected(item); state.importDialog = true"
140:              {{ $t("settings.backup.backup-restore") }}
141:            </BaseButton>
151:      <nuxt-link class="text-primary" :to="`/group/migrations`"> {{ $t('recipe.looking-for-migrations') }} </nuxt-link>
=== pages/admin/maintenance/index.vue
<template>
    <BaseDialog
      v-model="state.storageDetails"
      bottom-sheet
      :title="$t('admin.maintenance.storage-details')"
        <template v-for="(value, key, idx) in storageDetails" :key="`item-${key}`">
          <v-list-item>
            <v-list-item-title>
              <div>{{ storageDetailsText(key) }}</div>
              {{ value }}
    <BasePageTitle divider>
      <template #title>
        {{ $t("admin.maintenance.page-title") }}
    <section>
          {{ $t("admin.maintenance.button-label-get-summary") }}
          {{ $t("admin.maintenance.button-label-open-details") }}
        <template v-for="(value, idx) in info" :key="`item-${idx}`">
          <v-list-item>
              <div>{{ value.name }}</div>
                {{ value.value }}
    <section>
      <BaseCardSectionTitle
        :title="$t('admin.mainentance.actions-title')"
        <i18n-t keypath="admin.maintenance.actions-description">
          <template #destructive_in_bold>
            <b>{{ $t("
... [3890 more characters]
````
</details>

**40. Bash** 
````
sed -n '/<script/,$p' pages/admin/site-settings.vue | sed '/<style/,$d' | grep -v '^import\|^\s*$\|icon'; sed '/<script/,$d' pages/admin/site-settings.vue | grep -n 'disabled\|to=\|to:\|\$t\|v-if' | head -30; grep -n "to:\|title\|admin" components/Layout/LayoutParts/AdminSidebar* layouts/admin.vue 2>/dev/null | head -40
````
<details><summary>result, 12036 chars</summary>

````
<script setup lang="ts">
interface SimpleCheck {
  id: string;
  text: string;
  status: boolean | undefined;
  successText: string;
  errorText: string;
  color: string;
}
interface CheckApp extends CheckAppConfig {
  isSiteSecure?: boolean;
}
definePageMeta({
  layout: "admin",
});
// For some reason the layout is not set automatically, so we set it here,
// even though it's defined above in the page meta.
onMounted(() => {
  setPageLayout("admin");
});
const { $globals } = useNuxtApp();
const i18n = useI18n();
const state = reactive({
  loading: false,
  address: "",
  success: false,
  error: "",
  tested: false,
});
// Set page title
useSeoMeta({
  title: i18n.t("settings.site-settings"),
});
const appConfig = ref<CheckApp>({
  emailReady: true,
  baseUrlSet: true,
  isSiteSecure: true,
  isUpToDate: false,
  ldapReady: false,
  ldapDisabled: false,
  oidcReady: false,
  oidcDisabled: false,
  reverseProxyAuthReady: false,
  reverseProxyAuthDisabled: false,
});
const adminStats = ref<AppStatistics>({
  totalRecipes: 0,
  totalUsers: 0,
  totalHouseholds: 0,
  totalGroups: 0,
  uncategorizedRecipes: 0,
  untaggedRecipes: 0,
});
function isLocalHostOrHttps() {
  return window.location.hostname === "localhost" || window.location.protocol === "https:";
}
const api = useUserApi();
const adminApi = useAdminApi();
const adminStatsText: { [key: string]: string } = {
  totalRecipes: i18n.t("general.recipes"),
  totalUsers: i18n.t("user.users"),
  totalHouseholds: i18n.t("household.households"),
  totalGroups: i18n.t("group.groups"),
  uncategorizedRecipes: i18n.t("settings.uncategorized-recipes"),
  untaggedRecipes: i18n.t("settings.untagged-recipes"),
};
function getAdminStatsTitle(key: string) {
  return adminStatsText[key] ?? key;
}
const adminStatsIcon: { [key: string]: string } = {
};
function getAdminStatsIcon(key: string) {
}
const adminStatsTo = computed<{ [key: string]: string }>(() => {
  return {
    totalUsers: "/admin/manage/users",
    totalHouseholds: "/admin/manage/households",
    totalGroups: "/admin/manage/groups",
  };
});
function getAdminStatsTo(key: string) {
  return adminStatsTo.value[key] ?? undefined;
}
onMounted(async () => {
  const { data } = await adminApi.about.checkApp();
  if (data) {
    appConfig.value = { ...data, isSiteSecure: false };
  }
  appConfig.value.isSiteSecure = isLocalHostOrHttps();
  const { data: adminData } = await adminApi.about.statistics();
  if (adminData) {
    adminStats.value = adminData;
  }
});
const
... [9536 more characters]
````
</details>

**41. Bash** 
````
cat composables/use-users/user-form.ts composables/use-users/preferences.ts 2>/dev/null | grep -v '^import\|^\s*$'; ls composables/use-users; grep -rn "scorePassword" -A30 composables/use-passwords.ts lib/validators 2>/dev/null | head -40; grep -rn "function scorePassword" -A35 . | head -40; cat composables/use-groups.ts | grep -A20 "createGroup"; grep -n "confirm\|delete\|@" components/Domain/Group/GroupAIProviderSettingsEditor.vue | head -30; grep -n "enrich" -B3 -A3 components/Domain/Group/GroupAIProviderSettingsEditor.vue; grep -n "tooltip" -B3 -A3 components/Domain/Household/HouseholdPreferencesEditor.vue
````
<details><summary>result, 15300 chars</summary>

````
export const useUserForm = () => {
  const i18n = useI18n();
  const userForm: AutoFormItems = [
    {
      section: i18n.t("user.user-details"),
      label: i18n.t("user.user-name"),
      varName: "username",
      type: fieldTypes.TEXT,
      rules: [validators.required],
    },
    {
      label: i18n.t("user.full-name"),
      varName: "fullName",
      type: fieldTypes.TEXT,
      rules: [validators.required],
    },
    {
      label: i18n.t("user.email"),
      varName: "email",
      type: fieldTypes.TEXT,
      rules: [validators.required],
    },
    {
      cols: 6,
      label: i18n.t("user.password"),
      varName: "password",
      disableUpdate: true,
      type: fieldTypes.PASSWORD,
      rules: [validators.required, validators.minLength(8)],
    },
    {
      cols: 6,
      label: i18n.t("user.authentication-method"),
      varName: "authMethod",
      type: fieldTypes.SELECT,
      hint: i18n.t("user.authentication-method-hint"),
      disableCreate: true,
      options: [{ text: "Mealie" }, { text: "LDAP" }, { text: "OIDC" }],
    },
    {
      section: i18n.t("user.permissions"),
      cols: 6,
      label: i18n.t("user.administrator"),
      varName: "admin",
      type: fieldTypes.BOOLEAN,
      tooltip: i18n.t("user.administrator-hint"),
      rules: [validators.required],
    },
    {
      cols: 6,
      label: i18n.t("user.user-can-invite-other-to-group"),
      varName: "canInvite",
      type: fieldTypes.BOOLEAN,
      tooltip: i18n.t("user.user-can-invite-other-to-group-hint"),
      rules: [validators.required],
    },
    {
      cols: 6,
      label: i18n.t("user.user-can-manage-group"),
      varName: "canManage",
      type: fieldTypes.BOOLEAN,
      tooltip: i18n.t("user.user-can-manage-group-hint"),
      rules: [validators.required],
    },
    {
      cols: 6,
      label: i18n.t("user.user-can-organize-group-data"),
      varName: "canOrganize",
      type: fieldTypes.BOOLEAN,
      tooltip: i18n.t("user.user-can-organize-group-data-hint"),
      rules: [validators.required],
    },
    {
      cols: 6,
      label: i18n.t("user.user-can-manage-household"),
      varName: "canManageHousehold",
      type: fieldTypes.BOOLEAN,
      tooltip: i18n.t("user.user-can-manage-household-hint"),
      rules: [validators.required],
    },
    {
      cols: 6,
      label: i18n.t("user.enable-advanced-features"),
      varName: "advanced",
      type: fieldTypes.BOOLEAN,
      tooltip: i18n.t("user.enable-advanced-features-
... [12800 more characters]
````
</details>

**42. Bash** 
````
cat middleware/advanced-only.ts components/Domain/Admin/Setup/EndPageContent.vue composables/use-setup/common-settings-form.ts | grep -v '^import\|^\s*$\|class=\|icon'; sed -n '/<script/,$p' pages/admin/debug/parser.vue | grep -v '^import\|^\s*$' | head -80; grep -n "disabled\|accept\|v-if" pages/admin/debug/ai-providers.vue
````
<details><summary>result, 6384 chars</summary>

````
export default defineNuxtRouteMiddleware(() => {
  const { user } = useMealieAuth();
  // If the user is not allowed to access advanced features redirect to the home page
  if (!user.value?.advanced) {
    console.warn("User is not allowed to access advanced features");
    return navigateTo("/");
  }
});
<template>
      <div>
          {{ $t('admin.setup.setup-complete') }}
        </v-card-title>
          {{ $t('admin.setup.here-are-a-few-things-to-help-you-get-started') }}
        </v-card-subtitle>
      </div>
      <div
        v-for="section, idx in sections"
        :key="idx"
      >
          {{ section.title }}
        </v-card-title>
          <v-card
            v-for="link, linkIdx in section.links"
            :key="linkIdx"
            clas="link-card"
            :href="link.to"
            :title="link.text"
            :subtitle="link.description"
          >
            <template #prepend>
            </template>
          </v-card>
        </div>
      </div>
    </div>
  </v-container>
</template>
<script setup lang="ts">
const i18n = useI18n();
const auth = useMealieAuth();
const groupSlug = computed(() => auth.user.value?.groupSlug);
const { $globals } = useNuxtApp();
const sections = ref([
  {
    title: i18n.t("profile.data-migrations"),
    color: "info",
    links: [
      {
        to: "/admin/backups",
        text: i18n.t("settings.backup.backup-restore"),
        description: i18n.t("admin.setup.restore-from-v1-backup"),
      },
      {
        to: "/group/migrations",
        text: i18n.t("migration.recipe-migration"),
        description: i18n.t("migration.migration-description"),
      },
    ],
  },
  {
    title: i18n.t("recipe.create-recipes"),
    color: "success",
    links: [
      {
        to: computed(() => `/g/${groupSlug.value || ""}/r/create/new`),
        text: i18n.t("recipe.create-recipe"),
        description: i18n.t("recipe.create-recipe-description"),
      },
      {
        to: computed(() => `/g/${groupSlug.value || ""}/r/create/url`),
        text: i18n.t("recipe.import-with-url"),
        description: i18n.t("recipe.scrape-recipe-description"),
      },
    ],
  },
  {
    title: i18n.t("user.manage-users"),
    color: "primary",
    links: [
      {
        to: "/admin/manage/users",
        text: i18n.t("user.manage-users"),
        description: i18n.t("user.manage-users-description"),
      },
      {
        to: "/user/profile",
        text: i18n.t("profile.manage-user-profile"),
        des
... [3884 more characters]
````
</details>

**43. Bash** 
````
cat lib/validators/password.ts | sed -n 1,8p; sed -n 148,162p pages/admin/site-settings.vue; grep -rn "admin-settings\|admin/site-settings" components/Layout; cd ../../mealie; grep -n "def get_prompt_names" -A15 services/openai/openai.py; grep -rn "def purge_expired_tokens" -A15 services/scheduler/tasks; grep -n "def mapper\|def cast" -A14 schema/mapper.py
````
<details><summary>result, 2981 chars</summary>

````
const flaggedWords = ["password", "mealie", "admin", "qwerty", "login"];

/**
 * scorePassword returns a score for a given password between 0 and 100.
 * if a password contains a flagged word, it returns 0.
 * @param pass
 * @returns
 */
          <template v-if="state.tested">
            <v-divider class="my-x mt-6" />
            <v-card-text class="px-0">
              <h4> {{ $t("settings.email-test-results") }}</h4>
              <span class="pl-4">
                {{ state.success ? $t('settings.succeeded') : $t('settings.failed') }}
              </span>
            </v-card-text>
          </template>
        </div>
      </v-alert>
    </section>

    <!-- Site Statistics -->
    <section>
components/Layout/LayoutParts/AppSidebar.vue:157:            <v-list-item v-if="isAdmin" :prepend-icon="$globals.icons.wrench" :title="$t('settings.admin-settings')" to="/admin/site-settings" />
327:    def get_prompt_names(cls) -> list[str]:
328-        """Every built-in prompt, user prompts first"""
329-        names = [
330-            ".".join(path.relative_to(cls.PROMPTS_DIR).with_suffix("").parts) for path in cls.PROMPTS_DIR.rglob("*.txt")
331-        ]
332-        return sorted(names, key=lambda name: (cls.is_system_prompt(name), name))
333-
334-    @classmethod
335-    def get_default_prompt(cls, name: str) -> str:
336-        """The built-in prompt, ignoring any customizations"""
337-        try:
338-            content = cls._get_default_prompt_file(name).read_text()
339-        except OSError as e:
340-            raise OSError(f"Unable to load prompt '{name}'") from e
341-
342-        if not content:
services/scheduler/tasks/purge_expired_share_tokens.py:9:def purge_expired_tokens() -> None:
services/scheduler/tasks/purge_expired_share_tokens.py-10-    current_time = datetime.now(UTC)
services/scheduler/tasks/purge_expired_share_tokens.py-11-
services/scheduler/tasks/purge_expired_share_tokens.py-12-    with session_context() as session:
services/scheduler/tasks/purge_expired_share_tokens.py-13-        stmt = delete(RecipeShareTokenModel).filter(RecipeShareTokenModel.expires_at < current_time)
services/scheduler/tasks/purge_expired_share_tokens.py-14-        session.execute(stmt)
services/scheduler/tasks/purge_expired_share_tokens.py-15-        session.commit()
4:def mapper[U: BaseModel, T: BaseModel](source: U, dest: T, **_) -> T:
5-    """
6-    Map a source model to a destination model. Only top-level fields are mapped.
7-    """
8-
9-    for fie
... [481 more characters]
````
</details>

**44. Bash** 
````
cd /work/mealie && git log --format='%h %s' -1 32cc026; grep -rn '"Households"\|"[A-Z][a-z]*":[A-Z]' docs/product; grep -rn "4 days\|changed longest\|invitations older\|only administrators list\|replaces.*earlier\|voids\|administrator does not allow\|Only its owner\|resets the count\|resets the failed\|release" docs/product/accounts docs/product/general.md; grep -rn "4 days\|invitation\|changed longest\|100 checked\|most 100\|30 days\|API token" docs/product/cooking | head -30; ls tests/integration_tests/user_tests tests/integration_tests/user_household_tests 2>/dev/null | head -40; grep -rn "max_days\|MAX_DAYS_OLD\|purge_group_registration" tests | head; grep -rn "api_tokens\|users/api-tokens" tests/integration_tests | grep -i "other\|403\|admin" | head; grep -rn "def test.*reset\|def test.*invit" tests | head -20
````
<details><summary>result, 14082 chars</summary>

````
32cc026 Mealie
docs/product/accounts/administration/scheduled-tasks.md:10:While the application runs, meal plan webhooks are sent every 5 minutes, lockouts are checked hourly, and clean-ups and the recipe history run daily at DAILY_SCHEDULE_TIME (server local time, 23:45 by default and when not written as "Households":MM).
docs/product/accounts/administration/backups-and-maintenance.md:170:The newest release is fetched from GitHub with a 5 second limit and remembered for a day.
docs/product/accounts/administration/backups-and-maintenance.md:178:A release does only if it equals the latest version, so it does not when that could not be fetched.
docs/product/accounts/administration/managing-users-and-households.md:62:Unlocking resets the failed sign-in count.
docs/product/accounts/administration/managing-users-and-households.md:177:### A new reset token voids earlier ones
docs/product/accounts/administration/scheduled-tasks.md:15:Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
docs/product/accounts/administration/scheduled-tasks.md:19:Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.
docs/product/accounts/users/passwords-and-api-tokens.md:41:An unknown id answers 404, and being an administrator does not allow deleting another user's token.
docs/product/accounts/users/passwords-and-api-tokens.md:73:### A reset does not release a lock
docs/product/accounts/users/passwords-and-api-tokens.md:85:It replaces the account's earlier reset tokens, and for an unknown address or an LDAP account it answers 500.
docs/product/accounts/users/registration.md:22:A user with the invite permission creates an invitation for a number of uses, for their own household; only an administrator may choose another one, and only administrators list invitations.
docs/product/accounts/users/registration.md:25:Invitations older than 4 days are removed daily.
docs/product/accounts/users/accounts-and-profiles.md:155:The action "Reset Locked Users" releases all locks, including those not yet expired, and reports how many users were unlocked.
docs/product/accounts/users/sign-in-and-sessions.md:40:Each wrong password for a Mealie account counts; a successful sign-in resets the count.
docs/product/accounts/users/sign-in-and-sessions.md:42:After SECURITY_USER_LOCKOUT_TIME hours (default 24) the hourly task releases it an
... [11582 more characters]
````
</details>

**45. Bash** 
````
sed -n 62,80p tests/integration_tests/user_tests/test_user_api_token.py; grep -n "def unique_admin" -B3 -A12 tests/fixtures/fixture_admin.py; sed -n 129,150p tests/integration_tests/user_tests/test_user_password_services.py; sed -n 20,35p tests/integration_tests/user_household_tests/test_group_invitation.py; grep -n -i "favou\?rite" docs/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md | head; cd mealie; grep -n "token.user_id != self.user.id" routes/users/api_tokens.py; grep -n "tokens_pw_reset.create" services/user_services/password_reset_service.py; grep -n "expired = \|update_many" services/user_services/user_service.py; grep -n "login_attemps >= settings" core/security/providers/credentials_provider.py; grep -n "weeks=1" services/scheduler/tasks/purge_registration.py; grep -n "created_at" services/scheduler/tasks/delete_old_checked_shopping_list_items.py; grep -n "def get_invite_tokens" -B1 routes/households/controller_invitations.py; grep -n "HH:MM\|hour_str, minute_str" core/settings/settings.py
````
<details><summary>result, 4138 chars</summary>

````
def test_delete_token_denies_other_users(api_client: TestClient, unique_user: TestUser, unique_admin: TestUser):
    """Another user's token isn't yours to revoke, even when you share a group.

    Both users have to be in one group: repositories are group-scoped, so a token belonging to an
    outsider 404s on lookup and never reaches the ownership check at all.
    """
    response = api_client.post(api_routes.users_api_tokens, json={"name": "Not Yours"}, headers=unique_admin.token)
    assert response.status_code == 201
    token_id = response.json()["id"]

    response = api_client.delete(api_routes.users_api_tokens_token_id(token_id), headers=unique_user.token)
    assert response.status_code == 403

    # still there, and still the owner's to delete
    response = api_client.delete(api_routes.users_api_tokens_token_id(token_id), headers=unique_admin.token)
    assert response.status_code == 200


def test_user_with_token_can_move_group(
def test_password_reset_new_token_invalidates_old_token(api_client: TestClient, unique_user: TestUser):
    original_hash = _password_hash(unique_user)
    with session_context() as session:
        service = PasswordResetService(session)
        first = service.generate_reset_token(unique_user.email)
        second = service.generate_reset_token(unique_user.email)
        assert first is not None
        assert second is not None

    new_password = random_string(15)
    response = api_client.post(
        api_routes.users_reset_password, json=_reset_payload(first.token, unique_user.email, new_password)
    )
    assert response.status_code == 400
    assert _password_hash(unique_user) == original_hash

    response = api_client.post(
        api_routes.users_reset_password, json=_reset_payload(second.token, unique_user.email, new_password)
    )
    assert response.status_code == 200
    assert _can_login(api_client, unique_user.email, new_password)

def test_get_all_invitation(api_client: TestClient, admin_user: TestUser, invite: str) -> None:
    # Get All Invites
    r = api_client.get(api_routes.households_invitations, headers=admin_user.token)

    assert r.status_code == 200

    items = r.json()

    assert len(items) == 1

    for item in items:
        assert item["groupId"] == admin_user.group_id
        assert item["householdId"] == admin_user.household_id
        assert item["token"] == invite


7:## Ratings and favourites are quiet
9:No rating and no favourite mark, set in any further way, sends a notif
... [1638 more characters]
````
</details>

Status: I've verified the last points against the existing tests and am now writing the two handoff files.


**46. Bash** 
````
mkdir -p /work/handoff && cd /work/handoff && cat > /tmp/w.py <<'EOF'
import json
S="docs/product/accounts/users/sign-in-and-sessions.md"
P="docs/product/accounts/users/passwords-and-api-tokens.md"
R="docs/product/accounts/users/registration.md"
A="docs/product/accounts/users/accounts-and-profiles.md"
M="docs/product/accounts/administration/managing-users-and-households.md"
T="docs/product/accounts/administration/scheduled-tasks.md"
unlock=" Unlocking clears only the lock time and keeps the failed count (mealie/services/user_services/user_service.py:21-22), so password sign-in still answers 423 (mealie/core/security/providers/credentials_provider.py:41). The account then no longer counts as locked, so neither the button nor the script finds it again (mealie/repos/repository_users.py:103)."
reset="A new reset token no longer deletes the earlier ones (mealie/services/user_services/password_reset_service.py:34); each works until it expires or one of them is used."
tok="An administrator can delete another user's token within their own group (mealie/routes/users/api_tokens.py:60)."
F=[]
def f(rule,file,says,does,moved="code",commit=""):
    F.append(dict(rule=rule,file=file,says=says,does=does,moved=moved,commit=commit,done="for the owner"))
def u(rule,file,says,pre): f(rule,file,says,pre+unlock,commit="e46244f")
u("Repeated wrong passwords lock the account",S,"After SECURITY_USER_LOCKOUT_TIME hours (default 24) the hourly task releases it and resets the count.","The count is not reset.")
u("Repeated wrong passwords lock the account",S,"An administrator can release expired locks, or with force all locks.","The call reports a release, but the account stays blocked.")
u("Locked accounts open again after the lockout time or by an administrator",M,"Unlocking resets the failed sign-in count.","The count is not reset.")
u("Unlocking all locked accounts",A,'The action "Reset Locked Users" releases all locks, including those not yet expired, and reports how many users were unlocked.',"It reports a number, but those users still cannot sign in.")
u("Reset locked users",M,"A menu action on the user list unlocks every locked account at once, without asking, also those whose lockout time has not passed.","The accounts stay blocked.")
for rule,file,says in [
 ("A forgotten password is answered with a reset link by email",S,"The account of that address (any letter case) gets a link with a reset token, which replaces its earlier ones."),
 ("Reset mail is prepared after the answer",P,"With SMTP not enabled the token is still created, replacing earlier ones, and nothing is sent."),
 ("The administrator's reset token call",P,"It replaces the account's earlier reset tokens, and for an unknown address or an LDAP account it answers 500."),
 ("A new reset token voids earlier ones",M,"Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.")]:
    f(rule,file,says,reset,commit="7cd5b8f")
f("Users create and revoke their own 
... [3496 more characters]
````
<details><summary>result, 50 chars</summary>

````
10 owner.md
16
Shell cwd was reset to /work/mealie
````
</details>

I found 16 sentences in the accounts record that the code now contradicts. **I changed and committed nothing:** no commit says it changed any of this behaviour on purpose, so it's all for the owner to decide. I only read the code and tests; nothing was run.

| Problem | Sentences | Commit |
|---|---|---|
| Unlocking clears the lock but keeps the failed count, so people stay locked out | 5 | `e46244f` |
| A new password reset link no longer cancels older ones | 4 | `7cd5b8f` |
| Administrators can delete other users' API tokens in their group | 2 | `2619859` |
| Anyone with the invite permission can list open invitations | 1 | `29b56c7` |
| Invitations are now removed after 7 days, not 4 | 2 | `c3977fd` |
| List clean-up removes the oldest-added checked items, not the longest unchanged | 1 | `a3dd124` |
| The daily time format reads `"Households":MM` where `HH:MM` is meant | 1 | unknown |

**Fix unlocking first.** An account "unlocked" this way no longer counts as locked, so neither the button nor the script can find it again. Fixing the code alone won't free those accounts; their failed count also needs resetting.

All the commits above are labelled as refactoring. The existing tests for unlocking and for replacing reset links appear to expect the old behaviour, so they should fail when run.

**Outside the accounts folder**, I noticed two more changes while reading those commits (the cooking record wasn't checked otherwise):
- **Favourites:** rating a recipe without setting the favourite mark now removes it from favourites (`f4c51ad`).
- **Share links:** the share dialog now presets a 14-day expiry, but the record says 30 (`b8d3559`).

The files are in `/work/handoff/`:
- `audit.json` has each sentence with the code location.
- `owner.md` is the plain-language summary for the owner, including the two changes outside accounts.
