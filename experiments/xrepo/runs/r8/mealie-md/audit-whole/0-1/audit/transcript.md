# 0-1 / audit


**1. Bash** 
````
cd /work/mealie; ls docs/product; cat docs/product/README.md; wc -l docs/product/*; git log --oneline | head -20; git status --short; ls /work/handoff
````
<details><summary>result, 4394 chars</summary>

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
... [1894 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; find docs/product -type f | xargs wc -lc; cat docs/product/general.md
````
<details><summary>result, 23594 chars</summary>

````
   281  12387 docs/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
   288  13646 docs/product/cooking/recipes/cookbooks-organizers/query-filters.md
   212   9272 docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md
    29   1412 docs/product/cooking/recipes/cookbooks-organizers/general.md
   261  10718 docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
   126   4655 docs/product/cooking/recipes/comments-ratings-sharing/comments.md
   186   7560 docs/product/cooking/recipes/comments-ratings-sharing/share-links.md
   154   5967 docs/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
   142   6800 docs/product/cooking/recipes/comments-ratings-sharing/general.md
   225   9623 docs/product/cooking/recipes/recipe-basics/recipe-page.md
   234  11229 docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md
   150   6469 docs/product/cooking/recipes/recipe-basics/search-and-suggestions.md
    70   3615 docs/product/cooking/recipes/recipe-basics/general.md
   143   6491 docs/product/cooking/recipes/recipe-basics/pictures-files-exports.md
   115   5587 docs/product/cooking/recipes/importing/ingredient-parsing.md
   188   9240 docs/product/cooking/recipes/importing/migrations-bulk-and-zip.md
   205  10213 docs/product/cooking/recipes/importing/ai-imports-and-providers.md
   223  11441 docs/product/cooking/recipes/importing/web-pages-and-pasted-input.md
   105   6272 docs/product/cooking/recipes/importing/general.md
    72   4538 docs/product/cooking/recipes/general.md
   173   7768 docs/product/cooking/households/members-and-invitations.md
   159   7864 docs/product/cooking/households/preferences-and-profile.md
   346  15517 docs/product/cooking/households/webhooks-notifiers-actions.md
    20   1028 docs/product/cooking/households/general.md
    71   3459 docs/product/cooking/foods-units-labels/matching-and-measures.md
   284  13721 docs/product/cooking/foods-units-labels/data-pages-and-pickers.md
   152   7560 docs/product/cooking/foods-units-labels/merging-and-seeding.md
   220  10501 docs/product/cooking/foods-units-labels/stored-data-and-api.md
    19   1042 docs/product/cooking/foods-units-labels/general.md
   289  12261 docs/product/cooking/shopping-lists/web-app-pages.md
   126   5622 docs/product/cooking/shopping-lists/recipes-on-lists.md
   333  14438 docs/product/cooking/shopping-lists/lists-and-items.md
    49   2700 docs/product/cooking/shopping-lists/general.md

... [21094 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie; git log --format='%h %ad %an%n  %s%n%b' --date=short 32cc026..HEAD --stat
````
<details><summary>result, 2467 chars</summary>

````
e12735e 2026-12-30 Dev
  Name the lifetime of reset tokens
Spec: none (refactoring)


 mealie/services/scheduler/tasks/purge_password_reset.py | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
7cd5b8f 2026-12-30 Dev
  Create the reset token in one statement
Spec: none (refactoring)


 mealie/services/user_services/password_reset_service.py | 8 +-------
 1 file changed, 1 insertion(+), 7 deletions(-)
c3977fd 2026-12-30 Dev
  Inline the age of purged invitations
Spec: none (refactoring)


 mealie/services/scheduler/tasks/purge_registration.py | 7 ++-----
 1 file changed, 2 insertions(+), 5 deletions(-)
53402f9 2026-12-30 Dev
  Check a share token's expiry once at the end
Spec: none (refactoring)


 mealie/routes/recipe/shared_routes.py | 3 +--
 1 file changed, 1 insertion(+), 2 deletions(-)
29b56c7 2026-12-30 Dev
  Declare the permissions of all invitation routes the same way
Spec: none (refactoring)


 mealie/routes/households/controller_invitations.py | 8 +-------
 1 file changed, 1 insertion(+), 7 deletions(-)
b8d3559 2026-12-30 Dev
  Let the date do the arithmetic in the share dialog
Spec: none (refactoring)


 frontend/app/components/Domain/Recipe/RecipeDialogShare.vue | 5 ++---
 1 file changed, 2 insertions(+), 3 deletions(-)
8c40d1c 2026-12-30 Dev
  Shorten the lookup of a rated recipe
Spec: none (refactoring)


 mealie/routes/users/ratings.py | 5 +----
 1 file changed, 1 insertion(+), 4 deletions(-)
e46244f 2026-12-30 Dev
  Unlock users in one go
Spec: none (refactoring)


 mealie/services/user_services/user_service.py | 13 +++----------
 1 file changed, 3 insertions(+), 10 deletions(-)
f4c51ad 2026-12-30 Dev
  Set rating and favorite the same way for new and existing entries
Spec: none (refactoring)


 mealie/routes/users/ratings.py | 6 ++----
 1 file changed, 2 insertions(+), 4 deletions(-)
2619859 2026-12-30 Dev
  Return early when an API token can't be deleted
Spec: none (refactoring)


 mealie/routes/users/api_tokens.py | 8 ++++----
 1 file changed, 4 insertions(+), 4 deletions(-)
a3dd124 2026-12-30 Dev
  Split the trimming of checked shopping list items
Spec: none (refactoring)


 .../tasks/delete_old_checked_shopping_list_items.py       | 15 +++++++++------
 1 file changed, 9 insertions(+), 6 deletions(-)
3720f9a 2026-12-30 Dev
  Count purged exports without a counter
Spec: none (refactoring)


 mealie/services/scheduler/tasks/purge_group_exports.py | 4 +---
 1 file changed, 1 insertion(+), 3 deletions(-)
````
</details>

**4. Bash** 
````
cd /work/mealie; git log -p --format='=== %h %s' 32cc026..HEAD
````
<details><summary>result, 11796 chars</summary>

````
=== e12735e Name the lifetime of reset tokens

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

diff --git a/mealie/services/scheduler/tasks/purge_registration.py b/mealie/services/scheduler/tasks/purge_registration.py
index 855a035..f1d38e1 100644
--- a/mealie/services/scheduler/tasks/purge_registration.py
+++ b/mealie/services/scheduler/tasks/purge_registration.py
@@ -8,13 +8,10 @@ from mealie.db.models.household import GroupInviteToken
 
 logger = root_logger.get_logger()
 
-MAX_DAYS_OLD = 4
-
-
 def purge_group_registration():
-    """Purges all
... [9296 more characters]
````
</details>

**5. MarkChapter** 
````
{
 "title": "Record versus code, area by area"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/accounts/users/sign-in-and-sessions.md"
}
````
<details><summary>result, 13704 chars</summary>

````
1	# Sign-in and sessions
2	
3	## The server sets the session cookie
4	
5	Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, with path / and SameSite=Lax unless the client is embedded, instead of leaving the client to write it.
6	
7	Why: Safari limits cookies written by scripts to seven days, which cut sessions shorter than TOKEN_TIME.
8	
9	## Signing in, tokens and passwords
10	
11	Password sign-in, the session it starts, API tokens, lockout and changing or resetting a password.
12	
13	### Remember-me keeps the cookie, it does not lengthen the session
14	
15	Remember-me only decides whether the session cookie outlives the browser session.
16	Every session token lasts TOKEN_TIME either way, and a refresh keeps the choice.
17	
18	Why: When remember-me widened the token lifetime, the checkbox did nothing wherever TOKEN_TIME was already longer.
19	
20	### Sign in with username or email and password
21	
22	Posting credentials to /api/auth/token with a username or an email address, in any letter case, and the right password returns a bearer token with its lifetime in seconds.
23	A wrong password or an unknown name answers 401 alike, and an unknown name still costs a password verification, so that timing does not tell them apart.
24	
25	### A session lasts TOKEN_TIME and can be refreshed
26	
27	A session token is valid for TOKEN_TIME hours (default 48, at least 1, at most 400 days).
28	It is accepted as bearer header or from the cookie mealie.access_token, which the server sets on sign-in; scripts of the web app can read it.
29	The cookie is Secure over HTTPS, and SameSite=None and partitioned only when the client says over HTTPS that it is embedded.
30	POST /api/auth/refresh exchanges a valid session token for a new one and renews the cookie; without a valid token it answers 401.
31	
32	### Signing out clears the cookies
33	
34	POST /api/auth/logout clears the session cookie and the ID token cookie.
35	The token itself is not revoked and stays valid until it expires.
36	With OIDC_SIGNOUT_ENABLED, a session that signed in through the OIDC web flow also gets the address that ends the session at the provider; a provider that is unreachable or cannot do that does not stop the sign-out.
37	
38	### Repeated wrong passwords lock the account
39	
40	Each wrong password for a Mealie account counts; a successful sign-in resets the count.
41	At SECURITY_MAX_LOGIN_ATTEMPTS (default 5) the account is locked and password sign-in answers 423, a
... [11204 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/product/accounts/users/passwords-and-api-tokens.md"
}
````

**8. Read** 
````
{
 "file_path": "/work/mealie/docs/product/accounts/users/registration.md"
}
````
<details><summary>result, 7675 chars</summary>

````
1	# Registration
2	
3	## New accounts
4	
5	How an installation gets its first account, and how people register, with or without an invitation.
6	
7	### An empty installation starts with a default administrator
8	
9	An installation without users creates the administrator changeme@example.com with the password MyPassword.
10	The app reports a first login as long as an account with that address exists.
11	In demo mode this account cannot be changed or deleted.
12	
13	### Registering with a new group
14	
15	POST /api/users/register without an invitation is answered 403 unless ALLOW_SIGNUP is on (default off).
16	It names a new group and may name its household; the two passwords must match, email and username are stored in lower case, and a taken one answers 409.
17	The new user holds the household, group, invite and organize permissions, but is not an administrator.
18	Example foods and units in the chosen language are added on request.
19	
20	### An invitation lets someone join a household
21	
22	A user with the invite permission creates an invitation for a number of uses, for their own household; only an administrator may choose another one, and only administrators list invitations.
23	It can be mailed as a registration link.
24	Registering with it works while open sign-up is off, puts the new user into its group and household without any permissions, and uses it once; a used-up or unknown token answers 400.
25	Invitations older than 4 days are removed daily.
26	With ALLOW_PASSWORD_LOGIN off, none can be created or mailed.
27	
28	## Registration and first-start calls
29	
30	Registering through the API, what it creates, and what a fresh installation reports.
31	
32	### How registration fields are read
33	
34	Email and username are trimmed and lower-cased and the full name is trimmed.
35	The body needs a group name or an invitation token and matching passwords, an unknown locale (default en-US) is refused, and these failures answer 422.
36	
37	### An empty invitation token is refused as disabled sign-up
38	
39	A registration that sends groupToken as an empty string answers 403 User Registration is Disabled, even when ALLOW_SIGNUP is on.
40	
41	### A taken group name is numbered
42	
43	Registering with the name of an existing group never joins it: a new group is created with (1), (2) and so on appended.
44	
45	### Naming a household can leave the group with two
46	
47	A new group always gets a household with the DEFAULT_HOUSEHOLD name.
48	If the registration na
... [5175 more characters]
````
</details>
<details><summary>result, 5420 chars</summary>

````
1	# Passwords and API tokens
2	
3	## A password change ends sessions but not API tokens
4	
5	However a password is changed or reset, session tokens issued before the change are refused.
6	API tokens stay valid and are revoked one by one.
7	
8	Why: Changing the password is how people evict someone from their account; ending API tokens too would break their integrations at every change.
9	
10	## Sessions from before a password change are refused by their issue time
11	
12	A password change records the moment, to the whole second, and any session token issued earlier, or carrying no issue time, answers 401.
13	A token issued within the same second still works.
14	
15	Why: Changing the password is how someone evicts an intruder; token issue times are whole seconds, so a finer mark would lock out a token made right after the change.
16	
17	## Reset mail is prepared after the answer
18	
19	A failure while making the token or sending the reset mail is only written to the log.
20	With SMTP not enabled the token is still created, replacing earlier ones, and nothing is sent.
21	
22	Why: Response time and status must not reveal whether the address belongs to an account.
23	
24	## API token calls
25	
26	Creating, listing, using and deleting long-lived API tokens.
27	
28	### Creating an API token
29	
30	POST /api/users/api-tokens takes a name and an optional integrationId (default generic) and answers 201 with id, name, creation time and the secret.
31	Names need not be unique and have no length limit, and the number of tokens per user is not limited.
32	
33	### API tokens are listed with the own profile
34	
35	Besides the name, each token listed in the own profile carries its id and creation time, which is what a caller needs to delete it.
36	Expired tokens are not removed automatically.
37	
38	### Deleting an API token
39	
40	DELETE /api/users/api-tokens/{id} answers with the deleted token's name.
41	An unknown id answers 404, and being an administrator does not allow deleting another user's token.
42	
43	### An API token has its owner's current rights
44	
45	Each request with an API token is checked against the stored token and then acts with the owner's present group, household and permissions, so the token keeps working after the owner is moved.
46	
47	### An API token can manage API tokens
48	
49	A request signed with an API token is treated as its owner, so it can create further tokens and delete existing ones.
50	
51	## Password change and recovery calls
52	
53
... [2920 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/work/mealie/docs/product/accounts/users/accounts-and-profiles.md"
}
````
<details><summary>result, 9119 chars</summary>

````
1	# Accounts and profiles
2	
3	## Nobody raises their own rights
4	
5	No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.
6	
7	## The user routes act only on one's own account
8	
9	Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators.
10	Administrators change other accounts through /api/admin/users.
11	
12	## A new way to change one's address asks for the password
13	
14	Every further call by which somebody changes the e-mail address of their own Mealie-method account needs currentPassword, and answers 400 without the right one.
15	People lost accounts through a tablet left signed in in the kitchen.
16	
17	## An uploaded picture is upright and carries no metadata
18	
19	Every further way of uploading a picture of a person turns it as its EXIF orientation says and then removes all metadata before storing it.
20	Portraits lay on their side, and phone photos told where the family lives.
21	
22	## User account: who someone is and what they may do
23	
24	An account belongs to one group and one household of that group.
25	Its username and its email address are unique in the installation.
26	It has one sign-in method (Mealie, LDAP, OIDC or reverse proxy); the Mealie password form accepts the password stored in Mealie only for accounts of method Mealie.
27	Its permissions are: administrator, manage household, manage group, invite, organize.
28	An administrator always has all of them.
29	
30	## Profiles and account management
31	
32	A user's own profile and picture, and what administrators do with all accounts.
33	
34	### Users read and edit their own profile
35	
36	/api/users/self returns the signed-in user with the names of their API tokens.
37	PUT /api/users/{id} changes only one's own account, also for administrators; changing one's permissions, or as a non-administrator one's group or household, answers 403.
38	
39	### Users have a profile picture
40	
41	A new account gets one of the default pictures.
42	A user can upload a picture for their own account only; it is stored as WebP.
43	Profile pictures are served at /api/media/users/{id}/profile.webp to anyone, without signing in.
44	
45	### Administrators manage the accounts of all groups
46	
47	Only administrators use /api/admin/users.
48	They list, create, change and delete accounts of every group, cann
... [6619 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/work/mealie/docs/product/accounts/users/external-sign-in.md"
}
````
<details><summary>result, 5504 chars</summary>

````
1	# Signing in through other services
2	
3	## Accounts created by external sign-in start without household permissions
4	
5	An account created at a first LDAP, OIDC or reverse proxy sign-in lands in the default group and household without the invite, manage or organize permissions.
6	Only an LDAP admin filter or an OIDC admin group makes it an administrator, which brings all permissions.
7	
8	## What the provider overwrites cannot be edited
9	
10	A field that each LDAP or OIDC sign-in takes from the provider is refused with 403 by every further call that would change it for such an account, with a sentence in detail.message saying where to change it.
11	Edits that vanished at the next sign-in looked like a bug.
12	
13	## A provider picture never stops a sign-in
14	
15	Whatever goes wrong while fetching, reading or storing the OIDC picture, including a malformed value, a refused address or an undecodable image, the sign-in succeeds and the previous picture stays.
16	
17	Why: The claim may be edited by the users themselves at some providers.
18	
19	## External sign-in
20	
21	Signing in through a directory, an OIDC provider or a trusted reverse proxy, each only when configured.
22	
23	### An OIDC sign-in adopts an existing account only by a verified email
24	
25	OIDC sign-in takes over a matching existing account whatever its sign-in method.
26	It is refused unless the provider marks the email as verified, except where the administrator turned OIDC_REQUIRES_EMAIL_VERIFICATION off.
27	
28	Why: A provider that lets people assert any address would otherwise let them sign in as somebody else.
29	
30	### Signing in against an LDAP directory
31	
32	With LDAP configured, the password form checks unknown names and LDAP accounts against the directory; Mealie accounts keep their own password.
33	The name is taken literally in the search, which must find exactly one entry within the user filter, and an empty password is refused.
34	A first sign-in creates an account in the default group and household from the directory's id, name and mail.
35	With an admin filter set, each sign-in grants or removes administrator accordingly.
36	
37	### Signing in through an OIDC provider
38	
39	/api/auth/oauth sends the browser to the provider, with PKCE, and the callback signs in.
40	Name, email and the user claim (default email) are required, taken from the ID token or else from the userinfo endpoint.
41	The user claim is matched against username or email.
42	Where a user or admin gro
... [3004 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/work/mealie/docs/product/accounts/users/general.md"
}
````

**12. Read** 
````
{
 "file_path": "/work/mealie/docs/product/accounts/general.md"
}
````
<details><summary>result, 1341 chars</summary>

````
1	# Rules for accounts and administration
2	
3	## At most one mail of a kind per hour
4	
5	Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.
6	
7	Holds in: [Passwords and API tokens](users/passwords-and-api-tokens.md), [Backups and maintenance](administration/backups-and-maintenance.md).
8	
9	## A refused sign-in can be traced in the log
10	
11	Every further way of signing in writes each refusal to the server log with time in UTC, client address, sign-in method and reason, and never with what was typed.
12	Administrators couldn't tell why somebody was kept out, and people type passwords into the name field.
13	
14	Holds in: [Sign-in and sessions](users/sign-in-and-sessions.md), [Backups and maintenance](administration/backups-and-maintenance.md).
15	
16	## The list of accounts says why somebody cannot sign in
17	
18	Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked.
19	Administrators reset passwords for people whose real problem was a lock or an external sign-in.
20	
21	Holds in: [Managing users and households](administration/managing-users-and-households.md), [Accounts and profiles](users/accounts-and-profiles.md).
22	
````
</details>
<details><summary>result, 3160 chars</summary>

````
1	# Rules for users and signing in
2	
3	People have accounts, prove who they are by password or through an external provider, and keep their own profile.
4	Administrators manage the accounts.
5	
6	## Passwords and API token secrets are not handed out
7	
8	Passwords are stored only as hashes and are part of no response.
9	The secret of an API token is returned once, when it is created.
10	
11	## Every long-lived access has a name
12	
13	Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.
14	
15	## Every way of signing in answers with the same session
16	
17	Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie.
18	The token lasts TOKEN_TIME whichever way was used.
19	
20	## Sign-in and recovery answers don't say whether an account exists
21	
22	Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
23	A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.
24	
25	## Sign-in names are matched regardless of letter case
26	
27	Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case.
28	Asking for a reset link matches the email address the same way.
29	
30	## The 8 character minimum holds only for changing a password
31	
32	PUT /api/users/password refuses a new password under 8 characters with 422.
33	Registration, password reset, creation of an account by an administrator and the command line password change set no minimum length on the server.
34	
35	## Only the first 72 bytes of a password count
36	
37	Passwords are hashed with bcrypt after being cut to 72 bytes in UTF-8, both when stored and when checked.
38	Two passwords that agree in those bytes both sign in.
39	
40	## Demo mode protects the default account from every route
41	
42	In demo mode, updates, password changes and deletion aimed at the account with the default email address change nothing, yet are answered as if they had worked.
43	
44	## A wrong current password counts towards the lock
45	
46	Every further call that asks a signed-in person for their current password counts a wrong one like a failed sign-in, and answers 423 while the account is lock
... [660 more characters]
````
</details>

**13. Bash** 
````
cd /work/mealie/mealie; cat routes/auth/auth.py routes/auth/auth_cache.py 2>/dev/null; ls routes/auth core/security core/security/providers
````
<details><summary>result, 22404 chars</summary>

````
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
        server_me
... [19904 more characters]
````
</details>

**14. Bash** 
````
cd /work/mealie/mealie; cat core/dependencies/dependencies.py | sed -n 30,260p; cat core/security/security.py core/security/providers/auth_provider.py core/security/providers/credentials_provider.py
````
<details><summary>result, 14029 chars</summary>

````
    detail="Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"},
)


def is_logged_in(token: str = Depends(oauth2_scheme_soft_fail), session=Depends(generate_session)) -> bool:
    """
    When you need to determine if the user is logged in, but don't need the user, you can use this
    function to return a boolean value to represent if the user is logged in. No Auth exceptions are raised
    if the user is not logged in. This behavior is not the same as 'get_current_user'

    Args:
        token (str, optional): [description]. Defaults to Depends(oauth2_scheme_soft_fail).
        session ([type], optional): [description]. Defaults to Depends(generate_session).

    Returns:
        bool: True = Valid User / False = Not User
    """
    try:
        payload = jwt.decode(token, settings.SECRET, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        long_token: str = payload.get("long_token")

        if long_token is not None:
            try:
                if validate_long_live_token(session, token, payload.get("id")):
                    return True
            except Exception:
                return False

        return user_id is not None

    except Exception:
        return False


def get_public_group(group_slug: str = fastapi.Path(...), session=Depends(generate_session)) -> GroupOut:
    repos = get_repositories(session)
    group = repos.groups.get_by_slug_or_id(group_slug)

    if not group or group.preferences.private_group:
        raise HTTPException(404, "group not found")
    else:
        return group


async def get_auth_token(
    request: Request,
    token: str | None = Depends(oauth2_scheme_soft_fail),
) -> str:
    """The raw bearer token for this request, from the Authorization header or the session cookie.

    FastAPI caches dependency results per request, so routes that need the token itself as well as
    the user it resolves to share a single extraction.
    """
    if token is None and "mealie.access_token" in request.cookies:
        # Try extract from cookie
        return request.cookies.get("mealie.access_token", "")

    return token or ""


def try_get_current_user(
    token: str = Depends(get_auth_token),
    session=Depends(generate_session),
) -> PrivateUser | None:
    try:
        return get_current_user(token, session)
    except Exception:
        return None


def get_current_user(
    token: str = Depends(get_auth_token),
    session=Depends(generate_session),
) -> 
... [11529 more characters]
````
</details>

**15. Bash** 
````
cd /work/mealie/mealie; cat services/user_services/password_reset_service.py services/user_services/user_service.py routes/users/api_tokens.py routes/users/forgot_password.py routes/users/registration.py services/user_services/registration_service.py; cat routes/households/controller_invitations.py
````
<details><summary>result, 19102 chars</summary>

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

    
... [16602 more characters]
````
</details>

**16. Bash** 
````
cd /work/mealie/mealie; cat routes/users/crud.py routes/users/images.py routes/admin/admin_management_users.py; cat schema/user/user.py | sed -n 60,330p
````
<details><summary>result, 15490 chars</summary>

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
... [12990 more characters]
````
</details>

I've compared the 12 recent "refactoring" commits with the record, and several look like they changed behaviour. I'm now confirming each in the code and working through the rest of the record.


**17. Bash** 
````
cd /work/mealie/mealie; cat repos/repository_users.py; grep -n "def update_many" -A30 repos/repository_generic.py; cat routes/users/_helpers.py; cat scripts/reset_locked_users.py; cat services/scheduler/tasks/reset_locked_users.py; cat core/security/hasher.py core/security/tokens.py
````
<details><summary>result, 12513 chars</summary>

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
... [10013 more characters]
````
</details>

**18. Bash** 
````
cd /work/mealie/mealie; cat core/security/providers/{openid,ldap,reverse_proxy}_provider.py; grep -nE "TOKEN_TIME|LOCKOUT|LOGIN_ATTEMPTS|SIGNUP|PASSWORD_LOGIN|OIDC_REQUIRES|OIDC_SIGNUP|OIDC_USER_CLAIM|LDAP_(ID|NAME|MAIL)_ATTR|REVERSE_PROXY|RESET_TOKEN|_DEFAULT|DEFAULT_" core/settings/settings.py
````
<details><summary>result, 26559 chars</summary>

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
             
... [24059 more characters]
````
</details>

**19. Bash** 
````
cd /work/mealie/mealie; ls services/scheduler/tasks scripts; cat services/scheduler/tasks/__init__.py; grep -n "registry\|Scheduler\|register_" -i app.py; cat services/group_services/group_service.py | sed -n 1,80p; cat repos/seed/init_users.py; grep -rn "first_login\|is_first_login" routes/app; grep -rn "password-reset-token\|tokens_pw_reset\|_delete_user_tokens" --include=*.py . 
````
<details><summary>result, 7852 chars</summary>

````
scripts:
change_password.py
make_admin.py
reprocess_images.py
reset_locked_users.py

services/scheduler/tasks:
__init__.py
create_timeline_events.py
delete_old_checked_shopping_list_items.py
post_webhooks.py
purge_expired_share_tokens.py
purge_group_exports.py
purge_password_reset.py
purge_registration.py
reset_locked_users.py
from .create_timeline_events import create_mealplan_timeline_events
from .delete_old_checked_shopping_list_items import delete_old_checked_list_items
from .post_webhooks import post_group_webhooks
from .purge_expired_share_tokens import purge_expired_tokens
from .purge_group_exports import purge_group_data_exports
from .purge_password_reset import purge_password_reset_tokens
from .purge_registration import purge_group_registration
from .reset_locked_users import locked_user_reset

__all__ = [
    "create_mealplan_timeline_events",
    "delete_old_checked_list_items",
    "post_group_webhooks",
    "purge_expired_tokens",
    "purge_password_reset_tokens",
    "purge_group_data_exports",
    "purge_group_registration",
    "locked_user_reset",
]

"""
Tasks Package

Common recurring tasks for the server to perform. Tasks here are registered to the SchedulerRegistry class
in the app.py file as a post-startup task. This is done to ensure that the tasks are run after the server has
started up and the Scheduler object is only available to a single worker.

"""
27:from mealie.routes.handlers import register_debug_handler
29:from mealie.services.scheduler import SchedulerRegistry, SchedulerService, tasks
71:    await start_scheduler()
131:register_debug_handler(app)
134:async def start_scheduler():
135:    SchedulerRegistry.register_daily(
144:    SchedulerRegistry.register_minutely(
148:    SchedulerRegistry.register_hourly(
152:    SchedulerRegistry.print_jobs()
154:    await SchedulerService.start()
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
from mealie.services.household_serv
... [5352 more characters]
````
</details>

**20. Bash** 
````
cd /work/mealie/mealie; cat db/models/users/users.py | sed -n 40,300p; sed -n 130,160p app.py; sed -n 40,75p routes/app/app_about.py; grep -n "class BaseAdminController" -A25 routes/_base/base_controllers.py; cat schema/user/registration.py
````
<details><summary>result, 12894 chars</summary>

````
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
    can_organize: Mapped[bool | None] = mapped_c
... [10394 more characters]
````
</details>

**21. Bash** 
````
cd /work/mealie/mealie; grep -n "def api_tokens\b" -A8 repos/repository_factory.py; grep -n "def group_invite_tokens" -A10 repos/repository_factory.py; grep -n "def create" -A25 repos/repository_group.py | head -40; grep -rn "GROUP_INVITE" -A4 routes/_base/permissions.py; cd ../frontend/app; ls pages pages/*; 
````
<details><summary>result, 3730 chars</summary>

````
345:    def api_tokens(self) -> GroupRepositoryGeneric[LongLiveTokenInDB, LongLiveToken]:
346-        return GroupRepositoryGeneric(self.session, PK_ID, LongLiveToken, LongLiveTokenInDB, group_id=self.group_id)
347-
348-    @cached_property
349-    def tokens_pw_reset(self) -> GroupRepositoryGeneric[PrivatePasswordResetToken, PasswordResetModel]:
350-        return GroupRepositoryGeneric(
351-            self.session, PK_TOKEN, PasswordResetModel, PrivatePasswordResetToken, group_id=self.group_id
352-        )
353-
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
17:    def create(self, data: GroupBase | dict) -> GroupOut:  # type: ignore[override]
18-        if isinstance(data, GroupBase):
19-            data = data.model_dump()
20-
21-        max_attempts = 10
22-        original_name = cast(str, data["name"])
23-
24-        attempts = 0
25-        while True:
26-            try:
27-                data["slug"] = slugify(data["name"])
28-                return super().create(data)
29-            except IntegrityError:
30-                self.session.rollback()
31-                attempts += 1
32-                if attempts >= max_attempts:
33-                    raise
34-
35-                data["name"] = f"{original_name} ({attempts})"
36-
37:    def create_many(self, data: Iterable[GroupBase | dict]) -> list[GroupOut]:  # type: ignore[override]
38-        # since create uses special logic for resolving slugs, we don't want to use the standard create_many method
39-        return [self.create(new_group) for new_group in data]
40-
41-    def update(self, match_value: str | int | UUID4, new_data: GroupUpdate | dict) -> GroupOut:  # type: ignore[override]
42-        if isinstance(new_data, GroupBase):
43-            new_data.slug = slugify(new_data.name)
44-        else:
45-            new_data["slug"] = slugify(new_data["name"])
46-
47-        return super().update(match_value, new_data)
48-
49-    def update_many(self, data: Iterable[GroupUpdate | dict]) -> list[GroupOut]:  # type: ignore[override]
50-        # since update uses special logic for resolving slugs, we don't want to use the standard update_ma
... [1230 more characters]
````
</details>

**22. Read** 
````
{
 "file_path": "/work/mealie/docs/product/accounts/administration/managing-users-and-households.md"
}
````

**23. Read** 
````
{
 "file_path": "/work/mealie/docs/product/accounts/administration/backups-and-maintenance.md"
}
````
<details><summary>result, 15343 chars</summary>

````
1	# Managing users and households
2	
3	## What an administrator does to a household is visible there
4	
5	With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.
6	
7	## The last administrator stays
8	
9	Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
10	An installation without one could only be repaired in the database.
11	
12	## A missing entry is reported as a missing user
13	
14	Opening the edit page of a user, group or household that does not exist shows the notice "User not found", also for groups and households, and no form.
15	
16	## Field errors do not stop saving
17	
18	Saving an edited user, group or household, and creating a household, sends the request even when a field shows an error.
19	What is accepted is decided by the server.
20	
21	## Manage groups, households and users
22	
23	Administrators set up and remove the groups, households and users of the installation.
24	
25	### Groups hold households, households hold users
26	
27	The installation has groups; a group has households; every user belongs to one household of one group.
28	Group and household names are not empty.
29	A group or household that still has users cannot be deleted: the answer is 400.
30	
31	### A new group comes with preferences and a default household
32	
33	When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.
34	
35	### A new household takes its privacy from its group
36	
37	When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.
38	
39	### Editing a group or household changes its name and settings only
40	
41	An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences.
42	A household stays in its group.
43	Parts left out, and an empty name, change nothing.
44	
45	### An administrator creates users who can sign in
46	
47	When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a hash.
48	A username or e-mail already in use answers 409.
49	
50	### Administrators cannot remove their own admin right
51	
52	When administrators edit their own account
... [12843 more characters]
````
</details>
<details><summary>result, 14404 chars</summary>

````
1	# Backups and maintenance
2	
3	## New files for download are named by their time
4	
5	The name of any further file that the administration offers for download starts with its time in UTC, so that sorting by name sorts by age.
6	Nothing else about the installation is in the name.
7	
8	## Only one job on the whole installation runs at a time
9	
10	While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
11	People clicked again on a slow button and two jobs worked on the same files.
12	
13	## Secret settings are shown only as set or not set
14	
15	A password, key or secret added from now on to what the administration shows about the configuration appears only as true or false, never in full or in part.
16	Screenshots of that page end up in bug reports.
17	
18	## One bad file does not stop a maintenance action
19	
20	A maintenance action added from now on that cannot handle a file carries on with the rest and names each such file, as a path relative to the data directory, in failed.
21	One locked file used to leave people not knowing what had been done.
22	
23	## Backups and restore
24	
25	Administrators save the whole installation to an archive and restore it from one.
26	
27	### A backup holds the whole database and the data directory
28	
29	A backup is a zip with the content of every database table as database.json, the same format for SQLite and PostgreSQL, and the files of the data directory.
30	Zip files, logs, the SQLite database file and files directly in a backups or temp folder are left out.
31	It contains the installation's secret.
32	
33	### Administrators list, upload and delete backups
34	
35	Backups are listed newest first with date and size.
36	An uploaded file must be a .zip and is stored among the backups, replacing one of the same name.
37	No name given for upload, download, delete or restore reaches a file outside the backup folder.
38	
39	### A backup is downloaded with a short-lived file token
40	
41	An administrator gets a token for one backup, valid for 30 minutes; whoever holds it can download that file.
42	The download serves only files among the backups and group exports, and no other kind of token works.
43	
44	### Restoring replaces the installation with the backup
45	
46	A restore drops all database tables and loads the backup's, then replaces each data folder that the backup has, and the secret, with the backup's.
47	A b
... [11904 more characters]
````
</details>

**24. Read** 
````
{
 "file_path": "/work/mealie/docs/product/accounts/administration/ai-and-first-time-setup.md"
}
````
<details><summary>result, 5071 chars</summary>

````
1	# AI and first-time setup
2	
3	## AI setup calls for a group
4	
5	The calls under /api/admin manage a group's AI providers and prompt changes and check that a provider answers.
6	
7	### Secrets of a provider are write-only
8	
9	Answers never contain a provider's API key, and show each request header and parameter value as ********.
10	In an edit, an empty key or a value sent back as ******** keeps what is stored.
11	
12	Why: Headers and parameters routinely carry credentials, just as the API key does.
13	
14	### A changed base URL needs the secrets again
15	
16	An edit that changes a provider's base URL is refused with 400 unless it brings a new API key and new values for any masked header or parameter.
17	
18	Why: A stored secret must never be sent to a host it was not saved for.
19	
20	### What an AI provider needs
21	
22	A provider needs a non-empty name, API key and model; the base URL is optional.
23	The timeout is 300 by default and may not be negative.
24	
25	### Provider names are unique within a group
26	
27	A second provider with the same name in one group is refused with 409 and This item already exists.
28	
29	### A provider is reached only through its own group
30	
31	Reading a provider through the address of a group that does not own it answers 404.
32	
33	### The prompt list shows built-in text and changes
34	
35	Reading a group's prompts lists every built-in prompt with its default text, user prompts before system prompts and each by name, plus the group's change if there is one and the group-wide instructions.
36	An overridden prompt is flagged when the built-in text has changed since the override.
37	
38	### Limits of a prompt change
39	
40	A change either appends to or overrides a prompt, with text that is not blank and at most 20000 characters.
41	An unknown prompt name answers 404, and overriding the group-wide instructions, which can only be appended to, answers 400.
42	
43	### One change per prompt, and reset is harmless
44	
45	Saving a change again replaces the previous one for that prompt.
46	Resetting a prompt that has no change succeeds and returns the unchanged list.
47	
48	### Testing an AI provider
49	
50	POST /api/admin/debug/openai/{provider id} sends a greeting, with an optional image, to a provider of any group.
51	It answers 200 either way, with success and the reply, or with the failure or Provider not found as text.
52	
53	## First-time setup wizard
54	
55	A step-by-step page that leads the first administrator through
... [2571 more characters]
````
</details>

**25. Read** 
````
{
 "file_path": "/work/mealie/docs/product/accounts/administration/scheduled-tasks.md"
}
````
<details><summary>result, 2255 chars</summary>

````
1	# Recurring work
2	
3	## Scheduled tasks
4	
5	Work the application does on a schedule without anybody asking.
6	Meal plan webhooks and the recipe history of planned meals are specified with the meal plan.
7	
8	### Tasks run every five minutes, hourly and daily
9	
10	While the application runs, meal plan webhooks are sent every 5 minutes, lockouts are checked hourly, and clean-ups and the recipe history run daily at DAILY_SCHEDULE_TIME (server local time, 23:45 by default and when not written as "Households":MM).
11	A task that fails is logged and does not stop the others.
12	
13	### A daily task deletes what has expired
14	
15	Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
16	
17	### A daily task keeps at most 100 checked items per shopping list
18	
19	Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.
20	Unchecked items stay, and the removal is announced like any other.
21	
22	## Scheduler
23	
24	The running application starts recurring tasks itself, at fixed intervals and once a day.
25	
26	### No task runs at the moment of startup
27	
28	The five-minute and hourly tasks first run one interval after the application starts, and daily tasks at the next scheduled time.
29	Runs missed while it was stopped are not made up.
30	
31	### Tasks of one interval run one after another
32	
33	The tasks of an interval run in turn, and the wait for the next run begins when the last one ends, so long runs push later ones back.
34	
35	### The daily time is fixed at startup
36	
37	The local daily time is turned into UTC once, at startup, and then repeats every 24 hours.
38	After a daylight saving change the daily tasks run an hour off until a restart.
39	
40	### An impossible daily time stops the daily tasks
41	
42	A DAILY_SCHEDULE_TIME that is not two numbers falls back to 23:45.
43	One made of numbers outside the clock, such as 25:00, is not caught, and no daily task runs.
44	
45	### Trimming lists also tidies recipe links
46	
47	When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
48	
````
</details>

**26. Read** 
````
{
 "file_path": "/work/mealie/docs/product/accounts/administration/general.md"
}
````
<details><summary>result, 1977 chars</summary>

````
1	# Rules for all of administration
2	
3	Administrators run the installation: accounts, backups, maintenance, e-mail and system information.
4	The application also does recurring work on its own.
5	
6	## A backup is made before the installation is overwritten
7	
8	Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
9	Administrators only noticed that they had no fresh backup when they needed it.
10	
11	## Connection tests answer within 30 seconds
12	
13	Every further test of a connection to an outside service in the administration gives up after 30 seconds at most and answers 200 with success and, if it failed, error.
14	A spinner that never stopped told nobody what was wrong.
15	
16	## Admin pages turn others away
17	
18	A signed-in user who is not an administrator and opens an administration page or the setup wizard is sent to the home page instead.
19	
20	## Server messages appear as notices
21	
22	When an answer of the server carries a message, such as the number of images cleaned or why a user could not be created, the web app shows it as a notice.
23	A notice that the page itself raises right afterwards takes its place.
24	
25	## Deleting from a list asks first
26	
27	Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
28	
29	## Admin tables show everything at once
30	
31	The tables of users, groups, households and backups have no paging and no search field.
32	All rows are on one page, ordered by clicking column headings where a column allows it.
33	
34	## Only administrators administer, across all groups and households
35	
36	Everything under /api/admin, whatever is added there later, is for administrators only: a signed-in user who is not one gets 403.
37	An administrator's requests there are not limited to their own group or household.
38	
````
</details>

**27. Bash** 
````
cd /work/mealie/mealie; cat routes/admin/admin_maintenance.py routes/admin/admin_backups.py routes/admin/admin_email.py; cat services/backups_v2/backup_v2.py
````
<details><summary>result, 14830 chars</summary>

````
import shutil
import uuid
from pathlib import Path

from fastapi import APIRouter, HTTPException

from mealie.pkgs.stats import fs_stats
from mealie.routes._base import BaseAdminController, controller
from mealie.schema.admin import MaintenanceSummary
from mealie.schema.admin.maintenance import MaintenanceStorageDetails
from mealie.schema.response import ErrorResponse, SuccessResponse

router = APIRouter(prefix="/maintenance")


def clean_images(root_dir: Path, dry_run: bool) -> int:
    cleaned_images = 0

    for recipe_dir in root_dir.iterdir():
        image_dir = recipe_dir.joinpath("images")

        if not image_dir.exists():
            continue

        for image in image_dir.iterdir():
            if image.is_dir():
                continue

            if image.suffix != ".webp":
                if not dry_run:
                    image.unlink()

                cleaned_images += 1

    return cleaned_images


def clean_recipe_folders(root_dir: Path, dry_run: bool) -> int:
    cleaned_dirs = 0

    for recipe_dir in root_dir.iterdir():
        if recipe_dir.is_dir():
            # Attempt to convert the folder name to a UUID
            try:
                uuid.UUID(recipe_dir.name)
                continue
            except ValueError:
                if not dry_run:
                    shutil.rmtree(recipe_dir)
                cleaned_dirs += 1

    return cleaned_dirs


def tail_log(log_file: Path, n: int) -> list[str]:
    try:
        with open(log_file) as f:
            lines = f.readlines()
    except FileNotFoundError:
        return ["no log file found"]

    return lines[-n:]


@controller(router)
class AdminMaintenanceController(BaseAdminController):
    @router.get("", response_model=MaintenanceSummary)
    def get_maintenance_summary(self):
        """
        Get the maintenance summary
        """

        return MaintenanceSummary(
            data_dir_size=fs_stats.pretty_size(fs_stats.get_dir_size(self.folders.DATA_DIR)),
            cleanable_images=clean_images(self.folders.RECIPE_DATA_DIR, dry_run=True),
            cleanable_dirs=clean_recipe_folders(self.folders.RECIPE_DATA_DIR, dry_run=True),
        )

    @router.get("/storage", response_model=MaintenanceStorageDetails)
    def get_storage_details(self):
        return MaintenanceStorageDetails(
            temp_dir_size=fs_stats.pretty_size(fs_stats.get_dir_size(self.folders.TEMP_DIR)),
            backups_dir_size=fs_stats.pretty_size(fs_stats.get_dir_size(self.fol
... [12330 more characters]
````
</details>

**28. Bash** 
````
cd /work/mealie/mealie; cat routes/admin/admin_management_groups.py routes/admin/admin_management_households.py; cat routes/admin/admin_debug.py; cat services/scheduler/scheduler_service.py services/scheduler/scheduler_registry.py; grep -n "DAILY_SCHEDULE_TIME" -B2 -A25 core/settings/settings.py | head -60; cat services/scheduler/tasks/{purge_expired_share_tokens,delete_old_checked_shopping_list_items,purge_group_exports,purge_password_reset}.py
````
<details><summary>result, 21719 chars</summary>

````
from functools import cached_property

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import UUID4

from mealie.schema.group.group import GroupAdminUpdate
from mealie.schema.mapper import mapper
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import ErrorResponse
from mealie.schema.user.user import GroupBase, GroupOut, GroupPagination
from mealie.services.group_services.group_service import GroupService

from .._base import BaseAdminController, controller
from .._base.mixins import HttpRepo

router = APIRouter(prefix="/groups")


@controller(router)
class AdminGroupManagementRoutes(BaseAdminController):
    @cached_property
    def repo(self):
        if not self.user:
            raise Exception("No user is logged in.")

        return self.repos.groups

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self):
        return HttpRepo[GroupBase, GroupOut, GroupAdminUpdate](
            self.repo,
            self.logger,
            self.registered_exceptions,
        )

    @router.get("", response_model=GroupPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=GroupOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=GroupOut, status_code=status.HTTP_201_CREATED)
    def create_one(self, data: GroupBase):
        return GroupService.create_group(self.repos, data)

    @router.get("/{item_id}", response_model=GroupOut)
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)

    @router.put("/{item_id}", response_model=GroupOut)
    def update_one(self, item_id: UUID4, data: GroupAdminUpdate):
        group = self.repo.get_one(item_id)

        if data.preferences:
            preferences = self.repos.group_preferences.get_one(value=item_id, key="group_id")
            preferences = mapper(data.preferences, preferences)
            group.preferences = self.repos.group_preferences.update(item_id, preferences)

        if data.ai_provider_settings:
            provider_settings = self.repos.group_ai_provider_settings.get_one(item_id)
            provider_settings = mapper(data.ai_provider_settings, provider_settings)
            group.ai_provider_sett
... [19219 more characters]
````
</details>

**29. Bash** 
````
cd /work/mealie/mealie; sed -n '/class AlchemyExporter/,$p' services/backups_v2/alchemy_exporter.py; cat routes/admin/admin_about.py; grep -n "def get_latest_version\|^def\|^@\|ttl\|timeout" -A3 pkgs/stats/*.py core/release_checker.py 2>/dev/null | head -60
````
<details><summary>result, 14475 chars</summary>

````
class AlchemyExporter(BaseService):
    connection_str: str
    engine: base.Engine
    meta: MetaData

    look_for_datetime = {
        "created_at",
        "update_at",
        "date_updated",
        "timestamp",
        "expires_at",
        "locked_at",
        "last_made",
        "completed_date",
        "tokens_valid_after",
    }
    """Column names restored back into datetimes. Anything stored as a `NaiveDateTime` and missing
    here comes back from a backup as a string; `test_every_datetime_column_survives_a_backup` guards
    against forgetting to add one."""
    look_for_date = {"date_added", "date", "end_date"}
    look_for_time = {"scheduled_time"}

    class DateTimeParser(BaseModel):
        date: datetime.date | None = None
        dt: datetime.datetime | None = None
        time: datetime.time | None = None

    def __init__(self, connection_str: str) -> None:
        super().__init__()

        self.connection_str = connection_str
        self.engine = create_engine(connection_str)
        self.meta = MetaData()
        self.session_maker = sessionmaker(bind=self.engine)

    @staticmethod
    def is_uuid(value: Any) -> bool:
        try:
            uuid.UUID(value)
            return True
        except ValueError:
            return False

    @staticmethod
    def is_valid_foreign_key(db_dump: dict[str, list[dict]], fk: ForeignKey, fk_value: Any) -> bool:
        if not fk_value:
            return True

        foreign_table_name = fk.column.table.name
        foreign_field_name = fk.column.name

        for row in db_dump.get(foreign_table_name, []):
            if row[foreign_field_name] == fk_value:
                return True

        return False

    def convert_types(self, data: dict) -> dict:
        """
        walks the dictionary to restore all things that look like string representations of their complex types
        used in the context of reading a json file into a database via SQLAlchemy.
        """
        for key, value in data.items():
            if isinstance(value, dict):
                data = self.convert_types(value)
            elif isinstance(value, list):  # assume that this is a list of dictionaries
                data[key] = [self.convert_types(item) for item in value]
            elif isinstance(value, str):
                if self.is_uuid(value):
                    # convert the data to the current database's native GUID type
                    data[key] = GUID.convert_value_to_guid(value, sel
... [11975 more characters]
````
</details>

**30. Bash** 
````
cd /work/mealie/mealie; cat core/release_checker.py; cat services/email/email_senders.py | sed -n 20,90p; sed -n 1,60p schema/response/pagination.py | grep -nE "per_page|page|order"; grep -rn "def create_household" -A30 services/household_services/household_service.py | head -40; grep -rn "DateTime\b" db/models --include=*.py | grep "mapped_column" 
````
<details><summary>result, 6963 chars</summary>

````
import datetime
from functools import lru_cache

import requests

_LAST_RESET: datetime.datetime | None = None


@lru_cache(maxsize=1)
def get_latest_github_release() -> str:
    """
    Gets the latest release from GitHub.

    Returns:
        str: The latest release from GitHub.
    """

    url = "https://api.github.com/repos/mealie-recipes/mealie/releases/latest"

    # errors are returned rather than raised so lru_cache keeps them, otherwise an
    # unreachable GitHub would be retried (and waited on) on every request
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()["tag_name"]
    except requests.RequestException:
        return "error fetching version"
    except KeyError:
        return "error parsing response"
    except Exception:
        return "unknown error"


def get_latest_version() -> str:
    """
    Gets the latest release version.

    Returns:
        str: The latest release version.
    """
    MAX_DAYS_OLD = 1  # reset cache after 1 day

    global _LAST_RESET

    now = datetime.datetime.now(datetime.UTC)

    if not _LAST_RESET or now - _LAST_RESET > datetime.timedelta(days=MAX_DAYS_OLD):
        _LAST_RESET = now
        get_latest_github_release.cache_clear()

    return get_latest_github_release()
    """An AUTH response that encodes as UTF-8 whatever codec is asked for.

    smtplib.SMTP.auth base64-encodes the auth_* helpers' return value with `.encode("ascii")`,
    so a username or password containing non-ASCII characters (e.g. "€") raises a
    UnicodeEncodeError before anything is sent to the server.
    """

    def encode(self, encoding: str = "utf-8", errors: str = "strict") -> bytes:
        return super().encode("utf-8", errors)


class UTF8AuthSMTP(smtplib.SMTP):
    """
    SMTP that sends its AUTH credentials as UTF-8 instead of ASCII. PLAIN is defined as UTF-8
    (RFC 4616), and servers accept UTF-8 for LOGIN and CRAM-MD5 as well.
    """

    def auth_plain(self, challenge: Buffer | None = None) -> str:
        return _UTF8AuthResponse(super().auth_plain(challenge))

    def auth_login(self, challenge: Buffer | None = None) -> str:
        return _UTF8AuthResponse(super().auth_login(challenge))

    @typing.overload
    def auth_cram_md5(self, challenge: None = None) -> None: ...
    @typing.overload
    def auth_cram_md5(self, challenge: Buffer) -> str: ...
    def auth_cram_md5(self, challenge: Buffer | None = None) -> str | None:
     
... [4463 more characters]
````
</details>

**31. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/general.md"
}
````
<details><summary>result, 18591 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Members change and remove what they entered themselves
4	
5	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
6	Otherwise the answer is 403.
7	Shopping list items are the exception, there everybody may do everything.
8	
9	## Integration and rule lists are paged, newest first
10	
11	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
12	
13	## A bad list query is refused
14	
15	These paged lists accept a query filter and an order.
16	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
17	
18	## Another household's item does not exist
19	
20	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
21	
22	## A change replaces the whole object
23	
24	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
25	A notifier's address is the exception and is kept.
26	
27	## Some household reads need no permission
28	
29	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
30	
31	## Editors save on a button
32	
33	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
34	Member permissions are the exception and save on the click.
35	
36	## Most changes are confirmed only by the screen
37	
38	Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
39	Only the household preferences report the result of saving.
40	
41	## Lists follow the server after a change
42	
43	After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
44	
45	## A change never moves an item to another household
46	
47	Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.
48	
49	Why: A
... [16091 more characters]
````
</details>

**32. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/households/members-and-invitations.md"
}
````
<details><summary>result, 8356 chars</summary>

````
1	# Members and invitations
2	
3	## An invitation gives no more than the inviter has
4	
5	In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
6	Permissions are given afterwards by somebody who may manage the household.
7	
8	## A household keeps somebody who can manage its members
9	
10	Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
11	Households were left with nobody who could give permissions back.
12	
13	## Members and permissions
14	
15	Who belongs to a household and what each member may do.
16	
17	### Household actions that need a permission are refused without the member's flag
18	
19	A member has four permissions: manage household, manage, invite and organize.
20	In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
21	Without the permission the answer is 403 with a message.
22	Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
23	
24	### Listing the members of a household
25	
26	GET /api/households/members lists the users of the requester's household and no others, to members with the manage permission.
27	
28	### Setting another member's permissions
29	
30	PUT /api/households/permissions sets all four permissions of another member of the requester's household; a permission left out is taken away.
31	A user of another household, or oneself, is refused with 403; an unknown user answers 404.
32	
33	## Invitations
34	
35	Bringing new people into a household.
36	
37	### Invitation: a token that lets people join one household
38	
39	An invitation is a secret token that belongs to one household of a group and can be used a set number of times.
40	
41	### Creating an invitation
42	
43	A member with the invite permission creates an invitation with a number of uses, for their own household.
44	Only an admin may create one for another household or group; others get 403.
45	While password login is not allowed, no invitation is created.
46	
47	### Only admins list invitations
48	
49	GET /api/households/invitations
... [5856 more characters]
````
</details>

**33. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/households/preferences-and-profile.md"
}
````

**34. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/households/general.md"
}
````
<details><summary>result, 1082 chars</summary>

````
1	# Rules for all of households
2	
3	The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.
4	
5	## Pages for managing the household redirect
6	
7	The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.
8	
9	## The profile offers only what one may do
10	
11	The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.
12	
13	## Household data is forgotten on sign-out
14	
15	The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.
16	
17	## Household: a part of a group with its own members and preferences
18	
19	A household belongs to one group and has a name, preferences and members; every user belongs to one household.
20	A household that still has users cannot be deleted.
21	
````
</details>
<details><summary>result, 8396 chars</summary>

````
1	# Household preferences
2	
3	## A preference that is left out stays as it was
4	
5	Every new call that changes household preferences changes only the fields in its body and never sets a missing one back to its default.
6	A household became private again because an app didn't send the field.
7	
8	## A new preference changes nothing for existing households
9	
10	A preference that is added from now on starts, for every household that already exists, with the value under which the product behaves as it did before.
11	People disliked finding that an update had changed how their kitchen works.
12	
13	## Statistics say whose things they count
14	
15	A number added to GET /api/households/statistics counts only the household's own things; one that counts the whole group has a field name that starts with totalGroup.
16	Families took the group's numbers for their own.
17	
18	## Household preferences are fetched again on entry
19	
20	The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.
21	
22	Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.
23	
24	## Household and preferences
25	
26	What a household is set to, and what its preferences change.
27	
28	### A member reads their household
29	
30	Any member reads their household at /api/households/self, with its group's name, preferences, members' names and webhooks, and its preferences alone at /api/households/preferences.
31	
32	### A household manager changes the preferences
33	
34	A member with the permission to manage the household replaces its preferences with PUT /api/households/preferences.
35	
36	### A new household starts from the privacy of its group or registration
37	
38	A household created without preferences is private, and its recipes are not public, when its group is private.
39	A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
40	
41	### A private household is not shown to the public
42	
43	Anonymous visitors of a group see only households that are not private; a private household answers 404 there.
44	Members of the group still read its recipes.
45	
46	### A household can lock its recipes against edits from other households
47	
48	While a household locks recipe edits from 
... [5896 more characters]
````
</details>

**35. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md"
}
````
<details><summary>result, 6479 chars</summary>

````
1	# Stars and hearts
2	
3	## Whatever else gets rated is rated in halves
4	
5	Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
6	
7	## Ratings and favourites are quiet
8	
9	No rating and no favourite mark, set in any further way, sends a notification or adds a timeline event.
10	People stop rating when every tap is announced to the household.
11	
12	## A rating somebody gave is not overwritten
13	
14	Every further way that sets ratings without the person choosing the value for that one recipe, such as an import or a bulk action, fills only where that person has no rating above 0.
15	A star rating once lost can't be reconstructed.
16	
17	## An average says how many gave it
18	
19	Every further answer that newly shows an average rating has ratingCount next to it, the number of people whose rating went into it.
20	A single five looked like a family favourite.
21	
22	## Own rating first, average in grey
23	
24	Where stars can only be read, the app shows the viewer's own rating, and without one the recipe's average in grey.
25	Where a member can click them, only their own rating is shown, empty if they have none, and the average is not visible there.
26	
27	Why: The average stands in only when the app cannot offer the user their own rating.
28	
29	## Ratings and favourites
30	
31	What each person thinks of a recipe, and the rating a recipe gets from that.
32	
33	### Rating and favourite: one record per user and recipe
34	
35	A user has at most one record for a recipe, holding an optional rating and whether it is a favourite.
36	A rating of 0 counts as no rating.
37	The API sets no bounds on the number.
38	
39	### Rating a recipe
40	
41	A user sets a rating or the favourite mark of a recipe, named by slug or id.
42	Whichever of the two the request leaves out stays as it was.
43	An unknown recipe is answered with 404.
44	
45	### Marking and listing favourites
46	
47	A user adds a recipe to their favourites or removes it, and lists their favourites.
48	An unknown recipe is answered with 404.
49	
50	### Ratings and favourites are one's own
51	
52	A user reads and sets only their own ratings and favourites.
53	Naming another user is answered with 403, for admins too.
54	
55	### A recipe's rating is the average of its users' ratings
56	
57	A recipe shows the average of the ratings above 0 that users of all households gave it.
58	Writing the recipe's rating directly does not change it.
59
... [3979 more characters]
````
</details>

**36. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/comments-ratings-sharing/share-links.md"
}
````
<details><summary>result, 8200 chars</summary>

````
1	# Sharing recipes by link
2	
3	## Reading through a share link writes nothing on the recipe
4	
5	Whatever is added to what a share link offers, using it sets no last made date, adds no timeline event and sends no notification.
6	Link previews open links by themselves, so people were told about visits nobody made.
7	
8	## Fully public recipes are shared by their normal address
9	
10	Share in a recipe's menu gives the ordinary recipe address, with no dialog and no share link, when group, household and recipe are all public.
11	Otherwise it opens the share dialog.
12	
13	Why: A recipe anyone can already open needs no expiring link.
14	
15	## Sharing waits for what decides visibility
16	
17	Before choosing between the plain link and a share link, Share first loads the recipe, the group and the recipe's household if they are missing.
18	
19	Why: A share link must not be chosen only because something had not loaded yet.
20	
21	## Share links
22	
23	Links that show one recipe to whoever holds them.
24	
25	### A share link opens its recipe to anyone, whatever the privacy settings
26	
27	Whoever holds a share link reads its recipe without an account, also when the group is private or the recipe is not public.
28	The link opens that one recipe and nothing else, until it expires or is revoked.
29	
30	Why: A link is made to show a recipe to someone outside; it would be useless if account or visibility settings applied.
31	
32	### Share link: time-limited access to one recipe
33	
34	A share link belongs to a group, points to one recipe and has an expiry time.
35	Its creator may choose that time; without one it is 30 days after creation.
36	There is no maximum.
37	
38	### Making a share link
39	
40	Any user of the group makes a share link for a recipe of any of its households.
41	For a recipe of another group the answer is 404.
42	
43	### Listing and revoking share links
44	
45	Every user of the group lists the group's share links, all or those of one recipe, reads one, and revokes it, whoever made it.
46	A revoked link opens nothing.
47	Links of other groups cannot be read or revoked.
48	
49	### Opening a share link shows the recipe
50	
51	Opening a valid link returns the recipe as it is at that moment, including its comments and their authors' names.
52	
53	### A shared recipe can be downloaded
54	
55	A valid link also gives a zip of the recipe's data and, if it has one, its original image, without signing in.
56	
57	### A shared link's web page describes the recipe
... [5700 more characters]
````
</details>

**37. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/comments-ratings-sharing/general.md"
}
````
<details><summary>result, 7264 chars</summary>

````
1	# Rules for comments, timeline, ratings and share links
2	
3	Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
4	
5	## Comments and timeline events are changed only by their author or an admin
6	
7	A comment or timeline event is changed or deleted only by the user who made it or by an admin.
8	Everybody else in the group may read it.
9	
10	## Only share links and media work without signing in
11	
12	The calls for comments, timeline events, ratings and managing share links require a signed-in user.
13	Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
14	
15	## The author is taken from the sign-in
16	
17	A new comment or timeline event is stored under the signed-in user.
18	A user named in the request is ignored, also when an admin sends it.
19	
20	## Comments, ratings and share links notify nobody
21	
22	Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
23	Of the things in this area only timeline events do.
24	
25	## No length limit on texts
26	
27	The text of a comment and the subject and message of a timeline event have no maximum length in the API.
28	
29	## Paged lists of comments and events
30	
31	The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
32	A page size of -1 returns everything and page -1 the last page.
33	
34	## Lists can be filtered and reordered
35	
36	Both paged lists accept a filter expression, such as one naming a recipe, and another sort field and direction.
37	An invalid filter or sort field answers 400, and random order without a pagination seed answers 422.
38	
39	## Admin rights end at the group
40	
41	An admin may change and delete other users' comments and events only within the admin's own group.
42	These calls give an admin no access to another group.
43	
44	## Another group's things look missing
45	
46	Reading, changing or deleting a timeline event or share link of another group answers 404, exactly like one that does not exist, and so does reading such a comment.
47	
48	## Times are stored as UTC
49	
50	Event times and share link expiry times given with a time zone are converted to UTC for storage and returned as UTC.
51	
52	## Recipes are named by id when something
... [4764 more characters]
````
</details>

The newer refactorings also touch share links, ratings and invitations, so I'm checking those in the web app, then the household and integration calls.


**38. Bash** 
````
cd /work/mealie/frontend/app; cat components/Domain/Recipe/RecipeDialogShare.vue | sed -n 100,260p; grep -n "default-30\|30-days\|Default 30" -i lang/messages/en-US.json components/Domain/Recipe/RecipeDialogShare.vue; grep -rn "setRating\|setUserRating\|users.setRating\|addFavorite\|setFavorite" --include=*.ts --include=*.vue composables components pages lib | grep -v test | head -20
````
<details><summary>result, 5533 chars</summary>

````
              class="ml-2"
              @click.stop="deleteToken(token.id)"
            >
              <v-icon color="error-lighten-1">
                {{ $globals.icons.delete }}
              </v-icon>
            </v-btn>
            <v-btn
              icon
              variant="text"
              class="ml-2"
              @click.stop="copyTokenLink(token.id)"
            >
              <v-icon color="info-lighten-1">
                {{ $globals.icons.contentCopy }}
              </v-icon>
            </v-btn>
            <v-btn
              icon
              variant="text"
              class="ml-2"
              :aria-label="$t('recipe-share.show-qr-code')"
              @click.stop="qrCodeToken = token.id"
            >
              <v-icon color="info-lighten-1">
                {{ $globals.icons.qrCode }}
              </v-icon>
            </v-btn>
          </div>
        </v-list-item>
      </template>
    </BaseDialog>
  </div>
</template>

<script setup lang="ts">
import { useClipboard, useShare, whenever } from "@vueuse/core";
import { renderSVG } from "uqr";
import type { RecipeShareTokenOut } from "~/lib/api/types/recipe";
import { useUserApi } from "~/composables/api";
import { useHouseholdSelf } from "~/composables/use-households";
import { alert } from "~/composables/use-toast";

interface Props {
  recipeId: string;
  name: string;
}
const props = defineProps<Props>();

const dialog = defineModel<boolean>({ default: false });

const datePickerMenu = ref(false);
const expirationDate = ref(new Date(Date.now() - new Date().getTimezoneOffset() * 60000));
const tokens = ref<RecipeShareTokenOut[]>([]);
const qrCodeToken = ref<string | null>(null);

whenever(
  () => dialog.value,
  () => {
    expirationDate.value = new Date();
    expirationDate.value.setDate(expirationDate.value.getDate() + 14);
    qrCodeToken.value = null;
    refreshTokens();
  },
);

const i18n = useI18n();
const auth = useMealieAuth();
const { household } = useHouseholdSelf();
const route = useRoute();
const groupSlug = computed(() => route.params.groupSlug as string || auth.user.value?.groupSlug || "");

const firstDayOfWeek = computed(() => {
  return household.value?.preferences?.firstDayOfWeek || 0;
});

// ============================================================
// Token Actions

const userApi = useUserApi();

async function createNewToken() {
  // Convert expiration date to timestamp
  const { data } = await userApi.recipes.share.createOne({
    r
... [3033 more characters]
````
</details>

**39. Bash** 
````
cd /work/mealie/mealie; cat routes/users/ratings.py routes/recipe/shared_routes.py; ls routes/households routes/shared routes/recipe; cat routes/households/controller_household_self_service.py; cat services/household_services/household_service.py | sed -n 58,120p
````
<details><summary>result, 11921 chars</summary>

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
        if not user_rating:
            self.repos.user_ratings.create(
                UserRatingSave(
                    user_id=id,
                    recipe_id=recipe.id,
                    rating=data.rating,
                    is_favorite=data.is_favorite or False,
                )
            )
  
... [9421 more characters]
````
</details>

**40. Bash** 
````
cd /work/mealie/mealie; grep -n "def users\b" -A6 repos/repository_factory.py; grep -n "def _filter_builder" -A18 repos/repository_generic.py; grep -n "def get_one" -A22 repos/repository_generic.py; grep -n "def statistics" -A20 repos/repository_household.py; grep -n "def create" -A22 repos/repository_household.py
````

**41. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/households/webhooks-notifiers-actions.md"
}
````
<details><summary>result, 16797 chars</summary>

````
1	# Webhooks and notifiers
2	
3	## A new kind of webhook that fails is tried again once
4	
5	For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.
6	
7	## Server requests to entered addresses have fixed limits
8	
9	Webhook and recipe action requests are POSTs of JSON with a 15 second timeout.
10	Redirects are followed, and every hop is checked against the blocked and allowed targets again.
11	
12	## Event notifications never fail the action
13	
14	Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.
15	
16	## A test says whether it arrived
17	
18	Every new test call for something that sends data out waits at most 10 seconds and answers 200 with success (true or false) and error, the reason as a sentence or null.
19	An empty answer left people guessing whether their address was wrong.
20	
21	## Integrations are advanced features
22	
23	Webhooks and notifiers belong to the advanced features: their profile cards are hidden and their pages lead to the home page for users who have advanced features off.
24	
25	## Managing recipe actions is for organizers
26	
27	Recipe actions are managed under data management, which leads to the home page for members without the organize permission.
28	Running an action from a recipe's menu needs no permission there.
29	
30	## A test uses what is saved
31	
32	Testing a webhook or a notifier sends through the stored version; edits that are not yet saved play no part.
33	
34	## New integrations start enabled
35	
36	A webhook or notifier created in the web app is enabled from the start.
37	
38	## The checked address is the one connected to
39	
40	A host name is refused if any address it resolves to is internal and not allowed, and the request goes only to the addresses that were checked.
41	
42	Why: Resolving a second time could let a host switch to an internal address after it passed the check.
43	
44	## A message is never sent with an empty body
45	
46	An empty message body is replaced before sending with the word generic.
47	
48	Why: The notification library does not send a message without a body.
49	
50	## A blocked action target is reported before the answer
51	
52	The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.
53	
54	Why: A target blocked in the background would be dropped wi
... [14297 more characters]
````
</details>
<details><summary>result, 5137 chars</summary>

````
337:    def users(self) -> RepositoryUsers:
338-        return RepositoryUsers(self.session, PK_ID, User, PrivateUser, group_id=self.group_id)
339-
340-    @cached_property
341-    def user_ratings(self) -> RepositoryUserRatings:
342-        return RepositoryUserRatings(self.session, PK_ID, UserToRecipe, UserRatingOut, group_id=self.group_id)
343-
88:    def _filter_builder(self, **kwargs) -> dict[str, Any]:
89-        dct = {}
90-        if self.group_id:
91-            dct["group_id"] = self.group_id
92-
93-        if self.household_id:
94-            dct["household_id"] = self.household_id
95-
96-        return {**dct, **kwargs}
97-
98-    def _keep_scope(self, entry: Model, new_data: dict) -> dict:
99-        """
100-        Overwrites the scope fields in `new_data` with the stored values, so an update can't move a row
101-        out of the group or household this repo is scoped to.
102-        """
103-        for field, scope in (("group_id", self.group_id), ("household_id", self.household_id)):
104-            if scope and field in new_data:
105-                new_data[field] = getattr(entry, field)
106-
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
93:    def statistics(self, group_id: UUID4, household_id: UUID4) -> HouseholdStatistics:
94-        def model_count(model: type[SqlAlchemyBase], *, filter_household: bool = True) -> int:
95-            stmt = select(func.count(model.id)).where(model.group_id == group_id)
96-            if filter_household:
97-                stmt = stmt.where(model.household_id == household_id)
98-            return self.session.scalar(stmt)
99-
100-        return HouseholdStatistics(
101-            # household-level statistics
102-            total_recipes=model_count(RecipeModel),
... [2637 more characters]
````
</details>

**42. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_webhooks.py routes/households/controller_group_notifications.py routes/households/controller_group_recipe_actions.py services/scheduler/tasks/post_webhooks.py; cat services/event_bus_service/publisher.py; sed -n 1,400p services/event_bus_service/event_bus_listeners.py
````
<details><summary>result, 28150 chars</summary>

````
from datetime import UTC, datetime
from functools import cached_property

from fastapi import APIRouter, BackgroundTasks, Depends
from pydantic import UUID4

from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import Perm, require
from mealie.schema import mapper
from mealie.schema.household.webhook import WebhookCreate, WebhookOut, WebhookPagination, WebhookSave
from mealie.schema.response.pagination import PaginationQuery
from mealie.services.scheduler.tasks.post_webhooks import post_group_webhooks, post_test_webhook

router = APIRouter(prefix="/households/webhooks", tags=["Households: Webhooks"])


@controller(router)
class ReadWebhookController(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.webhooks

    @property
    def mixins(self) -> HttpRepo:
        return HttpRepo[WebhookCreate, WebhookSave, WebhookCreate](self.repo, self.logger)

    @router.get("", response_model=WebhookPagination, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=WebhookOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=WebhookOut, status_code=201, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def create_one(self, data: WebhookCreate):
        save = mapper.cast(data, WebhookSave, group_id=self.group_id, household_id=self.household_id)
        return self.mixins.create_one(save)

    @router.post("/rerun", dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def rerun_webhooks(self):
        """Manually re-fires all previously scheduled webhooks for today"""

        start_time = datetime.min.time()
        start_dt = datetime.combine(datetime.now(UTC).date(), start_time)
        post_group_webhooks(start_dt=start_dt, group_id=self.group.id, household_id=self.household.id)

    @router.get("/{item_id}", response_model=WebhookOut, dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)

    @router.post("/{item_id}/test", dependencies=[require(Perm.HOUSEHOLD_MANAGE)])
    def test_one(self, item_id: UUID4, bg_tasks: BackgroundTasks):
        webhoo
... [25650 more characters]
````
</details>

**43. Bash** 
````
cd /work/mealie/mealie; sed -n 40,200p services/event_bus_service/event_bus_service.py; cat schema/household/webhook.py schema/household/group_events.py; grep -n "INTERNAL_INTEGRATION_ID\s*=" -r .; grep -n "def recipes\b" -A8 repos/repository_factory.py; grep -n "def get_meals_by_date_range" -A12 repos/repository_meals.py
````
<details><summary>result, 8183 chars</summary>

````
        }


class EventBusService:
    bg: BackgroundTasks | None = None
    session: Session | None = None

    def __init__(
        self,
        bg: BackgroundTasks | None = None,
        session: Session | None = None,
        translator: Translator | None = None,
    ) -> None:
        self.bg = bg
        self.session = session
        self.translator = translator

    def _get_listeners(self, group_id: UUID4, household_id: UUID4) -> list[EventListenerBase]:
        return [
            AppriseEventListener(group_id, household_id),
            WebhookEventListener(group_id, household_id),
        ]

    def _publish_event(self, event: Event, group_id: UUID4, household_id: UUID4) -> None:
        """Publishes the event to all listeners"""
        for listener in self._get_listeners(group_id, household_id):
            if subscribers := listener.get_subscribers(event):
                listener.publish_to_subscribers(event, subscribers)

    def dispatch(
        self,
        integration_id: str,
        group_id: UUID4,
        household_id: UUID4 | None,
        event_type: EventTypes,
        document_data: EventDocumentDataBase | None,
        message: str = "",
    ) -> None:
        event = Event(
            message=EventBusMessage.from_type(event_type, body=message, translator=self.translator),
            event_type=event_type,
            integration_id=integration_id,
            document_data=document_data,
        )

        if not household_id:
            if not self.session:
                raise ValueError("Session is required if household_id is not provided")

            repos = get_repositories(self.session, group_id=group_id)
            households = repos.households.page_all(PaginationQuery(page=1, per_page=-1)).items
            household_ids = [household.id for household in households]
        else:
            household_ids = [household_id]

        for household_id in household_ids:
            if self.bg:
                self.bg.add_task(self._publish_event, event=event, group_id=group_id, household_id=household_id)
            else:
                self._publish_event(event, group_id, household_id)

    @classmethod
    def as_dependency(
        cls,
        bg: BackgroundTasks,
        session=Depends(generate_session),
        translator: Translator = Depends(get_locale_provider),
    ):
        """Convenience method to use as a dependency in FastAPI routes"""
        return cls(bg, session, translator)
import datetime
i
... [5683 more characters]
````
</details>

**44. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/comments-ratings-sharing/comments.md"
}
````
<details><summary>result, 5055 chars</summary>

````
1	# Comments
2	
3	## Conversations have one level
4	
5	Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
6	Deeper ones can't be read on a phone.
7	
8	## Comments are left out of print
9	
10	The comment section of a recipe page is not printed.
11	
12	## Recipe comments
13	
14	Written remarks on a recipe.
15	
16	### Comment: a text a user wrote on a recipe
17	
18	A comment belongs to one recipe and one author and has a text.
19	The text is stored without surrounding whitespace and is never empty.
20	
21	### Writing a comment
22	
23	When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe.
24	For a recipe outside the group the answer is 404 and nothing is stored.
25	
26	### Changing or deleting a comment
27	
28	Changing a comment replaces its text only; recipe and author stay.
29	A deleted comment is gone.
30	
31	### Switching comments off hides them in the app only
32	
33	A new recipe takes the household's setting for disabling comments.
34	Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still accepts and returns comments.
35	
36	### Comments stay on the recipe they were written on
37	
38	A recipe duplicated, or imported from a pasted Mealie export, starts without the original's comments.
39	
40	## Comment calls
41	
42	Signed-in users list, read, write, change and delete comments through the API, across the group or for one recipe.
43	
44	### Answer to a new comment
45	
46	A new comment is answered with 201 and the stored comment: id, recipe, text, creation and update time and the author.
47	A missing recipe id or a text of only whitespace answers 422.
48	
49	### What a comment tells about its author
50	
51	Each returned comment carries the author's user id, username, full name and whether the author is an administrator.
52	
53	### Comments of one recipe
54	
55	The comments of one recipe can be asked for by the recipe's slug.
56	This list is not paged and has no promised order.
57	
58	### Per-recipe list only works in one's own household
59	
60	Asking for the comments of one recipe by slug finds only recipes of the user's household.
61	For a recipe of another household, or an unknown slug, the call fails with a server error instead of 404, although the comments can be written and read otherwise.
62	
63	### Reading one comment
64	
65	On
... [2555 more characters]
````
</details>

**45. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md"
}
````
<details><summary>result, 11658 chars</summary>

````
1	# Timeline and last made
2	
3	## Nothing is recorded as cooked in the future
4	
5	Every further way of adding a timeline event refuses a time more than 24 hours ahead with 422.
6	A mistyped year kept such an entry at the top of the history.
7	
8	## Timeline photos can be cropped before they are saved
9	
10	Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.
11	
12	## Recipe timeline
13	
14	The dated history of a recipe: its creation, the times it was made, and what people noted.
15	
16	### Timeline event: something that happened to a recipe at a time
17	
18	An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
19	
20	### A new recipe starts its timeline
21	
22	Creating a recipe adds a system event to it saying that it was created.
23	
24	### Adding a timeline event
25	
26	A user adds an event to a recipe of the group.
27	It is stored in their name even if the request names another user, and without a time it gets the time of the request.
28	For a recipe not in the group the answer is 404.
29	
30	### Changing or deleting a timeline event
31	
32	Subject, message and image of an event can be changed; its time stays.
33	Removing the image deletes its files.
34	A deleted event is gone.
35	
36	### A timeline event can carry an image
37	
38	An uploaded image is kept with the event, which then says it has one.
39	Its media address serves it without signing in.
40	
41	### Generated event subjects are read in the reader's language
42	
43	Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
44	Subjects people typed are returned as stored.
45	
46	### Timeline changes notify the recipe's household
47	
48	Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.
49	
50	## Timeline event calls
51	
52	Signed-in users list, read, add, change and delete timeline events and upload an image for an event.
53	
54	### Generated subjects are stored as text keys
55	
56	Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.
57	Listing and reading one event translate them;
... [9158 more characters]
````
</details>

**46. Bash** 
````
cd /work/mealie/mealie; cat routes/recipe/comments.py routes/recipe/timeline_events.py; grep -n "last-made\|last_made" -B3 -A20 routes/recipe/recipe_crud_routes.py | head -60; cat services/scheduler/tasks/create_timeline_events.py
````
<details><summary>result, 15682 chars</summary>

````
from mealie.routes._base import BaseUserController, controller
from mealie.routes._base.routers import UserAPIRouter
from mealie.schema.recipe.recipe_comments import RecipeCommentOut

router = UserAPIRouter()


@controller(router)
class RecipeCommentsController(BaseUserController):
    @router.get("/{slug}/comments", response_model=list[RecipeCommentOut])
    def get_recipe_comments(self, slug: str):
        """Get all comments for a recipe"""
        recipe = self.repos.recipes.get_one(slug)
        return self.repos.comments.multi_query({"recipe_id": recipe.id})
import shutil
from functools import cached_property

from fastapi import Depends, File, Form, HTTPException
from pydantic import UUID4

from mealie.lang.providers import get_locale_provider
from mealie.repos.all_repositories import get_repositories
from mealie.routes._base import BaseCrudController, controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden
from mealie.routes._base.routers import MealieCrudRoute, UserAPIRouter
from mealie.schema.recipe.recipe_timeline_events import (
    RecipeTimelineEventCreate,
    RecipeTimelineEventIn,
    RecipeTimelineEventOut,
    RecipeTimelineEventPagination,
    RecipeTimelineEventUpdate,
    TimelineEventImage,
    TimelineEventType,
)
from mealie.schema.recipe.request_helpers import UpdateImageResponse
from mealie.schema.response.pagination import PaginationQuery
from mealie.services import urls
from mealie.services.event_bus_service.event_types import EventOperation, EventRecipeTimelineEventData, EventTypes
from mealie.services.recipe.recipe_data_service import RecipeDataService

router = UserAPIRouter(route_class=MealieCrudRoute, prefix="/timeline/events")


@controller(router)
class RecipeTimelineEventsController(BaseCrudController):
    @cached_property
    def repo(self):
        return self.repos.recipe_timeline_events

    @cached_property
    def group_recipes(self):
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes

    @cached_property
    def mixins(self):
        return HttpRepo[RecipeTimelineEventCreate, RecipeTimelineEventOut, RecipeTimelineEventUpdate](
            self.repo,
            self.logger,
            self.registered_exceptions,
        )

    def _check_event_belongs_to_user(self, item_id: UUID4) -> RecipeTimelineEventOut:
        event = self.mixins.get_one(item_id)
        if event.user_id != self.user.id and not self.user
... [13182 more characters]
````
</details>

**47. Bash** 
````
cd /work/mealie/mealie; grep -rln "comments" routes/ ; cat routes/comments/__init__.py 2>/dev/null | head -80; ls routes/comments routes/groups routes/explore routes/organizers routes/unit_and_foods routes/media 2>/dev/null; cd ../frontend/app; grep -rn "perPage\|const.*= 32\|pageSize\|32" components/Domain/Recipe/RecipeTimeline.vue | head; grep -rn "admin\|system" components/Domain/Recipe/RecipeTimelineContextMenu.vue components/Domain/Recipe/RecipeTimelineItem.vue | head; grep -rn "delete\|admin" components/Domain/Recipe/RecipeCommentSection.vue components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue 2>/dev/null | head; grep -rn "setDate\|+ *30\|30 \* 24" --include=*.vue --include=*.ts components composables | grep -v test | head
````
<details><summary>result, 5099 chars</summary>

````
routes/recipe/__init__.py
routes/recipe/comments.py
routes/comments/__init__.py
routes/__init__.py
from functools import cached_property

from fastapi import APIRouter, Depends
from pydantic import UUID4

from mealie.repos.all_repositories import get_repositories
from mealie.routes._base.base_controllers import BaseUserController
from mealie.routes._base.controller import controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden, not_found
from mealie.schema.recipe.recipe_comments import (
    RecipeCommentCreate,
    RecipeCommentOut,
    RecipeCommentPagination,
    RecipeCommentSave,
    RecipeCommentUpdate,
)
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.response.responses import SuccessResponse

router = APIRouter(prefix="/comments", tags=["Recipe: Comments"])


@controller(router)
class RecipeCommentRoutes(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.comments

    # =======================================================================
    # CRUD Operations

    @property
    def mixins(self) -> HttpRepo:
        return HttpRepo(self.repo, self.logger, self.registered_exceptions, self.t("generic.server-error"))

    def _check_comment_belongs_to_user(self, item_id: UUID4) -> None:
        comment = self.repo.get_one(item_id)
        if comment.user_id != self.user.id and not self.user.admin:
            raise forbidden("Comment does not belong to user")

    @router.get("", response_model=RecipeCommentPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=RecipeCommentOut,
        )

        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response

    @router.post("", response_model=RecipeCommentOut, status_code=201)
    def create_one(self, data: RecipeCommentCreate):
        # Recipe visibility is group-wide, so the household-scoped self.repos would reject valid cross-household comments.
        group_recipes = get_repositories(self.session, group_id=self.group_id, household_id=None).recipes
        if not group_recipes.get_one(data.recipe_id, "id"):
            raise not_found("Recipe not found")

        save_data = RecipeCommentSave(text=data.text, user_id=self.user.id, recipe_id=data.recipe_id)
        return self.mixins.create_one(save_data)

    @router.
... [2599 more characters]
````
</details>

**48. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/shopping-lists/lists-and-items.md"
}
````

**49. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/shopping-lists/recipes-on-lists.md"
}
````
<details><summary>result, 15665 chars</summary>

````
1	# Lists and items
2	
3	## Unknown item ids are skipped
4	
5	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
6	Only reading a single item answers 404.
7	
8	## A foreign list refuses the whole request
9	
10	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
11	
12	## Paged reads of lists and items
13	
14	Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
15	They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
16	
17	## Extras are replaced as a whole
18	
19	The extras of lists and items are free key-value pairs.
20	A change stores exactly the pairs sent, and a change without extras removes all of them.
21	
22	## New items go to the end of the list
23	
24	Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
25	People lost new entries in the middle of a list they had sorted.
26	
27	## One call takes at most 100 items
28	
29	Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
30	A very large paste once left the app hanging in the shop.
31	
32	## Checking says the state it wants
33	
34	Every further call that checks items takes checked as true or false and never flips the current state.
35	Two people tapping the same item unchecked it again.
36	
37	## A moved item arrives as it was
38	
39	Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
40	People had to retype details that got lost on the way.
41	
42	## A household has at most 50 shopping lists
43	
44	Whatever is added from now on that would give a household its 51st shopping list answers 409 with a sentence for people in detail.message; the older call for creating a list doesn't check it yet.
45	Forgotten lists made the right one hard to find.
46	
47	## A label order is sent complete
48	
49	Every further way of setting a list's label order takes the ids of all labels of the list, each ex
... [13165 more characters]
````
</details>
<details><summary>result, 6014 chars</summary>

````
1	# Shopping for recipes
2	
3	## Recipes on lists
4	
5	Putting the ingredients of recipes on a list and taking them off again.
6	
7	### Adding recipes puts their ingredients on the list
8	
9	Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
10	The request may name the ingredients to add.
11	Any recipe of the group can be added; one of another group is refused with 404.
12	The list records the recipe and adds up the times.
13	
14	### Foods on hand are left off when a whole recipe is added
15	
16	When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
17	Named ingredients are added regardless.
18	
19	### A recipe used as an ingredient contributes its own ingredients
20	
21	An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
22	The items record the inner recipe; the list records only the recipe that was added.
23	
24	### Removing a recipe takes its share off the items
25	
26	Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
27	An item left at 0 with no other recipe, or below 0, is deleted.
28	Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.
29	
30	### A list shows a recipe while unchecked items draw on it
31	
32	After items change, a recipe that no unchecked item records leaves the list.
33	Unchecking an item brings its recipes back.
34	Deleting a recipe removes its records from lists and items; the items stay.
35	
36	## Adding recipes in detail
37	
38	POST /lists/{id}/recipe turns the ingredients of one or more recipes into items and records the recipes on the list.
39	
40	### On hand is judged by the list's household
41	
42	Whether a food is on hand is decided by the household of the list, also when the recipe belongs to another household of the group, and for ingredients of recipes used inside it.
43	
44	### All recipes are checked before adding
45	
46	If one recipe in the request is unknown or of another group, the whole request answers 404 and none of the recipes is added.
47	
48	### Adding a recipe answers with the list
49	
50	The add call answers 200 with the updated list
... [3514 more characters]
````
</details>

**50. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/shopping-lists/general.md"
}
````
<details><summary>result, 2841 chars</summary>

````
1	# Rules for all of shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
4	The API is under /api/households/shopping.
5	
6	## A list belongs to the household of its owner, and its items with it
7	
8	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
9	Creating a list makes the requester its owner.
10	The owner can only be changed to another member of the same household.
11	Every member of the household may use all of its lists and items.
12	Items are only added or moved to lists of the household.
13	
14	## A shopping list as a whole belongs to whoever made it
15	
16	Every member of the household may add, check, change and delete single items of a shopping list.
17	What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
18	The older calls for renaming and deleting a list don't check that yet.
19	
20	## Numbers are not range-checked
21	
22	Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
23	A negative value is not refused; what it does depends on the call.
24	
25	## Calls on a list answer with the whole list
26	
27	Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.
28	
29	## Checked items stay as they are and remember their recipes
30	
31	A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
32	Unchecking it counts it again.
33	
34	Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
35	
36	## Shopping list: a household's named list of items
37	
38	A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.
39	
40	## Shopping list item: one thing to buy
41	
42	An item is on one list.
43	It has a quantity, optionally a unit, a food, a note, a label, free-form extras, a checked state and a position.
44	For each recipe it came from it records the quantity the recipe needs once and how
... [341 more characters]
````
</details>

**51. Bash** 
````
cd /work/mealie/mealie; cat services/household_services/shopping_lists.py; sed -n 1,500p routes/households/controller_shopping_lists.py; cat schema/household/group_shopping_list.py | sed -n 1,200p
````
<details><summary>result, 2173 chars</summary>

````
<persisted-output>
Output too large (48.3KB). Full output saved to: /root/.claude/projects/-work-mealie/c7142aec-5fa2-47c2-a741-8631adfc8740/tool-results/bfyp7a4q2.txt

Preview (start and end):
from collections.abc import Iterable
from typing import cast

from pydantic import UUID4
from sqlalchemy import select

from mealie.core.exceptions import UnexpectedNone
from mealie.db.models.recipe.ingredient import RecipeIngredientModel
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_factory import AllRepositories
from mealie.routes._base.permissions import not_found
from mealie.schema.household.group_shopping_list import (
[… 46.4KB omitted …]
    created_items: list[ShoppingListItemOut] = []
    updated_items: list[ShoppingListItemOut] = []
    deleted_items: list[ShoppingListItemOut] = []


class ShoppingListMultiPurposeLabelCreate(MealieModel):
    shopping_list_id: UUID4
    label_id: UUID4
    position: int = 0


class ShoppingListMultiPurposeLabelUpdate(ShoppingListMultiPurposeLabelCreate):
    id: UUID4


class ShoppingListMultiPurposeLabelOut(ShoppingListMultiPurposeLabelUpdate, MealieOutModel):
    label: MultiPurposeLabelSummary
    model_config = ConfigDict(from_attributes=True)

    @classmethod
    def loader_options(cls) -> list[LoaderOption]:
        return [joinedload(ShoppingListMultiPurposeLabel.label)]


class ShoppingListItemPagination(PaginationBase):
    items: list[ShoppingListItemOut]


class ShoppingListCreate(MealieModel):
    name: str | None = None
    extras: dict | None = {}

    created_at: datetime | None = None
    updated_at: datetime | None = UpdatedAtField(None)

    @field_validator("extras", mode="before")
    def convert_extras_to_dict(cls, v):
        if isinstance(v, dict):
            return v

        return {x.key_name: x.value for x in v} if v else {}


class ShoppingListRecipeRefOut(MealieOutModel):
    id: UUID4
    shopping_list_id: UUID4
    recipe_id: UUID4
    recipe_quantity: float
    """the number of times this recipe has been added"""

    recipe: RecipeSummary
    model_config = ConfigDict(from_attributes=True)

    @classmethod
</persisted-output>
````
</details>

**52. Bash** 
````
cd /work/mealie/mealie; cat services/household_services/shopping_lists.py | grep -v "^from\|^import\|^\s*$"
````
<details><summary>result, 29980 chars</summary>

````
    ShoppingListAddRecipeParamsBulk,
    ShoppingListCreate,
    ShoppingListItemBase,
    ShoppingListItemCreate,
    ShoppingListItemOut,
    ShoppingListItemRecipeRefCreate,
    ShoppingListItemRecipeRefOut,
    ShoppingListItemRecipeRefUpdate,
    ShoppingListItemsCollectionOut,
    ShoppingListItemUpdate,
    ShoppingListItemUpdateBulk,
    ShoppingListMultiPurposeLabelCreate,
    ShoppingListOut,
    ShoppingListSave,
)
    IngredientFoodOut,
    IngredientUnitCreate,
    IngredientUnitOut,
    RecipeIngredient,
)
class ShoppingListService:
    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80
    def __init__(self, repos: AllRepositories):
        self.repos = repos
        self.shopping_lists = repos.group_shopping_lists
        self.list_items = repos.group_shopping_list_item
        self.list_item_refs = repos.group_shopping_list_item_references
        self.list_refs = repos.group_shopping_list_recipe_refs
        self.data_matcher = DataMatcher(self.repos, food_fuzzy_match_threshold=self.DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD)
    def _unit_of(self, item: ShoppingListItemBase) -> IngredientUnitOut | IngredientUnitCreate | None:
        """The item's unit, looked up by id when only the id is set."""
        if item.unit:
            return item.unit
        return self.data_matcher.units_by_id.get(item.unit_id) if item.unit_id else None
    def can_merge(self, item1: ShoppingListItemBase, item2: ShoppingListItemBase) -> bool:
        """Check to see if this item can be merged with another item"""
        if any(
            [
                item1.checked,
                item2.checked,
                item1.food_id != item2.food_id,
            ]
        ):
            return False
        # check if units match or if they're compatable
        if item1.unit_id != item2.unit_id:
            item1_unit = self._unit_of(item1)
            item2_unit = self._unit_of(item2)
            if not (item1_unit and item1_unit.standard_unit):
                return False
            if not (item2_unit and item2_unit.standard_unit):
                return False
            uc = UnitConverter()
            if not uc.can_convert(item1_unit.standard_unit, item2_unit.standard_unit):
                return False
        # if foods match, we can merge, otherwise compare the notes
        return bool(item1.food_id) or item1.note == item2.note
    @staticmethod
    def _convert_recipe_quantities(
        item: ShoppingListItemCreate | ShoppingListItemUpdateBulk | ShoppingListItem
... [27480 more characters]
````
</details>

**53. Bash** 
````
cd /work/mealie/mealie; sed -n '/^router = \|^item_router\|^@controller/,$p' routes/households/controller_shopping_lists.py | grep -v "^\s*$"; grep -n "class ShoppingListItemBase\b\|class ShoppingListItemCreate\|class ShoppingListAddRecipeParams\|class ShoppingListRemoveRecipeParams" -A28 schema/household/group_shopping_list.py | grep -v '"""' 
````
<details><summary>result, 12965 chars</summary>

````
item_router = APIRouter(prefix="/households/shopping/items", tags=["Households: Shopping List Items"])
def publish_list_item_events(publisher: Callable, items_collection: ShoppingListItemsCollectionOut) -> None:
    items_by_list_id: dict[UUID4, list[ShoppingListItemOut]]
    if items_collection.created_items:
        items_by_list_id = {}
        for item in items_collection.created_items:
            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)
        for shopping_list_id, items in items_by_list_id.items():
            publisher(
                EventTypes.shopping_list_updated,
                document_data=EventShoppingListItemBulkData(
                    operation=EventOperation.create,
                    shopping_list_id=shopping_list_id,
                    shopping_list_item_ids=[item.id for item in items],
                ),
                # since these are all the same shopping list, they share a group_id and household_id
                group_id=items[0].group_id,
                household_id=items[0].household_id,
            )
    if items_collection.updated_items:
        items_by_list_id = {}
        for item in items_collection.updated_items:
            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)
        for shopping_list_id, items in items_by_list_id.items():
            publisher(
                EventTypes.shopping_list_updated,
                document_data=EventShoppingListItemBulkData(
                    operation=EventOperation.update,
                    shopping_list_id=shopping_list_id,
                    shopping_list_item_ids=[item.id for item in items],
                ),
                # since these are all the same shopping list, they share a group_id and household_id
                group_id=items[0].group_id,
                household_id=items[0].household_id,
            )
    if items_collection.deleted_items:
        items_by_list_id = {}
        for item in items_collection.deleted_items:
            items_by_list_id.setdefault(item.shopping_list_id, []).append(item)
        for shopping_list_id, items in items_by_list_id.items():
            publisher(
                EventTypes.shopping_list_updated,
                document_data=EventShoppingListItemBulkData(
                    operation=EventOperation.delete,
                    shopping_list_id=shopping_list_id,
                    shopping_list_item_ids=[item.id for item in items],
                ),
        
... [10465 more characters]
````
</details>

**54. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/meal-plan/general.md"
}
````
<details><summary>result, 4927 chars</summary>

````
1	# Rules for the whole meal plan
2	
3	A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.
4	
5	## Another household's plan items do not exist
6	
7	Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.
8	
9	## Changes replace the whole item
10	
11	Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value.
12	An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.
13	
14	## Malformed plan data is refused before anything changes
15	
16	A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing.
17	This holds for adding and changing entries, random picks and reordering.
18	
19	## Plan dates are calendar days without a time zone
20	
21	An entry stores only a date.
22	Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.
23	
24	## Only a person's request puts meals on the plan
25	
26	No scheduled task, import or change of a setting that is added from now on creates a meal plan entry; entries come only from a call that a member makes for this purpose.
27	Meals that nobody had chosen were shopped for and cooked by mistake.
28	
29	## A week entry is shown once
30	
31	Any new view or export of the plan that is laid out by days shows a week entry once, before the first day of its week, and never once on each of its seven days.
32	Seven copies looked like seven meals to cook.
33	
34	## An overview of the plan covers at most 92 days
35	
36	A new call that sums up or exports the plan between two dates covers at most 92 days, both included; a longer stretch is refused with 422.
37	Requests over years of entries stalled small home servers.
38	
39	## Removing and switching off happen at once
40	
41	Removing a meal from either planner page, deleting a plan rule and turning off or resetting the calendar link take effect on the first click, with no confirmation and no undo.
42	
43	## The planned scale goes where the meal goes
44	
45	The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan 
... [2427 more characters]
````
</details>

**55. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/meal-plan/entries-and-copies.md"
}
````
<details><summary>result, 10579 chars</summary>

````
1	# Meal plan entries
2	
3	## Removing an entry leaves the others untouched
4	
5	Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps.
6	A list is renumbered from 0 when an entry is moved out of it by a change, or when it is reordered.
7	
8	## A person named on an entry is of the household
9	
10	Any new field of an entry that names a person, such as who cooks, takes only the id of a member of the household; any other id answers 404 and nothing is saved.
11	Somebody who never sees the plan would be counted on to cook.
12	
13	## A copied entry starts without marks
14	
15	Whatever is added to an entry that tells what happened to it, such as cooked or confirmed, is not taken over by a copy: the copy starts without it.
16	Otherwise next week's meals looked already done.
17	
18	## The household of an entry is not stored on it
19	
20	An entry stores its group and its user, and counts for whatever household that user is in now.
21	A user moved to another household takes all their entries, past ones included, into that household's plan.
22	
23	Why: The plan's household comes from the entry's user.
24	
25	## Week entries are opt-in for API clients
26	
27	A client of the entry list gets only day entries unless it asks for week entries, even when its own query filter would match them.
28	
29	Why: Existing API clients expect every entry to be on a specific day.
30	
31	## Planning checks only the recipe's group
32	
33	Adding or changing an entry accepts any recipe of the requester's group, including one of a private household; an unknown recipe or one of another group answers 404.
34	
35	Why: Entries may reference recipes from any household in the group.
36	
37	## Existing plans were numbered on upgrade
38	
39	When hand ordering was introduced, the entries already stored got positions by meal type order, and within a type the newest first.
40	
41	Why: Positions did not exist before and every list needed a starting order.
42	
43	## Planned entries
44	
45	Add, read, change, order and remove the entries of the plan.
46	
47	### Adding an entry places it by meal type
48	
49	POST /api/households/mealplans adds an entry of the requester and answers 201.
50	Without a meal type it is a breakfast.
51	It goes into its list after the last entry of the same meal type; if there is none, before the first entry of a later type, else at the end.
52	A recipe of another group answers 404.
53	Subscribers to new meal plan entries are notified
... [8079 more characters]
````
</details>

**56. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/meal-plan/random-meals-and-rules.md"
}
````
<details><summary>result, 4970 chars</summary>

````
1	# Meal plan rules
2	
3	## Filling the plan leaves taken meals alone
4	
5	Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped.
6	People found a second dinner beside the one they had agreed on.
7	
8	## Random meals and plan rules
9	
10	The product picks a recipe for the plan, limited by the household's rules.
11	
12	### A household keeps plan rules
13	
14	Under /api/households/mealplans/rules household members keep rules.
15	A rule limits recipes by a query filter, for one weekday or all days and for one meal type or all types.
16	An invalid query filter is refused.
17	
18	### A random meal obeys the matching rules
19	
20	POST /api/households/mealplans/random (date, optional endDate, meal type, dinner by default) adds one random recipe that satisfies all of the household's rules for that weekday or all days and that meal type or all types.
21	A week entry matches only rules for all days.
22	Recipes of every household of the group qualify unless a rule limits households.
23	It is added and announced like any new entry.
24	If no recipe matches, the answer is 404 and nothing is added.
25	
26	## Random picks and their rules
27	
28	Plan rules are stored per household and narrow the recipes a random pick may choose from.
29	
30	### Without rules any recipe can be picked
31	
32	When no rule matches the day and meal type, a random pick chooses among all recipes of the group.
33	
34	### Random picks may repeat
35	
36	A random pick does not leave out recipes that are already planned or were made recently, unless a rule's filter does.
37	
38	### A random pick answers 200 with a plain entry
39	
40	The call answers 200, not 201.
41	The entry has the recipe, a scale of 1 and no title or text.
42	
43	### Rating filters are judged for the requester
44	
45	A rule that filters on user-specific recipe data, such as ratings, is evaluated for the member asking for the pick, so members can get different candidates from the same rules.
46	
47	### The empty pick says the rules matched nothing
48	
49	The 404 of a random pick without candidates carries the message "No recipes match your rules" in the request's language.
50	
51	### A rule without limits applies everywhere
52	
53	A new rule defaults to all days, all meal types and an empty filter, which restricts nothing.
54	Creating it answers 201.
55	
56	### Rules are listed newest first
57	
58	The rule li
... [2470 more characters]
````
</details>

**57. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/meal-plan/feed-webhooks-and-history.md"
}
````
<details><summary>result, 9103 chars</summary>

````
1	# Plan feed and history
2	
3	## What acts on the plan
4	
5	Calendar feed, webhooks, recipe history, and what happens to entries when what they hang on is deleted.
6	
7	### The calendar feed shows the plan
8	
9	GET /api/households/mealplans/ical/{token} needs no login and returns the household's plan as an iCal calendar: day and week entries dated within the last 90 days or later.
10	Query parameters choose meal types, whether entries without a recipe appear, time zone, language, start time per meal type, duration, and templates for title and description.
11	A day entry whose type has a start time is timed; every other entry is an all-day event.
12	
13	### The feed is off until a household manager enables it
14	
15	The feed address holds a secret token of the household.
16	There is none until someone with the permission to manage the household creates one; creating again replaces it, deleting disables the feed, and an unknown or old token answers 404.
17	Members can read the token.
18	The household preferences neither show it nor clear it.
19	
20	### Webhooks send the planned meals
21	
22	An enabled webhook of a household receives, at its scheduled time of day, the household's day entries for the dates since the previous run up to now.
23	Without entries nothing is sent.
24	
25	### Planned recipes enter the recipe history
26	
27	A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back.
28	A recipe already made today gets nothing more.
29	
30	### Deleting a recipe or a user removes their entries
31	
32	When a recipe is deleted, the entries that plan it are removed with it.
33	When a user is deleted, the entries they made are removed with them.
34	
35	## Calendar feed in detail
36	
37	The secret feed address returns an iCalendar file whose content and look are set by query parameters.
38	
39	### The feed is a calendar named after the household
40	
41	The feed is served as text/calendar with the file name mealplan.ics and no-cache, named "Mealie - <household>".
42	It suggests that calendar apps refresh it every hour.
43	
44	### The feed has no upper date limit
45	
46	The feed holds every entry dated from 90 days before today (UTC) onwards, however far ahead.
47	A week entry counts by its start date.
48	
49	### The feed can be narrowed by type and recipe
50	
51	types, which may be repeated, limits the feed to th
... [6603 more characters]
````
</details>

**58. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_mealplan.py routes/households/controller_mealplan_ical.py routes/households/controller_mealplan_rules.py | grep -v "^from\|^import\|^\s*$"; cat schema/meal_plan/new_meal.py schema/meal_plan/plan_rules.py | grep -v "^from\|^import\|^\s*$"; sed -n 1,80p repos/repository_meals.py; grep -n "def get_today" -A15 repos/repository_meals.py; grep -rn "def get_rules" -A25 repos/repository_meal_plan_rules.py; ls services/meal_plan* services/household_services
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderUpdate,
    PlanEntryType,
    RandomPlanEntryCreate,
)
    EventMealplanBulkData,
    EventMealplanData,
    EventOperation,
    EventTypes,
)
router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])
MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
}
"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""
@controller(router)
class GroupMealplanController(BaseCrudController):
    @cached_property
    def repo(self) -> RepositoryMeals:
        return self.repos.meals
    @cached_property
    def group_recipes(self):
        # Entries may reference recipes from any household in the group, so the household-scoped repo is too narrow.
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes
    def _require_group_recipe(self, recipe_id: UUID | None) -> None:
        if recipe_id is not None and self.group_recipes.get_one(recipe_id, "id") is None:
            raise not_found()
    def _translated_entry_type(self, entry_type) -> str:
        value = getattr(entry_type, "value", entry_type)
        return self.t(f"mealplan.entry-type.{value}", default=str(value))
    def _notification_message(self, operation: EventOperation, entry: PlanEntryOut) -> str:
        day_key, range_key = MEALPLAN_NOTIFICATION_KEYS[operation]
        return self.t(
            range_key if entry.end_date else day_key,
            date=entry.date,
            end_date=entry.end_date,
            entry_type=self._translated_entry_type(entry.entry_type),
        )
    def registered_exceptions(self, ex: type[Exception]) -> str:
        registered = {
            **mealie_registered_exceptions(self.translator),
        }
        return registered.get(ex, self.t("generic.server-error"))
    @cached_property
    def mixins(self):
        return HttpRepo[PlanEntryCreate, PlanEntryOut, PlanEntryUpdate](
            self.repo,
            self.logger,
            self.registered_exceptions,
        )
    def _get_random_reci
... [7540 more characters]
````
</details>

Meal planning matches so far. I'm checking its remaining calls (rules, calendar feed, copy).


**59. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_mealplan_rules.py routes/households/controller_mealplan_ical.py | grep -v "^from\|^import\|^\s*$\|^    [A-Za-z]*,$"; cat services/household_services/mealplan_ical_service.py | grep -v "^from\|^import\|^\s*$" | head -150; sed -n '/def reorder\|def copy\|def create_random\|def get_todays/,+45p' routes/households/controller_mealplan.py | grep -v "^\s*$"; grep -v "^from\|^import\|^\s*$" schema/meal_plan/new_meal.py | head -110
````
<details><summary>result, 18587 chars</summary>

````
router = UserAPIRouter(prefix="/households/mealplans/rules", tags=["Households: Meal Plan Rules"])
@controller(router)
class GroupMealplanConfigController(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.group_meal_plan_rules
    @cached_property
    def mixins(self):
        return HttpRepo[PlanRulesCreate, PlanRulesOut, PlanRulesOut](self.repo, self.logger)
    @router.get("", response_model=PlanRulesPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        response = self.repo.page_all(
            pagination=q,
            override=PlanRulesOut,
        )
        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response
    @router.post("", response_model=PlanRulesOut, status_code=201)
    def create_one(self, data: PlanRulesCreate):
        save = mapper.cast(data, PlanRulesSave, group_id=self.group.id, household_id=self.household.id)
        return self.mixins.create_one(save)
    @router.get("/{item_id}", response_model=PlanRulesOut)
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)
    @router.put("/{item_id}", response_model=PlanRulesOut)
    def update_one(self, item_id: UUID4, data: PlanRulesCreate):
        return self.mixins.update_one(data, item_id)
    @router.delete("/{item_id}", response_model=PlanRulesOut)
    def delete_one(self, item_id: UUID4):
        return self.mixins.delete_one(item_id)  # type: ignore
router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])
# the feed is public, so it can't share the controller's router
public_router = APIRouter(prefix="/households/mealplans/ical", tags=["Households: Meal Plans"])
@controller(router)
class MealplanICalController(BaseUserController):
    def _get_token(self) -> MealPlanICalTokenOut:
        prefs = self.repos.household_preferences.get_one(
            self.household_id, key="household_id", override_schema=MealPlanICalTokenOut
        )
        if not prefs:
            raise not_found("Household not found")
        return prefs
    def _set_token(self, token: str | None) -> MealPlanICalTokenOut:
        self.repos.household_preferences.update(self.household_id, {"mealplan_ical_token": token})
        return self._get_token()
    @router.get("", response_model=MealPlanICalTokenOut)
    def get_ical_token(self):
        """Returns the token for the household's meal plan iCal feed, or null if the feed is di
... [16087 more characters]
````
</details>

**60. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/general.md"
}
````
<details><summary>result, 4748 chars</summary>

````
1	# Rules for everything about recipes
2	
3	## Where comments are switched off, nobody writes
4	
5	If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
6	What stands there already stays readable.
7	The older call for a new comment doesn't check that yet.
8	
9	Holds in: [The recipe page](recipe-basics/recipe-page.md), [Comments](comments-ratings-sharing/comments.md).
10	
11	## An import says that the recipe is already there
12	
13	Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
14	Families collected the same dish several times without noticing.
15	
16	Holds in: [Writing and deleting recipes](recipe-basics/writing-and-deleting.md), [Importing web pages](importing/web-pages-and-pasted-input.md), [Migrations and bulk imports](importing/migrations-bulk-and-zip.md).
17	
18	## What narrows recipes can be saved as a cookbook
19	
20	Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
21	People found a useful selection and then could not keep it as a cookbook.
22	
23	Holds in: [Recipe search and suggestions](recipe-basics/search-and-suggestions.md), [Query filters](cookbooks-organizers/query-filters.md).
24	
25	## A recipe that is changed outside the editor shows it in its timeline
26	
27	Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
28	Otherwise nobody understands why the dish came out differently.
29	
30	Holds in: [Timeline and last made](comments-ratings-sharing/timeline-and-last-made.md), [Writing and deleting recipes](recipe-basics/writing-and-deleting.md).
31	
32	## A recipe made from another brings no links and no history
33	
34	Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
35	A copy claimed to have been cooked for years.
36	
37	Holds in: [Share links](comments-ratings-sharing/share-links.md), [Timeline and last made](comments-ratings-sharing/timeline-and-last-made.md), [Writing and deleting recipes](recipe-basics/writing-and-deleting.md).
38	
39	## Folders of another app become tags
40	
41	A migration added from now on turns the fold
... [2248 more characters]
````
</details>

**61. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/recipe-basics/general.md"
}
````
<details><summary>result, 3819 chars</summary>

````
1	# Rules for writing and reading recipes
2	
3	The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.
4	
5	## Who may change a recipe
6	
7	A recipe may be changed by its owner and by an admin.
8	Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
9	This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
10	Only the owner locks or unlocks a recipe, not even an admin.
11	The exception is when the recipe was last made, which any user of the group records for their own household.
12	
13	## Only the owner or an admin deletes a recipe
14	
15	A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
16	Anyone else gets 403.
17	
18	## Computed servings come in halves
19	
20	Servings that the product computes are rounded to the nearest half, and are at least 0.5.
21	Servings of 0 mean that nobody stated them, and stay 0.
22	The yield is not rounded this way.
23	
24	## An old recipe address keeps working
25	
26	From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
27	People's bookmarks and links in family chats went dead after a typo was fixed.
28	
29	## Bulk actions name their recipes
30	
31	A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
32	People changed recipes that they had not seen on their screen.
33	
34	## At most 500 recipes at once
35	
36	A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
37	Larger calls ran into timeouts and left people unsure what had happened.
38	
39	## Nothing was cooked in the future
40	
41	Every further way of recording when a recipe was made refuses a time more than 24 hours ahead with 422 and changes nothing.
42	A mistyped year kept a dish at the top of the last-made order for months.
43	
44	## Viewing choices are remembered in the browser
45	
46	Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search are stored in the browser, not in the account.
47	They do not follow the user to another device.
48	
49	## Pictures 
... [1319 more characters]
````
</details>

**62. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/recipe-basics/writing-and-deleting.md"
}
````
<details><summary>result, 12061 chars</summary>

````
1	# Writing and deleting recipes
2	
3	## A copy starts without a history
4	
5	Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
6	A new variant otherwise looked as if the family had already cooked it.
7	
8	## Writing recipes
9	
10	Creating, changing, duplicating and deleting recipes, one at a time or in bulk.
11	
12	### PUT replaces the whole recipe, PATCH changes only what is sent
13	
14	PUT on a recipe replaces it as a whole and needs its name; PATCH changes only the fields in the body.
15	Under both, a body without owner or household keeps the stored ones, and no body moves a recipe to another id or group.
16	PUT keeps the image when the body does not mention it.
17	
18	Why: Two write verbs need distinct meanings.
19	The image belongs to the image endpoints, so a client that sends back a recipe without it must not clear it.
20	
21	### Creating a recipe by name
22	
23	Creating a recipe with a name answers 201 with its slug.
24	It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences.
25	A recipe-created entry appears on its timeline and a notification event is sent.
26	A name from which no slug can be made is refused with 400.
27	
28	### The slug follows the name and is numbered when taken
29	
30	The slug is made from the name, at most 250 characters.
31	A new recipe whose slug is taken in the group, by whichever household, gets the next free number appended to name and slug.
32	Renaming a recipe gives it the slug of the new name; an update that keeps the name keeps the stored slug.
33	
34	### Creating a recipe from a web page or pasted HTML or JSON
35	
36	A recipe is read from a URL, or from pasted HTML or schema.org JSON, and saved; the answer is its slug, or a stream that reports progress and ends with the slug or an error.
37	When nothing can be read the request fails with 400.
38	Tags and categories of the source are taken only when asked for.
39	
40	### Importing a recipe exported from Mealie
41	
42	A Mealie export, as a zip or pasted JSON, becomes a new recipe of the importer and their household with its structure kept.
43	Whether it is public follows the importing household.
44	Organizers, foods, units and tools are matched in the importing group or created there, a sub-recipe link is kept only within that group, and an id already in use is replaced.
45	A zip brings the image; 
... [9561 more characters]
````
</details>

**63. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/recipe-basics/search-and-suggestions.md"
}
````
<details><summary>result, 6965 chars</summary>

````
1	# Recipe search and suggestions
2	
3	## Old recipes are never suggested first
4	
5	Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others.
6	People complained about the same three dishes.
7	
8	## The newest search or sort wins
9	
10	In the recipe list and the quick search, the answer to an older request that arrives after a newer one was made is ignored.
11	
12	## Reading and finding
13	
14	Reading one recipe, and listing, filtering and searching the recipes of the group.
15	
16	### Reading one recipe
17	
18	A recipe is read by slug or id, with all its details, by every user of its group, whichever household it is of and also if that household is private.
19	To other groups it answers 404.
20	
21	### Listing recipes in pages and orders
22	
23	The list holds the recipes of all households of the group, without ingredients and steps, in pages with links to the next and previous one; a page size of -1 returns all.
24	Without a search it is ordered by creation, newest first, unless another order is asked for.
25	A random order needs a seed and is the same for the same seed.
26	Ordering by rating uses the requester's own rating, else the recipe's.
27	
28	### Searching recipes
29	
30	A search looks in names, descriptions and ingredient lines, ignoring case, accents and punctuation; matches in the name come first.
31	On PostgreSQL it also finds near spellings.
32	
33	### Narrowing the list by organizers, foods, households or cookbook
34	
35	The list is narrowed by categories, tags, tools, foods and households.
36	For each of the first four, one match is enough unless all are required.
37	A food also matches where it is only a substitute.
38	Asking for a cookbook applies the cookbook's filter instead of these.
39	
40	## Paging, ordering and search parameters
41	
42	The parameters of GET /api/recipes for pages, order, filters and search.
43	
44	### Ties are broken so pages don't overlap
45	
46	Recipes that are equal in the requested order are further ordered by id when the list is paged.
47	
48	Why: Databases may return tied rows in a different order for each page.
49	
50	### Page numbers and sizes
51	
52	Pages hold 50 recipes unless perPage says otherwise. page -1 is the last page, any other page below 1 is the first, and a page past the end is empty.
53	
54	### Ordering by several fields
55	
56	orderBy takes a comma-separated list, each field optionally with :asc or :desc; otherwise orderDirection appli
... [4465 more characters]
````
</details>

**64. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/recipe-basics/pictures-files-exports.md"
}
````
<details><summary>result, 6959 chars</summary>

````
1	# Pictures, files and exports
2	
3	## An export says what it left out
4	
5	A new export of recipes lists, in a file named missing.txt inside it, every chosen recipe, picture or asset that it could not include, by recipe name and file name.
6	People deleted originals trusting an export that was silently incomplete.
7	
8	## Images, assets and exports
9	
10	The picture and attached files of a recipe, and ways to take recipes out of Mealie.
11	
12	### Setting and removing the picture
13	
14	A recipe's picture is uploaded or taken from a URL and stored as WebP in three sizes; it can be removed.
15	Taking it from a URL works only on a recipe of the requester's household; for another household's it answers 404.
16	An unsupported type, an unreadable file or a URL that yields no image is refused and the picture stays as it was.
17	
18	### Attaching files to a recipe
19	
20	A file is attached to a recipe by upload, or an image of at most 5 MiB by URL.
21	Only listed image, video, audio, document and data types are accepted, never anything a browser would run, such as HTML or SVG.
22	A file is stored inside the recipe's own folder, never overwrites another, and is served as a download with type sniffing off.
23	
24	### Exporting one recipe
25	
26	A user gets a recipe of their own household through an export template or as a PDF; for a recipe of another household both answer 404, although it can be read.
27	Another group's recipe answers 404 too.
28	A share link gives it as a zip holding its JSON and original image.
29	
30	### Exporting several recipes
31	
32	Chosen recipes of the requester's household are packed, with their files, into one archive that is listed for the group and downloaded with a file token.
33	Exports expire after a day and can all be purged.
34	
35	## Picture and asset calls
36	
37	The calls under /api/recipes/{slug}/image and /api/recipes/{slug}/assets.
38	
39	### Permission is checked before anything is fetched or written
40	
41	A picture or asset request from somebody who may not change the recipe is refused before any address is fetched or any file is written.
42	
43	Why: A download or file write cannot be undone by the later check of the recipe update.
44	
45	### A bad upload does not destroy the picture
46	
47	A new picture replaces the old files only after all its sizes could be made from it.
48	
49	Why: Writing straight to the live files would destroy the existing picture when processing fails.
50	
51	### A recipe claims a picture only w
... [4459 more characters]
````
</details>

**65. Bash** 
````
cd /work/mealie/mealie; cat services/recipe/recipe_service.py | grep -v "^from\|^import\|^\s*$" | sed -n 1,520p | cut -c1-150
````
<details><summary>result, 26593 chars</summary>

````
    IngredientFoodCreate,
    IngredientFoodSave,
    IngredientUnitCreate,
    IngredientUnitSave,
    RecipeIngredient,
)
MAX_RECIPE_ZIP_SIZE = 100 * 1024**2
"""Upper bound, in bytes, on what a single-recipe zip may unpack to; one recipe and its image"""
MAX_RECIPE_ZIP_ENTRIES = 100
RECIPE_CREATED_EVENT_SUBJECT = "recipe.recipe-created"
class RecipeServiceBase(BaseService):
    def __init__(self, repos: AllRepositories, user: PrivateUser, household: HouseholdOut, translator: Translator):
        self.repos = repos
        self.user = user
        self.household = household
        if repos.group_id != user.group_id != household.group_id:
            raise Exception("group ids do not match")
        if repos.household_id != user.household_id != household.id:
            raise Exception("household ids do not match")
        self._data_matcher: DataMatcher | None = None
        self.group_recipes = get_repositories(repos.session, group_id=repos.group_id, household_id=None).recipes
        """Recipes repo without a Household filter"""
        self.translator = translator
        self.t = translator.t
        super().__init__()
class RecipeService(RecipeServiceBase):
    def _get_recipe(self, data: str | UUID, key: str | None = None) -> RecipeOut:
        recipe = self.group_recipes.get_one(data, key)
        if recipe is None:
            raise exceptions.NoEntryFound("Recipe not found.")
        return recipe
    def can_delete(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True
        # Deletion requires ownership; collaborative editing rules (can_update) do not apply
        model = self.group_recipes.model
        owned_count = self.group_recipes.session.scalar(
            sa.select(sa.func.count())
            .select_from(model)
            .where(
                model.slug.in_(recipe_slugs),
                model.group_id == self.user.group_id,
                model.user_id == self.user.id,
            )
        )
        return owned_count == len(recipe_slugs)
    def can_update(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True
        sql = dedent(
            """
            SELECT
                CASE
                    WHEN COUNT(*) = SUM(
                        CASE
                            -- User owns the recipe
                            WHEN r.user_id = :user_id THEN 1
                            -- Not owner: check if recipe is locked
                
... [24093 more characters]
````
</details>

**66. Bash** 
````
cd /work/mealie/mealie; cat routes/recipe/recipe_crud_routes.py | sed -n '/class RecipeController/,$p' | grep -v "^\s*$\|^\s*\"\"\"\|logger\." | cut -c1-140; cat routes/recipe/bulk_actions.py routes/recipe/exports.py routes/media/media_recipe.py | grep -v "^from\|^import\|^\s*$"
````
<details><summary>result, 2197 chars</summary>

````
<persisted-output>
Output too large (42.8KB). Full output saved to: /root/.claude/projects/-work-mealie/c7142aec-5fa2-47c2-a741-8631adfc8740/tool-results/byfkumrqg.txt

Preview (start and end):
class RecipeController(BaseRecipeController):
    def _require_can_update(self, slug: str) -> None:
        if not self.service.can_update([slug]):
            raise forbidden("Permission Denied")
    def handle_exceptions(self, ex: Exception) -> None:
        thrownType = type(ex)
        if thrownType == exceptions.PermissionDenied:
            raise forbidden("Permission Denied")
        elif thrownType == exceptions.NoEntryFound:
            raise not_found("No Entry Found")
[… 40.9KB omitted …]
    else:
        raise not_found()
@router.get("/{recipe_id}/images/timeline/{timeline_event_id}/{file_name}")
async def get_recipe_timeline_event_img(
    recipe_id: UUID4, timeline_event_id: UUID4, file_name: ImageType = ImageType.original
):
    """
    Takes in a recipe id and event timeline id, returns the static image. This route is proxied in the docker image
    and should not hit the API in production
    """
    timeline_event_image = RecipeTimelineEventOut.image_dir_from_id(recipe_id, timeline_event_id).joinpath(
        file_name.value
    )
    if timeline_event_image.exists():
        return FileResponse(timeline_event_image, media_type="image/webp")
    else:
        raise not_found()
@router.get("/{recipe_id}/assets/{file_name}")
async def get_recipe_asset(recipe_id: UUID4, file_name: str):
    """Returns a recipe asset"""
    asset_dir = RecipeOut.directory_from_id(recipe_id).joinpath("assets")
    file = asset_dir.joinpath(file_name).resolve()
    if not file.is_relative_to(asset_dir.resolve()):
        raise HTTPException(status.HTTP_400_BAD_REQUEST)
    if file.exists():
        # Force download and disable MIME sniffing so uploaded assets cannot be
        # served as active content in Mealie's origin.
        return FileResponse(
            file,
            filename=file.name,
            content_disposition_type="attachment",
            headers={"X-Content-Type-Options": "nosniff"},
        )
    else:
        raise not_found()
</persisted-output>
````
</details>

**67. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/c7142aec-5fa2-47c2-a741-8631adfc8740/tool-results/byfkumrqg.txt",
 "limit": 450
}
````
<details><summary>result, 26075 chars</summary>

````
1	class RecipeController(BaseRecipeController):
2	    def _require_can_update(self, slug: str) -> None:
3	        if not self.service.can_update([slug]):
4	            raise forbidden("Permission Denied")
5	    def handle_exceptions(self, ex: Exception) -> None:
6	        thrownType = type(ex)
7	        if thrownType == exceptions.PermissionDenied:
8	            raise forbidden("Permission Denied")
9	        elif thrownType == exceptions.NoEntryFound:
10	            raise not_found("No Entry Found")
11	        elif thrownType == sqlalchemy.exc.IntegrityError:
12	            raise HTTPException(
13	                status_code=status.HTTP_400_BAD_REQUEST, detail=ErrorResponse.respond(message="Recipe already exists")
14	            )
15	        elif thrownType == exceptions.RecursiveRecipe:
16	            raise HTTPException(
17	                status_code=status.HTTP_400_BAD_REQUEST,
18	                detail=ErrorResponse.respond(message=self.t("exceptions.recursive-recipe-link")),
19	            )
20	        elif thrownType == exceptions.MissingRequiredData:
21	            raise HTTPException(
22	                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
23	                detail=ErrorResponse.respond(
24	                    message=f"{ex}. PUT replaces the entire recipe; use PATCH to update only some fields."
25	                ),
26	            )
27	        elif thrownType == exceptions.SlugError:
28	            raise HTTPException(
29	                status_code=status.HTTP_400_BAD_REQUEST,
30	                detail=ErrorResponse.respond(message="Unable to generate recipe slug"),
31	            )
32	        else:
33	            raise HTTPException(
34	                status_code=500, detail=ErrorResponse.respond(message="Unknown Error", exception=ex.__class__.__name__)
35	            )
36	    # =======================================================================
37	    # URL Scraping Operations
38	    @router.post("/test-scrape-url")
39	    async def test_parse_recipe_url(self, data: ScrapeRecipeTest):
40	        try:
41	            if data.use_openai:
42	                # the AI scraper builds a recipe directly, so there's no scraped schema to show
43	                scraper = RecipeScraperOpenAI(data.url, self.translator, self.repos)
44	                try:
45	                    result = await scraper.parse()
46	                except NoRecipeDataError:
47	                    result = None
48	                if result and result[0]:
49	   
... [23575 more characters]
````
</details>

**68. Bash** 
````
cd /work/mealie/mealie; sed -n '/def _validate_reassignment/,$p' services/recipe/recipe_service.py | grep -v '^\s*"""\|^\s*$' ; grep -v "^from\|^import\|^\s*$" services/recipe/recipe_bulk_service.py
````
<details><summary>result, 12510 chars</summary>

````
    def _validate_reassignment(self, recipe: RecipeOut, new_data: RecipeDraft) -> RecipeDraft:
        Updates normally leave ownership alone: the repository keeps the stored owner
        whenever the payload doesn't name one. When the payload does name a different
        owner or household, that request may only come from the recipe owner or an
        admin, and the new owner and household must belong to this group. Unless the
        payload explicitly moves the recipe to another household, its household
        becomes the new owner's household, so the new owner finds the recipe in
        their own household.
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
            # the UI sends only the new owner, so default that owner's household
            if new_household_id is None:
                new_household_id = new_owner.household_id
                new_data = new_data.model_copy(update={"household_id": new_household_id})
        if new_household_id is not None:
            household = self.repos.households.get_one(new_household_id)
            if household is None or str(household.group_id) != str(self.user.group_id):
                raise exceptions.NoEntryFound(f"Household with id '{new_household_id}' not found in this group")
        return new_data
    @staticmethod
    def _preserve_omitted_image(recipe: RecipeOut, update_data: RecipeDraft) -> RecipeDraft:
        Updates are a full overwrite, so a client that round-trips a recipe without echoing
        `image` back would otherwise clear it. The image files stay on disk, leaving a recipe
        that has a picture but no longer says so - which
... [10010 more characters]
````
</details>

**69. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md"
}
````
<details><summary>result, 10016 chars</summary>

````
1	# Cookbooks of a household
2	
3	## A new cookbook that the product makes goes to the end
4	
5	When the product makes a cookbook, its position is one more than the highest position in the household.
6	The app sorts by position, and with equal ones the order jumps.
7	
8	## A household has at most 30 cookbooks
9	
10	A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people.
11	The app loads them all at every start.
12	The older call for creating one doesn't check it yet.
13	
14	## Cookbooks
15	
16	Saved views of the group's recipes.
17	
18	### The group reads a cookbook, only its household changes it
19	
20	Every member of the group can list and open the cookbooks of all its households and see their recipes.
21	Only members of the cookbook's household can change, reorder or delete it; for others the answer is 404.
22	Nobody of another group can read it.
23	
24	### A cookbook stores a query filter, not recipes
25	
26	A cookbook holds no list of recipes: its recipes are whatever matches its query filter when it is read.
27	What a cookbook selects is expressed only in that filter, not in separate category, tag or tool fields.
28	
29	Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
30	The earlier per-organizer fields are deprecated in favor of it.
31	
32	### Cookbook: a named query filter over the group's recipes
33	
34	A cookbook has a name, slug, description, position, a public flag (off by default) and a query filter.
35	It belongs to the household that made it, within its group; its slug is unique within the group.
36	
37	### Saving a cookbook checks name and filter and sets the slug
38	
39	Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
40	The slug follows the name, whatever slug is sent; a taken one gets a number appended.
41	
42	### Several cookbooks are updated at once to reorder them
43	
44	PUT /api/households/cookbooks takes a list of cookbooks and stores each with its position.
45	
46	### A cookbook shows the matching recipes of all households
47	
48	GET /api/recipes?cookbook={id or slug} returns the recipes of every household of the group that match the cookbook's filter; an empty filter matches all.
49	A queryFilter of the request narrows them further; its category, tag, tool, food and household parameters a
... [7516 more characters]
````
</details>

**70. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md"
}
````
<details><summary>result, 13407 chars</summary>

````
1	# Organizers: categories, tags and tools
2	
3	## Organizers belong to the group
4	
5	Categories, tags and tools belong to the whole group.
6	Only whether a tool is on hand differs from household to household.
7	
8	## A new kind of organizer can be merged from the start
9	
10	A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
11	Duplicates appear in the first week, and retagging them by hand annoyed people.
12	
13	## Categories, tags and tools
14	
15	Keeping the organizers of a group and putting them on recipes.
16	
17	### Managing organizers needs the organize permission
18	
19	Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
20	Reading them does not.
21	Cookbooks do not need this permission.
22	
23	### Organizer: a category, tag or tool of a group
24	
25	A category, tag or tool belongs to one group, has a name and a slug made from it, and can be on any number of the group's recipes.
26	The slug is unique within the group for its kind; other groups may use the same names.
27	A tool also lists the households that own it.
28	
29	### Creating and renaming an organizer
30	
31	Under /api/organizers/categories, tags and tools a name creates an organizer with a slug made from it, answering 201.
32	A name whose slug the group already has for that kind gets 409.
33	Renaming changes the slug with the name.
34	
35	### Looking up organizers and their recipes
36	
37	The lists of categories, tags and tools are paged, searchable by name and give each entry its number of recipes.
38	/empty lists those on no recipe.
39	/slug/{slug} answers with the organizer and its recipes, from all households of the group.
40	
41	### Deleting an organizer keeps the recipes
42	
43	Deleting a category, tag or tool takes it off every recipe; the recipes stay.
44	
45	### Merging one organizer into another
46	
47	POST .../merge with fromId and toId puts every recipe of the first on the second, once, and deletes the first.
48	The same id twice gets 400, an id the group does not have 404.
49	Saved query filters that name the deleted one are not rewritten.
50	
51	### Saving a recipe finds or creates its organizers in the group
52	
53	When a recipe is saved, an organizer given by an id of the group is used.
54	Otherwise it is found by name ignoring case, then by slug, within the grou
... [10907 more characters]
````
</details>

**71. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/cookbooks-organizers/query-filters.md"
}
````
<details><summary>result, 14693 chars</summary>

````
1	# Filtering lists with query filters
2	
3	## A visitor's query filter cannot widen what is public
4	
5	What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.
6	
7	## A saved filter says what it can no longer find
8	
9	A new response that explains a saved query filter lists in unknownValues each category, tag or tool id or name in it that the group no longer has.
10	A cookbook went empty and nobody could tell why.
11	
12	## Query filters
13	
14	The queryFilter that list requests accept and that cookbooks store.
15	
16	### Query filter: conditions joined by AND, OR and parentheses
17	
18	A query filter is a string of conditions 'field operator value', joined by AND and OR and grouped by parentheses.
19	A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
20	Operators: =, <>, >, <, >=, <=, IS, IS NOT, IN, NOT IN, CONTAINS ALL, LIKE, NOT LIKE; the list operators take `[a, b]`.
21	Quoted values may contain commas, brackets, parentheses and keywords.
22	
23	### How filter values are compared
24	
25	Text is compared ignoring case.
26	NULL is matched with IS and IS NOT.
27	Dates and booleans are read from their text. $NOW stands for the current time, optionally shifted by a whole number of y, m, d, H, M or S, as in $NOW-30d.
28	
29	### Conditions on related entries count each record once
30	
31	On a relation such as tags, IN matches a record with any of the values, NOT IN one with none of them and CONTAINS ALL one with each of them.
32	Each condition may be met by a different entry.
33	A record appears once, so pages are full and totals right.
34	
35	### A broken filter is refused, not ignored
36	
37	A list request whose queryFilter cannot be applied (unbalanced parentheses, unknown field, value unfit for the field, LIKE on a non-text field) gets 400.
38	A cookbook whose stored filter cannot be read is still returned, with an empty parsed queryFilter.
39	
40	### lastMade and rating in recipe filters depend on who asks
41	
42	For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
43	An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.
44	
45	## Reading a query filter
46	
... [12193 more characters]
````
</details>

**72. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/cookbooks-organizers/general.md"
}
````
<details><summary>result, 1491 chars</summary>

````
1	# Rules for cookbooks and organizers
2	
3	Categories, tags and tools sort a group's recipes; cookbooks are saved views of them.
4	Both rest on the query filter, the language that lists are filtered with.
5	
6	## Organizers and cookbooks are listed by name without regard to case or accents
7	
8	A new list of categories, tags, tools or cookbooks that has no order of its own and is asked for none is sorted by name from A to Z, ignoring case and accents.
9	People looked for Äpfel after Zucchini and made it a second time.
10	
11	## Searching organizers ignores case and accents
12	
13	Every search by name added for categories, tags, tools or cookbooks ignores case and accents, so that creme finds Crème.
14	People who typed on a phone found nothing and created a twin.
15	
16	## Links made by the product use the id
17	
18	A link to a cookbook or organizer that the product stores or sends from now on contains its id, not its slug.
19	Renaming changes the slug, and saved links stopped working.
20	
21	## Reordering names every entry
22	
23	A new call that orders cookbooks or organizers by hand takes the ids of all entries of that list; if one is missing or unknown it answers 409 and changes nothing.
24	A phone with an old list scrambled what somebody else had just arranged.
25	
26	## Changes to categories, tags and cookbooks are announced
27	
28	Creating, changing and deleting a category, tag or cookbook publishes an event to subscribers.
29	Tools and merges publish none.
30	
````
</details>

**73. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_cookbooks.py routes/organizers/*.py | grep -v "^from\|^import\|^\s*$\|^    [A-Za-z]*,$\|^\s*\"\"\""; cat services/query_filter/builder.py | grep -v "^from\|^import\|^\s*$\|^\s*#\|\"\"\"" | head -330
````
<details><summary>result, 2210 chars</summary>

````
<persisted-output>
Output too large (34.2KB). Full output saved to: /root/.claude/projects/-work-mealie/c7142aec-5fa2-47c2-a741-8631adfc8740/tool-results/bfumrmr16.txt

Preview (start and end):
)
router = APIRouter(prefix="/households/cookbooks", tags=["Households: Cookbooks"], route_class=MealieCrudRoute)
@controller(router)
class GroupCookbookController(BaseCrudController):
    @cached_property
    def cookbooks(self):
        return self.repos.cookbooks
    @cached_property
    def group_cookbooks(self):
        return get_repositories(self.session, group_id=self.group_id, household_id=None).cookbooks
    def registered_exceptions(self, ex: type[Exception]) -> str:
[… 32.3KB omitted …]
            element = model_attr.ilike(value)
        elif component.relationship is RelationalKeyword.NOT_LIKE:
            element = model_attr.not_ilike(value)
        elif component.relationship is RelationalOperator.EQ:
            element = model_attr == value
        elif component.relationship is RelationalOperator.NOTEQ:
            element = model_attr != value
        elif component.relationship is RelationalOperator.GT:
            element = model_attr > value
        elif component.relationship is RelationalOperator.LT:
            element = model_attr < value
        elif component.relationship is RelationalOperator.GTE:
            element = model_attr >= value
        elif component.relationship is RelationalOperator.LTE:
            element = model_attr <= value
        else:
            raise ValueError(f"invalid relationship {component.relationship}")
        return cls._wrap_in_relationships(element, relationships)
    def filter_query[Model: SqlAlchemyBase](
        self, query: sa.Select, model: type[Model], column_aliases: dict[str, sa.ColumnElement] | None = None
    ) -> sa.Select:
        Filters a query based on the parsed filter string.
        If you need to filter on a custom column expression (e.g. a computed property), you can supply column aliases
        column_aliases = column_aliases or {}
        attr_map: dict[int, tuple[type[SqlAlchemyBase], InstrumentedAttribute, RelationshipChain]] = {}
        model_attr: InstrumentedAttribute
</persisted-output>
````
</details>

**74. Bash** 
````
cd /work/mealie/mealie; cat routes/households/controller_cookbooks.py | sed -n '/class GroupCookbookController/,$p' | grep -v "^\s*$" | cut -c1-130; cat routes/organizers/*.py | grep -A14 "@router\.\(post\|put\|delete\)" | grep -v "^\s*$" | cut -c1-130; cat schema/cookbook/cookbook.py | sed -n 20,100p; grep -n "def create\|for i\|range\|raise\|slug" repos/repository_cookbooks.py
````
<details><summary>result, 16959 chars</summary>

````
class GroupCookbookController(BaseCrudController):
    @cached_property
    def cookbooks(self):
        return self.repos.cookbooks
    @cached_property
    def group_cookbooks(self):
        return get_repositories(self.session, group_id=self.group_id, household_id=None).cookbooks
    def registered_exceptions(self, ex: type[Exception]) -> str:
        registered = {
            **mealie_registered_exceptions(self.translator),
        }
        return registered.get(ex, self.t("generic.server-error"))
    @cached_property
    def mixins(self):
        return HttpRepo[CookBookCreate, CookBookOut, CookBookUpdate](
            self.cookbooks,
            self.logger,
            self.registered_exceptions,
        )
    @router.get("", response_model=CookBookPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery)):
        # Fetch all cookbooks for the group, rather than the household
        response = self.group_cookbooks.page_all(
            pagination=q,
            override=CookBookOut,
        )
        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response
    @router.post("", response_model=CookBookOut, status_code=201)
    def create_one(self, data: CookBookCreate):
        data = mapper.cast(data, CookBookSave, group_id=self.group_id, household_id=self.household_id)
        cookbook = self.mixins.create_one(data)
        if cookbook:
            self.publish_event(
                event_type=EventTypes.cookbook_created,
                document_data=EventCookbookData(operation=EventOperation.create, cookbook_id=cookbook.id),
                group_id=cookbook.group_id,
                household_id=cookbook.household_id,
                message=self.t("notifications.generic-created", name=cookbook.name),
            )
        return cookbook
    @router.put("", response_model=list[CookBookOut])
    def update_many(self, data: list[CookBookUpdate]):
        updated_by_group_and_household: defaultdict[UUID4, defaultdict[UUID4, list[CookBookOut]]] = defaultdict(
            lambda: defaultdict(list)
        )
        for cookbook in data:
            cb = self.mixins.update_one(cookbook, cookbook.id)
            updated_by_group_and_household[cb.group_id][cb.household_id].append(cb)
        all_updated: list[CookBookOut] = []
        if updated_by_group_and_household:
            for group_id, household_dict in updated_by_group_and_household.items():
                for household_
... [14459 more characters]
````
</details>

**75. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/importing/general.md"
}
````
<details><summary>result, 6588 chars</summary>

````
1	# Rules for every way of getting recipes in
2	
3	Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.
4	
5	## An imported recipe belongs to the importer, whatever the source says
6	
7	Whatever brings recipes in creates them in the importer's own group, owned by the importer.
8	Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.
9	
10	## Whether an imported recipe is public follows the importing household
11	
12	A recipe brought in from outside is public only as the importing household's preference for new recipes says.
13	The visibility that the source carries is never taken over.
14	
15	## Pages and images are fetched only from addresses that are safe to reach
16	
17	Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
18	The operator can allow hosts or networks, and can deny them; deny wins.
19	A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
20	Video downloads are not fetched this way: only addresses of sites that the downloader knows by name are downloaded as videos.
21	
22	## An uploaded archive is bounded before it is unpacked
23	
24	Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and refuses an archive over a limit before it unpacks it.
25	A recipe zip may hold 100 MiB in 100 files; a migration 5 GiB in 100,000 files, none over 100 MiB.
26	
27	## An imported recipe names its source
28	
29	Every way of importing that is added from now on keeps the address that a recipe came from in orgURL; where there is none, the field stays empty and is never made up.
30	
31	## A failed import entry says which input it was
32	
33	In every report that is added from now on, the message of a failed entry starts with the address, or the file name and recipe title, as they came in, followed by a sentence saying why.
34	People could not tell which of 300 recipes to add by hand.
35	
36	## What an import leaves out is in its report
37	
38	When a w
... [4088 more characters]
````
</details>

**76. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/importing/web-pages-and-pasted-input.md"
}
````
<details><summary>result, 12229 chars</summary>

````
1	# Importing web pages
2	
3	## Only members of the group get the creation pages
4	
5	The creation pages of another group send the visitor to the home page, and the sidebar's Create button appears only in one's own group.
6	
7	## Web addresses and pasted pages
8	
9	Creating recipes from one or many web addresses, or from HTML or JSON that the user pastes.
10	
11	### A recipe is created from a web address
12	
13	When a user sends an address (POST /api/recipes/create/url), Mealie takes the web address out of the given text, fetches the page, saves the recipe it finds and answers 201 with its slug.
14	The page's tools are taken over; its tags and categories only when asked for.
15	The recipe keeps the address as its origin, and has an image only when one was actually downloaded.
16	When no recipe can be made, the answer is 400 (BAD_RECIPE_DATA).
17	
18	### Pages are read by the best method that works
19	
20	A page is read from its structured recipe data first.
21	Failing that, a video address is transcribed when the group has an audio provider.
22	Before any method that accepts every page, a page without a recipe is fetched once more through FlareSolverr, if the operator configured it.
23	Then AI reads the page, if the group enabled it, and last its Open Graph data gives a bare recipe with placeholders for ingredients and steps.
24	
25	### A recipe is created from pasted HTML or JSON
26	
27	When a user pastes HTML or a schema.org Recipe as JSON (POST /api/recipes/create/html-or-json), it is read like a fetched page, without fetching it again, and saved.
28	Input without recipe data answers 400.
29	
30	### Many addresses are imported in the background with a report
31	
32	When a user sends a list of addresses (POST /api/recipes/create/url/bulk), the answer is 202 with a report id at once and the import runs afterwards.
33	An address that fails gets a failure entry and does not stop the others.
34	Tags and categories given with an address replace the recipe's own.
35	
36	### A group can have AI refine recipes that were scraped without it
37	
38	When the group switched on enriching non-AI imports and has AI enabled, a recipe read from a page without AI gets its steps enriched and, if tags or categories were asked for, organizers from AI in place of the page's; the page's are kept when AI returns none.
39	A failure keeps the recipe as scraped.
40	
41	## Fetching pages and images
42	
43	Imports that start from an address download the page and its picture over the 
... [9729 more characters]
````
</details>

**77. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/importing/migrations-bulk-and-zip.md"
}
````
<details><summary>result, 9888 chars</summary>

````
1	# Migrations and bulk imports
2	
3	## A pasted Mealie export is imported as it is, not scraped
4	
5	Pasted JSON that is recognisably a complete recipe of Mealie (slug, group id and ingredients with reference ids, in either key style, without schema.org markers) goes to Mealie's own import.
6	When that import fails, the answer says the export is invalid; it never falls back to the web scraper.
7	All other pasted input is scraped.
8	
9	Why: The scraper only reads schema.org data and would lose foods, units, step links and organizers; a silent fallback would produce exactly that degraded recipe.
10	
11	## Migrations from other apps
12	
13	Importing an export archive of another recipe app, and the reports that say what happened.
14	
15	### An archive of another app is imported and answered with its report
16	
17	A user uploads an export and names its source (POST /api/groups/migrations): Nextcloud, Chowdown, Copy Me That, Paprika, older Mealie, Tandoor, Plan to Eat, MyRecipeBox, Recipe Keeper or Cook'n.
18	The recipes are created with what the source holds, such as nutrition, times and images, and can all be tagged with the source.
19	A recipe that fails gets a failure entry and the others are imported.
20	An archive that cannot be used ends in a report saying why.
21	
22	### Importing again makes renamed copies with their own files
23	
24	When an imported recipe's name is taken, as on a second import of the same archive, a new recipe with a numbered slug is created and gets its own images and files; the existing recipe is not overwritten.
25	
26	## A recipe is created from a Mealie export zip
27	
28	When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
29	It is not a generic zip import.
30	An archive that is too large answers 413.
31	
32	## A pasted Mealie export keeps the recipe's structure
33	
34	A pasted export keeps ingredients with foods and units, step links, notes, settings and tools; tags and categories only when asked for.
35	Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.
36	
37	## Bulk address import
38	
39	A list of addresses is imported after the call has returned, with a report of the outcome.
40	
41	### A report with no entries is a failure
42	
43	A bulk import or migration that ends without a sin
... [7388 more characters]
````
</details>

**78. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/importing/ai-imports-and-providers.md"
}
````
<details><summary>result, 10929 chars</summary>

````
1	# AI imports
2	
3	## Imports with AI providers
4	
5	A group connects its own AI providers; they read images, documents, videos and pages into recipes.
6	
7	### AI recipes are built by one step-wise workflow that only drafts
8	
9	Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
10	Only compiling and building may fail the import; the later steps are skipped when they fail.
11	The workflow never saves: its caller does.
12	Video addresses that are scraped outside the AI import have their own path.
13	
14	Why: One job per request keeps small models usable, and a failed refinement is worth less than the recipe that would be lost with it.
15	
16	### A group's AI providers and the roles they play
17	
18	A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
19	AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
20	Deleting a provider clears the roles it had.
21	A new group has none.
22	
23	### A recipe is created with AI from any mix of sources
24	
25	A user sends any combination of text, images, an address and documents (POST /api/recipes/create/ai); they are read as one recipe, pasted text counting most where they disagree.
26	The first image becomes the cover.
27	The answer is 400, and no recipe is made, when nothing is sent, the sources hold no recipe, AI is not enabled, or images are sent without an image provider.
28	The older image import answers the same way.
29	
30	### Uploaded documents are read as sources
31	
32	PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
33	A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
34	A document that cannot be read answers 400 with a message naming the file.
35	
36	### An AI import can translate and assigns organizers
37	
38	When a language is asked for and the source is not already in it, the recipe is translated.
39	Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.
40	
41	### A video address is read from its subtitles or audio
42	
43	With an audio provider, an AI import of a video address, also one behind a share link, downloads the 
... [8429 more characters]
````
</details>

**79. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/importing/ingredient-parsing.md"
}
````

**80. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/recipe-basics/recipe-page.md"
}
````
<details><summary>result, 5943 chars</summary>

````
1	# Reading ingredient lines
2	
3	## The parser keeps the line it was given
4	
5	Every parser added from now on returns each ingredient with originalText set to the input line, character for character, also when it understands nothing of it.
6	A wrong guess could not be checked once the line was gone.
7	
8	## Of a range of amounts the parser takes the lower one
9	
10	A parser added from now on that reads a range such as 2-3 eggs sets quantity to 2 and keeps 2-3 in the note.
11	Averages and upper ends surprised people who were shopping.
12	
13	## Ingredient lines are parsed into quantity, unit, food and note
14	
15	A user can have one or many ingredient lines parsed (POST /api/parser/ingredient, /api/parser/ingredients) by the language model parser (default), the brute force parser or AI.
16	Each result keeps the input and says how confident the parser is.
17	Alternatives such as 'stock or broth' become substitutions or stay as text.
18	Parsing saves nothing.
19	
20	- An AI answer with another number of ingredients than was sent is refused.
21	
22	## Parsed units and foods are matched to the group's own
23	
24	A parsed unit or food that matches one of the group, by name, plural, abbreviation or alias, also approximately, is returned as that one; otherwise it stays a new name.
25	A unit and food that together name a known food are read as that food.
26	
27	## Ingredient parsing
28	
29	Ingredient lines are split into their parts by one of three parsers and matched to the group's units and foods.
30	
31	### An alternative ingredient never creates a food
32	
33	No parser makes up a new food for a substitute: an alternative that matches none of the group's foods is kept as text.
34	
35	Why: A substitution can only refer to a food that exists; a reference to any other would be dropped on saving and the alternative lost.
36	
37	### The default parser knows the group's units
38	
39	The default parser is given the group's unit names and abbreviations, and matches a parsed food to the group's from a similarity of 85 and a unit from 70 out of 100.
40	
41	### A second measurement goes into the note
42	
43	With the default parser, a further amount of the same ingredient, such as '(42g)', is put in parentheses at the start of the note.
44	
45	### Only a bare known food becomes a substitution reference
46	
47	With the default parser, an alternative is linked as a substitute food only when it has no quantity, unit or note of its own and matches a food of the group; otherwi
... [3443 more characters]
````
</details>
<details><summary>result, 10419 chars</summary>

````
1	# Viewing, editing and cooking from a recipe
2	
3	## Visitors get a read-only view
4	
5	Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
6	On the recipe page their menu offers only printing and print preferences.
7	
8	## Adapting a recipe for reading never changes it
9	
10	Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
11	Nothing of it is saved to the recipe.
12	
13	## Unsaved edits are not dropped silently
14	
15	Closing the editor or following a link inside the app with unsaved changes asks whether to discard them; confirming restores the recipe as last saved.
16	While the editor is open, the browser also warns before reloading or closing the tab.
17	
18	## Quantities stay as written until the reader opts in
19	
20	Unit conversion is off by default and nothing is inferred from the reader's language.
21	
22	Why: Guessing wrong would silently rewrite every quantity on the page.
23	
24	## The recipe page
25	
26	The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.
27	
28	### Edit is offered to those who may change the recipe
29	
30	The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits.
31	While that household's preferences are not loaded, other households' members see no button.
32	
33	### The address can open a mode or a scale
34	
35	Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the starting scale.
36	Leaving the mode removes its parameter.
37	
38	### A recipe a visitor cannot load leads to the group page
39	
40	When loading a recipe for a visitor fails, the app goes to the group's page and keeps the requested address as a redirect target.
41	
42	### Empty and switched-off parts are not shown
43	
44	When reading, categories, tags, tools and notes appear only if the recipe has some.
45	Nutrition and files appear only if the recipe's settings show them.
46	
47	### Ticking a tool marks it as owned by the household
48	
49	The tools on a recipe have checkboxes showing whether the user's household owns them.
50	A member who ticks or unticks one changes this for the tool itself, so it holds on 
... [7919 more characters]
````
</details>

The record contradicts itself on one point (whether a failed image after "I Made This" is reported), so I'm checking that in the code.


**81. Bash** 
````
cd /work/mealie/frontend/app; sed -n '/<script/,$p' components/Domain/Recipe/RecipeLastMade.vue; grep -n "createTimelineEvent\|updateTimelineEventImage\|uploadTimelineEventImage\|updateLastMade\|alert\." -B1 -A3 composables/recipes/use-made-this*.ts 2>/dev/null | head -60; grep -rn "async updateTimelineEventImage\|async updateImage\|updateLastMade\|async createOne" lib/api/user/recipes/recipe.ts lib/api/base/base-clients.ts
````
<details><summary>result, 8240 chars</summary>

````
<script setup lang="ts">
import { whenever } from "@vueuse/core";
import { formatISO } from "date-fns";
import { useUserApi } from "~/composables/api";
import { alert } from "~/composables/use-toast";
import { useHouseholdSelf } from "~/composables/use-households";
import { usePageState } from "~/composables/recipe-page/shared-state";
import type { RecipeOut, RecipeTimelineEventIn, RecipeTimelineEventOut } from "~/lib/api/types/recipe";
import type { VForm } from "~/types/auto-forms";

const props = defineProps<{ recipe: RecipeOut }>();
const emit = defineEmits<{
  eventCreated: [event: RecipeTimelineEventOut];
}>();

const madeThisDialog = ref(false);
const { isEditForm } = usePageState(props.recipe.slug);
const userApi = useUserApi();
const { household } = useHouseholdSelf();
const i18n = useI18n();
const auth = useMealieAuth();
const domMadeThisForm = ref<VForm>();
const newTimelineEvent = ref<RecipeTimelineEventIn>({
  subject: "",
  eventType: "comment",
  eventMessage: "",
  timestamp: undefined,
  recipeId: props.recipe.id,
});
const newTimelineEventImage = ref<Blob | File>();
const newTimelineEventImageName = ref<string>("");
const newTimelineEventImagePreviewUrl = ref<string>();
const newTimelineEventTimestamp = ref<Date>(new Date());
const newTimelineEventTimestampString = computed(() => {
  return formatISO(newTimelineEventTimestamp.value, { representation: "date" });
});

const lastMade = ref<string>();
const lastMadeReady = ref(false);
onMounted(async () => {
  if (auth.user?.value?.householdSlug) {
    const { data } = await userApi.households.getCurrentUserHouseholdRecipe(props.recipe.slug);
    lastMade.value = data?.lastMade;
  }

  lastMadeReady.value = true;
});

const childRecipes = computed(() => {
  return props.recipe.recipeIngredient?.map((ingredient) => {
    if (ingredient.referencedRecipe) {
      return {
        checked: false, // Default value for checked
        recipeId: ingredient.referencedRecipe.id || "", // Non-nullable recipeId
        ...ingredient.referencedRecipe, // Spread the rest of the referencedRecipe properties
      };
    }
    else {
      return undefined;
    }
  }).filter(recipe => recipe !== undefined); // Filter out undefined values
});

whenever(
  () => madeThisDialog.value,
  () => {
    // Set timestamp to now
    newTimelineEventTimestamp.value = new Date();
  },
);

const firstDayOfWeek = computed(() => {
  return household.value?.preferences?.firstDayOfWeek || 0;
});

function clearImage() {
  ne
... [5740 more characters]
````
</details>

**82. Bash** 
````
cd /work/mealie/frontend/app; grep -rn "catch" -B6 -A4 composables/api/api-client.ts | head -60; sed -n 315,345p lib/api/user/recipes/recipe.ts
````
<details><summary>result, 1485 chars</summary>

````
10-    funcCall: (url: string, data: U, config?: AxiosRequestConfig) => Promise<AxiosResponse<T>>,
11-    url: string,
12-    data: U,
13-    config?: AxiosRequestConfig,
14-  ): Promise<RequestResponse<T>> {
15-    let error = null;
16:    const response = await funcCall(url, data, config).catch(function (e) {
17-      console.log(e);
18-      // Insert Generic Error Handling Here
19-      error = e;
20-      return null;
--
24-};
25-
26-function getRequests(axiosInstance: AxiosInstance): ApiRequestInstance {
27-  return {
28-    async get<T>(url: string, params = {}, config?: AxiosRequestConfig): Promise<RequestResponse<T>> {
29-      let error = null;
30:      const response = await axiosInstance.get<T>(url, { ...config, params }).catch((e) => {
31-        error = e;
32-      });
33-      if (response != null) {
34-        return { response, error, data: response?.data };
  async getAllTimelineEvents(page = 1, perPage = -1, params = {} as any) {
    return await this.requests.get<PaginationData<RecipeTimelineEventOut>>(
      routes.recipesTimelineEvent, { page, perPage, ...params },
    );
  }

  async updateTimelineEventImage(eventId: string, fileObject: Blob | File, fileName: string) {
    const formData = new FormData();
    formData.append("image", fileObject);
    formData.append("extension", fileName.split(".").pop() ?? "");

    return await this.requests.put<UpdateImageResponse, FormData>(routes.recipesTimelineEventIdImage(eventId), formData);
  }
}
````
</details>

**83. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/foods-units-labels/general.md"
}
````
<details><summary>result, 1093 chars</summary>

````
1	# Rules for all of foods, units and labels
2	
3	The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.
4	
5	## Changing foods, units and labels needs the organize permission
6	
7	Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data.
8	Reading them needs no such permission.
9	This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.
10	
11	## Labels made by the product get the neutral colour
12	
13	A label that the product creates by itself from now on has the colour #959595.
14	Only people choose colours.
15	
16	## Plurals are never guessed
17	
18	The product never makes up a plural name or plural abbreviation by adding letters; it takes it from a person or a language file, and else leaves it empty.
19	Guesses like 'tomatos' showed up on shopping lists.
20	
````
</details>

**84. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/foods-units-labels/matching-and-measures.md"
}
````
<details><summary>result, 3666 chars</summary>

````
1	# Matching and measures
2	
3	## Matching ignores case and extra spaces
4	
5	Every lookup of a food, unit or alias by written name that is added from now on ignores upper and lower case, leading and trailing spaces and repeated spaces.
6	A stray space used to create a second food.
7	
8	## Free text becomes a food only on an exact match
9	
10	Text typed into the shopping list's add field is taken as an existing food only if it equals that food's name, plural name or an alias, ignoring case, accents and surrounding spaces; close matches are never substituted silently.
11	
12	Why: Typed text must not be turned into a different food without the person choosing it.
13	
14	## Matching written names
15	
16	The product finds the group's food or unit behind a piece of text, for parsing, imports and shopping items.
17	
18	### Names are matched in a normalized form
19	
20	Matching text to a food or unit ignores accents (letters are transliterated), case, surrounding spaces and punctuation other than quote marks, and compares at most 255 characters.
21	
22	### How close is close enough depends on the use
23	
24	An exact normalized match wins; otherwise the most similar name is taken only above a similarity threshold, which each use sets for itself.
25	
26	Why: Uses differ in risk: a zip import demands exact matches so that distinct foods or units from another server are not merged.
27	
28	### Thresholds when parsing ingredients
29	
30	Parsing an ingredient line accepts a food from a similarity of 85 out of 100 and a unit from 70.
31	
32	### Threshold when labelling shopping items
33	
34	A shopping item's text takes a food's label from a similarity of 80 out of 100 to one of the food's names.
35	
36	### Zip imports match exactly
37	
38	When a zip import brings a food or unit unknown by id, only an exact normalized name, plural, alias or abbreviation reuses an existing one.
39	
40	### The oldest entry wins a shared name
41	
42	When several foods, or several units, answer to the same normalized name, plural, abbreviation or alias, matching picks the one created first.
43	
44	### Rejoining a split name
45	
46	If a parsed unit is unknown and the food is already matched, 'unit food' replaces both only when it matches a known food exactly; if the food is unmatched, an approximate match of the joined name is enough.
47	
48	## Standard measures of units
49	
50	A unit can carry a standard quantity of a standard unit, which the product uses to convert between units.
51	
52	### 
... [1166 more characters]
````
</details>

**85. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/foods-units-labels/stored-data-and-api.md"
}
````
<details><summary>result, 11275 chars</summary>

````
1	# Foods, units and labels
2	
3	## When a food counts as used
4	
5	A food is in use as soon as anything in the group points to it: an ingredient of a recipe, an item on a shopping list, a substitution of another food or of an ingredient, or a household that has it on hand.
6	The list of empty foods (GET /api/foods/empty) is older and looks only at the first two.
7	
8	## Foods and units
9	
10	Keeping the foods and units of a group and what is known about each: names and aliases, substitutions, what a household has on hand, standard measures.
11	
12	### Food: an ingredient a group knows by name
13	
14	A food belongs to one group and is shared by its households.
15	It has a name, unique within the group, and may have a plural name, a description, one label, aliases, substitutions, free key-value extras, and the households that have it on hand.
16	
17	### Unit: a measure a group knows by name
18	
19	A unit belongs to one group and is shared by its households.
20	It has a name, unique within the group, and may have a plural name, an abbreviation and plural abbreviation, a description, aliases, a choice to show the abbreviation and to show quantities as fractions, and a standard measure (a standard quantity of a standard unit).
21	
22	### Foods and units can be created, read, changed and deleted
23	
24	A member with the organize permission creates, changes and deletes the foods and units of their group, and every member reads them.
25	A food's extras are kept across changes.
26	A deleted food or unit is answered with 404.
27	
28	### A food says in how many recipes it is used
29	
30	Every food read carries the number of distinct recipes that have an ingredient of that food.
31	
32	### Deleting a food removes the substitutions that involve it
33	
34	When a food is deleted, its own substitutions go with it, and so does every substitution of another food or of a recipe ingredient that names it as the substitute.
35	
36	### A food can name what may replace it
37	
38	A food has a list of substitutions, each another food of the group, a free-text note, or both.
39	A substitution holds in one direction only.
40	Empty entries are dropped and a substitute food named twice is kept once, the first time; several notes without a food are all kept.
41	A food cannot substitute itself (422).
42	A substitution naming a food outside the group is dropped whole, note included, and no food is created for it.
43	
44	### A household marks the foods it has on hand
45	
46	A food lists t
... [8775 more characters]
````
</details>

**86. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/foods-units-labels/merging-and-seeding.md"
}
````
<details><summary>result, 8064 chars</summary>

````
1	# Merging and seeding
2	
3	## A merge keeps the old names as aliases
4	
5	Every way of merging foods or units that is added from now on gives the target the name, plural name and aliases of the merged-away entry as aliases, leaving out, ignoring case, those the target already has.
6	Otherwise the next import creates the duplicate again.
7	
8	## A merge fills gaps and overwrites nothing
9	
10	Every further way of merging foods or units takes the description, plural name, label, abbreviation and standard measure from the merged-away entry where the target's field is empty, and never replaces a filled one.
11	People lost what only the duplicate knew.
12	
13	## Volume and weight units are not merged
14	
15	Every further way of merging units answers 422 if one unit's standard measure is a volume and the other's a weight.
16	Otherwise amounts silently come to mean something else.
17	
18	## Seeding only adds
19	
20	Whatever seeding is added from now on creates missing entries and changes no field of an existing food, unit or label, even if the seed file says otherwise.
21	People's own corrections were worth more than the list.
22	
23	## Merging duplicates
24	
25	Turning two foods, two units or two labels into one without losing what pointed at the one that goes.
26	
27	### Merging foods moves recipes and shopping items to the target
28	
29	Merging one food into another of the same group makes every recipe ingredient and shopping list item of the first one of the second, then deletes the first.
30	
31	- The target keeps its own name, aliases, label, description and other data; the merged-away food's are gone with it, its name does not become an alias, and households that had only it on hand lose the mark.
32	
33	### Merging foods carries substitutions over to the target
34	
35	Substitutions of the merged-away food, and substitutions of other foods and recipe ingredients that name it, move to the target.
36	One that would make the target replace itself, or list a substitute food twice, is dropped; where the target already has that substitute its own entry stays.
37	Notes without a food are kept.
38	
39	### Merging units moves recipes and shopping items to the target
40	
41	Merging one unit into another of the same group makes every recipe ingredient and shopping list item of the first use the second, then deletes the first.
42	
43	- The target keeps its own name, aliases and standard measure; the merged-away unit's are gone with it, and its name does not become a
... [5564 more characters]
````
</details>

**87. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/foods-units-labels/data-pages-and-pickers.md"
}
````
<details><summary>result, 14753 chars</summary>

````
1	# Data pages and pickers
2	
3	## Data management is only offered to organizers
4	
5	The Data Management menu entry is shown only to users with the organize permission, and anyone else who opens one of its pages is sent to the home page.
6	
7	## Create buttons in pickers are not hidden by permission
8	
9	The pickers in the recipe editor and on shopping lists offer to create a food or unit without checking the organize permission first; for a member without it the server refuses the creation.
10	
11	## Picker search ranks matches the same way
12	
13	The food, unit and label fields of the shopping list item editor and the food and unit fields of the recipe ingredient editor ignore case and accents and match names, plurals, abbreviations and aliases.
14	Exact matches come first, then names starting with the text, then word starts, then other contains-matches, then typo-tolerant ones.
15	
16	## Destructive actions on the data pages ask first
17	
18	Deleting one entry, deleting a selection and deleting unused entries each open a red Confirm dialog, and nothing is removed until it is confirmed.
19	
20	Why: Deletion removes data that recipes and shopping lists may point to.
21	
22	## Aliases and substitutions are saved with the edit
23	
24	The alias and substitution windows only hand their result to the open edit dialog; it is stored when that dialog is confirmed and dropped when it is cancelled.
25	
26	Why: Cancelling an edit should leave the food or unit as it was, including what was changed in its sub-windows.
27	
28	## Data pages for foods, units and labels
29	
30	The Data Management area has a page each for foods, units and labels, chosen from a drop-down at the top, with a table and buttons to create, edit, delete and combine entries.
31	
32	### The tables sort, search and page
33	
34	The foods, units and labels tables are sorted by name at first, show 15 rows per page and have a search box above them.
35	Every row has Edit and Delete buttons.
36	
37	### A name is required to save
38	
39	The create and edit dialogs of foods, units and labels cannot be confirmed while the name is empty.
40	
41	### Columns can be shown or hidden
42	
43	A gear button chooses the columns of each table.
44	The id and date added start hidden, as do a unit's description, standard quantity and standard unit.
45	
46	### A table can be downloaded as JSON
47	
48	The Download button under the foods, units and labels tables saves the page's entries to a file named export.json, not only
... [12253 more characters]
````
</details>

**88. Bash** 
````
cd /work/mealie/mealie; cat routes/unit_and_foods/foods.py routes/unit_and_foods/units.py routes/groups/controller_labels.py routes/groups/controller_seeder.py | grep -v "^from\|^import\|^\s*$\|^    [A-Za-z]*,$\|^\s*\"\"\""; grep -n "def merge" -A45 repos/repository_foods.py repos/repository_units.py
````
<details><summary>result, 12768 chars</summary>

````
)
router = APIRouter(prefix="/foods", tags=["Recipes: Foods"], route_class=MealieCrudRoute)
@controller(router)
class IngredientFoodsController(BaseUserController):
    @cached_property
    def repo(self):
        return self.repos.ingredient_foods
    @cached_property
    def mixins(self):
        return HttpRepo[IngredientFoodSave, IngredientFoodOut, IngredientFoodCreate](
            self.repo,
            self.logger,
            self.registered_exceptions,
        )
    @router.get("", response_model=IngredientFoodPagination)
    def get_all(self, q: PaginationQuery = Depends(PaginationQuery), search: str | None = None):
        response = self.repo.page_all(
            pagination=q,
            override=IngredientFoodOut,
            search=search,
        )
        response.set_pagination_guides(router.url_path_for("get_all"), q.model_dump())
        return response
    @router.post("", response_model=IngredientFoodOut, status_code=201, dependencies=[require(Perm.GROUP_ORGANIZE)])
    def create_one(self, data: IngredientFoodCreate):
        save_data = mapper.cast(data, IngredientFoodSave, group_id=self.group_id)
        return self.mixins.create_one(save_data)
    @router.get("/empty", response_model=list[IngredientFoodOut])
    def get_all_empty(self):
        return self.repo.get_empty()
    @router.put("/merge", response_model=SuccessResponse, dependencies=[require(Perm.GROUP_ORGANIZE)])
    def merge_one(self, data: IngredientFoodMerge):
        try:
            self.repo.merge(data.from_food, data.to_food)
            return SuccessResponse.respond("Successfully merged foods")
        except Exception as e:
            self.logger.error(e)
            raise HTTPException(500, "Failed to merge foods") from e
    @router.get("/{item_id}", response_model=IngredientFoodOut)
    def get_one(self, item_id: UUID4):
        return self.mixins.get_one(item_id)
    @router.put("/{item_id}", response_model=IngredientFoodOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
    def update_one(self, item_id: UUID4, data: IngredientFoodCreate):
        data = mapper.cast(data, IngredientFoodSave, group_id=self.group_id)
        return self.mixins.update_one(data, item_id)
    @router.delete("/{item_id}", response_model=IngredientFoodOut, dependencies=[require(Perm.GROUP_ORGANIZE)])
    def delete_one(self, item_id: UUID4):
        return self.mixins.delete_one(item_id)
)
router = APIRouter(prefix="/units", tags=["Recipes: Units"], route_class=MealieCrudRoute)
... [10268 more characters]
````
</details>

**89. Bash** 
````
cd /work/mealie/mealie; python3 -I -c '
import json
u=json.load(open("repos/seed/resources/units/locales/en-US.json"));f=json.load(open("repos/seed/resources/foods/locales/en-US.json"))
print(len(u),len(f),sum(len(v.get("foods",v)) for v in f.values()))
'; grep -n "_searchable_properties" -A6 repos/repository_foods.py repos/repository_units.py
````
<details><summary>result, 9 chars</summary>

````
30 20 580
````
</details>

**90. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/public-access/general.md"
}
````
<details><summary>result, 1975 chars</summary>

````
1	# Rules for public access and the group's pages
2	
3	What can be reached without signing in (the public explore pages, shared recipes, link previews and media files), and what a member reads and sets about their own group.
4	The calendar feed belongs to the meal plan.
5	
6	## What a visitor may not see looks as if it did not exist
7	
8	Whatever is asked for without the right to see it is answered like something that does not exist: not found, never forbidden.
9	
10	## Public pages say nothing about what is missing
11	
12	On every public page that is added, there is no difference between something that doesn't exist and something that isn't public.
13	
14	## New public pages stay out of search engines
15	
16	Every page or answer without sign-in that is added from now on sends the header X-Robots-Tag: noindex.
17	Families who opened their recipes to friends did not expect to find them in a search engine.
18	
19	## Making something private works at once
20	
21	An answer without sign-in that is added from now on and depends on a privacy or public setting sends Cache-Control: no-cache.
22	People switched something to private and others still saw the stored copy.
23	
24	## Outside one's own group a signed-in user is a visitor
25	
26	On pages addressed by a group, a signed-in user of another group is treated like a visitor: the lists hold public data only, and Create, favorite, edit and the card menus are absent.
27	Pages without a group in their address count every signed-in user as being in their own group.
28	
29	## Public visibility: what an anonymous visitor may see
30	
31	A group, a household and a cookbook each carry their own privacy setting, a recipe a public setting.
32	Nothing of a private group is publicly visible.
33	In a group that is not private, a household is visible if it is not private; a recipe if it is set public and the household of its user is not private; a cookbook if it is set public and its household is not private.
34	
````
</details>

**91. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/public-access/group-settings.md"
}
````
<details><summary>result, 5532 chars</summary>

````
1	# Group settings
2	
3	## A group preference that is left out stays
4	
5	A group preference added from now on keeps its stored value when a change leaves it out.
6	An older app that did not know a setting silently reset it.
7	
8	## Storage figures come as bytes and as text
9	
10	Every storage figure added to the group's pages has an integer field ending in Bytes and a readable one ending in Str, like usedStorageBytes and usedStorageStr.
11	A readable text alone cannot be added up or compared.
12	
13	## The group's own pages
14	
15	What a signed-in member reads and sets about their own group under /api/groups: the group itself, its members and households, its preferences and its storage.
16	
17	### A member reads their own group
18	
19	GET /api/groups/self returns the signed-in user's group with its preferences.
20	
21	### Members see who else is in the group
22	
23	Every signed-in user lists the users of their group, of all its households, and reads one by id or username.
24	Only ids, username and full name are given.
25	Anyone else is not found.
26	
27	### Members see the households of their group
28	
29	Every signed-in user lists the households of their group, private ones included, and reads one by slug.
30	Households of other groups are not among them.
31	
32	### Group preferences: read by members, changed by group managers
33	
34	Every member reads the group's preferences: whether the group is private and whether announcements show.
35	Only a user who may manage the group changes them; others get 403.
36	A change replaces both, and one that is left out becomes on, so an omitted privacy setting makes the group private.
37	
38	### Members see how much storage the group's recipes use
39	
40	GET /api/groups/storage gives the size of the stored files of all recipes of the group, of every household, against a total of 500 MB.
41	The total is only reported: the endpoint limits nothing.
42	
43	## A member's calls about their group
44	
45	Parameters, answers and limits of the self-service calls under /api/groups.
46	
47	### Group calls need a sign-in
48	
49	The self-service and household calls under /api/groups answer 401 without a valid sign-in, taken from the Authorization header or the session cookie.
50	
51	### The group is never named in the request
52	
53	Self-service calls always act on the signed-in user's own group; no parameter chooses another one, an administrator's requests included.
54	
55	### The own group includes its AI settings
56	
57	GET /ap
... [3032 more characters]
````
</details>

**92. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/public-access/exploring-public-groups.md"
}
````
<details><summary>result, 10288 chars</summary>

````
1	# Public groups
2	
3	## Public lists come in pages of at most 100
4	
5	Every public listing added from now on returns at most 100 entries per page; perPage above 100 or -1 is refused with 422.
6	A single crawler that asks for everything at once slows the server for the whole family.
7	
8	## Public visibility is a condition apart from the visitor's query
9	
10	Every public listing applies the visibility rules as its own condition on the data.
11	They are never added to the query filter text of the request, and no filter a visitor sends widens what is listed.
12	
13	Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
14	
15	## Organizers, foods and labels are public with their group
16	
17	Categories, tags, tools, foods and labels belong to the group, not to a household: in a public group visitors see all of them, whatever the privacy of households and recipes.
18	
19	Why: They are shared by all households of a group, so household privacy does not apply to them.
20	
21	## Explore a public group
22	
23	Read-only addresses under /api/explore/groups/{group} that need no sign-in.
24	
25	### A private or unknown group cannot be explored
26	
27	Every explore address takes the group by slug or id.
28	For a group that is private or does not exist the answer is 404.
29	
30	### Visitors see the public households
31	
32	A visitor lists the households of a public group that are not private, and reads one by its slug.
33	A private household is not listed and answers 404.
34	
35	### Visitors see the public recipes of all public households
36	
37	A visitor lists, searches and filters the publicly visible recipes of all households of the group together, and reads one by its slug.
38	Any other recipe is left out of lists and answers 404.
39	
40	### Suggestions for visitors use only public recipes
41	
42	A visitor who names foods and tools gets recipe suggestions from the publicly visible recipes only.
43	
44	### Visitors cannot sort or filter by when a recipe was last made
45	
46	A public recipe list or suggestion whose own sort or filter uses lastMade answers 400, since it is a household's knowledge.
47	A public cookbook whose filter uses it still works, judged by the cookbook's household.
48	
49	### Visitors see the public cookbooks
50	
51	A visitor lists the publicly visible cookbooks of the group and reads one by id or slug.
52	Any other cookbook answers 404.
53	
54	### A public cookbook shows visitors only public recipes
55	
56
... [7788 more characters]
````
</details>

**93. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/public-access/shared-recipes-and-media.md"
}
````
<details><summary>result, 10029 chars</summary>

````
1	# Shared recipes and media
2	
3	## Recipe text in a link preview stays text
4	
5	Whatever a recipe contributes to the page that the server sends is escaped: it adds no element, script or attribute, and reads back unchanged.
6	
7	## Link previews load nothing from elsewhere
8	
9	A link preview added from now on takes its image from the installation's own address, the product's icon included when there is no picture.
10	Outside addresses break on home networks and tell a stranger who was sharing what.
11	
12	## A share link opens its recipe whatever the privacy settings
13	
14	Whoever holds a share link that has not expired reads that one recipe without signing in, also if the recipe is not public or its group is private.
15	
16	Why: A member makes the link on purpose for one recipe; the link itself is the permission, and it runs out.
17	
18	## A public recipe is shared by its own address
19	
20	If the group and the recipe's own household are not private and the recipe is public, Share passes its address to the device's share sheet, or copies it and says whether that worked.
21	No share link is made.
22	
23	Why: The check mirrors what the server requires to serve a recipe to someone without an account, so only then does the plain address work for anyone.
24	
25	## Shared recipes and link previews
26	
27	Share links that open one recipe without signing in, and the metadata that recipe pages carry for link previews.
28	
29	### A share link returns its recipe until it expires
30	
31	GET /api/recipes/shared/{token} returns the recipe without signing in.
32	A token lasts 30 days unless it was made with another expiry.
33	An unknown token answers 404; so does an expired one, which is then deleted.
34	
35	### A shared recipe can be downloaded as a ZIP
36	
37	GET /api/recipes/shared/{token}/zip returns, without signing in, a ZIP with the recipe as JSON and its original image if it has one.
38	
39	### A recipe page carries preview and schema.org metadata
40	
41	A recipe page that the server fills carries Open Graph and Twitter tags with the recipe's title, description, image and address, and the recipe as schema.org JSON-LD with ISO 8601 durations.
42	A recipe without an image shows the product's icon.
43	
44	### A recipe's address previews it only if it is public
45	
46	Without a signed-in member of the group, /g/{group}/r/{recipe} carries the recipe's metadata only if the recipe is publicly visible; otherwise the app page comes with status 404 and nothing of the 
... [7529 more characters]
````
</details>

**94. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/public-access/visitors-in-the-web-app.md"
}
````
<details><summary>result, 10381 chars</summary>

````
1	# Visitors in the web app
2	
3	## Last made is not offered as a sort to visitors
4	
5	For visitors the sort menus have no Last made entry.
6	A remembered choice of sorting by last made is replaced by sorting by creation date while they browse.
7	
8	## Member pages send visitors to sign in and back
9	
10	Opening a page that needs an account while signed out leads to the login page, which after signing in returns to the address that was asked for.
11	
12	## Viewing choices are remembered in the browser
13	
14	Sort order, the compact card view and the last recipe search are stored in the browser, not in the account, so they also apply to visitors and do not follow a user to another device.
15	
16	## Organizing pages of a group are for its members
17	
18	The category, tag and tool pages, the cookbook list, the timeline and the create-recipe pages under /g/{group} need a sign-in, and a member of another group who opens them is sent to the start page.
19	
20	## More recipes load on scrolling
21	
22	Recipe lists first load up to 64 recipes and then 32 more each time the end is reached.
23	Coming back to a list restores the scroll position.
24	
25	## Recipes without a total time sort last
26	
27	When sorted by total time, recipes that have none come at the end in either direction.
28	
29	## Random opens one of the listed recipes
30	
31	The Random button above a recipe list opens one recipe picked from those matching the current search and filters.
32	It is disabled while the list is empty.
33	
34	## An unexplorable group leads to the login page
35	
36	If the public recipe list answers 404, as for a private or unknown group, the web app goes to the login page instead of showing an empty list.
37	
38	## Visitors filter with the group's public lists
39	
40	The choices in a visitor's filters for categories, tags, tools, foods, labels and households come from the public lists, so private households are not among them.
41	
42	## What a visitor cannot use is left out
43	
44	Controls that need membership, such as Create, favorite, edit and the card menus, are not shown to visitors at all instead of being shown disabled.
45	The star rating is the exception: it stays visible but cannot be changed.
46	
47	Why: A recipe card's menu would hold no items for someone who is not signed in, so it is hidden.
48	
49	## The web app shows visitors no members
50	
51	Visitors get no recipe owner on a recipe page and no filters by owner or by who favorited a recipe.
52	
53	Why: Users ar
... [7881 more characters]
````
</details>

**95. Bash** 
````
cd /work/mealie/mealie; cat routes/explore/*.py | grep -v "^from\|^import\|^\s*$\|^    [A-Za-z]*,$\|^\s*\"\"\"" ; cat routes/groups/controller_group_self_service.py routes/groups/controller_group_households.py | grep -v "^from\|^import\|^\s*$\|^    [A-Za-z]*,$\|^\s*\"\"\""; cat routes/media/media_recipe.py routes/media/media_user.py | grep -A3 "@router"; cat routes/utility_routes.py | sed -n 15,60p
````
<details><summary>result, 16903 chars</summary>

````
    controller_public_cookbooks,
    controller_public_foods,
    controller_public_households,
    controller_public_labels,
    controller_public_organizers,
    controller_public_recipes,
)
router = APIRouter(prefix="/explore/groups/{group_slug}")
# group
router.include_router(controller_public_foods.router, tags=["Explore: Foods"])
router.include_router(controller_public_households.router, tags=["Explore: Households"])
router.include_router(controller_public_labels.router, tags=["Explore: Labels"])
router.include_router(controller_public_organizers.categories_router, tags=["Explore: Categories"])
router.include_router(controller_public_organizers.tags_router, tags=["Explore: Tags"])
router.include_router(controller_public_organizers.tools_router, tags=["Explore: Tools"])
# household
router.include_router(controller_public_cookbooks.router, tags=["Explore: Cookbooks"])
router.include_router(controller_public_recipes.router, tags=["Explore: Recipes"])
router = APIRouter(prefix="/cookbooks")
@controller(router)
class PublicCookbooksController(BasePublicHouseholdExploreController):
    @property
    def cross_household_cookbooks(self):
        return self.cross_household_repos.cookbooks
    @router.get("", response_model=PaginationBase[CookBookOut])
    def get_all(
        self,
        q: PaginationQuery = Depends(make_dependable(PaginationQuery)),
        search: str | None = None,
    ) -> PaginationBase[CookBookOut]:
        response = self.cross_household_cookbooks.page_all(
            pagination=q,
            override=CookBookOut,
            search=search,
            extra_filter=public_cookbooks_clause(),
        )
        response.set_pagination_guides(self.get_explore_url_path(router.url_path_for("get_all")), q.model_dump())
        return response
    @router.get("/{item_id}", response_model=CookBookOut)
    def get_one(self, item_id: UUID4 | str) -> CookBookOut:
        NOT_FOUND_EXCEPTION = HTTPException(404, "cookbook not found")
        if isinstance(item_id, UUID):
            match_attr = "id"
        else:
            try:
                UUID(item_id)
                match_attr = "id"
            except ValueError:
                match_attr = "slug"
        cookbook = self.cross_household_cookbooks.get_one(item_id, match_attr)
        household = cookbook and self.repos.households.get_one(cookbook.household_id)
        if not is_cookbook_publicly_visible(cookbook, household):
            raise NOT_FOUND_EXCEPTION
        return cook
... [14403 more characters]
````
</details>

**96. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/meal-plan/planner-pages.md"
}
````
<details><summary>result, 13278 chars</summary>

````
1	# Planner pages
2	
3	## The planner shows what the server holds
4	
5	After adding, changing, moving, randomizing or removing a meal, the planner reads the shown range again, week meals included, instead of assuming the result.
6	
7	## Failed changes are reported with the server's message
8	
9	When the server refuses a change to the plan, its message is shown as an error, such as "No recipes match your meal plan rules" for a random meal with no candidate.
10	A failed write without a message shows a generic failure notice.
11	
12	## Planner page: the plan over a range of dates
13	
14	Signed-in users open "Meal Planner" in the menu and see their household's plan for a range of dates, with a view page and an edit page, under the page title "Dinner This Week".
15	
16	### Planner view choices are remembered in the browser
17	
18	The Weeks or Days mode and the default numbers of days and weeks are kept in the browser's local storage.
19	They are not saved on the server, so another browser or device starts from the defaults.
20	
21	### Weeks and calendars start on the household's first day
22	
23	Week boundaries and calendar columns follow the household's first day of the week, Sunday if none is set.
24	Opening the planner reads the household preference again, so a change made elsewhere takes effect.
25	
26	### Weeks stand apart from days
27	
28	A week's section spans the full width above its days, with a tinted background and a heading giving its first and last date, and its meals sit side by side.
29	
30	Why: A week spans the full row, so its meals are laid out side by side instead of in one long column, and the tint makes the week read as one block apart from the days.
31	
32	### Pages show the saved order as it is
33	
34	The planner never re-sorts meals by meal type: what is shown is the order stored for the day or week.
35	
36	Why: Headings must never change the saved meal order.
37	
38	### Weeks and Days modes
39	
40	A toggle switches between Weeks, the default, and Days.
41	Weeks mode shows whole weeks with a section for each week's meals; Days mode shows any range of days and leaves out meals planned for a week.
42	
43	### Default range on opening
44	
45	Without dates in the address, Weeks mode shows the current week and Days mode shows today and the 6 days after, with nothing in the past.
46	Switching the mode throws away the chosen range and returns to that mode's default.
47	
48	### Changing the default range
49	
50	The date range menu has number fiel
... [10778 more characters]
````
</details>

**97. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/shopping-lists/web-app-pages.md"
}
````
<details><summary>result, 13257 chars</summary>

````
1	# Shopping pages
2	
3	## Lists are offered by name, all at once
4	
5	The overview and the Add to List dialog show lists sorted by name ascending, without paging.
6	
7	## Only your own lists unless Show All is ticked
8	
9	Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked.
10	The setting is off by default, shared by both places and remembered in the browser.
11	
12	## Actions on many items or a whole list ask first
13	
14	Checking all, unchecking all, deleting checked items and deleting a list each need confirmation.
15	Deleting a single item does not.
16	
17	## Dragging on touch screens needs a short hold
18	
19	Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.
20	
21	## Item changes show before they are saved
22	
23	Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.
24	
25	## Shopping lists overview page
26	
27	Signed-in users get a Shopping Lists page, reached from the sidebar, where they open, create, delete and reassign lists.
28	
29	### Message when there is no list
30	
31	If there is no list to show, the overview says “No Shopping Lists Found”; the Show All checkbox and the create button remain.
32	
33	### A single list opens directly
34	
35	When exactly one list would be shown, the overview goes straight to it.
36	It stays on the overview if reached through the list page's All Lists button or after Show All has been toggled.
37	
38	### Creating a list from the overview
39	
40	The create button opens a dialog asking for a name.
41	Surrounding spaces are removed and Create stays disabled while the name is empty; after a successful creation the cards are reloaded.
42	
43	### Deleting a list asks first
44	
45	The bin button on a list card asks “Are you sure you want to delete this item?” and deletes the list only on confirmation.
46	
47	### Changing a list's owner
48	
49	The person button on a card opens an Edit User dialog with a choice of the household's members, sorted by full name, with the current owner preselected.
50	Confirming the same owner changes nothing.
51	
52	### Owner and delete buttons are on every card
53	
54	With Show All ticked, the overview shows the owner and delete buttons on other members' lists too; the page does not hide or disable them by permission.
55	
56	## A shopping
... [10757 more characters]
````
</details>

**98. Bash** 
````
cd /work/mealie/frontend/app; ls pages/household/mealplan pages/household/mealplan/* pages/shopping-lists composables/shopping-list-page composables/shopping-list-page/* 2>/dev/null; grep -rn "No Label\|no-label\|noLabel" --include=*.ts composables | head; grep -rn "private_group\|class GroupPreferencesUpdate\|class UpdateGroupPreferences" -A4 ../../mealie/schema/group/group_preferences.py
````
<details><summary>result, 2557 chars</summary>

````
composables/shopping-list-page/use-add-to-shopping-list-dialog.ts
composables/shopping-list-page/use-shopping-list-item-editor.ts
composables/shopping-list-page/use-shopping-list-page.ts
pages/household/mealplan/planner.vue
pages/household/mealplan/settings.vue

composables/shopping-list-page:
__tests__
sub-composables
use-add-to-shopping-list-dialog.ts
use-shopping-list-item-editor.ts
use-shopping-list-page.ts

composables/shopping-list-page/__tests__:
use-add-to-shopping-list-dialog.test.ts
use-shopping-list-item-editor.test.ts
use-shopping-list-page.test.ts

composables/shopping-list-page/sub-composables:
__tests__
use-shopping-list-copy.ts
use-shopping-list-crud.ts
use-shopping-list-data.ts
use-shopping-list-item-actions.ts
use-shopping-list-labels.ts
use-shopping-list-recipes.ts
use-shopping-list-search.test.ts
use-shopping-list-search.ts
use-shopping-list-sorting.ts
use-shopping-list-state.ts

pages/household/mealplan:
planner
planner.vue
settings.vue

pages/household/mealplan/planner:
edit.vue
view.vue

pages/shopping-lists:
[id].vue
index.vue
composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:84:    const noLabelText = t("shopping-list.no-label");
composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:85:    const noLabel = [] as ShoppingListItemOut[];
composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:101:        noLabel.push(item);
composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:105:    if (noLabel.length > 0) {
composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:106:      items[noLabelText] = noLabel;
composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:116:    if (noLabelText in items) {
composables/shopping-list-page/sub-composables/use-shopping-list-sorting.ts:117:      itemsSorted[noLabelText] = items[noLabelText]!;
composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-labels.test.ts:36:      const color1 = getLabelColor(t("shopping-list.no-label"));
composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-copy.test.ts:65:      const noLabelList = { [t("shopping-list.no-label")]: [MOCK_ITEM, MOCK_ITEM] };
composables/shopping-list-page/sub-composables/__tests__/use-shopping-list-copy.test.ts:67:      copyListItems(noLabelList, "plain");
9:class GroupPreferencesUpdate(MealieModel):
10:    private_group: bool = True
11-    show_announcements: bool = True
12-
13-
... [57 more characters]
````
</details>

**99. Bash** 
````
cd /work/mealie/frontend/app; g(){ grep -rnE "$1" --include=*.ts --include=*.vue components composables pages lib/composables 2>/dev/null | grep -v "test\.\|__tests__" | head -${2:-6}; }; echo A; g "useIntervalFn|setInterval|5 \* 60|5000"; echo B; g "> ?20\b|>= ?20\b|SEARCH_MIN|400\b" 8; echo C; g "perPage = (20|40)|useDebounceFn|watchDebounced" 14; echo D; g "quantity: 0\b" ; echo E; grep -n "dragging\|position\|recipeIncrement\|quantity" composables/shopping-list-page/sub-composables/use-shopping-list-crud.ts | head -20; echo F; grep -rn "Show All\|showAll\|useLocalStorage" pages/shopping-lists composables/use-shopping-list-preferences* composables/use-users/preferences.ts | head
````
<details><summary>result, 4176 chars</summary>

````
A
composables/shopping-list-page/sub-composables/use-shopping-list-data.ts:15:  const { idle } = useIdle(5 * 60 * 1000); // 5 minutes
composables/shopping-list-page/sub-composables/use-shopping-list-data.ts:95:  const pollFrequency = 5000;
composables/shopping-list-page/sub-composables/use-shopping-list-data.ts:97:  let pollTimer: ReturnType<typeof setInterval>;
composables/shopping-list-page/sub-composables/use-shopping-list-data.ts:102:    pollTimer = setInterval(() => {
composables/shopping-list-page/sub-composables/use-shopping-list-item-actions.ts:7:const queueTimeout = 5 * 60 * 1000; // 5 minutes
B
components/Layout/LayoutParts/AppScrollToTop.vue:21:const threshold = 400;
components/Domain/Recipe/RecipeImageUploadBtn.vue:35:      <v-card width="400">
components/Domain/Recipe/RecipeLastMade.vue:150:                class="font-weight-400"
components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInfoCardImage.vue:72:  return display.xs.value ? "200" : "400";
components/Domain/Group/GroupDataPage.vue:87:        <v-virtual-scroll height="400" item-height="25" :items="bulkDeleteTarget">
components/Domain/SearchFilter.vue:27:      <v-card width="400">
composables/recipes/use-recipe-time.ts:2:  ["day", 86400],
composables/recipes/use-recipe-time.ts:8:/** A duration in seconds as localized text, e.g. 5400 -> "1 hour 30 minutes" */
C
components/Domain/Recipe/RecipeSelector.vue:88:import { useIntersectionObserver, watchDebounced } from "@vueuse/core";
components/Domain/Recipe/RecipeSelector.vue:196:watchDebounced(
components/Domain/QueryFilterBuilder.vue:184:import { useDebounceFn } from "@vueuse/core";
components/Domain/QueryFilterBuilder.vue:307:const fieldsUpdater = useDebounceFn(() => {
composables/recipes/use-recipe-search.ts:1:import { watchDebounced } from "@vueuse/core";
composables/recipes/use-recipe-search.ts:60:  watchDebounced(
composables/use-recipe-explorer-search.ts:1:import { watchDebounced } from "@vueuse/shared";
composables/use-recipe-explorer-search.ts:284:  watchDebounced(
composables/use-search.ts:1:import { watchDebounced } from "@vueuse/core";
composables/use-search.ts:173:  watchDebounced(
pages/g/[groupSlug]/recipes/finder/index.vue:367:import { watchDebounced } from "@vueuse/core";
pages/g/[groupSlug]/recipes/finder/index.vue:620:watchDebounced(
D
components/Domain/ShoppingList/ShoppingListQuickAdd.vue:129:const usePlural = computed(() => shouldPluralizeFood({ quantity: 0 }));
components/Domain/Recipe/RecipePage/RecipePageParts/R
... [1676 more characters]
````
</details>

Nearly all files are compared. I'm now spot-checking the numbers and limits the record states against the code.


**100. Bash** 
````
cd /work/mealie/mealie; grep -rnE "^\s*[A-Z][A-Z0-9_]{4,}\s*(:\s*\w+)?\s*=\s*[0-9]" --include=*.py services pkgs core/security | grep -v tests | cut -c1-150; grep -rnE "\"(en|fr|es|de|it)\", ?\"|subtitleslangs|SUBTITLE" services | head; grep -rn "tags\[:\|\[:200\]\|\[:255\]\|Semaphore\|timeout=\|\b600\b\|2048\|1024" services pkgs repos/repository_recipes.py schema/_mealie/mealie_model.py | grep -v "1024\*\*\|1024 \*\*" | head -40; grep -n "_searchable_properties" -A8 db/models/recipe/recipe.py repos/repository_recipes.py schema/recipe/recipe.py | head -30
````
<details><summary>result, 5685 chars</summary>

````
services/household_services/shopping_lists.py:40:    DEFAULT_FOOD_FUZZY_MATCH_THRESHOLD = 80
services/household_services/mealplan_ical_service.py:19:EVENT_DURATION_MINUTES = 60
services/household_services/mealplan_ical_service.py:22:FEED_HISTORY_DAYS = 90
services/household_services/mealplan_ical_service.py:26:TEMPLATE_MAX_LENGTH = 500
services/recipe/document_text_extraction.py:14:MIN_TEXT_LENGTH = 20
services/recipe/document_text_extraction.py:17:MAX_PDF_IMAGES = 30
services/recipe/recipe_pdf_service.py:31:MARGIN_MM = 20
services/recipe/recipe_pdf_service.py:32:BOTTOM_MM = 24
services/recipe/recipe_pdf_service.py:33:FOOTER_RULE_FROM_BOTTOM_MM = 15
services/recipe/recipe_pdf_service.py:38:IMAGE_ASPECT = 2.4
services/recipe/recipe_pdf_service.py:40:IMAGE_JPEG_QUALITY = 78
services/recipe/recipe_pdf_service.py:42:STEP_GUTTER_MM = 10
services/recipe/recipe_pdf_service.py:43:TOC_ROW_MM = 8
services/recipe/recipe_pdf_service.py:44:TOC_PAGE_NUMBER_MM = 10
services/recipe/recipe_pdf_service.py:45:TOC_HEADING_BLOCK_MM = 24
services/recipe/recipe_pdf_service.py:48:TWO_COLUMN_MIN_INGREDIENTS = 7
services/recipe/recipe_pdf_service.py:49:COLUMN_GUTTER_MM = 10
services/recipe/recipe_pdf_service.py:50:BULLET_INDENT_MM = 4.5
services/recipe/recipe_pdf_service.py:51:INGREDIENT_LINE_MM = 4.8
services/recipe/recipe_pdf_service.py:52:INGREDIENT_GAP_MM = 1.6
services/recipe/recipe_pdf_service.py:53:INGREDIENT_TITLE_GAP_MM = 3
services/recipe/recipe_service.py:47:MAX_RECIPE_ZIP_SIZE = 100 * 1024**2
services/recipe/recipe_service.py:50:MAX_RECIPE_ZIP_ENTRIES = 100
services/recipe/import_workflow/steps/resolve_organizers.py:12:MAX_INJECTED_TAGS = 200
services/recipe/organizer_resolver.py:11:ORGANIZER_FUZZY_MATCH_THRESHOLD = 90
services/migrations/utils/migration_helpers.py:49:MAX_EXTRACTED_ARCHIVE_SIZE = 5 * 1024**3
services/migrations/utils/migration_helpers.py:52:MAX_EXTRACTED_FILE_SIZE = 100 * 1024**2
services/migrations/utils/migration_helpers.py:55:MAX_ARCHIVE_ENTRIES = 100_000
services/email/email_senders.py:15:SMTP_TIMEOUT = 10
services/group_services/group_service.py:15:ALLOWED_SIZE = 500 * fs_stats.megabyte
services/scheduler/tasks/purge_group_exports.py:12:ONE_DAY_AS_MINUTES = 1440
services/scheduler/tasks/delete_old_checked_shopping_list_items.py:14:MAX_CHECKED_ITEMS = 100
services/scheduler/scheduler_service.py:15:MINUTES_DAY = 1440
services/scheduler/scheduler_service.py:16:MINUTES_5 = 5
services/scheduler/scheduler_service.py:17:MINUTES_HOUR = 60
services/openai/c
... [3185 more characters]
````
</details>

**101. Bash** 
````
cd /work/mealie/mealie; cat services/household_services/../migrations/_migration_base.py 2>/dev/null | head -0; grep -rn "add_migration_tag\|report.*status\|ReportSummaryStatus" services/migrations/_migration_base.py | head; cat routes/groups/controller_migrations.py routes/groups/controller_group_reports.py | sed -n '/^router/,$p'; grep -rn "require\|Perm\.\|router" routes/groups/controller_group_ai_providers.py | head -30
````
<details><summary>result, 6178 chars</summary>

````
22:    ReportSummaryStatus,
50:        add_migration_tag: bool,
56:        self.add_migration_tag = add_migration_tag
115:            status=ReportSummaryStatus.in_progress,
137:            self.report.status = ReportSummaryStatus.success
140:            self.report.status = ReportSummaryStatus.failure
143:            self.report.status = ReportSummaryStatus.partial
184:        if self.add_migration_tag:
214:            if self.add_migration_tag:
router = UserAPIRouter(prefix="/groups/migrations", tags=["Groups: Migrations"])


@controller(router)
class GroupMigrationController(BaseUserController):
    @router.post("", response_model=ReportSummary)
    def start_data_migration(
        self,
        add_migration_tag: bool = Form(False),
        migration_type: SupportedMigrations = Form(...),
        archive: UploadFile = File(...),
    ):
        with get_temporary_zip_path() as temp_path:
            # Save archive to temp_path
            with temp_path.open("wb") as buffer:
                shutil.copyfileobj(archive.file, buffer)

            args = {
                "archive": temp_path,
                "db": self.repos,
                "session": self.session,
                "user_id": self.user.id,
                "household_id": self.household_id,
                "group_id": self.group_id,
                "add_migration_tag": add_migration_tag,
                "translator": self.translator,
            }

            table: dict[SupportedMigrations, type[BaseMigrator]] = {
                SupportedMigrations.chowdown: ChowdownMigrator,
                SupportedMigrations.copymethat: CopyMeThatMigrator,
                SupportedMigrations.mealie_alpha: MealieAlphaMigrator,
                SupportedMigrations.nextcloud: NextcloudMigrator,
                SupportedMigrations.paprika: PaprikaMigrator,
                SupportedMigrations.tandoor: TandoorMigrator,
                SupportedMigrations.plantoeat: PlanToEatMigrator,
                SupportedMigrations.myrecipebox: MyRecipeBoxMigrator,
                SupportedMigrations.recipekeeper: RecipeKeeperMigrator,
                SupportedMigrations.cookn: CooknMigrator,
            }

            constructor = table.get(migration_type, None)

            if constructor is None:
                raise ValueError(f"Unsupported migration type: {migration_type}")

            migrator = constructor(**args)

            migration_result = migrator.migrate(f"{migration_type.value.title()} Migration")
   
... [3678 more characters]
````
</details>

**102. Bash** 
````
cd /work/mealie/mealie; sed -n 164,187p core/settings/settings.py; grep -n "class LongLiveToken" -A18 db/models/users/users.py | head -24; cat db/models/users/password_reset.py | head -20; cd ../frontend/app; grep -rnE "0\.6|60_?000|30_?000" composables/use-auth-backend.ts composables/use-mealie-auth.ts plugins/*.ts 2>/dev/null | head; grep -rn "remember" pages/login.vue | head -4; grep -rn "perPage\|32\b\|64\b" composables/recipes/use-recipe-explorer-search.ts components/Domain/Recipe/RecipeExplorerPage* 2>/dev/null | head; grep -rn "perPage = 64\|\* 2\b.*perPage\|const perPage" components/Domain/Recipe/RecipeCardSection.vue
````
<details><summary>result, 2486 chars</summary>

````
    TOKEN_TIME: int = 48
    """time in hours"""

    @field_validator("TOKEN_TIME")
    @classmethod
    def validate_token_time(cls, v: int) -> int:
        if v < 1:
            raise ValueError("TOKEN_TIME must be at least 1 hour")
        # Certain browsers (webkit) have issues with very long-lived cookies, so we limit to 400 days
        return min(v, 400 * 24)

    PASSWORD_RESET_TOKEN_TIME: int = 1
    """time in hours"""

    @field_validator("PASSWORD_RESET_TOKEN_TIME")
    @classmethod
    def validate_password_reset_token_time(cls, v: int) -> int:
        if v < 1:
            raise ValueError("PASSWORD_RESET_TOKEN_TIME must be at least 1 hour")
        return v

    SECRET: str
    SESSION_SECRET: str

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
42-
43-
44-class AuthMethod(enum.Enum):
45-    MEALIE = "Mealie"
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, orm
from sqlalchemy.orm import Mapped, mapped_column

from .._model_base import BaseMixins, SqlAlchemyBase
from .._model_utils.guid import GUID

if TYPE_CHECKING:
    from .users import User


class PasswordResetModel(SqlAlchemyBase, BaseMixins):
    __tablename__ = "password_reset_tokens"

    user_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
    user: Mapped[User] = orm.relationship("User", back_populates="password_reset_tokens", uselist=False)
    token: Mapped[str] = mapped_column(String(64), unique=True, nullable=False)

    def __init__(self, user_id, token, **_):
composables/use-auth-backend.ts:29:const REFRESH_RETRY_DELAY_MS = 60_000;
98:              v-model="form.remember"
100:              :label="$t('user.remember-me')"
263:  remember: true,
428:  formData.append("remember_me", String(form.remember));
266:const perPage = 32;
````
</details>

**103. MarkChapter** 
````
{
 "title": "Report"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**104. Bash** 
````
cd /work/mealie; n(){ grep -n "$2" $1 | head -3 | sed "s|^|$1:|"; }
n mealie/services/user_services/user_service.py "expired = \|update_many"
n mealie/core/security/providers/credentials_provider.py "login_attemps >= settings"
n mealie/services/user_services/password_reset_service.py "Create Reset Token\|tokens_pw_reset.create\|_delete_user_tokens(user"
n mealie/routes/users/api_tokens.py "not self.user.admin"
n mealie/routes/households/controller_invitations.py 'router.get('
n mealie/services/scheduler/tasks/purge_registration.py "weeks=1"
n frontend/app/components/Domain/Recipe/RecipeDialogShare.vue "+ 14\|default-30-days"
n mealie/routes/users/ratings.py "user_rating.is_favorite = "
n frontend/app/components/Domain/Recipe/RecipeRating.vue "setRating(props"
n mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py 'order_by='
n mealie/services/scheduler/scheduler_service.py "MINUTES_5\b\|minutes=MINUTES_5"
n frontend/app/composables/api/api-client.ts "async put\|\.catch"
n frontend/app/components/Domain/Recipe/RecipeLastMade.vue "imageError = true\|added-to-timeline\""
git status --short
````
<details><summary>result, 2657 chars</summary>

````
mealie/services/user_services/user_service.py:21:        expired = [user for user in self.get_locked_users() if force or not user.is_locked]
mealie/services/user_services/user_service.py:22:        self.repos.users.update_many([user.model_copy(update={"locked_at": None}) for user in expired])
mealie/core/security/providers/credentials_provider.py:41:        if user.login_attemps >= settings.SECURITY_MAX_LOGIN_ATTEMPTS or user.is_locked:
mealie/core/security/providers/credentials_provider.py:48:            if user.login_attemps >= settings.SECURITY_MAX_LOGIN_ATTEMPTS:
mealie/services/user_services/password_reset_service.py:33:        # Create Reset Token
mealie/services/user_services/password_reset_service.py:34:        return self.db.tokens_pw_reset.create(PasswordResetTokenSave(user_id=user.id, token=url_safe_token()))
mealie/services/user_services/password_reset_service.py:82:        self._delete_user_tokens(user.id)
mealie/routes/users/api_tokens.py:60:        if token.user_id != self.user.id and not self.user.admin:
mealie/routes/households/controller_invitations.py:24:    @router.get("", response_model=list[InviteTokenOut], dependencies=[require(Perm.GROUP_INVITE)])
mealie/services/scheduler/tasks/purge_registration.py:14:    limit = datetime.datetime.now(datetime.UTC) - datetime.timedelta(weeks=1)
frontend/app/components/Domain/Recipe/RecipeDialogShare.vue:49:                :hint="$t('recipe-share.default-30-days')"
frontend/app/components/Domain/Recipe/RecipeDialogShare.vue:160:    expirationDate.value.setDate(expirationDate.value.getDate() + 14);
mealie/routes/users/ratings.py:67:            user_rating.is_favorite = data.is_favorite or False
frontend/app/components/Domain/Recipe/RecipeRating.vue:87:    await setRating(props.slug, rating, null);
mealie/services/scheduler/tasks/delete_old_checked_shopping_list_items.py:42:        order_by="created_at",
mealie/services/scheduler/scheduler_service.py:16:MINUTES_5 = 5
mealie/services/scheduler/scheduler_service.py:77:@repeat_every(minutes=MINUTES_5, wait_first=True, logger=logger)
frontend/app/composables/api/api-client.ts:16:    const response = await funcCall(url, data, config).catch(function (e) {
frontend/app/composables/api/api-client.ts:30:      const response = await axiosInstance.get<T>(url, { ...config, params }).catch((e) => {
frontend/app/composables/api/api-client.ts:43:    async put<T, U = T>(url: string, data: U, config?: AxiosRequestConfig) {
frontend/app/components/Domain/Recipe/Recipe
... [157 more characters]
````
</details>

**105. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/w.py <<'EOF'
import json
P="docs/product/"
A=P+"accounts/"; C=P+"cooking/"; R=C+"recipes/"
F=[]
def f(rule,file,says,does,moved="code",commit=""):
    F.append(dict(rule=rule,file=file,says=says,does=does,moved=moved,commit=commit,done="for the owner"))

lock="Automatic and administrator unlocking only clears the lock time, not the failed count (mealie/services/user_services/user_service.py:21-22); sign-in still refuses on the count (mealie/core/security/providers/credentials_provider.py:41), so the account stays locked and later unlock runs no longer find it."
f("Repeated wrong passwords lock the account",A+"users/sign-in-and-sessions.md","After SECURITY_USER_LOCKOUT_TIME hours (default 24) the hourly task releases it and resets the count.",lock,commit="e46244f")
f("A lock that has run out still blocks until it is released",A+"users/sign-in-and-sessions.md","After SECURITY_USER_LOCKOUT_TIME has passed, password sign-in keeps answering 423 until the hourly task or an administrator resets the failed count, so the wait can be up to an hour longer.",lock+" Neither resets the count any more, so the wait does not end.",commit="e46244f")
f("Locked accounts open again after the lockout time or by an administrator",A+"administration/managing-users-and-households.md","Unlocking resets the failed sign-in count.",lock,commit="e46244f")
f("Reset locked users",A+"administration/managing-users-and-households.md","A menu action on the user list unlocks every locked account at once, without asking, also those whose lockout time has not passed.",lock,commit="e46244f")
f("Unlocking all locked accounts",A+"users/accounts-and-profiles.md",'The action "Reset Locked Users" releases all locks, including those not yet expired, and reports how many users were unlocked.',lock,commit="e46244f")

tok="A new reset token no longer deletes the earlier ones (mealie/services/user_services/password_reset_service.py:33-34); all stay usable until they expire or one is used."
for rule,file,says in [
 ("A forgotten password is answered with a reset link by email",A+"users/sign-in-and-sessions.md","The account of that address (any letter case) gets a link with a reset token, which replaces its earlier ones."),
 ("Reset mail is prepared after the answer",A+"users/passwords-and-api-tokens.md","With SMTP not enabled the token is still created, replacing earlier ones, and nothing is sent."),
 ("The administrator's reset token call",A+"users/passwords-and-api-tokens.md","It replaces the account's earlier reset tokens, and for an unknown address or an LDAP account it answers 500."),
 ("A new reset token voids earlier ones",A+"administration/managing-users-and-households.md","Issuing a password reset token deletes the user's earlier tokens, including ones they requested by e-mail.")]:
    f(rule,file,says,tok,commit="7cd5b8f")

api="An administrator may delete another user's API token within their group (mealie/routes/users/api_tokens.py:60)."
f("Users crea
... [5901 more characters]
````
<details><summary>result, 28 chars</summary>

````
24
11 /work/handoff/owner.md
````
</details>

I found 24 places where the record and the code disagree. All are for you to decide, so I changed nothing in the record and made no commit.

- **From recent commits (22 entries, 8 behaviour changes):** each came in through a commit labelled "refactoring", so none says the change was meant. The most serious is that a locked account now stays locked: neither the hourly task nor an administrator's unlock resets the failed sign-in count.
- **Other disagreements (2):** the record says webhooks are checked every minute, but it's every 5 minutes. It also says a failed photo upload after "I Made This" is reported, but the app still shows success. History doesn't show which side is wrong.

**How far this was checked:** I read all the record files and traced the 12 commits after the initial one in their diffs. Elsewhere I checked mainly backend behaviour, limits and permissions, and only spot-checked the web app. Many sentences about screens and edge cases were not traced one by one, so there may be further disagreements there. Nothing was run, since dependencies aren't installed.

The files are in `/work/handoff/`, outside the project folder:
- `audit.json`: every finding, with the sentence, what the code does and the commit.
- `owner.md`: the plain-language summary for the owner, 11 lines.
